"""Build timeline.json and media/captions.ass for the John Carter Short (script v4 draft 2).

Run from the repo root:  uv run python niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter/build_timeline.py

Inputs: media/vo/segments.json (text), media/vo/n*.wav (measured durations), media/vo/words.json
(faster-whisper word timings per narration WAV), media/scene_cuts.json (source cut list).
The SHOTS table below is the edit: each row is pinned to a narration or film line (anchor + offset)
and runs until the next row, so re-voiced lines move their pictures with them.
"""
from __future__ import annotations

import json
import re
import sys
import wave
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
sys.path.insert(0, str(REPO / ".agents/skills/video-editor/scripts"))
from check import _check_copyright_cuts, _check_duplicate_clips  # noqa: E402

SRC = r"C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv"
FPS = 30
GAP_NARR, GAP_CLIP, TAIL = 0.12, 0.20, 0.68
CLIPS = {  # orig film-audio lines: source bounds (Gemini's clean cut points)
    "clip1": {"in": 1551.46, "out": 1553.40, "text": "John: \"I'm from Virginia.\""},
    "clip2": {"in": 2371.40, "out": 2373.40, "text": "John: \"How the hell did you...\""},  # quiet at both ends (-49 dB before "How", -55 dB after "you")
    "clip3": {"in": 2433.70, "out": 2435.60, "text": "Tars: \"You killed him with one blow.\""},
}
ORDER = ([f"n{i:02d}" for i in range(1, 15)] + ["clip1"] + [f"n{i:02d}" for i in range(15, 41)] + ["clip2"]
         + [f"n{i:02d}" for i in range(41, 48)] + ["clip3", "n48"])
BED_SPLICE = 153.50  # timeline second where the bed's return phrase restarts (see the bgm comment in main)
CLIP_AUDIO_GAIN = 6.0  # film lines measure ~-38 LUFS; +15.6 dB puts them near the -20.8 LUFS narration

