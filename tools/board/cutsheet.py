"""The cut sheet: which film shot plays over which words, and the edits that cannot break sync.

`cut.json` in a project folder is the single source of truth for a cut. Positions are whole timeline
frames. Every shot belongs to one narration line, and a line's shots always fill that line's slot
exactly, from its first word to the next line's first word. Each edit below works inside one slot, so
nothing outside it can move. That is what stops the picture sliding away from the voice.
"""

from __future__ import annotations

import bisect
import copy
import csv
import json
import os
import re
import threading
import unicodedata
from pathlib import Path
from typing import Any

MIN_FRAMES = 12  # 0.4 s: a shorter shot reads as a flash
EDGE_S = 0.08  # stay this far inside a film shot, so no frame of its neighbour flashes in
DARK_LUMA = 25.0  # mean brightness (0-255) under which a shot is hard to see
CLIP_LIMIT_S, JOIN_GAP_S = 2.0, 1.0  # .agents/rules/core-copyright.md rule 1: shots closer than the gap in the film count as one

Clip = dict[str, Any]
Cut = dict[str, Any]


class EditError(ValueError):
    """An edit that can't be made. The message is shown to the user as it is."""


def plain(text: str) -> str:
    """Lower case without accents, for matching names and search words."""
    return unicodedata.normalize("NFKD", text.replace("’", "'")).encode("ascii", "ignore").decode().lower()


def clock(seconds: float) -> str:
    return f"{int(seconds // 60)}:{int(seconds % 60):02d}"


class Film:
    """What we know about the film itself: its shots, what is in them, and what is said."""

    def __init__(self, shots: list[tuple[float, float, float]], log: list[dict[str, Any]] | None = None,
                 subs: list[tuple[float, float, str]] | None = None) -> None:
        self.shots = shots
        self.starts = [s[0] for s in shots]
        self.end = shots[-1][1]
        self.moments = [r for r in log or [] if r["level"] == "shot"]
        self.scenes = [r for r in log or [] if r["level"] != "shot"]
        self.subs = subs or []
        self._own: dict[int, list[int]] = {}
        for i, r in enumerate(self.moments):
            for k in range(self.at(r["start"] + 0.05), self.at(r["end"] - 0.05) + 1):
                self._own.setdefault(k, []).append(i)

    @classmethod
    def load(cls, root: Path, cut: Cut) -> Film:
        def rows(key: str, default: str, **kw: Any) -> list[dict[str, str]]:
            p = root / cut.get("files", {}).get(key, default)
            if not p.is_file():
                return []
            with p.open(encoding="utf-8-sig", newline="") as f:
                return list(csv.DictReader(f, **kw))
        shots = [(float(r["start"]), float(r["end"]), float(r["mean_luma"])) for r in rows("shots", "media/shotmap/shots.csv")]
        log = [dict(start=float(r["start"]), end=float(r["end"]), level=r["level"], tags=r["tags"], what=r["what"])
               for r in rows("log", "media/film_log.tsv", delimiter="\t")]
        srt = root / cut.get("files", {}).get("subtitles", "media/transcript.srt")
        return cls(shots, log, read_srt(srt.read_text(encoding="utf-8-sig", errors="replace")) if srt.is_file() else [])

    def at(self, t: float) -> int:
        """Index of the film shot on screen at source time t."""
        return max(0, min(len(self.shots) - 1, bisect.bisect_right(self.starts, t) - 1))

    def bounds(self, t: float) -> tuple[float, float]:
        a, b, _ = self.shots[self.at(t)]
        return a + EDGE_S, b - EDGE_S

    def describe(self, t: float) -> str:
        """The closest logged moment in the same film shot, or nothing if that shot was never logged."""
        own = [self.moments[i] for i in self._own.get(self.at(t), [])]
        if not own:
            return ""
        return min(own, key=lambda r: (max(r["start"] - t, t - r["end"], 0), r["end"] - r["start"]))["what"]

    def scene(self, t: float) -> str:
        return next((r["what"] for r in self.scenes if r["start"] <= t <= r["end"]), "")

    def search(self, query: str, limit: int = 60) -> list[dict[str, Any]]:
        """Moments whose description, place, scene summary or dialogue holds every word of the query."""
        want = re.findall(r"[a-z0-9']+", plain(query))
        if not want:
            return []
        has = lambda text: {w for w in want if re.search(rf"\b{re.escape(w)}", plain(text))}
        scenes = [(r, has(r["what"] + " " + r["tags"])) for r in self.scenes]
        subs = [(s, has(s[2])) for s in self.subs]
        hits, seen = [], set()
        for r in self.moments:
            own = has(r["what"]) | has(r["tags"])
            rest = set().union(*(h for s, h in scenes if h and s["start"] <= r["start"] <= s["end"]), *())
            if own and own | rest >= set(want):
                key = (r["start"], r["end"])
                if key not in seen:
                    seen.add(key)
                    hits.append((-len(own), r["start"], dict(src=r["start"], end=r["end"], what=r["what"])))
        covered = {self.at((h[2]["src"] + h[2]["end"]) / 2) for h in hits}
        for k, (a, b, _) in enumerate(self.shots):
            if k in covered:
                continue
            said = [(s, h) for s, h in subs if h and s[0] < b and s[1] > a]
            rest = set().union(*(h for s, h in scenes if h and s["start"] <= (a + b) / 2 <= s["end"]), *())
            spoken = set().union(*(h for _, h in said), *())
            if spoken | rest >= set(want):
                what = f"“{said[0][0][2]}”" if said else self.describe((a + b) / 2)
                hits.append((0 if spoken else 1, a, dict(src=a, end=b, what=what)))
        return [h[2] for h in sorted(hits, key=lambda h: h[:2])[:limit]]


