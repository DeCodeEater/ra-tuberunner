"""Cut list for The Intouchables long-form (script v1), checked against the copyright cutting rules.

Run from the repo root:
    uv run python niches/movie-recaps/channels/ra-movie-recaps/projects/long/the-intouchables/build_timeline.py [--write]

How it works
- Narration: the 133 Fish WAVs in media/vo/ are laid end to end with brand pauses (0.5 s, 0.85 s after commentary
  beats and before chapter cards). Chapter cards play with no narration over them (user, 2026-12-09). Each line's footage slot runs from its first word to the next line's first word,
  so every cut lands on a sentence start.
- Footage: each line's slot is filled with 1.0-1.9 s clips (about 1.35 s in the hook, 1.6 s after) taken ONLY from
  Gemini's shot picks for that line (media/shot_picks.tsv, brief GEMINI_SHOT_MATCH.md): moments Gemini watched and
  judged to show what the line says (`match`), or the same scene (`close`). Never by film position (CHANNEL.md
  long-form step 5). A beam search picks clips under the hard rules and ranks the legal options by: match before
  close, the picks' order (so the shots follow the line), brightness and trailer exposure. A line it can't fill is
  reported as a FAIL; nothing is widened into other footage. PICK_MOVES, PICK_ADD and SHARE below are the hand fixes.
- Hard rules (copyright-core + COPYRIGHT_SAFETY Gate 2): every clip < 2.0 s; consecutive forward clips skip >= 3.0 s;
  no footage used twice; no clip crosses a shot cut; no jump back inside the same shot (user, 2026-12-05); no run of
  more than 6 forward clips (G2.3); never two trailer shots in a row (G2.6); never logos, title or credit frames (G2.7).
- Shot data: media/shotmap/shots.csv (cuts + per-shot luma, see research/2026-12-09-intouchables-edit/).
  Trailer shots: Gemini's per-shot matches in media/trailers/*_matches.json, mapped onto those shots.

Gemini re-watches the rows that changed; fixes go into the picks file or PINS below (a pinned clip is placed first and
the search fills around it).
"""
from __future__ import annotations

import argparse
import bisect
import csv
import json
import math
import re
import statistics
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
sys.path.insert(0, str(REPO / ".agents/skills/video-editor/scripts"))
from check import (  # noqa: E402
    MAX_CLIP_S, _check_copyright_cuts, _check_duplicate_clips, _check_rewinds, _check_short_forward_skips,
)

SRC = r"D:\Movies\Movies\The Intouchables 2011 1080p 10bit BluRay x265 HEVC Hindi.mkv"  # 1920x1040, 24 fps
SRC_FPS, FPS = 24, 30
CAP, MIN_CLIP, SKIP = 1.90, 1.00, 3.05  # G2.1 B-roll 1.0-1.9 s; forward skips planned with 0.05 s margin
SINGLE_MAX = 1.97  # a lone clip may run to 1.96 s (copyright ceiling 2.0) rather than split into a sub-1.0 s pair
HOOK_END, HOOK_T, BODY_T = 75.0, 1.35, 1.60  # brand §5: hook 40-48 cuts/min, body 35-39
MAX_RUN = 6  # G2.3: no more than 6 consecutive clips with rising source times
LEAD_IN, GAP, GAP_BIG = 0.40, 0.50, 0.85  # brand §7 pauses; nothing reaches 1.0 s of silence
CARD, END_CARD, CTA_AT = 2.5, 10.0, 0.8  # chapter card length; end card; CTA starts 0.8 s into the end card
EDGE_IN, EDGE_OUT = 0.12, 0.06  # keep clear of the frames around a shot cut
FORBID = [(0.0, 26.0), (315.0, 462.0), (6455.0, 1e9)]  # WATCH.md §1.1: logos, opening credits, title, epilogue text, end credits
LUMA_MIN, LUMA_MIN_DARK, LUMA_GOOD = 30.0, 18.0, 60.0  # 8-bit shot mean luma (avoid-dark-footage memory)
BEAM, PER_STATE = 40, 24

