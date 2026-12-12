# Shorts tests

One row per Short: the one thing it did differently, what would count as a win, and what happened. The steps live in [CHANNEL.md](../../../../.agents/rules/ra-movie-recaps-channel.md) ("New Short", steps 4 and 14): name the test in the project's `BRIEF.md`, judge it at the top of its `POSTMORTEM.md`, then fill in its row here. A playbook rule changes only after a test wins, and only when the user approves it.

| # | Short | Test | Win if | Result | What changed after |
|---|---|---|---|---|---|
| 1 | Next Short (film not picked yet) | Beat 2 shown through action, no lore before 0:21 | 8→15 s loss ≤10 pts and ≥85% at 21 s | Pending | |

## 1. Beat 2 shown through action (set up 2026-12-12)

**Why.** Every Short we've made holds about 100% at 8 s, then splits. From 8 s to 15 s, John Carter lost 7.8 points, Gods of Egypt 18.7 and The Thing 29.3. 8 of our 9 Shorts lost 15 points or more there, and only John Carter, whose rule played over the action it described, didn't. Evidence: [the research report](../../../../reports/Shorts%20retention%20problems%20and%20next%20test.md).

**Change only this.** From about 0:03 to 0:21:

- State the world's rule in one sentence of about 12 words or fewer, over a shot where the character is doing it.
- Keep every clip from 0:05 to 0:21 on the hook's scene, or on the action that follows straight from it.
- No origin, mechanism, history or "in this world" lore before 0:21. What the viewer must know moves to the Reveal, capped at about two sentences (about 6 s).

**Hold constant.** Same as John Carter: the hook formula on a bright first frame; runtime 140–180 s; the same voice and pace; a Google Flow bed 12–14 dB under the voice; the brand captions; 1080×1080; the brand look; every film clip under 2.0 s; a title from the scored candidates; an upload between 00:00 and 08:00 UTC. No loop ending yet: that is a later test. Don't delete and re-upload.

**Best films for it.** A film whose rule can be shown in one shot, in daylight, that no big channel posted in the last 2–4 weeks. Candidates from the report: A Quiet Place, Stargate, Knowing, Divergent.

**If Studio offers "test video versions" for Shorts,** upload two cuts that differ only in Beat 2. That removes the film as a cause.

**Measure** (Studio, not the public view count):

- Stayed to watch must stay at **82% or more**. If it drops lower, the hook changed too and the test is unclear.
- Retention at **8 s, 15 s and 21 s**, and the first second the curve goes under 70%.
- Average % viewed.
- Engaged views and Shorts-feed impressions at day 3 and day 7.

**When.** A first look at 6 h. The retention call at **72 h**, once the Short has 500 engaged views or more. Reach at **day 7**. Under 500 engaged views by day 7 means inconclusive.

| Result | 8→15 s loss | At 21 s | Next |
|---|---|---|---|
| **Win** | ≤10 pts | ≥85% | Use the same Beat 2 on the next two Shorts. If 2 of 3 lose ≤12 pts, propose it as a playbook rule |
| Partial | 10–18 pts | 76–84% | Repeat once before deciding |
| **Fail** | ≥18.7 pts | ≤75% | Beat 2 isn't the main cause. Next, test footage brightness and readability at 0:05–0:21, or film choice |

Secondary: average % viewed of 68% or more (stretch 70%), and Shorts-feed impressions above 15K by day 7. Don't decide on reach alone.

## Waiting to be tested

- **Loop ending** (scripts.md §9, user decision 2026-12-12): after test 1.
