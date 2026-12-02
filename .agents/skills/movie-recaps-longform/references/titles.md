---
name: ra-longform-title-style
description: Write, rewrite, brainstorm, or score YouTube movie-recap titles in the proven style of Movie Recaps (@movierecapsofficial). Use when asked to generate high-CTR movie recap titles, replicate Movie Recaps' title formula, or pair premise-driven titles with text-free thumbnails.
---

# Movie Recaps Title Style

A quantitative and structural title blueprint reverse-engineered from **all 1,215 videos** on **Movie Recaps** (`https://www.youtube.com/@movierecapsofficial/videos`), comparing the full catalog (35,000 to 16,000,000 views; median **417,000**) against the **All-Time Top 100** (2,900,000 to 16,000,000 views; median **4,100,000**) and **Recent 100** uploads (54,000 to 1,100,000 views; median **159,000**).

Source dataset: `niches/movie-recaps/research/titles/movierecapsofficial/` in the Youtube Script Researcher repository (gitignored; regenerate or refresh anytime with `uv run python tools/research/fetch_competitor_titles.py`).

Use this skill to replicate the **premise compression, narrative tension, length discipline, and curiosity-gap mechanics** of the channel. Never copy a competitor's title verbatim; always write original wording tailored to your target film and thumbnail.

---

## 1. The Style at a Glance

Movie Recaps treats every YouTube title as a **one-sentence movie logline stripped of the film's name, metadata tags, and clickbait punctuation.** Out of **1,215 videos**, **0** include a release year in parentheses (`(2024)`), **0** use colons, **0** use question marks or ellipses, and only **4 (0.3%)** contain keywords like `recap`, `explained`, `summary`, or `part`.

| Property | All 1,215 Videos | All-Time Top 100 | Recent 100 | Target for Our Titles |
| --- | --- | --- | --- | --- |
| Word count (min / median / p90 / max) | 4 / **14** / 17 / 22 | 8 / **14** / 18 / 20 | 8 / **14** / 17 / 19 | **11 to 17 words** (sweet spot ~14) |
| Character length (min / median / p90 / max) | 27 / **78** / 94 / 100 | 45 / **79** / 97 / 100 | 58 / **80** / 94 / 98 | **65 to 90 chars** (hard ceiling **100**) |
| Title Case dominant (>=80% content words) | **99.8%** | **100.0%** | **100.0%** | **Always Title Case** |
| Present tense / immediacy | Dominant across catalog | Dominant | Dominant | **Present tense** (or past hook into present consequence) |
| Concrete numbers / quantities | **30.8%** | **29.0%** | **29.0%** | Use in ~1 of 3 titles when scale/time/money raises stakes |
| Emphasis ALL-CAPS words (non-acronym) | **2.2%** | **1.0%** | **1.0%** | **0 words by default** (rarely 1 impact word max) |
| Commas | **23.7%** | **8.0%** | **28.0%** | **0 to 1 comma** to separate setting/condition from twist |
| Colons / dashes / ellipses / `?` / `()` | **0.0% to 0.2%** | **0.0%** | **0.0%** | **Zero** |
| Movie name or `[Movie Recap]` tag | **0.3%** (4 of 1,215) | **0.0%** | **0.0%** | **Never** in the title (put film title in description if desired) |

---

## 2. Title Archetypes & Structural Formulas

Every title in the corpus executes one of five repeatable structural blueprints. Note the **channel evolution**: while classic viral hits leaned heavily on raw `high_concept_hook` phrasing, the **Recent 100** shows a clear shift toward `dramatic_irony_trap` (2% -> 10%), `escalating_consequence` (8% -> 16%), and named role/protagonist openers (`anonymous_protagonist` + `role_or_group` jumped from **39% in Top 100** to **60% in Recent 100**).

### Archetype 1: High-Concept Hook (Premise + Stakes/Trap)
- **Measured share & median views:** **58.2%** of all videos (466,000 median) | **69.0%** of Top 100 (4,400,000 median) | **56.0%** of Recent 100 (143,000 median).
- **Template:** `[Specific Subject / Threat] [Does Concrete Inciting Action] [In/With Unusual Condition or High Stakes]`
- **When to use:** When the core premise itself is bizarre, visceral, or instantly clear in one unbroken sentence without needing a "But" reversal.
- **Corpus examples:**
  - *Trapped in an Empty Room With Random Buttons on The Walls Where Each Sets off a Chain Of Events* (11,000,000 views)
  - *Russia and America Dumped 420 Life-Sentenced Prisoners on a Deserted island in The Artic* (10,000,000 views)
  - *Plague Traps People Inside Their Buildings as Going Outside Means Instant Death* (7,900,000 views)
  - *Mysterious Blackout Causes Earth to Lose All Electricity, Forcing Humanity Back to the Stone Age* (459,000 views, recent)

