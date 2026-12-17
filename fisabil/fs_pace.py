# -*- coding: utf-8 -*-
"""Speaking pace of finished takes (moaz Dec 17 17:45Z on FS-T003 v4: "why some parts are slow and others are fast?
keep it natural").

Pace = articulation rate of each speech run (speech between pauses of 120 ms or more), in phones per second, phones
as the listener hears them (phonemes.phones_timed). The reference is the median run rate of the whole episode, so a
line, or a spliced word, that is slower or faster than the voice around it shows up.

Root cause on T003 L8: the «من كل اللي» donor was voiced at speed 0.9 (to separate the words) and spliced into a take
voiced at 1.0 -> the first half of the line ran at 10.4 phones/s against 13.1 in the second half (episode median 13.6).

  python -I fs_pace.py DIR [DIR..]       report the runs of every L??.wav that are off pace
"""
import json, os, statistics, sys
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

PAUSE = 0.12        # a pause this long splits two runs
MIN_RUN = 0.8       # shorter runs are too short to measure (one or two words, final lengthening)
TOL = float(os.environ.get("FS_PACE_TOL", "0.18"))   # off pace = more than 18 % slower or faster than the episode


def runs(path):
    """[(t0, t1, phones/s)] for every speech run of a take"""
    from phonemes import phones_timed
    x, sr = sf.read(path)
    x = x if x.ndim == 1 else x.mean(1)
    h = int(0.01 * sr)
    e = np.array([np.sqrt(np.mean(x[i:i + h] ** 2)) for i in range(0, max(1, len(x) - h), h)])
    sil = e < 0.08 * np.percentile(e, 95)
    out, s, k = [], None, 0
    for i, q in enumerate(sil):
        if not q:
            s = i if s is None else s; k = 0
        elif s is not None:
            k += 1
            if k * 0.01 >= PAUSE:
                out.append((s, i - k + 1)); s, k = None, 0
    if s is not None:
        out.append((s, len(sil)))
    ph = phones_timed(path)
    res = []
    for a, b in out:
        a, b = a / 100, b / 100
        n = sum(1 for _p, t in ph if a - 0.02 <= t < b)
        res.append((a, b, n / max(b - a, 1e-3)))
    return res


def median_rate(paths):
    r = [v for p in paths for a, b, v in runs(p) if b - a >= MIN_RUN]
    return statistics.median(r) if r else None


def off(rate, med):
    """signed deviation from the episode median (-0.24 = 24 % slower)"""
    return rate / med - 1.0


def span_dev(path, t0, t1, med):
    """worst deviation of the measurable runs that overlap [t0, t1] (0 if none is long enough to measure)"""
    d = [off(v, med) for a, b, v in runs(path) if b - a >= MIN_RUN and a < t1 and b > t0]
    return max(d, key=abs) if d else 0.0


def takes(d):
    return [os.path.join(d, f) for f in sorted(os.listdir(d)) if f.startswith("L") and f.endswith(".wav")
            and os.path.getsize(os.path.join(d, f)) > 1000]


def report(d):
    ps = takes(d); med = median_rate(ps); bad = []
    for p in ps:
        W = json.load(open(p[:-4] + ".json")).get("words", [])
        for a, b, v in runs(p):
            if b - a >= MIN_RUN and abs(off(v, med)) > TOL:
                ws = " ".join(w for w, s0, s1 in W if s0 < b and s1 > a)
                bad.append((os.path.basename(p), round(a, 2), round(b, 2), round(v, 1), f"{off(v, med):+.0%}", ws))
    return med, bad


if __name__ == "__main__":
    rc = 0
    for d in sys.argv[1:]:
        med, bad = report(d)
        print(f"{d}: episode pace {med:.1f} phones/s; off pace (>{TOL:.0%}): {len(bad)}")
        for b in bad:
            print("  ", *b)
        rc |= bool(bad)
    sys.exit(rc)
