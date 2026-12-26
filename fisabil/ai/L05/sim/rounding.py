"""rounding.py: how a computer keeps a number (1 + 52 binary places, IEEE 754), the largest rounding error, and what arrays save."""
import json, sys, time
from decimal import Decimal
from fractions import Fraction
import numpy as np

print('0.1 + 0.2 =', repr(.1 + .2), '; equal to 0.3:', .1 + .2 == .3, '; close:', np.isclose(.1 + .2, .3)); print('0.1 is stored as', Decimal(.1))
f = Fraction(.1); print('  = %d / 2^%d' % (f.numerator, np.log2(float(f.denominator)))); print('0.5 + 0.25 == 0.75:', .5 + .25 == .75); print('0.1 added ten times:', repr(sum([.1] * 10)), '; 2**53 + 1 - 2**53 =', 2. ** 53 + 1 - 2. ** 53)
rng = np.random.default_rng(1); worst = 0                      # the theorem: |fl(x) - x| <= 2^-53 |x|, with exact fractions
for k in range(20000):
    a, b = int(rng.integers(1, 2 ** 62)), int(rng.integers(1, 2 ** 62)); x = Fraction(a, b); worst = max(worst, abs(Fraction(a / b) - x) / x)
print('largest relative error of 20000 random fractions, in units of 2^-53: %.4f' % float(worst * 2 ** 53)); print('gap to the next number at 1, 2, 4, 1000:', [float(np.spacing(v)) for v in (1., 2., 4., 1000.)], '; decimal places: %.1f' % (53 * np.log10(2)))
print('16 bits: gap at 1 =', float(np.spacing(np.float16(1))), '; 0.506127 in 16 bits =', float(np.float16(.506127)))
x = np.random.default_rng(2).random(1_000_000); w = np.random.default_rng(3).random(1_000_000); xl, wl = x.tolist(), w.tolist(); R = []
for k in range(5):
    t = time.perf_counter(); s = 0.
    for i in range(len(xl)): s += wl[i] * xl[i]
    a = time.perf_counter() - t; t = time.perf_counter(); z = w @ x; R.append((a, time.perf_counter() - t))
assert abs(s - z) < 1e-6 * z; a, b = np.median(R, 0); print('a million products: loop %.1f ms, array %.2f ms, ratio %.0f' % (1e3 * a, 1e3 * b, a / b))
if len(sys.argv) > 1: json.dump(dict(loop=a, array=b), open(sys.argv[1], 'w'))
