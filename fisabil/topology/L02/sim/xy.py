"""xy.py: arrows on a square lattice of L x L sites (the XY model), energy E = -J sum over neighbours of cos(theta_i - theta_j); units J = k_B = lattice constant = 1

mc    Monte Carlo at many temperatures and sizes (Wolff clusters, over-relaxation, Metropolis moves).
        rho   the stiffness: how much energy it costs to twist the arrows across the sample, taken from the fluctuations
        m     length of the mean arrow. It falls with L at every T > 0: no order
        nv    vortices per site: the winding number of the four arrows of every small square, counted as in Lecture 1
      checked against  energy per site -2 + T/2 + T^2/16  and  rho = 1 - T/4 - T^2/32  at low T, and the published transition T_c = 0.8929
corr  G(r) = <cos(theta_0 - theta_r)>: a power r^-eta below T_c; the slope is compared with T/(2 pi rho), rho = stiffness measured in the same run; exp(-r/xi)/sqrt(r) above T_c
warm  one sample warmed slowly by local moves only: pairs of vortices appear, then come apart (every picture is kept)
   python xy.py mc|corr|warm OUT.json [quick]
"""
import sys, json, time, numpy as np
from multiprocessing import Pool
from numba import njit
TC = .8929                                                              # Hasenbusch, J. Phys. A 38, 5869 (2005): 1/T_c = 1.1199


@njit(cache=True)
def seed(s): np.random.seed(s)


@njit(cache=True)
def metropolis(a, T, w):
    L = a.shape[0]
    for i in range(L):
        for j in range(L):
            o = a[i, j]; n = o + w * (2 * np.random.random() - 1); u, d, l, r = a[(i + 1) % L, j], a[i - 1, j], a[i, j - 1], a[i, (j + 1) % L]
            e = np.cos(o - u) + np.cos(o - d) + np.cos(o - l) + np.cos(o - r) - np.cos(n - u) - np.cos(n - d) - np.cos(n - l) - np.cos(n - r)
            if e <= 0 or np.random.random() < np.exp(-e / T): a[i, j] = n


@njit(cache=True)
def reflect(a):                                                         # over-relaxation: every arrow is mirrored at the field of its neighbours; the energy does not change
    L = a.shape[0]
    for i in range(L):
        for j in range(L):
            u, d, l, r = a[(i + 1) % L, j], a[i - 1, j], a[i, j - 1], a[i, (j + 1) % L]
            a[i, j] = 2 * np.arctan2(np.sin(u) + np.sin(d) + np.sin(l) + np.sin(r), np.cos(u) + np.cos(d) + np.cos(l) + np.cos(r)) - a[i, j]


@njit(cache=True)
def wolff(a, T, st, inside):                                            # one cluster is mirrored at a random line
    L = a.shape[0]; f = 2 * np.pi * np.random.random(); i, j = np.random.randint(L), np.random.randint(L); n = 1; st[0] = i * L + j; inside[:] = False; inside[i, j] = True; size = 0
    while n:
        n -= 1; c = st[n]; i, j = c // L, c % L; p = np.cos(a[i, j] - f); a[i, j] = np.pi + 2 * f - a[i, j]; size += 1
        for k in range(4):
            x, y = ((i + 1) % L, j) if k == 0 else ((i - 1) % L, j) if k == 1 else (i, (j + 1) % L) if k == 2 else (i, (j - 1) % L)
            if not inside[x, y]:
                q = np.cos(a[x, y] - f)
                if p * q > 0 and np.random.random() < 1 - np.exp(-2 * p * q / T): inside[x, y] = True; st[n] = x * L + y; n += 1
    return size


@njit(cache=True)
def look(a):                                                            # energy, sum of sin across x and y, length of the mean arrow, number of vortices
    L = a.shape[0]; e = sx = sy = mx = my = 0.; v = 0; w = lambda d: d - 2 * np.pi * np.round(d / (2 * np.pi))
    for i in range(L):
        for j in range(L):
            r, u, c = a[i, (j + 1) % L], a[(i + 1) % L, j], a[(i + 1) % L, (j + 1) % L]; o = a[i, j]
            e -= np.cos(r - o) + np.cos(u - o); sx += np.sin(r - o); sy += np.sin(u - o); mx += np.cos(o); my += np.sin(o)
            v += abs(int(np.round((w(r - o) + w(c - r) + w(u - c) + w(o - u)) / (2 * np.pi))))
    return e, sx, sy, np.sqrt(mx * mx + my * my), v


