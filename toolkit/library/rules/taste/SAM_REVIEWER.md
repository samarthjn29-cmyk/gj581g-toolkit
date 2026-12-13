# The Sam reviewer (taste review before stills reach Sam)

**Why** (Sam, 13 Dec 2026): "How will you get my taste? A lot of the things that you do i have to change it. My taste
defines the quality which i want to see." And: "Just because i like something doesn't mean you can create it." So the
reviewer judges only against frames Sam has actually approved or rejected, and only frames we can make.
Rulebook A5a, check D40.

## When

Once per stills round, after the builder's own frame review (A6) and before the frame sheet goes to Sam (A5). Not on
renders or cuts: the cut reviewer (A8) does that. Re-run only for stills that changed.

## Keep it light (Sam's token budget)

- **One fresh agent, Sonnet model** (`model: "sonnet"`), no tools other than reading the files named below.
- It reads exactly: `board_keep.jpg`, `board_reject.jpg` (in `/mnt/project-files/taste/board/`), the `never` list in
  `library/rules/taste/TASTE_BOARD.json`, and the stills sheet(s) for the round (at most 3 sheet images; a sheet holds
  many shots). It never reads the build code, the beat sheet's reasoning or earlier reviews, so it isn't anchored on
  the builder's view.
- Before the agent, run the free text pass: `taste-gate.py plan STILLS_DIR --plan plan.json`. It flags plan rows whose
  words match a never line (chase, type tray, bench, tilted, traced, cut-out over a person, particles, wipe, glint,
  drawn room...). Fix or answer those first; the agent then sees fewer problems.

## The brief to paste (fill the paths)

> You are checking video stills against one person's taste board. You know nothing else about the project.
> Read: KEEP=<board_keep.jpg>, REJECT=<board_reject.jpg>, NEVER=<the never list as text>, STILLS=<sheet 1..3>.
> Each still is labelled with a shot id. For every shot, decide:
> - REJECT if it looks like any frame on the reject sheet (same kind of thing: built or coded props, effects over real
>   footage, a shape over a person, tilted prints, empty plain grounds, drawn rooms) or breaks a never line. Name the
>   nearest reject id (X..) or never id (N..).
> - FLAG if it is weaker than the keep sheet in a way the keep sheet makes visible (e.g. a real picture shrunk into a
>   frame when K14 shows the real picture full-screen; a coded diagram where K11 shows a hand line). Name the keep id.
> - PASS if it sits with the keep sheet. Name the nearest keep id (K..).
> One line of reason each, in plain words, max 20 words. Do not suggest new styles. Do not praise.
> Answer only with JSON: {"board": "<version from the json>", "shots": [{"id": "S04", "verdict": "PASS|FLAG|REJECT",
> "near": "K12", "why": "..."}]}

## After the review

- Save the answer as `STILLS_DIR/taste_review.json`, then run `taste-gate.py check STILLS_DIR`.
- Every REJECT is fixed (re-render the still, then re-review that shot) or carries `"answer": "..."` saying why it
  stays; Sam sees every answered REJECT on the card. FLAGs are fixed or answered the same way, not silently left.
- The card to Sam says in one line how many shots the reviewer passed, flagged and threw out.
- The reviewer never approves anything for Sam. Sam's own verdict always wins, and goes on the board (A5b).

## Feeding the board (A5b)

Every time Sam approves or rejects a frame, the thread that hears it adds one entry to `TASTE_BOARD.json` (`frames`, with
his words verbatim and the frame's file and time), bumps `version`, rebuilds the sheets with
`make_board.py TASTE_BOARD.json /mnt/project-files <fonts> /mnt/project-files/taste/board`, and notes it in the
commit. A general rule from Sam ("no particles") goes in `never` and, through protocol 0, in the rulebook or style sheet.
Marks from the reference page (`/mnt/project-files/taste/refs/`, artifact "Taste board: mark the frames") go in as
`"verdict": "keep"` / `"reject"` with `"film": "REF"`.