# Film ranges for lines whose SCRIPT.md range isn't numeric, plus any range widened by hand.
WINDOWS: dict[str, list[tuple[float, float]]] = {
    # True-story epilogue: no archival footage (6455-6503 has text overlays). Shots of the two men that echo each fact.
    "f08": [(4941.0, 5060.0), (2790.0, 2845.0)],  # paragliding, and Philippe's own account of the accident
    "f09": [(3621.0, 3770.0), (2756.0, 2790.0)],  # walks in the snow, the all-night café
    "f10": [(6100.0, 6210.0), (6386.0, 6454.0)],  # dawn by the sea, Eléonore at the restaurant
    "f11": [(6394.0, 6454.0), (3621.0, 3770.0), (1878.0, 1891.0)],  # the window goodbye, the walks, the first drive
    "e26": [(6030.0, 6075.0), (30.0, 290.0)],  # the chase, plus the credit-free part of the opening flash-forward
    "e27": [(6030.0, 6100.0), (30.0, 290.0)],
}
# Picks moved between rows: (from row, pick start, to row, why). Gemini's file stays as delivered.
PICK_MOVES: list[tuple[str, float, str, str]] = [
    ("n39", 2917.8, "n40", "Driss looking Philippe in the eye: n40's line (n40 had no picks left)"),
    ("n39", 2920.0, "n40", "Driss denying he took the egg, subtitle 2920.5 'I didn't do it.': n40's line"),
    ("l09", 3511.3, "l10", "hands putting the old photo in the envelope: l10 'mail it herself' (l10 had none)"),
    ("l09", 3514.0, "l10", "hands sealing the envelope: l10"),
    ("l09", 3523.8, "l10", "Yvonne's hands putting the photo away: l10 'throw the other picture away'"),
]
# Picks Claude added: (row, start, end, fit, what). Gemini re-watches these.
PICK_ADD: list[tuple[str, float, float, str, str]] = [
    # n40's two picks share shot #618, too short for two clips 3 s apart: #619 is its second shot.
    ("n40", 2922.4, 2925.2, "close", "shot #619, last café shot, Driss plays dumb (subtitle 2923 'What kind of egg is that?')"),
]
# Rows that may also use the unused picks of other rows in the same scene, as `close`.
SHARE: dict[str, list[str]] = {
    "n41": ["n35", "n36", "n37", "n38", "n39", "n40"],  # the café scene ends at 2925 s; the school pickup follows
}
# Hand-placed clips (row, source in, length or None, note).
PINS: list[tuple[str, float, float | None, str]] = []


# --------------------------------------------------------------------------------------------- inputs
def parse_script() -> list[dict]:
    rows, chapter = [], None
    for line in (HERE / "SCRIPT.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^`\[CHAPTER CARD: ([IVX]+) — ([^(]+)\(", line)
        if m:
            chapter = (m.group(1), m.group(2).strip())
            continue
        r = re.match(r"^\| (h\d+|n\d+b?|l\d+|e\d+|f\d+) \|(.+?)\|(.+?)\|(.*?)\|", line)
        if not r:
            continue
        rid, film, cue = r.group(1), r.group(3).strip(), r.group(4).strip()
        wins = WINDOWS.get(rid) or [(float(a), float(b)) for a, b in re.findall(r"(\d+)–(\d+)", film)]
        if not wins:
            raise SystemExit(f"{rid}: no film range ({film!r}); add it to WINDOWS")
        rows.append({"id": rid, "text": re.sub(r"\[TAG: ([^\]]+)\]", r"\1", r.group(2).strip()), "wins": wins,
                     "dark": "dark" in cue, "commentary": "**C" in cue, "chapter": chapter})
        chapter = None
    return rows


