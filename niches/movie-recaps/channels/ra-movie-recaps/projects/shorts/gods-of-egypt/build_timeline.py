"""Build timeline.json for the Gods of Egypt Short (script v2).

Run from the repo root:  uv run python niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/gods-of-egypt/build_timeline.py

Inputs: media/vo/n*.wav (measured durations), media/scene_cuts.json (source cut list, source seconds),
media/bgm/bed_a1_from4.40_env.wav (take A1 from 4.40 s with the gain envelope in media/bgm/bed_a1_env_filter.txt).
The SHOTS table below is the edit: each row is pinned to a narration or film line (anchor + offset)
and runs until the next row, so re-voiced lines move their pictures with them.
Captions are not burned in here; they are rendered separately with tools/captions.
"""
from __future__ import annotations

import json
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[6]
sys.path.insert(0, str(REPO / ".agents/skills/video-editor/scripts"))
from check import (  # noqa: E402
    MAX_CLIP_S, _check_copyright_cuts, _check_duplicate_clips, _check_rewinds, _check_short_forward_skips,
)

SRC = r"D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv"
FPS = 30
GAP_NARR, GAP_CLIP, TAIL = 0.12, 0.20, 0.50
# Film lines: Gemini's trimmed points (VO_NOTES.md "Clips"), audio gain from its raw RMS to ~-21 dBFS.
CLIPS = {
    "clip1": {"in": 697.12, "out": 699.06, "gain_db": 19.2, "text": "Set: \"I think someone heard you.\""},
    "clip2": {"in": 774.64, "out": 776.06, "gain_db": 21.3, "text": "Set: \"I love you, too, brother.\""},
    "clip3": {"in": 894.38, "out": 896.14, "gain_db": 17.2, "text": "Set: \"I thought your sight was perfect.\""},
    "clip4": {"in": 1022.90, "out": 1024.44, "gain_db": 19.1, "text": "Set: \"You're not fit to be King.\""},
}
ORDER = ([f"n{i:02d}" for i in range(1, 12)] + ["clip1"] + [f"n{i:02d}" for i in range(12, 20)] + ["clip2"]
         + [f"n{i:02d}" for i in range(20, 29)] + ["clip3"] + [f"n{i:02d}" for i in range(29, 35)] + ["clip4"]
         + [f"n{i:02d}" for i in range(35, 42)])
# G0.3 trailer shots inside or near the segment (MEDIA_NOTES.md §1, film seconds).
TRAILER = [(545.0, 546.9), (696.3, 696.8), (700.8, 701.2), (720.1, 721.3), (732.5, 734.0), (882.2, 882.6), (899.7, 903.4),
           (941.4, 942.5), (944.9, 946.0), (950.2, 951.1), (958.2, 959.5), (962.5, 963.7), (965.0, 966.4),
           (969.3, 971.1), (973.1, 973.8), (974.6, 975.1), (980.9, 981.5), (982.8, 984.2), (1008.5, 1012.1),
           (1022.3, 1023.7), (1023.7, 1025.8), (1034.9, 1035.5), (1040.0, 1040.7), (1078.6, 1080.0)]

