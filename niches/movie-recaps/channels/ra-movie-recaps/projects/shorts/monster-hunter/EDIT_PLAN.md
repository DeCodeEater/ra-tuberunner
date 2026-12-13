# Edit Plan: Monster Hunter (2020), Short (script A)

## Where the cut lives

- **ChatCut project:** "She Promised They Would All Survive (Monster Hunter Short)", `0b798118-6b3a-43da-bb4c-912569934e98`, timeline `96855f89-e7f8-412e-a86c-fd504a1e3551`. 1080x1080, 30 fps.
- **Tracks:** V1 film (picture only), A1 `Voice` (narration + film-line wavs, ducking anchor), A2 `Music` (empty, ducking follower).
- **Media:** the film imported with `skipTranscription: true`; all 43 narration wavs and the 4 film-line wavs (`media/vo/`) in the `Voice` bin, also without transcription.
- **Proxy:** `D:\Movies\Proxies\Monster.Hunter.2020.540p.mp4` (1284x540), linked 2026-12-13 in `cache/proxy/7ad4e0a74854e6b4/info.json` (the old record is kept as `info.json.bak`).

## Hook (0:00–0:18.4), placed 2026-12-13, waiting for the user's approval

Voice spacing as in the VO preview: 4 frames between lines, 6 frames either side of the film line. Every clip has one color correction, "Lift" (exposure +1.5, shadows +0.3): the cave is near-black in the source (frame 18 went from mean luma 0.06 to 0.16). Crop: scale by height (1080/808), left = −(centre − 404) × 1.3366.

| Clip | Timeline (frames) | Source (s) | Line | Shows |
|---|---|---|---|---|
| c1 | 0–36 | 1326.2–1327.4 | n01 | The spider grabbing her (first frame) |
| c2 | 36–72 | 1322.3–1323.5 | n01 | Her, just before ("had just promised") |
| c3 | 72–114 | 1324.6–1326.0 | n01 | The spider strikes, a squadmate reacts |
| c4 | 114–150 | 1327.5–1328.7 | n01 | Spider body as it lifts her (hard to read) |
| c5 | 150–198 | 1332.1–1333.7 | n02 | Sniper's eye, then the scope |
| c6 | 198–228 | 1334.8–1335.8 | n02 | Two soldiers firing up |
| c7 | 228–256 | 1339.0–1339.9 | n02 | Her on the floor |
| c8 | 256–301 | 1349.2–1350.7 | n03 | Chest compressions |
| c9 | 301–348 | 1355.0–1356.6 | n03 | The sniper's face ("lack of pulse") |
| c10 | 348–378 | 1358.0–1359.0 | n04 | A soldier looking up in alarm |
| c11 | 378–417 | 1360.8–1362.1 | n04 | Legs at the cave mouth |
| c12 | 417–453 | 1359.46–1360.66 | clip1 | The other woman shouting "There's more of them!" (lined up with the audio) |
| c13 | 453–492 | 1365.0–1366.3 | n05 | A soldier firing back |
| c14 | 492–528 | 1372.4–1373.6 | n05 | The squad retreating |
| c15 | 528–551 | 1374.7–1375.5 | n05 | Her body left on the floor |

**The user's changes (read back 2026-12-13):** c1 and c2 swapped, so the Short now opens on her (1322.3) and the grab comes second (frame 36). An empty V2 track was added. `chatcut_check.py` still passes.

Changed from `media/shot_picks.tsv` after a check on frames: n03's second shot (1353.6–1355.2) was unreadably dark, so c9 is the sniper's face from 1355.0. n05's picks at 1363.5 and 1372.0 showed spider close-ups, not the squad, so c13–c15 were re-picked from the proxy. **For the rough cut:** n06's pick (1375.8–1379.5) must now start at 1376.5 or later (1.0 s after c15).

Decisions taken without the user (say if you want them changed):

- **No `hold_grab`.** The grab is only about 4.7 s of footage, and n01 needs all of it. A hold there would also slow the first 15 s.
- **n02 kept as written** (SHOT_PICKS_NOTES option 1): the scope → shooting → her on the floor reads as the line.

**Changed later on 2026-12-13 (user decision):** the three holds and the music dip were removed. The rest was rippled up, and the music is one continuous piece again at the user's +4.4 dB, with no keyframes. The runtime is now **136.5 s**. At +4.4 dB the music sits only 5–7 dB under the voice after the first drop. `chatcut_check.py` still passes.