def load_picks() -> dict[str, list[dict]]:
    picks: dict[str, list[dict]] = {}
    with open(HERE / "media/shot_picks.tsv", encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            p = line.rstrip("\n").split("\t") + ["", ""]
            picks.setdefault(p[0], [])
            if p[3] != "none":
                picks[p[0]].append({"a": float(p[1]), "b": float(p[2]), "fit": p[3], "what": p[4], "face": p[5],
                                    "src": p[0]})
    for src, at, dst, _why in PICK_MOVES:
        hit = [q for q in picks[src] if abs(q["a"] - at) < 0.05]
        if len(hit) != 1:
            raise SystemExit(f"PICK_MOVES: no single {src} pick at {at}")
        picks[src].remove(hit[0])
        picks.setdefault(dst, []).append(dict(hit[0], src=f"{src}>{dst}"))
    for rid, a, b, fit, what in PICK_ADD:
        picks.setdefault(rid, []).append({"a": a, "b": b, "fit": fit, "what": what, "face": "", "src": "claude"})
    for v in picks.values():
        v.sort(key=lambda q: q["a"])
    return picks


def wav_dur(p: Path) -> float:
    with wave.open(str(p)) as f:
        return f.getnframes() / f.getframerate()


def load_shots() -> list[dict]:
    with open(HERE / "media/shotmap/shots.csv", encoding="utf-8") as f:
        return [{"i": i, "start": float(r["start"]), "end": float(r["end"]), "luma": float(r["mean_luma"]),
                 "min": float(r["min_luma"]), "trailer": False} for i, r in enumerate(csv.DictReader(f))]


def mark_trailers(shots: list[dict]) -> list[float]:
    """Mark every film shot that contains a trailer shot's matched mid-frame (Gemini's 1 fps matches)."""
    starts, hits = [s["start"] for s in shots], []
    for p in sorted((HERE / "media/trailers").glob("*_matches.json")):
        for t in json.loads(p.read_text(encoding="utf-8")):
            if t.get("is_black") or t.get("mean_luma", 99) < 15 or "film_t1" not in t:
                continue
            ft = float(t["film_t1"])
            half = (float(t["t_end"]) - float(t["t_start"])) / 2
            for x in (ft - half, ft, ft + half):  # 1 fps match: cover the shot's span around the matched frame
                k = bisect.bisect_right(starts, x) - 1
                if 0 <= k < len(shots):
                    shots[k]["trailer"] = True
            hits.append(ft)
    return hits


def forbidden(a: float, b: float) -> bool:
    return any(min(b, y) - max(a, x) > 0 for x, y in FORBID)


def snap_tl(t: float) -> float:
    return round(round(t * FPS) / FPS, 4)


def snap_src(t: float) -> float:
    return round(math.ceil(t * SRC_FPS - 1e-6) / SRC_FPS, 4)


# --------------------------------------------------------------------------------------------- layout
def layout(rows: list[dict]) -> dict:
    t = LEAD_IN
    for i, r in enumerate(rows):
        r["dur"] = wav_dur(HERE / f"media/vo/{r['id']}.wav")
        if r["chapter"]:
            # No narration over a chapter card (user, 2026-12-09): the card plays alone, its line starts as it ends.
            r["card_at"] = snap_tl(t)  # on the frame grid, so the line starts exactly on the card's last frame
            t = r["card_at"] + CARD
        r["at"] = round(t, 4)
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        t += r["dur"] + (GAP_BIG if (r["commentary"] or nxt is None or (nxt and nxt["chapter"])) else GAP)
    end_t = snap_tl(t)
    cards = [{"id": f"card_{r['chapter'][0]}", "kind": "chapter", "numeral": r["chapter"][0], "title": r["chapter"][1],
              "start": snap_tl(r["card_at"]), "end": snap_tl(r["card_at"] + CARD)} for r in rows if r["chapter"]]
    for i, r in enumerate(rows):
        s0 = 0.0 if i == 0 else r["at"]
        nxt = rows[i + 1] if i + 1 < len(rows) else None
        s1 = (nxt.get("card_at", nxt["at"])) if nxt else end_t
        r["slot"] = (snap_tl(s0), snap_tl(s1))
    cta = wav_dur(HERE / "media/vo/cta.wav")
    return {"end_t": end_t, "total": round(end_t + END_CARD, 4), "cards": cards,
            "cta": {"id": "cta", "at": round(end_t + CTA_AT, 4), "dur": cta}}


# --------------------------------------------------------------------------------------------- search
def overlaps(a: float, b: float, used: list[tuple[float, float]]) -> bool:
    k = bisect.bisect_left(used, (a, a))
    for j in (k - 1, k, k + 1):
        if 0 <= j < len(used) and min(b, used[j][1]) - max(a, used[j][0]) > 1e-3:
            return True
    return False


def row_candidates(row: dict, shots: list[dict], picks: dict[str, list[dict]]) -> list[dict]:
    """The row's own picks (with their position in the row's pick order), then any SHARE rows' picks as `close`."""
    starts = [s["start"] for s in shots]
    own = picks.get(row["id"], [])
    pool = [(q, (k + 0.5) / len(own)) for k, q in enumerate(own)]
    pool += [(dict(q, fit="close", src=f"{r2}>{row['id']}"), None) for r2 in SHARE.get(row["id"], [])
             for q in picks.get(r2, [])]
    out = []
    for q, pos in pool:
        s = shots[bisect.bisect_right(starts, (q["a"] + q["b"]) / 2) - 1]
        u0, u1 = max(q["a"], s["start"] + EDGE_IN), min(q["b"], s["end"] - EDGE_OUT)
        if u1 - u0 < MIN_CLIP or s["luma"] < LUMA_MIN_DARK or forbidden(u0, u1):
            continue
        out.append({"shot": s, "u0": u0, "u1": u1, "pick": q, "pos": pos})
    return out


def fill_row(row, state0, used0, cands, target, end_run_max=MAX_RUN):
    """Beam search over one row's footage slot. state0 carries the previous clip, run length and trailer flag.
    end_run_max: the row must end with at most this many rising clips in a row, so the next row (whose picks sit
    later in the film) can open with forward clips without breaking G2.3."""
    slot0, slot1 = row["slot"]
    total = round(slot1 - slot0, 4)
    pins = [p for p in PINS if p[0] == row["id"]]
    beams = [(0.0, [], state0)]
    done = []
    while beams:
        nxt = []
        for score, clips, st in beams:
            placed = sum(c["dur"] for c in clips)
            rem = round(total - placed, 4)
            if rem < 1e-3:
                if st["run"] <= end_run_max:
                    done.append((score, clips, st))
                continue
            # as many clips as the pace wants, but never so many that one drops under MIN_CLIP
            k = max(math.ceil(rem / CAP - 1e-9), min(round(rem / target), int(rem / MIN_CLIP + 1e-9)), 1)
            if rem < SINGLE_MAX:  # a 1.9-1.97 s remainder can't split into two 1.0 s clips: one clip, still < 2.0 s
                k = 1
            d_t = rem if k == 1 else snap_tl(rem / k)
            if k > 1 and d_t < MIN_CLIP:
                d_t = MIN_CLIP
            j = len(clips)
            n_est = j + k
            want = (j + 0.5) / n_est
            used = used0 + [(c["in"], c["out"]) for c in clips]
            used.sort()
            opts = []
            pin = pins[j] if j < len(pins) else None
            pool = cands
            if pin:
                pool = [c for c in cands if c["shot"]["start"] - 1e-3 <= pin[1] < c["shot"]["end"]]
            for c in pool:
                s = c["shot"]
                d_choices = [d_t]
                if c["u1"] - c["u0"] < d_t:  # a short shot: take what it has if the rest still splits legally
                    d = snap_tl(c["u1"] - c["u0"] - 1 / FPS)
                    if d >= MIN_CLIP and (rem - d < 1e-3 or rem - d >= MIN_CLIP):
                        d_choices = [d]
                    else:
                        continue
                for d in d_choices:
                    if pin:
                        starts = [snap_src(pin[1])]
                        if pin[2]:
                            d = pin[2]
                    else:
                        lo, hi = c["u0"], c["u1"] - d
                        if hi < lo:
                            continue
                        n = max(1, int((hi - lo) / 0.5))
                        starts = sorted({snap_src(lo + (hi - lo) * q / n) for q in range(n + 1)})
                    for a in starts:
                        b = round(a + d, 4)
                        if b > c["u1"] + 0.01 or overlaps(a, b, used) or forbidden(a, b):
                            continue
                        prev = st["prev"]
                        fwd = prev is None or a > prev["in"]
                        if prev is not None:
                            if fwd and a - prev["out"] < SKIP:
                                continue
                            if any(q["shot"] == s["i"] and a < q["in"] for q in st["recent"]):
                                continue  # jumping back inside a shot shown in the last 3 clips
                            if fwd and st["run"] >= MAX_RUN:
                                continue
                        if s["trailer"] and st["trailer"]:
                            continue
                        cost = 2.0 * abs(c["pos"] - want) if c["pos"] is not None else 1.0
                        cost += 1.5 if c["pick"]["fit"] == "close" else 0.0
                        cost += max(0.0, LUMA_GOOD - s["luma"]) / LUMA_GOOD * 1.5
                        cost += 0.8 if s["trailer"] else 0.0
                        cost += 0.25 if not fwd else 0.0
                        cost += 0.4 * abs(d - d_t)
                        opts.append((cost, a, b, d, s, fwd, c["pick"]))
            opts.sort(key=lambda o: o[0])
            for cost, a, b, d, s, fwd, q in opts[:PER_STATE]:
                clip = {"in": a, "out": b, "dur": d, "shot": s["i"], "luma": s["luma"], "trailer": s["trailer"],
                        "row": row["id"], "fit": q["fit"], "what": q["what"], "face": q["face"], "pick": q["src"]}
                st2 = {"prev": clip, "run": st["run"] + 1 if fwd else 1, "trailer": s["trailer"],
                       "recent": (st["recent"] + [clip])[-3:]}
                nxt.append((score + cost, clips + [clip], st2))
        nxt.sort(key=lambda x: x[0])
        # Keep the best few of every run length alive, so states that stepped back (run reset) survive to the end
        # of the row even when straight-forward states score better on pick order.
        beams, seen, per_run = [], set(), {}
        for x in nxt:
            key = tuple((c["in"], c["dur"]) for c in x[1])
            if key in seen or per_run.get(x[2]["run"], 0) >= BEAM // 8:
                continue
            seen.add(key)
            per_run[x[2]["run"]] = per_run.get(x[2]["run"], 0) + 1
            beams.append(x)
        for x in nxt:
            if len(beams) >= BEAM:
                break
            key = tuple((c["in"], c["dur"]) for c in x[1])
            if key not in seen:
                seen.add(key)
                beams.append(x)
    if not done:
        return None
    done.sort(key=lambda x: x[0])
    return done[0]


def build(rows, shots, picks):
    """Fill the rows in order. A row that can't open (its picks all sit later in the film than a 6-clip forward run
    allows, or the trailer rule blocks them) sends the search back to re-cut the row before it with a stricter
    ending."""
    n = len(rows)
    cap = [MAX_RUN] * n  # highest forward run each row may end on; backtracking lowers it
    before: list = [None] * n
    out: list = [None] * n
    state = {"prev": None, "run": 0, "trailer": False, "recent": []}
    used: list[tuple[float, float]] = []
    notes, i, backtracks = [], 0, 0
    while i < n:
        r = rows[i]
        before[i] = (state, list(used))
        target = HOOK_T if r["slot"][0] < HOOK_END else BODY_T
        cands = row_candidates(r, shots, picks)
        res = None
        for end_run in sorted({min(x, cap[i]) for x in (4, 5, MAX_RUN)}):
            res = fill_row(r, state, used, cands, target, end_run)
            if res:
                break
        if res is None and i > 0 and out[i - 1] is not None and out[i - 1][2]["run"] > 1 and backtracks < 400:
            cap[i - 1] = out[i - 1][2]["run"] - 1
            backtracks += 1
            i -= 1
            state, used = before[i]
            continue
        out[i] = res
        if res is None:
            notes.append(f"FAIL {r['id']}: no legal fill from its {len(cands)} usable picks (slot left empty)")
        else:
            state = res[2]
            used = sorted(used + [(c["in"], c["out"]) for c in res[1]])
        i += 1
    clips_all = []
    for r, res in zip(rows, out):
        if res is None:
            continue
        clips = res[1]
        t = r["slot"][0]
        for c in clips:
            c["timeline_start"] = snap_tl(t)
            t += c["dur"]
        clips_all += clips
        close = sum(c["fit"] == "close" for c in clips)
        borrowed = sum(">" in c["pick"] or c["pick"] == "claude" for c in clips)
        if close or borrowed:
            notes.append(f"{r['id']}: {close} of {len(clips)} clips `close`, {borrowed} from moved/added/shared picks")
    if backtracks:
        notes.append(f"{backtracks} backtrack(s) to keep G2.3 runs legal across row boundaries")
    for i, c in enumerate(clips_all):
        c["id"] = f"v{i:03d}"
        c["source"] = "s1"
        c["duration"] = c["dur"]
    return clips_all, notes


# --------------------------------------------------------------------------------------------- report
def report(clips, rows, lay, shots, notes) -> int:
    fails, warns = [], []
    cuts = [s["start"] for s in shots[1:]]
    long_clips, runs, _ = _check_copyright_cuts(clips)
    skips = _check_short_forward_skips(clips)
    dups = _check_duplicate_clips(clips)
    rewinds = _check_rewinds(clips, cuts)
    fails += [f"clip >= {MAX_CLIP_S}s: {x}" for x in long_clips] + [f"contiguous run: {x}" for x in runs]
    fails += [f"forward skip < 3.0 s: {x}" for x in skips] + [f"reused footage: {x}" for x in dups]
    warns += [f"rewind into the same shot: {x}" for x in rewinds]
    for c in clips:
        if forbidden(c["in"], c["out"]):
            fails.append(f"{c['id']} uses a logo/credit range")
        inside = [x for x in cuts if c["in"] + 0.04 < x < c["out"] - 0.04]
        if inside:
            fails.append(f"{c['id']} crosses source cut(s) {inside}")
    run = best = 1
    for a, b in zip(clips, clips[1:]):
        run = run + 1 if b["in"] > a["in"] else 1
        best = max(best, run)
    tr_pairs = sum(1 for a, b in zip(clips, clips[1:]) if a["trailer"] and b["trailer"])
    if tr_pairs:
        fails.append(f"{tr_pairs} back-to-back trailer pairs")
    # Gaps in the picture: every moment is footage, a card or the end card.
    t = 0.0
    spans = sorted([(c["timeline_start"], c["timeline_start"] + c["duration"]) for c in clips]
                   + [(k["start"], k["end"]) for k in lay["cards"]] + [(lay["end_t"], lay["total"])])
    for a, b in spans:
        if a - t > 1 / FPS:
            fails.append(f"picture gap {t:.2f}-{a:.2f}")
        t = max(t, b)
    durs = sorted(c["duration"] for c in clips)
    hook = [c for c in clips if c["timeline_start"] < HOOK_END]
    foot = sum(durs)
    tr_time = sum(c["duration"] for c in clips if c["trailer"])
    dark = [c for c in clips if c["luma"] < 40]
    print(f"runtime {lay['total']:.2f}s ({int(lay['total'] // 60)}:{lay['total'] % 60:04.1f}) | {len(clips)} clips | "
          f"median {statistics.median(durs):.2f}s | min {durs[0]:.2f} | max {durs[-1]:.2f}")
    print(f"hook {len(hook) / (HOOK_END / 60):.1f} cuts/min | body "
          f"{(len(clips) - len(hook)) / ((lay['end_t'] - HOOK_END) / 60):.1f} cuts/min | longest forward run {best} (G2.3 <= {MAX_RUN})")
    print(f"raw footage {foot:.1f}s = {foot / lay['total'] * 100:.1f}% of runtime (G2.4 target <= ~70%) | "
          f"trailer-shot time {tr_time:.1f}s in {sum(c['trailer'] for c in clips)} clips | clips under luma 40: {len(dark)}")
    # Pauses between lines; the silent chapter cards (no narration over them) are counted apart.
    sil = [round(rows[i + 1].get("card_at", rows[i + 1]["at"]) - (r["at"] + r["dur"]), 2) for i, r in enumerate(rows[:-1])]
    print(f"narration pauses: median {statistics.median(sil):.2f}s, max {max(sil):.2f}s | "
          f"{len(lay['cards'])} chapter cards play without narration ({CARD:.1f}s each)")
    for k in lay["cards"]:
        talk = [r["id"] for r in rows if r["at"] < k["end"] - 1e-3 and r["at"] + r["dur"] > k["start"] + 1e-3]
        if talk:
            fails.append(f"narration {talk} over chapter card {k['numeral']}")
    for x in notes:
        if x.startswith("FAIL "):
            fails.append(x[5:])
        else:
            print(f"  NOTE {x}")
    for k, lst in (("FAIL", fails), ("WARN", warns)):
        for x in lst:
            print(f"  {k} {x}")
    print(f"{len(fails)} fail(s), {len(warns)} warning(s)")
    return 1 if fails else 0


def write(clips, rows, lay):
    cut = [{k: c[k] for k in ("id", "row", "timeline_start", "duration", "in", "out", "shot", "luma", "trailer",
                              "fit", "what", "face", "pick")} for c in clips]
    (HERE / "media/cutlist.json").write_text(json.dumps(cut, indent=1, ensure_ascii=False), encoding="utf-8")
    lines = ["# row\ttl_start\ttl_end\tclips\tsource_ins\tfits\tnarration"]
    for r in rows:
        cs = [c for c in clips if c["row"] == r["id"]]
        ins = ",".join(f"{c['in']:.1f}" for c in cs)
        fits = "".join(c["fit"][0] for c in cs)  # m = match, c = close
        lines.append(f"{r['id']}	{r['slot'][0]:.2f}	{r['slot'][1]:.2f}	{len(cs)}	{ins}	{fits}	{r['text']}")
    (HERE / "media/cut_rows.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    video = [{"id": c["id"], "source": "s1", "in": c["in"], "out": c["out"], "timeline_start": c["timeline_start"],
              "audio": "mute", "row": c["row"]} for c in clips]
    tl = {
        "schema_version": 1,
        "meta": {"title": "The Intouchables (2011) long-form", "built_by": "build_timeline.py",
                 "editor": "ChatCut desktop (picture V1, narration A1, music A2)"},
        "canvas": {"width": 1920, "height": 1080, "fps": "30/1",
                   "viewport": {"x": 0.0, "y": 0.0, "w": 1.0, "h": 1.0, "fit": "cover"}},
        "sources": {"s1": SRC},
        "video": video,
        "cards": lay["cards"] + [{"id": "end_card", "kind": "end", "start": lay["end_t"], "end": lay["total"],
                                  "file": "../../../brand/assets/end_card.png"}],
        "audio": {
            "narration": [{"id": r["id"], "text": r["text"], "file": f"media/vo/{r['id']}.wav", "at": r["at"],
                           "duration": round(r["dur"], 4)} for r in rows]
                         + [{"id": "cta", "text": "Subscribe to Ra Movie Recaps for the next one. Thanks for watching.",
                             "file": "media/vo/cta.wav", "at": lay["cta"]["at"], "duration": round(lay["cta"]["dur"], 4)}],
            "bgm": [{"file": "media/bgm/warm_horizon.mp3", "loop_in": 1.0, "loop_out": 176.0, "crossfade": 4.0,
                     "from": 0.0, "to": lay["total"], "fade_out": 4.0, "note": "level by measurement, 20-24 dB under VO"}],
        },
        "subtitles": [],
        "mix": {"target_lufs": -14.0, "true_peak_dbtp": -1.5, "duck": {"bgm_under_narration": 1.0}},
    }
    (HERE / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true", help="write timeline.json and media/cutlist.json")
    a = ap.parse_args()
    rows = parse_script()
    lay = layout(rows)
    shots = load_shots()
    mark_trailers(shots)
    clips, notes = build(rows, shots, load_picks())
    code = report(clips, rows, lay, shots, notes)
    if a.write:
        write(clips, rows, lay)
    sys.exit(code)


if __name__ == "__main__":
    main()
