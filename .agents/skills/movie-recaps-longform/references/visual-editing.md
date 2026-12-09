# Long-Form Visual Editing: Movie Recaps Niche

**Measured from:** Movie Recaps (`@movierecapsofficial`).
- Rhythm, framing, text and censorship come from the 10 most-viewed of its 50 most recent uploads (2.82 h, median 14m 35s): [evidence/movierecaps-visual-audit.md](evidence/movierecaps-visual-audit.md).
- Transitions, shot lengths, camera angles and shot order come from the 2026-12-09 frame-level study of their 2025–26 videos: [evidence/movierecaps-transitions-angles-2026-12-09.md](evidence/movierecaps-transitions-angles-2026-12-09.md).

> Part of the `movie-recaps-longform` playbook.
>
> **This file copies Movie Recaps' current (2025–26) style exactly** (user decision, 2026-12-09). It no longer builds our copyright limits into its targets, because those limits were assumptions we haven't tested. **The copyright rules still apply to every project:** [policies/copyright-core.md](../../../../policies/copyright-core.md) (2-second clips, 3-second skips) and the niche rulebook. The Intouchables is the one project that follows this file 100%, with no copyright limits on top (user decision, 2026-12-09). Precedence stays: copyright rules > the channel's brand file (Ra: `brand/long-form.md`) > this file.
>
> **The test:** The Intouchables (Ra Movie Recaps) is the first cut built to this file, as a Private upload through YouTube Checks. If it's claimed, restore the copyright-first version: [archive/visual-editing-2026-12-09-copyright-first.md](archive/visual-editing-2026-12-09-copyright-first.md). Section numbers follow the original style guide.

---

## 2. Editing Rules

### 2.1 Cut rhythm

| Metric | Movie Recaps 2025–26 [measured] | Target |
|---|---|---|
| Cuts per minute | 36.8 (29.3–41.1) across 10 videos; 25–40 per 2-min window in the 2026-12-09 study | **35–39** body; **40–48** in the first 30 s |
| Median shot | 1.52 s | **1.5 s** |
| P25–P75 band | 1.17–1.97 s | **~1.2–2.0 s** |
| Shots `< 1.0 s` | 13% | **~10–15%**: quick inserts and reactions |
| Shots `< 2.0 s` | 76% (68–80% per video) | **~75–80%** |
| Shots `< 3.0 s` | 94% (85–99%) | **~94%** |
| Long holds | P95 3.2 s; longest 5.8–8.6 s per video | **A few 3–6 s holds** where a shot carries the moment; about 1–2% of shots ≥ 4.5 s |
| Same-angle jump trims | ~6% of cuts (the old "37.6%" counted every same-scene cut, new angles included) | **~5%**, and most are hidden with a micro-dissolve (§2.2) |

Don't make every clip 1–2 s long. Their lengths vary, from sub-second inserts up to the odd 3–6 s hold, and that variation is part of what makes the rhythm feel natural.

- **Arc:** hook fastest (~41 c/m) → slight settle through Q2–Q3 (~35–37) → mild re-acceleration into the climax (~37–42). Never slow below ~30 c/m except over the end card.
- **Cut placement:** in recent videos, **~75% of cuts land mid-sentence** (72% of hard cuts, 89% of dissolves), and the rest in the narrator's ~0.5 s pauses. Their 2021 videos were closer to half and half. The voice always bridges the cut; never wait for a sentence to finish just to cut.
- **Dark scenes still cut.** Night sequences that look like long holds are actually cut every 1–2 s; don't let a dark shot run because cuts are hard to see.

### 2.2 Transitions

The style changed between eras. Their 2021 videos were 98.9% hard cuts with no dissolves; the 2025–26 videos aren't. Follow the current one:

