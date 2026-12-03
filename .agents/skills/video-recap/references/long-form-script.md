# Long-Form Scriptwriting: Highlight List, Outline, Drafting & Read-Through Revision

> **Niche playbooks take precedence.** This generic guide assumes narration mixed ~50/50 with original-audio clips. Where a niche playbook defines its own long-form script engine, follow the playbook instead. For **movie-recaps** long-form (full narration, no original film audio), use `.agents/skills/movie-recaps-longform/references/scripts.md` §10; the highlight list, `orig`-clip pairing and 12–35-character clause rules below don't apply there. The read-through revision (§4) and Gate 1 still do.

> **Copyright Gate 1 applies.** Before drafting and again on the final read-through, run Gate 1 of the channel's `COPYRIGHT_SAFETY.md` (`niches/<niche>/COPYRIGHT_SAFETY.md`): a transformative thesis, a commentary beat at least every ~60 s, no full beat-by-beat substitute, short `orig` picks, and no clusters of trailer money shots. "Chronology strictly forward" below means **story** order. Shot order inside a scene should still be shuffled per Gate 2 (G2.3).

## 1. Highlight List

- After reading all footage notes, list every scene worth keeping in original audio by episode: comedy beats, confrontations, sweet/emotional peaks, plot twists, character-defining quotes, and episode-ending hooks; record start/end timestamps, who speaks to whom, and a one-line reason, ranked by impact.
- The top-ranked highlights must make the final cut, with at least one used in every outline section; purely informational dialogue (addresses, schedules, prices) should be summarized by narration rather than using original-audio runtime.

## 2. Outline

- In `EDIT_PLAN.md`, first lock the primary point of view and the overarching mystery running through the whole film, then divide the main body into 8–12 sections, specifying cause -> turn -> outcome and which highlight-list items each section uses.
- Opening hook (20–35 seconds): Follow a single causal thread (character predicament -> conflict -> original-audio clip -> suspense question), starting immediately with narration on line 1; every identity or situation mentioned in the hook must be established first, and the suspense must land on a concrete question (will he agree, can she win) rather than cliches like "what sparks will fly"; do not reuse main-body original clips inside the hook, and do not repeat hook narration when opening the main body.
- Leaving a cliffhanger when stopping mid-series (e.g. covering only the first few episodes): First close out the final scene cleanly (finish the line, show the outcome), then use 1–3 sentences of narration to surface an unresolved question already planted earlier, phrased as a concrete problem; use only events already shown, never invent upcoming plot, and avoid cliches like "stay tuned".

## 3. Drafting

- Follow source chronology strictly forward—no jumping backward and no spoilers ahead. Keep each narration sentence to one beat, 12–35 characters (short, single-breath spoken clauses, punctuated with commas at natural pauses); state who, why, and the result like a storyteller—never describe visible visuals and never repeat what viewers can simultaneously see or hear.
- Write only what exists in the footage, inferring motive and causation directly from dialogue without distortion; refer to characters by name, introducing each person's role on first appearance; attribute lines strictly by footage notes and transcripts, and omit attribution if the speaker is uncertain. Clearly signal flashbacks and dreams.
- Keep original-audio clips self-contained and copyright-safe: questions must receive their answer, confessions their reaction, and attacks their counterstrike; never open mid-reply without context or cut off mid-word. Keep every uninterrupted original-audio segment strictly under 5 seconds (ideally 2.0–4.5 seconds per segment); if a scene runs longer, split at natural sentence/silence boundaries and trim at least 1.0 second of source footage/filler lines between kept segments, or bridge with narration.
- Set up lightly, yield space, and catch the landing: The narration sentence before an original clip establishes who is speaking to whom and under what pressure, without spoiling what the clip says or its outcome; the narration sentence after catches the trailing beat with the reaction or consequence without repeating the dialogue. Adjacent sentences must not state the same event. Pair 1–4 narration sentences with each original-audio clip, aiming for roughly a 50/50 balance.

## 4. Read-Through Revision

Once drafted (including after any copy tweaks made during shot matching), print the full combined script using `plan.py script`, read it top-to-bottom as a viewer who has never seen the show, and revise item by item:

- **Clarity & continuity**: Every character has an introduction on first mention, every person or event referenced in original audio was introduced earlier, and every section resolves cleanly; fix or cut any dangling references left over from trimmed scenes.
- **One beat per sentence**: Split sentences that pack two events, switch subjects mid-clause, or stumble when read aloud; rewrite heavy front-loaded modifiers ("Having breathed a sigh of relief, she...") into person-first, action-second order; do not artificially crush sentence count—let runtime follow story needs.
- **Fact check**: Check every sentence against footage notes so props, rules, and names stay consistent end-to-end.
- **Original-audio checks**: Top highlights are included and never cut off mid-thought; openings do not float without context and endings finish cleanly; the lead-in line does not spoil the clip, and the follow-up line does not echo exact phrases just heard in the clip.
- **De-visualize & vary phrasing**: Replace visual play-by-play sentences (who looks down, turns around, gazes out) with story causation; vary recurring phrases and sentence templates across the script (e.g. repetitive "reminded of memories of...").
