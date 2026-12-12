#!/usr/bin/env python3
"""List every shot in a film range and save one labelled picture per shot, so short shots aren't missed on a watch.

Writes <out>_shots.tsv (n, start, end, len in film seconds) and <out>_shots_NN.jpg contact sheets.
Each tile is labelled with its shot number and the tile's own film time. A shot gets its middle frame, and a
long one gets a frame about every 3 s, which also catches cuts ffmpeg missed inside it. Unlike
`frames.py --shots`, it keeps shots of any length and needs no probe.json.

    uv run python .agents/skills/edit-checks/scripts/shots.py <film> --start 1980 --end 2580 --out <project>/media/watch/part_01
"""

from __future__ import annotations

import argparse
import math
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Sequence

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "reference-video-analysis" / "scripts"))

from _common import parse_fps, probe_media, run_cmd  # noqa: E402
from analyze_reference import SCORE_FLOOR, detect_cuts, parse_scdet  # noqa: E402
from frames import _extract_single_frame, _probe_font  # noqa: E402

__all__ = ["find_cuts", "main", "picture_times", "shot_rows", "write_sheets"]

PICTURE_EVERY_S = 3.0


def find_cuts(video: Path, start: float, end: float, fps: float) -> tuple[list[float], list[list[float]]]:
    """Cuts inside (start, end) in film seconds, plus windows ffmpeg wasn't sure about (often fades or fast motion)."""
    res = run_cmd([
        "ffmpeg", "-hide_banner", "-nostats", "-ss", f"{start:.3f}", "-i", str(video), "-t", f"{end - start:.3f}",
        "-map", "0:v:0", "-an", "-sn", "-vf", f"scale=320:-2,scdet=threshold={SCORE_FLOOR:g}", "-f", "null", "-",
    ], check=True)
    cuts, unsure = detect_cuts(parse_scdet(res.stderr, end - start), fps)
    return [round(start + c, 3) for c in cuts], [[round(start + a, 2), round(start + b, 2)] for a, b in unsure]


def shot_rows(cuts: Sequence[float], start: float, end: float) -> list[tuple[int, float, float]]:
    """(n, start, end) for every shot in the range, with no gaps and no minimum length."""
    edges = [start, *sorted({c for c in cuts if start < c < end}), end]
    return [(i, a, b) for i, (a, b) in enumerate(zip(edges, edges[1:]), 1)]


def picture_times(shots: Sequence[tuple[int, float, float]]) -> list[tuple[int, float]]:
    """(shot n, film time) for each picture: evenly spread, at least one per shot."""
    out = []
    for n, a, b in shots:
        k = max(1, math.ceil((b - a) / PICTURE_EVERY_S - 0.5))
        out += [(n, a + (b - a) * (i + 0.5) / k) for i in range(k)]
    return out


def write_sheets(video: Path, shots: Sequence[tuple[int, float, float]], out: Path, *,
                 cols: int = 5, rows: int = 6, width: int = 320) -> list[Path]:
    font, per, sheets = _probe_font(), cols * rows, []
    pictures = picture_times(shots)
    for page, i in enumerate(range(0, len(pictures), per), 1):
        batch = pictures[i:i + per]
        sheet = out.with_name(f"{out.name}_shots_{page:02d}.jpg")
        with tempfile.TemporaryDirectory(prefix="shots_") as tmp:
            with ThreadPoolExecutor(4) as pool:
                list(pool.map(lambda kt: _extract_single_frame(
                    video, kt[1][1], Path(tmp) / f"tile_{kt[0]:04d}.jpg", width=width,
                    label=f"#{kt[1][0]}  {kt[1][1]:.1f}s", font_path=font), enumerate(batch)))
            run_cmd(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-framerate", "1",
                     "-i", str(Path(tmp) / "tile_%04d.jpg"),
                     "-vf", f"tile={cols}x{-(-len(batch) // cols)}:padding=2:margin=2:color=black",
                     "-frames:v", "1", "-q:v", "5", str(sheet)], check=True)
        sheets.append(sheet)
    return sheets


def main(argv: Sequence[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="One labelled picture for every shot in a film range.")
    ap.add_argument("video", type=Path)
    ap.add_argument("--start", type=float, required=True, help="Film seconds.")
    ap.add_argument("--end", type=float, required=True, help="Film seconds.")
    ap.add_argument("--out", type=Path, required=True, help="Output prefix, e.g. media/watch/part_01.")
    args = ap.parse_args(argv)

    info = probe_media(args.video)
    end = min(args.end, float(info.get("duration_s") or args.end))
    if not 0 <= args.start < end:
        ap.error(f"empty range {args.start}-{end}")
    fps = float(parse_fps(info.get("fps_rational") or info.get("fps", 24.0)))

    cuts, unsure = find_cuts(args.video, args.start, end, fps)
    shots = shot_rows(cuts, args.start, end)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    tsv = args.out.with_name(f"{args.out.name}_shots.tsv")
    tsv.write_text("n\tstart\tend\tlen\n" + "".join(f"{n}\t{a:.3f}\t{b:.3f}\t{b - a:.3f}\n" for n, a, b in shots),
                   encoding="utf-8")
    sheets = write_sheets(args.video, shots, args.out)

    short = sum(b - a < 1.0 for _, a, b in shots)
    print(f"{len(shots)} shots ({short} under 1 s) -> {tsv}")
    for s in sheets:
        print(f"  {s}  {s.stat().st_size // 1024} KB")
    busy = [f"{a:.0f}-{b:.0f}" for a, b in unsure if b - a >= 2.0]
    if busy:
        print("Fast motion or fades, cuts may be missing here (film seconds): " + ", ".join(busy))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
