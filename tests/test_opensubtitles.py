"""Offline tests for tools/subtitles/opensubtitles.py (no network: a fake transport answers)."""

import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

_TOOL_DIR = Path(__file__).resolve().parent.parent / "tools" / "subtitles"
if str(_TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOL_DIR))

import opensubtitles as osub  # noqa: E402

SRT = b"\xef\xbb\xbf1\r\n00:00:01,000 --> 00:00:02,000\r\nHello.\r\n\r\n2\r\n00:00:03,000 --> 00:00:04,000\r\nCaf\xc3\xa9.\r\n"


def _item(file_id, release, *, hash_match=False, hi=False, ai=False, trusted=False, dl=0, files=1, fps=24.0):
    return {
        "id": str(file_id),
        "attributes": {
            "language": "en", "release": release, "fps": fps, "hearing_impaired": hi,
            "ai_translated": ai, "machine_translated": False, "from_trusted": trusted,
            "moviehash_match": hash_match, "download_count": dl, "url": "",
            "feature_details": {"title": "Edge of Tomorrow", "year": 2014, "imdb_id": 1631867},
            "files": [{"file_id": file_id + i, "file_name": f"{release}.srt", "cd_number": i + 1} for i in range(files)],
        },
    }


class FakeTransport:
    def __init__(self, items, srt=SRT):
        self.items, self.srt, self.calls = items, srt, []

    def __call__(self, method, url, headers, body):
        self.calls.append((method, url, headers, json.loads(body) if body else None))
        if url.startswith(osub.API_BASE + "/subtitles"):
            return 200, json.dumps({"data": self.items}).encode()
        if url == osub.API_BASE + "/download":
            return 200, json.dumps({"link": "https://dl.example/x.srt", "file_name": "x.srt", "remaining": 4}).encode()
        if url == "https://dl.example/x.srt":
            return 200, self.srt
        return 404, b'{"message": "not found"}'


def _reference_hash(data: bytes) -> str:
    total = len(data)
    for chunk in (data[:65536], data[-65536:]):
        for (w,) in struct.iter_unpack("<Q", chunk):
            total = (total + w) % 2**64
    return f"{total:016x}"


