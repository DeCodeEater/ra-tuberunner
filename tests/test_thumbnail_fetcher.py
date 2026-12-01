"""Unit tests for competitor thumbnail fetching, caching, manifest, and contact sheets."""

from __future__ import annotations

import json
import tempfile
import unittest
import urllib.error
from io import BytesIO
from pathlib import Path

from PIL import Image

from fetch_competitor_thumbnails import (
    build_thumbnail_candidate_urls,
    download_thumbnail,
    export_manifest_and_index,
    generate_contact_sheets,
    slugify_title,
)


def _make_jpeg_bytes(width: int, height: int, color: tuple[int, int, int] = (20, 120, 220)) -> bytes:
    """Create an in-memory JPEG image of the requested size."""
    img = Image.new("RGB", (width, height), color=color)
    buf = BytesIO()
    img.save(buf, format="JPEG", quality=90)
    return buf.getvalue()


class ThumbnailFetcherTests(unittest.TestCase):
    """Offline tests for slugification, fallback download logic, caching, and exports."""

    def test_slugify_title_handles_punctuation_emoji_length_and_empty(self) -> None:
        raw = "Aliens End All Wars 🔥, But Their Plan Destroys Earth!!!"
        slug = slugify_title(raw, max_len=30)
        self.assertEqual(slug, "aliens-end-all-wars-but-their")
        self.assertLessEqual(len(slug), 30)
        self.assertEqual(slugify_title("🔥🔥🔥   !!!"), "untitled")

    def test_build_thumbnail_candidate_urls_orders_and_deduplicates(self) -> None:
        urls = build_thumbnail_candidate_urls(
            "x9gf2krJlJc",
            extra_urls=[
                "https://i.ytimg.com/vi/x9gf2krJlJc/maxresdefault.jpg",
                "https://example.com/custom.webp",
            ],
        )
        self.assertEqual(
            urls,
            [
                "https://i.ytimg.com/vi/x9gf2krJlJc/maxresdefault.jpg",
                "https://i.ytimg.com/vi/x9gf2krJlJc/hq720.jpg",
                "https://i.ytimg.com/vi/x9gf2krJlJc/sddefault.jpg",
                "https://i.ytimg.com/vi/x9gf2krJlJc/hqdefault.jpg",
                "https://example.com/custom.webp",
            ],
        )

    def test_download_thumbnail_skips_404_and_placeholder_then_uses_cache(self) -> None:
        vid = "abc12345678"
        placeholder = _make_jpeg_bytes(120, 90, (128, 128, 128))
        full_hd = _make_jpeg_bytes(1280, 720, (240, 80, 30))
        calls: list[str] = []

        def fake_fetch(url: str, _timeout: int) -> bytes:
            calls.append(url)
            if url.endswith("maxresdefault.jpg"):
                raise urllib.error.HTTPError(url, 404, "Not Found", {}, None)
            if url.endswith("hq720.jpg"):
                return placeholder
            if url.endswith("sddefault.jpg"):
                return full_hd
            raise AssertionError(f"Unexpected fallback URL requested: {url}")

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            dest1 = root / "out" / "01_test.jpg"
            dest2 = root / "out" / "01_copy.jpg"
            cache_dir = root / "cache"

            res1 = download_thumbnail(vid, dest1, cache_dir, http_fetcher=fake_fetch)
            self.assertFalse(res1["cached"])
            self.assertEqual((res1["width"], res1["height"]), (1280, 720))
            self.assertTrue(res1["source_url"].endswith("sddefault.jpg"))
            self.assertTrue(dest1.exists())
            self.assertEqual(len(calls), 3)

            def fail_if_called(_url: str, _timeout: int) -> bytes:
                raise AssertionError("HTTP fetcher must not be called when cached")

            res2 = download_thumbnail(vid, dest2, cache_dir, http_fetcher=fail_if_called)
            self.assertTrue(res2["cached"])
            self.assertEqual((res2["width"], res2["height"]), (1280, 720))
            self.assertTrue(dest2.exists())

    def test_generate_contact_sheets_and_export_manifest_index(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "thumbs"
            out_dir.mkdir(parents=True, exist_ok=True)
            records = []
            for rank in range(1, 6):
                filename = f"{rank:02d}_vid0000000{rank}_title-{rank}.jpg"
                img_path = out_dir / filename
                img_path.write_bytes(_make_jpeg_bytes(640, 360, (rank * 30, 40, 90)))
                records.append(
                    {
                        "rank": rank,
                        "id": f"vid0000000{rank}",
                        "title": f"Movie Story #{rank} 🔥",
                        "view_count": 10000 * (6 - rank),
                        "duration": 900,
                        "url": f"https://www.youtube.com/watch?v=vid0000000{rank}",
                        "width": 640,
                        "height": 360,
                        "bytes": img_path.stat().st_size,
                        "filename": filename,
                        "path": str(img_path),
                        "source_url": "https://example.com/thumb.jpg",
                    }
                )

            sheets = generate_contact_sheets(records, out_dir, cols=2, rows=2)
            self.assertEqual(len(sheets), 2)
            for sheet in sheets:
                self.assertTrue(sheet.exists())
                with Image.open(sheet) as im:
                    self.assertEqual(im.format, "JPEG")

            manifest_path, index_path = export_manifest_and_index(
                output_dir=out_dir,
                channel_title="Test Channel 🔥",
                channel_url="https://www.youtube.com/@test/videos",
                total_found=10,
                records=records,
            )
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["channel_title"], "Test Channel")
            self.assertEqual(manifest["exported_count"], 5)
            self.assertEqual(len(manifest["thumbnails"]), 5)

            index_text = index_path.read_text(encoding="utf-8")
            self.assertNotIn("🔥", index_text)
            self.assertIn("#01 | Views: 50,000", index_text)
            self.assertIn("05_vid00000005_title-5.jpg", index_text)


if __name__ == "__main__":
    unittest.main()
