"""Unit tests for competitor title normalization, analysis, summary, export, and caching."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from fetch_competitor_titles import (
    analyze_title,
    collect_channel_titles,
    export_title_analysis,
    normalize_title,
    summarize_corpus,
)


class TitleFetcherTests(unittest.TestCase):
    """Offline tests for title feature extraction, aggregation, exports, and caching."""

    def test_normalize_title_strips_emoji_and_normalizes_quotes(self) -> None:
        raw = "She\u2019s \u201cTrapped\u201d in HELL \U0001f525\U0001f525   Forever\u2018"
        cleaned = normalize_title(raw)
        self.assertEqual(cleaned, 'She\'s "Trapped" in HELL Forever\'')

    def test_analyze_title_counts_all_caps_and_punctuation(self) -> None:
        title = (
            "NASA and CIA Uncover WWII Base \u2014 They Decide to NUKE HELL... "
            "Can Anyone Survive?"
        )
        info = analyze_title(title)
        self.assertEqual(info["all_caps_words"], ["NUKE", "HELL"])
        self.assertTrue(info["has_all_caps_word"])
        self.assertFalse(info["has_number"])
        self.assertTrue(info["punctuation"]["dash"])
        self.assertTrue(info["punctuation"]["ellipsis"])
        self.assertTrue(info["punctuation"]["question"])
        self.assertFalse(info["punctuation"]["comma"])
        self.assertFalse(info["punctuation"]["colon"])
        self.assertFalse(info["punctuation"]["exclamation"])

        # Acronym-only title should not trigger emphasis ALL-CAPS
        info_acronym = analyze_title("NASA Sent Him to Space With CIA Agents")
        self.assertEqual(info_acronym["all_caps_words"], [])
        self.assertFalse(info_acronym["has_all_caps_word"])

    def test_analyze_title_classifies_archetypes_openers_and_connectors(self) -> None:
        t_world = analyze_title(
            "In 1381, 1,000,000 Peasants Are Hunting the King After He Raises Taxes by 0.1%"
        )
        self.assertEqual(t_world["opener_type"], "time_or_world_setting")
        self.assertEqual(t_world["archetype"], "world_rule_dystopia")
        self.assertTrue(t_world["has_number"])
        self.assertIn("after", t_world["connectors"])

        t_irony = analyze_title(
            "Soldier Finds Kids Living Alone Unaware They Are Far More Dangerous"
        )
        self.assertEqual(t_irony["opener_type"], "role_or_group")
        self.assertEqual(t_irony["archetype"], "dramatic_irony_trap")
        self.assertIn("unaware_or_not_knowing", t_irony["connectors"])

        t_twist = analyze_title(
            "Man Tries to Save His Family But Ends Up Trapped Forever"
        )
        self.assertEqual(t_twist["opener_type"], "anonymous_protagonist")
        self.assertEqual(t_twist["archetype"], "premise_twist_but_only_to")
        self.assertIn("but", t_twist["connectors"])

        t_conseq = analyze_title(
            "Deadly Virus Spreads Rapidly Causing Everyone to Flee"
        )
        self.assertEqual(t_conseq["opener_type"], "threat_or_phenomenon")
        self.assertEqual(t_conseq["archetype"], "escalating_consequence")
        self.assertIn("causing", t_conseq["connectors"])

        t_hook = analyze_title("Secret Underground Game Where You Gamble Your Life")
        self.assertEqual(t_hook["archetype"], "high_concept_hook")
        self.assertIn("where", t_hook["connectors"])

    def test_summarize_corpus_computes_medians_and_breakdowns(self) -> None:
        videos = [
            {
                "id": "vid00000001",
                "title": "In Future, Humans Must Survive 12 Hours",
                "view_count": 300000,
                "duration": 900,
            },
            {
                "id": "vid00000002",
                "title": "Man Enters House Unaware of the Trap",
                "view_count": 100000,
                "duration": 800,
            },
            {
                "id": "vid00000003",
                "title": "Girl Escapes Prison, But Guards NUKE the City",
                "view_count": None,
                "duration": 700,
            },
        ]
        summary = summarize_corpus(videos)
        self.assertEqual(summary["count"], 3)
        self.assertEqual(summary["views"]["min"], 100000)
        self.assertEqual(summary["views"]["median"], 200000.0)
        self.assertEqual(summary["views"]["max"], 300000)
        self.assertEqual(summary["duration_sec"]["median"], 800.0)
        self.assertEqual(summary["word_count"]["min"], 7)
        self.assertEqual(summary["word_count"]["max"], 8)
        self.assertAlmostEqual(summary["feature_rates"]["has_number"], 33.3, places=1)
        self.assertAlmostEqual(summary["feature_rates"]["has_all_caps_word"], 33.3, places=1)
        self.assertIn("world_rule_dystopia", summary["archetype_breakdown"])
        self.assertEqual(
            summary["archetype_breakdown"]["world_rule_dystopia"]["median_views"],
            300000,
        )
        self.assertIsNone(
            summary["archetype_breakdown"]["premise_twist_but_only_to"]["median_views"]
        )

    def test_export_title_analysis_writes_manifest_list_and_report(self) -> None:
        videos = [
            {
                "upload_rank": 1,
                "id": "vid00000001",
                "title": "Recent Upload \U0001f525 But It Backfires",
                "view_count": 50000,
                "duration": 840,
                "url": "https://www.youtube.com/watch?v=vid00000001",
            },
            {
                "upload_rank": 2,
                "id": "vid00000002",
                "title": "In 2099, 500 Prisoners Must Fight for 100% Freedom",
                "view_count": 900000,
                "duration": 960,
                "url": "https://www.youtube.com/watch?v=vid00000002",
            },
        ]
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "out"
            manifest_path, top_path, report_path = export_title_analysis(
                output_dir=out_dir,
                channel_title="Movie Recaps \U0001f525",
                channel_url="https://www.youtube.com/@movierecapsofficial/videos",
                all_videos=videos,
                top_n=1,
                recent_n=1,
            )
            self.assertTrue(manifest_path.is_file())
            self.assertTrue(top_path.is_file())
            self.assertTrue(report_path.is_file())

            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["channel_title"], "Movie Recaps")
            self.assertEqual(manifest["total_videos"], 2)
            self.assertEqual(manifest["top_n"], 1)
            self.assertEqual(manifest["top_videos"][0]["id"], "vid00000002")
            self.assertEqual(manifest["recent_videos"][0]["id"], "vid00000001")

            top_text = top_path.read_text(encoding="utf-8")
            self.assertIn("900,000", top_text)
            self.assertIn("In 2099, 500 Prisoners", top_text)

            report_text = report_path.read_text(encoding="utf-8")
            self.assertNotIn("\U0001f525", report_text)
            self.assertIn("# Title Analysis Report: Movie Recaps", report_text)
            self.assertIn("Recent Upload But It Backfires", report_text)

    def test_collect_channel_titles_uses_cache_and_respects_refresh(self) -> None:
        calls = 0

        def fake_lister(_url: str, _max_scan: int) -> tuple[str, list[dict]]:
            nonlocal calls
            calls += 1
            return (
                "Mock Channel",
                [
                    {
                        "upload_rank": 1,
                        "id": f"vid0000000{calls}",
                        "title": f"Man Finds Box Call {calls}",
                        "view_count": 1000 * calls,
                        "duration": 600,
                        "url": f"https://www.youtube.com/watch?v=vid0000000{calls}",
                    }
                ],
            )

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            out_dir = root / "out"
            cache_dir = root / "cache"

            collect_channel_titles(
                channel_url="https://www.youtube.com/@mock/videos",
                output_dir=out_dir,
                cache_dir=cache_dir,
                refresh=False,
                channel_lister=fake_lister,
            )
            self.assertEqual(calls, 1)

            # Second call should read cache without invoking fake_lister
            collect_channel_titles(
                channel_url="https://www.youtube.com/@mock/videos",
                output_dir=out_dir,
                cache_dir=cache_dir,
                refresh=False,
                channel_lister=fake_lister,
            )
            self.assertEqual(calls, 1)

            # refresh=True must bypass cache
            _, manifest_path, _, _ = collect_channel_titles(
                channel_url="https://www.youtube.com/@mock/videos",
                output_dir=out_dir,
                cache_dir=cache_dir,
                refresh=True,
                channel_lister=fake_lister,
            )
            self.assertEqual(calls, 2)
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertEqual(manifest["top_videos"][0]["title"], "Man Finds Box Call 2")


if __name__ == "__main__":
    unittest.main()
