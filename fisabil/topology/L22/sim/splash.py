"""splash.py : a wave that lives on the top face runs into a rock (step 3 of Lecture 22), next to an ordinary electron and the same rock.
 face        i d/dt psi = v (ky s_x - kx s_y) psi + V(r) psi                 one cone, the arrow a quarter turn clockwise from the momentum
 ordinary    i d/dt psi = (k^2 / 2 + 1/2) psi + V(r) psi                     chosen so that energy (1) and speed (1) are those of the first at k = 1
Lengths in units of 1/k0, energies in units of hbar v k0, times in units of 1/(v k0). The rock is a hill V0 exp(-r^2 / 2 R^2).
Nothing in the program knows an angle: the wave is moved on, half a step of V, a step of the free motion, half a step of V (Strang 1968).
 python3 splash.py OUT.json [N]"""
import json, sys, time
import numpy as np, scipy.fft as F

L, K0, WIDTH = 180., 1., 9.                                                    # side of the box, momentum of the wave, its width


def grid(N):
    x = (np.arange(N) - N // 2) * L / N; k = 2 * np.pi * F.fftfreq(N, L / N); return x, k


def run(face, V0, R, N=384, T=78., dt=.1, frames=0, start=-34.):
    """the wave at the end, in momentum space, and pictures on the way"""
    x, k = grid(N); X, Y = np.meshgrid(x, x, indexing='ij'); KX, KY = np.meshgrid(k, k, indexing='ij'); KK = np.hypot(KX, KY)
    g = np.exp(-((X - start) ** 2 + Y ** 2) / (4 * WIDTH ** 2) + 1j * K0 * X); hop = np.exp(-.5j * dt * V0 * np.exp(-(X ** 2 + Y ** 2) / (2 * R ** 2)))
    if face:
        nx = np.divide(KY, KK, out=np.zeros_like(KK), where=KK > 0); ny = np.divide(-KX, KK, out=np.zeros_like(KK), where=KK > 0); z = nx - 1j * ny; c, s = np.cos(KK * dt), -1j * np.sin(KK * dt)
        G = F.fft2(g, workers=2); u = np.where(KK > 0, z, 1) / np.sqrt(2); psi = np.stack([F.ifft2(G * u), F.ifft2(G / np.sqrt(2))])     # only the upper cone: arrow (nx, ny)
    else: free = np.exp(-1j * dt * (KK ** 2 / 2 + .5)); psi = g[None].astype(complex)
    psi /= np.sqrt((np.abs(psi) ** 2).sum()); n = int(round(T / dt)); keep = set(np.linspace(0, n, frames).round().astype(int).tolist()) if frames else set(); film = []
    for i in range(n + 1):
        if i in keep: film.append((np.abs(psi) ** 2).sum(0).astype(np.float32))
        if i == n: break
        psi = psi * hop; f = F.fft2(psi, workers=2)
        f = np.stack([c * f[0] + s * z * f[1], c * f[1] + s * z.conj() * f[0]]) if face else f * free
        psi = F.ifft2(f, workers=2) * hop
    return psi, film


def rose(psi, angles=72, far=3):
    """share of the wave per radian in every direction: the wave in momentum space (the box is first filled up with zeros, so that the steps of the momentum are fine), added up along rays"""
    from scipy.ndimage import map_coordinates
    N = psi.shape[-1]; M = far * N; P = np.fft.fftshift((np.abs(F.fft2(psi, s=(M, M), workers=2)) ** 2).sum(0)); P /= P.sum(); dk = 2 * np.pi / (far * L)
    a = 2 * np.pi * np.arange(angles) / angles - np.pi; r = np.arange(.4, 1.6, dk / 2); A, R = np.meshgrid(a, r, indexing='ij')
    v = map_coordinates(P, [R * np.cos(A) / dk + M // 2, R * np.sin(A) / dk + M // 2], order=3); return a, (v * R).sum(1) * (dk / 2) / dk ** 2


def weak(a, V0, R, face):
    """first order in the rock (Born): the density of the beam on its axis times the scattering cross section per radian"""
    return 2 * np.pi * V0 ** 2 * R ** 4 * np.exp(-(2 * np.sin(a / 2) * R) ** 2) * (np.cos(a / 2) ** 2 if face else 1) / (np.sqrt(2 * np.pi) * WIDTH)


if __name__ == '__main__':
    out = sys.argv[1]; N = int(sys.argv[2]) if len(sys.argv) > 2 else 256; t = time.time(); res = {}
    for V0, R in ((.03, 1.), (.9, 1.5)):
        row = {}
        for name, face in (('face', True), ('ordinary', False)):
            a, h = rose(run(face, V0, R, N)[0]); row[name] = [float('%.4g' % x) for x in h]; row['angle'] = np.round(a, 5).tolist(); s = np.argmin(abs(a - np.pi / 2)); print('rock', V0, R, name, 'behind (180 deg): %.2e' % h[0], ' sideways (90 deg): %.2e' % h[s], '%.0f s' % (time.time() - t), flush=True)
            if V0 < .1: w = weak(a, V0, R, face); f = abs(a) > .7; print('    weak rock against the formula (nothing fitted): largest difference over the largest value %.3f' % (abs(h - w)[f].max() / w[f].max()), ' at 90 deg', round(float(h[s] / w[s]), 3)); row['formula ' + name] = [float('%.4g' % x) for x in w]
        res['%g %g' % (V0, R)] = row
    json.dump(res, open(out, 'w')); print('%.0f s' % (time.time() - t))
