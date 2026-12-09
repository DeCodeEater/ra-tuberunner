"""Movie Recaps-style cut of The Intouchables: Movie Recaps' 2025-26 editing style, 100% (BRIEF.md §7, user decision 2026-12-09).

Run from the repo root:
    uv run python niches/movie-recaps/channels/ra-movie-recaps/projects/long/the-intouchables/build_timeline_mr.py [--write]

What changes from cut v2.1 (build_timeline.py, kept as the control)
- Same narration, chapter cards, end card and music layout: this cut reuses build_timeline.layout(), so only the
  picture track (V1) and its transitions change.
- Our own cutting rules aren't used on this video (2-second clips, 3-second skips, G2.3 runs, G2.4 density,
  G2.6 trailer pairs). The edit follows the playbook instead
  (.agents/skills/movie-recaps-longform/references/visual-editing.md §2.1, §2.2, §2.5):
  - Clip lengths vary like Movie Recaps' (their measured shot-length distribution, scaled to the brand pace:
    ~1.35 s mean in the hook, ~1.6 s after). Sub-second inserts happen, and picks Gemini marked `hold` may run 3-5 s.
  - A new camera angle on almost every cut: never 3 clips from the same setup in a row, and a repeat costs a lot.
  - Story order: in travel and action scenes every clip moves forward in film time. Only conversations, seated
    scenes and montages (DIALOGUE below) may step back, by at most 20 s.
  - ~22% of cuts get a 3-5 frame cross-dissolve, mid-sentence: every same-angle or same-shot cut first, then
    angle changes inside a scene, then some scene changes.
- Kept (user decision): footage only from Gemini's shot picks for that line (media/shot_picks.tsv, `match` before
  `close`; `drop` and `none` skipped), no footage used twice, no clip crossing a shot cut, no jumping back inside a
  shot shown in the last 3 clips (user, 2026-12-05), never logos, title or credit frames, bright shots preferred.
- check.py runs only to record numbers (clips >= 2 s, forward skips < 3 s, longest forward run) for the Private
  test, never to block.
"""
from __future__ import annotations

import argparse
import bisect
import json
import random
import statistics
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from build_timeline import (  # noqa: E402  (layout, script, shots and helpers are shared with the control cut)
    FPS, HOOK_END, LUMA_GOOD, LUMA_MIN_DARK, SRC, forbidden, layout, load_shots, mark_trailers, overlaps,
    parse_script, snap_src, snap_tl,
)
from check import _check_copyright_cuts, _check_duplicate_clips, _check_short_forward_skips  # noqa: E402

HOOK_T, BODY_T = 1.35, 1.65  # brand §5: hook 40-48 cuts/min, body 35-39 (Movie Recaps: mean 1.69 s)
MIN_CLIP = 0.60  # Movie Recaps' P5 is ~0.7 s
MAX_NORMAL, MAX_HOOK = 3.20, 2.20  # longest ordinary clip (their P95 3.2 s); `hold` picks go further
HOLD_MENU = (3.6, 4.2, 4.8)  # only on picks Gemini marked `hold`, only after the hook
MENU = (0.70, 0.85, 1.00, 1.15, 1.30, 1.45, 1.60, 1.80, 2.00, 2.30, 2.60, 2.90, 3.20)
EDGE_IN, EDGE_OUT = 0.13, 0.10  # clear of the frames around a shot cut, and room for a dissolve's handles
BACK_MAX = 20.0  # longest backward step inside a DIALOGUE scene
SAME_SHOT_GAP = 0.5  # two clips from one shot need at least this much film between them
BEAM, PER_STATE = 40, 20
DISSOLVE_SHARE = 0.22
DISSOLVE_PATTERN = (5, 4, 5, 3, 5, 4, 5, 5, 4, 3)  # their mix: 46% 5f, 29% 4f, 21% 3f (at 30 fps)

