"""mult.py OUT.json : the multiplication gate U_a |y> = |a y mod N>, built from nothing but turns of one qubit, controlled turns, H, X, CNOT and controlled swaps.
Registers: c (control) | y, n qubits | b, n+1 qubits, the sum | w, one work qubit for the comparison. Together 2n+3.
Adding a known number is a turn of every qubit of the Fourier transform of b; a comparison is the highest qubit of a difference; the work qubit is cleaned by a second comparison.
The program follows all amplitudes, gate after gate. Tests: every y with every base; the work qubits come back to 0; the number of gates. Then the whole order-finding circuit with one counting qubit,
without errors and with random errors after the gates."""
import json, math, sys
import numpy as np
R = {}


class Machine:
    """the amplitudes of 2n+3 qubits (first axis: copies of the experiment); every gate is counted; after a gate each of its qubits gets a random X, Y or Z so that the gate fails with probability p"""
    def __init__(s, n, copies=1, p=0., rng=None):
        s.n, s.k, s.B, s.p, s.rng = n, 2 * n + 3, copies, p, rng; s.psi = np.zeros((copies, 1 << s.k), complex); s.c, s.y, s.b, s.w = 0, list(range(1, n + 1)), list(range(n + 1, 2 * n + 2)), 2 * n + 2; s.idx = np.arange(1 << s.k); s.count = {}; s.masks = {}

    def on(s, qs):
        key = tuple(sorted(qs))
        if key not in s.masks: m = np.ones(1 << s.k, bool); [np.logical_and(m, s.idx >> q & 1 == 1, out=m) for q in key]; s.masks[key] = np.flatnonzero(m)
        return s.masks[key]

    def tally(s, name, qs):
        s.count[name] = s.count.get(name, 0) + 1
        if s.p and len(qs) > 1:
            for i in np.flatnonzero(s.rng.random(s.B) < s.p):                                           # an error: a random Pauli on both qubits, not the identity on both
                e = int(s.rng.integers(1, 4 ** len(qs)))
                for q in qs: s.pauli(i, q, e & 3); e >>= 2

    def pauli(s, i, q, e):
        if e == 0: return
        v = s.psi[i]; one = s.idx >> q & 1
        if e & 1: v = v[s.idx ^ 1 << q]
        if e & 2: v = v * (1 - 2 * one)
        s.psi[i] = v

    def phase(s, turn, *qs):
        """turns the amplitudes in which all qubits qs are 1 by `turn` of a full circle"""
        s.psi[:, s.on(qs)] *= np.exp(2j * math.pi * turn); s.tally(f'turn on {len(qs)}', qs)

    def h(s, q):
        z = s.psi.reshape(s.B, -1, 2, 1 << q); a = z[:, :, 0] + z[:, :, 1]; z[:, :, 1] = z[:, :, 0] - z[:, :, 1]; z[:, :, 0] = a; s.psi *= 2 ** -.5; s.tally('H', (q,))

    def flip(s, q, *ctl):
        """X, CNOT or Toffoli"""
        i = s.on((q, *ctl)); j = i ^ 1 << q; s.psi[:, i], s.psi[:, j] = s.psi[:, j].copy(), s.psi[:, i].copy(); s.tally(('X', 'CNOT', 'Toffoli')[len(ctl)], (q, *ctl))

    def cswap(s, c, p, q): s.flip(p, q); s.flip(q, c, p); s.flip(p, q)

    # ---- arithmetic
    def fourier(s, sign=1):
        """Fourier transform of the register b, without the final change of order; sign = -1 is the inverse"""
        steps = [(j, k) for j in reversed(range(len(s.b))) for k in range(j, -1, -1)]
        for j, k in (steps if sign > 0 else reversed(steps)):
            if j == k: s.h(s.b[j])
            else: s.phase(sign / 2 ** (j - k + 1), s.b[j], s.b[k])

    def add(s, v, *ctl):
        """b -> b + v on the transformed register: qubit j turns by v / 2^(j+1) of a circle. No carry anywhere"""
        for j, q in enumerate(s.b): s.phase(v / 2 ** (j + 1) % 1, q, *ctl)

    def add_mod(s, v, N, *ctl, clean=True):
        """b -> b + v mod N if all controls are 1 (b < N); the work qubit w learns whether the sum was below N, and must forget it"""
        top = s.b[-1]; s.add(v, *ctl); s.add(-N); s.fourier(-1); s.flip(s.w, top); s.fourier(); s.add(N, s.w)
        if clean: s.add(-v, *ctl); s.fourier(-1); s.flip(top); s.flip(s.w, top); s.flip(top); s.fourier(); s.add(v, *ctl)

    def times(s, a, N):
        """y -> a y mod N if c = 1: the product is collected in b, the two registers are swapped, and the old y is removed with the inverse of a"""
        s.fourier(); [s.add_mod(a * 2 ** i % N, N, s.c, s.y[i]) for i in range(s.n)]; s.fourier(-1)
        for i in range(s.n): s.cswap(s.c, s.y[i], s.b[i])
        d = pow(a, -1, N); s.fourier(); [s.add_mod(-d * 2 ** i % N, N, s.c, s.y[i]) for i in range(s.n)]; s.fourier(-1)