- **~75–80% one-frame hard cuts** (69.7–85.2% per video, median 76%). Use hard cuts on high-motion and action cuts (cut on the action) and on cuts into or out of black-and-white censored shots.
- **~20–25% micro cross-dissolves** (13.7–29.4% per video):
  - **Length:** linear, **4–5 frames at 30 fps (0.13–0.17 s)**. The full range is 3–11 frames; never longer than ~0.35 s.
  - **Where:** mid-scene and mid-sentence (89% fall while the narrator is talking). Mostly on a change of camera angle in the same scene (speaker to speaker, wide to close). They also hide most same-angle jump trims (about 3 of 4), and bridge some scene or time jumps.
  - **Why:** they're too short to slow the pace or read as an effect. They just take the snap off the cut.
  - **Spread them through the whole video.** Action-heavy films use fewer outside the hook (~10%), with about twice as many in the first 30 s.
- **Fade from black** at 0:00 (~0.3–0.75 s), **dip to black** at major act breaks and epilogue cards (about 1% of cuts), **fade to black** into the end card (~0.3–0.5 s).
- **Never:** punch-in zooms, mirror flips across a cut, speed ramps, whip pans, zoom blurs, glitches, light leaks, film burns, slides, wipes, flash-to-white, or dissolves `≥ 0.5 s`.

### 2.3 Framing, color, speed

