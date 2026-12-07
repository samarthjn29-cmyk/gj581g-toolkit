# WCL-FILM batch 3 draft: chapters 7-9 (Storyteller, 8 Dec 2026)

Format: `id | text | [tag or blank] | src IDs | picture note`. "reflection" = no fact claimed. Quotes in double quotes go
on screen as text (U11). New handle coined here: "the pairs" (f7a-19). Handles used from earlier: "three numbers", "the
fold", the footnote (f5-29), the case board.

Self-check: story_metrics.py (with a `--people` roster, see note) and repeat_check.py run on a temporary JSON copy in /tmp
(ids a7 / a8 / a9; 7a and 7b checked as one act). Results in the table.

| ch | words (budget) | min | q/min | rev/min | joke/min | people (roster) | q in last 3 | echo lines |
|---|---|---|---|---|---|---|---|---|
| 7 | 935 (965, -3.1%); 7a 464, 7b 471 | 5.9 | 0.51 PASS | 0.34 PASS | 0.34 PASS | 4/4 PASS (Hering, Hurvich, Jameson, Land) | 1 | 5 of 55 (9%) PASS |
| 8 | 416 (425, -2.1%) | 2.6 | 0.38 PASS | 0.38 PASS | 0.38 PASS | 2/2 PASS (Dalton, Roorda) | 1 | 2 of 29 (7%) PASS |
| 9 | 269 (270, -0.4%) | 1.7 | 0.59 PASS | 0.00 PASS | 0.00 PASS | 2/1 WARN (Dalton, Locke) | 0 (film's last lines; no question by design) | 2 of 19 (11%) PASS |

Word counts are spoken words only (tags excluded). Without the roster, the tool's name guess also counts place and brand
words (Prague, Polaroid, Kendal), which prints ch7 7/4 WARN and ch9 3/1 FAIL; with the roster of real people
(`--people`) there are 0 FAILs. Ch9's 2/1 WARN can't be avoided: the brief needs both Locke and Dalton. The brother stays
unnamed.

## Chapter 7 - The colour you make (21:08-27:10, budget 965)

### 7a - The afterimage and the pairs (about 480)

f7a-01 | Somewhere you can test right now. On this screen. |  | reflection (bridge; answers f6b-24 "So where does that happen?") | The dark shape from f6b-24 sharpens into the outline of a screen, cream inside.
f7a-02 | Remember that footnote from earlier. What you see also depends on what you just looked at. Here's that part. |  | E2-18 (footnote planted f5-29); E2:a7-19a | The carved "*" pinned at the frame edge since f5-29 drops to the centre.
f7a-03 | Try this. A coloured patch is about to appear. Stare at the small dot in its middle for about thirty seconds. Blink if you have to. Just don't look away. |  | N01; E2-33; E2:a7-21 (task, U8) | One flat carved patch with its colour named in small type beside it (never colour alone); a black dot in its middle; a thin saffron countdown ring.
f7a-04 | When it turns white, keep your eyes on the dot. Don't chase it. |  | N01; E2:a7-22 | Same frame, nothing moves but the ring.
f7a-05 | Go on. Really. I'll wait. I've got nowhere to be. | [deadpan] | reflection; E2:a7-23 | Countdown keeps running. Music almost gone.
f7a-06 | [long pause] White. Keep looking. |  | N01 | Hard cut: the patch becomes plain white paper; the dot stays.
f7a-07 | There. A faint patch, in the opposite colour. Most people see it. If you missed it, scrub back. Honestly, it's worth thirty seconds. |  | N01; E2-33; reflection | Hold the plain white. Small caption at the edge: "your screen: plain white". Then: The patch reappears small in the corner with a carved rewind arrow.
f7a-08 | Your screen didn't flicker. It's showing plain white. That colour isn't in the light reaching you. |  | N01; E2-33 | A carved light-meter beside the screen reads only "white".
f7a-09 | It's made by your own tired cones and visual system. |  | E2-33 (language rule) | Three carved cones, lettered L, M, S; one droops, labelled "tired".
f7a-10 | [short pause] That colour was made by you. |  | E2-33 (PEAK, 7a) | Hold on the white. Music out.
f7a-11 | The surgeon with the watch-glass searched a dead man's eye for colour, and found its fluids clear. You just found a colour on a blank white screen. |  | E1:a6-06; E2-06; E2:a7-29 (callback) | Ransome's clear watch-glass from ch3, printed in ink, slides in beside the blank white screen.
f7a-12 | And look which colour you got. Not just any colour. The opposite one. |  | N01; E2-33 | The patch and its afterimage side by side, each labelled in words.
f7a-13 | In the eighteen-seventies, a German physiologist named Ewald Hering, working in Prague, pointed out something odd. A physiologist studies how the body works. |  | N02 (plus a plain gloss) | Hering's portrait carved; name stamp; small on-screen line "Hering, talks to the Vienna Academy, 1872-74 (book 1878)".
f7a-14 | You can see a reddish yellow. Orange, basically. Or a bluish green. |  | N02 | Two carved swatches, labelled "reddish yellow" and "bluish green".
f7a-15 | Now try to picture a reddish green. Or a yellowish blue. Take a second. |  | N02 (mini task) | Two empty carved frames, labelled "reddish green" and "yellowish blue". Hold 2 s.
f7a-16 | Nobody sees those. Not you, not anyone. |  | N02 | The two frames stay empty; a small saffron dash in each.
f7a-17 | Mix red light and green light, and you don't get a reddish green. You get yellow. Your screen does it every time it shows you yellow. |  | E2-15; E2-16 (callback to ch5) | The R and G sub-pixels from f5-14 return; between them the word "yellow", not "reddish green".
f7a-18 | So he proposed that colours come in opposed pairs. Red against green. Yellow against blue. Light against dark. |  | N02 | Three carved see-saws, each end lettered in words.
f7a-19 | Call them the pairs. |  | N02 (handle) | The three see-saws stack into one block labelled "the pairs".
f7a-20 | On Hering's idea, that's your afterimage. One side of a pair worn out, so its partner shows through. |  | N02; E2-33 (our framing, hedged: "on Hering's idea") | One see-saw: the end labelled "tired" sinks, its partner rises.
f7a-21 | In the nineteen-fifties, Leo Hurvich and Dorothea Jameson put numbers on the pairs. |  | N03 | Two carved figures at a bench; name stamps; on-screen citation "Jameson & Hurvich 1955; Hurvich & Jameson 1955, 1957".
f7a-22 | For each colour of the rainbow, they measured how much of its opposite it took to cancel it out. So much green to cancel the red. So much blue to cancel the yellow. |  | N03 (spectrum said as "rainbow"); N03 | A carved rainbow band; a dial under each colour. Then: A see-saw from f7a-18 levels out as a measured weight is added; the weight gets a number tag.
f7a-23 | A tug of war, with a ruler. The pairs went from something you notice to something you can measure. |  | reflection | The see-saw becomes a rope with a carved ruler under it.
f7a-24 | So, was Hering right? Partly. His pairs sent people looking for that wiring in the eye. |  | reflection; Pass 2 item 3 ("his pairs inspired the search") | Hering's portrait returns, half in shadow.
f7a-25 | Today we know the eye does compare its cones. Nerve cells in the retina and brain subtract one cone's signal from another's. |  | N04 | Carved cells; arrows from L and M meet at a minus sign. energy: slow.
f7a-26 | That echoes Hering's pairs. But those channels don't line up neatly with red-green and blue-yellow. |  | N04; Pass 2 item 3 | The minus-sign channels drawn beside the see-saws; their axes sit at an angle, not matching. Label "drawn simply".
f7a-27 | And how the brain gets from them to the colours we name is still argued over. Which is a polite way of saying nobody's sure. |  | N04 | The channels run off into an unlabelled carved knot.
f7a-28 | His observation still stands, though. Try as you like, you won't find a reddish green. |  | N02; Pass 2 item 3 | The empty "reddish green" frame from f7a-15 returns, still empty.

### 7b - Land and the dress (about 485)

f7b-01 | Now, here's where it gets properly odd. Hering's pairs are about one patch of colour. Land went after a whole scene. |  | reflection (bridge, 7b); N05 ("the same scene") | The empty frame shrinks into the case board corner.
f7b-02 | Nineteen fifty-nine. Edwin Land, the man behind Polaroid's instant camera, takes two black-and-white photos of the same scene. One through a red filter. One through a green filter. |  | N05 | Land's portrait carved; name stamp; a carved instant camera beside him. Then: Two carved film frames, grey only, labelled "taken through red" / "taken through green".
f7b-03 | Then he projects them, one on top of the other. One through red light. The other in plain white light. |  | N05 | Labelled recreation ("our recreation"): two projectors, beams labelled "red" and "white", overlapping on one screen.
f7b-04 | So you'd expect reds, whites and pinks. That's all. |  | N05 | The screen shows only labelled tints: "red", "pink", "white".
f7b-05 | [short pause] Instead, people saw a surprisingly wide range of colours. |  | N05 | Recreation, still labelled: the scene appears.
f7b-06 | Green peppers. A yellow lemon. A blue pattern on a plate. |  | N05 | Each object labelled in words as it appears (pepper, lemon, plate), so the point never needs colour alone.
f7b-07 | Later, Land built patchwork boards of coloured paper. |  | N06 | A carved board of rectangles in ink outline, each labelled with its paper's colour name.
f7b-08 | He could change the lights so that a white patch and a green patch sent exactly the same light to the eye. |  | N06 | Two patches marked "white" and "green"; carved light-meters over each read the same.
f7b-09 | The white still looked white. The green still looked green. |  | N06 | The two labels stay put; the meters still match.
f7b-10 | His explanation: a patch's colour depends on how it compares with everything around it. Not just on the light coming from it. |  | N06 | The board's other patches light up around the white one, carved lines linking each to it.
f7b-11 | So a patch's colour isn't a label stuck on its light. It's a comparison. |  | N06 (said plainly) | Carved label tags fall off the patches; thin lines link each patch to its neighbours.
f7b-12 | That's the other half of the footnote. What's around it. |  | E2-18 (footnote f5-29 paid in full) | The "*" from f7a-02 lands on the board and is ticked.
f7b-13 | All of that was lab work. Then the internet got involved. Which is never a sentence that ends calmly. |  | reflection (bridge to the dress) | The patchwork board slides away; a carved phone screen slides in.
f7b-14 | In February twenty fifteen, a photo of a dress went viral. |  | N07 | Real press pages and headlines from Feb 2015, printed in ink, as evidence of the split. Never the photo itself (rights).
f7b-15 | Some people saw white and gold. Others saw blue and black, which is what the real dress is. You might have been one of them. |  | N07 | Our own made demonstration: a carved dress shape split down the middle, halves labelled "white and gold" / "blue and black". Then: A plain carved tag "the real dress: blue and black".
f7b-16 | In one online survey of about fourteen hundred people, a little over half said blue and black. About three in ten said white and gold. [deadpan] And about one in ten went for something else again. Blue and brown. |  | N08 (Pass 2 item 1: one survey, named as such); N08 | On-screen: "Lafer-Sousa et al. 2015, N = 1,401: 57% blue/black · 30% white/gold · 11% blue/brown · 2% other", as a carved bar. Then: The bar's thin "blue/brown" slice gets a saffron tick.
f7b-17 | That's one survey, mind you. In others, the split came out differently. |  | Pass 2 item 1 ("the split changed with the survey") | A second carved bar slides in with different proportions, unlabelled numbers.
f7b-18 | Here's the leading explanation, and it's only that. The photo hides what light the dress is in. |  | N09 (hedge spoken); N09 | Card: "leading explanation". Then: The demo dress with a carved question-mark lamp over it.
f7b-19 | If your brain assumes cool, bluish light, like shade or daylight, it removes some blue. And you get white and gold. |  | N09 | Lamp labelled "cool"; arrows strip a "blue" layer; the half labelled "white and gold" lifts.
f7b-20 | If it assumes warm indoor light, it removes some yellow. And you get blue and black. |  | N09 | Lamp labelled "warm"; arrows strip a "yellow" layer; the half labelled "blue and black" lifts.
f7b-21 | Studies back this up. But it isn't the whole story, and scientists still argue about the rest. |  | N09 (hedge spoken, Pass 2 item 8) | The lamp's question mark stays.
f7b-22 | Nobody looking at it was broken. Same pixels, two brains, two best guesses about the light. |  | N10 | Two carved heads facing one dress; a lamp-shaped thought over each, one labelled "cool", one "warm".
f7b-23 | One guess happens to match the real dress. Both are the kind of guess your brain makes every second. | [thoughtful] | N10 (Pass 2 item 2) | The "warm" guess gets a small tick against the real-dress tag; both heads keep their lamps.
f7b-24 | So the next time you and a friend both say "red"... are you making the same guess? |  | reflection (your red, my red, lightly) | Two carved heads looking at one cherry, each with an empty thought bubble.
f7b-25 | Suspect five. The brain. |  | case board (device) | Case board: "the brain" card slides into the dock under the saffron lamp.
f7b-26 | It takes three numbers from your cones and edits them. Against what you just looked at. Against what's around it. Against its guess about the light. |  | E2-18; E2-33; N06; N09 (synthesis of this chapter, no new claim) | Three small icons stamp onto the brain card in turn: the afterimage dot, the patchwork board, the lamp.
f7b-27 | So the brain makes colour from whatever numbers it's sent. Which means you could try something sneaky. What if you sent it numbers no light can? |  | reflection (hinge THEREFORE); reflection (end question, to ch8) | The three counters from f5-26 feed the brain card. Then: One counter's needle twitches on its own, the other two at zero. Cut to the ch8 card.

**Chapter 7 notes**
- Feeling: unease to wonder. Peak (7a): f7a-10 "That colour was made by you." (music out). Second lift (7b): f7b-22..23 "Nobody looking at it was broken."
- Anchors: the stare task (f7a-03..10, U8); "picture a reddish green" (f7a-15); "you might have been one of them" (f7b-15); you and a friend both saying "red" (f7b-24, the light your-red/my-red question).
- Callbacks (each adds something new): the watch-glass, with Ransome left unnamed to stay inside R4 (f7a-11, new: the blank white screen); the ch5 yellow (f7a-17, new: red plus green light gives yellow, not a reddish green); the footnote paid in two halves (f7a-02 "what you just looked at", f7b-12 "what's around it").
- Handle: "the pairs" defined at f7a-19, then only the handle (f7a-20, f7a-21, f7a-23, f7a-26, f7b-01).
- Term: no new term beyond the handle. "Colour constancy", "retinex" and "colour Mondrians" are left out (each would add a term or, for Mondrian, a named person).
- Key number: "about fourteen hundred" (f7b-16, N08). "About thirty seconds" is task timing. Decades and years are kept only as time steps (1870s, 1950s, 1959, 2015).
- Hedges spoken: N04 "still argued over" (f7a-27); N09 "leading explanation, and it's only that ... isn't the whole story" (f7b-18, f7b-21); N08 named as one survey, plus "in others, the split came out differently" (f7b-17, Pass 2 item 1); N10 "nobody was broken ... one guess happens to match" (Pass 2 item 2).
- Open loop: f7b-27 (numbers no light can send), answered in ch8's first line.
- Counts (5.9 min): 3 questions (f7a-24, f7b-24, f7b-27); 2 reversals (f7a-26, f7b-21); 2 joke tags (f7a-05, f7b-16 mid-line); 4 named people.

## Chapter 8 - Olo (27:10-29:50, budget 425)

f8-01 | Here's one. Just the middle number. No L. No S. Only M. |  | reflection (bridge; answers f7b-27 in under 10 words) | Three carved counters: L at zero, S at zero, M full.
f8-02 | Picture one kind of cone talking, all on its own. The middle one. The one Dalton never had. |  | E2:a5-58; E2-02 | Retina patch; only the M cone lettered and lit; Dalton's empty M slot from f6a-21 echoed small in the corner.
f8-03 | Your first guess is probably green. It is the so-called green cone, after all. |  | E2:a5-42 (U7 obvious answer) | A carved tag "so-called green" hangs on M.
f8-04 | Here's the catch. No natural light can test that guess. |  | E2-30 (U7 break) | A carved sun and a candle, both crossed with a saffron line.
f8-05 | M's band sits between L and S, and overlaps both. |  | E2-30; E2-17 | The three overlapping humps from f5-23; the M hump fully covered by its neighbours' edges. energy: slow.
f8-06 | So any light that sets off M sets off a neighbour too. M never gets to talk alone. |  | E2-30; E2:a6-06 | A carved beam hits M; the L hump lifts with it. energy: slow.
f8-07 | Drawn simply, it's a choir where the middle singer can't go solo. Whatever note you play, the singers either side join in. |  | E2-30 (analogy, labelled "drawn simply"; kept for the whole beat) | Three carved singers lettered L, M, S; a note sounds and M's mouth opens, but so does L's beside it.
f8-08 | Unless you stop choosing the light, and start choosing the cones. |  | reflection (turn to the real answer) | The beam narrows to a single carved point.
f8-09 | In twenty twenty-five, a team at UC Berkeley and the University of Washington tried exactly that. |  | N11; E2-28 | Real paper title page (Science Advances, 2025) printed in ink; two campus names stamped.
f8-10 | They mapped single cones in a small patch of retina. |  | N11 | A real cone-mosaic image style, carved: a field of dots, each lettered L, M or S.
f8-11 | Then, with tiny laser doses, a system they call "Oz", they set off the M cones as nearly alone as they could. The middle singer, solo. Nearly. |  | N11; E2-28; analogy from f8-07 carried | "Oz" on screen as text; carved pin-points land only on M-lettered dots, a few landing slightly off.
f8-12 | Five people looked in. Three of them were authors of the paper, including the two lead scientists. |  | N11 (Pass 2 item 4) | Five carved eyes in a row; three carry a small "author" tag, two of those a "lead" tag.
f8-13 | Imagine being them. Looking into your own experiment, after all that work. |  | reflection; E2:a6-07 | One of the five eyes, close up, at a carved eyepiece.
f8-14 | They described a blue-green "of unprecedented saturation". |  | N11; E2-29 | Quote on screen as text. Beside it, the empty carved block, outlined, labelled "olo". Never a colour.
f8-15 | Saturation is roughly how strong a colour is. How un-washed-out. The opposite of that washed-out geranium from earlier. |  | reflection (plain gloss); E2-26; E2-27 (callback to the simulation and the modern deuteranope's "a little washed out") | The pale simulated geranium from f6b-13, small, beside the empty block.
f8-16 | They named it olo. The name is usually explained as zero, one, zero. No L, full M, no S. |  | N11 (wording kept: "usually explained") | "0 1 0" carved over the three counters from f8-01.
f8-17 | Three numbers again. Just a set no natural light can deliver. |  | E2-18; E2-30 (handle "three numbers", callback) | The three counters hold at 0, 1, 0; the carved sun and candle from f8-04 stay crossed out.
f8-18 | The aim wasn't perfect, and the team says so. They call it a partial success. |  | N11; E2-28 | A few of the carved pin-points from f8-11 shown off target.
f8-19 | And at least one outside scientist disputes calling it a new colour. |  | N11; E2-31 | A carved second voice: a small printed "disputed" stamp on the block's corner.
f8-20 | Think of the red, green and blue dots on your screen. None of them can set off M alone. So no screen can show olo. Not this one either. |  | E2-31; E2:a6-52; E2:a6-14 | Your screen's R, G, B dots from f5-14; none of them can reach the block.
f8-21 | Roorda, from the team, says the version on a screen "absolutely pales by comparison". |  | E2-31; E2:a6-16 | Quote on screen as text; name stamp "Roorda, from the team".
f8-22 | So we're not even trying. That block stays empty. | [deadpan] | reflection (picture rule) | Hold the empty carved block, outlined, nothing inside.
f8-23 | Now look at which cones they aimed at. |  | N12 | The M-lettered dots from f8-11, ringed in saffron.
f8-24 | M cones. The kind that carry the middle-wave pigment. |  | N12 | The M dot opens to show a carved pigment strand, labelled "middle-wave".
f8-25 | [short pause] That's the pigment Dalton's DNA showed he lacked. |  | N12; E2-02 | Cut to Dalton's page from f6a-21: the empty M slot. Hold.
f8-26 | The number Dalton never had... set off on its own. | [thoughtful] | N12; E2:a5-54 (callback; PEAK) | The empty M slot and the empty olo block side by side, same shape. Music swells, then thins.
f8-27 | And think about what they changed. Not the kind of light. Just which cones got it. The colour is made from the numbers your cones send on. |  | E2:a6-53; E2:a6-54 | The sun, the candle, the laser: only the laser's pin-point moves, cone to cone.
f8-28 | Five people called it blue-green. Words they could share. |  | E2-29; reflection | Five carved speech bubbles, each with the same two words in type.
f8-29 | But is your olo my olo? |  | reflection (hinge BUT, end question, to ch9) | Two of the bubbles drift apart; the empty block between them.

**Chapter 8 notes**
- Feeling: wonder. Peak: f8-25..26 (the pigment Dalton lacked is the one they set off alone), with the empty M slot and the empty olo block side by side.
- U7: puzzle (f8-01..02, said as a statement to keep the chapter at one question), obvious answer green (f8-03), break: no natural light can (f8-04..07), real answer (f8-09..16).
- One analogy (U6): the choir, drawn simply (f8-07), carried at f8-11 ("The middle singer, solo. Nearly.").
- Anchors: "your first guess" (f8-03); the dots on your screen, "not this one either" (f8-20); "is your olo my olo" (f8-29).
- Callbacks: Dalton's missing M (f8-02, f8-25..26; new: it is the cone they aimed at); the washed-out geranium (f8-15; new: what saturation means); "three numbers" (f8-17; new: a set no natural light can deliver).
- Language rules kept: an attempt; the aim wasn't perfect; five people, three of them authors including the two lead scientists (never "only two"); a partial success; disputed by at least one outside scientist; no screen can show it; olo is never shown as a colour.
- Key number: "five" (people). 2025 is the time step; "zero, one, zero" is the name.
- Counts (2.6 min): 1 question (f8-29); 1 reversal (f8-29); 1 joke tag (f8-22); 2 named people.

## Chapter 9 - What I called red (29:50-31:31, budget 270)

f9-01 | That question is older than this whole story. Older than Dalton's flower. |  | reflection (bridge; N13 date precedes 1792) | The empty olo block shrinks to a small carved square; the geranium block appears beside it.
f9-02 | In Kendal, by one candle, his sky-blue geranium turned red. To him. |  | E2-26; E1:a1-03 (U4: one line) | The half-pink, half-sky-blue geranium block; the candle lights; the block flips to the red-marked half, labelled.
f9-03 | His friends saw the same flower either way. Only his brother saw what he saw. |  | E1:a1-04; E1:a2-05 | Friends' faces stamped "same"; the two brothers' carved faces side by side (from f1-10).
f9-04 | And nobody could step inside the other's eyes to check. Not then. Not now. |  | reflection | The two brothers' faces, a carved wall between them and the friends.
f9-05 | In sixteen ninety, the philosopher John Locke asked a strange question. |  | N13 | Real title page of the Essay (1690), printed in ink; on-screen "Locke, An Essay Concerning Human Understanding, 1690, Book II, ch. 32, §15".
f9-06 | What if the violet that looks blue to you gives me the sight you get from a yellow marigold, and the other way round? |  | N13 | A carved violet and marigold, each labelled; the labels swap places between two heads.
f9-07 | We'd both still call the violet blue. Nobody could ever tell. |  | N13 | Both heads say "blue" in type; the swapped insides stay hidden.
f9-08 | And to be fair to him, Locke thought it most likely our sights are very nearly alike. He raised the question, then set it aside. |  | N13 (Pass 2 item 6) | The two heads' bubbles slide almost on top of each other.
f9-09 | So here's where colour lives. |  | reflection | The case board, full frame.
f9-10 | Not in the flower. Not in the light. Not in the fluid. |  | E1:a5-05; E1:a6-13; E2:a7-60 | Three cards ticked off, one per sentence.
f9-11 | It's made by your cones and your brain, from three numbers. By whoever is looking. |  | E2-18; E2:a7-60; E1:a7-09 | The cones card and the brain card light together; the three counters feed them.
f9-12 | Case closed. Mostly. |  | case board (device) | All five cards stamped; one small card stays pinned outside the board: "does my red feel like yours?".
f9-13 | Whether my red feels like yours is still open. Locke's question outlived all of it. Even the lasers. |  | E2-27 ("We can never be certain of another's sensations"); reflection | Hold on the pinned card.
f9-14 | Dalton never got his answer. His eyes did, just not the way he guessed. He left us those eyes, and his own words. |  | E2:a5-60; E1:a6-13; E2-02; E2-07 | The dried fragments on their shelf; beside them, his 1794 page.
f9-15 | So here's one for tonight. Light a candle. Turn every other light off. Look at something pink by its light alone. |  | task (U8 keeper) | A carved candle on a table, a pink flower in a pot labelled "pink". Room goes dark around it.
f9-16 | For most of you, it'll still look pink. That's what his friends saw, too. |  | E1:a5-08; E1:a1-04 | The flower block stays on its pink half.
f9-17 | Either way, you're standing where Dalton stood. A flower, a candle, and a word for what you see. |  | reflection | Dalton's carved silhouette at the same table, faint, behind the viewer's candle.
f9-18 | His word, by candlelight, was "what I called red". |  | E2-26 (U10: his own colour word) | Quote on screen as text, in his hand if a page can be shown; the block flips to the red-marked half once more.
f9-19 | And don't forget to live well. |  | sign-off (E1:a7-17; E2:a7-32) | Candle goes out. Cream paper.

**Chapter 9 notes**
- Feeling: tenderness. Peak: f9-17..18 (standing where Dalton stood, then his own words).
- Anchors: "my red ... yours" (f9-13); the candle dare for tonight (f9-15..17, U8 keeper).
- Compressed (U4): Kendal, the candle and the brothers take one line each (f9-02, f9-03).
- Answer in one breath: f9-10..11. Case board closed with an honest "Mostly." (f9-12). Honest limit: f9-13. Locke is not made to believe our colours differ: f9-08 gives his own view, then "He raised the question, then set it aside." (Pass 2 item 6).
- Ending (U10): back to the opening object (geranium, candle), and the film's last spoken words before the sign-off are Dalton's "what I called red". No recap stack, no subscribe ask. The sign-off is kept as in E1/E2.
- Key number: "sixteen ninety".
- Counts (1.7 min): 1 question (f9-06); 0 reversals; 0 joke tags ("Case closed. Mostly." is left untagged so ch9 stays at 0); 2 named people (WARN, see the table).

## Requests

1. **Olo name (N11 vs the brief).** The brief asks for "the lead author has said the name comes from 0, 1, 0". The binding fact-check (N11) says the meaning is not in the paper and gives "The name is usually explained as zero-one-zero" (secondary: Live Science). f8-16 uses the N11 wording. If a direct statement from the lead author can be sourced, the line can be changed back to the brief's wording.
2. **Afterimage as Hering's pairs at work (f7a-20).** No N-row links Hering to afterimages. The brief allows it "framed as Hering's idea, hedged", so the line says "On Hering's idea, that's your afterimage." If the fact-checker wants a source, the line could be cut to "Your afterimage fits that picture." or dropped (-18 words; ch7 would then be 917, exactly on the -5% line).
3. **f7a-17 (red plus green light gives yellow, not a reddish green).** This joins E2-15/E2-16 (allowed) with N02. No new fact, but the fact-checker should confirm the pairing reads as fair to Hering.
4. **f7b-11 "a comparison".** This is a plain restatement of N06's "depends on how a patch compares with everything around it". It is not stronger, but please check.
5. **f8-15 saturation gloss** ("roughly how strong a colour is. How un-washed-out."). This is a plain definition, not a claim about olo. Please confirm it is acceptable without a source row.
6. **Wished for, not used:** (a) an everyday colour-constancy example (a white shirt that looks white under a yellow lamp and in shade) to anchor N06 on the viewer's own world; (b) the origin of the name "Oz", which would allow one dry line; (c) Land's own expectation in his words ("red, white and various shades of pink", in the N05 evidence column but not the replacement wording), which would be a strong on-screen quote (U11); (d) De Valois (N04, 1960s), left out because the paper was not read.
7. **Picture/rights:** the dress is shown only as our own made demonstration plus real press pages (f7b-14..15); the Land scene is a labelled recreation (f7b-03..06); the olo block stays empty throughout (f8-14, f8-22, f8-26). The Locke title page (f9-05) and a Dalton page for "what I called red" (f9-18) need sources from the picture side.
8. **Chapter join:** ch6 ends on a question (f6b-24 "So where does that happen?"), not on the exact line in the brief ("a cone's number isn't a colour yet", which is f6b-23). f7a-01 answers f6b-24 directly ("Somewhere you can test right now. On this screen.").
