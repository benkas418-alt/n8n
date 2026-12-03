# Lays sound effects over a motion mix (voice + music), then sets the final level.
# usage: fx_mix.py <in.wav> <out.wav> '[[sfx.wav, start_s, gain_db], ...]'
# Each effect is set to a peak of -4 dBFS plus its gain, so the gains read the same from one sound to the next.
# The sum goes to -14 LUFS and through a soft limiter at -2 dBFS. It prints the dynamics, so the mix can be checked (> 10 dB).
import sys, json, subprocess, numpy as np, soundfile as sf
src, out, fx = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
SR = 48000
def load(f):
    cmd = ["ffmpeg", "-v", "error", "-i", f, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
m = load(src); lay = np.zeros_like(m)
for f, at, g in fx:
    s = load(f); s *= 10 ** ((-4 + g) / 20) / max(1e-6, np.abs(s).max())
    i = max(0, int(round(at * SR))); s = s[: len(m) - i]; lay[i:i + len(s)] += s
    print(f"fx {at:6.2f}s  {g:+.0f} dB  {f.rsplit('/', 2)[-2]}/{f.rsplit('/', 1)[-1]}")
mix = m + lay
sf.write(out + ".raw.wav", mix, SR, subtype="FLOAT"); sf.write(out + ".fx.wav", lay, SR, subtype="FLOAT")
meas = subprocess.run(["ffmpeg", "-i", out + ".raw.wav", "-af", "loudnorm=I=-14:TP=-1.5:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
I = float(json.loads(meas[meas.rindex("{"):])["input_i"])
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out + ".raw.wav", "-af",
                f"volume={-14 - I + 1.9:.2f}dB,aresample=192000,alimiter=limit=0.79:level=false:attack=3:release=80,aresample=48000", "-ar", str(SR), out], check=True)
# dynamics: loud (95th pct) minus quiet (10th pct) of the 400 ms short-term level, over the voiced part
y = load(out).mean(1); k = int(.4 * SR); n = len(y) // k
lv = 20 * np.log10(np.sqrt((y[: n * k].reshape(n, k) ** 2).mean(1)) + 1e-9); lv = lv[lv > -60]
print(f"ok {out}  dynamics {np.percentile(lv, 95) - np.percentile(lv, 10):.1f} dB  peak {20 * np.log10(np.abs(y).max()):.1f} dBFS")
