"""walk.py OUT.json : three electrons let go on one sheet in a strong magnetic field: on a hillside, on the slope of a valley, at the wall.

A lattice of NX x NY places with walls all round, hopping 1, charge -e, field out of the sheet. The landscape: one round hill, one round valley, a post that stands in the way at
the lower wall. Every electron is a wave and follows the Schroedinger equation; no rule about drift or contour lines is put in. Printed against the theory of the lecture:
  the height of the ground under each walker (does not change), the side on which the high ground lies (left), the speed (slope of the ground under the wave / (e B)).
Units of the output: length = magnetic length l, energy = hbar w, time = 1 / w.
"""
import json, sys
import numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.special import jv

NX, NY, F, HILL, REACH, FRAMES, TIME = 150, 84, .1, .5, 4.5, 121, 440.   # sheet, flux through one lattice square over (hbar / e), height and reach of the hills, pictures, time of the film


def lattice(NX, NY, F, V):
    """The lattice electron with walls, gauge A = (0, B x)."""
    i = np.arange(NX * NY).reshape(NX, NY); x = np.repeat(np.arange(NX)[:, None], NY, 1); r, c, v = [i[1:].ravel()], [i[:-1].ravel()], [np.full((NX - 1) * NY, -1. + 0j)]
    r.append(i[:, 1:].ravel()); c.append(i[:, :-1].ravel()); v.append(-np.exp(-1j * F * x[:, 1:]).ravel()); H = csr_matrix((np.concatenate(v), (np.concatenate(r), np.concatenate(c))), shape=(NX * NY,) * 2); return (H + H.conj().T + diags(4 + V.ravel())).tocsr()


def step(H, P, t, top):
    """exp(-i H t) P by Chebyshev polynomials; all energies of H lie between 0 and top."""
    a = top / 2; n = int(a * t + 12 * (a * t) ** (1 / 3) + 20); J = jv(np.arange(n), a * t); G = lambda X: (H @ X) / a - X; A, B = P, G(P); S = J[0] * A - 2j * J[1] * B
    for k in range(2, n): A, B = B, 2 * G(B) - A; S += 2 * (-1j) ** k * J[k] * B
    return S * np.exp(-1j * a * t)


def window(H, P, e0, s, top, n=900):
    """Keep only the energies near e0 (a bell of width s)."""
    a = top / 2; th = (np.arange(4 * n) + .5) * np.pi / (4 * n); g = np.exp(-(a * np.cos(th) + a - e0) ** 2 / 2 / s ** 2); c = np.array([2 / (4 * n) * (g * np.cos(k * th)).sum() for k in range(n)]); G = lambda X: (H @ X) / a - X; A, B = P, G(P); S = c[0] / 2 * A + c[1] * B
    for k in range(2, n): A, B = B, 2 * G(B) - A; S += c[k] * B
    return S


if __name__ == '__main__':
    import time; t0 = time.time(); l, w = F ** -.5, 2 * F; x, y = np.meshgrid(np.arange(NX), np.arange(NY), indexing='ij'); a = REACH * l; hx, vx, my = NX * .3, NX * .7, NY * .5
    bell = lambda cx, cy: np.exp(-((x - cx) ** 2 + (y - cy) ** 2) / 2 / a ** 2); smooth = HILL * w * (bell(hx, my) - bell(vx, my)); px, pw, ph = NX * .5, 2.2 * l, 5 * l; post = (abs(x - px) < pw) & (y < ph)
    H = lattice(NX, NY, F, smooth + np.where(post, 6 * w, 0.)); top = 8 + 7 * w; r = .75 * a
    def packet(x0, y0): X, Y = x - x0, y - y0; p = (np.exp(-(X ** 2 + Y ** 2) / 4 / l ** 2 - 1j * F * (X + 2 * x0) * Y / 2)).ravel(); return p / np.linalg.norm(p)
    start = [(hx + r, my), (vx - r, my), (NX * .2, NY - 1 - .6 * l)]; P = np.stack([packet(*s) for s in start], 1); e = window(H, P[:, 2:], 1. * w, .15 * w, top); P[:, 2:] = e / np.linalg.norm(e)
    dt = TIME / w / (FRAMES - 1); ground = smooth.ravel(); out = dict(NX=NX, NY=NY, l=l, w=w, HILL=HILL, REACH=REACH, TIME=TIME, FRAMES=FRAMES, r=.75 * REACH, post=[px / l, pw / l, ph / l], hill=[hx / l, my / l], valley=[vx / l, my / l], path=[[], [], []], high=[[], [], []]); pic = []
    for k in range(FRAMES):
        if k: P = step(H, P, dt, top)
        R = abs(P) ** 2; pic.append(R.reshape(NX, NY, 3).astype('f4'))
        for q in range(3): out['path'][q].append([float(R[:, q] @ x.ravel()) / l, float(R[:, q] @ y.ravel()) / l]); out['high'][q].append(float(R[:, q] @ ground) / w)
    n = abs(np.linalg.norm(P, axis=0) ** 2 - 1).max(); print('%.0f s, the total probability stays 1 to %.0e' % (time.time() - t0, n)); pic = np.array(pic); T = np.linspace(0, TIME, FRAMES)
    G = np.stack(np.gradient(smooth)) * l / w; first = pic[0].reshape(-1, 3); steep = [float(np.hypot(*(G.reshape(2, -1) @ first[:, q]))) for q in (0, 1)]
    for q, name in enumerate(('hill', 'valley')):
        p = np.array(out['path'][q]) - np.array(out[name]); g = np.unwrap(np.arctan2(p[:, 1], p[:, 0])); v = (g[6] - g[0]) / T[6] * np.hypot(*p[0]); h = np.array(out['high'][q]); out['turn_' + name] = float((g[-1] - g[0]) / 2 / np.pi); out['v_' + name] = float(abs(v))
        print('%-6s turns %+.2f, speed %.4f against slope / (e B) = %.4f, ground %.3f at the start, change at most %.3f hbar w' % (name, out['turn_' + name], abs(v), steep[q], h[0], abs(h - h[0]).max()))
    out['slope'] = steep; out['energy'] = [float((P[:, q].conj() @ (H @ P[:, q])).real / w) for q in range(3)]; print('energies %s hbar w' % np.round(out['energy'], 3))
    json.dump(out, open(sys.argv[1], 'w')); np.savez_compressed(sys.argv[1].replace('.json', '.npz'), pic=(pic / pic.max((1, 2), keepdims=True) * 255).astype('u1'), ground=(smooth / w).astype('f4'), post=post)