# (anchor id, offset s from the anchor's start, source in s, crop x of the 800x800 window in the 1920x800 frame, note)
# Each row runs until the next row. A row anchored inside a film line (0 <= offset < its length) carries that
# line's audio; src None = the clip's own in-point. Every source jump forward between neighbours is >= 3.0 s.
SHOTS: list[tuple] = [
    # n01 hook: this god, seconds from the crown
    ("n01", 0.00, 939.35, 440, "flash-forward: Horus in his golden god form, standing in the arena (later in the same shot as v069; trailer starts 941.4)"),
    ("n01", 1.60, 623.733, 560, "the crown on its cushion, on 'from being crowned' (push-in; ends 3 s before v002)"),
    # n02 flash-forward: his own uncle ripped out his eyes
    ("n02", 0.00, 628.267, 300, "Horus looks up at the crown, then turns to the voice (close-up, ends before the 629.21 cut)"),
    ("n02", 0.93, 1032.60, 560, "flash-forward: Set over Horus"),
    ("n02", 2.16, 1043.30, 450, "flash-forward: the glowing eyes in Set's hand"),
    # n03 rule: taller than men, gold, monsters at will
    ("n03", 0.00, 466.90, 460, "gods walk among mortals"),
    ("n03", 1.65, 951.25, 560, "a winged golden god clashes with a beast in flight"),
    ("n03", 3.20, 943.00, 600, "a god turns into a beast (before trailer 944.9)"),
    # n04 Horus, the arena, his father the king, the throne
    ("n04", -0.12, 611.70, 560, "Horus walks up to the throne"),
    ("n04", 1.40, 449.90, 560, "the packed arena"),
    ("n04", 3.20, 596.50, 740, "his father, the king"),
    ("n04", 4.60, 608.30, 560, "the winged throne"),
    # n05 plant: his lover, the Goddess of Love
    ("n05", 0.00, 471.30, 560, "Hathor arrives at the coronation"),
    ("n05", 1.30, 477.90, 510, "Hathor, Goddess of Love"),
    # n06 the crown is lifted; a voice shouts wait
    ("n06", 0.00, 625.60, 500, "Horus kneels as the crown is lifted"),
    ("n06", 1.60, 630.28, 500, "a figure strides down the aisle"),
    # n07 Set, God of the Desert
    ("n07", 0.00, 635.40, 460, "Set strides through the crowd"),
    ("n07", 1.50, 655.40, 270, "Set"),
    # n08 three days; the arena laughs
    ("n08", 0.00, 645.90, 450, "Set jokes with his brother"),
    ("n08", 1.70, 643.70, 270, "the king laughs"),
    ("n08", 3.20, 682.50, 560, "the crowd cheers"),
    # n09 hugs his brother, praises his nephew
    ("n09", 0.00, 641.90, 560, "Set hugs his brother"),
    ("n09", 1.15, 657.40, 510, "Set hugs Horus"),
    # n10 the gift: a hunting horn
    ("n10", 0.00, 661.60, 400, "Set offers a gift"),
    ("n10", 1.80, 672.40, 450, "the hunting horn"),
    ("n10", 3.50, 677.20, 650, "Horus holds the horn"),
    # n11 he blows it; someone shouts back
    ("n11", 0.00, 687.00, 100, "Horus kneels and blows the horn"),
    ("n11", 1.60, 691.70, 560, "the crowd roars"),
    ("clip1", 0.00, None, 600, "FILM LINE: Set, 'I think someone heard you.'"),
    # n12 thousands of soldiers march in (picture after clip1: >= 702.06)
    ("clip1", 1.94, 702.10, 560, "the army marches through the gates"),
    ("n12", 1.60, 715.80, 560, "red-armoured soldiers march in"),
    ("n12", 3.10, 709.00, 560, "the army between the golden statues"),
    # n13-n14 verdict: never a gift, a signal
    ("n13", 0.30, 724.20, 320, "Set smirks"),
    ("n13", 1.70, 680.50, 650, "the horn raised high"),
    # n15 the challenge
    ("n15", 0.00, 741.90, 650, "Set levels his spear"),
    ("n15", 1.25, 749.60, 460, "'Fight me.'"),
    # n16 reveal: a thousand years, the Nile vs burning sand
    ("n16", 0.00, 734.10, 800, "the crowned king, facing camera (between cuts 734.07 and 735.57; after trailer 732.5-734.0)"),
    ("n16", 1.45, 429.30, 560, "the green land along the Nile"),
    ("n16", 3.30, 440.00, 560, "the king's city"),
    ("n16", 4.30, 756.00, 510, "Set, bitter: '1,000 years of peace'"),
    # n17 he came to take everything
    ("n17", 0.00, 729.50, 560, "soldiers fill the arena"),
    ("n17", 1.30, 767.20, 560, "Set"),
    # n18 the king refuses
    ("n18", 0.00, 765.30, 600, "the king: 'I won't fight.'"),
    # n19 'I love you'; the hug (picture before clip2 must end <= 771.64 or be earlier footage)
    ("n19", 0.00, 760.50, 560, "the brothers face each other"),
    ("n19", 1.60, 770.30, 800, "the king steps toward Set"),
    ("n19", 2.60, 769.00, 900, "the king walks up to Set (reverse angle; earlier footage, clip2 follows)"),
    ("clip2", 0.00, None, 450, "FILM LINE: Set, 'I love you, too, brother.'"),
    # n20 the dagger (cutaway first: the stab is < 3 s after clip2 in the film)
    ("clip2", 1.42, 772.32, 400, "the embrace"),
    ("n20", 0.53, 776.15, 520, "the blade goes in, the king reels (no smear)"),
    # n21 the king collapses; his crown hits the floor; the arena
    ("n21", -0.05, 782.05, 560, "the king falls"),
    ("n21", 1.30, 779.55, 520, "his crown hits the floor"),
    ("n21", 2.50, 786.90, 560, "the crowd, stunned"),
    # n22-n23 verdict: trust, not battle
    ("n22", 0.00, 780.85, 540, "Set with the dagger"),
    ("n22", 1.10, 826.80, 510, "Set"),
    ("n23", 0.98, 771.44, 700, "Set's face over the king's shoulder as they embrace"),
    # n24 Set spreads his arms before the throne
    ("n24", 0.00, 794.00, 510, "Set spreads his arms before the throne"),
    ("n24", 1.80, 798.90, 510, "'King of all Egypt!'"),
    ("n24", 3.20, 803.40, 560, "the arena"),
    # n25 bow or die
    ("n25", 0.00, 819.40, 400, "soldiers force the crowd to kneel"),
    # n26 Horus holds his dying father
    ("n26", 0.00, 842.20, 520, "Horus holds his dying father"),
    # n27 the spear
    ("n27", 0.00, 874.42, 960, "Horus, armed, squares up to Set"),
    ("n27", 0.93, 885.85, 650, "Horus looks back at Set"),
    ("n27", 1.93, 890.60, 600, "he hurls it; fire bursts on Set's shield (throw + impact kept as one beat; ends before the wide at 892.35)"),
    # n28 Set blocks it and laughs (earlier footage: clip3 follows)
    ("n28", 0.34, 886.97, 560, "Set behind his shield, mocking"),
    ("n28", 1.52, 875.45, 420, "Set, smug (earlier footage: clip3 follows)"),
    ("clip3", 0.00, None, 560, "FILM LINE: Set, 'I thought your sight was perfect.'"),
    # n29 they fight on; the taunt
    ("clip3", 1.76, 907.55, 560, "they fight on"),
    ("n29", 1.10, 915.90, 480, "blows on the dais"),
    ("n29", 2.20, 923.25, 200, "Set faces Horus: 'Are you so sure you're his son?'"),
    # n30 that was it
    ("n30", 0.00, 933.40, 560, "Horus, furious"),
    # n31 the transformations (non-trailer parts only)
    ("n31", 0.00, 937.30, 560, "Horus's golden armour forms"),
    ("n31", 1.91, 954.31, 560, "winged Horus over the arena"),
    ("n31", 3.79, 946.15, 500, "Set transforms (after trailer 946.0)"),
    ("n31", 5.02, 996.02, 560, "the black beast, red eyes"),
    ("n31", 5.85, 1005.37, 560, "winged Horus and the beast clash"),
    # n32 pillars, sky, the crowd flees
    ("n32", -0.13, 977.30, 560, "pillars come crashing down"),
    ("n32", 1.50, 961.15, 560, "the gods tear across the sky"),
    ("n32", 2.70, 984.90, 560, "the crowd runs screaming"),
    # n33 Set is stronger; Horus crashes down
    ("n33", 0.00, 966.80, 560, "Set overpowers Horus"),
    ("n33", 1.50, 1007.30, 560, "Horus falls (before trailer 1008.5)"),
    ("n33", 2.64, 1015.95, 560, "Hathor, horrified, as he hits the floor"),
    # n34 Set, human again, stands over him (earlier footage last: clip4 follows)
    ("n34", -0.05, 1014.40, 620, "Set walks out of his beast form, human again"),
    ("n34", 1.40, 1018.90, 560, "Set walks up to stand over him"),
    ("n34", 3.17, 1012.14, 600, "Horus broken on the marble floor (tail of the shot the trailer uses to 1012.1)"),
    ("clip4", 0.00, None, 450, "FILM LINE: Set, 'You're not fit to be King.' (trailer picture, < 2 s)"),
    # n35 he tears out the eyes
    ("clip4", 1.54, 1029.10, 560, "Set pins Horus down"),
    ("n35", 0.90, 1035.75, 560, "Set tears out his eyes"),
    ("n35", 2.60, 1041.35, 380, "the glowing eyes"),
    ("n35", 4.00, 991.60, 560, "the eyes that let him transform"),
    # n36 Horus screams; Set holds them
    ("n36", 0.00, 1052.60, 60, "blinded Horus screams, hands over his eyes"),
    ("n36", 1.28, 1045.12, 250, "Set's hand draws the glowing eyes away"),
    ("n36", 2.16, 1049.05, 560, "Set looks down at the eyes in his palm"),
    # n37 the staff
    ("n37", 0.00, 1054.90, 480, "Set raises his staff"),
    ("n37", 1.94, 1049.867, 450, "Hathor, horrified, just before she screams (ends before the 1050.84 cut; replaces Set from behind)"),
    # n38 someone screams his name
    ("n38", 0.80, 1057.45, 560, "Hathor screams 'Set!' (ends at the 1058.35 cut)"),
    # n39 Set looks at the Goddess of Love; he lets Horus live
    ("n38", 1.72, 1062.00, 560, "Set turns to look"),
    ("n39", 1.40, 1066.90, 560, "the Goddess of Love"),
    ("n39", 2.70, 1071.90, 400, "Set lowers his staff"),
    # n40 blind, an apology to his dead father
    ("n40", 0.00, 1076.00, 510, "Horus, blind"),
    ("n40", 1.80, 1053.92, 60, "blinded Horus"),
    ("n40", 2.66, 848.60, 500, "his dead father"),
    # n41 open loop: what his lover gave up
    ("n41", 0.00, 1069.40, 480, "Hathor kneels"),
    ("n41", 1.70, 1050.85, 760, "Hathor"),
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
        if d < 0.4:
            warns.append(f"shot {i} '{note}' short ({d:.2f}s)")
        src_out = round(src_in + d, 4)
        inside = [c for c in cuts if src_in + 0.08 < c < src_out - 0.08]
        if inside and not orig:
            warns.append(f"shot {i} @{t0:.2f} '{note}' crosses source cut(s) {inside}")
        clip = {"id": f"v{i:03d}", "source": "s1", "in": round(src_in, 4), "out": src_out,
                "crop": {"x": int(x), "y": 0, "w": 800, "h": 800}, "note": note}
        if orig:
            g = round(10 ** (CLIPS[orig]["gain_db"] / 20), 3)
            clip.update({"audio": "keep", "audio_gain": g, "keep_windows": [[round(src_in, 4), src_out]], "orig": orig})
        else:
            clip["audio"] = "mute"
        video.append(clip)
    for o in CLIPS:  # film lines must land exactly on their placement
        segs = [v for v in video if v.get("orig") == o]
        t_start = sum(v["out"] - v["in"] for v in video[:video.index(segs[0])])
        if abs(t_start - pos[o]["at"]) > 0.04:
            warns.append(f"{o} starts at {t_start:.3f}s but its audio is placed at {pos[o]['at']:.3f}s")
        if abs(segs[-1]["out"] - CLIPS[o]["out"]) > 0.04:
            warns.append(f"{o} ends at source {segs[-1]['out']:.3f}, expected {CLIPS[o]['out']}")
    return video, warns


def tmix_windows(video: list[dict], every: int = 6) -> list[float]:
    """Cut times that get a short motion-blur smear: action cuts, roughly 1 in `every`."""
    action = ("march", "dagger", "falls", "hurls", "flight", "beast", "transform", "pillars", "sky", "runs",
              "overpowers", "strides", "armour", "strikes", "blows on", "fight on")
    picks, t = [], 0.0
    for i, v in enumerate(video[:-1]):
        t += v["out"] - v["in"]
        nxt = video[i + 1]
        if (any(a in nxt["note"].lower() for a in action) and "no smear" not in nxt["note"].lower()
                and not nxt.get("orig") and not v.get("orig")):
            picks.append(round(t, 3))
    return picks[:max(1, len(video) // every)]


def trailer_report(video: list[dict]) -> tuple[list[str], list[str]]:
    hits, adjacent = [], []
    flags = []
    for v in video:
        ov = sum(max(0.0, min(v["out"], b) - max(v["in"], a)) for a, b in TRAILER)
        flags.append(ov > 0.05)
        if ov > 0.05:
            hits.append(f"{v['id']} {v['in']:.2f}-{v['out']:.2f} ({ov:.2f}s trailer) {v['note']}")
    for i in range(len(video) - 1):
        if flags[i] and flags[i + 1]:
            adjacent.append(f"{video[i]['id']} + {video[i + 1]['id']}")
    return hits, adjacent


def main() -> None:
    items, total = placement()
    cuts = json.loads((HERE / "media/scene_cuts.json").read_text())["cuts"]
    video, warns = build_video(items, total, cuts)

    smears = tmix_windows(video)
    smear_expr = "+".join(f"between(t,{c - 0.001:.3f},{c + 0.10:.3f})" for c in smears)
    smear = f"split[pv_a][pv_b];[pv_b]tmix=frames=4[pv_m];[pv_a][pv_m]overlay=enable='{smear_expr}'" if smears else "null"
    post_vf = ",".join([
        smear,
        "colorlevels=romin=0.07:gomin=0.07:bomin=0.07",  # Yandou edit grade: lifted blacks
        "unsharp=5:5:0.55:5:5:0.0",                     # light sharpening
    ])
    narration = [{"id": i["id"], "at": i["at"], "file": f"media/vo/{i['id']}.wav", "duration": i["duration"], "gain": 1.0}
                 for i in items if i["type"] == "narr"]
    tl = {
        "schema_version": 3,
        "meta": {"title": "Gods of Egypt Short (Ra Movie Recaps)", "script": "v2 (approved 2026-12-07)",
                 "voice": {"engine": "fish", "model": "s2.1-pro-free", "consent": "synthetic"}},
        "canvas": {"width": 1080, "height": 1080, "fps": "30"},
        "sources": {"s1": SRC, "bed": "media/bgm/bed_a1_from4.40_env.wav"},
        "video": video,
        "audio": {
            "narration": narration,
            # Take A1 ("Ominous Pulse") cut from 4.40 s, so its drop (track 48.0 s) lands on n12 (43.6 s).
            # Envelope baked into the WAV: +7 dB under the hook to 17.8 s (ramp to 0 by 19.5 s, when the bass enters),
            # -1.5 dB across the peak (91.4-129.2 s) and a further -2 dB around clip4 (114.8-116.6 s).
            "bgm": [{"id": "b1", "source": "bed", "in": 0.0, "at": 0.0, "out": round(narration[-1]["at"] + narration[-1]["duration"] + 0.05, 3), "loop": False,
                     "gain": 0.263, "fade_in": 0.05, "fade_out": 0.5}],  # ends just after n41 and fades while still ducked, so the ducker never releases into a swell
            "sfx": [],
        },
        "subtitles": [],
        "post_vf": post_vf,
        "mix": {"target_lufs": -6.9, "true_peak_dbtp": -1.0,
                "pre_master_af": "acompressor=threshold=-24dB:ratio=4:attack=5:release=100:knee=4:makeup=4,alimiter=limit=0.35:attack=3:release=60:level=false",
                "duck": {"under_narration": 1.0, "bgm_under_narration": 0.132, "fade_s": 0.25, "bridge_s": 0.5}},
    }
    (HERE / "timeline.json").write_text(json.dumps(tl, indent=1, ensure_ascii=False), encoding="utf-8")

    # ---- report ----
    spans, t = [], 0.0
    for v in video:
        d = v["out"] - v["in"]
        spans.append({**v, "duration": d, "timeline_start": t})
        t += d
    long_clips, runs, stats = _check_copyright_cuts(spans)
    skips = _check_short_forward_skips(spans)
    dups = _check_duplicate_clips(spans)
    rewinds = _check_rewinds(spans, cuts)
    tr_hits, tr_adj = trailer_report(video)
    durs = sorted(s["duration"] for s in spans)
    print(f"runtime {total:.2f}s | {len(video)} clips | median {durs[len(durs) // 2]:.2f}s | min {durs[0]:.2f}s | "
          f"max {durs[-1]:.2f}s | smears {len(smears)}")
    print(f"copyright: clips>={MAX_CLIP_S}s {len(long_clips)} | runs {len(runs)} | forward skips<3s {len(skips)} | "
          f"dups {len(dups)} | rewinds {len(rewinds)} | trailer clips {len(tr_hits)} | adjacent trailer pairs {len(tr_adj)}")
    for k, lst in (("LONG", long_clips), ("RUN", runs), ("SKIP", skips), ("DUP", dups), ("REWIND", rewinds),
                   ("TRAILER", tr_hits), ("TRAILER-ADJ", tr_adj), ("WARN", warns)):
        for x in lst:
            print(f"  {k}", x)


if __name__ == "__main__":
    main()
