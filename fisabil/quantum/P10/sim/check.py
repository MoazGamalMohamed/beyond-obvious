"""check.py OUT.json : the ten answers of the tenth problem session, checked by programs that do not use the laws of the solutions.
The board of nine is only its drawing: qubits 1-9 row by row, checks Z1Z4, Z2Z3Z5Z6, Z4Z5Z7Z8, Z6Z9 (orange squares) and X2X3, X1X2X4X5, X5X6X8X9, X7X8 (blue squares).
   1  twoflips   all 512 amplitudes: the pairs X5X6 and X5X8, the smallest correction, then all 36 pairs
   2  paths      two chains that cross the board: do they give the same state?
   3  nine       every one of the 512 patterns of flips: probability of a loss, and the p at which nine qubits are as good as one
   4  helper     the measuring circuit of Z4Z5Z7Z8 with ten qubits (1024 amplitudes): Z on the helper after the second gate, for two orders
   5  twostories every history of flips and wrong readouts with its probability (chain of 512 states over the rounds): which explanation is right, and how often?
   6  row        n qubits in a row, the majority decides: random flips
   7  lambda     the whole circuit of Lecture 27 (threshold.py) at two gate errors: how much does the board gain with each step?
   8  queue      a decoder that needs 1.3 microseconds for a round, alone or with a partner: event by event
   9  bursts     rare events at random times, once an hour: the part of all rounds that they hit; then the side at which a bigger board stops helping
  10  oneday     the error of one round repeated round after round for a day; the side grows until the loss stays below one percent
The last entry, table, holds our results beside these. Fixed seeds: a second run gives the same numbers. Needs numpy and pymatching. About a minute on four cores."""
import itertools, json, sys, time
from multiprocessing import Pool
import numpy as np
import threshold as TH
R = {}; RNG = np.random.default_rng
Zs, Xs = ('14', '2356', '4578', '69'), ('23', '1245', '5689', '78'); bits = lambda s: sum(1 << (int(c) - 1) for c in s); I = np.arange(512); par = lambda v: np.array([bin(int(k)).count('1') & 1 for k in np.atleast_1d(v)])
def flip(s, v): return v[np.arange(len(v)) ^ bits(s)]                          # X on the qubits s
def sign(s, v): return v * (1 - 2 * par(np.arange(len(v)) & bits(s)))         # Z on the qubits s
def project(f, s, v, r=0): return (v + (1 - 2 * r) * f(s, v)) / 2
def norm(v): return v / np.linalg.norm(v)
def words():
    out = []
    for start in (0, bits('147')):                                             # all in 0, and the same with one chain flipped; then every blue square is measured with result +1
        v = np.zeros(512, complex); v[start] = 1
        for s in Xs: v = project(flip, s, v)
        out.append(norm(v))
    return out
W0, W1 = words(); PSI = .6 * W0 + (.48 + .64j) * W1; same = lambda u, v: bool(abs(abs(np.vdot(u, v)) - 1) < 1e-9)
def syn(f, S, v): return ''.join('0' if np.vdot(v, f(s, v)).real > 0 else '1' for s in S)
def book(e, f, S):                                                             # smallest correction for every list of results
    L = {}
    for w in range(5):
        for q in itertools.combinations('123456789', w): L.setdefault(syn(f, S, e(''.join(q), PSI)), ''.join(q))
    return L
LX, LZ = book(flip, sign, Zs), book(sign, flip, Xs)


def twoflips():
    out = {}; good = []
    for q in itertools.combinations('123456789', 2):
        q = ''.join(q); v = flip(q, PSI); r = syn(sign, Zs, v); ok = same(flip(LX[r], v), PSI); good.append(int(ok))
        if q in ('56', '58'): out[q] = {'lit': [z for z, k in zip(Zs, r) if k == '1'], 'fix': LX[r], 'ok': ok}
    R['twoflips'] = {**out, 'good': sum(good), 'map': good}


