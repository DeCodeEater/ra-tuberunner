# Copyright Safety Rulebook (Movie / TV Recaps)

**Who reads this:** every AI agent (and human) working on a recap in this workspace.
**When:** read it in full at the start of every recap project, then run the matching **Gate** checklist at each phase below. Gate 1 also applies to stand-alone script writing (Yandou shorts, long-form scripts, rewrites). **Shorts:** read Section 0 first, because the Yandou guide replaces several editing and audio items.

**How to use it:**
- Each gate is a list of pass/fail items. Before moving to the next phase, write the gate result into the project's `EDIT_PLAN.md` (or `SCRIPT_NOTES.md` for script-only work) under a heading `## Copyright Gate N`. Mark each item `PASS`, `FAIL`, or `N/A (reason)`.
- Any `FAIL` blocks the next phase until it is fixed or the user explicitly accepts the risk in writing. If the user accepts a risk, record that in the gate log.
- Items tagged **[auto]** are enforced by `check.py`. Items tagged **[manual]** have no automated check yet. The agent must verify them itself and say how it did so.

> **Confidence note:** YouTube does not publish Content ID thresholds. Numbers marked *(community)* come from creator testing and forum reports, not official documentation. Treat them as safety margins, not guarantees. Passing every gate lowers claim risk. It does **not** make a recap legal or guarantee it stays monetized (see Section 9).

---

## 0. Shorts scope (user decision, 2026-12-02)

For **Shorts** on Ra Movie Recaps, the Yandou-style [`movie-recaps-shorts` playbook](../../.agents/skills/movie-recaps-shorts/SKILL.md), as adopted in Ra's [brand/short-form.md](channels/ra-movie-recaps/brand/short-form.md), is the complete editing, audio, caption, and thumbnail spec. The user accepted the added Content ID risk on 2026-12-02. **The 2-second rule is not exempt** (user decision, 2026-12-03; ceiling lowered from 5 s to 2 s on 2026-12-05). H1, H2, G2.2, G2.8, and G4.1 (`copyright_cut_safety`) apply to Shorts exactly as to long-form. Where Yandou holds a shot for 2 s or longer, split it with a cutaway, or a forward skip of ≥ 3.0 s (H2, tightened 2026-12-04). In Shorts gate logs, mark the items below `N/A (Shorts: Yandou guide)` and follow the guide instead:

| Item | Replaced for Shorts by |
|---|---|
| G2.1 median and B-roll targets (the `< 2.0 s` ceiling still applies) | Yandou shot distribution: median ~1.6 s, ~89% < 3 s |
| H3, G1.6 `orig` clip length/gap (each clip still `< 2.0 s`) | Short 1–2 s film lines in some videos (cold-open hook or closing line) |
| H5, G3.1 narration bed muted | Ra brand/short-form.md audio mix (bed 12–14 dB under the voice while narrating; film-audio bursts allowed) |
| G2.3 shot order, G2.4 footage density, G2.5 framing | 100% film footage, square subject-centred crops, no zoom keyframes |
| G3.2 stem separation | Not required |
| G3.4 loudness / BGM level | About −8 to −9 LUFS integrated, true peak ≤ −1 dBTP |
| G4.4 re-confirm G2.3/G2.4 | N/A |

**Still required for Shorts:** H1/H2 2-second rule and middle trim (G2.2, G2.8, G4.1), Gate 0 (release window, studio risk tier, trailer inventory), H4 (no reused source footage), H6/G2.7 (no logos or credits), G2.6 (trailer overlap), G3.3 (own or licensed music only), Gate 1 script items other than G1.6, and Gate 5.

---

## 1. Hard rules (always on for long-form; see Section 0 for Shorts)

These copy and extend the cutting rules in [policies/copyright-core.md](../../policies/copyright-core.md). If the two ever disagree, the stricter rule wins, except where Section 0 replaces an item for Shorts.

