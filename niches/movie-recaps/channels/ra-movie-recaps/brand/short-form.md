# Brand Style: Ra Movie Recaps Shorts

**Who reads this:** every agent or editor making a Ra Movie Recaps Short.
**What it is:** Ra's own decisions for Shorts. The craft (pacing, captions, audio, thumbnails, scripts, titles) comes from the `movie-recaps-shorts` playbook ([SKILL.md](../../../../../.agents/skills/movie-recaps-shorts/SKILL.md)). This file only records where Ra adds to or departs from it.

**Precedence:** [COPYRIGHT_SAFETY.md](../../../COPYRIGHT_SAFETY.md) and [policies/copyright-core.md](../../../../../policies/copyright-core.md) > this file > the playbook.

## Decisions

**Scope (user decisions, 2026-12-02 and 2026-12-03):** for **Shorts**, the `movie-recaps-shorts` playbook (Yandou's practice) is the complete spec, and it wins over the long-form house rules (full narration with no `orig` audio, long-form.md). **One exception: the 2-second rule applies to Shorts too.** Every clip must be under 2.0 s (lowered from 5.0 s on 2026-12-05), same-source forward jumps need a ≥ 3.0 s source skip (raised from 1.0 s on 2026-12-04), and `check.py copyright_cut_safety` must pass.

For Shorts, that means:

- **Script voice (user decision, 2026-12-03):** write in Yandou's voice exactly as the playbook's scripts reference describes it. Ra has no Shorts voice of its own for now. Gate 1 commentary is carried by Yandou-style narrator verdicts ("Clearly…", "This proved…"), never by meta talk about the film.
- **Shot length:** match Yandou's distribution: median about 1.6 s, ~89% under 3 s. Every shot stays under 2.0 s. Where Yandou would hold for 2 s or longer (about 32% of their shots, plus climax and outro holds of up to ~17 s), split the hold into pieces under 2 s. Use a cutaway between pieces, or a forward skip of ≥ 3.0 s. A Yandou-style forward jump within the same shot (~18% of cuts) needs at least a 3.0 s skip.
- **Original film audio:** allowed, Yandou-style. Use short 1–2 s film lines or effects in roughly 4/10 videos, usually as a cold-open hook or a closing line, with narration everywhere else. Each film-audio clip must be under 2.0 s.
- **Freeze frames:** not used. Yandou doesn't use them.
- **Visuals and timing:** 1:1 square 1080x1080 export; the small italic all-caps wipe caption at ~62% of frame height; pauses tightened to ~0.15 s; no punch-zooms; motion-blur transitions on about 1 in 6 cuts; a faster first 15 s.
- **Audio mix (user decision, 2026-12-03):** music bed **12–14 dB under the voice** while narrating, no fast sidechain pumping. In non-narrated stretches (cold opens, film-audio lines, outros) follow the playbook: Yandou raises the bed about 6 dB there. This replaces the earlier "~18 dB" target, which came from an overall stereo-width figure, not the music level (see the playbook's audio-bgm.md).
- **Thumbnail:** a raw shocked close-up or glowing spectacle frame from ~1/3 of the way in.
- **Loudness:** match about −8 to −9 LUFS integrated. Capping true peak at −1 dBTP is a technical fix, not a style departure: their positive true peaks clip on some players.
- **Caption geometry (calibrated on Yandou frames, 2026-12-05):** at 1080x1080, Futura Bold Oblique at 31.3 px (cap height about 24 px), line 1 cap top at y = 626.5, 36 px line pitch, centred at x = 540, lines up to 790 px wide. Each phrase reveals with a feathered left-to-right wipe.
- **Captions are made in After Effects 2023 (user decision, 2026-12-08).** They're live, editable text added after the CapCut export, not a Remotion overlay burned in beforehand. The order of work is in [CHANNEL.md](../CHANNEL.md) ("New Short", steps 6, 9, 10).
- **Caption look: a CapCut-style dark-grey glow (user decision, 2026-12-08, approved on `preview_maxA_v4.mp4`).** This replaces the 2026-12-05 three-layer black shadow. No hard outline. The glow is `#3D3D3D`, matching CapCut's glow at Intensity 80% and Range 90%:
  - **stroke trim:** 0.55 px choke, so the stems sit a little slimmer than raw Bold Oblique;
  - **core glow:** 12 px soft, 100%;
  - **drop shadow:** 2 px right, 2 px down, 7 px soft, 85%;
  - **wide glow:** 46 px soft, stacked to 155%;
  - **motion:** the caption grows smoothly from 100% to 108% while it's on screen, and letter spacing widens from 1.2 to 4.2 px per character.

  The values are `DEFAULT_STYLE` in `tools/captions/ae/ra_wipe_captions.jsx`. Calibration study: `niches/movie-recaps/research/2026-12-08-ae-caption-calibration/`. The Remotion renderer (`tools/captions/src/style.ts`) still has the 2026-12-05 black shadow and serves only as a fallback.
- **Risk note:** film-audio lines add some Content ID risk, and the user accepts that for Shorts. Holds of 2 s or longer are the bigger risk, so they are banned.

## Identity

- **Branding:** none for now. Ra Shorts follow the playbook's "no branding" signature (no logo, watermark, intro, end card, or subscribe prompt). There is no user decision yet on a Shorts watermark.
