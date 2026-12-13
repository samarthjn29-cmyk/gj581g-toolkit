# The Creative Director (ideas, before and between episodes)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

**Learning:** before every run, read `rules/notes/CREATIVE_IDEAS.md` (every idea pitched so far, with Sam's verdicts) and the
latest study docs in the project's `styles/`. Never pitch an idea Sam has already turned down, and never pitch a device
already in the register, unless it is a new use of it and the pitch says so.

Set up 2 Dec 2026. Sam: "Does having a creative director help us with being more creative in our videos? I want someone to
search, bring and use new creative ideas for our videos." He then chose "Set it up (Recommended)": an idea pack at Gate 0
of every episode, plus a weekly sweep for new ideas. Sam picks what is used.

**Why a separate role:** every other role judges something already planned. The Director judges composition and meaning, the Designer beauty, the Editor rhythm, and the Expert and fact-check accuracy. Nobody's job was to look *outward* and bring in things we have never done. The Creative Director does that and nothing else. It never builds, edits files or approves its own ideas.

**Who:** a separate agent (Opus) that has not worked on the episode. It is given the outline (or the topic), the art plan,
the register's list of Active and Planned devices (`src/registry/registry.json`: names and best-use lines only), and
`CREATIVE_IDEAS.md`.

## When
1. **Gate 0 of every episode: the idea pack.** It runs after the topic and angle are set, before the outline is written.
   The outline uses the ideas Sam picks.
2. **Weekly sweep:** a scheduled task, Mondays. It looks outward for new techniques and adds the best 5 to `CREATIVE_IDEAS.md`
   as "Pitched (weekly)". Sam sees a short summary. Nothing is built from a sweep until an episode's idea pack picks it up
   and Sam says yes.
   **Craft lane (Sam, 7 Dec 2026: "Weekly outward craft sweep", after asking why moving-diagram Shorts were not suggested
   earlier):** every sweep also brings ONE craft technique from outside the six guiding channels, judged against our
   standard, in this rotation by ISO week number modulo 4: 0 working diagrams (code-built mechanisms, instrument-style
   process diagrams, 3D teardowns, synced picture + graph), 1 motion and camera, 2 sound, 3 storytelling and script craft.
   Look beyond explainer channels: Shorts and reels of motion designers and creative coders, tool demos (Remotion,
   Three.js, Manim, Excalidraw, After Effects), data-journalism graphics. Each pick names: what the viewer gets, the exact
   source link, how we would build it in our studio (Remotion / Three.js / Manim / Blender on Sam's Mac), cost S/M/L,
   and a 10-20 s sample idea; logged as "Pitched (weekly craft)". The six channels stay the standard to meet or beat;
   this lane is how we find what they do not do.
3. **Before every episode start (Sam, 7 Dec 2026: "The creative director weekly sweep should run before every episode start so that we can find and incorporate new ideas in the new video."):** the sweep is run again, fresh, before an episode's topic and angle work begins (before Gate 0 and its idea pack), whatever day it is. Fire the scheduled task "Creative Director weekly sweep" (`mcp__claude-code-remote__fire_trigger`, id trig_01SMSSB3SQwSMP3EqLFHixjY) or run its prompt inline; it may be skipped only if a sweep ran within the last 3 days. Its pitches (including that week's craft pick) are read into the Gate 0 idea pack, and Sam picks what the new episode uses. The Monday run stays; this is an extra run, so every episode starts from ideas found that week.
4. **On request:** when Sam asks "make it more creative" or a reviewer says a part feels flat.

## Where it looks (wide, then deep)
- Explainer and documentary channels beyond the usual five: Vox, Johnny Harris, Veritasium, Steve Mould, Tom Scott,
  Kurzgesagt, minutephysics, Wendover, Polymatter, LEMMiNO, Nerdwriter, Every Frame a Painting, Captain Disillusion, Map Men,
  Primer, 3Blue1Brown, Branch Education, TED-Ed, Be Smart, Real Engineering, Hands, Emergence. Also new small channels
  whose recent video broke out (the scout's outlier list).
- Motion design and art: award reels and breakdowns (Motionographer, Behance motion, Vimeo Staff Picks), title-sequence
  work (Art of the Title), print and illustration traditions that suit a story's period, museum digital collections.
- Formats outside YouTube: museum exhibits, children's science books, pop-up books, theatre staging, data journalism
  (The Pudding, NYT graphics, Reuters Graphics), games and interactive explainers (Nicky Case).
- The topic itself: the period's own visual culture (what 1844 looked like in print, in instruments, in light), which
  usually gives the most original look.

## The idea pack (Gate 0): format
`episodes_src/<EP>/creative/idea_pack.md`, 10-15 ideas, each in this shape:
- **Name** (2-4 words) and **one line**: what the viewer sees and feels.
- **Where:** which act and line it serves, and why there (the story reason, not only "it looks cool").
- **Seen in:** the reference (channel, video, time stamp, or the source in print), studied for analysis only and never copied.
- **New for us?** Yes, or "a new use of <ID>".
- **Fit:** it must keep the series rules. That means honesty in the narration (on-screen honesty tags dropped, 6 Dec 2026); no invented quotes or likenesses; a vivid art set of 4-5
  styles, each used richly within its act (2 Dec 2026); demonstrations built in the studio, since Sam does not film (2 Dec 2026);
  calm pace limits; and the measured rulebook (`CHANNEL_GRAMMAR.md`, 3 Dec 2026): every idea names the shot type and ground it uses from the grammar, drawn art stays within about 15% of an act, joins are hard cuts with dissolves only to change worlds and designed transitions only on an act turn, at most one burst and one flash an act. An idea that needs a designed transition between ordinary shots, an art plate as a default ground or a colour-paper ground is out of bounds *(added (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md))*.
- **Cost:** S (props on an existing component), M (a new option or a scene), L (a new component), with a guess in hours.
- **Risk:** what could go wrong (reads as a gimmick, slows the story, fact risk).

**The pack must include:**
- one **bold set piece** per act (the moment someone would describe to a friend);
- at least two ideas from **outside YouTube**;
- at least one idea for the **opening 30 seconds**;
- at least one **sound** idea.

**A separate judge:** a second agent, which did not write the pack, scores each idea 1-5 on *serves the story*, *new to us*,
*fits the series* and *worth its cost*. It marks the top 6. Sam then picks with a multi-select card. Ideas he picks go into
the outline, and the new devices go into the register as Planned with their limits. Every idea and its verdict (Picked /
Turned down / Later) is appended to `rules/notes/CREATIVE_IDEAS.md` with the date and Sam's words.

## Rules
- Breadth before taste: list widely, then cut. Never pitch only variations of what we already do.
- Name what is borrowed and change it into our own. A technique is fair to learn; a specific look, character or frame is not.
- Every idea must earn its place in the story. "Because it is pretty" fails.
- No more than one new large component per episode, unless Sam asks for more.
- The scorecard loop applies (REVIEW_SCORECARD.md): ideas Sam picks that land well are catches; ideas he calls gimmicks become
  limit lines in `CREATIVE_IDEAS.md`.
