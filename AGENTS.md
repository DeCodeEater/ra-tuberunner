# Project Rules

## Copyright-Safe Video Cutting Rules

All video compilations and movie/TV recaps in this workspace must follow these rules to avoid YouTube Content ID matches on both video and audio tracks:

1. **Hard ceiling (< 5 seconds continuous):** Never let any single uninterrupted source clip (video or original movie audio) play for 5.0 seconds or longer.
2. **Mandatory middle trim (>= 1 second gap):** If you want to use a scene longer than ~4.5 seconds (for example, a 7-second scene), you must trim at least 1.0 second out between the two kept ends so no unbroken segment reaches 5.0 seconds (`next.in - prev.out >= 1.0s` when `prev.source == next.source` and they advance forward).
3. **Recommended compilation setup (~2-second cuts):** Aim for ~2-second cuts (~1.5s to 2.5s per clip) across the entire video so footage constantly advances and never lingers on one continuous source shot.
4. **Original dialogue (`orig`) clips:** Keep each original-audio movie clip strictly under 5.0 seconds (ideally 2.0-4.5s punchy lines), trimmed cleanly at natural sentence or silence boundaries (never mid-word), with at least 1.0 second skipped in source footage between consecutive kept lines from the same scene.
5. **Automated enforcement:** `check.py` includes `copyright_cut_safety`, which fails if any clip has source or timeline duration `>= 5.0s` or if consecutive forward clips from the same source with `< 1.0s` gap total `>= 5.0s`.
