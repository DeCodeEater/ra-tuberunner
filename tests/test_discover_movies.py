"""Unit tests for discover_movies.py: Gate 0 pre-screen (window, risk tier, trailers) with a fake HTTP layer."""

from __future__ import annotations

import json
import os
import tempfile
import unittest
from datetime import date
from pathlib import Path
from unittest import mock
from urllib.parse import parse_qs, urlparse

import discover_movies as dm

TODAY = date(2026, 12, 4)


def details(tmdb_id, title, release, revenue, companies, imdb, language="en", trailers=()):
    return {
        "id": tmdb_id,
        "title": title,
        "release_date": release,
        "vote_average": 7.6,
        "vote_count": 5000,
        "popularity": 50.0,
        "revenue": revenue,
        "budget": 100_000_000,
        "runtime": 113,
        "genres": [{"id": 878, "name": "Science Fiction"}],
        "original_language": language,
        "overview": f"{title} premise.",
        "imdb_id": imdb,
        "production_companies": [{"name": c} for c in companies],
        "videos": {
            "results": [
                {"site": "YouTube", "type": "Trailer", "key": k, "official": off, "published_at": "2014-01-01"}
                for k, off in trailers
            ]
        },
    }


FILMS = {
    1: details(1, "Lion Film", "2015-03-01", 300_000_000, ["Lionsgate"], "tt0000001", trailers=[("abc", True)]),
    2: details(2, "Indie Made Disney Sold", "2016-05-01", 500_000_000, ["New Regency"], "tt0000002"),
    3: details(3, "Too New", "2026-10-01", 900_000_000, ["A24"], "tt0000003"),
    4: details(4, "Small Gross", "2012-01-01", 1_000_000, ["Neon"], "tt0000004"),
    5: details(5, "Mystery Studio", "2010-01-01", 200_000_000, ["Some Unknown Pictures"], "tt0000005"),
}


class FakeHttp:
    def __init__(self, wikidata=None, wikidata_error=None):
        self.calls: list[tuple[str, dict]] = []
        self.wikidata = wikidata if wikidata is not None else {
            "tt0000001": ["Lionsgate Films"],
            "tt0000002": ["Walt Disney Studios Motion Pictures"],
        }
        self.wikidata_error = wikidata_error

    def __call__(self, url, headers):
        self.calls.append((url, headers))
        parsed = urlparse(url)
        query = {k: v[0] for k, v in parse_qs(parsed.query).items()}
        if parsed.netloc == "query.wikidata.org":
            if self.wikidata_error:
                raise self.wikidata_error
            bindings = [
                {"imdb": {"value": imdb}, "distLabel": {"value": label}}
                for imdb, labels in self.wikidata.items()
                if imdb in query["query"]
                for label in labels
            ]
            return {"results": {"bindings": bindings}}
        path = parsed.path.removeprefix("/3")
        if path == "/genre/movie/list":
            return {"genres": [{"id": 878, "name": "Science Fiction"}, {"id": 53, "name": "Thriller"}]}
        if path == "/discover/movie":
            return {"results": [{"id": i} for i in FILMS], "total_pages": 1}
        if path == "/search/movie":
            hits = [d for d in FILMS.values() if d["title"].lower() == query["query"].lower()]
            if "primary_release_year" in query:
                hits = [d for d in hits if d["release_date"].startswith(query["primary_release_year"])]
            return {"results": [{"id": d["id"]} for d in hits]}
        if path.startswith("/movie/"):
            return FILMS[int(path.rsplit("/", 1)[1])]
        raise AssertionError(f"unexpected URL {url}")


def run_main(argv, fake, out_dir):
    with mock.patch.dict(os.environ, {"TMDB_API_KEY": "0123456789abcdef0123456789abcdef"}):
        code = dm.main([*argv, "--output-dir", str(out_dir)], fetch=fake, today=TODAY)
    reports = sorted(Path(out_dir).glob("*.json"))
    films = json.loads(reports[-1].read_text(encoding="utf-8")) if reports else []
    return code, films