# Rows re-cut by hand after review, as (source in, timeline frames) per clip, in order. Applied after the search and
# the dissolve pass, keeping each row's clip count and length, so no other row or dissolve moves. Each clip must sit
# inside one film shot and inside a Gemini pick. Review notes: CUT_REVIEW_MR.md.
ROW_PINS: dict[str, list[tuple[float, int]]] = {
    # ChatCut review, segment 1 (2026-12-09)
    "h01": [(483.3333, 44), (485.5, 39), (492.75, 36), (496.7, 62)],  # no Driss before h05 introduces him
    "h04": [(585.6, 45), (579.0417, 33), (581.625, 30), (592.4, 39)],  # Philippe listening leads the line
    "h07": [(631.6, 33), (634.6, 42), (645.2, 39), (710.2, 36), (713.3, 33)],  # film order; the flirting is shown
    "h18": [(1409.3, 60), (1437.5, 30), (1448.625, 39), (1457.5, 57)],  # the lift itself (1392.6 s was before it)
    "h21": [(1559.6, 54), (1565.625, 57), (1571.2083, 54), (1594.7083, 51)],  # refusal first, then the lunch row
}

# Movie Recaps' recent shot lengths, 5% quantiles (2026-12-09 study, 610 shots, mean 1.689 s).
MR_Q = (0.50, 0.73, 0.90, 1.00, 1.07, 1.17, 1.23, 1.30, 1.37, 1.43, 1.52, 1.60, 1.67, 1.77, 1.87, 1.97, 2.10, 2.25,
        2.53, 3.22, 6.00)
MR_MEAN = 1.689

# Scenes where Movie Recaps-style backward steps are invisible: conversations in one place, seated scenes, montages.
# Everything else (travel, arrivals, multi-step action, cause -> effect) only moves forward in film time.
DIALOGUE = {
    "interviews", "projects_kitchen", "upstairs_hire", "dining_phone", "gallery", "cafe_relative", "kitchen_eleonore",
    "panic_bedroom", "cafe_night", "study_dictation", "study_phone", "opera", "album_couch", "study_complaint",
    "winter_montage", "birthday_party", "birthday_dance", "eleonore_photo_bed", "private_jet", "mina_phone_call",
    "night_study_parting", "new_carer", "bearded_philippe", "job_interview", "yvonne_call_night", "seaside_shave",
    "seaside_restaurant", "fireplace_dictation", "care_training", "photo_swap",
}


# --------------------------------------------------------------------------------------------- inputs
def load_picks() -> dict[str, list[dict]]:
    picks: dict[str, list[dict]] = {}
    with open(HERE / "media/shot_picks.tsv", encoding="utf-8") as f:
        for line in f:
            if line.startswith("#") or not line.strip():
                continue
            p = line.rstrip("\r\n").split("\t")
            if len(p) != 9:
                raise SystemExit(f"shot_picks.tsv: expected 9 columns, got {len(p)}: {line[:80]!r}")
            picks.setdefault(p[0], [])
            if p[3] in ("match", "close"):
                picks[p[0]].append({"a": float(p[1]), "b": float(p[2]), "fit": p[3], "what": p[4], "face": p[5],
                                    "angle": p[6], "scene": p[7], "hold": p[8] == "yes", "src": p[0]})
    for v in picks.values():
        v.sort(key=lambda q: q["a"])
    return picks


def row_candidates(row: dict, shots: list[dict], picks: dict[str, list[dict]]) -> list[dict]:
    starts = [s["start"] for s in shots]
    own = picks.get(row["id"], [])
    out = []
    for k, q in enumerate(own):
        s = shots[bisect.bisect_right(starts, (q["a"] + q["b"]) / 2) - 1]
        u0, u1 = max(q["a"], s["start"] + EDGE_IN), min(q["b"], s["end"] - EDGE_OUT)
        if u1 - u0 < MIN_CLIP or s["luma"] < LUMA_MIN_DARK or forbidden(u0, u1):
            continue
        out.append({"shot": s, "u0": u0, "u1": u1, "pick": q, "pos": (k + 0.5) / len(own),
                    "key": (q["scene"], q["angle"])})
    return out


def borrow_candidates(row, rows, shots, picks, own_keys, later=False):
    """Last resort for a row whose own picks are used up: unused picks of the 3 rows before it in the same scene
    (and, with later=True, the 3 after it, which risks showing a beat before the narration reaches it)."""
    k = next(i for i, r in enumerate(rows) if r["id"] == row["id"])
    scenes = {q["scene"] for q in picks.get(row["id"], [])}
    out = []
    for r2 in rows[max(0, k - 3):k + (4 if later else 0)]:
        if r2["id"] == row["id"]:
            continue
        for c in row_candidates(r2, shots, picks):
            if c["pick"]["scene"] in scenes and (c["u0"], c["u1"]) not in own_keys:
                out.append(dict(c, pick=dict(c["pick"], fit="close", src=f"{r2['id']}>{row['id']}"), pos=None))
    return out


