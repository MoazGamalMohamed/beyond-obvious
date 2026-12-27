"""problems.py : the theorems and the problems of the notes of Lecture 22, checked by programs that do not use them.
 slices   the Chern number of every slice between the lower and the upper one is zero (theorem of the slices)
 bases    the strong number is the same for every choice of the three steps of the crystal (theorem of the strong number)
 magnet   a slab whose top magnet is turned over: the change of its Chern number is odd for strong crystals, even for the others (theorem of the half)
 side     the border of the slices between the lower and the upper one: the knot is undone, and near the middle nobody lives there (problem 3)
 signs    all 2^8 patterns of eight signs: how many are strong, how many belong to each of the sixteen kinds
 knob     one crystal, one knob m: the gap, and the four numbers read from the packets (no signs used)
 back     a rough face: the amplitude for a complete turn back, to all orders in the potential; with a magnet in the dirt it is not zero
 depth    the resident of Bi2Se3 with the numbers of Zhang et al. (2009): the formula against a chain cut into thin sheets
 lake     the half melts when electrons are added: the formula against the sum of the curvature
 light    the angle of light behind a thin film with one half on each face: the formula against the waves inside a film of finite thickness
 numbers  photoemission, one tesla, a resistance made of small turns
 python3 problems.py OUT.json"""
import json, sys, time
import numpy as np
from model import *
from face import turned, strip
from half import slab

V = (1.6, 1.6, 1.6); PI = np.pi; T0 = time.time()
def say(*a): print(*a, '%.0f s' % (time.time() - T0), flush=True)


def chern(H, N, n):
    """Chern number of the lowest n levels of H(kx, ky), added up tile by tile (Fukui, Hatsugai, Suzuki 2005); also the smallest gap above them on the mesh"""
    g = 2 * PI * np.arange(N) / N; E, u = np.linalg.eigh(np.array([[H(a, b) for b in g] for a in g])); u = u[..., :n]; d = lambda a, b: np.linalg.det(a.conj().swapaxes(-1, -2) @ b)
    X = np.roll(u, -1, 0); Y = np.roll(u, -1, 1); XY = np.roll(X, -1, 1); F = np.angle(d(u, X) * d(X, XY) * d(XY, Y) * d(Y, u)); return -F.sum() / (2 * PI), float((E[..., n] - E[..., n - 1]).min())


def crystals(rng, n, low=.25, **k):
    """n crystals with bridges thrown by dice and an open gap"""
    out = []
    while len(out) < n:
        h = dice(block(rng.uniform(-13, 1), rng.uniform(.6, 1.4, 3), V), rng, .3, **k)
        if gap(h, 12, 6) > low: out.append(h)
    return out


def number(h, axis=2): return (flow(sheet(h, axis, 0.), 97, 72) + flow(sheet(h, axis, PI), 97, 72)) % 2


def moves(rng, n=5):
    """another choice of the three steps: n times one step is added to another one"""
    A = np.eye(3, dtype=int)
    for _ in range(n): i, j = rng.choice(3, 2, replace=False); A[i] += rng.choice([-1, 1]) * A[j]
    return A


def slices(rng, n):
    H = crystals(rng, n); w = 0.
    for h in H:
        for z in (.4, 1.3, 2.6): s = sheet(h, 2, z); w = max(w, abs(chern(lambda a, b: bloch(s, (a, b)), 20, 2)[0]))
    return dict(crystals=n, slices=3 * n, largest=float(w))


def bases(rng, n):
    bad = 0; ones = 0
    for h in crystals(rng, n): a = number(h); ones += a; bad += a != number(turned(h, moves(rng)))
    return dict(crystals=n, strong=ones, differ=bad)


def magnet(rng, n, Nz=5):
    """top magnet up and down, the bottom magnet stays; the levels are filled up to the middle"""
    row = []; tried = 0
    for name, h in [('strong', block(-2., v=V)), ('even', block(1.5, v=V)), ('corner', block(-10., v=V)), ('pile', block(-2., (1., 1., .15), (1.6, 1.6, .4)))] + [('dice', h) for h in crystals(rng, n, .8)]:
        for J in (1., 1.6):
            c = [chern(lambda a, b: slab(h, Nz, (s * J, J), 0, 1, a, b), 20, 2 * Nz) for s in (1, -1)]; tried += 1
            if min(c[0][1], c[1][1]) > .05: d = c[0][0] - c[1][0]; row.append([name, number(h), round(d, 3), round(min(c[0][1], c[1][1]), 3)]); break
    return dict(rows=row, wrong=sum(int(round(abs(r[2]))) % 2 != r[1] for r in row), kept=len(row), tried=n + 4)


