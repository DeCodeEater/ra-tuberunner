# Edit Plan: Edge of Tomorrow (2014) Long-Form Recap

## 1. Story Spine, Point of View & Overarching Mystery
- **Primary Point of View**: Major (demoted to Private) **William "Bill" Cage**, a sleek military public-relations officer with zero real combat training who gets dragged onto the front line and hijacks an alien time-reset mechanism.
- **Overarching Mystery**: Why did humanity miraculously win at Verdun after five years of defeat—and how can an ordinary PR major survive an alien hive mind that resets yesterday whenever it loses, until he locates and destroys its brain before Operation Downfall wipes out Earth?
- **Runtime & Balance Target**: `12–15` minutes (`~13.8 min` / `828.7s` planned): `~33.7s` Opening Hook + `10` chronological sections combining `27` main-body intact original-audio clips (`416.01s`) + `1` exclusive Hook clip (`18.59s`) = `434.60s` (`7.24 min`) original audio, balanced ~50/50 against `~394.1s` (`6.57 min`) storyteller narration.

---

## 2. How to Read This Edit Plan
- **Movie Clock Time vs. Raw Seconds**: Timestamps like `01:08:18.30 -> 01:08:38.12` are standard `HH:MM:SS` movie clock times you can scrub to directly in any video player; numbers like `4098.30 -> 4118.12` are the exact same moments converted into total seconds for editing automation.
- **Highlight Rank (`#01`–`#36`, `H01`–`H36`) vs. Movie Order**: Highlights are ranked `#01` to `#36` by dramatic impact (`#01` = strongest emotional climax in the film), while Sections 1–10 run strictly in movie chronological order. That is why `H25` (the TV broadcast about Verdun at `01:45`) appears in Section 1 ahead of `H16` and `H09`.
- **Trimmed Duration**: Dead silences longer than `1.2s` inside an intact movie clip are automatically tightened to `0.6s` so pacing never stalls. The `Trimmed` column shows the actual playback length after tightening silences.
- **"Bridged via narration" (`#29`–`#36`)**: Strong runner-up scenes whose story facts are summarized by the narrator instead of played in full actor dialogue so total runtime stays inside `12–15` minutes. Any bridged clip can be swapped back in if you prefer.
- **Speaker Arrows (`<->` vs. `->`)**: `Cage <-> Rita` indicates a back-and-forth conversation; `Cage -> Farell` indicates one speaker addressing the other.
- **Why the Opening Hook Starts in Combat (`18:45` / `22:40`) Before Section 1 Starts at `00:37`**: The opening `33.7` seconds jump straight into the mid-air dropship flak hit and beach Mimic ambush (`H02` at `00:22:40`) to hook viewers with immediate action, then Section 1 rewinds to the start of the story and plays chronologically to the end.

---

