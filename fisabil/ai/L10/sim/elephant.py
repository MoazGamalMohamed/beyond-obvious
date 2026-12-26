"""elephant.py OUT.png [WAG] : the elephant of four complex numbers (Mayer, Khairy, Howard, Am. J. Phys. 78, 648 (2010)). Change the numbers in p and look. WAG (for example .4) moves the trunk."""
import sys
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
p = [50 - 30j, 18 + 8j, 12 - 10j, -14 - 60j]; eye = 40 + 20j; wag = float(sys.argv[2]) if len(sys.argv) > 2 else 0.
t = np.linspace(0, 2 * np.pi, 1001)
u = p[3].imag * np.cos(t) + p[0].imag * np.sin(t) + p[1].imag * np.sin(2 * t) + p[2].imag * np.sin(3 * t)
v = -(p[0].real * np.sin(t) + p[1].real * np.sin(2 * t) + p[2].real * np.cos(3 * t) + p[3].real * np.cos(5 * t))
v = v + np.where(u > eye.real, wag * (u - eye.real) ** 2 / 55, 0)                    # the trunk begins where the real part of the fifth number says
f, a = plt.subplots(figsize=(4.6, 4.2)); a.plot(u, v, c='#c4470f', lw=2); a.plot([eye.imag], [eye.imag], 'o', c='k', ms=5); a.set(xlabel=r'$x$', ylabel=r'$y$', aspect='equal'); f.savefig(sys.argv[1], dpi=200, bbox_inches='tight')