# (anchor id, offset s from the anchor's start, source in s, crop x of the 800x800 window in the 1920x800 frame, note)
# Each row runs until the next row. The anchor is a narration line (n01–n48) or a film line (clip1–clip3).
# A row anchored inside a film line (0 <= offset < its length) carries that line's audio; src None = the clip's own in-point.
SHOTS: list[tuple] = [
    # n01 hook: first step launches him, face-first landing
    ("n01", 0.00, 1252.30, 370, "John stands in the desert, bewildered"),
    ("n01", 1.10, 1249.40, 560, "wide: strange desert"),
    ("n01", 2.20, 1254.20, 80, "boot: his first step"),
    ("n01", 2.75, 1254.75, 250, "launched into the air, lands face-first"),
    ("n01", 4.55, 1265.50, 420, "close: John face down in the dirt"),
    # n02 gravity rule
    ("n02", 0.00, 1214.95, 560, "John lying on his back, dazed"),
    ("n02", 1.32, 1223.40, 850, "John looks around the alien flats"),
    # n03 heavier world, insanely strong
    ("n03", -0.12, 1235.10, 560, "wide alien landscape"),
    ("n03", 1.48, 1240.50, 470, "John from behind, turning"),
    ("n03", 2.78, 1300.15, 500, "John crouched on the ground"),
    # n04 tumbling like a toddler on a trampoline
    ("n04", 0.00, 1289.15, 200, "his boot tries a step"),
    ("n04", 1.10, 1272.35, 300, "John stumbles"),
    ("n04", 2.30, 1279.50, 560, "he tumbles head over heels"),
    ("n04", 3.30, 1296.00, 560, "wide: falls over again"),
    # n05 soldier learns fast
    ("n05", 0.00, 1303.10, 560, "John, determined"),
    # n06 dozens of meters in a single leap
    ("n06", 0.00, 1315.10, 560, "wide: a long leap across the flats"),
    ("n06", 1.20, 1318.20, 400, "high in the air, arms spread (thumb cand. A_alt1 @1318.78)"),
    ("n06", 2.40, 1327.00, 560, "mid-air leap"),
    # n07 white shell packed with eggs
    ("n07", 0.31, 1351.40, 270, "John at the rocks, looks up"),
    ("n07", 1.31, 1359.00, 500, "a strange white shell on the rocks"),
    ("n07", 2.81, 1377.40, 560, "eggs inside the shell"),
    # n08 one cracks, hatchling crawls out
    ("n08", 0.00, 1375.05, 560, "John's face through the shell window"),
    ("n08", 1.20, 1382.70, 560, "an egg cracks"),
    ("n08", 2.20, 1386.45, 560, "a green hatchling breaks out"),
    ("n08", 3.45, 1417.55, 500, "John's shocked face (thumb cand. B_alt3 @1418.29)"),
    # n09 before he could get closer, the ground shakes
    ("n09", 0.36, 1388.00, 450, "John reaches closer"),
    ("n09", 2.36, 1426.35, 560, "riders on the horizon, dust"),
    # n10 four-armed warriors charge
    ("n10", 1.00, 1443.75, 560, "Tharks charge on their mounts"),
    ("n10", 2.10, 1446.95, 560, "a line of riders charging"),
    # n11 leaps into the rocks, they open fire
    ("n11", -0.12, 1428.00, 820, "John's tense face (thumb cand. B @1428.59)"),
    ("n11", 0.53, 1432.15, 520, "John launches into the rocks (thumb cand. A_alt3 @1432.89)"),
    ("n11", 1.58, 1435.35, 560, "he lands in the rocks"),
    ("n11", 2.23, 1434.60, 560, "a rider levels his rifle"),
    ("n11", 2.78, 1441.60, 680, "a shot hits beside John (thumb cand. B_alt1 @1441.98)"),
    ("n11", 3.58, 1450.05, 560, "muzzle flash"),
    # n12 leader orders them to stop
    ("n12", -0.07, 1445.25, 560, "Tars raises his arms: stop"),
    ("n12", 1.33, 1438.65, 560, "close: Tars Tarkas"),
    # n13 Tars Tarkas wants him alive
    ("n13", 1.24, 1474.40, 100, "Tars walks toward the rocks"),
    ("n13", 2.34, 1481.10, 1100, "John peeks over a rock"),
    # n14 no common language; points at his chest
    ("n14", 0.00, 1508.20, 270, "Tars over John's shoulder, talking"),
    ("n14", 1.30, 1518.90, 560, "John gestures, confused"),
    ("n14", 2.60, 1529.20, 560, "John points at himself"),
    ("clip1", 0.00, None, 560, "FILM LINE: 'I'm from Virginia.'"),
    # n15 called Virginia from then on
    ("clip1", 1.94, 1554.50, 270, "Tars answers"),
    ("n15", 2.40, 1566.60, 560, "John repeats the word"),
    # n16 how far from Virginia
    ("n15", 4.00, 1210.00, 560, "wide Martian desert"),
    ("n16", 1.19, 1569.50, 270, "Tars over John's shoulder"),
    ("n16", 2.19, 1263.00, 560, "wide: John tiny in the desert"),
    # n17 reveal: John Carter, Apache warriors, Arizona cave
    ("n17", 0.00, 1114.30, 450, "Arizona: John looks up at the cliffs"),
    ("n17", 1.40, 1101.50, 560, "Arizona canyon, wide"),
    ("n17", 2.70, 1105.20, 370, "John with his revolver by the cave"),
    ("n17", 4.10, 1117.95, 560, "the cave mouth"),
    # n18 glowing medallion, woke on Mars
    ("n18", -0.12, 1193.50, 560, "his hand on the glowing medallion"),
    ("n18", 1.28, 1206.95, 560, "blue tunnel, then waking"),
    ("n18", 2.68, 1244.50, 700, "bewildered on Mars (thumb cand. B_alt2 @1244.95)"),
    # n19 medallion = only way home
    ("n19", 0.23, 1184.40, 560, "the medallion glowing in the cave"),
    # n20 left in the moss; a green hand picks it up
    ("n20", 0.00, 1392.40, 750, "the medallion lying in the moss"),
    ("n20", 1.20, 1395.75, 560, "hooked on a rifle barrel"),
    ("n20", 2.40, 1399.60, 560, "a green hand reaches for it"),
    # n21 ordered to jump again
    ("n21", -0.12, 1572.65, 270, "Tars: jump"),
    ("n21", 1.18, 1576.40, 560, "John hesitates"),
    # n22 shot into the sky; rifles
    ("n22", -0.08, 1578.65, 560, "John springs up past Tars"),
    ("n22", 0.67, 1579.55, 540, "John high in the sky (thumb cand. A @1580.62)"),
    ("n22", 2.07, 1593.95, 560, "a Thark aims a long rifle"),
    ("n22", 2.82, 1593.25, 560, "through the scope: John"),
    # n23 Tars snatches him; sack of screaming hatchlings
    ("n23", -0.04, 1586.80, 560, "Tharks leap at John"),
    ("n23", 0.76, 1588.95, 560, "John grabs a rifle"),
    ("n23", 1.56, 1595.45, 560, "Tars grabs John"),
    ("n23", 2.51, 1596.65, 560, "John hauled off, shouting"),
    ("n23", 3.16, 1599.10, 560, "John dumped in the sack"),
    ("n23", 4.16, 1597.50, 560, "a screaming hatchling"),
    # n24 eighteen eggs unhatched (v3.1's "most chilling moment" line is cut in v4)
    ("n24", 0.00, 1380.10, 560, "unhatched eggs"),
    ("n24", 1.40, 1605.70, 560, "Tars, cold"),
    # n25 weak = not Thark
    ("n25", 0.00, 1407.30, 560, "hatchlings"),
    ("n25", 1.40, 1614.00, 560, "Tars"),
    # n26 leave nothing for the white apes
    ("n26", -0.12, 1602.95, 560, "Tars gives the order"),
    ("n26", 1.13, 1620.80, 560, "riders on the ridge"),
    ("n26", 2.53, 1384.00, 560, "the eggs left behind"),
    # n27 verdict: threw away the weak, kept the strong
    ("n27", 0.00, 1622.45, 560, "aerial: the tribe rides off"),
    ("n27", 1.60, 1616.70, 560, "John in the sack with the hatchlings"),
    # n28 John was a trophy
    ("n28", -0.12, 1619.40, 560, "John, a captive prize"),
    ("n28", 1.01, 2152.70, 560, "the Thark city crowd"),
    # n29 rival wants him dead, but Tars shows him off (v4: merges v3.1 n30+n31)
    ("n29", 0.50, 2120.35, 560, "Tal Hajus grabs John"),
    ("n29", 1.20, 2121.95, 560, "John in his grip"),
    ("n29", 1.72, 2123.30, 560, "the blade comes up"),
    ("n29", 2.68, 2133.20, 560, "Tars steps between them"),
    ("n29", 3.48, 2163.80, 560, "Tars spreads all four arms"),
    ("n29", 4.28, 2157.70, 560, "the whole tribe watches"),
    # n30 baby white ape? / rare animal called Virginia
    ("n30", 0.00, 2184.30, 560, "the crowd around John"),
    ("n30", 2.60, 2190.50, 560, "Tars presents him"),
    ("n30", 4.00, 2198.95, 560, "John's face"),
    # n31 jump for the crowd; John refuses
    ("n31", 0.00, 2201.90, 560, "Tars orders; John in the crowd"),
    ("n31", 1.30, 2204.40, 1120, "John stands his ground"),
    ("n31", 2.40, 2215.31, 560, "John's defiant face"),
    ("n31", 3.85, 2217.40, 560, "the Tharks stare him down"),
    # n32 Tars slams him into the dirt
    ("n32", 0.00, 2227.05, 700, "Tars strides at John"),
    ("n32", 0.70, 2229.45, 560, "Tars grabs him"),
    ("n32", 1.80, 2232.65, 560, "and hurls him down"),
    ("n32", 2.40, 2233.85, 560, "John hits the dirt"),
    # n33 night: a young Thark woman, a strange drink
    ("n33", 0.00, 2280.50, 560, "John chained at night"),
    ("n33", 1.00, 2284.20, 560, "Sola, a young Thark woman"),
    ("n33", 2.00, 2292.50, 560, "she pours the drink into his mouth"),
    # ---- v4 Woola section (shots from WOOLA_WATCH.md, crops checked on ruler frames) ----
    # n34 no idea what it was about to do to him
    ("n34", 0.00, 2289.20, 480, "warped POV: Sola, 'the voice of Barsoom'"),
    ("n34", 1.00, 2296.50, 600, "Sola leans close to John"),
    # n35 wakes chained; a huge toad-faced beast creeps in, growling
    ("n35", 0.00, 2311.50, 560, "John wakes, chained to the wall"),
    ("n35", 1.00, 2316.50, 540, "wide: hatchlings asleep on him"),
    ("n35", 1.70, 2324.40, 300, "John hears the growl"),
    ("n35", 2.30, 2331.60, 1080, "the beast emerges from the dark archway"),
    ("n35", 3.30, 2336.50, 1120, "the beast steps into the doorway light"),
    # n36 instead of attacking, flops across the exit and yawns (the yawn runs under n37 "eat him")
    ("n36", 0.00, 2334.00, 320, "John presses back against the wall"),
    ("n36", 1.20, 2342.20, 1120, "the beast flops down across the doorway"),
    ("n36", 2.68, 2352.00, 840, "the beast's huge toothy yawn"),
    # n38 it was there to guard him
    ("n38", 0.00, 2343.72, 1120, "the beast lying across the exit, watching"),
    # n39 dozes off; John snaps his chains and leaps across the ruins
    ("n39", 0.00, 2358.70, 750, "the beast dozes off, snoring"),
    ("n39", 1.40, 2349.05, 680, "John snaps the wrist chain"),
    ("n39", 2.55, 2362.45, 760, "the torchlit rampart across the ruins"),
    ("n39", 3.15, 2364.92, 440, "John leaps across the chasm"),
    # n40 the second he landed, the beast was already there (>=1 s source skips keep the run under 5 s)
    ("n40", 0.15, 2367.11, 760, "John lands; the beast is already there"),
    ("n40", 2.25, 2369.26, 560, "deadpan: the beast panting"),
    ("clip2", 0.00, None, 500, "FILM LINE: 'How the hell did you...'"),
    # n41 ran, jumped walls, launched into the sky; the beast always first
    ("clip2", 2.00, 2377.05, 300, "John runs straight into the beast"),
    ("n41", 0.56, 2383.80, 560, "John vaults over a stone wall"),
    ("n41", 1.60, 2387.76, 520, "John launches himself into the sky"),
    ("n41", 3.34, 2389.62, 500, "the beast streaks across the sand"),
    ("n41", 4.18, 2398.10, 460, "the beast already on top of the rock"),
    # n42 jumps up to a window high above the Thark camp
    ("n42", 0.00, 2400.95, 1120, "John looks up at the temple"),
    ("n42", 0.80, 2402.85, 560, "John leaps up toward the temple window"),
    ("n42", 2.00, 2406.34, 800, "John perched in the high window"),
    # n43 the beast chases him into the crowd, barking up at his hiding spot
    ("n43", 0.00, 2404.40, 560, "the beast streaks up the torchlit ramp"),
    ("n43", 1.14, 2413.35, 580, "the beast bursts into the crowd"),
    ("n43", 2.04, 2415.30, 440, "the beast barks up at John"),
    ("n43", 2.96, 2412.72, 1050, "John reacts in the window"),
    # n44 the warriors surround it and beat it with sticks
    ("n44", 0.00, 2417.40, 560, "warriors grab and strike the beast"),
    ("n44", 0.90, 2420.38, 480, "high angle: warriors beat the beast"),
    ("n44", 2.02, 2421.54, 760, "warriors swing their sticks"),
    # n45 John could have stayed hidden
    ("n45", 0.00, 2419.31, 720, "John watches in horror"),
    ("n45", 1.00, 2422.69, 640, "John shouts 'Stop it!' (muted)"),
    # n46 leaps down, hits one warrior just once
    ("n46", 0.49, 2423.53, 900, "John leaps down off the ledge"),
    ("n46", 1.29, 2425.30, 600, "one punch (2426.22): the warrior is thrown back"),
    # n47 flew backward, never got up
    ("n47", -0.58, 2428.65, 440, "pan up from the fallen warrior to Tars rising"),
    ("n47", 0.62, 2429.95, 60, "Tars stares"),
    ("clip3", -0.76, 2432.94, 650, "John looks at Tars (runs into the film line)"),
    ("clip3", 0.00, None, 650, "FILM LINE (head): John's face to the cut at 2433.90"),
    ("clip3", 0.20, 2433.90, 0, "FILM LINE: Tars, 'You killed him with one blow.'"),
    # n48 sting: he understood every word
    ("clip3", 1.90, 2436.70, 560, "the Tharks close in"),
    ("n48", 0.70, 2438.45, 560, "John realizes he understood"),
]


