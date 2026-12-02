# Project Rules

## MANDATORY: Copyright Safety Rulebook

[COPYRIGHT_SAFETY.md](COPYRIGHT_SAFETY.md) is the full copyright rulebook for every movie/TV recap, compilation, and recap script in this workspace. Agents must:

1. **Read it in full** at the start of any recap project or recap script task (including Yandou shorts and long-form scripts).
2. **Run the matching gate checklist** at each phase and log the result (`## Copyright Gate N`, each item PASS / FAIL / N/A) in the project's `EDIT_PLAN.md` (or `SCRIPT_NOTES.md` for script-only work):
   - Gate 0: project selection (release window, studio risk tier, trailer inventory)
   - Gate 1: **script writing**, during drafting and on the final read-through
   - Gate 2: edit plan / timeline, before render
   - Gate 3: audio, before final render
   - Gate 4: post-render QC, after `render.py` + `check.py`
   - Gate 5: test upload and claim handling
3. **Treat any FAIL as blocking** until it is fixed or the user explicitly accepts the risk (record that acceptance in the gate log).

The cutting rules below are the automated core of that rulebook. If the two disagree, the stricter rule wins.

## Brand Style (long-form recaps and thumbnails)

For any long-form 16:9 recap edit, packaging, or thumbnail, read [BRAND_STYLE.md](BRAND_STYLE.md) and use the `movie-recaps-visual-style` skill (`.agents/skills/movie-recaps-visual-style/SKILL.md`) for editing and thumbnail craft. Titles use `movie-recaps-title-style`. The Next Prime Recap thumbnail guide is retired; don't recreate it. Precedence: copyright rules > BRAND_STYLE.md > skill.

## Copyright-Safe Video Cutting Rules

All video compilations and movie/TV recaps in this workspace must follow these rules to avoid YouTube Content ID matches on both video and audio tracks:

1. **Hard ceiling (< 5 seconds continuous):** Never let any single uninterrupted source clip (video or original movie audio) play for 5.0 seconds or longer.
2. **Mandatory middle trim (>= 1 second gap):** If you want to use a scene longer than ~4.5 seconds (for example, a 7-second scene), you must trim at least 1.0 second out between the two kept ends so no unbroken segment reaches 5.0 seconds (`next.in - prev.out >= 1.0s` when `prev.source == next.source` and they advance forward).
3. **Recommended compilation setup (~2-second cuts):** Aim for ~2-second cuts (~1.5s to 2.5s per clip) across the entire video so footage constantly advances and never lingers on one continuous source shot.
4. **Original dialogue (`orig`) clips:** Keep each original-audio movie clip strictly under 5.0 seconds (ideally 2.0-4.5s punchy lines), trimmed cleanly at natural sentence or silence boundaries (never mid-word), with at least 1.0 second skipped in source footage between consecutive kept lines from the same scene.
5. **Automated enforcement:** `check.py` includes `copyright_cut_safety`, which fails if any clip has source or timeline duration `>= 5.0s` or if consecutive forward clips from the same source with `< 1.0s` gap total `>= 5.0s`.
