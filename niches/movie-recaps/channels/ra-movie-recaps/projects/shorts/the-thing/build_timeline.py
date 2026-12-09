"""Cut list for The Thing Short (script v1), checked against the copyright cutting rules.

Run from the repo root:
    uv run python niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/the-thing/build_timeline.py [--wpm 246.25] [--md]

The SHOTS table below is the edit. Each row is pinned to a word of a narration line (or an offset into a film line)
and runs until the next row, so the pictures move with the voice when it is re-timed.

Until media/vo/nXX.wav exist, every narration line is placed at its estimated length at --wpm (246.25 = the Fish pace
measured on Gods of Egypt; John Carter ran 236). A word cue sits at its share of the line's characters. Once the VO
exists, its measured lengths replace the estimates. This script doesn't write timeline.json yet: that comes at step 6
of CHANNEL.md "New Short", with the music, the mix and the film-line gains.

The report uses check.py's own copyright functions (clip length, 3.0 s forward skips, reused footage, rewinds) and
adds: each shot's slack before it would break a rule, crops off the frame, dark windows and source shot cuts crossed.
"""
from __future__ import annotations

import argparse
import bisect
import re
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
sys.path.insert(0, str(REPO / ".agents/skills/video-editor/scripts"))
from check import (  # noqa: E402
    MAX_CLIP_S, _check_copyright_cuts, _check_duplicate_clips, _check_rewinds, _check_short_forward_skips,
)

SRC = r"D:\Movies\Movies\The.Thing.2011.720p.Bluray.mkv.mkv"  # 1280x536, 23.976 fps; English audio is 0:a:1
FPS = 30
SRC_W, CROP = 1280, 536  # square crop of the 536-px-high frame, scaled to 1080
GAP_NARR, GAP_CLIP, TAIL = 0.12, 0.20, 0.30
CAP = 1.95  # stay under the 2.0 s rule with a frame of margin
SKIP = 3.05  # forward skips need >= 3.0 s; plan with margin
# User decision 2026-12-08 (BRIEF.md §3): for this project an unsplit shot may run up to ~4 s where it plays better.
# Only rows marked hold=True use it. check.py still reports them at Gate 4; the gate log records the acceptance.
HOLD_CAP = 3.95

