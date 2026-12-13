"""Room frame v3 (Sam 13 Dec: v2 'empty and monotonous', wants depth).
A real 1950s living room (museum reconstruction, CC0) printed as a two-ink plate on the cream page;
the real guitar and lamp cut-outs stand in front of it and break out of its edge; the lamp comes on."""
import sys, os, subprocess, json
import numpy as np, cv2
from PIL import Image
import collage as C
from collage import duo, type_rgba, ground, grade, label, PAPER, INK, OCHRE, SAGE, VERM, SERIF_I, SRC
from build_test import W, H, FPS, ease, hexc, place, over, XX, YY

DUR = 5.0
def build():
    g = ground(5)
    # room plate: crop to the plate's shape, print in warm black over ochre
    rm = np.asarray(Image.open("src/dl2/s1280.jpg").convert("RGB"), np.float32)
    PW, PH = 1400, 784
    y0 = 40; crop = rm[y0:y0 + int(1280 * PH / PW), :]
    crop = cv2.resize(crop, (PW, PH), interpolation=cv2.INTER_AREA)
    crop = cv2.GaussianBlur(crop, (0, 0), 2.2)                         # the room sits behind the focus
    plate_day = duo(crop, np.ones((PH, PW), np.float32), SAGE, cell=5.0, gain=1.05, lift=0.10, spot_amt=0.55, margin=0, seed=71)
    plate_on = duo(crop, np.ones((PH, PW), np.float32), OCHRE, cell=5.0, gain=1.05, lift=0.10, spot_amt=0.70, margin=0, seed=71)
    # a white paper border round the print, like a plate tipped into a book
    def bordered(p):
        b = 22; out = np.zeros((PH + 2 * b, PW + 2 * b, 4), np.float32); out[...] = (*C.WHITE, 255)
        out[b:-b, b:-b] = p; return out
    plate_day, plate_on = bordered(plate_day), bordered(plate_on)
    # guitar (full figure) and lamp cut-outs
    gt = np.asarray(Image.open(SRC("GuitareClassique5.png")).convert("RGBA"), np.float32)[:, :1300]
    ys, xs = np.where(gt[..., 3] > 10); gt = gt[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 760 / gt.shape[0]; gt = cv2.resize(gt, None, fx=s, fy=s, interpolation=cv2.INTER_AREA); gt = np.pad(gt, ((24, 24), (24, 24), (0, 0)))
    guitar = duo(gt[..., :3], gt[..., 3] / 255, OCHRE, cell=5.5, gain=1.1, lift=0.05, margin=10, seed=41)
    lp = np.asarray(Image.open(SRC("lamp_cut.png")).convert("RGBA"), np.float32)
    ys, xs = np.where(lp[..., 3] > 10); lp = lp[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 700 / lp.shape[0]; lp = cv2.resize(lp, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); lp = np.pad(lp, ((24, 24), (24, 24), (0, 0)))
    lamp_off = duo(lp[..., :3], lp[..., 3] / 255, SAGE, cell=6.5, gain=0.8, margin=9, seed=51)
    lamp_on = duo(lp[..., :3], lp[..., 3] / 255, OCHRE, cell=6.5, gain=1.0, margin=9, seed=51)
    sg = np.zeros(lp.shape[:2], np.float32); sg[: int(lp.shape[0] * 0.40)] = 1; sg *= lp[..., 3] / 255
    shade_glow = np.dstack([np.ones(sg.shape + (1,), np.float32) * np.array([60, 40, 6], np.float32), cv2.GaussianBlur(sg, (0, 0), 3) * 255])
    title = type_rgba("the guitar in the corner", SERIF_I, 76, INK, at=(150, 30))
    PX, PY = W / 2 - 40, H / 2 + 70                                   # plate centre
    GX, GY = 520, 700                                                 # guitar: stands in front of the plate's lower-left edge
    LX, LY = 1640, 700                                                # lamp: close to camera, right
    frames = []
    for f in range(int(DUR * FPS)):
        t = f / FPS; e = ease(t / DUR); on = ease((t - 1.2) / 0.4)
        cam = (W / 2 + 24 * e, H / 2 + 6 * e, 1.0 + 0.03 * e)           # slow push; planes part with parallax
        fr = place(g, (W / 2, H / 2), 1.0, cam)
        fr = over(fr, place(title, (W / 2, H / 2), 1.0, cam))
        pp = place(plate_day * (1 - on) + plate_on * on, (PX, PY), 1.08, cam)
        fr = over(fr, pp, shadow=(6, 9, 9, 0.22))
        # light falls into the room print from the lamp side
        pool = np.exp(-(((XX - LX + 380) / 760) ** 2 + ((YY - LY + 80) / 520) ** 2) * 1.4)
        dusk = np.array([0.80, 0.80, 0.85], np.float32)
        warm = 1 + (pool * 0.26)[..., None] * np.array([1.0, 0.82, 0.48], np.float32)
        fr = fr * (dusk * (1 - on) + warm * on)
        gp = place(guitar, (GX, GY), 1.0, cam)
        sh = cv2.warpAffine(gp[..., 3] / 255, np.float32([[1, -0.18, -60], [0, 1, 10]]), (W, H))
        fr = fr * (1 - (cv2.GaussianBlur(sh, (0, 0), 10) * (0.10 + 0.16 * on))[..., None])          # its shadow falls on the print
        fr = over(fr, gp, shadow=(8, 12, 8, 0.25))
        if on < 1: fr = fr * (1 - (1 - on) * 0.10)                       # whole page a shade dimmer before the lamp
        lpic = lamp_off * (1 - on) + lamp_on * on
        lpp = place(lpic, (LX, LY), 0.86, cam)
        fr = over(fr, lpp, blur=2.2, shadow=(14, 16, 14, 0.30))         # foreground: a touch out of focus
        sgp = place(shade_glow, (LX, LY), 0.86, cam); fr = fr + sgp[..., :3] * (sgp[..., 3:4] / 255) * on * 0.45
        halo = np.exp(-(((XX - LX + 10) / 300) ** 2 + ((YY - LY + 230) / 170) ** 2)) * on
        fr = fr + halo[..., None] * np.array([18, 12, 2], np.float32)
        fr = grade(fr, t, (0.80, 0.40), 0.4 + 0.5 * on)
        fr = label(fr, "a living room, c. 1955 · museum reconstruction, Tokyo", t, (156, 122), col=INK, size=20, t0=0.3)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); fr = build()
    if len(sys.argv) > 2:
        for i in (0, 30, 60, 120): Image.fromarray(fr[i]).save(f"{out}/room_{i:03d}.jpg", quality=90)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.004:d={DUR}", "-shortest", "-c:v", "libx264", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", f"{out}/TT_room_v3.mp4"], stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    Image.fromarray(fr[int(len(fr) * 0.85)]).save(f"{out}/TT_room_v3.jpg", quality=92)
    json.dump(dict(film="THREE-TAXES", look="collage-room-v3", fps=FPS, shots=[dict(id="B3", t0=0, dur=DUR, text=[])]), open(f"{out}/room_meta.json", "w"))
