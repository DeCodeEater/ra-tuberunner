"""Write captions/captions.json for tools/captions (Remotion wipe captions) from timeline.json.

Run from the repo root:  uv run python niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/gods-of-egypt/make_captions.py

Word times are estimated, not recognised: inside each narration WAV (silence-trimmed TTS, even pace) every word gets
time in proportion to its syllables. Each comma is pinned to the real pause found in the WAV nearest its estimate
(Gemini's cut review, 2026-12-07, found the fixed-pause estimate running up to 0.39 s early at commas); words between
pinned pauses are spread by syllables again. Blocks are one spoken phrase (split at commas,
at most MAX_BLOCK characters), as in Yandou's captions. No captions over the film lines.
"""
from __future__ import annotations

import array
import json
import math
import re
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_BLOCK = 44      # characters per caption block (two lines of ~22, or one line)
COMMA_PAUSE = 0.12  # s of the WAV taken by the pause after a comma
SPOKEN = {"Horus's": "Horus-es"}  # syllable counting only


def syllables(word: str) -> int:
    w = re.sub(r"[^a-z]", "", SPOKEN.get(word, word).lower())
    if not w:
        return 1
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(1, n)


def wav_pauses(path: Path, frame_s: float = 0.01, rel_db: float = -32.0, min_s: float = 0.08) -> list[tuple[float, float]]:
    """Internal pauses (start, end) in seconds: 10 ms frames whose RMS sits rel_db below the loud frames."""
    with wave.open(str(path)) as w:
        assert w.getsampwidth() == 2, "16-bit WAV expected"
        sr, ch = w.getframerate(), w.getnchannels()
        data = array.array("h", w.readframes(w.getnframes()))
    if ch > 1:
        data = array.array("h", data[::ch])
    n = int(sr * frame_s)
    rms = [math.sqrt(sum(x * x for x in data[i:i + n]) / n) for i in range(0, len(data) - n, n)]
    loud = sorted(rms)[int(len(rms) * 0.9)] or 1.0
    thr = loud * 10 ** (rel_db / 20)
    out, start = [], None
    for i, r in enumerate(rms):
        if r < thr and start is None:
            start = i
        elif r >= thr and start is not None:
            if (i - start) * frame_s >= min_s and start > 0:
                out.append((start * frame_s, i * frame_s))
            start = None
    return out


def spread(words: list[str], t0: float, t1: float) -> list[dict]:
    weights = [syllables(w) + 0.5 for w in words]  # +0.5: every word has an onset/coda cost
    unit = (t1 - t0) / sum(weights)
    out, t = [], t0
    for w, k in zip(words, weights):
        out.append({"text": w.upper(), "start": round(t, 4), "end": round(t + unit * k, 4)})
        t += unit * k
    return out


def word_times(text: str, at: float, dur: float, pauses: list[tuple[float, float]] | None = None) -> list[dict]:
    words = text.split()
    commas = [i for i, w in enumerate(words[:-1]) if w.endswith(",")]
    # first pass: syllable estimate with a fixed comma pause, to know roughly where each comma falls
    est, t = [], 0.0
    unit = (dur - COMMA_PAUSE * len(commas)) / sum(syllables(w) + 0.5 for w in words)
    for i, w in enumerate(words):
        t += unit * (syllables(w) + 0.5)
        est.append(t)
        t += COMMA_PAUSE if i in commas else 0.0
    # pin each comma to the nearest unused real pause (in order, within 0.6 s)
    anchors, used, last = [], set(), 0.0
    for i in commas:
        cands = [(abs((a + b) / 2 - est[i]), k) for k, (a, b) in enumerate(pauses or [])
                 if k not in used and a > last and abs((a + b) / 2 - est[i]) < 0.6]
        if cands:
            k = min(cands)[1]
            used.add(k)
            anchors.append((i, *pauses[k]))
            last = pauses[k][1]
    out, w0, t0 = [], 0, 0.0
    for i, a, b in anchors:
        out += spread(words[w0:i + 1], at + t0, at + a)
        w0, t0 = i + 1, b
    out += spread(words[w0:], at + t0, at + dur)
    if not anchors and commas:  # no pause found: fall back to the fixed-pause estimate
        out, t = [], at
        for i, w in enumerate(words):
            d = unit * (syllables(w) + 0.5)
            out.append({"text": w.upper(), "start": round(t, 4), "end": round(t + d, 4)})
            t += d + (COMMA_PAUSE if i in commas else 0.0)
    return out