# Script v1 (SCRIPT_NOTES.md), narration only. Numbers are spelled out the way the voice says them.
LINES = {
    "n01": "Mid-flight, this man's face suddenly split down the middle, and a second mouth full of teeth tore its way out.",
    "n02": "Turns out he wasn't a man at all, but a creature frozen in the ice for one hundred thousand years.",
    "n03": "And it could copy any living thing, cell by cell.",
    "n04": "But there was one thing it couldn't copy: metal.",
    "n05": "Minutes before takeoff, a young scientist named Kate had found four bloody tooth fillings next to a shower full of blood.",
    "n06": "Someone had been copied, and the copy had spat them out.",
    "n07": "When the helicopter lifted off, she ran out into the snow, screaming at it to stop.",
    "n08": "The pilot saw her and turned around.",
    "n09": "In the back, the creature was still playing human.",
    "n10": "But as they came down to land, it stopped pretending.",
    "n11": "Tentacles burst out of its chest, and the helicopter flipped right over the camp before crashing behind the mountains.",
    "n12": "Then Kate checked the shower again and froze.",
    "n13": "Someone had wiped the blood spotless.",
    "n14": "Another copy was still inside the camp, and it could be anyone.",
    "n15": "Kate warned everyone, but with the radio dead, the camp leader sent two men to drive to the next base.",
    "n16": "Only one person seemed to believe her, a woman named Juliette.",
    "n17": "She said the radio operator, one of the men leaving, had come out of the showers with a rag.",
    "n18": "So Juliette took Kate to hide the vehicle keys.",
    "n19": "Kate counted them.",
    "n20": "But there were only four.",
    "n21": "Behind her, bones started cracking, and Juliette's chest split wide open.",
    "n22": "The only person on Kate's side was the creature itself.",
    "n23": "Kate knocked a shelf onto it and ran.",
    "n24": "A man poked his head into the hallway, and it ran him straight through.",
    "n25": "By the time a flamethrower arrived, it was on top of him, fusing its body into his.",
    "n26": "The flames chased it into the kitchen, where it screamed under the sprinklers until it finally dropped.",
    "n27": "But who else had been copied?",
    "n28": "So Kate turned the fillings into a test.",
    "n29": "Anyone with metal in their teeth had to be human.",
    "n30": "With a flamethrower aimed at the room, she shone a flashlight into every mouth.",
    "n31": "But the young assistant didn't have a single filling.",
    "n32": "Kate sent him to the wall.",
    "n33": "The head scientist's fillings were porcelain, not metal.",
    "n34": "The radio operator, the one Juliette blamed, had spotless teeth.",
    "n35": "And the camp leader didn't even open his mouth.",
    "n36": "He just closed his eyes and walked over to join them.",
    "n37": "Now four men stood against the wall.",
    "n38": "And one of them wasn't human.",
}
# Film lines (English only). Spoken in-out from WATCH.md §3; clip4 re-measured by Claude on the audio envelope
# (speech 3712.78-3714.1, then room tone), so it ends before the film's 3714.59 cut instead of flashing 3 frames of Kate.
CLIPS = {
    "clip1": {"in": 2526.00, "out": 2527.75, "text": "Griggs: \"No, no, everything's fine.\""},  # Gemini VO_NOTES: was 2525.60-2527.10
    "clip2": {"in": 2937.40, "out": 2938.70, "text": "Kate: \"You said there were five?\""},
    "clip3": {"in": 3028.70, "out": 3030.10, "text": "Kate: \"Burn it!\""},
    "clip4": {"in": 3712.70, "out": 3714.25, "text": "Adam: \"So I'm gonna get killed because I floss?\""},
}
ORDER = ([f"n{i:02d}" for i in range(1, 10)] + ["clip1"] + [f"n{i:02d}" for i in range(10, 21)] + ["clip2"]
         + [f"n{i:02d}" for i in range(21, 26)] + ["clip3"] + [f"n{i:02d}" for i in range(26, 32)] + ["clip4"]
         + [f"n{i:02d}" for i in range(32, 39)])
# Too dark or unreadable in the square (WATCH.md §5, plus Claude's frame checks 2026-12-08).
DARK = [(1980.0, 1982.5), (2063.4, 2064.5), (2210.0, 2216.0), (2222.4, 2225.5), (2364.0, 2366.8), (2468.0, 2468.7),
        (2474.6, 2478.0), (2885.0, 2888.0), (2893.0, 2896.0), (2964.0, 2968.4), (2969.3, 2970.6), (2970.7, 2971.9), (2973.2, 2974.6),
        (2982.9, 2984.6),
        (2988.3, 2988.6), (2999.3, 2999.6), (3090.7, 3095.9)]
# Shot cuts cuts.csv missed, seen on Claude's frame checks (approximate): creature -> Kate pulling the shelves.
EXTRA_CUTS = [2962.96]  # agent C frame timestamps: the creature shot runs through 2962.918, Kate from 2962.96 (was 2962.7)

