"""The shot board: watch a cut in time with its voice, and swap shots by clicking.

  uv run python tools/board/board.py [project folder] [--port 8777] [--no-open]

Without a folder it opens the project whose cut.json changed last. Everything stays on this computer:
the page is served to this machine only, and the film plays from its local proxy file.
"""

from __future__ import annotations

import argparse
import bisect
import json
import re
import statistics
import subprocess
import sys
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import checks  # noqa: E402
import cutsheet as cs  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
STATIC = Path(__file__).resolve().parent / "static"
TYPES = {".html": "text/html; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".css": "text/css; charset=utf-8",
         ".jpg": "image/jpeg", ".mp4": "video/mp4", ".m4a": "audio/mp4"}
CHUNK = 4 * 1024 * 1024  # never answer with more than this, so the film can't hold every browser connection open


def projects() -> list[Path]:
    """Project folders that have a cut sheet, most recently changed first."""
    found = REPO.glob("niches/*/channels/*/projects/*/*/cut.json")
    return [p.parent for p in sorted(found, key=lambda p: -p.stat().st_mtime)]


def byte_range(header: str | None, size: int) -> tuple[int, int] | None:
    """(first, last) byte to send for a Range header, capped at CHUNK; None if it can't be met."""
    m = re.fullmatch(r"bytes=(\d*)-(\d*)", (header or "").strip())
    if not m or not (m[1] or m[2]):
        return None
    if m[1]:
        first, last = int(m[1]), int(m[2]) if m[2] else size - 1
    else:
        first, last = max(0, size - int(m[2])), size - 1
    last = min(last, size - 1, first + CHUNK - 1)
    return (first, last) if first <= last else None


class Thumbs:
    """A still for every keyframe of the proxy, made once per film and kept in media/board/thumbs."""

    def __init__(self, folder: Path, video: Path) -> None:
        self.folder, self.video = folder, video
        self.times: list[float] = []
        index = folder / "times.txt"
        if index.is_file():
            self.times = [float(x) for x in index.read_text().split()]

    def _extract(self, *before: str, vf: str) -> list[float]:
        self.folder.mkdir(parents=True, exist_ok=True)
        for old in self.folder.glob("*.jpg"):
            old.unlink()
        run = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *before, "-i", str(self.video), "-an", "-sn", "-vf",
                              f"{vf}scale=320:-2,showinfo", "-fps_mode", "passthrough", "-q:v", "5", str(self.folder / "%06d.jpg")],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        if run.returncode:
            raise SystemExit("Could not make thumbnails from the proxy:\n" + run.stderr[-800:])
        return [float(t) for t in re.findall(r"showinfo.*?pts_time:([\d.]+)", run.stderr)]

    def make(self) -> None:
        times = self._extract("-skip_frame", "nokey", vf="")
        if len(times) < 2 or statistics.median(b - a for a, b in zip(times, times[1:])) > 1.0:
            times = self._extract(vf="fps=2,")  # sparse keyframes: decode everything instead (slower)
        self.times = times
        (self.folder / "times.txt").write_text("\n".join(f"{t:.3f}" for t in times))

    def at(self, t: float) -> Path:
        k = bisect.bisect_left(self.times, t)
        near = min((i for i in (k - 1, k) if 0 <= i < len(self.times)), key=lambda i: abs(self.times[i] - t), default=0)
        return self.folder / f"{near + 1:06d}.jpg"


