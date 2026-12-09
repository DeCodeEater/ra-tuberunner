# Cut Review: *The Thing* (2011) Short — Cut v1.1

- **Reviewed by:** Gemini, 2026-12-08
- **Channel / Project:** Ra Movie Recaps (Shorts) — `projects/shorts/the-thing/`
- **ChatCut project / timeline:** `"Never Trust Anyone With Perfect Teeth"` (`2ccbf925-c758-47f2-a7d4-c4e2312d4ae7`), timeline `"The Thing — cut v1 (measured VO)"` (`dad8d30f-5b31-442c-9741-db626e3b974d`, 1080x1080, 30 fps; V1 runs `f0–3500` / `116.67 s`, timeline extends to `f5025` / `167.5 s` due to A2 tail) `[measured]`.
- **How watched:** ChatCut Desktop MCP (`read_project`, `browse_assets`, `inspect_item`, `preview_timeline` for `timeline`, `sound`, `clip`, and `viewer` contact sheets) across three isolated subagents plus one 1280x536 crop-ruler audit sheet from the raw `.mkv` (`media/crop_audit/crop_audit_sheet.jpg`). Raw ChatCut `clip.mp4` previews (`15.94 MB` and `15.05 MB`) were transcoded to 480x480 20 fps `crf 30` proxies before viewing per AGENTS.md media rules.
- **Total media attached:**
  - Main thread: `0.38 MB` (`crop_audit_sheet.jpg`, 16 frames with 100-px x-rulers) `[measured]`.
  - Subagent 1 (Half 1, `f0–1800` / `0.00–60.00 s`): `1.50 MB` (`media/review_half1_proxy.mp4`) + `<1 MB` (22-frame ChatCut `viewerFrames` contact sheet) `[measured]`.
  - Subagent 2 (Half 2, `f1800–3500` / `60.00–116.67 s`): `2.06 MB` (`media/review_half2_proxy.mp4`) + `0.19 MB` (21-frame ChatCut `viewerFrames` contact sheet) `[measured]`.
  - Subagent 3 (BGM listening): `3.26 MB` (`media/bgm/Subzero Paranoia.mp3`) + `3.80 MB` (`media/bgm/Desert Signal Loop.mp3`) = `7.05 MB` `[measured]`.
  - **Combined across all isolated threads:** ~`11.4 MB` (zero raw 1080p MP4s or uncompressed WAVs attached; read-only throughout).

## Verdict

**Needs fixes — do not send to captions or final export yet.**

The story arc, VO pacing, opening hook (`v000`–`v001`), microscope/fillings explanation (`v006`–`v016`), and new helicopter roof dive (`v029`) are working well `[observed]`. However, the live ChatCut timeline has **one critical mix/BGM regression** (track A2 currently holds `Desert Signal Loop.mp3` louder than the narrator and clipping at `0.0 dBFS`, not `Subzero Paranoia.mp3`), **one confirmed continuity rewind** (`v060 -> v061`), **one wrong/broken mouth-test shot** (`v081`), **one stray 0.40 s blank blue-sky flash** (`v024` / `clip1`), **five severe square-crop cutoffs** (including the final 4-suspect shot `v099`), and **an out-of-order Juliette reveal** (`v052`–`v054`).

---

## Numbered Findings (Most Important First)

### 1. Track A2 has `Desert Signal Loop.mp3` clipping louder than the VO (not `Subzero Paranoia.mp3`) — CRITICAL
- **Shots / range:** Entire timeline, `0.00–167.50 s` (`f0–5025`), track A2 (`bfec9bc3e5`) and track A1 (`23b6e660c9`).
- **What's wrong:**
  - Contrary to `GEMINI_CUT_REVIEW.md`, track A2 currently contains **`Desert Signal Loop.mp3`** (`asset 58f5565bc9`, `gain=-5 dB` plus a frame-0 `decibelAdjustment: 13` keyframe, `durationFrames=5025`, zero ducking, zero fade-out, extending `50.83 s` past V1) instead of `Subzero Paranoia.mp3` `[measured]`. Meanwhile every clip on A1 has `gain=+9.8 dB` `[measured]`.
  - ChatCut's rendered mix over `f0–3500` measures **`-4.5 LUFS`, peak `0.0 dBFS`** (hard-clipped ceiling), with **A1 at `-10.5 dBFS RMS`** and **A2 at `-6.7 dBFS RMS`** (`-5.2 dBFS` across `60–112 s`) `[measured]`. From `22.0 s` to `112.0 s`, the music sits **+2 to +6 dB LOUDER than the narrator** `[measured]`, aggressively fighting the VO and burying `clip1`, `clip2`, and `clip4` `[observed]`.
  - Musically, `Desert Signal Loop.mp3` drops early at `22.3 s`, dips at `35.8–37.5 s` (anti-drop on the tentacles), never breaks down at `88.3 s`, and hard-cuts mid-chord at `116.67 s` (`end -13.2 dBFS`) `[measured][observed]`.