# (anchor, cue, source in, crop x, note[, hold])
#   cue: 0 = the line's start; a word ("the#2" = its 2nd use) = where that word starts; "end" = a film line's end;
#        a number = seconds into a film line. src None = the film line's own picture at that point.
#   crop x: left edge of the 536-px square in the 1280-px frame (0-744; 372 = centre).
SHOTS: list[tuple] = [
    # n01 HOOK: mid-flight, his face splits; a second mouth tears out
    ("n01", 0, 2554.00, 420, "HOOK: Griggs's face rips open down the middle and hinges into a maw (unsplit; ends on the 2556.85 cut)", True),
    ("n01", "and", 2559.92, 420, "the split-faced creature rears up roaring (3.07 s skip; ends before the chest burst)"),
    ("n01", "tore", 2557.80, 180, "Olav screams, mouth wide open (back to the shot between)"),
    # n02 twist: not a man; a creature frozen for 100,000 years
    ("n02", 0, 2132.48, 310, "v1.3 pick v003 A: Henrik's copied face and open eye inside the peeled sac"),
    ("n02", "but", 1163.68, 372, "v1.3 pick v004 A: the creature's silhouette frozen inside the glowing ice block"),
    ("n02", "for", 1151.58, 372, "v1.3 pick v005 B: a crewman and Kate peer down into the ice block"),
    # n03 rule 1: it copies any living thing, cell by cell
    ("n03", 0, 2237.92, 470, "v1.3 pick v006 A: Kate looks into the microscope"),
    ("n03", "cell", 2259.95, 372, "v1.3 pick v007 A: microscope POV, spiky alien cells around human cells"),
    # n04 rule 2: but not metal
    ("n04", 0, 2174.50, 372, "forceps lift a titanium plate from beside Henrik's arm"),
    ("n04", "it", 2202.45, 300, "Kate holds up the gleaming plate (hero)"),
    # n05 step back: Kate, four bloody fillings, a shower full of blood
    ("n05", 0, 2359.10, 440, "the helicopter: Griggs lifts Olav aboard"),
    ("n05", "a", 2375.60, 372, "Kate splashes her face at the sink"),
    ("n05", "four", 2383.55, 487, "four bloody fillings on the floor (her POV)"),
    ("n05", "next", 2434.15, 372, "blood seeping from under the shower curtain"),
    ("n05", "full", 2457.15, 372, "the blood-drenched shower"),
    # n06 someone was copied; the copy spat them out
    ("n06", 0, 2422.10, 332, "Kate touches her own teeth as it clicks"),
    ("n06", "and", 2406.80, 432, "the bloody fillings in a tissue (hero macro)"),
    # n07 liftoff; she runs out screaming
    ("n07", 0, 2469.40, 382, "the helicopter lifts off"),
    ("n07", "she", 2479.40, 372, "Kate bursts out into the snow"),
    ("n07", "screaming", 2484.30, 100, "Kate waves her arms, screaming (she drifts left-centre to right-centre)"),
    # n08 the pilot sees her and turns around
    ("n08", 0, 2492.90, 300, "from the helicopter: Kate waving far below"),
    ("n08", "and", 2514.00, 200, "Carter decides to land"),
    # n09 in the back, the creature plays human
    ("n09", 0, 2520.40, 200, "Olav, trembling, in the back"),
    ("n09", "the#2", 2409.40, 40, "Griggs in the cabin, calm (earlier shot)"),
    ("clip1", 0, None, 400, "FILM LINE: Griggs, 'No, no, everything's fine.'"),
    ("clip1", 1.3333, None, 200, "FILM LINE continues over the film's own cut (2527.316): the helicopter coming down outside"),
    # n10 as they come down, it stops pretending
    ("clip1", "end", 2530.80, 372, "Kate watches the helicopter come down"),
    ("n10", "it", 2549.35, 380, "Griggs freezes; his forehead cracks"),
    # n11 tentacles; the helicopter flips over the camp and crashes
    ("n11", 0, 2561.60, 372, "tentacles burst from the creature's chest"),
    ("n11", "and", 2568.85, 372, "the helicopter rolls upside down over the camp"),
    ("n11", "over", 2573.40, 372, "it careens nose-down past the station roof"),
    ("n11", "before", 2579.50, 372, "it plunges toward the ridge"),
    # n12 Kate checks the shower again and freezes
    ("n12", 0, 2656.60, 372, "Kate checks the shower stalls"),
    ("n12", "and", 2667.00, 372, "Kate freezes"),
    # n13 wiped spotless
    ("n13", 0, 2664.50, 540, "the shower drain, wiped spotless"),
    # n14 another copy is inside the camp; it could be anyone
    ("n14", 0, 2803.40, 372, "Kate: 'It is still here.'"),
    ("n14", "inside", 2593.20, 372, "the mountains above the camp"),
    ("n14", "and", 2750.85, 160, "Peder and Juliette, disbelieving (she turns toward Karl at the end)"),
    # n15 she warns them; radio dead; the camp leader sends two men away
    ("n15", 0, 2791.60, 372, "Kate: 'Listen!'"),
    ("n15", "but", 2633.10, 372, "Colin bursts in: the radio's dead"),
    ("n15", "the#2", 2815.50, 372, "Edvard orders Lars and Colin out"),
    ("n15", "to", 2690.20, 372, "Lars, one of the two"),
    # n16 only one believer: Juliette
    ("n16", 0, 2834.60, 372, "Kate, alone"),
    ("n16", "a", 2869.50, 532, "Juliette: 'I saw Colin coming from the showers' (one shot over her name and 'She said')"),
    # n17 she blames the radio operator
    ("n17", "the", 2599.50, 440, "Colin at the radio, headset on"),
    ("n17", "one", 2888.00, 60, "Colin packing his duffel bag to leave (dim, YAVG ~48)"),
    ("n17", "come", 2660.10, 450, "the shower room: Kate between hanging towels"),
    # n18 the keys
    ("n18", 0, 2908.40, 532, "Juliette offers to show Kate the keys"),
    ("n18", "to", 2923.40, 400, "the storage room: Kate under the lamp, Juliette behind (dim)"),
    # n19-n20 she counts; only four
    ("n19", 0, 2933.75, 530, "Kate's hand counting keys in the drawer (dim)"),
    ("n20", 0, 2931.50, 532, "Juliette, blank, watching"),
    ("clip2", 0, None, 680, "FILM LINE: Kate, 'You said there were five?' (her lit profile centred; dark shot, lift shadows in polish)"),
    # n21 CLIMAX: bones crack behind her; Juliette's chest splits open
    ("clip2", "end", 2947.70, 480, "behind Kate, Juliette stands, then her head snaps back and claws push out (ends before the 2949.738 cut)"),
    ("n21", 1.60, 2959.95, 352, "Juliette's torso splits open, full of tentacles (hero; lands just before 'and Juliette's chest')"),
    # n22 the only person on her side was the creature
    ("n21", "open", 2957.60, 220, "Kate, frozen in terror, tentacles blurred in front (from 'open', into n22)"),
    ("n22", "was", 2978.05, 600, "the creature's fanged maw lunges at the lens"),
    # n23 a shelf; she runs
    ("n23", 0, 2963.00, 250, "Kate grabs the shelving, screaming (after the film's cut at 2962.96)"),
    ("n23", "shelf", 2968.42, 700, "the creature thrashes in the toppled racks, a white jug falling"),
    ("n23", "ran", 2974.647, 480, "Kate bursts out of the storage room into the hallway (runs into the next row at the film's cut, 2975.472)"),
    # n24 Karl looks out; it runs him through
    ("n24", "his", 2975.48, 660, "Karl pokes his head out of a doorway (contiguous with the row before, across the film's cut)"),
    ("n24", "hallway", 2981.10, 200, "tentacles burst out through Karl's back"),
    ("n24", "straight", 2985.50, 372, "Karl screams, tendrils around him"),
    # n25 the flamethrower arrives; it is fusing into him
    ("n25", 0, 3000.30, 230, "Lars, carrying the flamethrower"),
    ("n25", "flamethrower", 3007.80, 372, "the flamethrower lights beside Kate"),
    ("n25", "it", 3019.45, 330, "the creature over Karl, plunging tendrils into his chest"),
    ("n25", "fusing", 3023.85, 330, "Juliette's face upside down beside the claws (hero)"),
    ("clip3", 0, None, 510, "FILM LINE: Kate, 'Burn it!'"),
    ("clip3", 0.58, None, 400, "FILM LINE continues over the creature's lunge (the film's own cut, 3029.28)"),
    # n26 chased into the kitchen; sprinklers; it drops
    ("clip3", "end", 3038.45, 372, "the burning creature whips a tentacle across the hall"),
    ("n26", "into", 3049.00, 372, "the kitchen: it thrashes in the flames, sprinklers on"),
    ("n26", "under", 3061.00, 210, "the flame jet under the sprinklers"),
    ("n26", "until", 3070.50, 372, "it rears up and collapses"),
    # n27 who else?
    ("n27", 0, 3601.70, 492, "Kate: 'There might be another way' (dark corpse shot dropped, CUT_REVIEW #9)"),
    # n28 the fillings become a test
    ("n28", 0, 2773.20, 462, "the bloody fillings on the map table"),
    ("n28", "into", 3631.10, 372, "Peder hands Kate his flashlight"),
    # n29 metal means human
    ("n29", 0, 3649.85, 472, "Lars's open mouth: metal fillings (hero)"),
    ("n29", "had", 3656.20, 372, "Kate: 'Lars has fillings. So he's human.'"),
    # n30 a flamethrower on the room; a flashlight in every mouth
    ("n30", 0, 3719.45, 372, "Lars aims the flamethrower across the room"),
    ("n30", "she", 3676.00, 650, "flashlight into Peder's open mouth (after the 3675.922 cut)"),
    ("n30", "into", 3694.50, 650, "flashlight into Jonas's mouth"),
    # n31 the assistant has no fillings
    ("n31", 0, 3660.30, 372, "Adam, alarmed"),
    ("n31", "didn't", 3735.00, 650, "Adam opens his mouth"),
    ("clip4", -0.33, 3712.367, 300, "Kate, as Adam starts (10 frames before clip4; runs on into its own picture)"),
    ("clip4", 0, None, 300, "FILM LINE: Adam, 'So I'm gonna get killed because I floss?' (starts over Kate)"),
    ("clip4", 0.45, None, 590, "FILM LINE continues on Adam (the film's own cut, 3713.13)"),
    # n32 sent to the wall
    ("clip4", "end", 3739.50, 372, "Kate, devastated"),
    ("n32", "him", 3756.50, 280, "Adam walks past Kate to the wall between two flamethrowers"),
    # n33 porcelain
    ("n33", 0, 3765.80, 372, "Sander argues"),
    ("n33", "fillings", 3776.80, 550, "Kate, about to shout 'Open your mouth!'"),
    ("n33", "porcelain", 3780.70, 250, "Sander: 'They're porcelain.'"),
    # n34 the radio operator Juliette blamed: spotless teeth
    ("n34", 0, 3800.20, 500, "Colin scoffs"),
    ("n34", "the#2", 2883.00, 532, "callback: Juliette, who blamed him"),
    ("n34", "had", 3813.00, 512, "Colin's open mouth: clean teeth"),
    # n35 the camp leader won't open his mouth
    ("n35", 0, 3835.60, 372, "Kate raises the flashlight to the camp leader"),
    ("n35", "didn't", 3828.00, 530, "Edvard, mouth shut"),
    # n36 he closes his eyes and walks over
    ("n36", 0, 3840.00, 530, "Edvard closes his eyes"),
    ("n36", "and", 3845.36, 450, "Edvard walks over to the others"),
    # n37-n38 EXIT: four men at the wall; one isn't human
    ("n37", 0, 3853.00, 372, "the suspects face the flamethrowers"),
    ("n38", 0, 3847.00, 295, "ENDING: all four suspects in one frame (Sander, Edvard, Adam, Colin)"),
]