- **No A-roll, no facecam, no stock B-roll, no memes, no UI pop-ups.** The canvas is film footage plus the brand text elements.
- **Keep the native aspect ratio.** Scope films keep their `2.35:1` pure `#000000` bars (132 px top and bottom at 1080p). Never crop scope to fill 16:9 and never use blurred sidebars.
- **No global LUT, no added grain or vignette.** Leave each film's grade alone.
- **No artificial zoom keyframes, no mirroring, native `1.00×` speed.** (Rulebook G2.5 allows moving zooms for polish; the brand look doesn't use them. Mirroring is allowed only for eyeline continuity.)
- **No freeze frames** as filler (the user rejected them; see memory). Density breaks come from the brand-approved devices in brand/long-form.md §6.

### 2.4 Censorship FX (monetization safety)

- **Graphic violence, blood, corpses:** convert the whole shot to **0% saturation black-and-white** for exactly that shot (`hue=s=0`), cutting back to color on the next safe shot. Expect ~16 segments / ~3–4% of runtime on a typical thriller, up to ~12% on zombie/gore titles.
- **Gore you want to keep in color:** a **soft feathered Gaussian spot blur** (oval or freeform mask) over the wound or body. **Never pixelate/mosaic.**
- **Tooling gap:** `render.py` has no per-clip color or blur filter yet. Apply these in the CapCut/JianYing draft (`export_jianying.py`) or pre-render the affected clip with ffmpeg (`-vf hue=s=0`) and point the timeline at that file. Log every censored window in `EDIT_PLAN.md`.

### 2.5 Shot order and camera angles

Mapped from their 2021 *Intouchables* recap against the film; the camera-angle rates also hold in the 2025–26 sample.

- **Change camera angle on almost every cut.** 94% of their cuts go to a new angle or a new scene [observed, 108 hand-checked cuts]. In dialogue, alternate speaker A → speaker B → two-shot. **Never stack 3 or more shots from the same angle** (for example, close-ups of the same person in a row).
- **Keep story order where the viewer would notice it.** Travel, arrivals, entering a room, multi-step physical actions, and cause → effect always move **forward** in film time [observed].
- **Step backward only where it's invisible.** About 30% of their steps go back in the film, almost all within 15 s, and only in three places [measured/observed]:
  - shot/reverse-shot dialogue in one fixed room
  - brief reaction inserts in a room already shown
  - parallel storylines grouped together (finish one character's thread, then cut back to the other's)
- **Forward runs:** median 2 clips, and up to 13 rising clips in a row. There's no cap.
- **Forward skips:** no minimum.
  - The median skip is about 17 s, because the film is compressed about 8:1.
  - About 15% of forward steps skip less than 3 s.
  - Occasionally one long film shot is split with a gap of under 1 s, either to drop a dull stretch or to keep a long action going.
- **Pick the shot that shows the line.** Shot picks come from what is on screen, never from film position alone (see the channel's footage-matching rule).

---

## 3. On-Screen Text System (only 4 elements)

No captions, no word-by-word subtitles, no lower-third bars, no callout boxes, no subscribe pop-ups. (Our brand adds one fifth element, **chapter cards** at act transitions; see brand/long-form.md §4.4.) For long-form, leave `timeline.json` `subtitles` empty (don't pass `--sync-subtitles` to `tts.py`). Exact fonts, colors and wording live in **brand/long-form.md §3–5**; the behavior is:

| Element | Content | Position (1080p) | Timing |
|---|---|---|---|
| **1. Intro title card** | `Movie Title (YYYY)`, Title Case | Centered inside the bottom letterbox bar (`y ≈ 93.8%`); ~54 px | Fade in from 0.5 s over 0.4 s, hold, fade out by ~4.0 s. No motion. |
| **2. Character name tags** | First name only, first appearance only | **Anchored next to that character** (shoulder/torso/chin), not a fixed subtitle line; two characters get two tags at their own positions | 0.25 s opacity fade-in **on the exact word** the narrator says the name; exit on the shot cut. |
| **3. Corner watermark** | Brand watermark (brand/long-form.md) | Bottom-right **inside the picture** (just above the bottom bar, ~2% right inset) | **Withheld for the hook**; appears ~60–90 s in and stays until the end card. |
| **4. End card** | Brand end card (brand/long-form.md) | Solid black; middle 21–78% of the height left empty for YouTube end-screen elements | ~9–10 s; the final clip fades to black into it. |

Implement name tags and the title card as `overlays[]` PNGs with a `rect` (see `video-editor/references/timeline-schema.md`) or directly in CapCut. Verify placement on a `frames.py` contact sheet: tags must not cover faces.

---

## 6. Editing QC Checklist (add to the Gate 2 / Gate 4 logs)

- [ ] Median shot ~1.5 s; ~75–80% < 2 s; ~94% < 3 s; a few 3–6 s holds, not a uniform 1–2 s grid
- [ ] Copyright gate run: `check.py` `copyright_cut_safety` passes, **or**, on The Intouchables (100% Movie Recaps style), its numbers (longest clip, skips under 3 s) are logged in `EDIT_PLAN.md`
- [ ] Final export (after the CapCut polish) cleared YouTube Checks as a Private upload
- [ ] Hook (0–30 s) cut faster than the body
- [ ] ~75–80% hard cuts, ~20–25% 4–5 frame dissolves (mid-scene, mid-sentence); nothing ≥ 0.5 s; fades only at open, act breaks, end card
- [ ] Camera angle changes on ~94% of cuts; no 3 same-angle shots in a row; travel, action and cause → effect in film order
- [ ] Native aspect and grade kept; no zoom keyframes, mirroring, speed change, LUT, or grain
- [ ] Every graphic-violence shot B&W or spot-blurred; windows logged
- [ ] Only the 4 text elements plus brand chapter cards; no subtitles; name tags synced to the spoken name and clear of faces
- [ ] Watermark absent during the hook, present after
- [ ] No original movie audio; one licensed bed 20–24 dB under the voice; no SFX; no silence ≥ 1.0 s
- [ ] Loudness per brand/long-form.md §7
- [ ] COPYRIGHT_SAFETY Gates 2–4 logged (G2.3 shot order and G2.4 density; not on The Intouchables, which follows Movie Recaps' style 100%)

## 7. Anti-Patterns (the competitor never does these)

Host/facecam · intro logo bumper · early "subscribe" ask · punch-in or Ken Burns zooms · camera-shake presets · flashy transitions · dissolves ≥ 0.5 s · 3+ same-angle shots in a row · reordered travel or action · animated captions or keyword highlights · lower thirds · subscribe pop-ups · stock B-roll or memes · blurred sidebars · mosaic censoring · mirroring or speed-ups · original film audio · SFX · percussive or trailer music · music swaps between acts · pumping sidechain · dead air. On thumbnails: text · arrows/circles · cutout strokes and glows · face close-ups · eye contact · shocked faces · neon rims · gradient or burst backdrops · logos or "RECAP" badges · borders.