# --------------------------------------------------------------------------------------------- length model
def target_lengths(row_id: str, total: float, pace: float) -> list[float]:
    """Clip lengths drawn from Movie Recaps' measured distribution, scaled to the pace, summing to the slot."""
    rng = random.Random(zlib.crc32(row_id.encode()))
    scale = pace / MR_MEAN

    def draw() -> float:
        u = rng.random() * 20
        i = min(int(u), 19)
        return (MR_Q[i] + (MR_Q[i + 1] - MR_Q[i]) * (u - i)) * scale

    n0 = max(1, round(total / pace))
    sets = [[draw() for _ in range(n0)] for _ in range(120)]
    # Any set within 40% of the slot, chosen at random (taking only the closest drops most long draws), then fitted
    # to the slot by scaling only the clips under 2.5 s, so the long ones keep their length. Checked 2026-12-09
    # against Movie Recaps' typical videos: median 1.51 s, 14% under 1 s, 78% under 2 s, 98% under 3 s.
    near = [seq for seq in sets if 1 / 1.4 <= sum(seq) / total <= 1.4]
    best = rng.choice(near) if near else min(sets, key=lambda seq: abs(sum(seq) - total))
    short = [x for x in best if x < 2.5]
    rest = total - sum(x for x in best if x >= 2.5)
    if short and rest >= MIN_CLIP * len(short) * 1.2:
        k = rest / sum(short)
        return [x if x >= 2.5 else max(MIN_CLIP, x * k) for x in best]
    k = total / sum(best)
    return [max(MIN_CLIP, x * k) for x in best]


