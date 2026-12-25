"""slow.py OUT : a state is led round a loop (Lecture 6; Berry 1984, Leek et al. 2007).
Schroedinger's equation  i d psi/d tau = d(tau).sigma psi  (hbar = 1, gap 2|d|) for two levels, while the energy arrow d goes round closed roads. The state is two complex numbers; no phase formula is used.
  leave    the arrow d runs round a cone at constant speed: largest probability of finding the state in the other level, against the number of turns s of the state arrow during one round
  phase    random closed roads, also with changing length of d: phase of psi(T) against psi(0), less the clock part -int E d tau, against the area inside the road (points thrown on the ball, as in carry.py), both levels
  speed    one road, slowly and twice as slowly: clock part and road part
  echo     Zuerich 2007: an equal mixture of the two levels goes round, is flipped, and goes round backwards; the gap differs from shot to shot. Phase and contrast against the area, with and without the flip
  hands    the road cut into pieces, the zero of the clock hands chosen by dice at every point: product of the overlaps along the open road and round the closed one
  cyclic   a neutron in a steady field (Lecture 4): total phase after one turn, its clock part and the rest"""
import sys, json, time, os, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from carry import inside
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/slow'; quick = 'quick' in sys.argv; PI = np.pi
wrap = lambda x: (np.asarray(x) + PI) % (2 * PI) - PI
smooth = lambda u: u - np.sin(2 * PI * u) / 2 / PI                                                                                        # begins and ends at rest


def eig(d, level=1):
    """state of the level (+1: arrow along d, -1: against d) as two hands"""
    n = d / np.linalg.norm(d, axis=-1, keepdims=True) * level; th, ph = np.arccos(np.clip(n[..., 2], -1, 1)), np.arctan2(n[..., 1], n[..., 0]); return np.stack([np.cos(th / 2) + 0j, np.exp(1j * ph) * np.sin(th / 2)], -1)


def step(psi, d, dt):
    L = np.linalg.norm(d, axis=-1); c, s = np.cos(L * dt), -1j * np.sin(L * dt) / L; a, b = psi[..., 0], psi[..., 1]; m = d[..., 0] - 1j * d[..., 1]
    return np.stack([(c + s * d[..., 2]) * a + s * m * b, s * m.conj() * a + (c - s * d[..., 2]) * b], -1)


def lead(road, T, psi, n=60, keep=0):
    """road(u), u from 0 to 1: energy arrows (runs, 3); T: duration; n steps per unit of time/(2 pi)"""
    N = int(np.ceil(T / 2 / PI * n)); dt = T / N; E, K = 0., []
    for i in range(N):
        d = road((i + .5) / N)
        if keep and i % max(1, N // keep) == 0: K.append(psi.copy())
        psi = step(psi, d, dt); E = E + np.linalg.norm(d, axis=-1) * dt
    K.append(psi.copy()); return psi, E, K


arrow = lambda p: np.stack([2 * (p[..., 0].conj() * p[..., 1]).real, 2 * (p[..., 0].conj() * p[..., 1]).imag, abs(p[..., 0]) ** 2 - abs(p[..., 1]) ** 2], -1)
cone = lambda th, f=lambda u: u, L=.5, turns=1: (lambda u: L * np.array([[np.sin(th) * np.cos(2 * PI * turns * f(u)), np.sin(th) * np.sin(2 * PI * turns * f(u)), np.cos(th)]]))


def roads(rng, m):
    """m closed roads round the pole, with changing length of d"""
    k = np.arange(1, 5); a, b, e, g = (rng.normal(size=(m, 4)) / k ** 1.2 for _ in range(4)); c, w, q = rng.uniform(.5, 1.7, m), rng.uniform(.1, .3, m), rng.uniform(.1, .35, m); s0 = rng.uniform(0, 6, m)

    def at(v):                                                                                                                             # v: how far along the road, 0 to 1
        x = 2 * PI * v; th = c + w * (a @ np.cos(k * x) + b @ np.sin(k * x)); ph = x + .4 * (np.sin(x + s0) - np.sin(s0)); L = .5 * (1 + q * np.tanh(e @ np.cos(k * x) + g @ np.sin(k * x))); return th, ph, L

    def road(u): th, ph, L = at(smooth(u)); return L[:, None] * np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1)
    return road, at


