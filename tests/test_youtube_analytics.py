"""Unit tests for tools/analytics/youtube_analytics.py. No network: the API is a fake client."""

import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

_TOOL_DIR = Path(__file__).resolve().parent.parent / "tools" / "analytics"
if str(_TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(_TOOL_DIR))

import youtube_analytics as ya  # noqa: E402


def _curve(fn):
    return [{"ratio": i / 100, "watch": fn(i / 100)} for i in range(1, 101)]


class ParsingTests(unittest.TestCase):
    def test_iso_duration(self):
        self.assertEqual(ya.parse_iso_duration("PT1M2S"), 62)
        self.assertEqual(ya.parse_iso_duration("PT1H0M5S"), 3605)
        self.assertEqual(ya.parse_iso_duration("PT45S"), 45)
        self.assertEqual(ya.parse_iso_duration("P1DT1S"), 86401)
        self.assertEqual(ya.parse_iso_duration("bogus"), 0)

    def test_video_id_from_urls(self):
        for text in ("https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=3", "https://youtu.be/dQw4w9WgXcQ",
                     "https://youtube.com/shorts/dQw4w9WgXcQ?feature=share", "dQw4w9WgXcQ",
                     "https://studio.youtube.com/video/dQw4w9WgXcQ/analytics"):
            self.assertEqual(ya.parse_video_id(text), "dQw4w9WgXcQ")
        with self.assertRaises(SystemExit):
            ya.parse_video_id("not a video")

    def test_analytics_day_is_pacific(self):
        # Analytics days run on Pacific Time: 01:41 UTC is still the day before there.
        self.assertEqual(ya.analytics_day("2026-12-06T01:41:25Z"), "2026-12-05")
        self.assertEqual(ya.analytics_day("2026-12-06T07:59:59Z"), "2026-12-05")
        self.assertEqual(ya.analytics_day("2026-12-06T08:00:00Z"), "2026-12-06")
        self.assertEqual(ya.analytics_day("2026-12-07T19:47:04Z"), "2026-12-07")

    def test_analytics_rows(self):
        resp = {"columnHeaders": [{"name": "video"}, {"name": "views"}], "rows": [["a", 3], ["b", 1]]}
        self.assertEqual(ya.analytics_rows(resp), [{"video": "a", "views": 3}, {"video": "b", "views": 1}])
        self.assertEqual(ya.analytics_rows({"columnHeaders": [{"name": "views"}]}), [])

    def test_project_context(self):
        p = Path("niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter")
        ctx = ya.project_context(p)
        self.assertEqual((ctx["channel"], ctx["format"], ctx["name"]), ("ra-movie-recaps", "short", "john-carter"))
        with self.assertRaises(SystemExit):
            ya.project_context(Path("niches/movie-recaps/research/x"))


class RetentionTests(unittest.TestCase):
    def test_finds_cliff_and_ignores_hook_and_outro(self):
        # 600 s video: slow decline, a cliff at 50% (300 s), and a steep outro.
        def watch(r):
            w = 1.0 - 0.2 * r
            if r >= 0.5:
                w -= 0.15
            if r > 0.96:
                w -= 0.3
            return w

        res = ya.analyze_retention(_curve(watch), 600, "long")
        self.assertEqual(res["hook"]["seconds"], 30)
        self.assertTrue(res["drops"])
        biggest = max(res["drops"], key=lambda d: d["loss"])
        self.assertLessEqual(biggest["t0"], 300)
        self.assertGreaterEqual(biggest["t1"], 300)
        self.assertTrue(all(d["t1"] <= 600 * 0.95 for d in res["drops"]))
        self.assertTrue(all(d["t0"] >= 30 for d in res["drops"]))

    def test_drops_do_not_overlap(self):
        res = ya.analyze_retention(_curve(lambda r: 1.0 - 0.5 * r), 600, "long", n_drops=5)
        starts = [d["t0"] for d in res["drops"]]
        self.assertEqual(len(starts), 5)
        self.assertTrue(all(b - a >= 18 for a, b in zip(starts, starts[1:])))  # 3 points x 6 s

    def test_short_hook_and_replay_spike(self):
        def watch(r):
            return 1.3 - 0.4 * r + (0.2 if 0.40 <= r < 0.45 else 0)

        res = ya.analyze_retention(_curve(watch), 60, "short")
        self.assertEqual(res["hook"]["seconds"], 3)
        self.assertGreater(res["hook"]["at_hook"], 1.0)  # replays push Shorts over 100%
        self.assertTrue(any(23 <= s["t1"] <= 25 for s in res["spikes"]))

    def test_empty_curve(self):
        self.assertEqual(ya.analyze_retention([], 100, "long")["drops"], [])


