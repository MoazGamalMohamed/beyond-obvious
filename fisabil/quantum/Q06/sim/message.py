"""message.py : can the first station send a message by what it does to its own half of the pairs? (Lecture 6, step 6)
python3 message.py PICTURE.txt OUT.json

PICTURE.txt: lines of 0 and 1, the message. For every point of the picture a new pair 00 + 11 is prepared. The first station turns its qubit over (NOT gate) where the picture has a 1 and does nothing where it has a 0; then both stations measure.
The amplitudes of each pair are changed by the gate, squared, and one result is drawn at random, as in a laboratory. Then the same for any gate, any measurement and any pair: does the second station see a difference?"""
import json, sys
import numpy as np

rng = np.random.default_rng(2017); unit = lambda v: v / np.sqrt((np.abs(v) ** 2).sum(-1, keepdims=True)); gauss = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)


def gate(n):
    """n random gates for one qubit"""
    a = unit(gauss(n, 2)); w = np.exp(1j * rng.uniform(0, 2 * np.pi, n)); return np.stack([np.stack([a[:, 0], -w * a[:, 1].conj()], -1), np.stack([a[:, 1], w * a[:, 0].conj()], -1)], 1)


def draw(t):
    """t (n, 2, 2): one measurement of each pair, results 0/1 of the first and of the second"""
    p = (np.abs(t) ** 2).reshape(len(t), 4); k = (rng.random((len(t), 1)) > np.cumsum(p, 1)[:, :3]).sum(1); return k // 2, k % 2


if __name__ == '__main__':
    pic = np.array([[int(c) for c in l.strip()] for l in open(sys.argv[1]) if l.strip()]); n = pic.size; X = np.array([[0, 1], [1, 0]]); bits = pic.ravel()
    t = np.tile(np.eye(2) / 2 ** .5, (n, 1, 1)); t[bits == 1] = np.einsum('ij,njk->nik', X, t[bits == 1]); first, second = draw(t)
    out = {'shape': list(pic.shape), 'picture': [''.join(map(str, r)) for r in pic], 'first': [''.join(map(str, r)) for r in first.reshape(pic.shape)], 'second': [''.join(map(str, r)) for r in second.reshape(pic.shape)], 'compare': [''.join(map(str, r)) for r in (first ^ second).reshape(pic.shape)]}
    out['share'] = {'nothing': float((second[bits == 0] == 0).mean()), 'turned': float((second[bits == 1] == 0).mean()), 'pairs': int(n), 'wrong': int(((first ^ second) != bits).sum())}
    print('%d pairs. Second station, share of zeros: %.3f where the first did nothing, %.3f where it turned its qubit. Both lists together: %d wrong points' % (n, out['share']['nothing'], out['share']['turned'], out['share']['wrong']))
    # any pair, any gate on the first, any measurement on the first, any direction of measurement on the second
    m = 20000; pair = unit(gauss(m, 4)).reshape(m, 2, 2); A, B = gate(m), gate(m); zero = lambda q: (np.abs(np.einsum('nij,nkj->nik', q, B)) ** 2)[:, :, 0].sum(1); before = zero(pair); after = zero(np.einsum('nij,njk->nik', A, pair))
    u = np.einsum('nij,njk->nik', A, pair); measured = 0
    for r in (0, 1):                                    # the first station has measured; the second does not know the result r: add the two cases, each with its own probability
        row = u[:, r]; p = (np.abs(row) ** 2).sum(-1); after_r = np.zeros((m, 2, 2), complex); after_r[:, r] = row / np.sqrt(p)[:, None]; measured = measured + p * zero(after_r)
    out['any'] = {'n': m, 'gate': float(abs(after - before).max()), 'measure': float(abs(measured - before).max())}; print('%d random pairs: largest change of a probability of the second: %.1e after a gate, %.1e after a measurement on the first' % (m, out['any']['gate'], out['any']['measure']))
    json.dump(out, open(sys.argv[2], 'w'))
