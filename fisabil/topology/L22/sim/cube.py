"""cube.py : six sheets inside one crystal (steps 1 and 2 of Lecture 22).
 trip     the sheet at kz = 0 is odd, the sheet at kz = pi is even, and the gap never closes on the way: the sheets in between have no film of their own
 dice     crystals with bridges thrown by dice: the six answers by two programs that know nothing of each other, and the rule  floor + ceiling = left + right = front + back
 signs    crystals with a centre of symmetry: eight signs against the six answers
 python3 cube.py OUT.json [HOW_MANY] [SEED]"""
import json, sys, time
import numpy as np
from model import *

OPEN = .02                                                                     # a gap smaller than this counts as closed
SPEED = (1.6, 1.6, 1.6)
SIZE = .35                                                                     # how strong the bridges thrown by dice are, against b = 1


def trip(h, planes=33, N=33, M=40):
    """the places of the two packets on half a turn of ky, for the sheets kz = 0 ... pi; and the smallest gap in every sheet"""
    out = []; g = 2 * np.pi * np.arange(24) / 24; K = np.stack(np.meshgrid(g, g, indexing='ij'), -1).reshape(-1, 2)
    for kz in np.linspace(0, np.pi, planes):
        s = sheet(h, 2, kz); Y = [places(s, k, M) for k in np.linspace(0, np.pi, N)]
        out.append(dict(kz=round(float(kz), 4), y=np.round(Y, 4).tolist(), gap=round(float(direct(s, K).min()), 4), apart=[round(apart(Y[0]), 4), round(apart(Y[-1]), 4)]))
    return out


def apart(y):
    """distance of the two places on the circle of the cell"""
    d = abs(y[0] - y[1]) % 1; return float(min(d, 1 - d))


def rule(a): s = [(x[0] + x[1]) % 2 for x in a]; return s[0] == s[1] == s[2]


def kind(a): return '%d;%d%d%d' % ((a[2][0] + a[2][1]) % 2, a[0][1], a[1][1], a[2][1])


def both(s):
    """the answer of one sheet by two programs; a sheet with a small gap is asked with finer steps"""
    g = 2 * np.pi * np.arange(40) / 40; fine = 1 if direct(s, np.stack(np.meshgrid(g, g, indexing='ij'), -1)).min() > .5 else 3; return flow(s, 48 * fine + 1, 48 * fine), middle(s, 60 * fine + 1, 48 * fine)


def dice_run(n, seed):
    """crystals without a centre of symmetry, thrown until n of them have an open gap; the others (gap closed at single points) are kept too"""
    rng = np.random.default_rng(seed); rows = []; ok = 0
    while ok < n:
        m = rng.uniform(-13, 1); b = rng.uniform(.6, 1.4, 3); h = dice(block(m, b, SPEED), rng, SIZE); g = gap(h); q = six(h, both); a = [[x[0] for x in y] for y in q]; c = [[x[1] for x in y] for y in q]; ok += g > OPEN
        rows.append(dict(m=round(m, 2), gap=round(g, 4), flow=a, middle=c, rule=rule(a), kind=kind(a) if rule(a) else None)); print(ok, len(rows), rows[-1]['m'], rows[-1]['gap'], rows[-1]['kind'], a == c, flush=True)
    return rows


def sign_run(n, seed):
    rng = np.random.default_rng(seed); rows = []
    for i in range(n):
        m = rng.uniform(-13, 1); b = rng.uniform(.6, 1.4, 3); h = dice(block(m, b, SPEED), rng, SIZE, centre=True); s = parities(h); a = six(h); t = np.array(s).reshape(2, 2, 2)
        f = [[int(np.prod(np.take(t, v, axis=2 - ax)) < 0) for v in (0, 1)] for ax in range(3)]
        rows.append(dict(m=round(m, 2), signs=s, faces=f, flow=a, same=f == a, gap=round(gap(h), 4)))
    return rows


if __name__ == '__main__':
    out = sys.argv[1]; n = int(sys.argv[2]) if len(sys.argv) > 2 else 100; seed = int(sys.argv[3]) if len(sys.argv) > 3 else 22; t = time.time(); res = {}
    h = block(-2., v=SPEED); res['trip'] = trip(h); print('trip: answers', six(h), 'smallest gap on the way', min(p['gap'] for p in res['trip']), 'partners apart at the two ends of the half turn:', [p['apart'] for p in res['trip'][::8]], '%.0f s' % (time.time() - t), flush=True)
    rng = np.random.default_rng(seed + 1); q = dice(h, rng, .35); res['trip_dice'] = trip(q); print('the same with dice (no centre): answers', six(q), 'smallest gap', min(p['gap'] for p in res['trip_dice']), 'apart', [p['apart'] for p in res['trip_dice'][::8]], flush=True)
    d = dice_run(n, seed); op = [r for r in d if r['gap'] > OPEN]; cl = [r for r in d if r['gap'] <= OPEN]
    print('crystals thrown', len(d), '; gap open', len(op), '; two programs differ in', sum(r['flow'] != r['middle'] for r in op), '; rule broken in', sum(not r['rule'] for r in op), '; gap closed', len(cl), ', rule broken there in', sum(not r['rule'] for r in cl))
    kinds = {}
    for r in op: kinds[str(r['kind'])] = kinds.get(str(r['kind']), 0) + 1
    print('kinds', dict(sorted(kinds.items()))); res['dice'] = d; res['kinds'] = kinds
    s = sign_run(n, seed + 2); print('with a centre: signs against six answers, differ in', sum(not r['same'] for r in s if r['gap'] > OPEN), 'of', sum(r['gap'] > OPEN for r in s)); res['signs'] = s
    json.dump(res, open(out, 'w')); print('%.0f s' % (time.time() - t))
