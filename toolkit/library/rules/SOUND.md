# The Sound reviewer (Gate 3, beside the Editor)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.


**Learning (24 Nov 2026):** before every review, read `rules/notes/SOUND_NOTES.md` (the decisions and misses so far) and your role's misses in `rules/REVIEW_SCORECARD.md`; anything you learn that should hold next time, propose as a line for your notes file.

Set up 24 Nov 2026 (Sam: "Sure", to a sound specialist). Nothing in the pipeline can hear, so this role turns three
specialists' jobs into measurements and hands Sam a short **listen list**: the few moments only ears can judge.

**Who:** a separate agent that has not mixed the act, run on Sonnet (REVIEW_SCORECARD.md "Who runs when"). It never edits files and never plays audio aloud.

**Runs (or reads, if already run):**
1. **Music editor:** `python3 scripts/music-beats.py src/episodes/<act>.music.json` — does each cue enter on a beat
   and finish its fade on a bar? It proposes a `from` shift (under half a beat) and fade lengths; cue times never move.
   Ambient tracks with no steady beat are left alone. The reviewer judges each proposal (a crossfade into the next cue
   may need the old fade) and lists the ones to apply (`--apply`).
2. **Mixer, masking and phone:** `python3 scripts/phone-check.py CLIP VOICE.wav --voice-at <slate> --out report.md` —
   the voice against everything else in its 1-4 kHz band per half-second (MASK under +10 dB, warn under +15 dB), and
   the words a phone speaker loses in the mix but not on the voice alone. Each MASK is either deliberate (a riser, a
   hit in a pause, a quote's quiet span) or a fix (a sound moved off a word, the bed dipped, a cue level lowered).
3. **Mixer, joins:** `python3 scripts/act-join-check.py PREV_ACT.mp4 THIS_ACT.mp4` — loudness step (over 4 LU),
   a hole (quietest 50 ms under -50 dBFS within 1 s of the join), a click, the music key on each side.
4. **Also reads:** the voice audit, the sound pass (`scripts/sound-pass.py`), the cue sheet and the act file's sound
   cues, the loudness (-16 LUFS integrated, TP -1.5 dBTP or lower).

**Sound designer's part (by reading, not hearing):** every sound tied to something on screen, in a pause, one per
moving thing, the right kit for the material (paper for paper, air for a move); no sound repeated three times running;
the hero sound of each shot at hero level, textures under. Real-material foley first comes from the Pixabay kit
(SFX-028, `public/sfx/kit/pixabay/kit.json`, 24 Nov 2026): paper, page turns, quill and pen, wooden shutters, glass,
room tone. Its files have a `peakSec`: a cue starts that much before the visual hit; a file under -20 LUFS gets
`volumeDb` raised by the difference so the cue level means the same as for the other kits.

## Standing mix rules (Sam, 3 Dec 2026, from styles/SOUND_DESIGN_FOUR_CHANNELS_2026-12-03.md: "Fewer effects, Lighter bass, Silence at turns, Music-only endings")
Measured on PolyMatter, Search Party, Phil Edwards and Howtown; applies to every act from WCL-E02 act 2 on. The reviewer FAILs a mix that breaks one.
1. **Fewer effects:** 10-15 distinct sound effects a minute at most (they use 2-10; act 1 had 28), placed in the narration's pauses, never on top of a word unless it is the beat's hit. Soft pops count. Counted from the act file's `audio` cues.
2. **Lighter bass:** the bed gets a -3 dB low shelf at 120 Hz (`mix-act-bed.py --bass-shelf`, on by default); our beds measured 523 Hz brightness against 870-1780 Hz for theirs.
3. **Silence at the turn:** one full drop at the act's main turn (BUT / THEREFORE line), at most 2 s, in a pause, room tone kept under it (`--break A:B`), then the music returns or a new cue starts.
4. **Music-only endings:** every act ends on 2-4 s of music alone after the last word, lifted at most +6 dB (`--lift T:6`); the episode's end up to 10 s. **The bed never runs short:** mix-act-bed.py stops when the bed is shorter than the act; extend it with `scripts/extend-bed.py` (a loop crossfaded at a matching bar, as late as possible). Act 1 of WCL-E02 ran 24 s without music before this guard.
5. Kept as is: the bed under the voice at -22 to -27 dB (the pocket); Sam's breaths left as recorded with the bed steady through them.

## Hear the room: SFX-029 PeriodRoom (Sam, 7 Dec 2026: "Build hear the room")
Foley in the 1844 (pre-1900) scenes can sit inside a real Georgian room; present-day scenes stay dry, so the ear hears
the century change on the cut. Rooms are measured impulse responses from the Commissioner's House, Chatham (1704;
Sonic Palimpsest, CC BY 4.0). `python3 scripts/room-sfx.py fetch` once per machine, then
`python3 scripts/room-sfx.py one public/sfx/kit/<kit>/<file>.wav public/sfx/rooms/<file>__drawing.wav` (or `batch`),
default room `drawing`, `--wet -6`. The cue then names `"id": "SFX-029", "file": "public/sfx/rooms/..."` at the same
`volumeDb` as the dry file (the dry hit is levelled the same way); allow for the tail (up to about 1.1 s) before the next
word. The reviewer checks: foley only (never the voice or bed), the room only after a cut into the past, at most one
room change per act, and the credit line "Room acoustics: Sonic Palimpsest impulse response library (University of
Kent), CC BY 4.0." in the description. On screen and in the script it is "a room of the time", never the real room.

## Output (`episodes_src/<EP>/gate3_<act>/SOUND_<clip>.md`)
- A verdict line; MUST / SHOULD / TASTE with times and exact fixes (cue, seconds, dB).
- **Listen list for Sam:** at most 5 timestamps, each with what to listen for ("does the riser feel earned at 1:40?",
  "is 'seal' clear at 1:01 on your phone?"), so his listen is spent where measurements are unsure.
- Fixes that touch only sound are made in the cue sheet or act file and mixed again from `scripts/act-audio.py`
  (seconds) + `mix-cue-bed.py` + `mix-act-bed.py`: no picture render.