def side(N=24):
    """slices kz of the lecture's crystal, cut across x: the smallest energy of a state on the border, and how much of it sits in the three outer cells; formula v sin kz as long as somebody lives there"""
    out = []
    for z in (0., .3, .7, 1.1, PI / 2, 2.4, PI):
        s = sheet(block(-2., v=V), 2, z); best = (9., 0.)
        for k in np.linspace(0, PI, 61): e, v = np.linalg.eigh(strip(s, k, N)); j = np.argmin(abs(e)); w = (np.abs(v[:, j]) ** 2).reshape(N, 4).sum(1); best = min(best, (float(abs(e[j])), float(w[:3].sum() + w[-3:].sum())))
        out.append([round(z, 3), round(best[0], 4), round(float(V[0] * np.sin(z)), 4), round(best[1], 3)])
    return out


def signs():
    P = [strong([1 - 2 * (i >> j & 1) for j in range(8)]) for i in range(256)]; kinds = {}
    for p in P: kinds[p] = kinds.get(p, 0) + 1
    return dict(strong=sum(p[0] for p in P), kinds=len(kinds), each=sorted(set(kinds.values())))


def knob():
    """closed form: E = +-sqrt(M^2 + v^2 sum sin^2 k), M = m + 2 sum (1 - cos k), because the matrices square to one and change sign when two of them are exchanged"""
    out = []; g = PI * np.arange(61) / 60; C = np.stack(np.meshgrid(g, g, g, indexing='ij'), -1); s2 = (np.sin(C) ** 2).sum(-1) * V[0] ** 2; c2 = 2 * (1 - np.cos(C)).sum(-1)
    for m in np.linspace(1.5, -13.5, 61): out.append([round(float(m), 3), round(float(2 * np.sqrt(((m + c2) ** 2 + s2).min())), 4)])
    dots = []
    for m in np.arange(1., -13.6, -1.): h = block(m, v=V); G = gap(h, 12, 6); a = six(h) if G > .02 else None; dots.append([float(m), round(G, 4)] + ([(a[2][0] + a[2][1]) % 2, a[0][1], a[1][1], a[2][1]] if a else [None] * 4))
    return dict(line=out, dots=dots)


