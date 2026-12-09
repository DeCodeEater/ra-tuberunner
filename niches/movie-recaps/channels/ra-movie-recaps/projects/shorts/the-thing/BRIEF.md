# Project Brief: The Thing (2011), Short

**Status: cut list v1 made (2026-12-08), before the voiceover.** [EDIT_PLAN.md](EDIT_PLAN.md) has 98 shots, about 115 s, 0 rule fails at the measured voice pace, and 1 approved long hold. Next: the voiceover (step 5, Gemini).

- Script v1 ([SCRIPT_NOTES.md](SCRIPT_NOTES.md)): about 115 s, 424 words plus 4 film clips. The user moved on to the cuts after reading it (2026-12-08), so it stands as approved.
- Gate 0 is done. G0.1 and G0.2 PASS (High tier, older catalog). G0.3 was skipped by user decision (§3).
- The user chose to run this Short as an experiment: a High-tier film under the normal Shorts rules (§3).
- Segment B′ was picked by the user (2026-12-08). Gemini's beat log is [WATCH.md](WATCH.md), and its cut list is [cuts.csv](cuts.csv).

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style). Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Film pick (user, 2026-12-08):** taken from the film-selection shortlist (`niches/movie-recaps/research/2026-12-08-yandou-film-selection/SHORTLIST.md`, gitignored). It's in the lane (a creature that can copy anyone), Rotten Tomatoes rated it 34%, it belongs to a film series (prequel to the 1982 film) and it's 15 years old. The user dropped Pitch Black first because most of its second half is night footage (§5).
- **Canvas:** 1:1 square 1080x1080, 30 fps.
- **Retention targets (user, 2026-12-08):** at least 80% stayed to watch, at least 70% average viewed, and the retention curve never below 70%. For comparison, John Carter got 81.5% and 67.1%, and its curve went under 70% at about 1:10, during its backstory dip. Gods of Egypt got 80.5% and 52.4%. The post-mortem checks all three.
- **Target runtime:** ~110–120 s, Claude's proposal (the playbook default is ~140 s). Every extra second is another chance to drop under the 70% floor.
- **Segment (user pick, 2026-12-08):** B′, opening mid-action on the helicopter and climbing to Juliette (§4).
- **Working title / description:** the working titles and a description draft are in [SCRIPT_NOTES.md](SCRIPT_NOTES.md). The top pick is *Never Trust Anyone With Perfect Teeth* (10/10). The final title comes at packaging (titles.md §10: 5 candidates, ship at 8/10 or above), once the thumbnail frame is chosen: the title must not repeat sentence 1 (under 40% shared content words) and must work with the thumbnail.

## 2. Source

- **`s1`:** `D:\Movies\Movies\The.Thing.2011.720p.Bluray.mkv.mkv` (the file name really ends in `.mkv.mkv`).
- **Duration:** 6190.2 s (1h 43m 10s). The story ends at about 97:30, and the end credits follow.
- **Video:** H.264 High, 1280x536 (~2.39:1, no letterbox bars in the stream), 23.976 fps. Square crops are 536x536 scaled up to 1080, about 2x, where Gods of Egypt's were 800 px. Expect a softer picture than our last two Shorts.
- **Audio:** two stereo tracks. **Use stream 0:2, the English track (HE-AAC; `-map 0:a:1`).** Stream 0:1 is a Persian dub (MP3); never use it.
- **Embedded subtitles:** stream 0:3 is Persian and partial (53 cues). Not used.
- **Watermark check:** the stream titles carry a release-site tag, but that's metadata only. No burned-in logo or watermark showed up in the average of 987 keyframes, in any corner or anywhere else, in any 10-minute stretch [measured]. A logo shown for only a few seconds could slip through, so Gemini's watch should flag one if it appears.
- **Subtitles:** [The.Thing.2011.720p.Bluray.en.srt](The.Thing.2011.720p.Bluray.en.srt) is a copy of the English `.srt` that sits next to the film. The subtitler's 66 ad cues are removed (orange site text and a phone number, at 0:02–0:11 and 97:41–97:42), the rest are renumbered and the timing is untouched. It has 756 cues, including English translations of the Norwegian dialogue.
  - It lines up with `s1`'s English track without any shift. Across 292 cues that start after a gap, speech energy rises 0.15–0.35 s after the cue starts, in both halves of the film [measured].
- **Checks and scripts:** `niches/movie-recaps/research/2026-12-08-the-thing-source-checks/` (gitignored).

## 3. Copyright Gate 0

