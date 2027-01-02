#!/usr/bin/env python3
"""Hear the FIRST word of a line ALONE (Jan 2 2027, cadence listener): inside the whole line the listeners repair a clipped
count word («تلاتة:» heard "alamat" alone). Cuts word 0 out (+30 ms), pads it with silence and lets both phone listeners write it.

    python3 fs_first_word.py FS-P043:9 FS-P080:8 ...      (wav + json from gpu_takes_d16/<CODE>/)"""
import sys, os, json
os.environ.setdefault("HF_HUB_DISABLE_PROGRESS_BARS", "1")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.chdir(HERE)
import numpy as np, soundfile as sf, librosa
import fs_gate, fs_sound
from phonemes import phones


def cut(c, i, extra=0.03):
    p = f"gpu_takes_d16/{c}/L{i:02d}"
    w = json.load(open(p + ".json", encoding="utf-8"))["words"][0]
    x, sr = sf.read(p + ".wav", dtype="float32"); x = x.mean(1) if x.ndim > 1 else x
    if sr != 16000: x = librosa.resample(x, orig_sr=sr, target_sr=16000)
    return w, x[:int((w[2] + extra) * 16000)]


if __name__ == "__main__":
    S = fs_sound.Sound(); z = np.zeros(4800, "float32")
    for a in sys.argv[1:]:
        c, i = a.split(":"); w, x = cut(c, int(i)); out = []
        for y in (np.r_[z, x], np.r_[z, x, z]):
            sf.write("/tmp/_fw.wav", y, 16000)
            ph = phones("/tmp/_fw.wav")
            out.append(" ".join(fs_gate.hear_t(S, "/tmp/_fw.wav")) + " | " + (ph if isinstance(ph, str) else " ".join(ph)))
        print(a, w[0], f"{w[2]:.2f}s", "||", "  ||  ".join(out), flush=True)
