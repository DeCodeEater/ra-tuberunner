# V3 Script & Edit Plan Brief (Handoff to Claude Opus)

This brief is the verified Phase 1 specification for expanding *Edge of Tomorrow* (2014) into a **25–30 minute** action-forward recap on branch `feat/eot-v3-extended-recap`.

Read [BRIEF.md](BRIEF.md), [MEDIA_NOTES.md](MEDIA_NOTES.md), [EDIT_PLAN.md](EDIT_PLAN.md), and [SCRIPT.md](SCRIPT.md) alongside this file. All timestamps below were visually verified from extracted Blu-ray contact sheets and `media/transcript.json`.

---

## 1. Hard Constraints & User Directives

1. **Runtime Budget (Point 13)**: Final video must be **25:00 to 30:00 strictly** (`1500s–1800s`), **never over 30:00**. Target **26:30–28:00** (`1590s–1680s`) so Fish Audio TTS variance stays safely under `30:00`.
2. **Empirical TTS Pacing Math (from v2)**:
   - In v2 (`timeline.json`), **1,002 narration words** synthesized via Fish Audio (`s2.1-pro-free`) measured **271.7s** (`~221 wpm` / `~3.69 words/sec`).
   - Do **not** estimate TTS at 150 wpm—use **~215–220 wpm** (`~3.6 words/sec`) plus `~0.25s` inter-clip breathing pad when budgeting v3 runtime.
   - **Recommended v3 Balance**:
     - **Original-audio dialogue + un-narrated action/Mimic clips (`audio: keep`)**: `~15–17 min` (`900s–1020s`).
     - **Narrator voiceover (`NARR`)**: `~10–12 min` (`600s–720s`) = **`~2,150–2,550 words`**.
     - Total target: **`~1,600–1,680s` (`26.7–28.0 min`)**.
3. **No Subtitles On Screen Yet**: Keep on-screen subtitles disabled/empty (`subtitles: []` / no burned-in subtitles). Do not add subtitle cues or styling to the script/timeline yet.
4. **Audio Policy (from `fix/eot-restore-original-audio`)**: Keep original movie audio (`audio: keep`) on all clips (with narration-only ducking during `NARR` blocks and zero external BGM). Action-only un-narrated clips (`[ACTION]` or `[ORIG]` clips without heavy speech) carry full original sound effects and score.
5. **No Emojis**: Never use emoji anywhere in script, edit plan, comments, or commits.
6. **Point 6 (Visual-to-Narration Alignment)**: Every `[NARR]` sentence/clause must describe concrete, visible on-screen beats within a tight, verified source window so Phase 4 can match every shot 1:1. Avoid abstract summaries when real on-screen steps exist.

---

## 2. Hook & Section 1 Anchor (Point 1)

- **User Directive**:
  - Replace the entire v2 Opening Hook (`n01`, `o01`, `n03` — PR/TV Cage and beach safety panic) — the user rejected everything before `"Five years ago, an alien meteor..."`.
  - **First 30 seconds = pure, relentless action** (no PR/TV Cage setup in the hook).
  - **First 7 seconds = pure original movie audio (`audio: keep`) with ZERO narration** — intense Cage/Mimic combat similar to **`52:17` (`3137s`)**.
  - After the first 7 seconds, play ~20–23 seconds of intense action narration + combat/Mimic clips ending cleanly right before Section 1 starts.
  - **Anchor at 0:30**: Start Section 1 with `"Five years ago, an alien meteor hit Germany..."` (keep everything from that line onward structurally intact in chronological order, while expanding and fixing the body per Points 2–13).

### Verified Hook Action Footage (`~52:17` and Beach Action)
- **Primary 7-second cold open (`52:15 -> 52:22`)**: `[3135.00 -> 3142.00]` (`7.0s`, `audio: keep`, NO narration).
  - Visually verified (`v3_sub1_hook_5217.jpg` tiles 1–3): Cage in full Exosuit firing dual shoulder/wrist guns across a burning, explosion-lit French beach beside Rita as tracer rounds and Mimic fire erupt around them.
  - Dialogue inside `[3138.88 -> 3145.44]`: Cage shouts `"Hold on! Now, remember: Across the trench, 12:00! Then look to your right!"` over thunderous gunfire and blasts. (Cutting `[3135.00 -> 3142.00]` or `[3134.50 -> 3141.50]` gives an intense 7s action burst; extending action shots right after `[3142.00 -> 3152.00]` keeps Rita leaping past explosions and Mimic tendrils whipping at Cage `[3150.75]`.)