def wav_dur(p: Path) -> float:
    with wave.open(str(p)) as f:
        return f.getnframes() / f.getframerate()


def line_dur(k: str, wpm: float) -> tuple[float, bool]:
    p = HERE / f"media/vo/{k}.wav"
    if p.exists():
        return wav_dur(p), True
    return len(LINES[k].split()) / wpm * 60, False


def placement(wpm: float) -> tuple[dict[str, dict], float, bool]:
    items, t, prev, measured = {}, 0.0, None, True
    for k in ORDER:
        if prev is not None:
            t += GAP_CLIP if (k in CLIPS or prev in CLIPS) else GAP_NARR
        if k in CLIPS:
            d = CLIPS[k]["out"] - CLIPS[k]["in"]
        else:
            d, m = line_dur(k, wpm)
            measured &= m
        items[k] = {"at": t, "dur": d}
        t += d
        prev = k
    return items, t + TAIL, measured


def cue_offset(anchor: str, cue, dur: float) -> float:
    if isinstance(cue, (int, float)):
        return float(cue)
    if cue == "end":
        return dur
    word, _, nth = cue.partition("#")
    n = int(nth or 1)
    text = LINES[anchor]
    hits = [m.start() for m in re.finditer(r"\S+", text) if re.sub(r"[^\w']", "", m.group()).lower() == word.lower()]
    if len(hits) < n:
        raise SystemExit(f"cue '{cue}' not found in {anchor}: {text}")
    return dur * hits[n - 1] / len(text)