| Item | Result | Notes |
|---|---|---|
| G0.1 Release window | PASS | US theatrical release 2011-10-14 (TMDB primary date 2011-10-12). 15 years old. |
| G0.2 Studio risk tier | PASS, **High (older catalog)** | Distributed by Universal Pictures, and produced by Morgan Creek and Strike Entertainment. `discover_movies.py lookup` tiered it HIGH. Confirmed by hand: Universal is on the rulebook's High list ("use only older catalog titles and the strictest settings"). Wikidata also lists Netflix as a distributor, which doesn't lower the tier. The rulebook gives no age for "older catalog"; at 15 years the film clears the 10+ years the film-selection shortlist used. **Strictest settings: not applied, by user decision; this Short is the High-tier experiment (below).** |
| G0.3 Trailer inventory | **SKIPPED, user risk acceptance (2026-12-08)** | The user waived it and accepted the trailer-match risk. Gemini recorded the decision in [MEDIA_NOTES.md](MEDIA_NOTES.md): "skip the trailer rule there is no need, we go directly to point in this project i know the risks and accept it". The user confirmed it to Claude the same day ("yes those two were both my decision"). No trailers were downloaded or mapped. TMDB lists three on YouTube: mg6tKVdMNdM, XcrlSQ3plZA, JIdw2B6zipc. |

Lookup report: `niches/movie-recaps/research/discovery/2026-12-08-lookup-the-thing.md` (gitignored).

### User decision (2026-12-08): this Short tests whether the High-tier rules apply to Shorts

This is our first Short from a High-tier studio, so two lines of the rulebook meet for the first time:

- COPYRIGHT_SAFETY.md §0 marks G2.4 (at most ~70% raw film footage) `N/A` for Shorts. Our two Shorts were 100% film footage, as Yandou's are.
- G2.4 itself says High-tier studios "can't be waived". That was a user decision on 2026-12-04, after the Edge of Tomorrow claim on a long-form video. Freeze frames are banned, so a Yandou-style Short can't get under 70%.

Claude proposed extra High-tier settings: no film-audio lines, 7 s forward skips, and a 60 s footage-only test cut uploaded first. The user chose to find out by experiment instead: "lets not test both rules in this short i wanna see if those apply to shorts by experimenting".

So this Short runs on the **normal Shorts rules**, as Gods of Egypt did:

- **G2.4:** `N/A (Shorts: Yandou guide)`, with 100% film footage. The user accepts the risk.
- **No extra High-tier settings:** forward skips of at least 3.0 s, not 7 s; film-audio lines allowed as in brand/short-form.md; no separate test cut.
- **Everything else stands:** every clip under 2.0 s except approved holds (below), forward skips of at least 3.0 s, no reused footage (H4), no logos or credits (H6), own or licensed music (G3.3), Gate 1 and G5.1.
- **Trailer checks (G1.7, G2.6):** they can't be checked, because the user skipped G0.3. This is a second relaxation on top of the first. Where a shot is likely to be in a trailer (Juliette's transformation, the crash, the flamethrower), the fallback is to keep it under 2.0 s and to avoid running several back to back.
- **The 2.0 s ceiling is softened for this Short (user decision, 2026-12-08).** An unsplit shot may run up to ~4 s where it plays better than a cut.
  - Gemini recorded the intent in MEDIA_NOTES.md, and the user confirmed it to Claude: "yes those two were both my decision".
  - It's a third relaxation. It applies to this project only: AGENTS.md and CHANNEL.md, which say no channel relaxes the 2-second ceiling, are unchanged.
  - The cut list uses it once: the opening face split, source 2554.00–2556.67, about 2.7 s (EDIT_PLAN.md).
  - check.py will report that shot as a FAIL at Gate 4. That FAIL is accepted for that shot only, and the gate log records it.

**The readout:** the G5.1 Private-upload Checks result: whether any match appears, visual or audio, and over which ranges. After publishing, log any claims that arrive in the first 4 weeks too (G5.2). Record both in EDIT_PLAN.md's Gate 5 log. Claude then proposes a rulebook line for High-tier Shorts, and the user decides it.

- One Short is one data point: a clean result is a lead, not proof.
- With G0.3 also skipped, a match on a trailer shot can't tell the High-tier experiment from the trailer skip.
- A match on source 2554–2557 points at the long hold. Every other shot keeps the normal limits.

## 4. Segment (Claude proposed, user picked B′ on 2026-12-08)

Brightness is the median mean luma of the keyframes in the range (0–255, where black is about 16), with the share of keyframes under 40 ("dark") [measured; method in §5]. "Square" figures use the centred 536x536 crop a Short shows; the rest use the full frame. Times are source times. The story runs 0:00–97:30.