# --------------------------------------------------------------------------------------------- search
def fill_row(row, state0, used0, cands, target, relax_angle=False, relax_order=False, beam=BEAM, limits=None):
    """Beam search over one row's footage slot.
    limits: {scene: (end_by, start_by)} film times that this row's clips in that scene must end and start by (set when
    the next row needs to open in film order). A row whose picks in the previous clip's scene all lie earlier in the film is a reorder the
    script made on purpose (e.g. n29 tells the cake before n30's Alice talk): its first clip may step back."""
    slot0, slot1 = row["slot"]
    total = round(slot1 - slot0, 4)
    in_hook = slot0 < HOOK_END
    tl = target_lengths(row["id"], total, target)
    n_want = len(tl)
    p0 = state0["prev"]
    reorder = {p0["scene"]} if p0 is not None and all(
        c["u1"] <= p0["in"] for c in cands if c["pick"]["scene"] == p0["scene"]) else set()
    limits = limits or {}
    beams = [(0.0, [], state0)]
    done = []
    while beams:
        nxt = []
        for score, clips, st in beams:
            rem = round(total - sum(c["dur"] for c in clips), 4)
            if rem < 1e-3:
                done.append((score + 0.6 * (len(clips) - n_want) ** 2, clips, st))
                continue
            j = len(clips)
            want = (j + 0.5) / max(n_want, j + 1)
            tgt = tl[j] if j < n_want else tl[-1]
            used = sorted(used0 + [(c["in"] - 0.1, c["out"] + 0.1) for c in clips])
            prev, prev2 = st["prev"], st["prev2"]
            opts = []
            for c in cands:
                s, q = c["shot"], c["pick"]
                cap = MAX_HOOK if in_hook else MAX_NORMAL
                menu = list(MENU) + ([] if in_hook or not q["hold"] else list(HOLD_MENU))
                lens = {snap_tl(d) for d in menu if d <= cap or d in HOLD_MENU}
                if rem <= (max(menu) if q["hold"] and not in_hook else cap):
                    lens.add(snap_tl(rem))
                for d in sorted(lens):
                    if d > rem + 1e-3 or (rem - d > 1e-3 and rem - d < MIN_CLIP) or d < MIN_CLIP - 1e-3:
                        continue
                    lo, hi = c["u0"], c["u1"] - d
                    if hi < lo:
                        continue
                    n = max(1, min(6, int((hi - lo) / 0.6)))
                    for a in sorted({snap_src(lo + (hi - lo) * k / n) for k in range(n + 1)}):
                        b = round(a + d, 4)
                        if b > c["u1"] + 0.01 or overlaps(a, b, used) or forbidden(a, b):
                            continue
                        if q["scene"] in limits and (b > limits[q["scene"]][0] or a > limits[q["scene"]][1]):
                            continue
                        cost = (2.0 * abs(c["pos"] - want) if c["pos"] is not None else 1.0)
                        cost += 1.5 if q["fit"] == "close" else 0.0
                        cost += max(0.0, LUMA_GOOD - s["luma"]) / LUMA_GOOD * 1.5
                        cost += 2.5 * abs(d - tgt) / tgt + (3.0 if j >= n_want else 0.0)
                        if prev is not None:
                            if abs(d - prev["dur"]) < 0.1:
                                cost += 0.3  # vary the rhythm
                            same_scene = q["scene"] == prev["scene"]
                            back = a < prev["in"]
                            if s["i"] == prev["shot"]:
                                if back or a - prev["out"] < SAME_SHOT_GAP:
                                    continue
                                cost += 1.0  # a jump trim inside one shot: rare, and it gets a dissolve
                            if same_scene and not back:  # move through a scene, don't leap to its end
                                rate = 0.15 if s["i"] == prev["shot"] else 0.04
                                cost += rate * min(a - prev["out"], 25.0)
                            if any(r["shot"] == s["i"] and a < r["in"] for r in st["recent"]):
                                continue  # no jumping back inside a shot shown in the last 3 clips (user rule)
                            if same_scene and back and not (j == 0 and q["scene"] in reorder):
                                if not relax_order and (q["scene"] not in DIALOGUE or prev["in"] - a > BACK_MAX):
                                    continue
                                cost += 0.3
                            if c["key"] == prev["key"]:
                                if prev2 is not None and prev2["key"] == c["key"] and not relax_angle:
                                    continue  # never 3 from one setup in a row
                                cost += 2.0
                        opts.append((cost, a, b, d, c))
            opts.sort(key=lambda o: o[0])
            for cost, a, b, d, c in opts[:PER_STATE]:
                s, q = c["shot"], c["pick"]
                clip = {"in": a, "out": b, "dur": d, "shot": s["i"], "luma": s["luma"], "trailer": s["trailer"],
                        "shot_start": s["start"], "shot_end": s["end"], "row": row["id"], "fit": q["fit"],
                        "what": q["what"], "face": q["face"], "angle": q["angle"], "scene": q["scene"],
                        "hold": d > MAX_NORMAL + 1e-3, "key": c["key"], "pick": q["src"]}
                st2 = {"prev": clip, "prev2": prev, "recent": (st["recent"] + [clip])[-3:]}
                nxt.append((score + cost, clips + [clip], st2))
        nxt.sort(key=lambda x: x[0])
        beams, seen = [], set()
        for x in nxt:
            key = tuple((c["in"], c["dur"]) for c in x[1])
            if key not in seen:
                seen.add(key)
                beams.append(x)
            if len(beams) >= beam:
                break
    if not done:
        return None
    done.sort(key=lambda x: x[0])
    return done[0]


def opens_backward(res, state) -> bool:
    """True if the row's first clip steps back in the previous clip's scene further than Movie Recaps would
    (more than BACK_MAX, or at all in a travel/action scene)."""
    p0, c0 = state["prev"], res[1][0]
    if p0 is None or c0["scene"] != p0["scene"] or c0["in"] >= p0["in"]:
        return False
    return c0["scene"] not in DIALOGUE or p0["in"] - c0["in"] > BACK_MAX