def paths(): R['paths'] = {'same': same(flip('147', PSI), flip('369', PSI)), 'changed': not same(flip('147', PSI), PSI), 'product': same(flip('134679', PSI), PSI), 'seven': sum(same(flip(''.join(q), PSI), flip('147', PSI)) for q in itertools.combinations('123456789', 3))}


def nine():
    w = par(0); n = np.array([bin(k).count('1') for k in I]); lost = np.zeros(512, bool)
    for k in I: q = ''.join(str(j + 1) for j in range(9) if k >> j & 1); v = flip(q, PSI); lost[k] = not same(flip(LX[syn(sign, Zs, v)], v), PSI)
    f = lambda p: float((p ** n * (1 - p) ** (9 - n))[lost].sum()); a, b = 1e-3, .3
    while b - a > 1e-9: m = (a + b) / 2; a, b = (m, b) if f(m) < m else (a, m)
    R['nine'] = {'two': int(lost[n == 2].sum()), '0.01': f(.01), '0.001': f(.001), 'even': a, 'curve': [[float(p), f(p)] for p in np.logspace(-3, -.5, 26)]}


def helper():
    out = {}; J = np.arange(1024)
    for order in ('4578', '4758'):
        v = np.concatenate([PSI, 0 * PSI])                                     # helper = bit 9, starts in 0
        for t, q in enumerate(order):
            v = np.where(J >> int(q) - 1 & 1, v[J ^ 512], v)                   # CNOT: the qubit controls, the helper is flipped
            if t == 1: v = v * (1 - 2 * (J >> 9 & 1))                          # Z on the helper after the second gate
        k = int(np.linalg.norm(v[512:]) > .5); u = norm(v[512 * k:512 * k + 512]); r = syn(flip, Xs, u); out[order] = {'read': k, 'lit': [x for x, b in zip(Xs, r) if b == '1'], 'fix': LZ[r], 'ok': same(sign(LZ[r], u), PSI)}
    R['helper'] = out


def twostories():
    """rounds 1 ... 6; Z1Z4 is read 0 1 1 1 1 1 and Z4Z5Z7Z8 is read 0 0 1 1 1 1, the two other squares always 0. P[s, x]: probability of all readings so far, with the flips x on the board"""
    p, out = .01, {}; T = np.array([(p ** bin(int(k)).count('1')) * (1 - p) ** (9 - bin(int(k)).count('1')) for k in I]); Y = np.stack([par(I & bits(z)) for z in Zs]); mix = T[I[:, None] ^ I[None]]
    for ratio in (1, 4):
        q = ratio * p; P = np.eye(512)[0]
        for t in range(1, 7):
            P = mix @ P
            for z, r in zip(range(4), ('011111'[t - 1], '000000'[t - 1], '001111'[t - 1], '000000'[t - 1])): P = P * np.where(Y[z] == int(r), 1 - q, q)
        side = np.array([bin(int(k)).count('1') for k in I & 7]) % 2; ok = np.array([np.array_equal(Y[:, k], [1, 0, 1, 0]) for k in I]); one, two = P[ok & (side == 0)].sum(), P[ok & (side == 1)].sum()      # the first row crossed an even number of times: X4 and its equals; odd: X1X7 and its equals
        out[str(ratio)] = {'X4': float(one / P.sum()), 'X1X7': float(two / P.sum())}
    R['twostories'] = out


def row():
    g = RNG(6); out = {'curves': {}}
    def lost(n, p, N=400000): return float((g.binomial(n, p, N) > n / 2).mean())      # the majority is wrong
    out['11'] = lost(11, .1, 20000000)
    for n in (3, 11, 51): out['curves'][n] = [[p, lost(n, p)] for p in (.1, .2, .3, .35, .4, .45, .5, .55, .6)]
    R['row'] = out