def test(N, bases):
    """every y at once (as copies), for the bases given; returns the largest amplitude found in a wrong place, and the gates of one multiplication"""
    n = N.bit_length(); worst = 0.
    for a in bases:
        for c in (0, 1): m = Machine(n, N); y = np.arange(N); m.psi[y, c + 2 * y] = 1; m.times(a, N); out = a * y % N if c else y; worst = max(worst, float(abs(abs(m.psi[y, c + 2 * out]) - 1).max()))
    return worst, m.count


def order_circuit(a, N, t, copies, p, rng):
    """order finding with one counting qubit; returns the measured numbers m"""
    m = Machine(N.bit_length(), copies, p, rng); m.psi[:, 2] = 1; known = np.zeros(copies); out = np.zeros(copies, int); one = m.idx & 1 == 1
    for k in range(t):
        m.h(0); m.times(pow(a, 2 ** (t - 1 - k), N), N); m.psi[:, one] *= np.exp(-2j * math.pi * known)[:, None]; m.h(0)
        P = (abs(m.psi[:, one]) ** 2).sum(1); b = rng.random(copies) < P; keep = np.where(b[:, None], m.psi[:, one], m.psi[:, ~one]) / np.sqrt(np.where(b, P, 1 - P))[:, None]
        m.psi[:] = 0; m.psi[:, ~one] = keep; out |= b.astype(int) << k; known = (known + b / 2) / 2
    return out, sum(v for g, v in m.count.items() if g not in ('H', 'X', 'turn on 1'))


def gates(n):
    """the formula: gates on two or three qubits in one controlled multiplication: 2n additions with a remainder, 4 more Fourier transforms, n swaps"""
    return 2 * n * (4 * n * (n + 1) // 2 + (n + 1) + 3 * (n + 1) + 2) + 4 * n * (n + 1) // 2 + 3 * n


if __name__ == '__main__':
    part = sys.argv[2] if len(sys.argv) > 2 else 'all'
    if part in ('all', 'test'):
        for N, bases in ((15, [2, 4, 7, 8, 11, 13, 14]), (21, [2, 5, 10]), (35, [8])):
            w, c = test(N, bases); G = sum(v for g, v in c.items() if g not in ('H', 'X', 'turn on 1')); R[f'test{N}'] = [w, c, G, gates(N.bit_length())]; print(N, w, G, gates(N.bit_length()), flush=True)
    if part in ('all', 'noise'):
        R['noise'] = []
        for p, batches in ((0, 1), (1e-4, 8), (3e-4, 8), (1e-3, 8), (3e-3, 8), (1e-2, 8)):          # 100 runs at a time: the arrays stay small, which is faster
            rng = np.random.default_rng(int(p * 1e6) + 1); runs = [order_circuit(7, 15, 3, 100, p, rng) for _ in range(batches)]; G = runs[0][1]; m = np.concatenate([r[0] for r in runs])
            R['noise'].append({'p': p, 'gates': G, 'copies': len(m), 'even': float((m % 2 == 0).mean()), 'none': math.exp(-p * G), 'P': (np.bincount(m, minlength=8) / len(m)).tolist()}); print(R['noise'][-1], flush=True)
    json.dump(R, open(sys.argv[1], 'w'))