- **Suggested fix:** Restore **`Subzero Paranoia.mp3`** (`asset 1e71d52921`) on A2 using **Option (b) Variant B2** below (skipping `18.0 s` at `64.90 s -> 82.90 s`), trim A2 cleanly at `f3500` (`116.67 s`) with a short fade, reset A1/A2 gains so A2 sits **12–14 dB under A1** during narration (per `brand/short-form.md`), and remove the stray `decibelAdjustment: 13` keyframe and `50.83 s` tail.

### 2. `v024` (`clip1`, Griggs `"No, no, everything's fine."`): 0.40 s blank blue-sky flash + left-edge face cutoff — CRITICAL
- **Shot / time:** `v024`, `31.33–33.07 s` (`f940–992`, `src 2526.00–2527.73`, `crop x=600`).
- **What's wrong:**
  1. **Blank blue-sky flash:** The film hard-cuts at **`2527.316 s`** (`cuts.csv` `[measured]`) to a wide exterior helicopter shot where the helicopter sits at `x~360–570`. Because `v024` runs past that cut to `2527.73 s` with `crop x=600` (`600–1136`), frames `f980–991` (`32.67–33.07 s`, `0.40 s`) display **pure empty blue sky** right before cutting to Kate (`v025`) `[measured][observed]`.
  2. **Severe left-edge crop:** On Griggs (`src 2526.50`), his face sits at `x~560–760`. At `crop x=600`, his nose and mouth are sliced off against the left border while the right 60% of the frame is black cabin shadow `[observed]`.
