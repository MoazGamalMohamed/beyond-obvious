"""cloud.py FOLDER OUT.json : the 60 000 handwritten digits as a cloud of points in 784 dimensions (Lecture 31). No network.
The directions of largest variance (principal components: the eigenvectors of the covariance matrix) and their variances, the eigenvalues; the picture of the cloud on the first two of them; the largest variance Lambda gives the first moment of choice on the way back: s^2 = Lambda."""
import json, sys, torch
from net import pictures
X, y = pictures(sys.argv[1]); mean, spread = float(X.mean()), float(X.std()); X = ((X - mean) / spread).flatten(1); m = X.mean(0); C = torch.cov(X.T); e, V = torch.linalg.eigh(C); e, V = e.flip(0), V.flip(1); g = torch.Generator().manual_seed(2)
u = (X - m) @ V[:, :2] / e[0] ** .5; k = torch.randperm(len(X), generator=g)[:1500]; print('largest variances', [round(float(v), 1) for v in e[:6]], 'of', round(float(e.sum()), 1), '; the noise of the first choice: %.2f' % float(e[0]) ** .5)
# the ten mean pictures alone: how far apart are the digits?
M = torch.stack([X[y == c].mean(0) for c in range(10)]); W = torch.stack([(y == c).float().mean() for c in range(10)]); between = float(torch.linalg.eigvalsh(((M - (W[:, None] * M).sum(0)) * W[:, None]).T @ (M - (W[:, None] * M).sum(0)))[-1]); print('largest variance of the ten mean pictures %.1f' % between)
show = lambda x: ((x * spread + mean).clamp(0, 1) * 255).round().to(torch.uint8).tolist(); near = [int(((u - (M[c] - m) @ V[:, :2] / e[0] ** .5) ** 2).sum(1).add((y != c) * 1e9).argmin()) for c in range(10)]
json.dump(dict(variances=[float(v) for v in e[:20]], total=float(e.sum()), largest=float(e[0]), first=float(e[0]) ** .5, between=between, points=[[round(float(a), 3), round(float(b), 3), int(d)] for (a, b), d in zip(u[k], y[k])], pictures=[[round(float(u[i, 0]), 3), round(float(u[i, 1]), 3), int(y[i]), show(X[i])] for i in near]), open(sys.argv[2], 'w'))
