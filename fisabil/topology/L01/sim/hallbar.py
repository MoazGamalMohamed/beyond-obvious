"""hallbar.py: Hall resistance of a dirty six-contact bar, calculated from the Schroedinger equation alone.

Model     electrons of GaAs (m = 0.067 m_e) on a square grid of step a = 5 nm, hopping t0 = hbar^2/(2 m a^2),
          magnetic field B through the phase of every hop (Peierls), random dirt U(r) = sum of Gaussian bumps of both signs.
Contacts  six perfect, infinitely long leads of the same material in the same field: 0 left, 1 right (carry the current I),
          2 3 on the upper edge, 4 5 on the lower edge (measure voltage, carry no current).
Answer    transmission T_pq = Tr[Gamma_p G Gamma_q G+] between contacts, then the voltages from I_p = (2e^2/h) sum_q (T_qp V_p - T_pq V_q).
          R_H = (V_2 - V_4)/I, longitudinal R_xx = (V_2 - V_3)/I.
Nothing about integers, Landau levels or topology is put in.
   python hallbar.py run OUT.npz      three chips (three patterns of dirt), R_H and R_xx against B
   python hallbar.py gate OUT.npz     the same three chips at fixed B = 5 T while electrons are added (E_F rises), as in Grenoble
   python hallbar.py check            current conservation, field uniformity, clean limit
"""
import sys, numpy as np, scipy.linalg as sl
from multiprocessing import Pool
HBAR, ME, QE = 1.054571817e-34, 9.1093837139e-31, 1.602176634e-19
RK = 6.62607015e-34 / 1.602176634e-19**2             # h/e^2 in ohm (h and e are exact in the 2019 SI)
a = 5e-9; m = 0.067 * ME; t0 = HBAR**2 / (2 * m * a**2) / QE      # eV
EF = 10.7e-3                                       # Fermi energy in eV (electron density about 3e11 per cm^2)
L, Wd = 180, 56                                    # sites along and across the bar (0.9 um x 0.28 um)
PW = 22                                            # width of a voltage contact in sites
PX = (38, 120)                                     # first column of the voltage contacts
beta = lambda B: QE * B * a**2 / HBAR              # phase of one plaquette = 2 pi (flux per plaquette)/(h/e)


def dirt(seed, n=260, amp=5e-3, s=2.2):
    r = np.random.default_rng(seed); X, Y = np.meshgrid(np.arange(L), np.arange(Wd), indexing='ij'); U = np.zeros((L, Wd))
    for x, y, u in zip(r.uniform(0, L, n), r.uniform(0, Wd, n), r.choice([-1, 1], n) * r.uniform(.4, 1, n) * amp):
        U += u * np.exp(-((X - x)**2 + (Y - y)**2) / (2 * s**2))
    e = np.minimum(np.arange(L), np.arange(L)[::-1]) / 12.0      # dirt fades out next to the two current contacts
    return U * np.clip(e, 0, 1)[:, None]


def surface(h, v, E, eta=1e-9, it=200):
    """surface Green function of a half-infinite lead: slices h, hop v from one slice to the next one outwards (decimation)"""
    I = np.eye(len(h)); e = h.astype(complex); es = e.copy(); al = v.astype(complex); be = v.conj().T.astype(complex)
    for _ in range(it):
        g = np.linalg.inv((E + 1j * eta) * I - e); ag, bg = al @ g, be @ g
        es = es + ag @ be; e = e + ag @ be + bg @ al; al, be = ag @ al, bg @ be
        if abs(al).max() < 1e-14: break
    return np.linalg.inv((E + 1j * eta) * I - es)