def wav_dur(p: Path) -> float:
    with wave.open(str(p)) as f:
        return f.getnframes() / f.getframerate()


def placement() -> tuple[list[dict], float]:
    items, t, prev = [], 0.0, None
    for k in ORDER:
        if prev is not None:
            t += GAP_CLIP if (k in CLIPS or prev in CLIPS) else GAP_NARR
        if k in CLIPS:
            d = CLIPS[k]["out"] - CLIPS[k]["in"]
            items.append({"id": k, "type": "orig", "at": round(t, 4), "end": round(t + d, 4), **CLIPS[k]})
        else:
            d = wav_dur(HERE / f"media/vo/{k}.wav")
            items.append({"id": k, "type": "narr", "at": round(t, 4), "end": round(t + d, 4), "duration": round(d, 4)})
        t += d
        prev = k
    return items, round(t + TAIL, 4)


def snap(t: float) -> float:
    return round(round(t * FPS) / FPS, 4)


def build_video(items: list[dict], total: float, cuts: list[float]) -> tuple[list[dict], list[str]]:
    pos = {i["id"]: i for i in items}
    rows = []
    for anchor, off, src_in, x, note in SHOTS:
        start = pos[anchor]["at"] + off
        orig = None
        if anchor in CLIPS:
            if src_in is None:
                src_in = CLIPS[anchor]["in"] + off
            if 0 <= off < CLIPS[anchor]["out"] - CLIPS[anchor]["in"] - 0.01:
                orig = anchor
        rows.append((start, src_in, x, note, orig))
    warns, video = [], []
    for i, (start, src_in, x, note, orig) in enumerate(rows):
        t0 = snap(start)
        t1 = snap(rows[i + 1][0]) if i + 1 < len(rows) else snap(total)
        d = round(t1 - t0, 4)
        if d <= 0.3:
            warns.append(f"shot {i} '{note}' too short ({d:.2f}s)")
        src_out = round(src_in + d, 4)
        inside = [c for c in cuts if src_in + 0.04 < c < src_out - 0.04]
        if inside and not orig:
            warns.append(f"shot {i} @{t0:.2f} '{note}' crosses source cut(s) {inside}")
        clip = {"id": f"v{i:03d}", "source": "s1", "in": round(src_in, 4), "out": src_out,
                "crop": {"x": int(x), "y": 0, "w": 800, "h": 800}, "note": note}
        if orig:
            clip.update({"audio": "keep", "audio_gain": CLIP_AUDIO_GAIN, "keep_windows": [[round(src_in, 4), src_out]], "orig": orig})
        else:
            clip["audio"] = "mute"
        video.append(clip)
    # orig clips must land exactly on their placement
    for o in CLIPS:
        segs = [v for v in video if v.get("orig") == o]
        t_start = sum(v["out"] - v["in"] for v in video[:video.index(segs[0])])
        if abs(t_start - pos[o]["at"]) > 0.04:
            warns.append(f"{o} starts at {t_start:.3f}s but its audio is placed at {pos[o]['at']:.3f}s")
        if abs(segs[-1]["out"] - CLIPS[o]["out"]) > 0.04:
            warns.append(f"{o} ends at source {segs[-1]['out']:.3f}, expected {CLIPS[o]['out']}")
    return video, warns