### Archetype 2: Premise Twist (`But` / `Only to`)
- **Measured share & median views:** **10.4%** of all videos (566,000 median — highest full-catalog median among archetypes) | **13.0%** of Top 100 (4,000,000 median) | **10.0%** of Recent 100 (190,500 median).
- **Template:** `[Protagonist/Group] [Attempts Goal or Discovers Opportunity], But / Only to [Unexpected Horror or Worse Trap]`
- **When to use:** Survival, sci-fi expeditions, or wish-fulfillment premises where the first half sets an appealing or rational expectation and the second half flips it.
- **Corpus examples:**
  - *Malfunction Woke up a Man 90 Years Earlier But He Can't Stand To Be Alone* (13,000,000 views)
  - *Children Are Sent to Colonize a Distant Planet But Their Mission Turns Into Chaos & Hunger For Power* (11,000,000 views)
  - *Pilot Tries to Find Survivors After Flu Kills Most of Humanity But Discovers a Town of Cannibals* (585,000 views, recent)
  - *Astronaut Returns From Space Only to Discover She Landed on a Parallel Earth* (212,000 views, recent)

### Archetype 3: Escalating Consequence (`After` / `So` / `Causing` / `When`)
- **Measured share & median views:** **13.6%** of all videos (333,000 median) | **8.0%** of Top 100 (4,200,000 median) | **16.0%** of Recent 100 (184,500 median).
- **Template:** `[Desperate Response or Extreme Action] After [Catastrophic Trigger]` OR `[Inciting Incident], Causing / So [Extreme Reaction]`
- **When to use:** Thriller, military, outbreak, or revenge plots where the consequence is more clickable than the setup — lead with the extreme reaction first, then anchor the cause.
- **Corpus examples:**
  - *Passengers Struggle to Survive After an Infected Girl Enters The Train During a Zombie Outbreak* (6,300,000 views)
  - *Soldier Fakes His Death For 20 Hours After Being Trapped By Iraqi Snipers* (6,000,000 views)
  - *Millions of People Forced to Escape to Remote Islands After the Mainland is Overrun by Zombies* (324,000 views, recent)
  - *Government Decides to Nuke an Entire City After Accidentally Creating Deadly Creatures* (219,000 views, recent)

