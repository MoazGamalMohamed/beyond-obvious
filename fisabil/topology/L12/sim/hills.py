"""hills.py OUT.json : electrons on a hilly sheet in a strong magnetic field, from the Schroedinger equation on a lattice alone.

A square sheet of S x S places, closed at both pairs of edges, NF flux quanta through it, hopping 1, charge -e, field out of the sheet; on it a landscape V of smooth hills and
valleys by dice (reach D places, height W in units of hbar w). The NF lowest states are computed (they are the first step of the ladder). Nothing about drift, contour lines
or seats is put in. These are the tests:
  line     every state against the landscape: does it live where the landscape has the height of its energy?
  count    the number of states below an energy against the wet area of the landscape at the same water level, in units of the seat h / (e B)
  cross    which states reach across the whole sheet?
  walk     a round packet is let go on a hillside: its centre against a line of equal height, its speed against the slope / (e B)
Units of the output: length = magnetic length l, energy = hbar w.
"""
import json, sys
import numpy as np
from scipy.sparse import csr_matrix

S, NF, D, W = 120, 225, 11., .12                                   # places on a side, flux quanta, reach of the hills, their height (rms) over hbar w


def sheet(V, S, NF):
    """The lattice electron in the gauge A = (0, B x); the seam of the closed sheet carries the turn of the clock that belongs to it."""
    f = 2 * np.pi * NF / S ** 2; x, y = np.meshgrid(np.arange(S), np.arange(S), indexing='ij'); i = (x * S + y).ravel(); up = (x * S + (y + 1) % S).ravel(); rt = (((x + 1) % S) * S + y).ravel()
    a = -np.exp(-1j * f * x).ravel(); b = -np.where(x == S - 1, np.exp(1j * f * S * y), 1).ravel()
    H = csr_matrix((np.r_[a, b], (np.r_[up, rt], np.r_[i, i])), shape=(S * S, S * S)); return H + H.conj().T + csr_matrix((4 + V.ravel(), (i, i)), shape=(S * S, S * S))


def lowest(H, n, cut, rng, top=9., deg=44, rounds=4):
    """The n lowest states of H when a gap lies above them: a polynomial that is large below `cut` and small between `cut` and `top`, applied to random vectors, then a small matrix."""
    c, h = (top + cut) / 2, (top - cut) / 2; X = rng.normal(size=(H.shape[0], n)) + 1j * rng.normal(size=(H.shape[0], n))
    for _ in range(rounds):
        A, B = X, (H @ X - c * X) / h
        for _ in range(deg - 1): A, B = B, 2 * (H @ B - c * B) / h - A
        X = np.linalg.qr(B)[0]; e, u = np.linalg.eigh(X.conj().T @ (H @ X)); X = X @ u
    return e, X, np.linalg.norm(H @ X - X * e, axis=0)


def land(S, D, rng):
    """Smooth hills by dice, mean 0, rms 1."""
    k = np.fft.fftfreq(S) * 2 * np.pi; v = np.fft.ifft2(np.fft.fft2(rng.normal(size=(S, S))) * np.exp(-(k[:, None] ** 2 + k[None] ** 2) * D ** 2 / 4)).real; v -= v.mean(); return v / v.std()


def soft(V, l, n=0):
    """The landscape that an electron on step n = 0 feels: averaged over its small circle (a disc of the size of l)."""
    S = len(V); k = np.fft.fftfreq(S) * 2 * np.pi; return np.fft.ifft2(np.fft.fft2(V) * np.exp(-(k[:, None] ** 2 + k[None] ** 2) * l * l / 4)).real


