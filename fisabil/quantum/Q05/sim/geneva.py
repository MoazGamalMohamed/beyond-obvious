#!/usr/bin/env python3
"""Lecture 5, test 4: the Geneva experiment (Tittel, Brendel, Zbinden, Gisin, PRL 81, 3563 (1998); long paper PRA 59, 4150 (1999)) pair by pair, with the numbers of the paper.

Every pair gets its own moment of birth. Each photon takes the short path (0) or the long path (1, later by 1.2 ns) of its interferometer and ends in one of two detectors.
The program lists all ways in which a pair can produce a given record (difference of the two arrival times, detector 1, detector 2), gives every way an amplitude,
adds the amplitudes of the ways that nothing distinguishes, squares, and then draws the records by lot, with the time error of the detectors and the accidental pairs of the paper.
      python3 geneva.py OUT.json        a few seconds"""
import json, sys
import numpy as np

rng = np.random.default_rng(1998)
DELAY, JITTER, WINDOW = 1.2, 0.35, 0.55                                      # ns: long minus short path; time error of a pair (full width at half height); width of the window that is kept
SINGLE, TIME = 39.5e3, 30.0                                                  # counts per second in one detector (26 kHz of them are dark counts); seconds per point
RAW, NET = 0.853, 0.955                                                      # visibility in the paper, before and after the accidental pairs are taken away
acc = SINGLE ** 2 * WINDOW * 1e-9 * TIME                                     # accidental pairs per pair of detectors and per point
mean = acc / (NET / RAW - 1)                                                 # true pairs per pair of detectors and per point that give the raw visibility of the paper
print(f'accidental pairs in 30 s: {acc:.1f} (the paper calculates 25.7 +- 0.5 and measures 26.4 +- 1.3); true pairs: {mean:.0f}')

def records(p1, p2):
    """chance of every record (difference of arrival, result 1, result 2): amplitudes of the ways with the same record are added first"""
    A = {}
    for s1 in (0, 1):                                                       # path of the first photon
        for s2 in (0, 1):                                                   # path of the second photon
            for d1 in (0, 1):
                for d2 in (0, 1):
                    way = .5 * np.exp(1j * (p1 * s1 + p2 * s2)) * (-1) ** (s1 * d1) / np.sqrt(2) * (-1) ** (s2 * d2) / np.sqrt(2)
                    key = (s1 - s2, d1, d2); A[key] = A.get(key, 0) + way    # 0-0 and 1-1 leave the same record: both photons arrive together, and nobody knows when they were born
    return {k: abs(a) ** 2 for k, a in A.items()}

if __name__ == '__main__':
    N = round(mean * 4 * 2); keep = .5 * WINDOW; sig = JITTER / 2.3548        # pairs per point: one half of them arrive together
    # the difference of the arrival times, with nothing thrown away
    R = records(0, np.pi / 2); K = list(R); P = np.array([R[k] for k in K]); w = rng.choice(len(K), 200000, p=P / P.sum()); dt = np.array([k[0] for k in K])[w] * DELAY + rng.normal(0, sig, len(w))
    H, e = np.histogram(dt, 80, (-2.4, 2.4)); share = [float(((dt > c - .6) & (dt < c + .6)).mean()) for c in (-1.2, 0, 1.2)]
    print('share of the three groups of arrival differences (-1.2, 0, +1.2 ns):', [round(s, 3) for s in share], ' expected 1/4 1/2 1/4')
    rows = []
    for deg in range(0, 721, 15):                                            # only the first phase is changed
        R = records(np.radians(deg), 0)
        cnt = np.zeros((2, 2))
        for (diff, d1, d2), p in R.items():
            if diff == 0: cnt[d1, d2] += rng.poisson(N * (NET * p + (1 - NET) * .125) + acc)
        rows.append(dict(phi=deg, same=int(cnt[0, 0] + cnt[1, 1]), all=int(cnt.sum()), first=int(rng.poisson(SINGLE * TIME)), second=int(rng.poisson(SINGLE * TIME))))
    x = np.radians([r['phi'] for r in rows]); E = np.array([2 * r['same'] / r['all'] - 1 for r in rows]); V = 2 * (E * np.cos(x))[:-1].mean()
    f = np.array([r['first'] for r in rows]); print(f'pairs with equal results: visibility {V:.3f} (paper 0.853 +- 0.009); counts of one detector alone change by {f.std() / f.mean() * 100:.2f} % (chance error {100 / np.sqrt(f.mean()):.2f} %)')
    json.dump(dict(acc=acc, mean=mean, hist=[int(h) for h in H], edges=[-2.4, 2.4], share=share, rows=rows, V=float(V)), open(sys.argv[1], 'w'))
