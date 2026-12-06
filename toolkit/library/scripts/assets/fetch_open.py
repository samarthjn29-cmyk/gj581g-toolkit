#!/usr/bin/env python3
"""Search and stage openly licensed pictures (Sam, 6 Dec 2026: gather from online sources; he cannot shoot). Only allowed licences are kept.
  python3 scripts/assets/fetch_open.py wellcome "retina cones" [--n 8]       Wellcome Collection API, licence filtered (pdm, cc0, cc-by)
  python3 scripts/assets/fetch_open.py commons  "Fraunhofer lines spectrum" [--n 8]   Wikimedia Commons (paced, 2 s between calls)
  python3 scripts/assets/fetch_open.py ia IDENTIFIER                         one Internet Archive item's files list (pick a file, then --get)
Add --get to download each hit to STAGE (default /tmp/asset_stage) and append it to STAGE/manifest.json with licence, author and source url,
which register_rows.py turns into Master_Asset_Registry rows. Never downloads a licence outside ALLOWED (no NC, ND or SA)."""
import argparse, json, os, re, sys, time, urllib.parse, urllib.request
UA = "MildAstonishmentResearch/1.0 (educational video research)"
ALLOWED = {"pdm", "cc0", "cc-by", "public domain", "cc0 1.0", "cc by 4.0", "cc by 3.0", "cc by 2.0", "cc by 2.5", "pdm 1.0", "public domain mark", "pd"}

def get(url, binary=False, tries=4):
    for i in range(tries):
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60); d = r.read(); return d if binary else json.loads(d)
        except Exception as e:
            if "429" in str(e) or "503" in str(e): time.sleep(8 * (i + 1)); continue
            raise
    raise RuntimeError("rate-limited: " + url)

def ok(lic): l = (lic or "").lower().strip(); return l in ALLOWED or l.startswith("public domain") or l in ("cc by", "attribution")

def wellcome(q, n):
    u = "https://api.wellcomecollection.org/catalogue/v2/images?" + urllib.parse.urlencode({"query": q, "locations.license": "pdm,cc0,cc-by", "pageSize": n})
    out = []
    for x in get(u)["results"]:
        loc = x["locations"][0]; lic = loc["license"]["id"]
        if not ok(lic): continue
        base = loc["url"]                                   # IIIF image url; full-size via /full/full/0/default.jpg
        out.append({"id": x["id"], "title": x["source"]["title"], "licence": lic, "author": "; ".join(c.get("label", "") for c in x["source"].get("contributors", [])[:2] if isinstance(c, dict)) or "Wellcome Collection",
                    "page": "https://wellcomecollection.org/works/" + x["source"]["id"], "file_url": base.replace("/info.json", "") + "/full/!2400,2400/0/default.jpg", "source": "Wellcome Collection"})
    return out

def commons(q, n):
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({"action": "query", "format": "json", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q + " filetype:bitmap|drawing",
        "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 2400, "iiextmetadatafilter": "LicenseShortName|Artist"})
    out = []
    for p in get(u).get("query", {}).get("pages", {}).values():
        i = p["imageinfo"][0]; m = i.get("extmetadata", {}); lic = m.get("LicenseShortName", {}).get("value", "")
        if not ok(lic) or i["mime"] not in ("image/jpeg", "image/png", "image/tiff"): continue
        out.append({"id": p["title"].replace("File:", ""), "title": p["title"], "licence": lic, "author": re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip() or "Wikimedia Commons",
                    "page": "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(p["title"].replace(" ", "_")), "file_url": i.get("thumburl") or i["url"], "source": "Wikimedia Commons", "px": [i["width"], i["height"]]})
    time.sleep(2); return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("src", choices=["wellcome", "commons", "ia"]); ap.add_argument("query"); ap.add_argument("--n", type=int, default=8)
    ap.add_argument("--get", action="store_true"); ap.add_argument("--stage", default="/tmp/asset_stage"); a = ap.parse_args()
    if a.src == "ia":
        for f in get("https://archive.org/metadata/" + a.query).get("files", []):
            print(f.get("name"), f.get("format"), f.get("size")); 
        return
    hits = (wellcome if a.src == "wellcome" else commons)(a.query, a.n)
    for h in hits: print(h["licence"], "|", h["title"][:70], "|", h["author"][:30], "|", h["page"])
    if a.get:
        os.makedirs(a.stage, exist_ok=True); mf = os.path.join(a.stage, "manifest.json"); M = json.load(open(mf)) if os.path.exists(mf) else []
        for h in hits:
            fn = re.sub(r"[^A-Za-z0-9._-]", "_", h["id"]).rsplit(".", 1)[0][:60] + ".jpg"; path = os.path.join(a.stage, fn)
            try:
                data = get(h["file_url"], binary=True)
                # only a real picture is saved (6 Dec 2026: a Commons 429 page was saved as .jpg and committed)
                if len(data) < 20000 or not (data[:3] == b"\xff\xd8\xff" or data[:8] == b"\x89PNG\r\n\x1a\n" or data[:4] in (b"II*\x00", b"MM\x00*")):
                    raise RuntimeError(f"not a picture ({len(data)} bytes, starts {data[:12]!r})")
                open(path, "wb").write(data)
            except Exception as e: print("skip", h["title"][:50], e); continue
            M.append({**h, "file": path}); print("saved", path); time.sleep(2)
        json.dump(M, open(mf, "w"), indent=1)

main()