def recut_previous(i, rows, shots, picks, before, cands, target):
    """Re-cut row i-1 so its clips in row i's scenes end before row i's picks begin, then fill row i after it.
    If that leaves row i-1 too little footage, a dialogue scene gets the step back Movie Recaps allows there: row i-1's
    clips may start up to BACK_MAX after row i's first pick. Returns (row i-1's result, state, used, row i's result)."""
    first: dict[str, float] = {}
    for c in cands:
        sc = c["pick"]["scene"]
        first[sc] = min(first.get(sc, 1e9), c["u0"])
    pr = rows[i - 1]
    p_target = HOOK_T if pr["slot"][0] < HOOK_END else BODY_T
    p_state, p_used = before[i - 1]
    strict = {sc: (t, t) for sc, t in first.items()}
    loose = {sc: ((1e9, t + BACK_MAX) if sc in DIALOGUE else (t, t)) for sc, t in first.items()}
    for limits in (strict, loose):
        alt = fill_row(pr, p_state, p_used, row_candidates(pr, shots, picks), p_target, beam=BEAM * 3, limits=limits)
        if not alt:
            continue
        st2, used2 = alt[2], sorted(p_used + [(c["in"], c["out"]) for c in alt[1]])
        res = fill_row(rows[i], st2, used2, cands, target, beam=BEAM * 3)
        if res and not opens_backward(res, st2):
            return alt, st2, used2, res
    return None


def build(rows, shots, picks):
    n = len(rows)
    results: list = [None] * n
    before: list = [None] * n
    notes: dict[str, str] = {}
    state = {"prev": None, "prev2": None, "recent": []}
    used: list[tuple[float, float]] = []
    for i, r in enumerate(rows):
        before[i] = (state, used)
        target = HOOK_T if r["slot"][0] < HOOK_END else BODY_T
        cands = row_candidates(r, shots, picks)
        own = {(c["u0"], c["u1"]) for c in cands}
        res = fill_row(r, state, used, cands, target) or fill_row(r, state, used, cands, target, beam=BEAM * 3)
        # 1. If the row can't open in film order (no fill, or only by stepping back), re-cut the previous row so its
        #    clips in this row's scenes end first. A step back stays only when that fails (a reorder the script made).
        if i > 0 and results[i - 1] is not None and (res is None or opens_backward(res, state)):
            rc = recut_previous(i, rows, shots, picks, before, cands, target)
            if rc:
                results[i - 1], state, used, res = rc
                notes[rows[i - 1]["id"]] = f"{rows[i - 1]['id']}: re-cut so {r['id']} can open in film order"
            elif res is not None:
                notes[r["id"]] = f"{r['id']}: opens with a step back in film time (the script reorders this scene)"
        if res is None:
            # 2. Allow a third clip from one setup (a single moving take, or a row the film covers from one angle).
            if res is None:
                res = fill_row(r, state, used, cands, target, relax_angle=True, beam=BEAM * 3)
                if res:
                    notes[r["id"]] = f"{r['id']}: 3 clips from one setup in a row (the picks offer no other angle)"
            # 3. Borrow unused same-scene picks, from earlier rows first.
            for later in (False, True):
                if res is None:
                    more = borrow_candidates(r, rows, shots, picks, own, later=later)
                    res = fill_row(r, state, used, cands + more, target, relax_angle=True, beam=BEAM * 3)
                    if res:
                        notes[r["id"]] = (f"{r['id']}: borrowed picks from "
                                          f"{'neighbouring' if later else 'earlier'} rows in the same scene")
            # 4. Last resort: story order relaxed too.
            if res is None:
                res = fill_row(r, state, used, cands, target, relax_angle=True, relax_order=True, beam=BEAM * 3)
                if res:
                    notes[r["id"]] = f"{r['id']}: filled only by relaxing story order (check it)"
        if res is None:
            notes[r["id"]] = f"FAIL {r['id']}: no fill from its usable picks (slot left empty)"
            continue
        results[i] = res
        state = res[2]
        used = sorted(used + [(c["in"], c["out"]) for c in res[1]])
    clips_all, out_notes = [], []
    for r, res in zip(rows, results):
        if r["id"] in notes:
            out_notes.append(notes[r["id"]])
        if res is None:
            continue
        t = r["slot"][0]
        for c in res[1]:
            c["timeline_start"] = snap_tl(t)
            t += c["dur"]
        clips_all += res[1]
        close = sum(c["fit"] == "close" for c in res[1])
        if close:
            out_notes.append(f"{r['id']}: {close} of {len(res[1])} clips `close`")
    for i, c in enumerate(clips_all):
        c["id"] = f"v{i:03d}"
        c["source"] = "s1"
        c["duration"] = c["dur"]
    return clips_all, out_notes


