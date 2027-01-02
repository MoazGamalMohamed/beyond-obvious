"""neutron.py OUT.json : two roads from the same start to the same end, for a wave and for a small ball.

Road A climbs first and then runs level. Road B runs level first and then climbs. Same length, same climb, same end.

  part 1  the numbers of the experiment of Colella, Overhauser and Werner (1975): wavelength, Bragg angle and size of the crystal are input, everything else is calculated
  part 2  the WAVE alone: i hbar dpsi/dt = -(hbar^2/2m) psi'' + U psi on both roads (split-step Fourier method). Where the roads meet, a smooth coupling lets half of the wave cross.
          The program knows no path, no action and no rule for the phase. It gives the share of the wave at each exit.
  part 3  the BALL alone: the action of both roads from the definition, sum of (T - U) dt. The program knows no wave.
  the exam: put the share at the exit (part 2) above the difference of the actions divided by h (part 3).

Units of parts 2 and 3: hbar = 1, mass = 1. The climb is chosen so that (difference of the actions)/h is the same as in the experiment at every tilt angle."""
import json, multiprocessing, sys
import numpy as np

# ---- part 1: the experiment (numbers of the apparatus: Phys. Rev. Lett. 34, 1472 (1975); Table 2 of Abele and Leeb, New J. Phys. 14, 055010 (2012)) ----
h, m_n, g = 6.62607015e-34, 1.67492749804e-27, 9.81          # Planck constant (J s), mass of the neutron (kg), acceleration of gravity (m/s^2)
LAMBDA, THETA, D, A_SLAB = 1.445e-10, np.radians(22.1), .035, .002    # wavelength (m), Bragg angle, distance and thickness of the slabs (m)
AREA = 10.52e-4                                              # area between the two roads (m^2)
v_n = h / (m_n * LAMBDA); LEVEL = D / np.cos(THETA); H0 = AREA / LEVEL; t_level = LEVEL / v_n       # speed, length of the level road, its height when the crystal is turned by 90 degrees, time on it


def delta_S(alpha): return m_n * g * H0 * np.sin(alpha) * t_level            # potential energy m g H, kept for the time t_level


# ---- part 2: the wave ----
N, DX = 8192, .1; X = np.arange(N) * DX; KX = 2 * np.pi * np.fft.fftfreq(N, DX); K0, SIG, XS, DT = 20., 12., 70., .05
BS, W = (160., 660.), 30.; UP_A, UP_B, RAMP = 210., 610., 24.                 # places of the two meetings; road A climbs at UP_A, road B at UP_B
RUN = UP_B - UP_A                                                             # length of the level road
step = lambda c: np.where(X < c - RAMP / 2, 0., np.where(X > c + RAMP / 2, 1., .5 - .5 * np.cos(np.pi * (X - c + RAMP / 2) / RAMP)))
bump = lambda c: np.where(abs(X - c) < W, np.cos(np.pi * (X - c) / (2 * W)) ** 2, 0.)
COUP = (np.pi / 4) * K0 / W * (bump(BS[0]) + bump(BS[1]))                     # half of the wave crosses in each meeting
T_END = (760. - XS) / K0


