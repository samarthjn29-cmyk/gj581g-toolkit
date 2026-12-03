#!/usr/bin/env python3
"""What is behind the subject, per shot (Sam, 3 Dec 2026: "still a lot of our frames only have just colors in the
background. I don't think other 6 channels use just colors"). Reads the act JSON (one entry per shot) and sorts each
shot's ground into:
  PICTURE  a map, footage, an art plate, a blurred copy of a real photo, a collage of real sources, a real place or
           period photo (ground kinds blur / collage / photo / map / footage, or a scene component with its own world)
  DESK     plain paper (dark, off-white, desk, theme) under a document or page: allowed for documents
  COLOUR   a coloured paper stock or flat colour field with nothing on it (navy, teal, oxblood, mustard, ...)
Act rules (from the six channels: maps, photos, footage and collages carry their grounds; PolyMatter's flat colour
field only behind charts and icon cards, with a grid):
  PICTURE >= 60% of shots; COLOUR <= 20% and never two shots in a row; DESK + COLOUR <= 40%.
usage: ground-mix-check.py ACT.json        exit 1 on a FAIL"""
import json, sys
SCENE = {"LinocutPlate", "FootagePlate", "TravellingMap", "MapStage", "LayerStage", "ObjectStory", "LensDive",
         "MechanismStage", "CinemaFX", "Photo25D", "EyeDissection", "ScreenprintPlate", "ArtPlate"}
PIC_KINDS = {"blur", "collage", "photo", "map", "footage", "art", "plate", "image", "video"}
COLOUR_STOCKS = {"navy", "teal", "oxblood", "mustard", "prussian", "signal", "red", "green", "blue", "colour", "color",
                 "rose", "forest", "saffron", "field"}
act = json.load(open(sys.argv[1])); shots = []; seen = set()
for b in act["beats"]:
    sid = b.get("shot") or b.get("id")
    if sid in seen: continue
    seen.add(sid)
    g = b.get("ground") or (b.get("props") or {}).get("ground") or {}
    kind = (g.get("kind") or "").lower(); stock = (g.get("stock") or "").lower()
    if kind in PIC_KINDS or (not g and b.get("component") in SCENE) or g.get("srcId") or g.get("file"):
        cls = "PICTURE"
    elif kind == "field" or stock in COLOUR_STOCKS:
        cls = "COLOUR"
    else:
        cls = "DESK"
    shots.append((sid, cls, b.get("component"), kind or "-", stock or "-"))
n = len(shots); cnt = {c: sum(s[1] == c for s in shots) for c in ("PICTURE", "DESK", "COLOUR")}
for s in shots: print(f"{s[1]:8} {s[0]:12} {s[2] or '-':20} kind={s[3]} stock={s[4]}")
fails = []
if cnt["PICTURE"] < 0.6 * n: fails.append(f"picture grounds {cnt['PICTURE']}/{n} ({100*cnt['PICTURE']//n}%), need 60%")
if cnt["COLOUR"] > 0.2 * n: fails.append(f"colour-field grounds {cnt['COLOUR']}/{n}, max 20%")
if cnt["DESK"] + cnt["COLOUR"] > 0.4 * n: fails.append(f"paper grounds (desk + colour) {cnt['DESK'] + cnt['COLOUR']}/{n}, max 40%")
for a, b in zip(shots, shots[1:]):
    if a[1] == b[1] == "COLOUR": fails.append(f"colour field twice in a row: {a[0]} -> {b[0]}")
for f in fails: print("FAIL:", f)
print(f"ground mix: picture {cnt['PICTURE']}, desk {cnt['DESK']}, colour {cnt['COLOUR']} of {n} shots; {'FAIL' if fails else 'ok'}")
sys.exit(1 if fails else 0)
