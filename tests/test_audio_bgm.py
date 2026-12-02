"""Unit tests for the mid/side BGM analyzer using synthetic mixes with known answers."""

from __future__ import annotations

import unittest

import numpy as np

from analyze_audio_bgm import SAMPLE_RATE, analyze_stereo, estimate_tempo

SR = SAMPLE_RATE


def _music_side(seconds: float, bpm: float, rng: np.random.Generator) -> np.ndarray:
    """A stereo-only music bed: a quiet pad plus decaying noise clicks on every beat."""
    t = np.arange(int(seconds * SR)) / SR
    pad = 0.02 * np.sin(2 * np.pi * 440 * t)
    clicks = np.zeros_like(t)
    burst = int(0.05 * SR)
    envelope = np.exp(-np.linspace(0, 6, burst))
    period = 60.0 / bpm
    for start in np.arange(0, seconds, period):
        i = int(start * SR)
        n = min(burst, len(t) - i)
        clicks[i : i + n] += 0.15 * envelope[:n] * rng.standard_normal(n)
    return pad + clicks


def _voice_mid(seconds: float, on_s: float, off_s: float) -> tuple[np.ndarray, np.ndarray]:
    """A centred 'voice' (harmonic tone) alternating on/off; returns (signal, on_mask)."""
    t = np.arange(int(seconds * SR)) / SR
    tone = 0.3 * (np.sin(2 * np.pi * 180 * t) + 0.5 * np.sin(2 * np.pi * 360 * t) + 0.25 * np.sin(2 * np.pi * 720 * t))
    on = (t % (on_s + off_s)) < on_s
    return tone * on, on


def _mix(mid: np.ndarray, side: np.ndarray) -> np.ndarray:
    return np.stack([mid + side, mid - side], axis=1).astype(np.float32)


class AudioBgmTests(unittest.TestCase):
    def setUp(self) -> None:
        self.rng = np.random.default_rng(7)

    def test_ducked_bed_under_voice(self) -> None:
        seconds = 60.0
        voice, on = _voice_mid(seconds, on_s=5.0, off_s=5.0)
        music = _music_side(seconds, bpm=120, rng=self.rng)
        music = music * np.where(on, 0.5, 1.0)  # duck the bed by 6 dB while the voice talks
        result = analyze_stereo(_mix(voice, music))

        self.assertFalse(result["mono_mix"])
        self.assertAlmostEqual(result["voice_share"], 0.5, delta=0.08)
        self.assertGreater(result["music_share"], 0.9)
        self.assertEqual(result["music_segments"], 1)
        self.assertAlmostEqual(result["ducking_db"], 6.0, delta=2.0)
        self.assertGreater(result["bed_under_voice_db"], 10)
        self.assertAlmostEqual(result["tempo_bpm_median"], 120, delta=6)

    def test_partly_mono_unducked_bed_reads_no_ducking(self) -> None:
        seconds = 90.0
        voice, on = _voice_mid(seconds, on_s=4.0, off_s=1.5)
        music = _music_side(seconds, bpm=100, rng=self.rng)
        t = np.arange(len(music)) / SR
        music *= 10 ** (3 * np.sin(2 * np.pi * t / 7) / 20)  # natural swells, not tied to the voice
        result = analyze_stereo(_mix(voice + 2.0 * music, music))  # most of the bed sits in MID

        self.assertAlmostEqual(result["voice_share"], float(on.mean()), delta=0.05)
        self.assertAlmostEqual(result["ducking_db"], 0.0, delta=1.5)
        self.assertTrue(result["bed_estimate_reliable"])
        self.assertLess(result["bed_under_voice_db"], result["side_gap_db"])  # mono part corrected for

    def test_music_gaps_become_segments(self) -> None:
        seconds = 40.0
        voice, _ = _voice_mid(seconds, on_s=40.0, off_s=0.0)  # voice throughout
        music = _music_side(seconds, bpm=100, rng=self.rng)
        t = np.arange(len(music)) / SR
        music[(t > 15) & (t < 25)] = 0.0  # 10 s with no music
        result = analyze_stereo(_mix(voice, music))

        self.assertEqual(result["music_segments"], 2)
        self.assertAlmostEqual(result["music_starts_s"][1], 25.0, delta=0.5)
        self.assertAlmostEqual(result["music_stops_s"][0], 15.0, delta=0.5)

    def test_mono_mix_is_flagged(self) -> None:
        voice, _ = _voice_mid(20.0, on_s=3.0, off_s=1.0)
        result = analyze_stereo(_mix(voice, np.zeros_like(voice)))
        self.assertTrue(result["mono_mix"])
        self.assertNotIn("ducking_db", result)

    def test_tempo_estimate_on_clicks(self) -> None:
        tempo = estimate_tempo(_music_side(30.0, bpm=90, rng=self.rng))
        self.assertIsNotNone(tempo)
        self.assertAlmostEqual(tempo["bpm"], 90, delta=5)


if __name__ == "__main__":
    unittest.main()
