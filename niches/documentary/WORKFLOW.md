# Documentary Production Workflow (Archival Dossier Style)

> Adapted from `MASTER-PROMPT.md` (Documentary Videos studio by RANAsVFX) for the `Youtube Script Researcher` workspace.
> Precedence: [AGENTS.md](../../AGENTS.md) and [COPYRIGHT_SAFETY.md](COPYRIGHT_SAFETY.md) > channel `CHANNEL.md` / `brand/` > playbooks > this workflow.

## 0. Startup (new session or environment check)

1. Read [AGENTS.md](../../AGENTS.md), [NICHE.md](NICHE.md), [COPYRIGHT_SAFETY.md](COPYRIGHT_SAFETY.md), [_ledger.md](_ledger.md), the active channel's `CHANNEL.md` (if a channel exists), and the `.agents/skills/dossier-*/SKILL.md` skills.
2. Run setup from the repo root if the Remotion engine or textures/SFX have not been initialized yet (idempotent):
   `bash niches/documentary/tools/setup.sh`
   Verify `niches/documentary/exports/selftest.jpg` visually and read `niches/documentary/ENV-REPORT.md`.
3. Track per-video progress in the project folder's `STATUS.md` so any new session can resume cleanly.

---

## 1. The Stage Gate

Work runs in 8 stages. **Complete one stage per turn, save its outputs into the project folder, then STOP and wait for user approval (`next` / choice / changes).** Never skip ahead, never combine stages, and never start building the video until the user writes `start`.

| # | Stage | User gives | Deliverable before stopping |
|---|---|---|---|
| 1 | Topics | nothing (or niche hint) | 10 numbered topic ideas |
| 2 | Research | topic number (or own topic) | `research.md`: fact sheet + timeline + sources + disputed points |
| 3 | Length | (agent asks) | length menu 2–20 min + estimated render time |
| 4 | Script | length choice | `script.md` + `script_spoken.txt` + VO recording guide |
| 5 | Shot & asset list | `next` | `assets.md`: A (agent builds) / B (web search queries) / C (AI prompts) / D (VO reminder) |
| 6 | Collect material | VO + images in batches | unzip/place in `in/`, verify names & resolution (`>= 800 px`), checklist received vs missing |
| 7 | Build | `start` | `out/<slug>.mp4` + `voiceover-trimmed.mp3` + `<slug>-credits.txt` |
| 8 | Revisions | timestamps (`mm:ss`) + edits | updated MP4 (chunked re-render) + updated `_ledger.md` |

### Stage 1: Topics
- True stories told like a case file: crime stories, real incidents and disasters, British Raj / colonial history, the 1970s–90s, how wars started, spies, heists, assassinations, coups, mysteries.
- Give **10** ideas (mix of eras and regions; at least 2 South-Asia related, 2 crime, 2 war-origin).
- Format each line as: `N. Title (hook question) | era | why it hooks | map-friendly? yes/no`
- Check [_ledger.md](_ledger.md) and never repeat a topic already made. Accept custom user topics.

### Stage 2: Research
- Run 4–8 web searches; prefer encyclopaedias, museums, archives, university pages, and major newspapers.
- Write `research.md`:
  - 6–12 line summary; dated **timeline** (`date | event | place lon/lat` for map candidates);
  - **key people** (name, role, side) and **places**;
  - **numbers** (casualties, money, distances) with sources;
  - **disputed / uncertain** facts (present both views) and markdown **sources** list.
- If web search is unavailable, say so plainly and mark unverified facts `verify`.
- Show a concise summary + timeline + disputed points + sources. STOP.

### Stage 3: Length
Show this menu (~150 words/min):
`1) 2 min (~300 words)  2) 3 min (~450)  3) 5 min (~750)  4) 8 min (~1200)  5) 10 min (~1500)  6) 12 min (~1800)  7) 15 min (~2250)  8) 20 min (~3000)`
Include the estimated render time from `ENV-REPORT.md`: `render_s_per_frame * 30 * seconds`. STOP.