class HashTests(unittest.TestCase):
    def test_hash_matches_reference_and_is_16_hex(self):
        data = bytes((i * 37) % 256 for i in range(300_000))
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "v.bin"
            p.write_bytes(data)
            h = osub.movie_hash(p)
        self.assertEqual(h, _reference_hash(data))
        self.assertEqual(len(h), 16)

    def test_small_file_is_refused(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "v.bin"
            p.write_bytes(b"x" * 1000)
            with self.assertRaises(osub.OpenSubtitlesError):
                osub.movie_hash(p)


class ParamTests(unittest.TestCase):
    def test_params_lowercase_and_sorted(self):
        params = osub.search_params("Edge of Tomorrow", year=2014, moviehash="ABCDEF0123456789")
        self.assertEqual(list(params), sorted(params))
        self.assertEqual(params["query"], "edge of tomorrow")
        self.assertEqual(params["moviehash"], "abcdef0123456789")

    def test_imdb_replaces_query_and_year(self):
        params = osub.search_params("x", year=2014, imdb_id="tt1631867")
        self.assertEqual(params["imdb_id"], "1631867")
        self.assertNotIn("query", params)
        self.assertNotIn("year", params)

    def test_needs_something_to_search(self):
        with self.assertRaises(osub.OpenSubtitlesError):
            osub.search_params(None)


class RankTests(unittest.TestCase):
    def test_hash_match_beats_popularity_and_ai_sinks(self):
        cands = osub.parse_candidates({"data": [
            _item(10, "popular", dl=90000, trusted=True),
            _item(20, "exact-release", hash_match=True, dl=5),
            _item(30, "ai", ai=True, dl=999999),
            _item(40, "two-cd", dl=100000, files=2),
        ]})
        order = [c.release for c in osub.rank(cands)]
        self.assertEqual(order[0], "exact-release")
        self.assertEqual(order[1], "popular")
        self.assertEqual(order[-1], "ai")

    def test_hi_preference(self):
        cands = osub.parse_candidates({"data": [_item(1, "plain", dl=10), _item(2, "sdh", hi=True, dl=5)]})
        self.assertEqual(osub.rank(cands)[0].release, "plain")
        self.assertEqual(osub.rank(cands, prefer_hi=True)[0].release, "sdh")


class OneFilmTests(unittest.TestCase):
    def test_other_films_are_dropped(self):
        other = _item(99, "The Nightwatch", dl=10**6)
        other["attributes"]["feature_details"] = {"title": "The Nightwatch", "year": 1994, "imdb_id": 111}
        cands = osub.parse_candidates({"data": [other, _item(1, "a"), _item(2, "b")]})
        kept, dropped = osub.one_film(cands, 2014)
        self.assertEqual(dropped, 1)
        self.assertEqual({c.imdb_id for c in kept}, {1631867})


class DownloadTests(unittest.TestCase):
    def _run(self, argv, transport):
        env = {"OPENSUBTITLES_API_KEY": "k"}
        with mock.patch.dict("os.environ", env, clear=True):
            return osub.main(argv, transport=transport)

    def test_download_writes_utf8_srt_and_metadata(self):
        t = FakeTransport([_item(10, "popular", dl=50), _item(20, "exact", hash_match=True)])
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "media" / "transcript.srt"
            rc = self._run(["download", "Edge of Tomorrow", "--year", "2014", "--out", str(out)], t)
            self.assertEqual(rc, 0)
            text = out.read_text(encoding="utf-8")
            self.assertNotIn("\r", text)
            self.assertFalse(text.startswith("﻿"))
            self.assertIn("Café.", text)
            meta = json.loads((out.parent / "transcript.srt.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["file_id"], 20)
        self.assertEqual(meta["cues"], 2)
        self.assertEqual(meta["candidate"]["release"], "exact")
        download_call = [c for c in t.calls if c[1].endswith("/download")][0]
        self.assertEqual(download_call[3], {"file_id": 20})
        self.assertEqual(download_call[2]["Api-Key"], "k")
        self.assertTrue(download_call[2]["User-Agent"])

    def test_pick_chooses_other_rank(self):
        t = FakeTransport([_item(10, "a", dl=50), _item(20, "b", dl=5)])
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "s.srt"
            self._run(["download", "x", "--out", str(out), "--pick", "2"], t)
            meta = json.loads(Path(str(out) + ".json").read_text(encoding="utf-8"))
        self.assertEqual(meta["file_id"], 20)

    def test_existing_file_is_not_overwritten(self):
        t = FakeTransport([_item(10, "a")])
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "s.srt"
            out.write_text("keep", encoding="utf-8")
            rc = self._run(["download", "x", "--out", str(out)], t)
            self.assertEqual(rc, 1)
            self.assertEqual(out.read_text(encoding="utf-8"), "keep")
        self.assertEqual(t.calls, [])

    def test_empty_download_writes_nothing(self):
        t = FakeTransport([_item(10, "a")], srt=b"<html>limit reached</html>")
        with tempfile.TemporaryDirectory() as d:
            out = Path(d) / "s.srt"
            rc = self._run(["download", "x", "--out", str(out)], t)
            self.assertEqual(rc, 1)
            self.assertFalse(out.exists())

    def test_missing_key_fails_cleanly(self):
        with mock.patch.dict("os.environ", {}, clear=True):
            rc = osub.main(["search", "x"], transport=FakeTransport([]))
        self.assertEqual(rc, 1)

    def test_http_error_is_reported(self):
        def t(method, url, headers, body):
            return 429, b'{"message": "You have downloaded your allowed 5 subtitles"}'
        with mock.patch.dict("os.environ", {"OPENSUBTITLES_API_KEY": "k"}, clear=True):
            with mock.patch("sys.stderr") as err:
                rc = osub.main(["search", "x"], transport=t)
        self.assertEqual(rc, 1)
        self.assertIn("429", "".join(str(c) for c in err.write.call_args_list))


if __name__ == "__main__":
    unittest.main()
