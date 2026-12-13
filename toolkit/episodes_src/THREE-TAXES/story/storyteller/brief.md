# THREE-TAXES film: Storyteller brief (whole film, one writer)

Read, in this order:
1. `toolkit/story/STORYTELLER.md` (craft rules; binding).
2. `toolkit/library/rules/SCRIPT.md` (rhythm rules; binding) and `/mnt/project-files/knowledge/styles/HANDS_SCRIPT_STYLE.md` (the plain, human voice).
3. `outline.md` (this folder): the approved Gate 0 outline. Its structure, chapters, plants, hinges, quotes and budgets are binding. The "Fact-check 1" section lists what was fixed; the outline text already carries the checked wording.
4. `claims.md` (this folder): the claim list. The outline's wording overrides claims.md wherever they differ (the outline holds the fact-checked version).

## The job
Write the full narration for the film: Opening, Ch1 Time, Ch2 Headroom, Ch3 Permission, Ch4 The wanting, Ending. About 3,840 words at 160 wpm (opening ~400, chapters ~800 each, ending ~240). Within 10% is fine.

Sam picked **opening A, "the guess"** (O7 quiz trap). Start from its draft lines in the outline's "Opening options" (also here):
"In September 2022, Ireland did something almost no government does. It put 8,206 artists into a draw, pulled out 2,000 names, and paid each of them €325 a week for three years, with almost nothing asked in return. So, before I tell you, have a guess. What did they do with it? Did they quit and sleep in, did they make more art, or did nothing much change?"
Careful: say "eligible artists and arts workers" once; "almost no government does" is our voice, keep it hedged like that. Then the viewer's own life (the thing you used to make), the question "Why do so many of us stop making things, and is it our fault?", the roadmap with the coined "three taxes" and "a fourth thing", and the Ray braid line.

## Hard rules
- **Facts:** state nothing that is not in the outline (with its claim id). No new numbers, names, dates or quotes. Keep every hedge ("by their own account", "said they'd felt depressed or downhearted", "Two US studies suggest", "Economists have argued", "a hint"). If you want a fact you don't have, put it in a "requests" list at the end instead.
- **Woolf:** the £500 legacy is her *narrator's* ("her narrator says"), never Woolf's own life.
- **India:** say "in India". Never name an Indian state (no Tamil Nadu, Odisha, West Bengal). Ray's funder is "the government". Calcutta (once: "Calcutta, now Kolkata"), Bombay for Gulzar's era is fine.
- **Sam's opinions:** lines marked [Sam?] in the outline are drafts, not his views. Keep each one, write it in his voice, and mark it `[Sam?]` at the start of the line so he can keep or cut it. Write no other opinion as his.
- **Sam's story (Ch4):** use ONLY what he said: he felt unfulfilled in his job; he realised he had no creative skill of his own; wanting to create something of his own pushed him to start doing more things. Do not invent when, where, what job, or what he made. Write it as one short first-person passage and mark it `[Sam's story: details to come]`. "This film is part of what I made" is allowed.
- **One voice:** Sam records every line himself. No second voice, no Heckler. Quotes are read by him ("she wrote", "one composer said").
- **Quotes:** verbatim, exactly as in the outline, under 15 words, attributed.
- **No** "Let's dive in", "In today's video", "Welcome back", no subscribe ask, no on-screen quizzes or pop-ups. The guess is spoken only.
- **No swearing beyond a mild "bloody" or "damn" at most twice.** The tone is caring, never preachy or self-help. No jokes at anyone's expense; a little dry warmth is fine.
- **Rhythm (SCRIPT.md):** mean 12-18 words a sentence, at most 25% of sentences 6 words or fewer, no run of three 4-word fragments unless the line's notes say turn/task/handle. Talk like a person: "Look,", "Honestly,", "I mean, maybe.", questions to the viewer, `...` pauses. Fillers never soften or harden a fact's hedge.
- **Numbers:** say them as people say them in the text ("eight thousand two hundred and six" can stay as digits in the draft; we convert later). One key number per chapter as in the outline.
- **Bridges:** every chapter starts with the outline's bridge line (or a close variant), same tone band as the previous chapter's last line.
- **Each chapter:** ends on a one-line "so far" then the hinge into the next. At least one slow felt moment per chapter. The 'ear' lines in the outline go in, marked `ear`.
- **Emotion tags** (ElevenLabs v3/v4) at the start of each line in square brackets. Use: [thoughtful], [matter-of-fact], [warm], [wry], [hopeful], [quietly], [knowing], [deadpan], [earnest], [short pause]. NEVER use [curious], [softly], [slowly], [in awe], [excited], [happy], [sadly], [intrigued], [serious], [warmly], [calm].

## Output (write both files in this folder)
1. `draft.md`: per part a heading with its time range and word count, then numbered lines: `id | [tag] text | claim ids | picture note`. Ids like o01, c1-01, c2-01, c3-01, c4-01, e01. Then per chapter one line each: feeling / peak line id / viewer anchor. Then a "requests" list (facts you wished you had) and a total word count.
2. `draft.json`: `{"title": "...", "lines": [{"id": "...", "scene": 0-5, "text": "...(no emotion tag)", "tag": "[...]", "src": ["C01"], "notes": ["turn"|"task"|"handle"|"ear"|"sam?"...]}]}`. Scene 0 = opening, 1-4 chapters, 5 = ending.
Then run `python3 /home/user/gj581g-toolkit/toolkit/library/scripts/script-rhythm.py draft.json` and fix the draft until it PASSES. Report the final rhythm output and the word count per part in your reply (keep the reply under 300 words; the files hold the script).
