# Shorts Scripts: Yandou Stories (烟斗侃故事)

> Part of the `movie-recaps-shorts` playbook. Precedence: copyright rules (the 2-second rule applies to Shorts) > the channel's brand file (Ra: `brand/short-form.md`) > this file.

A style blueprint reverse-engineered from the 50 most-viewed Shorts on 烟斗侃故事 (https://www.youtube.com/@Yandou-stories/shorts), ranging from 171K to 13.4M views. Source transcripts: `niches/movie-recaps/research/scripts/yandou-stories-top-50.txt` in the Ra Tuberunner project (gitignored; if missing, regenerate it with `uv run python tools/research/fetch_competitor_scripts.py`).

Use it to reproduce the *structure, pacing, and voice* of the channel. Never copy the competitor's sentences. Every script must be original wording about the chosen film or story.

> **Copyright Gate 1 applies.** Every script written with this skill must also pass Gate 1 of `niches/movie-recaps/COPYRIGHT_SAFETY.md`. Add at least one commentary or analysis beat (an opinion, a "why it works" point, or a plot-hole observation) to the narration so the script is not a pure plot retelling. Keep each of the 1–4 original-audio lines short, about 1–2 s (Yandou-style; Ra decision 2026-12-03, rulebook Section 0), and always under 2.0 s.

> Caveat: the source text is YouTube auto-captions, so punctuation and some words are machine-generated. Sentence-length numbers below are approximate; word counts and durations are reliable.

---

## 1. The format at a glance

| Property | Competitor pattern | Target for new scripts |
|---|---|---|
| Content | Narrated recap of one act / one set piece of a fantasy, sci-fi, superhero, or mythology film, played over the footage | Same |
| Duration | 61s to 180s, median 139s | 100s to 180s (60 to 90s for a single gag or single power reveal) |
| Word count | 194 to 645, median ~490 | Duration in seconds x 3.5 (e.g. 140s = ~490 words) |
| Narration pace | ~210 words/minute (range 167 to 236) | Write for fast, flat, energetic TTS or voiceover |
| Sentence length | ~13 words average, mostly simple subject-verb-object | 8 to 18 words, never more than 25 |
| Tense | Past tense in ~4 of 5 scripts; present tense for pure action set pieces | Past by default; present for nonstop action |
| Point of view | Third-person omniscient narrator. 2 of 50 are first-person character monologues ("I am Arishem...", "I was a marshal...") | Third person by default; first person as an occasional variant |
| Movie title | Never said. Only 1 of 50 has a call to action ("the movie is called...") | Do not name the film in narration; put it in the description if wanted |
| Original movie audio | 1 to 4 short original lines kept per script (taunts, one-liners, reveals) | Mark 1 to 4 clip moments |
| Paragraphing | One continuous breathless block | One block; a line break only where a clip plays |

---

## 2. The core engine: "But"

The single strongest fingerprint of this channel is relentless reversal. "But" appears 229 times across 50 scripts (about 4.6 per script, roughly every third sentence), backed by "however", "yet", "unexpectedly", "just then".

Every beat follows the same micro-loop:

```
ACTION     -> a character does something decisive
REVERSAL   -> "But ..." something goes wrong or something bigger appears
REACTION   -> a fast response, often "immediately" / "without hesitation"
ESCALATION -> the stakes climb one rung, then the loop repeats
```

Example of the loop in their voice (paraphrased pattern, not a quote):
> He swung with everything he had and split the creature in half. But it didn't die. It pulled itself back together. Before he could react, it grabbed him by the throat.

Rule: no more than 3 consecutive sentences without a reversal, a new threat, a reveal, or a reaction beat.

---

## 3. Beat map (structure of every script)

Timings are percentages of runtime.

| Beat | Share | What happens | Typical wording |
|---|---|---|---|
| 1. Hook | 0 to 5% (first 1 to 2 sentences) | Open on the most visually extreme or strangest moment of the segment, in progress. No setup, no greeting. | see section 4 |
| 2. Rule / stakes | 5 to 15% | State the power, curse, law, or contest in one plain sentence so the viewer knows the game. | "Anything it touches freezes instantly." / "Whoever gives up first loses." / "Only the true king could pull the sword from the stone." |
| 3. Escalation ladder | 15 to 55% | 3 to 6 rounds of the But-loop. Each round raises danger, scale, or emotional cost. Insert crowd-reaction beats. | "Just then...", "At that moment...", "Before he could react..." |
| 4. Reveal | 40 to 65% | Drop the backstory or hidden truth as a twist, not as chronology. This is where context lives. | "It turned out...", "The truth is...", "What he didn't know was...", "Only then did he realize..." |
| 5. Climax push | 65 to 95% | Biggest action, sacrifice, betrayal, or transformation. Shortest sentences of the script. | "In an instant...", "The next second...", "At this critical moment..." |
| 6. Exit | last 1 to 2 sentences | End on an open loop (default), a sting, or a short resolution. | see section 9 |

The script almost never starts at the beginning of the film. It starts at a peak, then back-fills origin through the Reveal beat, then returns to the present and escalates.

**Keep the Reveal short and end it on a live hook.** [measured, n=1: Ra John Carter Short, 2:57, 253K views in the first 21 h, checked in YouTube Studio 2026-12-06] The video's one sharp mid-video drop came during its 12 s backstory reveal (the Arizona cave and the medallion, 1:05–1:13): retention fell from 74.1% to 67.8%, about 4x the rate across the rest of the curve. Viewers came back at the line that tied the backstory to a threat in the present ("...completely unaware that a green hand had just picked it up"). So:

- Keep the Reveal to about 2 sentences (~6 s).
- Show footage from the main setting during it where you can, not long stretches of the backstory location.
- Make its last sentence a present threat or open loop that pulls the story back to the main action.

The narration and the footage both changed at that moment, so the cause isn't isolated yet. Re-check this against the next Shorts' retention curves.

---

## 4. Hook formulas

Observed openers across the 50 scripts, ordered by how often they appear. Pick one, and make sentence 1 carry an unusual noun + an extreme verb + an immediate consequence.

1. **Mid-action extreme** (most common). Drop straight into violence, magic, or danger already happening.
   Pattern: `[Character] [does something impossible/brutal], and [instant shocking result].`
   Corpus examples: "The king plunged his hand into the rebel's chest, then brutally ripped out the man's soul." / "John raises his hand and the iron bars of the cell melt instantly."

2. **"This ..." pointer** (~11 of 50). Point at the person or thing on screen, then attach a superlative or a strange fact.
   Pattern: `This [man/boy/woman/creature/weapon] [superlative or bizarre fact].`
   Corpus examples: "This man had the most extreme form of violence in his bones..." / "This was the craziest weaponsmith in history." / "This isn't an Egyptian pharaoh. He's Apocalypse..."

3. **Strange discovery**. Someone finds or notices something that should not exist.
   Pattern: `[Someone] [found/noticed] [impossible object or symptom]. [It does something].`
   Corpus examples: "This boy found a human-shaped lump of gold in a puddle..." / "A man suddenly realizes his hands are burning non-stop and even ice water can't cool them down."

4. **Identity superlative**. Define a character by an extreme title.
   Pattern: `He's known as [title], yet [contradiction].` / `[Name] was the strongest [X] in [world].`
   Corpus example: "He's known as the fastest man in the world, yet he accidentally slammed into a woman..."

5. **Question hook** (rare). `What [terrifying thing] was hidden behind [X] that [extreme reaction]?`

6. **First-person declaration** (rare variant). The villain or hero introduces themselves.
   Pattern: `I am [name], [title]. And my duty is [ominous purpose].`

Hook checks:
- Is something already happening in the first 5 words?
- Would the sentence make sense as a caption over the first frame?
- Does it create a question the viewer needs answered?

---

## 5. Transition toolkit

These connectors are the rhythm of the channel. Rotate them; never use the same one twice in a row.

| Function | Phrases (counts across 50 scripts where measured) |
|---|---|
| Reversal | But (229), However (17), Yet (23), Unexpectedly (9), But just then, But right at that moment |
| Interruption / time pressure | Just then (14), Just as X was about to Y (19), Just when he thought..., Right then, At that moment (19), At this critical moment |
| Speed | Suddenly (56), Immediately (56), Instantly (31), In an instant (10), The next second (8), The next moment, Without hesitation (7), Before X could react (14) |
| Parallel action | Meanwhile (10), At the same time (7), Yet even more thrilling was what was happening [elsewhere] |
| Reveal | It turned out / Turns out (16), The truth (13), What he didn't know was..., Only then did he realize..., As it turns out |
| Forced choice | He had no choice (9+), Left with no choice, With no other options left, for one reason only |
| Reaction | Seeing this (7), Witnessing this, Everyone was stunned, Under everyone's terrified gaze, This scene left everyone speechless |
| Time jump | 20 years passed., Time flies. 30 years later..., After 5 days and nights on foot... |
| Payoff | Finally (46), From that moment on, In the end |

---

## 6. Language rules

- **Plain words, extreme verbs.** Vocabulary is simple; verbs do the work: slams, rips, crushes, tears, hurls, erupts, plunges, snatches, lunges.
- **Intensifiers are part of the voice.** completely (46), finally (46), suddenly, instantly, immediately. Use them, but not two in the same sentence.
- **Hyperbolic but specific numbers.** "dozens of tons", "hundreds of meters", "over 100 m long", "a diameter of 4,000 km", "3 days and 3 nights", "300 vs. 300,000". Specific numbers sell scale.
- **Casual idioms sprinkled in** for energy: "sweating bullets", "I was on the menu", "getting wrecked", "a lab rat willingly walking right in", "like meat on a skewer".
- **State motives plainly.** The narrator tells you what characters want and why in one clause: "because he knew this was the price of getting stronger", "for one reason only, to become a vampire".
- **Brief narrator verdicts.** One or two evaluative asides per script: "Clearly...", "Black Noir's move was surely suicidal.", "This proved just how extraordinary he was.", "You can only imagine the despair."
- **Dramatic irony / foreshadowing lines** to keep viewers watching: "No one knew that this single kick would ignite the most brutal war in history.", "completely unaware that danger was closing in", "an action that would bring unprecedented disaster", "But this was only the beginning."
- **Chain actions with "and" / "then"** to keep velocity: "He drops from above and smashes it."
- **No filler.** No "hey guys", no "in this video", no "let's dive in", no explaining that it is a movie, no subscribe requests mid-script.

---

## 7. Characters

- Introduce by role first, name second: "the man" / "the boy" / "this woman", then the name once the hook lands.
- Iconic characters keep their real names (Percy, Thor, Smaug, Homelander, Arthur, Wolverine).
- Lesser-known characters are often given simple English names: Jack, John, Mike, Lisa, Maya. This keeps narration easy to follow and fast to say.
- Maximum 3 to 4 named characters per script. Everyone else is "the soldiers", "the king", "the crowd", "the bullies".
- Give the protagonist a clear emotional state at key turns: devastated, furious, overcome with guilt, eyes burning with greed.
- Recurring archetypes that perform: the underestimated nobody who reveals hidden power, the chosen one, one man vs. an army, the betrayed hero, the greedy who are punished, the monster no weapon can stop, the arrogant villain humbled.

---

## 8. Original movie clips

- Keep 1 to 4 short lines of real dialogue from the film at peaks: a villain taunt, a one-liner joke, a reveal line, a battle cry. Each line is about **1–2 s** (always under 2.0 s), trimmed at a clean word or silence boundary.
- The narration sets up the line, the clip lands it, and the narration resumes instantly without repeating it.
- Comedic clips are used as release valves in tense scripts (e.g. a one-liner after a big action beat).
- Mark them in the script as `[CLIP: "exact line"]` on its own line.

---

## 9. Endings

Observed distribution across the 50 scripts (approximate, by reading):

| Ending type | Share | Pattern |
|---|---|---|
| Open loop / cliffhanger (default) | ~50% | Cut at the highest-tension moment, sometimes mid-sentence. "But just then," / "everyone was left stunned by the overwhelming presence that emerged." / "But there's a problem: his father can't swim." |
| Sting / twist | ~20% | A one-line dark, ironic, or comedic twist. "Instead, Lisa impaled the cat with her tail... It was too late." / "...before the fuel gauge went completely empty." |
| Short resolution | ~30% | Wrap in 1 to 2 sentences, often with a power payoff or a moral. "From that moment on, he swore he would never let greed rule him again." |

Rules:
- Never summarize or recap at the end.
- Never add a "follow for part 2" line unless the user asks for a CTA.
- The final sentence should either raise a new question or deliver a punch. Never a soft fade.

---

## 10. Story and segment selection

- Pick films with strong visual spectacle and a clear power, curse, or rule: fantasy, mythology, superhero, sci-fi invasion, monster, post-apocalyptic, historical war epics.
- Pick the segment, not the whole film: one act, one battle, one power awakening, one betrayal. A 2 to 3 minute Short covers roughly one act.
- The best segments contain: an impossible event in the first seconds, a rule that can be stated in one line, a reversal, a hidden truth, and a moment of overwhelming scale.
- Franchises that the channel returns to repeatedly: Percy Jackson, The Hobbit (Smaug), Ghost Rider, The Boys, X-Men, Marvel, King Arthur, Men in Black, Gods of Egypt, 300. Popular IP with built-in fandom is a proven lane.

---

## 11. Title formulas

> Quick formulas from the script corpus. To write and score titles, follow the workflow, rubric and output format in [titles.md](titles.md) §10. Corrected 2026-12-03 per [titles.md](titles.md) §9.

A Shorts title is a **movie-poster tagline**, not a plot summary:

- **Beats:** mostly **one beat** (~70% of the mature era), two beats ~28%, three-beat staccato rare.
- **Length:** **5–8 words, 26–45 characters** (hard cap 55; 46–55 only for two-beat splits). Never 4 words or fewer.
- **Format:** Title Case. No `?`, `!`, `:`. Lowercase `vs.` with its period. **Trailing period:** none on one-beat titles; keep periods on two-beat or sentence-case titles.
- **No film title, no franchise or character names** (0 of 18 viral hits use them). Frame by role or archetype.
- **Zero hashtags** in the title or description (Yandou dropped them on 2026-10-21 with no loss of reach). The old `#movie #film #movieclips #shorts #4k` tail is opt-in only, if the user asks.
- **The film is named in the description instead:** `Official Title (Year)` on line 1, then 2–4 plain sentences (see [description-tags.md](description-tags.md)).

| Formula | Corpus examples |
|---|---|
| `One [X] vs. [Overwhelming Y].` | One Man vs. a King's Army. / One Kid vs. the Entire Pantheon. / 300 Men vs. 300,000. No Retreat. |
| `[They] [Messed With / Woke / Betrayed] the Wrong [X].` | They Messed With the Wrong Robot. / They Woke the Wrong Dragon. / The King Betrayed the Wrong Hero. |
| `Never [Touch / Trust] [X].` | Never Touch the Golden Bow in the Desert. / Never trust strangers in the wasteland. |
| `He Was a Nobody. Then He [Y].` | He Was a Nobody. Then He Pulled Excalibur. / He Wasn't a Nobody After All |
| `[Statement]. [Twist].` | The Sword Chose Him. The World Wants Him Dead. / He Gave Them Everything. They Wanted Him Gone. |
| `[Three fragments].` | Instant Freeze. Instant Regeneration. No Escape. / Human. Amphibian. Airborne. She's all three. |
| `The [Thing] [Ominous verb].` | The Dragon Has Awakened. / A Ship Bigger Than the Moon Is Coming. |

Run the [titles.md](titles.md) §10 workflow: 5 candidates, one per archetype, each scored on its 10-point rubric (ship only at 8/10 or above).

---

## 12. Workflow (follow every time)

1. **Confirm inputs.** Film or story, which segment/scene, target duration (default 140s), tense and POV if the user has a preference. If the segment is not given, propose 2 to 3 candidate segments with a one-line hook each and let the user pick.
2. **Find the hook frame.** Identify the single most extreme or strange moment of the segment. That becomes sentence 1.
3. **Write the one-line rule.** The power, curse, contest, or stakes in plain words.
4. **Outline the beat ladder.** List 4 to 7 escalation beats, mark where the Reveal lands, mark the climax, choose the exit type.
5. **Pick clip moments.** 1 to 4 real lines from the film, placed at peaks.
6. **Draft** in one continuous block using the transition toolkit and language rules.
7. **Fit to length.** Word count target = seconds x 3.5. Cut setup before cutting action.
8. **Run the self-check** (section 14) and fix anything that fails.
9. **Deliver** in the output format below.

---

## 13. Output format

```
TITLES (titles.md §10: top pick + the other 4 candidates, each with words/chars, archetype, score)
1. ...
2. ...
3. ...
4. ...
5. ...

HOOK (first sentence, for the thumbnail/caption frame)
...

SCRIPT  (~N words, ~N seconds at 210 wpm)
[narration paragraph...]
[CLIP: "..."]
[narration continues...]

BEAT MAP
Hook | Rule | Escalation x N | Reveal | Climax | Exit type

DESCRIPTION
<Official Title> (<Year>)
<2-4 plain sentences about the segment. No hashtags, links or CTAs.>
```

---

## 14. Self-check checklist

- [ ] Sentence 1 is mid-action or a "This..." pointer with a superlative or impossible fact. No setup, no greeting.
- [ ] The rule/stakes are stated in one plain sentence within the first 15%.
- [ ] A reversal ("But", "However", "Just then", a new threat) appears at least every 3 sentences.
- [ ] There is a Reveal beat ("It turned out" / "What he didn't know") between 40% and 65%, about 2 sentences, ending on a present threat or open loop (section 3).
- [ ] Average sentence is roughly 13 words; none exceed 25.
- [ ] At least 2 crowd/character reaction beats ("Everyone was stunned").
- [ ] At least 1 foreshadowing or dramatic-irony line.
- [ ] At least 1 specific, large number for scale.
- [ ] 1 to 4 `[CLIP]` markers.
- [ ] No more than 4 named characters; minor ones are referred to by role.
- [ ] The film title is not spoken in the narration.
- [ ] The ending is a cliffhanger, a sting, or a 1 to 2 sentence resolution. No recap, no fade-out.
- [ ] Word count is within 10% of duration x 3.5.
- [ ] No sentence is copied from the competitor transcripts.
- [ ] No emoji, no filler phrases, no mid-script calls to action.

---

## 15. Common mistakes to avoid

- Starting with background ("In a world where...", "Long ago...") instead of the peak moment. Backstory belongs in the Reveal beat.
- Telling the whole movie. One act is enough; leave the rest as an open loop.
- Long descriptive sentences or literary prose. This voice is fast, blunt, and spoken.
- Stacking adjectives. Use one strong verb instead.
- Letting tension plateau for more than 3 sentences.
- Explaining jokes or repeating what a clip just said.
- Ending with a moral lecture longer than one sentence.