### Archetype 4: World-Rule / Dystopia (`In Future` / `In [Year]` / `Where`)
- **Measured share & median views:** **11.3%** of all videos (444,000 median) | **8.0%** of Top 100 (3,750,000 median) | **8.0%** of Recent 100 (**251,500 median — #1 highest-performing archetype in Recent 100**).
- **Template:** `[In Future / In YYYY / World Where / Prison Where], [Absurd Societal Law, Time Rule, or Survival Quota]`
- **When to use:** Sci-fi dystopias, time-loop/death-game rules, historical crises, or high-concept worlds where the setting's core rule drives every conflict.
- **Corpus examples:**
  - *Virtual Prison Where 1 Year is Equal to 1 Minute of Lifetime* (8,200,000 views)
  - *Vertical Prison Where You Have 2 Minutes to Eat, What Remains is Lowered to Another Cell* (7,200,000 views)
  - *In 1381, 1,000,000 Peasants Are Hunting the King After He Raises Taxes by 0.1%* (950,000 views, recent)
  - *In Future, The Rich Live Safely Under a Dome While Vampires Hunt the Poor for Sport* (574,000 views, recent)

### Archetype 5: Dramatic Irony Trap (`Unaware` / `Unknowingly` / `Secretly`)
- **Measured share & median views:** **6.6%** of all videos (195,000 median) | **2.0%** of Top 100 (**6,600,000 median**) | **10.0%** of Recent 100 (171,500 median — including the #1 most-viewed recent upload at 1.1M).
- **Template:** `[Victim] [Takes Routine Action or Trusts Someone] Unaware That [Hidden Threat / True Identity]`
- **When to use:** Psychological thrillers, hidden-identity stories, haunted/cursed-location horrors, and betrayal plots where the viewer knows the danger before the character does.
- **Corpus examples:**
  - *Students Are Unaware That The Security Guard is a Math Genius Who Escaped From North Korea* (9,400,000 views)
  - *She Bought a New House Unaware That The Basement Leads Straight to Hell* (3,800,000 views)
  - *Soldier Finds Kids Living Alone During a Zombie Apocalypse Unaware They Are Far More Dangerous* (1,100,000 views, recent #1)
  - *Miners Unknowingly Release an Ancient Creature After Opening a Sealed Door in an Abandoned Mine* (155,000 views, recent)

---

## 3. Anatomy of a Movie Recaps Title

Strong titles on `@movierecapsofficial` compress an entire feature film into a **3-beat causal engine**:

```text
[1. WHO or WHERE]          ->  [2. INCITING ACTION / CONDITION]      ->  [3. STAKES / TWIST]
Anonymous role or world        Concrete verb + odd constraint            Irreversible consequence
```

### Opener Framing Rules (Recent vs. All-Time Shift)

| Opener Type | All 1,215 | Top 100 | Recent 100 | Recent Median Views | Examples |
| --- | --- | --- | --- | --- | --- |
| `anonymous_protagonist` | 23.3% | 23.0% | **32.0%** | 142,000 | *Man*, *Girl*, *Boy*, *Woman*, *Couple*, *Rich Family* |
| `role_or_group` | 14.7% | 16.0% | **28.0%** | 208,000 | *Soldier*, *Scientists*, *Billionaire*, *Pilot*, *Prisoners*, *Government* |
| `time_or_world_setting` | 10.0% | 5.0% | 7.0% | **278,000** | *In Future, ...*, *In 1381, ...*, *10 Years After...*, *Every Time He...* |
| `threat_or_phenomenon` | 6.3% | 2.0% | **11.0%** | 158,000 | *Deadly Virus...*, *Mysterious Weight-Loss Pill...*, *Prehistoric Sea Creature...* |
| `other` (concept/object/adjectival) | 45.6% | 54.0% | 22.0% | 131,500 | *Virtual Prison Where...*, *Malfunction Woke up...*, *$5 Million if...* |

**Key rules for Beat 1 (Opening):**
- **Never use character proper names** (no "John", no "Major Cage", no "Lt. Ripley"). Replace names with **universal roles or social contrasts**: `Soldier`, `Deaf Girl`, `Paralyzed French Millionaire`, `Underpaid Workers`, `Corrupt Boss`, `Spoiled Teen`, `Genius Doctor`.
- **Keep the opener under 4 words** before the main verb hits.

### High-Frequency Power Vocabulary (Across 1,215 Titles)

Top recurring content words in the corpus:
- **Scale & humanity:** `earth` (147), `humans` (134), `people` (91), `humanity` (65), `planet` (55), `world` (54), `government` (53)
- **Protagonists & time:** `years` (102), `man` (96), `girl` (80), `future` (75), `time` (51)
- **Threat & transformation:** `alien` (67), `trapped` (67), `turns` (64), `accidentally` (51), `zombies` (49), `unaware` (48), `kill` (47), `deadly` (46), `wakes` (45)

---

## 4. Tension & Twist Connector Toolkit

Connectors turn a static plot summary into a **cause-and-effect hook**. Measured frequencies across all 1,215 titles (with Top 100 vs. Recent 100 shifts):

| Connector | All 1,215 | Top 100 (Median Views) | Recent 100 (Median Views) | Structural Job |
| --- | --- | --- | --- | --- |
| `after` | 9.3% (113) | 5.0% (4.4M) | **16.0%** (222.5K) | Leads with extreme reaction, delays the trigger |
| `but` | 9.0% (109) | **12.0%** (4.0M) | 5.0% (160K) | Hard reversal from hope/plan to danger |
| `must` / `forced to` | 6.3% (76) | 7.0% (4.0M) | 8.0% (163.5K) | Locks protagonist into an inescapable survival rule |
| `unaware` / `not knowing` / `unknowingly` | 5.3% (65) | 2.0% (**6.6M**) | **8.0%** (162K) | Creates viewer-vs-character dramatic irony |
| `in order to` / `to save` / `to survive` | 4.9% (59) | 8.0% (4.8M) | 7.0% (140K) | Clarifies desperate motive behind an extreme act |
| `where` | 3.5% (42) | 8.0% (**5.4M**) | 4.0% (137K) | Attaches a bizarre rule to a location (*Prison Where...*) |
| `so` | 2.1% (26) | 1.0% (4.8M) | 4.0% (183K) | Fast causal escalation (*..., So He Wipes Them Out*) |
| `only to` | 2.1% (25) | 1.0% (3.6M) | **5.0%** (212K) | Compact reversal without needing a comma |
| `when` / `while` / `causing` / `until` | 1.2–1.8% each | 0–2.0% | 0–2.0% | Time-lock or chain-reaction modifiers |

**Connector rules:**
- Limit each title to **1 primary connector** (max 2 short ones if one anchors setting and one delivers the twist).
- Prefer **`Only to`**, **`Unaware`**, and **`After`** for modern Movie Recaps cadence; use **`But`** when the contrast between expectation and outcome is stark.

---

## 5. Numbers, Scale & Specificity Rules

Roughly **3 of 10 titles** (**30.8%** overall; **29.0%** in both Top 100 and Recent 100) inject a concrete number to make an abstract threat feel tangible and measurable.

Use numbers in four proven ways:
1. **Money / Reward vs. Risk:** *"$5 Million if They Can Spend 50 Days Together Inside an Empty Room"* (7.2M), *"He Must Spend 1 Billion in 30 Days..."* (4.9M), *"...Inherit $19 Billion"* (277K recent).
2. **Impossible Time / Survival Limits:** *"1 Year is Equal to 1 Minute of Lifetime"* (8.2M), *"2 Minutes to Eat"* (7.2M), *"Within 24hrs"* (3.9M), *"180 Seconds Head Start"* (104K recent).
3. **Asymmetric Odds / Extreme Ratios:** *"1,000,000 Peasants Are Hunting the King After He Raises Taxes by 0.1%"* (950K recent), *"0.1°C Fever"* (236K recent), *"50 Pounds of Food Every Day"* (54K recent).
4. **Deep Time / Age Shock:** *"300 Million Year Old Creature"* (6.3M), *"90 Years Earlier"* (13M), *"Sealed 47 Years Ago"* (197K recent), *"10,000 Years"* (327K recent).

---

## 6. Formatting, Capitalization & Punctuation Rules

1. **Title Case Always (99.8%–100%):** Capitalize every major word; keep minor articles/prepositions/conjunctions (`a`, `an`, `the`, `in`, `on`, `of`, `to`, `for`, `with`, `as`, `by`, `is`) lowercase (Movie Recaps occasionally capitalizes `The` or `And`, e.g., `The City`, `For Sport`, which is fine, though standard Title Case is cleaner).
2. **Zero Clickbait Punctuation:**
   - **Never** use colons (`:`), parentheses (`()`), brackets (`[]`), question marks (`?`), or ellipses (`...`) — all measured at **0.0%** in both Top 100 and Recent 100.
   - **Avoid** dashes (`0.0%` in Top 100 and Recent 100), quotation marks (`0.0%`), and exclamation marks (`0.0%` in Recent 100; only two legacy `"Real Story!!"` exceptions in Top 100).
   - **Commas:** Use **at most 1 comma** when separating a short opener (`In Future,`, `In 1381,`) or a clean second clause (`, But`, `, Unaware`, `, And`).
3. **ALL-CAPS Restraint (1.0% in Top 100 and Recent 100):**
   - Do **not** spam ALL-CAPS words. At least 98% of titles use zero emphasis caps.
   - Reserve single-word ALL-CAPS only for rare visceral verbs/nouns (`HELL`, `NUKE`, `KILL`, `MISS`, `IMMORTALS`, `TIME`) or natural acronyms (`CIA`, `NASA`, `WWII`, `AI`, `IQ`, `USA`).
4. **Length & Mobile Truncation Discipline:**
   - Keep total length between **65 and 90 characters** (**11 to 17 words**), and never above **100 characters**.
   - **Front-load the hook in the first ~65 characters** so mobile YouTube feeds (which often truncate around 60–75 chars) already show `[Who] + [Core Hook]`.

---

## 7. Title-to-Thumbnail Pairing

Movie Recaps titles are pure narrative premises with zero film names; paired with a **text-free visual-hook thumbnail** (see `.agents/skills/ra-longform-visual-style/SKILL.md` §5 and [brand/long-form.md](../../../niches/movie-recaps/channels/ra-movie-recaps/brand/long-form.md)), the title and thumbnail form a two-part curiosity gap:

- **Division of labor:**
  - **Thumbnail:** Shows the *visual anomaly, emotional shock, or impossible confrontation* with **zero text**.
  - **Title:** Explains the *rule, hidden irony, or escalating stakes* in ~14 words — without repeating what the viewer can already see in the image.
- **Anti-redundancy check:** If your thumbnail shows a giant sea monster emerging behind a boat, do not write *"Giant Sea Monster Attacks a Boat"* — write *"Prehistoric Sea Creature Awakens After 10,000 Years and Starts Hunting Everyone in Town"* (adds timeframe + escalation).
- **Irony pairing:** If your thumbnail shows two seemingly innocent kids staring calmly at a terrified soldier, pair it with a `dramatic_irony_trap` title (*"Soldier Finds Kids Living Alone During a Zombie Apocalypse Unaware They Are Far More Dangerous"*).

---

## 8. Repeatable Workflow: Draft, Variant & Score

When creating a title for any recap video or script (e.g., from `niches/movie-recaps/channels/ra-movie-recaps/projects/long/<name>/BRIEF.md` or `SCRIPT.md`):

### Step 1: Extract the 4 Premise Ingredients
1. **Anonymous protagonist or role:** (e.g., *Soldier*, *Scientists*, *Girl*, *Billionaire*)
2. **Core rule, discovery, or trap:** (what makes this movie unlike any other)
3. **Hidden twist or reversal:** (what goes wrong or who is secretly lying)
4. **Quantifiable stake:** (time limit, headcount, money, survival condition)

### Step 2: Draft 5 Distinct Candidates (One Per Archetype)
Write one draft in each of the 5 archetypes from Section 2:
1. `high_concept_hook` (single flowing premise + stake)
2. `premise_twist_but_only_to` (`... But ...` or `... Only to ...`)
3. `escalating_consequence` (`... After ...` or `... Causing ...`)
4. `world_rule_dystopia` (`In Future, ...` / `[Place] Where ...` / `Every Time ...`)
5. `dramatic_irony_trap` (`... Unaware ...` / `... Secretly ...`)

### Step 3: Score Each Candidate (10-Point Rubric)
Give 1 point per criterion (ship only titles scoring **8/10 or higher**):
1. **Word count 11–17** (hard bounds 8–19)
2. **Character count 60–90** (hard ceiling 100)
3. **Title Case** applied cleanly
4. **Zero film title & zero `[Recap]`/`Part 1`/`(Year)` tags**
5. **Zero banned punctuation** (no `:`, `?`, `!`, `...`, `()`, `[]`, `-`)
6. **Zero proper character names** (uses relatable roles/types instead)
7. **Zero or max 1 ALL-CAPS emphasis word** (excluding natural acronyms)
8. **Clear causal engine** (who + action/rule + twist or stake)
9. **First 65 chars stand alone** on mobile without losing the main hook
10. **Complements thumbnail** without duplicating what the image already states

Pick the highest-scoring pair of candidates as your **A/B title test** (for example, testing `world_rule_dystopia` vs. `dramatic_irony_trap`).

---

## 9. Common Mistakes & Fixes

| Mistake | Example (Avoid) | Fix (Movie Recaps Style) |
| --- | --- | --- |
| Naming the movie or adding `[Recap]` | *Edge of Tomorrow (2014) Full Movie Recap Explained!* | *Soldier Relives the Same Day Over and Over to Stop Aliens From Wiping Out Humanity* |
| Using character proper names | *Major William Cage Fights Mimics in France* | *Cowardly Officer Gains Ability to Reset Time After Dying in Alien Invasion* |
| Over-punctuated clickbait | *NO WAY?! Scientists Found THIS... (INSANE ENDING)* | *Scientists Unknowingly Release an Ancient Predator Sealed Under Ice for 10,000 Years* |
| Vague / generic setup | *A Crazy Story About People Trapped Together* | *Strangers Trapped in an Elevator Discover a Deadly Virus Is Spreading Outside* |
| Overstuffed 25-word summary | *A man wakes up in a bunker and meets a girl and they fight monsters until the government arrives to bomb them* | *Man Wakes Up Trapped in an Underground Bunker With a Stranger Who Knows Too Much* |
| ALL-CAPS spam | *DEADLY VIRUS Kills EVERYONE While GOVERNMENT NUKES CITY* | *Deadly Virus Forces the Government to Execute Anyone With a 0.1°C Fever* |
