#!/usr/bin/env python3
"""Hear the room (SFX-029 PeriodRoom; Sam, 7 Dec 2026: "Build hear the room", from the weekly creative sweep's craft pick).
A small sound (a watch tick, a page, a step) is placed inside a real room of the time by convolving it with an impulse
response measured in that room. The 1844 scenes get a Georgian room; the present-day scenes stay dry. The ear hears the
century change before the eye does.

Rules (also in the registry row): only foley goes through a room, never Sam's voice and never the music bed; a room is
"a room of the time", never named on screen as the real room of the story; the room changes only on a cut between
centuries, at most one room change per act.

Rooms: the Commissioner's House, Chatham Historic Dockyard (built 1704; panelled Georgian rooms), measured by the Sonic
Palimpsest project (University of Kent / Greenwich), DPA 4061 stereo pair, 48 kHz, CC BY 4.0
(https://research.kent.ac.uk/sonic-palimpsest/impulse-responses/). Credit line for the description:
"Room acoustics: Sonic Palimpsest impulse response library (University of Kent), CC BY 4.0."

  fetch                       download the Sonic Palimpsest IR library once and copy the rooms into public/sfx/ir/
                              (public/sfx is not in git; run on each machine). Writes public/sfx/ir/rooms.json.
  rooms                       list the rooms with their measured decay time.
  one IN OUT [--room drawing] [--wet -6] [--lufs -20]
                              IN levelled to --lufs as sfx-prep.py does (so a cue's volumeDb means the same as for the
                              dry kit file), then the room added at --wet dB (energy of the room's reverb against the
                              direct sound: -3 far away, -6 default (a close sound in a real room), -10 a hint). The tail is kept (the file gets longer
                              by up to the room's decay). Output: 48 kHz stereo WAV in public/sfx/rooms/ by convention,
                              named <dry name>__<room>.wav.
  batch DIR_OR_FILES... --out public/sfx/rooms [--room drawing] [--wet -6]
                              the same for many files.
"""
import argparse, glob, json, os, subprocess, sys, tempfile, zipfile, shutil
import numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.dirname(HERE)
IR_DIR = os.path.join(LIB, "public", "sfx", "ir")
KENT_ZIP = "https://drive.usercontent.google.com/download?id=1utDu8wCdpj6fj0AlXNMXMIeWgn93arEF&export=download&confirm=t"
CH = "06_Commissioners_House/DPA4061-Stereo-48K-BURST/"
ROOMS = {  # name: (file in the Kent zip, what it is)
    "drawing": (CH + "06c_CHouse-1stFl_DrawingRoom_DPA4061-Stereo-48K-BURST.wav", "first-floor drawing room, panelled"),
    "billiard": (CH + "06b_CHouse-GF_BilliardRoom_DPA4061-Stereo-48K-BURST.wav", "ground-floor billiard room"),
    "bedroom": (CH + "06e_CHouse-2ndFl_LargeBedRoom_DPA4061-Stereo-48K-BURST.wav", "second-floor large bedroom (longest decay)"),
    "dressing": (CH + "06f_CHouse-2ndFl_AdmiralsDressingRoom_DPA4061-Stereo-48K-BURST.wav", "admiral's dressing room (small)"),
    "landing": (CH + "06d_CHouse-2ndFl_Landing_DPA4061-Stereo-48K-BURST.wav", "second-floor landing (stairwell)"),
    "cellar": (CH + "06a_CHouse-Cellar_DPA4061-Stereo-48K-BURST.wav", "brick cellar (short, close)"),
}
CREDIT = "Room acoustics: Sonic Palimpsest impulse response library (University of Kent), CC BY 4.0."


def load(p, ch=1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).astype(np.float64).reshape(-1, ch)