WEAK_END = {"THE", "A", "AN", "OF", "TO", "HIS", "HER", "AND", "BOTH", "FROM", "INTO", "ONTO", "WITH", "AT", "IN",
            "ON", "FOR", "THAT", "WHAT", "BY", "BEING", "WAS", "HAD", "HE", "SET", "OVER", "WHILE", "IF", "EVEN", "BUT", "ACROSS", "THROUGH", "AS"}
WEAK_START = {"HIM", "IT", "THEM", "OUT", "DOWN", "UP", "OFF", "BACK"}


def split_long(c: list[dict]) -> list[list[dict]]:
    ln = lambda ws: len(" ".join(x["text"] for x in ws))
    if ln(c) <= MAX_BLOCK or len(c) < 4:
        return [c]
    best, cut = 1e9, len(c) // 2
    for k in range(2, len(c) - 1):
        a, b = ln(c[:k]), ln(c[k:])
        score = abs(a - b) + (40 if c[k - 1]["text"].rstrip(",.") in WEAK_END else 0) + (40 if c[k]["text"].rstrip(",.") in WEAK_START else 0) + (200 if max(a, b) > MAX_BLOCK * 1.5 else 0)
        if score < best:
            best, cut = score, k
    return split_long(c[:cut]) + split_long(c[cut:])


def blocks(words: list[dict]) -> list[list[dict]]:
    clauses, cur = [], []
    for w in words:
        cur.append(w)
        if w["text"].endswith(","):
            clauses.append(cur)
            cur = []
    if cur:
        clauses.append(cur)
    ln = lambda ws: len(" ".join(x["text"] for x in ws))
    out, cur = [], []
    for c in clauses:
        if cur and ln(cur + c) > MAX_BLOCK:
            out.append(cur)
            cur = []
        if ln(c) > MAX_BLOCK:  # split a long clause at balanced points that don't end on a function word
            for part in split_long(c):
                if cur and ln(cur + part) > MAX_BLOCK:
                    out.append(cur)
                    cur = []
                cur = cur + part
        else:
            cur = cur + c
    if cur:
        out.append(cur)
    return out


def main() -> None:
    tl = json.loads((HERE / "timeline.json").read_text(encoding="utf-8"))
    segs = {s["id"]: s["text"] for s in json.loads((HERE / "media/vo/segments.json").read_text(encoding="utf-8"))["segments"]}
    total = sum(v["out"] - v["in"] for v in tl["video"])
    narr = tl["audio"]["narration"]
    caps = []
    for i, n in enumerate(narr):
        ws = word_times(segs[n["id"]], n["at"], n["duration"], wav_pauses(HERE / n["file"]))
        nxt_at = narr[i + 1]["at"] if i + 1 < len(narr) else total
        gap_to_next = nxt_at - (n["at"] + n["duration"])
        sent_end = n["at"] + n["duration"] + (0.10 if gap_to_next > 0.3 else gap_to_next)  # film line next: end early
        bl = blocks(ws)
        for b, block in enumerate(bl):
            start = n["at"] if b == 0 else block[0]["start"]
            end = bl[b + 1][0]["start"] if b + 1 < len(bl) else sent_end
            caps.append({"start": round(start, 4), "end": round(end, 4),
                         "text": " ".join(w["text"] for w in block), "words": block})
    for a, b in zip(caps, caps[1:]):
        a["end"] = min(a["end"], b["start"])
    out = {"width": 1080, "height": 1080, "fps": 30.0, "duration": round(total, 4),
           "source": {"timeline": "timeline.json", "word_times": "estimated (syllable-weighted per narration WAV, commas pinned to the WAV's real pauses)"},
           "captions": caps}
    (HERE / "captions").mkdir(exist_ok=True)
    (HERE / "captions/captions.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    longest = max(caps, key=lambda c: len(c["text"]))
    print(f"{len(caps)} captions, duration {total:.2f}s, longest {len(longest['text'])} chars: {longest['text']}")


if __name__ == "__main__":
    main()
