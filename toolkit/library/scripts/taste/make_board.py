#!/usr/bin/env python3
"""Build Sam's taste board images from TASTE_BOARD.json (13 Dec 2026).

usage: make_board.py TASTE_BOARD.json PROJECT_FILES_DIR FONT_DIR OUT_DIR
Each entry with a 'grab' is cut from a cut (video + t), a sheet (image + box) or a whole image, then laid
out as two sheets: board_keep.jpg (approved / liked) and board_reject.jpg (rejected), each tile with its
id and Sam's words. The Sam reviewer reads these two sheets plus the 'never' list; nothing else.
"""
import sys, os, json, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

board_p, PF, FONTS, OUT = sys.argv[1:5]
os.makedirs(os.path.join(OUT, 'tiles'), exist_ok=True)
B = json.load(open(board_p))
TW, TH, CAP = 640, 360, 150
mono = ImageFont.truetype(os.path.join(FONTS, 'ibm-plex-mono-latin-500-normal.ttf'), 22)
serif = ImageFont.truetype(os.path.join(FONTS, 'fraunces-latin-400-italic.ttf'), 22)

def grab(e):
    g = e['grab']; p = os.path.join(PF, g['file']); out = os.path.join(OUT, 'tiles', e['id'] + '.jpg')
    if 't' in g:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(g['t']), '-i', p, '-frames:v', '1', out], check=True)
        im = Image.open(out)
    else:
        im = Image.open(p)
        if 'box' in g: im = im.crop(tuple(g['box']))
    im = im.convert('RGB').resize((TW, TH), Image.LANCZOS); im.save(out, quality=88); return im

def sheet(entries, title, col, name):
    cols = 4; rows = (len(entries) + cols - 1) // cols
    S = Image.new('RGB', (cols * (TW + 20) + 20, rows * (TH + CAP + 20) + 90), (24, 23, 24)); d = ImageDraw.Draw(S)
    d.text((24, 26), title, font=ImageFont.truetype(os.path.join(FONTS, 'fraunces-latin-600-normal.ttf'), 40), fill=col)
    for i, e in enumerate(entries):
        x = 20 + (i % cols) * (TW + 20); y = 90 + (i // cols) * (TH + CAP + 20)
        S.paste(grab(e), (x, y)); d.rectangle((x, y, x + TW - 1, y + TH - 1), outline=col, width=4)
        d.rectangle((x, y, x + 86, y + 34), fill=col); d.text((x + 8, y + 5), e['id'], font=mono, fill=(20, 20, 20))
        d.text((x, y + TH + 8), f"{e['film']} {e['where']}"[:52], font=mono, fill=(200, 196, 186))
        q = textwrap.wrap('“' + e['sam'] + '”', 54)[:4]
        d.multiline_text((x, y + TH + 38), '\n'.join(q), font=serif, fill=(236, 230, 214), spacing=4)
    S.save(os.path.join(OUT, name), quality=86); print(name, len(entries))

frames = [e for e in B['frames'] if 'grab' in e]
sheet([e for e in frames if e['verdict'] == 'keep'], 'Sam kept / approved', (120, 200, 120), 'board_keep.jpg')
sheet([e for e in frames if e['verdict'] == 'reject'], 'Sam rejected', (230, 90, 80), 'board_reject.jpg')
