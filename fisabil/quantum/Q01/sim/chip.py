"""chip.py OUT.json : an exam that does not know the rules of the board.
Two light channels side by side (two chains of sites a and b). Only the wave equation i dψ/dt = H ψ is solved, step by step in time:
hopping J along each channel; where the channels come close, hopping c(x) across (this is the beam splitter of a photonic chip);
a slower stretch u(x) in channel b (this is the longer path, phase φ); a two-state marker that channel b turns by an angle (this is the trace of the way).
No Hadamard matrix, no added arrows and no Born-rule fringe formula enters. The formulas of the board are used only at the end, for the comparison."""
import json, sys
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply

J, N, S0, X0 = 1.0, 1000, 26.0, 110                      # hopping, sites, width and start of the packet
K0 = np.pi / 2; VG = 2 * J * np.sin(K0)                  # wave number and speed of the packet; at K0 = π/2 it does not spread to second order
x = np.arange(N); T = 765 / VG
bump = lambda c, w: np.where(abs(x - c) < w, np.cos(np.pi * (x - c) / (2 * w)) ** 2, 0.)           # a smooth stretch, its sum is w
BS1, BS2, ARM, W = 230, 720, 350, 40; MARK = 450


def hamiltonian(phi, mark):
    hop = sp.diags([-J * np.ones(N - 1)] * 2, [1, -1]); I2 = sp.identity(2); Pb = sp.diags([0., 1.]); X = sp.csr_matrix([[0., 1.], [1., 0.]])
    c = (np.pi / 4) * VG / W * (bump(BS1, W) + bump(BS2, W))                                       # half of the light crosses in each meeting
    u = phi * VG / W * bump(ARM, W); m = mark * VG / W * bump(MARK, W)
    H = sp.kron(I2, sp.kron(I2, hop)) + sp.kron(I2, sp.kron(X, sp.diags(c))) + sp.kron(I2, sp.kron(Pb, sp.diags(u))) + sp.kron(X, sp.kron(Pb, sp.diags(m)))
    return H.tocsr()                                                                               # order of the indices: marker, channel, site


def run(phi, mark=0., frames=0):
    p = np.exp(-(x - X0) ** 2 / (4 * S0 ** 2) + 1j * K0 * x); p /= np.linalg.norm(p); psi = np.zeros(4 * N, complex); psi[:N] = p
    H = hamiltonian(phi, mark)
    if frames: return abs(expm_multiply(-1j * H, psi, start=0, stop=T, num=frames, endpoint=True).reshape(frames, 2, 2, N)) ** 2
    t1 = (585 - X0) / VG; mid = expm_multiply(-1j * H * t1, psi).reshape(2, 2, N)                  # between the marker and the second meeting: how well does the marker know the channel?
    rho = [np.einsum('mx,nx->mn', mid[:, c], mid[:, c].conj()) for c in (0, 1)]; D = float(abs(np.linalg.eigvalsh(rho[0] - rho[1])).sum())
    end = expm_multiply(-1j * H * (T - t1), mid.reshape(-1)).reshape(2, 2, N); P = (abs(end) ** 2).sum(axis=(0, 2)); return P[1], P[0], D    # the light that crossed = exit 0, the light that stayed = exit 1


if __name__ == '__main__':
    out = {}; ph = np.linspace(0, 2 * np.pi, 17); R = [run(f) for f in ph]
    out['fringe'] = [[float(f), float(a), float(b)] for f, (a, b, _) in zip(ph, R)]; th = np.cos(ph / 2) ** 2
    out['max_err'] = float(max(abs(np.array([r[0] for r in R]) - th))); out['total_err'] = float(max(abs(np.array([r[0] + r[1] for r in R]) - 1)))
    vd = []
    for a in np.linspace(0, np.pi / 2, 9):
        p = [run(f, a) for f in np.linspace(0, 2 * np.pi, 8, endpoint=False)]; P = np.array([q[0] for q in p]); c = np.fft.fft(P) / 8; V = float(2 * abs(c[1]) / c[0].real); vd.append([float(a), V, p[0][2]])
    out['vd'] = vd; out['vd_err'] = float(max(abs(v * v + d * d - 1) for _, v, d in vd))
    rng = np.random.default_rng(7); F = 24; g = np.linspace(0, 2 * np.pi, F)                        # photons one by one: only the probability of the wave equation is used
    p0 = np.array([run(f)[0] for f in g]); n = 12000; k = rng.integers(0, F, n); hit = rng.random(n) < p0[k]; out['clicks'] = [[int(a), int(b)] for a, b in zip(k, hit)]
    for name, f in (('film0', 0.), ('film1', np.pi)):
        d = run(f, 0., 91).sum(1); d = d.reshape(91, 2, N // 4, 4).sum(3); out[name] = [[[round(float(v), 5) for v in r] for r in fr] for fr in d]
    json.dump(out, open(sys.argv[1], 'w')); print({k: out[k] for k in ('max_err', 'total_err', 'vd_err')}); print([[round(v, 4) for v in r] for r in out['fringe'][::4]]); print([[round(v, 3) for v in r] for r in vd])
    assert out['max_err'] < .01 and out['vd_err'] < .02