| # | Rule | Threshold | Enforced |
|---|---|---|---|
| H1 | No single unbroken source clip (video **or** original audio) reaches 2.0 s | `< 2.0 s` (lowered from 5.0 s, 2026-12-05); narration B-roll target `1.0–1.9 s`, median about `1.5 s` | **[auto]** `copyright_cut_safety` |
| H2 | Every forward step within one source skips a real chunk of it | `next.in − prev.out ≥ 3.0 s` for **every** consecutive forward pair from the same source (raised from 1.0 s on 2026-12-04 after the Edge of Tomorrow claim, §8) | **[auto]** `copyright_cut_safety` (`forward_skip_lt_3s`) |
| H3 | Original-dialogue (`orig`) clips stay short and clean | `1.0–1.9 s`, each `< 2.0 s`, cut on sentence or silence boundaries, never mid-word, `≥ 3.0 s` source skip between kept lines (H2) | **[auto]** duration/gap; **[manual]** word boundaries (check `edge_speech_truncation` hints) |
| H4 | Never reuse the same source footage | No overlapping source `[in, out]` intervals anywhere in the timeline | **[auto]** `duplicate_source_clips` |
| H5 | Original movie audio is **fully muted** under narration (no ducking) | Narration B-roll clips: `audio = mute`. Never "duck to 10%" | **[manual]**; check `narration_bed_audio_leak` hints |
| H6 | No studio logos, opening title cards, or end credits | Zero frames | **[manual]** |
| H7 | The video must not be pure plot retelling | Commentary, analysis, or critique beats are required (see Gate 1) | **[manual]** |

---

## 2. Gate 0: Project selection (before any work)

- [ ] **G0.1 Release window.** The title is **not** in theaters, not a camrip leak, and is **≥ 3–6 months** past its theatrical release / first PVOD-streaming debut *(community)*. Write the release dates in `BRIEF.md`.
- [ ] **G0.2 Studio risk tier.** Look up the distributor and write the tier in `BRIEF.md`:
  - **Extreme (stop and ask the user before going ahead):** Japanese studios / anime represented by CODA (Toho, Toei Animation, Studio Ghibli, Kadokawa, Shochiku). Japan has no fair-use doctrine, and "fast movie" uploaders there have faced arrests and a ~¥500M civil judgment (Tokyo District Court, 2022). Also **Disney** (Marvel, Star Wars, Pixar, 20th Century), the Western studio most likely to block worldwide and escalate manually.
  - **High (claims and revenue capture likely):** Warner Bros. Discovery (DC, HBO), Universal, Sony Pictures, Paramount. Use only older catalog titles and the strictest settings.
  - **Moderate / selective:** Lionsgate, A24, Neon, independent and genre distributors (IFC, Magnet, Blumhouse catalog, older European/Korean genre titles), older catalog films.
- [ ] **G0.3 Trailer inventory.** Find the film's official trailer(s) and note in `MEDIA_NOTES.md` which scenes or shots appear in them (rough source timestamps). Trailers are registered as separate, short reference assets, so a few seconds of trailer shots can be a large % of that reference (see Section 8, "trailer trap").

---

## 3. Gate 1: Script writing (EDIT_PLAN.md / any narration script)

Apply this during drafting and again on the final read-through.

- [ ] **G1.1 Transformative thesis.** The script states at least one clear point of view: a theme, a character or filmmaking critique, a plot-hole analysis, or an editorial or comedic angle. It appears in the **intro**, at **act transitions**, and in the **ending**. A pure "first X, then Y" retelling fails this item.
- [ ] **G1.2 Commentary density.** At least **one commentary/analysis beat for every ~60 s of runtime** (shorts under 60 s: at least one) *(workspace target)*. List the beat timestamps or line numbers in the gate log.
- [ ] **G1.3 Not a market substitute.** The script does not cover every scene. It selects and skips, and it does not reproduce the full ending beat by beat unless that is needed for the analysis.
- [ ] **G1.4 Original wording.** No copied sentences from competitor scripts, plot synopses, or Wikipedia. Write in original voice (the Yandou style guide already requires this).
- [ ] **G1.5 Human-authored structure (YPP "Inauthentic content").** The script is not a generic template fill. It has specific observations, a varied structure, and deliberate pacing, so the video does not read as mass-produced. AI voiceover is allowed. A templated, low-insight script is not.
- [ ] **G1.6 Original-audio picks are short.** Each planned `orig` line fits in `1.0–1.9 s`. Longer exchanges are split into separate lines with skipped material between them, or bridged with narration (H3).
- [ ] **G1.7 Avoid trailer money shots.** Planned key visuals are not clustered on shots from the G0.3 trailer inventory. Where a trailer shot is essential, use it briefly (`≤ 2 s`) and not next to other trailer shots.
- [ ] **G1.8 Metadata hygiene (PROMO.md).** Titles, descriptions, and tags never include "Full Movie", "Watch Free", "Free Download", or similar piracy-style terms.