class ReachTests(unittest.TestCase):
    def _write(self, folder, name, rows):
        header = "date,channel_id,video_id,video_thumbnail_impressions,video_thumbnail_impressions_ctr\n"
        (folder / name).write_text(header + "".join(f"{r}\n" for r in rows), encoding="utf-8")

    def test_newest_backfill_wins_and_ctr_is_weighted(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            self._write(d, "20261201__20261203000000__r1.csv", ["20261201,UC1,vidA,1000,0.10"])
            self._write(d, "20261201__20261205000000__r2.csv", ["20261201,UC1,vidA,100,0.05"])  # later backfill
            self._write(d, "20261202__20261204000000__r3.csv", ["20261202,UC1,vidA,300,0.01", "20261202,UC1,,50,0.5"])
            out, scale = ya.aggregate_reach(d.glob("*.csv"))
        self.assertEqual(scale, "fraction")
        self.assertEqual(out["vidA"]["impressions"], 400)
        self.assertAlmostEqual(out["vidA"]["ctr"], (100 * 0.05 + 300 * 0.01) / 400, places=5)
        self.assertEqual(out["vidA"]["days"], 2)
        self.assertNotIn("", out)

    def test_percent_scale_detected(self):
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            self._write(d, "20261201__1__r1.csv", ["20261201,UC1,vidA,200,5.0"])
            out, scale = ya.aggregate_reach(d.glob("*.csv"))
        self.assertEqual(scale, "percent")
        self.assertAlmostEqual(out["vidA"]["ctr"], 0.05)

    def test_reach_file_name_sorts_backfill_last(self):
        a = ya.reach_file_name({"id": "1", "startTime": "2026-12-01T08:00:00Z", "createTime": "2026-12-03T01:00:00Z"})
        b = ya.reach_file_name({"id": "2", "startTime": "2026-12-01T08:00:00Z", "createTime": "2026-12-05T01:00:00Z"})
        self.assertTrue(a.startswith("20261201__") and a < b)


def _draft(segments, duration_s):
    texts, segs = [], []
    for i, (start, dur, text) in enumerate(segments):
        texts.append({"id": f"m{i}", "type": "subtitle", "content": json.dumps({"text": text})})
        segs.append({"material_id": f"m{i}", "target_timerange": {"start": int(start * 1e6), "duration": int(dur * 1e6)}})
    texts.append({"id": "title", "type": "text", "content": json.dumps({"text": "WATERMARK"})})
    segs.append({"material_id": "title", "target_timerange": {"start": 0, "duration": int(duration_s * 1e6)}})
    return {"duration": int(duration_s * 1e6), "materials": {"texts": texts},
            "tracks": [{"type": "video", "segments": []}, {"type": "text", "segments": segs}]}


class DraftAndMarkdownTests(unittest.TestCase):
    def test_captions_from_draft_prefer_subtitles(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "draft.json"
            p.write_text(json.dumps(_draft([(0, 2, "HE WAKES UP"), (2, 2, "ON THE BEACH")], 60)), encoding="utf-8")
            caps, dur = ya.load_draft_captions(p)
            self.assertTrue(ya.is_capcut_draft(p))
        self.assertEqual(dur, 60)
        self.assertEqual([c["text"] for c in caps], ["HE WAKES UP", "ON THE BEACH"])
        self.assertEqual([c["text"] for c in ya.captions_between(caps, 3.5, 3.9, pad=0)], ["ON THE BEACH"])

    def test_merge_keeps_notes(self):
        first = ya.merge_generated(None, "v1 numbers", "john-carter")
        self.assertIn("# Post-mortem: john-carter", first)
        edited = first.replace("never rewrites this section.", "never rewrites this section.\n\nGemini: hook is slow.")
        second = ya.merge_generated(edited, "v2 numbers", "john-carter")
        self.assertIn("v2 numbers", second)
        self.assertNotIn("v1 numbers", second)
        self.assertIn("Gemini: hook is slow.", second)


class FakeClient:
    """Answers the calls pull_channel makes, keyed by URL and the query's interesting params."""

    def __init__(self):
        self.calls = []
        self.downloads = 0

    def get_json(self, url, params=None):
        params = params or {}
        self.calls.append((url, params))
        if url.endswith("/channels"):
            return {"items": [{"id": "UC1", "snippet": {"title": "Ra Movie Recaps", "publishedAt": "2026-11-01T00:00:00Z"},
                               "contentDetails": {"relatedPlaylists": {"uploads": "UU1"}},
                               "statistics": {"subscriberCount": "12", "viewCount": "3400"}}]}
        if url.endswith("/playlistItems"):
            return {"items": [{"contentDetails": {"videoId": "vidLong0001"}}, {"contentDetails": {"videoId": "vidShort001"}}]}
        if url.endswith("/videos"):
            return {"items": [
                {"id": "vidLong0001", "snippet": {"title": "Soldier Relives the Same Battle", "publishedAt": "2026-12-01T10:00:00Z"},
                 "status": {"privacyStatus": "public"}, "contentDetails": {"duration": "PT10M"}, "statistics": {"viewCount": "3250"}},
                {"id": "vidShort001", "snippet": {"title": "He Jumps a Mile", "publishedAt": "2026-12-05T10:00:00Z"},
                 "status": {"privacyStatus": "private"}, "contentDetails": {"duration": "PT58S"}, "statistics": {"viewCount": "0"}},
            ]}
        if url == ya.ANALYTICS_API:
            if params.get("dimensions") == "video":
                return {"columnHeaders": [{"name": n} for n in ["video", "views", "averageViewDuration", "averageViewPercentage"]],
                        "rows": [["vidLong0001", 3000, 210, 35.0]]}
            if params.get("dimensions") == "elapsedVideoTimeRatio":
                if "relativeRetentionPerformance" in params["metrics"]:
                    raise ya.ApiError(400, "metric not supported")  # exercise the fallback
                return {"columnHeaders": [{"name": "elapsedVideoTimeRatio"}, {"name": "audienceWatchRatio"}],
                        "rows": [[c["ratio"], c["watch"]] for c in _curve(lambda r: 1 - 0.6 * r)]}
            if params.get("dimensions") == "insightTrafficSourceType":
                return {"columnHeaders": [{"name": "insightTrafficSourceType"}, {"name": "views"}], "rows": [["SUBSCRIBER", 10]]}
        if url.endswith("/jobs"):
            return {"jobs": [{"id": "job1", "reportTypeId": "channel_reach_basic_a1"}]}
        if url.endswith("/jobs/job1/reports"):
            return {"reports": [{"id": "rep1", "startTime": "2026-12-02T08:00:00Z", "createTime": "2026-12-04T00:00:00Z",
                                 "downloadUrl": "https://dl/rep1"}]}
        raise AssertionError(f"unexpected call {url} {params}")

    def post_json(self, url, body):
        raise AssertionError("pull must not create anything")

    def get_text(self, url):
        assert url == "https://dl/rep1"
        self.downloads += 1
        return ("video_id,date,channel_id,video_thumbnail_impressions,video_thumbnail_impressions_ctr\n"
                "vidLong0001,20261202,UC1,5000,0.042\n")


class PullTests(unittest.TestCase):
    def test_pull_writes_snapshot_overview_and_reach(self):
        with tempfile.TemporaryDirectory() as td:
            ch_dir = Path(td) / "niches" / "movie-recaps" / "channels" / "ra-movie-recaps"
            proj = ch_dir / "projects" / "long" / "edge-of-tomorrow"
            proj.mkdir(parents=True)
            (proj / "youtube.json").write_text(json.dumps({"video_id": "vidLong0001"}), encoding="utf-8")
            client = FakeClient()
            snap = ya.pull_channel(client, "ra-movie-recaps", ch_dir, today=date(2026, 12, 6))

            out = ch_dir / "analytics"
            self.assertTrue((out / "latest.json").exists())
            self.assertTrue((out / "history" / "2026-12-06.json").exists())
            self.assertEqual(len(list((out / "reach" / "channel_reach_basic_a1").glob("*.csv"))), 1)
            overview = (out / "OVERVIEW.md").read_text(encoding="utf-8")

            # A second pull doesn't download the same report again.
            self.assertEqual(ya.download_reach(client, out / "reach"), 0)
            self.assertEqual(client.downloads, 1)

        vids = {v["id"]: v for v in snap["videos"]}
        long_v, short_v = vids["vidLong0001"], vids["vidShort001"]
        self.assertEqual(long_v["project"], "projects/long/edge-of-tomorrow")
        self.assertEqual((long_v["format"], long_v["format_source"]), ("long", "project"))
        self.assertEqual((short_v["format"], short_v["format_source"]), ("short", "length"))
        self.assertEqual(len(long_v["retention"]), 100)
        self.assertEqual(long_v["reach"]["impressions"], 5000)
        self.assertAlmostEqual(long_v["reach"]["ctr"], 0.042)
        self.assertEqual(short_v["retention"], [])  # no views -> no per-video queries
        self.assertIn("Soldier Relives the Same Battle", overview)
        self.assertIn("| Live views | Analytics views |", overview)
        self.assertIn("| 3,250 | 3,000 |", overview)
        self.assertIn("4.2%", overview)
        self.assertIn("He Jumps a Mile (private)", overview)

        # Retention for a video only asks for days since it was published.
        ret_calls = [p for u, p in client.calls if p.get("dimensions") == "elapsedVideoTimeRatio"]
        self.assertTrue(all(p["startDate"] == "2026-12-01" and p["endDate"] == "2026-12-06" for p in ret_calls))

    def test_per_video_queries_start_on_the_pacific_day(self):
        # Published 01:41 UTC = the evening before in Pacific Time, where the first data lands.
        # Starting from the UTC date returned no curve for the John Carter Short (2026-12-08).
        client = FakeClient()
        real_get = client.get_json

        def get_json(url, params=None):
            resp = real_get(url, params)
            if url.endswith("/videos"):
                resp["items"][0]["snippet"]["publishedAt"] = "2026-12-02T01:41:25Z"
            return resp

        client.get_json = get_json
        with tempfile.TemporaryDirectory() as td:
            snap = ya.pull_channel(client, "ra-movie-recaps", Path(td), today=date(2026, 12, 6))
        per_video = [p for u, p in client.calls
                     if p.get("dimensions") in ("elapsedVideoTimeRatio", "insightTrafficSourceType")]
        self.assertTrue(per_video)
        self.assertEqual({p["startDate"] for p in per_video}, {"2026-12-01"})
        self.assertEqual(len(snap["videos"][0]["retention"]), 100)

    def test_overview_handles_missing_public_stats(self):
        snap = {
            "pulled": "now",
            "range": ["2026-12-01", "2026-12-06"],
            "channel": {"title": "Ra Movie Recaps", "subscribers": 10, "views": 100},
            "videos": [
                {
                    "id": "v1",
                    "title": "No Stats",
                    "published": "2026-12-06T00:00:00Z",
                    "privacy": "public",
                    "format": "short",
                    "format_source": "project",
                    "project": "projects/shorts/x",
                    "public_stats": {},
                    "analytics": {"views": 50},
                }
            ],
        }
        overview = ya.render_overview(snap)
        self.assertIn("| – | 50 |", overview)

    def test_postmortem_markdown_maps_drops_to_captions(self):
        v = {"id": "vidLong0001", "title": "T", "format": "long", "duration": 600.0, "privacy": "public",
             "published": "2026-12-01", "analytics": {"views": 10}, "reach": None, "traffic": {},
             "retention": _curve(lambda r: 1 - 0.1 * r - (0.2 if r >= 0.5 else 0))}
        v["retention_summary"] = ya.analyze_retention(v["retention"], 600, "long")
        caps = [{"start": 295.0, "end": 302.0, "text": "THEN THE ALIENS WIN", "subtitle": True}]
        md = ya.render_postmortem(v, {"pulled": "now", "reach_ctr_scale": "fraction"}, caps, Path("d.json"), 640.0)
        self.assertIn("THEN THE ALIENS WIN", md)
        self.assertIn("Warning:", md)  # draft length 640 s vs upload 600 s
        self.assertIn("ffmpeg -ss 0.0", md)

    def test_postmortem_reads_burned_in_captions_when_draft_has_no_text(self):
        # Captions rendered by tools/captions as an overlay video leave the CapCut draft with no text track.
        with tempfile.TemporaryDirectory() as td:
            ch_dir = Path(td) / "niches" / "movie-recaps" / "channels" / "ra-movie-recaps"
            proj = ch_dir / "projects" / "shorts" / "gods-of-egypt"
            (proj / "capcut").mkdir(parents=True)
            (proj / "captions").mkdir()
            (ch_dir / "analytics").mkdir()
            (proj / "youtube.json").write_text(json.dumps({"video_id": "vidShort001"}), encoding="utf-8")
            (proj / "capcut" / "draft_v2.json").write_text(json.dumps(
                {"duration": 60_000_000, "tracks": [{"type": "video", "segments": []}], "materials": {"texts": []}}),
                encoding="utf-8")
            (proj / "captions" / "captions.json").write_text(json.dumps(
                {"duration": 60.0, "captions": [{"start": 29.0, "end": 31.5, "text": "THEN HE TORE OUT  BOTH EYES"}]}),
                encoding="utf-8")
            video = {"id": "vidShort001", "title": "Never Accept Your Uncle's Gift", "duration": 60.0,
                     "privacy": "public", "published": "2026-12-07T19:47:04Z", "analytics": {"views": 900},
                     "reach": None, "traffic": {},
                     "retention": _curve(lambda r: 1 - 0.1 * r - (0.2 if r >= 0.5 else 0))}
            (ch_dir / "analytics" / "latest.json").write_text(json.dumps(
                {"pulled": "now", "reach_ctr_scale": "fraction", "videos": [video]}), encoding="utf-8")

            self.assertEqual(ya.main(["postmortem", str(proj)]), 0)
            md = (proj / "POSTMORTEM.md").read_text(encoding="utf-8")
        self.assertIn("Lines on screen come from `captions.json`", md)
        self.assertIn("THEN HE TORE OUT BOTH EYES", md)
        self.assertNotIn("Warning:", md)  # the draft's 60 s matches the upload


if __name__ == "__main__":
    unittest.main()
