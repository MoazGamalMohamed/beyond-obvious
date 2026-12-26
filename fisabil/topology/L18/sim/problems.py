"""problems.py OUT.json [quick]: the theorems of the notes against the matrices they speak of, and the numbers in the answers of the problems. Reads bar.json from the folder of OUT.

spectrum   all levels of a film under a uniform magnet:  E^2 = s^2 |sin k|^2 + (eps_j(k) - J)^2  or with + J;  eps_j(k) > 0 = levels of the chain with the bridges t1(k), t2
sectors    the film splits into two halves that do not speak to each other (a mirror between floor and roof together with sigma_z); the whole number of each half
whisper    exact smallest level of a chain of N floors:  t_z = t2 u^N (1 - u^2) / (1 - u^(2N+2)),  where u solves  r = u (1 - u^(2N)) / (1 - u^(2N+2))
one face   a magnet on one face only: the whole number of the film stays 0 (one floor: magnet in the first room only, any strength; more floors: magnet on the lowest floor, weaker than its inner bridge t1)
hills      gap of a closed film (no border) with hills of height U0, against the bound  Delta - 2 U0
four       without the slanted bridges (t3 = 0) every face has four cones and the whole number is 0
mixing     two streets mixed by a random unitary matrix: the share p is spread evenly between 0 and 1
row        n walls one after the other: resistance between the two ends  1 + n p / (1 - p)
wall       R_top - R_bottom = 2 h/e^2 whatever p is; shares of the walls of bar.py against an even spread"""
import json, os, sys, numpy as np
from building import P, S0, SX, SY, SZ, K, chern, film, inside
from bar import TX, TY, T3, noise
Q = 'quick' in sys.argv; out = {}; s, t1, t2, t3 = (P[k] for k in ('s', 't1', 't2', 't3')); r = t1 / t2; g = np.random.default_rng(18); say = lambda *a: print(*a, flush=True)
def chain(N, a, b=t2): return np.diag([a if n % 2 == 0 else b for n in range(2 * N - 1)], 1) + np.diag([a if n % 2 == 0 else b for n in range(2 * N - 1)], -1)   # rooms in the order of the staircase
slanted = lambda x, y: t1 + t3 * (2 - np.cos(x) - np.cos(y))

# ---------- every level of the film
miss = 0
for N in (1, 2, 3, 5, 8):
    for _ in range(10 if Q else 60):
        x, y = g.uniform(-np.pi, np.pi, 2); J = g.uniform(-.9, .9); e = np.linalg.eigvalsh(chain(N, slanted(x, y))); e = e[N:]; w = np.sqrt(s * s * (np.sin(x) ** 2 + np.sin(y) ** 2) + np.r_[e - J, e + J] ** 2)
        miss = max(miss, abs(np.sort(np.r_[w, -w]) - np.linalg.eigvalsh(film(x, y, np.full(N, J)))).max())
out['spectrum'] = miss; say('all levels of the film, largest difference:', miss)

# ---------- two halves that do not speak
def mirror(N): R = np.zeros((2 * N, 2 * N)); R[np.arange(2 * N), 2 * N - 1 - np.arange(2 * N)] = 1; return K(R, SZ)
rows = []
for N, J in ((2, .1), (2, .3), (3, .05), (3, .2), (4, -.2)):
    X = mirror(N); a, b = film(.7, -1.1, np.full(N, J)), film(2.1, .4, np.full(N, J)); c = max(abs(X @ m - m @ X).max() for m in (a, b)); w, U = np.linalg.eigh(X); part = []
    for sign in (1, -1): V = U[:, abs(w - sign) < 1e-9]; part.append(chern(lambda x, y: V.conj().T @ film(x, y, np.full(N, J)) @ V, N, 24)[0])
    rows.append([N, J, *part]); say(f'floors {N}, J = {J:+.2f}: the mirror commutes to {c:.0e}; halves', np.round(part, 6))
out['sectors'] = rows

# ---------- the whisper, exact
def exact(N, r):
    lo, hi = 1e-9, 1 - 1e-12; f = lambda u: u * (1 - u ** (2 * N)) / (1 - u ** (2 * N + 2)) - r
    for _ in range(200): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m) < 0 else (lo, m)
    return lo ** N * (1 - lo * lo) / (1 - lo ** (2 * N + 2))
rows = [[N, q, float(np.linalg.eigvalsh(chain(N, q, 1.))[N]), exact(N, q), (1 - q * q) * q ** N] for q in (.3, .5, .7) for N in range(1, 13) if q < N / (N + 1)]
out['whisper'] = rows; z = np.array(rows); say('whisper: matrix against the exact formula', abs(z[:, 2] - z[:, 3]).max(), ' the short law at r = .5, N = 1 ... 5, relative:', np.round([a[4] / a[2] - 1 for a in rows if a[1] == .5][:5], 4))

# ---------- a magnet on one face only
rows = []
for N in (1, 2, 3):
    for J in ((.1, .2, .4, .8, 1.6) if N == 1 else (.1, .2, .3, .4)):
        H = (lambda x, y: film(x, y, np.r_[J, np.zeros(N - 1)])) if N > 1 else (lambda x, y: inside(x, y, 0.) - J * K(np.diag([1., 0]), SZ))
        c, gap = chern(H, 2 * N, 24); rows.append([N, J, c, gap])
z = np.array(rows); out['one'] = rows; say('a magnet on one face:', len(rows), 'films, largest |C| =', abs(z[:, 2]).max(), ' smallest gap', z[:, 3].min())

# ---------- no slanted bridges: four cones on every face
rows = [[N, J, chern(lambda x, y: film(x, y, np.full(N, J), t3=0.), 2 * N, 24)[0]] for N, J in ((2, .3), (3, .2), (4, .1))]; out['four'] = rows; say('without slanted bridges the whole number is', [round(q[2], 6) for q in rows])

