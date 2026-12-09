> **ARCHIVED 2026-12-09. Do not use for new edits.** This is the copyright-first version of `visual-editing.md` (2-second clips, 3-second skips, ~97% hard cuts), kept as a backup while The Intouchables tests Movie Recaps' 2025–26 style (user decision, 2026-12-09). If that test gets a Content ID claim, restore this file. The live version is [../visual-editing.md](../visual-editing.md).

# Long-Form Visual Editing: Movie Recaps Niche

**Measured from:** Movie Recaps (`@movierecapsofficial`), the 10 most-viewed of its 50 most recent uploads (2.82 h, median 14m 35s). Full evidence: [../evidence/movierecaps-visual-audit.md](../evidence/movierecaps-visual-audit.md).

> Part of the `movie-recaps-longform` playbook. Precedence: copyright rules > the channel's brand file (Ra: `brand/long-form.md`) > this file. "Our target / our rule" = the copyright-safe default for any channel in this niche. Section numbers follow the original style guide.

---

## 2. Editing Rules

### 2.1 Cut rhythm

| Metric | Competitor (median, range) | Our target |
|---|---|---|
| Cuts per minute | 36.8 (29.3–41.1) | **35–39** body; **40–48** in the first 30 s |
| Median shot | 1.50 s (1.33–1.67) | **1.5 s** |
| P25–P75 band | ~1.0–2.0 s | **1.0–1.9 s** for ~60% of shots |
| Shots `< 3.0 s` | 94.9% | **100% `< 2.0 s`** (rulebook H1) |
| Longest real shot | ~4.0–4.5 s | **≤ 1.9 s** (rulebook H1 hard ceiling `< 2.0 s`, lowered from 5.0 s on 2026-12-05) |
| Same-scene jump trims | 37.6% of cuts | **~35–40%**; each trim removes **≥ 3.0 s** (H2). Our 1.05 s trims were matched by Content ID [measured, Edge of Tomorrow claim 2026-12-04]. Competitor numbers don't tell us how to stay unclaimed. |

- **Arc:** hook fastest (~41 c/m) → slight settle through Q2–Q3 (~35–37) → mild re-acceleration into the climax (~37–42). Never slow below ~30 c/m except over the end card.
- **Cut placement:** about half of cuts land in the narrator's ~0.5 s inter-sentence pauses, the rest mid-sentence. The voice always bridges the cut; never wait for a sentence to finish just to cut.
- **Dark scenes still cut.** Night sequences that look like long holds are actually cut every 1–2 s; don't let a dark shot run because cuts are hard to see.

### 2.2 Transitions

- **~96–98% one-frame hard cuts.**
- **Micro cross-dissolve** (`0.25–0.35 s`, linear) only for time passing or a montage bridge, ≤ 3% of transitions.
- **Fade from black** at 0:00 (~0.75 s), **dip to black** at major act breaks, **fade to black** into the end card (~0.5 s).
- **Never:** whip pans, zoom blurs, glitches, light leaks, film burns, slides, wipes, flash-to-white, or dissolves `≥ 1.0 s`.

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

- [ ] Median shot ~1.5 s; ≥ 93% of shots < 3 s; no clip ≥ 4.5 s; every same-source forward skip ≥ 3.0 s (`check.py` `copyright_cut_safety` passes)
- [ ] Final export (after the CapCut polish) cleared YouTube Checks as a Private upload
- [ ] Hook (0–30 s) cut faster than the body
- [ ] ≥ 96% hard cuts; dissolves ≤ 0.35 s; fades only at open, act breaks, end card
- [ ] Native aspect and grade kept; no zoom keyframes, mirroring, speed change, LUT, or grain
- [ ] Every graphic-violence shot B&W or spot-blurred; windows logged
- [ ] Only the 4 text elements plus brand chapter cards; no subtitles; name tags synced to the spoken name and clear of faces
- [ ] Watermark absent during the hook, present after
- [ ] No original movie audio; one licensed bed 20–24 dB under the voice; no SFX; no silence ≥ 1.0 s
- [ ] Loudness per brand/long-form.md §7
- [ ] COPYRIGHT_SAFETY Gates 2–4 logged (G2.3 shot order and G2.4 density still apply)

## 7. Anti-Patterns (the competitor never does these)

Host/facecam · intro logo bumper · early "subscribe" ask · punch-in or Ken Burns zooms · camera-shake presets · flashy transitions · animated captions or keyword highlights · lower thirds · subscribe pop-ups · stock B-roll or memes · blurred sidebars · mosaic censoring · mirroring or speed-ups · original film audio · SFX · percussive or trailer music · music swaps between acts · pumping sidechain · dead air. On thumbnails: text · arrows/circles · cutout strokes and glows · face close-ups · eye contact · shocked faces · neon rims · gradient or burst backdrops · logos or "RECAP" badges · borders.
