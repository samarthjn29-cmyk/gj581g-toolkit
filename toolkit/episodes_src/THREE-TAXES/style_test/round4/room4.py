"""Room frame v4 (Sam 13 Dec: no lamp; guitar inside the photo, in the far right corner; photo full screen).
The guitar is composited into the real room photo BEFORE printing, so it is printed as part of the photograph."""
import sys, os, subprocess, json
import numpy as np, cv2
from PIL import Image
from collage import duo, type_rgba, label, INK, OCHRE, SAGE, VERM, SERIF_I, SRC
from build_test import W, H, FPS, ease, XX, YY

DUR = 5.0; S = 2                                       # print at 2x so the push-in stays crisp
def compose():
    rm = np.asarray(Image.open("src/dl2/s1280.jpg").convert("RGB"), np.float32)
    Y0 = 40; rm = rm[Y0:Y0 + 720].copy()                             # 1280x720, 16:9
    # guitar: flip so it leans into the right wall, straighten to ~10 deg, scale to the room (1 m ~ 150 px here)
    gt = np.asarray(Image.open(SRC("GuitareClassique5.png")).convert("RGBA"), np.float32)[:, :1300]
    ys, xs = np.where(gt[..., 3] > 10); gt = gt[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    gt = np.pad(gt, ((200, 200), (200, 200), (0, 0)))
    h, w = gt.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), -22, 1.0)      # source leans ~32 deg left
    gt = cv2.warpAffine(gt, M, (w, h)); gt = gt[:, ::-1]
    ys, xs = np.where(gt[..., 3] > 10); gt = gt[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 200 / gt.shape[0]; gt = cv2.resize(gt, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    gh, gw = gt.shape[:2]
    bx, by = 912, 556 - Y0                                          # foot of the guitar, behind the basket
    x0, y0 = int(bx - gw / 2), int(by - gh)
    a = gt[..., 3:4] / 255; col = gt[..., :3]
    col = col * 0.92                                            # match the room's softer exposure
    col = cv2.GaussianBlur(col, (0, 0), 0.6); a = cv2.GaussianBlur(a[..., 0], (0, 0), 0.6)[..., None]
    out = rm.copy()
    # soft shadow on the wall, thrown right and a little up from light on the left
    sh = np.zeros(out.shape[:2], np.float32); sh[y0:y0 + gh, x0:x0 + gw] = a[..., 0]
    sh = cv2.warpAffine(sh, np.float32([[1, 0, 9], [0, 1, -2]]), (1280, 720)); sh = cv2.GaussianBlur(sh, (0, 0), 5) * 0.30
    out *= (1 - sh[..., None])
    reg = out[y0:y0 + gh, x0:x0 + gw]; out[y0:y0 + gh, x0:x0 + gw] = reg * (1 - a) + col * a
    # the basket stays in front: restore it from the photo
    bas = np.zeros(out.shape[:2], np.float32)
    cv2.fillPoly(bas, [np.array([[850, 530 - Y0], [960, 530 - Y0], [960, 640 - Y0], [850, 640 - Y0]], np.int32)], 1.0)
    hsv = cv2.cvtColor(rm.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    tan = ((hsv[..., 1] > 60) | (hsv[..., 2] < 70)).astype(np.uint8)   # the blue game box is saturated or dark; the wall is pale      # the wicker is tan; the wall is near white
    tan = cv2.morphologyEx(tan, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); tan = cv2.morphologyEx(tan, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    bas = bas * tan
    bas = cv2.GaussianBlur(bas, (0, 0), 1.0)[..., None]
    out = out * (1 - bas) + rm * bas
    gm = np.zeros(out.shape[:2], np.float32); gm[y0:y0 + gh, x0:x0 + gw] = a[..., 0]
    gm = gm * (1 - bas[..., 0])
    return out, (bx, by - gh * 0.55), gm

def build():
    room, gpos, gm = compose()
    gmb = cv2.resize(gm, (W * S, H * S), interpolation=cv2.INTER_LINEAR)
    big = cv2.resize(room, (W * S, H * S), interpolation=cv2.INTER_CUBIC)
    lamp = np.exp(-(((np.arange(W * S)[None] - 900 * 1.5 * S) / (260 * S)) ** 2 + ((np.arange(H * S)[:, None] - 80 * 1.5 * S) / (200 * S)) ** 2))
    dusk = big * 0.78; dusk[..., 2] *= 1.04
    lit = big * (1 + lamp[..., None] * 0.25)
    one = np.ones((H * S, W * S), np.float32)
    p_dusk = duo(dusk, one, SAGE, cell=7.0, gain=1.0, lift=0.02, spot_amt=0.55, margin=0, seed=81)[..., :3]
    p_lit = duo(lit, one, OCHRE, cell=7.0, gain=1.0, lift=0.04, spot_amt=0.40, margin=0, seed=81)[..., :3]
    # the one thing in colour: the guitar takes the vermilion spot at full strength (present-day photo, so allowed)
    g_lit = duo(lit, one, VERM, cell=7.0, gain=1.0, lift=0.02, spot_amt=0.85, margin=0, seed=81)[..., :3]
    p_lit = p_lit * (1 - gmb[..., None]) + g_lit * gmb[..., None]
    p_dusk2 = duo(dusk, one, VERM, cell=7.0, gain=1.0, lift=0.02, spot_amt=0.45, margin=0, seed=81)[..., :3]
    p_dusk = p_dusk * (1 - gmb[..., None]) + p_dusk2 * gmb[..., None]
    gx, gy = gpos[0] * 1.5 * S, gpos[1] * 1.5 * S                       # guitar in print pixels
    title = type_rgba("the guitar in the corner", SERIF_I, 76, INK, at=(110, 40))
    frames = []
    for f in range(int(DUR * FPS)):
        t = f / FPS; e = ease(t / DUR); on = ease((t - 1.0) / 0.6)
        z = 1.0 + 0.85 * e                                           # push from the whole room into the corner
        k = z / S
        hw, hh = W / 2 / k, H / 2 / k
        cx = W * S / 2 + (gx - W * S / 2) * e; cy = H * S / 2 + (gy - H * S / 2) * e
        cx = min(max(cx, hw), W * S - hw); cy = min(max(cy, hh), H * S - hh)
        M = np.float32([[k, 0, W / 2 - cx * k], [0, k, H / 2 - cy * k]])
        pd = cv2.warpAffine(p_dusk, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        pl = cv2.warpAffine(p_lit, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        fr = pd * (1 - on) + pl * on
        # a paper-white band at the top carries the title like a book page
        band = np.clip((150 - YY) / 30, 0, 1)[..., None] * (1 - e)
        fr = fr * (1 - band * 0.82) + np.array([247, 241, 226], np.float32) * band * 0.82
        ta = title.copy(); ta[..., 3] *= (1 - e)
        fr = fr * (1 - ta[..., 3:4] / 255) + ta[..., :3] * (ta[..., 3:4] / 255)
        gr = (np.random.default_rng(f + 9).random((H // 2, W // 2)).astype(np.float32) - 0.5)
        fr = fr + cv2.resize(gr, (W, H))[..., None] * 5
        tab = ease((t - 0.3) / 0.5); fr[1018:1062, 60:880] = fr[1018:1062, 60:880] * (1 - 0.9 * tab) + np.array([247, 241, 226]) * 0.9 * tab
        fr = label(fr, "a living room, c. 1955 · museum reconstruction, Tokyo", t, (78, 1030), col=INK, size=20, t0=0.3)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); fr = build()
    if len(sys.argv) > 2:
        for i in (0, 60, 149): Image.fromarray(fr[i]).save(f"{out}/r4_{i:03d}.jpg", quality=90)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.004:d={DUR}", "-shortest", "-c:v", "libx264", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", f"{out}/TT_room_v4.mp4"], stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    Image.fromarray(fr[0]).save(f"{out}/TT_room_v4_start.jpg", quality=92); Image.fromarray(fr[-1]).save(f"{out}/TT_room_v4_end.jpg", quality=92)
    json.dump(dict(film="THREE-TAXES", look="room-v4", fps=FPS, shots=[dict(id="B4", t0=0, dur=DUR, text=[])]), open(f"{out}/room_meta.json", "w"))
