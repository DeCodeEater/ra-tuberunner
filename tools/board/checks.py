"""Checks that run before anyone watches: is each picture on its words, is the cut within the copyright rules, is anything missing.

  uv run python tools/board/checks.py [project folder]                        the cut sheet (cut.json)
  uv run python tools/board/checks.py [project folder] --chatcut <projectId>  what is really in ChatCut, against the cut sheet
      [--timeline <id>]

Each finding has a level: "fix" (wrong, don't ship it) or "look" (worth a glance).
Exits 1 if anything needs fixing.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".agents" / "skills" / "video-editor" / "scripts"))
import chatcut_check as cc  # noqa: E402
import cutsheet as cs  # noqa: E402
from check import MAX_CLIP_S, _check_copyright_cuts, _check_duplicate_clips  # noqa: E402

FLASH_S = 0.35  # a sliver of the neighbouring film shot shorter than this looks like a mistake
SLID_FRAMES = 3  # placed this far from its planned spot, a shot has moved
SILENT_DB = -50.0
Problem = dict[str, Any]


def _problem(level: str, kind: str, clips: list[str], text: str, at: float) -> Problem:
    return dict(level=level, kind=kind, clips=clips, text=text, at=round(at, 2))


def _names(text: str, characters: list[str]) -> set[str]:
    """Characters named in a text. "Marcus's house" doesn't count: the picture is the house."""
    t = cs.plain(text)
    return {n for n in characters if re.search(rf"\b{re.escape(cs.plain(n))}\b(?!'s)", t)}


def _copyright(spans: list[dict[str, Any]], approved: list[dict[str, Any]] | None = None) -> list[Problem]:
    at = {s["id"]: s["timeline_start"] for s in spans}
    long_clips, runs, _ = _check_copyright_cuts(spans)
    long_clips = cc.drop_approved(long_clips, spans, approved or [])
    out = [_problem("fix", "copyright", [c["id"]], f"Runs {max(c['src_duration_s'], c['timeline_duration_s']):.1f} s without a cut; the limit is under {MAX_CLIP_S:g} s.", at[c["id"]]) for c in long_clips]
    out += [_problem("fix", "copyright", r["ids"], f"These {len(r['ids'])} shots read as one {r['run_src_s']:.1f} s piece of the film.", at[r["ids"][0]]) for r in runs]
    out += [_problem("look", "repeat", [d["a_id"], d["b_id"]], f"The same {d['overlap_s']:.1f} s of footage also plays {'a moment earlier' if at[d['b_id']] - at[d['a_id']] < 5 else 'at ' + cs.clock(at[d['a_id']])}.", at[d["b_id"]]) for d in _check_duplicate_clips(spans)]
    return out


def check_cut(cut: cs.Cut, film: cs.Film, approved: list[dict[str, Any]] | None = None) -> list[Problem]:
    fps, out = cut["fps"], []
    clips = sorted(cut["clips"], key=lambda c: c["f"])
    slot = {l["id"]: (l["f"], l["to"]) for l in cut["lines"]}

    # sync: every shot inside its own line, and no holes
    for c in clips:
        a, b = slot[c["line"]]
        over = max(a - c["f"], c["f"] + c["n"] - b)
        if over > 1:
            out.append(_problem("fix", "sync", [c["id"]], f"Plays {over / fps:.1f} s outside the line it belongs to.", c["f"] / fps))
    t = 0
    spans = sorted([(c["f"], c["n"], c["id"]) for c in clips] + [(k["f"], k["n"], None) for k in cut.get("cards", [])])
    last = None
    for f, n, id in [*spans, (cut["end"], 0, None)]:
        if f - t > 1:
            out.append(_problem("fix", "gap", [x for x in (last or id,) if x], f"{(f - t) / fps:.1f} s of black {'after' if last else 'before'} this shot.", t / fps))
        elif t - f > 1:
            out.append(_problem("fix", "sync", [x for x in (last, id) if x], f"Two shots overlap by {(t - f) / fps:.1f} s.", f / fps))
        t, last = max(t, f + n), id

    out += _copyright([dict(id=c["id"], source="film", **{"in": c["src"], "out": c["src"] + c["n"] / fps}, duration=c["n"] / fps, timeline_start=c["f"] / fps) for c in clips],
                      approved)

    for c in clips:
        d, at = c["n"] / fps, c["f"] / fps
        if c["n"] < cs.MIN_FRAMES:
            out.append(_problem("look", "short", [c["id"]], f"Only {d:.1f} s long: too short to read.", at))
        if film.shots[film.at(c["src"] + d / 2)][2] < cs.DARK_LUMA:
            out.append(_problem("look", "dark", [c["id"]], "Very dark footage.", at))
        for k in range(film.at(c["src"]) + 1, film.at(c["src"] + d) + 1):
            edge = film.starts[k] - c["src"]
            if 0.03 < min(edge, d - edge) < FLASH_S:
                out.append(_problem("look", "flash", [c["id"]], f"A flash of another film shot at the {'start' if edge < d / 2 else 'end'} ({min(edge, d - edge):.1f} s).", at))

    # people: a line that names someone should show them, or someone else it names
    cast = cut.get("characters", [])
    for l in cut["lines"]:
        row, want = cs.in_line(cut, l["id"]), _names(l["text"], cast)
        if want and row and all(c.get("what") for c in row) and not any(_names(c["what"], cast) & want or _possessive(c["what"], want) for c in row):
            out.append(_problem("look", "person", [c["id"] for c in row], f"The line names {' and '.join(sorted(want))}, but no shot here is logged as showing {'them' if len(want) > 1 else 'that person'}.", l["f"] / fps))
    return sorted(out, key=lambda p: ({"fix": 0, "look": 1}[p["level"]], p["at"]))


