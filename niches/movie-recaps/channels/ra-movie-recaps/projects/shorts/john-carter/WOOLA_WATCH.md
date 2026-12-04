# Watch-Through: John Carter (2012) — After the Drink to the One-Blow Kill (Woola Stretch)

- **Author:** Gemini (Antigravity)
- **Date:** 2026-12-03
- **Channel / Format:** Ra Movie Recaps — Shorts (`1:1`, `800x800` crop from `1920x800` source)
- **Source:** `C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv` (`1920x800`, `24000/1001` = `23.976 fps`, 2-ch AAC audio `[measured]` via `ffprobe`)
- **Range watched:** `2280.0–2436.4 s` (`00:38:00.0–00:40:36.4` `.mkv` `pts_time`) `[measured]`
- **Method / tools used:** Extracted both raw and gamma-lifted (`eq=gamma=1.8:brightness=0.05:contrast=1.1`) video+audio clips with burned-in `.mkv` timestamps (`ffmpeg`), watched with audio; ran gamma-lifted `ffmpeg` scene detection (`eq=gamma=2.2:brightness=0.06`, `select=gte(scene,0)`) plus normalized frame-to-frame correlation on raw grayscale frames (`192x80`, immune to darkness) and visual before/after frame inspection on borderline cuts; measured per-shot raw luma (`mean` and `p95` on `0–255` scale) and `0.1 s`-binned audio RMS (`dBFS`) across all spoken lines; measured horizontal subject `x` pixel coordinates against an `x`-ruler contact sheet (`1920x800` source coordinates, giving both subject center `x` and recommended `800x800` `crop_x = clamp(center_x - 400, 0, 1120)`).
- **Timestamp alignment note:** All timestamps are `.mkv` `pts_time` `[measured]`, matching `media/scene_cuts.json` and `build_timeline.py` (`clip2` cut at `2433.89 s`). The `.srt` runs ~5–7 s late. `media/transcript_2285_2460.json` (Whisper) is mostly aligned within ~0.5–1.5 s, except three corrections `[measured]`:
  1. `"You will hear it, if you choose."` starts at `2296.3 s` (Whisper started at `2292.54 s`, catching John's pain groan).
  2. `"Quit it!"` is spoken at `2394.4–2395.1 s` (Whisper placed it at `2392.90–2394.98 s`, catching John's landing thud).
  3. **`"Stop it!"` is shouted at `2423.0–2423.5 s`** inside John's close-up shot `2422.67–2423.50 s` (Whisper placed it 2.3 s early at `2420.74 s`, over crowd/beating noise).

---

## 1. Beat Log (`2280.0–2436.4 s`)

| Start–end (s) `[measured]` | What happens `[observed]` | Who's on screen `[observed]` | Dialogue / sound | Story meaning `[observed]` | Best shot(s) & x-position `[measured]` |
|---|---|---|---|---|---|
| `2280.0–2288.6` | After swallowing Sola's drink, John (shirtless, chained by both wrists to a stone wall) gags and groans; his POV blurs/warps as the liquid hits; he asks Sola what is in it. | John, Sola | Groans (`2280–2283` `[observed]`); John: `"What's in that stuff?"` (`2286.6–2288.0 s` `[measured]`/`[observed]`) | Drink handoff: the mysterious potion immediately disorients John. | `2280.5–2283.5 s` (John right-of-centre `x≈1320`, `crop_x=920`); `2286.0–2288.4 s` (two-shot: Sola `x≈350`, John `x≈1350`, `crop_x=920` for John) |
| `2288.6–2299.9` | In warped POV close-up, Sola answers in Thark overlaid with whispered English; John cries out in pain as the drink burns through him; Sola touches his chest/shoulder and leans close to speak again. | Sola, John | Sola (Thark + English whisper overlay): `"The voice of Barsoom."` (`2289.5–2291.6 s` `[measured]`/`[observed]`); John pain cry (`2293.0–2295.0 s` `[observed]`); Sola: `"You will hear it... if you choose."` (`2296.3–2298.8 s` `[measured]`/`[observed]`) | Plants the translation effect of the drink (which pays off at the closing sting). | `2289.0–2292.0 s` (blurred Sola face `x≈880`, `crop_x=480`); `2296.3–2299.5 s` (two-shot Sola `x≈680` + John `x≈1400`, `crop_x=800`) |
| `2299.9–2310.5` | High-angle wide shot reveals John is chained inside the nursery surrounded by dozens of crying green baby Thark hatchlings; Sola picks up her wooden vessel and walks out (`2299.9–2305.0`). Cutaway time-lapse of the dark empty doorway and floor of sleeping hatchlings shows time passing into quiet night (`2305.0–2310.5`). | Sola, John, hatchlings | Crying hatchlings fading to quiet night ambience `[observed]` | John is left chained in the nursery as night settles in. | `2300.5–2304.5 s` (John + Sola + hatchlings `x≈860`, `crop_x=460`); skip `2305.0–2310.5` (very dark `mean Y=14.6` `[measured]`) |
| `2310.5–2323.8` | John wakes up chained against the stone wall (`2310.5–2315.5`), discovers several green baby Thark hatchlings curled up sleeping on his chest and lap, and shakes them off gently while chains clink and hatchlings chitter (`2315.5–2323.8`). | John, hatchlings | Chain clinks, hatchling chittering/squeaks `[observed]` | John comes to after the drink and begins looking for a way out. | `2311.5–2314.5 s` (John face waking, centre `x≈960`, `crop_x=560`); `2316.5–2320.5 s` (wide John shaking hatchlings off, centre `x≈940`, `crop_x=540`) |
| `2323.8–2333.4` | John freezes at the sound of a deep growl (`2326.5 s`) and looks right; camera pans across the sleeping hatchlings to a dark stone archway lit from behind, where Woola (a huge, squat, multi-legged Martian lizard-dog) stalks slowly into the chamber. | John, hatchlings, Woola | Low deep growl (`2326.5–2333.4 s` `[observed]`) | First appearance of Woola, introduced like a looming monster. | `2324.2–2327.0 s` (John tense face `x≈640`, `crop_x=240`); `2330.0–2333.2 s` (Woola emerging from archway on right `x≈1480`, `crop_x=1080`, dark — needs gamma lift) |
| `2333.4–2344.9` | John scrambles flat back against the stone wall (`2333.4–2336.4`) whispering `"Easy..."`. Woola steps closer into the light staring intently (`2336.4–2338.2`), John whispers `"Nice monster... dog."` (`2338.2–2341.6`), and Woola flops heavily onto its belly right across the doorway (`2341.6–2344.9`), grunting and watching John. | John, Woola, hatchlings | Chain rattle `[observed]`; John: `"Easy."` (`2335.5–2336.4 s` `[measured]`/`[observed]`); John: `"Nice monster... dog."` (`2338.3–2341.0 s` `[measured]`/`[observed]`); heavy thump & grunt (`2342.4–2344.5 s` `[observed]`) | Visually establishes Woola as a massive guard beast stationed across the exit (never verbally named or assigned in this stretch). | `2334.0–2336.3 s` (John pressed to wall `x≈720`, `crop_x=320`); `2336.6–2338.2 s` (Woola close in doorway `x≈1600`, `crop_x=1120`); `2338.5–2341.4 s` (John close-up `x≈840`, `crop_x=440`); `2342.2–2344.7 s` (Woola flopped blocking doorway `x≈1540`, `crop_x=1120`) |
| `2344.9–2354.9` | Once Woola settles, John stands up (`2344.9–2349.0`) and uses his Martian strength to snap the heavy iron chain off his left wrist (`2349.0–2350.2`). He tumbles back against the wall and freezes in panic checking Woola (`2350.2–2351.8`). **Joke beat:** Woola opens its huge toothy mouth in a giant lazy yawn (`2351.8–2354.9`) and flops right back asleep. | John, Woola | Metallic chain snap & clank (`2350.0 s` `[observed]`); huge comical monster yawn (`2352.0–2354.0 s` `[observed]`) | John realizes he can break free; Woola seems sleepy/harmless enough to sneak past. | `2349.1–2350.2 s` (wrist chain snapping `x≈1080`, `crop_x=680`); `2352.0–2354.5 s` (Woola huge yawn `x≈1240`, `crop_x=840` — sharp & readable) |
| `2354.9–2362.4` | John strains and breaks the second wrist chain (`2354.9–2358.6`), freezing again as Woola snores undisturbed (`2358.6–2360.2`), then quietly drops the chain and slips toward the wall opening (`2360.2–2362.4`). | John, Woola | Chain snap (`2357.8 s` `[observed]`), soft snore (`2359.3 s` `[observed]`) | John is completely unchained and ready to flee. | `2355.0–2356.9 s` (John straining `x≈920`, `crop_x=520`); `2357.1–2358.6 s` (wide breaking second chain `x≈680`, `crop_x=280`); `2358.8–2360.2 s` (sleeping Woola `x≈1150`, `crop_x=750`) |
| `2362.4–2373.5` | **Escape Attempt 1 (Chasm Leap) + Reveal:** John eyes a distant torchlit rampart across the ruins (`2362.4–2364.9`), climbs onto the stone opening, and launches a huge leap across the chasm (`2364.9–2367.1`). He lands in a crouch on the far rampart (`2367.1–2369.2`) — and **Woola is already sitting right there in front of him**. Deadpan close-up of Woola panting (`2369.2–2370.8`); stunned, John mutters `"How the hell did you..."` (`2370.8–2373.5`). | John, Woola | Leap grunt (`2366.7 s`), landing thud (`2367.5 s`), Woola pant `[observed]`; John: `"How the hell did you..."` (`2371.4–2373.2 s` `[measured]`/`[observed]`) | Comedic reveal: Woola is impossibly fast and beat John's super-jump to the landing spot. | `2365.0–2367.0 s` (John leaping from window `x≈840`, `crop_x=440`); `2367.2–2369.2 s` (John lands `x≈780` facing Woola `x≈1560`, `crop_x=760` holds both); `2369.3–2370.8 s` (deadpan Woola close-up `x≈960`, `crop_x=560`); `2371.0–2373.3 s` (John stunned `x≈900`, `crop_x=500`) |
| `2373.6–2382.5` | **Escape Attempt 2 (Sprint & Shove):** John bolts mid-sentence (`2373.8`) sprinting/bounding along the torchlit stone walkway (`2373.8–2377.0`), only to slam straight into Woola blocking the narrow passage (`2377.0–2377.8`). John tries pushing Woola's snout (`2377.8–2379.4`) and shoving its huge flank (`2379.4–2380.8`); Woola refuses to budge and stares back with stubby-tusked dog eyes (`2380.8–2382.5`). | John, Woola | Running footsteps, thud, Woola snorts/barks, John grunting `[observed]` | Woola is actively herding/blocking John from leaving — and too heavy to shove aside. | `2377.9–2379.4 s` (John pushing Woola's snout `x≈820`, `crop_x=420`); `2379.5–2380.8 s` (John shoving Woola's side `x≈640`, `crop_x=280`); `2380.9–2382.4 s` (Woola stubborn close-up `x≈960`, `crop_x=560`) |
| `2382.5–2386.9` | **Escape Attempt 3 (Wall Vault):** John backs up, crouches (`2382.5–2383.7`), and leaps clean over Woola and over a ruined stone wall (`2383.7–2385.2`). Camera follows him down into a stone archway (`2385.5`) — **Woola is already waiting right there** on frame-right (`2385.5–2386.9`). | John, Woola | Leap effort grunt (`2383.8 s`), landing thud (`2385.5 s`) `[observed]` | Even clearing a wall doesn't lose Woola. | `2383.8–2385.1 s` (John soaring over stone wall `x≈960`, `crop_x=560` — crisp silhouette) |
| `2386.9–2396.2` | **Escape Attempt 4 (Sky Leap, Speed-Blur & "Quit it!"):** John squares off with Woola, Woola barks (`2386.9–2388.0`), and John launches sky-high into the dark night (`2388.0–2389.5`). Cut to Woola rocketing across the dust as a high-speed blur (`2389.6–2391.0`); John drops to the ground while Woola blurs past cutting him off (`2391.0–2392.9`). John stumbles up, glares, and shouts **`"Quit it!"`** (`2394.4–2395.1`), then immediately jumps again (`2395.5`). | John, Woola | Woola bark (`2387.5 s` `[observed]`), dust-skid whoosh (`2390–2392` `[observed]`); John: `"Quit it!"` (`2394.4–2395.1 s` `[measured]`/`[observed]`) | First visual proof of HOW Woola keeps beating him: supersonic running speed in a dust blur; John is exasperated like a man scolding a hyperactive dog. | `2387.0–2388.5 s` (John facing Woola `x≈700/1180`, `crop_x=560` frames both); `2389.6–2390.9 s` (Woola speed-blur across dust `x≈900`, `crop_x=500`); `2393.5–2395.3 s` (John yelling `"Quit it!"` `x≈720`, `crop_x=320`) |
| `2396.2–2399.5` | **Escape Attempt 5 (Rock Pillar):** John leaps onto the top of a tall rocky ruin (`2396.2–2398.0`), turns around — and **Woola is already standing on top of the rock** panting happily with its tongue lolling out (`2398.0–2399.5`). | John, Woola | Landing crunch, happy panting `[observed]`, distant drums begin fading in (`~2399.0 s` `[observed]`) | John realizes he cannot outrun Woola; Woola treats the chase like a game and shows playful loyalty rather than malice. | `2396.3–2398.0 s` (John landing on rock pillar `x≈1220`, `crop_x=820`); `2398.1–2399.5 s` (Woola panting happily on rock `x≈680` + John's back `x≈1380`, `crop_x=460`) |
| `2399.5–2406.3` | **Escape Attempt 6 (High Temple Leap — Transition to Feast):** Hearing drums and chanting, John looks up at a towering torchlit temple (`2399.5–2402.2`) and leaps way up into a high temple window/balcony (`2402.2–2404.3`). Below, **Woola streaks up the torchlit stone steps/ramp right into the Thark camp** chasing after him (`2404.3–2406.3`). | John, Woola | Thark drumming & crowd roar (`2399.5+` `[observed]`), deep exhale/`"Oh"` (`2400.9 s` `[measured]`/`[observed]`), Woola bark & rushing steps (`2404.3–2406.3` `[observed]`) | Bridges the escape sequence directly into the night feast: John goes high to escape/scout, and Woola races right into the Thark gathering after him. | `2402.4–2404.2 s` (John flying up to torchlit temple `x≈1150`, temple `x≈680`, `crop_x=560` — dark, needs gamma lift); `2404.4–2406.2 s` (Woola streaking up torchlit ramp `x≈960`, `crop_x=560` — very clear) |
| `2406.3–2413.3` | Crouched inside the elevated temple window alcove (`2406.3–2407.3`), John peers down over the crowded, torchlit Thark celebration (`2407.3–2409.9`). He looks at **Tars Tarkas** seated on his stone throne (`2409.9–2411.4`) and **spots his own glowing medallion tucked into Tars's belt** (`2411.4–2412.7`), reacting intently (`2412.7–2413.3`). | John, Thark crowd, Tars Tarkas | Drums, chanting, Thark laughter (`2409.5–2412.5 s` `[observed]`) | Explains why John lingers on the ledge watching the camp — and connects back to the stolen medallion planted earlier in the Short. | `2406.4–2407.3 s` (John perched in high window `x≈1240`, `crop_x=840`); `2407.4–2408.9 s` (wide feast crowd `x≈960`, `crop_x=560`); `2409.9–2411.4 s` (Tars on throne `x≈960`, `crop_x=560`); `2411.5–2412.7 s` (medallion in Tars's belt `x≈880`, `crop_x=480`) |
| `2413.3–2417.3` | Woola bursts straight into the middle of the crowded Thark feast (`2413.3–2414.5`), stops directly below John's high window, and **barks urgently up at John** (`2414.5–2416.2`); John ducks slightly back inside the alcove (`2416.2–2417.3`). | Woola, Thark warriors, John | Loud barking (`2413.5–2416.5 s` `[observed]`), crowd shouts `[observed]` | Woola tracked John right into the feast and converged on his spot by barking up at him. | `2413.4–2414.4 s` (overhead Woola entering crowd `x≈980`, `crop_x=580`); `2415.3–2416.2 s` (Woola close-up barking upward `x≈840`, `crop_x=440`) |
| `2417.3–2422.7` | Thark warriors grab and strike Woola for barging into the gathering; Woola whips around snapping defensively (`2417.3–2419.3`). John looks down in horror (`2419.3–2420.3`). From John's high POV, a ring of warriors surround Woola on the stone floor and **beat/jab him repeatedly with clubs and poles** while Woola whimpers and curls up (`2420.3–2421.5`). In the background of the low-angle beating shot, John steps forward into the doorway (`2421.5–2422.7`). | Woola, Thark warriors, John | Woola snarls, high-pitched whimpers (`2419–2422` `[observed]`), heavy wood/flesh blows, shouting `[observed]` | Seeing the loyal creature beaten triggers John to abandon hiding and intervene. | `2419.3–2420.3 s` (John horrified face `x≈1120`, `crop_x=720`); `2420.4–2421.5 s` (high-angle warriors beating Woola on floor `x≈880`, `crop_x=480` — clearest view of beating); `2421.6–2422.6 s` (warriors swinging sticks + John stepping out `x≈1320`, `crop_x=760`) |
| `2422.7–2425.2` | In a tight alcove close-up, John leans forward and shouts **`"Stop it!"`** (`2422.7–2423.5`, shout at `2423.0–2423.5 s`), then **leaps wide-armed off the high ledge** (`2423.5–2424.3`) and crashes straight down into the pack of warriors around Woola, knocking 2–3 of them sprawling (`2424.3–2425.2`). | John, Thark warriors, Woola | John: `"Stop it!"` (`2423.0–2423.5 s` `[measured]`/`[observed]`), loud body-crash impact (`2424.3–2425.0 s` `[observed]`) | John leaps into danger to protect Woola. | `2422.7–2423.5 s` (John shouting `"Stop it!"`, `x≈1040`, `crop_x=640` — sharp & well-lit); `2423.55–2424.30 s` (John mid-air leap from balcony, `x≈1380` at peak, **`crop_x=880–960`**) |
| `2425.2–2429.9` | Continuous `4.67 s` whip-panning shot: John lands crouched beside Woola (`2425.2–2425.6`), springs up without hesitation as a giant four-armed warrior turns on him (`2425.6–2426.0`), winds up and delivers **one bare-fist left punch** into the warrior's torso (`2426.05–2426.30`, impact at `2426.22 s`). Camera whip-pans left as the warrior is **blasted backward through the air** (`2426.3–2426.8`), slamming against the stone base where he lies motionless (`2426.9–2428.4`). The hall goes dead silent; camera pans up to **Tars Tarkas** slowly rising from his throne (`2428.4–2429.9`). | John, Woola, Thark warrior, crowd, Tars Tarkas | Punch crack (`2426.2 s`), crashing impact against stone (`2426.8 s`), sudden dead silence (`2427.5+` `[observed]`) | Demonstrates John's lethal Martian-gravity strength in one shockingly effortless blow. | `2425.3–2426.35 s` (crouch → stand → single left punch, John `x≈1280` & warrior `x≈860`, **`crop_x=680`** frames both); `2426.9–2428.4 s` (motionless warrior at stone base `x≈760`, `crop_x=360–560`) |
| `2429.9–2436.4` | Tars Tarkas stands staring at John in stunned silence (`2429.9–2431.9`). Cut to John breathing heavily, **frozen in place looking down at his fist / the dead warrior in stunned disbelief** (he does not walk over to check the body), then glancing up at Tars (`2431.9–2433.9`). Cut back to Tars saying **`"You killed him with one blow."`** (`2433.75–2435.36 s`; shot runs `2433.89–2436.39 s`). | Tars Tarkas, John, Thark warriors | Silence `[observed]`; Tars: `"You killed him with one blow."` (`2433.75–2435.36 s` `[measured]`, clean clip `2433.70–2435.60 s`) | Climax payoff + handoff into existing `clip2` and the closing realization sting. | `2429.9–2431.9 s` (Tars staring `x≈520`, `crop_x=0–120`); `2431.9–2433.9 s` (John looking down/up `x≈1080`, `crop_x=650–680`); `2433.9–2435.6 s` (Tars speaking `x≈520`, `crop_x=0–120`) |

### Direct Answers to Script Questions

1. **The meeting (`2323.8–2354.9 s`):**
   - John is still chained by both wrists against the nursery wall, surrounded by sleeping green hatchlings (`2315.5–2323.8 s` `[observed]`).
   - A low growl draws his attention to the dark archway (`2326.5–2333.4 s` `[observed]`). Woola stalks slowly into the chamber, stops in the doorway, stares at John, and flops heavily onto its belly across the exit (`2333.4–2344.9 s` `[observed]`). Woola does **not** lick him (`[observed]`); it growls, stares, and yawns (`2351.8–2354.9 s` `[observed]`).
   - John presses flat against the wall whispering `"Easy."` (`2335.5–2336.4 s` `[measured]`) and `"Nice monster... dog."` (`2338.3–2341.0 s` `[measured]`).
   - Nobody says or shows Sola/Tars assigning Woola (`[observed]`), nor is Woola named in this stretch (`[observed]`). Visually, Woola enters unannounced and lies across the only doorway, functioning as a guard beast (`[observed]`).
2. **The escape attempts & joke beats (`2349.0–2404.3 s`):**
   - After snapping his chains (`2349.0–2358.6 s` `[measured]`) — punctuated by **Woola's giant toothy yawn** (`2351.8–2354.9 s` `[observed]`) that makes John think the beast is asleep — John makes **six escape attempts** `[observed]`:
     1. **Attempt 1 (`2362.4–2373.5 s`):** Leaps from the nursery wall opening across a chasm onto a distant torchlit rampart (`2364.9–2367.1`). Lands in a crouch (`2367.1`) and **Woola is already waiting right in front of him**, panting deadpan (`2369.2–2370.8`). John stammers `"How the hell did you..."` (`2371.4–2373.2` `[measured]`).
     2. **Attempt 2 (`2373.6–2382.5 s`):** Bolts down a dark torchlit walkway mid-sentence (`2373.8–2377.0`), runs straight into Woola blocking the corridor (`2377.0–2377.8`), and tries shoving Woola's snout and flank (`2377.8–2380.8`); Woola won't budge (`2380.8–2382.5`).
     3. **Attempt 3 (`2382.5–2386.9 s`):** Vaults clean over Woola and over a ruined stone wall (`2383.7–2385.2`), dropping into a stone archway (`2385.5`) — **Woola is already waiting right there** (`2385.5–2386.9`).
     4. **Attempt 4 (`2386.9–2396.2 s`):** Launches sky-high into the night (`2388.0–2389.5`). For the first time we see **how** Woola beats him: Woola rockets across the desert dust as a supersonic blur (`2389.6–2391.0`) and streaks past John's landing (`2391.0–2392.9`). John stumbles up and shouts **`"Quit it!"`** (`2394.4–2395.1 s` `[measured]`).
     5. **Attempt 5 (`2396.2–2399.5 s`):** Leaps onto the top of a tall rocky ruin (`2396.2–2398.0`); turns around to find **Woola already standing atop the rock** panting happily (`2398.0–2399.5`).
     6. **Attempt 6 (`2399.5–2406.3 s`):** Hearing drums, leaps high into an upper temple window/balcony (`2402.2–2404.3`). Woola sprints up the torchlit stone ramp right into the Thark feast after him (`2404.3–2406.3`).
3. **How it ends / transition to the celebration (`2399.5–2416.2 s`):**
   - John does **not** give up, fall asleep, or get captured/brought back (`[observed]`). His sixth leap lands him in the high temple alcove overlooking the night Thark feast (`2406.3–2409.9`), where he spots Tars Tarkas wearing his stolen medallion (`2409.9–2412.7` `[observed]`). Woola chases him straight into the middle of the crowd and barks up at John's ledge (`2413.3–2416.2` `[observed]`).
4. **The beating (`2417.3–2422.7 s`):**
   - Not boredom, drunkenness, or punishment for losing John (`[observed]`): Woola barges straight into the crowded Thark gathering barking up at the temple window (`2413.3–2416.2`), and the warriors immediately surround, grab, and beat/jab the intruding beast with clubs and poles (`2417.3–2422.7` `[observed]`).
   - John watches from the high temple doorway/ledge above (`2414.5–2423.5` `[observed]`).
5. **The kill & timing check (`2422.7–2436.4 s`):**
   - **`"Stop it!"`:** **Correction:** shouted at **`2423.0–2423.5 s`** `[measured]` during John's alcove close-up (`2422.67–2423.50 s`), NOT `~2420.7 s` (Whisper's `2420.74 s` caught crowd noise).
   - **Leap down:** `2423.5–2424.3 s` `[measured]` (airborne peak `~2423.8–2424.0 s`), landing crash into warriors `2424.3–2425.2 s` `[measured]`.
   - **Single punch:** `2426.05–2426.30 s` `[measured]`, fist impact at **`2426.22 s`** `[measured]` (one bare-fist left punch to the torso, zero hesitation `[observed]`).
   - **Warrior thrown back & motionless:** Thrown airborne backward `2426.3–2426.8 s` `[observed]`, lies motionless against the stone base `2426.9–2428.4 s` `[observed]`.
   - **Tars's reaction & John's behavior:** Tars rises (`2428.4–2429.9`) and stares in silence (`2429.9–2431.9` `[observed]`). John does **not** walk over to check the body (`[observed]`); he stands frozen in place staring down in disbelief (`2431.9–2433.9`), then Tars delivers `"You killed him with one blow."` (`2433.75–2435.36 s` `[measured]`; existing `clip2` `2433.70–2435.60 s` is clean).

### Candidate English Film Clips (if wanted)

| Line | `.mkv` in–out (s) `[measured]` | Duration (s) `[measured]` | Audio notes `[observed]` / `[measured]` |
|---|---|---|---|
| `"How the hell did you..."` | `2371.10–2373.20` | `2.10` | Light underscore underneath; quiet tail at `2373.20` (`-49.3 dBFS` `[measured]`). Clean comedic cap to Attempt 1. |
| `"Quit it!"` | `2394.20–2395.20` | `1.00` | Dramatic brass/percussion hit overlaps; speech peaks `-25.0 dBFS` at `2394.5 s` (`[measured]`). Punchy 1 s comedy beat. |
| `"Stop it!"` | `2422.75–2423.50` | `0.75` | Very short (`0.75 s`); heavy beating/crowd noise just before (`2422.7 s`: `-26.9 dBFS`) and landing crash after (`2423.5 s`: `-37.4 dBFS` `[measured]`). Best kept narrated unless padded carefully. |

Existing `clip2` (`"You killed him with one blow."`, `2433.70–2435.60 s`, `1.90 s`) sits in dead room silence (`-60.5 dBFS` before, `-62.5 dBFS` after `[measured]`) and requires no change.

---

## 2. Shot-Cut List (`2280.0–2436.4 s`, covering `2290–2433 s` + handoffs)

All **66 visually verified hard cuts** in `.mkv` `pts_time` `[measured]`. Shots `>= 5.0 s` (the copyright ceiling) are marked **[CEILING >= 5.0s]** so they are split or kept under `5.0 s` in the edit.

| # | Cut time (s) `[measured]` | Shot span (s) `[measured]` | Shot dur (s) `[measured]` | In `scene_cuts.json`? `[measured]` | Brief shot description `[observed]` |
|---|---|---|---|---|---|
| 1 | `2283.782` | `2280.00–2283.78` | `3.78` | Yes | John chained against wall groaning after drink |
| 2 | `2285.742` | `2283.78–2285.74` | `1.96` | Yes | Blurry POV Sola leaning back |
| 3 | `2288.620` | `2285.74–2288.62` | `2.88` | Yes | Two-shot Sola & John (`"What's in that stuff?"`) |
| 4 | `2292.290` | `2288.62–2292.29` | `3.67` | Yes | Warped POV Sola (`"The voice of Barsoom."`) |
| 5 | `2299.923` | `2292.29–2299.92` | `7.63` **[CEILING >= 5.0s]** | Yes | Two-shot John cries out; Sola (`"You will hear it... if you choose."`) |
| 6 | `2305.011` | `2299.92–2305.01` | `5.09` **[CEILING >= 5.0s]** | Yes | High wide Sola leaves John among crying hatchlings |
| 7 | `2310.475` | `2305.01–2310.48` | `5.46` **[CEILING >= 5.0s]** | Yes | Time-lapse dark nursery floor with sleeping hatchlings |
| 8 | `2315.522` | `2310.48–2315.52` | `5.05` **[CEILING >= 5.0s]** | **No — missed** | Close-up John waking chained against wall |
| 9 | `2323.822` | `2315.52–2323.82` | `8.30` **[CEILING >= 5.0s]** | Yes | Wide John shaking sleeping hatchlings off chest/lap |
| 10 | `2333.414` | `2323.82–2333.41` | `9.59` **[CEILING >= 5.0s]** | Yes | John hears growl → pan right to Woola emerging from dark archway |
| 11 | `2336.417` | `2333.41–2336.42` | `3.00` | Yes | Wide from behind Woola onto John pressing back (`"Easy."`) |
| 12 | `2338.253` | `2336.42–2338.25` | `1.84` | Yes | OTS John onto Woola stepping into doorway light |
| 13 | `2341.589` | `2338.25–2341.59` | `3.34` | Yes | Close-up John (`"Nice monster... dog."`) |
| 14 | `2344.884` | `2341.59–2344.88` | `3.29` | Yes | OTS Woola flopping down heavily across doorway |
| 15 | `2349.013` | `2344.88–2349.01` | `4.13` | Yes | Wide John stands up testing chains |
| 16 | `2350.223` | `2349.01–2350.22` | `1.21` | **No — missed** | Close-up left wrist chain snapping |
| 17 | `2351.766` | `2350.22–2351.77` | `1.54` | Yes | Medium close-up John tumbles back, freezes |
| 18 | `2354.852` | `2351.77–2354.85` | `3.09` | Yes | Close-up Woola giant toothy yawn & back to sleep |
| 19 | `2356.938` | `2354.85–2356.94` | `2.09` | Yes | Close-up John straining on second chain |
| 20 | `2358.648` | `2356.94–2358.65` | `1.71` | Yes | Wide John snaps second chain, freezes |
| 21 | `2360.233` | `2358.65–2360.23` | `1.58` | Yes | Close-up Woola still snoring |
| 22 | `2362.402` | `2360.23–2362.40` | `2.17` | Yes | Wide John drops chain and creeps toward wall opening |
| 23 | `2363.695` | `2362.40–2363.70` | `1.29` | Yes | View through stone opening of distant torchlit rampart |
| 24 | `2364.904` | `2363.70–2364.90` | `1.21` | Yes | Close-up John sizing up chasm jump |
| 25 | `2367.073` | `2364.90–2367.07` | `2.17` | **No — missed** | John climbs onto ledge and leaps across chasm (Attempt 1) |
| 26 | `2369.242` | `2367.07–2369.24` | `2.17` | Yes | John lands in crouch facing Woola already waiting |
| 27 | `2370.827` | `2369.24–2370.83` | `1.58` | Yes | Deadpan close-up Woola panting |
| 28 | `2377.041` | `2370.83–2377.04` | `6.21` **[CEILING >= 5.0s]** | Yes | John `"How the hell did you..."` → bolts along dark walkway (Attempt 2) |
| 29 | `2377.834` | `2377.04–2377.83` | `0.79` | Yes | John slams straight into Woola's side |
| 30 | `2379.419` | `2377.83–2379.42` | `1.58` | **No — missed** | John pushes Woola's snout |
| 31 | `2380.795` | `2379.42–2380.80` | `1.38` | Yes | John tries shoving Woola's flank |
| 32 | `2382.463` | `2380.80–2382.46` | `1.67` | Yes | Close-up Woola looking back stubbornly |
| 33 | `2382.881` | `2382.46–2382.88` | `0.42` | **No — missed** | Medium John stepping back behind Woola |
| 34 | `2383.715` | `2382.88–2383.72` | `0.83` | **No — missed** | Higher angle John crouches/jumps; Woola looks up |
| 35 | `2386.885` | `2383.72–2386.89` | `3.17` | Yes | Continuous shot: John vaults over stone wall, camera tilts down into archway where Woola waits (Attempt 3) |
| 36 | `2389.554` | `2386.89–2389.55` | `2.67` | Yes | John faces Woola, leaps straight up into night sky (Attempt 4) |
| 37 | `2390.972` | `2389.55–2390.97` | `1.42` | Yes | Woola rocketing across blue dust in speed-blur |
| 38 | `2392.890` | `2390.97–2392.89` | `1.92` | Yes | John lands in dirt as Woola streaks past cutting him off |
| 39 | `2396.185` | `2392.89–2396.19` | `3.29` | **No — missed** | John stumbles up, shouts `"Quit it!"`, jumps again |
| 40 | `2398.021` | `2396.19–2398.02` | `1.84` | **No — missed** | John lands atop tall rock pillar (Attempt 5) |
| 41 | `2399.522` | `2398.02–2399.52` | `1.50` | **No — missed** | Woola already on rock panting happily |
| 42 | `2400.898` | `2399.52–2400.90` | `1.38` | Yes | John looks up at towering torchlit temple |
| 43 | `2402.191` | `2400.90–2402.19` | `1.29` | **No — missed** | Close-up John's face staring up at temple |
| 44 | `2404.277` | `2402.19–2404.28` | `2.09` | Yes | Wide temple as John leaps up to high window (Attempt 6) |
| 45 | `2406.321` | `2404.28–2406.32` | `2.04` | **No — missed** | Overhead torchlit stone stairs: Woola streaks up into camp |
| 46 | `2407.322` | `2406.32–2407.32` | `1.00` | **No — missed** | Low-angle inside hall looking up at John in high alcove |
| 47 | `2408.948` | `2407.32–2408.95` | `1.63` | **No — missed** | High-angle wide of crowded Thark feast |
| 48 | `2409.907` | `2408.95–2409.91` | `0.96` | Yes | Close-up John peering down from window |
| 49 | `2411.409` | `2409.91–2411.41` | `1.50` | Yes | Medium shot Tars Tarkas on throne laughing |
| 50 | `2412.702` | `2411.41–2412.70` | `1.29` | Yes | Close-up John's medallion tucked in Tars's belt |
| 51 | `2413.328` | `2412.70–2413.33` | `0.63` | **No — missed** | Close-up John reacting from window |
| 52 | `2414.454` | `2413.33–2414.45` | `1.13` | **No — missed** | Overhead wide Woola bursting into Thark crowd |
| 53 | `2415.246` | `2414.45–2415.25` | `0.79` | **No — missed** | Low angle behind Woola looking up at John in window |
| 54 | `2416.247` | `2415.25–2416.25` | `1.00` | **No — missed** | Close-up Woola barking up at John |
| 55 | `2417.290` | `2416.25–2417.29` | `1.04` | Yes | Low angle behind Woola as John ducks back in window |
| 56 | `2419.292` | `2417.29–2419.29` | `2.00` | Yes | Overhead close-up warriors hitting/grabbing Woola, Woola snaps |
| 57 | `2420.335` | `2419.29–2420.34` | `1.04` | Yes | Close-up John's horrified face in alcove |
| 58 | `2421.502` | `2420.34–2421.50` | `1.17` | **No — missed** | High-angle wide warriors beating Woola on floor with sticks |
| 59 | `2422.670` | `2421.50–2422.67` | `1.17` | **No — missed** | Low-angle warriors swinging sticks; John steps into upper doorway |
| 60 | `2423.504` | `2422.67–2423.50` | `0.83` | **No — missed** | Medium close-up John shouting `"Stop it!"` |
| 61 | `2424.339` | `2423.50–2424.34` | `0.84` | **No — missed** | Low-angle John leaping off high ledge into crowd |
| 62 | `2425.214` | `2424.34–2425.21` | `0.88` | **No — missed** | Chaotic close crash of John landing into warriors |
| 63 | `2429.886` | `2425.21–2429.89` | `4.67` | Yes | Continuous whip-pan: John crouches, stands, one left punch (`2426.22`), whip-pan follows flying warrior into stone base & motionless body, pan up to Tars rising (confirmed **no cut** at `2426.38`) |
| 64 | `2431.930` | `2429.89–2431.93` | `2.04` | Yes | Medium Tars Tarkas staring in silence |
| 65 | `2433.890` | `2431.93–2433.89` | `1.96` | Yes | Medium close-up John panting, looking down then up (cut inside `clip2`) |
| 66 | `2436.392` | `2433.89–2436.39` | `2.50` | Yes | Medium Tars Tarkas (`"...killed him with one blow."`) |

**Cut-list notes for `build_timeline.py` `[measured]` / `[observed]`:**
- **22 dark cuts missed by `media/scene_cuts.json`:** `2315.522`, `2350.223`, `2367.073`, `2379.419`, `2382.881`, `2383.715`, `2396.185`, `2398.021`, `2399.522`, `2402.191`, `2406.321`, `2407.322`, `2408.948`, `2413.328`, `2414.454`, `2415.246`, `2416.247`, `2421.502`, `2422.670`, `2423.504`, `2424.339`, `2425.214`.
- **7 source shots `>= 5.0 s`:** `2292.29–2299.92` (`7.63 s`), `2299.92–2305.01` (`5.09 s`), `2305.01–2310.48` (`5.46 s`), `2310.48–2315.52` (`5.05 s`), `2315.52–2323.82` (`8.30 s`), `2323.82–2333.41` (`9.59 s`), `2370.83–2377.04` (`6.21 s`). Any kept clip must stay strictly `< 5.0 s`, and two clips from the same shot need `>= 1.0 s` skipped between them. Shot #63 (`2425.21–2429.89`, `4.67 s`) is also just under the ceiling.
- **Confirmed non-cuts `[observed]`:** `2385.15` (continuous camera tilt down into archway inside shot #35) and `2426.38` (fast whip-pan following the flying warrior inside shot #63).

---

## 3. Darkness and Usability Notes

Raw luma (`mean Y` and `p95 Y` on `0–255` scale) was measured across the entire stretch `[measured]`. Daytime/lit shots in `2280–2300 s` sit around `mean Y = 31.6–43.4, p95 = 68–104` `[measured]`; from `2305 s` onward, raw `mean Y` drops to **`8.2–27.2`** `[measured]`.

| Unusable / weak span (s) `[measured]` | Raw luma `mean / p95` `[measured]` | Problem when cropped `800x800` `[observed]` | Usable alternative within same beat |
|---|---|---|---|
| `2305.0–2310.5` | `14.6 / 27.0` | Empty dark nursery time-lapse; muddy near-black shapes even with gamma lift. | Skip straight from `2300.5–2304.5` (Sola leaving) to `2311.5–2314.5` (John waking up, `mean Y=24.2`). |
| `2329.5–2333.4` | `16.9 / 40.0` | Woola emerging from dark archway; very low contrast on Woola (`x≈1480`). | Use briefly with gamma lift (`crop_x=1080`), or jump right to `2336.6–2338.2` (`mean Y=27.2`, Woola lit in doorway, `crop_x=1120`) and `2342.2–2344.7`. |
| `2373.8–2377.0` | `14.8 / 42.0` | Dark whip-pan along stone walkway; motion-blurred and nearly unreadable in 1:1 crop. | Cut at `2373.3` right after `"How the hell did you..."` and jump straight to `2377.9–2379.4` (John pushing Woola's snout). |
| `2385.2–2386.9` | `15.5 / 39.0` | John landing in dark archway; face in heavy shadow and Woola pushed to far right (`x≈1750`). | Use crisp wall-vault silhouette `2383.8–2385.1` (`crop_x=560`), then cut directly to `2387.0–2388.5` (John & Woola facing off, both inside `crop_x=560`). |
| `2391.0–2392.9` | `23.0 / 37.0` | John landing in dirt while Woola streaks behind; dark foreground leg blocks half the frame plus heavy dust blur. | Use `2389.6–2390.9` (clean blue-lit speed-blur of Woola alone, `crop_x=500`) followed by `2393.5–2395.3` (John yelling `"Quit it!"`). |
| `2399.5–2404.3` | `8.2–10.7 / 23.0–46.0` | **Darkest 5 seconds of the stretch:** looking up at temple (`2399.5–2400.9`), John's face against pitch-black left half (`2400.9–2402.2`), temple leap (`2402.2–2404.3`). Nearly black raw. | With `gamma 1.35–1.6` lift, `2402.4–2404.2` (`crop_x=560`) is marginally readable as a torchlit silhouette; `2404.4–2406.2` (Woola streaking up torchlit ramp, `mean Y=19.0`) is much clearer. |
| `2417.3–2419.3` | `26.0 / 53.0` | Overhead close-up of warriors striking Woola; extreme motion blur turns Woola into a brown smear in `800x800` crop (seen in `media/frames/night_check.jpg`). | Use `2420.4–2421.5` (high-angle wide of warriors beating Woola on the floor with sticks, `crop_x=480`) + `2419.3–2420.3` (John horrified) + `2421.6–2422.6` (warriors swinging sticks, John stepping out). |
| `2424.3–2425.2` | `22.6 / 48.0` | Chaotic landing crash into warriors; severe motion blur and tangled grey-green limbs, unreadable when cropped square. | Cut directly from `2423.55–2424.30` (John mid-air leap from balcony, `crop_x=880–960`) to `2425.3–2426.35` (John crouches, stands, lands punch, `crop_x=680`). |
| `2426.35–2426.85` | `20.4 / 44.0` (shot mean) | Mid-whip-pan of flying warrior; pure horizontal motion streak. | Keep only as a `<= 0.3 s` motion bridge or cut after punch impact (`2426.30`) directly to motionless body (`2426.95–2428.3`). |

**Grade & framing notes for rebuild:**
- **Gamma lift scope:** Currently `build_timeline.py` / `EDIT_PLAN.md` applies `gamma=1.35` starting at `n36`. Extending a light gamma lift (`~1.25–1.35`) across the full night Woola stretch (`2310–2436 s`, where raw `mean Y` is `8–27` `[measured]`) will prevent a sudden brightness jump when entering the feast.
- **Two crop fixes vs current `build_timeline.py`:** `2423.60` (balcony leap) currently uses `crop_x=560`, which puts John (`x≈1380` at peak) at the far right edge — shift to **`crop_x=880–960`**. And `2425.30` (the punch) currently uses `crop_x=560` — **`crop_x=680`** frames both John (`x≈1280`) and the struck warrior (`x≈860`) cleanly.

---

## 4. Anything That Contradicts (or Complicates) Script v3.1 (`n35–n38`)

1. **`"Later that night"` (`n36`):** Repeats `"That night"` from `n35` and frames the fight as a separate later event, whereas the footage is one unbroken chain on that same night: John wakes up after the drink, meets Woola, breaks his chains, fails six escape attempts, and leaps to the temple feast with Woola chasing right behind him `[observed]`.
2. **`"the warriors started beating the strange creature that had been following him everywhere"` (`n36`):**
   - Woola was not merely "following him everywhere" (`[observed]`): Woola entered as a guard across the nursery doorway, **outran John's super-leaps to beat him to every landing spot**, and on the final jump **sprinted straight into the Thark feast barking up at John's hiding ledge (`2413.3–2416.2`)**, which is why the warriors turned on Woola `[observed]`.
   - Without the escape beats, the beating looks unprovoked and Woola appears without setup.
3. **`"John leapt down to stop them, and hit one of the giant warriors just once."` (`n37`):**
   - **Substantially accurate** `[observed]`/`[measured]`: John shouts `"Stop it!"` (`2423.0–2423.5 s`), leaps down from the high ledge (`2423.5–2424.3 s`), and throws **one bare-fist left punch** (`2426.22 s`).
   - Minor nuance: his landing (`2424.3–2425.2 s`) crashes directly into and scatters 2–3 warriors around Woola before he rises and punches the one warrior who squares up to him `[observed]`. Summarizing it as leaping down to stop them and hitting one warrior just once remains fair.
4. **`"The warrior dropped and never got up."` (`n38`):**
   - Minor understatement (not false): the single punch **blasts the warrior backward through the air** (`2426.3–2426.8 s`) into the stone dais, where he lies motionless (`2426.9–2428.4 s`) and never gets up `[observed]`.
5. **Timing error in prior notes (`SCRIPT_NOTES.md` / `THUMBNAIL_NOTES.md`):** `"Stop it!"` is spoken at **`2423.0–2423.5 s`** `[measured]`, not `~2420.7 s`.
6. **Optional planted detail (`2409.9–2412.7 s`):** From the temple window right before Woola barges into the feast, John sees **Tars Tarkas wearing his stolen medallion on his belt** (`2411.4–2412.7 s` `[observed]`). This does not contradict v3.1 and does not need to be added if keeping the Woola beat concise, but it is worth flagging because v3.1 already planted the medallion pickup at 44%.
