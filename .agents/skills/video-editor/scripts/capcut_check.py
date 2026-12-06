"""Run check.py's copyright cut rules on a CapCut draft.

check.py audits our own timeline.json. When the final cut is edited in CapCut, run this on the
draft's draft_content.json to apply the same rules to what will actually ship:
clips < MAX_CLIP_S (2-second rule), forward same-source skips >= 3.0 s, no reused source intervals.
It also warns (without failing) about possible same-shot rewinds: a clip that jumps back into footage a
clip just before it showed, so the viewer sees the same shot twice. Give the film's shot cuts with
--cuts (e.g. the project's media/scene_cuts.json) to drop pairs that sit in different shots.

Usage: uv run python .agents/skills/video-editor/scripts/capcut_check.py <draft_content.json> [--json] [--cuts cuts.json]
Clip ids are cN = Nth clip of the movie track in timeline order, counted from 1.

Upscaled-export workflow (--baseline, --topaz): the old cut was exported from CapCut and upscaled
(e.g. Topaz) frame for frame. Fixes are made in the draft with clips from the film; afterwards,
clips the old cut already contained are swapped for the same frames of the upscaled export.
  --baseline <old draft_content.json>   snapshot of the draft the upscaled file was exported from
  --topaz <text>                        clips whose file path contains this text are upscaled-export clips
With both, upscaled-export clips are mapped back to film times through the baseline before the
rules run, and a swap list is printed: for each film clip still inside the old cut, the exact
in/out to take from the upscaled export instead.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import MAX_CLIP_S, _check_copyright_cuts, _check_duplicate_clips, _check_rewinds, _check_short_forward_skips, _load_cuts  # noqa: E402

_US = 1_000_000


def _video_tracks(node: Any, materials: dict[str, str], found: list[tuple[list[dict], dict[str, str]]]) -> None:
    """Collect video tracks at any nesting depth (compound clips keep theirs under materials.drafts)."""
    if isinstance(node, dict):
        mats = node.get("materials")
        if isinstance(mats, dict) and isinstance(mats.get("videos"), list):
            materials = {**materials, **{m["id"]: m.get("path", "") for m in mats["videos"] if "id" in m}}
        for t in node.get("tracks", []) if isinstance(node.get("tracks"), list) else []:
            if isinstance(t, dict) and t.get("type") == "video":
                found.append((t.get("segments", []), materials))
        for v in node.values():
            _video_tracks(v, materials, found)
    elif isinstance(node, list):
        for v in node:
            _video_tracks(v, materials, found)


def load_spans(draft_path: Path) -> list[dict[str, Any]]:
    """Spans for the video track with the most clips (the movie track), in timeline order."""
    found: list[tuple[list[dict], dict[str, str]]] = []
    _video_tracks(json.loads(draft_path.read_text(encoding="utf-8")), {}, found)
    if not found:
        raise SystemExit(f"No video tracks in {draft_path}")
    segments, materials = max(found, key=lambda f: len(f[0]))
    segments = sorted((s for s in segments if s.get("source_timerange")), key=lambda s: s["target_timerange"]["start"])
    spans = []
    for i, s in enumerate(segments, 1):
        src, tl = s["source_timerange"], s["target_timerange"]
        spans.append({
            "id": f"c{i}",
            "source": materials.get(s.get("material_id", ""), s.get("material_id", "")),
            "in": src["start"] / _US,
            "out": (src["start"] + src["duration"]) / _US,
            "duration": tl["duration"] / _US,
            "timeline_start": tl["start"] / _US,
            "speed": s.get("speed", 1.0),
        })
    return spans


def _map_to_film(span: dict[str, Any], base: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Split an upscaled-export clip (source times = old Short times) into film-time spans via the baseline cut."""
    out = []
    lo, hi = span["in"], span["out"]
    for b in base:
        b0, b1 = b["timeline_start"], b["timeline_start"] + b["duration"]
        a, z = max(lo, b0), min(hi, b1)
        if z - a > 1e-3:
            film_in = b["in"] + (a - b0) * b.get("speed", 1.0)
            out.append({**span, "source": b["source"], "in": film_in, "out": film_in + (z - a) * b.get("speed", 1.0),
                        "duration": (z - a) * (span["duration"] / max(hi - lo, 1e-9)), "via": b["id"]})
    return out