def snap(t: float) -> float:
    return round(round(t * FPS) / FPS, 4)


def build(wpm: float) -> tuple[list[dict], float, bool]:
    items, total, measured = placement(wpm)
    rows = []
    for row in SHOTS:
        anchor, cue, src_in, x, note = row[:5]
        hold = len(row) > 5 and row[5]
        start = items[anchor]["at"] + cue_offset(anchor, cue, items[anchor]["dur"])
        orig = None
        if anchor in CLIPS:
            off = start - items[anchor]["at"]
            if src_in is None:  # on the frame grid, so a film line split across the film's own cut stays contiguous
                src_in = CLIPS[anchor]["in"] + snap(start) - snap(items[anchor]["at"])
            if 0 <= off < CLIPS[anchor]["out"] - CLIPS[anchor]["in"] - 0.01:
                orig = anchor
        rows.append({"start": start, "in": src_in, "x": x, "note": note, "hold": hold, "orig": orig, "anchor": anchor,
                     "cue": cue})
    clips = []
    for i, r in enumerate(rows):
        t0 = snap(r["start"])
        t1 = snap(rows[i + 1]["start"]) if i + 1 < len(rows) else snap(total)
        d = round(t1 - t0, 4)
        clips.append({"id": f"v{i:03d}", "source": "s1", "in": round(r["in"], 4), "out": round(r["in"] + d, 4),
                      "duration": d, "timeline_start": t0, **{k: r[k] for k in ("x", "note", "hold", "orig", "anchor", "cue")}})
    return clips, total, measured


