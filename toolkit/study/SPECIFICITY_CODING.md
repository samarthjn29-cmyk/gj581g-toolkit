# Specificity coding (gap study, 6 Dec 2026: "Stronger yardstick")

One code per frame, from the frame alone. Used on the six channels' reference frames and on ours, by the same coder, with the same sheets (`study/coding_sheets.py`, 12 frames a sheet, every 8 s).

## SPEC: what the picture is
- **S** specific: this story's own thing: a named or identifiable person, a real document, page, record or map of the story, a real place of the story, an archival photo/film of the event, the story's object, real data of the story.
- **G** generic: could be in any video on the topic: stock b-roll (hands typing, crowds, skylines, lab glassware, sunsets, abstract textures), a stock person who is no one in particular.
- **D** drawn: illustration, animation or diagram made for the video (incl. charts on colour fields).
- **H** host or interview: presenter or interviewee on camera, talking.
- **T** text or title card: words only (quote card, title, chapter card).
- **X** other: black, ad, end screen, sponsor read, transition blur.

## DEV: the devices on screen (any that apply, else -)
- **n** name device: a person's name in a designed chip/lower third.
- **d** date or place stamp.
- **m** map (any kind).
- **a** archival: period photo, film, document or print visibly from the past.
- **k** marking on real material: highlighter, circle, underline, arrow on a real page or photo.

Output line per frame: `KEY SPEC DEV` (e.g. `PE4_121 S a,k`).