## 3. Ranked Original-Audio Highlight List (`#01`–`#36`)
All 28 top-ranked clips (`H01`–`H28`, pause-trimmed `8.38s`–`19.69s` via `plan.py`'s `orig_parts()`) enter the final cut with zero overlap; `H02` is reserved exclusively for the Opening Hook; `H29`–`H36` are cleanly bridged by narration to keep runtime inside the `12–15` minute window.

| Rank | ID | Source `[in -> out]` | Trimmed | Speaker -> Listener | Category | One-line Reason | Status |
|---|---|---|---|---|---|---|---|
| #01 | H01 | `4098.30 -> 4118.12` (`01:08:18.30 -> 01:08:38.12`) | 16.65s | Cage <-> Rita | Emotional Peak | Farmhouse confession: Cage admits he cannot save her and wishes he did not know her | Sec 7 |
| #02 | H02 | `1360.44 -> 1379.04` (`00:22:40.44 -> 00:22:59.04`) | 18.59s | Cage / Nance / Farell | Action Hook / Combat | Pinned on the burning beach with a locked safety as Mimics charge within 500 meters | Hook |
| #03 | H03 | `3746.20 -> 3765.00` (`01:02:26.20 -> 01:02:45.00`) | 16.85s | Rita <-> Cage | Emotional Peak | Rita reveals why she keeps everyone at a distance: watching Hendricks die 300 times | Sec 7 |
| #04 | H04 | `2637.68 -> 2655.00` (`00:43:57.68 -> 00:44:15.00`) | 14.05s | Cage <-> Rita | Plot Twist / Rules | Rita drops the grim rule of the loop: Cage must die every single day | Sec 5 |
| #05 | H05 | `5095.60 -> 5113.50` (`01:24:55.60 -> 01:25:13.50`) | 14.98s | Rita <-> Cage | Reversal / Crisis | Hospital blood transfusion strips Cage's reset power permanently | Sec 9 |
| #06 | H06 | `5948.64 -> 5963.20` (`01:39:08.64 -> 01:39:23.20`) | 14.55s | Rita <-> Cage | Emotional / Climax | Vault showdown: Rita insists neither will survive and sends Cage with the grenades | Sec 10 |
| #07 | H07 | `2057.70 -> 2071.95` (`00:34:17.70 -> 00:34:31.95`) | 14.25s | Cage <-> Rita | Plot Turn | After Cage saves her on the beach, Rita recognizes the loop and tells him to find her | Sec 4 |
| #08 | H08 | `2568.28 -> 2583.91` (`00:42:48.28 -> 00:43:03.91`) | 15.62s | Cage <-> Rita | Plot Twist | Verdun was deliberate alien bait to lure humanity into Operation Downfall | Sec 5 |
| #09 | H09 | `456.08 -> 476.15` (`00:07:36.08 -> 00:07:56.15`) | 15.08s | Brigham <-> Cage | Reversal / Confrontation | General Brigham smoothly counters Cage's blackmail and has him arrested | Sec 1 |
| #10 | H10 | `2845.12 -> 2862.24` (`00:47:25.12 -> 00:47:42.24`) | 17.12s | Rita <-> Cage | Rules / Crisis | Rita explains how a Verdun blood transfusion cost her the power permanently | Sec 6 |
| #11 | H11 | `4531.36 -> 4550.72` (`01:15:31.36 -> 01:15:50.72`) | 19.35s | Cage <-> Carter | Plot Twist | Cage uncovers that the mountain dam vision was an Omega ambush for his blood | Sec 8 |
| #12 | H12 | `2315.48 -> 2334.45` (`00:38:35.48 -> 00:38:54.45`) | 18.25s | Cage <-> Rita | Character Payoff | Cage confronts Rita in the training gym with the exact words she gave him on the beach | Sec 5 |
| #13 | H13 | `1554.96 -> 1577.30` (`00:25:54.96 -> 00:26:17.30`) | 18.89s | Farell <-> Cage | Comedy / Discovery | Cage wakes in yesterday and interrupts Farell's battle speech word for word | Sec 4 |
| #14 | H14 | `1803.50 -> 1829.40` (`00:30:03.50 -> 00:30:29.40`) | 19.69s | Cage <-> Rita | Dark Comedy / Shock | Mortally wounded on the beach, Cage watches Rita strip his Exosuit battery and walk off | Sec 4 |
| #15 | H15 | `5985.36 -> 6001.30` (`01:39:45.36 -> 01:40:01.30`) | 12.11s | Rita -> Cage | Emotional Farewell | Rita thanks Cage and wishes she had known him better before facing the Alpha | Sec 10 |
| #16 | H16 | `283.76 -> 302.80` (`00:04:43.76 -> 00:05:02.80`) | 17.92s | Brigham <-> Cage | Inciting Conflict | Brigham orders the terrified PR major onto the first wave in France | Sec 1 |
| #17 | H17 | `5239.00 -> 5258.55` (`01:27:19.00 -> 01:27:38.55`) | 16.72s | Cage -> J Squad | Character / Rally | J Squad refuses a stranger until Cage steps aside to unveil Rita, the Angel of Verdun | Sec 9 |
| #18 | H18 | `670.16 -> 688.80` (`00:11:10.16 -> 00:11:28.80`) | 18.62s | Cage <-> Farell | Confrontation | Farell reads the fabricated deserter file and strips Cage down to Private Cage | Sec 2 |
| #19 | H19 | `3312.32 -> 3334.30` (`00:55:12.32 -> 00:55:34.30`) | 18.72s | Patron <-> Cage | Tension / Turning Point | In a London pub, a stranger calls Cage a coward seconds before sirens announce London's fall | Sec 6 |
| #20 | H20 | `1070.10 -> 1085.55` (`00:17:50.10 -> 00:18:05.55`) | 15.45s | Skinner -> Cage | Dark Humor | Skinner taunts Cage in the dropship that there is already a dead guy in his suit | Sec 3 |
| #21 | H21 | `4681.96 -> 4697.45` (`01:18:01.96 -> 01:18:17.45`) | 13.78s | Cage <-> Brigham | Clever Payoff | Cage predicts Beaumont's delayed flight call to force Brigham to listen | Sec 8 |
| #22 | H22 | `4935.68 -> 4955.90` (`01:22:15.68 -> 01:22:35.90`) | 15.15s | Cage <-> Rita | Climax Setup | Transponder vision pinpoints the Omega inside a flooded garage beneath the Louvre | Sec 9 |
| #23 | H23 | `1339.28 -> 1352.86` (`00:22:19.28 -> 00:22:32.86`) | 13.55s | Farell / Soldiers | Combat Shock | Landing troops realize the Mimics anticipated the beach invasion | Sec 3 |
| #24 | H24 | `3434.10 -> 3445.30` (`00:57:14.10 -> 00:57:25.30`) | 9.71s | Rita <-> Cage | Emotional Beat | Exhausted after countless resets, Cage reveals Rita has already trained him | Sec 6 |
| #25 | H25 | `105.20 -> 123.27` (`00:01:45.20 -> 00:02:03.27`) | 18.05s | TV Anchors | Worldbuilding | Global broadcasts celebrate Rita Vrataski killing hundreds of Mimics on day one | Sec 1 |
| #26 | H26 | `919.96 -> 932.20` (`00:15:19.96 -> 00:15:32.20`) | 12.21s | Cage <-> Griff | Comedy / Setup | In his Exosuit, Cage nervously admits he has no idea where the weapon safety is | Sec 2 |
| #27 | H27 | `6333.50 -> 6346.20` (`01:45:33.50 -> 01:45:46.20`) | 10.34s | Rita -> Cage | Ending Payoff | Restored to his officer rank, Cage gets Rita's gruff gym greeting and chuckles | Sec 10 |
| #28 | H28 | `5685.36 -> 5697.00` (`01:34:45.36 -> 01:34:57.00`) | 8.38s | Griff -> Ford / Skinner | Sacrifice | Injured Griff and Skinner stay behind to buy the final three time to breach the Louvre | Sec 10 |
| #29 | H29 | `3039.00 -> 3058.80` (`00:50:39.00 -> 00:50:58.80`) | 17.58s | Cage <-> Carter | Loop Compression | Cage bypasses Carter's two-finger test and reports the mountain dam vision | Bridged via narration |
| #30 | H30 | `5325.24 -> 5341.80` (`01:28:45.24 -> 01:29:01.80`) | 16.55s | Cage <-> Kuntz | Stakes / Rule | Over Paris, Cage warns J Squad never to kill an Alpha lest the Omega reset the day | Bridged via narration |
| #31 | H31 | `2380.12 -> 2397.92` (`00:39:40.12 -> 00:39:57.92`) | 17.78s | Cage <-> Rita | Character / Motive | Rita admits she once held and lost the power and recruits Cage to win the war | Bridged via narration |
| #32 | H32 | `414.40 -> 435.80` (`00:06:54.40 -> 00:07:15.80`) | 19.02s | Cage <-> Brigham | Blackmail | Cage threatens to blame Brigham on air when body bags come home | Bridged via narration |
| #33 | H33 | `3515.56 -> 3534.19` (`00:58:35.56 -> 00:58:54.19`) | 18.62s | Cage <-> Rita | Escape Setup | Rita draws Mimics to the green SUV while Cage hotwires the caravan minivan | Bridged via narration |
| #34 | H34 | `4267.80 -> 4283.80` (`01:11:07.80 -> 01:11:23.80`) | 11.58s | Rita <-> Cage | Quiet Contrast | After the farmhouse tragedy, Cage walks past Rita without involving her | Bridged via narration |
| #35 | H35 | `5559.00 -> 5578.60` (`01:32:39.00 -> 01:32:58.60`) | 19.59s | Skinner / Cage / Rita | Crisis | Outside the Louvre with little ammo, Cage admits he has never lived this day | Bridged via narration |
| #36 | H36 | `1840.08 -> 1860.00` (`00:30:40.08 -> 00:31:00.00`) | 19.92s | Cage -> Farell | Confrontation | Loop 3 tarmac plea proving foreknowledge of Farell's orders and Kentucky hometown | Bridged via narration |

---

## 4. Opening Hook Plan (`20–35s` Total)
- **Target Duration**: `~33.7s` (`~15.2s` narration + `18.59s` exclusive combat clip `H02`).
- **Causal Thread**:
  1. **Predicament (`N`, ~5.0s, visuals from `[1125.0 -> 1160.0]`)**: Army spokesman Major William Cage drops into battle amid dropship flak with zero combat training.
  2. **Conflict (`N`, ~4.2s, visuals from `[1231.0 -> 1275.0]`)**: Pinned on a burning French beach, Cage faces an alien ambush with a locked rifle.
  3. **Original-Audio Action Peak (`H02` `[1360.44 -> 1379.04]`, `18.59s`)**: Cage panics over his weapon safety while Nance and Farell spot charging Mimics closing within 500 meters.
  4. **Concrete Suspense Question (`N`, ~5.8s, visuals from `[1485.0 -> 1524.5]`)**: Alien blood rewinds his day upon death, asking whether dying repeatedly can win this war.
- **Isolation Check**: `H02` (`1360.44 -> 1379.04`) and Hook picture windows (`[1125.0 -> 1160.0]`, `[1231.0 -> 1275.0]`, `[1485.0 -> 1524.5]`) are NEVER reused in Sections 1–10; Section 1 opens cleanly with the alien invasion origin (never repeating the hook lines).

---

## 5. Ten-Section Chronological Outline (`Sec 1`–`Sec 10`)

### Section 1 (`15.0 -> 495.0s`): The PR Major Blackmails the Wrong General
- **Cause -> Turn -> Outcome**: Five years after a Mimic meteor devastates Europe, Sergeant Rita Vrataski's miracle stand at Verdun rallies the United Defense Force into launching Operation Downfall (`H25`). General Brigham orders PR Major William Cage to film the first invasion wave (`H16`); Cage threatens to blame Brigham on television, only for Brigham to have him arrested (`H09`).
- **Highlights Used**: `H25` (`18.05s`), `H16` (`17.92s`), `H09` (`15.08s`) = `51.05s`. (`H32` blackmail threat bridged in 2 narration lines leading into `H09`).
- **Informational Dialogue Summarized by Narration**: Global news recap of Hamburg meteor strike (`54–75s`), 17-nation UDF coalition details (`144–156s`), and Cage's college ROTC / lost ad-firm backstory (`319–335s`).
- **Handoffs**: Open Sec 1 with 3 narration lines establishing the five-year Mimic war leading into `H25`; bridge Cage's arrival at Whitehall into `H16`; bridge Cage's refusal and blackmail bluff into `H09`.

### Section 2 (`496.0 -> 1000.0s`): Branded a Deserter in J Squad
- **Cause -> Turn -> Outcome**: Cage wakes in handcuffs at Forward Operating Base Heathrow under Master Sergeant Farell, who reveals fabricated desertion papers and assigns Private Cage to J Squad (`H18`). Farell orders the misfits to beat Cage if he runs; the next morning, Cage is locked inside a combat Exosuit without knowing how to disengage his rifle safety (`H26`).
- **Highlights Used**: `H18` (`18.62s`), `H26` (`12.21s`) = `30.83s`.
- **Informational Dialogue Summarized by Narration**: Heathrow lockdown rules (`581–591s`), Farell/Cage hometown banter (`634–650s`), J Squad barracks motto (`758–776s`), and Griff/Kimmel banter (`895–919s`).
- **Handoffs**: Establish waking in cuffs and Farell's refusal of a phone call before `H18`; catch the J Squad hazing and Exosuit morning gear-up before `H26`.

### Section 3 (`1000.0 -> 1498.0s`): The Beach Ambush and the Blue Alpha
- **Cause -> Turn -> Outcome**: Packed onto a dropship over the English Channel, Cage endures Skinner's fatalistic taunt (`H20`) right before flak destroys the ship. On the French beach, the Mimics spring a prepared slaughterhouse ambush (`H23`); cornered in a crater, Cage detonates a Claymore against a giant glowing-blue Alpha Mimic, and its acidic blood burns into him as he dies.
- **Highlights Used**: `H20` (`15.45s`), `H23` (`13.55s`) = `29.00s`.
- **Informational Dialogue Summarized by Narration**: Farell's pre-drop speech (`1051–1068s`), dropship panic (`1129–1159s`), Japanese suit-UI glitch (`1219–1327s`), and Claymore kill (`1445–1494s`).
- **Handoffs**: Lead out of `H26` into the Channel flight and dropship tension before `H20`; bridge the mid-air crash onto the beach into `H23`; narrate the Alpha kill and blue blood dissolution at the section close.

### Section 4 (`1498.0 -> 2072.0s`): Trapped in Yesterday Until Rita Sees Proof
- **Cause -> Turn -> Outcome**: Cage snaps awake back on Heathrow's tarmac in cuffs and accidentally interrupts Farell's speech verbatim (`H13`). Sent back to the same fatal beach, he dies alongside Sergeant Rita Vrataski (`H14`), then spends subsequent loops trying to warn Farell and J Squad before finally saving Rita near a burning dropship—where she realizes he carries the loop and tells him to find her (`H07`).
- **Highlights Used**: `H13` (`18.89s`), `H14` (`19.69s`), `H07` (`14.25s`) = `52.82s`.
- **Informational Dialogue Summarized by Narration**: Processing Sergeant's repeat (`1499–1549s`), Loop 3 tarmac plea (`H36`, `1840–1860s`) & J Squad secret-telling (`1861–1934s`), and duct-taped dropship run (`1960–2042s`).
- **Handoffs**: Establish waking right back on the same morning before `H13`; bridge back onto the beach into `H14`; summarize failed Loop 3 tarmac (`H36`) and barracks warnings before landing `H07`.

### Section 5 (`2072.0 -> 2786.0s`): The Mimic Hive Mind and Verdun's Trap
- **Cause -> Turn -> Outcome**: Playing along with Farell to slip away after failing a truck escape, Cage confronts Rita in the training gym using her own beach words (`H12`). She takes him to discredited Whitehall analyst Dr. Carter, who explains how Drones, rare Alphas, and the time-resetting Omega brain work—and Rita exposes Verdun as enemy bait (`H08`) before forcing Cage to accept he must die every day (`H04`).
- **Highlights Used**: `H12` (`18.25s`), `H08` (`15.62s`), `H04` (`14.05s`) = `47.91s`. (`H31` `"I had it, I lost it"` bridged cleanly in narration between `H12` and `H08`).
- **Informational Dialogue Summarized by Narration**: Loop 7 key theft and truck death (`2096–2231s`), Carter's two-finger test and bio (`2437–2504s`), and cosmic virus explanation (`2591–2637s`).
- **Handoffs**: Bridge Loop 7 slip-away into `H12`; summarize Carter's workshop and hive-mind mechanics (`H31` & Drones/Alphas/Omega) before `H08`; catch the trap reveal and press into `H04`.

### Section 6 (`2786.0 -> 3446.0s`): Brutal Training, Visions, and London's Fall
- **Cause -> Turn -> Outcome**: Rita drills Cage against a spinning combat rig and explains why field injuries are fatal: waking up with someone else's blood strips the reset power (`H10`). After countless deaths trigger visions of a German mountain dam that Carter identifies as Curnera Dam, an exhausted Cage abandons combat for a London pub, where a patron's taunt collides with London falling (`H19`)—leaving Cage convinced they can never escape the beach (`H24`).
- **Highlights Used**: `H10` (`17.12s`), `H19` (`18.72s`), `H24` (`9.71s`) = `45.55s`. (`H29` Carter shortcut bridged cleanly in narration between `H10` and `H19`).
- **Informational Dialogue Summarized by Narration**: Blood-transfer joke (`2935–2961s`), beach step-by-step rehearsal & dodging Skinner blindfolded (`3112–3242s`), and Carter naming Curnera Dam (`3401–3424s`).
- **Handoffs**: Establish Cage breaking his back sparring before `H10`; summarize pistol resets, dam visions, and blindfolded combat mastery into `H19`; summarize Carter pinpointing Curnera Dam into `H24`.

### Section 7 (`3446.0 -> 4232.0s`): Past the Beach to the Farmhouse Dead End
- **Cause -> Turn -> Outcome**: Breakthrough finally comes at a coastal trailer park (`H33` summarized in narration), where Cage and Rita steal a caravan-towed minivan and flee inland; on the highway, Cage pushes Rita's silence until she confesses watching someone named Hendricks die 300 times (`H03`). At an abandoned farmhouse with a parked helicopter, Cage reveals he has repeated this stop many times because Rita always dies in a Mimic ambush (`H01`), and loses her again seconds before resetting.
- **Highlights Used**: `H03` (`16.85s`), `H01` (`16.65s`) = `33.50s`. (`H33` trailer breakout bridged in narration).
- **Informational Dialogue Summarized by Narration**: Trailer-park SUV decoy & forgotten caravan (`3507–3628s`), Lyon/Peyton teasing (`3673–3719s`), farmhouse coffee with three sugars (`3974–3994s`), and dying whisper `"My middle name is Rose"` (`4208–4219s`).
- **Handoffs**: Narrate the trailer breakout and forgotten caravan into the highway conversation (`H03`); narrate the farmhouse, wounded Rita, and three-sugar coffee clue leading to `H01`; close Section 7 on the ambush and Rita's dying whisper.

### Section 8 (`4232.0 -> 4885.0s`): The Dam Trap and Storming Whitehall
- **Cause -> Turn -> Outcome**: Unable to watch Rita die again, Cage walks past her in the gym (`H34` bridged), fights off the beach alone, and flies solo to snowy Curnera Dam—only to walk into an Alpha ambush meant to bleed him dry (`H11`). Realizing the vision was a trap, Carter identifies General Brigham's Whitehall safe as holding a working transponder prototype, so Cage and Rita infiltrate Whitehall and prove the loop by predicting General Beaumont's delayed phone call (`H21`).
- **Highlights Used**: `H11` (`19.35s`), `H21` (`13.78s`) = `33.13s`. (`H34` gym cold pass bridged cleanly at section start).
- **Informational Dialogue Summarized by Narration**: Helmetless solo supply grab (`4310–4331s`), Carter explaining transponder mechanics (`4558–4604s`), timed Whitehall walk-in (`4605–4649s`), and Secretary Iris's orders (`4728–4760s`).
- **Handoffs**: Narrate Cage's solo flight to Curnera Dam and drowning reset before `H11`; bridge Carter's transponder solution and Whitehall infiltration into `H21`; finish with Brigham unlocking the safe.

### Section 9 (`4885.0 -> 5420.0s`): One Life Left and Recruiting J Squad
- **Cause -> Turn -> Outcome**: During a high-speed car chase out of Whitehall, Cage stabs the transponder into his thigh and sees the Omega hiding beneath a flooded garage at the Louvre (`H22`). Military trucks ram their car; Cage wakes in a hospital bed having received a blood transfusion, and when Rita arrives to reset him, he panics that his power is gone (`H05`). With under three hours before Operation Downfall, they win over J Squad by unveiling Rita (`H17`) and fly into burning night skies over Paris.
- **Highlights Used**: `H22` (`15.15s`), `H05` (`14.98s`), `H17` (`16.72s`) = `46.85s`. (`H30` Alpha no-kill rule bridged concisely in narration at section end).
- **Informational Dialogue Summarized by Narration**: Car chase & transponder jab (`4901–4914s`), nurse's false news on Rita (`5015–5045s`), J Squad's personal secrets (`5166–5198s`), and flak-shattered Paris drop (`5325–5410s`).
- **Handoffs**: Open with the escape chase and transponder activation into `H22`; bridge the crash and hospital awakening into `H05`; bridge J Squad skepticism into `H17`; close on the Paris dropship warning and crash.

### Section 10 (`5420.0 -> 6346.2s`): The Louvre Sacrifice and a New Tomorrow
- **Cause -> Turn -> Outcome**: With Kimmel dead, gear depleted, and Cage flying blind (`H35` bridged), the survivors hotwire a wrecked dropship to ram across the Mimic-swarmed courtyard as injured Griff and Skinner stay behind (`H28`). Cage and Rita crash down into the flooded Louvre vault; an Alpha bars their path, and Rita refuses to let Cage sacrifice himself alone (`H06`), sharing a quiet farewell (`H15`) before drawing the Alpha away. Cage dives with a belt of grenades, destroys the Omega core as Alpha blood and Omega energy surge through him—and wakes one day earlier in London, where Paris's energy surge has collapsed the Mimics, J Squad lives, and Rita greets him anew (`H27`).
- **Highlights Used**: `H28` (`8.38s`), `H06` (`14.55s`), `H15` (`12.11s`), `H27` (`10.34s`) = `45.38s`. (`H35` courtyard desperation bridged before `H28`).
- **Informational Dialogue Summarized by Narration**: Courtyard ammo count & dropship skid plan (`5559–5672s`), Ford's loss in the glass pyramid crash (`5737–5869s`), Brigham's victory TV statement (`6230–6264s`), and J Squad jogging alive at Heathrow (`6264–6299s`).
- **Handoffs**: Narrate the Paris crash and dropship skid plan into `H28`; bridge the pyramid crash into `H06`; allow a breath for the firelit goodbye before `H15`; narrate the Omega detonation, final reset awakening, and Paris victory broadcast before landing on `H27`.