def apply_pins(clips, shots, picks, dissolves) -> list[str]:
    """Replace the clips of each ROW_PINS row in place (same ids, so the dissolves stay on the same cuts)."""
    starts = [s["start"] for s in shots]
    every = [q for v in picks.values() for q in v]
    notes = []
    for rid, pins in ROW_PINS.items():
        cs = [c for c in clips if c["row"] == rid]
        frames = sum(round(c["duration"] * FPS) for c in cs)
        if len(cs) != len(pins) or sum(f for _, f in pins) != frames:
            raise SystemExit(f"ROW_PINS {rid}: needs {len(cs)} clips totalling {frames} frames")
        t = cs[0]["timeline_start"]
        for c, (a, f) in zip(cs, pins):
            a, d = snap_src(a), f / FPS
            s = shots[bisect.bisect_right(starts, a + d / 2) - 1]
            if a < s["start"] + EDGE_IN - 1e-6 or a + d > s["end"] - EDGE_OUT + 1e-6:
                raise SystemExit(f"ROW_PINS {rid}: {a}+{d:.2f}s leaves shot {s['i']} ({s['start']}-{s['end']})")
            q = next((q for q in picks.get(rid, []) + every if q["a"] - 0.05 <= a and a + d <= q["b"] + 0.05), None)
            if q is None:
                raise SystemExit(f"ROW_PINS {rid}: {a}+{d:.2f}s is not inside any Gemini pick")
            c.update({"in": a, "out": round(a + d, 4), "dur": d, "duration": d, "timeline_start": snap_tl(t),
                      "shot": s["i"], "luma": s["luma"], "trailer": s["trailer"], "shot_start": s["start"],
                      "shot_end": s["end"], "fit": q["fit"], "what": q["what"], "face": q["face"], "angle": q["angle"],
                      "scene": q["scene"], "hold": d > MAX_NORMAL + 1e-3, "key": (q["scene"], q["angle"]),
                      "pick": q["src"] if q["src"] == rid else f"{q['src']}>{rid}"})
            t += d
        notes.append(f"{rid}: re-cut by hand (ROW_PINS)")
    for dv in dissolves:
        dv["t"] = dv["in"]["timeline_start"]
        half = dv["frames"] / 2 / FPS + 1 / 24
        if dv["out"]["out"] + half > dv["out"]["shot_end"] or dv["in"]["in"] - half < dv["in"]["shot_start"]:
            notes.append(f"FAIL dissolve {dv['out']['id']}>{dv['in']['id']} has no handle room after ROW_PINS")
    return notes


# --------------------------------------------------------------------------------------------- transitions
def assign_dissolves(clips, rows, lay):
    """Mark ~22% of cuts as 3-5 frame cross-dissolves, mid-sentence, Movie Recaps' way."""
    talk = [(r["at"], r["at"] + r["dur"]) for r in rows]
    card_t = [k["start"] for k in lay["cards"]] + [k["end"] for k in lay["cards"]] + [lay["end_t"]]

    def mid_sentence(t):
        k = bisect.bisect_right([x[0] for x in talk], t) - 1
        return k >= 0 and talk[k][0] + 0.05 < t < talk[k][1] - 0.05

    cuts = []
    for a, b in zip(clips, clips[1:]):
        t = b["timeline_start"]
        if abs(a["timeline_start"] + a["duration"] - t) > 1 / FPS or any(abs(t - x) < 0.1 for x in card_t):
            continue  # not touching (a card sits between them), or next to a card
        cuts.append({"out": a, "in": b, "t": t, "mid": mid_sentence(t),
                     "kind": ("same_angle" if a["key"] == b["key"] else
                              "new_angle" if a["scene"] == b["scene"] else "new_scene")})
    n_cuts = len(clips) - 1
    need = round(DISSOLVE_SHARE * n_cuts)

    def room(c, frames):
        half = frames / 2 / FPS + 1 / 24  # handle on each side, plus one film frame of slack
        a, b = c["out"], c["in"]
        return a["out"] + half <= a["shot_end"] and b["in"] - half >= b["shot_start"]

    chosen = []
    must = [c for c in cuts if c["kind"] == "same_angle" or c["out"]["shot"] == c["in"]["shot"]]
    pool_a = [c for c in cuts if c["kind"] == "new_angle" and c["mid"] and c not in must]
    pool_b = [c for c in cuts if c["kind"] == "new_scene" and c["mid"] and c not in must]
    k = 0

    def take(c):
        nonlocal k
        for frames in (DISSOLVE_PATTERN[k % len(DISSOLVE_PATTERN)], 4, 3):
            if room(c, frames):
                c["frames"] = frames
                chosen.append(c)
                k += 1
                return True
        return False

    for c in must:
        take(c)
    rest = max(0, need - len(chosen))
    for pool, share in ((pool_a, 0.76), (pool_b, 1.0)):
        want = min(len(pool), round(rest * share) if pool is pool_a else need - len(chosen))
        if want <= 0:
            continue
        step = len(pool) / want
        idx = sorted({int(i * step) for i in range(want)})
        for i in idx:
            take(pool[i])
    chosen.sort(key=lambda c: c["t"])
    return chosen, cuts