def _swap_list(spans: list[dict[str, Any]], base: list[dict[str, Any]], frame: float = 1 / 30) -> list[dict[str, Any]]:
    """For each film clip, where the same frames sit in the upscaled export (None if it is new footage)."""
    rows = []
    for s in spans:
        hit = None
        for b in base:
            if s["source"] == b["source"] and b["in"] - frame / 2 <= s["in"] and s["out"] <= b["out"] + frame / 2                     and abs(s.get("speed", 1.0) - 1.0) < 1e-6 and abs(b.get("speed", 1.0) - 1.0) < 1e-6:
                t0 = b["timeline_start"] + (s["in"] - b["in"])
                hit = {"from_old": b["id"], "topaz_in": round(t0, 3), "topaz_out": round(t0 + (s["out"] - s["in"]), 3)}
                break
        rows.append({"id": s["id"], "timeline_start": round(s["timeline_start"], 3), **(hit or {"from_old": None})})
    return rows


def _tc(t: float) -> str:
    return f"{int(t // 60)}:{t % 60:05.2f}"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("draft", type=Path, help="Path to a CapCut draft_content.json")
    ap.add_argument("--json", action="store_true", help="Print the full result as JSON")
    ap.add_argument("--baseline", type=Path, help="Snapshot of the draft the upscaled export was made from")
    ap.add_argument("--topaz", help="Text in the upscaled export's file path (e.g. Topaz_iris3)")
    ap.add_argument("--cuts", type=Path, help="Film shot-cut times (JSON {\"cuts\": [...]} or text), to sharpen the rewind warning")
    args = ap.parse_args()

    spans = load_spans(args.draft)
    swaps: list[dict[str, Any]] = []
    if args.baseline:
        base = load_spans(args.baseline)
        is_up = (lambda sp: bool(args.topaz) and args.topaz.lower() in sp["source"].lower())
        film_spans = [sp for sp in spans if not is_up(sp)]
        swaps = _swap_list(film_spans, base)
        mapped = []
        for sp in spans:
            mapped.extend(_map_to_film(sp, base) if is_up(sp) else [sp])
        spans = mapped
    by_id = {s["id"]: s for s in spans}
    long_clips, runs, stats = _check_copyright_cuts(spans)
    skips = _check_short_forward_skips(spans)
    dups = _check_duplicate_clips(spans)
    rewinds = _check_rewinds(spans, _load_cuts(args.cuts) if args.cuts else None)  # warning only
    ok = not (long_clips or runs or skips or dups)

    if args.json:
        print(json.dumps({"pass": ok, "clips": len(spans), "stats": stats, "long_clips": long_clips,
                          "contiguous_runs": runs, "short_forward_skips": skips, "duplicates": dups,
                          "possible_rewinds": rewinds, "topaz_swaps": swaps}, indent=2))
        return 0 if ok else 1

    end = spans[-1]["timeline_start"] + spans[-1]["duration"] if spans else 0.0
    print(f"{len(spans)} clips, {end:.2f} s. Ceiling < {MAX_CLIP_S} s, forward skip >= 3.0 s.")
    for c in long_clips:
        s = by_id[c["id"]]
        print(f"  LONG  {c['id']:>5} at {_tc(s['timeline_start'])}: {max(c['src_duration_s'], c['timeline_duration_s']):.2f} s")
    for k in skips:
        print(f"  SKIP  {k['a_id']:>5} -> {k['b_id']:<5} at {_tc(by_id[k['b_id']]['timeline_start'])}: {k['skip_s']:.3f} s skipped")
    for d in dups:
        print(f"  DUP   {d.get('a_id')} / {d.get('b_id')}")
    for r in rewinds:
        later = "" if r["clips_apart"] == 1 else f" ({r['clips_apart']} clips later)"
        print(f"  REWIND? {r['a_id']:>5} -> {r['b_id']:<5} at {_tc(r['b_timeline_s'])}: jumps back {r['back_s']:.2f} s in the source{later}")
    if rewinds:
        print(f"  {len(rewinds)} possible rewind(s): if both clips are the same shot, the viewer sees it twice. "
              f"Warning only; {'shot cuts checked' if args.cuts else 'add --cuts to drop pairs in different shots'}.")
    if swaps:
        keep = [w for w in swaps if w["from_old"]]
        print(f"Swap list: {len(keep)} film clip(s) can come from the upscaled export, {len(swaps) - len(keep)} stay on the film:")
        for w in swaps:
            if w["from_old"]:
                print(f"  {w['id']:>5} at {_tc(w['timeline_start'])}: upscaled export {_tc(w['topaz_in'])}-{_tc(w['topaz_out'])} (old {w['from_old']})")
            else:
                print(f"  {w['id']:>5} at {_tc(w['timeline_start'])}: new footage, keep from the film")
    print(f"{'PASS' if ok else 'FAIL'}: {len(long_clips)} long clip(s), {len(runs)} contiguous run(s), "
          f"{len(skips)} short forward skip(s), {len(dups)} reused interval(s)")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
