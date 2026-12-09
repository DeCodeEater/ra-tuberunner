# BGM prompt: The Intouchables long-form (Google Flow Music, user)

**Written by:** Claude, 2026-12-09, revised the same day after reading Google's Lyria 3 Pro prompt guides (sources at the end). The prompt is kept here for G3.3 (own or licensed music). The music rules are the long-form ones only (brand §7, playbook `audio-bgm.md` §4). The Shorts beat, drop and story-arc rules don't apply.

## What long-form needs (different from the Shorts)

From [brand/long-form.md](../../../brand/long-form.md) §7 and the playbook's `audio-bgm.md` §4, measured on 10 Movie Recaps videos:

- **One bed, looped under the whole video** (about 12:40 including the end card). No track changes, no drops, no build-ups. The competitor uses the same loop in every video [measured: 159 BPM in 10/10].
- **Length:** the video runs about **12:45** (11:30 of measured narration, the pauses between lines, and the 10 s end card). Lyria 3 Pro makes **at most 3 minutes** per track [Google Cloud blog], so we ask for the full 3:00 and Claude loops it about 4.3 times. If Flow's Extend keeps the same sound, a longer take means fewer loop seams, but it isn't required.
- **Non-percussive ambient drone.** No drums, no beat, no melody hook. Anything with a tune competes with 12 minutes of narration.
- **Sits 20–24 dB under the voice**, static, no ducking. Claude sets the level by measurement and cuts the 800–3000 Hz band in the mix, so the track doesn't need to be quiet or thin. It needs to be **steady**.
- **Loopable.** It has no intro and no ending. Claude crossfades the loop in the edit, so a 3-minute take that stays the same from start to finish is ideal.
- The brand also prefers **one recurring signature bed across videos**. Ra doesn't have one yet. If you like take A, it could become it.

## The choice for this film

The brand rule says **dark-ambient**. *The Intouchables* is a warm comedy-drama, so a dark drone is a slight mismatch. At 20–24 dB under the voice, the bed mostly reads as "texture", not "mood", which is why the competitor gets away with the same loop on every genre.

- **Prompt A (brand rule, recommended):** a soft dark-ambient drone, a little warmer than usual. Follows the brand as written, and can serve as Ra's signature bed.
- **Prompt B (departure, your call):** a warm, gentle ambient pad. Suits this film better, but **it departs from the brand's "dark-ambient" rule**, which only you can change. If you pick B, I'll log it as a brand exception for this video.

## How the prompts are built (from Google's guides)

- **Order:** genre and style, mood, instruments, tempo and rhythm, vocals, then the structure [Google Cloud blog framework]. Google's guide adds soundscape and production quality as optional parts, and both matter for a bed.
- **Length:** stated in words ("3-minute") **and** by timestamps that run back to back from 0:00 to 3:00. Google's API has no length setting; the prompt controls it.
- **Timestamps:** Google's format is `[mm:ss - mm:ss]`, with an `Intensity: n/10` marker per section. Here every section has the **same** intensity, because a bed must not build. Google's own example ends on a fade-out outro, so the model adds intros and outros unless told otherwise: the first and last sections say so explicitly.
- **Tempo and key:** Google's guide allows BPM and a key. A drone has no beat, so the tempo is given as "free tempo, no pulse", and a key is named so the pads stay on one tonal centre and loop without a jump.
- **No vocals:** the word "Instrumental" (Google: it excludes vocals completely).
- **Negative prompt:** Google's API has a separate `negative_prompt` field. If Flow shows one, paste the line given under each prompt. If not, leave it out: the main prompt already describes what we want.

## Prompt A (recommended): soft dark-ambient drone

```text
Dark ambient drone, cinematic underscore for spoken narration. Mood: calm, reflective, quietly serious, with a hint of warmth. Instruments: a deep sustained analog synth drone in D minor, soft evolving string-like pads, a low cello-like sustained tone, faint airy shimmer high above. Tempo: free tempo, no pulse, no rhythm, slow and spacious. Instrumental. Soundscape: wide, soft hall reverb, distant and enveloping. Production: clean, warm, smooth mix with a gentle low end, no sharp transients, even level throughout. A 3-minute piece, made to loop seamlessly.
[0:00 - 0:30] Starts immediately at full level with no intro: the D minor drone and soft pads already sustaining. Intensity: 3/10.
[0:30 - 1:30] The same drone and pads, with slow, subtle movement in texture and a faint airy shimmer. Intensity: 3/10.
[1:30 - 2:30] Unchanged mood and level, the pads breathing slowly around the drone on the same chord. Intensity: 3/10.
[2:30 - 3:00] Continues at full level to the very last second with no outro and no fade, ending on the same sustained chord it began with. Intensity: 3/10.
```

Negative prompt (only if Flow has the field): `drums, percussion, beat, rhythm, vocals, choir, melody, lead synth, piano, risers, fade out`

## Prompt B (departure, your call): warm gentle ambient pad

