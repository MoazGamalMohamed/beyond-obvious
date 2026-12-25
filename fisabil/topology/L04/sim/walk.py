"""walk.py OUT : any series of turns comes home if it is done twice with the right strength (Lecture 4; Eckmann and Tlusty, Phys. Rev. Lett. 135, 147201 (2025)).
A walk is a series of turns: axis n_j, angle w_j. One knob s multiplies all angles. W(s) = the whole walk done once.
  To be home after one walk, W(s) must be no turn at all: one point in the space of turns (three conditions, one knob: never).
  To be home after two walks it is enough that W(s) is a half turn about any axis: a whole surface in the space of turns (one condition, one knob: almost always).
The program measures how the chance of both falls with the allowed error (slopes 3 and 1), looks for s in thousands of random walks, and carries out both walks step by step for the check."""
import sys, json, time, numpy as np
from scipy.optimize import brentq, minimize_scalar
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/walk'; quick = 'quick' in sys.argv


def turn(n, w): K = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]]); return np.eye(3) + np.sin(w) * K + (1 - np.cos(w)) * K @ K
def walk(n, w, s): R = np.eye(3); [R := turn(a, s * b) @ R for a, b in zip(n, w)]; return R
def spin(n, w, s):                                                                     # the same walk for a spin 1/2, for one or many values of s: its first number is cos(angle/2), smooth in s; it is zero for a half turn
    s = np.asarray(s, float); q0, q = np.ones_like(s), np.zeros((3, *s.shape))
    for a, b in zip(n, w): c, d = np.cos(s * b / 2), np.multiply.outer(a, np.sin(s * b / 2)); q0, q = c * q0 - (d * q).sum(0), c * q + q0 * d + np.cross(d, q, axis=0)
    return np.array([q0, *q])


if __name__ == '__main__':
    t0 = time.time(); g = np.random.default_rng(12); out = {}; M = 4 * 10 ** 5 if quick else 4 * 10 ** 6
    A, U = np.linalg.qr(g.normal(size=(M // 4, 3, 3))); A = A * np.sign(np.diagonal(U, axis1=1, axis2=2))[:, None, :]; A = A * np.sign(np.linalg.det(A))[:, None, None]; tr = np.clip((np.trace(A, axis1=1, axis2=2) - 1) / 2, -1, 1); an = np.arccos(tr); e = np.geomspace(.06, 1, 14); P0 = np.array([(an < x).mean() for x in e]); P1 = np.array([(np.pi - an < x).mean() for x in e]); n4 = len(an)
    s0, s1 = (np.polyfit(np.log(e[k]), np.log(P[k]), 1)[0] for P in (P0, P1) for k in [(e < .5) & (P * n4 > 40)]); out['near'] = dict(e=e.tolist(), none=P0.tolist(), half=P1.tolist(), slopes=[float(s0), float(s1)]); print('random turns: chance to lie closer than e to "no turn" falls like e^%.2f (three conditions), closer than e to "a half turn" like e^%.2f (one condition)' % (s0, s1), flush=True)
    M, S = (60, 4.) if quick else (1000, 4.); found = 0; S0 = []; err = 0; once = []
    for i in range(M):
        N = 12; n = g.normal(size=(N, 3)); n /= np.linalg.norm(n, axis=1, keepdims=True); w = g.uniform(.3, np.pi, N); s = np.linspace(.02, S, 800); f = spin(n, w, s)[0]; z = np.nonzero(f[1:] * f[:-1] < 0)[0]
        if len(z): x = brentq(lambda x: spin(n, w, x)[0], s[z[0]], s[z[0] + 1], xtol=1e-14); W = walk(n, w, x); found += 1; S0.append(x); err = max(err, abs(W @ W - np.eye(3)).max())
        c = s[f ** 2 == max(f[s > .15] ** 2)][0]; r = minimize_scalar(lambda x: 1 - spin(n, w, x)[0] ** 2, bounds=(max(.1, c - .02), c + .02), method='bounded', options=dict(xatol=1e-10)); once.append(float(np.degrees(2 * np.arcsin(np.sqrt(max(r.fun, 0))))))
        if i == 0: j = np.linspace(0, 1, 40); out['one'] = dict(n=n.tolist(), w=w.tolist(), s=float(x) if len(z) else None)
    out.update(M=M, found=found, s=S0, once=once); print('%d walks of 12 turns, knob between 0 and %.1f: home after two walks in %d of them (error %.0e, first value of the knob %.2f on average); after one walk the nearest approach is %.1f degrees on average, least %.2f' % (M, S, found, err, np.mean(S0), np.mean(once), min(once)))
    json.dump(out, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