> **Chronology note:** both long-form script guides ([long-form-script.md](../../.agents/skills/video-editor/references/long-form-script.md) for videos that keep original dialogue, and the [movie-recaps-longform scripts reference](../../.agents/skills/movie-recaps-longform/references/scripts.md) for narration-only videos) require the **story** to move forward with no spoilers. That still applies. G2.3 below is about **shot order inside a scene**, not story order: narration keeps moving forward while the pictures under it are shuffled locally.

---

## 4. Gate 2: Edit plan and timeline (before render)

- [ ] **G2.1 Clip ceilings.** Every clip is `< 2.0 s`, the median clip is about `1.5 s`, and narration B-roll stays within `1.0–1.9 s` (H1).
- [ ] **G2.2 Forward skips.** Every consecutive same-source forward pair skips `≥ 3.0 s` of source (H2). Small trims **do not count**: Content ID matched across `1.05 s` skips in the Edge of Tomorrow claim, even where the skip crossed a cut in the film itself *(measured, 1 video, §8)*. To stay longer in a scene, cut away to a different moment instead.
- [ ] **G2.3 Non-monotonic shot order.** Source timestamps must **not** run strictly forward for long stretches. Inside a scene, cut in reaction shots, establishing or atmosphere shots, and cutaways from earlier or later in the same scene. **[manual] target:** no run of more than **6 consecutive clips** whose source timestamps all increase. Report the longest run you found.
- [ ] **G2.4 Footage density (60/40–70/30 rule).** At most **~70% of runtime** is raw moving movie footage *(community)*. The rest uses non-matching visuals: freeze frames with a 2.5D pan/zoom and text callouts, motion-graphic chapter cards, transitions, production or context stills, maps, or a presenter or avatar. Report the % in the gate log. **High-tier studios (G0.2) can't be waived** (user decision, 2026-12-04): with 100% raw footage, Edge of Tomorrow (Warner Bros.) had short matches merged into claimed blocks of 29–80 s covering 41% of the video. For Medium/Low-tier films, a shortfall still needs the user's written risk acceptance.
- [ ] **G2.5 Dynamic framing over static tricks.** Where it is used, zoom/pan is **keyframed and moving** (for example `100% → 112%`). Do **not** rely on static mirroring, static crops, uniform speed-ups, color LUTs, film grain, or shrinking the footage into a PiP border to beat Content ID. Section 8 explains why these don't work. Flip a shot only for eyeline continuity. Change speed only for pacing (`0.85×–1.10×`).
- [ ] **G2.6 Trailer overlap check.** Cross-check the clip list against the G0.3 trailer inventory. Total trailer-shot time is minimal, and no two trailer shots sit next to each other.
- [ ] **G2.7 Logos / credits.** No studio logo, title card, or credit frame appears in any clip (H6).
- [ ] **G2.8 Run the timeline checks.** `copyright_cut_safety` and `duplicate_source_clips` pass on the timeline (run `check.py` on the preview if needed).

---

## 5. Gate 3: Audio (before final render)

- [ ] **G3.1 Narration B-roll fully muted** (H5). No original score or ambience leaks between words, and there are no `narration_bed_audio_leak` hints.
- [ ] **G3.2 Stem-separate every `orig` clip.** Run each kept original-dialogue clip through a vocal stem separator (`Demucs` or `Ultimate Vocal Remover`) to remove the film score and ambient bed. Keep only the dry, isolated speech. Music Content ID can catch roughly **1.5–3.5 s** of recognizable score, even when it is ducked to −15 to −25 dB *(community)*. **[manual]**: record which clips were separated and with which model. If separation leaves bad artifacts, cut the line instead of keeping the scored version.
- [ ] **G3.3 Own or licensed music only.** BGM and SFX are royalty-free or licensed, and the source and license are recorded (`library.py` license audit where available). Never use the film's soundtrack or score.
- [ ] **G3.4 Voiceover dominance.** Narration is continuous, with minimal dead air (`> 1.5 s` spans are flagged as `dead_air`). BGM sits at about `−22 to −28 LUFS` under narration, and the overall mix is `−14 LUFS` integrated. Your original audio should make up about 90%+ of the soundtrack's acoustic content.

