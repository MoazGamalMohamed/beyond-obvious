"""reach.py OUT.json : do all pixels of the receptive field affect the neuron equally? Theory: with independent random weights the mean square of the derivative of
the neuron with respect to a pixel is proportional to the number of paths from the pixel to the neuron. The paths are counted one by one; the derivatives come from the
backward pass of cnn.py in many networks with random weights (three convolutions with filters of side 5, max pooling between them), on pictures of noise."""
import json, sys, time
import numpy as np
from cnn import Net, Conv, ReLU, MaxPool


def paths(plan=(5, 2, 5, 2, 5), n=64):
    """number of paths from every pixel of one line to the neuron in the middle: going down from the neuron, every place hands its number to all its inputs"""
    side = [n]
    for F in plan: side.append(side[-1] // 2 if F == 2 else side[-1])
    c = np.zeros(side[-1], int); c[side[-1] // 2] = 1
    for F, m in zip(plan[::-1], side[-2::-1]):
        d = np.zeros(m, int)
        for i in np.where(c)[0]:
            for j in ((2 * i, 2 * i + 1) if F == 2 else range(i - 2, i + 3)): d[j] += c[i]
        c = d
    return c


def measured(q, nets=1500, K=8, n=64):
    """mean over many networks of the squared derivative, summed over the columns"""
    out = np.zeros(n)
    for _ in range(nets):
        N = Net([Conv(1, K, 5, q), ReLU(), MaxPool(), Conv(K, K, 5, q), ReLU(), MaxPool(), Conv(K, 1, 5, q)]); s = N.forward(q.random((1, 1, n, n)).astype(np.float32)); d = np.zeros_like(s); d[0, 0, n // 8, n // 8] = 1
        for l in N.L[::-1]: d = l.backward(d)
        out += (d[0, 0].astype(float) ** 2).sum(1)
    return out / nets


if __name__ == '__main__':
    t = time.time(); c = paths(); w = np.where(c)[0]; a, b = w[0], w[-1] + 1; m = measured(np.random.default_rng(0)); p, r = c / c.sum(), m / m.sum(); mid = slice(a + (b - a) // 4, b - (b - a) // 4)
    R = dict(side=int(b - a), paths=c[a:b].tolist(), measured=[round(float(v), 5) for v in r[a:b]], outside=float(m[:a].sum() + m[b:].sum()), middle_half=[float(p[mid].sum()), float(r[mid].sum())], largest_gap=float(abs(p - r).max() / p.max()))
    print(R, round(time.time() - t)); json.dump(R, open(sys.argv[1], 'w'))
