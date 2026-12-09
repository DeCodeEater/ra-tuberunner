# Brand Style: Long-Form Movie Recaps

**Who reads this:** every agent or editor making a long-form 16:9 recap or its thumbnail in this workspace.
**What it is:** our channel's own look, sound and identity. The *craft* (scripts, titles, thumbnails, description and tags, editing, audio) comes from the niche's `movie-recaps-longform` playbook ([SKILL.md](../../../../../.agents/skills/movie-recaps-longform/SKILL.md)), which was measured from Movie Recaps (`@movierecapsofficial`). This file sets the brand tokens that skill points to, and records where we deliberately differ from the competitor.

**Precedence:** [COPYRIGHT_SAFETY.md](../../../COPYRIGHT_SAFETY.md) / [AGENTS.md](../../../../../AGENTS.md) > this file > the playbook. Vertical Shorts are out of scope: see [short-form.md](short-form.md).

> **Channel:** Ra Movie Recaps. Reusable brand assets live in [assets/](assets/) (`watermark.png`, `end_card.png`).

---

## 1. Brand Promise

**"The whole film, told fast and clean."** A calm, confident narrator, a cut every second and a half, nothing on screen that isn't the film or the story. The polish is in what we leave out: no captions, no zooms, no sound effects, no YouTuber graphics.

What makes us *us* rather than a Movie Recaps clone:

1. **Script voice: Movie Recaps' style for now (user decision, 2026-12-03).** Write long-form scripts in the `movie-recaps-longform` playbook's native voice (scripts reference). Ra's own voice, including "The Spotter" persona and its dry-humor beats, is **retired** until the user designs a new one. Gate 1 still applies: every video carries a thesis and about one commentary beat per 60 s (rulebook G1.1/G1.2), written as calm narrator analysis in the same voice, not jokes.
2. **Our own identity elements:** name, watermark, end card, chapter cards, accent color and music bed. Never reuse the competitor's watermark text, end-card asset, outro audio, or music loop.

---

## 2. Color Tokens

| Token | Hex | Use |
|---|---|---|
| `ink` | `#000000` | Letterbox bars, end card, chapter cards |
| `paper` | `#FFFFFF` | All in-video text |
| `ember` (brand accent) | `#D98A2B` | Brand marks only: the end-card rule, chapter-card numbers. Never on footage, never on thumbnails as a graphic |
| `shadow` | `#000000` at 60% | Name-tag outline and drop shadow |

Footage keeps its native grade: no channel LUT, grain or vignette. Thumbnail palettes are chosen per film (playbook thumbnails reference §5.3), not from these tokens.

---

## 3. Typography

| Role | Font (fallback) | Weight / style | Size @1080p | Color |
|---|---|---|---|---|
| ~~Intro title card~~ | Removed (user decision, 2026-12-09: no film name anywhere in the video) | | | |
| Character name tag | **Inter** (Arial) | SemiBold, Title Case | 52 px | `paper` + 2–3 px `ink` outline + soft `shadow` drop shadow, no box |
| Watermark | **Georgia** (Times New Roman) | Regular | 30 px | `paper` at 18% opacity |
| Chapter card | **Cormorant Garamond** + **Cormorant SC** + **Inter** | Overline / act label: Inter Medium (30 px / 26 px); numeral: Cormorant SC SemiBold (96 px); title: Cormorant Garamond SemiBold (188 px; 156 px for titles > 13 chars) | `ember` / `paper` |
| End card | **Georgia** | Wordmark Regular caps; CTA Bold caps | 90 px | `paper` |

Inter is a free Google font; install it (and make sure CapCut sees it) before the first render. If it's missing, use the fallback consistently for the whole video.

