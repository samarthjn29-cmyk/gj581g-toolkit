# One-film beat ledger: every load-bearing beat of E1-E4 once, priced at 160 wpm.
# words = what the beat needs in the film (E1/E2 beats priced from their locked word counts, trimmed of recaps;
# E3/E4 priced from the plan Doc's act lists against comparable E1/E2 beats). keep: core / option / cut
B = [
# (chapter, beat, source, words_in_source, words_in_film, keep)
("1 Pink","Kendal 1792: geranium sky-blue by day, red by candle; only his brother agrees","E1 a1,a2",330,150,"core"),
("1 Pink","Stockings 'red as a cherry' (biography, may have grown)","E1 a2-06..09",110,70,"core"),
("1 Pink","How common: about 8 in 100 men of European descent; you could be one","E1 a2-11..13, E2 a4-37..40",230,90,"core"),
("1 Pink","Manchester 1794 paper: laurel leaf = sealing-wax; prism shows two or three colours","E1 a3-01..07, E2 a5-06",300,150,"core"),
("1 Pink","His theory: a blue-tinted vitreous humour; blue-glass analogy; asks for his eyes to be examined","E1 a3-08..14, E2 a1-06,a1-21",330,150,"core"),
("2 Light","Newton 1666: shutter hole, prism, long band; crucial experiment; white rebuilt","E1 a4-01..12",330,220,"core"),
("2 Light","'The rays ... are not coloured' (Opticks 1704); objects choose from the light; candle has less blue","E1 a5-01..08, E2 a7-08..51",330,170,"core"),
("2 Light","Seven colours and the musical scale (indigo)","E1 a5-09..10",50,0,"cut"),
("2 Light","Hooke row, Phil Trans 1672","E1 a4-14..15",70,0,"cut"),
("3 Eyes","1844: last diary line, death, Ransome; fluids into watch-glasses, 'perfectly pellucid'; lens yellow","E1 a6-01..08, E2 a1-22..26",330,190,"core"),
("3 Eyes","Ransome looks through the eye at scarlet and green: 'as great as ever'; your guess","E1 a6-09..13",100,90,"core"),
("3 Eyes","Brewster: 'sensorial or perceptive power'; funeral; the eyes kept dry, not thrown away","E1 a6-14..18, E2 a1-27..29",220,110,"core"),
("3 Eyes","The shelf: Dalton hall, Lit & Phil, air raids, Science Museum Group","E1 a7-01, E2 a2-02..04",110,60,"core"),
("3 Eyes","Daltonism, daltonisme, the dalton unit","E1 a7-06..07",70,40,"option"),
("4 Signals","Wilson 1855, railway and ship signals; Maxwell's top and 'specimen' letter","E2 a2-05..14",190,130,"core"),
("4 Signals","Lagerlunda crash, Holmgren's wool test, later doubt","E2 a2-15..23",140,110,"core"),
("5 Three","Young's problem: countless colours, one spot; just three kinds","E2 a3-04..11, a7-02..03",190,140,"core"),
("5 Three","Your screen's yellow: no yellow dot, red + green looks identical (metamer); Maxwell: a prism can split it","E2 a3-01..03,12..20",230,170,"core"),
("5 Three","Cones L M S, broad bands; three numbers; same numbers look the same","E2 a3-21..33",250,180,"core"),
("5 Three","Irony: Young's idea is what proves Young wrong","E2 a2-31..35",70,50,"core"),
("6 Speck","1986 Nathans: L and M genes side by side on X","E2 a2-24..26",50,50,"core"),
("6 Speck","Hunt 1995: a speck, PCR as photocopier, three answers to contamination (counter), absence hard to fake","E2 a4-50..16, a1-01..14",300,220,"core"),
("6 Speck","Young's own words; the page: L rises, M never does; deuteranope; Young right about three, wrong about which","E2 a4-64..31",230,170,"core"),
("6 Speck","X-linked: why men; pick a dozen men","E2 a4-61..40",120,70,"core"),
("6 Speck","The fold: two numbers fold colours; grey point; candle tips the geranium red; simulation; modern deuteranope agrees","E2 a5-50..34",400,260,"core"),
("6 Speck","His silk-thread booklet; Werner's Nomenclature","E2 a5-08..05",110,40,"option"),
("6 Speck","The limit: we can compute the fold, not how it felt","E2 a5-35..38",70,60,"core"),
("7 Brain","Afterimage test (stare at the dot, white, opposite colour) - your brain makes a colour","E2 a7-19a..30",210,160,"core"),
("7 Brain","Hering 1870s: no reddish green; opposed pairs; Hurvich and Jameson 1950s measure them","plan E3 act 3 (new)",0,230,"core"),
("7 Brain","Land late 1950s: colour from two filtered images; Mondrian boards; constancy","plan E3 act 1 (new)",0,250,"core"),
("7 Brain","The dress 2015: brains guess the light; nobody wrong; your red my red returns","plan E3 act 2 (new)",0,300,"core"),
("7 Brain","Magenta: no magenta light; the brain joins the ends","plan E3 act 4 (new)",0,150,"option"),
("8 Olo","Other numbers: birds' fourth cone, UV flower; a human tetrachromat; mantis shrimp 12 yet worse","plan E4 acts 1-3 (new)",0,350,"option"),
("8 Olo","Olo 2025: cones mapped, laser at M alone, five people, 'unprecedented saturation', 0-1-0, partial, disputed, screen can't show it","E2 a6 + plan E4 act 4",250,330,"core"),
("8 Olo","Payoff: olo is the cone Dalton never had; made by changing which cones, not the light","E2 a6-53..54 + plan",40,70,"core"),
("9 Ending","Your red, my red: Locke 1690; what science can and can't say; back to Kendal; Dalton's own words","E1 a7-08..13, E2 a7-54..31, plan E4",400,230,"core"),
("9 Ending","Keeper: the candle dare tonight","plan E4",0,40,"core"),
("Glue","Opening hook + roadmap + scope line (U9)","new",0,170,"core"),
("Glue","Chapter bridges and re-hooks at 8 turns (about 25 words each)","new",0,200,"core"),
]
WPM=160
def tot(keep): return sum(b[4] for b in B if b[5] in keep)
src=sum(b[3] for b in B)
print("E1+E2 locked words 6559 (3092+3467); beats here carry",src,"of them before trimming")
from collections import OrderedDict
ch=OrderedDict()
for b in B:
    if b[5]=="core": ch[b[0]]=ch.get(b[0],0)+b[4]
for k,v in ch.items(): print(f"{k:10s} {v:5d} words {v/WPM:5.1f} min")
for name,keep in [("core",{"core"}),("core+options",{"core","option"})]:
    w=tot(keep); print(f"{name}: {w} words = {w/WPM:.1f} min at {WPM} wpm; +3% pauses/holds = {w/WPM*1.03:.1f} min")
import csv
with open('WCL-FILM_beat_ledger.csv','w',newline='') as f:
    c=csv.writer(f); c.writerow(['chapter','beat','source','words_in_source','words_in_film','keep','minutes'])
    for b in B: c.writerow(list(b)+[round(b[4]/WPM,2)])
