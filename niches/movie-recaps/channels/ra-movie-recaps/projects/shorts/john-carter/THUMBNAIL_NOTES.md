# Thumbnail Selection & Visual Notes: John Carter (2012), Short

- **Author:** Gemini (Antigravity)
- **Date:** 2026-12-03
- **Channel / Format:** Ra Movie Recaps / Shorts (Yandou spec: `.agents/skills/movie-recaps-shorts/references/thumbnails.md`)
- **Source file:** `C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv`
- **Source stream `[measured]` (`ffprobe`):** `1920x800`, `24000/1001` fps (`23.976 fps`), `yuv420p`, duration `7921.66 s`
- **Output folder:** `niches/movie-recaps/channels/ra-movie-recaps/projects/shorts/john-carter/media/thumbnails/`
- **Tagging convention:** `[measured]` = computed from `ffprobe`, `ffmpeg` `showinfo` PTS, Whisper transcript JSON, or RGB/HSV pixel arrays of the final `1080x1080` PNGs; `[observed]` = visual inspection of the frames and contact sheets.

All 8 deliverables are raw, untouched frames cropped `800x800` at `(X, 0)` and scaled to `1080x1080` via Lanczos (`crop=800:800:X:0,scale=1080:1080:flags=lanczos`), with zero text, graphics, retouching, or grading. Because `ffmpeg -ss T -i` seeks to the first frame with `pts >= T`, passing `T = pts_time - 0.020` (half a frame at `23.976 fps`) deterministically extracts the exact intended frame (`MAD = 1.21–1.80` vs JPEG-compressed `showinfo` reference, compared to `6.84–77.26` for adjacent `prev`/`next` frames `[measured]`).

---

## Summary Table

| File | Slot & Role | Source `pts_time` `[measured]` | `MM:SS.mmm` `[measured]` | Approx Frame `[measured]` | Crop `X` `[measured]` | `R - B` `[measured]` | Mean Luma `[measured]` | `p5 / p95` Luma `[measured]` | Mean Sat `[measured]` | Paired Title |
|---|---|---|---|---|---|---|---|---|---|---|
| `A.png` | **A (Winner)** | `1580.6207 s` | `26:20.621` | `37897` | `540` | `+44.3` | `186.2` | `88 / 206` | `0.238` | *Earth Made Him Normal. Mars Made Him a God.* |
| `A_alt1.png` | A (Runner-up 1) | `1318.7758 s` | `21:58.776` | `31619` | `400` | `+32.4` | `156.3` | `89 / 194` | `0.209` | *Earth Made Him Normal. Mars Made Him a God.* |
| `A_alt2.png` | A (Runner-up 2) | `1579.4946 s` | `26:19.495` | `37870` | `680` | `+45.2` | `179.1` | `53 / 210` | `0.255` | *Earth Made Him Normal. Mars Made Him a God.* |
| `A_alt3.png` | A (Runner-up 3) | `1432.8898 s` | `23:52.890` | `34355` | `520` | `+33.2` | `198.2` | `53 / 223` | `0.183` | *Earth Made Him Normal. Mars Made Him a God.* |
| `B.png` | **B (Winner)** | `1428.5938 s` | `23:48.594` | `34252` | `820` | `+47.0` | `62.4` | `18 / 122` | `0.581` | *He Woke Up on the Wrong Planet* |
| `B_alt1.png` | B (Runner-up 1) | `1441.9822 s` | `24:01.982` | `34573` | `680` | `+55.3` | `84.4` | `28 / 148` | `0.540` | *He Woke Up on the Wrong Planet* |
| `B_alt2.png` | B (Runner-up 2) | `1244.9520 s` | `20:44.952` | `29849` | `700` | `+72.1` | `102.2` | `25 / 175` | `0.551` | *He Woke Up on the Wrong Planet* |
| `B_alt3.png` | B (Runner-up 3) | `1418.2919 s` | `23:38.292` | `34005` | `500` | `+47.7` | `61.3` | `20 / 122` | `0.591` | *He Woke Up on the Wrong Planet* |

