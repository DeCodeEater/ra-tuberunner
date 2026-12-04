"""Regression test: a bgm item with `at` > 0 must start at `at`, not at 0 s.

ffmpeg 9.x's adelay, placed after atrim+asetpts, left the inserted silence without usable timestamps, so the closing
atrim dropped it and a late bgm item (a spliced music bed) played from 0 s, hidden under the first item.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
import wave
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
RENDER = REPO / ".agents/skills/video-editor/scripts/render.py"


def _rms_db(x: np.ndarray) -> float:
    return float(20 * np.log10(np.sqrt(np.mean(x**2)) + 1e-9))


@unittest.skipUnless(shutil.which("ffmpeg"), "ffmpeg not installed")
class RenderBgmDelayTest(unittest.TestCase):
    def test_late_bgm_item_starts_at_its_at_time(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            run = lambda *a: subprocess.run(["ffmpeg", "-v", "error", "-y", *a], check=True)  # noqa: E731
            run("-f", "lavfi", "-i", "testsrc=size=320x240:rate=30:duration=6", "-pix_fmt", "yuv420p", str(d / "v.mp4"))
            run("-f", "lavfi", "-i", "sine=frequency=440:sample_rate=48000:duration=4", str(d / "bed.wav"))
            tl = {
                "schema_version": 3,
                "meta": {"title": "bgm delay test"},
                "canvas": {"width": 320, "height": 240, "fps": "30"},
                "sources": {"s1": "v.mp4", "bed": "bed.wav"},
                "video": [{"id": "v1", "source": "s1", "in": 0.0, "out": 6.0, "audio": "mute"}],
                "audio": {
                    "narration": [],
                    "bgm": [{"id": "b1", "source": "bed", "in": 0.5, "at": 3.0, "out": 6.0, "loop": False, "gain": 0.5}],
                    "sfx": [],
                },
                "subtitles": [],
            }
            (d / "timeline.json").write_text(json.dumps(tl), encoding="utf-8")
            subprocess.run([sys.executable, str(RENDER), str(d / "timeline.json"), "--audio-only", "--out", str(d / "mix.wav")],
                           check=True, capture_output=True)
            with wave.open(str(d / "mix.wav")) as f:
                sr, ch = f.getframerate(), f.getnchannels()
                x = np.frombuffer(f.readframes(f.getnframes()), dtype=np.int16).astype(np.float64) / 32768
            x = x.reshape(-1, ch).mean(axis=1)
            self.assertAlmostEqual(len(x) / sr, 6.0, delta=0.1)
            self.assertLess(_rms_db(x[int(0.2 * sr):int(2.7 * sr)]), -60.0, "bgm leaked before its `at` time")
            self.assertGreater(_rms_db(x[int(3.3 * sr):int(5.5 * sr)]), -40.0, "bgm missing after its `at` time")


if __name__ == "__main__":
    unittest.main()
