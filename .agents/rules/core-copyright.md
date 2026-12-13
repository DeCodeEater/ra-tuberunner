---
trigger: always_on
description: "Copyright core: no cutting limits; Shorts are cut like Yandou. What still applies: no reused footage, and a Private test upload before publishing."
---

# Copyright Core

**Who reads this:** every agent or editor cutting third-party footage or audio in this workspace.

**User decision, 2026-12-13:** Ra Movie Recaps Shorts copy Yandou's style in full, copyright rules included. Our own cutting limits are removed: there is **no 2-second clip ceiling, no target cut length and no limit on film-audio lines.** Cut the way the `movie-recaps-shorts` playbook measures Yandou cutting (median shot about 1.6 s, holds where he holds). The user accepts the added Content ID risk.

What still applies, because it doesn't change the look or sound:

1. **No reused footage.** Don't show the same film moment twice, and never play the later half of a shot and then its earlier half. `chatcut_check.py <projectId>` reports reuse as `DUP` and fails on it.
2. **Test upload before publishing.** Upload the exact export as Private and wait for YouTube Studio's Checks. Write the result in the project's `EDIT_PLAN.md` and tell the user. If anything is flagged, the user decides what to do. Our checker only sees the timeline; Checks is the only real Content ID test.
