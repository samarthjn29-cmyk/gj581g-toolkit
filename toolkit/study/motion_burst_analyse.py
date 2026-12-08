"""Analyse a motion_burst.js capture (linocut motion study, 8 Dec 2026).
python3 motion_burst_analyse.py CAPTURE.json OUTDIR
Writes OUTDIR/<name>_sheet*.jpg (contact sheet of the timeline), <name>_burst<k>.jpg (every frame of each burst, with
the frame-to-frame change printed), and prints/returns a JSON summary:
  per burst: fps seen, hold-run lengths (1 = new drawing every frame 'on ones', 2 = 'on twos'...), share of frames that
  are new drawings, median share of the picture that changes between drawings (how much moves at once), mean change;
  timeline: cuts (big changes between 1-s samples), share of samples that are near-identical (holds), ink share
  (dark pixels), paper share (light pixels), colour count (distinct hue clusters with weight > 2%)."""
import base64, io, json, os, sys
import numpy as np
from PIL import Image, ImageDraw


def dec(u):
    return Image.open(io.BytesIO(base64.b64decode(u.split(",", 1)[1]))).convert("RGB")


def gray(im, w=160, h=90):
    return np.asarray(im.resize((w, h), Image.BILINEAR).convert("L"), float)


def colours(im):
    a = np.asarray(im.resize((96, 54)).convert("HSV"), float).reshape(-1, 3)
    sat = a[a[:, 1] > 60]
    if len(sat) < 20:
        return 0
    hist = np.bincount((sat[:, 0] // 16).astype(int), minlength=16) / len(a)
    return int((hist > 0.02).sum())


def main(path, out):
    d = json.load(open(path)); name = d["meta"]["name"]; os.makedirs(out, exist_ok=True)
    summ = {"name": name, "title": d["meta"]["title"], "dur": round(d["meta"]["dur"], 1), "h": d["meta"]["h"], "bursts": []}
    for k, b in enumerate(d["bursts"]):
        fr, seen = [], set()
        for t, u in b["frames"]:
            if t in seen: continue
            seen.add(t); fr.append((t, dec(u)))
        if len(fr) < 4:
            summ["bursts"].append({"t0": b["t0"], "frames": len(fr)}); continue
        ts = np.array([t for t, _ in fr]); fps = 1 / np.median(np.diff(ts))
        g = [gray(im) for _, im in fr]
        diffs = [np.abs(g[i] - g[i - 1]) for i in range(1, len(g))]
        md = np.array([x.mean() for x in diffs]); share = np.array([(x > 14).mean() for x in diffs])
        new = (md > 1.2) | (share > 0.004)
        runs, r = [], 1
        for n in new:
            if n: runs.append(r); r = 1
            else: r += 1
        runs.append(r)
        rh = np.bincount(np.clip(runs, 1, 6))[1:]
        summ["bursts"].append({"t0": round(b["t0"], 1), "fps": round(float(fps), 1), "frames": len(fr),
                               "new_drawing_share": round(float(new.mean()), 2),
                               "hold_runs_1to6plus": rh.tolist(),
                               "median_hold": float(np.median(runs)),
                               "moving_share_median": round(float(np.median(share[new])) if new.any() else 0, 3),
                               "moving_share_p90": round(float(np.percentile(share[new], 90)) if new.any() else 0, 3),
                               "big_jumps": int((share > 0.35).sum())})
        # strip: 12 per row, 160x90, label change share
        W, H = 200, 113; per = 12; rows = (len(fr) + per - 1) // per
        sh = Image.new("RGB", (W * per, (H + 14) * rows), "black"); dr = ImageDraw.Draw(sh)
        for i, (t, im) in enumerate(fr):
            x, y = (i % per) * W, (i // per) * (H + 14); sh.paste(im.resize((W, H)), (x, y))
            lab = f"{t:.2f}" + ("" if i == 0 else f" {share[i-1]*100:.0f}%{'*' if new[i-1] else ''}")
            dr.text((x + 3, y + H + 1), lab, fill=(255, 255, 0))
        sh.save(f"{out}/{name}_burst{k}.jpg", quality=72)
    S = [(t, dec(u)) for t, u in d["sheet"]]
    G = [gray(im) for _, im in S]
    ch = [float((np.abs(G[i] - G[i - 1]) > 14).mean()) for i in range(1, len(G))]
    cuts = [S[i][0] for i in range(1, len(G)) if ch[i - 1] > 0.35]
    lum = [np.asarray(im.convert("L"), float) for _, im in S]
    summ["timeline"] = {"samples": len(S), "step": round(S[1][0] - S[0][0], 2) if len(S) > 1 else None,
                        "big_changes": len(cuts), "big_changes_per_min": round(len(cuts) / (summ["dur"] / 60), 1),
                        "near_still_share": round(float(np.mean([c < 0.01 for c in ch])), 2),
                        "change_median": round(float(np.median(ch)), 3),
                        "ink_share_median": round(float(np.median([(l < 70).mean() for l in lum])), 2),
                        "paper_share_median": round(float(np.median([(l > 185).mean() for l in lum])), 2),
                        "hue_clusters_median": float(np.median([colours(im) for _, im in S]))}
    W, H, per = 240, 135, 8
    for k in range(0, len(S), 48):
        g_ = S[k:k + 48]; rows = (len(g_) + per - 1) // per
        sh = Image.new("RGB", (W * per, (H + 16) * rows), "black"); dr = ImageDraw.Draw(sh)
        for i, (t, im) in enumerate(g_):
            x, y = (i % per) * W, (i // per) * (H + 16); sh.paste(im.resize((W, H)), (x, y))
            dr.text((x + 3, y + H + 2), f"{int(t//60)}:{t%60:04.1f}", fill=(255, 255, 0))
        sh.save(f"{out}/{name}_sheet{k//48}.jpg", quality=72)
    json.dump(summ, open(f"{out}/{name}_summary.json", "w"), indent=1)
    print(json.dumps(summ))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
