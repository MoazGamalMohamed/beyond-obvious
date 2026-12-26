"""strip.py OUT.json [quick]: the borders of the sheet of the two copies.

bands     a sheet that repeats along x and ends below and above.  All its energies against k, the turn of the clock from one house to the next; for every level the border on which it sits and its arrow.
          Five sheets: as it is; beyond the border of the map (|m| > 3 sqrt(3) s2: an ordinary insulator); with bridges that turn the arrow; the same with a magnet across the axis of the arrows; with a magnet along this axis.
crossing  the two levels of ONE border at k = pi, the turn that is its own opposite.   Theory (Kramers): they stay together whatever the bridges do, as long as nothing changes when the film runs backwards.
          Magnet across the axis: they part by 2 J times the overlap of the two states.  Magnet along the axis: up goes down, down goes up, and the crossing only moves along k."""
import json, sys, numpy as np
from math import pi, sqrt
from sheet import SX, SY, SZ, S0, atoms, matrix, trim
Q = 'quick' in sys.argv; out = {}; s2 = .1; EDGE = 3 * sqrt(3) * s2; ROWS = 16 if Q else 24; say = lambda *a: print(*a, flush=True)
keep = trim(1, ROWS, wrap=(True, False)); y = atoms(1, ROWS)[1][keep]; y2 = np.repeat(2 * (y - y.min()) / (y.max() - y.min()) - 1, 2); Z = np.tile([1., -1.], len(y))                  # height from -1 to 1; arrow


def levels(k, **o):
    """energies at one k with height (-1 ... 1) and arrow (-1 ... 1).  Levels that lie on one another are sorted by their height first and by their arrow second"""
    H = matrix(1, ROWS, s2, wrap=(True, False), keep=keep, extra=lambda a, b, dx, dy: -k / sqrt(3) * dx, **o).toarray(); e, u = np.linalg.eigh(H); i = 0
    while i < len(e):
        j = i + 1
        while j < len(e) and e[j] - e[i] < 1e-5: j += 1
        if j - i > 1: w = u[:, i:j]; u[:, i:j] = w @ np.linalg.eigh(w.conj().T @ ((y2 + 1e-3 * Z)[:, None] * w))[1]
        i = j
    p = abs(u)**2; return e, y2 @ p, Z @ p


SHEETS = [('bare', {}), ('ordinary', dict(m=1.6 * EDGE)), ('turning', dict(s=.15)), ('across', dict(s=.15, J=[.08, 0, 0])), ('along', dict(s=.15, J=[0, 0, .08]))]; n = 61 if Q else 181; ks = np.linspace(0, 2 * pi, n); out['k'] = ks.round(5).tolist(); out['bands'] = {}
for name, o in SHEETS:
    rec = []
    for k in ks:
        e, h, a = levels(k, **o); w = abs(e) < 1.3; rec.append([e[w].round(4).tolist(), h[w].round(3).tolist(), a[w].round(3).tolist()])
    out['bands'][name] = rec; e, h, a = levels(pi, **o); top = h > .5; i = np.flatnonzero(top); i = i[np.argsort(abs(e[i]))[:2]]; gap = min(min(abs(np.array(r[0]))) if r[0] else 9 for r in rec); say('%-9s the two levels of the upper border at k = pi: %+.4f %+.4f, arrows %+.2f %+.2f;  level closest to zero, over all k: %.3f' % (name, *np.sort(e[i]), *a[i][np.argsort(e[i])], gap))


def pair(**o):
    e, h, a = levels(pi, **o); i = np.flatnonzero(h > .5); i = i[np.argsort(abs(e[i]))[:2]]; return float(abs(np.diff(e[i]))[0])


S_ = np.linspace(0, .3, 4 if Q else 13); J_ = np.linspace(0, .1, 3 if Q else 11); out['crossing'] = dict(s=S_.tolist(), free=[pair(s=s) for s in S_], J=J_.tolist(), across=[pair(s=.15, J=[j, 0, 0]) for j in J_], bare=[pair(J=[j, 0, 0]) for j in J_])
say('distance of the pair at k = pi: largest for s from 0 to %.1f: %.0e;  magnet across J = %.2f: %.4f (bare sheet %.4f, 2 J = %.4f)' % (S_[-1], max(out['crossing']['free']), J_[-1], out['crossing']['across'][-1], out['crossing']['bare'][-1], 2 * J_[-1]))


def open_(o):
    """smallest distance between the upper and the lower level of the upper border near the crossing: the gap that a magnet opens"""
    from scipy.optimize import minimize_scalar
    def f(k):
        e, h, a = levels(k, **o); d = np.sort(e[(h > .3) & (abs(e) < .5)]); return float(np.diff(d).min()) if len(d) > 1 else 9.
    g = np.linspace(pi - .4, pi + .4, 81); v = [f(k) for k in g]; j = int(np.argmin(v)); r = minimize_scalar(f, bounds=(g[max(j - 1, 0)], g[min(j + 1, 80)]), method='bounded', options=dict(xatol=1e-7)); return float(min(r.fun, v[j])), float(r.x)


out['open'] = {}
for name, J in (('across', [.08, 0, 0]), ('along', [0, 0, .08])):
    for s in (0., .15): d, k = open_(dict(s=s, J=J)); out['open']['%s %.2f' % (name, s)] = [d, k]; say('magnet %-6s J = .08, s = %.2f: smallest distance %.5f at k = %.4f' % (name, s, d, k))
def axis(s, E=.05):
    """direction of the arrows of the upper border at the energy E: angle from the normal of the sheet, in the plane across the border (degrees)"""
    from scipy.optimize import brentq
    def arrow(k, sign):
        H = matrix(1, ROWS, s2, s=s, wrap=(True, False), keep=keep, extra=lambda a, b, dx, dy: -k / sqrt(3) * dx).toarray(); e, u = np.linalg.eigh(H); w = u[:, abs(e) < .3]; d, c = np.linalg.eigh(w.conj().T @ (y2[:, None] * w)); w = w @ c[:, d > .3]; e, c = np.linalg.eigh(w.conj().T @ H @ w); w = w @ c; v = w.reshape(len(y), 2, -1); az = (abs(v[:, 0])**2 - abs(v[:, 1])**2).sum(0); ay = 2 * (v[:, 0].conj() * v[:, 1]).imag.sum(0); q = int(np.argmax(sign * az)); return e[q], float(ay[q]), float(az[q])
    r = []
    for sign in (1, -1): f = lambda k: arrow(k, sign)[0] - E; a, b = pi - .25, pi + .25; k = brentq(f, a, b); _, ay, az = arrow(k, sign); r.append((np.degrees(np.arctan2(ay, az)) + 90) % 180 - 90)
    return [float(v) for v in r]


out['axis'] = {'%.2f' % s: axis(s) for s in (0., .15)}; say('axis of the arrows of the upper border at the energy .05, angle from the normal, for the two directions of travel: %s' % {k: np.round(v, 1).tolist() for k, v in out['axis'].items()})
json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
