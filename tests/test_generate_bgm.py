"""Offline unit tests for tools/music/generate_bgm.py (no network, no API spend)."""

from __future__ import annotations

import base64
import io
import json
import tempfile
import unittest
import urllib.error
import wave
from pathlib import Path
from unittest import mock

from tools.music import generate_bgm as bgm


def _make_wav_bytes(duration_s: float = 0.05, sr: int = 44100) -> bytes:
    buf = io.BytesIO()
    nframes = max(1, int(duration_s * sr))
    with wave.open(buf, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(b"\x00\x00" * 2 * nframes)
    return buf.getvalue()


def _make_fake_mp3_bytes() -> bytes:
    return b"ID3\x04\x00\x00\x00\x00\x00\x00" + b"\xff\xfb\x90\x00" + (b"\x00" * 128)


class _FakeHTTPResponse:
    def __init__(self, payload: dict) -> None:
        self._raw = json.dumps(payload).encode("utf-8")

    def read(self, n: int = -1) -> bytes:
        return self._raw if n < 0 else self._raw[:n]

    def __enter__(self) -> "_FakeHTTPResponse":
        return self

    def __exit__(self, *exc: object) -> None:
        return None


class BgmPromptMarkdownTests(unittest.TestCase):
    def test_parses_prompt_variants_from_bgm_prompt_md(self) -> None:
        md = """# BGM prompt: Demo

## Timing
Ignore this section.

## Prompt A (recommended): dark hybrid electronic

```text
Dark cinematic hybrid electronic. Instrumental. 2 minutes 30 seconds.
[00:00] Low ticking pulse.
[00:40] Heavy drop.
```

## Prompt B (alternate): sparse trap

```text
Sparse dark suspense trap. Instrumental. 2 minutes 30 seconds.
```
"""
        variants = bgm.parse_bgm_prompt_variants(md)
        self.assertEqual(sorted(variants.keys()), ["A", "B"])
        self.assertIn("[00:40] Heavy drop.", variants["A"]["prompt"])
        self.assertIn("Sparse dark suspense trap", variants["B"]["prompt"])

    def test_load_prompt_missing_variant_lists_available(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "BGM_PROMPT.md"
            p.write_text("## Prompt A: test\n\n```text\nCalm pad.\n```\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Available variants: A"):
                bgm.load_prompt_from_bgm_markdown(p, variant="Z")


class PayloadAndExtractionTests(unittest.TestCase):
    def test_text_only_mp3_payload_omits_response_format(self) -> None:
        payload = bgm.build_interaction_payload(model="lyria-3.5", prompt="Dark pad. Instrumental.")
        self.assertEqual(payload, {"model": "lyria-3.5", "input": "Dark pad. Instrumental."})

    def test_wav_payload_sets_audio_response_format(self) -> None:
        payload = bgm.build_interaction_payload(model="lyria-3.5", prompt="Piano drone.", audio_format="wav")
        self.assertEqual(payload["response_format"], {"type": "audio", "mime_type": "audio/wav"})

    def test_multimodal_image_payload_encodes_images(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            img = Path(tmp) / "frame.png"
            img.write_bytes(b"\x89PNG\r\n\x1a\nfake")
            payload = bgm.build_interaction_payload(
                model="lyria-3.5",
                prompt="Match this cold look.",
                image_paths=[img],
            )
            self.assertIsInstance(payload["input"], list)
            self.assertEqual(payload["input"][0], {"type": "text", "text": "Match this cold look."})
            self.assertEqual(payload["input"][1]["type"], "image")
            self.assertEqual(payload["input"][1]["mime_type"], "image/png")
            self.assertEqual(base64.b64decode(payload["input"][1]["data"]), b"\x89PNG\r\n\x1a\nfake")

    def test_extracts_steps_schema_mp3_and_text(self) -> None:
        mp3 = _make_fake_mp3_bytes()
        resp = {
            "id": "int_123",
            "steps": [
                {"type": "user_input", "content": [{"type": "text", "text": "ignored"}]},
                {
                    "type": "model_output",
                    "content": [
                        {"type": "text", "text": "[Intro] Dark pulse"},
                        {
                            "type": "audio",
                            "mime_type": "audio/mpeg",
                            "data": base64.b64encode(mp3).decode("ascii"),
                        },
                    ],
                },
            ],
        }
        result = bgm.extract_interaction_audio(resp)
        self.assertEqual(result.audio_bytes, mp3)
        self.assertEqual(result.mime_type, "audio/mpeg")
        self.assertEqual(result.text_blocks, ["[Intro] Dark pulse"])
        self.assertEqual(result.interaction_id, "int_123")

    def test_extracts_legacy_outputs_wav(self) -> None:
        wav = _make_wav_bytes()
        resp = {
            "id": "int_wav",
            "outputs": [
                {"type": "audio", "mime_type": "audio/wav", "data": base64.b64encode(wav).decode("ascii")},
            ],
        }
        result = bgm.extract_interaction_audio(resp)
        self.assertEqual(result.audio_bytes, wav)
        self.assertEqual(result.mime_type, "audio/wav")

    def test_rejects_missing_audio_block(self) -> None:
        with self.assertRaisesRegex(RuntimeError, "did not contain an audio content block"):
            bgm.extract_interaction_audio({"steps": [{"type": "model_output", "content": [{"type": "text", "text": "hi"}]}]})

    def test_rejects_corrupt_mp3_bytes(self) -> None:
        bad = b"not-an-mp3-payload" * 10
        resp = {
            "steps": [
                {
                    "type": "model_output",
                    "content": [{"type": "audio", "mime_type": "audio/mp3", "data": base64.b64encode(bad).decode("ascii")}],
                }
            ]
        }
        with self.assertRaisesRegex(RuntimeError, "missing ID3 tag"):
            bgm.extract_interaction_audio(resp)


class SecurityAndPathTests(unittest.TestCase):
    def test_redacts_aq_and_aiza_keys_in_errors(self) -> None:
        secret = "AQ.FakeTestKey1234567890_abcdefghijklmnopqrstuvwxyz01"
        text = f"Auth failed for key {secret} and AIzaSyD1234567890abcdefghijklmno"
        redacted = bgm.sanitize_error_text(text, (secret,))
        self.assertNotIn("FakeTestKey", redacted)
        self.assertNotIn("AIzaSyD", redacted)
        self.assertEqual(redacted.count("<redacted-key>"), 2)

    def test_resolve_take_paths_auto_increments_existing_files(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "take_a1.mp3").write_bytes(b"old")
            paths = bgm.resolve_take_paths(
                out_file=None,
                out_dir=d,
                prefix="take_a",
                extension=".mp3",
                takes=2,
                overwrite=False,
            )
            self.assertEqual([p.name for p in paths], ["take_a2.mp3", "take_a3.mp3"])


class CliEndToEndMockTests(unittest.TestCase):
    def test_dry_run_makes_no_network_calls(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "demo-short"
            proj.mkdir()
            prompt_md = proj / "BGM_PROMPT.md"
            prompt_md.write_text("## Prompt A: cold synth\n\n```text\nIcy synth pulse. Instrumental.\n```\n", encoding="utf-8")
            with mock.patch("urllib.request.urlopen") as mocked_open:
                rc = bgm.main(["--from-bgm-prompt", str(prompt_md), "--variant", "A", "--takes", "2", "--dry-run"])
            self.assertEqual(rc, 0)
            mocked_open.assert_not_called()

    def test_generates_audio_and_meta_with_mocked_api(self) -> None:
        mp3 = _make_fake_mp3_bytes()
        fake_response = {
            "id": "inter_999",
            "steps": [
                {
                    "type": "model_output",
                    "content": [
                        {"type": "text", "text": "[00:00] Icy pulse"},
                        {"type": "audio", "mime_type": "audio/mpeg", "data": base64.b64encode(mp3).decode("ascii")},
                    ],
                }
            ],
        }
        captured_requests: list[urllib.request.Request] = []

        def _fake_urlopen(req: urllib.request.Request, timeout: float = 0) -> _FakeHTTPResponse:
            captured_requests.append(req)
            return _FakeHTTPResponse(fake_response)

        with tempfile.TemporaryDirectory() as tmp:
            proj = Path(tmp) / "the-thing"
            proj.mkdir()
            prompt_md = proj / "BGM_PROMPT.md"
            prompt_md.write_text("## Prompt A: icy horror\n\n```text\nCold dark pulse. Instrumental.\n```\n", encoding="utf-8")

            with (
                mock.patch.dict("os.environ", {"GEMINI_API_KEY": "AQ.fake_test_key_1234567890"}, clear=False),
                mock.patch("urllib.request.urlopen", side_effect=_fake_urlopen),
            ):
                rc = bgm.main(["--from-bgm-prompt", str(prompt_md), "--variant", "A", "--no-metrics"])

            self.assertEqual(rc, 0)
            self.assertEqual(len(captured_requests), 1)
            req = captured_requests[0]
            self.assertEqual(req.full_url, bgm.DEFAULT_INTERACTIONS_URL)
            self.assertEqual(req.get_header("X-goog-api-key"), "AQ.fake_test_key_1234567890")
            self.assertEqual(req.get_header("Api-revision"), bgm.DEFAULT_API_REVISION)

            audio_out = proj / "media" / "bgm" / "take_a1.mp3"
            meta_out = proj / "media" / "bgm" / "take_a1.meta.json"
            self.assertTrue(audio_out.is_file())
            self.assertEqual(audio_out.read_bytes(), mp3)
            meta = json.loads(meta_out.read_text(encoding="utf-8"))
            self.assertEqual(meta["model"], "lyria-3.5")
            self.assertEqual(meta["interaction_id"], "inter_999")
            self.assertEqual(meta["variant"], "A")
            self.assertEqual(meta["returned_text"], ["[00:00] Icy pulse"])
            self.assertNotIn("AQ.fake_test_key", meta_out.read_text(encoding="utf-8"))

    def test_http_403_redacts_key_and_fails_cleanly(self) -> None:
        secret = "AQ.secret_value_should_never_leak_999"
        err = urllib.error.HTTPError(
            url=bgm.DEFAULT_INTERACTIONS_URL,
            code=403,
            msg="Forbidden",
            hdrs={},
            fp=io.BytesIO(f'{{"error": "bad key {secret}"}}'.encode("utf-8")),
        )
        with (
            mock.patch.dict("os.environ", {"GEMINI_API_KEY": secret}, clear=False),
            mock.patch("urllib.request.urlopen", side_effect=err),
            mock.patch("sys.stderr", new_callable=io.StringIO) as err_io,
        ):
            rc = bgm.main(["--prompt", "Test", "--out", str(Path(tempfile.gettempdir()) / "unused_bgm.mp3")])
        self.assertEqual(rc, 1)
        self.assertNotIn(secret, err_io.getvalue())
        self.assertIn("<redacted-key>", err_io.getvalue())

    def test_http_429_free_tier_zero_quota_fails_fast_without_retrying(self) -> None:
        secret = "AQ.FakeTestKey_NoRetry_999999"
        body = (
            '{"error":{"message":"Rate limit exceeded for model lyria-3-pro '
            '(limit: 0 input tokens per minute on Free Tier).","code":"too_many_requests"}}'
        ).encode("utf-8")

        def _raise_429(req: urllib.request.Request, timeout: float = 0) -> None:
            raise urllib.error.HTTPError(
                url=bgm.DEFAULT_INTERACTIONS_URL,
                code=429,
                msg="Too Many Requests",
                hdrs={},
                fp=io.BytesIO(body),
            )

        with (
            mock.patch.dict("os.environ", {"GEMINI_API_KEY": secret}, clear=False),
            mock.patch("urllib.request.urlopen", side_effect=_raise_429) as mocked_open,
            mock.patch("time.sleep") as mocked_sleep,
            mock.patch("sys.stderr", new_callable=io.StringIO) as err_io,
        ):
            rc = bgm.main(["--prompt", "Test", "--out", str(Path(tempfile.gettempdir()) / "unused_bgm_429.mp3")])
        self.assertEqual(rc, 1)
        self.assertEqual(mocked_open.call_count, 1)
        mocked_sleep.assert_not_called()
        self.assertIn("Free Tier has 0 quota for Lyria", err_io.getvalue())


if __name__ == "__main__":
    unittest.main()