```text
Warm ambient pad music, gentle cinematic underscore for spoken narration. Mood: tender, hopeful, calm and quietly uplifting. Instruments: soft warm synth pads in D major, a low sustained string-like tone, gentle airy textures, a faint glassy shimmer high above. Tempo: free tempo, no pulse, no rhythm, slow and spacious. Instrumental. Soundscape: wide, soft hall reverb, warm and enveloping. Production: clean, warm, smooth mix with a gentle low end, no sharp transients, even level throughout. A 3-minute piece, made to loop seamlessly.
[0:00 - 0:30] Starts immediately at full level with no intro: the D major pads and low tone already sustaining. Intensity: 3/10.
[0:30 - 1:30] The same warm pads drifting slowly, light airy textures moving gently. Intensity: 3/10.
[1:30 - 2:30] Unchanged mood and level, the pads breathing slowly on the same chord. Intensity: 3/10.
[2:30 - 3:00] Continues at full level to the very last second with no outro and no fade, ending on the same sustained chord it began with. Intensity: 3/10.
```

Negative prompt (only if Flow has the field): `drums, percussion, beat, rhythm, vocals, choir, melody, lead synth, piano, risers, fade out`

## When you generate

- **Check the length is close to 3:00.** If Flow gives less, anything from about 1:30 still works: Claude loops it.
- **Listen for:**
  - any beat, pulse, drums or rhythmic ticking (it must have none);
  - a melody you could hum (it shouldn't have one);
  - singing, humming, choir or vocal sounds;
  - a fade-in at the start or a fade-out at the end. Either is fixable, but a take at full level from 0:00 to 3:00 loops more cleanly;
  - a change of chord or key partway through, which makes the loop seam audible.
- **Make 2–3 takes** of your chosen prompt. They vary, and the steadiest one wins.
- **Hand-off:** save the takes to `media/bgm/` and tell Claude which prompt you used (A, B or edited) and any changes. Claude measures the takes (length, level over time, any pulse) and picks the cleanest loop point.
- **Copyright (G3.3):** record Google Flow's commercial-use and monetization terms for your account. This is still open from earlier videos.

## Sources

- Google Cloud blog, "Ultimate prompting guide for Lyria 3 Pro" (2026-04-08): https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-lyria-3-pro
- Google Cloud, "Lyria music generation prompt guide": https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/music/music-gen-prompt-guide
- Google AI Studio, "Generate music with Lyria": https://ai.google.dev/gemini-api/docs/music-generation
- None of these covers the Flow Music interface itself, so Flow may differ (for example, whether it has a negative-prompt field).

## Take received (2026-12-09)

The user generated **prompt B** in Flow and handed over `Warm Horizon (D Major Loop).mp3`, copied to `media/bgm/warm_horizon.mp3`. **Brand exception for this video:** a warm ambient pad instead of brand §7's dark-ambient bed (user's choice of prompt B). The rest of §7 still applies.

**Measured by Claude** (ffmpeg `ebur128` plus a numpy pass on an 8 kHz mono copy):

| Check | Result | Reading |
|---|---|---|
| Length | 180.2 s, 48 kHz stereo MP3, 161 kb/s | As asked [measured] |
| Loudness | −16.3 LUFS integrated, **LRA 7.3 LU** | Not flat: it moves about 7 dB [measured] |
| Level shape (5 s RMS) | Rises from −25 to −18 dBFS over 0–75 s, **drops to −24 at 80 s**, rises again to −17 by 165 s | Two slow swells, not one steady level [measured] |
| Start | About 1 s fade-in (−31 → −24 dBFS in the first 1.0 s) | Short; trimmed off [measured] |
| End | **Fades out over the last ~3 s** (−46 → −87 dBFS) | Ignored the "no fade" line; cut before it [measured] |
| Pulse | Weak periodicity at 1.0 s (autocorrelation 0.20); 12 jumps of 6 dB+ in 180 s | Probably slow swells, not a beat. **Needs a listen** [measured / to confirm] |
| Spectrum (first 60 s) | 11% under 200 Hz, **75% at 200–800 Hz**, 13% at 800–3000 Hz, ~0% above 3 kHz | Warm and low-mid; the 800–3000 Hz scoop removes little [measured] |
| Loop seam | First 2 s vs last 2 s spectral similarity 0.33 | The ends don't match; needs a crossfade [measured] |

**Verdict: usable, no regeneration needed.** In the mix:

- Use 1.0–176.0 s of the take (skips the fade-in and the fade-out), looped with 4 s crossfades. About 4.4 loops cover ~12:45.
- Level it before looping (slow compression or `dynaudnorm`) so the 7 dB swells come down to about 2–3 dB. Otherwise the peaks at 65–75 s and 145–170 s push the bed toward the voice, and the drop at 80 s reads as a hole.
- Then the usual: 800–3000 Hz cut, static gain set by measurement to 20–24 dB under the narration.

**Still open:** a listen for any pulse or hummable melody (Gemini, with the VO listening check), and G3.3 (Google Flow's commercial-use terms).
