---
trigger: model_decision
description: "Movie-recaps niche copyright rulebook (Gates 0-5). Read in full before any recap project, script, edit, title or upload."
---

# Copyright Safety Rulebook (Movie / TV Recaps)

**Who reads this:** every AI agent (and human) working on a recap Short in this workspace.
**When:** read it at the start of every project, then run the matching **Gate** checklist at each phase.

**User decision, 2026-12-13:** Shorts copy Yandou's style in full, copyright included. Every rule here that made our Shorts differ from Yandou was removed: the 2-second clip ceiling, the film-audio length cap, the studio-tier and release-window limits on film choice, the trailer-shot limits and the ban on telling the ending. The playbook (`movie-recaps-shorts`) decides those now. The user accepts the added Content ID risk. The required commentary beats stay (H7, G1.1, G1.2; the user kept them on 2026-12-13): write them as Yandou-style narrator verdicts, not as meta talk about the film. Everything else below doesn't change how a Short looks, sounds or reads.

**How to use it:**

- Write each gate's result into the project file under `## Copyright Gate N` (Gate 1 in `SCRIPT.md`, the others in `EDIT_PLAN.md`). Mark each item `PASS`, `FAIL`, or `N/A (reason)`.
- Any `FAIL` blocks the next phase until it is fixed or the user accepts the risk in writing. Record that in the gate log.

> **Retired item numbers:** H1, H2, H3, H5, G0.2, G0.3, G1.3, G1.6, G1.7, G2.1, G2.2, G2.3, G2.4, G2.6, G3.1, G3.2, G3.4, G4.2, G4.4 no longer apply. Old gate logs still use them, so don't reuse the numbers.

---

## 1. Hard rules

| # | Rule | Enforced |
| --- | --- | --- |
| H4 | Never reuse the same source footage: no overlapping source `[in, out]` intervals anywhere in the timeline. Another moment of the same scene is fine | **[auto]** `chatcut_check.py` (`DUP`) |
| H6 | No studio logos, opening title cards, or end credits | **[manual]** |
| H7 | The video must not be pure plot retelling: commentary, analysis or critique beats are required (Gate 1) | **[manual]** |

---

## 2. Gate 0: Film choice

- [ ] **G0.1 Not a leak.** The film is out on home release or streaming, not in theaters only and not a camrip. Write the release dates in `BRIEF.md`. Choose among films with the playbook's film-selection evidence (scripts reference, section 10).

## 3. Gate 1: Script

- [ ] **G1.1 Transformative thesis.** The script states at least one clear point of view: a theme, a character or filmmaking critique, a plot-hole analysis, or an editorial or comedic angle. It appears in the **intro**, at **act transitions**, and in the **ending**. A pure "first X, then Y" retelling fails this item. In a Short, the intro beat comes right after the hook, so the hook itself stays Yandou's.
- [ ] **G1.2 Commentary density.** At least **one commentary/analysis beat for every ~60 s of runtime** (Shorts under 60 s: at least one) _(workspace target)_. List the beat timestamps or line numbers in the gate log.
- [ ] **G1.4 Original wording.** No copied sentences from competitor scripts, plot synopses, or Wikipedia. Follow Yandou's style, in our own sentences.
- [ ] **G1.5 Not a template fill (YPP "Inauthentic content").** The script has specific observations and deliberate pacing, not generic filler. AI voiceover is allowed.
- [ ] **G1.8 Metadata hygiene (PROMO.md).** Titles, descriptions, and tags never include "Full Movie", "Watch Free", "Free Download", or similar piracy-style terms.

## 4. Gate 2: The cut

- [ ] **G2.5 No visual tricks.** No mirroring, PiP borders, zooms or grain added to dodge Content ID. They don't work, and Yandou uses none of them.
- [ ] **G2.7 Logos / credits.** No studio logo, title card, or credit frame in any clip (H6).
- [ ] **G2.8 Cut check.** `chatcut_check.py <projectId> --cuts <project>/cuts.csv` on the ChatCut timeline: zero `DUP` lines.

## 5. Gate 3: Audio

- [ ] **G3.3 Own or licensed music only.** BGM and SFX are our own (Google Flow) or licensed, with the source recorded in `EDIT_PLAN.md`. Match Yandou's music style with our own tracks; never use the film's score or a commercial song.

## 6. Gate 4: Final cut, before export

- [ ] **G4.1** `chatcut_check.py` passes on the final ChatCut timeline (zero `DUP`). Each `REWIND?` line is checked by eye.
- [ ] **G4.3** Gemini watches a proxy of the export: no logos or credits, footage matches the narration.
- [ ] **G4.5** Re-read the final narration against G1.1–G1.2. Edits made for timing often cut commentary first, so check that it survived.

## 7. Gate 5: Upload

- [ ] **G5.1 Private test upload, every video.** Upload the exact file that will be published (the After Effects export) as **Private**, wait for YouTube Studio's **Checks**, and record the result. If Checks flags anything, tell the user with the flagged times; they decide whether to re-cut, publish anyway, or drop it.
- [ ] **G5.2 Know the limit.** Passing Checks only clears automated matching at upload time. Studios re-scan later, and anti-piracy vendors (Vobile, MarkMonitor, Corsearch, CODA) can file manual claims or DMCA strikes, often once a video reaches about 10k–100k+ views _(community)_.
- [ ] **G5.3 Claim response.** Don't dispute a claim with a copy-pasted "fair use" notice: a disputed claim can turn into a **copyright strike** (three strikes end the channel). Bring the claim to the user.

---

## 8. Background: how YouTube enforcement works

- **Content ID** fingerprints audio (the score is registered separately by music publishers, so it's the most sensitive) and video (sequences of frames; it survives crops, flips, colour shifts and small speed changes). Longer unbroken clips and film audio raise the chance of a match.
- **Match policies** decide whether a match becomes a claim (Monetize, Track or Block): the longest continuous match, total matched seconds, and the share of the reference file. Trailers are short reference files, so trailer shots match easily.
- **Anti-piracy vendors** file manual claims (100% of revenue) or takedowns (strikes).
- **YouTube Partner Program review:** "reused content" (third-party footage without significant original commentary) and "inauthentic content" (mass-produced, templated videos) can block or remove monetization.
- **Case study, Edge of Tomorrow (Warner Bros., claimed 2026-12-04):** a visual claim covered 41% of a 14:27 cut with every clip under 3 s and no film audio. Study: `research/2026-12-04-eot-content-id-claim/`.

## 9. Legal reality

- Avoiding Content ID is not fair use. Retelling a plot in order can be an unauthorized abridgment, and commentary is what makes a recap more defensible. Gate 1 exists for this reason, and for YouTube's "reused content" review.
- Agents don't give legal advice beyond pointing out these risks. For disputes, counter-notifications or high-value titles, suggest the user talk to a qualified lawyer.
