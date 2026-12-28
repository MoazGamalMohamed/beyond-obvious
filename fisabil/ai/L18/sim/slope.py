"""slope.py OUT.json : how much does the loss at the end still depend on the hidden state at time t? Length of dL/dh(t), geometric mean over 200 sequences of 62 letters: for networks at the start (names with 0), and for networks that learned the short task (T = 10).
Checked for one sequence against the definition: h(t) moved by a little, the rest of the text read again."""
import json, sys
import torch
from recall import batch, train
R = {}
for name, kind, trained in (('plain0', 'plain', 0), ('gated0', 'gated', 0), ('plain', 'plain', 1), ('gated', 'gated', 1)):
    N, acc, st = train(kind, 10, 0) if trained else train(kind, 10, 0, steps=1); X, k = batch(200, 60, torch.Generator().manual_seed(5)); h, H = N.read(X, True); L = torch.nn.functional.cross_entropy(N.answer(h), k, reduction='sum'); L.backward()
    s = [float(x.grad.norm(dim=1).log().mean().exp()) for x in H[1:]]
    with torch.no_grad():                                                      # the definition
        t = 56; j = 3; e = 1e-2; q = []
        for sg in (1, -1):
            y = H[t][:1].clone(); y[0, j] += sg * e
            for u in range(t, X.shape[1]): y = N.step(y, X[:1, u])
            q.append(float(torch.nn.functional.cross_entropy(N.answer(y), k[:1], reduction='sum')))
        d = (q[0] - q[1]) / (2 * e)
    with torch.no_grad(): long = float((N.answer(h).argmax(1) == k).float().mean())
    R[name] = dict(slope=s, right10=acc, right60=long, check=[d, float(H[t].grad[0, j])], radius=float(torch.linalg.eigvals(N.W).abs().max())); print(name, acc, long, R[name]['check'], ['%.1e' % v for v in s[::6]], R[name]['radius'])
json.dump(R, open(sys.argv[1], 'w'))
