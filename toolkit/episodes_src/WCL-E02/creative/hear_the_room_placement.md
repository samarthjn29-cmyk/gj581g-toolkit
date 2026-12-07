# Hear the room (SFX-029 PeriodRoom): where it goes in WCL-E02 (7 Dec 2026)

Sam: "Sample is good", then "Check if it can be used in upcoming acts" and "Sure" (log it). Act 1 is locked, so it is not touched.
Checked against `story/WCL-E02_script_v6.json` (acts 4-7, awaiting Sam's edit and recording). Provisional until each act's
Gate 1 picture plan; the Sound reviewer reads this at each act's sound pass. Rules: `rules/SOUND.md` "Hear the room".

| Act | Verdict | Lines | What |
|---|---|---|---|
| 4 | No | all | Paper-cut world and the 1995 lab; no 1844 scene. a4-59 (Young 1807 quote) is a quoted page with no foley. |
| 5 | Yes | a5-08 to a5-12 | Dalton's own objects: SMG thread booklet (a5-08), Werner 1821 page (a5-52), 1798 text (a5-06), geranium by candle (a5-12). Page turn, thread handled, candle strike (SFX-013) in room `drawing`, about 4-5 sounds. The computed demonstration (a5-24 to a5-34) is a screen with no foley: dry. Room is entered and then simply not heard again (no foley after), which bends "one room change per act"; Sam's call. |
| 6 | No | all | Entirely present day (Swiss poster wall, 2025, olo). |
| 7 | Yes | a7-57, a7-58, a7-59, a7-08, a7-29 | The watch-glass is a 1844 object: glass clink as it lands (a7-57/58), soft slide for the case-board shot (a7-59), Opticks 1704 page turn (a7-08), one roomed clink at a7-29 as a last echo. About 3-4 sounds. The stare test (a7-21 on) is a screen: dry. Ending stays mostly dry and quiet. |

Use `scripts/room-sfx.py one` on the dry kit file (SFX-028 glass_clink, page_turn_book; SFX-013 candle), same `volumeDb` as the dry file; leave up to 1.1 s
tail before the next word. Foley only, never the voice or the bed. "A room of the time", never named as the real room. Credit line in the description:
"Room acoustics: Sonic Palimpsest impulse response library (University of Kent), CC BY 4.0."