def _possessive(text: str, names: set[str]) -> bool:
    return any(re.search(rf"\b{re.escape(cs.plain(n))}'s\b", cs.plain(text)) for n in names)


# ---- the ChatCut timeline against the cut sheet ----

def _level(item: dict[str, Any]) -> float:
    return float((item.get("volume") or {}).get("level", 0.0))


def _paths(proj: Path, kind: str) -> dict[str, str]:
    out = {}
    for f in (proj / "assets" / kind).glob("*.json"):
        rec = json.loads(f.read_text(encoding="utf-8"))
        out[rec.get("id", f.stem)] = rec.get("path", "")
    return out


def match_shots(clips: list[cs.Clip], spans: list[dict[str, Any]], fps: float) -> list[tuple[dict[str, Any], cs.Clip | None]]:
    """Each placed film clip with the planned shot it shows, or None for footage that was added in ChatCut.

    The closest pairs are settled first, so footage used twice can't take its neighbour's place.
    """
    options = []
    for i, s in enumerate(spans):
        for c in clips:
            both = min(s["out"], c["src"] + c["n"] / fps) - max(s["in"], c["src"])
            far = abs(s["timeline_start"] - c["f"] / fps)
            if both > 0.15 and far < 20:
                options.append((round(abs(s["in"] - c["src"]), 1), -round(both, 1), far, i, c["id"]))
    found: dict[int, str] = {}
    for *_, i, id in sorted(options):
        if i not in found and id not in found.values():
            found[i] = id
    by_id = {c["id"]: c for c in clips}
    return [(s, by_id.get(found.get(i, ""))) for i, s in enumerate(spans)]