### Stage 4: Script
- Write `script.md` following `dossier-script`: cold-open hook in first 10 s, short spoken sentences (6–16 words), concrete dates/places/names, chapter headers every 60–120 s (used as camera worlds, not read aloud), closing line that lands, total words within +/-5% of target.
- Write `script_spoken.txt` (numbers/symbols/abbreviations spelled as spoken: `"1939"` -> `"nineteen thirty-nine"`, `"1st"` -> `"first"`, `"$5m"` -> `"five million dollars"`).
- Instruct the user: read the script verbatim in a calm serious documentary voice at normal pace, read numbers as in `script_spoken.txt`, **no music** under the voice, export MP3 or WAV (one file preferred, or `vo_01.mp3`, `vo_02.mp3`, ...). STOP.

### Stage 5: Shot & asset list (`assets.md`)
Break the script into 2–5 s beats, decide the visual, and group into:
- **A. Agent builds:** historical maps (`fetch_basemap.sh` + `make_map.py`), country highlights, arrows, routes, icons, date cards, typewriter labels, red-pen marks, strings, stamps, desk/paper/grain textures, all SFX.
- **B. Download from web:** `filename` | subject | copy-paste search query in code block | source (Wikimedia Commons / Library of Congress / National Archives / open license) | min 1000 px, no watermarks, real photo.
- **C. Generate with AI (only when no real photo exists):** `filename` | copy-paste archival documentary prompt in code block. Never generate identifiable real people or fake real event photos; AI is strictly for atmosphere (empty streets, objects, silhouettes, generic figures, interiors).
- **D. Voiceover:** Stage 4 reminder.
Keep user workload light (~1 image per 15–25 s of video; ~25–40 images for 10 min). STOP.

### Stage 6: Collect material
- Unzip or save user images into `<project>/in/`, verify filenames and dimensions (warn if `< 800 px`), reply with received vs missing checklist. Accept substitutes or `skip`.
- Never start building until the user writes `start`.

### Stage 7: Build (after `start`)
Follow `.agents/skills/dossier-pipeline/SKILL.md`: voice prep -> alignment -> layout plan -> ledger check -> build -> QA stills -> final chunked render -> deliver (`<slug>.mp4` + `voiceover-trimmed.mp3` + `<slug>-credits.txt`). Update `STATUS.md` and ask for timestamped (`mm:ss`) changes.

### Stage 8: Revisions
Edit only requested sections; delete only changed chunk files and re-run `render_long.sh`. Update [_ledger.md](_ledger.md) when final.

---

## 2. Hard rules

- **Output format:** 1920x1080, 16:9, 30 fps, H.264 + AAC. Video length = trimmed voice + `1.0 s` tail.
- **Voice drives everything:** word-level timestamps; visuals and SFX start on the frame of their spoken word (`frame = round(sec * 30)`), zero drift, `timeline.json` (seconds) as single timing source.
- **One continuous world per chapter:** elements sit at fixed world positions on the desk; the camera glides between them. Previous print shrinks and slides aside ~1 s before the next lands; camera pulls back slightly then pushes in. Maps lie on the same desk; camera arcs onto them (pull back -> arc -> push in). No hard cuts except a quick light-burn between chapters.
- **Anti-template discipline:** per beat, evaluate 3 layout ideas and choose the least-used one in `_ledger.md`; adjacent beats never repeat layout, entrance, or camera move. Vary desk seed, world layout, camera path, map region/era, icon set, and mechanic order per video.
- **Hygiene:** min `36 px` between labels/elements, nothing clipped by frame edges unless moving out, no half-drawn marks when a beat ends, no new element in the last `0.9 s` before camera leaves a spot, no watermarks, no debug UI.
- **Palette:** desk charcoal/sepia, paper cream, ink, ONE accent red (`#b8262b`). Map tints only for nations discussed (`aggressor` red, `defender` blue, `ally` green, `neutral` ochre). No neon, no modern gradients.
- **Honesty & IP:** state research uncertainties; never claim to hear audio (SFX levels are measured); warn if source images are `< 800 px`; use public-domain/open-license photos and never copy another channel's graphics, logos, or music.

---

## 3. Style Bible and composition grammar bank

