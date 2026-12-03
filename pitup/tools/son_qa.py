#!/usr/bin/env python3
# Sound QA for PitUp: measure a sound, compare it with a reference, and test if it stays audible in a mix.
# Runs with /home/user/sonvenv/bin/python (installer.sh sondesign). Reuses the installed skills, adds only the mix test.
# usage:
#   son_qa.py mesure  a.wav [b.wav ...]            # loudness, true peak, edges, centroid (sound skill) + earshot tags
#   son_qa.py compare cand.wav --ref ref.wav       # octave bands of cand minus ref (sound-effects readout) + both earshot readings
#   son_qa.py masque  sfx.wav --mix mix_sans_fx.wav --at 2.53 [--gain 0] [--seuil 6]
#        per octave band, over the sound's length: the sound's level against the mix at that time.
#        A sound is audible where it beats the mix by --seuil dB or more in at least one band where it has energy.
#        --telephone : first cut both below 200 Hz (an approximation of a phone speaker, where TikTok and Reels are heard).
import argparse, json, os, subprocess, sys
import numpy as np, soundfile as sf

SK = os.path.expanduser("~/.claude/skills")
PY = sys.executable
EARSHOT = "/home/user/leonxlnx/earshot/.venv/bin/earshot"
BANDS = [31, 63, 125, 250, 500, 1000, 2000, 4000, 8000, 16000]


def earshot_tags(path, n=3):
    if not os.path.exists(EARSHOT):
        return "earshot absent (installer.sh son)"
    out = subprocess.run([EARSHOT, "describe", path], capture_output=True, text=True).stdout.splitlines()
    try:
        i = next(k for k, l in enumerate(out) if "top tags" in l)
    except StopIteration:
        return "?"
    return " | ".join(l.strip() for l in out[i + 1:i + 1 + n])


def mono(path, sr=48000):
    x, s = sf.read(path, dtype="float64", always_2d=True)
    x = x.mean(1)
    if s != sr:
        from scipy.signal import resample_poly
        x = resample_poly(x, sr, s)
    return x


def octave_db(x, sr=48000):
    spec = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1 / sr)
    return np.array([10 * np.log10(spec[(f >= b / 2 ** .5) & (f < b * 2 ** .5)].sum() + 1e-20) for b in BANDS])


def mesure(files):
    subprocess.run([PY, f"{SK}/sound/scripts/listen.py", "check", os.path.dirname(os.path.abspath(files[0])) + "/qa_sheet", *files])
    for f in files:
        print(f"earshot {os.path.basename(f)} : {earshot_tags(f)}")


def compare(cand, ref):
    subprocess.run([PY, f"{SK}/sound-effects/scripts/sfx.py", "readout", cand, "--view", "compare", "--against", ref])
    print(f"earshot candidat : {earshot_tags(cand)}")
    print(f"earshot référence : {earshot_tags(ref)}")


def masque(sfx, mix, at, gain, seuil, tel=False):
    s = mono(sfx) * 10 ** (gain / 20)
    m = mono(mix)
    if tel:
        from scipy.signal import butter, sosfilt
        hp = butter(4, 200, "hp", fs=48000, output="sos"); s, m = sosfilt(hp, s), sosfilt(hp, m)
    i0 = int(at * 48000)
    seg = m[i0:i0 + len(s)]
    if len(seg) < len(s):
        seg = np.pad(seg, (0, len(s) - len(seg)))
    a, b = octave_db(s), octave_db(seg)
    if tel:
        a[:3] = b[:3] = -200.0                    # bands under 200 Hz: not heard on a phone
    loud = a > a.max() - 30                       # bands where the sound has energy
    print(f"{'bande Hz':>9} {'son':>7} {'mix':>7} {'écart':>7}")
    for k, f in enumerate(BANDS):
        print(f"{f:>9} {a[k]-a.max():7.1f} {b[k]-a.max():7.1f} {a[k]-b[k]:+7.1f}{'  <- porte' if loud[k] and a[k]-b[k] >= seuil else ''}")
    ok = bool(np.any(loud & (a - b >= seuil)))
    print(json.dumps({"audible": ok, "meilleur_ecart_db": round(float((a - b)[loud].max()), 1),
                      "bande": BANDS[int(np.argmax(np.where(loud, a - b, -1e9)))]}, ensure_ascii=False))
    if not ok:
        print("masqué : le son ne dépasse le mix dans aucune de ses bandes. Choisir un son dont l'énergie est dans une bande libre, "
              "ou baisser le mix dans sa bande (pas seulement en volume global).")


p = argparse.ArgumentParser()
p.add_argument("cmd", choices=["mesure", "compare", "masque"])
p.add_argument("files", nargs="+")
p.add_argument("--ref"); p.add_argument("--mix"); p.add_argument("--at", type=float, default=0)
p.add_argument("--gain", type=float, default=0); p.add_argument("--seuil", type=float, default=6)
p.add_argument("--telephone", action="store_true")
a = p.parse_args()
if a.cmd == "mesure":
    mesure(a.files)
elif a.cmd == "compare":
    compare(a.files[0], a.ref)
else:
    masque(a.files[0], a.mix, a.at, a.gain, a.seuil, a.telephone)
