"""packet.py OUT.json: one electron in the magnet, pushed along + x. Schroedinger's equation on the lattice of sheet 1, in real time; nobody tells the program about slopes or curvature.

A uniform push F moves every momentum, hbar dk/dtau = F (Lecture 13), so the state of momentum k obeys i d(u)/dtau = H(k + F tau) u: two numbers per momentum, stepped exactly over short intervals (middle of the step).
The place of the packet is the mean place of |psi|^2 on the atoms.

1. race    the packet starts at rest, is pushed, is let go, is pushed again. Place against time, with the magnet's arrow up, down, and without the bridge that turns the spin; pictures of |psi|^2 (mean over 2 x 2 houses, 0 ... 255).
           Theory: hbar v = slope of E + F x curvature (to the left of the push for F > 0), averaged over the momenta in the packet.
2. fan     after the push, neighbouring momenta k_y have different phases. The slope of that phase is the shift. Theory: the flux of curvature between two neighbouring paths, divided by their distance.
3. push    the side step after the same distance in momentum for four strengths of the push: it does not depend on the strength (as long as the push is weak).
Units of sheet.py; J = 0.15 t, s = t, t = 1.2 for the packet."""
import json, sys, time
import numpy as np
from sheet import one, grid, bands, arrow

NX, NY, W, DT = 768, 320, 14., .25; PAR = dict(t=1.2, J=.15)


def states(X, Y, M, s):
    """lower state at every momentum, with the clock of the spin-up part set to twelve when M is up (spin-down part when M is down): smooth where the packet lives"""
    E, U = np.linalg.eigh(one(X, Y, M, s=s, **PAR)); u = U[..., 0]; c = u[..., 0 if M[2] > 0 else 1]; return u * (abs(c) / c)[..., None]


def push(tau, F, on, ramp=40.):
    """strength of the push at time tau: switched on and off smoothly at the times in the list on = [(from, to), ...]"""
    h = lambda z: np.where(z <= 0, 0., np.where(z >= 1, 1., np.sin(np.pi / 2 * np.clip(z, 0, 1))**2)); return F * sum(h((tau - a) / ramp) * h((b - tau) / ramp) for a, b in on)


def run(M, s, F, on, T, shots=90):
    """returns the log [time, momentum, place x, place y, theory x, theory y], the pictures of |psi|^2 and the final amplitudes"""
    qx, qy = 2 * np.pi * np.fft.fftfreq(NX), 2 * np.pi * np.fft.fftfreq(NY); X, Y = np.meshgrid(qx, qy, indexing='ij'); g = np.exp(-(X**2 + Y**2) * W**2); psi = g[..., None] * states(X, Y, M, s); psi /= np.sqrt((abs(psi)**2).sum())
    near = g > 1e-9; keep = np.ix_(np.flatnonzero(near.any(1)), np.flatnonzero(near.any(0))); x, y = X[keep], Y[keep]; p = psi[keep]; weight = (abs(p)**2).sum(-1); xs, ys = np.fft.fftfreq(NX, 1 / NX), np.fft.fftfreq(NY, 1 / NY); H = lambda a, b: one(a, b, M, s=s, **PAR)

    def place(p):
        a = np.zeros((NX, NY, 2), complex); a[keep] = p; r = (abs(np.fft.ifft2(a, axes=(0, 1)))**2).sum(-1); r /= r.sum(); return r, float((r.sum(1) * xs).sum()), float((r.sum(0) * ys).sum())

    def speed(k, f):
        E, _, C, vy = bands(H, x + k, y); vx = (np.linalg.eigvalsh(H(x + k + 1e-5, y)) - np.linalg.eigvalsh(H(x + k - 1e-5, y)))[..., 0] / 2e-5; return np.array([(weight * vx).sum(), (weight * (vy[..., 0] + f * C[..., 0])).sum()])
    r, x0, y0 = place(p); k, th, log, pics = 0., np.zeros(2), [[0.] * 6], [r]; steps = round(T / DT); every = round(steps / shots)
    for n in range(steps):
        tau = (n + .5) * DT; f = float(push(tau, F, on)); E, U = np.linalg.eigh(H(x + k + f * DT / 2, y)); p = np.einsum('...ij,...j,...kj,...k->...i', U, np.exp(-1j * E * DT), U.conj(), p); th += speed(k + f * DT / 2, f) * DT if n % 4 == 1 else 0; k += f * DT
        if n % 4 == 1: th += 3 * speed(k - f * DT / 2, f) * DT                                                                      # the theory needs only every fourth step
        if (n + 1) % every == 0: r, a, b = place(p); log.append([(n + 1) * DT, k, a - x0, b - y0, *th]); pics.append(r)
    return np.array(log), pics, (x, y, p, weight, k)


