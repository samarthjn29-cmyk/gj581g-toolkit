# WCL-E01 · Act 7 · On-screen fact-check 2 (independent)

Date: 2026-11-30. Scope: every on-screen item planned in `gate1_act7/act7_rows.json` (86 rows). Narration is locked and not re-checked, except where an on-screen item depends on it.

**Totals (45 checked items):** PASS 28 · FIX 8 · NOTE 8 · WRONG 1

## Key verified facts

- **SMG object:** "Remains of John Dalton's eyes", object number **Y1997.6.38**, made 1844, part of the Manchester Literary & Philosophical Society collection. Record: https://collection.sciencemuseumgroup.org.uk/objects/co8410957/remains-of-john-daltons-eyes
- **1995 paper:** Hunt DM, Dulai KS, Bowmaker JK, Mollon JD. "The chemistry of John Dalton's color blindness." *Science* 1995 Feb 17; **267**(5200): 984–988. doi:10.1126/science.7863342 (PubMed 7863342). Its abstract says Dalton was a deuteranope, which "contradicts Thomas Young's belief that Dalton was a protanope".
- **Young 1802, exact words:** the passage is **not on p. 12**. It runs across **pp. 20–21** of Phil. Trans. vol. 92. Page 20 ends "...with every possible undulation, it". Page 21 begins: "becomes necessary to suppose the number limited, for instance, to the three principal colours, red, yellow, and blue". The same page also has "each sensitive filament of the nerve may consist of three portions, one for each principal colour." Public-domain scan of p. 21 (Wellcome Collection, Public Domain Mark): https://iiif.wellcomecollection.org/image/b21037449_0016.jp2/full/full/0/default.jpg (p. 20 is `_0015`). Manifest: https://iiif.wellcomecollection.org/presentation/v2/b21037449

## Table