# ---------- hills on a closed film
def torus(L, J, tw, U):
    n = L * L; i = np.arange(n).reshape(L, L); H = K(np.eye(n), (tw + 2 * T3) * K(SX, S0) - J * K(S0, SZ)).astype(complex); H += K(np.diag(U[0].ravel()), K(np.diag([1., 0]), S0)) + K(np.diag(U[1].ravel()), K(np.diag([0, 1.]), S0))
    for ax, T in ((0, TX), (1, TY)): A = np.zeros((n, n)); A[i.ravel(), np.roll(i, -1, ax).ravel()] = 1; H += K(A, T) + K(A.T, T.conj().T)
    return H
L, J, tw = 14, .4, .12; gap = 2 * (J - tw); rows = []
for U0 in np.linspace(0, .28, 3 if Q else 8):
    for seed in range(1 if Q else 6): e = np.linalg.eigvalsh(torus(L, J, tw, [U0 * (2 * noise(L, L, 1.6, seed + b) - 1) for b in (0, 400)])); rows.append([float(U0), float(e[2 * L * L] - e[2 * L * L - 1]), gap - 2 * float(U0)])
z = np.array(rows); out['hills'] = dict(gap=gap, rows=rows); say('hills:', len(rows), 'films, smallest (gap - bound) =', (z[:, 1] - z[:, 2]).min(), ' gap without hills', z[0, 1], 'formula', gap)

# ---------- two streets that forget
M = 20000; A = g.normal(size=(M, 2, 2)) + 1j * g.normal(size=(M, 2, 2)); q = np.linalg.qr(A)[0]; p = abs(q[:, 0, 0]) ** 2; out['mix'] = dict(mean=float(p.mean()), var=float(p.var()), hist=(np.histogram(p, 10, (0, 1))[0] / M * 10).tolist()); say('random mixing: mean', round(p.mean(), 3), 'variance', round(p.var(), 4), 'even spread', round(1 / 12, 4))
def walls(n, p):
    """n walls across the bar, one after the other; at each of them two streets come in and share p comes back to its own side.  Unknown: potential of the street that leaves each wall to the left and to the right; the ends of the bar are at V = 1 and V = 0.  Returns the resistance between the ends"""
    A, b = np.zeros((2 * n, 2 * n)), np.zeros(2 * n)
    for k in range(n):                                                      # left[k] = p in_left + (1 - p) in_right,  right[k] = (1 - p) in_left + p in_right;  in_left comes from right[k - 1], in_right from left[k + 1]
        for row, (u, v) in ((2 * k, (p, 1 - p)), (2 * k + 1, (1 - p, p))):
            A[row, row] += 1
            if k: A[row, 2 * k - 1] -= u
            else: b[row] += u
            if k < n - 1: A[row, 2 * k + 2] -= v
    return 1 / (1 - np.linalg.solve(A, b)[0])
rows = [[n, p, walls(n, p), 1 + n * p / (1 - p)] for n in (1, 2, 3, 5) for p in (.2, .5, .7)]; out['row'] = rows; z = np.array(rows); say('walls one after the other: network against 1 + n p / (1 - p), largest difference', abs(z[:, 2] - z[:, 3]).max(), ' two walls, p = 1/2:', walls(2, .5))
f = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'bar.json')
if os.path.exists(f):
    w = np.array(json.load(open(f))['wall']['each']); a = np.sort(w[:, 1]); n = len(a); D = max(abs(np.arange(1, n + 1) / n - a).max(), abs(np.arange(n) / n - a).max()); out['wall'] = dict(rule=float(abs((w[:, 2] - w[:, 3] - 2) / w[:, 2]).max()), rule_median=float(np.median(abs(w[:, 2] - w[:, 3] - 2))), D=float(D), limit=float(1.36 / n ** .5), spread=float(a.std()))
    say('walls: R_top - R_bottom - 2, median', out['wall']['rule_median'], 'largest as a share of R_top', out['wall']['rule'], ' distance from an even spread', round(D, 3), 'allowed at the 5 % level', round(1.36 / n ** .5, 3), ' standard deviation', round(a.std(), 3), 'even spread', round(12 ** -.5, 3))

# ---------- numbers of the answers
kB = 8.617333e-5; h, e = 6.62607015e-34, 1.602176634e-19; rk = h / e ** 2
read = lambda a, b: (a / (a * a + b * b), b / (a * a + b * b)); A = dict(rk=rk, half=.028 / 2 / kB, ratio=.028 / 2 / kB / .41)
A['floors'] = [[N, float(np.linalg.eigvalsh(chain(N, .5, 1.))[N])] for N in range(1, 7)]; A['paper'] = read(.096, .987); A['inverse'] = read(.098, 1.); A['tenth'] = read(.1, 1.); A['cr'] = read(.00013, 1.)
A['rosen'] = [dict(low=lo, high=hi, rule=hi - lo, p=(1 + lo / hi) / 2) for lo, hi in ((.207, 2.149), (.340, 2.348))]
A['clean'] = [float(np.exp(-A['half'] / T)) for T in (1., 4.2, 30.)]; A['cold'] = [float(np.exp(-T0 / .03)) for T0 in (.41, 1.11)]; A['room'] = [float(T * np.log(1e4)) for T in (77.,)]; A['heat'] = [float((1e-7) ** 2 * rk * x) for x in (1, 2)]
out['answers'] = A
for k, v in A.items(): say(k, v if not isinstance(v, list) else [x if isinstance(x, (dict, list)) else float('%.4g' % x) for x in v])
json.dump(out, open(sys.argv[1], 'w')); say('done')