- **Desk:** warm charcoal mottled surface (`desk.jpg`, new `--seed` per video), heavy vignette, film grain, subtle flicker, dust specks, gate weave.
- **Prints:** cream border 4.5%, rotation +/-2–6 deg, deep soft shadow, red pin on top; default warm monochrome (`--color` for colorized photos); drop spring (`damping 15, stiffness 140, mass 0.9`).
- **Typewriter labels:** Courier Prime bold caps, tracking `.08em`, black redaction tape (`#0e0c0a`, text `#efe6d2`), 12–30 chars/s, blinking `_` cursor, key click per char + carriage ding.
- **Date cards:** typed day/month over Libre Baskerville bold year (190 px), hairline rules grow out, rolling year lands with stamp thump and red full stop.
- **Red pen, strings, stamps:** wobbly ellipse (0.5 s), strikethrough (0.3 s), underline; red threads with sag/sway (0.4 s); multiply-blended spring slam stamps (`damping 14, stiffness 420, mass 0.5`).
- **Maps:** historical borders (`fetch_basemap.sh` + `make_map.py`), aged paper plate, graticule, engraved serif labels, `CountryFocus`, `Arrow`, `RouteLine`, `PulseMarker`, ink-and-red cartoon icons (`TankIcon`, `PlaneIcon`, `ShipIcon`, `BurstIcon`, `MissileIcon`, `FireIcon`, `TroopsIcon`).
- **Camera:** continuous 3–7% push per beat; 0.5–0.9 s ease-in-out glides with mid-point pull-back (`z 0.55–0.8`), optional 1–2 deg roll, speed-based motion blur (max 4 px), 0.45 s decay impact shake.
- **Sound:** projector bed `-27 dB`, keys `-17`, carriage `-22`, paper `-14..-17`, whip `-13..-19`, pen `-15`, string `-15`, stamp `-9..-14`, boom `-8`, burst `-15..-18`, plane `-17`, tank `-19`, beeps `-24`. Final mix `-16` to `-18 LUFS`. No music.
- **Pacing:** visual event every 1.5–3 s, camera move every 4–8 s, map moment at least once/min when geography matters, chapter worlds 30–120 s.

### Composition grammar bank (rotate; never the same twice in a row)
1. Date card on bare desk
2. Single hero print + stacked labels
3. Two prints side by side (compare)
4. Print shrinks aside, new print lands (sequence)
5. Map wide -> push to region with country glow
6. Map with arrows + icons (movement/battle)
7. Evidence board: prints around a centre card with strings
8. Board pinned onto the map (people <-> places)
9. Document/telegram print with red underlines (quotes)
10. Big number card (casualties/money) rolling up
11. Timeline strip of small dated prints along a string
12. Stamp finale (verdict)
13. Route map (escape/journey) with moving dot
14. Close-up crop inside a print with red circle (detail reveal)
15. Strikethrough reveal ("NOT X. Y.")

---

## 4. Technique ladder & QA

- **Stack:** Remotion (React, `useCurrentFrame/interpolate/spring` only) + ffmpeg + numpy SFX synth + pocketsphinx forced alignment. CPU-only 2D/2.5D; use `render_long.sh` (60 s chunks, resumable) for final renders.
- **Reference calibration:** [examples/_example-ww2/](examples/_example-ww2/README.md) (read `World.tsx` before building).
- **QA before delivering:** duration = trimmed voice + 1 s; spot-check 10 words on exact frame; inspect 0.5 fps contact sheet across full video (`contact_sheets.py out.mp4 qa --fps 0.5`); no clipped labels, overlaps, or empty desk > 0.5 s; correct highlighted countries and dates/names; `-16..-18 LUFS`, true peak `< -1 dBTP`; credits text written.

## 5. Troubleshooting

- `npm install` fails -> verify `registry.npmjs.org` access in `ENV-REPORT.md` and retry.
- Fonts missing -> bundled via `@fontsource`, never Google Fonts.
- Chromium missing -> `remotion.config.ts` checks `/opt/pw-browsers` on Linux and otherwise lets Remotion download its own browser.
- Basemap host blocked -> request/provide an antique map image plate and place outlines/markers manually.
- `pocketsphinx` alignment fails -> add unknown words to `spoken.json` and rerun; for long audio, split by chapter at long pauses, align each part, and add offsets. If `pocketsphinx` is unavailable, distribute words across speech segments between `silencedetect` boundaries and note approximate sync.
- React error #310 -> hook called after an early `return null`; move all hooks above conditional returns.