class RiskTierTests(unittest.TestCase):
    def test_rulebook_tiers(self):
        self.assertEqual(dm.classify_risk(["Lionsgate"])[0], "moderate")
        self.assertEqual(dm.classify_risk(["A24"])[0], "moderate")
        self.assertEqual(dm.classify_risk(["Warner Bros. Pictures"])[0], "high")
        self.assertEqual(dm.classify_risk(["Columbia Pictures"])[0], "high")
        self.assertEqual(dm.classify_risk(["Paramount Pictures"])[0], "high")
        self.assertEqual(dm.classify_risk(["Universal Pictures"])[0], "high")
        self.assertEqual(dm.classify_risk(["Marvel Studios"])[0], "extreme")
        self.assertEqual(dm.classify_risk(["Toho Co., Ltd."])[0], "extreme")

    def test_fox_catalog_counts_as_disney(self):
        tier, reasons = dm.classify_risk(["20th Century Fox"])
        self.assertEqual(tier, "extreme")
        self.assertIn("Disney", reasons[0])

    def test_stricter_match_wins(self):
        tier, reasons = dm.classify_risk(["Blumhouse Productions", "Universal Pictures"])
        self.assertEqual(tier, "high")
        self.assertEqual(reasons, ["Universal: Universal Pictures"])

    def test_reasons_grouped_per_studio_group(self):
        tier, reasons = dm.classify_risk(["Lionsgate", "Lionsgate Films", "A24"])
        self.assertEqual(tier, "moderate")
        self.assertEqual(reasons, ["Independent / genre distributor: Lionsgate, Lionsgate Films, A24"])

    def test_japanese_language_is_extreme(self):
        self.assertEqual(dm.classify_risk(["Some Studio"], "ja")[0], "extreme")

    def test_no_match_is_unknown_not_moderate(self):
        self.assertEqual(dm.classify_risk(["Some Unknown Pictures"])[0], dm.UNKNOWN)
        self.assertEqual(dm.classify_risk([])[0], dm.UNKNOWN)

    def test_word_boundaries_avoid_false_hits(self):
        self.assertEqual(dm.classify_risk(["Foxtrot Films"])[0], dm.UNKNOWN)
        self.assertEqual(dm.classify_risk(["Neonlight Studio"])[0], dm.UNKNOWN)

    def test_tier_filter(self):
        self.assertTrue(dm.tier_allowed("moderate", "moderate", False))
        self.assertFalse(dm.tier_allowed("high", "moderate", False))
        self.assertFalse(dm.tier_allowed(dm.UNKNOWN, "high", False))
        self.assertTrue(dm.tier_allowed(dm.UNKNOWN, "high", True))
        self.assertTrue(dm.tier_allowed("extreme", None, False))


class HelperTests(unittest.TestCase):
    def test_parse_title_year_from_filenames(self):
        cases = {
            "Edge Of Tomorrow 2014 1080p DS4K SDR BluRay x265 10bit H": ("Edge Of Tomorrow", 2014),
            "John.Carter.2012.BluRay.1080p.5.1Ch.x264.Ganool": ("John Carter", 2012),
            "Blade.Runner.2049.2017.2160p": ("Blade Runner 2049", 2017),
            "1917 (2019)": ("1917", 2019),
            "Prisoners": ("Prisoners", None),
        }
        for text, expected in cases.items():
            self.assertEqual(dm.parse_title_year(text), expected, text)

    def test_subtract_months_clamps_day(self):
        self.assertEqual(dm.subtract_months(date(2026, 8, 31), 6), date(2026, 2, 28))
        self.assertEqual(dm.subtract_months(date(2026, 3, 15), 6), date(2025, 9, 15))

    def test_months_between(self):
        self.assertEqual(dm.months_between(date(2026, 6, 4), TODAY), 6)
        self.assertEqual(dm.months_between(date(2026, 6, 5), TODAY), 5)

    def test_trailers_official_first_youtube_only(self):
        videos = {
            "results": [
                {"site": "YouTube", "type": "Trailer", "key": "fan", "official": False},
                {"site": "Vimeo", "type": "Trailer", "key": "vim", "official": True},
                {"site": "YouTube", "type": "Teaser", "key": "tease", "official": True},
                {"site": "YouTube", "type": "Trailer", "key": "off", "official": True},
            ]
        }
        self.assertEqual(
            dm.official_trailers(videos),
            ["https://www.youtube.com/watch?v=off", "https://www.youtube.com/watch?v=fan"],
        )

    def test_auth_header_for_v4_token_and_query_for_v3_key(self):
        seen = []
        dm.Tmdb("eyJhbGciOi.payload.sig", lambda u, h: seen.append((u, h)) or {}).get("/x")
        self.assertEqual(seen[0][1]["Authorization"], "Bearer eyJhbGciOi.payload.sig")
        self.assertNotIn("api_key", seen[0][0])
        seen.clear()
        dm.Tmdb("abc123", lambda u, h: seen.append((u, h)) or {}).get("/x")
        self.assertIn("api_key=abc123", seen[0][0])
        self.assertNotIn("Authorization", seen[0][1])

    def test_wikidata_query_drops_malformed_ids(self):
        fake = FakeHttp()
        dm.wikidata_distributors(["tt0000002", 'tt1" } DELETE', ""], fake)
        query = parse_qs(urlparse(fake.calls[0][0]).query)["query"][0]
        self.assertIn('"tt0000002"', query)
        self.assertNotIn("DELETE", query)

    def test_discover_params(self):
        args = dm.build_arg_parser().parse_args(
            ["discover", "--genre", "sci-fi", "--to-year", "2020", "--from-year", "2000", "--sort", "popularity"]
        )
        params = dm.build_discover_params(args, [878, 53], [16], TODAY)
        self.assertEqual(params["with_genres"], "878|53")
        self.assertEqual(params["without_genres"], "16")
        self.assertEqual(params["primary_release_date.lte"], "2020-12-31")
        self.assertEqual(params["primary_release_date.gte"], "2000-01-01")
        self.assertEqual(params["sort_by"], "popularity.desc")
        args.to_year = None
        self.assertEqual(dm.build_discover_params(args, [], [], TODAY)["primary_release_date.lte"], "2026-06-04")

    def test_unknown_genre_lists_choices(self):
        with self.assertRaises(SystemExit) as ctx:
            dm.resolve_genres(["westerns"], {"science fiction": 878})
        self.assertIn("science fiction", str(ctx.exception))
        self.assertEqual(dm.resolve_genres(["Sci-Fi"], {"science fiction": 878}), [878])


class EndToEndTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def test_discover_filters_window_revenue_and_risk(self):
        code, films = run_main(
            ["discover", "--genre", "sci-fi", "--min-revenue", "50000000", "--max-risk", "moderate"],
            FakeHttp(),
            self.tmp.name,
        )
        self.assertEqual(code, 0)
        # Too New fails G0.1, Small Gross fails revenue, Disney-distributed is extreme, Mystery is unknown.
        self.assertEqual([f["title"] for f in films], ["Lion Film"])
        self.assertEqual(films[0]["trailers"], ["https://www.youtube.com/watch?v=abc"])

    def test_wikidata_distributor_overrides_indie_producer(self):
        _, films = run_main(["discover", "--include-unknown"], FakeHttp(), self.tmp.name)
        by_title = {f["title"]: f for f in films}
        self.assertEqual(by_title["Indie Made Disney Sold"]["risk_tier"], "extreme")
        self.assertEqual(by_title["Indie Made Disney Sold"]["wikidata_studios"], ["Walt Disney Studios Motion Pictures"])
        self.assertNotIn("Too New", by_title)
        # Sorted by box office, highest first.
        self.assertEqual(films[0]["title"], "Indie Made Disney Sold")

    def test_include_unknown_keeps_unmatched_studios(self):
        _, films = run_main(["discover", "--max-risk", "high", "--include-unknown"], FakeHttp(), self.tmp.name)
        self.assertIn("Mystery Studio", [f["title"] for f in films])

    def test_wikidata_failure_never_leaves_moderate(self):
        fake = FakeHttp(wikidata_error=dm.URLError("down"))
        with mock.patch.object(dm.time, "sleep"):
            _, films = run_main(["discover", "--max-risk", "moderate"], fake, self.tmp.name)
        self.assertEqual(films, [])  # Lion Film is Moderate only on TMDB data, so it drops to Unknown
        _, films = run_main(["discover", "--include-unknown", "--no-wikidata"], FakeHttp(), self.tmp.name)
        lion = next(f for f in films if f["title"] == "Lion Film")
        self.assertEqual(lion["risk_tier"], dm.UNKNOWN)
        self.assertIn("Moderate from TMDB only", lion["risk_reasons"][0])

    def test_failed_batch_only_marks_its_own_films(self):
        calls = {"n": 0}

        def flaky(url, headers):
            calls["n"] += 1
            if calls["n"] <= 3:  # first batch fails all attempts
                raise dm.URLError("timeout")
            return {"results": {"bindings": [{"imdb": {"value": "tt0000099"}, "distLabel": {"value": "A24"}}]}}

        ids = [f"tt{n:07d}" for n in range(1, 31)]
        with mock.patch.object(dm.time, "sleep"):
            found, failed = dm.wikidata_distributors(ids, flaky)
        self.assertEqual(len(failed), dm.WIKIDATA_BATCH)
        self.assertNotIn("tt0000030", failed)
        self.assertEqual(found, {"tt0000099": ["A24"]})

    def test_lookup_marks_window_and_reports_missing(self):
        code, films = run_main(["lookup", "Too New", "Lion Film (2015)", "Nonexistent Film"], FakeHttp(), self.tmp.name)
        self.assertEqual(code, 0)
        self.assertEqual([f["title"] for f in films], ["Lion Film", "Too New"])  # window failures sort last
        self.assertFalse(films[1]["window_ok"])
        report = next(Path(self.tmp.name).glob("*.md")).read_text(encoding="utf-8")
        self.assertIn("Nonexistent Film", report)
        self.assertIn("FAIL (<6 mo)", report)
        self.assertIn("not endorsed or certified by TMDB", report)

    def test_scan_parses_files_and_skips_samples(self):
        library = Path(self.tmp.name) / "lib"
        library.mkdir()
        for name in ("Lion.Film.2015.1080p.mkv", "Lion.Film.2015.sample.mkv", "notes.txt"):
            (library / name).write_text("x")
        _, films = run_main(["scan", str(library)], FakeHttp(), Path(self.tmp.name) / "out")
        self.assertEqual(len(films), 1)
        self.assertTrue(films[0]["local_file"].endswith("Lion.Film.2015.1080p.mkv"))

    def test_missing_key_exits_cleanly(self):
        with mock.patch.dict(os.environ, {"TMDB_API_KEY": ""}):
            self.assertEqual(dm.main(["lookup", "x"], fetch=FakeHttp(), today=TODAY), 2)

    def test_default_output_is_niche_research(self):
        self.assertEqual(dm.research_dir("movie-recaps", "discovery"), Path("niches/movie-recaps/research/discovery"))


if __name__ == "__main__":
    unittest.main()
