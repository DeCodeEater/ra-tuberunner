# Cut Review: The Intouchables (Long-Form v1)

- **Reviewer:** Gemini (Antigravity), 2026-12-09
- **Channel / Project:** Ra Movie Recaps (16:9 long-form) — `Paralyzed French Millionaire Hires a Thief to Take Care of Him`
- **ChatCut Target:** `projectId` `6b2ebf29-3de5-4eb0-88b4-5c71dd262586` · `timelineId` `c335d0c8-4a58-4d6b-8473-b6bcda132037` (`1920x1080`, `30 fps`, `23,162` frames = `772.07 s` `[measured]`)
- **Method:** Read-only review across all 13 contiguous 60 s windows (`W01`–`W13`, `f0–f23162`) via `chatcut_desktop:preview_timeline` (`views: ["clip"]`), plus targeted `views: ["viewer"]` frame sheets and `views: ["sound"]` loudness/splice checks around all four music loop seams (`~171`, `~342`, `~513`, `~684 s`) and the end-card fade-out (`760–772.07 s`). Expected chapter-card black gaps (`126.83–129.33 s`, `384.50–387.00 s`, `534.80–537.30 s`) were verified present and excluded from findings.
- **Coverage:** All `132` script rows (`h01`–`h22`, `n01`–`n45` incl. `n25b`, `l01`–`l25`, `e01`–`e28`, `f01`–`f11`) + End Card (`762.07–772.07 s`) inspected. `43` findings across `41` rows (`28` must-fix, `15` nice-to-have); `91` rows verified fine.

---

## 1. Priority Spotlight

### 45 s Widenings (5 rows)
1. **`n26` (`280.47–287.33 s`) — PASS `[observed]`:** All 4 clips (`2543.4–2564.6 s`) stay on-scene along the Seine embankment at night and are readable.
2. **`n28` (`293.47–298.20 s`) — FAIL (must-fix) `[observed]`:** Drifts off-scene. Clip 1 (`2611.7 s`) is still walking on the lit sidewalk, and Clips 2–3 (`2675.6, 2681.2 s`) cut inside the bright all-night café. Sharing the joint by the water is never shown.
3. **`l14` (`461.37–468.13 s`) — FAIL (must-fix) `[observed]`:** Clips 1–3 (`3586.2, 3665.6, 3723.8 s`) drift to Philippe in the dark study, Driss holding mail indoors, and Driss talking to Yvonne—missing the snow walk and chair race. Only Clip 4 (`3769.6 s`, ear massage) matches.
4. **`e18` (`635.73–643.17 s`) — FAIL (must-fix) `[observed]`:** Clip 1 (`5648.0 s`) shows the night RER station/overpass and Clip 4 (`5757.0 s`) shows Driss looking out an apartment window instead of Philippe falling apart with the stiff new caregiver.
5. **`e25` (`676.10–682.03 s`) — FAIL (must-fix) `[observed/measured]`:** Clip 1 (`5963.9 s`) shows an unrelated man in boxer shorts holding a yellow bottle, Clip 2 (`5996.5 s`) is a dark back-silhouette (`black f20327-20415`), and Clip 4 (`6048.2 s`) jumps ahead to the Maserati chase windshield instead of Driss's beard/shave joke.

### 20 s Widenings (4 rows)
1. **`h05` (`22.60–28.80 s`) — FAIL (must-fix) `[observed]`:** Clips 1–3 (`588.7, 603.0, 598.5 s`) show a seated applicant, Yvonne in the waiting room, and Driss's back by the side table (stepping backward) instead of Driss cutting the line and dropping the form on the desk.
2. **`n05` (`151.70–159.07 s`) — FAIL (must-fix) `[observed]`:** Clip 1 (`1777.7 s`) repeats holding out the phone from `n04`, and Clips 3–4 (`1816.9, 1829.4 s`) cut to Magalie in Driss's messy bedroom instead of the breakfast/chocolate-spread beat.
3. **`n45` (`379.80–384.50 s`) — FAIL (must-fix) `[observed]`:** Clip 1 (`2998.0 s`) pulls Mina sitting inside the car from the earlier school-pickup scene instead of Adama refusing the ride.
4. **`f05` (`719.13–724.07 s`) — PASS `[observed]`:** Bright restaurant interior; Driss leans down, sets the golden Fabergé egg on Philippe's table, and walks away cleanly.

### Hook (`h01`–`h22`, `0.00–126.83 s`)
- Missing opening `~0.75 s` fade from black at `0.00 s` (`h01` opens at full brightness `[observed]`).
- Strong middle stretches (`h02–h04`, `h06–h08`, `h10`, `h14`, `h17–h20`, `h22`), but `h05` (widened), `h15–h16` (repeated static oil painting + staircase back-shot), and `h21` (bedroom/kitchen ping-pong cutting) need `PINS` fixes before render.

### True-Story Ending Montage (`f08`–`f11`, `735.83–762.07 s`)
- **PASS `[observed]`:** Reads cleanly as a reflective closing montage (paragliding, painting, wheelchair tune-up, ear massage, coastal Maserati, seaside balcony, restaurant window) under the real-life epilogue lines, with zero out-of-order story confusion and zero French archival text cards.

---

## 2. Findings Table

