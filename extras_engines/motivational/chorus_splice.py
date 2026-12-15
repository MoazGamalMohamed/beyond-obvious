"""Replace a broken repeat chorus with the clean first chorus, keeping the take's own backing track.
usage: chorus_splice.py <take.wav> <demucs dir with vocals.wav/no_vocals.wav> <s0> <s1> <d_guess> <mute_end> <out.wav> [mute_start]
  s0, s1   : a window around the clean chorus vocals (cut points in vocal gaps)
  d_guess  : rough start of the same window in the broken chorus (s0 + one chorus period)
  mute_end : the broken chorus's own vocals are muted from the splice point (or mute_start, if given) up to here
The take must have the stems' sample rate (demucs writes 44.1 kHz: resample the take first).
The chorus period P is found by cross-correlating the backing track (no_vocals) near d_guess - s0, so the copied
vocal lands on the same beat and chords. Output = original mix before s0+P; after it, backing + copied vocal."""
import sys, numpy as np, soundfile as sf
take, sep, s0, s1, dg, me, out = sys.argv[1], sys.argv[2], *map(float, sys.argv[3:7]), sys.argv[7]
ms = float(sys.argv[8]) if len(sys.argv) > 8 else None
mix, sr = sf.read(take, dtype="float32")
voc, _ = sf.read(sep + "/vocals.wav", dtype="float32")
acc, _ = sf.read(sep + "/no_vocals.wav", dtype="float32")
n = min(len(mix), len(voc), len(acc)); mix, voc, acc = mix[:n], voc[:n], acc[:n]
mono = acc.mean(1) if acc.ndim > 1 else acc
# coarse: log-spectrum frames every 10 ms (robust to phase); fine: raw samples within +-10 ms
a0, a1 = int(s0 * sr), int(s1 * sr)
hop, win = sr // 100, 2048
def spec(x0, x1):
    fr = [np.abs(np.fft.rfft(mono[i:i + win] * np.hanning(win)))[:400] for i in range(x0, x1 - win, hop)]
    S = np.log1p(np.array(fr) * 10); S -= S.mean(1, keepdims=True); return S
lag0 = int((dg - s0 - 0.8) * 100); lag1 = int((dg - s0 + 0.8) * 100)
SA = spec(0, len(mono)); f0, f1 = a0 // hop, a1 // hop
R = SA[f0:f1].ravel(); R = (R - R.mean()) / R.std()
best = None
for lag in range(lag0, lag1):
    X = SA[f0 + lag:f1 + lag]
    if len(X) < f1 - f0: break
    X = X.ravel(); X = (X - X.mean()) / X.std(); c = float((R * X).mean())
    if best is None or c > best[0]: best = (c, lag / 100)
c, P = best
ref = mono[a0:a1]; fine = []
for k in range(-int(0.01 * sr), int(0.01 * sr) + 1, 4):
    b0 = a0 + int(P * sr) + k; seg = mono[b0:b0 + len(ref)]
    fine.append((float(np.dot(ref, seg)), k))
P += max(fine)[1] / sr
print(f"period P = {P:.3f} s, backing-track spectral match {c:.3f}, splice at {(a0 + int(round(P * sr))) / sr:.2f} s")
sh = int(round(P * sr)); d0 = a0 + sh
cut = int(ms * sr) if ms is not None else d0
V = voc.copy()
V[cut:int(me * sr)] = 0
L = a1 - a0
V[d0:d0 + L] = voc[a0:a1]
new = acc + V
F = int(0.03 * sr); w = np.linspace(0, 1, F)[:, None] if mix.ndim > 1 else np.linspace(0, 1, F)
outm = mix.copy()
outm[cut:] = new[cut:]
outm[cut - F:cut] = mix[cut - F:cut] * (1 - w) + new[cut - F:cut] * w
sf.write(out, outm, sr, subtype="FLOAT")
print("wrote", out, f"{len(outm)/sr:.2f} s")