def report(clips: list[dict], total: float, measured: bool, cuts: list[float], wpm: float, md: bool) -> int:
    fails, warns = [], []
    # Slack: how much longer each shot could run before it breaks a rule (cap, its source shot, the next skip).
    for i, c in enumerate(clips):
        cap = HOLD_CAP if c["hold"] else CAP
        lim = c["in"] + cap
        if not c["orig"]:
            k = bisect.bisect_right(cuts, c["in"] + 0.05)
            if k < len(cuts):
                lim = min(lim, cuts[k] - 0.02)
        if i + 1 < len(clips):
            nx = clips[i + 1]
            contiguous = abs(nx["in"] - c["out"]) < 1 / 60  # a film line running on across the film's own cut
            if nx["in"] > c["in"] and not contiguous:
                lim = min(lim, nx["in"] - SKIP)
        c["slack"] = round(lim - c["out"], 2)
        if c["slack"] < 0:
            fails.append(f"{c['id']} {c['note']}: over its limit by {-c['slack']:.2f}s")
        elif c["slack"] < 0.15:
            warns.append(f"{c['id']} {c['note']}: only {c['slack']:.2f}s slack")
        if not 0 <= c["x"] <= SRC_W - CROP:
            fails.append(f"{c['id']} crop x {c['x']} is off the frame (0-{SRC_W - CROP})")
        if c["duration"] < 0.4:
            warns.append(f"{c['id']} {c['note']}: short ({c['duration']:.2f}s)")
        for a, b in DARK:
            ov = min(c["out"], b) - max(c["in"], a)
            if ov > 0.05:
                warns.append(f"{c['id']} {c['note']}: {ov:.2f}s inside dark window {a}-{b}")
        inside = [x for x in cuts if c["in"] + 0.08 < x < c["out"] - 0.08]
        if inside and not c["orig"]:
            warns.append(f"{c['id']} {c['note']}: crosses source cut(s) {inside}")
    for o, spec in CLIPS.items():  # film lines must keep their own audio, start to end
        segs = [c for c in clips if c["orig"] == o]
        if not segs or abs(segs[0]["in"] - spec["in"]) > 0.04 or abs(segs[-1]["out"] - spec["out"]) > 0.04:
            fails.append(f"{o} picture doesn't run {spec['in']}-{spec['out']}")

    long_clips, runs, _ = _check_copyright_cuts(clips)
    skips = _check_short_forward_skips(clips)
    dups = _check_duplicate_clips(clips)
    rewinds = _check_rewinds(clips, cuts)
    holds = {c["id"] for c in clips if c["hold"]}
    for lc in long_clips:
        (warns if lc["id"] in holds else fails).append(
            f"{lc['id']} runs {lc['timeline_duration_s']}s (>= {MAX_CLIP_S}s)" + (" [approved hold]" if lc["id"] in holds else ""))
    fails += [f"contiguous run {r}" for r in runs] + [f"forward skip < 3.0s: {s}" for s in skips]
    fails += [f"reused footage: {d}" for d in dups]
    warns += [f"rewind into the same shot: {r}" for r in rewinds]

    durs = sorted(c["duration"] for c in clips)
    mode = "measured VO" if measured else f"estimated VO at {wpm:g} wpm"
    print(f"{mode}: runtime {total:.2f}s | {len(clips)} shots | median {durs[len(durs) // 2]:.2f}s | "
          f"min {durs[0]:.2f}s | max {durs[-1]:.2f}s | holds {len(holds)} | min slack {min(c['slack'] for c in clips):.2f}s")
    if md:
        print("\n| # | At | Len | Line, cue | Source in-out | Crop x | Slack | Shot |\n|---|---|---|---|---|---|---|---|")
        for c in clips:
            cue = c["cue"] if isinstance(c["cue"], str) else ("start" if c["cue"] == 0 else f"+{c['cue']}s")
            tag = " **(hold)**" if c["hold"] else (" (film line)" if c["orig"] else "")
            print(f"| {c['id'][1:]} | {c['timeline_start']:.2f} | {c['duration']:.2f} | {c['anchor']}, {cue} | "
                  f"{c['in']:.2f}-{c['out']:.2f} | {c['x']} | {c['slack']:.2f} | {c['note']}{tag} |")
    for k, lst in (("FAIL", fails), ("WARN", warns)):
        for x in lst:
            print(f"  {k} {x}")
    print(f"{len(fails)} fail(s), {len(warns)} warning(s)")
    return 1 if fails else 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--wpm", type=float, default=246.25, help="voice pace for lines without a VO file")
    ap.add_argument("--md", action="store_true", help="print the cut list as a markdown table")
    a = ap.parse_args()
    cuts = sorted([float(x) for x in (HERE / "cuts.csv").read_text().split()] + EXTRA_CUTS)
    clips, total, measured = build(a.wpm)
    sys.exit(report(clips, total, measured, cuts, a.wpm, a.md))


if __name__ == "__main__":
    main()
