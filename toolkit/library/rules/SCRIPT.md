# Script rules (from the LEMMiNO script study, 9 Dec 2026)

> **Read first: `CHANNEL_RULEBOOK.md`, then the film's style sheet in `films/` (13 Dec 2026).** They are the only rules: this file keeps detail and history, a line here that is not in them is not a rule, and where it differs, they win (section Z of the rulebook lists what is superseded).

Sam, 9 Dec 2026: "I think we need to review the script writing of Lemmino. It seems like people appreciate the script too much in the comments." Study: `notes/LEMMINO_SCRIPT_STUDY_2026-12-09.md` (project `styles/LEMMINO_SCRIPT_STUDY_2026-12-09.md`). These rules work alongside the plain-words rule (HANDS_SCRIPT_STYLE: about 20 words at most, one idea a sentence, everyday words). The plain-words rule caps how long a sentence can be. This file stops sentences shrinking into fragments.

Each rule is written in the meta-rule form from WORKFLOW_GUARDS: what the channel does, as measured; the band we aim for; and the check that enforces it.

1. **Rhythm.** LEMMiNO's mean sentence is 15.6-18.1 words, with a median of 16-17, and 7-10% of sentences run 6 words or fewer (Bygone Visions, Kryptos, The Universal S). Our new scripts aim for a mean of 12-18 words, at most 25% of sentences at 6 words or fewer, and no run of three or more 4-word fragments. Short lines are kept for turns, viewer tasks and handles, and those lines are marked `turn`, `task` or `handle` in their notes. **Check:** `library/scripts/script-rhythm.py SCRIPT.json`, which must PASS before the fact-check gate locks a script. In `--mode fix` (patching an already-recorded script) it reports only.
2. **Set up straight, then undercut in a few words.** LEMMiNO 1:07: "Only one slight problem, Venus doesn't have a moon." Aim for at least one per act. **Check:** the act's joke or turn card names the line.
3. **The people's own words carry the feeling.** About a sixth of Bygone is quotes, read over a portrait card with the quote set as text. Aim for at least one primary quote per act, read straight. **Check:** the Gate 1 beat sheet lists the quote and its source.
4. **One line per act written for the ear.** These lines are rhythmic, sometimes a list of three or four, and the music opens under them (Bygone 3:49, 15:04; three or four in 34 minutes). Aim for 1-2 per act, at most 4 per film, each marked `ear` in its notes so the mix lifts the bed under it. **Check:** the act hand-off lists the line and its time.
5. **State the human lesson once, plainly, late.** Bygone 25:56: "When you want something to be true...". Each film has exactly one such line, after the evidence that earns it. **Check:** the Gate 0 outline names the line.
6. **A mystery braided through the film.** Plant it early, return to it, leave a cliffhanger, and answer it late (Ashen Light: 0:20, 10:53, 12:50, 28:42). Plants need payoffs within the same film: "Remember...". **Check:** the Gate 0 outline marks each plant and its payoff.
7. **A first-person find, only if it is real.** LEMMiNO's most-liked moment was his own discovery ("Okay, so, a quick aside..."). Use one only when our research genuinely adds something new, and never invent one. **Check:** the fact-check row cites our own source.
8. **Endings run: open question, honest uncertainty, wonder, then a mission or a dry joke.** The closing line is written to be quoted. **Check:** the Gate 0 outline names the last line.
9. **Sources on screen.** A small [n] sits on every factual card, and the numbered sources go in the description (LEMMiNO: "Venus doesn't have a moon [3][4]", 2.6K likes). **Check:** credits_check.py maps each [n] to a description line.

## Re-recording fixes (WCL-FILM v5, 9 Dec 2026)
- Fix passages replace whole lines. Sam records one block per chapter (`NN_<scene>_fix.mp3`).
- The block is checked with whisper `medium.en` against the v5 text, paced to 160 wpm with `tts/pace_even.py` (passage ends are `--para`), and spliced at line boundaries with its level matched to the original.
- Raw ElevenLabs takes of pasted blocks run 179-189 wpm, so pacing is always needed.
