# Recap Script: Edge of Tomorrow (2014)

## 1. Production & Timing Summary
- **Source Footage**: `D:\Movies\Movies\Edge Of Tomorrow 2014 1080p DS4K SDR BluRay x265 10bit H.mkv` (`1920x1080`, `29.97 fps`, `16:9` container with theatrical `~2.39:1` letterbox bars; `viewport.fit = "cover"`).
- **Audio & Network Mode**: 100% local/offline script and timing estimate (`150 wpm` storyteller baseline + `0.25s` breathing pad per sentence; original-audio lengths measured via `plan.py`'s `orig_parts()`).
- **Estimated Total Runtime**: `828.4s` (`13.81 min`, `13:48.4`).
- **Opening Hook Duration**: `33.5s` (`32w` narration + `19.92s` exclusive highlight `H02`).
- **Balance**: Narration `392.5s` (`47.4%`, `66` sentences / `940` words) vs. Original Audio `435.9s` (`52.6%`, `28` intact clips).

### Section Timing Breakdown
| Segment | Narration Sentences | Words | Est. Narration | Orig Clips | Trimmed Orig Audio | Segment Total |
|---|---|---|---|---|---|---|
| Opening Hook | 3 | 32 | 13.6s | 1 | 19.92s | 33.5s |
| Section 1: The PR Major Blackmails the Wrong General | 6 | 83 | 34.7s | 3 | 51.05s | 85.8s |
| Section 2: Branded a Deserter in J Squad | 5 | 73 | 30.4s | 2 | 30.83s | 61.3s |
| Section 3: The Beach Ambush and the Blue Alpha | 6 | 80 | 33.5s | 2 | 29.00s | 62.5s |
| Section 4: Trapped in Yesterday Until Rita Sees Proof | 5 | 71 | 29.6s | 3 | 52.82s | 82.5s |
| Section 5: The Mimic Hive Mind and Verdun's Trap | 6 | 83 | 34.7s | 3 | 47.91s | 82.6s |
| Section 6: Brutal Training, Visions, and London's Fall | 6 | 88 | 36.7s | 3 | 45.55s | 82.2s |
| Section 7: Past the Beach to the Farmhouse Dead End | 7 | 104 | 43.4s | 2 | 33.50s | 76.9s |
| Section 8: The Dam Trap and Storming Whitehall | 6 | 89 | 37.1s | 2 | 33.13s | 70.2s |
| Section 9: One Life Left and Recruiting J Squad | 6 | 86 | 35.9s | 3 | 46.85s | 82.7s |
| Section 10: The Louvre Sacrifice and a New Tomorrow | 10 | 151 | 62.9s | 4 | 45.38s | 108.3s |
| **Total** | **66** | **940** | **392.5s** | **28** | **435.94s** | **828.4s (13.81 min)** |

---

## 2. How to Read This Script
- **NARR (Narrator Voiceover) vs. ORIG (Original Movie Clip)**: `NARR` lines (`n01`–`n66`) are spoken by your channel narrator while muted movie footage plays underneath. `ORIG` blocks (`o01`–`o28`) are moments where the narrator pauses and the real movie actors speak on screen (`8–20s` each). Reading `NARR` and `ORIG` straight down mirrors watching the finished recap.
- **Why a 5-Second Narrator Line Has a 40–90 Second Visual Window**: A range like `00:02:36 -> 00:03:30` on a `4.7s` line is not how long that clip plays; it marks the *footage pool* from which the editor pulls a matching `~5s` B-roll shot while that sentence is read.
- **Why Movie Clips List `2 part(s)` or `3 part(s)`**: Long silences over `1.2s` inside an actor exchange are automatically tightened to `0.6s` (`part(s)` show the exact sub-cuts kept intact without clipping a single word).
- **Subtitle Labels (`MAN 4:`, `WOMAN 5:`, `[CHUCKLES]`, `[PHONE RINGS]`)**: Copied verbatim from the Blu-ray's English SDH subtitles (`MAN`/`WOMAN` denote unnamed TV anchors or pub patrons; bracketed tags mark sound effects or non-speech reactions).
- **Quick Story Key — Time-Loop Rules in Edge of Tomorrow**:
  - **Drones, Alphas & the Omega**: Common Mimic soldiers are *Drones*; rare large blue Mimics are *Alphas*; the *Omega* is the central hive brain that resets the day by 24 hours whenever an Alpha dies.
  - **Hijacking & Losing the Reset Power**: Dying drenched in an Alpha's blue blood lets Major Cage hijack the 24-hour reset (waking handcuffed at `FOB Heathrow` remembering past loops). Receiving a **hospital blood transfusion** flushes out the alien blood and permanently strips the reset ability (which happened to Sergeant Rita Vrataski at Verdun and happens to Cage in Section 9).

---

## 3. Chronological Script (Narration & Original-Audio Clips)

### Opening Hook

- **[NARR `n01`]** | Source visual window: `[156.00 -> 210.00]` (`00:02:36.00 -> 00:03:30.00`) | Est. `4.7s` (`11w`)
  > Major William Cage sells the war on TV without ever fighting.

- **[NARR `n02`]** | Source visual window: `[1485.00 -> 1524.50]` (`00:24:45.00 -> 00:25:24.50`) | Est. `5.8s` (`14w`)
  > Killed in battle, he wakes one day earlier in handcuffs under Master Sergeant Farell.

- **[ORIG `o01` | `H02` Rank #02 — Cage -> Farell]** | Source clip: `[1840.08 -> 1860.00]` (`00:30:40.08 -> 00:31:00.00`) | Trimmed: `19.92s` (`1` part(s): `[1840.08 -> 1860.00]`)
  - *Purpose*: Plot Hook / Confrontation — Loop 3 tarmac plea proving foreknowledge of Farell's orders and Kentucky hometown.
  - *Verbatim Audio*: "My name is Major Bill Cage. I'm U.S. Army Media Relations. / I was not at a bachelor party or a poker game. / You have an order that says I'm a deserter caught impersonating an officer. / But what it doesn't say is... / your name is Master Sergeant Farell from Science Hill, Kentucky. / If you give me 30 seconds to explain how I know that, / you may save the lives of every soldier on this base."

- **[NARR `n03`]** | Source visual window: `[1860.50 -> 1869.50]` (`00:31:00.50 -> 00:31:09.50`) | Est. `3.0s` (`7w`)
  > Will Farell believe him before tomorrow's ambush?

### Section 1: The PR Major Blackmails the Wrong General

- **[NARR `n04`]** | Source visual window: `[37.60 -> 72.00]` (`00:00:37.60 -> 00:01:12.00`) | Est. `5.8s` (`14w`)
  > Five years after an alien meteor strike, Mimics have crushed most of mainland Europe.

- **[NARR `n05`]** | Source visual window: `[73.00 -> 105.00]` (`00:01:13.00 -> 00:01:45.00`) | Est. `5.5s` (`13w`)
  > One unexpected victory at Verdun turns Sergeant Rita Vrataski into humanity's brightest symbol.

- **[ORIG `o02` | `H25` Rank #25 — TV Anchors]** | Source clip: `[105.20 -> 123.27]` (`00:01:45.20 -> 00:02:03.27`) | Trimmed: `18.05s` (`1` part(s): `[105.20 -> 123.25]`)
  - *Purpose*: Worldbuilding — Global broadcasts celebrate Rita Vrataski killing hundreds of Mimics on day one.
  - *Verbatim Audio*: "Look at Rita Vrataski, the Angel of Verdun. / WOMAN 5: They're calling her the Angel of Verdun. / She is seen as the new hope for this war. / WOMAN 6: It's extraordinary. / With the new jacket technology and limited training... / Rita Vrataski was able to kill... / hundreds of mimics on only her first day. / MAN 10: Is the tide of this war changing?"

- **[NARR `n06`]** | Source visual window: `[124.00 -> 155.50]` (`00:02:04.00 -> 00:02:35.50`) | Est. `5.5s` (`13w`)
  > Seventeen allied nations build mechanical Exosuit armor to launch Operation Downfall from Britain.

- **[NARR `n07`]** | Source visual window: `[216.00 -> 283.50]` (`00:03:36.00 -> 00:04:43.50`) | Est. `5.5s` (`13w`)
  > In London, supreme commander General Brigham summons Cage to assign his invasion role.

- **[ORIG `o03` | `H16` Rank #16 — Brigham <-> Cage]** | Source clip: `[283.76 -> 302.80]` (`00:04:43.76 -> 00:05:02.80`) | Trimmed: `17.92s` (`2` part(s): `[283.76 -> 295.67], [296.78 -> 302.79]`)
  - *Purpose*: Inciting Conflict — Brigham orders the terrified PR major onto the first wave in France.
  - *Verbatim Audio*: "You misunderstand. I didn't ask you here to sell me. Sell the invasion. / Okay. / You ship for the coast in one hour. Your camera crew is standing by. / You'll be on the beach with the first wave. / I'm sorry, the first wave? The beach? You mean the front? / France."

- **[NARR `n08`]** | Source visual window: `[319.00 -> 383.00]` (`00:05:19.00 -> 00:06:23.00`) | Est. `6.2s` (`15w`)
  > Cage admits he only joined through college ROTC and faints at the sight of blood.

- **[NARR `n09`]** | Source visual window: `[408.00 -> 444.00]` (`00:06:48.00 -> 00:07:24.00`) | Est. `6.2s` (`15w`)
  > Brigham refuses to cancel the order, so Cage threatens to blame the general on television.

- **[ORIG `o04` | `H09` Rank #09 — Brigham <-> Cage]** | Source clip: `[456.08 -> 476.15]` (`00:07:36.08 -> 00:07:56.15`) | Trimmed: `15.08s` (`3` part(s): `[456.08 -> 458.48], [459.70 -> 465.11], [468.86 -> 476.13]`)
  - *Purpose*: Reversal / Confrontation — General Brigham smoothly counters Cage's blackmail and has him arrested.
  - *Verbatim Audio*: "You won't be. / I'm glad we could, uh, work this out. / Now if you'll excuse me, general. I... / Thank you. / [CHATTERING] / Arrest this man. / What?"

### Section 2: Branded a Deserter in J Squad

- **[NARR `n10`]** | Source visual window: `[478.00 -> 566.00]` (`00:07:58.00 -> 00:09:26.00`) | Est. `6.2s` (`15w`)
  > Brigham's guards arrest Cage in the hallway, and he wakes handcuffed inside locked-down Heathrow base.

- **[NARR `n11`]** | Source visual window: `[567.00 -> 669.00]` (`00:09:27.00 -> 00:11:09.00`) | Est. `6.2s` (`15w`)
  > Cage demands a phone call to Washington, so Master Sergeant Farell checks his transfer orders.

- **[ORIG `o05` | `H18` Rank #18 — Cage <-> Farell]** | Source clip: `[670.16 -> 688.80]` (`00:11:10.16 -> 00:11:28.80`) | Trimmed: `18.62s` (`1` part(s): `[670.16 -> 688.78]`)
  - *Purpose*: Confrontation — Farell reads the fabricated deserter file and strips Cage down to Private Cage.
  - *Verbatim Audio*: "Says here you're a deserter. / It says here you were caught impersonating an officer. It says here... / you'd likely try to make an outside call, compromise security of this operation. / Anything to get out of combat duty tomorrow. / But that's not gonna happen. / Ever. / Private Cage."

- **[NARR `n12`]** | Source visual window: `[700.00 -> 785.00]` (`00:11:40.00 -> 00:13:05.00`) | Est. `5.5s` (`13w`)
  > Farell dumps Cage into J Squad under Skinner, Griff, Kimmel, Nance, and Ford.

- **[NARR `n13`]** | Source visual window: `[785.50 -> 815.00]` (`00:13:05.50 -> 00:13:35.00`) | Est. `6.2s` (`15w`)
  > The sergeant warns the crew to beat Cage senseless if he ever tries to run.

- **[NARR `n14`]** | Source visual window: `[840.00 -> 919.50]` (`00:14:00.00 -> 00:15:19.50`) | Est. `6.2s` (`15w`)
  > Before dawn, the squad locks Cage inside a heavy Exosuit without teaching him basic controls.

- **[ORIG `o06` | `H26` Rank #26 — Cage <-> Griff]** | Source clip: `[919.96 -> 932.20]` (`00:15:19.96 -> 00:15:32.20`) | Trimmed: `12.21s` (`1` part(s): `[919.96 -> 932.17]`)
  - *Purpose*: Comedy / Setup — In his Exosuit, Cage nervously admits he has no idea where the weapon safety is.
  - *Verbatim Audio*: "Just think about this, man. I could hurt somebody with it. / Not with the safety on, you won't. / But... / - Where is the safety? - MAN 2: Exactly."

### Section 3: The Beach Ambush and the Blue Alpha

- **[NARR `n15`]** | Source visual window: `[965.00 -> 1069.50]` (`00:16:05.00 -> 00:17:49.50`) | Est. `5.5s` (`13w`)
  > Farell packs J Squad onto a dropship crossing the English Channel toward France.

- **[ORIG `o07` | `H20` Rank #20 — Skinner -> Cage]** | Source clip: `[1070.10 -> 1085.55]` (`00:17:50.10 -> 00:18:05.55`) | Trimmed: `15.45s` (`1` part(s): `[1070.10 -> 1085.55]`)
  - *Purpose*: Dark Humor — Skinner taunts Cage in the dropship that there is already a dead guy in his suit.
  - *Verbatim Audio*: "SKINNER: Oi! / Oi, mate! I think there's something wrong with your suit. / Yeah. There's a dead guy in it. / [ALL LAUGHING] / Hey, watch your back out there, sir. / No one else will."

- **[NARR `n16`]** | Source visual window: `[1103.00 -> 1230.00]` (`00:18:23.00 -> 00:20:30.00`) | Est. `5.5s` (`13w`)
  > Enemy flak tears the dropship apart mid-air, hurling Cage onto the coastal dunes.

- **[NARR `n17`]** | Source visual window: `[1231.00 -> 1339.00]` (`00:20:31.00 -> 00:22:19.00`) | Est. `5.8s` (`14w`)
  > Instead of light resistance, concentrated alien fire pins the invasion force across the sand.

- **[ORIG `o08` | `H23` Rank #23 — Farell / Soldiers]** | Source clip: `[1339.28 -> 1352.86]` (`00:22:19.28 -> 00:22:32.86`) | Trimmed: `13.55s` (`1` part(s): `[1339.28 -> 1352.83]`)
  - *Purpose*: Combat Shock — Landing troops realize the Mimics anticipated the beach invasion.
  - *Verbatim Audio*: "FARELL: Private Cage! / You're going the wrong way. / You're gonna miss your moment. / What the hell? / They're not supposed to know we're coming. / We walked into a slaughterhouse, man. / It's a slaughterhouse!"

- **[NARR `n18`]** | Source visual window: `[1355.00 -> 1435.00]` (`00:22:35.00 -> 00:23:55.00`) | Est. `5.5s` (`13w`)
  > Cage still cannot unlock his rifle safety while Mimics cut down his squadmates.

- **[NARR `n19`]** | Source visual window: `[1436.00 -> 1468.00]` (`00:23:56.00 -> 00:24:28.00`) | Est. `6.2s` (`15w`)
  > He crawls into a crater and triggers a Claymore mine against a giant blue Mimic.

- **[NARR `n20`]** | Source visual window: `[1468.50 -> 1484.50]` (`00:24:28.50 -> 00:24:44.50`) | Est. `5.0s` (`12w`)
  > Acidic blue blood pours over Cage's body and kills him within seconds.

### Section 4: Trapped in Yesterday Until Rita Sees Proof

- **[NARR `n21`]** | Source visual window: `[1525.00 -> 1554.80]` (`00:25:25.00 -> 00:25:54.80`) | Est. `5.8s` (`14w`)
  > Cage snaps awake back on Heathrow's tarmac as Farell repeats the exact same morning.

- **[ORIG `o09` | `H13` Rank #13 — Farell <-> Cage]** | Source clip: `[1554.96 -> 1577.30]` (`00:25:54.96 -> 00:26:17.30`) | Trimmed: `18.89s` (`2` part(s): `[1554.96 -> 1566.14], [1569.58 -> 1577.29]`)
  - *Purpose*: Comedy / Discovery — Cage wakes in yesterday and interrupts Farell's battle speech word for word.
  - *Verbatim Audio*: "Battle is the great redeemer. / The fiery crucible in which... / - ...the only true heroes are... - The only true heroes are forged. / Did you just interrupt me, private? / Sarge, you're... / You're not gonna believe what I'm about to tell you. / No, I'm not."

- **[NARR `n22`]** | Source visual window: `[1595.00 -> 1795.00]` (`00:26:35.00 -> 00:29:55.00`) | Est. `6.2s` (`15w`)
  > Nobody heeds his warnings, and Cage soon bleeds out on the beach beside Rita Vrataski.

- **[ORIG `o10` | `H14` Rank #14 — Cage <-> Rita]** | Source clip: `[1803.50 -> 1829.40]` (`00:30:03.50 -> 00:30:29.40`) | Trimmed: `19.69s` (`3` part(s): `[1803.50 -> 1813.61], [1817.50 -> 1822.44], [1824.74 -> 1829.38]`)
  - *Purpose*: Dark Comedy / Shock — Mortally wounded on the beach, Cage watches Rita strip his Exosuit battery and walk off.
  - *Verbatim Audio*: "Is there a lot of blood? / You have a hole in your chest. / Really? / RITA: Yeah. / Did you just take my...? / My battery? / No, no, no. Holy fu... / Aah!"

- **[NARR `n23`]** | Source visual window: `[1870.00 -> 1934.00]` (`00:31:10.00 -> 00:32:14.00`) | Est. `5.8s` (`14w`)
  > Over repeated loops, Cage tries proving his story to J Squad with private secrets.

- **[NARR `n24`]** | Source visual window: `[1935.00 -> 2005.00]` (`00:32:15.00 -> 00:33:25.00`) | Est. `5.8s` (`14w`)
  > Farell only gags him during deployment, so Cage fights forward until he reaches Rita.

- **[NARR `n25`]** | Source visual window: `[2018.00 -> 2057.50]` (`00:33:38.00 -> 00:34:17.50`) | Est. `5.8s` (`14w`)
  > He clears the gunfire around her and warns her away from a burning dropship.

- **[ORIG `o11` | `H07` Rank #07 — Cage <-> Rita]** | Source clip: `[2057.70 -> 2071.95]` (`00:34:17.70 -> 00:34:31.95`) | Trimmed: `14.25s` (`1` part(s): `[2057.70 -> 2071.95]`)
  - *Purpose*: Plot Turn — After Cage saves her on the beach, Rita recognizes the loop and tells him to find her.
  - *Verbatim Audio*: "Come on! / This ship is going to explode! / What are you doing? / Find me when you wake up. / What? / Come find me when you wake up. / Aah!"

### Section 5: The Mimic Hive Mind and Verdun's Trap

- **[NARR `n26`]** | Source visual window: `[2075.00 -> 2145.00]` (`00:34:35.00 -> 00:35:45.00`) | Est. `5.8s` (`14w`)
  > Cage stops arguing on his next wake-up and picks the keys from Farell's pocket.

- **[NARR `n27`]** | Source visual window: `[2155.00 -> 2285.00]` (`00:35:55.00 -> 00:38:05.00`) | Est. `5.8s` (`14w`)
  > One botched escape ends beneath a truck, before Cage slips away to meet Rita.

- **[ORIG `o12` | `H12` Rank #12 — Cage <-> Rita]** | Source clip: `[2315.48 -> 2334.45]` (`00:38:35.48 -> 00:38:54.45`) | Trimmed: `18.25s` (`2` part(s): `[2315.48 -> 2319.05], [2319.74 -> 2334.42]`)
  - *Purpose*: Character Payoff — Cage confronts Rita in the training gym with the exact words she gave him on the beach.
  - *Verbatim Audio*: "Excuse me. / Yes? Who said you could talk to me? / Have I got something on my face? / You did. You did. / Tomorrow. At the beach. / Tomorrow. At the beach. / We meet. / You said to find you when I wake up."

- **[NARR `n28`]** | Source visual window: `[2342.00 -> 2400.00]` (`00:39:02.00 -> 00:40:00.00`) | Est. `5.8s` (`14w`)
  > Rita hides Cage from base doctors and reveals she held this power at Verdun.

- **[NARR `n29`]** | Source visual window: `[2437.00 -> 2515.00]` (`00:40:37.00 -> 00:41:55.00`) | Est. `5.8s` (`14w`)
  > She brings him to disgraced scientist Dr. Carter to explain the alien hive mind.

- **[NARR `n30`]** | Source visual window: `[2516.00 -> 2568.00]` (`00:41:56.00 -> 00:42:48.00`) | Est. `5.8s` (`14w`)
  > Whenever a rare Alpha dies, the central Omega brain resets time with total recall.

- **[ORIG `o13` | `H08` Rank #08 — Cage <-> Rita]** | Source clip: `[2568.28 -> 2583.91]` (`00:42:48.28 -> 00:43:03.91`) | Trimmed: `15.62s` (`1` part(s): `[2568.28 -> 2583.90]`)
  - *Purpose*: Plot Twist — Verdun was deliberate alien bait to lure humanity into Operation Downfall.
  - *Verbatim Audio*: "But if that's true, how did you win at Verdun? / We were allowed to win. / This thing wants us to believe we can win. / It wants us to throw everything we have into the invasion. / Operation Downfall isn't our endgame it's the enemy's."

- **[NARR `n31`]** | Source visual window: `[2584.00 -> 2637.50]` (`00:43:04.00 -> 00:43:57.50`) | Est. `5.5s` (`13w`)
  > By absorbing Alpha blood, Cage hijacked that reset link away from the Omega.

- **[ORIG `o14` | `H04` Rank #04 — Cage <-> Rita]** | Source clip: `[2637.68 -> 2655.00]` (`00:43:57.68 -> 00:44:15.00`) | Trimmed: `14.05s` (`3` part(s): `[2637.68 -> 2640.02], [2641.38 -> 2645.88], [2647.78 -> 2654.99]`)
  - *Purpose*: Plot Twist / Rules — Rita drops the grim rule of the loop: Cage must die every single day.
  - *Verbatim Audio*: "So I'm resetting the day? / Okay. / How do I control it? / You have to die. / Every day. / Until the Omega's destroyed."

### Section 6: Brutal Training, Visions, and London's Fall

- **[NARR `n32`]** | Source visual window: `[2710.00 -> 2785.00]` (`00:45:10.00 -> 00:46:25.00`) | Est. `6.2s` (`15w`)
  > Rita expects the hunting Omega to leak visions of its location during Cage's combat drills.

- **[NARR `n33`]** | Source visual window: `[2800.00 -> 2844.50]` (`00:46:40.00 -> 00:47:24.50`) | Est. `6.2s` (`15w`)
  > Cage shatters his back in training and asks why she refuses to treat his wounds.

- **[ORIG `o15` | `H10` Rank #10 — Rita <-> Cage]** | Source clip: `[2845.12 -> 2862.24]` (`00:47:25.12 -> 00:47:42.24`) | Trimmed: `17.12s` (`1` part(s): `[2845.12 -> 2862.24]`)
  - *Purpose*: Rules / Crisis — Rita explains how a Verdun blood transfusion cost her the power permanently.
  - *Verbatim Audio*: "Last time I was in combat... / I was hit. / I was bleeding out. Just not fast enough. / I woke up in a field hospital... / with three pints of someone else's blood and I was out. / I lost the power. Do you understand?"

- **[NARR `n34`]** | Source visual window: `[2863.50 -> 2935.00]` (`00:47:43.50 -> 00:48:55.00`) | Est. `6.2s` (`15w`)
  > Rita shoots Cage to force a fresh reset and trains him across dozens more deaths.

- **[NARR `n35`]** | Source visual window: `[2960.00 -> 3075.00]` (`00:49:20.00 -> 00:51:15.00`) | Est. `6.2s` (`15w`)
  > He begins seeing a mountain dam in German territory, though the beach still stops them.

- **[NARR `n36`]** | Source visual window: `[3105.00 -> 3312.00]` (`00:51:45.00 -> 00:55:12.00`) | Est. `5.8s` (`14w`)
  > Countless defeats drain Cage completely, so he abandons the assault for a London pub.

- **[ORIG `o16` | `H19` Rank #19 — Patron <-> Cage]** | Source clip: `[3312.32 -> 3334.30]` (`00:55:12.32 -> 00:55:34.30`) | Trimmed: `18.72s` (`3` part(s): `[3312.32 -> 3324.80], [3326.10 -> 3328.57], [3330.50 -> 3334.27]`)
  - *Purpose*: Tension / Turning Point — In a London pub, a stranger calls Cage a coward seconds before sirens announce London's fall.
  - *Verbatim Audio*: "MAN 4: Shouldn't you be over there? / I've been over there. / More times than anybody. / As a matter of fact, I'm usually long dead by now. / Coward. / MAN 5: What's going on? / MAN 6: The power's gone."

- **[NARR `n37`]** | Source visual window: `[3340.00 -> 3433.80]` (`00:55:40.00 -> 00:57:13.80`) | Est. `5.8s` (`14w`)
  > Mimics hit London while Carter locates Curnera Dam, leaving Cage convinced escape is hopeless.

- **[ORIG `o17` | `H24` Rank #24 — Rita <-> Cage]** | Source clip: `[3434.10 -> 3445.30]` (`00:57:14.10 -> 00:57:25.30`) | Trimmed: `9.71s` (`2` part(s): `[3434.10 -> 3441.24], [3442.70 -> 3445.27]`)
  - *Purpose*: Emotional Beat — Exhausted after countless resets, Cage reveals Rita has already trained him.
  - *Verbatim Audio*: "You can do this. You can. / You keep coming here every day and I'll train you. / You already have."

### Section 7: Past the Beach to the Farmhouse Dead End

- **[NARR `n38`]** | Source visual window: `[3464.00 -> 3555.00]` (`00:57:44.00 -> 00:59:15.00`) | Est. `6.2s` (`15w`)
  > Master combat skills finally carry Cage and Rita past the dunes to a trailer park.

- **[NARR `n39`]** | Source visual window: `[3560.00 -> 3630.00]` (`00:59:20.00 -> 01:00:30.00`) | Est. `5.8s` (`14w`)
  > Rita lures Mimics toward an SUV so Cage can escape in a camper-towed minivan.

- **[NARR `n40`]** | Source visual window: `[3673.00 -> 3746.00]` (`01:01:13.00 -> 01:02:26.00`) | Est. `5.8s` (`14w`)
  > Along the French highway, Cage slips up and mentions a dead soldier named Hendricks.

- **[ORIG `o18` | `H03` Rank #03 — Rita <-> Cage]** | Source clip: `[3746.20 -> 3765.00]` (`01:02:26.20 -> 01:02:45.00`) | Trimmed: `16.85s` (`2` part(s): `[3746.20 -> 3753.84], [3755.78 -> 3764.99]`)
  - *Purpose*: Emotional Peak — Rita reveals why she keeps everyone at a distance: watching Hendricks die 300 times.
  - *Verbatim Audio*: "Don't ever mention his name again. / - Why? Are you... in love with him? - He's dead. / And I watched him die 300 times and I remember every detail. / I remember everything. So I don't need to talk about it."

- **[NARR `n41`]** | Source visual window: `[3835.00 -> 3960.00]` (`01:03:55.00 -> 01:06:00.00`) | Est. `6.2s` (`15w`)
  > At a quiet farmhouse, they find a grounded helicopter while Rita nurses a bleeding shoulder.

- **[NARR `n42`]** | Source visual window: `[3961.00 -> 4050.00]` (`01:06:01.00 -> 01:07:30.00`) | Est. `6.7s` (`16w`)
  > Cage stalls with three-sugar coffee until she catches on that he has lived this stop before.

- **[NARR `n43`]** | Source visual window: `[4051.00 -> 4098.00]` (`01:07:31.00 -> 01:08:18.00`) | Est. `6.7s` (`16w`)
  > Cage warns her of a buried ambush outside, yet Rita refuses to hide inside the cellar.

- **[ORIG `o19` | `H01` Rank #01 — Cage <-> Rita]** | Source clip: `[4098.30 -> 4118.12]` (`01:08:18.30 -> 01:08:38.12`) | Trimmed: `16.65s` (`3` part(s): `[4098.30 -> 4107.88], [4110.14 -> 4114.78], [4115.66 -> 4118.10]`)
  - *Purpose*: Emotional Peak — Farmhouse confession: Cage admits he cannot save her and wishes he did not know her.
  - *Verbatim Audio*: "I can't save you. / And if I go on and kill the Omega, you're dead. / Forever. / Why does it matter what happens to me? / I wish... / I didn't know you. / But I do."

- **[NARR `n44`]** | Source visual window: `[4125.00 -> 4225.00]` (`01:08:45.00 -> 01:10:25.00`) | Est. `5.8s` (`14w`)
  > Rita still starts the chopper, triggers the ambush, and whispers her middle name, Rose.

### Section 8: The Dam Trap and Storming Whitehall

- **[NARR `n45`]** | Source visual window: `[4233.00 -> 4331.00]` (`01:10:33.00 -> 01:12:11.00`) | Est. `6.2s` (`15w`)
  > Cage refuses to watch her die again, so he skips meeting Rita and deploys helmetless.

- **[NARR `n46`]** | Source visual window: `[4359.00 -> 4520.00]` (`01:12:39.00 -> 01:15:20.00`) | Est. `6.7s` (`16w`)
  > He flies solo to snowy Curnera Dam, where an Alpha pins him to drain his blood.

- **[NARR `n47`]** | Source visual window: `[4521.00 -> 4531.20]` (`01:15:21.00 -> 01:15:31.20`) | Est. `5.8s` (`14w`)
  > After drowning to reset, Cage reports back to Carter that the dam was empty.

- **[ORIG `o20` | `H11` Rank #11 — Cage <-> Carter]** | Source clip: `[4531.36 -> 4550.72]` (`01:15:31.36 -> 01:15:50.72`) | Trimmed: `19.35s` (`1` part(s): `[4531.36 -> 4550.71]`)
  - *Purpose*: Plot Twist — Cage uncovers that the mountain dam vision was an Omega ambush for his blood.
  - *Verbatim Audio*: "CAGE: My guess is it never was. / They knew we were coming. They ambushed us. / The visions were a trap. / Just like Rita's visions were a trap at Verdun. / It could have killed me, but it didn't. It was after my blood. / So they know who you are. They... / They want their power back."

- **[NARR `n48`]** | Source visual window: `[4558.00 -> 4649.00]` (`01:15:58.00 -> 01:17:29.00`) | Est. `5.8s` (`14w`)
  > Carter unveils a transponder inside Brigham's Whitehall safe that tracks the Omega through Cage.

- **[NARR `n49`]** | Source visual window: `[4650.00 -> 4681.50]` (`01:17:30.00 -> 01:18:01.50`) | Est. `6.2s` (`15w`)
  > Cage and Rita bluff into Whitehall so Cage can prove tomorrow's defeat to the general.

- **[ORIG `o21` | `H21` Rank #21 — Cage <-> Brigham]** | Source clip: `[4681.96 -> 4697.45]` (`01:18:01.96 -> 01:18:17.45`) | Trimmed: `13.78s` (`2` part(s): `[4681.96 -> 4692.44], [4694.14 -> 4697.44]`)
  - *Purpose*: Clever Payoff — Cage predicts Beaumont's delayed flight call to force Brigham to listen.
  - *Verbatim Audio*: "[PHONE RINGS] / Tell him you'll call back. / Tell who? / Major General Beaumont, calling from Halifax. His plane's just been delayed. Bad weather. / Yes. / Thank you, Beaumont. I'll call you back."

- **[NARR `n50`]** | Source visual window: `[4728.00 -> 4882.00]` (`01:18:48.00 -> 01:21:22.00`) | Est. `6.2s` (`15w`)
  > Cage exposes private facts to secretary Iris as well, forcing Brigham to surrender the device.

### Section 9: One Life Left and Recruiting J Squad

- **[NARR `n51`]** | Source visual window: `[4886.00 -> 4935.50]` (`01:21:26.00 -> 01:22:15.50`) | Est. `5.8s` (`14w`)
  > Guards chase them outside Whitehall, so Cage stabs the transponder straight into his thigh.

- **[ORIG `o22` | `H22` Rank #22 — Cage <-> Rita]** | Source clip: `[4935.68 -> 4955.90]` (`01:22:15.68 -> 01:22:35.90`) | Trimmed: `15.15s` (`2` part(s): `[4935.68 -> 4948.73], [4953.78 -> 4955.88]`)
  - *Purpose*: Climax Setup — Transponder vision pinpoints the Omega inside a flooded garage beneath the Louvre.
  - *Verbatim Audio*: "CAGE: It's the Louvre. / RITA: Where? Where are you? / CAGE: I'm inside now. It's flooded. / Now I'm going down. I'm in a garage. A garage underneath the museum. / RITA: The Omega. Can you see it? / It's in Paris."

- **[NARR `n52`]** | Source visual window: `[4960.00 -> 5046.00]` (`01:22:40.00 -> 01:24:06.00`) | Est. `5.8s` (`14w`)
  > An armored truck smashes their car, and doctors treat unconscious Cage with fresh blood.

- **[NARR `n53`]** | Source visual window: `[5072.00 -> 5095.50]` (`01:24:32.00 -> 01:24:55.50`) | Est. `6.2s` (`15w`)
  > Rita breaks free and storms his hospital room ready to reset him on the spot.

- **[ORIG `o23` | `H05` Rank #05 — Rita <-> Cage]** | Source clip: `[5095.60 -> 5113.50]` (`01:24:55.60 -> 01:25:13.50`) | Trimmed: `14.98s` (`2` part(s): `[5095.60 -> 5101.84], [5104.74 -> 5113.48]`)
  - *Purpose*: Reversal / Crisis — Hospital blood transfusion strips Cage's reset power permanently.
  - *Verbatim Audio*: "- Sorry, Cage. - No! Whoa. Wait! Wait! / I'm out. I'm out. They gave me blood. / I lost the power. / I feel it. / I can't reset the day anymore."

- **[NARR `n54`]** | Source visual window: `[5127.00 -> 5238.50]` (`01:25:27.00 -> 01:27:18.50`) | Est. `6.2s` (`15w`)
  > With under three hours before Downfall launches, Cage exposes J Squad's secrets, yet they balk.

- **[ORIG `o24` | `H17` Rank #17 — Cage -> J Squad]** | Source clip: `[5239.00 -> 5258.55]` (`01:27:19.00 -> 01:27:38.55`) | Trimmed: `16.72s` (`2` part(s): `[5239.00 -> 5244.37], [5247.18 -> 5258.52]`)
  - *Purpose*: Character / Rally — J Squad refuses a stranger until Cage steps aside to unveil Rita, the Angel of Verdun.
  - *Verbatim Audio*: "I don't expect you to follow me. / I expect you to follow her. / - That's the Full Metal Bitch. - CAGE: J Squad. / This is Rita Vrataski. / - Otherwise known as... - KUNTZ: Yeah, yeah. / The Angel of Verdun."

- **[NARR `n55`]** | Source visual window: `[5278.00 -> 5365.00]` (`01:27:58.00 -> 01:29:25.00`) | Est. `5.8s` (`14w`)
  > Cage warns the squad never to kill an Alpha during the raid toward Paris.

- **[NARR `n56`]** | Source visual window: `[5366.00 -> 5412.00]` (`01:29:26.00 -> 01:30:12.00`) | Est. `5.8s` (`14w`)
  > Anti-aircraft beams rip the dropship over the city, killing Kimmel while Cage ejects Rita.

### Section 10: The Louvre Sacrifice and a New Tomorrow

- **[NARR `n57`]** | Source visual window: `[5425.00 -> 5600.00]` (`01:30:25.00 -> 01:33:20.00`) | Est. `6.2s` (`15w`)
  > Cage, Rita, Ford, Skinner, and injured Griff regroup near the Louvre with almost no ammunition.

- **[NARR `n58`]** | Source visual window: `[5605.00 -> 5685.00]` (`01:33:25.00 -> 01:34:45.00`) | Est. `7.5s` (`18w`)
  > Because Griff cannot keep up, he and Skinner hold the courtyard while the others hotwire a wrecked dropship.

- **[ORIG `o25` | `H28` Rank #28 — Griff -> Ford / Skinner]** | Source clip: `[5685.36 -> 5697.00]` (`01:34:45.36 -> 01:34:57.00`) | Trimmed: `8.38s` (`2` part(s): `[5685.36 -> 5691.33], [5694.58 -> 5696.98]`)
  - *Purpose*: Sacrifice — Injured Griff and Skinner stay behind to buy the final three time to breach the Louvre.
  - *Verbatim Audio*: "GRIFF: Go, brother. You gotta go, man. / I'll see you in the next life. / Bollocks."

- **[NARR `n59`]** | Source visual window: `[5705.00 -> 5880.00]` (`01:35:05.00 -> 01:38:00.00`) | Est. `6.7s` (`16w`)
  > Cage and Rita ram straight through the glass pyramid, ending up alone inside the flooded vault.

- **[NARR `n60`]** | Source visual window: `[5905.00 -> 5948.50]` (`01:38:25.00 -> 01:39:08.50`) | Est. `6.2s` (`15w`)
  > Cage offers to lure away a guarding Alpha so Rita can destroy the Omega core.

- **[ORIG `o26` | `H06` Rank #06 — Rita <-> Cage]** | Source clip: `[5948.64 -> 5963.20]` (`01:39:08.64 -> 01:39:23.20`) | Trimmed: `14.55s` (`1` part(s): `[5948.64 -> 5963.19]`)
  - *Purpose*: Emotional / Climax — Vault showdown: Rita insists neither will survive and sends Cage with the grenades.
  - *Verbatim Audio*: "No. You won't make it 10 feet before that thing kills you, Cage. / - I can do it. - Take the grenades. / I can do it. / Listen to me. Listen to me. / Neither one of us is getting out of here."

- **[NARR `n61`]** | Source visual window: `[5965.00 -> 5985.00]` (`01:39:25.00 -> 01:39:45.00`) | Est. `5.8s` (`14w`)
  > Cage accepts her sacrifice, and they share one quiet farewell before she draws fire.

- **[ORIG `o27` | `H15` Rank #15 — Rita -> Cage]** | Source clip: `[5985.36 -> 6001.30]` (`01:39:45.36 -> 01:40:01.30`) | Trimmed: `12.11s` (`2` part(s): `[5985.36 -> 5990.70], [5994.50 -> 6001.27]`)
  - *Purpose*: Emotional Farewell — Rita thanks Cage and wishes she had known him better before facing the Alpha.
  - *Verbatim Audio*: "Thank you... / for getting me this far. / You're a good man, Cage. / I wish I had the chance to know you better."

- **[NARR `n62`]** | Source visual window: `[6010.00 -> 6175.00]` (`01:40:10.00 -> 01:42:55.00`) | Est. `6.7s` (`16w`)
  > Rita draws the Alpha away and falls while Cage dives underwater, detonating grenades inside the Omega.

- **[NARR `n63`]** | Source visual window: `[6176.00 -> 6225.00]` (`01:42:56.00 -> 01:43:45.00`) | Est. `6.2s` (`15w`)
  > Glowing blue Omega energy floods into Cage, snapping him awake in London one day earlier.

- **[NARR `n64`]** | Source visual window: `[6226.00 -> 6264.00]` (`01:43:46.00 -> 01:44:24.00`) | Est. `5.8s` (`14w`)
  > Live television broadcasts announce that an energy surge in Paris collapsed the Mimic army.

- **[NARR `n65`]** | Source visual window: `[6265.00 -> 6333.40]` (`01:44:25.00 -> 01:45:33.40`) | Est. `5.8s` (`14w`)
  > Cage passes a healthy J Squad on tarmac drills and seeks out Rita again.

- **[ORIG `o28` | `H27` Rank #27 — Rita -> Cage]** | Source clip: `[6333.50 -> 6346.20]` (`01:45:33.50 -> 01:45:46.20`) | Trimmed: `10.34s` (`2` part(s): `[6333.50 -> 6342.58], [6344.90 -> 6346.17]`)
  - *Purpose*: Ending Payoff — Restored to his officer rank, Cage gets Rita's gruff gym greeting and chuckles.
  - *Verbatim Audio*: "Yes? / What do you want? / [CHUCKLES]"

- **[NARR `n66`]** | Source visual window: `[6346.50 -> 6355.00]` (`01:45:46.50 -> 01:45:55.00`) | Est. `5.8s` (`14w`)
  > For the first time, tomorrow belongs to them before she ever knows his name.

---

## 4. Section 4 Read-Through Revision Log (`references/long-form-script.md`)

1. **Clarity & Continuity**:
   - Introduced every character and key concept prior to original audio (`General Brigham`, `Operation Downfall`, `Exosuit`, `Master Sergeant Farell`, `J Squad`, `Sergeant Rita Vrataski`, `Dr. Carter`, `Omega`, `Curnera Dam`, `Hendricks`, `Secretary Iris`, `the Louvre`).
   - Added explicit setup before `H11` (`n47` reporting the empty dam) so Cage's opening line `"My guess is it never was"` has immediate context.
   - Added explicit setup before `H01` (`n43` explaining Rita refuses the cellar against the yard ambush) so Cage's plea `"I can't save you"` lands without confusion.
   - Named all Section 10 courtyard survivors (`Cage, Rita, Ford, Skinner, and injured Griff`) in `n57` prior to `H28` (`o25`).
   - Kept Hook clip `H02` (`[1840.08 -> 1860.00]`) and Hook picture windows (`[156.0 -> 210.0]`, `[1485.0 -> 1524.5]`, `[1860.5 -> 1869.5]`) isolated from all main-body narration windows and clips.
2. **One Beat per Sentence & Person-First Order**:
   - Rewrote front-loaded participial modifiers (`"Subdued by guards..."`, `"Cornered in a crater..."`, `"Too crippled to keep up..."`, `"Knowing neither..."`) into active subject-verb-object sentences (`n10`, `n19`, `n58`, `n61`).
   - Split multi-beat transitions in Sections 3, 4, 5, 7, 8, and 10 (`n19`/`n20`, `n24`/`n25`, `n29`/`n30`, `n42`/`n43`, `n46`/`n47`, `n63`/`n64`) so each sentence delivers one clear beat.
3. **Fact Check Against `MEDIA_NOTES.md` & `transcript.json`**:
   - Replaced unverified `"tasered"` and `"radio"` wording with visually verified `"arrest"` (`w02` tile 14) and `"live television broadcasts"` (`w23` tile 6).
   - Removed inference about Ford's unshown moment of death and phrased `n59` factually (`"ending up alone inside the flooded vault"`).
   - Phrased `n61` around the visually verified quiet farewell rather than unconfirmed close-angle contact.
4. **Original-Audio Checks**:
   - Verified all 28 active clips via `plan.py`'s `orig_parts()`: zero overlaps, zero mid-word boundary spills, pause-trimmed durations strictly `8.38s` to `19.92s`, and `H27` cleanly ending at `6346.20s` ahead of the `6346.50s` end-title cut.
   - Adjusted `n43` and `n61` so lead-ins set pressure without spoiling the clip and follow-ups do not echo spoken lines (`"Neither one of us is getting out of here"`).
5. **De-visualize & Phrasing Variety**:
   - Stripped camera/glance play-by-play verbs (`"walks past"` -> `"skips meeting Rita"`; `"walks into"` -> `"seeks out Rita again"`) and varied section openings across all 10 acts.
