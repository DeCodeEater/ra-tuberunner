# Recap Script: Edge of Tomorrow (2014) — V3 Extended Action Cut

## 1. Production & Timing Summary
- **Source Footage**: `D:\Movies\Movies\Edge Of Tomorrow 2014 1080p DS4K SDR BluRay x265 10bit H.mkv` (`1920x1080`, `29.97 fps`, `16:9` container with theatrical `~2.39:1` letterbox bars; `viewport.fit = "cover"`).
- **Timing Model**: Empirical Fish Audio baseline (`220 wpm` / `~3.67 words/sec` + `0.25s` pad per narration block, calibrated from v2 TTS measurements); original-audio clips measured via `plan.py`'s `orig_parts()`.
- **Estimated Total Runtime**: `1636.0s` (`27.27 min`, `27:16.0`) — strictly inside the `25:00–30:00` target.
- **Opening Hook Duration**: `31.1s` (`7.00s` pure original movie audio cold open around `52:17` + `46w` intense action narration + `10.98s` airborne Mimic combat).
- **Balance**: Narration `555.1s` (`33.9%`, `90` blocks / `1953` words) vs. Original Movie Audio `1080.9s` (`66.1%`, `63` intact clips).
- **On-Screen Subtitles**: Disabled (`none` — do not render subtitles on screen yet).
- **Audio Mix**: Original movie audio retained (`audio: keep`) with narration-only ducking during `NARR` blocks and zero external BGM.

### Section Timing Breakdown
| Segment | Narr Blocks | Words | Est. Narration | Orig/Action Clips | Trimmed Orig Audio | Segment Total |
|---|---|---|---|---|---|---|
| Opening Hook | 2 | 46 | 13.0s | 2 | 18.02s | 31.1s |
| Section 1: The PR Major Blackmails the Wrong General | 9 | 173 | 49.4s | 7 | 123.52s | 173.0s |
| Section 2: Branded a Deserter in J Squad | 8 | 150 | 42.9s | 5 | 91.02s | 133.9s |
| Section 3: The Beach Ambush and the Blue Alpha | 14 | 266 | 76.0s | 4 | 64.50s | 140.5s |
| Section 4: Trapped in Yesterday Until Rita Sees Proof | 6 | 132 | 37.5s | 6 | 117.35s | 154.9s |
| Section 5: The Mimic Hive Mind and Verdun's Trap | 8 | 176 | 50.0s | 7 | 131.20s | 181.2s |
| Section 6: Brutal Training, Visions, and London's Fall | 9 | 216 | 61.2s | 8 | 147.95s | 209.1s |
| Section 7: Past the Beach to the Farmhouse Dead End | 9 | 210 | 59.5s | 5 | 80.01s | 139.5s |
| Section 8: The Dam Trap and Storming Whitehall | 7 | 155 | 44.0s | 6 | 102.60s | 146.6s |
| Section 9: One Life Left and Recruiting J Squad | 7 | 172 | 48.7s | 5 | 85.22s | 133.9s |
| Section 10: The Louvre Sacrifice and a New Tomorrow | 11 | 257 | 72.8s | 8 | 119.52s | 192.4s |
| **Total** | **90** | **1953** | **555.1s** | **63** | **1080.91s** | **1636.0s (27.27 min)** |

---

## 2. How to Read This Script
- **NARR (`n01`–`n90`)**: Spoken by the Fish Audio narrator while matched movie footage plays underneath (ducked original audio). Every `NARR` block carries a tight `Source visual window` and an explicit `Visual Cue` so Phase 4 matches each clause 1:1.
- **ORIG (`o01`–`o63`)**: Intact movie clips (`audio: keep` at full volume) capturing key actor exchanges, dark humor, and pure Mimic/combat showcases (`o01`, `o02`, `o36`, `o58`).
- **On-Screen Subtitles**: Intentionally omitted for this pass per user instruction.

---

## 3. Chronological Script (Narration & Original-Audio Clips)

### Opening Hook

- **[ORIG `o01` | `H01_HOOK` — Cage / Rita (Combat)]** | Source clip: `[3135.75 -> 3142.80]` (`00:52:15.75 -> 00:52:22.80`) | Trimmed: `7.04s` (`1` part(s): `[3135.75 -> 3142.79]`)
  - *Purpose*: Action Cold Open — First 7 seconds pure original movie audio around 52:17: Cage and Rita blasting Mimics across the burning beach.
  - *Verbatim Audio*: "CAGE: Hold on! Now, remember: / Across the trench, 12:00!"

