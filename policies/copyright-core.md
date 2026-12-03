# Copyright Core: Cutting Rules for Every Channel

**Who reads this:** every agent or editor cutting third-party footage or audio (film/TV clips, news or broadcast footage, other creators' video) for any channel in this workspace.
**What it is:** the cross-channel minimum. It covers how YouTube Content ID matches video and audio, and how we cut so that no match can form. Each channel's `COPYRIGHT_SAFETY.md` adds its own gates on top. A channel's rules may be stricter. A channel may relax only the *targets* in rules 3 and 4, and its `CHANNEL.md` must say so explicitly. Rules 1, 2 and 5 apply everywhere. If two rules disagree, the stricter one wins.

## Cutting rules

These rules keep YouTube Content ID from matching either the video or the audio track:

1. **Hard ceiling (< 5 seconds continuous):** Never let any single uninterrupted source clip (video or original source audio) play for 5.0 seconds or longer.
2. **Mandatory middle trim (>= 1 second gap):** If you want to use a scene longer than ~4.5 seconds (for example, a 7-second scene), you must trim at least 1.0 second out between the two kept ends so no unbroken segment reaches 5.0 seconds (`next.in - prev.out >= 1.0s` when `prev.source == next.source` and they advance forward).
3. **Recommended compilation setup (~2-second cuts):** Aim for ~2-second cuts (~1.5s to 2.5s per clip) across the entire video so footage constantly advances and never lingers on one continuous source shot.
4. **Original dialogue (`orig`) clips:** Keep each original-audio clip strictly under 5.0 seconds (ideally 2.0-4.5s punchy lines), trimmed cleanly at natural sentence or silence boundaries (never mid-word), with at least 1.0 second skipped in source footage between consecutive kept lines from the same scene.
5. **Automated enforcement:** `check.py` (in `.agents/skills/video-editor/scripts/`) includes `copyright_cut_safety`, which fails if any clip has source or timeline duration `>= 5.0s` or if consecutive forward clips from the same source with `< 1.0s` gap total `>= 5.0s`.
