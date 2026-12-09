# Voiceover & Music Listening Notes: The Intouchables (Long-Form)

**Checked by:** Gemini, 2026-12-09. **Channel:** Ra Movie Recaps (long-form). **Source task:** [GEMINI_VO_CHECK.md](GEMINI_VO_CHECK.md).

## Settings

- **TTS engine:** Fish `s2.1-pro-free` (`--engine fish`), `FISH_VOICE_ID = 45e8dcfa5c364f16af99cf8d823f5113`, `--speed 1.0 --temperature 0.9 --top-p 0.9`, per-segment synthesis with SHA-256 cache (`tts.py`).
- **Changes made:** None to engine, voice, or sampling settings. Added `spoken_text` phonetic cues to 13 segments in `media/vo/segments.json` (leaving every `text` field untouched) and re-synthesized only those 13 segments (`120` segments served from cache, `13` regenerated `[measured]`).

## Measurements (Post-Fix)

- **Segments:** 133 WAVs (`h01`–`cta`), 48 kHz mono 16-bit PCM `[measured]`.
- **Total speech:** `692.34 s` (`11:32.3`) `[measured]` (up `1.91 s` from initial `690.43 s` after re-synthesizing 13 segments).
- **Word count & overall rate:** `2,691` words, **`233.2 wpm`** overall `[measured]`.
- **Level & peaks:** RMS `-20.00 dBFS` across all 133 segments; max peak `-5.07 dBFS` (`e27`); `0` clipped samples (`>= 0.999`); `0` segments with high start/end edge amplitude (`> 0.25` in first/last 20 ms) `[measured]`.
- **Fastest 6 segments** `[measured]`: `f01` (`299.4 wpm`, `2.60 s`), `f03` (`290.1 wpm`, `5.17 s`), `n40` (`283.6 wpm`, `2.54 s`), `n43` (`283.0 wpm`, `4.03 s`), `n28` (`282.2 wpm`, `4.25 s`), `e14` (`276.8 wpm`, `4.99 s`).
- **Slowest 6 segments** `[measured]`: `l21` (`177.1 wpm`, `4.74 s`), `f10` (`179.7 wpm`, `6.01 s`), `f08` (`185.0 wpm`, `7.14 s`), `n22` (`186.8 wpm`, `5.14 s`), `h03` (`188.2 wpm`, `6.38 s`), `e20` (`188.8 wpm`, `5.09 s`).
- **Internal pauses (`>= 0.35 s` at `-38 dB`):** Only `f05` (`2.487–2.847 s`, `0.360 s`) `[measured]`, which lands naturally on the period between the two sentences `[observed]`.
- **Review MP3:** `media/vo/vo_review.mp3` rebuilt from all 133 final WAVs with `0.4 s` silence gaps (`5.69 MB`, 48 kHz mono 64 kbps MP3) `[measured]`.

## Fixes

Fish `s2.1-pro-free` consistently pronounced `Philippe` as `fee-LEEP` mid-sentence, but fell back to English `"Philip"` (`FIL-ip`) whenever `Philippe` was the very first word of a segment (11/11 sentence-initial occurrences) `[observed]`. It also anglicized `Eléonore` to 3-syllable `"Eleanor"` in `n23` and read `Ra` as `"Ray"` in `cta` `[observed]`.