- **[NARR `n01`]** | Source visual window: `[3143.00 -> 3158.00]` (`00:52:23.00 -> 00:52:38.00`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: Rita sprinting past beach fireballs, Mimic tentacles lunging at Cage across craters
  > No safety net. No escape. Just one untrained soldier thrown into a brutal war against alien Mimics that anticipate every single move humanity makes.

- **[ORIG `o02` | `H02_HOOK` — Beach Combat (No Dialogue)]** | Source clip: `[3446.50 -> 3457.50]` (`00:57:26.50 -> 00:57:37.50`) | Trimmed: `10.98s` (`1` part(s): `[3446.50 -> 3457.48]`)
  - *Purpose*: Action / Mimic Showcase — Cage airborne in his Exosuit firing downward at swarming Mimics alongside Rita amidst beach explosions.
  - *Verbatim Audio*: "[Pure action / combat & Mimic SFX — no dialogue]"

- **[NARR `n02`]** | Source visual window: `[3158.50 -> 3171.00]` (`00:52:38.50 -> 00:52:51.00`) | Est. `6.2s` (`22w`)
  - *Visual Cue*: Artillery shattering the trench while Cage and Rita fight through Mimic swarms
  > Every time he dies in battle, the clock snaps back to yesterday. How many brutal deaths will it take to survive tomorrow?

### Section 1: The PR Major Blackmails the Wrong General

- **[NARR `n03`]** | Source visual window: `[37.60 -> 72.90]` (`00:00:37.60 -> 00:01:12.90`) | Est. `4.6s` (`16w`)
  - *Visual Cue*: News montage: Hamburg meteor impact, Mimics swarming Europe, casualty maps
  > Five years ago, an alien meteor hit Germany. Since then, creatures called Mimics have overrun Europe.

- **[NARR `n04`]** | Source visual window: `[73.00 -> 105.00]` (`00:01:13.00 -> 00:01:45.00`) | Est. `6.2s` (`22w`)
  - *Visual Cue*: General Brigham warning on TV; Verdun battlefield news clips of Exosuit soldiers fighting Mimics
  > After five years of slaughter, humanity finally wins a single battle at Verdun—thanks to new Exosuit armor and one soldier, Rita Vrataski.

- **[ORIG `o03` | `H02` — TV Anchors]** | Source clip: `[105.20 -> 123.27]` (`00:01:45.20 -> 00:02:03.27`) | Trimmed: `18.05s` (`1` part(s): `[105.20 -> 123.25]`)
  - *Purpose*: Worldbuilding — Global broadcasts hail Rita Vrataski as the Angel of Verdun after killing hundreds of Mimics on day one.
  - *Verbatim Audio*: "Look at Rita Vrataski, the Angel of Verdun. / WOMAN 5: They're calling her the Angel of Verdun. / She is seen as the new hope for this war. / WOMAN 6: It's extraordinary. / With the new jacket technology and limited training... / Rita Vrataski was able to kill... / hundreds of mimics on only her first day. / MAN 10: Is the tide of this war changing?"

- **[NARR `n05`]** | Source visual window: `[124.00 -> 162.00]` (`00:02:04.00 -> 00:02:42.00`) | Est. `7.3s` (`26w`)
  - *Visual Cue*: Exosuit spotlight display; Cage on CNN selling the war before monitor wall
  > Now seventeen nations launch Operation Downfall, the largest mechanized invasion in history. And Major William Cage is the sleek PR officer selling it on every channel.

- **[NARR `n06`]** | Source visual window: `[175.00 -> 250.80]` (`00:02:55.00 -> 00:04:10.80`) | Est. `7.6s` (`27w`)
  - *Visual Cue*: Helicopter flying past Big Ben into Trafalgar Square; Cage entering Brigham's tactical map room
  > Cage steps off a helicopter in London expecting another press briefing. Instead, General Brigham pulls him into headquarters and admits thousands of soldiers are about to die.

- **[ORIG `o04` | `H03` — Brigham -> Cage]** | Source clip: `[250.96 -> 262.80]` (`00:04:10.96 -> 00:04:22.80`) | Trimmed: `11.81s` (`1` part(s): `[250.96 -> 262.77]`)
  - *Purpose*: Setup / Stakes — Brigham admits body bags will come home and says people will look for someone to blame.
  - *Verbatim Audio*: "A lot of good soldiers are gonna die tomorrow, major. / When all the smoke clears... / and the body bags start coming home, people look for someone to blame... / someone like me. / Ideally, I'd prefer a different scenario."

- **[NARR `n07`]** | Source visual window: `[263.00 -> 283.50]` (`00:04:23.00 -> 00:04:43.50`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: Cage smiling smoothly in Brigham's office, pitching a political career
  > Cage offers to spin the carnage into a heroic career in politics. Brigham cuts him off cold.

- **[ORIG `o05` | `H04` — Brigham <-> Cage]** | Source clip: `[283.76 -> 302.80]` (`00:04:43.76 -> 00:05:02.80`) | Trimmed: `17.92s` (`2` part(s): `[283.76 -> 295.67], [296.78 -> 302.79]`)
  - *Purpose*: Inciting Conflict — Brigham orders the terrified PR major onto the first invasion wave in France in one hour.
  - *Verbatim Audio*: "You misunderstand. I didn't ask you here to sell me. Sell the invasion. / Okay. / You ship for the coast in one hour. Your camera crew is standing by. / You'll be on the beach with the first wave. / I'm sorry, the first wave? The beach? You mean the front? / France."

- **[NARR `n08`]** | Source visual window: `[303.00 -> 331.50]` (`00:05:03.00 -> 00:05:31.50`) | Est. `6.0s` (`21w`)
  - *Visual Cue*: Cage nervously chuckling and admitting he only did college ROTC to keep his ad firm
  > Cage tries to laugh it off. He joined ROTC in college and wound up in uniform only to avoid real combat.

- **[ORIG `o06` | `H05` — Cage <-> Brigham]** | Source clip: `[331.84 -> 347.72]` (`00:05:31.84 -> 00:05:47.72`) | Trimmed: `15.85s` (`1` part(s): `[331.84 -> 347.69]`)
  - *Purpose*: Character / Comedy — Cage insists he is not a soldier and cannot stand the sight of a paper cut.
  - *Verbatim Audio*: "I'm not a soldier, really. / No, of course you're not. / I'm embedding you with several hundred thousand who are. / While it is an honor, I'm afraid I'm gonna have to decline. / Can't stand the sight of blood. Not so much as a paper cut."

- **[NARR `n09`]** | Source visual window: `[353.00 -> 363.90]` (`00:05:53.00 -> 00:06:03.90`) | Est. `3.8s` (`13w`)
  - *Visual Cue*: Cage awkwardly trying to name other officers to take his place
  > He scrambles to recommend other officers for the job, but Brigham isn't asking.

- **[ORIG `o07` | `H06` — Brigham <-> Cage]** | Source clip: `[363.96 -> 383.01]` (`00:06:03.96 -> 00:06:23.01`) | Trimmed: `18.39s` (`2` part(s): `[363.96 -> 367.10], [367.74 -> 382.99]`)
  - *Purpose*: Authority / Reversal — Brigham declares it an order and reveals he already had Cage transferred under his command.
  - *Verbatim Audio*: "It's not an offer, major. It's an order. / General, I am an officer in the United States military. / - You don't even have the authority. - I have spoken to your CO. / You are now under my command. / You will retain your present rank of course. / My secretary has all the details."

- **[NARR `n10`]** | Source visual window: `[384.00 -> 414.20]` (`00:06:24.00 -> 00:06:54.20`) | Est. `5.4s` (`19w`)
  - *Visual Cue*: Brigham dismissing Cage; Cage turning back at the door to remind Brigham of his TV reach
  > Dismissed and cornered, Cage turns back at the door and reminds Brigham that he just inspired millions to enlist.

- **[ORIG `o08` | `H07` — Cage <-> Brigham]** | Source clip: `[414.36 -> 443.17]` (`00:06:54.36 -> 00:07:23.17`) | Trimmed: `26.43s` (`2` part(s): `[414.36 -> 430.78], [433.14 -> 443.15]`)
  - *Purpose*: Blackmail — Cage threatens to blame Brigham on air when the body bags return rather than film the beach.
  - *Verbatim Audio*: "And when the body bags come home and they're looking... / for someone to blame, how hard do you think it would be... / for me to convince people to blame you? / I'd imagine the general would prefer to avoid that. / Are you blackmailing me, major? / I would prefer... / not to be filming acts of heroism and valor on that beach tomorrow."

- **[NARR `n11`]** | Source visual window: `[444.00 -> 456.00]` (`00:07:24.00 -> 00:07:36.00`) | Est. `3.5s` (`12w`)
  - *Visual Cue*: Brigham staring coldly across his desk at Cage
  > Cage thinks he just won the standoff. General Brigham doesn't even blink.

- **[ORIG `o09` | `H08` — Brigham <-> Cage]** | Source clip: `[456.08 -> 476.15]` (`00:07:36.08 -> 00:07:56.15`) | Trimmed: `15.08s` (`3` part(s): `[456.08 -> 458.48], [459.70 -> 465.11], [468.86 -> 476.13]`)
  - *Purpose*: Reversal / Arrest — Brigham smoothly says 'You won't be' and orders guards to arrest Cage outside the door.
  - *Verbatim Audio*: "You won't be. / I'm glad we could, uh, work this out. / Now if you'll excuse me, general. I... / Thank you. / [CHATTERING] / Arrest this man. / What?"

### Section 2: Branded a Deserter in J Squad

- **[NARR `n12`]** | Source visual window: `[478.00 -> 485.00]` (`00:07:58.00 -> 00:08:05.00`) | Est. `4.3s` (`15w`)
  - *Visual Cue*: MPs grabbing at Cage in the Whitehall hall; Cage sprinting down the corridor
  > Cage bolts down the Whitehall corridor, shoving past officers as military police sprint after him.

- **[NARR `n13`]** | Source visual window: `[485.00 -> 486.80]` (`00:08:05.00 -> 00:08:06.80`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: MP raising yellow-and-black taser in hallway; Cage getting tasered and knocked out
  > An MP corners him in the hall, raises a taser, and drops Cage unconscious on the spot.

- **[NARR `n14`]** | Source visual window: `[487.00 -> 505.00]` (`00:08:07.00 -> 00:08:25.00`) | Est. `4.6s` (`16w`)
  - *Visual Cue*: Cage lying handcuffed on gray duffel bags at Heathrow tarmac, slowly blinking awake
  > Hours later, Cage wakes up bruised and handcuffed on a pile of duffel bags at Heathrow.

- **[ORIG `o10` | `H09` — Farell / Cage / Sergeant]** | Source clip: `[541.56 -> 566.45]` (`00:09:01.56 -> 00:09:26.45`) | Trimmed: `24.86s` (`1` part(s): `[541.56 -> 566.42]`)
  - *Purpose*: Arrival / Conflict — Master Sergeant Farell steps in, telling Cage there are no officers in processing.
  - *Verbatim Audio*: "FARELL: Hold up there, sergeant. / Can I help you, sir? / Where the hell am I, sergeant? / Forward Operating Base Heathrow. / You just came in with the fresh recruits. / Do I strike you as a fresh recruit? / No, sir, you do not. / My name is Major William Cage. / - I'm an American officer. - Officer? / This is processing. / There's no officers here. I got this, sergeant."

- **[NARR `n15`]** | Source visual window: `[567.00 -> 628.00]` (`00:09:27.00 -> 00:10:28.00`) | Est. `5.2s` (`18w`)
  - *Visual Cue*: Farell walking Cage past rows of tilt-rotor dropships and yellow barracks trailers
  > Farell marches him past rows of parked dropships, shrugging off Cage's demands for a phone call to Washington.

- **[NARR `n16`]** | Source visual window: `[634.00 -> 669.00]` (`00:10:34.00 -> 00:11:09.00`) | Est. `5.2s` (`18w`)
  - *Visual Cue*: Farell inspecting Cage's yellow transfer card outside the barracks door
  > Cage still assumes it's a paperwork mix-up, right until Farell stops outside the barracks and opens his file.

- **[ORIG `o11` | `H10` — Farell -> Cage]** | Source clip: `[670.16 -> 688.80]` (`00:11:10.16 -> 00:11:28.80`) | Trimmed: `18.62s` (`1` part(s): `[670.16 -> 688.78]`)
  - *Purpose*: Confrontation — Farell reads the fabricated deserter file and strips Cage down to Private Cage.
  - *Verbatim Audio*: "Says here you're a deserter. / It says here you were caught impersonating an officer. It says here... / you'd likely try to make an outside call, compromise security of this operation. / Anything to get out of combat duty tomorrow. / But that's not gonna happen. / Ever. / Private Cage."

- **[NARR `n17`]** | Source visual window: `[690.00 -> 767.50]` (`00:11:30.00 -> 00:12:47.50`) | Est. `5.4s` (`19w`)
  - *Visual Cue*: Dim J Squad barracks interior; Farell introducing Private Cage to Kimmel, Nance, Griff, Skinner, and Ford
  > Farell shoves the freshly demoted private inside and dumps him on J Squad, a loud, battle-hardened crew of misfits.

- **[ORIG `o12` | `H11` — Farell / J Squad]** | Source clip: `[768.04 -> 784.05]` (`00:12:48.04 -> 00:13:04.05`) | Trimmed: `15.98s` (`1` part(s): `[768.04 -> 784.02]`)
  - *Purpose*: Squad Dynamic — Farell drills J Squad on their motto: through readiness and discipline, they are masters of their fate.
  - *Verbatim Audio*: "FARELL: And what is my definitive position on the concept of fate, chorus? / ALL: Through readiness and discipline, we are masters of our fate. / FARELL: You might call that notion ironic. / But trust me, you'll come around."

- **[ORIG `o13` | `H12` — Farell -> J Squad / Cage]** | Source clip: `[785.60 -> 804.96]` (`00:13:05.60 -> 00:13:24.96`) | Trimmed: `19.35s` (`1` part(s): `[785.60 -> 804.95]`)
  - *Purpose*: Ultimatum — Farell orders J Squad to make Cage combat ready by dawn and beat him if he tries to run.
  - *Verbatim Audio*: "Private Cage is a deserter. / I'm making you all personally responsible for his deliverance. / He will be combat ready at 0600 tomorrow. / Combat ready? / FARELL: Cage is under the delusion he does not belong here. / We must dissuade him of this delusion. / If he tries to run, feel free to dissuade him until he can't piss standing up."

- **[NARR `n18`]** | Source visual window: `[840.00 -> 900.00]` (`00:14:00.00 -> 00:15:00.00`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Alarm wailing at dawn; soldiers strapping Cage into cramped yellow/black Exosuit rigging stall
  > At dawn, there is no training. Soldiers simply clamp Cage into a heavy steel combat Exosuit and lock the harness.

- **[ORIG `o14` | `H13` — Cage <-> Griff]** | Source clip: `[919.96 -> 932.20]` (`00:15:19.96 -> 00:15:32.20`) | Trimmed: `12.21s` (`1` part(s): `[919.96 -> 932.17]`)
  - *Purpose*: Comedy / Setup — Locked inside his Exosuit, Cage nervously admits he has no idea where the weapon safety is.
  - *Verbatim Audio*: "Just think about this, man. I could hurt somebody with it. / Not with the safety on, you won't. / But... / - Where is the safety? - MAN 2: Exactly."

- **[NARR `n19`]** | Source visual window: `[940.00 -> 985.00]` (`00:15:40.00 -> 00:16:25.00`) | Est. `7.6s` (`27w`)
  - *Visual Cue*: Exosuit platoon marching across tarmac as Rita Vrataski strides past in red-striped armor
  > As J Squad marches out, Rita Vrataski walks right past them in her red-striped armor. Farell tells Griff to look after Cage, muttering it won't take long.

### Section 3: The Beach Ambush and the Blue Alpha

- **[NARR `n20`]** | Source visual window: `[1000.00 -> 1068.50]` (`00:16:40.00 -> 00:17:48.50`) | Est. `7.3s` (`26w`)
  - *Visual Cue*: Armored troops boarding tilt-rotor dropships; fleet crossing White Cliffs of Dover; Farell briefing squad
  > The invasion fleet lifts off and roars across the English Channel, as Farell reminds the troops that if they lose today, humanity won't get another chance.

- **[ORIG `o15` | `H14` — Skinner -> Cage]** | Source clip: `[1070.12 -> 1085.55]` (`00:17:50.12 -> 00:18:05.55`) | Trimmed: `15.42s` (`1` part(s): `[1070.12 -> 1085.54]`)
  - *Purpose*: Dark Humor — Skinner jokes there is already a dead guy in Cage's Exosuit and warns him nobody will watch his back.
  - *Verbatim Audio*: "SKINNER: Oi! / Oi, mate! I think there's something wrong with your suit. / Yeah. There's a dead guy in it. / [ALL LAUGHING] / Hey, watch your back out there, sir. / No one else will."

- **[NARR `n21`]** | Source visual window: `[1095.00 -> 1126.00]` (`00:18:15.00 -> 00:18:46.00`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Cage hanging in ceiling rack clutching orange release tab, panicking over weapon safety
  > Suspended from the ceiling racks, Cage frantically asks Griff how to turn off his rifle's safety as warning sirens scream.

- **[NARR `n22`]** | Source visual window: `[1132.00 -> 1143.80]` (`00:18:52.00 -> 00:19:03.80`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: Dropship wing and hull erupting in flames from anti-aircraft flak mid-air
  > Before they even reach the sand, enemy fire rips the dropship open in a wall of flames.

- **[ORIG `o16` | `H15` — Farell / Cage]** | Source clip: `[1144.00 -> 1160.00]` (`00:19:04.00 -> 00:19:20.00`) | Trimmed: `8.07s` (`2` part(s): `[1144.00 -> 1148.74], [1156.66 -> 1160.00]`)
  - *Purpose*: Dropship Explosion & Drop — Farell shouts 'Cage! Drop or die!' as Cage plunges screaming out of the burning ship.
  - *Verbatim Audio*: "Cage! Drop or die! / [CAGE YELLING]"

- **[NARR `n23`]** | Source visual window: `[1160.50 -> 1185.00]` (`00:19:20.50 -> 00:19:45.00`) | Est. `4.3s` (`15w`)
  - *Visual Cue*: Cage and flaming dropship wreckage plummeting through the sky toward the smoky beach
  > Cage tumbles helplessly through burning wreckage and flak, slamming hard onto the smoke-choked French sand.

- **[NARR `n24`]** | Source visual window: `[1191.00 -> 1230.00]` (`00:19:51.00 -> 00:20:30.00`) | Est. `4.6s` (`16w`)
  - *Visual Cue*: Kimmel cheering on landing; Cage's wrist UI flashing Japanese 'Select language' after impact
  > Kimmel cheers that they made it, while Cage's hard crash scrambles his suit computer into Japanese.

- **[NARR `n25`]** | Source visual window: `[1232.00 -> 1265.00]` (`00:20:32.00 -> 00:21:05.00`) | Est. `4.1s` (`14w`)
  - *Visual Cue*: Crashing dropships and explosions tossing Exosuit soldiers across the sand all around Cage
  > Seconds later, dropships explode overhead and soldiers drop all around him across the beach.

- **[NARR `n26`]** | Source visual window: `[1290.00 -> 1338.50]` (`00:21:30.00 -> 00:22:18.50`) | Est. `7.1s` (`25w`)
  - *Visual Cue*: Mimics tearing through landing troops; soldiers blown into the air as Cage scrambles backward
  > Artillery and Mimics shred the landing zone before the troops can even form a line. Panicking, Cage does the only thing he knows. He runs.

- **[ORIG `o17` | `H16` — Farell / Soldiers]** | Source clip: `[1339.28 -> 1352.86]` (`00:22:19.28 -> 00:22:32.86`) | Trimmed: `13.55s` (`1` part(s): `[1339.28 -> 1352.83]`)
  - *Purpose*: Combat Shock — Farell blocks retreating Cage as terrified soldiers realize the Mimics anticipated the invasion.
  - *Verbatim Audio*: "FARELL: Private Cage! / You're going the wrong way. / You're gonna miss your moment. / What the hell? / They're not supposed to know we're coming. / We walked into a slaughterhouse, man. / It's a slaughterhouse!"

- **[ORIG `o18` | `H17` — Cage / Nance / Farell]** | Source clip: `[1353.32 -> 1380.80]` (`00:22:33.32 -> 00:23:00.80`) | Trimmed: `27.46s` (`1` part(s): `[1353.32 -> 1380.78]`)
  - *Purpose*: Beach Ambush — Cage panics over his locked safety while Nance spots Mimics charging within 500 meters.
  - *Verbatim Audio*: "MAN: Pull yourself together! / FARELL: On your feet, people! / Get in line! / Nance, get me a sitrep. / - Safety! My safety! - FARELL: Griff, Ford, cover the flank! / My safety. My safety. How do I get my safety...? / - I'm waiting, Nance! - NANCE: I got traces! / Five hundred meters and they're coming in fast! / FARELL: Son of a bitch. / Out of the way! / Look alive if you wanna stay that way! / Firing positions!"

- **[NARR `n27`]** | Source visual window: `[1382.00 -> 1429.00]` (`00:23:02.00 -> 00:23:49.00`) | Est. `4.6s` (`16w`)
  - *Visual Cue*: Rapid, tentacled Mimic Drones swarming over dunes and slaughtering J Squad soldiers
  > Razor-limbed Drones burst out of the smoke from every angle, tearing the squad apart in seconds.

- **[NARR `n28`]** | Source visual window: `[1430.00 -> 1456.00]` (`00:23:50.00 -> 00:24:16.00`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Cage blindly firing and blowing apart an incoming Drone, then getting thrown back into a crater
  > Cage finally gets his gun firing, blasts a Drone to pieces, and gets hurled backward into a muddy bomb crater.

- **[NARR `n29`]** | Source visual window: `[1457.00 -> 1463.80]` (`00:24:17.00 -> 00:24:23.80`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: Bigger, glowing-blue Alpha Mimic stalking down into the crater toward trapped Cage
  > Through the smoke, a much larger, glowing blue Mimic stalks down into the crater straight toward him.

- **[NARR `n30`]** | Source visual window: `[1464.00 -> 1468.50]` (`00:24:24.00 -> 00:24:28.50`) | Est. `5.2s` (`18w`)
  - *Visual Cue*: Cage aiming rifle; close-up of weapon display flashing Japanese Reload icon (empty)
  > Cage levels his rifle and pulls the trigger. Nothing happens. His display flashes Reload—he's completely out of bullets.

- **[NARR `n31`]** | Source visual window: `[1468.80 -> 1474.00]` (`00:24:28.80 -> 00:24:34.00`) | Est. `4.1s` (`14w`)
  - *Visual Cue*: Cage glancing beside a fallen soldier's helmet and spotting a Claymore mine ('FRONT TOWARD ENEMY')
  > Scanning the dirt beside a dead soldier's helmet, Cage spots an unexploded Claymore mine.

- **[NARR `n32`]** | Source visual window: `[1474.50 -> 1481.20]` (`00:24:34.50 -> 00:24:41.20`) | Est. `5.2s` (`18w`)
  - *Visual Cue*: The blue Alpha turning, spotting Cage in the dirt, and lunging right at him
  > Just as his hand reaches for it, the blue Alpha spots him and lunges straight at his throat.

- **[NARR `n33`]** | Source visual window: `[1481.50 -> 1495.50]` (`00:24:41.50 -> 00:24:55.50`) | Est. `8.4s` (`30w`)
  - *Visual Cue*: Point-blank Claymore blast shattering the Alpha; glowing blue blood burning over Cage's screaming face
  > Cage snatches the mine and blasts it point-blank. The explosion kills the creature, but its glowing blue blood pours over Cage, burning into his skin as he screams and dies.

### Section 4: Trapped in Yesterday Until Rita Sees Proof

- **[NARR `n34`]** | Source visual window: `[1499.00 -> 1554.80]` (`00:24:59.00 -> 00:25:54.80`) | Est. `4.6s` (`16w`)
  - *Visual Cue*: Cage snapping awake in cuffs at Heathrow tarmac; Sergeant yelling; Farell approaching
  > Then Cage gasps awake—right back in handcuffs at Heathrow, twenty-four hours before the battle even starts.

- **[ORIG `o19` | `H18` — Farell <-> Cage]** | Source clip: `[1554.96 -> 1577.30]` (`00:25:54.96 -> 00:26:17.30`) | Trimmed: `18.89s` (`2` part(s): `[1554.96 -> 1566.14], [1569.58 -> 1577.29]`)
  - *Purpose*: Discovery / Comedy — Cage interrupts Farell's fiery crucible speech word for word before Farell shuts him down.
  - *Verbatim Audio*: "Battle is the great redeemer. / The fiery crucible in which... / - ...the only true heroes are... - The only true heroes are forged. / Did you just interrupt me, private? / Sarge, you're... / You're not gonna believe what I'm about to tell you. / No, I'm not."

- **[NARR `n35`]** | Source visual window: `[1650.00 -> 1795.00]` (`00:27:30.00 -> 00:29:55.00`) | Est. `6.0s` (`21w`)
  - *Visual Cue*: Cage rattled in barracks and dropship, then back on the burning beach beside Rita
  > Nobody listens. Hours later, Cage is back on the same beach—only this time, he gets cut down right beside Rita Vrataski.

- **[ORIG `o20` | `H19` — Cage <-> Rita]** | Source clip: `[1797.44 -> 1829.40]` (`00:29:57.44 -> 00:30:29.40`) | Trimmed: `25.73s` (`3` part(s): `[1797.44 -> 1813.59], [1817.50 -> 1822.44], [1824.74 -> 1829.38]`)
  - *Purpose*: Dark Comedy / Shock — Gut-wounded on the beach, Cage watches Rita strip his Exosuit battery and walk away before a blast hits.
  - *Verbatim Audio*: "I'm hit. / I'm hit. / How bad is it? / Is there a lot of blood? / You have a hole in your chest. / Really? / RITA: Yeah. / Did you just take my...? / My battery? / No, no, no. Holy fu... / Aah!"

- **[NARR `n36`]** | Source visual window: `[1833.00 -> 1839.80]` (`00:30:33.00 -> 00:30:39.80`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Cage snapping awake on Heathrow tarmac again, immediately calling out to Farell
  > Another blast, another reset. On his third loop, Cage tries to prove he's from tomorrow the second he wakes up.

- **[ORIG `o21` | `H20` — Cage -> Farell]** | Source clip: `[1840.08 -> 1860.00]` (`00:30:40.08 -> 00:31:00.00`) | Trimmed: `19.92s` (`1` part(s): `[1840.08 -> 1860.00]`)
  - *Purpose*: Loop 3 Plea — Cage recites his real rank and Farell's Kentucky hometown, begging for 30 seconds to save the base.
  - *Verbatim Audio*: "My name is Major Bill Cage. I'm U.S. Army Media Relations. / I was not at a bachelor party or a poker game. / You have an order that says I'm a deserter caught impersonating an officer. / But what it doesn't say is... / your name is Master Sergeant Farell from Science Hill, Kentucky. / If you give me 30 seconds to explain how I know that, / you may save the lives of every soldier on this base."

- **[NARR `n37`]** | Source visual window: `[1861.00 -> 1885.50]` (`00:31:01.00 -> 00:31:25.50`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: MPs restraining Cage inside J Squad barracks as squadmates stare in disbelief
  > Thrown back into the barracks under armed guard, Cage tries to convince J Squad by spitting out names and secrets no stranger could know.

- **[ORIG `o22` | `H21` — Cage -> J Squad]** | Source clip: `[1885.76 -> 1910.61]` (`00:31:25.76 -> 00:31:50.61`) | Trimmed: `23.99s` (`2` part(s): `[1885.76 -> 1905.21], [1906.06 -> 1910.60]`)
  - *Purpose*: Barracks Secrets — Cage names every J Squad soldier and exposes Kimmel's hidden flush of clubs under the bed.
  - *Verbatim Audio*: "Your name is Nance. You're Bibble. / Kibble... Kimmel! You fight balls out. Literally. / Ford. Skinner. Griff. / You're... / He doesn't talk much. / - But there's a card game under the bed. - Thanks a lot, asshole. / CAGE: Kimmel's working on a flush. Spades... No, clubs. / You're gonna make them eat those cards. / Am I right?"

- **[NARR `n38`]** | Source visual window: `[1915.00 -> 2015.00]` (`00:31:55.00 -> 00:33:35.00`) | Est. `9.0s` (`32w`)
  - *Visual Cue*: Cage strapped into dropship with silver duct tape over his mouth; fighting deeper onto the beach
  > All his warnings earn him is silver duct tape slapped over his mouth. Loop after loop, he dies on the sand—until each death teaches him how to fight his way to Rita.

- **[ORIG `o23` | `H22` — Cage <-> Rita]** | Source clip: `[2016.25 -> 2035.37]` (`00:33:36.25 -> 00:33:55.37`) | Trimmed: `14.58s` (`2` part(s): `[2016.25 -> 2023.42], [2027.94 -> 2035.35]`)
  - *Purpose*: Wrecked Ship Rescue — Cage dives on top of Rita inside a wrecked dropship, shielding her and shooting charging Mimics while begging her to get them off the beach.
  - *Verbatim Audio*: "I'm sorry. I'm trying to save you. / We're getting slaughtered. You need to get us off this beach. / We have to go. This drop ship is about to explode. / We have to go now. / Wait."

- **[NARR `n39`]** | Source visual window: `[2036.00 -> 2056.50]` (`00:33:56.00 -> 00:34:16.50`) | Est. `5.4s` (`19w`)
  - *Visual Cue*: Cage firing from inside the wrecked hull at Mimics swarming the metal wreckage
  > Pinned inside the shattered hull, Cage guns down Mimics crawling across the wreckage as the ship groans toward detonation.

- **[ORIG `o24` | `H23` — Cage <-> Rita]** | Source clip: `[2057.70 -> 2071.95]` (`00:34:17.70 -> 00:34:31.95`) | Trimmed: `14.25s` (`1` part(s): `[2057.70 -> 2071.95]`)
  - *Purpose*: Plot Turn — Seeing Cage anticipate the blast, Rita recognizes the loop and tells him to find her when he wakes up.
  - *Verbatim Audio*: "Come on! / This ship is going to explode! / What are you doing? / Find me when you wake up. / What? / Come find me when you wake up. / Aah!"

### Section 5: The Mimic Hive Mind and Verdun's Trap

- **[NARR `n40`]** | Source visual window: `[2075.00 -> 2115.00]` (`00:34:35.00 -> 00:35:15.00`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: Cage standing calmly on Heathrow tarmac, smoothly greeting J Squad and lifting truck keys from Farell's pocket
  > So on the next reset, Cage stops arguing. He plays along with Farell and smoothly lifts the truck keys straight out of his pocket.

- **[ORIG `o25` | `H24` — Farell <-> Cage]** | Source clip: `[2127.44 -> 2141.25]` (`00:35:27.44 -> 00:35:41.25`) | Trimmed: `13.78s` (`1` part(s): `[2127.44 -> 2141.22]`)
  - *Purpose*: Deception — Cage promises Farell he has no intention of running while quietly plotting his escape.
  - *Verbatim Audio*: "Private Cage is under the delusion he does not belong here. / We must dissuade him of this delusion. / - If he tries to run, feel free to dissuade him... - Oh, no. I'm not gonna run. / - Not a chance. - Till he can't piss standing up. / Thank you, Sergeant Farell."

- **[NARR `n41`]** | Source visual window: `[2155.00 -> 2232.00]` (`00:35:55.00 -> 00:37:12.00`) | Est. `6.0s` (`21w`)
  - *Visual Cue*: J Squad jogging PT; Cage triggering 50 push-ups, slipping away, and dying rolling under a moving military truck
  > During morning drills, Cage tricks the platoon into fifty push-ups and slips away—only to get crushed under a passing military truck.

- **[NARR `n42`]** | Source visual window: `[2285.00 -> 2315.00]` (`00:38:05.00 -> 00:38:35.00`) | Est. `4.6s` (`16w`)
  - *Visual Cue*: Next loop: Cage walking out of the hangar into the red-and-gray training gym toward Rita
  > One reset later, he slips off base cleanly and tracks Rita down inside the training gym.

- **[ORIG `o26` | `H25` — Cage <-> Rita]** | Source clip: `[2315.48 -> 2342.68]` (`00:38:35.48 -> 00:39:02.68`) | Trimmed: `24.72s` (`3` part(s): `[2315.48 -> 2319.05], [2319.74 -> 2334.65], [2336.42 -> 2342.66]`)
  - *Purpose*: Character Payoff — Cage repeats Rita's exact beach words in the gym, proving the loop and getting dragged away at once.
  - *Verbatim Audio*: "Excuse me. / Yes? Who said you could talk to me? / Have I got something on my face? / You did. You did. / Tomorrow. At the beach. / Tomorrow. At the beach. / We meet. / You said to find you when I wake up. / You do know what's happening to me. / Come with me. / Now."

- **[NARR `n43`]** | Source visual window: `[2342.70 -> 2379.50]` (`00:39:02.70 -> 00:39:39.50`) | Est. `8.4s` (`30w`)
  - *Visual Cue*: Rita grabbing Cage outside gym and warning him never to tell anyone else about the blue Mimic blood
  > Rita pulls him out of sight and swears him to secrecy—warning him they'll lock him in a psych ward or dissect him if anyone finds out he absorbed Alpha blood.

- **[ORIG `o27` | `H26` — Rita <-> Cage]** | Source clip: `[2380.12 -> 2397.92]` (`00:39:40.12 -> 00:39:57.92`) | Trimmed: `17.78s` (`1` part(s): `[2380.12 -> 2397.90]`)
  - *Purpose*: Motive — Rita reveals she once held and lost the same power and needs Cage to help win the war.
  - *Verbatim Audio*: "Would you explain to me what the hell is happening. / What happened to you happened to me. / I had it. I lost it. Okay? / That's great. There's a cure. How do I get rid of this? / First, I need your help. / Help with what exactly? / Winning the war."

- **[NARR `n44`]** | Source visual window: `[2400.00 -> 2455.50]` (`00:40:00.00 -> 00:40:55.50`) | Est. `7.1s` (`25w`)
  - *Visual Cue*: Cage and Rita walking past airfield missile racks to 'WEAPONS REPAIR' door and meeting Dr. Carter
  > She marches him across the airfield to a dusty weapons repair bay and introduces him to Dr. Carter—the only scientist on Earth who believed her.

- **[ORIG `o28` | `H27` — Carter / Rita / Cage]** | Source clip: `[2455.68 -> 2475.29]` (`00:40:55.68 -> 00:41:15.29`) | Trimmed: `18.32s` (`2` part(s): `[2455.68 -> 2459.02], [2460.30 -> 2475.28]`)
  - *Purpose*: Baseline Test — Dr. Carter runs his two-finger baseline check to confirm this is Cage's first loop meeting him.
  - *Verbatim Audio*: "When did he die? Where? / On the beach. Tomorrow. / How many fingers am I holding up behind my back? / How should I know that? / CARTER: Okay. / So this is the first time we've had this conversation. / - You should try this on him. - What is that? / It doesn't work."

- **[NARR `n45`]** | Source visual window: `[2480.00 -> 2514.50]` (`00:41:20.00 -> 00:41:54.50`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Dr. Carter in coveralls showing his workshop; 3D holographic Mimic projection powering up
  > Demoted from Whitehall for backing Rita, Carter powers up a 3D hologram and reveals the terrifying truth about the enemy.

- **[ORIG `o29` | `H28` — Carter / Rita]** | Source clip: `[2514.72 -> 2541.68]` (`00:41:54.72 -> 00:42:21.68`) | Trimmed: `26.93s` (`1` part(s): `[2514.72 -> 2541.65]`)
  - *Purpose*: Hive Mind Lore — Carter explains the Mimics act as a single organism—Drones as claws, rare Alphas as nerves, and the Omega brain.
  - *Verbatim Audio*: "you're not fighting an army. / You have to think of this as a single organism. / Now, these common drones, they act like its claws. / And Alphas, like the one that you killed, are much more rare. / CARTER: Yeah. They're like one in... / - ...6.18 million, by my guess. - RITA: Yes. / They act as the enemy's... / They're like its central nervous system. / But this... / is the brain. / It controls them all. And this is the Omega."

- **[NARR `n46`]** | Source visual window: `[2542.00 -> 2566.50]` (`00:42:22.00 -> 00:42:46.50`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: Hologram showing Omega resetting the day when an Alpha dies; Cage listening in shock
  > Every time an Alpha dies, the Omega automatically rewinds the day by twenty-four hours—remembering everything humanity tried.

- **[ORIG `o30` | `H29` — Cage <-> Rita]** | Source clip: `[2568.28 -> 2583.92]` (`00:42:48.28 -> 00:43:03.92`) | Trimmed: `15.62s` (`1` part(s): `[2568.28 -> 2583.90]`)
  - *Purpose*: Plot Twist — Rita reveals Verdun was an alien trap meant to lure humanity into Operation Downfall.
  - *Verbatim Audio*: "But if that's true, how did you win at Verdun? / We were allowed to win. / This thing wants us to believe we can win. / It wants us to throw everything we have into the invasion. / Operation Downfall isn't our endgame it's the enemy's."

- **[NARR `n47`]** | Source visual window: `[2584.00 -> 2637.60]` (`00:43:04.00 -> 00:43:57.60`) | Est. `6.5s` (`23w`)
  - *Visual Cue*: Hologram showing cosmic viral asteroids and Alpha blood hijacking the Omega's neural link
  > Carter compares the Mimics to a cosmic virus conquering worlds—and explains that absorbing the Alpha's blood let Cage hijack the Omega's time reset.

- **[ORIG `o31` | `H30` — Cage <-> Rita]** | Source clip: `[2637.68 -> 2655.00]` (`00:43:57.68 -> 00:44:15.00`) | Trimmed: `14.05s` (`3` part(s): `[2637.68 -> 2640.02], [2641.38 -> 2645.88], [2647.78 -> 2654.99]`)
  - *Purpose*: The Reset Rule — Rita delivers the brutal rule: to control the loop, Cage must die every single day.
  - *Verbatim Audio*: "So I'm resetting the day? / Okay. / How do I control it? / You have to die. / Every day. / Until the Omega's destroyed."

### Section 6: Brutal Training, Visions, and London's Fall

- **[NARR `n48`]** | Source visual window: `[2695.00 -> 2790.00]` (`00:44:55.00 -> 00:46:30.00`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: Cage suiting up in the striped gym while Rita prepares the multi-bladed Mimic combat simulator
  > Because Cage entered its nervous system, the Omega will send him visions of its hiding place. Until then, Rita puts him through combat hell.

- **[NARR `n49`]** | Source visual window: `[2795.00 -> 2844.50]` (`00:46:35.00 -> 00:47:24.50`) | Est. `8.2s` (`29w`)
  - *Visual Cue*: Spinning mechanical Mimic simulator slamming Cage across the gym floor and snapping his back
  > She throws him against a spinning mechanical Mimic rig that batters him nonstop—until a brutal strike snaps his spine, and Rita warns him never to survive a field injury.

- **[ORIG `o32` | `H31` — Cage <-> Rita]** | Source clip: `[2845.12 -> 2867.96]` (`00:47:25.12 -> 00:47:47.96`) | Trimmed: `22.82s` (`1` part(s): `[2845.12 -> 2867.94]`)
  - *Purpose*: Transfusion Rule & Reset Shot — Rita explains a field-hospital blood transfusion stripped her power at Verdun before shooting Cage to reset.
  - *Verbatim Audio*: "Last time I was in combat... / I was hit. / I was bleeding out. Just not fast enough. / I woke up in a field hospital... / with three pints of someone else's blood and I was out. / I lost the power. Do you understand? / Think we better start over. / - Don't you? - What? / Aah!"

- **[NARR `n50`]** | Source visual window: `[2869.00 -> 2935.00]` (`00:47:49.00 -> 00:48:55.00`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Rapid montage: Cage waking in cuffs, dodging simulator blades, getting shot again and again
  > Again and again, Cage wakes at Heathrow, trains until he drops, and takes a bullet whenever a loop goes wrong.

- **[ORIG `o33` | `H32` — Cage <-> Rita]** | Source clip: `[2935.60 -> 2961.05]` (`00:48:55.60 -> 00:49:21.05`) | Trimmed: `25.43s` (`1` part(s): `[2935.60 -> 2961.03]`)
  - *Purpose*: Comedy Beat — Exhausted, Cage asks if he can pass the blood power to Rita by sleeping together; she deadpans she already tried.
  - *Verbatim Audio*: "You know, I've been thinking. / I mean, this thing's in my blood. / So maybe there's some way... I can transfer it to you. / I've tried everything. It doesn't work. / I mean, have you... / you know... / tried all the options? / Oh, you mean sex. Yep. Tried it. / How many times? / All right."

- **[NARR `n51`]** | Source visual window: `[2962.00 -> 3035.00]` (`00:49:22.00 -> 00:50:35.00`) | Est. `5.2s` (`18w`)
  - *Visual Cue*: Cage fighting harder against simulator, breaking his leg, then getting a dark water-corridor vision
  > Dozens of resets later, a flash of dark flooded concrete hits Cage's mind—a vision straight from the Omega.

- **[ORIG `o34` | `H33` — Cage / Carter / Rita]** | Source clip: `[3040.88 -> 3068.28]` (`00:50:40.88 -> 00:51:08.28`) | Trimmed: `25.16s` (`2` part(s): `[3040.88 -> 3048.95], [3051.18 -> 3068.26]`)
  - *Purpose*: Dam Vision — Cage skips Carter's two-finger test and describes a mountain dam with German writing.
  - *Verbatim Audio*: "I'm Bill Cage. You're Dr. Carter. / We've had this conversation before. Two fingers behind your back. / I've had the visions. / I've seen the Omega. / CARTER: Um... / It's pretty much game over tomorrow. / So can we move this along? / Okay. Where? / There's a dam. / It's in the mountains. I saw German writing. / RITA: Do you think you can work out where that is?"

- **[NARR `n52`]** | Source visual window: `[3070.00 -> 3134.50]` (`00:51:10.00 -> 00:52:14.50`) | Est. `9.0s` (`32w`)
  - *Visual Cue*: Rita ordering Cage off the beach; Cage and Rita dying repeatedly across the sand mapping steps left and right
  > Rita orders him to find a way off the beach. Loop after loop, Cage maps the landing zone step by deadly step—ducking rockets and dropping Mimics before dying a little further inland.

- **[NARR `n53`]** | Source visual window: `[3172.00 -> 3224.00]` (`00:52:52.00 -> 00:53:44.00`) | Est. `5.2s` (`18w`)
  - *Visual Cue*: Cage and Rita dodging explosions in the trench; J Squad cornering Cage in barracks
  > Every failure sends him back to J Squad, until he knows his squadmates' moves better than they do.

- **[ORIG `o35` | `H34` — Cage <-> Skinner]** | Source clip: `[3225.20 -> 3242.17]` (`00:53:45.20 -> 00:54:02.17`) | Trimmed: `14.58s` (`2` part(s): `[3225.20 -> 3234.01], [3236.38 -> 3242.15]`)
  - *Purpose*: Skill Mastery — Cage closes his eyes and effortlessly dodges Skinner's blindfolded punch in the barracks.
  - *Verbatim Audio*: "Okay, Skinner. Watch this. / Now I'm gonna close my eyes. / - Ready? - Yeah. / [SKINNER GRUNTING] / SKINNER: Sneaky bastard. / I didn't mind the extra push-ups."

- **[NARR `n54`]** | Source visual window: `[3250.00 -> 3312.00]` (`00:54:10.00 -> 00:55:12.00`) | Est. `7.1s` (`25w`)
  - *Visual Cue*: Cage walking past Heathrow transport and sitting alone in a dimly lit London pub
  > After endless brutal deaths on the sand, Cage finally snaps. He skips the invasion entirely and walks into a London pub for one quiet drink.

- **[ORIG `o36` | `H35` — Patron <-> Cage]** | Source clip: `[3312.32 -> 3334.30]` (`00:55:12.32 -> 00:55:34.30`) | Trimmed: `18.72s` (`3` part(s): `[3312.32 -> 3324.80], [3326.10 -> 3328.57], [3330.50 -> 3334.27]`)
  - *Purpose*: Tension / Blackout — A pub patron calls Cage a coward seconds before the lights die and sirens announce London's fall.
  - *Verbatim Audio*: "MAN 4: Shouldn't you be over there? / I've been over there. / More times than anybody. / As a matter of fact, I'm usually long dead by now. / Coward. / MAN 5: What's going on? / MAN 6: The power's gone."

- **[NARR `n55`]** | Source visual window: `[3335.00 -> 3359.80]` (`00:55:35.00 -> 00:55:59.80`) | Est. `7.9s` (`28w`)
  - *Visual Cue*: Air-raid sirens, panicked Londoners screaming in streets, Cage sprinting onto Westminster Bridge
  > Sirens tear across the city as panic erupts in the streets. Cage sprints out onto Westminster Bridge just in time to watch the River Thames explode into chaos.

- **[ORIG `o37` | `H36` — London Attack (Pure Action)]** | Source clip: `[3360.00 -> 3368.80]` (`00:56:00.00 -> 00:56:08.80`) | Trimmed: `8.78s` (`1` part(s): `[3360.00 -> 3368.78]`)
  - *Purpose*: Mimic Invasion Showcase — Mimics surge and swim through the churning Thames, erupting out of the water toward Westminster Bridge as London falls.
  - *Verbatim Audio*: "[Pure action / combat & Mimic SFX — no dialogue]"

- **[NARR `n56`]** | Source visual window: `[3369.00 -> 3401.50]` (`00:56:09.00 -> 00:56:41.50`) | Est. `6.2s` (`22w`)
  - *Visual Cue*: Cage striding back into the gym next loop, effortlessly smashing the spinning Mimic rig, then entering Carter's bay
  > Swallowed by London's fall, Cage resets and channels everything into the next loop—ripping through the combat simulator before heading straight to Carter.

- **[ORIG `o38` | `H37` — Carter <-> Cage]** | Source clip: `[3401.72 -> 3424.52]` (`00:56:41.72 -> 00:57:04.52`) | Trimmed: `22.79s` (`1` part(s): `[3401.72 -> 3424.51]`)
  - *Purpose*: Despair — Carter pinpoints Curnera Dam in Germany, but Cage insists they can never get off the beach.
  - *Verbatim Audio*: "CARTER: I found the Omega. / I found it. It has to be here. Curnera Dam, Germany. / - This has got to be it. It fits the description. - CAGE: You found it. / Again. / What difference does it make? / Because we're never gonna get there. / No matter what we do... / no matter how carefully we plan... / we can't get off that beach."

- **[ORIG `o39` | `H38` — Rita <-> Cage]** | Source clip: `[3434.10 -> 3445.25]` (`00:57:14.10 -> 00:57:25.25`) | Trimmed: `9.68s` (`2` part(s): `[3434.10 -> 3441.24], [3442.70 -> 3445.24]`)
  - *Purpose*: Emotional Turn — Rita urges Cage to let her train him every day, and exhausted Cage quietly tells her she already has.
  - *Verbatim Audio*: "You can do this. You can. / You keep coming here every day and I'll train you. / You already have."

### Section 7: Past the Beach to the Farmhouse Dead End

- **[NARR `n57`]** | Source visual window: `[3445.25 -> 3446.50]` (`00:57:25.25 -> 00:57:26.50`) | Est. `3.8s` (`13w`)
  - *Visual Cue*: Cage in his Exosuit smashing and flattening the spinning training dummy in one brutal punch
  > And it shows. Cage drops the training dummy in a single crushing punch.

- **[NARR `n58`]** | Source visual window: `[3458.00 -> 3484.00]` (`00:57:38.00 -> 00:58:04.00`) | Est. `6.0s` (`21w`)
  - *Visual Cue*: Cage and Rita tearing across the beach, firing cleanly and gunning down charging Mimics side by side
  > Back on the beach, he moves like a machine—gunning down charging Mimics alongside Rita until they finally clear the killing zone.

- **[NARR `n59`]** | Source visual window: `[3488.00 -> 3507.00]` (`00:58:08.00 -> 00:58:27.00`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: Cage and Rita sprinting up the hill past bewildered J Squad soldiers toward coastal trailer park
  > Leaving a stunned J Squad behind, they push up the ridge into an abandoned coastal trailer park.

- **[ORIG `o40` | `H39` — Cage <-> Rita]** | Source clip: `[3517.92 -> 3538.73]` (`00:58:37.92 -> 00:58:58.73`) | Trimmed: `20.79s` (`1` part(s): `[3517.92 -> 3538.71]`)
  - *Purpose*: Breakout Plan — Rita plans to draw Mimics toward a green SUV while Cage hotwires a minivan—warning him to unhook the caravan.
  - *Verbatim Audio*: "Two cars we haven't tried yet. / - The minivan and the green SUV. - Yeah. Okay. / I'll head for the SUV, draw the mimics to me. You go for the minivan. / You get it started, just go, take off. Do not wait for me. / Okay. / Just don't forget to disconnect the caravan before you take off. / You are going to be in a hurry, you don't want any dead weight."

- **[NARR `n60`]** | Source visual window: `[3555.00 -> 3624.50]` (`00:59:15.00 -> 01:00:24.50`) | Est. `8.2s` (`29w`)
  - *Visual Cue*: Cage hotwiring minivan, crashing through barrier, dodging leaping Mimic with white trailer still bouncing behind
  > Rita lures the Mimics away while Cage fires up the minivan and smashes through the gate—dodging a leaping Mimic with the whole white caravan still hooked to the back.

- **[ORIG `o41` | `H40` — Rita <-> Cage]** | Source clip: `[3624.68 -> 3628.09]` (`01:00:24.68 -> 01:00:28.09`) | Trimmed: `3.40s` (`1` part(s): `[3624.68 -> 3628.08]`)
  - *Purpose*: Comedy Release — Rita compliments his driving before Cage deadpans he forgot to unhook the trailer.
  - *Verbatim Audio*: "Good driving. / I forgot to unhook the trailer."

- **[NARR `n61`]** | Source visual window: `[3673.00 -> 3746.00]` (`01:01:13.00 -> 01:02:26.00`) | Est. `7.1s` (`25w`)
  - *Visual Cue*: Cage and Rita driving through quiet French countryside in the roof-torn minivan; Cage teasing personal details
  > With the beach finally behind them, they drive inland. Cage slips out tiny details from past loops—about Lyons, her family, and a soldier named Hendricks.

- **[ORIG `o42` | `H41` — Rita <-> Cage]** | Source clip: `[3746.24 -> 3773.33]` (`01:02:26.24 -> 01:02:53.33`) | Trimmed: `21.25s` (`3` part(s): `[3746.24 -> 3753.85], [3755.78 -> 3765.22], [3769.10 -> 3773.30]`)
  - *Purpose*: Emotional Peak — Rita snaps and confesses she watched Hendricks die 300 times and remembers every detail.
  - *Verbatim Audio*: "Don't ever mention his name again. / - Why? Are you... in love with him? - He's dead. / And I watched him die 300 times and I remember every detail. / I remember everything. So I don't need to talk about it. / I'm sorry. / It's just war."

- **[NARR `n62`]** | Source visual window: `[3835.00 -> 3937.00]` (`01:03:55.00 -> 01:05:37.00`) | Est. `8.2s` (`29w`)
  - *Visual Cue*: Sunlit French farmhouse and barn; Gazelle helicopter; Cage tending Rita's wounded shoulder
  > Now Cage understands why she keeps everyone at arm's length. At an abandoned farmhouse, they find a parked helicopter, and Cage notices Rita bleeding from a bad shoulder wound.

- **[NARR `n63`]** | Source visual window: `[3937.40 -> 4044.50]` (`01:05:37.40 -> 01:07:24.50`) | Est. `7.6s` (`27w`)
  - *Visual Cue*: Cage brewing coffee on camp stove, dropping three sugar cubes in Rita's mug; Rita freezing in realization
  > Rita wants to reset, but Cage stalls her with hot coffee—dropping in three sugar cubes without asking. One glance tells Rita they've lived this exact stop before.

- **[ORIG `o43` | `H42` — Cage <-> Rita]** | Source clip: `[4044.80 -> 4071.97]` (`01:07:24.80 -> 01:07:51.97`) | Trimmed: `17.95s` (`3` part(s): `[4044.80 -> 4048.24], [4051.02 -> 4059.16], [4065.58 -> 4071.95]`)
  - *Purpose*: Farmhouse Confrontation — Cage warns that a buried Mimic kills her if she starts the helicopter engine.
  - *Verbatim Audio*: "- You're wasting time! - Rita, if you start that engine, you die. / This is as far as you go. / No matter what I do... / this is as far as you ever make it. / There's a mimic buried 20 yards away. / It attacks when you start the engine."

- **[NARR `n64`]** | Source visual window: `[4072.50 -> 4096.50]` (`01:07:52.50 -> 01:08:16.50`) | Est. `6.0s` (`21w`)
  - *Visual Cue*: Cage begging Rita to hide in the farmhouse cellar while she refuses to walk away
  > Cage begs her to hide in the cellar and let him go on alone, but Rita refuses to abandon the fight.

- **[ORIG `o44` | `H43` — Cage <-> Rita]** | Source clip: `[4098.32 -> 4118.09]` (`01:08:18.32 -> 01:08:38.09`) | Trimmed: `16.62s` (`3` part(s): `[4098.32 -> 4107.90], [4110.14 -> 4114.78], [4115.66 -> 4118.06]`)
  - *Purpose*: Emotional Climax — Cage admits he cannot save her and wishes he didn't know her—but he does.
  - *Verbatim Audio*: "I can't save you. / And if I go on and kill the Omega, you're dead. / Forever. / Why does it matter what happens to me? / I wish... / I didn't know you. / But I do."

- **[NARR `n65`]** | Source visual window: `[4125.00 -> 4226.00]` (`01:08:45.00 -> 01:10:26.00`) | Est. `7.9s` (`28w`)
  - *Visual Cue*: Buried Mimic erupting through barn timber; Cage blasting wreckage; Rita whispering 'Rose' before dying and resetting
  > Rita marches toward the helicopter anyway. Seconds later, a buried Mimic erupts through the barn, fatally wounding her—and with her last breath, she whispers her middle name, Rose.

### Section 8: The Dam Trap and Storming Whitehall

- **[NARR `n66`]** | Source visual window: `[4233.00 -> 4267.50]` (`01:10:33.00 -> 01:11:07.50`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: Cage waking on Heathrow tarmac and walking into the gym
  > Cage can't stomach watching her die one more time. Next loop, he walks into the gym alone.

- **[ORIG `o45` | `H44` — Rita <-> Cage]** | Source clip: `[4267.76 -> 4283.81]` (`01:11:07.76 -> 01:11:23.81`) | Trimmed: `11.61s` (`3` part(s): `[4267.76 -> 4272.97], [4275.18 -> 4278.78], [4280.98 -> 4283.78]`)
  - *Purpose*: Quiet Contrast — Cage walks past Rita mid-push-up without recruiting her, apologizing for disturbing her.
  - *Verbatim Audio*: "Yes? / Who said you could talk to me? / Have I got something on my face, soldier? / I'm sorry to disturb you, sergeant."

- **[ORIG `o46` | `H45` — Griff <-> Cage]** | Source clip: `[4310.32 -> 4330.96]` (`01:11:50.32 -> 01:12:10.96`) | Trimmed: `16.38s` (`4` part(s): `[4310.32 -> 4312.39], [4313.22 -> 4317.66], [4318.78 -> 4326.59], [4328.86 -> 4330.93]`)
  - *Purpose*: Solo Gear-Up — Helmetless in the dropship, Cage demands extra 5.56 ammo, eight grenades, and a spare battery.
  - *Verbatim Audio*: "Where's your helmet? / Never wear one. It's a distraction. / Have you been drinking? / I need three more clips of 5.56... / eight grenades and an extra battery. / Get it."

- **[NARR `n67`]** | Source visual window: `[4355.00 -> 4430.00]` (`01:12:35.00 -> 01:13:50.00`) | Est. `6.0s` (`21w`)
  - *Visual Cue*: Cage blitzing the French beach alone, then trekking up snowy Curnera Dam in the mountains
  > Fighting off the beach completely solo, Cage makes it all the way to the snowy walls of Curnera Dam in Germany.

- **[NARR `n68`]** | Source visual window: `[4431.00 -> 4528.00]` (`01:13:51.00 -> 01:15:28.00`) | Est. `9.8s` (`35w`)
  - *Visual Cue*: Flooded cavern under the dam; glowing cyan mist; Alpha Mimic pinning Cage underwater instead of killing him fast
  > Inside the flooded cavern below, the Omega isn't there—just an Alpha waiting in the dark. Instead of killing him, it pins Cage down to bleed him dry, forcing him to drown himself just to reset.

- **[ORIG `o47` | `H46` — Cage <-> Carter]** | Source clip: `[4529.28 -> 4550.72]` (`01:15:29.28 -> 01:15:50.72`) | Trimmed: `21.42s` (`1` part(s): `[4529.28 -> 4550.70]`)
  - *Purpose*: Plot Twist — Cage realizes the dam vision was a deliberate Omega trap designed to drain his blood and reclaim the reset.
  - *Verbatim Audio*: "- It isn't there. - CARTER: What do you mean? / CAGE: My guess is it never was. / They knew we were coming. They ambushed us. / The visions were a trap. / Just like Rita's visions were a trap at Verdun. / It could have killed me, but it didn't. It was after my blood. / So they know who you are. They... / They want their power back."

- **[NARR `n69`]** | Source visual window: `[4551.00 -> 4564.00]` (`01:15:51.00 -> 01:16:04.00`) | Est. `5.4s` (`19w`)
  - *Visual Cue*: Carter pulling metallic transponder prototype onto his workbench
  > With the dam a dead end, Carter pulls out an old transponder prototype built to track the Omega's signal.

- **[ORIG `o48` | `H47` — Carter / Rita / Cage]** | Source clip: `[4564.12 -> 4589.60]` (`01:16:04.12 -> 01:16:29.60`) | Trimmed: `23.96s` (`2` part(s): `[4564.12 -> 4575.00], [4576.50 -> 4589.58]`)
  - *Purpose*: Transponder Plan — Carter explains the transponder taps an Alpha's wavelength—and the working version is locked at Whitehall.
  - *Verbatim Audio*: "- What is this thing? - It's a transponder. / Stick it into the Alpha and it taps into the wavelength connecting it to the Omega. / That's the idea, anyway. / I can't get it to work. Not with the equipment I have. / How do we get what you need? / That's the thing. When I was at Whitehall, I built one. / I was even ready to test it. / When I told my superiors about it, I lost my job. / They thought he was crazy. / So we need to go to Whitehall."

- **[NARR `n70`]** | Source visual window: `[4590.00 -> 4681.80]` (`01:16:30.00 -> 01:18:01.80`) | Est. `7.6s` (`27w`)
  - *Visual Cue*: Cage volunteering as live Alpha, striding past Whitehall security with Rita, and entering Brigham's office
  > Cage has Alpha blood inside him, so he's the live trigger. Memorizing every guard's step to the second, Cage and Rita walk straight into General Brigham's office.

- **[ORIG `o49` | `H48` — Cage <-> Brigham]** | Source clip: `[4681.96 -> 4697.37]` (`01:18:01.96 -> 01:18:17.37`) | Trimmed: `13.68s` (`2` part(s): `[4681.96 -> 4692.44], [4694.14 -> 4697.34]`)
  - *Purpose*: Clever Payoff — Cage predicts Beaumont's delayed flight call seconds before Brigham answers the phone.
  - *Verbatim Audio*: "[PHONE RINGS] / Tell him you'll call back. / Tell who? / Major General Beaumont, calling from Halifax. His plane's just been delayed. Bad weather. / Yes. / Thank you, Beaumont. I'll call you back."

- **[NARR `n71`]** | Source visual window: `[4700.00 -> 4760.00]` (`01:18:20.00 -> 01:19:20.00`) | Est. `4.6s` (`16w`)
  - *Visual Cue*: Cage naming Secretary Iris's birthday, son in Australia, and forgotten Greenwich fuel orders
  > Cage rattles off classified orders and Secretary Iris's private secrets until Brigham runs out of excuses.

- **[ORIG `o50` | `H49` — Brigham / Cage / Rita]** | Source clip: `[4844.04 -> 4859.61]` (`01:20:44.04 -> 01:20:59.61`) | Trimmed: `15.55s` (`1` part(s): `[4844.04 -> 4859.59]`)
  - *Purpose*: Safe Opened — Brigham admits he would bomb the Omega out of existence and unlocks his wall safe for the transponder.
  - *Verbatim Audio*: "According to you, this concerns the whole world. / Well, what would you do if you believed everything I just told you? / - I would locate this... - Omega. / Bomb it out of existence. / You're not mentally equipped to fight this thing. And you never will be."

- **[NARR `n72`]** | Source visual window: `[4860.00 -> 4882.00]` (`01:21:00.00 -> 01:21:22.00`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Brigham handing over the metallic transponder; Cage and Rita walking out into the hall
  > Brigham hands over the working transponder, and for the first time, Cage admits he has no idea what happens next.

### Section 9: One Life Left and Recruiting J Squad

- **[NARR `n73`]** | Source visual window: `[4886.00 -> 4935.50]` (`01:21:26.00 -> 01:22:15.50`) | Est. `6.5s` (`23w`)
  - *Visual Cue*: MPs swarming Whitehall courtyard; Cage and Rita stealing a sedan; Cage stabbing transponder prongs into his thigh
  > Alarms blare as guards swarm the courtyard. Stealing a sedan, Cage jams the transponder straight into his own thigh to trigger a vision.

- **[ORIG `o51` | `H50` — Cage <-> Rita]** | Source clip: `[4935.68 -> 4955.80]` (`01:22:15.68 -> 01:22:35.80`) | Trimmed: `15.05s` (`2` part(s): `[4935.68 -> 4948.73], [4953.78 -> 4955.78]`)
  - *Purpose*: Louvre Discovery — Transponder vision reveals the Omega hiding inside a flooded garage underneath the Louvre in Paris.
  - *Verbatim Audio*: "CAGE: It's the Louvre. / RITA: Where? Where are you? / CAGE: I'm inside now. It's flooded. / Now I'm going down. I'm in a garage. A garage underneath the museum. / RITA: The Omega. Can you see it? / It's in Paris."

- **[NARR `n74`]** | Source visual window: `[4956.00 -> 4978.00]` (`01:22:36.00 -> 01:22:58.00`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: Black-armored Exosuit soldier chasing the sedan, leaping onto it, and slamming/flipping the car violently
  > Seconds later, an armored soldier in a combat Exosuit tears down the street, slams straight into their car, and flips it across the pavement.

- **[NARR `n75`]** | Source visual window: `[4990.00 -> 5045.80]` (`01:23:10.00 -> 01:24:05.80`) | Est. `9.0s` (`32w`)
  - *Visual Cue*: Cage waking in a military hospital bed beneath a red IV blood bag, panicking as the nurse speaks
  > Cage wakes up strapped to a hospital bed with a red IV drip hanging above him. He begs for news of Rita, only for the nurse to admit they gave him blood.

- **[NARR `n76`]** | Source visual window: `[5072.00 -> 5095.50]` (`01:24:32.00 -> 01:24:55.50`) | Est. `4.9s` (`17w`)
  - *Visual Cue*: Rita storming through the hospital doors alive and raising a pistol to reset Cage
  > Moments later, Rita kicks the hospital door open alive—and immediately raises a gun to send him back.

- **[ORIG `o52` | `H51` — Rita <-> Cage]** | Source clip: `[5095.64 -> 5113.32]` (`01:24:55.64 -> 01:25:13.32`) | Trimmed: `14.78s` (`2` part(s): `[5095.64 -> 5101.85], [5104.74 -> 5113.32]`)
  - *Purpose*: Reversal / Crisis — Cage stops Rita in panic, revealing the hospital blood transfusion stripped his reset power for good.
  - *Verbatim Audio*: "- Sorry, Cage. - No! Whoa. Wait! Wait! / I'm out. I'm out. They gave me blood. / I lost the power. / I feel it. / I can't reset the day anymore."

- **[ORIG `o53` | `H52` — Cage -> Rita]** | Source clip: `[5127.68 -> 5143.52]` (`01:25:27.68 -> 01:25:43.52`) | Trimmed: `15.82s` (`1` part(s): `[5127.68 -> 5143.50]`)
  - *Purpose*: Final Countdown — With less than three hours until the invasion, Cage vows to steal a dropship and recruit soldiers crazy enough to hit Paris.
  - *Verbatim Audio*: "We have to kill the Omega before the invasion starts. / That gives us less than three hours. / We need a drop ship to get to Paris in time. / Need more soldiers too. / Now, who's crazy enough to follow us to Paris?"

- **[NARR `n77`]** | Source visual window: `[5149.00 -> 5216.50]` (`01:25:49.00 -> 01:26:56.50`) | Est. `7.3s` (`26w`)
  - *Visual Cue*: Cage walking into J Squad barracks and rattling off deeply personal secrets about Kimmel and Ford
  > With one life left, Cage marches into J Squad's barracks and proves he knows everything about them—even Ford sending his paychecks to a dead friend's family.

- **[ORIG `o54` | `H53` — Griff / Cage / J Squad]** | Source clip: `[5232.20 -> 5258.49]` (`01:27:12.20 -> 01:27:38.49`) | Trimmed: `19.12s` (`3` part(s): `[5232.20 -> 5234.37], [5238.70 -> 5244.37], [5247.18 -> 5258.46]`)
  - *Purpose*: Squad Rally — Griff asks why they should follow him, and Cage steps aside to unveil Rita Vrataski, the Angel of Verdun.
  - *Verbatim Audio*: "Why follow him into combat? / I don't expect you to follow me. / I expect you to follow her. / - That's the Full Metal Bitch. - CAGE: J Squad. / This is Rita Vrataski. / - Otherwise known as... - KUNTZ: Yeah, yeah. / The Angel of Verdun."

- **[NARR `n78`]** | Source visual window: `[5278.00 -> 5321.00]` (`01:27:58.00 -> 01:28:41.00`) | Est. `5.7s` (`20w`)
  - *Visual Cue*: Farell walking into the empty barracks; J Squad armored up in red-lit night dropship over Paris
  > Leaving Farell staring at an empty barracks, the crew steals a dropship and blasts into the night sky toward Paris.

- **[ORIG `o55` | `H54` — Cage <-> Kuntz]** | Source clip: `[5321.32 -> 5341.80]` (`01:28:41.32 -> 01:29:01.80`) | Trimmed: `20.45s` (`1` part(s): `[5321.32 -> 5341.77]`)
  - *Purpose*: One Fatal Rule — Cage warns J Squad never to kill an Alpha, or the Omega will reset the day and erase everything.
  - *Verbatim Audio*: "- Right, it's guarded by an Alpha. - KUNTZ: Just kill it. / Okay? / No! / You heard what Cage said. / Do not kill an Alpha. / If we do, the Omega will reset this whole day. / We'll never remember we had this conversation. / They're gonna know we're coming. / What am I supposed to do if an Alpha is about to kill me? / You take a hit for the team."

- **[NARR `n79`]** | Source visual window: `[5365.00 -> 5412.00]` (`01:29:25.00 -> 01:30:12.00`) | Est. `8.4s` (`30w`)
  - *Visual Cue*: Green Mimic plasma flak ripping open the night dropship; Kimmel lost; Cage unhooking Rita while staying aboard
  > Over Paris, Mimic flak tears the dropship in half. Kimmel is blown out into the dark, Ford leaps, and Cage unhooks Rita's drop line while staying inside the burning wreck.

### Section 10: The Louvre Sacrifice and a New Tomorrow

- **[NARR `n80`]** | Source visual window: `[5425.00 -> 5558.00]` (`01:30:25.00 -> 01:32:38.00`) | Est. `7.3s` (`26w`)
  - *Visual Cue*: Flooded Paris streets and Louvre courtyard; Cage crawling out of water and regrouping with Rita, Ford, Skinner, and injured Griff
  > Down in the flooded streets outside the Louvre, only four squad members crawl out alive. Cage regroups with Rita, Ford, Skinner, and a badly injured Griff.

- **[ORIG `o56` | `H55` — Skinner / Cage / Rita]** | Source clip: `[5585.60 -> 5618.40]` (`01:33:05.60 -> 01:33:38.40`) | Trimmed: `31.83s` (`2` part(s): `[5585.60 -> 5600.15], [5601.10 -> 5618.38]`)
  - *Purpose*: Courtyard Crisis & Plan — With a thousand Mimics between them and the pyramid, Cage spots a downed dropship to ram across the courtyard.
  - *Verbatim Audio*: "SKINNER: Must be a thousand mimics between us and the pyramid. / What we gonna do? Walk up to the front door? / - If we stay here, we die. - SKINNER: Yeah? / We'll never get through. / We could. / In that. / That ship will never fly. / Doesn't need to fly. / It just needs to get us across there with speed. / If the engines are still running, we could steer it with the power levers. / Skinner. Clear a path."

- **[NARR `n81`]** | Source visual window: `[5620.00 -> 5644.50]` (`01:33:40.00 -> 01:34:04.50`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: Skinner firing to clear a path while Cage and Rita sprint into the downed dropship cockpit and flip switches
  > Skinner lays down cover fire while Cage and Rita climb into the battered cockpit and fight to spark the dead engines back to life.

- **[ORIG `o57` | `H56` — Griff -> Squad]** | Source clip: `[5644.76 -> 5651.00]` (`01:34:04.76 -> 01:34:11.00`) | Trimmed: `6.24s` (`1` part(s): `[5644.76 -> 5651.00]`)
  - *Purpose*: First Volunteer — Injured Griff refuses to slow them down and insists on staying behind to buy them time.
  - *Verbatim Audio*: "GRIFF: I'm not gonna be any good in there, mate. / Let me buy you some time."

- **[NARR `n82`]** | Source visual window: `[5654.00 -> 5685.00]` (`01:34:14.00 -> 01:34:45.00`) | Est. `5.4s` (`19w`)
  - *Visual Cue*: Engines roaring; Ford realizing Griff and Skinner are staying behind at the back of the ship
  > The engines catch, and Ford yells for them to climb aboard—only to realize neither Griff nor Skinner is coming.

- **[ORIG `o58` | `H57` — Griff <-> Skinner]** | Source clip: `[5685.36 -> 5697.00]` (`01:34:45.36 -> 01:34:57.00`) | Trimmed: `8.38s` (`2` part(s): `[5685.36 -> 5691.33], [5694.58 -> 5696.98]`)
  - *Purpose*: Final Farewell — Griff tells Ford to go and promises to see him in the next life as Skinner grins beside him.
  - *Verbatim Audio*: "GRIFF: Go, brother. You gotta go, man. / I'll see you in the next life. / Bollocks."

- **[NARR `n83`]** | Source visual window: `[5698.00 -> 5717.40]` (`01:34:58.00 -> 01:35:17.40`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: Dropship skidding away across flooded pavement as Griff and Skinner brace against oncoming Mimic horde
  > As the dropship blasts across the flooded courtyard, Griff and Skinner plant their boots in the water to hold back an ocean of Mimics.

- **[ORIG `o59` | `H58` — Griff & Skinner (Last Stand)]** | Source clip: `[5717.50 -> 5733.50]` (`01:35:17.50 -> 01:35:33.50`) | Trimmed: `15.98s` (`1` part(s): `[5717.50 -> 5733.48]`)
  - *Purpose*: Explosive Sacrifice — Griff and Skinner gun down Mimics until their rifles click empty ('Reload!'), pull their explosive pins, and blow themselves up with the horde.
  - *Verbatim Audio*: "Come on, you bastards! Come on! / COMPUTER: Reload. / Reload. Reload."

- **[NARR `n84`]** | Source visual window: `[5737.00 -> 5869.00]` (`01:35:37.00 -> 01:37:49.00`) | Est. `8.4s` (`30w`)
  - *Visual Cue*: Mimics slamming onto dropship windshield; Ford hit in cabin; Cage and Rita crashing straight through the Louvre glass pyramid
  > Their sacrifice buys the final seconds. Mimics swarm the windshield and take out Ford in the back before Cage and Rita slam the ship straight through the Louvre's glass pyramid.

- **[NARR `n85`]** | Source visual window: `[5905.00 -> 5948.50]` (`01:38:25.00 -> 01:39:08.50`) | Est. `5.2s` (`18w`)
  - *Visual Cue*: Flooded subterranean vault; bioluminescent Omega glowing beneath water guarded by an Alpha Mimic
  > Sinking into the flooded vault beneath the museum, they spot the glowing Omega below—guarded by a towering Alpha.

- **[ORIG `o60` | `H59` — Rita <-> Cage]** | Source clip: `[5948.64 -> 5963.20]` (`01:39:08.64 -> 01:39:23.20`) | Trimmed: `14.55s` (`1` part(s): `[5948.64 -> 5963.19]`)
  - *Purpose*: Vault Showdown — Rita refuses to let Cage draw the Alpha away and hands him the grenades, knowing neither will survive.
  - *Verbatim Audio*: "No. You won't make it 10 feet before that thing kills you, Cage. / - I can do it. - Take the grenades. / I can do it. / Listen to me. Listen to me. / Neither one of us is getting out of here."

- **[NARR `n86`]** | Source visual window: `[5964.00 -> 5985.00]` (`01:39:24.00 -> 01:39:45.00`) | Est. `4.1s` (`14w`)
  - *Visual Cue*: Rita leaning close over tearful Cage in dim firelight for a quiet goodbye kiss
  > Cage knows she's right. In the dim firelight, they share one final, quiet goodbye.

- **[ORIG `o61` | `H60` — Rita -> Cage]** | Source clip: `[5985.36 -> 6001.30]` (`01:39:45.36 -> 01:40:01.30`) | Trimmed: `12.11s` (`2` part(s): `[5985.36 -> 5990.70], [5994.50 -> 6001.27]`)
  - *Purpose*: Emotional Farewell — Rita thanks Cage for getting her this far and wishes she had the chance to know him better.
  - *Verbatim Audio*: "Thank you... / for getting me this far. / You're a good man, Cage. / I wish I had the chance to know you better."

- **[NARR `n87`]** | Source visual window: `[6005.00 -> 6175.00]` (`01:40:05.00 -> 01:42:55.00`) | Est. `11.2s` (`40w`)
  - *Visual Cue*: Rita luring Alpha across hall; Cage pulling grenade pins, diving underwater, getting impaled as grenade belt detonates and destroys Omega
  > Rita charges into the dark to draw the Alpha away. Cage dives into the deep water, pulls the pins on his grenade belt, and drops them straight onto the Omega as the Alpha impales him—blasting the alien brain to ashes.

- **[NARR `n88`]** | Source visual window: `[6175.50 -> 6229.00]` (`01:42:55.50 -> 01:43:49.00`) | Est. `6.8s` (`24w`)
  - *Visual Cue*: Omega energy washing over Cage; Cage gasping awake in London VIP helicopter landing at Trafalgar Square
  > Dying bathed in the Omega's blue energy, Cage triggers one last reset—gasping awake on the helicopter landing in London before he ever met Brigham.

- **[ORIG `o62` | `H61` — Brigham [On TV]]** | Source clip: `[6230.92 -> 6251.01]` (`01:43:50.92 -> 01:44:11.01`) | Trimmed: `20.09s` (`1` part(s): `[6230.92 -> 6251.01]`)
  - *Purpose*: Victory Broadcast — General Brigham announces a Paris energy surge collapsed the Mimics' capacity to fight as troops advance without resistance.
  - *Verbatim Audio*: "BRIGHAM [ON TV]: Just before sunrise this morning... / a large surge of energy was detected in Paris. / We do not know exactly what this signifies. / But the result appears to be a total collapse of the enemy's capacity to fight. / Russian and Chinese troops are now moving across Europe without resistance."

- **[NARR `n89`]** | Source visual window: `[6264.80 -> 6333.40]` (`01:44:24.80 -> 01:45:33.40`) | Est. `6.5s` (`23w`)
  - *Visual Cue*: J Squad jogging alive and laughing at Heathrow; Cage walking in officer dress uniform into the gym
  > At Heathrow, all of J Squad is alive and well. Restored to his rank, Cage heads straight for the gym to find Rita.

- **[ORIG `o63` | `H62` — Rita -> Cage]** | Source clip: `[6333.50 -> 6346.20]` (`01:45:33.50 -> 01:45:46.20`) | Trimmed: `10.34s` (`2` part(s): `[6333.50 -> 6342.58], [6344.90 -> 6346.17]`)
  - *Purpose*: Ending Payoff — Seeing him in his officer uniform, Rita gives her gruff greeting and Cage lets out a quiet laugh.
  - *Verbatim Audio*: "Yes? / What do you want? / [CHUCKLES]"

- **[NARR `n90`]** | Source visual window: `[6346.20 -> 6346.50]` (`01:45:46.20 -> 01:45:46.50`) | Est. `4.3s` (`15w`)
  - *Visual Cue*: Final frame on Cage's knowing smile as screen cuts to black
  > She has no idea who he is. But he knows her middle name is Rose.