Yandou corpus benchmarks (`thumbnails.md` `[measured]`): active-area `R - B` median `+51`, mean luma `112`, `p5 / p95` luma `27–67 / 171–236`, mean saturation `0.35`.

---

## Slot A: Glowing Spectacle

**Paired title:** *Earth Made Him Normal. Mars Made Him a God.*

### Winner: `A.png`

- **Exact timestamp & crop:** `1580.6207 s` (`26:20.621`, approx frame `37897`) `[measured]`; `X = 540` (`crop=800:800:540:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1580.601 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:540:0,scale=1080:1080:flags=lanczos" A.png
  ```
- **What is in the frame, expression/pose, eye-line:** Full-body silhouette of John Carter suspended high in the Martian sky mid-leap during Tars Tarkas's `"Jump!"` test `[observed]`. His right arm is thrust nearly vertical toward the top of the frame, his left arm extends forward, his knees are bent in an active mid-air stride, and his head is turned slightly down/left toward the ground far below `[observed]`.
- **Warm/cool check:** Warm `[measured]` (`R - B = +44.3`, `mean R/G/B = 200.0/186.1/155.7`, mean luma `186.2`, `p5/p95 = 88/206`, mean sat `0.238`). Close to Yandou's `+51` warmth median with high background brightness (`luma 186.2`) that gives strong figure-to-sky contrast.
- **Why it beats the alternatives:** It pairs a sharp, unmistakable "flying hero" silhouette inside the target `1415–1600 s` window (`~55%` into the Short) with warm sunlit clouds (`R - B = +44.3`) and clean edge margins, reading instantly at mobile thumbnail size without the motion blur that degrades the `1432.51 s` launch frames `[observed]`.
- **Trailer-shot assessment:** Possibly a trailer shot `[observed]` (cannot be confirmed because Gate 0.3 trailer inventory was skipped; as noted in `SCRIPT_NOTES.md`, the `1578–1580 s` sky leap is a likely trailer beat, which is permitted for a thumbnail).

### Runner-up 1: `A_alt1.png`

- **Exact timestamp & crop:** `1318.7758 s` (`21:58.776`, approx frame `31619`) `[measured]`; `X = 400` (`crop=800:800:400:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1318.756 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:400:0,scale=1080:1080:flags=lanczos" A_alt1.png
  ```
- **What is in the frame, expression/pose, eye-line:** John mid-leap high above the Martian salt-flat and mountain horizon, arms spread wide, legs apart, looking slightly upward/right `[observed]`. Unlike the sky-only shots, the golden desert floor and distant ridges sit clearly at the bottom of the `1:1` frame, directly showing how high he is off the ground `[observed]`.
- **Warm/cool check:** Moderately warm `[measured]` (`R - B = +32.4`, mean luma `156.3`, `p5/p95 = 89/194`, mean sat `0.209`). The golden ground at the bottom is warm, while the upper sky cools toward dusty grey-teal.
- **Why it placed #2:** Sharpest full-body frame that actually includes the desert floor below John (`[observed]`), ranked behind `A.png` only because the upper sky is noticeably cooler (`R - B = +32.4` vs `+44.3`) and the shot occurs early in the Short (`~14%`, Escalation 1) rather than near the `~35%` sweet spot.
- **Trailer-shot assessment:** Unlikely to be a primary trailer money shot `[observed]` (early salt-flat leap sequence; unverified because G0.3 was skipped).

### Runner-up 2: `A_alt2.png`

- **Exact timestamp & crop:** `1579.4946 s` (`26:19.495`, approx frame `37870`) `[measured]`; `X = 680` (`crop=800:800:680:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1579.475 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:680:0,scale=1080:1080:flags=lanczos" A_alt2.png
  ```
- **What is in the frame, expression/pose, eye-line:** Earlier in the same `1579–1581 s` jump; John is angled diagonally up toward the upper-left corner with his right arm reaching up and out, while the dark canyon rock crest appears in the lower-right corner `[observed]`. Eye-line aims up/left in the direction of travel `[observed]`.
- **Warm/cool check:** Warm `[measured]` (`R - B = +45.2`, mean luma `179.1`, `p5/p95 = 53/210`, mean sat `0.255`). Slightly higher warmth and contrast than `A.png` due to the dark rock corner.
- **Why it placed #3:** Offers strong diagonal motion and a rock anchor at bottom-right, but his outstretched hand sits close to the upper crop edge (`Y = 0`) and his legs show slightly more motion blur than `A.png` `[observed]`.
- **Trailer-shot assessment:** Likely trailer shot `[observed]` (same `1578–1580 s` leap sequence; G0.3 skipped).

### Runner-up 3: `A_alt3.png`

- **Exact timestamp & crop:** `1432.8898 s` (`23:52.890`, approx frame `34355`) `[measured]`; `X = 520` (`crop=800:800:520:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1432.870 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:520:0,scale=1080:1080:flags=lanczos" A_alt3.png
  ```
- **What is in the frame, expression/pose, eye-line:** Large, dynamic mid-air pose from the first canyon leap (`~25%` into the Short, Escalation 3): John fills the center of the frame with legs split wide, fingers splayed, and open-mouthed surprise visible between his raised arms `[observed]`.
- **Warm/cool check:** Moderately warm `[measured]` (`R - B = +33.2`, mean luma `198.2`, `p5/p95 = 53/223`, mean sat `0.183`).
- **Why it placed #4:** Largest subject scale in the `1415–1600 s` window, but ranked behind `A.png` and `A_alt2.png` because the boots and upper arm have visible motion blur, the sky is paler (`sat = 0.183`), and there is no landscape context `[observed]`. (Note: the slightly earlier front-facing launch frames at `1432.51–1432.56 s` were rejected due to heavy vertical motion blur on John's face `[observed]`.)
- **Trailer-shot assessment:** Likely trailer shot `[observed]` (first big canyon leap; G0.3 skipped).

---

## Slot B: Shocked Close-Up

**Paired title:** *He Woke Up on the Wrong Planet*

### Winner: `B.png`

- **Exact timestamp & crop:** `1428.5938 s` (`23:48.594`, approx frame `34252`) `[measured]`; `X = 820` (`crop=800:800:820:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1428.574 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:820:0,scale=1080:1080:flags=lanczos" B.png
  ```
- **What is in the frame, expression/pose, eye-line:** Tight chest-up close-up of John against sunlit Martian canyon rocks right as the four-armed Thark riders charge across the salt flat `[observed]`. Furrowed brows, open mouth showing teeth, tense alarm, both eyes visible and sharp, with eye-line directed slightly off-camera left/forward toward the unseen charging riders `[observed]`.
- **Warm/cool check:** Warm `[measured]` (`R - B = +47.0`, mean luma `62.4`, `p5/p95 = 18/122`, mean sat `0.581`). `R - B` sits right next to Yandou's `+51` median; shadows are deep ochre-brown with natural shallow depth of field isolating John's lit face `[observed]`.
- **Why it beats the alternatives:** It combines the tightest, most readable close-up face scale inside the `1415–1600 s` window (`~25%` into the Short) with both eyes clearly open, an active off-camera threat eye-line, and zero motion blur `[observed]`.
- **Trailer-shot assessment:** Unlikely to be a prominent trailer shot `[observed]` (short reaction cut during the rider charge; G0.3 skipped).

### Runner-up 1: `B_alt1.png`

- **Exact timestamp & crop:** `1441.9822 s` (`24:01.982`, approx frame `34573`) `[measured]`; `X = 680` (`crop=800:800:680:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1441.962 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:680:0,scale=1080:1080:flags=lanczos" B_alt1.png
  ```
- **What is in the frame, expression/pose, eye-line:** Waist-up medium close-up of John crouched against the canyon rocks just before Tars Tarkas's rifle blast hits beside him `[observed]`. Mouth wide open in alarm, brows tense, right arm draped over his raised knee, eye-line aimed slightly off-camera right/forward toward Tars `[observed]`.
- **Warm/cool check:** Warm `[measured]` (`R - B = +55.3`, mean luma `84.4`, `p5/p95 = 28/148`, mean sat `0.540`). Very close to Yandou's `+51` warmth and `p5` shadow floor.
- **Why it placed #2:** Slightly warmer and brighter overall than `B.png` with strong body-language tension, ranked #2 only because the wider waist-up framing makes John's face smaller at thumbnail scale than `B.png` `[observed]`.
- **Trailer-shot assessment:** Unlikely to be a trailer shot `[observed]` (mid-scene reaction; G0.3 skipped).

### Runner-up 2: `B_alt2.png`

- **Exact timestamp & crop:** `1244.9520 s` (`20:44.952`, approx frame `29849`) `[measured]`; `X = 700` (`crop=800:800:700:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1244.932 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:700:0,scale=1080:1080:flags=lanczos" B_alt2.png
  ```
- **What is in the frame, expression/pose, eye-line:** Tight shoulder-up close-up right after John wakes up in the Martian desert (`~5%` into the Short, Rule beat) `[observed]`. Mouth open in bewilderment, zero hair blocking either eye, clear sunlit skin highlights, and a classic Yandou-style off-camera eye-line to frame-left across the alien landscape `[observed]`.
- **Warm/cool check:** Very warm `[measured]` (`R - B = +72.1`, mean luma `102.2`, `p5/p95 = 25/175`, mean sat `0.551`). Closest overall match to Yandou's luma (`112`) and `p5/p95` contrast (`27–67 / 171–236`) across all 8 picks.
- **Why it placed #3:** Visually one of the strongest close-ups and literally matches *"He Woke Up on the Wrong Planet"*, placed behind `B.png` and `B_alt1.png` because `1244.95 s` sits at `~5%` of the Short rather than the `1415–1600 s` (`~35%`) target window and the crown of John's hair touches the top edge (`Y = 0`) `[observed]`. (Worth considering as primary if Claude prefers golden-desert warmth over the `~35%` placement rule.)
- **Trailer-shot assessment:** Unlikely to be a trailer shot `[observed]` (early waking-up reaction; G0.3 skipped).

### Runner-up 3: `B_alt3.png`

- **Exact timestamp & crop:** `1418.2919 s` (`23:38.292`, approx frame `34005`) `[measured]`; `X = 500` (`crop=800:800:500:0`) `[measured]`.
- **Reproducible command:**
  ```bash
  ffmpeg -ss 1418.272 -i "C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv" -frames:v 1 -vf "crop=800:800:500:0,scale=1080:1080:flags=lanczos" B_alt3.png
  ```
- **What is in the frame, expression/pose, eye-line:** Extreme close-up of John peering over a rock ledge right after a Thark egg cracks open and a green hatchling crawls out `[observed]`. Mouth open in shock/confusion, sharp texture on face and beard, eye-line directed slightly forward/left toward the hatchling `[observed]`.
- **Warm/cool check:** Warm `[measured]` (`R - B = +47.7`, mean luma `61.3`, `p5/p95 = 20/122`, mean sat `0.591`).
- **Why it placed #4:** Tightest face-filling frame of the set (`[observed]`), ranked #4 because windblown hair crosses his right eye and he is squinting slightly rather than wide-eyed `[observed]`.
- **Trailer-shot assessment:** Unlikely to be a trailer shot `[observed]` (reaction to hatchling; G0.3 skipped).

---

## Dark Fight Breakdown (2400–2445 s)

**Method:** Inspected brightened frames (`eq=brightness=0.22:contrast=1.55:gamma=2.0`) at `2 fps` across `2400–2445 s`, `4 fps` across `2410–2434 s`, and `24 fps` across `2425.2–2427.4 s`, cross-referenced with `media/transcript_2285_2460.json`.

### What actually happens (who attacks whom, and what John hits)

1. **Woola attacks/enters the camp, and the Tharks attack Woola (`2404.5–2422.5 s`):** John is up on an elevated stone temple doorway/ledge (`2403.5–2407.0 s`) when **Woola** (the fast ten-legged Martian calot / dog-like creature) sprints up the torchlit stone ramp into the Thark assembly (`2404.5–2406.0 s`) and charges straight into the crowd, snapping at the warriors (`2413.7–2416.0 s`) `[observed]`. A group of Thark warriors surround Woola and **strike and jab Woola with weapons/poles** (`2416.2–2422.5 s`) `[observed]`.
2. **John intervenes (`2420.7–2425.8 s`):** Watching from the upper doorway, John shouts `"Stop it!"` (`2420.74–2423.54 s` `[measured]` transcript; mouth open shouting at `2422.75–2423.25 s` `[observed]`), then **leaps down from the balcony** into the middle of the warriors (`2423.75–2424.00 s` `[observed]`) and steps in front of Woola (`2425.46–2425.84 s` `[observed]`).
3. **The one-blow kill (`2426.01–2427.38 s`):** Facing a giant four-armed Thark warrior directly on his left, John winds up his **left fist** (`2426.01–2426.13 s`) and delivers **one bare-handed left punch** squarely into the Thark warrior's chest/midsection (`2426.215–2426.257 s`) `[observed]`. The blow launches the giant warrior backward off his feet across the stone floor (`2426.26–2426.72 s`), where he crashes onto his back and lies motionless (`2426.93–2427.38 s`) `[observed]`.
4. **Aftermath (`2429.0–2444.5 s`):** Tars Tarkas stares in shock (`2429.0–2431.75 s`, `2434.0–2436.0 s`) and says `"You killed him with one blow."` (`2433.10–2435.36 s` `[measured]`). John looks down at the dead warrior and then back at Tars (`2432.0–2441.8 s`), realizing `"I... wait. I understood you."` (`2437.58–2441.82 s` `[measured]`). More Thark warriors rush forward around `2442.5–2443.5 s` `[observed]`.

### Timestamped beat table

| Source window (s) | Action `[observed]` / Dialogue `[measured]` |
|---|---|
| `2400.0–2404.0` | John leaps across the dark hall up onto a high temple doorway ledge `[observed]`. |
| `2404.5–2408.5` | Woola streaks up the torchlit stone ramp into the camp; Thark warriors turn and rush toward the commotion `[observed]`. |
| `2409.0–2413.0` | John watches from the upper doorway; Tal Hajus sits/stands among the Thark leaders below `[observed]`. |
| `2413.7–2416.0` | Woola lunges into the Thark crowd with jaws wide `[observed]`. |
| `2416.2–2422.5` | Several Thark warriors mob Woola, striking and jabbing down at the creature with long weapons `[observed]`. |
| `2420.74–2423.54` | John shouts `"Stop it!"` (`[measured]` transcript) from the upper stone doorway (`2422.75–2423.25 s` `[observed]`). |
| `2423.75–2424.00` | John leaps down from the high ledge straight into the crowd `[observed]`. |
| `2425.25–2425.84` | John lands beside Woola and squares up to the nearest four-armed Thark warrior `[observed]`. |
| `2426.01–2426.34` | John pulls back his left arm and lands **one bare-fist left punch** into the Thark warrior's torso (`2426.215–2426.257 s`), blasting him backward across the floor `[observed]`. |
| `2426.75–2427.38` | The struck Thark warrior crashes onto his back and does not get up `[observed]`. |
| `2429.0–2436.0` | Tars Tarkas looks at John and says `"You killed him with one blow."` (`2433.10–2435.36 s` `[measured]`). |
| `2437.58–2441.82` | John stares back and whispers `"I... wait. I understood you."` (`[measured]`). |

**Note for Claude's script (`SCRIPT_NOTES.md`):** The current wording (`"Later that night, a fight broke out, and John hit one of the giant warriors just once. The warrior dropped and never got up."`) is factually accurate `[observed]`. Specifically, John jumps down to stop the Tharks from beating Woola and hits one four-armed warrior in the chest with a single bare-fist left punch (no weapon).