# --------------------------------------------------------------------------------------------- report
def report(clips, rows, lay, shots, notes, dissolves, cuts) -> int:
    fails = []
    starts = [s["start"] for s in shots]
    for c in clips:
        if forbidden(c["in"], c["out"]):
            fails.append(f"{c['id']} uses a logo/credit range")
        inside = [x for x in starts[1:] if c["in"] + 0.04 < x < c["out"] - 0.04]
        if inside:
            fails.append(f"{c['id']} crosses source cut(s) {inside}")
    dups = _check_duplicate_clips(clips)
    fails += [f"reused footage: {x}" for x in dups]
    t, spans = 0.0, sorted([(c["timeline_start"], c["timeline_start"] + c["duration"]) for c in clips]
                           + [(k["start"], k["end"]) for k in lay["cards"]] + [(lay["end_t"], lay["total"])])
    for a, b in spans:
        if a - t > 1 / FPS:
            fails.append(f"picture gap {t:.2f}-{a:.2f}")
        t = max(t, b)
    d = sorted(c["duration"] for c in clips)
    q = statistics.quantiles(d, n=20)
    hook = [c for c in clips if c["timeline_start"] < HOOK_END]
    pairs = list(zip(clips, clips[1:]))
    same_key = sum(a["key"] == b["key"] for a, b in pairs)
    back = [(a, b) for a, b in pairs if b["in"] < a["in"]]
    back_same = [x for x in back if x[0]["scene"] == x[1]["scene"]]
    runs3 = sum(1 for x, y, z in zip(clips, clips[1:], clips[2:]) if x["key"] == y["key"] == z["key"])
    print(f"runtime {lay['total']:.2f}s | {len(clips)} clips | median {statistics.median(d):.2f}s | "
          f"P25-P75 {statistics.quantiles(d, n=4)[0]:.2f}-{statistics.quantiles(d, n=4)[2]:.2f} | P95 {q[18]:.2f} | max {d[-1]:.2f}")
    print(f"  under 1 s {sum(x < 1 for x in d) / len(d):.0%} | under 2 s {sum(x < 2 for x in d) / len(d):.0%} | "
          f"under 3 s {sum(x < 3 for x in d) / len(d):.0%} | holds (> {MAX_NORMAL} s) {sum(c['hold'] for c in clips)}"
          f"   [Movie Recaps: 1.52 median, 13% / 76% / 94%]")
    print(f"  hook {len(hook) / (HOOK_END / 60):.1f} cuts/min | body "
          f"{(len(clips) - len(hook)) / ((lay['end_t'] - HOOK_END) / 60):.1f} cuts/min")
    print(f"angles: new setup on {1 - same_key / len(pairs):.1%} of cuts ({same_key} same-setup cuts, {runs3} runs of 3)"
          f"   [Movie Recaps: ~94%]")
    print(f"order: {len(back)} backward steps ({len(back) / len(pairs):.0%}), {len(back_same)} inside one scene, "
          f"longest {max((a['in'] - b['in'] for a, b in back_same), default=0):.1f}s   [Movie Recaps: ~30%, mostly < 15 s]")
    n_cut = len(cuts)
    mid = sum(c["mid"] for c in dissolves)
    print(f"transitions: {len(dissolves)} dissolves = {len(dissolves) / (len(clips) - 1):.1%} of cuts "
          f"({sum(c['frames'] == 5 for c in dissolves)}x5f, {sum(c['frames'] == 4 for c in dissolves)}x4f, "
          f"{sum(c['frames'] == 3 for c in dissolves)}x3f), {mid} mid-sentence; by cut: "
          f"{sum(c['kind'] == 'same_angle' for c in dissolves)} same angle, {sum(c['kind'] == 'new_angle' for c in dissolves)} "
          f"new angle, {sum(c['kind'] == 'new_scene' for c in dissolves)} new scene   [Movie Recaps: ~22%, 3-5f, 89% mid-sentence]")
    unhid = [c for c in cuts if (c["kind"] == "same_angle" or c["out"]["shot"] == c["in"]["shot"]) and c not in dissolves]
    if unhid:
        print(f"  NOTE {len(unhid)} same-angle cut(s) left hard (no handle room): {[c['in']['id'] for c in unhid]}")
    # Copyright numbers, recorded for the Private test (BRIEF.md §7), never blocking.
    long_clips, runs, _ = _check_copyright_cuts(clips)
    skips = _check_short_forward_skips(clips)
    run = best = 1
    for a, b in pairs:
        run = run + 1 if b["in"] > a["in"] else 1
        best = max(best, run)
    print(f"copyright record (not enforced on this video): {sum(c['duration'] >= 2.0 for c in clips)} clips >= 2.0 s "
          f"(longest {d[-1]:.2f}s), {len(skips)} forward skips < 3.0 s, longest forward run {best}")
    for x in notes:
        if x.startswith("FAIL "):
            fails.append(x[5:])
        else:
            print(f"  NOTE {x}")
    for x in fails:
        print(f"  FAIL {x}")
    print(f"{len(fails)} fail(s)")
    return 1 if fails else 0


