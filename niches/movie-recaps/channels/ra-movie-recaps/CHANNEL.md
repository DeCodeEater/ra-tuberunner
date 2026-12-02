# Channel: Ra Movie Recaps

**Who reads this:** every agent or editor working on a Ra Movie Recaps script, edit, thumbnail, title or upload.
**What it is:** this channel's entry point. It covers what the channel makes, where its files live, and which rules apply, in order. Read it in full before any Ra task.

**Niche:** [movie-recaps](../../NICHE.md). The niche's copyright rulebook and competitor research are shared with any other channel in it.
**Formats:** long-form 16:9 movie/TV recaps (fully narrated) and vertical Shorts (Yandou style).

## Folder map

| Path | What it holds |
|---|---|
| [../../COPYRIGHT_SAFETY.md](../../COPYRIGHT_SAFETY.md) | Niche level: the movie/TV copyright rulebook and its Gate 0–5 checklists |
| [brand/long-form.md](brand/long-form.md) | Long-form brand tokens: colors, fonts, watermark, chapter cards, end card, loudness |
| [brand/short-form.md](brand/short-form.md) | The Yandou visual and editing guide: the complete spec for Shorts |
| [brand/short-form-titles.md](brand/short-form-titles.md) | Yandou Shorts title research: the blueprint for a future `ra-shorts-title-style` skill |
| [brand/assets/](brand/assets/) | `watermark.png`, `end_card.png` |
| `projects/long/<film>/` | One folder per long-form recap (`BRIEF.md`, script, `EDIT_PLAN.md`, `timeline.json`; `media/` and `out/` are gitignored) |
| `projects/shorts/<film>/` | One folder per Short, same shape |
| `../../research/` | Niche level: competitor downloads from `tools/research/` (gitignored): `videos/`, `titles/`, `scripts/`, `thumbnails/` |

**Skills for this channel:** `ra-longform-visual-style` (long-form editing and thumbnails), `ra-longform-title-style` (titles), `ra-shorts-scriptwriter` (Shorts scripts). The shared skills are `video-recap` (building the edit), `video-reference` and `competitor-video-research`.

**Precedence:** [policies/copyright-core.md](../../../../policies/copyright-core.md) and [COPYRIGHT_SAFETY.md](../../COPYRIGHT_SAFETY.md) > brand files > skills. Shorts have specific exceptions, listed below.

## MANDATORY: Copyright Safety Rulebook

[COPYRIGHT_SAFETY.md](../../COPYRIGHT_SAFETY.md) is the full copyright rulebook for every movie/TV recap, compilation, and recap script on this channel. Agents must:

1. **Read it in full** at the start of any recap project or recap script task (including Yandou shorts and long-form scripts). For Shorts, read its "Shorts scope" section too: several editing and audio items are replaced by the Yandou guide (see "Shorts" below).
2. **Run the matching gate checklist** at each phase and log the result (`## Copyright Gate N`, each item PASS / FAIL / N/A) in the project's `EDIT_PLAN.md` (or `SCRIPT_NOTES.md` for script-only work):
   - Gate 0: project selection (release window, studio risk tier, trailer inventory)
   - Gate 1: **script writing**, during drafting and on the final read-through
   - Gate 2: edit plan / timeline, before render
   - Gate 3: audio, before final render
   - Gate 4: post-render QC, after `render.py` + `check.py`
   - Gate 5: test upload and claim handling
3. **Treat any FAIL as blocking** until it is fixed or the user explicitly accepts the risk (record that acceptance in the gate log).

The cutting rules in [policies/copyright-core.md](../../../../policies/copyright-core.md) are the automated core of that rulebook. If the two disagree, the stricter rule wins.

## Shorts (Yandou guide)

For Shorts, [brand/short-form.md](brand/short-form.md) (the Yandou visual and editing guide) is the complete editing, audio, caption, and thumbnail spec. Where it conflicts with [brand/long-form.md](brand/long-form.md) or the rulebook items listed under "Shorts scope" in COPYRIGHT_SAFETY.md, **the Yandou guide wins**. For example, short original film audio lines are allowed, and mix loudness follows the guide.

**The 5-second rule still applies to Shorts** (user decision, 2026-12-03). Cutting rules 1, 2, and 5 apply:

- Every clip is under 5.0 s.
- A forward jump within the same shot needs at least a 1.0 s source skip.
- `check.py` `copyright_cut_safety` must pass.

Where Yandou holds a shot for 5 s or longer, split it with a ≥ 1.0 s trim or a cutaway. Rulebook items the guide doesn't cover still apply (Gate 0, logos, no reused footage, licensed music, script gates).

**Cutting-rule targets relaxed for Shorts:** rule 3's ~2 s target is replaced by Yandou's distribution (median ~1.6 s), and rule 4 is relaxed to Yandou-style 1–2 s film lines, which must still be under 5.0 s.

## Long-form (brand style, editing, thumbnails)

For any long-form 16:9 recap edit, packaging, or thumbnail, read [brand/long-form.md](brand/long-form.md) and use the `ra-longform-visual-style` skill (`.agents/skills/ra-longform-visual-style/SKILL.md`) for editing and thumbnail craft. Titles use `ra-longform-title-style`. The Next Prime Recap thumbnail guide is retired; don't recreate it. Precedence: copyright rules > brand/long-form.md > skill.
