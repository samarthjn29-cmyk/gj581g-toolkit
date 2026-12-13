"""Room frame v4 (Sam 13 Dec: no lamp; guitar inside the photo, in the far right corner; photo full screen).
The guitar is composited into the real room photo BEFORE printing, so it is printed as part of the photograph."""
import sys, os, subprocess, json
import numpy as np, cv2
from PIL import Image
from collage import duo, type_rgba, label, INK, OCHRE, SAGE, VERM, SERIF_I, SRC
from build_test import W, H, FPS, ease, XX, YY

DUR = 5.0; S = 2                                       # print at 2x so the push-in stays crisp
def compose():
    rm = np.asarray(Image.open("src/dl3/bengal.jpg").convert("RGB"), np.float32)
    rm = 255 * (rm / 255) ** 0.62                                     # lift the dark room so the print can hold it
    Y0 = 140; rm = rm[Y0:Y0 + 720].copy()                             # 1280x720, 16:9
    # guitar: flip so it leans into the right wall, straighten to ~10 deg, scale to the room (1 m ~ 150 px here)
    gt = np.asarray(Image.open(SRC("GuitareClassique5.png")).convert("RGBA"), np.float32)[:, :1300]
    ys, xs = np.where(gt[..., 3] > 10); gt = gt[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    gt = np.pad(gt, ((200, 200), (200, 200), (0, 0)))
    h, w = gt.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), -22, 1.0)      # source leans ~32 deg left
    gt = cv2.warpAffine(gt, M, (w, h)); gt = gt[:, ::-1]
    ys, xs = np.where(gt[..., 3] > 10); gt = gt[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 270 / gt.shape[0]; gt = cv2.resize(gt, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    gh, gw = gt.shape[:2]
    bx, by = 1066, 790 - Y0                                          # foot of the guitar, behind the basket
    x0, y0 = int(bx - gw / 2), int(by - gh)
    a = gt[..., 3:4] / 255; col = gt[..., :3]
    col = col * 0.55                                            # match the room's softer exposure
    col = cv2.GaussianBlur(col, (0, 0), 0.6); a = cv2.GaussianBlur(a[..., 0], (0, 0), 0.6)[..., None]
    out = rm.copy()
    # soft shadow on the wall, thrown right and a little up from light on the left
    sh = np.zeros(out.shape[:2], np.float32); sh[y0:y0 + gh, x0:x0 + gw] = a[..., 0]
    sh = cv2.warpAffine(sh, np.float32([[1, 0, 9], [0, 1, -2]]), (1280, 720)); sh = cv2.GaussianBlur(sh, (0, 0), 5) * 0.30
    out *= (1 - sh[..., None])
    reg = out[y0:y0 + gh, x0:x0 + gw]; out[y0:y0 + gh, x0:x0 + gw] = reg * (1 - a) + col * a
    # the basket stays in front: restore it from the photo
    bas = np.zeros(out.shape[:2], np.float32)
    cv2.fillPoly(bas, [np.array([[930, 712 - Y0], [1280, 690 - Y0], [1280, 720], [930, 720]], np.int32)], 1.0)
    hsv = cv2.cvtColor(rm.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    tan = np.ones(hsv.shape[:2], np.uint8)                          # the bed in front: the whole lower band      # the wicker is tan; the wall is near white
    tan = cv2.morphologyEx(tan, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)); tan = cv2.morphologyEx(tan, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    bas = bas * tan
    bas = cv2.GaussianBlur(bas, (0, 0), 1.0)[..., None]
    out = out * (1 - bas) + rm * bas
    gm = np.zeros(out.shape[:2], np.float32); gm[y0:y0 + gh, x0:x0 + gw] = a[..., 0]
    gm = gm * (1 - bas[..., 0])
    return out, (bx, by - gh * 0.55), gm

DUR = 7.0
def objects():
    """real cut-outs: a 1944 telegraph receipt with its TAXE stamp (public domain) and a mechanical alarm clock (public domain)"""
    rc = np.asarray(Image.open("src/dl3/receipt.jpg").convert("RGB"), np.float32)[8:-8, 8:-8]
    ck = np.asarray(Image.open("src/dl3/clock_cut.png").convert("RGBA"), np.float32)
    def paper(w_px, ang, seed):
        r = cv2.resize(rc, (int(w_px), int(w_px * rc.shape[0] / rc.shape[1])), interpolation=cv2.INTER_AREA)
        h, w = r.shape[:2]; pad = int(max(h, w) * 0.4)
        a = np.zeros((h + 2 * pad, w + 2 * pad), np.float32); a[pad:pad + h, pad:pad + w] = 1
        rgb = np.zeros((h + 2 * pad, w + 2 * pad, 3), np.float32); rgb[pad:pad + h, pad:pad + w] = r
        M = cv2.getRotationMatrix2D(((w + 2 * pad) / 2, (h + 2 * pad) / 2), ang, 1.0)
        # lie it down on the floor/table: squash vertically for the camera's angle
        M2 = np.float32([[1, 0, 0], [0, 0.55, (h + 2 * pad) * 0.225]])
        rgb = cv2.warpAffine(cv2.warpAffine(rgb, M, rgb.shape[1::-1]), M2, rgb.shape[1::-1]); a = cv2.warpAffine(cv2.warpAffine(a, M, a.shape[::-1]), M2, a.shape[::-1])
        ys, xs = np.where(a > 0.05); rgb = rgb[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; a = a[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        return duo(rgb, a, OCHRE, cell=7.0, gain=1.0, lift=0.05, spot_amt=0.35, margin=0, seed=seed)
    def clock(h_px):
        c = cv2.resize(ck, (int(h_px * ck.shape[1] / ck.shape[0]), int(h_px)), interpolation=cv2.INTER_AREA)
        return duo(c[..., :3], c[..., 3] / 255, OCHRE, cell=7.0, gain=1.0, lift=0.04, spot_amt=0.35, margin=0, seed=91)
    F = 3.0                                                          # crop px -> print px
    # (arrival time, object, foot position in crop px)
    return [
        (1.6, paper(95 * F, 12, 101), (1010, 720)),
        (2.2, paper(90 * F, -20, 102), (1150, 705)),
        (2.8, paper(100 * F, 35, 103), (420, 690)),
        (3.4, clock(70 * F), (150, 430)),
        (4.0, paper(70 * F, -8, 104), (1220, 690)),
        (4.5, paper(60 * F, 25, 105), (90, 470)),
        (5.0, paper(80 * F, -30, 106), (640, 700)),
        (5.5, paper(70 * F, 5, 107), (930, 700)),
    ]

def build():
    room, gpos, gm = compose()
    gmb = cv2.resize(gm, (W * S, H * S), interpolation=cv2.INTER_LINEAR)
    big = cv2.resize(room, (W * S, H * S), interpolation=cv2.INTER_CUBIC)
    xx = np.arange(W * S, dtype=np.float32)[None] / (W * S)
    sun = np.clip(1.25 - xx * 0.6, 0.6, 1.25)[..., None]              # daylight from the windows on the left
    day = big * sun
    dusk = big * 0.70 * np.array([1.0, 0.93, 0.80], np.float32)          # evening: dimmer and amber, not grey
    one = np.ones((H * S, W * S), np.float32)
    def pr(img, spot, amt, lift, seed=81): return duo(img, one, spot, cell=7.0, gain=1.0, lift=lift, spot_amt=amt, margin=0, seed=seed)[..., :3]
    p_day = pr(day, OCHRE, 0.50, 0.06); p_dusk = pr(dusk, OCHRE, 0.70, 0.0)
    g_day = pr(day, VERM, 0.85, 0.02); g_dusk = pr(dusk * 1.3, VERM, 0.90, 0.0)   # the guitar keeps its colour as the light goes
    p_day = p_day * (1 - gmb[..., None]) + g_day * gmb[..., None]
    p_dusk = p_dusk * (1 - gmb[..., None]) + g_dusk * gmb[..., None]
    objs = objects()
    gx, gy = gpos[0] * 1.5 * S, gpos[1] * 1.5 * S
    title = type_rgba("the guitar in the corner", SERIF_I, 76, INK, at=(110, 40))
    frames = []
    for f in range(int(DUR * FPS)):
        t = f / FPS; e = ease(t / DUR); dk = ease((t - 0.8) / (DUR - 1.2))   # the day goes as the shot goes
        z = 1.0 + 0.55 * e
        k = z / S; hw, hh = W / 2 / k, H / 2 / k
        cx = W * S / 2 + (gx - W * S / 2) * e; cy = H * S / 2 + (gy - H * S / 2) * e
        cx = min(max(cx, hw), W * S - hw); cy = min(max(cy, hh), H * S - hh)
        M = np.float32([[k, 0, W / 2 - cx * k], [0, k, H / 2 - cy * k]])
        pd = cv2.warpAffine(p_day, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        pn = cv2.warpAffine(p_dusk, M, (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
        fr = pd * (1 - dk) + pn * dk
        for (ta, ob, (ox, oy)) in objs:                              # the room fills up; each thing lands and stays
            if t < ta: continue
            land = min((t - ta) / 0.15, 1.0); sc = 1.0 + 0.06 * (1 - land)
            px, py = (ox * 3 - cx) * k + W / 2, (oy * 3 - cy) * k + H / 2
            ow, oh = max(2, int(ob.shape[1] * k * sc)), max(2, int(ob.shape[0] * k * sc))
            o = cv2.resize(ob, (ow, oh), interpolation=cv2.INTER_AREA)
            x0, y0 = int(px - ow / 2), int(py - oh)
            xa, ya, xb, yb = max(x0, 0), max(y0, 0), min(x0 + ow, W), min(y0 + oh, H)
            if xb <= xa or yb <= ya: continue
            oc = o[ya - y0:yb - y0, xa - x0:xb - x0]; a = oc[..., 3:4] / 255
            # soft contact shadow under it
            sh = cv2.GaussianBlur(cv2.warpAffine(np.ascontiguousarray(a[..., 0]), np.float32([[1, 0, 4 * k], [0, 1, 3 * k]]), (xb - xa, yb - ya)), (0, 0), 2.5 * k + 0.5)[..., None] * 0.35
            reg = fr[ya:yb, xa:xb] * (1 - sh)
            tint = (1 - dk) * 1.0 + dk * np.array([0.74, 0.68, 0.58], np.float32)
            fr[ya:yb, xa:xb] = reg * (1 - a) + oc[..., :3] * tint * a
        band = np.clip((150 - YY) / 30, 0, 1)[..., None] * (1 - ease(t / 2.0))
        fr = fr * (1 - band * 0.82) + np.array([247, 241, 226], np.float32) * band * 0.82
        ta_ = title.copy(); ta_[..., 3] *= (1 - ease(t / 2.0))
        fr = fr * (1 - ta_[..., 3:4] / 255) + ta_[..., :3] * (ta_[..., 3:4] / 255)
        gr = (np.random.default_rng(f + 9).random((H // 2, W // 2)).astype(np.float32) - 0.5)
        fr = fr + cv2.resize(gr, (W, H))[..., None] * 5
        tab = ease((t - 0.3) / 0.5); fr[1018:1062, 60:880] = fr[1018:1062, 60:880] * (1 - 0.9 * tab) + np.array([247, 241, 226]) * 0.9 * tab
        fr = label(fr, "a room in India, afternoon · photograph, 2013", t, (78, 1030), col=INK, size=20, t0=0.3)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); fr = build()
    if len(sys.argv) > 2:
        for i in (0, 75, 150, 209): Image.fromarray(fr[i]).save(f"{out}/rIN_{i:03d}.jpg", quality=90)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.004:d={DUR}", "-shortest", "-c:v", "libx264", "-crf", "17",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", f"{out}/TT_room_india.mp4"], stdin=subprocess.PIPE)
    for f in fr: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait()
    Image.fromarray(fr[0]).save(f"{out}/TT_room_india_start.jpg", quality=92); Image.fromarray(fr[-1]).save(f"{out}/TT_room_india_end.jpg", quality=92)
    json.dump(dict(film="THREE-TAXES", look="room-india", fps=FPS, shots=[dict(id="B5", t0=0, dur=DUR, text=[])]), open(f"{out}/room_meta.json", "w"))