def check_chatcut(cut: cs.Cut, proj: Path, timeline: dict[str, Any], approved: list[dict[str, Any]] | None = None) -> tuple[list[Problem], dict[str, Any]]:
    fps, out = cut["fps"], []
    tc = lambda f: cs.clock(f / fps)
    tracks = {t["id"]: t for t in timeline.get("tracks", [])}
    heard = lambda i: not tracks.get(i.get("trackId"), {}).get("muted") and not i.get("muted") and _level(i) > SILENT_DB
    video, audio = cc.asset_paths(proj), _paths(proj, "audio")
    film_key = Path(cut["film"]["path"]).name

    # the voice: every line present, audible and where the cut sheet has it
    voice: dict[str, list[dict[str, Any]]] = {}
    for i in timeline.get("audioItems", []):
        voice.setdefault(Path(audio.get(i["assetId"], "").replace("\\", "/")).stem, []).append(i)
    moved = {}
    for l in cut["lines"]:
        items = voice.get(l["id"])
        if not items:
            out.append(_problem("fix", "voice", [], f"The voice for line {l['id']} is missing.", l["f"] / fps))
            continue
        moved[l["id"]] = min(i["startFrame"] for i in items) - l["voice"][0]
        if abs(moved[l["id"]]) >= SLID_FRAMES:
            out.append(_problem("look", "voice", [], f"The voice for line {l['id']} moved {abs(moved[l['id']]) / fps:.1f} s {'later' if moved[l['id']] > 0 else 'earlier'}.", l["f"] / fps))
        if not any(heard(i) for i in items):
            out.append(_problem("fix", "voice", [], f"The voice for line {l['id']} is muted.", l["f"] / fps))

    # the picture: which planned shot each placed clip is, and how far it sits from its words
    spans = [s for s in cc.load_spans(timeline, video, film_key, fps, "videoItems")]
    shown = {i["id"] for i in timeline.get("videoItems", []) if not tracks.get(i.get("trackId"), {}).get("hidden")}
    spans = [s for s in spans if s["item_id"] in shown]
    pairs = match_shots(cut["clips"], spans, fps)
    rows = [(s, c, round(s["timeline_start"] * fps) - c["f"] - moved.get(c["line"], 0)) for s, c in pairs if c]
    new = len(pairs) - len(rows)
    slot = {l["id"]: (l["f"] + moved.get(l["id"], 0), l["to"] + moved.get(l["id"], 0)) for l in cut["lines"]}
    total = on = wrong = 0
    for s, c, _ in rows:
        a, n = round(s["timeline_start"] * fps), round(s["duration"] * fps)
        own = max(0, min(a + n, slot[c["line"]][1]) - max(a, slot[c["line"]][0]))
        total, on, wrong = total + n, on + own, wrong + (own < n / 2)
    run: list[Any] = []
    def flush() -> None:
        if run:
            off = sorted(r[2] for r in run)[len(run) // 2] / fps
            a, b = run[0][0]["timeline_start"], run[-1][0]["timeline_start"] + run[-1][0]["duration"]
            out.append(_problem("fix", "slid", [r[1]["id"] for r in run], f"From {cs.clock(a)} to {cs.clock(b)} the picture runs {abs(off):.1f} s {'late' if off > 0 else 'early'} ({len(run)} shot{'s' if len(run) > 1 else ''}).", a))
        run.clear()
    for r in rows:
        if abs(r[2]) < SLID_FRAMES:
            flush()
            continue
        if run and (r[2] > 0) != (run[-1][2] > 0) or run and abs(r[2] - run[-1][2]) > fps / 2:
            flush()
        run.append(r)
    flush()

    # sound from the film itself, and holes in the picture
    for i in timeline.get("audioItems", []):
        if cc.is_film(video.get(i["assetId"], ""), film_key) and heard(i):
            out.append(_problem("fix", "film sound", [], f"{i['durationFrames'] / fps:.1f} s of the film's own sound is playing.", i["startFrame"] / fps))
    t = 0
    pictures = [i for k in ("videoItems", "imageItems", "gifItems") for i in timeline.get(k, []) if not tracks.get(i.get("trackId"), {}).get("hidden")]
    mark = {i["id"] for i in pictures if i["durationFrames"] > 0.5 * cut["end"]}  # a watermark spans the video; it isn't picture
    for f, n in sorted((i["startFrame"], i["durationFrames"]) for i in pictures if i["id"] not in mark):
        if f - t > 1:
            out.append(_problem("fix", "gap", [], f"{(f - t) / fps:.1f} s of black.", t / fps))
        t = max(t, f + n)
    out += _copyright(spans, approved)
    facts = dict(shots=len(spans), matched=len(rows), new=new, on_words=on / total if total else 0.0, wrong_line=wrong, lines=len(moved))
    return sorted(out, key=lambda p: ({"fix": 0, "look": 1}[p["level"]], p["at"])), facts


def report(problems: list[Problem], title: str) -> int:
    head = {"fix": "Needs fixing", "look": "Worth a look"}
    print(title)
    for level in head:
        rows = [p for p in problems if p["level"] == level]
        if not rows:
            continue
        print(f"\n{head[level]}: {len(rows)}")
        kinds = {k: [p for p in rows if p["kind"] == k] for k in dict.fromkeys(p["kind"] for p in rows)}
        for ps in kinds.values():
            for p in ps:
                print(f"  {cs.clock(p['at']):>6}  {p['text']}")
    bad = sum(p["level"] == "fix" for p in problems)
    print(f"\n{'FIX FIRST' if bad else 'PASS'}: {bad} to fix, {sum(p['level'] == 'look' for p in problems)} worth a look.")
    return 1 if bad else 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("project", nargs="?", type=Path, help="Project folder with a cut.json (default: the one changed last)")
    ap.add_argument("--chatcut", help="ChatCut project id or folder to check against the cut sheet")
    ap.add_argument("--timeline", help="Timeline id (or its start) when the ChatCut project has several")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if args.project:
        root = args.project.resolve()
    else:
        from board import projects
        root = next(iter(projects()), None)
        if root is None:
            raise SystemExit("No project has a cut.json yet.")
    cut = json.loads((root / "cut.json").read_text(encoding="utf-8"))
    approved = cc.load_approved(root / "approved_clips.json")
    if not args.chatcut:
        return report(check_cut(cut, cs.Film.load(root, cut), approved), f"{cut['title']}: {len(cut['clips'])} shots over {len(cut['lines'])} lines")
    proj, tl = cc.resolve(args.chatcut, args.timeline)
    problems, facts = check_chatcut(cut, proj, json.loads(tl.read_text(encoding="utf-8")), approved)
    return report(problems, f"{cut['title']} in ChatCut: {facts['shots']} film shots, {facts['new']} of them added there. "
                            f"{facts['on_words']:.0%} of the picture plays over its own line; {facts['wrong_line']} shots sit on the wrong line.")


if __name__ == "__main__":
    raise SystemExit(main())
