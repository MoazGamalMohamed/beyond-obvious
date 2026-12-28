"""pulses.py OUT.json : the experiment of Boulder with laser pulses that take time.

The law P(1) = [1 - cos(pi/N)^N]/2 belongs to measurements without a duration. In the laboratory every laser pulse lasted 2.4 ms. Two things follow (numbers from Itano et al., Phys. Rev. A 41, 2295 (1990), Sec. III):
  (1) while the laser is on, the ion does not turn: the turn goes on only between the pulses;
  (2) the light moves ions slowly from state 1 to state 0 (optical pumping, time constant about 1 s).
The height z of the average Bloch vector is followed from pulse to pulse. The program prints the law, this calculation, the prediction of the authors and their measurement."""
import json, sys
import numpy as np

T, TP, EARLY, PUMP = 256., 2.4, 1.3, 1000.                      # ms: full turn, one laser pulse, how much earlier than k T/N each pulse begins, optical pumping
NS = [1, 2, 4, 8, 16, 32, 64]
PREDICTED = [.995, .497, .351, .201, .095, .034, .006]; SEEN = [.995, .5, .335, .194, .103, .013, -.006]      # Table I of the paper, transition 1 -> 2, uncertainty 0.02


def law(n): return (1 - np.cos(np.pi / n) ** n) / 2


def pulses(n, strength=1.):
    """strength: ratio of the drive to the ideal one (the authors measured less than 3 % difference)"""
    p1 = 0.
    for k in range(n):
        dark = T / n - (EARLY if k == 0 else TP); z = (1 - 2 * p1) * np.cos(strength * np.pi * dark / T); p1 = (1 - z) / 2 * np.exp(-TP / PUMP)
    return float(p1)


if __name__ == '__main__':
    R = [pulses(n) for n in NS]; json.dump({'N': NS, 'law': [law(n) for n in NS], 'pulses': R, 'predicted': PREDICTED, 'seen': SEEN, 'on': [n * TP / T for n in NS]}, open(sys.argv[1], 'w'))
    for n, a, b, c in zip(NS, R, PREDICTED, SEEN): print('N %3d   law %.4f   with pulses %.4f   authors %.3f   seen %.3f   laser on during %2.0f %% of the time' % (n, law(n), a, b, c, 100 * n * TP / T))
    assert max(abs(np.array(R) - SEEN)) < .035