### Recommended: B′, mid-action and creature-first (revised 2026-12-08)

The user wants the Short to open in the middle of the action, with the creature on screen a lot, to push retention (targets in §1). B′ uses B's bright stretch, opens on its first creature attack and climbs from there. Film-minutes: about 13 (38:40–51:40), plus autopsy shots and the exit jump.

| Beat | Source | What happens | Brightness |
|---|---|---|---|
| Hook (first 2–3 s) | ~41–42 min | Mid-flight, someone on the helicopter turns into the creature, and it goes down. Gemini's watch gives the first clear creature frame | square 64, 9% dark (38:40–43:30) |
| Rule (5–15%) | shower ~39–41 min; autopsy shots 33:00–38:20 as visuals | One short rewind: Kate had found bloody tooth fillings in the shower. It copies any living thing, cell by cell, but not metal ("It can clone cells, but not inorganic material", 46:23) | autopsy 44, 34% dark |
| Escalation | 42–48 min | The crash, no helicopter or radio, nobody believes her, and she confides in Juliette | 38:40–51:40 overall: 62, 13% dark |
| Climax | ~48:30–51:40 | Juliette turns, takes Karl, and is burned | square 54, 18% dark (47:30–51:40) |
| Exit (open loop) | 60:00–64:30 | A jump to the teeth test, with a flashlight in every mouth. The exit line comes from Gemini's watch | square 49, 19% dark |

Why this shape [observed; n=2 Ra Shorts, so these are leads, not proof]:

- **Mid-action hook:** it's the playbook's most common opener (scripts.md §4, "mid-action extreme"). John Carter's hook was its first strange moment, shown at once.
- **The hook isn't the climax:** Gods of Egypt held its opening as well as John Carter (80.5% vs 81.5% stayed to watch). But it hooked on its climax and fell to 52.4% average viewed, against John Carter's 67.1% (scripts.md §3). The helicopter is a big creature moment, but Juliette's full transformation is bigger, so the story climbs past the hook.
- **No exposition stops:** John Carter lost viewers about 4× faster during its 12 s backstory (scripts.md §3). Here the rule gets one or two sentences, laid over creature and crash footage, not over people talking.
- **Several set pieces and settings:** the cabin, the shower, the crash site, the base, Juliette's attack and the test (scripts.md §10).
- **Bright footage throughout,** and it stays clear of the ending (G1.3).

Juliette's transformation is probably in the trailers. G0.3 was skipped (§3), so we don't know which of its shots are. Gemini's watch measured B′ as bright throughout: the square-crop median luma is 52–88 per stretch, and no stretch is more than 14% dark except the 15 s snow aftermath (WATCH.md §4).

### Other options

| | Segment | Source | Brightness | Note |
|---|---|---|---|---|
| B+ | B′ continued to Edvard and the two-headed creature | 38:40–73:00 | square 48, 30% dark | The film's biggest act-2 creature moment, but dim (square 36, 61% dark). The bridge before it, the survivors' night return (53:20–60:00), is square 27, 79% dark |
| A | Dig site → ice block → breakout → burning → autopsy | 15:00–38:10 | 41, 45% dark | The breakout and hunt (25:00–30:50) are 84% dark |
| C | Blood test sabotaged → teeth test → Edvard turns | 53:10–76:00 | 39, 54% dark | |

Superseded: B as first proposed (33:00–51:40). It opened on the autopsy, a strange-discovery hook rather than mid-action.

Not offered: the spaceship finale (76:00–97:30). It's the darkest stretch of the film (median 24, 78% dark; Pitch Black's second half is 15 and 84%), and it's the ending, which G1.3 rules out retelling beat by beat.

## 5. Darkness check (user concern, 2026-12-08)

[measured] Mean luma per keyframe: keyframes only, the full frame scaled to 192x80 gray. The Thing has 987 keyframes, a median 5.8 s apart. Full table and limits: `niches/movie-recaps/research/2026-12-08-the-thing-source-checks/README.md`.

| Film | Median luma | Keyframes < 40 |
|---|---|---|
| The Thing, whole film | 42 | 44% |
| Gods of Egypt, whole film | 45 | 45% |
| Pitch Black, whole film | 26 | 63% |
| Pitch Black, second half | 15 | 84% |

Overall, The Thing is about as bright as Gods of Egypt and much brighter than Pitch Black. Its dark parts sit in the act 1 night breakout, the act 2b tests and the finale. The figures average the whole 2.39:1 frame. A second pass on the centred square crop (the "square" figures in §4) reads a little brighter: whole film 44, 40% dark.
