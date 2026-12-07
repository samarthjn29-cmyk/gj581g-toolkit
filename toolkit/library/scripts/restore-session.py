#!/usr/bin/env python3
"""restore-session.py [ACT.json]  -- a fresh session's first command (Sam, 6 Dec 2026: "streamline the process").

Why: the made plates, graded scans, textures, reference frames, sounds and narration are not in git (Drive is their master), so
every fresh session found 20+ files missing and lost time working out where they were (WCL-E02 act 3 Gate 2 resend).
What it does:
  1  step "stage": prints ONE device_stage_files path list (G: Video Reference Library) for every file the act needs that is
     missing here, plus the texture kit and REF_frames.zip. Stage that list in a single call.
  2  step "install" (run again after staging): copies staged files into public/ under the repo names (SRC-### prefix dropped),
     unpacks the Texturelabs kit and REF_frames.zip, then lists what is still missing.
usage: python3 scripts/restore-session.py src/episodes/ep02-act03.json          # prints the stage list
       python3 scripts/restore-session.py src/episodes/ep02-act03.json --install"""
import glob, json, os, re, shutil, sys, zipfile
LIB = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(LIB)
G = r"G:\My Drive\Video Reference Library"
UP = "/mnt/user-data/uploads"
args = [a for a in sys.argv[1:] if not a.startswith("--")]
act = "\n".join(open(a).read() for a in args)   # every act given (7 Dec 2026: only the first was read)
install = "--install" in sys.argv
need = sorted(set(re.findall(r'"(public/[^"]+\.(?:jpg|jpeg|png|mp4|webp|mp3|wav|flac|woff2))"', act)))
miss = [f for f in need if not os.path.exists(f)]
# Drive names: sources are SRC-###_<repo name> in 11_Sources; narration, music and sounds sit in 12_Narration, 7_Music, 6_Sounds (zips for kits)
_r = json.load(open("src/registry/registry.json"))["assets"]
registry = list(_r.values()) if isinstance(_r, dict) else _r
by_path = {p: e["id"] for e in registry for p in e.get("paths", [])}
names = json.load(open("scripts/data/drive_names.json")) if os.path.exists("scripts/data/drive_names.json") else {}
stage, unresolved = [], []
for f in miss:
    i = by_path.get(f)
    if f.startswith("public/assets/sources/") and i and i.startswith("SRC-"):
        # the CURRENT Drive copy: a re-render is saved on Drive under a new name (never overwritten), and close-step.py
        # records it in drive_names.json; without the map the old copy would be fetched silently (7 Dec 2026)
        stage.append((f, f"{G}\\11_Sources\\{names[f]['drive'] if f in names else i + '_' + os.path.basename(f)}"))
    elif f.startswith("public/episodes/") or (i or "").startswith("NAR-"):
        unresolved.append((f, f"12_Narration (find {i})"))
    elif f.startswith("public/music/") or (i or "").startswith("MUS-"):
        unresolved.append((f, f"7_Music (find {i})"))
    elif f.startswith("public/sfx/"):
        unresolved.append((f, f"6_Sounds zip for {i} (SFX kits are .zip; unpack to {os.path.dirname(f)})"))
    else:
        unresolved.append((f, "not mapped"))
if not install:
    os.system("python3 scripts/close-step.py pending")   # unfinished Drive copies or register writes from last session
    paths = [d for _, d in stage] + [f"{G}\\8_Textures\\TEX-009_TexturelabsPaperWorldKit\\TEX-009_TexturelabsPaperWorldKit.zip", f"{G}\\REF_frames.zip"]
    print("STAGE THESE IN ONE device_stage_files CALL (<= 50 files; if a video is not found, its Drive copy may end in _720p):")
    print(json.dumps(paths, indent=1))
    print("\nNEEDS A FOLDER GRANT OR A LOOK (audio; not needed for stills):")
    for f, w in unresolved: print("  ", f, "->", w)
    print(f"\n{len(miss)} missing of {len(need)} referenced. Then run: python3 scripts/restore-session.py {args[0] if args else 'ACT.json'} --install")
    sys.exit(0)
n = 0
for dst, d in stage:
    b = os.path.basename(d.replace(chr(92), '/')); r, e = os.path.splitext(b)
    src = [g for d in (f"{UP}/11_Sources", f"{UP}/Video Reference Library/11_Sources") for g in glob.glob(f"{d}/{b}") + glob.glob(f"{d}/{r}_720p{e}")]   # whole-library grant stages under the folder name (7 Dec 2026)   # some Drive copies carry _720p (7 Dec 2026)
    if src: os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy(src[0], dst); n += 1
for z, to in [(f"{UP}/Video Reference Library/8_Textures/TEX-009_TexturelabsPaperWorldKit/TEX-009_TexturelabsPaperWorldKit.zip", "public/assets/textures/texturelabs"),
              (f"{UP}/Video Reference Library/REF_frames.zip", "/home/claude/reflib")]:
    if os.path.exists(z): zipfile.ZipFile(z).extractall(to); n += 1
kj = "public/assets/textures/texturelabs/kit.json"   # the kit zip carries an unregistered index the registry guard rejects (7 Dec 2026)
if os.path.exists(kj): os.remove(kj)
still = [f for f in miss if not os.path.exists(f)]
print(f"installed {n} items; still missing {len(still)}:"); [print("  ", f) for f in still]