## Rough cut (0:18.4–2:21.5), placed 2026-12-13

The user kept the hook as it is for the test ("won't deviate, for the sake of our test"), though they think it is weak. The rest (n06–n43, clips 2–4, three holds) was then placed from `media/build_rough.py`, which writes `media/rough_cut.json` (every clip with its timeline frame, source second, crop and Lift).

- **Runtime 141.5 s** (4244 frames), above the test's 140 s floor. 118 film clips, median 1.20 s, max 1.60 s.
- **Voice:** A1, at the user's +6 dB (copied from their hook change). 4 frames between lines, 6 frames either side of a film line, as in the VO preview.
- **Film lines lined up with their audio:** clip2 "You're alive" (picture from 1691.5, 6 frames after the audio starts, so the grab before it doesn't merge into one run), clip3 "You gotta go!" and clip4 "I'm coming home" (picture 6 frames before the audio).
- **Holds (picture and music only):** `hold_burst` 1.6 s after "You gotta go!", `hold_blast` 1.8 s after the bullets go into the fire, `hold_sun` 1.6 s (lunges into the light, recoils) between n37 and n38.
- **How footage was chosen:** each line's Gemini picks, merged where they sit ≤ 3 s apart and padded by 0.5 s, played in film order, with ≥ 1.02 s skipped between forward clips. Hand-picked where film order would have dropped a beat the line names: n13 (ends on the spider over her), n20 (spider races past, then she hides), n21 (spray can, flares, ammo, tunnels), n22 + clip2, `hold_sun` and n38.
- **Footage ran short on n09** (Gemini's picks were too tight for the 2 s rule), so its last 0.5 s borrows the canyon (1394.8).
- **Crop fixes from frames:** clip2 shows the sniper's face on the left of the frame (left −61.5, not Gemini's x~1100). The n22 grab is centred on her (left −395.6). Both shots also get the Lift, and clip2 is still very dark for its first half second.
- **Lift** on every clip in the dark cave and tunnel stretches (source < 1689, 1707–1745) and on the dark spider shots at the end. No Lift on the red flare, the fire or daylight.
- **Music:** extended to the end with a 30-frame fade-out. The user's +4.4 dB stays for the hook. After it, a keyframe takes the music down to −4 dB (frames 540 → 600), because after the first drop the track rises to within 5 dB of the voice. Measured afterwards: music −27 to −30 dBFS against the voice at about −14, so 13–15 dB under. The holds are quiet (music about −33 to −37).
- **Shots to look at hardest:** n25 (1715.5, dark, only the flare shows); n13's last two (blurry); the `hold_blast` and `hold_sun` levels; n09's canyon borrow.

## Music: Desert Signal Loop (user decision, 2026-12-13)

- **The track:** "Desert Signal Loop" (`../the-thing/media/bgm/Desert Signal Loop.mp3`, 167.5 s, the user's own Google Flow track), started the same way as on The Thing: source 10.7 s at timeline 0, so its first drop (source 22.0 s) lands at 11.3 s, on n04 "Just then, the cave mouth filled with legs."
- **Placement:** A2, trimmed to the hook's end (frame 551) with a 3-frame fade; extend it with the rough cut. Ducking as on The Thing: follower, −6.5 dB, attack 120 ms, release 400 ms.
- **Gain −4 dB, not The Thing's +3 dB:** The Thing's voice clips carry the user's own +9.8 dB, and ours are at 0 dB. At +3 dB the music sat only about 5 dB under the voice and rose above it on the drop. At −4 dB it is about 12–13 dB under the narration (music −35 dBFS, voice −22/−23) and still under it on the drop, which is the gap The Thing had (12.5–15 dB). Measured mix of the hook: −17.6 LUFS, peak −5.7 dBFS. The −8 to −9 LUFS target is reached at the export step.

## Copyright Gate 2 (rough cut, 2026-12-13)

`chatcut_check.py`: **PASS**, 118 clips, median 1.20 s, max 1.60 s, no long clips, runs or reused footage. The only warnings are the hook's two `REWIND?`s below.

## Copyright Gate 2 (hook only)

Gates skipped by user decision (BRIEF §4); the cutting rule still applies. `chatcut_check.py` on 2026-12-13: **PASS**, 15 clips, median 1.20 s, max 1.60 s, no long clips or runs. Two `REWIND?` warnings, both on purpose: c1 → c3 (the promise shot after the cold-open grab) and c11 → c12 (the film line lined up with its speaker).
