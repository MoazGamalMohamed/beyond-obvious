"""protocol.py OUT.json : the whole key distribution of Bennett and Brassard, photon after photon.
Every photon is a pair of amplitudes. Every outcome is drawn by lot with the squares of the amplitudes; no error rate and no other result is written into the program.
   clean     nobody listens
   direction somebody measures every photon in one direction of the plane z x, or in y, and sends a new photon in the state that was found
   length    how many compared bits show the listener?
   noise     the channel turns each photon by a small random angle, as the air and the moving satellite do
   lists     the message, the key and the encrypted message: how often does each value of the encrypted bit occur?
Change N (number of photons), SEED, ANGLES."""
import json, sys, time
import numpy as np
N, SEED, ANGLES = 400000, 9, list(range(0, 91, 10))
R, t0 = {}, time.time()


def photon(bit, x):
    """state of the photon: bit 0 or 1, in the direction z (x = 0) or x (x = 1)"""
    h = 2 ** -.5; a = np.where(x == 0, 1. - bit, h); b = np.where(x == 0, 1. * bit, h * (1 - 2 * bit)); return np.stack([a, b], 1).astype(complex)


def basis(kind, deg=0.):
    """the two states that a measurement can find: a direction in the plane z x (deg from z), or the direction y"""
    if kind == 'y': return np.array([[1, 1j], [1, -1j]]) / 2 ** .5
    c, s = np.cos(np.radians(deg) / 2), np.sin(np.radians(deg) / 2); return np.array([[c, s], [-s, c]], complex)


def measure(psi, B, rng):
    """outcome 0 or 1 for each photon; B is one basis for all photons (2 x 2) or one for each (n x 2 x 2)"""
    a = np.einsum('ij,nj->ni', B.conj(), psi) if B.ndim == 2 else np.einsum('nij,nj->ni', B.conj(), psi); p = np.abs(a) ** 2; return (rng.random(len(p)) > p[:, 0] / p.sum(1)).astype(int)


ZX = np.stack([basis('zx', 0), basis('zx', 90)])


def run(n, rng, listener=None, turn=0.):
    """one night: n photons that arrive. Returns the bits of the sender, of the receiver and of the listener, and the choice of the direction at both ends"""
    bit, x, y = (rng.integers(0, 2, n) for _ in range(3)); psi = photon(bit, x); eve = None
    if listener is not None:
        B = listener if listener.ndim == 2 else listener[rng.integers(0, len(listener), n)]; eve = measure(psi, B, rng); psi = B[eve] if B.ndim == 2 else B[np.arange(n), eve]
    if turn: a = np.radians(rng.normal(0, turn, n)) / 2; c, s = np.cos(a), np.sin(a); psi = np.stack([c * psi[:, 0] - s * psi[:, 1], s * psi[:, 0] + c * psi[:, 1]], 1)
    return bit, measure(psi, ZX[y], rng), eve, x, y


rng = np.random.default_rng(SEED)
bit, got, _, x, y = run(N, rng); k = x == y; R['clean'] = {'kept': float(k.mean()), 'error': float((bit != got)[k].mean()), 'error_other': float((bit != got)[~k].mean())}
# the first twenty photons, for the page of the table
r = np.random.default_rng(20); b, g, _, x, y = run(20, r); R['twenty'] = {'bit': b.tolist(), 'x': x.tolist(), 'y': y.tolist(), 'got': g.tolist()}
r = np.random.default_rng(33); b, g, e, x, y = run(20, r, ZX); R['twenty_listener'] = {'bit': b.tolist(), 'x': x.tolist(), 'y': y.tolist(), 'got': g.tolist()}
R['direction'] = []
for d in ANGLES:
    b, g, e, x, y = run(N, rng, basis('zx', d)); k = x == y; R['direction'].append([d, float((b != g)[k].mean()), float((b == e)[k].mean())])
b, g, e, x, y = run(N, rng, basis('y')); k = x == y; R['y'] = float((b != g)[k].mean()); b, g, e, x, y = run(N, rng, ZX); k = x == y; R['z_or_x'] = [float((b != g)[k].mean()), float((b == e)[k].mean())]
# how many compared bits: nights in which no difference is seen
b, g, e, x, y = run(4 * N, rng, ZX); w = (b != g)[x == y]; R['length'] = []
for n in (1, 2, 4, 6, 8, 10, 14, 18, 22, 26, 30): m = len(w) // n; R['length'].append([n, float((~w[:m * n].reshape(m, n).any(1)).mean()), m])
b, g, _, x, y = run(N, rng, turn=12.); k = x == y; R['noise'] = float((b != g)[k].mean())
# the encrypted bit: a message that is mostly 0, a key bit drawn by lot
m = (rng.random(N) < .1).astype(int); c = m ^ rng.integers(0, 2, N); R['pad'] = {'message_ones': float(m.mean()), 'cipher_ones_if_0': float(c[m == 0].mean()), 'cipher_ones_if_1': float(c[m == 1].mean())}
json.dump(R, open(sys.argv[1], 'w')); print(json.dumps({k: v for k, v in R.items() if 'twenty' not in k})); print('%.1f s' % (time.time() - t0))
