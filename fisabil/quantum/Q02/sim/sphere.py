"""sphere.py OUT.json : an exam that does not know that there is a sphere.
The photonic chip of Lecture 1 again: two light channels (two chains of sites a and b), and only the wave equation i dψ/dt = H ψ, solved in time.
  preparation   a first meeting of the channels with area A1 (how much light crosses) and a slower stretch in channel b with area F1 (how much it is delayed)
  trace         a two-state marker that channel b turns by an angle m (m = 0: the world keeps no trace of the way)
  question      a second slower stretch F2 and a second meeting A2, then: did the photon leave through channel a (yes) or b (no)?
24 states are drawn by lot. Each is asked three questions, 2000 photons each; the averages of yes = +1, no = -1 are the three numbers x, y, z.
Then every state gets four more questions, drawn by lot. Their directions n are not computed: they are measured with the three states that answered (1,0,0), (0,1,0), (0,0,1).
No Bloch sphere, no Pauli matrix, no half angle and no Born rule for a tilted question enters the program; the formulas of the board are used only at the end, for the comparison."""
import json, sys, time
from multiprocessing import Pool
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply

J, N, S0, X0 = 1.0, 1000, 26.0, 110                      # hopping, sites, width and start of the packet
K0 = np.pi / 2; VG = 2 * J * np.sin(K0)                  # wave number and speed of the packet
x = np.arange(N); T = 765 / VG
bump = lambda c, w: np.where(abs(x - c) < w, np.cos(np.pi * (x - c) / (2 * w)) ** 2, 0.)           # a smooth stretch, its sum is w
C1, D1, MK, D2, C2, W = 230, 340, 450, 560, 700, 40


def hamiltonian(A1, F1, m, F2, A2):
    hop = sp.diags([-J * np.ones(N - 1)] * 2, [1, -1]); I2 = sp.identity(2); Pb = sp.diags([0., 1.]); X = sp.csr_matrix([[0., 1.], [1., 0.]]); s = VG / W
    c = s * (A1 * bump(C1, W) + A2 * bump(C2, W)); u = s * (F1 * bump(D1, W) + F2 * bump(D2, W)); k = s * m * bump(MK, W)
    H = sp.kron(I2, sp.kron(I2, hop)) + sp.kron(I2, sp.kron(X, sp.diags(c))) + sp.kron(I2, sp.kron(Pb, sp.diags(u))) + sp.kron(X, sp.kron(Pb, sp.diags(k)))
    return H.tocsr()                                                                               # order of the indices: marker, channel, site


def packet():
    p = np.exp(-(x - X0) ** 2 / (4 * S0 ** 2) + 1j * K0 * x); psi = np.zeros(4 * N, complex); psi[:N] = p / np.linalg.norm(p); return psi


def yes(a):
    """probability that the photon leaves through channel a"""
    end = expm_multiply(-1j * hamiltonian(*a) * T, packet()).reshape(2, 2, N); P = (abs(end) ** 2).sum(axis=(0, 2)); return float(P[0] / P.sum()), float(P.sum())


