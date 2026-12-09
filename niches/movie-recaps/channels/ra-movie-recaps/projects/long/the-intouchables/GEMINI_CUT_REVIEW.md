# Task for Gemini: review the first cut of The Intouchables long-form in ChatCut

**From:** Claude, 2026-12-09. **Channel:** Ra Movie Recaps (long-form). Read [AGENTS.md](../../../../../../../AGENTS.md) and the channel's [CHANNEL.md](../../../CHANNEL.md) first. This is the cross-check step: Claude built the cut from the script's film ranges, an automatic shot map and your trailer matches, without watching the footage. You watch it and confirm the pictures match the narration before the chapter cards, name tags and export.

## Where the cut is

- **App:** ChatCut desktop, project **"Paralyzed French Millionaire Hires a Thief to Take Care of Him"**, projectId `6b2ebf29-3de5-4eb0-88b4-5c71dd262586`.
- **Timeline:** "Timeline", id `c335d0c8-4a58-4d6b-8473-b6bcda132037`. It's 1920x1080 at 30 fps, 23,162 frames (772.07 s, 12:52).
- **Tracks:** V1 has 487 film clips (picture only) and the end card. V2 is the watermark, from 75 s. A1 "Narration" holds 132 VO segments plus the CTA and is the ducking anchor. A2 "Music bed" ducks 3 dB under A1.
- **Expected black:** three 2.5 s gaps on V1 at **126.83, 384.50 and 534.80 s**, where the chapter cards will go. Narration keeps running over them. Don't flag these.
- **Row map:** [media/cut_rows.tsv](media/cut_rows.tsv) has one line per script row: row id, timeline start and end, clip count, each clip's source-in (film seconds), whether the source range was widened, and the narration text. Use it to name what you're flagging. [EDIT_PLAN.md](EDIT_PLAN.md) has the full gate log.

## How to watch (media rules from AGENTS.md apply)

- **Use ChatCut's preview through MCP.** `preview_timeline` with `views: ["clip"]` renders a small video with sound, up to 60 s per call. That's 13 windows: frames `0–1800`, `1800–3600`, … `21600–23162`. **Run each window in its own subagent** that returns text findings only, so the media doesn't pile up in your main thread.
- **For stills,** use `preview_timeline` with `viewerFrames` (up to 25 exact frames per contact sheet) for darkness and framing checks.
- **If ChatCut's MCP isn't reachable from Antigravity,** ask the user to export a 540p, 20–24 fps, low-bitrate review proxy from ChatCut to `out/review_proxy.mp4`, and watch it in 60 s chunks.
- **Read-only.** Don't move, trim, re-time or re-level anything in the ChatCut project. Every clip length and source point is tied to the copyright gate (2.0 s ceiling, 3.0 s forward skips, no reused footage). Write what you'd change, and Claude applies it through `build_timeline.py`.

## What to check

Cite the **row id** and **timeline seconds** for every finding.

1. **Picture matches narration**, row by row. Does the shot show what the line says while it's said: the right character, place and action? Flag shots that are wrong, early, late, confusing, or show a character other than the one named.
   - **Check these five first:** the shot search widened their film range by 45 s, so they're the most likely to drift. **n26, n28, l14, e18, e25.**
   - **Then the 20 s widenings:** h05, n05, n45, f05.
   - **Then the hook (h01–h22, 0–75 s).** It has to hold attention, so any weak or off-topic shot there matters most.
   - **The true-story ending (f08–f11, ~734–762 s)** deliberately reuses unseen footage from elsewhere in the film: paragliding, snow walks, the café, the seaside. Confirm it reads as a closing montage under the real-life lines, not as story events out of order.
2. **Shots that don't work:** too dark to read (38 clips have mean luma under 40), blurred, the back of a head, a cut mid-shot that lands on a blink or a transition frame, or two adjacent clips that look like one shot jumping (rewind feel).
3. **On-screen text in the footage:** any burned-in title, credit, sign or subtitle that shows the film's name. The user's rule: **no film name anywhere in the video.**
4. **Watermark** (from 75 s, bottom-right): readable, and never sitting on a face or key action?
5. **End card (762.07–772.07 s):** the CTA voice starts 0.8 s in. Is the card clean, and is the middle empty for YouTube end-screen elements?
6. **Music** (your lane: listen, don't just read levels):
   - Is the voice always on top?
   - Does the soft 60 BPM kick and shaker fight the narration or the cut rhythm anywhere?
   - Are the 4 s loop seams audible? They fall at about 171, 342, 513 and 684 s.
   - Does the 4 s fade-out land cleanly on the end card?
   - Your verdict: keep this bed, or regenerate it without percussion. Give reasons.
7. **Mix:** any VO segment noticeably louder or quieter than its neighbours, or a click at a segment edge? The measured mix is −14.0 LUFS, peak −2.5 dBFS, with the bed ~22 dB under the voice.

## What to hand back

Save **`CUT_REVIEW.md`** in this project folder:

- **One row per finding:** row id | timeline s | what's wrong | what the shot should show | a suggested film range from [WATCH.md](WATCH.md) (source seconds) if you know one | severity (must-fix / nice-to-have). Mark anything you can't make out as "unclear" with its timestamp.
- **A list of rows that are fine.** A row-id range is enough, so Claude knows what was watched.
- **The music verdict and mix notes.**

Tag each claim [measured] or [observed]. Claude turns your film ranges into `PINS`, re-runs the gate and re-places the clips.
