import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents" / "skills" / "video-editor" / "scripts"))

import chatcut_check as cc  # noqa: E402
from check import _check_copyright_cuts  # noqa: E402


def _project(tmp: Path, film_path: str, card_path: str, video_items: list[dict]) -> Path:
    proj = tmp / "p1" / "project.chatcutproject"
    (proj / "timelines").mkdir(parents=True)
    (proj / "assets" / "video").mkdir(parents=True)
    (proj / "assets" / "video" / "film.json").write_text(json.dumps({"id": "film", "path": film_path}))
    (proj / "assets" / "video" / "card.json").write_text(json.dumps({"id": "card", "path": card_path}))
    (proj / "timelines" / "t1.json").write_text(json.dumps({"name": "T", "videoItems": video_items, "audioItems": []}))
    return proj


def _item(asset: str, start: int, dur: int, src_s: float) -> dict:
    return {"assetId": asset, "startFrame": start, "durationFrames": dur, "sourceIn": int(src_s * 1_000_000), "trackId": "v1"}


class ChatCutCheckTest(unittest.TestCase):
    def test_reads_film_clips_and_skips_own_renders(self):
        with tempfile.TemporaryDirectory() as d:
            card = str(cc.REPO_ROOT / "niches" / "x" / "out" / "chapter.mp4")
            proj = _project(Path(d), "D:/Movies/film.mkv", card, [
                _item("film", 0, 45, 100.0),     # 1.5 s
                _item("card", 45, 75, 0.0),      # our chapter card: not checked
                _item("film", 120, 90, 110.0),   # 3.0 s: too long
            ])
            _, tl = cc.resolve(str(proj), None)
            spans = cc.load_spans(json.loads(tl.read_text()), cc.asset_paths(proj), None, 30.0, "videoItems")
            self.assertEqual([s["id"] for s in spans], ["c1", "c2"])
            self.assertAlmostEqual(spans[0]["in"], 100.0)
            self.assertAlmostEqual(spans[0]["out"], 101.5)
            self.assertAlmostEqual(spans[1]["timeline_start"], 4.0)
            long_clips, _, _ = _check_copyright_cuts(spans)
            self.assertEqual([c["id"] for c in long_clips], ["c2"])

    def test_pieces_of_one_shot_count_as_one_clip(self):
        with tempfile.TemporaryDirectory() as d:
            proj = _project(Path(d), "D:/Movies/film.mkv", "D:/other.mp4", [
                _item("film", 0, 45, 100.0),
                _item("film", 45, 45, 102.0),  # 0.5 s after the last clip ended
            ])
            _, tl = cc.resolve(str(proj), None)
            spans = cc.load_spans(json.loads(tl.read_text()), cc.asset_paths(proj), "film.mkv", 30.0, "videoItems")
            self.assertEqual(len(_check_copyright_cuts(spans)[1]), 1)

    def test_speed_field_scales_source_length(self):
        item = {**_item("film", 0, 30, 10.0), "speed": 2.0}
        spans = cc.load_spans({"videoItems": [item]}, {"film": "D:/f.mkv"}, None, 30.0, "videoItems")
        self.assertAlmostEqual(spans[0]["out"] - spans[0]["in"], 2.0)

    def test_speed_set_in_the_app_scales_source_length(self):
        length = lambda speed: (lambda s: s["out"] - s["in"])(cc.load_spans(
            {"videoItems": [{**_item("film", 0, 30, 10.0), "speed": speed}]}, {"film": "D:/f.mkv"}, None, 30.0, "videoItems")[0])
        self.assertAlmostEqual(length({"mode": "constant", "rate": 2.5}), 2.5)
        flat = [{"rate": 0.5, "sourceTimestamp": 10_000_000}, {"rate": 0.5, "sourceTimestamp": 11_000_000}]
        self.assertAlmostEqual(length({"mode": "curve", "points": flat}), 0.5, places=2)
        ramp = [{"rate": 1, "sourceTimestamp": 10_000_000}, {"rate": 0.3, "sourceTimestamp": 11_000_000}]
        self.assertTrue(0.6 < length({"mode": "curve", "points": ramp}) < 0.8)

    def test_approval_covers_only_its_own_clip(self):
        spans = cc.load_spans({"videoItems": [
            _item("film", 0, 84, 100.0),    # 2.8 s, approved
            _item("film", 84, 84, 200.0),   # 2.8 s, not approved
            _item("film", 168, 120, 300.0),  # approved for 2.8 s, runs 4 s
        ]}, {"film": "D:/f.mkv"}, None, 30.0, "videoItems")
        long_clips, _, _ = _check_copyright_cuts(spans)
        approved = [{"in": 100.0, "out": 102.8, "why": "x", "approved": "2026-12-10"}, {"in": 300.0, "out": 302.8, "why": "x", "approved": "2026-12-10"}]
        self.assertEqual([c["id"] for c in cc.drop_approved(long_clips, spans, approved)], ["c2", "c3"])
        self.assertEqual(len(cc.drop_approved(long_clips, spans, [])), 3)

    def test_approval_needs_a_reason_and_a_date(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "approved_clips.json"
            self.assertEqual(cc.load_approved(p), [])
            p.write_text(json.dumps({"long_clips": [{"in": 1.0, "out": 4.0, "why": "the fall needs it"}]}))
            with self.assertRaises(SystemExit):
                cc.load_approved(p)

    def test_slowed_clips_and_neighbours(self):
        items = [_item("film", 0, 30, 10.0), {**_item("film", 30, 30, 20.0), "speed": 0.7}, {**_item("film", 60, 30, 30.0), "speed": 0.7}]
        spans = cc.load_spans({"videoItems": items}, {"film": "D:/f.mkv"}, None, 30.0, "videoItems")
        self.assertEqual(cc.slow_clips(spans), (["c2", "c3"], [("c2", "c3")]))

    def test_scene_gap_counts_other_angles_of_the_same_scene(self):
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "film_log.tsv"
            log.write_text("start\tend\tlevel\ttags\twhat\n" + "".join(f"{k * 100}\t{k * 100 + 90}\tscene\tNone\tx\n" for k in range(4)) + "5\t9\tshot\tx\tx\n")
            at = [10, 60, 110, 210, 310, 20, 95]  # scenes 0 0 1 2 3 0 and one between scenes
            spans = cc.load_spans({"videoItems": [_item("film", i * 30, 30, s) for i, s in enumerate(at)]}, {"film": "D:/f.mkv"}, None, 30.0, "videoItems")
            self.assertEqual(cc.early_returns(spans, cc.load_scenes(log)), (["c2"], ["c7"]))


if __name__ == "__main__":
    unittest.main()
