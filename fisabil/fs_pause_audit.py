# -*- coding: utf-8 -*-
"""Pause audit of the SHIPPED narration (moaz, round 7 + 2026-12-06): a listener must hear no gap INSIDE a phrase.
For every line it measures the silences in the audio that actually goes into the video (vo/<code>.json "wav") and
places each one between two script words using the shipped word times (vo/<code>_words.json):
  - between two words of one phrase (no punctuation after the first word): longer than MID_MAX -> audible pause;
  - after punctuation: longer than the natural beat (fs_prosody.PUNCT_BEAT) + PUNCT_SLACK -> dead air.
A silence that lies inside one word (a stop closure, e.g. the geminate in «ينطّ») is not a pause.
Usage: python -I fs_pause_audit.py FS-A02[,FS-B02 ...]      (exit 1 if any line has an audible in-phrase pause)
"""
import os, sys, json
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fs_prosody as P

HERE = os.path.dirname(os.path.abspath(__file__))
MID_MAX = 0.16        # s: inside a phrase a person makes no gap a listener hears (closures are ~50-120 ms)
PUNCT_SLACK = 0.12    # s: on top of the beat after punctuation
SENT_MAX = 0.60       # s: longest pause after ؟ . ! … (moaz wants a clear pause there, not dead air)


def _beats(text):
    from fs_words import script_beats
    return script_beats(text)


def _local(path):
    """vo json can hold the runner's absolute path: fall back to the same file name in this vo/ folder."""
    return path if os.path.exists(path) else os.path.join(HERE, "vo", os.path.basename(path))


def audit_line(wav, words, text, beats=None):
    a, sr = sf.read(_local(wav)); a = a.mean(1) if a.ndim > 1 else a
    a = a.astype(np.float32)
    beats = beats if beats is not None else _beats(text)
    bad = []
    for s0, s1 in P.silences(a, sr, min_len=0.10):
        mid = (s0 + s1) / 2
        if any(t0 + 0.03 < mid < t1 - 0.03 for _w, t0, t1 in words) and (s1 - s0) < 0.25:
            continue                                         # inside one word: a closure, not a pause
        if mid < words[0][1] or mid > words[-1][2] or len(words) < 2:
            continue                                         # before the first / after the last word: edges
        # the boundary this silence belongs to = the nearest gap between two words (word times are approximate:
        # Dec 7, a pause inserted after «المشتري…» was charged to the word before it, «على»)
        k = min(range(len(words) - 1), key=lambda j: abs((words[j][2] + words[j + 1][1]) / 2 - mid))
        beat = P._beat_after(beats[k]) if k < len(beats) else 0.05
        limit = MID_MAX if beat <= 0.05 else beat + PUNCT_SLACK
        if k < len(beats) and P._punct_after(beats[k]) in ("؟", ".", "!", "…"):
            limit = max(limit, SENT_MAX)                     # after a question / full sentence a real pause is wanted
        if s1 - s0 > limit:
            bad.append({"after": words[k][0], "gap": round(s1 - s0, 2), "at": round(s0, 2),
                        "kind": "in-phrase" if beat <= 0.05 else "after punctuation"})
    # moaz (Dec 7): after a question / a finished sentence there must be an audible pause, not none
    fr, thr = P.energy(a, sr)
    for k in range(len(words) - 1):
        p = P._punct_after(beats[k]) if k < len(beats) else None
        if p not in ("؟", ".", "!", "…"):
            continue
        _s0, have = P.boundary_silence(fr, thr, words[k][2], words[k + 1][1])
        if have < P.PUNCT_MIN[p] - 0.08:
            bad.append({"after": words[k][0], "gap": round(have, 2), "at": round(words[k][2], 2),
                        "kind": "no pause after punctuation"})
    return bad


def audit(code):
    meta = json.load(open(os.path.join(HERE, "vo", code + ".json")))
    wj = os.path.join(HERE, "vo", code + "_words.json")
    if not os.path.exists(wj):
        return None
    words = json.load(open(wj))
    return {m["i"]: audit_line(m["wav"], w, m["text"]) for m, w in zip(meta, words)}


if __name__ == "__main__":
    worst = 0
    for code in sys.argv[1].split(","):
        res = audit(code)
        if res is None:
            print(f"[{code}] no shipped timings yet"); continue
        for i, bad in sorted(res.items()):
            if bad:
                worst = max(worst, 1)
                print(f"[{code}] line {i}: " + "; ".join(f"{b['kind']} gap {b['gap']} s after «{b['after']}» @{b['at']}" for b in bad))
        if not any(res.values()):
            print(f"[{code}] pauses OK (no audible gap inside a phrase, beats at punctuation only)")
    sys.exit(worst)
