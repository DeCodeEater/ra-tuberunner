# BGM prompt: The Thing Short (Google Flow Music, user)

**Written by:** Claude, 2026-12-08. The prompt is kept here for G3.3 (own or licensed music). It follows the format that worked on Gods of Egypt ([BGM_PROMPT.md](../gods-of-egypt/BGM_PROMPT.md); take A1 hit its drop to the frame).

- **The structure comes from `[mm:ss]` section markers,** the method Google's Lyria 3 Pro prompting guide documents.
- **The wording is positive only.** Write "Instrumental" to get no vocals. Naming an unwanted instrument can pull it in.
- **No numeric BPM.** The guide only documents tempo in words.
- **Clean sub bass, no distortion.** Distortion adds harmonics in the voice's range.
- **No ending.** The edit cuts the music on the last line, as Yandou does, so the track needs a tail to cut from.

## Why this sound

The playbook's Yandou study (`audio-bgm.md`, "Music character") found:

- **Every bed has a beat.**
- **The music follows the story's emotion,** not the film's own score.
- **The song's own arc carries the story:** its drops and breakdowns fall on story beats.

This Short is cold, paranoid creature horror with two creature reveals and a quiet, tense ending. So:

- **Prompt A** is icy dark hybrid electronic (the "dark dystopian hybrid-synth" family, the cleanest midrange under a voice).
- **Prompt B** is sparse dark suspense trap (the "dark electronic / trap action" family).

## Timing

From the cut list at the measured voice pace (`EDIT_PLAN.md`, about 115 s). These are estimates until Gemini measures the voiceover.

| Edit time | Story beat | What the music should do |
|---|---|---|
| 0:00 | Hook: the man's face splits mid-flight | Tense from the first second: pulse plus low hits, not silence |
| 0:14–0:30 | Step back: the fillings, the bloody shower, liftoff | Ticking suspense, rising |
| 0:31 | Film line "No, everything's fine." | Hold, a held breath |
| **0:35** | **Drop 1: tentacles burst, the helicopter crashes** | Heavy kick and sub come in |
| 0:40–1:03 | The wiped shower, the warning, Juliette's setup (the weakest stretch) | Keep driving; layers build steadily so the energy never sags |
| 1:04 | Film line "You said there were five?" | Short drop-out |
| **1:05** | **Drop 2: Juliette's chest splits open** | Full peak: the biggest moment of the track |
| 1:05–1:26 | The attack, the flamethrower, the kitchen kill | Peak energy |
| **1:27** | **Breakdown: "But who else had been copied?"** | Sudden drop to sparse cold pads and a slow heartbeat |
| 1:27–1:55 | The teeth test, then four suspects at the wall | Quiet tension that tightens slowly |
| ~1:55 | Last line: "And one of them wasn't human." | The edit cuts here, so the track carries on under it |

The model may not hit the timestamps exactly. That's fine: in the edit, Claude slides the track (its `in` point) so that drop 1 lands on "Tentacles". The prompt only has to get the **order** right: tense pulse, drop 1, steady build, drop-out, drop 2 peak, then a cold breakdown that keeps going.

The track is asked for at 2:30, which leaves about 30 s of slack to slide and cut from.

## Prompt A (recommended): icy dark hybrid electronic

```text
Cold, icy dark hybrid electronic horror, paranoid and tense, steady mid-tempo with a half-time feel. Instrumental. 2 minutes 30 seconds.
[00:00] Tense icy synth pulse with deep low hits and a ticking rhythm, unsettling and rhythmic from the first second.
[00:15] The ticking pulse quickens with cold metallic textures and rising suspense.
[00:35] Heavy kick drum and deep clean sub bass drop in, dark and menacing, with wide cold string swells in the background.
[00:45] A steady driving rhythm that keeps building, adding layered percussion and rising synth textures, tension climbing.
[01:03] A brief breath of near silence.
[01:05] Full-power peak: pounding drums, massive clean sub bass, wide soaring dark synths and strings, relentless and terrifying.
[01:27] Sudden breakdown to sparse cold pads and a slow heartbeat pulse, quiet and suspenseful.
[01:45] The heartbeat pulse continues under the cold pads with a slowly rising tension to the end.
```

## Prompt B (alternate): sparse dark suspense trap

```text
Dark suspense trap with cinematic synths, cold and paranoid, steady mid-tempo with a half-time feel. Instrumental. 2 minutes 30 seconds.
[00:00] Sparse dark trap beat with deep 808 hits, ticking hi-hats and an eerie cold synth motif, tense from the first second.
[00:15] Hi-hats tighten and a low synth drone rises, building suspense.
[00:35] The full beat drops: punchy kick, deep clean 808 bass, wide dark synth chords.
[00:45] Energy keeps building with faster hi-hats, rolling percussion and rising synth sweeps.
[01:03] A brief breath of near silence.
[01:05] Big dark peak: hard-hitting drums, heavy clean bass, wide layered synths, intense and frightening.
[01:27] Breakdown to a sparse cold synth motif over a slow heartbeat kick, quiet and tense.
[01:45] The slow heartbeat kick continues under the eerie motif with slowly rising tension to the end.
```

## When you generate

- **Listen for:**
  - any singing, humming or vocal chops, which would fail "Instrumental";
  - a busy lead melody that would fight the voice;
  - whether drop 1 arrives somewhere near 0:35;
  - whether there's a clearly bigger peak after it.
- **If the drops land somewhere else,** don't regenerate for that alone. Claude can slide the track. What matters is two drops, with the second one bigger, then a quiet breakdown.
- **If Flow gives a shorter track,** use its Extend option in the same style.
- **Hand-off:** save the takes to `media/bgm/`, and tell Claude which prompt you used (A, B or edited) and any changes you made. On Gods of Egypt, Gemini measured the takes (`GEMINI_BGM_REVIEW.md`) before the pick, and that can run again here.
- **Copyright (G3.3):** record Google Flow's commercial-use and monetization terms for your account. This is still open from John Carter and Gods of Egypt.