if __name__ == '__main__':
    t0 = time.time(); R = {}; TG = 2 * PI                                                                                                  # |d| = 1/2, gap 1: the state arrow needs the time 2 pi for one turn
    th = PI / 3; S = [2, 3, 5, 8, 12, 20, 40, 80] if quick else [2, 3, 4, 6, 8, 12, 16, 24, 40, 60, 100, 160]; R['leave'] = []
    for s in S:
        road = cone(th); T = s * TG; p0 = eig(road(0.)); psi, _, K = lead(road, T, p0, keep=20 * s); N = len(K) - 1; n = [eig(road(i / N)) for i in range(N + 1)]; P = max(1 - abs((a.conj() * b).sum()) ** 2 for a, b in zip(n, K)); w = 1 / s; ex = (w / 2 * np.sin(th)) ** 2 / (.25 + w * w / 4 - w / 2 * np.cos(th)); R['leave'].append([s, float(P), float(ex)])
    print('leaving the level (cone of 60 degrees): turns s, largest probability, from the turning platform:', ', '.join('%d %.1e %.1e' % tuple(x) for x in R['leave'][::3])); rng = np.random.default_rng(1984)
    for name, s in (('fast', 3), ('middle', 10), ('slow', 40)): road = cone(th, smooth); _, _, K = lead(road, s * TG, eig(road(0.)), keep=240); R['film_' + name] = [np.round(arrow(np.array(K))[:, 0], 4).tolist(), np.round([road(i / (len(K) - 1))[0] * 2 for i in range(len(K))], 4).tolist()]
    m = 12 if quick else 40; road, at = roads(rng, m); R['phase'] = []; A = []; v = np.linspace(0, 1, 1501); X = [at(x) for x in v]
    for j in range(m): A.append(inside(np.array([x[0][j] for x in X]), np.array([x[1][j] for x in X]), rng, 3 if quick else 10))
    A = np.array(A); s = 60 if quick else 150; G = {}
    for lev in (1, -1): p0 = eig(road(0.), lev); psi, E, _ = lead(road, s * TG, p0, n=60); G[lev] = wrap(np.angle((p0.conj() * psi).sum(-1)) + lev * E); e = wrap(G[lev] + lev * A / 2); print('level %+d: %d random roads, phase less clock against %s half the area: largest difference %.3f' % (lev, m, 'minus' if lev > 0 else 'plus', np.abs(e).max()))
    R['phase'] = np.c_[A, G[1], G[-1]].tolist(); R['speed'] = []; one, at1 = roads(np.random.default_rng(7), 1)
    for s in (60, 120): p0 = eig(one(0.)); psi, E, K = lead(one, s * TG, p0, keep=300); R['speed'].append([s, float(-E[0]), float(wrap(np.angle((p0.conj() * psi).sum()) + E[0]))])
    a1 = inside(np.array([at1(x)[0][0] for x in v]), np.array([at1(x)[1][0] for x in v]), rng, 10); R['speed_area'] = a1; print('one road, slowly and twice as slowly: clock part %.1f and %.1f turns, road part %.3f and %.3f, half the area %.3f' % (R['speed'][0][1] / TG, R['speed'][1][1] / TG, R['speed'][0][2], R['speed'][1][2], -a1 / 2))
    # Zuerich: d goes from the pole down to a cone, once round, and back; noise: the vertical part of d differs from shot to shot
    shots = 24 if quick else 60; R['echo'] = []; ramp = .2; bell = lambda u: np.clip(np.minimum(u, 1 - u) / ramp, 0, 1); B = lambda u: bell(u) ** 2 * (3 - 2 * bell(u)); go = lambda u: smooth(np.clip((u - ramp) / (1 - 2 * ramp), 0, 1)); dz = .5 * (1 + .04 * rng.normal(size=shots))
    for a in np.linspace(.2, 3.1, 4 if quick else 9):                                                                                       # a = side part over vertical part
        def path(sign): return lambda u: np.stack([.5 * a * B(u) * np.cos(2 * PI * sign * go(u)) + 0 * dz, .5 * a * B(u) * np.sin(2 * PI * sign * go(u)) + 0 * dz, dz], -1)
        T = 40 * TG; mix = np.ones((shots, 2)) / 2 ** .5 + 0j; p, _, _ = lead(path(1), T, mix); alone = 2 * (p[:, 0].conj() * p[:, 1]).mean(); p = p[:, ::-1]; p, _, _ = lead(path(-1), T, p); both = 2 * (p[:, 0].conj() * p[:, 1]).mean(); W = 2 * PI * (1 - 1 / (1 + a * a) ** .5); R['echo'].append([W, float(np.angle(both) % (2 * PI)), abs(both), abs(alone)])
    A = np.array(R['echo']); e = wrap(A[:, 1] - 2 * A[:, 0]); e = e if np.abs(e).max() < 1 else wrap(A[:, 1] + 2 * A[:, 0]); print('echo: phase against twice the area, largest difference %.3f; contrast with the flip %.2f to %.2f, without %.2f to %.2f' % (np.abs(e).max(), A[:, 2].min(), A[:, 2].max(), A[:, 3].min(), A[:, 3].max()))
    n = eig(np.array([one(u)[0] for u in np.linspace(0, 1, 401)])); n[-1] = n[0]; prod = lambda x, closed: float(-np.angle(np.prod([(x[i].conj() * x[i + 1]).sum() / abs((x[i].conj() * x[i + 1]).sum()) for i in range(400 if closed else 250)]))); R['hands'] = []
    for i in range(6): c = np.exp(1j * rng.uniform(0, 2 * PI, 401) * (i > 0)); c[-1] = c[0]; x = n * c[:, None]; R['hands'].append([prod(x, False), prod(x, True)])
    H = np.array(R['hands']); print('hands chosen by dice: open road %s; closed road %s' % (np.round(H[:, 0], 2).tolist(), np.round(H[:, 1], 4).tolist())); R['cyclic'] = []; B0 = np.array([0, 0, .5])
    for t in np.radians([20, 60, 90, 130]):
        p = p0 = eig(np.array([np.sin(t), 0, np.cos(t)])); clock = 0.
        for i in range(2000): clock -= arrow(p) @ B0 * TG / 2000; p = step(p, B0, TG / 2000)
        tot = float(np.angle((p0.conj() * p).sum())); R['cyclic'].append([float(t), tot, float(clock), float(wrap(tot - clock))])
    print('neutron in a steady field, one turn: total phase %s; clock %s; rest %s; minus half the cap %s' % tuple(np.round(x, 3).tolist() for x in (*np.array(R['cyclic']).T[1:], [float(wrap(-PI * (1 - np.cos(x[0])))) for x in R['cyclic']])))
    json.dump(R, open(OUT + '.json', 'w')); print('%.0f s' % (time.time() - t0))
