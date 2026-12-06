"""Unit tests for copyright-safe cut verification in video-editor check.py."""

import sys
import unittest
from pathlib import Path

_SCRIPTS_DIR = Path(__file__).resolve().parent.parent / ".agents" / "skills" / "video-editor" / "scripts"
if str(_SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS_DIR))

from check import _check_copyright_cuts, _check_duplicate_clips, _check_rewinds, _check_short_forward_skips  # noqa: E402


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


class RewindCheckTests(unittest.TestCase):
    """Tests for _check_rewinds: a jump back inside a recent shot plays it twice (warning, 2026-12-05)."""

    def test_split_played_later_half_first_is_flagged(self) -> None:
        # A 2.73 s clip split as later half, then earlier half: the John Carter repeat the user saw.
        spans = [_span("c15", 1304.37, 1305.73, ts=17.73), _span("c16", 1303.0, 1304.37, ts=19.1)]
        hits = _check_rewinds(spans)
        self.assertEqual(len(hits), 1)
        self.assertEqual((hits[0]["a_id"], hits[0]["b_id"], hits[0]["back_s"]), ("c15", "c16", 1.37))
        self.assertFalse(hits[0]["cuts_checked"])

    def test_forward_pieces_of_one_shot_pass(self) -> None:
        spans = [_span("c15", 1303.1, 1304.47), _span("c16", 1307.5, 1308.87)]
        self.assertEqual(_check_rewinds(spans), [])

    def test_repeat_two_clips_later_is_flagged(self) -> None:
        spans = [_span("a", 100.0, 101.2), _span("x", 500.0, 501.0, source="s2"), _span("b", 99.0, 99.8)]
        hits = _check_rewinds(spans)
        self.assertEqual([(h["a_id"], h["b_id"], h["clips_apart"]) for h in hits], [("a", "b", 2)])

    def test_jump_back_to_an_earlier_moment_passes_without_cuts(self) -> None:
        # b ends 2.4 s before a began: most likely an earlier, different shot (it was, in John Carter).
        spans = [_span("a", 2220.6, 2221.37), _span("b", 2217.6, 2218.2)]
        self.assertEqual(_check_rewinds(spans), [])

    def test_long_jump_back_and_other_source_pass(self) -> None:
        spans = [_span("a", 100.0, 101.0), _span("b", 80.0, 81.0), _span("c", 99.0, 99.8, source="s2")]
        self.assertEqual(_check_rewinds(spans), [])

    def test_exact_continuation_is_not_a_rewind(self) -> None:
        spans = [_span("a", 100.0, 101.0), _span("b", 101.0, 101.9)]
        self.assertEqual(_check_rewinds(spans), [])

    def test_shot_cut_between_clears_the_pair(self) -> None:
        # Adjacent shots placed in reverse order look like a split rewind until the cut list shows the cut.
        spans = [_span("a", 1572.55, 1573.95), _span("b", 1571.0, 1572.3)]
        self.assertEqual(len(_check_rewinds(spans)), 1)              # no cuts: reported as possible
        self.assertEqual(_check_rewinds(spans, cuts=[1572.4]), [])   # a cut between them: different shots

    def test_shot_cuts_extend_the_reach_inside_one_shot(self) -> None:
        # 6 s back inside one long shot: beyond the 4 s guess, caught once cuts confirm the shot.
        spans = [_span("a", 2190.5, 2191.9), _span("b", 2184.3, 2185.6)]
        self.assertEqual(_check_rewinds(spans), [])
        hits = _check_rewinds(spans, cuts=[2181.01, 2193.53])
        self.assertEqual(len(hits), 1)
        self.assertTrue(hits[0]["cuts_checked"])


if __name__ == "__main__":
    unittest.main()
