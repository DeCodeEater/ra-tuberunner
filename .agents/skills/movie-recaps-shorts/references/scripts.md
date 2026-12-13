# Shorts Scripts: Yandou Stories (烟斗侃故事)

> Part of the `movie-recaps-shorts` playbook: Yandou's practice, measured. Ra copies it in full (user decision, 2026-12-13); the channel's brand file (Ra: `brand/short-form.md`) only adds what this can't decide.

A style blueprint reverse-engineered from the 50 most-viewed Shorts on 烟斗侃故事 (<https://www.youtube.com/@Yandou-stories/shorts>), ranging from 171K to 13.4M views. Source transcripts: `niches/movie-recaps/research/scripts/yandou-stories-top-50.txt` in the Ra Tuberunner project (gitignored; if missing, regenerate it with `uv run python tools/research/fetch_competitor_scripts.py`).

Use it to reproduce the _structure, pacing, and voice_ of the channel. Never copy the competitor's sentences. Every script must be original wording about the chosen film or story.

> **Copyright Gate 1 applies.** Every script must pass Gate 1 of `.agents/rules/movie-recaps-copyright.md` (G1.1, G1.2): add commentary or analysis beats (an opinion, a "why it works" point, or a plot-hole observation), at least one per ~60 s, so the script isn't a pure plot retelling. Write them as Yandou-style narrator verdicts ("Clearly…", "This proved…").

> Caveat: the source text is YouTube auto-captions, so punctuation and some words are machine-generated. Sentence-length numbers below are approximate; word counts and durations are reliable.

---

## 1. The format at a glance

| Property             | Competitor pattern                                                                                                                                                                                                                                                                             | Target for new scripts                                                 |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| Content              | Narrated recap of one continuous stretch of a fantasy, sci-fi, superhero, or mythology film, played over the footage. The stretch runs from a single set piece to most of the film: median 18% of the plot, 70% of them within one act [measured, structure study, n=56 films; see section 10] | One stretch, sized to the story. No act limit (section 10)             |
| Duration             | 61s to 180s, median 139s                                                                                                                                                                                                                                                                       | 100s to 180s (60 to 90s for a single gag or single power reveal)       |
| Word count           | 194 to 645, median ~490                                                                                                                                                                                                                                                                        | Duration in seconds x 3.5 (e.g. 140s = ~490 words)                     |
| Narration pace       | ~210 words/minute (range 167 to 236)                                                                                                                                                                                                                                                           | Write for fast, flat, energetic TTS or voiceover                       |
| Sentence length      | ~13 words average, mostly simple subject-verb-object                                                                                                                                                                                                                                           | 8 to 18 words, never more than 25                                      |
| Tense                | Past tense in ~4 of 5 scripts; present tense for pure action set pieces                                                                                                                                                                                                                        | Past by default; present for nonstop action                            |
| Point of view        | Third-person omniscient narrator. 2 of 50 are first-person character monologues ("I am Arishem...", "I was a marshal...")                                                                                                                                                                      | Third person by default; first person as an occasional variant         |
| Movie title          | Never said. Only 1 of 50 has a call to action ("the movie is called...")                                                                                                                                                                                                                       | Do not name the film in narration; put it in the description if wanted |
| Original movie audio | 1 to 4 short original lines kept per script (taunts, one-liners, reveals)                                                                                                                                                                                                                      | Mark 1 to 4 clip moments                                               |
| Paragraphing         | One continuous breathless block                                                                                                                                                                                                                                                                | One block; a line break only where a clip plays                        |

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

| Beat                 | Share                            | What happens                                                                                                                                                                                                                                                                                   | Typical wording                                                                                                                        |
| -------------------- | -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Hook              | 0 to 5% (first 1 to 2 sentences) | Open on the most visually extreme or strangest moment of the segment, in progress, as long as the story escalates past it. Never the segment's biggest payoff (see below). No setup, no greeting.                                                                                              | see section 4                                                                                                                          |
| 2. Rule / stakes     | 5 to 15%                         | State the power, curse, law, or contest in one plain sentence so the viewer knows the game.                                                                                                                                                                                                    | "Anything it touches freezes instantly." / "Whoever gives up first loses." / "Only the true king could pull the sword from the stone." |
| 3. Escalation ladder | 15 to 55%                        | 3 to 6 rounds of the But-loop. Each round raises danger, scale, or emotional cost. Insert crowd-reaction beats.                                                                                                                                                                                | "Just then...", "At that moment...", "Before he could react..."                                                                        |
| 4. Reveal (optional) | often 40 to 65%                  | Drop the backstory or hidden truth as a twist, not as chronology. This is where context lives. [measured, structure study] About a third of Yandou's Shorts have one (21 of 65 spend words on backstory). Its position varies: 9 of 25 reveals fall between 40% and 65%, and 7 open the Short. | "It turned out...", "The truth is...", "What he didn't know was...", "Only then did he realize..."                                     |
| 5. Climax push       | 65 to 95%                        | Biggest action, sacrifice, betrayal, or transformation. Shortest sentences of the script.                                                                                                                                                                                                      | "In an instant...", "The next second...", "At this critical moment..."                                                                 |
| 6. Exit              | last 1 to 2 sentences            | End on an open loop (default), a sting, or a short resolution.                                                                                                                                                                                                                                 | see section 9                                                                                                                          |

Tell the stretch in film order by default, starting mid-action at its first strong moment. [measured, structure study, n=65] Yandou tells 58 of 65 Shorts in film order. 6 of 65 open cold on a later peak, then go back and fill in. 11 of 56 film Shorts start at the film's opening, and 22 start after act 1 has ended.

**Don't spend the climax on the hook.** 62 of Yandou's 65 coded Shorts don't preview their own peak (the "Lead" bullet below), and his Gods of Egypt Short holds the eye-gouging back until 0:45 (end of this section). So:

- Hook on an extreme moment that the story escalates past. If the segment's most extreme moment is its climax, hook on an earlier extreme moment or on the stakes, and keep the climax for the climax push.
- The ending's open loop doesn't make up for a climax spent in sentence 1.
- **Lead: previewing the peak can work, under three conditions.** [measured, structure study] 62 of Yandou's 65 coded Shorts don't preview their own peak in the hook (Gemini's blind re-code agreed with Claude's on this for 10 of 10). Three open with a one-line preview of their peak and then build back up to it. Two of those were big hits: The Hobbit's molten-gold trap (2.9M views, 6.9× his neighbouring uploads) and Hobbs & Shaw's helicopter (5.4×). The third, Iron Man's escape, flopped (0.1×). [observed, n=3] The lead is weak. About 1 in 5 of his Shorts reach 5× their neighbours, so 2 of 3 would happen by luck about 1 time in 9, and none of his 8 biggest Shorts uses the device. Use it only when all three conditions hold:
  1. The peak is a visual spectacle (a vehicle stunt, a giant trap, a monster's arrival), not a plot twist, a death or a mutilation. The two hits previewed spectacle; Iron Man previewed a plot payoff.
  2. The title and the first line promise the same moment.
  3. The build toward it starts at once and keeps escalating, and the payoff plays bigger than the preview.

  The Hobbit Short also narrates the film's ending beat by beat.

Yandou handled the same story this way. [measured: Gemini's watch log, cross-checked by Claude against the burned-in captions on 4 frames, 2026-12-08] Yandou's Gods of Egypt Short ("The God Who Got His Eye Stolen.", 2:18, 160K views in its first 14 h) names the eye theft in its title but not in its hook. It opens on Horus's power ("He stands over twenty-six feet tall… a god who can turn into any creature he wants") and gouges the eye at 0:45 (33%). Then it keeps going: a dungeon, Set's tyranny, a three-trap vault heist, a chariot chase, the underworld and a Sphinx cliffhanger. The coronation coup takes it 37 seconds. A title can name an early event, as this one does; the hook shouldn't spend the climax.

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

| Function                     | Phrases (counts across 50 scripts where measured)                                                                                                            |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Reversal                     | But (229), However (17), Yet (23), Unexpectedly (9), But just then, But right at that moment                                                                 |
| Interruption / time pressure | Just then (14), Just as X was about to Y (19), Just when he thought..., Right then, At that moment (19), At this critical moment                             |
| Speed                        | Suddenly (56), Immediately (56), Instantly (31), In an instant (10), The next second (8), The next moment, Without hesitation (7), Before X could react (14) |
| Parallel action              | Meanwhile (10), At the same time (7), Yet even more thrilling was what was happening [elsewhere]                                                             |
| Reveal                       | It turned out / Turns out (16), The truth (13), What he didn't know was..., Only then did he realize..., As it turns out                                     |
| Forced choice                | He had no choice (9+), Left with no choice, With no other options left, for one reason only                                                                  |
| Reaction                     | Seeing this (7), Witnessing this, Everyone was stunned, Under everyone's terrified gaze, This scene left everyone speechless                                 |
| Time jump                    | 20 years passed., Time flies. 30 years later..., After 5 days and nights on foot...                                                                          |
| Payoff                       | Finally (46), From that moment on, In the end                                                                                                                |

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

- Keep 1 to 4 short lines of real dialogue from the film at peaks: a villain taunt, a one-liner joke, a reveal line, a battle cry. Each line is about **1–2 s**, trimmed at a clean word or silence boundary.
- The narration sets up the line, the clip lands it, and the narration resumes instantly without repeating it.
- Comedic clips are used as release valves in tense scripts (e.g. a one-liner after a big action beat).
- Mark them in the script as `[CLIP: "exact line"]` on its own line.

---

## 9. Endings

Distribution across 65 coded Shorts [measured, structure study]. One more, an epilogue after the story, appeared once. Cliffhanger endings had no view advantage over the others: median 0.74× vs 1.18× their neighbouring uploads, p=0.18 [observed, age window n=61].

| Ending type                       | Share          | Pattern                                                                                                                                                                                                |
| --------------------------------- | -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Open loop / cliffhanger (default) | 62% (40 of 65) | Cut at the highest-tension moment, sometimes mid-sentence. "But just then," / "everyone was left stunned by the overwhelming presence that emerged." / "But there's a problem: his father can't swim." |
| Sting / twist                     | 17% (11)       | A one-line dark, ironic, or comedic twist. "Instead, Lisa impaled the cat with her tail... It was too late." / "...before the fuel gauge went completely empty."                                       |
| Short resolution                  | 20% (13)       | Wrap in 1 to 2 sentences, often with a power payoff or a moral. "From that moment on, he swore he would never let greed rule him again."                                                               |

Rules:

- Never summarize or recap at the end.
- Never add a "follow for part 2" line unless the user asks for a CTA.
- The final sentence should either raise a new question or deliver a punch. Never a soft fade.

---

## 10. Story and segment selection

- **The lane:** films with strong visual spectacle and a clear power, curse, or rule: fantasy, mythology, superhero, sci-fi invasion, monster, post-apocalyptic, historical war epics. [observed: every Yandou pick sits in this lane, so the study below compares films inside it, not against other genres]
- **Choosing the film inside the lane.** [measured: Yandou film-selection study, 134 of his 137 Shorts matched to TMDB, Wikidata and Wikipedia-traffic data, views relative to his 10 nearest uploads, 2026-12-08; `niches/movie-recaps/research/2026-12-08-yandou-film-selection/README.md`]
  - **Prefer films critics were lukewarm on.**
    - Films scored 70% or more on Rotten Tomatoes did worst: median 0.32× his neighbouring uploads, and 13% reached 3× (n=23, age window).
    - Under 40%: median 1.49× (n=17).
    - 40–69%: 0.75×, with the most 3× hits (38%, n=21).
    - The pattern held across his whole catalogue and film by film, and Metacritic shows it too. Film age and fame don't explain it.
    - Acclaimed flops: Iron Man 0.10×, Terminator 2 0.08× and 0.10×, Snowpiercer 0.22×, Avengers: Infinity War 0.05×.
    - Panned or mixed hits: The Mummy Returns 39×, King Arthur: Legend of the Sword 15.6×, The Chronicles of Riddick 13.5×, Ghost Rider 11.2×.
    - Why is untested. Acclaimed films may already be clipped all over the feed, or a panned spectacle film's simple premise may survive the cut to two minutes better.
  - **Don't pick for fame.** Box office, TMDB rating counts and Wikipedia traffic before upload made no significant difference in any sample (largest ρ −0.18, p=0.15). Films that belong to a film series did reach 3× more often (38% vs 11% of window Shorts), though their typical Short did no better [observed; this test was chosen after seeing the data].
  - **Leads, not rules** [observed]:
    - Mythology and legend films (gods, demigods, legendary heroes) did better in the age window (median 3.2× vs 0.9×; half reached 3×, n=16), but less clearly across his whole catalogue.
    - Older films did a little better: released 12+ years before upload, median 1.62×; under 7 years, 0.57×. All four films under 18 months old underperformed.
    - No reliable difference: TV seasons, non-English films, sci-fi, horror, comedy, superhero and monster films, and buzz in the month before upload (a sequel or a trailer).
  - **The film sets the odds, not the outcome.** The same film gave Kalki 2898-AD 0.46× and 14.9×, and Pinocchio 0.82× and 14.6×. A repeat Short on a film did no reliably better than a first one [observed, 14 films with 2+ Shorts]. The stretch, hook and title still decide much of it.
  - **His studios.** 61 of his 76 window Shorts are films from Disney, Warner, Universal, Sony or Paramount, so big-studio films are in the lane. Gods of Egypt (Lionsgate, RT 14%, mythology, 10 years old) fits all the traits above, and his two Shorts on it drew 7.3× and 1.4×.
- Pick a stretch of the film, not the whole film, and size it to the story. There is no act limit. [measured: Yandou structure study, 65 of his 137 Shorts hand-coded by Claude against Wikipedia plot summaries, 2026-12-08. Gemini's blind re-code of 10 agreed on span 10/10, acts 8/10 and order 9/10; `niches/movie-recaps/research/2026-12-08-yandou-structure/README.md`] His film Shorts cover a median 18% of the plot (quartiles 12–31%). 12% stay inside one scene (under 5% of the plot), 25% cover 5–14%, 41% cover 15–34% and 21% cover 35% or more. 70% stay within one act (2a and 2b counted as one act 2), 29% cross into a second and 2% touch all three. A one-act Short usually covers a large share of its act: median 42% of it. Act 3 on its own is as common as act 2 on its own (11 and 10 of 56).
- Neither span width nor act count predicted views. [observed, age window n=61, views relative to the 10 nearest uploads] Shorts covering 15% or more of the plot and those covering less had the same median (0.99×), and one act vs two or more made no clear difference. A single set piece can carry a Short when it's self-contained: two final-battle Shorts were among his best (3–5× their neighbours), and two mid-film fights with no setup were among his worst (under a tenth).
- Splitting one film into back-to-back parts: in all 3 of Yandou's pairs uploaded within a week, part 2 drew fewer views than part 1 (69K vs 88K, 206K vs 2.9M, 22K vs 69K). [observed, n=3]
- The best segments contain: an impossible event in the first seconds, a rule that can be stated in one line, a reversal, a hidden truth, and a moment of overwhelming scale.
- Between candidate segments, prefer the one with several set pieces or settings over one long scene. [measured, structure study] Across Yandou's Shorts, those with only 1–2 settings did worse (median 0.56× their neighbours, n=13) than those with 3–4 (1.07×, n=37), though span width itself made no difference. [observed, weak] His Gods of Egypt Short covered about 32 film-minutes (all of act 1, then a jump to a cliffhanger at 46% of the plot) in 2:18.

---

## 11. Title formulas

> Quick formulas from the script corpus. To write and score titles, follow the workflow, rubric and output format in [titles.md](titles.md) §10.

A Shorts title is a **movie-poster tagline**, not a plot summary:

- **Beats:** mostly **one beat** (~70% of the mature era), two beats ~28%, three-beat staccato rare.
- **Length:** **5–8 words, 26–45 characters** (hard cap 55; 46–55 only for two-beat splits). Never 4 words or fewer.
- **Format:** Title Case. No `?`, `!`, `:`. Lowercase `vs.` with its period. **Trailing period:** none on one-beat titles; keep periods on two-beat or sentence-case titles.
- **No film title, no franchise or character names** (0 of 18 viral hits use them). Frame by role or archetype.
- **Zero hashtags** in the title or description (Yandou dropped them on 2026-10-21 with no loss of reach). The old `#movie #film #movieclips #shorts #4k` tail is opt-in only, if the user asks.
- **The film is named in the description instead:** `Official Title (Year)` on line 1, then 2–4 plain sentences (see [description-tags.md](description-tags.md)).

| Formula                                                 | Corpus examples                                                                                     |
| ------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `One [X] vs. [Overwhelming Y].`                         | One Man vs. a King's Army. / One Kid vs. the Entire Pantheon. / 300 Men vs. 300,000. No Retreat.    |
| `[They] [Messed With / Woke / Betrayed] the Wrong [X].` | They Messed With the Wrong Robot. / They Woke the Wrong Dragon. / The King Betrayed the Wrong Hero. |
| `Never [Touch / Trust] [X].`                            | Never Touch the Golden Bow in the Desert. / Never trust strangers in the wasteland.                 |
| `He Was a Nobody. Then He [Y].`                         | He Was a Nobody. Then He Pulled Excalibur. / He Wasn't a Nobody After All                           |
| `[Statement]. [Twist].`                                 | The Sword Chose Him. The World Wants Him Dead. / He Gave Them Everything. They Wanted Him Gone.     |
| `[Three fragments].`                                    | Instant Freeze. Instant Regeneration. No Escape. / Human. Amphibian. Airborne. She's all three.     |
| `The [Thing] [Ominous verb].`                           | The Dragon Has Awakened. / A Ship Bigger Than the Moon Is Coming.                                   |

Run the [titles.md](titles.md) §10 workflow: 5 candidates, one per archetype, each scored on its 10-point rubric (ship only at 8/10 or above).

---

## 12. Workflow (follow every time)

1. **Confirm inputs.** Film or story, which segment/scene, target duration (default 140s), tense and POV if the user has a preference. If the segment is not given, propose 2 to 3 candidate segments with a one-line hook each and let the user pick.
2. **Find the hook frame.** Identify the single most extreme or strange moment of the segment that comes before its climax, so the story can escalate past it (section 3). That becomes sentence 1.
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
- [ ] By default the hook doesn't give away the climax: the story escalates past it, and the biggest payoff comes in the climax push. A one-line preview of the peak is allowed only when it meets all three conditions in section 3 (spectacle peak, title and hook promise the same moment, the payoff plays bigger than the preview).
- [ ] The rule/stakes are stated in one plain sentence within the first 15%.
- [ ] A reversal ("But", "However", "Just then", a new threat) appears at least every 3 sentences.
- [ ] A Reveal beat ("It turned out" / "What he didn't know") is optional: about a third of Yandou's Shorts have one (section 3).
- [ ] The stretch is sized to the story, not to "one act" (section 10).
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
- Telling the whole movie. [measured, structure study] Yandou tells the ending in only 10 of 65 Shorts (5 of them beat by beat); most stop on an open loop (section 9).
- Long descriptive sentences or literary prose. This voice is fast, blunt, and spoken.
- Stacking adjectives. Use one strong verb instead.
- Letting tension plateau for more than 3 sentences.
- Explaining jokes or repeating what a clip just said.
- Ending with a moral lecture longer than one sentence.