def solve(B, U, E=EF):
    """T[p, q] = transmission from contact q to contact p, energies in units of t0"""
    b = beta(B); e = E / t0; y = np.arange(Wd); n = L * Wd
    hy = lambda k: np.diag(np.full(k, 4.0)) - np.eye(k, k=1) - np.eye(k, k=-1)
    fx = -np.exp(1j * b * y)                       # hop (x,y) -> (x+1,y): gauge A = (-B y, 0)
    # left and right leads (same gauge, so the same hop all along x)
    H0 = hy(Wd); V = np.diag(fx)                   # <x+1|H|x> = V
    gR = surface(H0, V.conj().T, e); SR = V.conj().T @ gR @ V                 # lead to the right: outward hop is <x+1|H|x>
    gL = surface(H0, V, e); SL = V @ gL @ V.conj().T
    # banded matrix (E - H - Sigma_L - Sigma_R); site number = x*Wd + y, bandwidth Wd
    A = np.zeros((2 * Wd + 1, n), complex); u = U / t0; d = e - 4 - u.reshape(-1); A[Wd] = d
    off = np.ones(n); off[Wd - 1::Wd] = 0
    A[Wd - 1, 1:] = off[:-1]; A[Wd + 1, :-1] = off[:-1]
    A[2 * Wd, :n - Wd] = -np.tile(fx, L - 1); A[0, Wd:] = -np.tile(fx.conj(), L - 1)      # -(hop)
    for i in range(Wd):
        for S, o in ((SL, 0), (SR, n - Wd)):
            j = np.arange(Wd); A[Wd + i - j, o + j] -= S[i, j]
    # voltage leads: along y with their own gauge A' = (0, B x); chi = B x y joins the two gauges
    probes = []
    for up in (True, True, False, False):
        x = PX[len(probes) % 2] + np.arange(PW); hs = hy(PW); vv = -np.exp(-1j * b * x)             # hop (x,y)->(x,y+1) in gauge A'
        Vy = np.diag(vv); y0 = Wd - 1 if up else 0; ph = np.exp(1j * b * x * y0)
        if up: g = surface(hs, Vy.conj().T, e); S = Vy.conj().T @ g @ Vy
        else: g = surface(hs, Vy, e); S = Vy @ g @ Vy.conj().T
        probes.append((x * Wd + y0, ph[:, None] * S * ph.conj()[None]))
    sites = [np.arange(Wd), n - Wd + np.arange(Wd)] + [p[0] for p in probes]; Sig = [SL, SR] + [p[1] for p in probes]
    idx = np.concatenate(sites); R = np.zeros((n, len(idx)), complex); R[idx, np.arange(len(idx))] = 1
    X = sl.solve_banded((Wd, Wd), A, R, overwrite_b=True, check_finite=False)[idx]
    SP = np.zeros_like(X); o = 2 * Wd
    for s_ in Sig[2:]: SP[o:o + PW, o:o + PW] = s_; o += PW
    G = np.linalg.solve(np.eye(len(idx)) - X @ SP, X)
    c = np.cumsum([0] + [len(s_) for s_ in sites]); T = np.zeros((6, 6))
    Gm = [1j * (s_ - s_.conj().T) for s_ in Sig]
    for p in range(6):
        for q in range(6):
            if p != q:
                g = G[c[p]:c[p + 1], c[q]:c[q + 1]]; T[p, q] = np.trace(Gm[p] @ g @ Gm[q] @ g.conj().T).real
    return T


def resist(T):
    """R_H and R_xx (ohm) from the transmissions, spin counted twice"""
    M = np.diag(T.sum(0)) - T; I = np.array([1., -1, 0, 0, 0, 0]); k = [0, 2, 3, 4, 5]
    V = np.zeros(6); V[k] = np.linalg.solve(M[np.ix_(k, k)], I[k])
    return RK / 2 * np.array([V[2] - V[4], V[2] - V[3]])


def one(a_):
    B, s, *E = a_; return resist(solve(B, dirt(s) if s else np.zeros((L, Wd)), *E))


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        for B, s in ((6., 0), (6., 1), (3.3, 0), (3.3, 2)):
            T = solve(B, dirt(s) if s else np.zeros((L, Wd))); r = resist(T); N = 1 if B > 4.1 else 2
            print(f'B={B} chip={s} conservation {abs(T.sum(0) - T.sum(1)).max():.1e} T_max {T.max():.6f}  R_H {r[0]:.4f} ohm, h/(2 N e^2) {RK / 2 / N:.4f}, relative {r[0] / (RK / 2 / N) - 1:+.1e}, R_xx {r[1]:.2e}')
    elif sys.argv[1] == 'gate':
        B = 5.0; Es = np.round(np.arange(2.0, 30.01, float(sys.argv[3]) if len(sys.argv) > 3 else .2), 4) * 1e-3; chips = (1, 2, 3)
        with Pool(4) as p: R = np.array(p.map(one, [(B, s, E) for s in chips for E in Es], chunksize=4)).reshape(3, len(Es), 2)
        n0 = m * Es * QE / (np.pi * HBAR**2)       # density that the same E_F gives without a field; classical line R_H = B/(n0 e)
        np.savez(sys.argv[2], B=B, E=Es, n0=n0, RH=R[..., 0], R=R[..., 1], classical=B / (n0 * QE), U=np.array([dirt(s) for s in chips])); print(R[:, ::max(1, len(Es) // 14), 0].round(2))
    else:
        Bs = np.round(np.arange(1.5, 11.01, float(sys.argv[3]) if len(sys.argv) > 3 else .05), 4); chips = (1, 2, 3)
        with Pool(4) as p: R = np.array(p.map(one, [(B, s) for s in chips for B in Bs], chunksize=4)).reshape(3, len(Bs), 2)
        np.savez(sys.argv[2], B=Bs, RH=R[..., 0], R=R[..., 1], U=np.array([dirt(s) for s in chips])); print(R[:, ::max(1, len(Bs) // 12), 0].round(2))
