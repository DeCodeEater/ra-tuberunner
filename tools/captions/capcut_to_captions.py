"""Extract caption timings from a CapCut draft into props for the wipe-captions renderer.

Usage (from the repo root):
    uv run python tools/captions/capcut_to_captions.py <draft_content.json> --out <captions.json> [--overrides <overrides.json>]

Copy draft_content.json out of the draft folder first if CapCut is open; this script only reads it.

The caption start/end times come from the CapCut text segments, which are what CapCut shows
against the narration. CapCut's per-word timings are kept only as the rhythm inside a caption:
they are stored relative to the caption's original start, and CapCut does not update them when
it splits or trims a caption, so they can run past the caption end or belong to a sibling caption.
Each caption is checked and, where needed, re-based, scaled, or replaced by an even split.

overrides.json (optional) lists project fixes, matched by caption text and approximate start:
    {"drop":    [{"text": "I'M FROM VIRGINIA", "near": 52.4, "why": "film dialogue"}],
     "replace": [{"text": "PACKED WITH EGGS RIGHT BEFORE HIS EYES", "near": 26.5, "with": "PACKED WITH EGGS"}]}
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

US = 1_000_000


def norm(s: str) -> str:
    return re.sub(r"[^a-z0-9%]", "", s.lower())


def match_rule(rules: list[dict], text: str, start: float) -> dict | None:
    for r in rules:
        if norm(r["text"]) == norm(text) and abs(start - float(r.get("near", start))) <= 1.0:
            r["_used"] = r.get("_used", 0) + 1
            return r
    return None


def even_words(tokens: list[str], dur: float) -> list[tuple[float, float]]:
    """Split 90% of the caption across tokens by character count."""
    weights = [max(1, len(t)) for t in tokens]
    total, span, t, out = sum(weights), 0.9 * dur, 0.0, []
    for w in weights:
        d = span * w / total
        out.append((t, t + d))
        t += d
    return out


def word_times(tokens: list[str], cc_words: list[tuple[str, float, float]], dur: float) -> tuple[list[tuple[float, float]], str]:
    """Relative (start, end) per display token, and how they were obtained."""
    names = [norm(w[0]) for w in cc_words]
    want = [norm(t) for t in tokens]
    n = len(want)
    sl = None
    if names == want:
        sl = (0, n)
    else:  # the caption's words as a contiguous run inside CapCut's (stale) list
        for i in range(len(names) - n + 1):
            if names[i : i + n] == want:
                sl = (i, i + n)
                break
    if sl is None or n == 0:
        return even_words(tokens, dur), "even (words did not match the text)"
    run = cc_words[sl[0] : sl[1]]
    base = run[0][1] if sl[0] > 0 else 0.0
    times = [(s - base, e - base) for _, s, e in run]
    how = "capcut" if sl[0] == 0 else "capcut (re-based)"
    last = max(e for _, e in times)
    if last > dur:
        if last > 1.6 * dur:
            return even_words(tokens, dur), "even (word timings far past the caption end)"
        k = dur / last
        times = [(s * k, e * k) for s, e in times]
        how += f", scaled x{k:.2f}"
    return times, how


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("draft", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--overrides", type=Path)
    ap.add_argument("--all-text", action="store_true", help="include text clips that are not auto-captions")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()

    d = json.loads(a.draft.read_text(encoding="utf-8"))
    ov = json.loads(a.overrides.read_text(encoding="utf-8")) if a.overrides else {}
    drops, repls = ov.get("drop", []), ov.get("replace", [])
    texts = {m["id"]: m for m in d["materials"].get("texts", [])}
    canvas = d.get("canvas_config", {})

    segs = []
    for tr in d["tracks"]:
        if tr.get("type") != "text":
            continue
        for s in tr["segments"]:
            m = texts.get(s["material_id"])
            if m is None or (m.get("type") != "subtitle" and not a.all_text):
                continue
            segs.append((s, m))
    segs.sort(key=lambda sm: sm[0]["target_timerange"]["start"])

    captions, log = [], []
    for s, m in segs:
        start = s["target_timerange"]["start"] / US
        dur = s["target_timerange"]["duration"] / US
        try:
            text = json.loads(m["content"])["text"]
        except (KeyError, ValueError):
            text = m.get("recognize_text", "")
        text = " ".join(text.upper().split())
        if not text:
            continue
        if r := match_rule(drops, text, start):
            log.append(f"{start:7.2f}  DROP     {text}   ({r.get('why', '')})")
            continue
        if r := match_rule(repls, text, start):
            log.append(f"{start:7.2f}  REPLACE  {text}  ->  {r['with']}   ({r.get('why', '')})")
            text = " ".join(r["with"].upper().split())
        w = m.get("words") or {}
        cc = [(t, a_ / 1000, b / 1000) for t, a_, b in zip(w.get("text", []), w.get("start_time", []), w.get("end_time", [])) if t.strip()]
        tokens = text.split(" ")
        times, how = word_times(tokens, cc, dur)
        if how != "capcut" and not how.startswith("capcut, scaled"):
            log.append(f"{start:7.2f}  TIMING   {text}   [{how}]")
        elif a.verbose:
            log.append(f"{start:7.2f}  ok       {text}   [{how}]")
        captions.append(
            {
                "start": round(start, 4),
                "end": round(start + dur, 4),
                "text": text,
                "words": [{"text": t, "start": round(start + s_, 4), "end": round(start + e_, 4)} for t, (s_, e_) in zip(tokens, times)],
            }
        )

    for prev, cur in zip(captions, captions[1:]):  # never overlap
        if prev["end"] > cur["start"]:
            prev["end"] = cur["start"]

    unused = [r for r in drops + repls if not r.get("_used")]
    out = {
        "width": int(canvas.get("width") or 1080),
        "height": int(canvas.get("height") or 1080),
        "fps": float(d.get("fps") or 30),
        "duration": round(d["duration"] / US, 4),
        "source": {
            "draft": str(a.draft),
            "draft_modified": datetime.fromtimestamp(a.draft.stat().st_mtime, timezone.utc).isoformat(timespec="seconds"),
            "extracted": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        },
        "captions": captions,
    }
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    print("\n".join(log))
    print(f"{len(captions)} captions written to {a.out} ({len(segs)} in the draft)")
    for r in unused:
        print(f"WARNING: override not matched (draft changed?): {r}", file=sys.stderr)
    return 1 if unused else 0


if __name__ == "__main__":
    raise SystemExit(main())