@njit(cache=True)
def vortices(a):                                                        # +1, -1 or 0 for every small square
    L = a.shape[0]; V = np.zeros((L, L), np.int8); w = lambda d: d - 2 * np.pi * np.round(d / (2 * np.pi))
    for i in range(L):
        for j in range(L):
            r, u, c = a[i, (j + 1) % L], a[(i + 1) % L, j], a[(i + 1) % L, (j + 1) % L]; o = a[i, j]; V[i, j] = int(np.round((w(r - o) + w(c - r) + w(u - c) + w(o - u)) / (2 * np.pi)))
    return V


@njit(cache=True)
def run(L, T, heat, take, s):
    np.random.seed(s); a = np.zeros((L, L)) if T < .9 else 2 * np.pi * np.random.random((L, L)); st = np.zeros(L * L + 4, np.int64); inside = np.zeros((L, L), np.bool_); out = np.zeros((take, 5)); w = min(np.pi, 1.6 * np.sqrt(T) + .2); nc = 1; acc = 0
    for k in range(heat): metropolis(a, T, w); reflect(a); acc += wolff(a, T, st, inside)
    nc = max(1, min(40, int(L * L / (acc / heat + 1) / 2)))
    for k in range(take):
        metropolis(a, T, w); reflect(a); reflect(a)
        for _ in range(nc): wolff(a, T, st, inside)
        out[k, 0], out[k, 1], out[k, 2], out[k, 3], out[k, 4] = look(a)
    return out


