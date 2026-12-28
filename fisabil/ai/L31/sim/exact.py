"""exact.py DRAW.pt FOLDER OUT.json : the machine that makes the error of its lessons as small as possible needs no network. For N lesson pictures x_i the best clean picture is
D(x, s) = sum_i softmax_i(-|x - x_i|^2 / 2 s^2) x_i : the attention of Lecture 20, the pictures are keys and values, x is the question. What does it draw on the way back from new noise?"""
import json, sys, torch
from net import *
A = torch.load(sys.argv[1]); X, y = pictures(sys.argv[2]); X = ((X - A['mean']) / A['spread']).flatten(1); q = (X ** 2).sum(1); g = torch.Generator().manual_seed(3); live = []


def D(x, s):
    v = x.flatten(1); w = torch.softmax((v @ X.T - q / 2) / float(s) ** 2, 1); live.append((float(s), float(torch.exp(-(w * w.clamp_min(1e-30).log()).sum(1)).median()))); return (w @ X).reshape(x.shape)


show = lambda x: ((x.reshape(-1, 784) * A['spread'] + A['mean']).clamp(0, 1) * 255).round().to(torch.uint8).tolist(); S = strengths(100); x = back(D, 60. * torch.randn((200, 1, 28, 28), generator=g), S, 1., g); v = x.flatten(1); d = torch.cdist(v, X); near, k = d.min(1)
copies = float((near < .05 * v.norm(dim=1)).float().mean()); print('pictures drawn 200; share that is a lesson picture to within 5 in 100 of its length: %.3f; largest distance to the nearest lesson %.3f of its length; different lessons used %d' % (copies, float((near / v.norm(dim=1)).max()), len(set(k.tolist()))))
print('how many lesson pictures share the answer, on the way:', [(round(s, 2), round(n, 1)) for s, n in live[::8]])
json.dump(dict(copies=copies, worst=float((near / v.norm(dim=1)).max()), different=len(set(k.tolist())), live=live, pictures=show(x[:12]), nearest=show(X[k[:12]])), open(sys.argv[3], 'w'))
