"""Unit tests for tools/captions/capcut_to_captions.py (CapCut draft -> wipe-caption props)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

_TOOL_DIR = Path(__file__).resolve().parent.parent / "tools" / "captions"
if str(_TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOL_DIR))

import capcut_to_captions as c2c  # noqa: E402


def _cc(*items):
    return [(t, s, e) for t, s, e in items]


class WordTimesTests(unittest.TestCase):
    def test_exact_match_keeps_capcut_timings(self):
        times, how = c2c.word_times(["AND", "IT", "LAUNCHED"], _cc(("and", 0, 0.16), ("it", 0.16, 0.28), ("launched", 0.28, 0.56)), 1.4)
        self.assertEqual(how, "capcut")
        self.assertEqual(times, [(0, 0.16), (0.16, 0.28), (0.28, 0.56)])

    def test_overrun_is_scaled_into_the_caption(self):
        times, how = c2c.word_times(["IT", "TURNS", "OUT"], _cc(("it", 0, 0.1), ("turns", 0.1, 0.3), ("out", 0.3, 0.52)), 0.467)
        self.assertIn("scaled", how)
        self.assertAlmostEqual(times[-1][1], 0.467, places=6)

    def test_split_caption_is_rebased_on_its_own_words(self):
        # CapCut copies the parent's word list into the second half of a split caption.
        parent = _cc(("packed", 0, 0.28), ("with", 0.32, 0.48), ("eggs", 0.48, 0.76), ("right", 1.8, 2.12), ("before", 2.12, 2.4), ("his", 2.4, 2.56), ("eyes", 2.56, 3.04))
        times, how = c2c.word_times(["RIGHT", "BEFORE", "HIS", "EYES"], parent, 1.267)
        self.assertTrue(how.startswith("capcut (re-based)"))
        self.assertAlmostEqual(times[0][0], 0.0)
        self.assertLessEqual(times[-1][1], 1.267 + 1e-9)

    def test_mismatch_falls_back_to_even_split(self):
        times, how = c2c.word_times(["COMPLETELY", "DIFFERENT"], _cc(("other", 0, 0.5)), 1.0)
        self.assertTrue(how.startswith("even"))
        self.assertAlmostEqual(times[-1][1], 0.9)
        self.assertLess(times[0][1], times[1][1])

    def test_far_overrun_falls_back_to_even_split(self):
        times, how = c2c.word_times(["INSTEAD"], _cc(("instead", 0, 0.8)), 0.4)
        self.assertTrue(how.startswith("even"))
        self.assertLessEqual(times[-1][1], 0.4)


def _draft(texts):
    mats, segs = [], []
    for i, (start, dur, text, words) in enumerate(texts):
        mid = f"m{i}"
        w = {"text": [], "start_time": [], "end_time": []}
        for j, (t, s, e) in enumerate(words):
            if j:
                w["text"].append(" ")
                w["start_time"].append(s)
                w["end_time"].append(s)
            w["text"].append(t)
            w["start_time"].append(s)
            w["end_time"].append(e)
        mats.append({"id": mid, "type": "subtitle", "content": json.dumps({"text": text}), "words": w})
        segs.append({"material_id": mid, "target_timerange": {"start": int(start * 1e6), "duration": int(dur * 1e6)}})
    return {
        "canvas_config": {"width": 1080, "height": 1080},
        "fps": 30.0,
        "duration": 10_000_000,
        "materials": {"texts": mats},
        "tracks": [{"type": "text", "segments": segs}],
    }


class MainTests(unittest.TestCase):
    def test_overrides_drop_and_replace(self):
        draft = _draft(
            [
                (0.0, 1.0, "PACKED WITH EGGS RIGHT BEFORE HIS EYES", [("packed", 0, 280), ("with", 320, 480), ("eggs", 480, 760), ("right", 1800, 2120)]),
                (1.0, 1.9, "I'M FROM VIRGINIA", [("I'm", 0, 380), ("from", 380, 860), ("Virginia", 860, 1900)]),
                (3.0, 1.0, "HE RAN", [("he", 0, 300), ("ran", 300, 900)]),
            ]
        )
        overrides = {
            "drop": [{"text": "I'm from Virginia", "near": 1.0}],
            "replace": [{"text": "PACKED WITH EGGS RIGHT BEFORE HIS EYES", "near": 0.0, "with": "PACKED WITH EGGS"}],
        }
        with tempfile.TemporaryDirectory() as tmp:
            dp, op, out = Path(tmp, "draft.json"), Path(tmp, "ov.json"), Path(tmp, "captions.json")
            dp.write_text(json.dumps(draft), encoding="utf-8")
            op.write_text(json.dumps(overrides), encoding="utf-8")
            argv = sys.argv
            sys.argv = ["capcut_to_captions.py", str(dp), "--out", str(out), "--overrides", str(op)]
            try:
                self.assertEqual(c2c.main(), 0)
            finally:
                sys.argv = argv
            props = json.loads(out.read_text(encoding="utf-8"))
        self.assertEqual([c["text"] for c in props["captions"]], ["PACKED WITH EGGS", "HE RAN"])
        first = props["captions"][0]
        self.assertEqual([w["text"] for w in first["words"]], ["PACKED", "WITH", "EGGS"])
        self.assertAlmostEqual(first["words"][-1]["end"], 0.76)
        self.assertEqual((props["width"], props["height"], props["fps"]), (1080, 1080, 30.0))


if __name__ == "__main__":
    unittest.main()
