# Media Notes: Edge of Tomorrow (2014)

## 1. Technical, Subtitle & Audio Observations
- **Usable Narrative Window**: `15.0s -> 6346.2s` (`00:00:15.0 -> 01:45:46.2`).
- **Excluded Encoder & Credits Segments**:
  - `6.0 -> 12.1s`: Encoder credit SRT cue (`Exclusive DS4K SDR Encoded By VITOENCODES`) — not burned into video frames.
  - `6346.5 -> 6869.9s`: End credits (`check_end` frame at `6346.5s` cuts to `"DIRECTED BY DOUG LIMAN"` on black while Cage's chuckle finishes over the cut) plus trailing encoder cues (`6805.2 -> 6869.9s`).
- **Frame Geometry**: Native `1920x1080` (`16:9`) encode with baked-in horizontal black letterbox bars framing a `~2.39:1` theatrical picture. No burned-in subtitles, channel bugs, or corner logos appear on any inspected contact sheet (`w01`–`w23`).
- **Embedded Music & Audio Flags (for downstream render prep)**:
  - Diegetic vocal track Willy Moon's `"Railroad Track"` plays over barracks speakers at `689.6–700.2s`, `817.6–827.0s`, `1593.7–1595.8s`, and `2090.7–2093.5s`.
  - Heavy combat effects, sirens, alarms, and orchestral score underscore combat and emotional turns; vocal separation (`demucs --two-stems vocals`) is recommended before final mixing.
- **Speaker Attribution Notes**:
  - Embedded `SRT-SDH` prefixes most speakers cleanly (`CAGE:`, `FARELL:`, `RITA:`, `CARTER:`, `BRIGHAM:`, `SKINNER:`, `KIMMEL:`, `NANCE:`, `GRIFF:`, `FORD:`, `KUNTZ:`, `MONTGOMERY:`). Unprefixed back-and-forth turns in `transcript.json` are resolved below using turn order and visual checks across `w01`–`w23`.

---

## 2. Chronological Scene Breakdown (24 Inspected Windows)

### Window 01 (`15.0 -> 216.0s`) — Global War News Montage & London Arrival
- **Sheet**: `media/frames/w01_news_intro.jpg`
- **Locations**: Studio logos -> rural highway -> newsroom broadcasts (Sky News, BBC, CNN) -> Verdun propaganda graphic -> Trafalgar Square, London.
- **Characters**: News anchors, politicians, Sergeant Rita Vrataski (in propaganda poster/footage), General Brigham (voice on TV), Major William Cage (on TV and arriving by helicopter).
- **Visual Facts**:
  - `w01` tiles 0–1 show studio logos; tile 2 shows misty highway; tile 3 shows `"GROUND ZERO"` tactical map of northern Europe.
  - Tile 4 shows Sky News split-screen with lower-third `"MIMICS BREACH PARIS BARRICADES"`; tile 5 shows applauding uniformed troops; tile 6 shows BBC News anchor; tile 7 shows Rita Vrataski carrying a large sword in Exosuit armor with two helmeted soldiers behind her.
  - Tile 8 shows an empty Exosuit mechanical frame under spotlights; tile 9 shows CNN lower-third `"DEVELOPING STORY / MAJOR WILLIAM CAGE"`; tile 11 shows Cage in US dress uniform addressing cameras before a command center wall of monitors.
  - Tiles 13–15 show a military helicopter flying past Big Ben and landing on Trafalgar Square in front of the National Gallery.
- **Key Dialogue**:
  - `54.8 -> 73.0`: News voices report the Mimic meteor hit outside Hamburg five years ago, millions dead, and aliens that "mimic and even anticipate our actions."
  - `73.0 -> 81.2` `BRIGHAM [ON TV]`: "If we do not defeat them in France, we'll be fighting them in London then New York, then Tokyo. All of humanity's at stake."
  - `93.3 -> 121.0`: Anchors hail a sudden victory at Verdun and introduce `"Rita Vrataski, the Angel of Verdun"`, who killed hundreds of Mimics on her first day using new Exosuit jacket technology.
  - `144.5 -> 160.8`: Broadcast announces 17 nations joined the United Defense Force (UDF) for `"Operation Downfall"`, the largest mechanized invasion in history; Cage finishes on camera: `"We fight. That's what we do."`

### Window 02 (`216.0 -> 496.0s`) — Whitehall Briefing, Blackmail & Arrest
- **Sheet**: `media/frames/w02_whitehall_brigham.jpg`
- **Locations**: Whitehall street -> General Brigham's UDF command office.
- **Characters**: Major William Cage, General Brigham, Military Police (MPs).
- **Visual Facts**:
  - Black SUV stops outside neoclassical Whitehall columns (`w02` tile 0).
  - Brigham's office holds glass display cases with Mimic/Exosuit pieces, US and UK flags, `"UDF"` screen, and a large glowing European tactical map tinted red over continental Europe (`tiles 1–3`).
  - Brigham wears camo fatigues behind his desk; Cage wears his US officer uniform with `"CAGE"` nametag (`tiles 3–13`).
  - Tile 14 shows uniformed MPs arresting Cage outside in the corridor; tile 15 shows Cage unconscious on gray military duffel bags, handcuffed (`487.3s`).
- **Key Dialogue**:
  - `234.4 -> 262.8` `BRIGHAM`: Outlines Operation Downfall (invading France, Mediterranean, Scandinavia while Russia/China push east) and admits `"A lot of good soldiers are gonna die tomorrow, major"`, asking Cage to protect his public image.
  - `283.8 -> 295.4` `BRIGHAM -> CAGE`: `"I didn't ask you here to sell me. Sell the invasion."` Orders Cage to ship to the coast in one hour with a camera crew on the first wave in France.
  - `319.0 -> 347.7` `CAGE -> BRIGHAM`: Admits he only did college ROTC, lost his advertising firm, `"I'm not a soldier, really"`, and `"Can't stand the sight of blood. Not so much as a paper cut."`
  - `364.0 -> 383.0` `BRIGHAM -> CAGE`: `"It's not an offer, major. It's an order."` Confirms he already transferred Cage under his command.
  - `408.0 -> 443.2` `CAGE -> BRIGHAM`: Threatens to use his media influence to blame Brigham when the body bags return: `"Are you blackmailing me, major?"` / `"I would prefer not to be filming acts of heroism and valor on that beach tomorrow."`
  - `456.1 -> 476.1` `BRIGHAM -> CAGE / GUARDS`: `"You won't be."` Cage exits thanking him; Brigham orders `"Arrest this man."` Cage bolts down the Whitehall corridor (`478.2 -> 485.0`), faces an MP raising a taser (`485.67 -> 486.33`), gets tasered and knocked out, and lies unconscious in cuffs on gray duffel bags at FOB Heathrow (`487.0 -> 495.7`) before blinking awake (`497.8 -> 504.0`).

### Window 03 (`496.0 -> 700.0s`) — Loop 1: Awakening at FOB Heathrow & Meeting Farell
- **Sheet**: `media/frames/w03_heathrow_farell.jpg`
- **Locations**: Forward Operating Base (FOB) Heathrow outdoor tarmac -> barracks walkway -> J Squad hangar interior.
- **Characters**: Cage (handcuffed), Processing Sergeant, Master Sergeant Farell, soldiers in formation.
- **Visual Facts**:
  - Tile 0–1 show Cage waking on gray duffel bags in handcuffs on wet concrete tarmac; tile 2 shows a red London double-decker bus driving past painted with Rita Vrataski's sword-wielding `"Full Metal Bitch"` poster.
  - Tile 3 shows the Black Processing Sergeant in desert camo confronting Cage; tiles 4–12 show Master Sergeant Farell (green BDU, mustache, cap) walking Cage past rows of parked tilt-rotor dropships (`tile 10`) and yellow barracks trailers (`tiles 11–12`).
  - Tile 13 shows Farell inspecting a small manila/yellow card handed over to him; tile 15 shows dark crowded J Squad barracks (`Nance` and a bald/short-haired soldier visible).
- **Key Dialogue**:
  - `528.8 -> 541.6` `SERGEANT -> CAGE`: `"On your feet maggot!"` Threatens him until `FARELL` intervenes.
  - `547.8 -> 591.3`: Cage learns he is at `"Forward Operating Base Heathrow"`, which is on lockdown before the invasion (`"No calls, in or out"`).
  - `593.6 -> 628.7`: Farell identifies himself as `"Master Sergeant Farell"` from `"Science Hill"` in Kentucky (`634.3 -> 650.9` exchanges banter about Cranbury, New Jersey tomatoes). Cage begs for a phone call, claiming he was railroaded.
  - `660.1 -> 688.7` `FARELL -> CAGE`: Reveals Cage's transfer paperwork brands him `"a deserter"` `"caught impersonating an officer"` who will try to make outside calls to dodge combat: `"Private Cage."`

### Window 04 (`700.0 -> 1000.0s`) — Loop 1: J Squad Barracks & Invasion Morning Suit-Up
- **Sheet**: `media/frames/w04_jsquad_suiting.jpg`
- **Locations**: J Squad barracks -> Exosuit armor rigging bay -> Heathrow tarmac.
- **Characters**: Farell, Cage, J Squad (`Nance`, `Kimmel`, `Skinner`, `Griff`, `Ford`, `Kuntz`), Rita Vrataski (brief pass-by).
- **Visual Facts**:
  - Tiles 0–7 show Farell presenting Cage to J Squad inside the dimly lit barracks; tile 3 shows heavyset `Kimmel` wearing a sleeveless `"MIMIC"` shirt holding cards beside `Nance` in her quilted vest.
  - Tiles 8–11 show morning suiting up in cramped yellow/black Exosuit rigging stalls (`Griff` wears a yellow-and-black floral shirt underneath his suit; Cage in helmet looks alarmed).
  - Tiles 12–15 show armored Exosuit troops marching out onto the tarmac; tile 14 shows `Rita Vrataski` in dark red-accented Exosuit walking past Cage's squad.
- **Key Dialogue**:
  - `700.2 -> 733.4` `FARELL`: Calls combat `"the fiery crucible in which the only true heroes are forged"` and dumps Cage into `J Squad`.
  - `758.6 -> 784.0` `FARELL / J SQUAD`: Drills squad motto: `"Through readiness and discipline, we are masters of our fate."`
  - `785.6 -> 813.9` `FARELL -> J SQUAD / CAGE`: Orders J Squad to make Cage `"combat ready at 0600 tomorrow"`, instructing them to beat him if he runs. Cage protests `"I will never be combat ready."`
  - `895.0 -> 932.1` `J SQUAD / CAGE`: Kimmel complains about suiting up (`"I got to be free, man"` without pants), Griff jokes about never being with two girls at once, and Cage admits he has never worn an Exosuit and asks `"Where is the safety?"`
  - `969.5 -> 983.2`: Squad spots Rita passing (`"Bloody hell, it's the Full Metal..."`); Farell orders `Griff` to `"Take care of Private Cage"` (`"Something tells me it won't be nearly that long"`).

### Window 05 (`1000.0 -> 1230.0s`) — Loop 1: Dropship Launch, Flak Ambush & Beach Landing
- **Sheet**: `media/frames/w05_dropship_launch.jpg`
- **Locations**: Boarding ramp -> tilt-rotor dropship interior over English Channel -> French invasion beach.
- **Characters**: Cage, Farell, Skinner, Griff, Kimmel, Nance, dropship troops.
- **Visual Facts**:
  - Tile 0–2 show rows of Exosuit soldiers boarding tilt-rotor dropships taking off from Heathrow; tile 3 shows the fleet crossing the White Cliffs of Dover.
  - Tiles 4–10 show soldiers hanging locked in ceiling drop racks (`Cage` with bright orange `"RELEASE"` handle near his shoulder; `Kimmel` laughing in tile 5; `Griff` and `Nance` visible in tiles 8–9).
  - Tile 11 (`1133.4 -> 1152.0`) shows a dropship hit by flak mid-air with the hull/wing exploding and soldiers dropping (`1142.5 -> 1159.3`); `1160.0 -> 1179.0` shows Cage and burning ship wreckage plummeting through the sky toward the beach (`1183.6`); tiles 12–15 show Cage crashing onto smoky sand, Kimmel smiling on landing (`tile 13`, stuffed teddy bear strapped on chest), and soldiers scattering under fire.
- **Key Dialogue**:
  - `1051.0 -> 1068.4` `FARELL`: `"We lost Germany. We lost France. If we lose today we won't get to fight another."`
  - `1070.1 -> 1085.5` `SKINNER -> CAGE`: `"I think there's something wrong with your suit... There's a dead guy in it."` / `"Watch your back out there, sir. No one else will."`
  - `1095.0 -> 1108.4` `CAGE -> GRIFF`: Panics asking `"How do I turn the safety off of my weapon?"` right as the alarm blares.
  - `1129.2 -> 1159.3` `FARELL`: Dropship takes fire; Farell orders `"Cage! Drop or die!"` Cage plunges screaming onto the beach.
  - `1191.4 -> 1197.3` `KIMMEL`: Cheers `"Yeah! Whoo! We made it!"` upon hitting the beach.
  - `1219.3 -> 1221.1` `COMPUTER`: `"Select language."` (Cage inadvertently triggers Japanese UI during impact; verified in `w06` tile 9).

### Window 06 (`1230.0 -> 1498.0s`) — Loop 1: Beach Slaughter, Alpha Kill & First Death
- **Sheet**: `media/frames/w06_beach_alpha_death.jpg`
- **Locations**: Smoking French invasion beach and bomb craters.
- **Characters**: Cage, Farell, J Squad, drones, giant blue Alpha Mimic.
- **Visual Facts**:
  - Tiles 0–5 (`1230.0 -> 1339.0`) show armored troops blown up and falling all around Cage (`1233 -> 1255`, `1294 -> 1305`, `1328 -> 1338`) amid crashing dropships and explosions; Cage crawls through sand and craters, pinned down behind rubble.
  - Tile 9 shows Cage's wrist/shoulder screen displaying a red triangle and Japanese text `"安全オン"` (safety on).
  - Detailed Blue Alpha sequence (`1431.7 -> 1495.0`): Cage blasts a Drone (`1438.5 -> 1448.5`), gets knocked into a crater (`1452.1 -> 1455.5`), and watches a larger glowing-blue Alpha Mimic approach (`1458.9 -> 1463.0`). Cage pulls his trigger only for his rifle/wrist display to flash `"リロード"` (`Reload` — out of bullets, `1464.8 -> 1468.1`). Looking beside a fallen soldier's helmet, he spots a Claymore mine (`"FRONT TOWARD ENEMY"`, `1469.1 -> 1473.5`). The blue Alpha spots him and lunges (`1475.9 -> 1480.5`), Cage triggers the mine point-blank (`1482.7`), and glowing blue-orange Alpha blood pours over Cage's face (`1486.1 -> 1494.9`) as he screams and dies.
- **Key Dialogue**:
  - `1339.3 -> 1352.8` `FARELL / SOLDIERS`: Farell tells retreating Cage `"You're going the wrong way"`; panicking soldiers yell `"They're not supposed to know we're coming. We walked into a slaughterhouse, man!"`
  - `1360.4 -> 1372.9` `CAGE / NANCE / FARELL`: Cage frantically repeats `"My safety! How do I get my safety...?"` while `Nance` detects traces `"Five hundred meters and they're coming in fast!"`
  - `1445.1 -> 1468.1` `CAGE / COMPUTER`: Cage blows up a drone (`"Ha-ha!"`), then his rifle runs empty (`"Reload"`).
  - `1490.4 -> 1494.9`: Cage screams and gasps as Alpha blood dissolves him (`1490.4 -> 1494.9`).

### Window 07 (`1498.0 -> 1833.0s`) — Loop 2: Tarmac Reset & Dying Beside Rita on the Beach
- **Sheet**: `media/frames/w07_loop2_dejavu.jpg`
- **Locations**: FOB Heathrow tarmac -> barracks -> dropship -> French beach.
- **Characters**: Cage, Farell, J Squad, Rita Vrataski.
- **Visual Facts**:
  - Tiles 0–3 show Cage back in handcuffs on Heathrow tarmac (`"Welcome to Heathrow"` painted on hangar behind Farell in tile 0), staring in shock as identical events replay.
  - Tiles 4–6 show Cage returning to J Squad barracks, visibly rattled (`tiles 5–6`).
  - Tiles 7–11 show Cage back in the dropship (`tiles 7, 9, 10` — bright orange `"RELEASE"` tab beside his face, staring terrified as the ship takes flak).
  - Tiles 12–15 show Cage wounded on the smoky beach beside Rita Vrataski (blonde hair, red-striped `"Angel of Verdun"` Exosuit, sword slung across her back), who inspects his wound, pulls the power battery from his suit (`tile 14`), and walks off through flames (`tile 15`) as a blast consumes Cage.
- **Key Dialogue**:
  - `1499.3 -> 1549.9` `SERGEANT / FARELL / CAGE`: Identical wake-up (`"On your feet maggot!"`). Cage asks `"What day is it?"` and Farell replies `"Judgment Day."`
  - `1558.8 -> 1577.2`: Cage interrupts Farell's speech verbatim (`"The only true heroes are forged"`) and warns `"You're not gonna believe what I'm about to tell you."`
  - `1658.6 -> 1673.1` `GRIFF / CAGE`: Cage knows Griff's lines (`"Maybe"` / `"I'm not sure"` on the safety).
  - `1797.4 -> 1829.3` `CAGE / RITA`: Gut-wounded Cage asks `"Is there a lot of blood?"` Rita calmly states `"You have a hole in your chest"`, pulls his suit battery (`"Did you just take my... My battery?"`), and Cage is blown up yelling (`1825.0 -> 1829.3`).

### Window 08 (`1833.0 -> 2072.0s`) — Loops 3 to 6: Trying to Warn J Squad & Saving Rita ("Find Me")
- **Sheet**: `media/frames/w08_loops3to6_findme.jpg`
- **Locations**: Heathrow tarmac -> J Squad barracks -> dropship -> French beach.
- **Characters**: Cage, Farell, MPs, J Squad, Rita Vrataski.
- **Visual Facts**:
  - Tiles 0–1 show Cage pleading urgently with Farell on the Heathrow tarmac (`1840–1859s`).
  - Tile 2 shows red-beret MPs (`"MP"` armband) restraining Cage inside the barracks; tiles 3–4 show Nance and Kimmel listening in surprise as Cage calls out their secrets (`tile 4`: Kimmel shirtless wearing dog tags).
  - Tile 8 shows Cage strapped into the dropship with silver duct tape slapped across his mouth while squadmates ignore him.
  - Tiles 9–15 show Cage fighting more smoothly on the beach (`tiles 9–11`), diving on top of Rita inside the wrecked dropship hull to shield her while firing at charging Mimics (`2016.25 -> 2023.8`, `"You need to get us off this beach"`), shooting swarming Mimics on the hull (`2038.75 -> 2043.75`), and intercepting a blast beside Rita (`tiles 12–15`, `2057.7 -> 2071.95`) where she stares into his open visor (`"Find me when you wake up"`) before an explosion hits.
- **Key Dialogue**:
  - `1840.1 -> 1859.9` `CAGE -> FARELL`: Gives his full real identity (`"Major Bill Cage. I'm U.S. Army Media Relations"`), calls out Farell's hometown (`"Master Sergeant Farell from Science Hill, Kentucky"`), and begs for 30 seconds to save every soldier on base.
  - `1861.2 -> 1930.4` `CAGE -> J SQUAD`: Names every squad member (`Nance`, `Bibble/Kimmel`, `Ford`, `Skinner`, `Griff`), exposes Kimmel's hidden poker hand (`"clubs"`), and pleads `"They know we're coming! ... Your very lives depend on it."`
  - `1960.7 -> 1963.4`: Muffled warning that the ship will explode.
  - `2018.2 -> 2068.9` `CAGE / RITA`: In subsequent beach loops, Cage warns Rita away from the exploding dropship (`"This ship is going to explode!"`) and gets killed saving her; realizing he is looping, `RITA` locks eyes with him and commands: `"Find me when you wake up. ... Come find me when you wake up."`

### Window 09 (`2072.0 -> 2285.0s`) — Loop 7: Playing Along, PT & Rolling Under the Truck
- **Sheet**: `media/frames/w09_loop7_pt_truck.jpg`
- **Locations**: Heathrow tarmac -> J Squad barracks -> outdoor PT ground -> base hangar.
- **Characters**: Cage, Processing Sergeant, Farell, J Squad.
- **Visual Facts**:
  - Tile 0 shows Cage standing calmly beside the Processing Sergeant; tiles 1–5 show Cage stealing keys/uniform or grabbing gear cleanly, winning Farell's trust in barracks (`tile 3, 5` — Ford shirtless holding dog tags in `tile 2`).
  - Tile 6–7 show Cage running PT in fatigues and cap; tile 11–12 show soldiers dropping for push-ups while Cage tries to roll under a moving military truck (`tile 12`: Cage slammed/crushed under the undercarriage).
  - Tiles 13–15 show a later loop where Cage walks calmly out of the barracks/hangar away from J Squad toward the Exosuit training hall (`tile 14–15`).
- **Key Dialogue**:
  - `2096.7 -> 2113.8` `CAGE`: Smoothly introduces himself to J Squad, anticipates Skinner's cufflinks joke, and picks the truck keys from Farell's pocket (`"Keys in the... left pocket, probably"`).
  - `2127.4 -> 2141.2` `FARELL / CAGE`: Cage promises `"Oh, no. I'm not gonna run. Not a chance."`
  - `2158.1 -> 2194.8`: Squad jogs PT chanting `"Kill!"` while Ford and Nance banter; Cage slips away (`"Grab this, sarge!"`), triggers 50 push-ups for the platoon (`2196.7 -> 2219.5`), and dies trying to roll beneath a passing military truck (`2224.8 -> 2229.2`: `"Aah!"` / `"What the hell were you thinking?"`).

### Window 10 (`2285.0 -> 2512.0s`) — Meeting Rita in the Gym & Dr. Carter's Workshop
- **Sheet**: `media/frames/w10_gym_carter_intro.jpg`
- **Locations**: Red-and-gray striped training gym -> Heathrow airfield exterior -> `"WEAPONS REPAIR"` workshop door -> Dr. Carter's lab/bay.
- **Characters**: Cage, Rita Vrataski, Dr. Carter.
- **Visual Facts**:
  - Tiles 0–3 show Cage crossing the red-and-gray training room floor to approach Rita, who wears a black sleeveless tank top and dark pants while working out.
  - Tiles 5–7 show Cage and Rita walking outdoors past missile racks on the tarmac (`tile 5`: missile warhead visible behind them).
  - Tiles 8–10 show welding sparks inside a bay; Dr. Carter (bearded, disheveled, wearing dark blue coveralls and welding mask) peeks through a metal door stenciled `"WEAPONS REPAIR"` (`tile 10`).
  - Tiles 11–15 show Rita introducing Cage to Carter inside the cramped equipment room.
- **Key Dialogue**:
  - `2315.5 -> 2339.2` `CAGE / RITA`: Cage repeats Rita's own beach words (`"Have I got something on my face?"` / `"You said to find you when I wake up"`). Rita instantly grasps his situation (`"Come with me. Now."`).
  - `2342.7 -> 2397.9` `RITA / CAGE`: Warns Cage not to tell anyone else (`"psych ward"` or `"dissected for study"`), confirms he killed a `"bigger. Bluish"` Mimic and absorbed its blood, and explains `"What happened to you happened to me. I had it. I lost it."` Refuses to free him until he helps with `"Winning the war."`
  - `2437.2 -> 2475.3` `CARTER / RITA / CAGE`: Rita tells Carter `"He's me. Before Verdun."` Carter immediately runs a `"How many fingers am I holding up behind my back?"` baseline check (`tile 11–12`), confirming this is Cage's first loop meeting him.
  - `2484.2 -> 2504.5` `CARTER / RITA`: Introduces himself (`"Dr. Carter. Particle physics. Advanced microbiology."`), a former top analyst at Whitehall demoted to `"a mechanic with psychiatric delusions"` after believing Rita.

### Window 11 (`2512.0 -> 2800.0s`) — The Hive Mind, Verdun's Trap & The Reset Rule
- **Sheet**: `media/frames/w11_hive_mind_briefing.jpg`
- **Locations**: Dr. Carter's workshop (`"27L"` stenciled wall, glowing orange wall lights).
- **Characters**: Cage, Rita Vrataski, Dr. Carter.
- **Visual Facts**:
  - Tiles 1–3, 6–7 show Carter operating a blue 3D holographic projection above the workbench illustrating Mimic anatomy: clawed Drone projections (`tile 1`), branching Alpha network, and a glowing spherical Omega core at the center (`tiles 2–3, 7`).
  - Tiles 8–14 show tight reaction shots of Cage listening in disbelief (`tiles 8, 11–13`) and Rita standing firm with crossed arms (`tiles 9–10, 14`).
  - Tile 15 transitions back to the striped Exosuit training room where Cage suits up for combat training (`2791s`).
- **Key Dialogue**:
  - `2514.7 -> 2566.2` `CARTER / RITA`: Explain the Mimics are a single organism: common Drones are `"claws"`, rare Alphas (`"one in 6.18 million"`) are the `"central nervous system"`, and the `"Omega"` is the `"brain"` that resets the day whenever an Alpha dies, remembering everything (`"an enemy that knows the future can't lose"`).
  - `2568.3 -> 2583.9` `RITA`: Reveals humanity was `"allowed to win"` at Verdun so the Omega could lure the UDF into committing everything to Operation Downfall (`"Operation Downfall isn't our endgame, it's the enemy's"`).
  - `2591.7 -> 2639.7` `CARTER / RITA`: Compare Mimics to cosmic viral asteroids; by absorbing Alpha blood, Cage entered the nervous system and hijacked the Omega's reset trigger.
  - `2648.1 -> 2654.8` `CAGE / RITA`: `"How do I control it?"` / `"You have to die. Every day. Until the Omega's destroyed."`
  - `2695.7 -> 2785.6` `RITA / CARTER / CAGE`: Explain the Omega hunts Cage mentally and triggers `"visions"` revealing its location; Rita saw it at Verdun before losing the power, and tells untrained Cage `"You're gonna get me there. And I'm gonna kill it."`

### Window 12 (`2800.0 -> 3105.0s`) — Training Montages, Pistol Resets & Dam Visions
- **Sheet**: `media/frames/w12_training_visions.jpg`
- **Locations**: Training gym -> Heathrow tarmac (repeated wakes) -> Dr. Carter's workshop -> French beach.
- **Characters**: Cage, Rita, Carter, Farell (in resets).
- **Visual Facts**:
  - Tiles 0–2, 5–10 show Cage inside his Exosuit sparring against a spinning yellow-and-black multi-bladed mechanical Mimic simulator (`tiles 7–9`), repeatedly getting battered, hurled into walls (`tile 1`), and exhausted.
  - Tile 3 shows Cage snapping awake again face-down in handcuffs on Heathrow tarmac; tile 4 shows Rita facing Cage in her black training tank top; tile 11 shows a dark flash vision of water/corridor (`~3010s`, dam interior).
  - Tiles 12–14 show Cage back in Carter's workshop updating them on the vision; tile 15 shows the smoking French beach battlefield.
- **Key Dialogue**:
  - `2822.9 -> 2865.5` `CAGE / RITA`: After Cage breaks his back in the simulator, Rita states the crucial rule: `"You get injured on the field, you better make sure you die"`—she lost the power at Verdun when she woke in a field hospital with `"three pints of someone else's blood"`. She shoots Cage (`2866.0`) to reset.
  - `2902.2 -> 2909.9` `RITA`: `"It's not enough knowing where they're going to be. You have to know how to kill them."`
  - `2935.6 -> 2961.0` `CAGE / RITA`: Cage asks if he can transfer the blood power by sleeping together; Rita deadpans `"Yep. Tried it."`
  - `3040.9 -> 3084.0` `CAGE / RITA`: Cage skips Carter's test (`"Two fingers behind your back"`), reports seeing `"a dam. It's in the mountains. I saw German writing"`, and Rita replies `"Training's over. ... you need to figure out a way to get us off that beach."`

### Window 13 (`3105.0 -> 3450.0s`) — Beach Trial-and-Error, Skipping Combat & London's Fall
- **Sheet**: `media/frames/w13_beach_grind_london.jpg`
- **Locations**: Heathrow tarmac -> orange-smoke French beach -> J Squad barracks -> London street -> British pub -> Westminster/Thames bridge -> Dr. Carter's workshop.
- **Characters**: Cage, Rita, Skinner, London pub patrons, Dr. Carter.
- **Visual Facts**:
  - Tiles 0–2 show Cage and Rita rehearsing beach survival runs across fiery craters.
  - Tile 3–4 show a dark vision/corridor; tiles 5–6 show Cage dodging Skinner's punch blindfolded in barracks and walking away past supply crates.
  - Tile 7 shows Cage watching white logistics/military vehicles outside Buckingham Palace/Whitehall; tiles 8–10 show Cage sitting at a dimly lit British pub bar while patrons watch TV news and drink; tile 11 (`3352 -> 3368.5`) shows Cage sprinting onto Westminster Bridge as Mimics surge and swim through the churning River Thames, leaping out of the water (`3360.5 -> 3368.5`) as London falls.
  - `3369 -> 3399` & `3445.2 -> 3464.0`: Next loop, Cage demolishes the spinning training dummy in the gym (`3383 -> 3398`, and again right after saying `"You already have"` with a single Exosuit punch at `3445.5`), then cuts immediately to intense beach combat (`3446.5 -> 3464.0`) where he leaps and guns down Mimics alongside Rita.
  - Intense beach combat around `52:17` (`3133.0 -> 3172.0`): Cage and Rita fight side by side across exploding beach trenches (`3135.0 -> 3152.0`) with heavy Exosuit gunfire, Mimic charges, and explosions.
  - Tiles 12–15 show Cage back in Carter's lab (`tile 14–15`) looking defeated as Carter shows him research on the dam.
- **Key Dialogue**:
  - `3112.7 -> 3183.4` `RITA / CAGE`: Through repeated deaths, Cage learns exact beach choreography (`"Stepping left, ducking right"` / `"run 30 paces northwest"`).
  - `3225.2 -> 3242.2` `CAGE / SKINNER`: Cage closes his eyes and effortlessly dodges Skinner's punch (`"Sneaky bastard"`).
  - `3274.9 -> 3334.2` `PUB PATRONS / CAGE`: Cage skips the invasion to drink in a London pub; patrons boast about WWII and call him a `"Coward"` (`3326.4`). Cage replies `"I've been over there. More times than anybody. As a matter of fact, I'm usually long dead by now."` Immediately, sirens wail and power fails (`3330.8 -> 3351.7`) as Mimics hit London.
  - `3401.7 -> 3424.5` `CARTER / CAGE`: Carter identifies the dam as `"Curnera Dam, Germany"`, but Cage despairs: `"we can't get off that beach."` Rita insists `"keep coming here every day and I'll train you"`, and Cage quietly replies `"You already have."`

### Window 14 (`3450.0 -> 3780.0s`) — Breaking Off the Beach & Rita's "300 Times" Confession
- **Sheet**: `media/frames/w14_escape_beach_roadtrip.jpg`
- **Locations**: French beach -> coastal trailer park -> French countryside highway.
- **Characters**: Cage, Rita, J Squad (brief beach moment).
- **Visual Facts**:
  - Tiles 0–2 show Cage and Rita fighting past beach trenches and Mimic sweeps (`tile 2` shows Cage beside Kimmel and squadmates in trench).
  - Tiles 3–4 show static holiday trailers/caravans (`minivan` and `green SUV` parked among trailers) as Cage and Rita sprint down from the hillside (`tile 4`).
  - Tiles 5–9 show Rita and Cage scrambling inside the dented minivan with a towed white caravan trailer, crashing through barriers and dodging a leaping Mimic (`tile 9`).
  - Tiles 10–15 show Cage and Rita driving inland along a quiet rural highway in the battered Exosuit-packed minivan (roof torn open above Cage in tiles 11–15).
- **Key Dialogue**:
  - `3507.2 -> 3538.7` `CAGE / RITA`: Plan their escape at the trailer park: Rita draws Mimics to the green SUV while Cage starts the minivan and disconnects the caravan (`"don't forget to disconnect the caravan"`).
  - `3624.7 -> 3628.1` `RITA / CAGE`: After escaping under radio news that `"London is under attack"`, Rita says `"Good driving"`, and Cage admits `"I forgot to unhook the trailer."`
  - `3673.7 -> 3773.3` `CAGE / RITA`: Cage reveals tiny personal details he only knows from past resets (`"Your brother got lost"` in `"Lyons"` / `"Peyton"`), pushing Rita until she snaps: `"Don't ever mention his name again."` When Cage asks about `"Hendricks"`, she confesses: `"He's dead. And I watched him die 300 times and I remember every detail."`

### Window 15A (`3780.0 -> 4035.0s`) — The Farmhouse, Wounded Rita & Three Sugars
- **Sheet**: `media/frames/w15a_farmhouse_coffee.jpg`
- **Locations**: Abandoned French farmhouse exterior, dusty garage/barn with parked Gazelle helicopter (`F-2ATC`) and vintage Citroen sedan.
- **Characters**: Cage, Rita.
- **Visual Facts**:
  - Tiles 0–1 show Exosuit battle/checking gear before entering the quiet sunlit farmhouse (`tile 2`).
  - Tiles 4–6 show the stone-and-timber barn with an intact Gazelle helicopter outside (`tile 5`) and a vintage car indoors (`tile 4, 9`).
  - Tiles 7–13 show Cage (stripped down to a black t-shirt) treating Rita's wounded shoulder (she wears a torn pale tank top with a patterned quilt over her knees), boiling coffee on a small camp stove, and handing her a dark mug while dropping sugar cubes (`tile 12–13`).
  - Tile 15 shows Rita standing suddenly alarmed as Cage finally confesses.
- **Key Dialogue**:
  - `3861.2 -> 3874.8` `RITA / CAGE`: Rita spots the helicopter (`"Why drive when we can fly?"`) and searches for keys.
  - `3878.8 -> 3919.2`: Cage notices Rita is hurt (`"Let me see"` — groaning in pain) and offers to siphon fuel instead (`"the heli's full of fuel"`).
  - `3937.4 -> 3971.4` `CAGE / RITA`: Cage tries to talk her into resting at the farmhouse (`"Spend the night there"`), while Rita wants to reset (`"I'm tired. I'm in pain. I'd rather just start fresh"`). Cage buys `"Ten minutes"` with hot coffee.
  - `3974.0 -> 3994.5` `RITA / CAGE`: `"Sugar, right?"` / `"No, hold on. Three. You like three."`
  - `4018.6 -> 4044.8` `RITA / CAGE`: Realizing he already knows her exact order, Rita demands `"How many times have we been here? ... Where are the goddamn keys?"`

### Window 15B (`4035.0 -> 4232.0s`) — "I Wish I Didn't Know You" & "My Middle Name Is Rose"
- **Sheet**: `media/frames/w15b_farmhouse_rose.jpg`
- **Locations**: Farmhouse interior -> grassy yard around helicopter `F-2ATC` -> shattered barn wreckage.
- **Characters**: Cage, Rita.
- **Visual Facts**:
  - Tiles 0–2 show Cage confronting Rita indoors before she walks out toward the Gazelle helicopter (`tile 3`, tail number `F-2ATC`).
  - Tile 4 shows Rita seated inside the helicopter cockpit; tiles 5–7 show Cage standing outdoors pleading in warm late-afternoon light.
  - Tiles 8–12 show Cage retrieving a heavy weapon inside the barn and blasting through shattered timber/smoke as a buried Mimic ambushes the yard (`tile 9` shows wreckage flying).
  - Tile 14 shows Rita dying on the ground in Cage's arms; tile 15 shows Cage's eyes opening/resetting on tarmac (`4225s`).
- **Key Dialogue**:
  - `4044.8 -> 4078.3` `CAGE`: Reveals `"if you start that engine, you die. This is as far as you go."` Warns a Mimic is buried 20 yards away (`"Only one of us ever makes it"`).
  - `4082.6 -> 4118.1` `CAGE / RITA`: Cage begs her to hide in the cellar (`"Wait there till I get back"`), confessing: `"You die here. Right here. I can't save you. And if I go on and kill the Omega, you're dead. Forever."` When Rita asks why it matters, Cage admits: `"I wish I didn't know you. But I do."`
  - `4208.4 -> 4213.7` `RITA`: Mortally wounded after the ambush, she whispers `"My middle name is Rose"`, before Cage resets (`4225s`).

### Window 16 (`4232.0 -> 4528.0s`) — Walking Past Rita & Solo Ambush at Curnera Dam
- **Sheet**: `media/frames/w16_solo_dam_trap.jpg`
- **Locations**: Heathrow tarmac -> gym -> dropship -> beach -> snowy mountain Curnera Dam & flooded cavern.
- **Characters**: Cage, Rita, Farell, J Squad (brief), Alpha Mimic.
- **Visual Facts**:
  - Tile 0 shows Cage on tarmac back in uniform; tiles 1–3 show him walking across the red-gray gym past Rita mid-push-up without recruiting her (`tile 3` profile of stunned/puzzled Rita).
  - Tiles 4–7 show Cage taking extra gear in the dropship (`tile 5`: helmetless among helmeted squadmates), blitzing the beach solo (`tile 6`), and flying into darkness/explosions (`tile 7`).
  - Tiles 8–11 show the snowy concrete face of Curnera Dam (`tile 8`), dark interior rooms, and a red-lit industrial tunnel (`tile 10`).
  - Tiles 12–15 show Cage entering the flooded underground cavern, ambushed in glowing cyan mist/water (`tile 13`) by an Alpha Mimic that pins him underwater rather than killing him fast (`tile 14–15`).
- **Key Dialogue**:
  - `4267.8 -> 4283.8` `RITA / CAGE`: In the gym, Rita barks `"Yes? Who said you could talk to me?"`, and Cage answers quietly `"I'm sorry to disturb you, sergeant"` and walks away.
  - `4310.3 -> 4331.0` `GRIFF / CAGE`: Cage refuses a helmet (`"It's a distraction"`) and demands extra 5.56 ammo, eight grenades, and an extra battery.
  - `4472.9 -> 4475.0`: Cage yells `"Finish it!"` at the Alpha as it stalks him in the dark cavern (before drowning/resetting).

### Window 17 (`4528.0 -> 4885.0s`) — The Transponder Plan & Infiltrating General Brigham's Office
- **Sheet**: `media/frames/w17_whitehall_heist.jpg`
- **Locations**: Dr. Carter's workshop -> Whitehall exterior & corridor -> General Brigham's office.
- **Characters**: Cage, Rita, Dr. Carter, General Brigham, Secretary Iris.
- **Visual Facts**:
  - Tiles 0–2 show Carter, Cage, and Rita examining a metallic cylindrical device (`transponder` prototype) on the workbench (`tile 1`).
  - Tiles 3–5 show Cage and Rita striding across Whitehall street and down a long brightly lit corridor (`tile 4`), timing their steps (`tile 5` shows Iris/reception behind them).
  - Tiles 6–11 show General Brigham at his desk answering his telephone (`tile 7`), Cage speaking calmly, Secretary Iris (short blonde hair, dark suit) standing in front of color-bar TV screens (`tile 9`), and Rita sitting alertly behind Cage (`tile 11`).
  - Tiles 12–15 show Brigham opening a dark gray wall safe (`tiles 12–13`) and Cage walking out carrying the retrieved metallic transponder (`tile 15`).
- **Key Dialogue**:
  - `4529.3 -> 4549.1` `CAGE / CARTER`: Cage realizes the dam vision was a trap (`"My guess is it never was. ... They were after my blood"`).
  - `4558.5 -> 4589.6` `CARTER / RITA / CAGE`: Carter shows a `"transponder"` prototype that taps an Alpha's wavelength to locate the Omega; working parts exist inside General Brigham's safe at `"Whitehall"`, and Cage himself is the `"live Alpha"` substitute (`"We got the next best thing"`).
  - `4605.9 -> 4649.6` `CAGE -> RITA`: Orchestrates timed entry past Whitehall security (`"Fifteen. Now. And, turn."`).
  - `4682.0 -> 4697.4` `CAGE / BRIGHAM`: Cage predicts the ringing phone is `"Major General Beaumont, calling from Halifax. His plane's just been delayed"`, shaking Brigham.
  - `4728.5 -> 4760.0` `CAGE / IRIS / BRIGHAM`: Names Secretary `"Iris"`'s birthday (`"September 17th"`), reveals Brigham stationed her son in Australia, predicts she forgot `"the fuel dump at Greenwich"` orders and his canceled dinner call.
  - `4841.2 -> 4881.3` `BRIGHAM / CAGE / RITA`: Brigham hands over the transponder (`"Bomb it out of existence"`), and outside Cage admits `"I don't know. We've never gotten this far."`

### Window 18 (`4885.0 -> 5145.0s`) — The Louvre Vision, Car Crash & Blood Transfusion
- **Sheet**: `media/frames/w18_louvre_vision_transfusion.jpg`
- **Locations**: Whitehall courtyard -> London tunnel -> Whitehall road -> military hospital room & corridor.
- **Characters**: Cage, Rita, Nurse, military guards.
- **Visual Facts**:
  - Tiles 0–1 show MPs swarming outside Whitehall as Cage and Rita steal a car; Cage holds the silver cylindrical transponder inside the front seat (`tile 1`).
  - Tiles 2–3 show dark underwater vision flashes (steel/glass grid and submerged vehicle space).
  - Tiles 4–5 (`4967.6 -> 4976.5`) show a pursuing soldier in a black combat Exosuit leaping onto and slamming into the side/front of their stolen sedan outside Whitehall (`tile 4–5`), violently flipping the car (`4973 -> 4976`; NOT a truck).
  - Tiles 6–13 show Cage regaining consciousness on a hospital bed (`tiles 6–10`) with a red blood transfusion bag hanging over him (`tile 13`: Rita breaking through the hospital door beside the IV drip).
  - Tiles 14–15 show Cage and Rita walking across rain-slicked tarmac outside Heathrow (`tile 15`: `"EDF"` or `"UDF"` stenciled fence behind them).
- **Key Dialogue**:
  - `4901.5 -> 4914.1` `RITA / CAGE`: Under pursuit, Rita shouts `"Stick it in your leg. Do it!"`; Cage jams the transponder prongs into his thigh yelling in pain.
  - `4925.3 -> 4955.8` `RITA / CAGE`: Cage sees the Omega's hiding place during the vision: `"It's the Louvre. ... It's flooded. ... I'm in a garage underneath the museum. ... It's in Paris."`
  - `5015.8 -> 5045.6` `CAGE / NURSE`: Cage wakes crying `"What have you done?"` The nurse confirms `"You just needed blood"` and implies Rita did not survive (`"I'm sorry"`), though Rita storms in moments later (`5082.0`: `"I was out of those things in three minutes flat"`).
  - `5095.6 -> 5113.3` `RITA / CAGE`: When Rita raises a gun to reset him, Cage yells `"Stop!"` / `"They gave me blood. ... I lost the power. ... I can't reset the day anymore."`
  - `5127.7 -> 5143.5` `CAGE`: Counts down `"less than three hours"` before the invasion and decides to recruit `"crazy enough"` troops (`J Squad`) and steal a drop ship to hit Paris.

### Window 19 (`5145.0 -> 5420.0s`) — Recruiting J Squad & Night Drop Over Paris
- **Sheet**: `media/frames/w19_recruit_jsquad_paris_drop.jpg`
- **Locations**: Heathrow J Squad barracks -> dark red-lit dropship interior over Paris at night.
- **Characters**: Cage, Rita, J Squad (`Skinner`, `Kimmel`, `Nance`, `Griff`, `Ford`, `Kuntz`), Farell (checking empty barracks).
- **Visual Facts**:
  - Tiles 0–6 show J Squad clustered in the barracks (`tile 2` shirtless Kimmel, `tile 3` Griff in robe & Kuntz beside him, `tile 6` Ford & Skinner staring intently) while Cage and Rita (`tile 7` dark silhouette) recruit them.
  - Tile 8 shows Farell walking into the deserted J Squad barracks (`5289s`).
  - Tiles 9–15 show Cage, Rita, and J Squad fully suited in Exosuits inside a red-lit night dropship (`tiles 10–13`), hit by bright green Mimic flak/plasma beams over Paris (`tile 14`).
- **Key Dialogue**:
  - `5166.8 -> 5198.0` `SKINNER / FORD`: Squadmates confirm Cage knows deeply personal secrets (Kimmel's second-grade teacher `"Miss Polio"`, and Ford assuming his dead friend's name to send paychecks to his family).
  - `5217.2 -> 5258.5` `GRIFF / CAGE / KUNTZ`: Griff refuses to follow a stranger (`"Why follow him into combat?"`); Cage steps aside to reveal Rita (`"I expect you to follow her"` — `"The Angel of Verdun"`), winning J Squad over.
  - `5278.6 -> 5296.0` `FARELL`: Marches into empty bay asking `"Where's J Squad?"`
  - `5321.3 -> 5341.8` `CAGE / KUNTZ`: Warns the squad `"Do not kill an Alpha. If we do, the Omega will reset this whole day"`, leaving them vulnerable (`"You take a hit for the team"`).
  - `5383.3 -> 5410.6` `GRIFF / FORD / CAGE`: Flak rips the dropship; `Kimmel` is lost, `Ford` jumps, and Cage unhooks Rita's drop rack (`"Drop! Drop!"`) while staying aboard (`"You're not hooked in"`).

### Window 20 (`5420.0 -> 5705.0s`) — Louvre Courtyard Regrouping & Griff and Skinner's Last Stand
- **Sheet**: `media/frames/w20_louvre_courtyard_sacrifice.jpg`
- **Locations**: Flooded/dark Louvre courtyard -> burning dropship wreckage near museum walls.
- **Characters**: Cage, Rita, Skinner, Ford, Griff.
- **Visual Facts**:
  - Tiles 0–3 show underwater descent and dark night streets/courtyard in Paris (`tile 2` churning water, `tile 3` dark avenue).
  - Tiles 4–8 show fiery wreckage beside water (`tiles 4–5`) where Cage regroups with Rita, Ford, Skinner, and severely injured Griff.
  - Tiles 9–14 show the survivors creeping past abandoned cars (`tile 10`) toward the downed dropship (`tiles 12–14`), restarting its cockpit switches while glowing displays light up (`tile 11`).
  - Tile 15 shows Skinner/Ford bracing with weapons outside (`UDF` marked vehicle/gear nearby).
- **Key Dialogue**:
  - `5559.0 -> 5588.2` `SKINNER / CAGE / RITA`: Almost out of ammo (`"one Claymore"`, Ford empty, Griff immobile), Cage admits `"I haven't lived this day. I don't know what's gonna happen"` with `"a thousand mimics between us and the pyramid."`
  - `5595.2 -> 5618.4` `CAGE`: Points to the downed dropship (`"Doesn't need to fly. It just needs to get us across there with speed"`).
  - `5644.8 -> 5733.5` `GRIFF / FORD / SKINNER`: Injured Griff stays behind (`"Let me buy you some time. ... I'll see you in the next life"`) alongside Skinner (`"Bollocks"`), standing at the back as the dropship skids away (`5700 -> 5716`). Both fire into the swarming Mimics until their rifles click empty (`"COMPUTER: Reload. Reload. Reload."`, `5718.0 -> 5725.4`), then pull the pins on their chest explosives (`5726.1`) and blow themselves up (`5729.8`) to clear the Mimic horde.

### Window 21 (`5705.0 -> 6010.0s`) — Crashing Into the Louvre Pyramid & Final Goodbye
- **Sheet**: `media/frames/w21_pyramid_crash_goodbye.jpg` (plus `check_kiss` frames `5968–5983s`)
- **Locations**: Flooded Louvre courtyard -> glass Louvre Pyramid -> subterranean flooded museum vault.
- **Characters**: Cage, Rita, Ford (inside dropship cockpit prior to crash), Mimic horde & Alpha.
- **Visual Facts**:
  - Tiles 0–6 show the damaged dropship skidding across shallow flooded pavement through blazing debris (`tiles 0–1`), Cage and Rita fighting the flight sticks as Mimics slam into the cockpit (`tiles 2–5`, Ford hit inside rear cabin, Rita bruised taking hits in `tile 5`).
  - Tile 7 shows the dropship plunging downward through shattered glass/metal frames of the pyramid into dark water (`tile 8` Cage injured on floor, `tile 9` submerged cavern).
  - Tiles 10–15 and `check_kiss` frames (`5968–5983s`) show Cage and Rita face-to-face in dim firelight inside the submerged vault; Rita leans closely over Cage (`5974s`) before emotional close-ups (`5979–6000s`).
- **Inferences**:
  - `Inference:` Ford does not reappear after the dropship plunges into the pyramid (`tile 8` onward), indicating he died in the crash.
  - `Inference:` Based on Rita leaning closely over Cage (`5974s`) followed by Cage's upturned tearful reaction (`5979s`) during the silent gap `[5963.1 -> 5985.4]`, she shares a brief goodbye kiss before speaking her final lines.
- **Key Dialogue**:
  - `5737.3 -> 5830.7` `RITA / CAGE`: Fending off swarming Mimics (`"You have to take over!"` / `"Punch it!"`), Cage crashes the dropship straight down into the flooded pyramid.
  - `5910.6 -> 5963.1` `CAGE / RITA`: Spot the Omega `"In the water"` guarded by an `"Alpha"`. Rita orders Cage to take the grenades and dive for the Omega while she lures the Alpha away (`"Neither one of us is getting out of here"`).
  - `5985.4 -> 6001.2` `RITA -> CAGE`: `"Thank you for getting me this far. You're a good man, Cage. I wish I had the chance to know you better."`

### Window 22 (`6010.0 -> 6175.0s`) — Destroying the Omega
- **Sheet**: `media/frames/w22_omega_destruction.jpg`
- **Locations**: Flooded subterranean vault underneath the Louvre.
- **Characters**: Cage, Rita, Alpha Mimic, the Omega.
- **Visual Facts**:
  - Tiles 0–5 show dark underwater reflections and Rita drawing the Alpha away across the flooded hall (she does not appear in tiles 6–15).
  - Tiles 6–9 show Cage pulling grenade pins (`tile 8`) and swimming downward through glowing blue underwater luminescence (`tiles 6–7, 9`).
  - Tiles 10–13 show the colossal bioluminescent cyan-and-white Omega organism surrounded by whipping tentacles; Cage drops/releases his grenade belt (`tile 11`) as the Alpha impales him, followed by a blinding cyan detonation shattering the Omega (`tile 13`).
  - Tiles 14–15 show Cage floating dead/unconscious as swirling glowing blue Omega tendrils/blood drift across his face (`6169s`), resetting time one final time (`6173.8s` gasp).
- **Key Dialogue**:
  - No spoken dialogue in `6001.2 -> 6173.8s`; `6173.8 -> 6175.5` captures `[GASPS]` as Cage wakes back in the previous day.

### Window 23 (`6175.0 -> 6355.0s`) — Final Reset: A New Tomorrow & Gym Reunion
- **Sheet**: `media/frames/w23_ending_new_day.jpg`
- **Locations**: VIP helicopter over London -> Trafalgar Square -> Whitehall press briefing -> FOB Heathrow tarmac -> training gym.
- **Characters**: Cage (restored Major uniform), Corporal Montgomery, General Brigham (on TV), Farell, J Squad, Rita Vrataski.
- **Visual Facts**:
  - Tiles 0–2 show Cage waking inside the VIP helicopter landing in Trafalgar Square (`same arrival shot as Window 01`, now daytime peace).
  - Tiles 3–4 show `Corporal Montgomery` (female corporal in brown service dress uniform) greeting Cage on the square.
  - Tiles 5–7 show a BBC Breaking News TV monitor announcing `"GENERAL BRIGHAM Press conference from UDF Fleet Command"` (`tile 6`) while Cage listens stunned among cheering brass (`tile 7`).
  - Tiles 8–12 show Cage walking in full officer dress uniform and peaked cap past `Farell` and `J Squad` jogging happily in PT formation (`tile 9`: Kimmel in `"MIMIC"` shirt, Griff in floral shirt smiling, Skinner & Ford jogging; `tile 10`: Cage watching them walk away).
  - Tiles 13–14 and `check_end` frames (`6338.8–6346.5s`) show Cage entering the red-and-gray training gym, Rita pausing mid-push-up to turn toward him (`6338.8s`), Cage smiling (`6342.0s`), and an abrupt cut to `"DIRECTED BY DOUG LIMAN"` on black at `6346.5s` as Cage chuckles (`6345.2–6346.8s`).
- **Key Dialogue**:
  - `6210.9 -> 6223.4` `MONTGOMERY -> CAGE`: `"Welcome to London, major. ... Have you heard the news? Isn't it brilliant?"`
  - `6230.9 -> 6264.6` `BRIGHAM [ON TV]`: Announces `"a large surge of energy was detected in Paris"` before sunrise causing `"a total collapse of the enemy's capacity to fight"`, with troops advancing without resistance.
  - `6264.6 -> 6295.7` `FARELL / J SQUAD`: Cheerful PT banter (`"What are you? Sound off!"` / `"I'm a warrior!"`), all alive and untouched by the slaughter.
  - `6338.8 -> 6346.8` `RITA / CAGE`: Seeing him in his officer uniform, Rita delivers the familiar greeting: `"Yes? What do you want?"`, and Cage lets out a quiet laugh (`[CHUCKLES]`, cut to end title card at `6346.5s`).