class Board:
    def __init__(self, root: Path) -> None:
        self.store = cs.Store(root)
        cut, files = self.store.cut, self.store.cut.get("files", {})
        self.film = Path(cut["film"].get("proxy") or cut["film"]["path"])
        self.voice = root / files.get("voice", "media/board/narration.m4a")
        for label, p in (("film proxy", self.film), ("voice track", self.voice)):
            if not p.is_file():
                raise SystemExit(f"The {label} is missing: {p}")
        self.thumbs = Thumbs(root / "media" / "board" / "thumbs", self.film)

    def state(self, chosen: str | None = None) -> dict[str, Any]:
        cut = self.store.fresh()
        return dict(clips=cut["clips"], approved=cut.get("approved", []), undo=bool(self.store.undo_stack), chosen=chosen,
                    problems=checks.check_cut(cut, self.store.film))

    def everything(self) -> dict[str, Any]:
        cut = self.store.fresh()
        return {**self.state(), "cut": {k: v for k, v in cut.items() if k != "clips"}, "shots": self.store.film.shots}

    def options(self, q: dict[str, str]) -> list[dict[str, Any]]:
        cut, film, id = self.store.fresh(), self.store.film, q["id"]
        if q.get("tab") == "search":
            return cs.offer(cut, film, cs.clip_of(cut, id), film.search(q.get("q", "")))
        if q.get("tab") == "film":
            return cs.around(cut, film, id, float(q.get("t", 0)))
        return cs.backups(cut, film, id)


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"
    board: Board

    def log_message(self, *a: Any) -> None:  # keep the terminal quiet
        pass

    def _local(self) -> bool:
        """Only this machine's own page may talk to the board, not some other site open in the browser."""
        port = self.server.server_address[1]
        ours = {f"127.0.0.1:{port}", f"localhost:{port}"}
        origin = self.headers.get("Origin")
        return self.headers.get("Host") in ours and (origin is None or urlsplit(origin).netloc in ours)

    def _send(self, status: int, body: bytes, kind: str, **headers: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(body)))
        for k, v in headers.items():
            self.send_header(k.replace("_", "-"), v)
        self.end_headers()
        self.wfile.write(body)

    def _json(self, data: Any, status: int = 200) -> None:
        self._send(status, json.dumps(data, ensure_ascii=False).encode(), "application/json; charset=utf-8", Cache_Control="no-store")

    def _media(self, path: Path) -> None:
        size = path.stat().st_size
        want = byte_range(self.headers.get("Range") or "bytes=0-", size)
        if not want:
            return self._send(416, b"", "text/plain", Content_Range=f"bytes */{size}")
        first, last = want
        self.send_response(206)
        self.send_header("Content-Type", TYPES.get(path.suffix.lower(), "video/mp4"))
        self.send_header("Accept-Ranges", "bytes")
        self.send_header("Content-Range", f"bytes {first}-{last}/{size}")
        self.send_header("Content-Length", str(last - first + 1))
        self.end_headers()
        with path.open("rb") as f:
            f.seek(first)
            left = last - first + 1
            while left > 0 and (part := f.read(min(left, 256 * 1024))):
                self.wfile.write(part)
                left -= len(part)

    def _guarded(self, work: Any) -> None:
        try:
            if not self._local():
                self._send(403, b"This board only answers its own page.", "text/plain")
            else:
                work()
        except (ConnectionError, TimeoutError):
            self.close_connection = True  # the browser moved on to another part of the film
        except cs.EditError as e:
            self._json({"error": str(e)}, 409)
        except (KeyError, TypeError, ValueError) as e:
            self._json({"error": f"The board couldn't read that request ({e})."}, 400)

    def do_GET(self) -> None:
        def work() -> None:
            url = urlsplit(self.path)
            q = {k: v[0] for k, v in parse_qs(url.query).items()}
            if url.path == "/film":
                self._media(self.board.film)
            elif url.path == "/voice":
                self._media(self.board.voice)
            elif url.path == "/thumb":
                self._send(200, self.board.thumbs.at(float(q["t"])).read_bytes(), "image/jpeg", Cache_Control="max-age=86400")
            elif url.path == "/api/cut":
                self._json(self.board.everything())
            elif url.path == "/api/options":
                self._json(self.board.options(q))
            else:
                p = STATIC / (Path(url.path).name or "index.html")
                if p.is_file():
                    self._send(200, p.read_bytes(), TYPES.get(p.suffix, "application/octet-stream"), Cache_Control="no-cache")
                else:
                    self._send(404, b"Not found", "text/plain")
        self._guarded(work)

    def do_POST(self) -> None:
        def work() -> None:
            if self.headers.get_content_type() != "application/json":
                return self._send(415, b"JSON only", "text/plain")
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            if self.path == "/api/undo":
                self.board.store.undo()
                return self._json(self.board.state())
            if self.path != "/api/edit":
                return self._send(404, b"Not found", "text/plain")
            self._json(self.board.state(self.board.store.do(body["op"], body.get("args", {}))))
        self._guarded(work)


class Server(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = False  # on Windows, reuse would let two boards share one port


def serve(root: Path, port: int) -> ThreadingHTTPServer:
    board = Board(root)
    if not board.thumbs.times:
        print("First time with this film: making thumbnails (about two minutes)...", flush=True)
        board.thumbs.make()
    return Server(("127.0.0.1", port), type("H", (Handler,), {"board": board}))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("project", nargs="?", type=Path, help="Project folder with a cut.json (default: the one changed last)")
    ap.add_argument("--port", type=int, default=8777)
    ap.add_argument("--no-open", action="store_true", help="Don't open the browser")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    root = args.project or next(iter(projects()), None)
    if not root or not (root / "cut.json").is_file():
        raise SystemExit(f"No cut.json in {root}" if root else "No project has a cut.json yet.")
    url = f"http://127.0.0.1:{args.port}"
    try:
        server = serve(root.resolve(), args.port)
    except OSError:
        print(f"A board is already running at {url}. To open a different project, close that window first.")
        if not args.no_open:
            webbrowser.open(url)
        return 1
    print(f"Shot board: {root.name}\n{url}\nLeave this window open while you work. Close it, or press Ctrl+C, to stop.", flush=True)
    if not args.no_open:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
