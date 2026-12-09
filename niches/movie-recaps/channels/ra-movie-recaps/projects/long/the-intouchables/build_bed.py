"""Build the looped music bed for the edit from the Lyria take.

Follows the verdict in BGM_PROMPT.md: use 1.0-176.0 s of the take, level the
~7 dB swells, cut 800-3000 Hz so the bed stays out of the voice band, loop with
4 s equal-power crossfades, fade out over the last 4 s. The bed is normalised
to -23 LUFS; its level under the narration is set in the editor (see the
printout), so it stays adjustable there.

    uv run python build_bed.py
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
SRC = HERE / "media/bgm/warm_horizon.mp3"
OUT_DIR = HERE / "media/bgm"
TIMELINE = HERE / "timeline.json"

LOOP_IN, LOOP_OUT, XFADE, FADE_OUT, FADE_IN = 1.0, 176.0, 4.0, 4.0, 0.5
BED_LUFS = -23.0
UNDER_VO_LU = 19.0  # static gap; ducking adds ~3 dB under speech -> ~22 dB


def ebur128(path: Path) -> dict:
    err = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    ).stderr
    tail = err[err.rfind("Summary:"):]
    get = lambda key: float(re.search(rf"{key}:\s+(-?[\d.]+)", tail).group(1))
    return {"I": get("I"), "LRA": get("LRA"), "peak": get("Peak")}


def main() -> None:
    t = json.loads(TIMELINE.read_text(encoding="utf-8"))
    total = t["cards"][-1]["end"]
    # A new file per length: the editor links to the old one, so it is never overwritten under it.
    out = OUT_DIR / f"bed_loop_{total:.0f}s.wav"
    seg = LOOP_OUT - LOOP_IN
    copies = 1
    while seg + (copies - 1) * (seg - XFADE) < total:
        copies += 1

    chain = [
        f"[0:a]atrim={LOOP_IN}:{LOOP_OUT},asetpts=PTS-STARTPTS,"
        "equalizer=f=1500:t=o:w=2:g=-4,dynaudnorm=f=1000:g=21:m=4,"
        f"asplit={copies}" + "".join(f"[c{i}]" for i in range(copies))
    ]
    prev = "c0"
    for i in range(1, copies):
        chain.append(f"[{prev}][c{i}]acrossfade=d={XFADE}:c1=qsin:c2=qsin[x{i}]")
        prev = f"x{i}"
    chain.append(
        f"[{prev}]atrim=0:{total:.4f},afade=t=in:d={FADE_IN},"
        f"afade=t=out:st={total - FADE_OUT:.4f}:d={FADE_OUT}[pre]"
    )
    tmp = out.with_suffix(".tmp.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(SRC),
         "-filter_complex", ";".join(chain), "-map", "[pre]", "-c:a", "pcm_s16le", str(tmp)],
        check=True,
    )
    pre = ebur128(tmp)
    gain = BED_LUFS - pre["I"]
    subprocess.run(
        ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", str(tmp),
         "-af", f"volume={gain:.2f}dB", "-c:a", "pcm_s16le", str(out)],
        check=True,
    )
    tmp.unlink()
    raw = ebur128(SRC)
    bed = ebur128(out)
    print(f"{out.name}: copies={copies}  length={total:.3f}s")
    print(f"take: I={raw['I']} LUFS  LRA={raw['LRA']} LU")
    print(f"bed:  I={bed['I']} LUFS  LRA={bed['LRA']} LU  peak={bed['peak']} dBFS")
    print(f"editor gain for {UNDER_VO_LU:.0f} LU under the narration: VO_LUFS - {UNDER_VO_LU:.0f} - ({bed['I']})")


if __name__ == "__main__":
    main()