# ---------- captions: Yandou feathered left-to-right wipe ----------
FONT = HERE / "media/fonts/Montserrat-ExtraBoldItalic.ttf"
FONT_NAME, FONT_SIZE, SPACING = "Montserrat ExtraBold", 30, 1.0
LINE_Y = (652, 688)   # two-line block; a one-line block sits at 670
MAX_LINE, MAX_BLOCK = 28, 50
N_FEATHER = 6


def norm(t: str) -> list[str]:
    return re.findall(r"[a-z0-9']+", t.lower())


def word_times(text: str, words: list[dict], at: float) -> list[tuple[str, float, float]]:
    """Script words with absolute times, aligned to Whisper words; unmatched words are interpolated."""
    disp = text.split()
    sw = [(norm(w) or [""])[0] for w in disp]
    ww = [(norm(w["w"]) or [""])[0] for w in words]
    times: list[tuple[float, float] | None] = [None] * len(disp)
    for tag, a0, a1, b0, b1 in SequenceMatcher(None, sw, ww, autojunk=False).get_opcodes():
        if tag == "equal" or (tag == "replace" and a1 - a0 == b1 - b0):
            for k in range(a1 - a0):
                times[a0 + k] = (words[b0 + k]["s"], words[b0 + k]["e"])
    known = [i for i, v in enumerate(times) if v]
    for i, v in enumerate(times):
        if v is None:
            lo = max([k for k in known if k < i], default=None)
            hi = min([k for k in known if k > i], default=None)
            s = times[lo][1] if lo is not None else 0.0
            e = times[hi][0] if hi is not None else (words[-1]["e"] if words else 0.5)
            times[i] = (s, max(s + 0.05, e))
    return [(disp[i], at + times[i][0], at + times[i][1]) for i in range(len(disp))]