**How we build text (user decision, 2026-12-09):** chapter cards and name tags are animated in **Remotion** (`brand/motion/`), with fonts bundled from `@fontsource` packages so nothing has to be installed. Chapter cards render as opaque clips; name tags render as transparent overlays (ProRes 4444 with alpha). The user replaced the Pillow PNGs (Georgia / Arial) because they looked bad, and **locked in Font Set A (`Cormorant Garamond / Cormorant SC + Inter`)** from the Remotion previews on 2026-12-09. Edge of Tomorrow used Arial (Inter wasn't installed).

---

## 4. Identity Elements

### 4.1 Intro title card: removed
User decision, 2026-12-09: **the film's name appears nowhere in the video** (no title card, no on-screen title text). The video opens with a ~0.75 s fade from black straight into the hook. **No logo bumper or channel intro.**

### 4.2 Character name tags
First name, first appearance only, placed next to that character (not on a fixed line). 0.25 s fade-in on the word where the narrator says the name; exit on the shot cut. Must never cover a face.

### 4.3 Watermark
Text: `© Ra Movie Recaps`. Bottom-right **inside the picture**, just above the bottom bar, 2% in from the right edge. **Hidden during the hook**; fades in at ~75 s and stays until the end card.

### 4.4 Chapter cards (our addition)
Deep obsidian (`#030304`) with slow-drifting warm `ember` bokeh and subtle film grain, `CHAPTER` overline (`Inter`), `ember` Roman numeral (`Cormorant SC`), glowing `ember` hairline, masked word-by-word `paper` title (`Cormorant Garamond`), and optional act-progress pips (`ACT XX OF YY`). 2.5 s (75 frames @ 30 fps), with a subtle locally synthesized transition sting (`velvet_prestige.wav`, vocal-band 1–3 kHz scooped). **No narration over a chapter card** (user decision, 2026-12-09): the card plays with only its sting and the music bed, the previous line ends with the usual ~0.85 s pause before it, and the chapter's first line starts on the card's last frame. Use them at act transitions, where the thesis and commentary lines land. They also count toward the rulebook's G2.4 non-footage time.

### 4.5 End card
Pre-rendered once and reused: [`assets/end_card.png`](assets/end_card.png), plus a recorded CTA line by our narrator (still to record; the user approves the line first):

- **Duration:** 10.0 s; the final clip fades to black (0.5 s) into it.
- **Background:** solid `ink`.
- **Top (y ≈ 17%):** `RA MOVIE RECAPS` wordmark in Georgia caps, with a thin 2 px `ember` rule beneath it.
- **Bottom (y ≈ 83%):** `SUBSCRIBE FOR THE NEXT ONE` in Georgia Bold caps.
- **Middle 21–78% of the height:** empty, for YouTube's end-screen video and subscribe elements.
- **Audio:** narrator CTA finishes ~4 s before the end; the music bed plays out and fades over the last 4 s.

---

## 5. Editing Signature

Follow the playbook's visual-editing reference (§2–3) without exceptions except these brand decisions:

- **Rhythm, transitions, angles and shot order: Movie Recaps' 2025–26 style exactly** (user decision, 2026-12-09), as the playbook's visual-editing §2.1–2.2 and §2.5 set it out:
  - **Rhythm:** median shot 1.5 s; hook 40–48 cuts/min, body 35–39; lengths vary, with a few 3–6 s holds.
  - **Transitions:** ~75–80% hard cuts and ~20–25% linear dissolves of 4–5 frames, mid-scene and mid-sentence; fades only at open, act breaks and end card.
  - **Angles and order:** a new camera angle on almost every cut; travel, action and cause → effect kept in film order.
  - **Copyright limits still win:** where §6's limits apply, they cap clip length and skips, and the style fits inside them.
- **Framing:** native aspect ratio and grade; pure black bars; no zooms, mirroring, speed changes or freeze frames.
- **Censorship:** graphic violence in full-frame B&W; gore kept in color gets a soft feathered blur; never pixelate.
- **Text:** only the four elements above (name tags, watermark, chapter cards, end card). No film title, subtitles or captions.

---

## 6. Copyright Rulebook vs. the Competitor's Look

The competitor runs ~100% raw footage, keeping story order wherever the viewer would notice. Our rulebook overrides that on every project except The Intouchables, which follows Movie Recaps' style 100% (user decision, 2026-12-09):

- **G2.3 shot order:** no run of more than 6 forward clips. Get the backward steps where Movie Recaps does: shot/reverse-shot dialogue in one room, reaction inserts, and grouping parallel storylines. **Never reorder travel, arrivals, multi-step action or cause → effect.** Shuffling those breaks the look (Gemini's comparison of Intouchables cut v2.1 with Movie Recaps, 2026-12-09).
- **G2.4 footage density (≤ ~70% raw footage):** the brand-approved non-footage devices are, in order of preference:
  1. chapter cards (§4.4)
  2. the end card
  3. context stills, maps or production stills with a slow fade
  4. ~~trimming footage so narration runs over chapter cards~~ (dropped 2026-12-09: no narration over chapter cards)

  **Freeze frames are not used** (the user rejected them). **High-tier studios (Warner Bros., Universal, Sony, Paramount) must reach ≤ ~70%, with no waiver** (user decision, 2026-12-04, after the Edge of Tomorrow claim). Space the non-footage moments every 20–30 s so matches can't merge into long claimed blocks. For other studios, if a video can't reach the target with these, log the shortfall in the Gate 2 log and ask the user to accept the risk in writing. Don't add other devices across the timeline without approval.
- **H7 / Gate 1 commentary:** required. The minimalist look must never become a pure retelling.

---

## 7. Sound

| Item | Brand rule |
|---|---|
| Original movie audio | **None.** Every clip muted; no `orig` clips |
| Narration | One consistent narrator voice across all videos, center mono. ~0.5 s median pause, chain ~0.25 s inside a thought, ~0.85 s after big moments, **no silence ≥ 1.0 s**, except the 2.5 s chapter cards, which carry no narration (§4.4) |
| Music | **One owned or licensed dark-ambient, non-percussive bed per video**, looped from 0:00, no track changes. Log the source and license (G3.3). Prefer one recurring "signature" bed across videos for recognition |
| Bed level | Static, **20–24 dB under the narration**, little or no ducking; cut 800–3000 Hz on the bed |
| SFX | **Chapter-card transition stings only** (locally synthesized, vocal-band 1–3 kHz scooped, tucked ~14–18 dB under narration; user decision, 2026-12-09). **None** over film footage |
| Master | **−14 LUFS integrated, −1.5 dBTP, LRA ≤ 3 LU** |

**Why −14 LUFS and not the competitor's −18:** YouTube turns loud videos down to about −14 LUFS but does not turn quiet ones up, so a −18 master plays ~4 dB quieter than the videos around it. −14 is also what `render.py` and rulebook G3.4 target. We keep the competitor's flat, compressed feel (low LRA) and the large voice-to-bed gap. With the voice at about −14 LUFS, the bed sits around −34 to −38 LUFS. That's quieter than G3.4's "about −22 to −28" guide, which is fine because G3.4's goal is voice dominance.

### `timeline.json` defaults for long-form

```json
{
  "canvas": {"width": 1920, "height": 1080, "fps": "30000/1001"},
  "subtitles": [],
  "mix": {"target_lufs": -14.0, "true_peak_dbtp": -1.5,
          "duck": {"bgm_under_narration": 1.0}}
}
```

Set the bed's `audio.bgm[].gain` by measurement so it lands 20–24 dB under the narration, and don't pass `--sync-subtitles` to `tts.py`.

---

## 8. Thumbnails

Use the playbook's thumbnail reference (§5) as written:

- text-free photorealistic cinema still
- nobody looks at the camera, no exaggerated faces
- cool desaturated base with one film-specific accent
- mean luma 95–135
- one anomaly readable in under 0.5 s

No logo, watermark, `RECAP` badge or border on thumbnails: the brand shows through consistency, not marks. Every thumbnail depicts something true to its film. Titles follow the playbook's titles reference and never repeat what the thumbnail shows.

---

## 9. Brand QC (add to the Gate 4 log)

- [ ] Opens with a fade from black, no film title anywhere, no logo bumper
- [ ] Name tags only on first appearance, synced to the spoken name, faces clear
- [ ] Watermark `© Ra Movie Recaps` hidden in the hook, present after ~75 s, 18% opacity
- [ ] Chapter cards at act transitions, in brand fonts and colors
- [ ] Our end card (10.0 s), not a copied asset; middle area empty
- [ ] No subtitles, zooms, freeze frames, original movie audio, or SFX over film footage (chapter-card stings only)
- [ ] −14 LUFS / −1.5 dBTP; bed 20–24 dB under the voice; music license logged
- [ ] G2.4 density % recorded, plus how it was reached (or the user's risk acceptance; not needed on The Intouchables, which follows Movie Recaps' style 100%)
- [ ] Transitions, angles and shot order match the playbook (§5); no 3 same-angle shots in a row
