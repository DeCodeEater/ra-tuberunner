# Shot Search Results: Gods of Egypt (Short)

- **For:** Claude / [GEMINI_FIND_SHOTS.md](file:///c:/Anitgravity/ra-tuberunner/niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/gods-of-egypt/GEMINI_FIND_SHOTS.md)
- **Run by:** Gemini
- **Date:** 2026-12-07
- **Source film (`s1`):** `D:\Movies\Movies\Gods.of.Egypt.2016.1080p.10bit.BluRay.8CH.x265.HEVC-PSA.mkv` (`1920x800`, `23.976 fps`, `7622.687 s`, `0 s` offset vs `.srt`)
- **Method:**
  1. Generated 29 labeled JPG contact sheets (`1920x800` scaled to `320x133` tiles) across all subtitle-identified fight, god, creature, Nile, and desert windows (`media/find_shots/`), plus 9 higher-resolution (`384x160` / `480x200`) fine-step (`0.5–1.5 s`) sheets around top candidates (`[observed]`).
  2. Measured exact `23.976 fps` shot cuts (`cut_before`, `cut_after`) via `ffmpeg -copyts` + `showinfo` and brightness-invariant normalized RGB cosine similarity (`[measured]`).
  3. Checked every finalist `[in, out]` programmatically against:
     - Official Trailer A and Trailer B (normal + horizontal flip, `4 fps`, `96x40` RGB + gradient correlation in `verify_candidates.py` — all selected picks scored `max_score <= 0.467`, well below the `~0.70+` trailer-match range; also discovered Trailer B `0.6–4.6 s` uses `134.5–140.5 s`, so early Nile picks stop at `<= 134.0 s`) (`[measured]`).
     - [timeline.json](file:///c:/Anitgravity/ra-tuberunner/niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/gods-of-egypt/timeline.json) (`429.3–1077.8 s` ± `3.0 s` buffer) and the `75–112 s` prologue (`[measured]`).
  4. Visually inspected `1:1` (`800x800`, `y=0`) crop boxes across `in`, `mid`, and `out` frames on `verify_refined_*.jpg` (`[observed]`).

---

## #1 — "bled liquid gold," (9.34–10.44 s, need 1 shot >= 1.1 s clean)

**Honest availability note `[observed]`:** Across all non-Horus/Osiris/Set god injuries checked in the film — Nephthys (`2958–2986 s`), Mnevis (`3140–3185 s`, corpse `3286–3294 s`), Hathor (`3520–3580 s`), Anat & Astarte (`3850–3970 s`), Thoth (`4948–4975 s`), and Ra (`5740–5765 s`) — **none** shows an unmistakable, bright liquid-gold arterial spray/pool on the god's body like Osiris (`776 s`), Horus (`1035–1046 s`), or Set (`6480+ s`). The three clearest available shots are ranked below, with exact caveats on what actually reads on screen.

### Option 1 (Best): Nephthys's severed wing glowing/bleeding molten gold on the floor
- **Film in–out:** `2981.38–2983.03 s` (`1.65 s`) `[measured]` *(or `2981.85–2983.03 s` = `1.18 s` to start right as the wing hits the floor and glows)*
- **Cut boundaries:** `cut_before = 2981.103 s`, `cut_after = 2983.731 s` (shot length `2.628 s`, no internal cuts) `[measured]`
- **Crop `x`:** `420` (`800x800` at `y=0`) `[measured]`/`[observed]`
- **What's on screen & who:** Set (`2981.4 s`) flings **Nephthys's** severed wing onto the dark reflective floor; a burst of glowing orange-gold sparks flashes (`2982.2 s`), and the severed wing slides to rest with bright **molten liquid-gold light** glowing/oozing along its severed base (`2982.6–2983.0 s`) `[observed]`.
- **Clearance:** Trailer max score `0.4072` (clear); `timeline.json` clear `[measured]`.

### Option 2 (Best wounded god body): Ra staggered after being stabbed by Set
- **Film in–out:** `5747.98–5749.62 s` (`1.64 s`) `[measured]`
- **Cut boundaries:** `cut_before = 5744.614 s`, `cut_after = 5749.869 s` (shot length `5.255 s`, no internal cuts) `[measured]`
- **Crop `x`:** `240` (`800x800` at `y=0`) `[measured]`/`[observed]`
- **What's on screen & who:** **Ra** (old god in white robes) on the solar barge after Set stabs him; as the bright spear-burst flames die down (`5748.0–5749.6 s`), Ra staggers backward clutching his wounded left chest/side with glowing orange-gold embers around him and a dark/gold-lit wound on his white robe `[observed]`. *(Caveat: reads mainly as dying fire/smoke around a wound rather than liquid gold pouring `[observed]`.)*
- **Clearance:** Trailer max score `0.4005` (clear); `timeline.json` clear `[measured]`.

### Option 3 (Slain god amidst golden embers): Ra falling backward on the solar barge
- **Film in–out:** `5758.98–5760.62 s` (`1.64 s`) `[measured]`
- **Cut boundaries:** `cut_before = 5758.336 s`, `cut_after = 5761.589 s` (shot length `3.253 s`, no internal cuts) `[measured]`
- **Crop `x`:** `560` (`800x800` at `y=0`) `[measured]`/`[observed]`
- **What's on screen & who:** **Ra** in white robes spreads his arms wide and falls backward surrounded by fiery orange-gold embers and molten-looking sparks `[observed]`. *(Alternative checked and rejected: Thoth lying dead at `4968.98–4970.62 s` [`cut_before = 4968.881 s`, `cut_after = 4971.091 s`, `x=420`] — only shows a dark shadowed stain on his green robe, not readable as gold blood on mobile `[observed]`.)*
- **Clearance:** Trailer max score `0.3641` (clear); `timeline.json` clear `[measured]`.

---

## #2 — "and could turn into monsters at will." (10.44–12.08 s, need 1–2 shots, 1.6 s total)

**Explicit verdict `[observed]`:** **NO god other than Horus, Osiris, or Set transforms into a beast on screen anywhere in the film.**
Checked every non-Horus/Osiris/Set god:
- **Ra** (`2552–2640 s`, `5710–5761 s`, `6608–6632 s`): ignites in flames while keeping his human face and body (`[observed]`).
- **Nephthys** (`2948–2976 s`): unfurls iridescent feathered wings from her human back; retains human face/body (`[observed]`).
- **Anubis** (`2028–2104 s`, `5792–5824 s`): materializes out of golden sand/mist already in his permanent jackal-headed god form (`[observed]`).
- **Thoth** (`4260–4370 s`, `4824–4970 s`), **Hathor** (`3520–3580 s`, `4260–4950 s`), and **Anat & Astarte** (`3670–3970 s`): remain humanoid throughout (`[observed]`).
- **Mnevis** (`3080–3185 s`, `3286–3338 s`): already in bull-headed god form; never transforms on screen (`[observed]`).

### Option 1 (Best — another god in beast form, 2 shots = 1.60 s, or 1 shot = 1.60 s): Anubis
- **2-shot assembly (`0.80 s + 0.80 s = 1.60 s`, skip = `34.34 s >= 3.0 s` `[measured]`):**
  - **Shot 1A:** `2039.45–2040.25 s` (`0.80 s`) — `[measured]` `cut_before = 2039.371 s`, `cut_after = 2041.623 s` (`2.252 s` shot); `crop x = 560`. `[observed]` Medium shot of **Anubis** in jackal-headed god form with golden collar/armor raising his golden crook staff. *(Can also run alone up to `1.60 s`: `2039.45–2041.05 s`.)*
  - **Shot 1B:** `2074.59–2075.39 s` (`0.80 s`) — `[measured]` `cut_before = 2074.531 s`, `cut_after = 2076.866 s` (`2.335 s` shot); `crop x = 560`. `[observed]` Dramatic close-up of **Anubis's** snarl-toothed jackal head and golden crook staff in warm rim-lighting. *(Can also run alone as a single `1.60 s` shot: `2074.59–2076.19 s`.)*
- **Clearance:** Trailer max score `0.2551` (1A) / `0.2534` (1B) (clear); `timeline.json` clear `[measured]`.

### Option 2 (Best creature / monster — brightest daytime readability): Giant Fire-Breathing Cobras
- **Single-shot or 2-shot assembly (`1.60 s` total, skip = `91.22 s >= 3.0 s` `[measured]`):**
  - **Shot 2A (best single shot):** `3821.04–3822.64 s` (`1.60 s`, or `0.80 s` at `3821.04–3821.84 s`) — `[measured]` `cut_before = 3820.984 s`, `cut_after = 3824.988 s` (`4.004 s` shot); `crop x = 640`. `[observed]` Giant **cobra** head lunging forward out of desert sand with jaws wide open (Astarte/Anat barely visible tiny on top of its neck).
  - **Shot 2B (optional pair-first shot):** `3729.02–3729.82 s` (`0.80 s`, or `3729.02–3730.62 s` = `1.60 s`) — `[measured]` `cut_before = 3728.934 s`, `cut_after = 3730.727 s` (`1.793 s` shot); `crop x = 680`. `[observed]` Giant white/gold **cobra** rearing up amid orange flames beside a temple obelisk.
- **Clearance:** Trailer max score `0.3807` (2A) / `0.3550` (2B) (clear; excludes trailer cobra shots at `~3674–3717 s`, `~3787 s`, `~3837–3841 s`); `timeline.json` clear `[measured]`.

### Option 3 (Creature fallback, 1 shot = 1.60 s): Giant Winged Sphinx
- **Film in–out:** `4849.00–4850.60 s` (`1.60 s`) `[measured]`
- **Cut boundaries:** `cut_before = 4847.468 s`, `cut_after = 4855.142 s` (shot length `7.674 s`, no internal cuts) `[measured]`
- **Crop `x`:** `560` (`800x800` at `y=0`) `[measured]`/`[observed]`
- **What's on screen & who:** Giant **winged Sphinx** looming and roaring in warm golden-amber chamber lighting (small Thoth/Bek silhouettes on far left edge, cropped out by `x=560` except slight edge) `[observed]`.
- **Clearance:** Trailer max score `0.4066` (clear); `timeline.json` clear `[measured]`.

---

## #3 — "The truth was, for a thousand years, the king had ruled the green lands of the Nile, while Set got nothing but burning sand." (52.87–58.80 s, need 3–4 shots, 5.9 s total)

**Subtitle lead check (`5582–5590 s`, Set's Nile/burning-sand speech) `[observed]`:** Not usable — `5581–5590 s` stays on **Set and Ra talking face-to-face inside Ra's dark golden-black solar barge** in space, with no Nile or desert flashback.

### Part A — Green, fertile Nile land (the king's kingdom)

1. **Nile Option 1 (Best pure river & green banks): Aerial over the Nile River**
   - **Film in–out:** `127.50–129.00 s` (`1.50 s`) `[measured]`
   - **Cut boundaries:** `cut_before = 126.460 s`, `cut_after > 145 s` (continuous aerial sweep; **important:** Trailer B `0.6–4.6 s` matches `134.5–140.5 s` of this same sweep, so stay `<= 134.0 s`) `[measured]`
   - **Crop `x`:** `560` `[measured]`/`[observed]`
   - **What's on screen:** Sweeping aerial view of the bright blue **Nile River** winding between lush green forested banks and warm sandstone cliffs; 0 characters `[observed]`.
   - **Clearance:** Trailer max score `0.4669` (`126.5–134.5 s` verified `<= 0.5015` vs Trailer B); `timeline.json` clear `[measured]`.

2. **Nile Option 2 (Best "king's green kingdom" garden): Palace palm & flower avenue**
   - **Film in–out:** `3602.60–3604.10 s` (`1.50 s`) `[measured]`
   - **Cut boundaries:** Dissolve/crossfade in around `~3599.5–3601.5 s` (preceding hard cut `3596.426 s`), slow dissolve out around `~3608.5–3611.0 s`; completely clean inside `3602.60–3604.10 s` `[measured]`/`[observed]`
   - **Crop `x`:** `560` `[measured]`/`[observed]`
   - **What's on screen:** Symmetrical wide flashback shot down a grand palace garden walkway lined with lush green date palms, manicured hedges, and red flowers in warm sunlight; two tiny white-robed figures walk away in the center distance `[observed]`.
   - **Clearance:** Trailer max score `0.3385` (clear); `timeline.json` clear `[measured]`.

3. **Nile Option 3 (Clean emerald water-garden, zero people): Thoth's oasis**
   - **Film in–out:** `4023.60–4025.10 s` (`1.50 s`) `[measured]`
   - **Cut boundaries:** `cut_before = 4023.019 s`, `cut_after = 4028.233 s` (shot length `5.214 s`, no internal cuts) `[measured]`
   - **Crop `x`:** `560` `[measured]`/`[observed]`
   - **What's on screen:** Wide shot of a lush emerald **oasis/water-garden** with mossy roots, lily pads, and calm green water reflecting the sky; 0 characters `[observed]`.
   - **Clearance:** Trailer max score `0.2591` (clear); `timeline.json` clear `[measured]`.

### Part B — Barren burning desert (Set's lot; Set alone in the desert)

1. **Desert Option 1 (Best — Set alone in burning desert): Medium shot of Set against blazing orange dunes**
   - **Film in–out:** `3478.48–3479.98 s` (`1.50 s`) `[measured]` *(ends cleanly before Set raises his hand at `3480.3 s`)*
   - **Cut boundaries:** `cut_before = 3478.392 s`, `cut_after = 3481.728 s` (shot length `3.336 s`, no internal cuts) `[measured]`
   - **Crop `x`:** `620` `[measured]`/`[observed]`
   - **What's on screen & who:** **Set alone**, bearded in dark armor, glaring across **blazing orange-red burning desert dunes** filling the entire background `[observed]`.
   - **Clearance:** Trailer max score `0.3965` (clear); `timeline.json` clear `[measured]`.

2. **Desert Option 2 (Best pair with Option 1 — Set alone, wider): Set standing before burning orange dunes**
   - **Film in–out:** `3515.60–3517.10 s` (`1.50 s`) `[measured]`
   - **Cut boundaries:** `cut_before = 3514.136 s`, `cut_after = 3519.933 s` (shot length `5.797 s`, no internal cuts) `[measured]`
   - **Crop `x`:** `620` `[measured]`/`[observed]`
   - **What's on screen & who:** **Set alone** in medium-wide framing in dark armor with **blazing orange-red desert dunes** behind him (`35.62 s` after Desert Option 1) `[observed]`.
   - **Clearance:** Trailer max score `0.3884` (clear); `timeline.json` clear `[measured]`.

3. **Desert Option 3 (Pure burning desert landscape, zero characters in crop): Blazing sun over dunes & pyramid**
   - **Film in–out:** `4582.60–4584.10 s` (`1.50 s`) `[measured]`
   - **Cut boundaries:** `cut_before = 4582.495 s`, `cut_after = 4586.749 s` (shot length `4.254 s`, no internal cuts) `[measured]`
   - **Crop `x`:** `560` `[measured]`/`[observed]`
   - **What's on screen:** Blazing red-orange sun sinking over **burning desert sand dunes** and a distant pyramid; `x=560` frames cleanly between the two edge silhouettes (`Bek` and `Zaya` sit outside `560..1360` except slight shoulder graze on far left) `[observed]`. *(Daylight alternative with 0 characters anywhere in frame: `3611.80–3613.30 s`, `[measured]` after `~3608.5–3611.0 s` sun-flare dissolve, `cut_after > 3616.0 s`, `x=560`, trailer max `0.3903` — barren wind-swept dunes & sand pyramid `[observed]`.)*
   - **Clearance:** Trailer max score `0.4280` (clear); `timeline.json` clear `[measured]`.

### Recommended 4-Shot Assembly for #3 (`5.93 s` total, 2 Nile + 2 Desert)

| Order | Role | Film in–out (s) `[measured]` | Dur (s) | Cut boundaries (s) `[measured]` | Crop `x` | What's on screen `[observed]` |
|---|---|---|---|---|---|---|
| 1 | Nile 1 | `127.50–129.00` | `1.50` | `126.460` .. `>145` *(trailer at `134.5`)* | `560` | Blue Nile River winding through lush green banks |
| 2 | Nile 2 | `3602.60–3604.05` | `1.45` | dissolve `~3600` .. dissolve `~3609` | `560` | Lush green palace palm & flower avenue |
| 3 | Desert 1 | `3478.48–3479.96` | `1.48` | `3478.392` .. `3481.728` | `620` | Set alone in blazing orange burning desert dunes |
| 4 | Desert 2 | `3515.60–3517.10` | `1.50` | `3514.136` .. `3519.933` | `620` | Set alone in burning dunes (wider angle; `+35.64 s` skip) |

*(Or swap Shot 4 for Desert Option 3 `4582.60–4584.10 s` at `x=560` if you want one Set-in-desert shot followed by a pure blazing-sun desert vista.)*
