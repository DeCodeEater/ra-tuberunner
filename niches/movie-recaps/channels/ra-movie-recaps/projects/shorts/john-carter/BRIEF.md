# Project Brief: John Carter (2012), Short

**Status: FINISHED (2026-12-04).** Marked finished by the user. Final polish was done in CapCut, so later edits outside this repo are not covered by `check.py`.

## 1. Scope

- **Channel / format:** Ra Movie Recaps, Short (Yandou style). Spec: `movie-recaps-shorts` playbook + [brand/short-form.md](../../../brand/short-form.md).
- **Canvas:** 1:1 square 1080x1080, 30 fps.
- **Target runtime:** ~140 s (playbook default) unless the chosen segment needs less.
- **Segment:** to be chosen (see the candidates proposed in chat on 2026-12-03).
- **Working title / description:** written after the script (playbook workflow step 3).

## 2. Source

- **`s1`:** `C:\Users\idris\Videos\John Carter (2012) 1080p Bluray x264 1.70GB.mkv`
- **Duration:** 7921.7 s (2h 12m 02s).
- **Video:** h264, 1920x800 (~2.40:1, no letterbox bars in the stream), 23.976 fps. Square crops are 800x800 taken from the frame and scaled up to 1080.
- **Audio:** one AAC track, language untagged.
- **Subtitles:** none embedded. Transcribe locally when picking film-audio lines.

## 3. Copyright Gate 0

| Item | Result | Notes |
|---|---|---|
| G0.1 Release window | PASS | US theatrical release 2012-03-09; home video 2012-06-05. Over 14 years old. |
| G0.2 Studio risk tier | FAIL, **risk accepted by user** | Walt Disney Pictures, which is **Extreme** tier. On 2026-12-03 the user was told about the tier and replied "skip gate zero". The user accepts the risk of Disney claims, blocks or manual escalation. |
| G0.3 Trailer inventory | N/A (**skipped by user**, 2026-12-03) | No trailer inventory, so G1.7 and G2.6 can't be checked against one. Log them as "not checkable (G0.3 skipped)". |

Because of the Extreme tier, **G5.1 (test upload to a separate channel first) is required**, not optional, before this goes on the main channel.
