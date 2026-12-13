"""Demo builder for film_engine.py (test-film-engine.sh). Two recipes and a transition, PIL only."""
import numpy as np
from PIL import Image, ImageDraw
import film_engine as FE

W, H = 1920, 1080


@FE.recipe("card")
def card(shot):
    col = tuple(shot.params.get("colour", (230, 220, 200)))
    def render(t, d):
        im = Image.new("RGB", (W, H), col); dr = ImageDraw.Draw(im)
        x = int(200 + 1200 * FE.ease(t / d)); dr.ellipse((x, 440, x + 200, 640), fill=(38, 70, 160))
        return im
    return render, {"move": {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}}


@FE.recipe("page")
def page(shot):
    src = Image.open(shot.file(shot.row["files"][0])).convert("RGB").resize((W, H))
    t_mark = shot.word_t(shot.params["mark_word"])            # the underline lands on its word, wherever the line moves
    def render(t, d):
        s = 1.0 + 0.06 * FE.ease(t / d)
        im = src.resize((int(W * s), int(H * s))).crop((0, 0, W, H)); dr = ImageDraw.Draw(im)
        u = FE.ease((t - t_mark) / 0.4)
        if u > 0: dr.line((300, 700, 300 + int(900 * u), 700), fill=(38, 70, 160), width=10)
        return im
    return render, {"text": [{"kind": "underline", "anim": "words", "t_in": round(t_mark, 2), "t_out": round(t_mark + 0.4, 2), "box": [300, 680, 1200, 720], "spoken": shot.params["mark_word"]}]}