def wave(u, frames=0):
    """share of the wave on each road at the end. u = potential energy after the climb"""
    psi = np.zeros((2, N), complex); p = np.exp(-(X - XS) ** 2 / (4 * SIG ** 2) + 1j * K0 * X); psi[0] = p / np.linalg.norm(p)
    Ua, Ub = u * step(UP_A), u * step(UP_B); kin = np.exp(-.5j * KX ** 2 * DT); c, s = np.cos(COUP * DT / 2), -1j * np.sin(COUP * DT / 2); pa, pb = np.exp(-.5j * Ua * DT), np.exp(-.5j * Ub * DT)
    half = lambda q: np.array([pa * (c * (pa_ := pa ** 0 * q[0]) + s * q[1]), pb * (c * q[1] + s * pa_)])            # half a step with coupling, then with U
    other = lambda q: np.array([c * (pa * q[0]) + s * (pb * q[1]), c * (pb * q[1]) + s * (pa * q[0])])                # the same half step in the opposite order, so that the whole step is symmetric
    n = int(round(T_END / DT)); film = []
    for k in range(n):
        if frames and k % max(1, n // frames) == 0: film.append(abs(psi) ** 2)
        psi = other(np.fft.ifft(kin * np.fft.fft(half(psi), axis=1), axis=1))
    P = (abs(psi) ** 2).sum(1); return (P, film) if frames else P


# ---- part 3: the ball on the two roads, from the definition of S ----
def ball(u, n=40000):
    """both roads: same start, same end, same time; constant speed K0 (mass 1). S = sum (T - U) dt"""
    x = np.linspace(BS[0], BS[1], n + 1); dt = (x[1] - x[0]) / K0; xm = (x[1:] + x[:-1]) / 2; f = lambda c: np.interp(xm, X, u * step(c)); T = .5 * K0 ** 2
    return float(np.sum(T - f(UP_A)) * dt), float(np.sum(T - f(UP_B)) * dt)


climb = lambda a: delta_S(a) / h * 2 * np.pi * K0 / RUN                        # potential energy of the level road, in the units of parts 2 and 3


if __name__ == '__main__':
    out = {'v': v_n, 'level': LEVEL, 'H0': H0, 't_level': t_level, 'dS90': delta_S(np.pi / 2), 'n90': delta_S(np.pi / 2) / h, 'n30': delta_S(np.pi / 6) / h, 'H30': H0 / 2, 'slow30': g * H0 / 2 / v_n ** 2, 'fall': .5 * g * (2 * t_level) ** 2}
    al = np.radians(np.linspace(-30, 30, 121)); uu = [climb(a) for a in al]
    with multiprocessing.Pool() as pool: PP = pool.map(wave, uu)
    R = np.array([[np.degrees(a), P[1], P[0], np.diff(ball(u))[0] / (2 * np.pi)] for a, u, P in zip(al, uu, PP)]); out['tilt'] = R.round(5).tolist(); line = np.cos(np.pi * R[:, 3]) ** 2; out['max_err'] = float(max(abs(R[:, 1] - line))); out['total_err'] = float(max(abs(R[:, 1] + R[:, 2] - 1)))
    k = [i for i in range(1, len(R) - 1) if R[i, 1] >= R[i - 1, 1] and R[i, 1] > R[i + 1, 1]]; pk = []
    for i in k:                                             # place of every peak, from a parabola through three points
        a, b, c = R[i - 1:i + 2, 1]; s = .5 * (a - c) / (a - 2 * b + c); pk.append(float(np.interp(i + s, np.arange(len(R)), R[:, 3])))
    out['peaks'] = pk; P, film = wave(climb(np.radians(12)), 90); out['film'] = [[np.round(f.reshape(-1, 32).sum(1), 6).tolist() for f in fr] for fr in film]
    json.dump(out, open(sys.argv[1], 'w'))
    print('speed %.0f m/s; level road %.2f cm, %.2e s; height at 90 deg %.2f cm, at 30 deg %.2f cm' % (v_n, 100 * LEVEL, t_level, 100 * H0, 50 * H0)); print('speed lost at 30 deg: %.1e of the speed; fall during the whole flight %.1e m' % (out['slow30'], out['fall']))
    print('difference of the actions at 90 deg %.3e J s = %.2f h; at 30 deg %.2f h; in radians at 90 deg %.1f' % (out['dS90'], out['n90'], out['n30'], out['dS90'] / h * 2 * np.pi))
    print('peaks of the wave at (S_B - S_A)/h =', [round(p, 3) for p in pk]); print('largest distance from cos^2(pi dS/h): %.4f, lost wave: %.1e' % (out['max_err'], out['total_err']))
    assert len(pk) == 9 and max(abs(p - round(p)) for p in pk) < .03 and out['max_err'] < .03
