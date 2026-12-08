# BGM prompt: Gods of Egypt Short (Google Flow Music, user)

**Written by:** Claude, 2026-12-07; v2 after review. Keeping the prompt here fixes a gap from John Carter, where the prompt wasn't recorded for G3.3.

**Sources:**

- Google's [Lyria 3 Pro prompting guide](https://cloud.google.com/blog/products/ai-machine-learning/ultimate-prompting-guide-for-lyria-3-pro) (2026-04-08)
- the [Flow Music help page](https://support.google.com/flow/answer/17084348)
- the playbook's `audio-bgm.md` "Music character"

## What changed from v1 and why

1. **Timestamps instead of "peak around 1:40".** The Lyria 3 Pro guide's documented way to control structure is `[mm:ss]` markers at the start of each section. A loose phrase like "around 1:40" isn't documented.
2. **Positive wording only.** The guide says to write "instrumental" to get no vocals, and documents no negative-prompt field for Flow Music. v1 named choir, flute, vocals and "Middle Eastern clichés". Naming an instrument in the prompt can pull it in, so those are gone.
3. **No numeric BPM.** The guide only documents tempo in words ("slow, swaying tempo"), so v2 says "steady mid-tempo, half-time feel".
4. **Clean sub bass instead of "gritty distorted bass".** Distortion adds harmonics in the voice's frequency range, the opposite of what a bed under narration needs.
5. **No "ends abruptly".** The edit cuts the music on the last line, as Yandou does, so the track needs a tail to cut from, not its own ending.
6. **Prompt B replaced.** The epic trailer style (taiko, staccato strings) is 1 of the 10 Yandou Shorts studied, and it's the style closest to the film's own orchestral score. The playbook notes Yandou's own Gods of Egypt Short used a *modern pop/EDM* bed. B is now a dark melodic EDM version, closer to that evidence.
7. **The quiet intro isn't empty.** On John Carter, an open question was whether the 22 s beatless intro was too thin under the hook. The hook is the most important retention moment, so v2 keeps a rhythmic pulse there from second 0.

## Timing

Timestamps follow the script v2 beat map at about 145 s. These are estimates until Gemini measures the voiceover.

The model may not hit them exactly. That's fine: in the edit, Claude slides the track (its `in` point) so that the beat drop lands on the horn. The prompt only has to get the **order** right: pulse intro, then the drop, then the build, the peak, and the breakdown. The track is 2:40 long so there's slack to slide. Lyria 3 Pro's maximum is 3:00.

## Prompt A (recommended): dark hybrid electronic

```text
Dark cinematic hybrid electronic, menacing and tense, steady mid-tempo with a half-time feel. Instrumental. 2 minutes 40 seconds.
[00:00] Low dark synth pads with a ticking pulse and soft muted percussion, quiet but rhythmic, building suspense.
[00:40] A heavy kick drum and deep clean sub bass drop in, driving and ominous, with wide airy string swells in the background.
[01:10] The rhythm intensifies with layered percussion and rising synth textures.
[01:35] Full-power peak: pounding drums, massive sub bass, soaring wide strings, relentless energy.
[02:00] Sudden breakdown to sparse dark pads and a slow heartbeat pulse, tense and haunting.
[02:20] The low pulse continues steadily under the pads to the end.
```

## Prompt B (alternate): dark melodic EDM

```text
Dark melodic EDM with cinematic synths, emotional and urgent, steady mid-tempo. Instrumental. 2 minutes 40 seconds.
[00:00] Moody reverb-drenched synth chords over a soft pulsing beat, quiet and suspenseful.
[00:40] The full beat drops: punchy kick, deep clean bass, wide shimmering synth chords.
[01:10] Energy rises with faster hi-hats and a rising synth sweep.
[01:35] Big euphoric-dark peak with wide layered synths and driving drums.
[02:00] Breakdown to soft, sad reverb-drenched synth chords and a gentle pulse.
[02:20] The soft pulse continues under the chords to the end.
```

## When you generate

- **Listen for:** any singing or humming, which would fail "instrumental"; a busy lead melody that would fight the voice; and whether the drop arrives somewhere near 0:40.
- **If the drop lands somewhere else,** don't regenerate for that alone. Claude can slide the track.
- **If Flow gives a shorter track,** use its Extend option in the same style.
- **Hand-off:** save the track to `media/bgm/`, and tell Claude which prompt you used (A, B or edited) and any changes you made.
- **Copyright (G3.3):** record Google Flow's commercial-use / monetization terms for your account; this is still open from John Carter.
