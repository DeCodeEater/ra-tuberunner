import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".agents" / "skills" / "video-editor" / "scripts"))

import chatcut_check as cc  # noqa: E402
from check import _check_copyright_cuts, _check_short_forward_skips  # noqa: E402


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

    def test_short_forward_skip_is_caught(self):
        with tempfile.TemporaryDirectory() as d:
            proj = _project(Path(d), "D:/Movies/film.mkv", "D:/other.mp4", [
                _item("film", 0, 45, 100.0),
                _item("film", 45, 45, 102.0),  # 0.5 s after the last clip ended
            ])
            _, tl = cc.resolve(str(proj), None)
            spans = cc.load_spans(json.loads(tl.read_text()), cc.asset_paths(proj), "film.mkv", 30.0, "videoItems")
            self.assertEqual(len(_check_short_forward_skips(spans)), 1)

    def test_speed_field_scales_source_length(self):
        item = {**_item("film", 0, 30, 10.0), "speed": 2.0}
        spans = cc.load_spans({"videoItems": [item]}, {"film": "D:/f.mkv"}, None, 30.0, "videoItems")
        self.assertAlmostEqual(spans[0]["out"] - spans[0]["in"], 2.0)


if __name__ == "__main__":
    unittest.main()