def lufs_of(x):
    """Integrated loudness and true peak of a mono or stereo signal (ffmpeg ebur128; short sounds padded)."""
    x = x.reshape(len(x), -1)
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        tmp = f.name
    wavfile.write(tmp, SR, np.concatenate([x, np.zeros((int(0.4 * SR), x.shape[1]))]).astype(np.float32))
    o = subprocess.run(["ffmpeg", "-nostats", "-i", tmp, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    os.unlink(tmp)
    j = json.loads(o[o.rindex("{"): o.rindex("}") + 1])
    return float(j["input_i"]), float(j["input_tp"])


def prep_ir(x):
    """A stereo IR, ready to add a room: start at the direct sound, direct sound removed (the dry signal carries it),
    cut where the decay meets the noise floor, 120 Hz high-pass (no boom), tail energy normalised to 1 per channel pair."""
    m = np.abs(x).max(1)
    pk = int(np.argmax(m))
    x = x[pk:]
    # direct sound: the first 2.5 ms; fade it out over the next 1 ms so the reverb starts with the early reflections
    d0, d1 = int(0.0025 * SR), int(0.0035 * SR)
    g = np.ones(len(x))
    g[:d0] = 0
    g[d0:d1] = np.linspace(0, 1, d1 - d0)
    x = x * g[:, None]
    # truncate at the noise floor (20 ms energy windows; floor = median of the last 10 windows; cut 3 dB above it)
    w = int(0.02 * SR)
    e = np.array([10 * np.log10(np.mean(x[i:i + w] ** 2) + 1e-30) for i in range(0, len(x) - w, w)])
    floor = np.median(e[-10:])
    above = np.where(e > floor + 3)[0]
    end = min(len(x), (above[-1] + 1) * w if len(above) else len(x))
    x = x[:end]
    f = int(0.05 * SR)
    x[-f:] *= np.linspace(1, 0, f)[:, None]
    x = sosfilt(butter(2, 120 / (SR / 2), "high", output="sos"), x, axis=0)
    return x / np.sqrt(np.sum(x ** 2) / x.shape[1])


def decay_time(x):
    """RT60 from the Schroeder curve, -5 to -25 dB (T20), on the channel mean."""
    m = np.mean(x, 1)
    e = np.cumsum((m ** 2)[::-1])[::-1]
    d = 10 * np.log10(e / e[0] + 1e-20)
    return 3 * (np.argmax(d < -25) - np.argmax(d < -5)) / SR


def room_ir(name):
    p = os.path.join(IR_DIR, f"{name}.wav")
    if not os.path.exists(p):
        sys.exit(f"{p} missing: run `room-sfx.py fetch` first")
    return prep_ir(load(p, 2))


def apply_room(dry, ir, wet_db):
    """dry: mono (n,1). Returns stereo: the dry sound centred plus the room at wet_db (reverb energy vs direct)."""
    direct_energy = np.sum(dry[:, 0] ** 2)
    wet = np.stack([fftconvolve(dry[:, 0], ir[:, c]) for c in range(2)], 1)
    # scale so the reverb's energy (per channel) sits wet_db under the direct sound's energy
    wet *= np.sqrt(direct_energy / (np.sum(wet ** 2) / 2 + 1e-20)) * 10 ** (wet_db / 20)
    out = np.zeros((len(wet), 2))
    out[: len(dry)] += dry  # (n,1) broadcasts to both channels
    out += wet
    return out


def level_dry(x, target):
    # the same steps as sfx-prep.py one: trim, short fades, level
    a = np.abs(x[:, 0])
    thr = a.max() * 10 ** (-50 / 20)
    idx = np.where(a > thr)[0]
    x = x[max(0, idx[0] - int(0.008 * SR)): idx[-1] + 1]
    fi, fo = int(0.003 * SR), min(int(0.03 * SR), len(x) // 2)
    x[:fi] *= np.linspace(0, 1, fi)[:, None]
    x[-fo:] *= np.linspace(1, 0, fo)[:, None]
    L, _ = lufs_of(x)
    x = x * 10 ** ((target - L) / 20)
    _, tp = lufs_of(x)  # sfx-prep caps the true peak at -1 dBTP, so the dry hit matches the dry kit file
    return x * 10 ** ((-1 - tp) / 20) if tp > -1 else x


def one(inp, out, room, wet_db, lufs):
    dry = level_dry(load(inp, 1), lufs)
    y = apply_room(dry, room_ir(room), wet_db)
    _, tp = lufs_of(y)
    if tp > -1:  # keep the true peak at -1 dBTP or lower (sfx-prep's cap)
        y *= 10 ** ((-1 - tp) / 20)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    wavfile.write(out, SR, y.astype(np.float32))
    L, tp = lufs_of(y)
    print(f"{out}: room {room}, wet {wet_db} dB, {len(y) / SR:.2f} s ({(len(y) - len(dry)) / SR:.2f} s tail), {L:.1f} LUFS, TP {tp:.1f}")


def fetch():
    os.makedirs(IR_DIR, exist_ok=True)
    tmp = tempfile.mkdtemp()
    z = os.path.join(tmp, "kent.zip")
    subprocess.run(["curl", "-sL", "--max-time", "300", "-o", z, KENT_ZIP], check=True)
    meta = {"credit": CREDIT, "source": "https://research.kent.ac.uk/sonic-palimpsest/impulse-responses/",
            "licence": "CC BY 4.0", "place": "Commissioner's House, Chatham Historic Dockyard (built 1704)", "rooms": {}}
    with zipfile.ZipFile(z) as zf:
        names = zf.namelist()
        for room, (member, what) in ROOMS.items():
            hit = [n for n in names if n.endswith(member) and "__MACOSX" not in n]
            if not hit:
                sys.exit(f"{member} not found in the Kent zip")
            with zf.open(hit[0]) as src, open(os.path.join(IR_DIR, f"{room}.wav"), "wb") as dst:
                shutil.copyfileobj(src, dst)
            ir = prep_ir(load(os.path.join(IR_DIR, f"{room}.wav"), 2))
            meta["rooms"][room] = {"file": f"public/sfx/ir/{room}.wav", "what": what, "rt60": round(decay_time(ir), 2),
                                   "kent_file": member.split("/")[-1]}
    json.dump(meta, open(os.path.join(IR_DIR, "rooms.json"), "w"), indent=1)
    shutil.rmtree(tmp)
    rooms()


def rooms():
    for room, (member, what) in ROOMS.items():
        p = os.path.join(IR_DIR, f"{room}.wav")
        rt = f"RT60 {decay_time(prep_ir(load(p, 2))):.2f} s" if os.path.exists(p) else "not fetched"
        print(f"{room:9s} {rt:16s} {what}")
    print(CREDIT)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=["fetch", "rooms", "one", "batch"])
    ap.add_argument("files", nargs="*")
    ap.add_argument("--room", default="drawing", choices=list(ROOMS))
    ap.add_argument("--wet", type=float, default=-6.0)
    ap.add_argument("--lufs", type=float, default=-20.0)
    ap.add_argument("--out", default=os.path.join(LIB, "public", "sfx", "rooms"))
    a = ap.parse_args()
    if a.cmd == "fetch":
        fetch()
    elif a.cmd == "rooms":
        rooms()
    elif a.cmd == "one":
        if len(a.files) != 2:
            sys.exit("one IN OUT")
        one(a.files[0], a.files[1], a.room, a.wet, a.lufs)
    else:
        files = []
        for f in a.files:
            files += sorted(glob.glob(os.path.join(f, "*.wav"))) if os.path.isdir(f) else [f]
        for f in files:
            stem = os.path.splitext(os.path.basename(f))[0]
            one(f, os.path.join(a.out, f"{stem}__{a.room}.wav"), a.room, a.wet, a.lufs)


if __name__ == "__main__":
    main()