- **Additional Hook Action Pools (~23s remaining in Hook)**:
  - `[3142.50 -> 3171.00]`: Rita sprinting through fireballs (`3145.75s`), Mimic tentacles striking behind Cage (`3150.75s`), artillery shattering the trench (`3165.75s`).
  - `[3446.50 -> 3464.00]`: Cage airborne in his Exosuit firing downward at Mimics (`3446.5s`), Mimic exploding in mid-air (`3451.2s`), Rita firing on the run (`3456.4s`).
  - `[1445.00 -> 1495.00]` (optional brief death-flash tease only if kept mysterious, or save Blue Alpha for Section 3 so it isn't spoiled—better to keep the hook focused on relentless beach/Mimic warfare `[3135 -> 3171]` + `[3446 -> 3464]` + `[4355 -> 4405]` and end with the suspense question!).
- **Isolation Rule**: Any exact sub-clip used in the 30s Hook must NOT be duplicated identically in Sections 6–8 (use adjacent/different timestamps in the body).

---

## 3. Verified Fixes & Scene Timestamps (Points 2–12)

Use these exact visually verified timestamps and facts when writing `SCRIPT.md` and `EDIT_PLAN.md`:

| Point | Scene / Issue | Verified Timestamps (Seconds / `HH:MM:SS`) | Verified Visual & Audio Facts |
|---|---|---|---|
| **Pt 2** | Brigham arrest -> running -> taser knockout -> waking up | `472.04 -> 476.15` (`00:07:52 -> 00:07:56`)<br>`478.20 -> 486.50` (`00:07:58 -> 00:08:06`)<br>`487.00 -> 504.00` (`00:08:07 -> 00:08:24`) | Brigham orders `"Arrest this man."` -> MPs move in -> Cage bolts down the Whitehall corridor (`478.2 -> 485.0`) -> MP raises a yellow/black taser (`485.67 -> 486.33`) and drops him -> Cage lies unconscious in handcuffs on gray duffel bags (`487.0 -> 495.7`) before blinking awake at Heathrow (`497.8 -> 504.0`). Narrate the chase, tasing, knockout, and waking up in sequence. |
| **Pt 3** | `"enemy fire ripped the ship open..."` | `1132.00 -> 1152.00` (`00:18:52 -> 00:19:12`)<br>`1152.00 -> 1185.00` (`00:19:12 -> 00:19:45`) | v2 skipped the explosion! At `1133.4 -> 1142.5`, flak tears the dropship wing/hull open in flames; Farell yells `"Cage! Drop or die!"` (`1146.3 -> 1148.4`); `1156.2 -> 1179.0` shows Cage tumbling through the sky amidst burning dropship wreckage and falling troops before hitting the beach (`1183.6`). |
| **Pt 4** | `"soldiers fall all around him"` | `1165.00 -> 1179.00` & `1232.00 -> 1262.00` & `1294.00 -> 1305.00` & `1328.00 -> 1338.00` | Use shots where crashing dropships, explosions, and Mimics physically drop/scatter Exosuit soldiers all around Cage (`1233 -> 1255`, `1295 -> 1303`, `1329 -> 1338`) rather than static close-ups of Cage's face. |
| **Pt 5** | Blue Alpha Mimic encounter (beat-by-beat, NOT abstract) | `1431.70 -> 1495.00` (`00:23:51 -> 00:24:55`) | Break this into explicit step-by-step beats:<br>1. `1431.7 -> 1455.5`: Cage blasts a Drone (`"Ha-ha!"`), gets thrown into a crater.<br>2. `1458.9 -> 1463.0`: A larger, glowing-blue Alpha Mimic stalks into the crater toward him.<br>3. `1464.8 -> 1468.1`: Cage aims and pulls the trigger—nothing fires; his rifle screen flashes `"Reload"` (out of bullets).<br>4. `1469.1 -> 1473.5`: Scanning the dirt beside a dead soldier's helmet, Cage spots a Claymore mine (`"FRONT TOWARD ENEMY"`).<br>5. `1475.9 -> 1480.5`: The blue Alpha turns, spots Cage, and lunges right at him.<br>6. `1482.7 -> 1485.0`: Cage triggers the Claymore point-blank, blowing the Alpha apart.<br>7. `1486.1 -> 1495.0`: Glowing blue Alpha blood pours over Cage's face, burning/dissolving him as he screams and dies. |
| **Pt 7** | Finding Rita inside the wrecked ship | `2016.25 -> 2044.00` (`00:33:36 -> 00:34:04`)<br>`2057.70 -> 2071.95` (`00:34:17 -> 00:34:31`) | At `2016.25 -> 2023.80`, Cage is physically **on top of Rita** inside the wrecked dropship hull, shielding her while firing his rifle at charging Mimics (`"I'm sorry. I'm trying to save you. We're getting slaughtered. You need to get us off this beach."`). At `2028.24 -> 2043.75`, he fires at Mimics swarming the hull (`"This drop ship is about to explode"`), leading directly into `o11` (`2057.70 -> 2071.95`: `"Find me when you wake up"`). Include the `"on top of her shooting Mimics / get us off this beach"` beat! |
| **Pt 8** | Action-packed movie — maximize Mimics & combat | See Section 4 Catalog below | Give Mimic swarms, creature close-ups, beach charges, training dummy fights, dam cavern Alpha, and Louvre/courtyard combat generous screen time across all sections. |
| **Pt 9** | Mimics hit London (water swimming/jumping) | `3330.80 -> 3368.50` (`00:55:30 -> 00:56:08`) | After pub power cuts (`3330.8 -> 3334.2`) and sirens/screams erupt (`3337.9 -> 3351.7`), Cage sprints onto Westminster Bridge (`3352.0 -> 3360.0`). At `3360.5 -> 3368.5`, let the River Thames sequence play: massive white wakes surge up the river as Mimics swim beneath the surface and leap out of the water at London/Cage before the reset cut (`3369.0`). Expand narration here instead of rushing past it in one clause. |
| **Pt 10** | `"You already have"` -> `"And it shows"` -> dummy punch -> beach shooting | `3434.10 -> 3445.30` (`o17`)<br>`3445.20 -> 3446.40` (dummy punch)<br>`3446.50 -> 3464.00` (beach shooting) | Right after Cage says `"You already have"` (`3443.0 -> 3445.2`), let **`3445.2 -> 3446.4` play so Cage punches and flattens the spinning training dummy in one Exosuit blow**, then cut into **`3446.5 -> 3464.0`** (`~8–14s`, not overly long) showing Cage leaping and shooting Mimics cleanly alongside Rita on the beach. |
| **Pt 11** | Whitehall car crash (**Exosuit soldier, NOT a truck!**) | `4956.00 -> 4976.50` (`01:22:36 -> 01:22:56`) | **CRITICAL FACT FIX**: v2 falsely claimed `"a truck slams into their car"`. Visually verified in `v3_pt11_exosuit_crash.jpg`: an **armored soldier wearing a black Exosuit** pursues their stolen sedan outside Whitehall, leaps onto it (`4967.6s`), and slams straight into the car (`4970.5s`), violently flipping it (`4973.3 -> 4976.5s`). |
| **Pt 12** | Griff & Skinner explosive sacrifice | `5644.80 -> 5734.00` (`01:34:04 -> 01:35:34`) | Expand this fully! Injured Griff (`"Let me buy you some time"`) and Skinner stay behind (`5685.3 -> 5697.0`: `"I'll see you in the next life"` / `"Bollocks"`). As the dropship skids away (`5700 -> 5716`), **Griff and Skinner stand side by side firing at swarming Mimics (`5718 -> 5721.5`) until their rifles click empty (`"COMPUTER: Reload. Reload. Reload."`, `5721.5 -> 5725.4`). Out of ammo, they pull the pins on their explosives (`5726.1`) and blow themselves up (`5729.8`)**, obliterating a wave of Mimics so Cage, Rita, and Ford can reach the pyramid. |

---

## 4. Mimic & Action Showcase Catalog (for 25–30 Min Expansion)

To hit **26.5–28.0 minutes** while keeping the movie's creature spectacle front and center (Point 8), expand both **dialogue exchanges** (`H01`–`H36` + additional high-value scenes) and **un-narrated / narrated Mimic action windows**:

### A. Mimic & Combat Windows Across the Movie
1. **Hook (`~30s`)**: Beach Exosuit & Mimic war around `52:17` (`3135.0 -> 3171.0`), airborne beach combat (`3446.5 -> 3464.0`).
2. **Sec 1 (Invasion & Verdun)**: News montage Mimic footage & Rita's Verdun sword combat (`54.0 -> 123.3`).
3. **Sec 3 (First Beach Drop & Blue Alpha)**: Dropship flak explosion & fall (`1132.0 -> 1185.0`), beach carnage & soldiers falling (`1230.0 -> 1360.0`), Drone kill & full Blue Alpha sequence (`1431.7 -> 1495.0`).
4. **Sec 4 (Early Loops & Finding Rita)**: Loop 2 beach ambush & Rita stripping Cage's battery (`1760.0 -> 1830.0`), Loop 6 fighting to Rita inside the wrecked dropship hull + shooting Mimics on top of her (`2005.0 -> 2072.0`).
5. **Sec 5 (Hive Mind Hologram & Rules)**: Carter's 3D holographic Mimic/Alpha/Omega breakdown (`2514.0 -> 2655.0`).
6. **Sec 6 (Training, Beach Grind & London)**:
   - Spinning mechanical Mimic simulator breaking Cage's back & repeated resets (`2800.0 -> 2925.0`, `2960.0 -> 3028.0`).
   - Beach tactical choreography & Mimic ambushes (`3172.0 -> 3220.0`, avoiding Hook window `3135 -> 3171`).
   - London fall & Thames water-swimming/jumping Mimics (`3330.8 -> 3368.5`).
   - Training dummy demolition (`3381.0 -> 3399.0` and `3445.2 -> 3446.4`).
7. **Sec 7 (Beach Breakout & Farmhouse Ambush)**:
   - Punching dummy + beach shooting (`3445.2 -> 3464.0`), trench & hillside Mimic assault (`3464.0 -> 3510.0`).
   - Trailer-park SUV decoy & caravan minivan chase dodging a leaping Mimic (`3515.5 -> 3630.0`).
   - Farmhouse barn ambush where a buried Mimic erupts through timber (`4130.0 -> 4225.0`).
8. **Sec 8 (Solo Dam Trap & Whitehall)**:
   - Helmetless solo beach blitz (`4310.0 -> 4385.0`).
   - Flooded Curnera Dam cavern where the Alpha stalks and pins Cage underwater (`4430.0 -> 4528.0`).
9. **Sec 9 (Whitehall Chase & Paris Night Drop)**:
   - Whitehall car chase, transponder jab, & Exosuit soldier slamming/flipping their car (`4886.0 -> 4980.0`).
   - Flak-shattered night drop over Paris (`5320.0 -> 5412.0`).
10. **Sec 10 (Louvre Courtyard, Griff/Skinner & Omega)**:
    - Flooded courtyard Mimic swarm & dropship startup (`5450.0 -> 5644.0`).
    - Griff & Skinner's last stand & explosive sacrifice (`5644.8 -> 5734.0`).
    - Dropship skidding & crashing through the Louvre glass pyramid under Mimic attack (`5735.0 -> 5869.0`).
    - Subterranean vault Alpha vs. Rita & Cage diving into the bioluminescent Omega (`5910.0 -> 6175.0`).

### B. High-Value Dialogue Scenes Available to Restore/Expand Runtime
In v2, `H29`–`H36` (`~135s`) were bridged via narration only, and many scenes were kept to 10–18s snippets. In v3 (25–30 min), you can bring back full intact dialogue scenes (`audio: keep`) wherever they strengthen tension, humor, or emotion—for example:
- `234.4 -> 262.8` (Brigham explaining Operation Downfall before `H16`)
- `319.0 -> 347.7` (Cage confessing he's an ad man who can't stand blood)
- `408.0 -> 443.2` (`H32` Cage blackmailing Brigham)
- `758.6 -> 813.9` (Farell drilling J Squad motto & orders to beat Cage if he runs)
- `1051.0 -> 1068.4` & `1129.2 -> 1159.3` (Farell's dropship speech & `"Drop or die!"`)
- `1840.08 -> 1860.0` (`H36` Loop 3 tarmac plea) & `1861.2 -> 1930.4` (J Squad secret-telling)
- `2018.16 -> 2035.37` (Cage on top of Rita inside the ship: `"You need to get us off this beach"`)
- `2342.7 -> 2397.9` (`H31` Rita swearing Cage to secrecy & `"I had it. I lost it."`)
- `2437.2 -> 2504.5` (Carter's two-finger baseline test & bio)
- `2514.7 -> 2566.2` (Carter's Drone / Alpha / Omega hive-mind explanation)
- `2935.6 -> 2961.0` (Cage & Rita `"transfer it"` comedy beat)
- `3039.0 -> 3084.0` (`H29` `"Two fingers behind your back"` & dam vision)
- `3225.2 -> 3242.2` (Cage dodging Skinner blindfolded)
- `3515.56 -> 3538.73` (`H33` SUV decoy & `"don't forget to disconnect the caravan"`) + `3624.7 -> 3628.1` (`"I forgot to unhook the trailer"`)
- `3937.4 -> 4044.8` (Farmhouse `"three sugars"` buildup before `H01`)
- `4267.8 -> 4283.8` (`H34` Gym cold pass) & `4310.3 -> 4331.0` (Solo extra ammo grab)
- `4558.5 -> 4589.6` (Carter's transponder plan) & `4728.5 -> 4760.0` (Secretary Iris orders)
- `5015.8 -> 5045.6` (Hospital nurse `"You just needed blood"`)
- `5166.8 -> 5198.0` (J Squad secrets before `H17`) & `5325.24 -> 5341.80` (`H30` `"Do not kill an Alpha"`)
- `5559.0 -> 5618.4` (`H35` Courtyard ammo crisis & wrecked dropship plan)
- `5644.8 -> 5697.0` & `5718.0 -> 5734.0` (Griff & Skinner staying behind + empty rifles + explosion)
- `6210.9 -> 6295.7` (Montgomery greeting, Brigham's victory broadcast, J Squad alive at Heathrow)

*(All `[ORIG]` clips should still respect natural speech boundaries and pause-trimming rules; never repeat the same movie timestamps in two places.)*

---

## 5. Instructions for Claude Opus (Phase 2 Execution)

When Claude Opus runs Phase 2 on branch `feat/eot-v3-extended-recap`:
1. **Update these three files**:
   - `projects/edge-of-tomorrow/BRIEF.md`: update target runtime (`25–30 min`, `~26.5–28.0 min` target), no-subtitles-yet status, and original-audio + narration-only ducking policy (remove stale ElevenLabs BGM references since `fix/eot-restore-original-audio` removed BGM).
   - `projects/edge-of-tomorrow/EDIT_PLAN.md`: update the v3 runtime math (`~220 wpm` Fish Audio empirical speed), new 30s action hook plan (7s pure original audio around `52:17` + 23s action), and expanded 10-section outline covering Points 1–13.
   - `projects/edge-of-tomorrow/SCRIPT.md`: write the full v3 chronological script (`Hook` + `Sections 1–10`) using `[NARR nXX]`, `[ORIG oXX]`, and any un-narrated `[ACTION aXX]` beats if used, with:
     - Tight, accurate source visual windows and **explicit visual beat notes** on every `[NARR]` block so Phase 4 can match every shot 1:1 (Point 6).
     - Exact verified timestamps for every `[ORIG]` clip with **zero source overlaps**.
     - A clear timing summary table showing total estimated runtime at `~220 wpm` (`~26.5–28.0 min`, strictly between `25:00` and `30:00`).
2. **Verify before committing Phase 2**:
   - Check every single one of Points 1–13 is satisfied (especially Point 1 7s pure action cold open + Section 1 starting with `"Five years ago, an alien meteor..."`, Point 2 taser knockout, Point 3 dropship exploding & Cage falling, Point 4 soldiers falling, Point 5 full Blue Alpha beat-by-beat, Point 7 Cage on top of Rita shooting Mimics in the ship, Point 8 abundant Mimics/action, Point 9 London Thames water Mimics, Point 10 dummy punch + beach shooting, Point 11 Exosuit soldier—NO truck, Point 12 Griff & Skinner running out of ammo & blowing up, Point 13 25–30 min runtime, and NO subtitles yet).
   - Commit Phase 2 on `feat/eot-v3-extended-recap` with message:
     `phase-2: write v3 25-30 min script and edit plan`
3. **Model Handoff Back to Gemini Neon**:
   - At the end of Phase 2, **do not run TTS or rendering**. Stop and prompt the user to switch the model back to **Gemini Neon** for Phase 3 (Fish Audio TTS) and Phase 4 (strict shot matching, visual QA, and render without subtitles).