- **Suggested fix:**
  - Move `v024` **`crop x = 400`** (`400–936`, dead-centering Griggs's face `560–760`) `[measured]`.
  - End `v024` picture at **`src 2527.30 s`** (`32.63 s` / `f979`) before the `2527.316 s` cut, and start `v025` (Kate watching the chopper come down, `src 2530.80`) early at `32.63 s` over the tail of `"...fine."` (or if keeping the exterior helicopter tail `2527.32–2527.73 s`, give it its own `crop x = 200` so the helicopter is actually in frame — cutting early to `v025` is cleaner and avoids a 0.40 s flash).

### 3. `v081` (Peder mouth test): wrong shot — shows Lars half-cropped, zero open mouth — CRITICAL
- **Shot / time:** `v081`, `95.40–96.43 s` (`f2862–2893`, `src 3674.65–3675.68`, `crop x=650`, under n30 `"she shone a flashlight into every mouth"`).
- **What's wrong:** `cuts.csv` has a hard cut at **`3675.922 s`** `[measured]`. Because `v081` runs `3674.65–3675.68 s` (before the cut), it sits entirely on the reverse shot of Kate and Lars — at `crop x=650`, it shows Lars's bearded face half-cropped on the left edge behind Kate's fur hood with **no open mouth anywhere in frame** `[measured][observed]`.
- **Suggested fix:** Move `v081` `sourceIn` past the `3675.922 s` cut to **`src 3676.00 s`** (verified on `crop_audit_sheet.jpg`: Peder's wide-open flashlight-lit mouth sits cleanly at `x~780–1050`), keeping **`crop x = 650`** (or `640`) `[measured][observed]`.

### 4. `v060 -> v061`: confirmed continuity rewind (plus black `v058` and 0.40 s glitch `v059`) — CRITICAL
- **Shots / time:** `v058`–`v061`, `72.93–76.07 s` (`f2188–2282`, under n23 `"Kate knocked a shelf onto it and ran"` and n24 `"A man poked his head into the hallway..."`).
- **What's wrong:**
  1. **Rewind (`v060 -> v061`):** `v060` (`74.33–74.83 s`, `src 2976.80`) shows Kate already running past Karl in the doorway, then `v061` (`74.83–76.07 s`, `src 2974.62`) jumps **2.18 s backwards in time** so Kate bursts out of the room a second time while Karl pokes his head out `[measured][observed]`. Unmistakable rewind.
  2. **Black/obscured shelf pull (`v058`):** ChatCut flagged `f2193–2195` and `f2207–2217` as black `[measured]`; the shot collapses into a black blob of Kate's jacket (`73.57–73.93 s`) and never clearly shows a shelf falling onto the creature `[observed]`.
  3. **Glitch flash (`v059`, `0.40 s`):** At `73.93–74.33 s` (`12 frames`), the diagonal metal rack + blurry red streak is too brief and obscured to parse — reads as a glitch frame (`unclear` action at `74.07 s`) `[observed]`.
- **Suggested fix:**
  - Trim `v058` (`src 2962.80`) so it ends before the black jacket blob (~`2963.50 s`, `0.70 s`), or replace `v058`–`v059` with Kate grabbing the rack (`2962.80–2963.50`) -> Kate vaulting/escaping (`2970.40–2971.30`, `WATCH.md` line 197, `OK`).
  - **Drop `v059` (`0.40 s` blur)** and put the hallway escape in strict chronological order: use `v061` (`src 2974.62–2976.20`, Kate bursting out while Karl pokes his head out) to bridge `"and ran"` into `"A man poked his head into the hallway"`, then cut directly to `v062` (`src 2981.10`, tentacles bursting through Karl's back — clean `4.9 s` forward skip). If a second hallway shot is needed, put `src 2974.62` *before* `src 2976.80` (respecting the skip rule via a cutaway or keeping just the one clean `2974.62–2976.20` shot).

### 5. `v099` (Ending hero shot — all four suspects): Colin sliced in half on the right border — HIGH
- **Shot / time:** `v099`, `115.10–116.67 s` (`f3453–3500`, `src 3847.00–3848.57`, `crop x=250`, under n38 `"And one of them wasn't human."`).
- **What's wrong:** At `crop x=250` (`250–786`), Colin (`x~750–830`) is sliced off the right border: at `115.83 s` (`f3475`) he is a headless shoulder/arm; at `116.50 s` (`f3495`) the border cuts vertically through his nose `[observed]`. On a line paying off `"four men"`, seeing 3 men plus a half-sliced 4th undercuts the button `[observed]`.
- **Suggested fix:** Measured on `crop_audit_sheet.jpg` (`3847.70` and `3848.40`), Sander's face sits at `x~265–370`, Edvard at `420–510`, Adam at `550–670`, and Colin's full head at `750–830` `[measured]`. Shift **`crop x = 295`** (or **`300`**, spanning `295–831`): Colin's entire head fits cleanly inside the right edge, Edvard and Adam stay centered, and Sander's eyes/nose/mouth remain fully inside the left edge (only the back of Sander's skull touches `x=295`) `[measured][observed]`.

### 6. Juliette reveal (`v052`–`v055`, `64.83–70.10 s`): near-black `clip2` + backwards visual progression in `v053 -> v054` — HIGH
- **Shots / time:** `v052` (`64.83–66.13 s`), `v053` (`66.13–67.63 s`), `v054` (`67.63–68.33 s`), `v055` (`68.33–70.10 s`).
- **What's wrong:**
  1. **`v052` (`clip2`, Kate `"You said there were five?"`):** ChatCut flagged `f1945–1983` (essentially the entire shot) as black `[measured]`. Dark hair/jacket swallows ~75% of the frame at `x=620`; Kate's mouth is hidden in shadow so lip-sync cannot be read `[observed]`.
  2. **`v053 -> v054 -> v055` reads as a backwards jump, not one build-up:** `v053` (`src 2947.00`) ALREADY shows out-of-focus Juliette in the background ripped open with a claw bursting out, and then `v054` (`src 2954.40–2955.10`, `0.70 s`, `crop x=360`) cuts **backwards visually** to pale intact skin just beginning to crease — AND `x=360` (`360–896`) slices off her entire screaming face (`x~820–1160`), making it read confusingly like someone lying horizontally on a table `[observed]`. Only `v055` (`68.33–70.10 s`, hero frontal split) rescues the beat `[observed]`.
- **Suggested fix:**
  - **`v052`:** Shift slightly right to **`crop x = 680`** to center Kate's lit profile (`x~820–1030`), and flag for a shadows/exposure lift in ChatCut/CapCut polish so her face reads on mobile `[observed]`.
  - **`v053 -> v054 -> v055`:** Two clean options:
    - *Option 1 (keep `v054`, fix timing & crop):* Start `v053` slightly earlier (`src 2946.40–2947.90`) so the claw bursts at the *end* of `v053`, and move **`v054` later to `src 2955.50–2956.40`** (when the sternum is visibly torn open into a bloody gash, verified on `v054b` at `2955.80`) with **`crop x = 520`** (`520–1056`, keeping BOTH the torn chest AND Juliette's screaming face in frame) `[measured][observed]`.
    - *Option 2 (simpler):* Drop `v054` and run `v053` (`2946.60–2948.40`, `1.80 s`, claw burst in BG on `"Behind her, bones started cracking"`) straight into `v055` (`2959.95–2961.90`, `1.95 s`, hero frontal torso split on `"and Juliette's chest split wide open"`). Visually punchier with zero orientation confusion.

### 7. Three more severe 1:1 square crop cutoffs (`v019`, `v021`, `v036`) — HIGH
- **`v019` (`25.97–27.23 s`, `f779–817`, `src 2484.30`, cur `x=317`):** Kate is at `x~150–440`; `cur x=317` slices straight through the middle of her face (at `f790` only hair/shoulder is on the left edge; waving arms are cropped off; 75% empty wooden wall on right) `[measured][observed]`.
  - **Fix:** **`crop x = 40`** (`40–576`, dead-centering Kate) `[measured]`.
- **`v021` (`28.07–29.00 s`, `f842–870`, `src 2514.00`, cur `x=372`):** Pilot Carter's head/sunglasses span `x~320–620`; `cur x=372` slices through his right lens/cheek while the right third is dark empty cockpit `[measured][observed]`.
  - **Fix:** **`crop x = 200`** (`200–736`, dead-centering Carter) `[measured]`.
- **`v036` (`46.87–47.60 s`, `f1406–1428`, `src 2751.20`, cur `x=372`):** Juliette sits at `x~380–620` and Karl at `x~880–1060`; `cur x=372` slices ~75% of Karl off the right border `[measured][observed]`.
  - **Fix:** Either **`crop x = 160`** (`160–696`, cleanly framing Peder + Juliette with zero sliced faces — cleanest option) OR **`crop x = 510`** (`510–1046`, framing Juliette's face + Karl together) `[measured]`.

### 8. `v085` (`clip4` start, `0.40 s`) + `v088` (Adam walks to wall, `0.60 s`) weaken the Adam sequence — MEDIUM
- **Shots / time:** `v085` (`99.50–99.90 s`, `f2985–2997`, `0.40 s`) and `v088` (`101.83–102.43 s`, `f3055–3073`, `0.60 s`).
- **What's wrong:**
  1. **`v085` (`clip4` `"So I'm gonna get killed because I floss?"`):** Right after Adam's open mouth (`v084`), `v085` cuts away to a `0.40 s` flash of Kate as Adam starts `"So I'm gonna..."`, then cuts back to Adam (`v086`) for `"...get killed because I floss?"`. Reads as an awkward speaker-off-screen flash (and Adam's dry delivery is currently buried under A2) `[observed]`.
  2. **`v088` (under n32 `"Kate sent him to the wall"`):** At `src 3755.50–3756.10` (`0.60 s`, `crop x=372`), the shot is centered on Kate in her parka while Adam is half-cropped on the right edge — it ends *before* Adam walks across the room (`crop_audit_sheet.jpg` `v088a` vs `v088b`) `[measured][observed]`.
- **Suggested fix:**
  - For `v085`: Start the Kate shot ~`0.40 s` earlier (e.g., trim `v084` end to `99.10 s` and begin Kate's reaction at `99.10 s` with `src 3712.30–3713.10`, `0.80 s`, so she's already reacting as Adam begins speaking and it no longer feels like a 0.40 s glitch flash, keeping exact lip-sync into `v086` at `99.90 s`).
  - For `v088`: Start later at **`src 3756.50`** (when Adam visibly crosses past Kate toward Lars's flamethrower on the left) with **`crop x = 280`** and give it ~`1.0 s` by trimming `v087` (Kate devastated) from `0.80 s` to `0.50 s` or borrowing `0.30 s` from `n32` start `[measured][observed]`.

### 9. Flash / weak / repetitive shots (`v037`, `v043–v046`, `v074`, `v089–v090`, `v002`, `v010`) — MEDIUM
- **`v037` (`47.60–48.03 s`, `0.43 s`, `f1428–1441`):** 13-frame static flash of Edvard looking down right before Kate (`v038`) and Edvard again (`v040`) `[measured][observed]`. **Fix:** Drop `v037` and distribute its `0.43 s` across `v035`–`v036` (or `v036` alone).
- **`v043 -> v044` (`54.83–57.33 s`) & `v046` (`58.40–59.63 s`):** Back-to-back medium/close-up shots of Juliette create a mild jump-cut (`v043 -> v044`) with muted lip movement on `v044`, and `v046` (static empty bathroom sinks, no person/rag) feels visually dead under `"had come out of the showers with a rag"` `[observed]`. **Fix:** Cut `v043` straight into a Kate-listening cutaway (e.g., `2897–2900` or `2910.4–2912.0` from `WATCH.md`) or merge `v043–v044` into one shot of Juliette (`src 2869.5`, `<2.0 s`), and swap `v046` for Colin in the dim hall zipping his bag (`2889.4–2891.0`, `WATCH.md` line 194, `OK`) or the spotless/bloody shower stall beat so the visual isn't an empty sink.
- **`v074` (`88.27–88.77 s`, `0.50 s`, `f2648–2663`):** Abrupt half-second dark jump from orange kitchen fire to snowy outdoor monster teeth (`3088.50`); too fast and dark to read as a charred corpse or motivate `"But who else had been copied?"` `[observed]`. **Fix:** Drop `v074` and start `v075` (Kate determined, `src 3601.70`) or a suspicious group-glance shot (e.g., `3609.4–3611.0` Kate `"another way to tell"` or wide mess-hall suspects) right on `"But who else had been copied?"` (`88.25 s`).
- **`v089 -> v090` (`102.43–105.17 s`):** Two nearly identical medium close-ups of Sander back-to-back feel slightly static/jump-cutty `[observed]`. **Fix:** Insert a quick `0.8 s` shot of Kate shouting `"Open your mouth!"` (`3777.5–3778.4`, `WATCH.md` line 213) or Kate framed between the two leveled flamethrowers (`3789.8–3791.2`) between them (or replace `v089` with Kate's demand -> `v090` Sander `"They're porcelain"`).
- **`v002` (`4.33–5.27 s`, `f130–158`, under n01 `"tore its way out"`):** Shows Olav staring wide-eyed (not actively screaming) right on the payoff verb `"tore its way out"`, slightly softening the hook's gore punch `[observed]`. **Fix (optional):** Let `v001` (creature rearing/chest starting to rip) run `+0.4 s` longer (to `4.73 s`, total `1.93 s`, still under 2.0 s) and tighten `v002` to `0.53 s` as a sharp reaction button.
- **`v010` (`14.80–15.90 s`, `f444–477`, `src 2359.10`, `crop x=372`):** Readable on mid-frame (`2359.60`), though at `f460` Olav is pushed toward the upper-left edge `[observed]`. **Fix (optional):** Shift slightly right to **`crop x = 440`** to center Olav + Griggs lifting him in the door.

---

## Checklist Verification Summary

### 1. Key Moments Check
- **Hook (`v000`–`v002`, `0–5.27 s`):** `v000` (`0–2.80 s`) and `v001` (`2.80–4.33 s`) hit immediately and read crisply in 1:1 `[observed]`. Minor polish on `v002` (see Finding #9).
- **The four fillings (`v010`–`v016`, `14.80–23.10 s`):** **Very strong.** `v012` (four fillings on floor, `17.73–18.97 s`), `v013`–`v014` (blood under curtain + shower), `v015` (Kate touching teeth), and `v016` (macro tissue fillings) are well-centered and land cleanly on their cue words `[observed]`.
- **Helicopter (`v020`–`v030`, `27.23–41.00 s`):** Aerial Kate (`v020`), Griggs calm (`v023`), Kate watching (`v025`), forehead crack (`v026`, subtle but clean), tentacle burst (`v027`), upside-down roll (`v028`), and ridge plunge (`v030`) all match narration `[observed]`. **New shot `v029` (`38.70–39.30 s`, `0.60 s`, chopper careening nose-down past station roof) works well** — clearly legible, not jarring, and cleanly bridges `v028 -> v030` on `"right over the camp"` (giving it `+0.2 s` from `v028` or `v030` would make the roof proximity land even cleaner) `[observed]`. Fix `v021` crop and `v024` sky flash + crop (Findings #2, #7).
- **Juliette's reveal (`v049`–`v055`, `61.27–70.10 s`):** `v049` and `v050` are dim but passable (`unclear` exact key count in drawer at `63.17 s` on small screens, acceptable with narration) `[observed]`. `v051` is clean. `v052` is flagged black and `v053 -> v054 -> v055` reads as a backwards jump rather than one build-up (Finding #6).
- **Flamethrower and kitchen (`v064`–`v073`, `77.90–88.27 s`):** Strong, visceral action stretch (`v066` assimilation over Karl and `v067` upside-down Juliette face are standouts) `[observed]`. Minor note: `v072` (`86.20–87.10 s`) is solid flame jet so sprinklers are `unclear` until faint spray appears in `v073` (`87.10–88.27 s`) `[observed]`.
- **Filling test (`v075`–`v093`, `88.77–108.83 s`):** Lars (`v078`), Jonas (`v082`), Adam (`v084`), Juliette callback (`v092`), and Colin (`v093`) all read clearly and punch well `[observed]`. Fix broken Peder shot `v081` (Finding #3), `v085`/`v088` (Finding #8), `v074` and `v089–v090` (Finding #9).
- **Ending (`v094`–`v099`, `108.83–116.67 s`):** Edvard's silent refusal (`v095`–`v097`) plays with genuine chills `[observed]`. `v098` shows Edvard + Adam staring offscreen (no flamethrowers visible in frame, acceptable setup) `[observed]`. Fix `v099` crop to `x=295` so all 4 suspects fit (Finding #5).

### 2. Film Lines Audit (`clip1`–`clip4`)
| Clip | Timeline (s) | Speaker on screen & sync? | Words clipped / bleed? | Visual / Mix issue |
|---|---|---|---|---|
| `clip1` (`v024`, Griggs `"No, no, everything's fine."`) | `31.33–33.08` | Synced while visible, but cuts to **blank blue sky** for final `0.40 s` (`32.67–33.07 s`) `[measured][observed]` | No clipped words; no bad bleed `[observed]` | Face half cut off left (`x=600` -> fix `x=400`); sounds thinner/roomy and stepped on by `-7/-8 dBFS` live A2 `[measured][observed]` |
| `clip2` (`v052`, Kate `"You said there were five?"`) | `64.83–66.13` | Profile barely visible; lips buried in shadow (flagged black `f1945–1983`) `[measured][observed]` | No clipped words / bleed `[observed]` | **Buried by `-5 to -7 dBFS` live A2**; under recommended `Subzero Paranoia` B2 splice, sits cleanly inside track's natural `-31.9 dBFS` drop-out `[measured][observed]` |
| `clip3` (`v068`–`v069`, Kate `"Burn it!"`) | `82.24–83.64` | **Cleanest of the four:** centered lip-sync on `v068` -> monster lunge + shriek on `v069` `[observed]` | No clipped words / bleed `[observed]` | Cuts through okay because she screams, still competes with `-5 dBFS` live A2 `[observed]` |
| `clip4` (`v085`–`v086`, Adam `"So I'm gonna get killed because I floss?"`) | `99.49–101.04` | Off-screen for first `0.40 s` (`v085` flashes Kate), synced on Adam in `v086` `[observed]` | No clipped words / bleed `[observed]` | **Severely buried by `-5 dBFS` live A2** (`"because I floss?"` hard to parse); awkward `0.40 s` `v085` flash `[measured][observed]` |

### 3. Verified Crop Fix Table (1280x536 source; 536-px square window, `x` in `0–744`)
| Shot | Timeline (s) | Source (s) | Current `x` | Suggested `x` | Reason `[measured][observed]` |
|---|---|---|---:|---:|---|
| `v019` | `25.97–27.23` | `2484.30` | `317` | **`40`** | Kate sits at `x~150–440`; `317` slices through her face |
| `v021` | `28.07–29.00` | `2514.00` | `372` | **`200`** | Carter sits at `x~320–620`; `372` slices his sunglasses/cheek |
| `v024` | `31.33–32.63` | `2526.00` | `600` | **`400`** | Griggs sits at `x~560–760`; `600` slices his nose/mouth on left border |
| `v036` | `46.87–47.60` | `2751.20` | `372` | **`160`** *(or `510`)* | `372` slices 75% of Karl off right; `160` frames Peder + Juliette cleanly (`510` frames Juliette face + Karl) |
| `v052` | `64.83–66.13` | `2937.40` | `620` | **`680`** | Centers Kate's profile (`x~820–1030`); also needs shadow/exposure lift |
| `v054` | `67.63–68.33` | `2955.50` *(moved)* | `360` | **`520`** | If kept: frames both torn sternum (`520–780`) AND screaming face (`820–1056`) |
| `v088` | `101.83–102.43` | `3756.50` *(moved)* | `372` | **`280`** | Tracks Adam walking past Kate toward Lars's flamethrower |
| `v099` | `115.10–116.67` | `3847.00` | `250` | **`295`** *(or `300`)* | Fits all 4 faces: Sander (`265–370`), Edvard (`420–510`), Adam (`550–670`), Colin (`750–830`) |
| `v010` *(opt)* | `14.80–15.90` | `2359.10` | `372` | **`440`** | Better centers Olav being lifted aboard |

### 4. The One Long Hold: `v000` (`0.00–2.80 s`)
- **Verdict: Keep it unsplit `[observed]`.** At `f0`, Griggs's face is *already* splitting open vertically, and across `2.80 s` it continuously rips and hinges wider into a toothed maw. It holds attention from frame 1 and never drags; splitting it would break the hook's single continuous shock motion `[observed]`.

---

## Music Recommendation & Mix Evaluation

### Recommendation: **Choose (b) on `Subzero Paranoia.mp3` — skip exactly `18.00 s` (6 bars at 80.0 BPM exact)**

1. **Swap back from `Desert Signal Loop.mp3` to `Subzero Paranoia.mp3` `[measured][observed]`.**
   - `Subzero Paranoia.mp3` (`-17.1 LUFS`, `80.0 BPM` exact, `-10.4 dB` vocal-mid pocket at `300–3000 Hz`, zero vocals) is icy, claustrophobic Arctic horror with massive low-end punch `[measured][observed]`.
   - `Desert Signal Loop.mp3` (`-18.9 LUFS`, `~85.8 BPM`, `-8.5 dB` vocal-mid pocket) feels like warm sci-fi espionage (*Dune*/*Sicario*), drops `13.5 s` early (`22.3 s`), dips during the helicopter tentacles (`35.8–37.5 s`), and delays its breakdown until `111.7 s` (`23.4 s` too late) — requiring a 5-segment edit to force sync `[measured][observed]`.
2. **Confirming Drop 1 and 60–84 s pulsing on `Subzero Paranoia.mp3`:**
   - **Drop 1 (`36.0 s`):** Pre-drop breath `35.3–35.9 s`, then a `+10.4 dB` downbeat slam at exact **`36.0 s`**, `0.2 s` after `"Tentacles burst out of its chest"` (`35.80 s`). **Confirms a clean, punchy hit** `[measured][observed]`.
   - **Pulsing stretch (`60–84 s`):** `60–71.9 s` strips to stark half-time booms every `3.0 s` with deep `-36.5` to `-46.8 dBFS` hollows (`64.6–65.1 s`, `68.0 s`, `71.0 s`) `[measured]`. Over `60–64.8 s` (storage-room lure), those sparse booms *build* dread cleanly without fighting narration `[observed]`. Left uncut over `66–71 s` (Juliette's chest split), however, the `-36.5 dBFS` dip at `68.0 s` and `-46.8 dBFS` silence at `71.0 s` actively deflate the climax reveal `[measured][observed]`.
3. **Why Option (b) — skipping `18.00 s` (6 bars) — is a 4-for-4 bullseye `[measured][observed]`:**
   - `Subzero Paranoia.mp3` actually **does have a real quiet paranoid breakdown** from `108.0–132.5 s` (preceded by Drop-out 2 at `106.8–107.9 s`, `-40.0 dBFS`), followed by a sparse cold tail with a single ominous low boom at `133.1 s` and a `-39 dBFS` void through `134.7 s` `[measured][observed]`.
   - Skipping exactly **`18.00 s` (6 bars, phase-locked, same key/tempo)** locks EVERY major story beat simultaneously:
     - **`36.0 s` (Drop 1):** Hits `+0.2 s` after `"Tentacles burst out of its chest"` (`35.80 s`) `[measured]`.
     - **`64.83–66.13 s` (`clip2`):** Sits inside the track's natural `-31.9 dBFS` pre-climax drop-out (`82.6–83.9 s`) `[measured]`.
     - **`66.00–66.13 s` (Climax Drop 2, track `84.0 s`):** Slams straight onto Juliette's chest split, roaring full-throttle through the chase and peaking (`-14.0 dBFS`) on the kitchen flamethrower kill (`84–87 s`) `[measured]`.
     - **`88.8–89.9 s` (Drop-out 2, track `106.8–107.9 s`, `-40.0 dBFS`):** Drops out directly on `"But who else had been copied?"` (`88.25–89.42 s`), launching the stripped-back paranoid heartbeat breakdown (`108.0–132.5 s`) across the entire teeth test (`90.0–114.5 s`), giving Adam's `"floss?"` line total clarity `[measured][observed]`.
     - **`114.5–116.67 s` (Tail doom boom, track `132.5–134.67 s`):** Drops to `-42.6 dBFS`, hits one final low boom at **`115.1 s`** on `"And one of them wasn't human."`, and decays cleanly into a `-39 dBFS` cold void through `116.67 s` (stopping `0.33 s` before the next boom at `135.0 s`, so even a 6-frame fade ends effortlessly) `[measured][observed]`.
4. **Exact splice timestamps (two choices — Variant B2 strongly recommended):**
   - **Variant B2 (RECOMMENDED — cleanest cut):**
     - Part 1: Timeline `0.00–64.90 s` = `Subzero Paranoia` `0.00–64.90 s` (cuts inside `-45.2 dBFS` true silence right as `clip2` starts at `64.83 s`) `[measured]`.
     - Part 2: Timeline `64.90–116.67 s` = `Subzero Paranoia` **`82.90–134.67 s`** (or `82.77–134.54 s` to put `84.0 s` at exact `66.13 s`), `50–100 ms` crossfade. Preserves the eerie `60–64.6 s` half-time suspense under the storage-room lure and hides the splice inside silence + Kate's line `[measured][observed]`.
   - **Variant B1 (if strictly cutting at the `59.0 s` drop-out):**
     - Part 1: Timeline `0.00–59.00 s` = `Subzero Paranoia` `0.00–59.00 s` (`-43.0 dBFS` vacuum) `[measured]`.
     - Part 2: Timeline `59.00–116.67 s` = `Subzero Paranoia` **`77.00–134.67 s`** (exact 6-bar / `18.00 s` jump into `-31.8 dBFS` dip). Same downstream beat lock from `64.6 s` onward, just swaps the creepy `60–64.6 s` hollow for the louder `77–82.5 s` stomp build `[measured][observed]`.

### Mix Answers (Claude's Intended Mix vs Live Timeline)
- **Voice on top?** **No** on the live timeline (`A2` `Desert Signal Loop` is +2 to +6 dB above A1 from `22–112 s`, mix `-4.5 LUFS` / `0.0 dBFS` peak `[measured]`). Must be fixed before export.
- **Claude's intended 13–14 dB under voice (after drop):** **Right on target.** `brand/short-form.md` specifies `12–14 dB` under voice while narrating, and `Subzero Paranoia` has a clean `-10.4 dB` vocal-mid pocket, so `13–14 dB` under voice will keep the narrator decisively on top without sounding thin `[measured][observed]`.
- **Film lines & ducking:** Do **NOT** blindly raise the bed `+6 dB` over `clip1` (Griggs) or `clip4` (Adam) — both are quiet, dry/roomy spoken lines that sound thinner than the close-mic VO and will get buried if the bed jumps `+6 dB` `[observed]`. Keep the bed ducked under `clip1` (`31.33–33.08 s`) and `clip4` (`99.49–101.04 s`) (under Option B2, `clip4` already sits in the quiet `108–132.5 s` breakdown, and `clip2` already sits in the natural `-31.9 dBFS` drop-out); only `clip3` (`82.24–83.64 s`, Kate screaming `"Burn it!"` + monster roar) can easily tolerate a louder bed `[observed]`.
- **Ending:** Currently hard-cuts mid-chord at `116.67 s` (`end -13.2 dBFS` `[measured]`). Under `Subzero Paranoia` Option B2 (`134.67 s`), it lands cleanly in a `-39 dBFS` decay void right after `"human."` (`116.35 s`) and finishes cleanly with a short fade `[measured][observed]`.

---

## Overall Pacing & Scroll-Away Stretches

1. **`45.0–60.0 s` (`v034`–`v047`) — Highest Half-1 scroll-away risk:** After the crisp spotless-shower reveal (`43–45 s`), the cut stalls into 15 seconds of dim indoor talking heads (mostly muted lips), including the `0.43 s` Edvard flash (`v037`), a `1.86 s` Kate stare (`v042`), back-to-back Juliette (`v043`–`v044`), and a dead empty sink (`v046`) `[observed]`. Fixing `v036`/`v037`/`v043`–`v046` and running `Subzero Paranoia`'s driving Drop 1 (`36–58.7 s`) underneath will carry this stretch cleanly.
2. **`64.8–68.3 s` (`v052`–`v054`):** Right at the biggest twist, the viewer hits a near-black profile (`v052`), an out-of-focus already-split monster (`v053`), and a backwards sideways sternum crop (`v054`) before `v055` finally clarifies it `[observed]`. Fixing `v052`–`v054` and landing `Subzero Paranoia`'s Climax Drop 2 at `66.0 s` will turn this from confusing into the peak hook of the video.
3. **`73.5–76.1 s` (`v058`–`v061`):** Black jacket blob -> `0.40 s` blurry glitch (`v059`) -> unmistakable rewind of Kate running past Karl (`v060 -> v061`) breaks immersion at peak action `[observed]`.
4. **`99.5–106.2 s` (`v085`–`v091`) — Highest Half-2 scroll-away risk:** Buried `"floss?"` line + `0.40 s` Kate flash (`v085`), Kate-centered `v088` that misses Adam walking to the wall, and `2.7 s` of repetitive talking-head Sander (`v089`–`v090`), all currently hammered by loud un-ducked music until the Juliette callback (`v092`, `106.3 s`) wakes the viewer back up `[observed]`. Dropping `Subzero Paranoia` into its quiet breakdown at `88.8 s` plus tightening `v085`/`v088`/`v089–v090` solves this stretch completely.
