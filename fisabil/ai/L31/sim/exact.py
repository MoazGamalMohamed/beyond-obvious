"""exact.py DRAW.pt FOLDER OUT.json : the estimate that makes the error on the training pictures as small as possible needs no network. For N training pictures x_i the optimal estimate is
x0_hat(x, s) = sum_i softmax_i(-|x - x_i|^2 / 2 s^2) x_i : the attention of Lecture 20, the training pictures are keys and values, x is the query. What does it draw on the way back from new noise?"""
import json, sys, torch
from net import *
A = torch.load(sys.argv[1]); X, y = pictures(sys.argv[2]); X = ((X - A['mean']) / A['spread']).flatten(1); q = (X ** 2).sum(1); g = torch.Generator().manual_seed(3); live = []


def D(x, s):
    v = x.flatten(1); w = torch.softmax((v @ X.T - q / 2) / float(s) ** 2, 1); live.append((float(s), float(torch.exp(-(w * w.clamp_min(1e-30).log()).sum(1)).median()))); return (w @ X).reshape(x.shape)


show = lambda x: ((x.reshape(-1, 784) * A['spread'] + A['mean']).clamp(0, 1) * 255).round().to(torch.uint8).tolist(); S = strengths(100); x = back(D, 60. * torch.randn((200, 1, 28, 28), generator=g), S, 1., g); v = x.flatten(1); d = torch.cdist(v, X); near, k = d.min(1)
copies = float((near < .05 * v.norm(dim=1)).float().mean()); print('pictures drawn 200; share that is a training picture to within 5 in 100 of its length: %.3f; largest distance to the nearest training picture %.3f of its length; different training pictures used %d' % (copies, float((near / v.norm(dim=1)).max()), len(set(k.tolist()))))
print('how many training pictures share the estimate, on the way:', [(round(s, 2), round(n, 1)) for s, n in live[::8]])
# one noisy picture: which training pictures could it have come from, and with what probability? (Bayes, every training picture equally likely before)
T, t = pictures(sys.argv[2], 'test'); T = ((T - A['mean']) / A['spread']).flatten(1); u = T[int(sys.argv[4]) if len(sys.argv) > 4 else 123]; h = torch.Generator().manual_seed(8); n = torch.randn(784, generator=h); one = lambda s: torch.softmax((((u + s * n) @ X.T) - q / 2) / s ** 2, 0)
w = one(5.); top = w.topk(5); print('noise 5: the five most likely training pictures', [(round(float(a), 3), int(y[i])) for a, i in zip(*top)], 'the true digit', int(t[int(sys.argv[4]) if len(sys.argv) > 4 else 123])); best = dict(x=show((u + 5 * n) / 26 ** .5)[0], clean=show(u)[0], top=[[show(X[i])[0], float(a)] for a, i in zip(*top)], mean=show(w @ X)[0], low=show(one(1.) @ X)[0], high=show(one(40.) @ X)[0])
json.dump(dict(best=best, copies=copies, worst=float((near / v.norm(dim=1)).max()), different=len(set(k.tolist())), live=live, pictures=show(x[:12]), nearest=show(X[k[:12]])), open(sys.argv[3], 'w'))