def read_srt(text: str) -> list[tuple[float, float, str]]:
    out = []
    stamp = re.compile(r"(\d+):(\d+):(\d+)[,.](\d+)\s*-->\s*(\d+):(\d+):(\d+)[,.](\d+)")
    for block in re.split(r"\n\s*\n", text.replace("\r", "")):
        m = stamp.search(block)
        if m:
            g = [int(x) for x in m.groups()]
            said = re.sub(r"<[^>]+>|\{[^}]+\}", "", " ".join(block[m.end():].split()))
            out.append((g[0] * 3600 + g[1] * 60 + g[2] + g[3] / 1000, g[4] * 3600 + g[5] * 60 + g[6] + g[7] / 1000, said))
    return out


# ---- reading a cut ----

def line_of(cut: Cut, line_id: str) -> dict[str, Any]:
    return next(l for l in cut["lines"] if l["id"] == line_id)


def clip_of(cut: Cut, clip_id: str) -> Clip:
    for c in cut["clips"]:
        if c["id"] == clip_id:
            return c
    raise EditError("That shot is no longer in the cut. Reload the page.")


def in_line(cut: Cut, line_id: str) -> list[Clip]:
    return sorted((c for c in cut["clips"] if c["line"] == line_id), key=lambda c: c["f"])


def broken(cut: Cut) -> list[str]:
    """Line slots their shots don't fill exactly. Empty means the picture is in sync with the voice."""
    out = []
    for l in cut["lines"]:
        t = l["f"]
        for c in in_line(cut, l["id"]):
            if c["f"] != t or c["n"] <= 0:
                out.append(f"{l['id']}: {c['id']} starts at frame {c['f']}, expected {t}")
                break
            t += c["n"]
        else:
            if t != l["to"]:
                out.append(f"{l['id']}: shots end at frame {t}, the line ends at {l['to']}")
    return out


def words_under(cut: Cut, c: Clip) -> list[str]:
    fps = cut["fps"]
    return [w for w, a, _ in line_of(cut, c["line"])["words"] if c["f"] <= max(round(a * fps), line_of(cut, c["line"])["f"]) < c["f"] + c["n"]]


