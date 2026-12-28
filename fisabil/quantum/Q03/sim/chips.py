"""chips.py OUT.json : is every gate a rotation? An exam that does not know what a rotation is.
The photonic chip of Lectures 1 and 2 again: two light channels (two chains of sites a and b), and only the wave equation i dψ/dt = H ψ, solved in time.
  preparation   a meeting of the channels with area A (how much light crosses) and a slower stretch in channel b with area F (how much it is delayed): 24 states, drawn by lot
  the gate      three meetings and two slower stretches; their five areas are drawn by lot: 12 gates
  question      a slower stretch and a meeting, then: did the photon leave through channel a (yes) or b (no)? Three settings give the three numbers x, y, z of the state.
Every state is read without the gate and behind it. Then ordinary least squares looks for the matrix that carries the 24 points before into the 24 points after. The search allows mirror images as well.
No Bloch sphere, no Pauli matrix, no axis and no half angle enters the wave program; the product of rotations of the board is used only at the end, for the comparison."""
import json, sys, time
from multiprocessing import Pool
import numpy as np, scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply

J, N, S0, X0 = 1.0, 1440, 26.0, 110                      # hopping, sites, width and start of the packet
K0 = np.pi / 2; VG = 2 * J * np.sin(K0)                  # wave number and speed of the packet
x = np.arange(N); T = 1215 / VG; W = 40; STEP = 112      # a smooth stretch has the width W, the next one begins STEP sites later
bump = lambda c: np.where(abs(x - c) < W, np.cos(np.pi * (x - c) / (2 * W)) ** 2, 0.)               # its sum is W
PLACE = [230 + STEP * i for i in range(9)]; KIND = 'mdmdmdmdm'                                      # m: meeting, d: delay. 0-1 preparation, 2-6 gate, 7-8 question
OFF = (0.,) * 5


def answer(areas):
    """probability that the photon leaves through channel a; areas = the nine areas along the chip"""
    s = VG / W; c = np.zeros(N); u = np.zeros(N)
    for a, p, k in zip(areas, PLACE, KIND):
        if k == 'm': c += s * a * bump(p)
        else: u += s * a * bump(p)
    hop = sp.diags([-J * np.ones(N - 1)] * 2, [1, -1]); H = sp.bmat([[hop, sp.diags(c)], [sp.diags(c), hop + sp.diags(u)]]).tocsr()
    psi = np.zeros(2 * N, complex); p = np.exp(-(x - X0) ** 2 / (4 * S0 ** 2) + 1j * K0 * x); psi[:N] = p / np.linalg.norm(p)
    end = expm_multiply(-1j * H * T, psi).reshape(2, N); P = (abs(end) ** 2).sum(1); return float(P[0] / P.sum())


ASK = {'x': (-np.pi / 2, np.pi / 4), 'y': (0., np.pi / 4), 'z': (0., 0.)}                             # the three questions (delay, meeting)


def spin(axis, a):
    """rotation of the space by the angle a about x or z (for the comparison only)"""
    c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]]) if axis == 'x' else np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


if __name__ == '__main__':
    t0 = time.time(); rng = np.random.default_rng(7); M, C = 24, 12
    st = [(float(np.arccos(1 - 2 * rng.random()) / 2), float(2 * np.pi * rng.random())) for _ in range(M)]
    ga = [(float(np.arccos(1 - 2 * rng.random()) / 2), float(2 * np.pi * rng.random()), float(np.arccos(1 - 2 * rng.random()) / 2), float(2 * np.pi * rng.random()), float(np.arccos(1 - 2 * rng.random()) / 2)) for _ in range(C)]
    jobs = [(*s, *g, *ASK[q]) for g in [OFF, *ga] for s in st for q in 'xyz']
    with Pool(4) as p: R = np.array(p.map(answer, jobs, chunksize=6)).reshape(C + 1, M, 3) * 2 - 1
    B, res, iu = R[0], [], np.triu_indices(M, 1); dist = lambda a: np.linalg.norm(a[iu[0]] - a[iu[1]], axis=1)
    for g, A in zip(ga, R[1:]):
        U, s, Vt = np.linalg.svd(B.T @ A); O = Vt.T @ U.T                                             # least squares over all matrices that keep lengths, mirrors included
        ang = float(np.degrees(np.arccos(np.clip((np.trace(O) - 1) / 2, -1, 1)))); ax = np.array([O[2, 1] - O[1, 2], O[0, 2] - O[2, 0], O[1, 0] - O[0, 1]]); ax = ax / np.linalg.norm(ax)
        board = np.eye(3)
        for a, k in zip(g, 'mdmdm'): board = (spin('x', 2 * a) if k == 'm' else spin('z', -a)) @ board
        res.append({'areas': g, 'after': np.round(A, 4).tolist(), 'det': float(np.linalg.det(O)), 'axis': np.round(ax, 5).tolist(), 'angle': ang, 'miss': float(np.linalg.norm(A - B @ O.T, axis=1).max()), 'dist': float(abs(dist(A) - dist(B)).max()), 'board': float(abs(O - board).max())})
    out = {'before': np.round(B, 4).tolist(), 'gates': res, 'radius': [float(np.linalg.norm(R, axis=2).min()), float(np.linalg.norm(R, axis=2).max())]}; json.dump(out, open(sys.argv[1], 'w'))
    print(len(jobs), 'runs of the wave equation in', round(time.time() - t0), 's; radius of the points', np.round(out['radius'], 4).tolist())
    for r in res: print('det %+.4f  angle %6.1f  axis %s  miss %.4f  distances %.4f  board %.4f' % (r['det'], r['angle'], np.round(r['axis'], 2).tolist(), r['miss'], r['dist'], r['board']))
    assert all(abs(r['det'] - 1) < 1e-6 and r['miss'] < .02 and r['dist'] < .02 for r in res)