if __name__ == '__main__':
    import time; t0 = time.time(); rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 5); f = 2 * np.pi * NF / S ** 2; w = 2 * f; l = 1 / np.sqrt(f); V = W * w * land(S, D, rng); H = sheet(V, S, NF)
    E, P, err = lowest(H, NF + 8, 1.35 * w, rng); print('largest error of a state %.1e' % err[:NF].max()); print('lattice places in one magnetic length %.2f, sheet %.1f l wide, gap above the first step %.2f hbar w (%.0f s)' % (l, S / l, (E[NF] - E[NF - 1]) / w, time.time() - t0))
    base = float(E[:NF].mean() - soft(V, l).mean()); R = abs(P[:, :NF]) ** 2; U = soft(V, l).ravel(); e = E[:NF] - base; m = U @ R; s = np.sqrt((U ** 2) @ R - m ** 2)
    print('energy of a state against the height of the ground under it: largest difference %.4f hbar w, rms %.4f; the ground varies under a state by %.3f (all over the sheet: %.3f)' % (abs(m - e).max() / w, np.sqrt(((m - e) ** 2).mean()) / w, np.median(s) / w, U.std() / w))
    wet = np.array([(U < a).mean() * NF for a in e]); c = np.arange(NF) + .5; print('states below an energy against the wet area over the seat: rms difference %.2f states of %d' % (np.sqrt(((wet - c) ** 2).mean()), NF))
    # a round packet at rest on the first step, let go on the steepest hillside; it moves inside the space of the NF lowest states
    G = np.stack(np.gradient(np.pad(U.reshape(S, S), 1, mode='wrap')))[:, 1:-1, 1:-1]; g = np.hypot(*G); x0, y0 = np.unravel_index(np.argmax(g), g.shape); x, y = np.meshgrid(np.arange(S), np.arange(S), indexing='ij')
    q, c0 = 0, np.zeros(S * S, complex)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1): X, Y = x - x0 + a * S, y - y0 + b * S; c0 += (np.exp(-(X ** 2 + Y ** 2) / 4 / l ** 2 - 1j * f * (X + 2 * x0) * Y / 2) * (np.exp(-1j * f * a * S * y) if a else 1)).ravel()
    c0 /= np.linalg.norm(c0); a0 = P[:, :NF].conj().T @ c0; print('share of the packet on the first step: %.4f' % (abs(a0) ** 2).sum())
    T, dt = [], 6.; pos = []; pic = []; zx, zy = np.exp(2j * np.pi * x / S).ravel(), np.exp(2j * np.pi * y / S).ravel()
    for k in range(121):
        rho = abs(P[:, :NF] @ (a0 * np.exp(-1j * E[:NF] / w * k * dt))) ** 2; rho /= rho.sum(); ax, ay = np.angle(rho @ zx), np.angle(rho @ zy); T.append(k * dt); pos.append((ax * S / 2 / np.pi, ay * S / 2 / np.pi, float(rho @ U) / w, abs(rho @ zx))); pic.append((rho.reshape(S, S) / rho.max() * 255).astype('u1'))
    pos = np.array(pos); path = np.unwrap(pos[:, :2] * 2 * np.pi / S, axis=0) * S / 2 / np.pi / l; print('height of the ground under the packet: start %.4f, end %.4f, largest change %.4f hbar w' % (pos[0, 2], pos[-1, 2], abs(pos[:, 2] - pos[0, 2]).max()))
    v = np.hypot(*(path[4] - path[0])) / (4 * dt); print('speed at the start %.4f, slope there %.4f (units l w and hbar w / l); direction dot slope %.3f' % (v, g[x0, y0] / w * l, float(np.dot(path[4] - path[0], G[:, x0, y0])) / np.hypot(*(path[4] - path[0])) / g[x0, y0])); print('walked %.1f l' % np.hypot(*np.diff(path, axis=0).T).sum())
    json.dump(dict(S=S, NF=NF, l=l, w=w, W=W, D=D, path=path.tolist(), high=pos[:, 2].tolist(), v=float(v), slope=float(g[x0, y0] / w * l)), open(sys.argv[1], 'w'))
    np.savez_compressed(sys.argv[1].replace('.json', '.npz'), V=V.astype('f4'), U=U.reshape(S, S).astype('f4'), E=e, R=(R / R.max(0) * 255).astype('u1').reshape(S, S, NF), walk=np.array(pic))
