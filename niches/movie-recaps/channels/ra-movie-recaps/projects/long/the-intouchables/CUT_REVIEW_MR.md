# Cut review: Movie Recaps-style cut

The reviews of the Movie Recaps-style cut (EDIT_PLAN §5), and what Claude did with each finding. A fix goes into `ROW_PINS` in [build_timeline_mr.py](build_timeline_mr.py), so a rebuild keeps it, and is then placed in ChatCut.

## Segment 1 (0:00–2:07, h01–h22): ChatCut Claude, 2026-12-09

**Reviewer:** the Claude inside ChatCut, which can't see this repo. It judged one rendered frame per shot. **Its report:** `C:\Users\idris\OneDrive\Documents\ChatCut\segment-1-narration-sync-report.md`. **Claude's reply:** `segment-1-reply.md` in the same folder.

**Checked by Claude:** each finding was compared with the shot picks (`media/shot_picks.tsv`) and the cut list. The three that depend on what's on screen were checked against film frames: the lift at 1392.8–1413.0 s, the salon at 1200.9 s and the refusal at 1559.8–1562.5 s.

| Row | Finding | Verdict | Fix |
|---|---|---|---|
| h01 | Two Driss close-ups before h05 introduces him | Agreed | Waiting room, room décor, applicants, then the jeweled eggs (which set up h09). Driss is no longer in it. |
| h04 | Philippe never appears | Partly. He gets only the last 1.1 s, after three applicant shots. | Philippe's close-up opens the line, then two applicants, then Philippe and Magalie unsmiling (picks 28, 26, 27, 29). |
| h07 | Out of order; the flirting isn't shown | Agreed. The builder borrowed a shot from h06 so the line could open near h06 in film time, which put the line in reverse order (683 → 663 → 646 → 654 s). | Film order: Magalie asks, Driss names the bands, Philippe reacts, Driss flirts, Magalie reacts (picks 41, 42, 44, 47, 48). |
| h11–h12 | A bedroom is shown during h11 | Rejected. At 1:01.5 the frame is the covered-furniture salon on the tour (1200.9 s). The bedroom first appears in h12 at 65.3 s. | None |
| h13 | No signing visible | Accepted as is (the reviewer agrees) | None |
| h16 | The move-in isn't narrated | Accepted as is. The narration is final, and this is a reflective line over B-roll. | None |
| h18 | The lift without the strap isn't shown | Agreed. The clip at 1392.6 s is Driss looking around before the lift; the lift is at about 1409–1413 s (pick 119). | The lift at 1409.3 s opens the line for 2.0 s. The foot-cream clip is shortened to 1.3 s. |
| h21 | The kitchen comes before the refusal | Agreed. The refusal pick (134, 1559.2 s) was left unused. | Refusal, Philippe's reaction, the kitchen wide shot, then Driss arguing. |
| Note | "Ivan" for Yvonne | Not a problem. The speech-to-text misheard. Gemini's VO check passed "Yvonne" in h11 (VO_NOTES.md). | None |

**Effect:** five rows re-cut, with the same clip count and length per row, so no other row and no dissolve moved.