| Beat(s) | On-screen item | Verdict | Evidence | Exact fix text |
|---|---|---|---|---|
| A7-01 | Title 7 · WHAT WAS LEFT | PASS | No factual claim | — |
| A7-02 | Chips 'for a long time', 'Manchester' | PASS | SMG blog: the Lit & Phil kept the eyes in Manchester until they were donated in 1997 (https://blog.scienceandindustrymuseum.org.uk/john-dalton-colour-blindness/) | — |
| A7-03/04 | Chips 'the same society', 'where he read his paper' | PASS | Dalton 1798, p. 28: "READ OCT. 31ST, 1794" (Manchester Memoirs vol. 5, i.e. the Lit & Phil). The SMG record puts the object in the Manchester Literary & Philosophical Society collection | — |
| A7-05 | 'Science Museum Group' field; "belong to" | PASS | The SMG blog says the eyes were "donated to the Museum of Science and Industry in 1997" (MOSI is now part of SMG). The record's rights holder is the Board of Trustees of the Science Museum. Note: the SMG page for the Lit & Phil *collection* (co8410975) says it was "initially loaned", so "belong to" relies on the 1997 donation stated in the blog | — |
| A7-05 | Object number (placeholder "as fact-checked") | FIX | The SMG record gives object number Y1997.6.38 (the draft was correct) | Card: `REMAINS OF JOHN DALTON'S EYES · SCIENCE MUSEUM GROUP · OBJECT NO. Y1997.6.38` (optional extra field: `MADE 1844 · MANCHESTER LIT & PHIL COLLECTION`) |
| A7-05 | Note "No photo (the SMG image licence is non-commercial)" | NOTE | The online record has **no image** at all ("Has Image" filter count = 0). SMG collection photos are generally CC BY-NC-SA, and photos of the eyes are sold through Science & Society Picture Library under commercial licences. The data on the record is CC0 (title, number) and CC BY 4.0 (text), so a text-only card is fine. Draw the card in our own style, not as a copy of the SMG website | Change the build note to: "No photo (no image on the SMG record; any SSPL photo needs a paid licence)". |
| A7-06 | Title field 'Remains of John Dalton's eyes' | PASS | Exact match to the SMG record title | — |
| A7-07 | Chip 'listed simply as' | PASS | The record's full description is only "Remains of John Dalton's eyes, died 1844." | — |
| A7-08 | H "some deficient sensorial or perceptive power" on Henry 1854 p. 203 | PASS | OCR of henry1854_p203.jpg, line 1: "vision arose from some deficient sensorial or perceptive power". The sentence begins on p. 202 ("the imperfection of Dalton's ..."). It is Ransome's account quoted by Henry, so "Ransome's idea" is right | — |
| A7-08/09 | Chips 'in the sensing', 'wasn't new' | PASS | Follows from p. 203 and Young 1807 | — |
| A7-10 | Tag THOMAS YOUNG · 1807 · VOL. 2 · P. 315 | PASS | Page image shows folio "315" in the catalogue (Physical Optics, "Confusion of colours"). Young, *A Course of Lectures on Natural Philosophy*, 1807, vol. 2 | — |
| A7-10 | Dateline LONDON · 1807; chip 'while Dalton was still alive' | PASS | Published in London, 1807. Dalton died in 1844. Young practised medicine from his house in Welbeck Street, London, from 1801–03 (MacTutor: https://mathshistory.st-andrews.ac.uk/Biographies/Young_Thomas/). He held an MD (he signs "M. D." on the 1802 page) | — |
| A7-11 | Chip 'Thomas Young'; H "Dalton on some facts relating to the vision of colours" | PASS | p. 315, verbatim: "Dalton on some facts relating to the vision of colours. Manch. M. V. 98." | — |
| A7-12 | H "it is much more simple to suppose" (and the item 3 phrase) | PASS | p. 315: "it is much more simple to suppose the absence or para-lysis of those fibres of the retina, which are calculated to perceive red". The highlight crosses the line break at "para-/lysis". This supports YOUNG'S GUESS = missing the red receptor | — |
| A7-13 | Proof file young1802_p12.jpg | **WRONG** | p. 12 is only the title and opening of the lecture (read 12 Nov 1801). It has no "limited number" or "three colours" words. The passage is on pp. 20–21 (see key facts above) | Replace the proof with p. 21: Wellcome `b21037449_0016` (Public Domain Mark), save it as `young1802_p21.jpg`. Optionally show p. 20 (`_0015`) for the lead-in "it". |
| A7-13 | Tag THOMAS YOUNG · 1802 | NOTE | The lecture was read in 1801 and printed in Phil. Trans. 1802. The tag is fine | Optional: `THOMAS YOUNG · 1802 · P. 21` |
| A7-13 | H on the 'limited number' words | FIX | Wellcome scan, p. 21, lines 1–3 (verbatim) | H "the number limited, for instance, to the three principal colours, red, yellow, and blue". Alternative on the same page, for 'Three': H "three portions, one for each principal colour" |
| A7-13–15 | Chips 'only a few kinds', 'colour-sensing parts', 'Three.' | PASS | p. 21: "three principal colours"; "three portions" | — |
| A7-16–18 | ConeTrio, red light dark, YOUNG'S GUESS, ILLUSTRATION | NOTE | p. 315 supports "missing red". Keep YOUNG'S GUESS and ILLUSTRATION on screen the whole time the red light is dark: Hunt et al. 1995 found Dalton was a deuteranope, against Young's protanope view. Young's 1802 page names red, yellow, **blue**; his 1807 version uses red, green, violet. If the three lights are coloured, do not show yellow as one of them unless you mean the 1802 version. A neutral red / other / other is safest | Keep `YOUNG'S GUESS · ILLUSTRATION` until the cut |
| A7-19–21 | Timeline 1844 · RANSOME'S EXAMINATION → 1995 · PUBLISHED; '151 years' | PASS | Ransome examined the eyes on 28 Jul 1844 (Henry p. 202; SMG blog). Paper published 17 Feb 1995. 1995 − 1844 = 151 | — |
| A7-22 | CleanUICard citation | FIX | PubMed 7863342; doi:10.1126/science.7863342 | `Hunt, Dulai, Bowmaker & Mollon · "The chemistry of John Dalton's color blindness" · Science 267: 984–988 · 1995` (US spelling "color" as published) |
| A7-22–24 | Tag NEXT EPISODE; chips | PASS | No factual claim | — |
| A7-25–27 | DuotoneCollage (1834 mezzotint, 1808 symbols, 1798 page) | NOTE | No text is planned on screen. If you add date labels, use the ones verified in earlier acts (Turner mezzotint after Lonsdale, 1834; *New System* 1808; Memoirs 1798) | — |
| A7-28–30 | DALTONISM; 'daltonisme · FRENCH'; 'daltonismo · SPANISH' | PASS | Standard French (Larousse) and Spanish (RAE) words for colour blindness | — |
| A7-31–35 | Card '1 Da · A UNIT OF ATOMIC MASS'; chip 'the dalton' | PASS | The dalton (Da) is the unified atomic mass unit, 1/12 of the mass of a carbon-12 atom, accepted for use with the SI (BIPM SI Brochure 9th ed., Table 8: https://www.bipm.org/en/si-brochure-9). The 1808 symbols are decoration only; the unit came much later | — |
| A7-31 | 'AND MORE' cards unnamed | PASS | Naming only the two items said is correct | — |
| A7-36 | Dateline KENDAL · AUTUMN 1792 | PASS | Dalton 1798, p. 29: "Geranium zonale by candle-light, in the Autumn of 1792". Dalton taught in Kendal until he moved to Manchester in 1793 (the 1793 title page also lists a Kendal bookseller). "Kendal" is inferred, since the paper does not name the town; keep it consistent with act 1 | — |
| A7-36–38 | Modern candle stock footage + geranium photo cut-out; chips 'a pink flower', 'a candle', 'two brothers' | NOTE | The chips are right: p. 30 says "except my brother who saw it in the same light as myself". The images are modern stock, so this is a reconstruction | Carry act 1's tag: `RECONSTRUCTION` (or `ILLUSTRATION`) as used in act 1 05–07 |
| A7-39 | H "the Rays to speak properly are not coloured" (Opticks 1704 p. 90) | FIX | Page image shows folio "[90]", Definition after Bk I Pt II Prop. II. The text reads "For the rays to ſpeak properly are not coloured." with a **lower-case "rays"** | H "the rays to speak properly are not coloured" |
| A7-40/41 | Chips 'not in the flower, or in the light', 'in whoever is looking' | PASS | These follow the locked narration. p. 90: colour is "a certain power and disposition to stir up a sensation" | — |
| A7-42/43 | SwatchRows: 'most people' PINK; 'Dalton' SKY-BLUE "(p. 29)" | FIX | Dalton 1798, pp. 29–30: "almost an exact / sky-blue by day". The phrase crosses the page break; by candlelight he saw it as red. Without "by day" the row is incomplete. The swatch shows what Dalton *called* the colour, not what he saw | Row 2 label: `Dalton · by day` SKY-BLUE. Ref note: pp. 29–30. Add tag `ILLUSTRATION` |
| A7-44–47 | KineticLine text | PASS | Rhetorical question, no factual claim | — |
| A7-48/49 | Title page; tag JOHN DALTON · 1793; H 'Meteorological Observations' | PASS | Title page: "METEOROLOGICAL OBSERVATIONS AND ESSAYS. By John Dalton … London … 1793" | — |
| A7-49 | Chip 'the weather in Dalton's diary' over a printed book | NOTE | The 1793 book is a published work built on his weather journal, not the diary itself. The chip comes from the locked narration and is acceptable | Optional sub-tag: `BUILT ON HIS WEATHER JOURNAL` |
| A7-51–53 | Eight thermometer bars, ILLUSTRATION, no numbers | PASS | Metaphor, correctly tagged | Keep `ILLUSTRATION` |
| A7-54–58 | ScreenprintLandscape: drawn eye makes pink bloom | FIX | This is a speculative idea drawn as if it happens. It needs a tag so it is not read as a mechanism | Add tag `ILLUSTRATION` |
| A7-59 | Quote chip '"the Rays ... are not coloured"' | FIX | Same as A7-39: the original has a lower-case "rays" | `"the rays to speak properly are not coloured" — NEWTON, OPTICKS, 1704` |
| A7-60 | Chip 'the instruments can differ' | PASS | Narration metaphor | — |
| A7-61–67 | Chips; ColourPathMap LIGHT/OBJECT/EYE/BRAIN/WORDS | PASS | Series structure, no factual claim | — |
| A7-68–71 | RisoPrint prism beam; chips 'white sunlight', 'every kind of ray' | NOTE | Newton's prism work (Phil. Trans. 1672; Opticks 1704) supports this. It is a stylised drawing | Optional: `ILLUSTRATION` |
| A7-72–76 | Sub-pixel footage; tag A SCREEN, UP CLOSE · TODAY; chips red/green/blue | PASS | LCD and OLED screens make white from red, green and blue sub-pixels (some OLEDs repeat green). Check the stock clip really shows RGB sub-pixels | — |
| A7-77/78 | Spectrum strip + three dots + "?" | PASS | Question only | — |
| A7-79–81 | Two drawn featureless people; one sky; labels | NOTE | Obviously drawn. The notes give two different label sets: "YOU and THEM" and "YOU and THE PERSON NEXT TO YOU" | Pick one: `YOU` / `THE PERSON NEXT TO YOU`. Optional `ILLUSTRATION` |
| A7-82–85 | YOUR BLUE / THEIR BLUE, a shade apart; tag NEXT · THREE NUMBERS | FIX | The swatches show an unknowable difference as if it were real. "NEXT · THREE NUMBERS" cannot be checked here; it must match the episode 2 plan | Add tag `ILLUSTRATION` to the swatches. Confirm the episode 2 hook before locking NEXT · THREE NUMBERS |
| A7-86 | 'live well.'; WHERE COLOUR LIVES · EPISODE 1 | PASS | — | — |

## Sources consulted
- SMG object record co8410957 (title, Y1997.6.38, 1844, Lit & Phil collection, CC0 / CC BY rights): https://collection.sciencemuseumgroup.org.uk/objects/co8410957/remains-of-john-daltons-eyes
- SMG Lit & Phil collection record co8410975 ("initially loaned"): https://collection.sciencemuseumgroup.org.uk/objects/co8410975/manchester-literary-philosophical-society-collection
- SMG search, object type "human eyes" (no image on the record): https://collection.sciencemuseumgroup.org.uk/search/objects/object_type/human-eyes
- Science and Industry Museum blog (donated 1997; Ransome, 28 July 1844): https://blog.scienceandindustrymuseum.org.uk/john-dalton-colour-blindness/
- PubMed 7863342 / doi:10.1126/science.7863342
- Young 1802, Wellcome b21037449 pp. 20–21 (OCR); Project Gutenberg #79490
- Local page images, read and OCR'd: young1807_v2_p315, young1802_p12, henry1854_p202/p203, newton_opticks1704_p90, dalton1793_meteorological_title, dalton1798_p28/p29/p30
- RCP "Inspiring physicians: Thomas Young"; MacTutor biography of Young
- BIPM SI Brochure, 9th edition