def back(rng, L=20, E=.9, eta=.05):
    """one face on a mesh of momenta, H = v (sin ky s_x - sin kx s_y) + rough potential; T = V + V G V. Amplitude from the upper cone at k to the upper cone at -k"""
    k = 2 * PI * (np.arange(L) - L // 2) / L; KX, KY = [x.ravel() for x in np.meshgrid(k, k, indexing='ij')]; n = L * L; x = np.arange(L); X, Y = [q.ravel() for q in np.meshgrid(x, x, indexing='ij')]; F = np.exp(1j * (np.outer(X, KX) + np.outer(Y, KY))) / L
    H0 = np.zeros((2 * n, 2 * n), complex); up = np.zeros((2 * n, n), complex); z = np.sin(KY) + 1j * np.sin(KX); i = np.arange(n); H0[i, i + n] = z; H0[i + n, i] = z.conj(); r = np.abs(z); ph = np.where(r > 1e-9, z / np.where(r > 1e-9, r, 1), 1); up[i, i] = ph / np.sqrt(2); up[i + n, i] = 1 / np.sqrt(2); out = {}
    for name, dirt in (('rough', s0), ('magnetic dirt', sz)):
        W = rng.normal(size=n) * .8; w = F.conj().T @ (W[:, None] * F); U = kr(dirt, w); T = U + U @ np.linalg.solve((E + 1j * eta) * np.eye(2 * n) - H0 - U, U); A = up.conj().T @ T @ up
        m = {(int(round(a * L / (2 * PI))), int(round(b * L / (2 * PI)))): q for q, (a, b) in enumerate(zip(KX, KY))}; keep = [(q, m[(-a, -b)]) for (a, b), q in m.items() if (-a, -b) in m and abs(a) not in (0, L // 2) and abs(b) not in (0, L // 2)]
        out[name] = [float(np.sqrt(np.mean([abs(A[j, q]) ** 2 for q, j in keep]))), float(np.sqrt(np.mean(np.abs(A) ** 2)))]
    return out


def depth(M=.28, A1=2.2, B1=10., d=.25, D=160.):
    """Zhang et al. 2009, along the depth, lengths in Angstrom, energies in eV: [-M + B1 k^2] tau_z + A1 k tau_y. Formula: exp(-lam z), B1 lam^2 - A1 lam + M = 0. Program: the same equation on thin sheets d apart"""
    lam = np.roots([B1, -A1, M]); n = int(D / d); i = np.arange(n); tz, ty = sz, sy; H = np.zeros((2 * n, 2 * n), complex); R = H.reshape(n, 2, n, 2)
    R[i, :, i, :] += (-M + 2 * B1 / d ** 2) * tz; R[i[1:], :, i[:-1], :] += -B1 / d ** 2 * tz + 1j * A1 / (2 * d) * ty; R[i[:-1], :, i[1:], :] += -B1 / d ** 2 * tz - 1j * A1 / (2 * d) * ty; H += 0
    e, v = np.linalg.eigh(H); j = np.argsort(abs(e))[:2]; w = (np.abs(v[:, j]) ** 2).reshape(n, 2, 2).sum((1, 2)) / 2; z = (i + 1) * d; h = n // 2; w = w[:h] / w[:h].sum(); f = np.abs(np.exp(-lam[0] * z[:h]) - np.exp(-lam[1] * z[:h])) ** 2; f /= f.sum()
    return dict(lam=[[round(float(x.real), 4), round(float(x.imag), 4)] for x in lam], energy=float(abs(e[j]).max()), mean_program=float((w * z[:h]).sum()), mean_formula=float((f * z[:h]).sum()), worst=float(abs(w - f).max() / f.max()), profile=[[round(float(a), 2), round(float(b / d), 5), round(float(c / d), 5)] for a, b, c in zip(z[:160:2], w[:160:2], f[:160:2])])


def lake():
    """one face with magnet J: curvature of the lower and the upper cone, summed on rings up to the lake; E_F from the middle of the gap"""
    out = []
    for x in (1., 1.04, 1.5, 2., 4.):
        q = np.linspace(0, 4000, 400001); q = np.concatenate([np.linspace(0, 30, 300001), np.geomspace(30, 1e5, 100000)[1:]]); f = q / (2 * (q ** 2 + 1) ** 1.5); whole = np.trapezoid(f, q); kf = np.sqrt(max(0, x * x - 1)); u = np.linspace(0, kf, 20001); out.append([x, float(whole - np.trapezoid(u / (2 * (u ** 2 + 1) ** 1.5), u)), .5 / x])
    return out


def light(d=58e-9, eps=21., f=.35e12, a=1 / 137.035999):
    """circular light crosses a film with a Hall sheet of c0 (first face) and c1 (second face) times e^2/h; Z0 e^2/h = 2 a. No substrate. Angle = half the difference of the phases of the two circular parts"""
    k = 2 * PI * f / 299792458.; n = np.sqrt(eps); out = {}
    def trans(c0, c1, s):
        # E and Z0 H on both sides; a sheet with j = sigma_H z x E adds s*1j*2a*c to Z0 H / E
        M = np.eye(2, dtype=complex); S = lambda c: np.array([[1, 0], [s * 2j * a * c, 1]]); P = np.array([[np.cos(n * k * d), 1j * np.sin(n * k * d) / n], [1j * n * np.sin(n * k * d), np.cos(n * k * d)]]); M = S(c0) @ P @ S(c1); return 2 / (M[0, 0] + M[0, 1] + M[1, 0] + M[1, 1])
    for name, c in (('one face', (.5, 0.)), ('both faces', (.5, .5)), ('opposite faces', (.5, -.5))): t = [trans(*c, s) for s in (1, -1)]; out[name] = float(abs(np.angle(t[0] / t[1])) / 2 / a)
    return out


def numbers():
    e, h, hb, me, kB = 1.602176634e-19, 6.62607015e-34, 1.054571817e-34, 9.1093837e-31, 1.380649e-23; W = 16.7 * e; K = np.sqrt(2 * me * W) / hb * 1e-10; b = np.linspace(0, 2 * PI, 200001); n = 1 / (h / e) / 2
    return dict(k_max=K, eta=float(np.degrees(np.arcsin(.15 / K))), per_square_micrometre=n * 1e-12, charge=n * e, field_in_crystal=n * e / 8.8541878128e-12 / 100, voltage_10nm=n * e / 8.8541878128e-12 / 100 * 1e-8, small_turns=float(np.trapezoid((1 - np.cos(b)) * np.cos(b / 2) ** 2, b) / np.trapezoid(1 - np.cos(b), b)), warm=float(np.exp(-.3 * e / (2 * kB * 300))), kT=kB * 300 / e)


if __name__ == '__main__':
    out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 24; rng = np.random.default_rng(2207); R = {}
    for name, f in (('signs', signs), ('side', side), ('numbers', numbers), ('light', light), ('lake', lake), ('depth', depth), ('back', lambda: back(rng)), ('knob', knob), ('slices', lambda: slices(rng, n)), ('bases', lambda: bases(rng, n)), ('magnet', lambda: magnet(rng, n))):
        R[name] = f(); x = R[name]; say(name, {k: v for k, v in x.items() if k not in ('profile', 'line')} if isinstance(x, dict) else x)
    json.dump(R, open(out, 'w'))
