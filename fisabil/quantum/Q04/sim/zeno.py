"""zeno.py OUT.json : an ion that turns from state 0 to state 1 while photons come by, from the Schrödinger equation alone.

The ion has two states. A radio field turns it: H_drive = (w/2) X, and the full turn 0 -> 1 takes the time T = pi/w. A photon is a wave packet on a line of sites (hopping J = 1).
In front of the ion the line has a barrier that is there only when the ion is in state 0:
      i d|Psi>/dt = [ (w/2) X (x) 1  +  1 (x) hopping  +  V |0><0| (x) barrier ] |Psi>            (units with hbar = 1)
So the photon turns back when the ion is in 0, and passes when it is in 1. N photons meet the ion at the times k T/N, k = 1 ... N, and the drive never stops before T.
Ion and photon are solved together. A photon that has left never comes back, so the state of the ion alone is the exact partial trace over the photons that are gone; the next photon starts from there.
What the program does not contain: a measurement, a collapse, a projection, the law [1 - cos(pi/N)^N]/2. The law is used only at the end, for the comparison.
Two more runs: (a) a photon that turns back for both states of the ion (it carries no trace); (b) single ions: after every photon we look on which side it is, and go on with that part of the wave."""
import base64, json, sys, time
import numpy as np

L, C = 420, 210                                                # sites of the line, place of the ion
K0, S0, START = np.pi / 2, 9.0, 70                             # wave number and width of the packet, distance from the ion at the start
V, D = 8.0, 5                                                  # height and length of the barrier (the band of the line has the half width 2)
H = START / 2.0                                                # time from the start to the meeting (speed 2)
T = 4800.0; W = np.pi / T                                      # time of the full turn, and the strength of the drive
NS = [1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64]
BOULDER = {'n': [1, 2, 4, 8, 16, 32, 64], 'formula': [1., .5, .375, .2346, .1334, .0716, .0371], 'predicted': [.995, .497, .351, .201, .095, .034, .006], 'seen': [.995, .5, .335, .194, .103, .013, -.006], 'err': .02}      # Itano et al., Phys. Rev. A 41, 2295 (1990), Table I, transition 1 -> 2
X = np.array([[0, 1], [1, 0]], complex); s = np.arange(L)
hop = np.diag(-np.ones(L - 1), 1); hop = hop + hop.T; wall = np.diag(((s >= C) & (s < C + D)).astype(float))


def flight(t, drive, v0, v1):
    """exp(-iHt) for the ion and one photon; v0, v1: height of the barrier for the two states of the ion"""
    M = np.kron(drive * W / 2 * X, np.eye(L)) + np.kron(np.eye(2), hop) + np.kron(np.diag([v0, v1]), wall); e, U = np.linalg.eigh(M); return (U * np.exp(-1j * e * t)) @ U.conj().T


p0 = np.exp(-(s - (C - START)) ** 2 / (4 * S0 ** 2) + 1j * K0 * s); p0 /= np.linalg.norm(p0)
def turn(t): return np.cos(W * t / 2) * np.eye(2) - 1j * np.sin(W * t / 2) * X


def passages(v0, v1):
    """joint states of ion and photon after a meeting, for an ion that starts in 0 and in 1: with the drive on all the time, and with the drive off from the meeting on (the last photon)"""
    a = flight(H, 1, v0, v1); on, off = a, flight(H, 0, v0, v1); st = [np.kron(np.eye(2)[i], p0) for i in (0, 1)]
    return [np.array([(b @ (a @ q)).reshape(2, L) for q in st]) for b in (on, off)]


def trace(P, rho, side=slice(None)):
    """state of the ion after the photon has gone: sum over its places (all of them, or one side only)"""
    A = P[:, :, side]; return np.einsum('ij,iax,jbx->ab', rho, A, A.conj())


def run(P, n):
    dt = T / n; rho = np.diag([1., 0]).astype(complex); first, between = turn(dt - H), turn(dt - 2 * H)
    for k in range(1, n + 1):
        u = first if k == 1 else between; rho = u @ rho @ u.conj().T; rho = trace(P[0] if k < n else P[1], rho)
    return float(rho[1, 1].real), float(np.trace(rho).real)


def history(P, n, meetings, rng):
    """one ion under a drive that never stops, n meetings in the time T: where did every photon go? 0 = it turned back, 1 = it passed"""
    dt = T / n; u = turn(dt - 2 * H); rho = np.diag([1., 0]).astype(complex); out = []
    for k in range(meetings):
        rho = u @ rho @ u.conj().T; back = trace(P[0], rho, slice(0, C)); go = trace(P[0], rho, slice(C, L)); a, b = np.trace(back).real, np.trace(go).real; r = int(rng.random() * (a + b) > a); out.append(r); rho = go / b if r else back / a
    return out


def film(amp, n=110):
    """density of the photon for the two states of the ion, from the start to the end of a flight; the drive is off"""
    a, b = amp; u = flight(2 * H / (n - 1), 0, V, 0.); q = np.kron(np.array([a, b]), p0); F = []
    for i in range(n): F.append((abs(q.reshape(2, L)) ** 2)[:, C - 110:C + 110]); q = u @ q
    return np.array(F)


if __name__ == '__main__':
    t0 = time.time(); out = sys.argv[1]; law = lambda n: (1 - np.cos(np.pi / n) ** n) / 2
    P = passages(V, 0.); R = np.array([run(P, n) for n in NS]); same = np.array([run(passages(V, V), n)[0] for n in NS[:1]] + [run(Q, n)[0] for Q in [passages(V, V)] for n in NS[1:]])
    back0 = (abs(P[0][0, :, :C]) ** 2).sum(); go1 = (abs(P[0][1, :, C:]) ** 2).sum(); over = np.vdot(P[1][1, 1], P[1][0, 0])      # how well the photon tells the two states apart
    rng = np.random.default_rng(4); long = history(P, 16, 420, rng); many = {n: float(np.mean([history(P, n, n, rng)[-1] for _ in range(1500)])) for n in (2, 4, 8, 16)}
    G = [film(q) for q in ((1, 0), (0, 1), (np.sqrt(.5), np.sqrt(.5)))]; top = max(g.max() for g in G)
    res = {'N': NS, 'P1': R[:, 0].tolist(), 'law': [law(n) for n in NS], 'same': same.tolist(), 'back0': float(back0), 'go1': float(go1), 'overlap': float(abs(over)), 'history': long, 'many': many, 'boulder': BOULDER,
           'film': {'n': G[0].shape[0], 'w': G[0].shape[2], 'ion': 110, 'data': [base64.b64encode(np.round(np.sqrt(np.clip(g / top, 0, 1)) * 255).astype(np.uint8).tobytes()).decode() for g in G]}}
    res['err'] = float(np.abs(R[:, 0] - [law(n) for n in NS]).max()); json.dump(res, open(out, 'w'))
    print('%.0f s' % (time.time() - t0)); print('photon turns back for ion 0: %.5f, passes for ion 1: %.5f, overlap of the two photon states %.1e' % (back0, go1, abs(over)))
    for n, a, b, c in zip(NS, R[:, 0], [law(n) for n in NS], same): print('N %3d   Schrödinger %.4f   law %.4f   photon without a trace %.4f' % (n, a, b, c))
    print('1500 single ions:', many, ' long history: %d changes in %d photons (expected about %.1f)' % (np.abs(np.diff(long)).sum(), len(long), len(long) * np.sin(np.pi / 32) ** 2)); print('largest distance from the law', res['err'])
    assert abs(R[:, 1] - 1).max() < 1e-9 and res['err'] < .01 and abs(same - 1).max() < 1e-3