def write(clips, rows, lay, dissolves):
    cut = [{k: c[k] for k in ("id", "row", "timeline_start", "duration", "in", "out", "shot", "luma", "fit", "what",
                              "face", "angle", "scene", "hold", "pick")} for c in clips]
    (HERE / "media/cutlist_mr.json").write_text(json.dumps(cut, indent=1, ensure_ascii=False), encoding="utf-8")
    lines = ["# row\ttl_start\ttl_end\tclips\tsource_ins\tangles\tnarration"]
    for r in rows:
        cs = [c for c in clips if c["row"] == r["id"]]
        ins = ",".join(f"{c['in']:.1f}" for c in cs)
        angles = ",".join(c["angle"] for c in cs)
        lines.append(f"{r['id']}\t{r['slot'][0]:.2f}\t{r['slot'][1]:.2f}\t{len(cs)}\t{ins}\t{angles}\t{r['text']}")
    (HERE / "media/cut_rows_mr.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    tl = json.loads((HERE / "timeline.json").read_text(encoding="utf-8"))  # v2.1: same audio, cards, canvas
    tl["meta"] = {"title": "The Intouchables (2011) long-form, Movie Recaps-style cut",
                  "built_by": "build_timeline_mr.py", "editor": "ChatCut desktop (picture V1, narration A1, music A2)"}
    tl["sources"] = {"s1": SRC}
    tl["video"] = [{"id": c["id"], "source": "s1", "in": c["in"], "out": c["out"], "timeline_start": c["timeline_start"],
                    "audio": "mute", "row": c["row"]} for c in clips]
    tl["transitions"] = [{"type": "cross_dissolve", "out": c["out"]["id"], "in": c["in"]["id"], "frames": c["frames"],
                          "at": c["t"]} for c in dissolves]
    (HERE / "timeline_mr.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding="utf-8")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true", help="write timeline_mr.json, media/cutlist_mr.json, media/cut_rows_mr.tsv")
    a = ap.parse_args()
    rows = parse_script()
    lay = layout(rows)
    shots = load_shots()
    mark_trailers(shots)
    clips, notes = build(rows, shots, load_picks())
    dissolves, cuts = assign_dissolves(clips, rows, lay)
    notes += apply_pins(clips, shots, load_picks(), dissolves)
    code = report(clips, rows, lay, shots, notes, dissolves, cuts)
    if a.write:
        write(clips, rows, lay, dissolves)
    sys.exit(code)


if __name__ == "__main__":
    main()
