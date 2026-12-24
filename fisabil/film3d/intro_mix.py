"""python3 intro_mix.py TIMELINE.json VO.wav MUSIC.mp3 OUT.wav MIX.py : the introduction's sound. A beat of the track lands on the moment the door opens."""
import json
import os
import subprocess
import sys

import librosa
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import intro as S  # noqa: E402
from intro_cut import T  # noqa: E402
tl, vo, mus, out, mix = sys.argv[1:6]
t = T(tl)
y, sr = librosa.load(mus, sr=22050, duration=90)
_, bt = librosa.beat.beat_track(y=y, sr=sr, units="time")
on = librosa.onset.onset_strength(y=y, sr=sr)
st = np.array([on[min(len(on) - 1, int(b * sr / 512))] for b in bt])
op = S.opens(t) + .06
ok = [(s, b) for s, b in zip(st, bt) if op + .1 < b < op + 14]
b = max(ok)[1]                                             # the strongest beat of the first bars
start = float(b - op)
sh = out + ".shots.json"
json.dump({"shots": [dict(t0=max(0, s["t0"])) for s in S.shots(t)]}, open(sh, "w"))
print("track starts at %.2f s, beat %.2f on the door at %.2f" % (start, b, op))
subprocess.run([sys.executable, mix, os.path.join(HERE, "intro.py"), tl, vo, mus, sh, out, "--music-start", "%.3f" % start], check=True)
os.remove(sh)