| Segment | Issue (initial take) | `spoken_text` cue applied | Post-fix verification (in context) |
|---|---|---|---|
| `h04` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `h03`/`h05` `[observed]` |
| `h08` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `h07`/`h09` `[observed]` |
| `h16` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `h15`/`h17` `[observed]` |
| `n03` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `n02`/`n04` `[observed]` |
| `n12` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `n11`/`n13` `[observed]` |
| `n14` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `n13`/`n15` `[observed]` |
| `n23` | `Eléonore` collapsed to `"Eleanor"` (`ELL-uh-nor`) `[observed]` | `Eléonore` -> `Eh-lay-oh-nor` | `PASS` — smooth 4-syllable `eh-lay-oh-NOR`, matches `n22`/`n24` `[observed]` |
| `n33` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `n32`/`n34` `[observed]` |
| `l04` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `l03`/`l05` `[observed]` |
| `l13` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, matches `l12`/`l14` `[observed]` |
| `e13` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`); first `Fee-leep` retry read as `FEE-lop`, so cache entry `edbfe31dee0adbe54697590db4da71dc` was cleared and re-synthesized `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` (on 2nd take) — clean `fee-LEEP`, matches `e12`/`e14` `[observed]` |
| `f10` | Sentence-initial `Philippe` read as `"Philip"` (`FIL-ip`) `[observed]` | `Philippe ` -> `Fee-leep ` | `PASS` — clean `fee-LEEP`, years/numbers clean, matches `f09`/`f11` `[observed]` |
| `cta` | `Ra` read as `"Ray"` (`"Ray Movie Recaps"`) `[observed]` | `Ra Movie Recaps` -> `Rah Movie Recaps` | `PASS` — clean `RAH Movie Recaps`, matches `f11` `[observed]` |

## Listening Notes

### Overall VO Quality
- **Artifacts & text fidelity:** Across all 133 segments, zero clicks, pops, digital glitches, metallic distortion, cut-off breaths, or dropped/repeated/invented words were heard `[observed]`.
- **Delivery & consistency:** Consistent calm, confident long-form Movie Recaps storyteller delivery throughout — neither hyped nor whispery, with natural transitions across chunk boundaries `[observed]`.

### Watch-List Words & Extremes

| Item | Result | Notes |
|---|---|---|
| **Philippe** | `PASS` (after 11 fixes) | Consistently `fee-LEEP` across all mid-sentence occurrences and all 11 fixed sentence-initial segments (`h04`, `h08`, `h16`, `n03`, `n12`, `n14`, `n33`, `l04`, `l13`, `e13`, `f10`) `[observed]`. |
| **Driss** | `PASS` | Consistently `DREESS` (and `DREESS-iz` for `Driss's`) across every occurrence `[observed]`. |
| **Magalie** | `PASS` | `MAG-uh-lee` consistently in `h03`, `h07`, `e15` (slight English first-syllable stress, clean and consistent) `[observed]`. |
| **Yvonne** | `PASS` | `ee-VON` / `ih-VON` consistently in `h11`, `n03`, `n23`, `l09`, `l22`, `e24` `[observed]`. |
| **Elisa** | `PASS` | `uh-LEE-suh` / `eh-LEE-sah` consistently in `h22`, `l08`, `l12`, `l21` `[observed]`. |
| **Eléonore** | `PASS` (after `n23` fix) | Fixed `n23` (`eh-lay-oh-NOR`); `l02`, `l04`, `l20`, `l24`, `l25` (`EL-ee-uh-nor`, clean 4-syllable anglicized); `f06` (`eh-lay-uh-NOR`). All clear `[observed]`. |
| **Alice** | `PASS` | `AL-iss` consistently in `n30`, `n34`, `n39` `[observed]`. |
| **Mina / Adama / Bakary / Idriss / Frédérique** | `PASS` | `Mina` (`MEE-nuh` in `n42`, `e08`), `Adama` (`ah-DAH-mah` in `n44`, `n45`, `e07`, `e09`, `e13`, `e17`), `Bakary`/`Bakarys` (`bah-KAH-ree(s)` in `e11`), `Idriss` (`EE-driss` in `e11`), `Frédérique` (`freh-deh-REEK` in `e15`) `[observed]`. |
| **Real people (`f08`, `f09`)** | `PASS` | `Philippe Pozzo di Borgo` (`fee-LEEP POHT-soh dee BOR-goh`) and `Abdel Sellou` (`AHB-del seh-LOO`) both crisp and accurate `[observed]`. |
| **Art & music (`e22`, `e23`, `n07`, `e26`)** | `PASS` | `Dalí` (`dah-LEE`), `Goya` (`GOY-uh`), `Berlioz` (`BAIR-lee-ohz`), `Maserati` (`mah-zuh-RAH-tee`) all clean `[observed]`. |
| **Places** | `PASS` | `Paris` (`PAIR-iss`), `Senegal` (`SEN-uh-gawl`), `Algeria` (`al-JEER-ee-uh`), `Morocco` (`muh-RAH-koh`) all clean `[observed]`. |
| **Years (`f08`, `f10`)** | `PASS` | `"nineteen ninety-three"` (`f08`) and `"twenty twenty-three"` (`f10`) read cleanly as natural years `[observed]`. |
| **Fastest (`f01`, `f03`, `n40`, `n43`)** | `PASS` (`f03` minor note) | `f01` (`299.4 wpm`), `n40` (`283.6 wpm`), `n43` (`283.0 wpm`) are crisp and unslurred `[observed]`. `f03` (`290.1 wpm`) is intelligible and unclipped, though noticeably brisk right after `f02` (`193.1 wpm`) `[observed]`. |
| **Slowest (`l21`, `f08`, `n22`, `h03`)** | `PASS` | No awkward internal gaps or robotic dragging in any of the four; slower WPM reflects natural comma/appositive phrasing `[observed]`. |
| **CTA (`cta`)** | `PASS` (after fix) | Clear, calm, non-salesy delivery; `Ra` now pronounced `RAH` `[observed]`. |

