"""Unit tests for transcript parsing, subtitle track selection, and text cleaning."""

import json
import unittest

from fetch_competitor_scripts import (
    parse_json3_transcript,
    parse_vtt_transcript,
    select_best_subtitle_lang,
    strip_emoji,
)


class TranscriptParserTests(unittest.TestCase):
    """Tests for json3/vtt subtitle cleanup and language selection."""

    def test_parse_json3_transcript_handles_append_cues_noise_and_pauses(self) -> None:
        payload = {
            "events": [
                {
                    "tStartMs": 1000,
                    "dDurationMs": 3000,
                    "segs": [
                        {"utf8": "The king"},
                        {"utf8": " wanted him dead.", "tOffsetMs": 400},
                    ],
                },
                {
                    "tStartMs": 1500,
                    "aAppend": 1,
                    "segs": [{"utf8": "\n"}],
                },
                {
                    "tStartMs": 1600,
                    "dDurationMs": 2000,
                    "segs": [{"utf8": "[Music]"}],
                },
                {
                    "tStartMs": 2200,
                    "dDurationMs": 2000,
                    "segs": [{"utf8": "He didn&#39;t expect what came next."}],
                },
                {
                    "tStartMs": 5000,
                    "dDurationMs": 2500,
                    "segs": [
                        {"utf8": "Three days later,"},
                        {"utf8": " the gates opened.", "tOffsetMs": 500},
                    ],
                },
            ]
        }

        result = parse_json3_transcript(json.dumps(payload))
        expected = (
            "The king wanted him dead. He didn't expect what came next.\n\n"
            "Three days later, the gates opened."
        )
        self.assertEqual(result, expected)

    def test_parse_vtt_transcript_deduplicates_rollup_and_strips_tags(self) -> None:
        raw_vtt = (
            "WEBVTT\n"
            "Kind: captions\n"
            "Language: en\n\n"
            "00:00:00.000 --> 00:00:02.000\n"
            "The old man<00:00:00.500><c> walked</c><00:00:01.000><c> inside.</c>\n\n"
            "00:00:02.000 --> 00:00:02.010\n"
            "The old man walked inside.\n\n"
            "00:00:02.010 --> 00:00:04.500\n"
            "The old man walked inside.\n"
            "[Applause]\n"
            "Nobody spoke a single word.\n\n"
            "00:00:04.500 --> 00:00:06.000\n"
            "Nobody spoke a single word. It was silent.\n"
        )

        result = parse_vtt_transcript(raw_vtt)
        self.assertEqual(
            result,
            "The old man walked inside. Nobody spoke a single word. It was silent.",
        )

    def test_select_best_subtitle_lang_prefers_manual_en_then_auto_en(self) -> None:
        info_manual = {
            "subtitles": {"fr": [{}], "en-US": [{}], "en": [{}]},
            "automatic_captions": {"en": [{}], "es": [{}]},
        }
        self.assertEqual(select_best_subtitle_lang(info_manual), ("manual", "en"))

        info_auto_only = {
            "subtitles": {"live_chat": [{}]},
            "automatic_captions": {"de": [{}], "fr": [{}], "en": [{}], "es": [{}]},
        }
        self.assertEqual(select_best_subtitle_lang(info_auto_only), ("auto", "en"))

        info_auto_en_orig = {
            "subtitles": {},
            "automatic_captions": {"fr": [{}], "en": [{}], "en-orig": [{}]},
        }
        self.assertEqual(
            select_best_subtitle_lang(info_auto_en_orig), ("auto", "en-orig")
        )

        info_none = {"subtitles": {}, "automatic_captions": {}}
        self.assertIsNone(select_best_subtitle_lang(info_none))

    def test_strip_emoji_removes_pictographs_only(self) -> None:
        raw = "Phoenix Story 🔥 | Part 1 👑 — 烟斗侃故事"
        self.assertEqual(strip_emoji(raw), "Phoenix Story  | Part 1  — 烟斗侃故事")


if __name__ == "__main__":
    unittest.main()