# ---- choosing a moment for a slot ----

def fit_in(film: Film, start: float, end: float, seconds: float) -> float:
    """The in-point for a moment [start, end): inside its film shot whenever the shot is long enough."""
    a, b = film.bounds((start + min(end, start + 0.5)) / 2)
    src = min(max(start, a), b - seconds)
    if src < a:
        src = a  # the film shot is shorter than the slot: start at its head; the checks flag the overrun
    return round(max(0.0, min(src, film.end - seconds)), 4)


def warnings(cut: Cut, film: Film, c: Clip, src: float) -> list[str]:
    """Why a moment may not suit this slot, in words the board can show."""
    fps, d, out = cut["fps"], c["n"] / cut["fps"], []
    for o in cut["clips"]:
        if o["id"] != c["id"] and min(src + d, o["src"] + o["n"] / fps) - max(src, o["src"]) > 0.1:
            out.append(f"used at {clock(o['f'] / fps)}")
            break
    a, b = film.bounds(src + min(0.2, d / 2))
    if b - src < d - 0.05:
        out.append(f"only {max(0.0, b - src):.1f} s")
    if film.shots[film.at(src + d / 2)][2] < DARK_LUMA:
        out.append("dark")
    row = sorted(cut["clips"], key=lambda x: x["f"])
    k = next(i for i, x in enumerate(row) if x["id"] == c["id"])
    joined = lambda gap, o: 0 <= gap < JOIN_GAP_S and d + o["n"] / fps >= CLIP_LIMIT_S
    if k and joined(src - (row[k - 1]["src"] + row[k - 1]["n"] / fps), row[k - 1]):
        out.append("too close to the shot before")
    if k + 1 < len(row) and joined(row[k + 1]["src"] - (src + d), row[k + 1]):
        out.append("too close to the shot after")
    return out