### Minor Segment Notes (No Re-Synthesis Required)
- `l22`: Noticeable pace step-up from `l21` (`177.1` -> `243.0 wpm`), which works naturally as a scene/time transition `[observed]`.
- `e10` (`275.4 wpm`) and `e14` (`276.8 wpm`): Slightly brisk for explanatory/reflective beats, though intelligible and clean `[observed]`.
- `e27`: Slightly hotter peak (`-5.07 dBFS` vs `-7.9 dBFS` neighbors `[measured]`) with punchier emphasis on `"Boxed in"` / `"stroke"`, no clipping or distortion `[observed]`.
- `f03` (`290.1 wpm`): Slightly hurried across a 25-word sentence right after `f02` (`193.1 wpm`), still fully intelligible `[observed]`.

## Music (`media/bgm/warm_horizon.mp3`)

- **Beat, pulse, or rhythmic ticking:** The first `~20 s` are purely slow, warm ambient synth pads with no beat `[observed]`. Around **`~0:20–0:25`**, a **soft, muted downtempo pulse enters** — a gentle low-end kick/thump at ~1 beat per second (`~60 BPM`, explaining Claude's measured `1.0 s` periodicity / `0.20` autocorrelation) alongside a very light, soft shaker/percussive shimmer `[observed]`. It is not a harsh drumbeat, snappy snare, or distracting ticking, sitting gently behind warm chordal swells `[observed]`. *(Note for edit: brand §7 specifies a non-percussive bed; this muted 60 BPM pulse is very subtle, so confirm in the full mix or leave as-is per user's prompt B choice.)*
- **Melody:** No hummable lead melody or competing hook; only sustained synth pad chords with sparse, dreamy bell/chime harmonic accents `[observed]`.
- **Vocals:** None (no singing, humming, choir, or vocal-like formants) `[observed]`.
- **Swells, drops, and key stability:** Clean `~1 s` fade-in, smooth `~75–85 s` pullback dip, gradual `145–170 s` harmonic bloom, and smooth `~3 s` fade-out `[observed]`. Key/tonal center stays stable throughout `[observed]`.
- **Mood fit:** Strong fit for a warm comedy-drama under a calm narrator `[observed]`.
- **30 s VO + BGM mix check:** Tested `vo_review.mp3` (`0–30 s`, `-20.73 dBFS` RMS `[measured]`) mixed with `warm_horizon.mp3` (`10–40 s`, EQed `-4 dB` at `1.6 kHz` `Q=1.2`, gained `-21.44 dB` to sit `-22.0 dB` under VO `[measured]`). Narration stays crisp, clear, and completely dominant, and the bed sits cleanly as subtle texture including as the soft pulse enters in the last `10 s` `[observed]`.

## Suggestions (For Claude, Optional)

- **`n44`:** *"Then he **catches** his younger brother Adama, just released after being **caught** with illegal substances."* — Minor `"catches / caught"` repetition; `"runs into"` would read slightly smoother if ever revised `[observed]`.
- **`e13`:** *"a light admonition"* is read cleanly, though slightly bookish aloud (`"a gentle scolding"` or `"a light warning"` is more conversational if not intentionally echoing the film's phrasing) `[observed]`.
- **`f03`:** *"gives the name on a reservation"* sounds slightly stiff aloud and adds to the `290.1 wpm` pace, and `"by the sea"` repeats from `f01` (`"gives his name at the host stand"` or `"gives his name for a reservation"` would flow easier) `[observed]`.