---

## 6. Gate 4: Post-render QC (after `render.py`)

- [ ] **G4.1** `check.py out/final.mp4 --timeline timeline.json --out check.json` reports **zero `fail`s**, including `copyright_cut_safety` and `duplicate_source_clips`.
- [ ] **G4.2** Every `review_hints` entry has been looked at, especially `narration_bed_audio_leak`, `edge_speech_truncation`, `dead_air`, and `freeze_span`. Freeze spans are fine when they are deliberate 2.5D stills.
- [ ] **G4.3** Contact sheet of the render (`frames.py out/final.mp4 --interval 5`) inspected: no logos or credits, no PiP borders, no mirrored on-screen text.
- [ ] **G4.4** Re-confirm G2.3 (shot order), G2.4 (density), and G2.6 (trailer overlap) against the **final** timeline, not the plan.
- [ ] **G4.5** Re-read the final narration against Gate 1 (G1.1–G1.3). Edits made for timing often cut commentary first, so check that it survived.

---

## 7. Gate 5: Upload and after upload

- [ ] **G5.1 Test upload first (mandatory, every video).** Test the **exact file that will be published**, after any final CapCut polish (`check.py` never saw those edits). Upload it as **Private/Unlisted** to a separate test channel (or as Private on the main channel if there is no test channel), wait 1–2 hours for HD processing and YouTube Studio **Checks**, and record the result. If Checks flag a window (for example `04:12–04:19` visual or audio), re-cut or stem-strip that exact window locally and re-test before uploading to the main channel.
- [ ] **G5.2 Know the limit.** Passing Checks only clears automated matching at upload time. Studios re-scan when they add new reference files, and third-party vendors (Vobile, MarkMonitor, Corsearch, CODA) can file manual claims or DMCA strikes later, often once a video reaches about 10k–100k+ views *(community)*.
- [ ] **G5.3 Claim response.** Do **not** dispute a claim on a recap with a copy-pasted "Section 107 fair use" notice. On a non-transformative plot summary, a disputed claim can turn into a **copyright strike** (three strikes terminate the channel). Escalate to the user with the claim details. Trim, mute, or remove the flagged segment, or accept the claim.

---

## 8. Reference: how YouTube enforcement works (why the rules exist)

### Layer 1: Content ID fingerprinting (at upload and on later rescans)
- **Audio:** spectral-peak fingerprints (melody, harmonics, transient timing). The film's **score is registered separately by music publishers**, so it is the most sensitive vector. Clean dialogue and SFX tend to match at around 3–6+ s *(community)*.
- **Video:** spatiotemporal perceptual descriptors across frame sequences, not raw pixel hashes. They are built to survive resolution changes and re-encoding, letterboxing, static horizontal flips, static crop or zoom, global color shifts, and small uniform speed changes. That is why static "tricks" don't work, and why cut length, shot order, and footage density matter more.

### Layer 2: Rights-holder match policies (YouTube Content Manager)
A match becomes a claim (Monetize / Track / Block) only if the rights holder's policy conditions are met:

| Condition | Measures | Recap impact |
|---|---|---|
| Match type | Audio / Video / Audio+Video | Muting audio removes audio-based rules. Video-only rules remain. |
| Single continuous match | Longest unbroken matched segment | Often reported around 5–10 s *(community)*. The original `< 5 s` rule came from this. The user lowered it to `< 2 s` on 2026-12-05. |
| User video match amount | **Cumulative** seconds or % of *your* video | Many 3 s clips can still add up to a claim. Hence G2.4 density. |
| Reference match amount | Seconds or % of the *reference* file | **Trailer trap:** 12 s is 0.16% of a 2 h film but 10% of a 2 min trailer. Hence G0.3, G1.7, and G2.6. |
| Territory | Per-country actions | Blocks are common where a title's release window is active. |

### Layer 3: Third-party anti-piracy vendors
Vendors such as Vobile, MarkMonitor, Corsearch, and CODA have manual-claim access. They search by title, actors, plot keywords, transcripts, and frame similarity, then file manual claims (which take 100% of revenue) or DMCA takedowns (strikes).

