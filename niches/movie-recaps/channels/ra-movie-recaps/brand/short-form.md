# Brand Style: Ra Movie Recaps Shorts

**Who reads this:** every agent or editor making a Ra Movie Recaps Short.
**What it is:** Ra's own decisions for Shorts. The craft (pacing, captions, audio, thumbnails, scripts, titles) comes from the `movie-recaps-shorts` playbook ([SKILL.md](../../../../../.agents/skills/movie-recaps-shorts/SKILL.md)). This file only records where Ra adds to or departs from it.

**Precedence:** [COPYRIGHT_SAFETY.md](../../../../../.agents/rules/movie-recaps-copyright.md) and [.agents/rules/core-copyright.md](../../../../../.agents/rules/core-copyright.md) > this file > the playbook. Neither copyright file limits the style any more.

## Decisions

**Copy Yandou (user decision, 2026-12-13).** The `movie-recaps-shorts` playbook (Yandou's practice) is the spec for Ra Shorts. Our earlier departures were removed the same day: the 2-second clip ceiling, the film-audio length cap, the "Keeping viewers" rules (backstory length, one flashback, longer action beats) and the named tests (`TESTS.md`). The user kept two on purpose: the grey-glow caption look below, and the required commentary beats (copyright Gate 1). The user's reason: John Carter, the first Short made fully in his style, did best, and the tweaked Shorts after it did worse. Study him more; don't tweak until the channel has peaks and is monetized.

What's left here, beyond the playbook:

- **Voice:** Yandou's voice, exactly as the scripts reference describes it. Ra has no voice of its own. Gate 1 commentary is carried by Yandou-style narrator verdicts ("Clearly…", "This proved…"), never by meta talk about the film.
- **Music:** made in Google Flow Music (our own), in the style the playbook's audio reference describes for the film. Never the film's score or a commercial song.
- **Captions are made in After Effects 2023 (user decision, 2026-12-08)** with `tools/captions/ae/ra_wipe_captions.jsx`, after the ChatCut export: live, editable text, not a Remotion overlay burned in beforehand. Order of work: [CHANNEL.md](../../../../../.agents/rules/ra-movie-recaps-channel.md) ("New Short", steps 8, 9, 11).
- **Caption geometry (calibrated on Yandou frames, 2026-12-05):** at 1080x1080, Futura Bold Oblique at 31.3 px (cap height about 24 px), line 1 cap top at y = 626.5, 36 px line pitch, centred at x = 540, lines up to 790 px wide. Each phrase reveals with a feathered left-to-right wipe.
- **Caption look: a CapCut-style dark-grey glow (user decision, 2026-12-08, approved on `preview_maxA_v4.mp4`; kept on 2026-12-13).** No hard outline. The glow is `#3D3D3D`, matching CapCut's glow at Intensity 80% and Range 90%:
  - **stroke trim:** 0.55 px choke, so the stems sit a little slimmer than raw Bold Oblique;
  - **core glow:** 12 px soft, 100%;
  - **drop shadow:** 2 px right, 2 px down, 7 px soft, 85%;
  - **wide glow:** 46 px soft, stacked to 155%;
  - **motion:** the caption grows smoothly from 100% to 108% while it's on screen, and letter spacing widens from 1.2 to 4.2 px per character.

  The values are `DEFAULT_STYLE` in `tools/captions/ae/ra_wipe_captions.jsx`. Calibration study: `niches/movie-recaps/research/2026-12-08-ae-caption-calibration/`. The Remotion renderer (`tools/captions/src/style.ts`) still has the 2026-12-05 black shadow and serves only as a fallback.
- **Loudness:** about −8 LUFS integrated, like Yandou. Keep true peak at or below −1 dBTP: Yandou's peaks above 0 dBTP distort on some players, and the cap changes nothing audible.

## Identity

- **Branding:** none for now. Ra Shorts follow the playbook's "no branding" signature (no logo, watermark, intro, end card, or subscribe prompt). There is no user decision yet on a Shorts watermark.
