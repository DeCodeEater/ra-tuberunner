"""Unit tests for copyright-safe cut verification in video-editor check.py."""

import sys
import unittest
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parent.parent / ".agents" / "skills" / "video-editor" / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from check import _check_copyright_cuts, _check_duplicate_clips, _check_short_forward_skips  # noqa: E402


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
    """Tests for _check_copyright_cuts (< 2.0 s hard cap, user decision 2026-12-05)."""

    def test_varied_sub_two_second_clips_pass(self) -> None:
        spans = [
            _span("n01c0", 10.0, 11.9),
            _span("n01c1", 25.0, 26.5),
            _span("n01c2", 14.0, 15.2),
            _span("o01p0", 40.0, 41.95),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(long_clips, [])
        self.assertEqual(contiguous_runs, [])
        self.assertEqual(stats["clips_ge_limit"], 0)
        self.assertEqual(stats["contiguous_runs_ge_limit"], 0)
        self.assertEqual(stats["max_clip_limit_s"], 2.0)

    def test_two_1_5s_clips_with_1s_middle_trim_pass_ceiling(self) -> None:
        spans = [
            _span("o01p0a", 10.0, 11.5),
            _span("o01p0b", 12.5, 14.0),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(long_clips, [])
        self.assertEqual(contiguous_runs, [])

    def test_single_2s_clip_fails(self) -> None:
        spans = [
            _span("n01c0", 10.0, 12.0),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(len(long_clips), 1)
        self.assertEqual(long_clips[0]["id"], "n01c0")
        self.assertEqual(contiguous_runs, [])
        self.assertEqual(stats["clips_ge_limit"], 1)

    def test_slowed_clip_fails_on_timeline_duration(self) -> None:
        # 1.8 s of source played at 0.85x lasts ~2.12 s on the timeline.
        long_clips, _, _ = _check_copyright_cuts([_span("n01c0", 10.0, 11.8, speed=0.85)])
        self.assertEqual(len(long_clips), 1)

    def test_two_1_5s_clips_with_half_second_gap_fail(self) -> None:
        spans = [
            _span("o01p0a", 10.0, 11.5),
            _span("o01p0b", 12.0, 13.5),
        ]
        long_clips, contiguous_runs, stats = _check_copyright_cuts(spans)
        self.assertEqual(long_clips, [])
        self.assertEqual(len(contiguous_runs), 1)
        self.assertEqual(contiguous_runs[0]["ids"], ["o01p0a", "o01p0b"])
        self.assertEqual(stats["contiguous_runs_ge_limit"], 1)

    def test_short_forward_skip_flagged(self) -> None:
        # The claimed 05:07 pair: two 1.87 s pieces of one shot, 1.05 s skipped.
        spans = [
            _span("p198", 1886.55, 1888.42),
            _span("p199", 1889.47, 1891.34),
        ]
        hits = _check_short_forward_skips(spans)
        self.assertEqual(len(hits), 1)
        self.assertEqual((hits[0]["a_id"], hits[0]["b_id"]), ("p198", "p199"))
        self.assertAlmostEqual(hits[0]["skip_s"], 1.05)

    def test_one_frame_overlap_counts_as_forward_step(self) -> None:
        # John Carter c143 -> c144: c144 starts one frame before c143 ends.
        spans = [_span("c143", 2431.80, 2433.733), _span("c144", 2433.70, 2433.90)]
        hits = _check_short_forward_skips(spans)
        self.assertEqual(len(hits), 1)
        self.assertAlmostEqual(hits[0]["skip_s"], -0.033)

    def test_split_clip_is_one_clip(self) -> None:
        # A clip split in two with no gap is not a forward step, but rule 1 measures it whole.
        spans = [_span("c144", 2433.70, 2433.90), _span("c145", 2433.90, 2435.60)]
        self.assertEqual(_check_short_forward_skips(spans), [])
        long_spans = [_span("a", 100.0, 101.2), _span("b", 101.2, 102.4)]
        _, runs, _ = _check_copyright_cuts(long_spans)
        self.assertEqual(len(runs), 1)

    def test_forward_skip_of_3s_or_more_passes(self) -> None:
        spans = [
            _span("a", 10.0, 12.0),
            _span("b", 15.0, 17.0),
            _span("c", 40.0, 42.0),
        ]
        self.assertEqual(_check_short_forward_skips(spans), [])

    def test_backward_jumps_and_other_sources_ignored(self) -> None:
        spans = [
            _span("a", 20.0, 22.0),
            _span("b", 10.0, 12.0),
            _span("c", 12.5, 14.0, source="s2"),
        ]
        self.assertEqual(_check_short_forward_skips(spans), [])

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