### Layer 4: YouTube Partner Program review
- **Reused content:** third-party footage without significant original commentary or educational value. Pure chronological retellings are often judged non-transformative.
- **Inauthentic content** (renamed from "repetitious content" in July 2025): mass-produced, templated videos such as generic AI scripts over assembly-line montages. AI voice is allowed. Low-effort templating is not.

### What works and what doesn't

| Technique | Effect on matching | Verdict |
|---|---|---|
| Micro-cuts (`1.5–3.5 s`) + non-linear shot order, **with ≥ 3 s forward skips** | High | Primary defense. Short clips alone aren't enough (see the case study below). |
| Vocal stem isolation on `orig` dialogue | High | Required whenever score plays under a line |
| Freeze frames with 2.5D pan / callouts | High (held segment ≈ no video match) | Use for density breaks |
| Keyframed moving zoom/pan | Moderate (helper) | Use for polish, not as protection |
| Static horizontal flip | Low / outdated | Eyeline matching only. Mirrored text looks cheap. |
| Uniform speed-up | Low | Pacing only |
| LUTs / contrast / grain | Very low | Branding only |
| PiP border / template frame | Ineffective and harmful | Never. Inner frame still matches, and reviewers flag it as spam. |
| Forward skips under ~3 s within a scene | None *(measured)* | Matched straight across, even across a cut in the film itself. H2 now requires ≥ 3.0 s. |
| Shuffling adjacent clips inside a scene (G2.3) | Low *(measured)* | Matched and unmatched ranges had the same forward-run stats. Use it alongside wide skips, not instead of them. |
| B&W desaturation, name tags, watermark | None *(measured)* | Matches ran straight through all three. |

**Case study: Edge of Tomorrow (Warner Bros., claimed 2026-12-04).** The visual claim on the "Full Movie Master" asset covered 10 ranges (356 s, 41% of the 14:27 cut), even though every clip was under 3 s and there was no film audio. Matched ranges had median forward skips of 1.0–4.6 s (9 of 10). Unmatched ranges had 7–28 s (10 of 10). A 50 s static, well-lit dialogue scene with wide skips went unmatched, which points to skip size, not scene type, as the cause. Measured by Gemini, cross-checked by Claude against the draft. One video only, so it shows a correlation and treats the thresholds as safety margins. Study: `research/2026-12-04-eot-content-id-claim/`.

---

## 9. Legal reality: avoiding Content ID is not fair use

- Retelling a fictional plot in order can be an unauthorized **abridgment** (derivative work), not fair use. See *Twin Peaks Productions v. Publications International*, 996 F.2d 1366 (2d Cir. 1993). After *Andy Warhol Foundation v. Goldsmith* (2023), commercial uses that serve the same purpose as the original get less latitude. Detailed synopses that substitute for watching the film fail factor 1 (purpose) and factor 4 (market harm).
- Getting past Content ID only means a machine did not match the video. It says nothing about legality.
- The sustainable path is **genuine commentary**: critique *why* the film works or fails, not only *what happens next*. Gate 1 exists for this reason.
- Agents must not give the user legal advice beyond pointing out these risks. For disputes, counter-notifications, or high-value titles, recommend the user talk to a qualified lawyer.

---

## 10. Automation status (keep updated)

| Item | Status |
|---|---|
| H1, H2 clip ceiling and ≥ 3.0 s forward skip | **[auto]** `check.py` → `copyright_cut_safety` (`clip_ge_2s`, `contiguous_run_ge_2s`, `forward_skip_lt_3s`) |
| H4 duplicate source intervals | **[auto]** `check.py` → `duplicate_source_clips` |
| H3 word boundaries, H5 bed leak | Partial: `review_hints` (`edge_speech_truncation`, `narration_bed_audio_leak`) |
| G2.3 monotonic shot-order runs | **[manual]**: candidate for a new `check.py` warn |
| G2.4 raw-footage density % | **[manual]**: candidate (sum of clip durations ÷ runtime) |
| G0.3 / G2.6 trailer overlap | **[manual]**: candidate (needs a per-project `trailer_shots` list) |
| G3.2 stem separation of `orig` clips | **[manual]**: candidate (timeline flag such as `audio_stem: "vocals"`) |
| Gate 1 commentary density | **[manual]** |

When a manual item gets automated, update its tag here and in the gate lists above.