def film(a, n=91):
    d = (abs(expm_multiply(-1j * hamiltonian(*a), packet(), start=0, stop=T, num=n, endpoint=True).reshape(n, 2, 2, N)) ** 2).sum(1)
    return [[[round(float(v), 5) for v in r] for r in f] for f in d.reshape(n, 2, N // 4, 4).sum(3)]


Q = {'x': (-np.pi / 2, np.pi / 4), 'y': (0., np.pi / 4), 'z': (0., 0.)}                             # settings (F2, A2) of the three questions
P3 = {'x': (np.pi / 4, -np.pi / 2), 'y': (np.pi / 4, np.pi), 'z': (0., 0.)}                          # settings (A1, F1) of three states that answer one question with a sure yes

if __name__ == '__main__':
    t0 = time.time(); rng = np.random.default_rng(12); M, K = 24, 4; SHOTS = 2000
    st = [(float(np.arccos(1 - 2 * rng.random()) / 2), float(2 * np.pi * rng.random())) for _ in range(M)]          # drawn evenly: every state has the same chance
    qu = [(float(2 * np.pi * rng.random()), float(np.arccos(1 - 2 * rng.random()) / 2)) for _ in range(M * K)]
    marks = [0., .4, .7, .95, 1.15, 1.35, np.pi / 2]
    jobs, tag = [], []
    for i, (A1, F1) in enumerate(st):
        for q in 'xyz':
            for m in marks: jobs.append((A1, F1, m, *Q[q])); tag.append(('t', i, q, m))
        for k in range(K): jobs.append((A1, F1, 0., *qu[i * K + k])); tag.append(('q', i, k))
    for s in 'xyz':
        for q in 'xyz': jobs.append((*P3[s], 0., *Q[q])); tag.append(('c', s, q))
        for k in range(M * K): jobs.append((*P3[s], 0., *qu[k])); tag.append(('n', s, k))
    with Pool(4) as p: R = p.map(yes, jobs, chunksize=4)
    V = {t: r[0] for t, r in zip(tag, R)}; loss = max(abs(r[1] - 1) for r in R)
    ex = np.array([[[2 * V['t', i, q, m] - 1 for q in 'xyz'] for m in marks] for i in range(M)])                    # the three numbers from the probabilities themselves
    cal = np.array([[2 * V['c', s, q] - 1 for q in 'xyz'] for s in 'xyz']); nq = np.array([[2 * V['n', s, k] - 1 for s in 'xyz'] for k in range(M * K)])
    # photons one by one
    steps = np.unique(np.round(np.geomspace(5, SHOTS, 40)).astype(int)); cum = np.zeros((M, 3, len(steps)))
    for i in range(M):
        for j in range(3): hit = rng.random(SHOTS) < (1 + ex[i, 0, j]) / 2; cum[i, j] = 2 * np.cumsum(hit)[steps - 1] / steps - 1
    r = cum[:, :, -1]; four = []
    for i in range(M):
        for k in range(K):
            n = nq[i * K + k]; p = V['q', i, k]; four.append([float(r[i] @ n), float(np.mean(rng.random(SHOTS) < p)), float(ex[i, 0] @ n), p])
    four = np.array(four)
    # comparison with the board: θ = 2 A1, φ = -π/2 - F1, and P(yes) = (1 + r·n)/2
    th = np.array([2 * a for a, _ in st]); ph = np.array([-np.pi / 2 - f for _, f in st]); board = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], 1)
    rad = np.linalg.norm(ex[:, 0], axis=1); radc = np.linalg.norm(r, axis=1); sh = np.linalg.norm(ex[:, :, :2], axis=2)
    out = {'steps': steps.tolist(), 'cum': np.round(cum, 4).tolist(), 'exact': np.round(ex[:, 0], 5).tolist(), 'marks': marks, 'sink': np.round(ex, 4).tolist(), 'four': np.round(four, 4).tolist(), 'n4': np.round(nq, 4).tolist(), 'shots': SHOTS, 'cal': cal.tolist(),
           'states': st, 'max_loss': loss, 'radius': [float(rad.min()), float(rad.max())], 'radius_counted': [float(radc.min()), float(radc.max()), float(radc.mean())], 'board_err': float(abs(ex[:, 0] - board).max()),
           'four_err_exact': float(abs(four[:, 3] - (1 + four[:, 2]) / 2).max()), 'four_err_counted': float(abs(four[:, 1] - (1 + four[:, 0]) / 2).max()), 'shadow_err': float(abs(sh / sh[:, :1] - np.cos(marks)).max()), 'height_err': float(abs(ex[:, :, 2] - ex[:, :1, 2]).max())}
    show = min(range(M), key=lambda i: abs(ex[i, 0, 2] - .45) + .2 * abs(abs(st[i][1] - np.pi) - 1.2)); out['film_state'] = show; out['film'] = film((*st[show], 0., *Q['x']))
    json.dump(out, open(sys.argv[1], 'w')); print(len(jobs), 'runs of the wave equation in', round(time.time() - t0), 's'); print({k: out[k] for k in ('max_loss', 'radius', 'radius_counted', 'board_err', 'four_err_exact', 'four_err_counted', 'shadow_err', 'height_err', 'film_state')}); print('three known states', np.round(cal, 3).tolist())
    assert abs(rad - 1).max() < .01 and out['four_err_exact'] < .01 and out['shadow_err'] < .02
