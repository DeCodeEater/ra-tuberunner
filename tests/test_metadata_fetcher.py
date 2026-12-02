"""Unit tests for description/tag analysis, boilerplate detection, caching, and the research run."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from fetch_competitor_metadata import (
    analyze_description,
    analyze_video_metadata,
    fetch_video_metadata,
    find_boilerplate_lines,
    run_metadata_research,
    summarize_metadata,
)

FOOTER = "Subscribe for more recaps!\nBusiness: hello@example.com\nAll footage used under fair use."


def _info(vid: str, title: str, desc: str, tags: list[str], views: int) -> dict:
    return {
        "id": vid,
        "title": title,
        "description": desc,
        "tags": tags,
        "categories": ["Film & Animation"],
        "chapters": [{"title": "Intro", "start_time": 0.0, "end_time": 30.0}],
        "upload_date": "20261101",
        "duration": 900,
        "view_count": views,
        "webpage_url": f"https://www.youtube.com/watch?v={vid}",
        "formats": ["huge", "payload"],  # must be dropped by compact_metadata
    }


class DescriptionAnalysisTests(unittest.TestCase):
    def test_features(self) -> None:
        desc = (
            "A soldier finds kids alone in the apocalypse.\n\n"
            "0:00 Intro\n2:15 The town\n9:40 Ending\n\n"
            "Follow us https://www.instagram.com/x and https://patreon.com/y #movierecap #Zombie\n"
            "Thanks to @SomeEditor. Subscribe!"
        )
        a = analyze_description(desc)
        self.assertEqual(a["first_line"], "A soldier finds kids alone in the apocalypse.")
        self.assertEqual(a["url_count"], 2)
        self.assertEqual(sorted(a["domains"]), ["instagram.com", "patreon.com"])
        self.assertEqual(a["hashtags"], ["movierecap", "zombie"])
        self.assertEqual(a["mentions"], ["someeditor"])
        self.assertEqual(a["timestamp_lines"], 3)
        self.assertTrue(a["has_text_chapters"])
        self.assertIn("subscribe", a["cta_keywords"])
        self.assertIn("patreon", a["cta_keywords"])

    def test_empty_description(self) -> None:
        a = analyze_description("")
        self.assertEqual((a["chars"], a["url_count"], a["first_line"]), (0, 0, ""))

    def test_tag_features(self) -> None:
        a = analyze_video_metadata(
            {"title": "Zombie Kids Recap", "description": "", "tags": ["zombie", "recap", "horror"], "chapters": []}
        )
        self.assertEqual(a["tag_count"], 3)
        self.assertEqual(a["tags_chars"], len("zombie") + len("recap") + len("horror") + 2)
        self.assertEqual(a["tags_in_title_pct"], 66.7)


class BoilerplateTests(unittest.TestCase):
    def test_footer_lines_detected(self) -> None:
        descs = [f"Unique premise {i}.\n{FOOTER}" for i in range(4)] + ["Totally different."]
        lines = {b["line"] for b in find_boilerplate_lines(descs)}
        self.assertIn("Subscribe for more recaps!", lines)
        self.assertIn("All footage used under fair use.", lines)
        self.assertNotIn("Unique premise 0.", lines)


class FetchAndRunTests(unittest.TestCase):
    def test_cache_is_used(self) -> None:
        calls = []

        def extractor(url: str) -> dict:
            calls.append(url)
            return _info("abcdefghijk", "T", "D", ["x"], 10)

        with tempfile.TemporaryDirectory() as tmp:
            first = fetch_video_metadata("abcdefghijk", cache_dir=Path(tmp), extractor=extractor)
            second = fetch_video_metadata("abcdefghijk", cache_dir=Path(tmp), extractor=extractor)
        self.assertEqual(len(calls), 1)
        self.assertEqual(first, second)
        self.assertNotIn("formats", first)

    def test_run_writes_outputs(self) -> None:
        catalog = [
            {"id": f"vid{i:08d}", "title": f"Recap {i}", "view_count": 1000 - i, "upload_rank": i + 1,
             "url": f"https://www.youtube.com/watch?v=vid{i:08d}"}
            for i in range(4)
        ]
        infos = {
            v["id"]: _info(v["id"], v["title"], f"Premise {i}.\n{FOOTER} #recap", ["recap", f"film{i}"], v["view_count"])
            for i, v in enumerate(catalog)
        }

        def tab_fetcher(tab_url: str, max_scan: int):
            return "Test Channel", catalog

        def extractor(url: str) -> dict:
            return infos[url.rsplit("=", 1)[1]]

        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "out"
            manifest = run_metadata_research(
                "https://www.youtube.com/@testchannel",
                top_n=2,
                recent_n=2,
                out_dir=out,
                cache_dir=Path(tmp) / "cache",
                catalog_cache_dir=Path(tmp) / "catalog",
                tab_fetcher=tab_fetcher,
                extractor=extractor,
            )
            self.assertTrue((out / "report.md").is_file())
            self.assertTrue((out / "descriptions.txt").is_file())
            saved = json.loads((out / "manifest.json").read_text(encoding="utf-8"))

        self.assertEqual(saved["summary"]["videos"], len(manifest["videos"]))
        self.assertEqual(manifest["summary"]["top_tags"][0], ("recap", len(manifest["videos"])))
        self.assertEqual(manifest["summary"]["share_with_hashtags"], 1.0)
        self.assertTrue(manifest["summary"]["boilerplate_lines"])

    def test_summary_handles_no_records(self) -> None:
        summary = summarize_metadata([])
        self.assertEqual(summary["videos"], 0)
        self.assertIsNone(summary["share_with_links"])


if __name__ == "__main__":
    unittest.main()
