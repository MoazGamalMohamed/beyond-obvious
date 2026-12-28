"""liquid.py: the first quantum algorithm in a liquid (Chuang et al., Nature 393, 143 (1998)): the hydrogen nucleus (spin A, holds the input x) and the carbon-13 nucleus (spin B, takes the value of f) of one chloroform molecule.
The equation of motion of the density matrix is solved step by step in the frame that turns with the two spins: the coupling J never stops, every pulse has a finite length (12 microseconds for a quarter of a turn), and both nuclei lose coherence with the measured T2.
The four functions are the four lists of pulses of the paper. No gate matrix and no formula of the lecture is used: the program knows a magnetic field, a coupling and the times.
At the end the line of hydrogen is computed as the coil records it: a voltage that turns and decays, and its Fourier transform."""
import json, sys
import numpy as np
J, T2A, T2B, QUARTER = 215., 7., .3, 12e-6; R = {'J': J}; sx, sy, sz = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex); I = np.eye(2)
ON = {'A': lambda s: np.kron(s, I), 'B': lambda s: np.kron(I, s)}; COUPLING = 2 * np.pi * J / 4 * np.kron(sz, sz)
D = np.zeros((4, 4))                                                                       # rate at which each element of the density matrix decays
for i in range(4):
    for j in range(4): D[i, j] = ((i ^ j) >> 1 & 1) / T2A + ((i ^ j) & 1) / T2B


def move(rho, H, t, keep=None, t0=0., n=1):
    E, V = np.linalg.eigh(H); h = t / n; U = (V * np.exp(-1j * E * h)) @ V.conj().T; half = np.exp(-D * h / 2)
    for k in range(n):
        rho = half * (U @ (half * rho) @ U.conj().T)
        if keep is not None: keep.append([t0 + (k + 1) * h, *(float(np.trace(rho @ ON[s](p)).real) for s in 'AB' for p in (sx, sy, sz))])
    return rho


def run(rho, seq, keep=None):
    """seq: 'Y-A' = quarter of a turn of spin A about minus y; a number = waiting time in units of tau = 1/(2J)"""
    t = 0.
    for s in seq.split():
        if s[0] in 'XY':
            sign, spin = (-1, s[2]) if s[1] == '-' else (1, s[1]); H = COUPLING + sign * (np.pi / 2 / QUARTER) / 2 * ON[spin](sx if s[0] == 'X' else sy); rho = move(rho, H, QUARTER, keep, t, 6); t += QUARTER
        else: d = float(s) / (2 * J); rho = move(rho, COUPLING, d, keep, t, 40); t += d
    return rho, t


F = {'f1': '.5 XB XB .5 XB XB', 'f2': '.5 XB XB .5', 'f3': 'YB 1 Y-B XB Y-A X-A YA', 'f4': 'YB 1 Y-B X-B Y-A X-A YA'}      # x+y -> the four functions of the paper: 0, 1, x, not x
pure = lambda k: np.diag([float(i == k) for i in range(4)]).astype(complex); R['table'], R['end'], R['path'], R['time'] = {}, {}, {}, {}
for f, s in F.items():
    R['table'][f] = [[round(float(p), 4) for p in np.diag(run(pure(k), s)[0]).real] for k in range(4)]      # what the pulses do with 00, 01, 10, 11
    keep = [[0., 0, 0, 1, 0, 0, 1]]; r, t = run(pure(0), 'YA Y-B ' + s + ' Y-A YB', keep); R['end'][f] = [float(p) for p in np.diag(r).real]; R['path'][f] = keep; R['time'][f] = t
    print(f, R['table'][f], 'end 00 01 10 11:', np.round(R['end'][f], 3), 'ms: %.2f' % (t * 1e3))


def line(rho):
    """the voltage of hydrogen after a last pulse, and its spectrum (the magnet is not perfectly even: the voltage decays in 0.1 s)"""
    r, _ = run(rho, 'XA'); t = np.arange(4096) * 2.5e-4; E = np.diag(COUPLING).real; M = ON['A'](sx + 1j * sy); v = np.zeros(len(t), complex)
    for i in range(4):
        for j in range(4):
            if abs(M[j, i]) > 0: v += M[j, i] * r[i, j] * np.exp(-1j * (E[i] - E[j]) * t)
    S = np.fft.fftshift(np.fft.fft(v * np.exp(-t / .1) * np.r_[.5, np.ones(len(t) - 1)])); return np.fft.fftshift(np.fft.fftfreq(len(t), 2.5e-4)), (S * 1j).real


w, _ = line(pure(0)); cut = abs(w) < 300; R['w'] = w[cut].tolist(); top = max(abs(line(pure(0))[1])); hot = np.diag([1, .6, -.6, -1]).astype(complex)      # warm liquid: hydrogen has four times the energy of carbon (5 : 3 : -3 : -5 in the same units)
R['line'], R['warm'] = {}, {}
for f, s in F.items():
    R['line'][f] = (line(run(pure(0), 'YA Y-B ' + s + ' Y-A YB')[0])[1][cut] / top).tolist(); R['warm'][f] = (line(run(hot, 'YA Y-B ' + s + ' Y-A YB')[0])[1][cut] / top).tolist()
    k = np.argmax(np.abs(R['line'][f])); k2 = np.argmax(np.abs(R['warm'][f])); print(f, 'highest point of the line %.2f at %.1f Hz' % (R['line'][f][k], R['w'][k]), 'warm %.2f at %.1f Hz' % (R['warm'][f][k2], R['w'][k2]))
json.dump(R, open(sys.argv[1], 'w'))