def cjob(a): d, p, n, seed = a; r = TH.cjob(a); return [d, p, r[3], r[1] * n]
def lam():
    J = [(d, p, n, 50 * d + i) for i, (p, N) in enumerate(((.00625, (20000, 20000, 20000)), (.0025, (200000, 400000, 320000)))) for d, n in zip((3, 5, 7), N)]
    J = [(d, p, n // 4, s * 10 + k) for d, p, n, s in J for k in range(4)]
    with Pool(4) as q: r = np.array(q.map(cjob, J, chunksize=1)).reshape(6, 4, 4)
    e = {}
    for b in r: e.setdefault(str(b[0, 1]), []).append([int(b[0, 0]), float(b[:, 2].mean()), float(b[:, 3].sum())])
    R['lambda'] = {'eps': e, **{p: [v[0][1] / v[1][1], v[1][1] / v[2][1]] for p, v in e.items()}}


def queue():
    out = {}; N = 909091
    for name, k in (('one', 1), ('two', 2)):
        free = [0.] * k; late = []
        for i in range(N):
            t = 1.1 * (i + 1); j = i % k; free[j] = max(free[j], t) + 1.3; late.append(free[j] - t)
        out[name] = {'last': late[-1], 'curve': late[::N // 10]}
    R['queue'] = out


def bursts():
    g = RNG(9); hours = 200000; n = g.poisson(1, hours).sum(); rounds_ = 3600 / 1.1e-6 * hours; floor = float(n / rounds_); out = {'floor': floor}; d, e, L = 7, 1.43e-3, []
    while d < 90: L.append([d, e, e + floor]); d += 2; e /= 2.14
    R['bursts'] = {'floor': floor, 'curve': L, 'side': next(d for d, e, _ in L if e < floor)}


def oneday():
    out = {}; N = round(86400 / 1.1e-6)
    def loss(e):                                                               # probability of an odd number of flips after N rounds, by doubling the time again and again
        a, tot, k = e, 0., N
        while k:
            if k & 1: tot = tot * (1 - a) + a * (1 - tot)
            a = 2 * a * (1 - a); k >>= 1
        return tot
    for name, e, L in (('today', 1.43e-3, 2.14), ('better', 8.9e-5, 4.5)):
        d = 7
        while loss(e) > .01: d += 2; e /= L
        out[name] = {'d': d, 'N': 2 * d * d - 1, 'loss': loss(e)}
    out['rounds'] = N; out['floor'] = loss(R['bursts']['floor']); R['oneday'] = out


if __name__ == '__main__':
    for f in (twoflips, paths, nine, helper, twostories, row, lam, queue, bursts, oneday): t = time.time(); f(); print('%-10s %.1f s' % (f.__name__, time.time() - t), flush=True)
    e = R['lambda']; o = R['oneday']; R['table'] = {'twoflips': [[1, 0], [int(R['twoflips'][k]['ok']) for k in ('56', '58')]], 'paths': [[1, 8], [int(R['paths']['same']), R['paths']['seven']]], 'nine': [[.0018, .056], [R['nine']['0.01'], R['nine']['even']]], 'helper': [[0, 1], [int(R['helper'][k]['ok']) for k in ('4578', '4758')]],
        'twostories': [[.5, .8], [R['twostories'][k]['X4'] for k in '14']], 'row': [[.0036, .5], [R['row']['11'], [v[1] for v in R['row']['curves'][51] if v[0] == .5][0]]], 'lambda': [[1.6, 4.], [float(np.mean(e[k])) for k in ('0.00625', '0.0025')]], 'queue': [[.18, 1.3e-6], [R['queue'][k]['last'] * 1e-6 for k in ('one', 'two')]],
        'bursts': [[3.1e-10, 49], [R['bursts']['floor'], R['bursts']['side']]], 'oneday': [[9521, 2449], [o['today']['N'], o['better']['N']]]}; [print(k, v) for k, v in R['table'].items()]
    json.dump(R, open(sys.argv[1], 'w'), default=int)
