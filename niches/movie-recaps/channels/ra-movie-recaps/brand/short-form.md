# Brand Style: Ra Movie Recaps Shorts

**Who reads this:** every agent or editor making a Ra Movie Recaps Short.
**What it is:** Ra's own decisions for Shorts. The craft (pacing, captions, audio, thumbnails, scripts, titles) comes from the `movie-recaps-shorts` playbook ([SKILL.md](../../../../../.agents/skills/movie-recaps-shorts/SKILL.md)). This file only records where Ra adds to or departs from it.

**Precedence:** [COPYRIGHT_SAFETY.md](../../../../../.agents/rules/movie-recaps-copyright.md) and [.agents/rules/core-copyright.md](../../../../../.agents/rules/core-copyright.md) > this file > the playbook.

## Decisions

**Scope (user decisions, 2026-12-02 and 2026-12-03):** for **Shorts**, the `movie-recaps-shorts` playbook (Yandou's practice) is the complete spec, and it wins over the long-form house rules (full narration with no `orig` audio, long-form.md). **One exception: the cutting rules in [core-copyright](../../../../../.agents/rules/core-copyright.md) (2-second clips) apply to Shorts too,** and `chatcut_check.py` must pass on the ChatCut timeline.

For Shorts, that means:

- **Script voice (user decision, 2026-12-03):** write in Yandou's voice exactly as the playbook's scripts reference describes it. Ra has no Shorts voice of its own for now. Gate 1 commentary is carried by Yandou-style narrator verdicts ("Clearly…", "This proved…"), never by meta talk about the film.
- **Shot length:** match Yandou's distribution (median about 1.6 s), inside the core-copyright limits. Where Yandou would hold for 2 s or longer (about 32% of their shots, plus climax and outro holds of up to ~17 s), split the hold with a cutaway. Never play the later half of a shot and then the earlier half.
- **Original film audio:** allowed, Yandou-style. Use short 1–2 s film lines or effects in roughly 4/10 videos, usually as a cold-open hook or a closing line, with narration everywhere else. Each film-audio clip must be under 2.0 s.
- **Freeze frames:** not used. Yandou doesn't use them.
- **Visuals and timing:** 1:1 square 1080x1080 export; the small italic all-caps wipe caption at ~62% of frame height; pauses tightened to ~0.15 s; no punch-zooms; motion-blur transitions on about 1 in 6 cuts; a faster first 15 s.
- **Audio mix (user decision, 2026-12-03):** music bed **12–14 dB under the voice** while narrating, no fast sidechain pumping. In non-narrated stretches (cold opens, film-audio lines, outros) follow the playbook: Yandou raises the bed about 6 dB there.
- **Thumbnail:** a raw shocked close-up or glowing spectacle frame from ~1/3 of the way in.
- **Loudness:** match about −8 to −9 LUFS integrated. Capping true peak at −1 dBTP is a technical fix, not a style departure: their positive true peaks clip on some players.
- **Caption geometry (calibrated on Yandou frames, 2026-12-05):** at 1080x1080, Futura Bold Oblique at 31.3 px (cap height about 24 px), line 1 cap top at y = 626.5, 36 px line pitch, centred at x = 540, lines up to 790 px wide. Each phrase reveals with a feathered left-to-right wipe.
- **Captions are made in After Effects 2023 (user decision, 2026-12-08).** They're live, editable text added after the ChatCut export, not a Remotion overlay burned in beforehand. The order of work is in [CHANNEL.md](../../../../../.agents/rules/ra-movie-recaps-channel.md) ("New Short", steps 8, 9, 11).
- **Caption look: a CapCut-style dark-grey glow (user decision, 2026-12-08, approved on `preview_maxA_v4.mp4`).** No hard outline. The glow is `#3D3D3D`, matching CapCut's glow at Intensity 80% and Range 90%:
  - **stroke trim:** 0.55 px choke, so the stems sit a little slimmer than raw Bold Oblique;
  - **core glow:** 12 px soft, 100%;
  - **drop shadow:** 2 px right, 2 px down, 7 px soft, 85%;
  - **wide glow:** 46 px soft, stacked to 155%;
  - **motion:** the caption grows smoothly from 100% to 108% while it's on screen, and letter spacing widens from 1.2 to 4.2 px per character.

  The values are `DEFAULT_STYLE` in `tools/captions/ae/ra_wipe_captions.jsx`. Calibration study: `niches/movie-recaps/research/2026-12-08-ae-caption-calibration/`. The Remotion renderer (`tools/captions/src/style.ts`) still has the 2026-12-05 black shadow and serves only as a fallback.
- **Risk note:** film-audio lines add some Content ID risk, and the user accepts that for Shorts. Holds of 2 s or longer are the bigger risk, so they are banned.

## Keeping viewers (user decision, 2026-12-13)

From YouTube Studio's review of our three latest Shorts, with the drops checked against our retention curves. These apply to the script and the cut, on top of the playbook.

- **After the hook, keep the story moving.** No origin, mechanism, history or world lore before 0:21. Give only the one detail the viewer needs right now, in one sentence of about 12 words or fewer, over a shot where the character is doing it. Every clip from 0:05 to 0:21 stays on the hook's scene or the action that follows straight from it. ([TESTS.md](../TESTS.md) test 1 measures this.)
- **No mid-video flashbacks.** If the viewer needs to know how a character got here, say it in one sentence over the current scene. Don't cut away to the other timeline or place. This is tighter than the playbook's two-sentence Reveal.
- **Let big action beats land.** In a fast fight, give the shot that shows the impact or the reaction about half a second more than the shots around it, so it's clear who hit whom and who's winning. Pick a clear, readable shot for it. It still stays under 2.0 s (core-copyright).

## Identity

- **Branding:** none for now. Ra Shorts follow the playbook's "no branding" signature (no logo, watermark, intro, end card, or subscribe prompt). There is no user decision yet on a Shorts watermark.