def small(pics, x0=-48, x1=152, y0=-48, y1=48):
    """the part of the pictures that the packet visits, mean over 2 x 2 houses, whole numbers up to 255 (the brightest point of the film)"""
    i, j = np.arange(x0, x1) % NX, np.arange(y0, y1) % NY; a = np.array([r[np.ix_(i, j)].reshape((x1 - x0) // 2, 2, (y1 - y0) // 2, 2).mean((1, 3)) for r in pics]); return dict(box=[x0, x1, y0, y1], pic=np.round(255 * a / a.max()).astype(int).tolist())


if __name__ == '__main__':
    t0 = time.time(); F, on, T = .006, [(0, 115), (175, 285)], 300.; R = dict(par=dict(PAR, s=1., W=W, F=F, on=on, T=T)); up, down = arrow(0, 0), arrow(180, 0)
    for name, M, s in (('up', up, 1.), ('down', down, 1.), ('no turn', up, 0.)):
        a, pics, end = run(M, s, F, on, T); R[name] = np.round(a, 4).tolist(); R['film ' + name] = small(pics) if s else None; print('%-8s at the end: k %.3f, x %.1f (theory %.1f), y %.3f (theory %.3f); largest difference in y %.3f' % (name, a[-1, 1], a[-1, 2], a[-1, 4], a[-1, 3], a[-1, 5], abs(a[:, 3] - a[:, 5]).max()))
        if name == 'up': free = (a[:, 0] > 118) & (a[:, 0] < 172); R['free'] = [float(np.ptp(a[free, 3])), float(np.ptp(a[free, 2]))]; print('while nobody pushes: y moves by %.4f, x by %.1f houses' % tuple(R['free']))
    # two neighbouring roads: the state is carried from k_x = 0 to k_x = K, along k_y = 0 and along k_y = q; the phase of the closed strip between them (product of overlaps, Lecture 6)
    K = R['up'][-1][1]; low = lambda a, b: np.linalg.eigh(one(a, b, up, **PAR))[1][..., 0]; R['fan'] = []
    for q in np.linspace(-.1, .1, 21):
        if abs(q) < 1e-9: R['fan'].append([0., 0.]); continue
        z = np.linspace(0, 1, 401); loop = np.concatenate([low(K * z, 0 * z), low(K + 0 * z, q * z), low(K * (1 - z), q + 0 * z), low(0 * z, q * (1 - z))]); R['fan'].append([float(q), -float(np.angle(np.prod((loop.conj() * np.roll(loop, -1, 0)).sum(-1))))])
    f = np.array(R['fan']); slope = float(np.polyfit(f[7:14, 0], f[7:14, 1], 1)[0]); R['slope'] = slope; print('phase of the strip between two roads, over their distance: %.3f houses' % slope)
    R['push'] = []
    for F2 in (.003, .012, .024, .048):
        T2 = K / F2 + 40; a, _, _ = run(up, 1., F2, [(0, T2)], T2 + 10, 20); R['push'].append([F2, a[-1, 1], a[-1, 3], a[-1, 5]]); print('push %.3f: k %.3f, y %.3f (theory %.3f)' % tuple(R['push'][-1]))
    json.dump(R, open(sys.argv[1], 'w')); print('%.0f s' % (time.time() - t0))
