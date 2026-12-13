# Shorts Descriptions, Hashtags & Tags: Yandou Stories (烟斗侃故事)

**Measured from:** 46 Shorts (the 25 most-watched plus the 25 most recent, deduplicated). Tool: `fetch_competitor_metadata.py --content-type shorts`, run 2026-12-03. Raw: `niches/movie-recaps/research/metadata/yandou-stories/` (gitignored). [titles.md](titles.md) §4 verified the same format on 9 Shorts across eras.

> Part of the `movie-recaps-shorts` playbook: Yandou's practice, measured. Ra copies it in full (user decision, 2026-12-13); the channel's brand file (Ra: `brand/short-form.md`) only adds what this can't decide.

## What the competitor does [measured]

| Element | Yandou (n = 46) |
|---|---|
| Structure | **2 blocks**: `Official Title (Year)` on line 1, then 2–4 plain sentences summarizing the segment |
| Line 1 | median **25 chars**: the film or show's official title and release year (seasons named, e.g. "Season 1") |
| Summary | plain, past/present-tense synopsis of the clip's story; total description median 252 chars (P10 194, P90 317) |
| Links, CTAs, template text | **none**: every description is unique; 0/46 links |
| Hashtags | 1/46 descriptions (an early video). Until 2026-10-19 hashtags were appended to every **title**; since 2026-10-21 Yandou uses **none anywhere**, with no loss of reach (see [titles.md](titles.md) §3) |
| Tags | **none** (0/46) |
| Chapters | none |
| Category | People & Blogs (46/46) |

Line 1 often contains an invisible left-to-right mark (U+200E) after the title [observed in `descriptions.txt`]; it's an artifact, not a technique.

Example (labelled competitor text; don't reuse):

```text
The Chronicles of Narnia: The Voyage of the Dawn Treader (2010)
Two brothers find cursed gold, and the younger's greed triggers a dark spell. Unable to break it, he is finally saved and restored by a mighty lion's roar.
```

## Playbook defaults

- **Line 1:** `Official Title (Year)`. Shorts name the film in the description, because the title is an abstract tagline.
- **Then:** 2–4 original plain sentences about the segment. No CTAs or links unless the channel brand adds them.
- **Tags:** not needed. **Hashtags:** none by default, in the title or the description (opt-in only if the user asks).
- **Copyright (G1.8):** never "Full Movie", "Watch Free", "Free Download", or similar piracy-style terms.