def offer(cut: Cut, film: Film, c: Clip, moments: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Moments as the board shows them: the in-point they'd get in this slot, a thumbnail time and any warnings."""
    d, out = c["n"] / cut["fps"], []
    for m in moments:
        src = fit_in(film, m["src"], m["end"], d)
        out.append({**m, "in": src, "thumb": round(src + d / 2, 3), "warn": warnings(cut, film, c, src), "now": abs(src - c["src"]) < 0.05})
    return out


def backups(cut: Cut, film: Film, clip_id: str) -> list[dict[str, Any]]:
    """This shot's own backups first, then its line's, then the agent's first pick if the user moved away from it."""
    c = clip_of(cut, clip_id)
    rows = [*c.get("backups", []), *line_of(cut, c["line"]).get("backups", [])]
    if c.get("was"):
        rows.append({**c["was"], "end": c["was"]["src"] + c["n"] / cut["fps"], "first": True})
    shown = offer(cut, film, c, rows)
    return sorted(shown, key=lambda m: (bool(m["warn"]), m.get("fit", "match") != "match"))


def around(cut: Cut, film: Film, clip_id: str, t: float, count: int = 24) -> list[dict[str, Any]]:
    """Film shots in order around source time t, for browsing. Long shots show up once per 4 s of footage."""
    c, rows = clip_of(cut, clip_id), []
    k = max(0, film.at(t) - count // 3)
    while k < len(film.shots) and len(rows) < count:
        a, b, _ = film.shots[k]
        parts = max(1, min(6, int((b - a) // 4)))
        for p in range(parts):
            x, y = a + (b - a) * p / parts, a + (b - a) * (p + 1) / parts
            rows.append(dict(src=round(x, 3), end=round(y, 3), what=film.describe((x + y) / 2), shot=k))
        k += 1
    return offer(cut, film, c, rows)


# ---- edits: each takes the cut, changes one line's slot, and returns the shot to select next ----

def _touched(c: Clip) -> None:
    c.setdefault("was", {"src": c["src"], "what": c.get("what", "")})
    c["by"] = "you"


def swap(cut: Cut, film: Film, id: str, src: float, end: float | None = None, what: str = "") -> str:
    """Put another moment of the film in this shot's slot."""
    c = clip_of(cut, id)
    _touched(c)
    d = c["n"] / cut["fps"]
    c["src"] = fit_in(film, float(src), float(end) if end is not None else float(src) + d, d)
    c["what"] = what or film.describe(c["src"] + d / 2)
    c.pop("flag", None)
    return id


def slip(cut: Cut, film: Film, id: str, by: float) -> str:
    """Same film shot, an earlier or later moment of it."""
    c = clip_of(cut, id)
    d = c["n"] / cut["fps"]
    a, b = film.bounds(c["src"] + min(0.2, d / 2))
    new = round(min(max(c["src"] + float(by), a), max(a, b - d)), 4)
    if abs(new - c["src"]) < 0.02:
        raise EditError(f"That's the {'start' if by < 0 else 'end'} of this film shot.")
    _touched(c)
    c["src"] = new
    return id


def _grow(film: Film, c: Clip, fps: float, frames: int, *, tail: bool) -> None:
    """Lengthen (or shorten, if negative) a shot at one end, sliding its in-point if that end runs out of footage."""
    a, b = film.bounds(c["src"] + min(0.2, c["n"] / fps / 2))
    if not tail:
        c["f"] -= frames
        c["src"] -= frames / fps
    c["n"] += frames
    c["src"] = round(max(a, min(c["src"], b - c["n"] / fps)), 4)


def _room(film: Film, c: Clip, fps: float) -> int:
    """Frames this shot could grow by without leaving its film shot."""
    a, b = film.bounds(c["src"] + min(0.2, c["n"] / fps / 2))
    return max(0, int((b - a) * fps) - c["n"])


def roll(cut: Cut, film: Film, id: str, words: int) -> str:
    """Move the cut into this shot to the previous (-1) or next (+1) spoken word."""
    c, fps = clip_of(cut, id), cut["fps"]
    row = in_line(cut, c["line"])
    k = row.index(c)
    if k == 0:
        raise EditError("This shot opens its line, so it stays on the line's first word.")
    prev = row[k - 1]
    starts = sorted({round(a * fps) for _, a, _ in line_of(cut, c["line"])["words"]})
    lo, hi = prev["f"] + MIN_FRAMES, c["f"] + c["n"] - MIN_FRAMES
    ahead = [s for s in starts if (s < c["f"] if words < 0 else s > c["f"]) and lo <= s <= hi]
    if not ahead:
        raise EditError("No room: one of the two shots would be too short to see.")
    by = c["f"] - (ahead[-1] if words < 0 else ahead[0])
    _touched(c), _touched(prev)
    _grow(film, c, fps, by, tail=False)
    _grow(film, prev, fps, -by, tail=True)
    return id


def remove(cut: Cut, film: Film, id: str) -> str:
    """Take a shot out. Its neighbours in the same line cover its time, so nothing after it moves."""
    c, fps = clip_of(cut, id), cut["fps"]
    row = in_line(cut, c["line"])
    if len(row) == 1:
        raise EditError("This is the line's only shot. Swap it instead.")
    k = row.index(c)
    prev, nxt = row[k - 1] if k else None, row[k + 1] if k + 1 < len(row) else None
    give_prev = min(c["n"], _room(film, prev, fps)) if prev else 0
    give_next = c["n"] - give_prev
    if give_next and (not nxt or _room(film, nxt, fps) < give_next):
        raise EditError("The shots beside it don't have enough footage to cover the gap. Swap it instead.")
    if give_prev:
        _touched(prev)
        _grow(film, prev, fps, give_prev, tail=True)
    if give_next:
        _touched(nxt)
        _grow(film, nxt, fps, give_next, tail=False)
    cut["clips"].remove(c)
    return (prev if give_prev else nxt)["id"]


def split(cut: Cut, film: Film, id: str, frame: int) -> str:
    """Cut a shot in two at the nearest spoken word, and select the second half so it can be swapped."""
    c, fps = clip_of(cut, id), cut["fps"]
    lo, hi = c["f"] + MIN_FRAMES, c["f"] + c["n"] - MIN_FRAMES
    if lo > hi:
        raise EditError("This shot is too short to split.")
    starts = [s for s in (round(a * fps) for _, a, _ in line_of(cut, c["line"])["words"]) if lo <= s <= hi]
    at = min(starts or [min(max(int(frame), lo), hi)], key=lambda s: abs(s - int(frame)))
    _touched(c)
    first = at - c["f"]
    last = max(int(m[1]) for x in cut["clips"] if (m := re.match(r"s(\d+)$", x["id"])))
    new = dict(id=f"s{last + 1:03d}", line=c["line"], f=at, n=c["n"] - first, src=round(c["src"] + first / fps, 4), what=c.get("what", ""), by="you")
    c["n"] = first
    cut["clips"].insert(cut["clips"].index(c) + 1, new)
    return new["id"]


def flag(cut: Cut, film: Film, id: str, note: str | None = "") -> str:
    """Mark a slot where nothing fits, for the one agent pass after the user is done. None clears it."""
    c = clip_of(cut, id)
    c.pop("flag", None)
    if note is not None:
        c["flag"] = str(note)[:300]
    return id


def approve(cut: Cut, film: Film, chapter: str, on: bool = True) -> None:
    done = [c for c in cut.get("approved", []) if c != chapter]
    cut["approved"] = [*done, chapter] if on else done


EDITS = {f.__name__: f for f in (swap, slip, roll, remove, split, flag, approve)}


class Store:
    """A cut on disk: applies edits one at a time, refuses to save one that breaks sync, and can undo them."""

    def __init__(self, root: Path) -> None:
        self.root, self.path = root, root / "cut.json"
        self.lock = threading.RLock()
        self.undo_stack: list[str] = []
        self._read()
        self.film = Film.load(root, self.cut)

    def _read(self) -> None:
        self.cut: Cut = json.loads(self.path.read_text(encoding="utf-8"))
        self.mtime = self.path.stat().st_mtime_ns

    def fresh(self) -> Cut:
        """The cut, re-read if another program (an agent, git) changed the file since."""
        with self.lock:
            if self.path.stat().st_mtime_ns != self.mtime:
                self._read()
                self.undo_stack.clear()
            return self.cut

    def _write(self) -> None:
        tmp = self.path.with_suffix(".json.tmp")
        tmp.write_text(json.dumps(self.cut, ensure_ascii=False, indent=1), encoding="utf-8")
        os.replace(tmp, self.path)
        self.mtime = self.path.stat().st_mtime_ns

    def do(self, op: str, args: dict[str, Any]) -> str | None:
        with self.lock:
            cut = self.fresh()
            if op not in EDITS:
                raise EditError(f"Unknown edit: {op}")
            before, already = json.dumps(cut, ensure_ascii=False), set(broken(cut))
            work = copy.deepcopy(cut)
            chosen = EDITS[op](work, self.film, **args)
            if set(broken(work)) - already:
                raise EditError("That edit would have put the picture out of sync, so it wasn't made.")
            self.cut = work
            self._write()
            self.undo_stack = [*self.undo_stack[-199:], before]
            return chosen

    def replace(self, new: Cut) -> None:
        """Save a whole new cut (shots read back from ChatCut), under the same rule: it may not break sync."""
        with self.lock:
            cut = self.fresh()
            if set(broken(new)) - set(broken(cut)):
                raise EditError("That cut is out of sync, so it wasn't saved.")
            before, self.cut = json.dumps(cut, ensure_ascii=False), new
            self._write()
            self.undo_stack = [*self.undo_stack[-199:], before]

    def undo(self) -> bool:
        with self.lock:
            self.fresh()
            if not self.undo_stack:
                return False
            self.cut = json.loads(self.undo_stack.pop())
            self._write()
            return True
