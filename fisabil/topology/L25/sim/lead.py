"""lead.py OUT.json : the extra free energy of an odd number of electrons in the lead crystal of Paris (about 160 nm^3), from the theory, beside the measured voltages

theory  Delta(T) from the equation of the gap, scaled to the measured values of lead (T_c = 7.2 K, Delta(0) = 1.29 meV); free energy F_odd - F_even at every temperature from the two exact partition functions (even and odd numbers
        of broken pairs). Two waits that follow each other differ by 4 (F_odd - F_even): the last electron needs this energy once (+) and gives it back once (-) in each of the two waits.
        The density of states at the surface of the sea enters only through a logarithm. It is taken twice: from the measured heat capacity (it contains the drag of the lattice), and without this drag, 1 + 1.55 times smaller
        (coupling to the lattice 1.55: Allen and Dynes, Phys. Rev. B 12, 905 (1975)). The truth of a tunnelling experiment lies between the two
points  the three waits of Fig. 4b of Vlaic et al. (2017), read off the printed curves (measured.json, volts). The microscope gives the electron only a share eta of the voltage, so e eta (V_even - V_odd) is an energy.
        The mean of the two neighbours is taken; its small value above T_c (one level spacing) is subtracted; eta is the only number that is fitted, to the points below 3 K"""
import json, os, sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq

KB = 8.617333e-5; D0, TC, VOL = 1.29e-3, 7.2, 160.                               # eV/K, eV, K, nm^3
NF = 2.98e-3 / 6.022e23 * 3 / np.pi ** 2 / (KB * 1.602e-19 * KB) * 33.           # states of both arrows per eV and nm^3


def shape(u):
    """Delta(T) / Delta(0) at u = T / T_c in the theory of weak attraction: ln(T_c / T) = int (tanh(x / 2T) / x - tanh(E / 2T) / E) dx"""
    if u >= 1: return 0.
    k = u / 1.763882                                                            # k_B T in units of Delta(0)
    f = lambda d: quad(lambda x: np.tanh(x / 2 / k) / x - np.tanh(np.hypot(x, d) / 2 / k) / np.hypot(x, d), 1e-12, 60, limit=300)[0] + np.log(u)
    return brentq(f, 1e-6, 1.05)


def free_odd(T, D, nf=NF, vol=VOL):
    """F_odd - F_even = k_B T ln((1 + P) / (1 - P)), P = product of tanh(E / 2 k_B T) over all levels (of both arrows)"""
    if D <= 0: return 0.
    k = KB * T; s = quad(lambda x: 2 * np.arctanh(np.exp(-np.hypot(x, D) / k)) * np.exp(D / k), 0, 40 * k + 5 * D, limit=400)[0] * 2 * nf * vol; S = s * np.exp(-D / k)      # S = - ln P = s exp(-D / kT)
    return 2 * k * np.arctanh(np.exp(-S)) if S > 1e-9 else D - k * np.log(s / 2)


M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'measured.json')))['lead']; T, a, e, b = (np.array(M[k]) for k in ('T', 'odd1', 'even', 'odd2')); d = e - (a + b) / 2; off = d[T > TC].mean(); d -= off
lam = 1.55; two = [NF, NF / (1 + lam)]; TH = np.array([[4 * free_odd(t, D0 * shape(t / TC), n) for t in T] for n in two]); th = TH.mean(0); low = T < 3; eta = float((th * d)[low].sum() / (d * d)[low].sum())
t = np.linspace(.3, 7.2, 47); curve = [[float(x), *(4 * free_odd(x, D0 * shape(x / TC), n) * 1e3 for n in two), 4 * D0 * shape(x / TC) * 1e3] for x in t]; E = eta * d * 1e3; far = np.maximum(0, np.maximum(TH.min(0) * 1e3 - E, E - TH.max(0) * 1e3))
json.dump(dict(T=T.tolist(), dE=E.tolist(), theory=(TH * 1e3).tolist(), curve=curve, eta=eta, offset=eta * float(off) * 1e3, spacing=[2 / n / VOL * 1e3 for n in two], far=far.tolist()), open(sys.argv[1], 'w'))
print('share of the voltage eta = %.3f; value above T_c that was subtracted %.2f meV (one level spacing: %.2f and %.2f meV); 4 Delta(0) = %.2f meV' % (eta, eta * off * 1e3, *(2 / n / VOL * 1e3 for n in two), 4 * D0 * 1e3))
[print('  %.1f K  measured %5.2f  theory %.2f ... %.2f meV%s' % (x, y, *z, '   outside by %.2f' % f if f > .005 else '')) for x, y, z, f in zip(T, E, TH.T * 1e3, far)]
