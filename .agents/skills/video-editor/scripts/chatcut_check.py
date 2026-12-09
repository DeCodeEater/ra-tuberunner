"""Run check.py's copyright cut rules on a ChatCut timeline, the editor of record (user decision, 2026-12-09).

ChatCut saves each project as plain files: project.chatcutproject/timelines/<id>.json holds the placed
items (startFrame, durationFrames, sourceIn in microseconds) and assets/video/<id>.json holds each
asset's file path. This reads them straight from disk, so it checks what is really in the editor,
including every change the user made by hand, with the same rules as check.py and capcut_check.py:
clips < MAX_CLIP_S (2-second rule), forward same-source skips >= 3.0 s, no reused source intervals,
plus a warning (never a fail) for possible same-shot rewinds.

Which clips count: picture or sound placed from a third-party file. By default that is any video asset
whose file lies outside this repo (our chapter cards, end card and renders live inside it). Use --film
to name the film by a piece of its path instead. Film sound on the timeline (an audio item cut from a
film asset) is checked the same way and listed, since long-form recaps carry none.

Usage (from the repo root):
  uv run python .agents/skills/video-editor/scripts/chatcut_check.py <projectId | project folder | timeline.json>
      [--timeline <id>] [--film <path text>] [--fps 30] [--cuts cuts.json] [--report-only] [--json]

Clip ids are cN = Nth film clip in timeline order, counted from 1. --report-only prints the same
numbers but always exits 0 (for a cut that is logged rather than gated, e.g. a style test).
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import MAX_CLIP_S, _check_copyright_cuts, _check_duplicate_clips, _check_rewinds, _check_short_forward_skips, _load_cuts  # noqa: E402

_US = 1_000_000
REPO_ROOT = Path(__file__).resolve().parents[4]
_SPEED_KEYS = ("speed", "playbackRate", "playbackSpeed", "rate")


def chatcut_projects_dir() -> Path:
    return Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming")) / "ChatCut" / "projects"


def resolve(target: str, timeline_id: str | None) -> tuple[Path, Path]:
    """Return (project folder, timeline file) for a project id, a project folder or a timeline file."""
    p = Path(target)
    if p.suffix == ".json" and p.is_file():
        return p.parent.parent, p
    if p.is_dir():
        proj = p if p.name.endswith(".chatcutproject") else p / "project.chatcutproject"
    else:
        proj = chatcut_projects_dir() / target / "project.chatcutproject"
    if not proj.is_dir():
        raise SystemExit(f"No ChatCut project at {proj}")
    timelines = sorted((proj / "timelines").glob("*.json"))
    if timeline_id:
        hits = [t for t in timelines if t.stem.startswith(timeline_id)]
        if len(hits) != 1:
            raise SystemExit(f"Timeline {timeline_id!r} matches {len(hits)} files in {proj / 'timelines'}")
        return proj, hits[0]
    if not timelines:
        raise SystemExit(f"No timelines in {proj}")
    if len(timelines) > 1:
        print(f"Note: {len(timelines)} timelines; using the most recently saved. Pass --timeline to pick one.", file=sys.stderr)
    return proj, max(timelines, key=lambda t: t.stat().st_mtime)


def asset_paths(proj: Path) -> dict[str, str]:
    paths: dict[str, str] = {}
    for f in (proj / "assets" / "video").glob("*.json"):
        try:
            rec = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        paths[rec.get("id", f.stem)] = rec.get("path", "")
    return paths


def is_film(path: str, film: str | None) -> bool:
    if film:
        return film.lower() in path.lower()
    if not path:
        return False
    try:
        Path(path).resolve().relative_to(REPO_ROOT)
        return False  # our own render (chapter card, end card, overlay)
    except ValueError:
        return True


def _speed(item: dict[str, Any]) -> float:
    for k in _SPEED_KEYS:
        v = item.get(k)
        if isinstance(v, (int, float)) and v > 0:
            return float(v)
    return 1.0


def load_spans(timeline: dict[str, Any], paths: dict[str, str], film: str | None, fps: float, kind: str) -> list[dict[str, Any]]:
    items = [it for it in timeline.get(kind, []) if is_film(paths.get(it.get("assetId", ""), ""), film)]
    items.sort(key=lambda it: (it.get("startFrame", 0), it.get("trackId", "")))
    spans = []
    prefix = "c" if kind == "videoItems" else "a"
    for i, it in enumerate(items, 1):
        dur = it.get("durationFrames", 0) / fps
        speed = _speed(it)
        src_in = it.get("sourceIn", 0) / _US
        spans.append({
            "id": f"{prefix}{i}",
            "item_id": it.get("id", ""),
            "source": paths.get(it.get("assetId", ""), it.get("assetId", "")),
            "in": src_in,
            "out": src_in + dur * speed,
            "duration": dur,
            "timeline_start": it.get("startFrame", 0) / fps,
            "speed": speed,
        })
    return spans


def _tc(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("target", help="ChatCut projectId, project folder, or timelines/<id>.json")
    ap.add_argument("--timeline", help="Timeline id (or prefix) when the project has several")
    ap.add_argument("--film", help="Text in the film's file path; default: any video asset outside this repo")
    ap.add_argument("--fps", type=float, default=30.0, help="Timeline frame rate (default 30)")
    ap.add_argument("--cuts", type=Path, help="Film shot-cut times (JSON {\"cuts\": [...]} or text), to sharpen the rewind warning")
    ap.add_argument("--report-only", action="store_true", help="Print the numbers but always exit 0")
    ap.add_argument("--json", action="store_true", help="Print the full result as JSON")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    proj, tl_path = resolve(args.target, args.timeline)
    timeline = json.loads(tl_path.read_text(encoding="utf-8"))
    paths = asset_paths(proj)
    spans = load_spans(timeline, paths, args.film, args.fps, "videoItems")
    audio = load_spans(timeline, paths, args.film, args.fps, "audioItems")
    if not spans and not audio:
        raise SystemExit("No film clips found. Check --film, or that the film is a video asset outside the repo.")

    long_clips, runs, stats = _check_copyright_cuts(spans)
    skips = _check_short_forward_skips(spans)
    dups = _check_duplicate_clips(spans)
    rewinds = _check_rewinds(spans, _load_cuts(args.cuts) if args.cuts else None)
    a_long, a_runs, _ = _check_copyright_cuts(audio)
    a_skips = _check_short_forward_skips(audio)
    speeds = [s for s in spans if abs(s["speed"] - 1.0) > 1e-6]
    ok = not (long_clips or runs or skips or dups or a_long or a_runs or a_skips)
    films = sorted({s["source"] for s in spans + audio})

    if args.json:
        print(json.dumps({"pass": ok, "timeline": str(tl_path), "films": films, "clips": len(spans),
                          "film_audio_clips": len(audio), "stats": stats, "long_clips": long_clips,
                          "contiguous_runs": runs, "short_forward_skips": skips, "duplicates": dups,
                          "film_audio": {"long": a_long, "runs": a_runs, "short_forward_skips": a_skips},
                          "speed_changed": [s["id"] for s in speeds], "possible_rewinds": rewinds}, indent=2))
        return 0 if ok or args.report_only else 1

    by_id = {s["id"]: s for s in spans + audio}
    end = max((s["timeline_start"] + s["duration"] for s in spans), default=0.0)
    print(f"{tl_path.parent.parent.name} / {timeline.get('name', tl_path.stem)}")
    print(f"Film: {', '.join(films)}")
    print(f"{len(spans)} film clips to {end:.2f} s; {len(audio)} film-audio clips. Ceiling < {MAX_CLIP_S} s, forward skip >= 3.0 s.")
    durs = sorted(s["duration"] for s in spans)
    if durs:
        print(f"Clip length: min {durs[0]:.2f} s, median {durs[len(durs) // 2]:.2f} s, max {durs[-1]:.2f} s")
    for c in long_clips + a_long:
        s = by_id[c["id"]]
        print(f"  LONG  {c['id']:>5} at {_tc(s['timeline_start'])}: {max(c['src_duration_s'], c['timeline_duration_s']):.2f} s")
    for r in runs + a_runs:
        print(f"  RUN   {' '.join(r['ids'])}: {r['run_src_s']:.2f} s of near-continuous source")
    for k in skips + a_skips:
        print(f"  SKIP  {k['a_id']:>5} -> {k['b_id']:<5} at {_tc(by_id[k['b_id']]['timeline_start'])}: {k['skip_s']:.3f} s skipped")
    for d in dups:
        print(f"  DUP   {d.get('a_id')} / {d.get('b_id')}: {d['overlap_s']:.2f} s shown twice")
    for s in speeds:
        print(f"  SPEED {s['id']:>5} at {_tc(s['timeline_start'])}: {s['speed']:.2f}x")
    for r in rewinds:
        later = "" if r["clips_apart"] == 1 else f" ({r['clips_apart']} clips later)"
        print(f"  REWIND? {r['a_id']:>5} -> {r['b_id']:<5} at {_tc(r['b_timeline_s'])}: jumps back {r['back_s']:.2f} s in the source{later}")
    if audio:
        print(f"  NOTE  {len(audio)} film-audio clip(s) on the timeline: long-form recaps carry none (brand/long-form.md §7).")
    verdict = "PASS" if ok else ("REPORT" if args.report_only else "FAIL")
    print(f"{verdict}: {len(long_clips) + len(a_long)} long clip(s), {len(runs) + len(a_runs)} contiguous run(s), "
          f"{len(skips) + len(a_skips)} short forward skip(s), {len(dups)} reused interval(s)")
    return 0 if ok or args.report_only else 1


if __name__ == "__main__":
    raise SystemExit(main())