def point(q):
    L, T, take, s = q; o = run(L, T, take // 5, take, s); N = L * L; B = 20; e, sx, sy, m, v = o.T
    rho = lambda k: (-e[k].mean() / 2 - (np.mean(sx[k] ** 2) + np.mean(sy[k] ** 2)) / (2 * T)) / N
    k = np.arange(take); R = np.array([rho(k[k * B // take != b]) for b in range(B)])                   # error from leaving out one twentieth at a time
    bl = lambda x: float(np.std([x[k * B // take == b].mean() for b in range(B)]) / B ** .5)
    return dict(L=L, T=T, e=float(e.mean() / N), rho=float(rho(k)), drho=float(np.sqrt((B - 1) * ((R - R.mean()) ** 2).mean())), m=float(m.mean() / N), dm=bl(m) / N, nv=float(v.mean() / N), dnv=bl(v) / N)


@njit(cache=True)
def corr(L, T, heat, take, s, rmax):
    np.random.seed(s); a = np.zeros((L, L)); st = np.zeros(L * L + 4, np.int64); inside = np.zeros((L, L), np.bool_); G = np.zeros((10, rmax + 1)); S = np.zeros((take, 5)); w = min(np.pi, 1.6 * np.sqrt(T) + .2)
    for k in range(heat): metropolis(a, T, w); reflect(a); wolff(a, T, st, inside)
    for k in range(take):
        metropolis(a, T, w); reflect(a); reflect(a)
        for _ in range(3): wolff(a, T, st, inside)
        S[k, 0], S[k, 1], S[k, 2], S[k, 3], S[k, 4] = look(a)
        for r in range(rmax + 1):
            c = 0.
            for i in range(0, L, 2):
                for j in range(0, L, 2): c += np.cos(a[i, j] - a[(i + r) % L, j]) + np.cos(a[i, j] - a[i, (j + r) % L])
            G[k * 10 // take, r] += c / (L * L / 2)
    return G / (take / 10), S


@njit(cache=True)
def warm(L, T0, T1, steps, every, s):                                    # local moves only, small steps: one sweep is one unit of time
    np.random.seed(s); a = np.zeros((L, L)); n = steps // every; F = np.zeros((n, L, L)); Q = np.zeros(n)
    for k in range(3000): metropolis(a, T0, 1.2)
    for k in range(steps):
        T = T0 + (T1 - T0) * k / steps; metropolis(a, T, .9)
        if k % every == 0: F[k // every] = a; Q[k // every] = T
    return F, Q


if __name__ == '__main__':
    what, out = sys.argv[1:3]; quick = len(sys.argv) > 3; t0 = time.time()
    if what == 'mc':
        Ls = [8, 16, 32] if quick else [8, 16, 32, 64, 128]; Ts = [.1, .5, .8, .9, 1.0, 1.3] if quick else [.05, .1, .2, .3, .4, .5, .6, .7, .75, .8, .84, .87, .8929, .92, .95, 1., 1.05, 1.1, 1.2, 1.3, 1.5]
        jobs = [(L, T, 4000 if quick else 40000 if L < 64 else 16000 if L < 128 else 8000, 7 * L + int(1000 * T)) for L in Ls[::-1] for T in Ts]
        with Pool(4) as p: R = p.map(point, jobs, 1)
        for r in R:
            if r['T'] <= .2 and r['L'] == Ls[-1]: T = r['T']; print('T %.2f  energy %.5f (formula %.5f)   rho %.5f +- %.5f (formula %.5f)' % (T, r['e'], -2 + T / 2 + T * T / 16, r['rho'], r['drho'], 1 - T / 4 - T * T / 32))
        for L in Ls:
            q = sorted((r for r in R if r['L'] == L), key=lambda r: r['T']); x = [r['rho'] - 2 * r['T'] / np.pi for r in q]
            for a, b, c, d in zip(q, q[1:], x, x[1:]):
                if c > 0 >= d: print('L %4d: rho meets the line 2T/pi at T = %.4f' % (L, a['T'] + (b['T'] - a['T']) * c / (c - d)))
            r = min(q, key=lambda r: abs(r['T'] - TC)); print('        at T = %.4f: rho pi/2T = %.4f   (1 + 1/(2 ln L + 3.8) = %.4f)' % (r['T'], r['rho'] * np.pi / 2 / r['T'], 1 + 1 / (2 * np.log(L) + 3.8)))
        json.dump(R, open(out, 'w'))
    if what == 'corr':
        L, rm, tk = (64, 24, 1000) if quick else (256, 64, 3000); J = [(L, T, tk // 3, tk, 5 + k, rm) for k, T in enumerate((.4, .7, .89, 1.1))]
        with Pool(4) as p: G = p.starmap(corr, J)
        R = []
        for (_, T, *_), (g, S) in zip(J, G):
            m, d = g.mean(0), g.std(0) / 10 ** .5; r = np.arange(rm + 1); k = (r >= 4) & (r <= L // 8); eta = -np.polyfit(np.log(r[k]), np.log(m[k]), 1)[0]; z = np.polyfit(r[4:16], np.log(np.maximum(m[4:16], 1e-9) * r[4:16] ** .5), 1); xi = -1 / z[0]
            rho = float(-S[:, 0].mean() / 2 - (np.mean(S[:, 1] ** 2) + np.mean(S[:, 2] ** 2)) / (2 * T)) / L ** 2; R.append(dict(L=L, T=T, G=m.tolist(), dG=d.tolist(), eta=float(eta), xi=float(xi), A=float(np.exp(z[1])), rho=rho))
            print('T %.2f: ' % T + ('eta from the slope %.4f, from the stiffness T/(2 pi rho) = %.4f' % (eta, T / (2 * np.pi * rho)) if T < TC else 'decay length %.2f' % xi))
        json.dump(R, open(out, 'w'))
    if what == 'warm':
        F, Q = warm(48, .55, 1.25, 24000 if quick else 48000, 40, 11); V = [vortices(f) for f in F]; print('vortices in the first, middle and last picture', [int(abs(v).sum()) for v in (V[0], V[len(V) // 2], V[-1])], ' sum of all charges', {int(v.sum()) for v in V})
        np.savez_compressed(out.replace('.json', '.npz'), a=np.mod(F, 2 * np.pi).astype(np.float32), T=Q, V=np.array(V, np.int8))
    print('%.0f s' % (time.time() - t0))