def split_blocks(wt: list[tuple[str, float, float]]) -> list[list[tuple[str, float, float]]]:
    clauses, cur = [], []
    for w in wt:
        cur.append(w)
        if w[0].endswith(","):
            clauses.append(cur)
            cur = []
    if cur:
        clauses.append(cur)
    blocks, cur = [], []
    ln = lambda ws: len(" ".join(x[0] for x in ws))
    for c in clauses:
        if cur and ln(cur + c) > MAX_BLOCK:
            blocks.append(cur)
            cur = []
        if ln(c) > MAX_BLOCK:  # split a long clause evenly
            n = -(-ln(c) // MAX_BLOCK)
            size = -(-len(c) // n)
            for k in range(0, len(c), size):
                part = c[k:k + size]
                if cur and ln(cur + part) > MAX_BLOCK:
                    blocks.append(cur)
                    cur = []
                cur = cur + part
        else:
            cur = cur + c
    if cur:
        blocks.append(cur)
    return blocks


def split_lines(block):
    if len(" ".join(x[0] for x in block)) <= MAX_LINE or len(block) == 1:
        return [block]
    best, cut = 1e9, 1
    for k in range(1, len(block)):
        a, b = len(" ".join(x[0] for x in block[:k])), len(" ".join(x[0] for x in block[k:]))
        score = max(a, b) + (0 if block[k - 1][0].endswith(",") else 3)
        if score < best:
            best, cut = score, k
    return [block[:cut], block[cut:]]


def ass_time(t: float) -> str:
    cs = int(round(max(0.0, t) * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def build_captions(items: list[dict], words: dict) -> tuple[str, list[dict]]:
    from PIL import ImageFont
    font = ImageFont.truetype(str(FONT), FONT_SIZE)

    def width(s: str) -> float:
        return font.getlength(s) + SPACING * max(0, len(s) - 1)

    narr = [i for i in items if i["type"] == "narr"]
    segs = {s["id"]: s["text"] for s in json.loads((HERE / "media/vo/segments.json").read_text(encoding="utf-8"))["segments"]}
    events, srt_rows = [], []
    for idx, it in enumerate(narr):
        wt = word_times(segs[it["id"]], words[it["id"]], it["at"])
        blocks = split_blocks(wt)
        nxt = items[items.index(it) + 1] if items.index(it) + 1 < len(items) else None
        sent_end = it["end"] + 0.10 if (nxt is None or nxt["type"] == "orig") else nxt["at"]
        for b, block in enumerate(blocks):
            b0 = it["at"] if b == 0 else block[0][1]
            b1 = blocks[b + 1][0][1] if b + 1 < len(blocks) else sent_end
            lines = split_lines(block)
            ys = (670,) if len(lines) == 1 else LINE_Y
            srt_rows.append({"start": round(b0, 3), "end": round(b1, 3), "text": " / ".join(" ".join(w[0] for w in ln) for ln in lines)})
            for ln, y in zip(lines, ys):
                txt = " ".join(w[0] for w in ln).upper().replace("\\", "")
                w = width(txt)
                xl, xr = 540 - w / 2 - 4, 540 + w / 2 + 8  # +italic overhang
                feather = max(30.0, 0.18 * w)
                ts, te = max(b0, ln[0][1]) - b0, max(b0, ln[-1][2]) - b0  # reveal window, relative to block start
                te = max(te, ts + 0.12)
                e0, e1 = xl, xr + feather
                ms0, ms1 = int(ts * 1000), int(te * 1000)

                def clip_tags(off: float) -> str:
                    a, z = e0 - off, e1 - off
                    return f"\\clip(0,0,{a:.0f},1080)\\t({ms0},{ms1},\\clip(0,0,{z:.0f},1080))"
                base = f"\\an5\\pos(540,{y})\\fsp{SPACING:g}\\bord0\\shad0"
                # soft shadow
                events.append((2, b0, b1, f"{{{base}\\pos(542,{y + 2})\\1c&H000000&\\1a&H80&\\blur4{clip_tags(feather * 0.5)}}}{txt}"))
                # feathered fill: N layers, trailing layer opaque
                for j in range(N_FEATHER):
                    off = feather * j / N_FEATHER
                    alpha = "&H00&" if j == N_FEATHER - 1 else "&H80&"
                    events.append((3 + j, b0, b1, f"{{{base}\\1c&HF5F5F5&\\1a{alpha}{clip_tags(off)}}}{txt}"))
    head = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Wipe,{FONT_NAME},{FONT_SIZE},&H00F5F5F5,&H00F5F5F5,&H00000000,&H00000000,-1,-1,0,0,100,100,{SPACING:g},0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    body = "".join(f"Dialogue: {l},{ass_time(a)},{ass_time(b)},Wipe,,0,0,0,,{t}\n" for l, a, b, t in events)
    return head + body, srt_rows


def tmix_windows(video: list[dict], every: int = 6) -> list[float]:
    """Cut times that get a short motion-blur smear: action cuts, roughly 1 in `every`."""
    cuts, t = [], 0.0
    for v in video[:-1]:
        t += v["out"] - v["in"]
        cuts.append(round(t, 3))
    action = ("launch", "leap", "sky", "hurls", "grabs", "springs", "charg", "punch", "lands", "tumbles", "rides")
    picks = [round(sum(v["out"] - v["in"] for v in video[:i + 1]), 3)
             for i, v in enumerate(video[:-1]) if any(a in video[i + 1]["note"].lower() for a in action)
             and not video[i + 1].get("orig") and not v.get("orig")]
    target = max(1, len(cuts) // every)
    return picks[:target] if len(picks) >= target else picks


def main() -> None:
    items, total = placement()
    cuts = json.loads((HERE / "media/scene_cuts.json").read_text())["cuts"]
    video, warns = build_video(items, total, cuts)
    words = json.loads((HERE / "media/vo/words.json").read_text())
    ass, srt_rows = build_captions(items, words)
    (HERE / "media/captions.ass").write_text(ass, encoding="utf-8")

    smears = tmix_windows(video)
    smear_expr = "+".join(f"between(t,{c - 0.001:.3f},{c + 0.10:.3f})" for c in smears)
    night = next(v for v in items if v["id"] == "n35")["at"]  # from John waking in the dark nursery (source ~2310 s on)
    smear = f"split[pv_a][pv_b];[pv_b]tmix=frames=4[pv_m];[pv_a][pv_m]overlay=enable='{smear_expr}'" if smears else "null"
    post_vf = ",".join([
        smear,
        f"eq=gamma=1.35:contrast=1.04:enable='gte(t,{night:.2f})'",   # the Woola night stretch is near-black in the source
        "colorlevels=romin=0.07:gomin=0.07:bomin=0.07",             # Yandou edit grade: lifted blacks
        "unsharp=5:5:0.55:5:5:0.0",                                 # light sharpening
    ])
    narration = [{"id": i["id"], "at": i["at"], "file": f"media/vo/{i['id']}.wav", "duration": i["duration"], "gain": 1.0}
                 for i in items if i["type"] == "narr"]
    tl = {
        "schema_version": 3,
        "meta": {"title": "John Carter Short (Ra Movie Recaps)", "script": "v4 draft 2",
                 "voice": {"engine": "fish", "model": "s2.1-pro-free", "consent": "synthetic"}},
        "canvas": {"width": 1080, "height": 1080, "fps": "30"},
        "sources": {"s1": SRC, "bed": "media/bgm/desert_signal_loop.wav"},
        "video": video,
        "audio": {
            "narration": narration,
            # The track (167.5 s, 86 bpm, bar 2.7907 s) fades from ~153.5 s, so it is spliced on a bar line:
            # b1 plays it as-is up to the end of the 7-bar "return" phrase (133.97 -> 153.50); b2 restarts that
            # phrase (downbeat 133.97 lands on 153.50, n42) and its natural fade falls under the n48 sting.
            "bgm": [{"id": "b1", "source": "bed", "in": 0.0, "at": 0.0, "out": BED_SPLICE, "loop": False,
                     "gain": 0.166, "fade_in": 0.3, "fade_out": 0.08},
                    {"id": "b2", "source": "bed", "in": 133.90, "at": round(BED_SPLICE - 0.07, 4), "out": total, "loop": False,
                     "gain": 0.166, "fade_in": 0.05, "fade_out": 0.6}],
            "sfx": [],
        },
        # Captions removed (user decision, 2026-12-03). media/captions.ass is still generated if they come back:
        # restore "subtitles_ass": "media/captions.ass" and the subtitle_style font_file.
        "subtitles": [],
        "post_vf": post_vf,
        "mix": {"target_lufs": -7.6, "true_peak_dbtp": -1.0,
                "pre_master_af": "acompressor=threshold=-24dB:ratio=4:attack=5:release=100:knee=4:makeup=4,alimiter=limit=0.35:attack=3:release=60:level=false",
                "duck": {"under_narration": 1.0, "bgm_under_narration": 0.083, "fade_s": 0.25, "bridge_s": 0.5}},
    }
    (HERE / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding="utf-8")

    # ---- report ----
    spans, t = [], 0.0
    for v in video:
        d = v["out"] - v["in"]
        spans.append({**v, "duration": d, "timeline_start": t})
        t += d
    long_clips, runs, stats = _check_copyright_cuts(spans)
    dups = _check_duplicate_clips(spans)
    durs = sorted(s["duration"] for s in spans)
    print(f"runtime {total:.2f}s | {len(video)} clips | median {durs[len(durs) // 2]:.2f}s | max {durs[-1]:.2f}s | "
          f"<3s {100 * sum(d < 3 for d in durs) / len(durs):.0f}% | smears {len(smears)}")
    print(f"copyright: clips>=5s {len(long_clips)} runs>=5s {len(runs)} dups {len(dups)} stats {stats}")
    for d in dups:
        print("  DUP", d)
    for r in runs:
        print("  RUN", r)
    for w in warns:
        print("  WARN", w)
    print(f"captions: {len(srt_rows)} blocks")


if __name__ == "__main__":
    main()
