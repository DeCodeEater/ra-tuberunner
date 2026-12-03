"""Unit tests for copyright-safe cut verification in video-editor check.py."""

import sys
import unittest
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parent.parent / ".agents" / "skills" / "video-editor" / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from check import _check_copyright_cuts, _check_duplicate_clips  # noqa: E402


def _span(cid: str, src_in: float, src_out: float, source: str = "s1", speed: float = 1.0, ts: float = 0.0) -> dict:
    return {
        "id": cid,
        "source": source,
        "in": src_in,
        "out": src_out,
        "duration": (src_out - src_in) / speed,
        "speed": speed,
        "timeline_start": ts,
    }


class CopyrightCutCheckTests(unittest.TestCase):
    """Tests for _check_copyright_cuts (< 5s hard cap and >= 1s middle trim)."""

    def test_varied_two_second_clips_pass(self) -> None:
        spans = [
            _span("n01c0", 10.0, 12.0),
            _span("n01c1", 25.0, 27.1),
            _span("n01c2", 14.0, 16.0),
            _span("o01p0", 40.0, 42.4),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(long_clips, [])
        self.assertEqual(contiguous_runs, [])
        self.assertEqual(stats["clips_ge_5s"], 0)
        self.assertEqual(stats["contiguous_runs_ge_5s"], 0)

    def test_two_3s_clips_with_1s_middle_trim_pass(self) -> None:
        spans = [
            _span("o01p0a", 10.0, 13.0),
            _span("o01p0b", 14.0, 17.0),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(long_clips, [])
        self.assertEqual(contiguous_runs, [])
        self.assertEqual(stats["clips_ge_5s"], 0)
        self.assertEqual(stats["contiguous_runs_ge_5s"], 0)

    def test_single_5s_clip_fails(self) -> None:
        spans = [
            _span("n01c0", 10.0, 15.0),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(len(long_clips), 1)
        self.assertEqual(long_clips[0]["id"], "n01c0")
        self.assertEqual(contiguous_runs, [])
        self.assertEqual(stats["clips_ge_5s"], 1)

    def test_two_3s_clips_with_half_second_gap_fail(self) -> None:
        spans = [
            _span("o01p0a", 10.0, 13.0),
            _span("o01p0b", 13.5, 16.5),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(long_clips, [])
        self.assertEqual(len(contiguous_runs), 1)
        self.assertEqual(contiguous_runs[0]["ids"], ["o01p0a", "o01p0b"])
        self.assertEqual(stats["contiguous_runs_ge_5s"], 1)

    def test_duplicate_clips_passes_when_disjoint(self) -> None:
        spans = [
            _span("n01c0", 10.0, 12.0, ts=0.0),
            _span("n01c1", 20.0, 22.0, ts=2.0),
            _span("o01p0", 13.0, 16.0, ts=4.0),
        ]
        self.assertEqual(_check_duplicate_clips(spans), [])

    def test_duplicate_clips_detects_adjacent_and_distant_overlaps(self) -> None:
        spans = [
            _span("n01c0", 10.0, 12.0, ts=0.0),
            _span("n01c1", 11.2, 13.0, ts=2.0),
            _span("o01p0", 40.0, 42.0, ts=4.0),
            _span("n50c0", 10.5, 12.5, ts=600.0),
        ]
        dups = _check_duplicate_clips(spans)
        self.assertEqual(len(dups), 3)
        self.assertTrue(any(d["a_id"] == "n01c0" and d["b_id"] == "n01c1" and d["adjacent"] for d in dups))
        self.assertTrue(any(d["a_id"] == "n01c0" and d["b_id"] == "n50c0" and not d["adjacent"] for d in dups))


if __name__ == "__main__":
    unittest.main()
