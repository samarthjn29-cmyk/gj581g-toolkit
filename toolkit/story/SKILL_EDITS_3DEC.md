# Skill edits from the 3 Dec 2026 studies (to apply to the synced skills)

The skill files under `/root/.claude/skills/synced/` are a read-only cache, so these edits are written here for the
producer session to apply in the skills' source. Each `old_string` was checked to occur exactly once in the current
SKILL.md (3 Dec 2026). Each addition only points to the rule files:
`toolkit/story/STORYTELLER.md` (section "From the six-channel studies (3 Dec 2026)"),
`toolkit/story/STORY_EDITOR.md` (checks 9-13), `toolkit/story/TITLES_AND_TOPICS.md`.

## 1. decked-out-research-story

### Edit 1a (section 4a, the Storyteller / Story Editor loop)

old_string:
```
- **Learning:** Sam's script notes are scored to the Storyteller or the Story Editor (`library/rules/REVIEW_SCORECARD.md`); a miss becomes a check in STORYTELLER.md or STORY_EDITOR.md.
```

new_string:
```
- **Learning:** Sam's script notes are scored to the Storyteller or the Story Editor (`library/rules/REVIEW_SCORECARD.md`); a miss becomes a check in STORYTELLER.md or STORY_EDITOR.md.
- **Six-channel studies (3 Dec 2026):** the Storyteller picks from the explaining-science, opening and act-turn toolbox in `toolkit/story/STORYTELLER.md` ("From the six-channel studies"); the Story Editor applies the five measured checks 9-13 in `STORY_EDITOR.md` (term after concept, one question per act ending met within 10 words, short aha line, callback and limit close the beat, opening timings). Not applied to WCL-E02 act 1 (locked).
```

### Edit 1b (section 1, topic and angle)

old_string:
```
- **Prefer the two breakout shapes:** a debate question ("Is X Just Y, or Is Something Z?"), or a news hook plus a mysterious named idea.
```

new_string:
```
- **Prefer the two breakout shapes:** a debate question ("Is X Just Y, or Is Something Z?"), or a news hook plus a mysterious named idea.
- **Title and topic evidence (3 Dec 2026):** score each angle's hook shape with `toolkit/story/TITLES_AND_TOPICS.md` section 4: an angle whose best honest title is a label ("X, explained") or a yes/no question scores no higher than 3 on surprise; the ranked colour directions for E03+ are in the same section.
```

## 2. decked-out-youtube-packaging

### Edit 2a (section 1, titles)

old_string:
```
- **10 titles under 60 characters** (count in code), grouped by emotion: curiosity, surprise, worry, awe, humour, hope. Recommend the top 3, one line each.
```

new_string:
```
- **10 titles under 60 characters** (count in code), grouped by emotion: curiosity, surprise, worry, awe, humour, hope. Recommend the top 3, one line each.
- **Title evidence (3 Dec 2026, `toolkit/story/TITLES_AND_TOPICS.md` section 3, wins over the shapes below where they differ):** aim for 30-50 characters; concrete object first; at least 2 inverted-expectation and 2 two-beat story titles, one of them in the top 3; no yes/no or forecast question in the top 3 (question marks scored 0.79x of median); at most one truth word and one emotional adjective; never "X, explained" alone or a colour word alone as the hook.
```

### Edit 2b (early pass)

old_string:
```
- **Working title:** under 60 characters (count in code), honest and front-loaded, in the words viewers search (autocomplete, Reddit and comment phrasing from `gj581g-scout`).
```

new_string:
```
- **Working title:** under 60 characters (count in code), honest and front-loaded, in the words viewers search (autocomplete, Reddit and comment phrasing from `gj581g-scout`). Write it in one of the winning shapes in `toolkit/story/TITLES_AND_TOPICS.md` (inverted expectation, two-beat story, "What..." story question, object first).
```

## 3. gj581g-scout

### Edit 3a (section A, scoring)

old_string:
```
     - **feasibility** (primary sources exist and fit the fact-check).
```

new_string:
```
     - **feasibility** (primary sources exist and fit the fact-check).
     For the colour series, read `toolkit/story/TITLES_AND_TOPICS.md` sections 2 and 4 first (niche outliers, ranked E03+ directions) and score **demand** on whether an honest title in a winning shape exists for the idea.
```

### Edit 3b (section B, peer watch)

old_string:
```
  2. Work out what is winning: topics, title framing, thumbnails, structure, length, cadence, light, camera against cuts, music-bed level. Also what viewers ask next.
```

new_string:
```
  2. Work out what is winning: topics, title framing, thumbnails, structure, length, cadence, light, camera against cuts, music-bed level. Also what viewers ask next. Compare title framing against the 3 Dec 2026 baseline table in `toolkit/story/TITLES_AND_TOPICS.md` section 1 and note any pattern that has moved.
```
