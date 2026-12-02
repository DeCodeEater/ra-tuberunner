"""Unit tests for competitor video fetching, overlap deduplication, and batch analysis."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image

from fetch_competitor_videos import (
    build_format_selector,
    build_tab_urls,
    normalize_channel_base_url,
    run_competitor_video_research,
    select_top_and_recent,
)


def _sample_catalog() -> list[dict]:
    """Return 8 sample videos where 2 recent videos are also in the top 5 by views."""
    return [
        {"upload_rank": 1, "id": "vid00000001", "title": "Recent Hit One", "view_count": 900000, "duration": 60, "url": "https://www.youtube.com/watch?v=vid00000001"},
        {"upload_rank": 2, "id": "vid00000002", "title": "Recent Normal Two", "view_count": 12000, "duration": 55, "url": "https://www.youtube.com/watch?v=vid00000002"},
        {"upload_rank": 3, "id": "vid00000003", "title": "Recent Hit Three", "view_count": 700000, "duration": 58, "url": "https://www.youtube.com/watch?v=vid00000003"},
        {"upload_rank": 4, "id": "vid00000004", "title": "Recent Normal Four", "view_count": 15000, "duration": 62, "url": "https://www.youtube.com/watch?v=vid00000004"},
        {"upload_rank": 5, "id": "vid00000005", "title": "Recent Normal Five", "view_count": 20000, "duration": 50, "url": "https://www.youtube.com/watch?v=vid00000005"},
        {"upload_rank": 6, "id": "vid00000006", "title": "Older Top Six", "view_count": 1200000, "duration": 65, "url": "https://www.youtube.com/watch?v=vid00000006"},
        {"upload_rank": 7, "id": "vid00000007", "title": "Older Top Seven", "view_count": 850000, "duration": 59, "url": "https://www.youtube.com/watch?v=vid00000007"},
        {"upload_rank": 8, "id": "vid00000008", "title": "Older Top Eight", "view_count": 600000, "duration": 54, "url": "https://www.youtube.com/watch?v=vid00000008"},
    ]


class VideoFetcherTests(unittest.TestCase):
    """Offline tests for URL helpers, overlap deduplication, format strings, and end-to-end orchestration."""

    def test_normalize_channel_base_url_and_build_tab_urls(self) -> None:
        self.assertEqual(
            normalize_channel_base_url("https://www.youtube.com/@Yandou-stories/shorts/"),
            "https://www.youtube.com/@Yandou-stories",
        )
        self.assertEqual(
            normalize_channel_base_url("https://www.youtube.com/@movierecapsofficial/videos"),
            "https://www.youtube.com/@movierecapsofficial",
        )
        self.assertEqual(
            build_tab_urls("https://www.youtube.com/@Yandou-stories/", "videos"),
            [("videos", "https://www.youtube.com/@Yandou-stories/videos")],
        )
        self.assertEqual(
            build_tab_urls("https://www.youtube.com/@Yandou-stories/videos", "shorts"),
            [("shorts", "https://www.youtube.com/@Yandou-stories/shorts")],
        )
        self.assertEqual(
            build_tab_urls("https://www.youtube.com/@Yandou-stories", "all"),
            [
                ("videos", "https://www.youtube.com/@Yandou-stories/videos"),
                ("shorts", "https://www.youtube.com/@Yandou-stories/shorts"),
            ],
        )

    def test_select_top_and_recent_deduplicates_overlap(self) -> None:
        catalog = _sample_catalog()
        top_records, recent_records, unique_records = select_top_and_recent(
            catalog, top_n=5, recent_n=5
        )
        self.assertEqual(len(top_records), 5)
        self.assertEqual(len(recent_records), 5)
        # Two overlapping items (vid00000001 and vid00000003) -> 8 unique items
        self.assertEqual(len(unique_records), 8)

        by_id = {r["id"]: r for r in unique_records}
        self.assertEqual(by_id["vid00000001"]["sets"], ["top_watched", "most_recent"])
        self.assertEqual(by_id["vid00000001"]["top_rank"], 2)
        self.assertEqual(by_id["vid00000001"]["recent_rank"], 1)

        self.assertEqual(by_id["vid00000003"]["sets"], ["top_watched", "most_recent"])
        self.assertEqual(by_id["vid00000003"]["top_rank"], 4)
        self.assertEqual(by_id["vid00000003"]["recent_rank"], 3)

        self.assertEqual(by_id["vid00000006"]["sets"], ["top_watched"])
        self.assertEqual(by_id["vid00000006"]["top_rank"], 1)
        self.assertIsNone(by_id["vid00000006"]["recent_rank"])

        self.assertEqual(by_id["vid00000002"]["sets"], ["most_recent"])
        self.assertIsNone(by_id["vid00000002"]["top_rank"])
        self.assertEqual(by_id["vid00000002"]["recent_rank"], 2)

    def test_build_format_selector(self) -> None:
        sel_360 = build_format_selector(360)
        self.assertIn("height<=360", sel_360)
        self.assertIn("[ext=mp4]", sel_360)

        sel_480 = build_format_selector(480)
        self.assertIn("height<=480", sel_480)
        self.assertIn("[ext=mp4]", sel_480)

        with self.assertRaises(ValueError):
            build_format_selector(0)

    def test_run_competitor_video_research_end_to_end_and_skip_analysis(self) -> None:
        catalog = _sample_catalog()
        downloaded_urls: list[str] = []
        analyzed_videos: list[Path] = []

        def fake_tab_fetcher(tab_url: str, max_scan: int) -> tuple[str, list[dict]]:
            return "Sample Channel", catalog

        def fake_downloader(url: str, dest_path: Path, max_height: int) -> Path:
            downloaded_urls.append(url)
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            dest_path.write_bytes(b"0" * 1024)
            return dest_path

        def fake_analyzer(video_path: Path, analysis_dir: Path, *, cols: int = 4, rows: int = 4) -> dict:
            analyzed_videos.append(Path(video_path))
            analysis_dir.mkdir(parents=True, exist_ok=True)
            payload = {
                "schema_version": 1,
                "source": {"duration_s": 60.0, "width": 360, "height": 640, "fps": 30.0, "has_audio": True, "bytes": 1024},
                "shots": {"cuts": [2.0, 4.0], "shot_count": 3, "median_s": 2.0, "p10_s": 1.2, "p90_s": 3.5, "cuts_per_min": 24.0},
                "audio": {"loudness": {"integrated_lufs": -14.2, "lra_lu": 4.5, "true_peak_dbtp": -1.0}, "silences": [], "active_audio_share": 0.95},
            }
            (analysis_dir / "reference_metrics.json").write_text(json.dumps(payload), encoding="utf-8")
            (analysis_dir / "contact_sheet.jpg").write_bytes(b"fakejpg")
            return payload

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            out_dir = tmp_root / "out"
            cache_dir = tmp_root / "cache"

            result = run_competitor_video_research(
                "https://www.youtube.com/@SampleChannel",
                content_type="shorts",
                top_n=5,
                recent_n=5,
                max_height=360,
                out_dir=out_dir,
                cache_dir=cache_dir,
                tab_fetcher=fake_tab_fetcher,
                video_downloader=fake_downloader,
                analyzer=fake_analyzer,
            )

            # Overlap downloaded & analyzed once each (8 unique out of 5+5)
            self.assertEqual(len(downloaded_urls), 8)
            self.assertEqual(len(analyzed_videos), 8)
            self.assertTrue(result["manifest_path"].is_file())
            self.assertTrue(result["summary_path"].is_file())

            manifest = json.loads(result["manifest_path"].read_text(encoding="utf-8"))
            self.assertEqual(manifest["overlap_count"], 2)
            self.assertEqual(len(manifest["top_watched"]), 5)
            self.assertEqual(len(manifest["most_recent"]), 5)
            self.assertEqual(len(manifest["videos"]), 8)
            self.assertEqual(manifest["aggregates"]["top_watched"]["median_cuts_per_min"], 24.0)
            self.assertEqual(manifest["aggregates"]["most_recent"]["median_integrated_lufs"], -14.2)

            summary_text = result["summary_path"].read_text(encoding="utf-8")
            self.assertIn("Overlap: 2", summary_text)
            self.assertIn("`[both]`", summary_text)
            self.assertIn("24", summary_text)

            # Verify --skip-analysis path skips analyzer cleanly
            analyzed_videos.clear()
            out_dir_skip = tmp_root / "out_skip"
            run_competitor_video_research(
                "https://www.youtube.com/@SampleChannel",
                content_type="shorts",
                top_n=5,
                recent_n=5,
                max_height=360,
                out_dir=out_dir_skip,
                cache_dir=cache_dir,
                skip_analysis=True,
                tab_fetcher=fake_tab_fetcher,
                video_downloader=fake_downloader,
                analyzer=fake_analyzer,
            )
            self.assertEqual(len(analyzed_videos), 0)
            manifest_skip = json.loads((out_dir_skip / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest_skip["aggregates"]["all_unique"]["analyzed_count"], 0)

    def test_include_all_assets_with_recent_zero(self) -> None:
        catalog = _sample_catalog()

        def fake_tab_fetcher(tab_url: str, max_scan: int) -> tuple[str, list[dict]]:
            return "Sample Channel", catalog

        def fake_downloader(url: str, dest_path: Path, max_height: int) -> Path:
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            dest_path.write_bytes(b"0" * 512)
            return dest_path

        def fake_thumb_downloader(video_id: str, dest_path: Path, cache_dir: Path) -> dict:
            dest_path.parent.mkdir(parents=True, exist_ok=True)
            Image.new("RGB", (320, 180), (20, 40, 60)).save(dest_path, format="JPEG")
            return {"width": 320, "height": 180, "source_url": "fake", "bytes": dest_path.stat().st_size, "cached": False}

        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp)
            result = run_competitor_video_research(
                "https://www.youtube.com/@SampleChannel",
                content_type="videos",
                top_n=5,
                recent_n=0,
                max_height=360,
                out_dir=tmp_root / "out_all",
                cache_dir=tmp_root / "cache" / "videos",
                skip_analysis=True,
                include_all_assets=True,
                tab_fetcher=fake_tab_fetcher,
                video_downloader=fake_downloader,
                thumbnail_downloader=fake_thumb_downloader,
            )

            manifest = result["manifest"]
            self.assertEqual(len(manifest["videos"]), 5)
            self.assertEqual(len(manifest["most_recent"]), 0)
            self.assertTrue(manifest["assets"]["thumbnail_sheets"])
            self.assertTrue((result["out_dir"] / manifest["assets"]["thumbnail_sheets"][0]).is_file())
            self.assertTrue((result["out_dir"] / manifest["assets"]["titles_report_path"]).is_file())
            self.assertTrue((result["out_dir"] / manifest["assets"]["titles_list_path"]).is_file())

            summary_text = result["summary_path"].read_text(encoding="utf-8")
            self.assertIn("Thumbnail Contact Sheets", summary_text)
            self.assertIn("Title Analysis", summary_text)
            self.assertIn("[thumb]", summary_text)
            self.assertNotIn("Top 0 Most Recent", summary_text)