| Row ID | Timeline (s) | What's wrong | What the shot should show | Suggested range from WATCH.md (source s) | Severity |
|---|---|---|---|---|---|
| `h01` | `0.00–0.75` | Missing opening `~0.75 s` fade from black; frame 0 (`f0`) opens at full brightness (`viewer` sheet confirmed `f0, f8, f15, f22, f30` full-luma) `[observed]`. | `~0.75 s` fade from black (`f0–f22`) into the mansion waiting room. | Keep `485.1` (add fade-in) | `must-fix` |
| `h05` | `22.60–26.30` | 20 s widening misfire on clips 1–3 (`588.7, 603.0, 598.5`): shows seated applicant, Yvonne in waiting room, and Driss's back by side table (with backward step `603.0 -> 598.5`) `[observed]`. | Driss cutting past waiting applicants and dropping his form on the desk. | `600–620 s` (or `480 s` waiting row + `605–625 s`) | `must-fix` |
| `h09` | `45.57–49.20` | Clip 1 (`800.6`) crops Driss's head off on dark stairwell; clips 2–3 (`837.2 -> 835.3`) form a jump-cut / backward step in the bathtub `[observed]`. | Projects housing blocks wide, then one clean bathtub shot without jump-cutting. | `780 s` (housing wide) + single tub shot `835–842 s` + `960 s` (table w/ egg) | `nice-to-have` |
| `h11` | `58.10–59.50` | Clip 2 (`1182.0`) shows Magalie looking down rather than Driss arriving or Yvonne's tour `[observed]`. | Driss arriving at the mansion gate or Yvonne leading him through the hall. | `1155 s` (gate) or `1200 s` (wide gilded hall) | `nice-to-have` |
| `h12` | `64.80–69.00` | Clip 3 (`1234.6`) shows Elisa walking down a hallway instead of the tour, and clips 4–5 only show the bedroom without the private bathroom/huge tub `[observed]`. | Yvonne leading Driss through the hall into his bedroom and private bathroom/tub. | `1200 s` (hall) + `1251–1285 s` (bedroom/bathroom tour) | `nice-to-have` |
| `h13` | `72.20–73.00` | Clip 4 (`1298.3`) is a tight close-up of Driss's jeans/backside pocket while Philippe asks how it feels to live off others' work `[observed]`. | Philippe speaking in bed or Driss's facial reaction. | `1288–1315 s` (`1290 s` Philippe in bed / OTS) | `nice-to-have` |
| `h15` | `80.60–84.27` | Clip 2 (`1327.1`) shows Driss walking up stairs from behind; clip 3 (`1334.7`) cuts to a static oil painting of a wigged nobleman `[observed]`. | Philippe in bed offering the one-month trial and Driss reacting/accepting. | `1316–1349 s` (avoiding `1320–1325 s` in `h14`) | `must-fix` |
| `h16` | `84.27–89.83` | Clips 1–2 (`1355.7, 1336.8`) repeat the exact same static oil painting and staircase back-shot from `h15` while narration contrasts qualified applicants with Driss `[observed]`. | Waiting room of qualified applicants and Driss speaking directly to Philippe. | `480 s`, `510–585 s` (applicants) + `660 s` / `675 s` / `765 s` (interview) | `must-fix` |
| `h21` | `115.00–120.73` | Ping-pong cutting: clip 2 jumps to Driss/Marcelle in kitchen, clip 3 cuts back to Philippe smiling in bedroom, clip 4 cuts back to Marcelle in kitchen `[observed]`. | Bedroom reaction cleanly before the kitchen lunch argument, in chronological order. | `1555–1605 s` (`1555–1570 s` bedroom before `1575–1605 s` kitchen) | `must-fix` |
| `n02` | `134.67–140.77` | Clip 2 (`1705.6`, 8 s widening) jumps ahead to Yvonne entering through the sliding door before the tea pour (`1710.7`) in `n03` `[observed]`. | Driss with teapot over Philippe's bare leg pouring hot tea (save Yvonne entering for `n03`). | `1692.0–1702.0 s` (tea pour) | `nice-to-have` |
| `n03` | `140.77–145.87` | Clips 1 & 3 (`1713.1, 1717.4`) show Driss alone at a wooden desk sorting mail instead of the burn test; only clip 2 (`1710.7`) matches `[observed]`. | Philippe unreactive in bed, Driss pouring tea / calling it an experiment, Yvonne rushing in. | `1695.0–1712.5 s` (note `1691–1704 s` has high trailer risk) | `must-fix` |
| `n05` | `151.70–159.07` | 20 s widening misfire: clip 1 (`1777.7`) repeats holding out the phone from `n04`; clips 3–4 (`1816.9, 1829.4`) cut to Magalie in Driss's messy bedroom `[observed]`. | Driss soaking in tub with headphones, baby monitor, and breakfast table for chocolate spread line. | `1790.0–1815.0 s` (tub + baby monitor) + `1755.0–1765.0 s` (dining table) | `must-fix` |
| `n10` | `183.33–189.17` | Clip 2 (`1937.0`) cuts back to mansion doorway (Yvonne/Marcelle) between gallery shots; clip 4 (`1941.6`) rewinds to the same gallery wide as clip 1 after clip 3 (`1943.9`) already showed Driss seated `[observed]`. | Clean chronological gallery arrival without the doorway insert or gallery rewind. | `1933.0–1936.0 s` (street end) or `1946.0–1950.0 s` (gallery progression) | `must-fix` |
| `n14` | `212.00–213.73` | Clip 3 (`2033.9`) holds on Philippe's serious reaction on "and then he hands one over anyway" (handoff appears later in `n16`) `[observed]`. | Driss handing over the candy on the tail of `n14`. | `2043.0–2047.0 s` (note `2047.3` is used in `n16`) | `nice-to-have` |
| `n19` | `236.50–239.97` | Clips 2–3 (`2140.0, 2149.9`, 8 s widening) are near-identical medium close-ups of the relative, staying off Philippe during "Philippe answers that this is exactly what he wants" `[observed]`. | Cut to Philippe answering on the second half of the line. | `2150.8–2160.0 s` (`2160 s` Philippe CU) | `nice-to-have` |
| `n21` | `250.30–252.17` | Clip 4 (`2175.3`, 8 s widening) shows an empty sunlit mansion hallway/doorway with curtains—no people, wheelchair, or café `[observed]`. | Philippe (or Philippe and relative) in the café. | `2095.0–2171.0 s` (`2100 s` / `2145 s` two-shot or `2160 s` Philippe CU) | `must-fix` |
| `n24` | `265.70–267.27` | Clip 2 (`2375.0`, flagged `black f7971-8018`) shows Driss asleep in near-total darkness, face barely visible `[measured/observed]`. | Driss waking up / Philippe gasping in bed, clearly readable. | `2383.0–2415.0 s` (`2400 s` Philippe in bed) | `nice-to-have` |
| `n27` | `287.33–290.37` | Clips 1–2 (`2587.2, 2599.5`, flagged `black f8620-8711`) are severely underexposed silhouettes in deep shadow `[measured/observed]`. | Lit close-up/medium shots of Driss and Philippe talking along the Seine. | `2560.0–2575.0 s` or `2612.0–2630.0 s` (lit Seine walk) | `must-fix` |
| `n28` | `293.47–298.20` | 45 s widening failure: clip 1 (`2611.7`) is on lit sidewalk; clips 2–3 (`2675.6, 2681.2`) cut inside the bright all-night café. Never shows sharing the joint by the water `[observed]`. | Driss lighting up and sharing the joint with Philippe by the water. | `2645.0–2673.0 s` (`2660 s` "Hit that", `2670 s` Philippe w/ joint) | `must-fix` |
| `n33` | `317.67–319.50` | Clip 2 (`2787.8`, 8 s widening) cuts back to the waiter with a tray while Driss flips the yellow menu (regression to `n29`) during the paragliding line `[observed]`. | Philippe talking or café two-shot/reaction (or Alpine paragliding if not held for Beat 14). | `2795.0–2825.0 s` (`2820 s` café two-shot, avoiding `2787.8 s`) or `4977.0–5055.0 s` | `must-fix` |
| `n40` | `356.97–358.47` | Clip 2 (`2929.2`) cuts early out of the night café to a snowy daytime schoolyard crowd (Beat 11, Mina pickup; partial `"groupe scolaire..."` sign), then `n41` jumps back to the night café `[observed]`. | Stay in the night café on Driss looking Philippe in the eye / Philippe's reaction. | `2918.0–2926.0 s` (in-café denial/reaction) | `must-fix` |
| `n45` | `379.80–381.40` | Clip 1 (`2998.0`, 20 s widening) pulls Mina sitting inside the car from the earlier school-pickup scene instead of Adama refusing the ride `[observed]`. | Driss offering Adama a ride / Adama refusing and walking away. | `3018.0–3035.0 s` (`3030 s` Adama walking away; skip `2998.0`) | `must-fix` |
| `l04` | `405.80–407.57` | Clip 3 (`3281.4`) transitions early into the opera lobby (Driss passing velvet rope) while narration still says "while Driss shouts advice in the background" `[observed]`. | Stay in Philippe's study/doorway with Philippe on the phone and Driss coaching him. | `3220.0–3268.0 s` | `nice-to-have` |
| `l06` | `414.17–418.70` | Clips 1–3 (`3313.5, 3356.9, 3374.1`) jump backward to Driss in the opera lobby with an usherette even though `l05` already placed them inside the opera box, and omit Driss laughing at the tree `[observed]`. | Chronological opera-box cuts between the singing tree and Driss bursting out laughing. | `3380.0–3437.0 s` (`3420 s` singing tree, `3435 s` Driss laughing; avoid `3313.5`) | `must-fix` |
| `l09` | `433.20–434.90` | Clip 1 (`3501.3`, 8 s widening) pulls Elisa yelling at Driss in his room from the previous scene instead of Philippe/Yvonne swapping the photo `[observed]`. | Philippe in study / Yvonne swapping the wheelchair photo. | `3511.0–3525.0 s` (keep `>= 3 s` skip) | `must-fix` |
| `l10` | `438.30–442.63` | Rewind/repeat jump-cut feel: rewinds from `l09` end (`3516.7`) to `3513.0` (repeating Yvonne's hands on desk), advances to `3521.9`, then rewinds to `3514.5`, without showing her putting the wheelchair photo away `[observed]`. | Yvonne putting the wheelchair photo away / mailing the old photo. | `3518.0–3526.0 s` (move `3523.7` box shot here from `l11`) | `nice-to-have` |
| `l11` | `442.63–449.50` | Clip 1 (`3507.0`) rewinds back to Driss in his room after the Elisa fight, and clip 3 (`3523.7`) cuts back to Yvonne putting the photo in the box `[observed]`. | Quiet study beat on Philippe and Driss's reflection. | `3526.0–3545.0 s` | `nice-to-have` |
| `l14` | `461.37–466.45` | 45 s widening drift on clips 1–3 (`3586.2, 3665.6, 3723.8`): shows Philippe in dark study, Driss holding mail indoors, and Driss talking to Yvonne instead of snow walks and chair racing `[observed]`. | Snow walk, jogging/racing beside the wheelchair, and ear massage (keep clip 4 `3769.6`). | `3670.0–3685.0 s` (snow park), `3730.0–3750.0 s` (chair race), keep `3765–3772 s` | `must-fix` |
| `l15` | `468.13–474.17` | Clips 1 & 3 (`3828.3, 3844.3`) show Driss outside in a brown leather jacket and beanie (and clip 3 rewinds `10 s` from `3854.2`), never showing Driss in a tailored suit `[observed]`. | Formal party salon and Driss arriving in his tailored suit. | `3855 s` (wide salon) + `3915.0–3935.0 s` (Driss in tailored suit) | `must-fix` |
| `l23` | `518.43–520.63` | Content mismatch: `4605.9` and `4632.0` show the black Maserati outside a glass office building in overcast daylight and Driss inside the car—not Philippe drinking whisky in the café `[observed]`. | Philippe in the café ordering/drinking whisky and then a double. | `4563.0–4605.0 s` and `4640.0–4650.0 s` (`4645 s` "double whisky") `[measured]` | `must-fix` |
| `l24` | `520.63–527.07` | Out-of-order jump-cuts: all 4 clips (`4703.8, 4693.9, 4705.4, 4686.9`) are near-identical tight medium close-ups of Philippe on the phone in non-chronological order `[observed]`. | Chronological progression of Philippe making the phone call with varied framing. | `4680.0–4706.0 s` in ascending source order `[measured]` | `nice-to-have` |
| `l25` | `527.07–534.80` | Spatial/chronological break: cuts from café exit (`4715.8`) to night airfield hangar (`4729.3`), jumps back to Eléonore at café street (`4725.6`), then back to night airfield (`4734.0`) before Chapter IV `[observed]`. | Philippe leaving the café followed by Eléonore arriving too late (save airfield for `e01`). | `4707.0–4727.0 s` (move `4729–4734 s` to `e01`) `[measured/observed]` | `must-fix` |
| `e04` | `553.43–559.23` | Ends on instructor talking to Driss (`4972.0`) and cuts straight to `e05` already airborne, omitting the run-off launch (clip 1 `4946.1` also belongs to `e03`) `[observed]`. | Instructor running Driss off the grassy slope. | `4975.0–4980.0 s` (`4977.0 s` tandem launch) | `nice-to-have` |
| `e05`–`e06` | `559.23–570.77` | `e05` ("He yells the whole way up...") only shows Philippe/wide canopy (`4996.6, 5024.3, 5006.0`), delaying airborne Driss to `e06`, which ends on Driss smiling (`5048.2`) on the word "screaming" `[observed]`. | Intercut Driss panicking/yelling in `e05` and end `e06` on a screaming/wide-eyed Driss shot. | `4988.0–5015.0 s` (`4990.4 s` "Why is it going higher?") | `nice-to-have` |
| `e08` | `577.27–581.57` | Clip 1 (`5145.2`) shows a framed Dalí nude-back painting on the wall, and clips 2–3 (`5154.9, 5164.2`) show Philippe staring ahead in his wheelchair—missing Mina's tearful call `[observed]`. | Driss on the phone listening to Mina / reacting to the family crisis. | `5135.0–5175.0 s` (around `5149.2 s` phone beat) | `must-fix` |
| `e09` | `581.57–586.97` | Clip 1 (`5193.6`) repeats the exact same framed Dalí nude-back painting from `e08` while narration introduces Philippe and Driss's night talk `[observed]`. | Philippe and Driss talking in the study at night (two-shot or Philippe speaking). | `5198.0–5225.0 s` (`5205 s` study two-shot) | `must-fix` |
| `e16` | `629.80–631.30` | Clip 4 (`5579.7`, 8 s widening) shows Driss talking to Adama outside with his backpack rather than the no-parking car confrontation (bridges cleanly into `e17`) `[observed]`. | Driver moving car from no-parking spot / Driss walking out. | `5545.0–5575.0 s` (optional tighten) | `nice-to-have` |
| `e18` (1) | `635.73–637.10` | Clip 1 (`5648.0`, 45 s widening) shows the RER train station / projects overpass at night while narration says "Without Driss, Philippe falls apart" `[observed]`. | Philippe at the mansion / with the stiff new caregiver in white coat. | `5685.0–5745.0 s` (e.g. `5700–5715 s`, `>= 3.0 s` skip before `5693.0`) | `must-fix` |
| `e18` (2) | `640.00–641.50` | Clip 4 (`5757.0`, 45 s widening) shows Driss from behind looking out an apartment window during "the scrubs make the house feel like an asylum" `[observed]`. | Philippe and/or the new caregiver in white coat at the mansion dining table. | `5685.0–5745.0 s` (e.g. `5732–5745 s`, `>= 3.0 s` skip from `5724.8` & `5752.3`) | `must-fix` |
| `e25` (1) | `676.10–679.05` | 45 s widening: clip 1 (`5963.9`) shows an unrelated man in boxer shorts holding a yellow bottle; clip 2 (`5996.5`, flagged `black f20327-20415`) is a very dark back-silhouette of Driss outside `[measured/observed]`. | Driss entering/approaching bearded Philippe in bed at night, faces readable. | `5950.0–5955.0 s` (bearded Philippe) + `6010.0–6025.0 s` (Driss smiling) | `must-fix` |
| `e25` (2) | `680.53–682.03` | Clip 4 (`6048.2`, 45 s widening) jumps ahead to the Maserati windshield view with a police car behind it during Driss's beard/shave joke `[observed]`. | Driss and bearded Philippe in Philippe's bedroom at night during the shave joke. | `6010.0–6025.0 s` (`6013.1 s` "need a good shaving") | `must-fix` |
| `e27` (1) | `689.56–691.15` | Clip 2 (`6080.6`, flagged `black f20697-20711, f20717-20730`): `viewer` frames `20704, 20723` confirm `>85%` of the frame is pitch-black car-pillar shadow `[measured/observed]`. | Police stop / officers or Maserati getting a police escort. | `170.0–240.0 s` (`173.1 s` escort bet, `270 s` windshield two-shot) | `must-fix` |
| `e27` (2) | `691.15–692.75` | Clip 3 (`62.4`) repeats the exact same amber-lit Driss driving profile angle already used in `e26` (`91.7`), with the right half of the frame dark `[observed]`. | Police escort or car exterior/two-shot to match "get a police escort to the hospital." | `150.0–185.0 s` or `270.0–280.0 s` | `nice-to-have` |

---

## 3. Global Visual Checks

- **Burned-in text / credits / film name:** **PASS `[observed]`.** Zero burned-in subtitles, zero opening/closing credits (confirmed across `e26–e27` flash-forward chase clips), zero French epilogue cards (`f08–f11`), and zero film title cards anywhere in `0.00–772.07 s`. (Only natural in-scene prop text appears: M&M's bag in `n11–n16`, `"POLICE"` door sign in `n44`, `"PUTES"` box tab in `l11`, `"EXPRESS"` / `"NATHALIE LECOMTE"` in `e20–e23`, and a partial background `"groupe scolaire..."` sign in the stray `n40` clip that will be removed when `n40` is fixed.)
- **Watermark (`© Ra Movie Recaps`, bottom-right):** **PASS `[observed]`.**
  - Hidden during the entire hook (`0.00–75.00 s`, verified absent at `f2245` and `f2250`).
  - Fades in cleanly right after `75.00 s` (`f2265` / `75.50 s`), remains readable and unobstructed by faces or key action through `762.07 s` (occasionally low-contrast over dark suit coats, e.g. `f7110–7190` in `n19`, which is expected at 18% opacity).
  - Disappears completely at `762.07 s` (`f22862`), verified absent on all end-card `viewer` frames (`22865, 22920, 23040, 23130`).
- **End card (`762.07–772.07 s`, `f22862–23162`):** **PASS `[measured/observed]`.** Solid black background (`black f22862-23161`), `RA MOVIE RECAPS` + thin ember rule at top, `SUBSCRIBE FOR THE NEXT ONE` at bottom, middle `21–78%` empty for YouTube end-screen elements (`viewer` frames `22865, 22920, 23040, 23130`). CTA VO starts at `f22886` (`762.87 s`, `0.80 s` into the end card `[measured]`).
- **Dark-shot summary:** Of the `38` clips flagged by export luma / `preview_timeline` black detector:
  - **Readable (keep):** `h22` rooftop (`f3622–3804`), `n25b` dressing (`2506.5`), `l11`/`l12` study (`3526–3547`), `e01–e02` jet, `e07` & `e10–e14` dark study/Adama (`f17555–18582`), `e17` night doorway (`f19027–19071`) — faces remain lit and readable `[observed]`.
  - **Unreadable / too dark (flagged above):** `n24` clip 2 (`2375.0`, nice-to-have), `n27` clips 1–2 (`2587.2, 2599.5`, must-fix), `e25` clip 2 (`5996.5`, must-fix), and `e27` clip 2 (`6080.6`, `>85%` black interior pillar, must-fix) `[measured/observed]`.

---

## 4. Rows Verified Fine (`91` of `132` rows)

- **Hook (`13`):** `h02`–`h04`, `h06`–`h08`, `h10`, `h14`, `h17`–`h20`, `h22` `[observed]`
- **Act II (`33`):** `n01`, `n04`, `n06`–`n09`, `n11`–`n13`, `n15`–`n18`, `n20`, `n22`–`n23`, `n25`, `n25b`, `n26`, `n29`–`n32`, `n34`–`n39`, `n41`–`n44` `[observed]`
- **Act III (`15`):** `l01`–`l03`, `l05`, `l07`–`l08`, `l12`–`l13`, `l16`–`l22` `[observed]`
- **Act IV (`19`):** `e01`–`e03`, `e07`, `e10`–`e15`, `e17`, `e19`–`e24`, `e26`, `e28` `[observed]`
- **Finale (`11`):** `f01`–`f11` `[observed]`

*(All `41` remaining rows appear in Section 2 above: `h01, h05, h09, h11, h12, h13, h15, h16, h21`; `n02, n03, n05, n10, n14, n19, n21, n24, n27, n28, n33, n40, n45`; `l04, l06, l09, l10, l11, l14, l15, l23, l24, l25`; `e04, e05, e06, e08, e09, e16, e18, e25, e27`.)*

---

## 5. Music Verdict & Mix Notes

### Measured & Observed Audio Summary
- **Voice dominance:** Consistently strong across all 13 windows (`-13.8` to `-14.3 LUFS` mix, peak `-1.1` to `-4.3 dBFS`, `silent none` `[measured]`). Narration `A1` holds steady around `-15.6` to `-17.0 dBFS` RMS, while the music bed `A2` sits around `-37.3` to `-39.8 dBFS` RMS (`~21–24 dB` under the voice, matching the `20–24 dB` brand target `[measured]`).
- **60 BPM kick & shaker:** Enters around `~20 s` at `~-35 dBFS` (`~19 dB` below VO) and stays around `-37` to `-40 dBFS` thereafter `[measured]`. Listening across hook, dialogue, and montage sections confirms the soft pulse never masks narration or fights the `~1.5 s` cut rhythm `[observed]`.
- **4 s loop seams (`~171`, `~342`, `~513`, `~684 s`):** Measured via `views: ["sound"]` on 9 s windows around each seam (`f5010–5280`, `f10140–10410`, `f15270–15540`, `f20400–20670`): `A2` shows only a gentle `-37` to `-45 dBFS` dip across the crossfade zone (`[measured]`), and listening to `mix.mp3` confirms **none of the four loop seams are audibly jarring, clicked, or popped** `[observed]`.
- **4 s end-card fade-out (`768.0–772.07 s`):** Clean `[measured/observed]`. `A2` fades smoothly `-42 -> -44 -> -49 -> -58 -> -83 dBFS` over the final `4 s`, reaching silence at `f23154.6–23162` (`771.82–772.07 s`) `[measured]`.
- **VO consistency & splices:** No audible VO loudness jumps between segments and zero clicks/pops at segment edges `[observed]`.

### Music Verdict: **Keep this bed (recommended)**
Although `brand/long-form.md` §7 specifies a non-percussive dark-ambient bed, in practice this take's soft 60 BPM kick and shaker sit `~21–24 dB` under the narration `[measured]`, never clash with speech or cuts, have completely inaudible 4 s loop seams, and fade out cleanly on the end card `[observed]`. Regenerating purely to strip the soft pulse is unnecessary unless the user strictly wants zero percussion on principle.


---

# Cut Review Round 2: The Intouchables (Long-Form v2.1 — Live ChatCut Project)

- **Reviewer:** Gemini (Antigravity), 2026-12-09 (5 isolated visual-audit subagents + Movie Recaps full-video film mapping)
- **Channel / Project:** Ra Movie Recaps (16:9 long-form) — `Paralyzed French Millionaire Hires a Thief to Take Care of Him`
- **ChatCut Target:** `projectId` `6b2ebf29-3de5-4eb0-88b4-5c71dd262586` · `timelineId` `c335d0c8-4a58-4d6b-8473-b6bcda132037` (`493` V1 video items verified `0/493` diffs vs `media/cutlist.json` `[measured]`)
- **Method:**
  1. Built 11 row-by-row visual audit contact sheets (`research/2026-12-09-intouchables-edit/v21_sheets/sheet_01..11.jpg`, midpoint frame of every single clip in exact timeline playback order with narration text, source timestamps, fit tags, and backward-step deltas).
  2. Audited all `132` rows (`493` clips) via 5 isolated visual-audit subagents (`h01–h22`, `n01–n24`, `n25–n45`, `l01–l25`, `e01–f11`).
  3. Mapped Movie Recaps' 14:27 recap (`ZD8J5FBbYIE.mp4`, `514` shots, `457` matched at `corr >= 0.72`) onto the original film (`research/2026-12-09-intouchables-movierecaps/EDIT_MAPPING.md`) to compare how Movie Recaps handles non-monotonic shot ordering vs spatial/causal continuity.
- **Coverage:** All `132` rows inspected: **`77` Must-Fix**, **`31` Nice-to-Have**, **`24` Clean / Harmless Backstep** (`77 + 31 + 24 = 132`).

---

## R2.1 Three Systemic Root Causes (`[measured/observed]`)

1. **`build_timeline.py` forces backward steps inside 81% of all rows (`107 / 132` rows, `114` internal + `18` cross-row = `132` backsteps `[measured]`):**
   - `build_timeline.py` line 350 (`for end_run in sorted({min(x, cap[i]) for x in (4, 5, MAX_RUN)}):`) tries `end_run = 4` FIRST on every row, and line 299 only penalizes backward steps by `+0.25` (smaller than luma `+1.5` or position `+2.0`).
   - Result: spatial and physical progressions constantly teleport backward — e.g., `h09` (inside apartment `810.8` -> walking outside in projects `780.6` -> back inside `812.3`), `h05` (walking past applicants -> standing up from chair), `h11`/`h12` (meeting Yvonne -> entering foyer; bedroom -> earlier hallway warning -> bedroom), `n02` (teapot teleports in/out twice without pouring), `n04` (evening room -> daytime breakfast -> evening room), `n08` (Maserati returns to mansion courtyard before speeding), `n17` (inside café -> snowy park outside -> inside café), `n45` (outside -> inside car -> back outside grabbing Adama -> inside car), `l07`/`l08`/`l10`/`l25` (photo before album; Elisa leaving before arriving; hiding discarded photo before stuffing envelope; wheeling out of café -> back at table on phone), `e01`/`e07`/`e09`/`e15`/`e16`/`e18`/`e19` (inside jet -> outside on tarmac; inside bedroom -> opening door; seated in dark study -> standing across bright room -> seated; Frédérique greeting -> flirting earlier; confronting street driver -> walking out mansion doors), `f02`/`f03`/`f06`/`f08` (cap vanishes then returns; reception -> dining room -> reception; Eléonore walking in -> Philippe staring at empty entrance; soaring high -> launching off slope).
2. **How Movie Recaps avoids this while still stepping backward `30.5%` of the time (`EDIT_MAPPING.md` `[measured/observed]`):**
   - Movie Recaps actually has *more* backward steps (`128/419 = 30.5%`) than our cut v2.1 (`26.8%`), with a median forward run of `2.0`.
   - The crucial difference: **Movie Recaps NEVER inverts a spatial, travel, arrival, or cause-effect sequence** (projects walk -> apartment -> bath; train -> gate -> hall -> bedroom -> tub; tarmac/cabin -> envelope; Alps -> strapping -> launch -> flying; reception -> table -> waiting -> Eléonore arriving all run strictly forward).
   - Almost all of Movie Recaps' backward cuts live inside **stateless shot/reverse-shot dialogue in one fixed room** (interview applicants, mother scolding Driss, Philippe in bed & Driss by window, rooftop, café talks, dark study confession, job interview) — AND Movie Recaps continuously **alternates speakers/angles** instead of stacking 3–5 identical close-ups in a row (our cut stacks 3–5 identical close-ups in `l01`, `l24–l25`, `n13`, `n34–n35`, `n38–n41`, `e11–e12`, `e21–e23`, `f07`).
   - **Builder recommendation for Claude:** Tag rows as `ordered` (strictly ascending required) vs `stateless` (dialogue/reaction; allowed to reset G2.3 `MAX_RUN = 6`), stop trying `end_run = 4` first on `ordered` rows, and add a same-shot / same-speaker repeat penalty.
3. **`25+` mislabeled rows in `media/shot_picks.tsv` (`[observed]`):**
   - Multiple picks had wrong speaker, wrong scene, or wrong object labels, causing `build_timeline.py` to drop completely wrong visuals onto narration lines (full list in §R2.3 below). Worst hits: `h13` (Philippe completely absent), `h14` (Philippe laughing before serious, ends on Driss), `n16 #1` (Driss feeding candy into Philippe's mouth labeled "gallery owner"), `n19 #3` (snowy park exterior labeled "Relative warning"), `l11 #2–#4` (Yvonne & Driss from `l12`/`l13` spoiling Driss storming in), `l14` (baby monitor + 3x ear massage, zero snow or wheelchair race), `l19 #3` (night bedroom scene from `l20` mid-party), `f08 #5` (parked Maserati at night during paragliding), `f09 #3–#4` (hired escort massaging Philippe's earlobes during lifelong friendship), `f10 #1–#4` (Elisa on bed, Magalie/Driss in hallway, Segways, shaving lather — 3/4 missing Philippe), `f11 #1–#2` (headless torso + shaving towel on the closing line).

---

## R2.2 Claude's Round-2 Priority Checks (`GEMINI_SHOT_MATCH.md` Round 2)

### Hand-changed rows (`n40`, `n41`, `l10`) — ALL 3 FAIL `[observed]`
- **`n40` (`357.97–361.00 s`, `cm`):** FAIL. `#1` (`2922.4 [C]`) shows **Philippe staring skeptically** (chained onto `n39 #4` Philippe CU = jump-cut) right on *"Driss looks him in the eye"*, then `#2` (`2920.0`) backsteps `-2.4s` to Driss's denial. Reverses cause and effect. Fix: `2918.2–2919.7` (Driss looking him in the eye) -> `2922.8–2924.3` (`+3.1s`, Philippe skeptical), paired with `n39` ending `<= 2915.1s`.
- **`n41` (`361.00–366.63 s`, `cccc`):** FAIL. Four consecutive identical-angle close-ups of **Philippe only** recycled from `n35`–`n38` (starts with Philippe visibly grieving Alice!). Zero Driss, zero egg, during *"So Driss keeps the job and the egg. Remember that egg..."*. Fix: either callback to actual jeweled egg shots (`2875.2` Driss two-shot -> `2908.3` Driss awkward smile -> `496.6` sideboard eggs -> `899.0` or `925.5` egg) or varied Driss+Philippe café shots (`2875.2 -> 2879.7 -> 2895.8 -> 2908.3`).
- **`l10` (`443.30–447.63 s`, `mmm`):** FAIL. `#1` (`3511.3`) slides photo into envelope -> `#2` (`3523.8`) hides discarded photo -> `#3` (`3514.0`, BACK `-9.8s`) is still sliding photo into envelope on *"throw the other picture away"*. Fix coordinated with `l09`/`l11` below.

### All 13 rows with `close` clips (`[observed]`)
| Row | Verdict | Visual finding |
|---|---|---|
| `n40` | **FAIL (Must-Fix)** | Reversed cause/effect + Philippe->Philippe jump-cut (see above). |
| `n41` | **FAIL (Must-Fix)** | 4x grieving/chatting Philippe CUs, no Driss, no egg (see above). |
| `l09` | **Nice-to-Have** | `#3` (`3533.0 [C]`) is fine (Philippe in dim study), but `#1`/`#2` (`3516.7`/`3522.0`) jump-cut identical Yvonne angles; fix alongside `l10`. |
| `l11` | **FAIL (Must-Fix)** | All 3 `[C]` clips (`3599.2`, `3583.2`, `3613.6`) are mislabeled — actually show **Yvonne gesturing and Driss already in the study**, spoiling `l12` ("Driss storms in") by 84 s. |
| `l12` | **PASS (Clean)** | `#4` (`3555.1 [C]`) matches cleanly; only hurt externally by `l11`'s incoming spoiler. |
| `l24` | **FAIL (Must-Fix)** | `#1` (`4647.0 [C]`) is a **pitch-black unreadable exterior**, NOT Philippe in the café; `#2–#4` stack 3 identical Philippe phone CUs into `l25 #1` (4 in a row). |
| `e09` | **FAIL (Must-Fix)** | `#2` (`5186.2 [C]`) jumps `-21.0s` from seated dark study (`#1`) back to Driss standing in much brighter room, then back to `#1` (`#3`, 0.3s later). |
| `e10` | **FAIL (Must-Fix)** | `#1`, `#3`, `#4` repeat the exact same very-dark Driss CU (`#3->#4` static jump-cut) while whipsawing `-50s / +51.6s / -35.2s` across `[C]` clips. |
| `e11` | **Nice-to-Have** | Internally okay shot/reverse-shot (though `#3` `5257.6` is very dark); `#4` feeds into `e12`'s 4x Philippe CU wall. |
| `e12` | **FAIL (Must-Fix)** | `#1` (`5238.1 [C]`) + `#2–#3` chain 4 consecutive identical Philippe CUs across `e11 #4 -> e12 #1–#3` (~7 s) while narrating Driss's family. |
| `e14` | **FAIL (Must-Fix)** | `#1` (`5196.2 [C]`) jumps `-135.7s` back to bright start-of-scene room lighting, then `#2->#3` jump-cuts the same pitch-dark Driss CU. |
| `e16` | **FAIL (Must-Fix)** | `#4` (`5535.8 [C]`) jumps `-26.2s` from confronting the street driver back indoors to Driss walking out the mansion doors. |
| `f10` | **FAIL (Must-Fix)** | All 4 `[C]` clips are mislabeled (Elisa on bed, Magalie & Driss in hallway, Segways, hands whipping shaving foam; 3/4 don't even show Philippe). |

---

## R2.3 Confirmed Mislabeled Rows in `media/shot_picks.tsv` (`[observed]`)

Fix or drop these labels before rebuilding so `build_timeline.py` never pulls them under false descriptions:

| Row | Timestamp (`in`) | Label in `shot_picks.tsv` | Literally `[observed]` on screen |
|---|---:|---|---|
| `h02` | `539.8` | Philippe in motorized wheelchair listening | Brown-haired male job applicant in black blazer |
| `h03` | `571.5` | Magalie sitting beside Philippe asking questions | Male job applicant in dark coat leaning forward |
| `h11` | `1236.8` | Yvonne speaking during mansion tour | Medium CU of Driss against plain beige wall |
| `h12` | `1226.2` | Grand mansion living room during tour | Close-up of Yvonne warning Driss (good shot, wrong label) |
| `h12` | `1284.8` | Private bathroom with huge tub | Driss peeking through white doorway (no tub visible) |
| `h13` | `1293.0` | Doctors attending Philippe in upstairs bedroom | Back of Driss's black leather jacket blocking doorway |
| `h13` | `1306.5` | Philippe in bed asking Driss how it feels | Driss standing by window |
| `h14` | `1309.2` | Driss turning by window | Philippe laughing/smiling in bed |
| `h14` | `1323.6` | Philippe in bed smiling | Driss standing by window |
| `n16` | `2045.8` | Gallery owner saying she was wrong about price | Driss feeding a piece of candy into Philippe's open mouth |
| `n19` | `2129.3` | Relative pressing his warning at café | Exterior snowy park with trees and distant walkers |
| `n31` | `2733.8` | Driss listening quietly | Philippe in close-up |
| `n32` | `2748.9` | Philippe emotional in café | Driss listening thoughtfully over Philippe's shoulder |
| `n40` | `2922.4` | Driss plays dumb (Claude `PICK_ADD`) | Philippe staring skeptically across café table |
| `l01` | `3078.7` | Driss in green hoodie listening skeptically | Philippe in wheelchair (same CU angle as `l01 #1–#2`) |
| `l02` | `3095.1`, `3137.9` | Philippe reacting / speaking | Driss |
| `l03` | `3189.3` | Hand holding letter | Philippe reacting anxiously |
| `l11` | `3599.2` | Philippe reflecting in study | Yvonne gesturing with both hands raised |
| `l11` | `3583.2`, `3613.6` | Philippe reflecting / in study | Driss standing in blue t-shirt in study (from `l12`/`l13`) |
| `l14` | `3680.3` | Walking in the snow | Driss indoors holding baby monitor to his ear |
| `l14` | `3776.3` | Racing wheelchair across bridge | Close-up of hands massaging Philippe's ear |
| `l19` | `4377.4` | Driss laughing and enjoying the party | Driss leaning over Philippe in bed at night (`l20` scene) |
| `l24` | `4647.0` | Philippe anxious at café table | Pitch-black unreadable exterior night shot |
| `f06` | `6441.2` | Driss smiling outside window | Philippe indoors smiling toward window |
| `f07` | `6437.3` | Philippe and Eléonore sitting across table | Driss smiling outside through restaurant window (belongs in `f06`) |
| `f08` | `5055.9` | Aerial tandem paraglider | Parked black Maserati outside Paris mansion at night |
| `f09` | `3633.2`, `3676.4` | Washing hair / snowy park at sunrise | Driss alone in doorway / dim warm indoor party |
| `f09` | `3757.3`, `3769.7` | Riding Segways / pushing wheelchair on bridge | Hired escort massaging Philippe's earlobes |
| `f10` | `3686.2`, `3700.9`, `3754.3`, `6194.8` | Calm/quiet portraits of Philippe | Elisa on bed; Magalie & Driss in hall; Segways; hands whipping shaving foam |
| `f11` | `3629.4`, `6200.3` | Smiling closely / terrace overlooking sea | Headless torso in blue shirt / Driss tucking shaving towel around collar |

---

## R2.4 Must-Fix Findings Table (`77` rows, all fixes respect `< 2.0 s` & `>= 3.0 s` forward skips)

| Row | TL (s) | Issue Type | What's Wrong (`[observed]`) | Recommended Fix (source s, spot-check unshown picks marked `*`) |
|---|---|---|---|---|
| `h01` | `0.00–6.03` | `INTERCHANGED_ORDER` + dup | Opens on Driss CU (`488.5`), backsteps to sideboard (`485.1`), repeats Driss CU (`499.1`); skips wide establishing shot (`479.8`). | `479.8–481.3*` -> `485.1–486.6` -> `492.7–494.0` -> `499.1–500.8` |
| `h02` | `6.03–10.83` | `CONTENT_MISMATCH` | `#3` (`539.8`) is a male applicant, NOT Philippe; `#1->#2` identical Philippe/Magalie two-shot jump-cut. | `504.2–505.4` -> `514.7–515.9*` -> `529.4–530.6*` (or `546.2`) -> `555.7–556.9` |
| `h03` | `10.83–17.70` | `CONTENT_MISMATCH` + order | `#5` (`571.5`) is a male applicant, NOT Magalie (also causes `-5.5s` X-BACK into `h04`); Magalie delayed until `#4`. | `526.7–528.1*` (or `535.8`) -> `531.9–533.3*` -> `539.8–541.2` -> `549.0–550.4*` -> `561.4–562.8*` |
| `h05` | `22.60–28.80` | `INTERCHANGED_ORDER` + dup | Walking past line (`600.5`) -> standing up (`596.0`) -> empty-handed at desk (`628.3`) -> arriving with form (`614.0`) -> dup (`629.9`); skips pushing past man. | `596.5–597.7` -> `600.8–602.0` -> `606.5–607.8*` -> `614.0–615.3` -> `628.3–629.5` |
| `h06` | `28.80–34.40` | `INTERCHANGED_ORDER` + dup | 3x Driss seated (`#2–#4`) with `#4` (`689.8`) jumping back to 0.2 s after `#2`; skips Philippe listening (`702.2`). | `683.4–684.8` -> `688.2–689.6` -> `695.3–696.7` -> `702.2–703.6*` |
| `h08` | `40.50–45.57` | `INTERCHANGED_ORDER` + mismatch | Already standing at desk (`745.1`) -> getting out of chair (`735.9`) -> dup (`746.7`); Philippe absent on *"Philippe refuses"*. | `722.5–723.7*` (or `726.3*`) -> `735.9–737.2` -> `745.1–746.4` -> `756.1–757.4` |
| `h09` | `45.57–51.73` | `INTERCHANGED_ORDER` + dup | Inside apartment (`810.8`) -> walking outside in projects (`780.6`) -> exact same apartment shot 0.2 s later (`812.3`). | `780.6–781.9` -> `810.8–812.0` -> `823.9–825.1*` -> `893.6–894.8` -> `923.1–924.3` |
| `h10` | `51.73–56.80` | `INTERCHANGED_ORDER` + jump | `#1->#2` identical Driss jump-cut (`933.1->956.4`), then backsteps `-14.9s` to mother scolding (`941.5`). | Swap `#2`/`#3`: `933.1–934.4` -> `941.5–942.8` -> `956.4–957.7` -> `1010.6–1011.9` |
| `h11` | `56.80–62.20` | `INTERCHANGED_ORDER` + mismatch | Meeting Yvonne inside (`1184.3`) -> entering doors (`1172.8`); `#4` (`1236.8`) is Driss, NOT Yvonne, and overshoots `h12`. | `1162.1–1163.5*` -> `1172.8–1174.2` -> `1184.3–1185.6` -> `1200.2–1201.5` |
| `h12` | `62.20–69.00` | `INTERCHANGED_ORDER` + mismatch | Bedroom (`1252.0`) -> Yvonne warning (`1226.2`) -> dup bedroom (`1253.6`); `#5` (`1284.8`) shows doorway, no tub visible. | `1226.2–1227.6` -> `1252.0–1253.4` -> `1260.6–1262.0*` -> `1270.8–1272.1` -> `1279.0–1280.3*` |
| `h13` | `69.00–73.97` | `CONTENT_MISMATCH` | Philippe completely absent (all 4 clips are Driss; `#3` `1293.0` is back of Driss's leather jacket; `#4` `1306.5` is Driss, not Philippe). | `1291.1–1292.7` -> `1297.2–1299.0` (verified Philippe in bed) -> `1303.2–1304.7*` (spot-check `1291–1325` speakers) |
| `h14` | `73.97–78.80` | `CONTENT_MISMATCH` + order | Inverted speakers: `#2` (`1309.2`) is Philippe laughing BEFORE `#3` (`1297.2`) Philippe serious; `#4` (`1323.6`) is Driss on *"Philippe actually laughs"*. | `1307.7–1308.9` (Driss) -> `1310.1–1311.2` (verified Philippe laughing) -> `1314.2–1315.6*` -> `1318.6–1319.7*` (verify final laugh!) |
| `h17` | `89.83–96.23` | `INTERCHANGED_ORDER` + mismatch | Opens on Driss already asleep (`1357.6`), backsteps foot massage (`1362.2`), ends on Driss wide awake (`1382.2`) on *"nods off"*. | `1362.2–1363.8` -> `1368.5–1370.1*` -> `1374.0–1375.6*` -> `1378.6–1380.2*` (nodding off at end) |
| `h18` | `96.23–102.43` | `INTERCHANGED_ORDER` + dup | Hair wash (`1431.0`) -> Marcelle horrified (`1448.6`) -> backsteps `-15.6s` to dup hair wash (`1433.0`); skips identical bottles (`1457.5`). | `1392.6–1394.2` -> `1431.0–1432.6` -> `1448.6–1450.2` -> `1457.5–1459.0*` (bottles) |
| `h19` | `102.43–108.87` | `CONTENT_MISMATCH` + jump | `#1–#3` (`1493.5->1484.8->1495.1`) are 3x identical Philippe wheelchair jump-cuts; omits Driss laughing (`1476.9`). | `1476.9–1478.5*` -> `1484.8–1486.4` -> `1489.5–1491.1*` -> `1500.0–1501.6` |
| `h20` | `108.87–113.53` | `INTERCHANGED_ORDER` + jump | Opens on Philippe smirking (`1533.0`), backsteps to Driss pulling stockings (`1520.5`), then Driss->Driss jump-cut (`1547.4`). | Swap `#1`/`#2`: `1520.5–1522.0` -> `1533.0–1534.6` -> `1547.4–1549.0` |
| `n01` | `129.33–137.17` | `VISUAL_DEFECT` + order | `#1–#2` dup window Driss CUs (`1664.4->1650.5`); `#3` massaging -> `#4` holding lotion upright -> `#5` massaging. | `1650.5–1652.1` -> `1659.1–1660.7*` -> `1664.4–1666.0` -> `1669.0–1670.6` -> `1674.8–1676.3` |
| `n02` | `137.17–143.30` | `INTERCHANGED_ORDER` + mismatch | Teapot teleports in -> out -> in -> out (`1685->1679->1690->1682`) and never shows the actual pour (`1696.3`). | `1679.3–1680.8` -> `1685.0–1686.5` -> `1690.2–1691.7` -> `1696.3–1697.8*` (shift `n03 #1` to `1700.9`) |
| `n04` | `148.37–154.23` | `INTERCHANGED_ORDER` + mismatch | Dim evening room (`1774.5`) on *"At meals"* -> bright daytime breakfast (`1760.2`) -> evening room 0.1 s later (`1776.1`). | `1753.0–1754.5*` -> `1760.2–1761.7` -> `1774.5–1776.0` -> `1781.0–1782.4` |
| `n05` | `154.23–161.57` | `INTERCHANGED_ORDER` + mismatch | Opens on Yvonne in bedroom (`1817.0`) on *"soaks in his giant tub"* -> Driss in tub (`1813.0`) -> dup Yvonne (`1818.7`). | `1805.8–1807.3*` -> `1813.0–1814.5` -> `1817.6–1819.1` -> `1824.8–1826.2` -> `1829.5–1831.0` |
| `n08` | `174.30–178.57` | `INTERCHANGED_ORDER` | Speeding (`1879.2`) -> Maserati driving back INTO mansion courtyard (`1894.0`) -> speeding again (`1880.9`). | `1877.5–1878.9*` -> `1882.5–1883.9*` -> `1887.5–1889.0*` (move `1893.9` to `n09 #1`) |
| `n09` | `178.57–185.20` | `INTERCHANGED_ORDER` + lag | Philippe watching (`1910.0`) before blocked gate (`1907.1`); entire confrontation lags into `n10`. | `1893.9–1895.2` -> `1899.9–1901.6*` -> `1907.1–1908.9` -> `1912.0–1913.8*` (pair w/ `n10`: `1917.5->1922.2->1928.9->1933.3`) |
| `n12` | `198.60–205.70` | `CONTENT_MISMATCH` + lag | All 4 clips lag 1 row behind (`n11` price shock); zero art-legacy / candy shots. | `1974.5–1976.2` -> `1980.5–1982.3` -> `1989.2–1991.0` -> `1995.7–1997.5*` |
| `n13` | `205.70–211.37` | `CONTENT_MISMATCH` + 3x jump | `#1–#3` triple identical Philippe CU jump-cut; misses candy-bag pull-away / no-legs joke. | 3 clips: `1998.5–2000.3*` -> `2003.3–2005.1*` -> `2010.8–2012.7*` (aligned with `n12`/`n14`) |
| `n14` | `211.37–216.23` | `CONTENT_MISMATCH` + lag | Shows `n13` joke setup and stops before *"classic"* / candy handover. | `2013.8–2015.4` -> `2018.4–2020.0*` -> `2024.1–2025.8*` (or full `n12–n16` realignment; see Act II-A notes) |
| `n16` | `223.00–227.60` | `CONTENT_MISMATCH` + order | `#1` (`2045.8`) is Driss feeding candy into Philippe's mouth (mislabeled gallery owner) -> backsteps `-2.8s` to standing back (`2043.0`); omits higher price (`2049.8`). | `2043.0–2044.5` -> `2049.8–2051.3*` -> `2055.1–2056.7` |
| `n17` | `227.60–232.33` | `INTERCHANGED_ORDER` | Inside café (`2063.6`) -> jumps BACK OUTSIDE to snowy park exterior (`2060.2`) -> back inside (`2074.3`). | `2060.2–2061.8` -> `2067.2–2068.8*` -> `2074.3–2075.9` |
| `n18` | `232.33–237.30` | `VISUAL_DEFECT` + order | `#2->#3` identical Relative OTS jump-cut after `-4.9s` backstep. | Unified `n18–n21` alternating `R/P`: `2082.5–2084.2` (R) -> `2087.4–2089.1` (P) -> `2103.2–2104.8*` (R) |
| `n19` | `237.30–242.47` | `CONTENT_MISMATCH` + order | `#3` (`2129.3`) is a mislabeled **exterior snowy park** on *"Philippe answers that this is exactly what he wants"*. | `2107.9–2109.6*` (P) -> `2113.2–2114.9` (R) -> `2118.6–2120.3*` (P) |
| `n21` | `247.80–254.70` | `VISUAL_DEFECT` + order | `#2->#3` identical Philippe CU jump-cut surrounded by two backsteps (`-6.2s`, `-2.3s`). | `2145.2–2146.9*` (P) -> `2150.0–2151.7` (R) -> `2159.8–2161.5` (P) -> `2166.0–2167.8` (R) |
| `n23` | `260.33–266.63` | `VISUAL_DEFECT` + mismatch | `#1->#2` identical Driss CU jump-cut across first half of *"Yvonne explains..."*; backsteps `-3.4s` on `#4`. | `2289.4–2291.0*` (Yvonne) -> `2294.0–2295.6` (Driss) -> `2303.1–2304.7` (Yvonne) -> `2315.0–2316.5*` (Driss) |
| `n25` | `271.40–277.33` | `VISUAL_DEFECT` + order | `#3` (`2426.6`, BACK `-20.7s`) is an unreadable dark/blurry bedsheet shadow corner. | Replace `#3` with `2464.5–2466.0*` (or `2452.2–2453.7*`) |
| `n25b` | `277.33–282.97` | `INTERCHANGED_ORDER` + dark | `#3` (`2513.2`, dark) Philippe already bundled in wheelchair -> `#4` (`2507.8`) Driss still pulling coat sleeve on. | `2492.8–2494.2` -> `2502.8–2504.2` -> `2507.8–2509.2` -> `2520.9–2522.3*` |
| `n26` | `282.97–289.83` | `CONTENT_MISMATCH` + dup | `#2` (`2549.3`) & `#4` (`2551.3`) repeat exact same dark Seine wide shot 0.2 s apart; Philippe never shown speaking on phantom pains. | Replace `#4` with `2567.1–2568.8*` (Philippe explaining phantom pains) |
| `n27` | `289.83–295.97` | `VISUAL_DEFECT` + order | `#2` (`2609.1`, BACK `-4.9s`) is near-black unreadable sidewalk silhouettes after Driss CU. | `2591.6–2593.1*` -> `2614.0–2615.5` -> `2618.8–2620.4` -> `2638.0–2639.5` |
| `n31` | `310.57–316.40` | `VISUAL_DEFECT` + order | `#1` (`2711.0`) & `#3` (`2712.6`, BACK `-6.2s`) are 0.1 s duplicates; `#4` (`2733.8`) is Philippe, not Driss. | `2711.0–2712.5` -> `2718.8–2720.3` -> `2730.0–2731.5*` -> `2737.0–2738.5*` |
| `n34` | `323.80–330.07` | `CONTENT_MISMATCH` + 5x CU | `#4` (`2825.5`, 0.3 s dup of `#2`) shows **Philippe grinning open-mouthed** on *"broke two vertebrae in his neck"*; chains 5 Philippe CUs into `n35`. | `2816.3–2817.9` -> `2827.4–2829.0*` -> `2838.6–2840.2` -> `2844.4–2845.4*` (Driss serious) |
| `n40` | `357.97–361.00` | `INTERCHANGED_ORDER` + mismatch | `#1` (`2922.4`) Philippe skeptical BEFORE `#2` (`2920.0`) Driss denying; Philippe->Philippe jump-cut from `n39 #4`. | `2918.2–2919.7*` (Driss eye contact) -> `2922.8–2924.3` (Philippe skeptical; end `n39 <= 2915.1`) |
| `n41` | `361.00–366.63` | `CONTENT_MISMATCH` + 4x CU | 4x identical Philippe CUs starting with grieving-for-Alice shots; zero Driss, zero egg. | Callback: `2875.2* -> 2908.3* -> 496.6* -> 899.0*` (or varied café `2875.2 -> 2879.7 -> 2895.8 -> 2908.3`) |
| `n45` | `382.30–387.00` | `INTERCHANGED_ORDER` | Outside (`n44 #3`) -> inside car (`3032.7`) -> back outside grabbing Adama (`3022.9`) -> back inside car (`3042.8`). | `3024.5–3026.1` -> `3032.7–3034.3` -> `3039.3–3040.9*` (SUV/Adama walking away; `+5.7s` clear of `l01`) |
| `l01` | `389.50–395.63` | `VISUAL_DEFECT` + mismatch | All 4 clips are identical Philippe CUs (`#3` `3078.7` mislabeled Driss; `#4` `3061.1` dup of `#2`). | `3047.7–3049.2` -> `3059.5–3061.0` -> verified Driss (`3087.2–3088.7*` or MR `3075`/`3083`) |
| `l06` | `419.17–425.27` | `CONTENT_MISMATCH` + 3x dup | 3 consecutive singing-tree shots (`3408.7->3397.5->3419.4`); Driss bursting out laughing is completely missing. | `3380.5–3382.0*` (Driss laughing) -> `3408.7–3410.2` -> `3419.4–3420.9` -> `3432.8–3434.3` |
| `l07` | `425.27–431.53` | `INTERCHANGED_ORDER` | Philippe already holding/examining picked photo (`3452.5`) -> Driss still looking through album at bookshelf (`3437.9`). | Swap `#1`/`#2`: `3437.9–3439.5` -> `3452.5–3454.1` -> `3470.1–3471.7` -> `3480.2–3481.8` |
| `l08` | `431.53–438.20` | `INTERCHANGED_ORDER` | Driss paints -> shouting -> Elisa leaves (`3504.8`) -> Elisa calmly arriving in doorway (`3491.8`). | Move `#4` to `#2`: `3485.3–3487.0` -> `3491.8–3493.6` -> `3499.5–3501.1` -> `3504.8–3506.5` |
| `l10` | `443.30–447.63` | `INTERCHANGED_ORDER` + mismatch | Envelope (`3511.3`) -> hiding discarded photo (`3523.8`) -> still stuffing envelope (`3514.0`) on *"throw the other picture away"*. | Coordinated w/ `l09`: `l09` `3511.3->3516.7->3533.0`; `l10` `3522.0->3514.0->3523.8–3525.3` |
| `l11` | `447.63–454.50` | `CONTENT_MISMATCH` + spoiler | `#2–#4` (`3599.2`, `3583.2`, `3613.6`) show Yvonne gesturing and Driss already inside study, spoiling `l12` ("Driss storms in") by 84 s. | Verify Philippe-only picks: `3540.0–3541.7*` -> `3526.0–3527.7` -> `3551.9–3553.6*` -> `3569.8–3571.5*` |
| `l14` | `466.37–473.13` | `CONTENT_MISMATCH` + dup | `#1` (`3680.3`) is Driss indoors with baby monitor; `#2/#3/#4` are 3x ear massage (`3783.5`/`3785.5` dup). Zero snow, zero wheelchair race! | Pull verified snow (`~3672–3675*`) -> wheelchair race (`3748.5*` or `3732–3742*`) -> `3776.3–3778.0` -> `3783.5–3785.2` |
| `l16` | `479.17–486.40` | `VISUAL_DEFECT` | `#4` (`4053.2`) is backstepped dup of `#2` (`4051.5`) cutting straight into identical wide rear angle `#5` (`4073.3`). | Replace `#4` with `4065.5–4067.0*` (`4042.2 -> 4051.5 -> 4056.0 -> 4065.5* -> 4073.3`) |
| `l19` | `499.33–505.97` | `CONTENT_MISMATCH` + order | **`#3` (`4377.4`) is wrong scene (`l20` bedroom night)** — teleports party -> bedroom -> party -> bedroom! | Drop `4377.4`: `4346.4–4348.0` -> `4354.0–4355.3` -> `4367.4–4368.8*` -> `4372.0–4373.8` |
| `l20` | `505.97–512.50` | `VISUAL_DEFECT` | `#2` (`4411.0`) -> `#3` (`4419.9`) identical static Philippe-in-bed jump-cut before backstepping to Driss (`4414.9`). | `4401.9–4403.6` -> `4411.0–4412.6` -> `4416.0–4417.6` (Driss) -> `4421.0–4422.6` (or `4430.7*`) |
| `l24` | `525.63–532.07` | `VISUAL_DEFECT` + mismatch | `#1` (`4647.0 [C]`) is pitch-black unreadable exterior; `#2–#4` stack 3 identical Philippe phone CUs into `l25 #1` (4x wall). | Replace `#1` (`4655.2*` lit café), order ascending `4678.9 -> 4684.0 -> 4693.9` (ideally swap `#3` to Driss-on-phone) |
| `l25` | `532.07–539.80` | `INTERCHANGED_ORDER` + dup | Wheels out (`4715.8`) -> teleports back to café table (`4705.4`); `#4/#5` dup airport shot (`4729.4`/`4734.5`, ends 1.3 s before `e01`); omits Eléonore. | 4 clips (1.9s): `4703.8–4705.7` -> `4715.8–4717.7` -> `4722.6–4724.5*` (Eléonore) -> `4729.4–4731.3` |
| `e01` | `542.30–549.23` | `INTERCHANGED_ORDER` + mismatch | Inside jet with champagne (`4748.5`) -> pushing wheelchair on tarmac outside (`4737.3`) -> exterior jet (`4764.6`); omits 11,000-euro envelope. | `4737.3–4739.0` -> `4748.5–4750.2` -> `4839.0–4840.7*` (yellow envelope) -> `4850.6–4852.3` |
| `e02` | `549.23–554.53` | `VISUAL_DEFECT` + mismatch | `#2->#3` identical Philippe jet-seat jump-cut; ends on Philippe instead of *"Driss begs him to stop joking"*. | `4870.1–4871.8*` -> `4880.4–4882.1` -> `4885.2–4887.0*` (Driss begging) |
| `e03` | `554.53–560.93` | `VISUAL_DEFECT` + mismatch | `#4` (`4922.4`) duplicates `#2` (`4920.4`); never shows Philippe getting strapped into tandem paraglider. | `4910.4–4912.0` -> `4920.4–4922.0` -> `4928.6–4930.2` -> `4936.5–4938.1*` (strapping in; start `e04` at `4941.2`) |
| `e05` | `566.73–571.37` | `CONTENT_MISMATCH` | Philippe never appears despite *"while Philippe glides beside him over the mountains, smiling"*. | `4995.5–4997.0` -> `5003.0–5004.6` -> `5017.9–5019.2*` (Philippe soaring in red helmet) |
| `e07` | `578.27–584.77` | `INTERCHANGED_ORDER` | Inside bedroom questioning Adama (`5113.0`) -> backsteps `-10.6s` to opening bedroom door (`5102.4`). | `5071.8–5073.4` -> `5084.0–5085.6*` -> `5102.4–5104.0` -> `5113.0–5114.6` |
| `e09` | `589.07–594.47` | `INTERCHANGED_ORDER` + jump | Seated dark study (`5207.2`) -> standing across bright room (`5186.2 [C]`) -> seated again 0.3 s later (`5209.3`). | `5186.2–5188.0` -> `5191.2–5193.0*` -> `5207.2–5209.0` |
| `e10` | `594.47–601.70` | `VISUAL_DEFECT` | 3x identical very-dark Driss CU (`#1/#3/#4`, `#3->#4` static jump-cut) whipsawing `-50s / +51.6s / -35.2s`. | `5219.7–5221.1` -> `5225.9–5227.3*` -> `5231.8–5233.2*` -> `5240.8–5242.2` -> `5248.9–5250.4*` |
| `e12` | `608.73–613.90` | `VISUAL_DEFECT` + mismatch | 4x consecutive identical Philippe CUs across `e11 #4 -> e12 #1–#3` (~7 s) while narrating Driss's family. | `5283.3–5285.0*` (Driss) -> `5293.0–5294.7*` (Philippe) -> `5310.5–5312.2*` (Driss) |
| `e14` | `621.10–626.93` | `INTERCHANGED_ORDER` + jump | `#1` (`5196.2 [C]`) jumps `-135.7s` to bright start-of-scene lighting; `#2->#3` pitch-dark Driss CU jump-cut. | `5336.8–5338.2` -> `5343.1–5344.5*` -> `5340.5–5341.9` -> `5346.5–5347.9` |
| `e15` | `626.93–632.73` | `INTERCHANGED_ORDER` | Magalie already greets Frédérique (`5419.4`) BEFORE Driss flirts with Magalie in hallway (`5408.1`). | `5408.1–5409.6` -> `5419.4–5420.9` -> `5431.2–5432.7` (or `5426.0*`) -> `5443.6–5445.1` |
| `e16` | `632.73–638.80` | `INTERCHANGED_ORDER` + mismatch | Already confronting driver on street (`#1–#3`) -> `#4` (`5535.8 [C]`) jumps `-26.2s` back to walking out mansion doors. | `5535.8–5537.3` -> `5552.0–5553.5` -> `5560.0–5561.5` -> `5575.0–5576.5*` |
| `e18` | `643.23–650.67` | `INTERCHANGED_ORDER` + jump | `#1->#2` dining table jump-cut alone -> `#3` (`5701.9`) jumps back `-11.0s` to earlier establishing shot with Yvonne. | `5701.9–5703.4` -> `5707.8–5709.3` -> `5718.2–5719.7*` -> `5724.0–5725.5` -> `5754.8–5756.3` |
| `e19` | `650.67–655.57` | `INTERCHANGED_ORDER` + mismatch | Masseuse at door (`5830.0`) -> backsteps to cup-feeding (`5824.0`); never shows Philippe yelling at masseuse (`5835.1`). | `5817.0–5818.3` -> `5830.0–5831.3` -> `5835.1–5836.4*` -> `5842.0–5843.0` |
| `e22` | `667.30–674.03` | `VISUAL_DEFECT` + order + lag | `#1->#2` dup interviewer singles (3x w/ `e21 #4`); reaction before poster; `#3->#4` dup wide; lags on slogan during Dali/Goya. | `5914.6–5916.2` -> `5919.3–5920.9*` -> `5924.0–5925.6*` -> `5930.4–5932.0*` (pair w/ `e21`/`e23`) |
| `e23` | `674.03–680.70` | `VISUAL_DEFECT` (3x dup) | `#1–#3` are 3 consecutive identical interviewer singles before Driss finally appears at `#4`. | `5888.1–5889.7` (Driss) -> `5902.4–5904.0` (Int) -> `5928.2–5929.8*` (Driss) -> `5934.4–5936.0` (Int) |
| `e24` | `680.70–683.60` | `VISUAL_DEFECT` + mismatch | `#1–#2` identical Philippe-in-bed jump-cut; omits *"Then Yvonne calls him"* (`5942.0`). | `5942.0–5943.5*` (Driss answering phone) -> `5951.6–5953.1` (Philippe distressed) |
| `e26` | `689.53–695.47` | `INTERCHANGED_ORDER` + mismatch | Cold-open chase (`#1–#3`) -> jumps to pre-chase calm Philippe (`6040.7`, causing `-5868.8s` X-BACK into `e27`); police car missing. | `6032.7–6034.2*` -> `60.8–62.3` -> `118.3–119.8*` (police lights/bet) -> `144.2–145.7` |
| `f02` | `709.80–715.90` | `INTERCHANGED_ORDER` | Black cap disappears on `#2` (`6241.5`) then reappears on `#3` (`6235.6`, BACK `-5.9s`); omits Philippe laughing (`6305.5`). | `6224.8–6226.3` -> `6235.6–6237.1` -> `6290.9–6292.4` -> `6305.5–6307.0*` (laughing) |
| `f03` | `715.90–721.57` | `INTERCHANGED_ORDER` + dup | Reception (`6312.7`) -> wheeling to table (`6331.0`) -> teleports BACK to reception (`6314.3`, 0.2 s after `#1`) -> table (`6348.6`). | `6312.7–6314.1` -> `6325.9–6327.3*` -> `6331.0–6332.4` -> `6348.4–6349.8` |
| `f06` | `731.60–737.47` | `INTERCHANGED_ORDER` + mismatch | Eléonore already walking in (`6409.2`) -> Philippe staring at empty entrance (`6393.1`); `#3` (`6441.2`) is Philippe indoors, NOT Driss outside (`6437.3` sits in `f07 #4`!). | `6393.1–6394.5` -> `6409.2–6410.6` -> `6415.0–6416.4*` -> `6437.3–6438.8` (verified Driss outside window!) |
| `f07` | `737.47–743.37` | `VISUAL_DEFECT` + mismatch | `#1–#3` 3x identical Philippe smile CUs (double jump-cut); `#4` (`6437.3`) is Driss outside window (belongs in `f06`). | `6401.5–6403.0*` -> `6418.3–6419.8` -> `6441.2–6442.7` -> `6447.3–6448.8` (wide two-shot together) |
| `f08` | `743.37–751.00` | `CONTENT_MISMATCH` + order | Soaring high (`5005.3`) -> launching off slope (`4992.7`); **`#5` (`5055.9`) is a parked black Maserati at night**, NOT paragliding! | `4958.5–4960.0` -> `4971.5–4973.0` -> `4992.7–4994.2` -> `5005.3–5006.9` -> `5051.8–5053.3` (verified aerial glider!) |
| `f09` | `751.00–757.43` | `CONTENT_MISMATCH` (critical) | `#1–#2` doorway/party; **`#3–#4` (`3757.3`, `3769.7`) are the hired escort massaging Philippe's earlobes** during *"stayed friends for the rest of their lives"*. | Replace with verified friendship clips (e.g., `3754.3` Segways -> spot-checked montage -> `6077.3` Maserati smiles -> `6235.6` or `6176.0*` balcony) |
| `f10` | `757.43–763.97` | `CONTENT_MISMATCH` (critical) | All 4 `[C]` clips wrong: Elisa on bed (`3686.2`), Magalie & Driss in hall (`3700.9`), Segways (`3754.3`), hands whipping shaving lather (`6194.8`). | Verified dignified Philippe/sea shots: `5345.4–5347.0` -> `6109.3–6110.9*` -> `6132.0–6133.6` -> `6348.6–6350.2` (or check text-free epilogue) |
| `f11` | `763.97–769.57` | `CONTENT_MISMATCH` (critical) | `#1` (`3629.4`) headless blue-shirt torso; `#2` (`6200.3`) tucking white shaving towel around collar (no faces/sea on closing line!). `#3` (`6230.8`) is great. | `6077.3–6079.1` (or `3754.3`) -> `6176.0–6177.8*` (terrace/sea) -> `6230.8–6232.6` (verified laughing together) |

---

## R2.5 Nice-to-Have Issues (`31` rows)

- **Hook (`3`):** `h07` (swap `#3`/`#4` to break Driss->Driss cut; optionally `#5 -> 713.2` Magalie flirting reaction), `h21` (harmless kitchen backstep; swap `#3`/`#4` or end on `1607.6`), `h22` (Driss->Driss jump-cut `#1->#2` + dim rooftop `#3`; ascending `1627.6 -> 1632.1 -> 1637.4* -> 1647.9`).
- **Act II-A (`4`):** `n06` (minor `-2.4s` medium->wide->medium backstep; fine as-is), `n10` (minor `-2.0s` reaction backstep; fixed automatically with `n08–n10` chain), `n15` (minor `-3.2s` backstep + Driss->Driss CU `#3->#4`; fixed with `n12–n16` chain), `n22` (static tripod jump-cut `#1->#2` + `-5.1s` backstep `#4`; fix `2246.4 -> 2266.8 -> 2271.5* -> 2279.2*`).
- **Act II-B (`7`):** `n28` (minor `-5.2s` backstep, misses lighting joint `2655.5`), `n29` (abrupt interior cut + `-4.2s` backstep; open on café exterior `2759.5*`), `n33` (`#3` `2792.4` duplicates `#1` `2790.3`; swap to `2811.7*`), `n38` (`-2.9s` backstep + 4x Philippe CU chain into `n39`; insert Driss `2898.2*`), `n39` (`-7.5s` Philippe->Philippe jump-cut; coordinate with `n40` ending `<= 2915.1`), `n42` (`-4.5s` backstep + Mina->Mina jump-cut; swap `#2`/`#3`), `n43` (`-19.5s` backstep + Mina->Mina jump-cut; use `2989.1 -> 2996.8 -> 2994.0*`).
- **Act III (`9`):** `l02` (Driss->Driss `#1->#2`; swap `#2`/`#3`), `l03` (dialing before reaction; swap `#2`/`#3`), `l09` (dup Yvonne `#1->#2`; fixed with `l10`), `l13` (Philippe->Philippe `#1->#2`; swap `#2`/`#3`), `l15` (wide after medium, skips orchestra `3879.2*`), `l17` (dup two-shots `#3->#4`; swap `#3`/`#4`), `l18` (mid-dance before start-dance; insert record player `4281.4*`), `l22` (wide café after close `#1->#2`; swap `#1`/`#2`), `l23` (Yvonne before ordering, omits whisky glass `4635.0*`).
- **Act IV & Finale (`8`):** `e04` (mild `-4.1s` backstep, omits run-off slope `4983.0*`), `e06` (swap `#2` to `5042.3*` Philippe gliding calmly), `e08` (`#2->#3` dup Philippe in dim study; replace `#3` with `5158.8*` Driss on phone), `e11` (dark `#3`, feeds `e12`; optional ascending `5253.5 -> 5262.4 -> 5269.7 -> 5277.8`), `e17` (3 tight tracking slices; widen spacing), `e20` (wide after tight hallway; swap `#1`/`#2`), `e21` (lags 1 beat before slogan + feeds `e22` 3x interviewer; pair with `e22`/`e23`), `f04` (mild `-2.7s` backstep + dup Philippe across `f03 #4 -> f04 #1`; open on Driss `6355.5`).

---

## R2.6 Clean or Harmless-Backstep Rows (`24` rows)

- **Hook (`3`):** `h04` (clean ASC), `h15` (harmless static bedside shot/reverse-shot), `h16` (intentional flashback, harmless).
- **Act II-A (`5`):** `n03` (clean ASC; shift `#1` to `1700.9` if `n02` fixed), `n07` (harmless backstep, cover continuity intact), `n11` (harmless backstep), `n20` (harmless backstep standalone; upgraded in `n18–n21` chain), `n24` (clean ASC, readable).
- **Act II-B (`6`):** `n30` (clean ASC; script-driven `-90.8s` X-BACK seamless in café), `n32` (clean single clip — double-check source trim `< 2.00s`!), `n35` (clean ASC), `n36` (harmless shot/reverse-shot), `n37` (harmless shot/reverse-shot), `n44` (clean ASC).
- **Act III (`4`):** `l04` (harmless phone-call backstep), `l05` (harmless opera-box cutaway), `l12` (clean ASC internally; fixed once `l11` stops spoiling), `l21` (clean ASC).
- **Act IV & Finale (`6`):** `e13` (harmless study shot/reverse-shot), `e25` (harmless night bedroom shot/reverse-shot), `e27` (clean ASC police stop), `e28` (harmless car shot/reverse-shot), `f01` (clean ASC dawn drive/sea), `f05` (clean ASC egg handoff).
