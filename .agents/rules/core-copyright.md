---
trigger: always_on
description: "Cutting rules for any video that uses third-party footage or audio: the 2-second ceiling."
---

# Copyright Core: Cutting Rules for Every Channel

**Who reads this:** every agent or editor cutting third-party footage or audio for any channel in this workspace.
**What it is:** the cross-channel minimum: how we cut so that YouTube Content ID is less likely to match the video or audio. Each niche's `COPYRIGHT_SAFETY.md` adds its own gates on top and may be stricter. A channel may relax only the *targets* in rules 2 and 3, and its `CHANNEL.md` must say so explicitly. Rules 1 and 4 apply everywhere. If two rules disagree, the stricter one wins.

## Cutting rules

1. **Hard ceiling (< 2 seconds continuous):** Never let any single uninterrupted source clip (video or original source audio) play for 2.0 seconds or longer. Cutting a shot into pieces doesn't reset the count: clips played in a row that move forward with less than 1.0 s of source between them count as one clip. Beyond that, there is no minimum skip between clips. **One exception, Ra Movie Recaps long-form only:** a picture clip the user has approved one by one may run longer (user decision, 2026-12-10). It is logged in the project's `approved_clips.json` with the reason and date. It never covers source audio. The added claim risk is untested.
2. **Target pace (~1.5-second cuts):** Aim for a ~1.5 s median clip (about 1.0–1.9 s each) across the entire video, so footage constantly advances and never lingers on one continuous source shot.
3. **Original dialogue (`orig`) clips:** Keep each original-audio clip strictly under 2.0 seconds (ideally 1.0–1.9 s punchy lines; split longer exchanges into separate lines), trimmed cleanly at natural sentence or silence boundaries (never mid-word).
4. **Automated enforcement:** the tools in `.agents/skills/edit-checks/scripts/` apply rule 1. `chatcut_check.py <projectId>` reads the ChatCut timeline, the editor of record, so it also covers every change made there by hand. `check.py` (`copyright_cut_safety`) runs on a `timeline.json`. Each fails if any clip has source or timeline duration `>= 2.0s` (`clip_ge_2s`; the limit is `MAX_CLIP_S`) or if consecutive forward clips from the same source with `< 1.0s` gap total `>= 2.0s` (`contiguous_run_ge_2s`). `chatcut_check.py --approved approved_clips.json` passes the long clips the user approved (rule 1), and no others. `REWIND?` lines are warnings for possible same-shot repeats; they are editorial and don't fail the check.
5. **Test the final cut before publishing:** run `chatcut_check.py` on the final ChatCut timeline, then upload the exact exported file as Private and wait for YouTube Studio's Checks to finish. Our checkers only see the timeline; Checks is the only real Content ID test, and the only test of anything done after export (for example After Effects captions on a Short). A timeline that passes can still be claimed: on Edge of Tomorrow (2026-12-04), Content ID matched two 1.87 s clips across a 1.05 s skip ([study](../../niches/movie-recaps/research/2026-12-04-eot-content-id-claim/findings.md), gitignored).
