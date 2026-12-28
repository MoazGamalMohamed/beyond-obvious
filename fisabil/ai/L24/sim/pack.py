"""pack.py RESULTS OUT.json : what the pages of the film need, read from the four trainings (big, mid, small, little), the counting models, the bench and the checks"""
import json, sys
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); B, Mi, S, Li, T, E, C = J('big'), J('mid'), J('small'), J('little'), J('tables'), J('bench'), J('checks'); r2 = lambda v: round(v, 3)
curve = lambda R, k: [[u['step'], r2(u[k])] for u in R['log']]
W = {u['step']: u['write'][0] for u in B['log']}
o = dict(write=[W[0], W[300], W[1000], W[16000]], write3=B['log'][-1]['write'], steps=B['steps'], weights=dict(big=B['weights'], mid=Mi['weights'], small=S['weights']),
         val=dict(big=curve(B, 'val'), mid=curve(Mi, 'val'), small=curve(S, 'val'), little=curve(Li, 'val')), train=dict(big=curve(B, 'train'), little=curve(Li, 'train')),
         start=curve(B, 'start'), inside=curve(B, 'inside'), agree=curve(B, 'agree'), copy=curve(B, 'copy'), tables=[r2(t['bits']) for t in T], gain=[r2(a['bits'] - b['bits']) for a, b in zip(T, T[1:])], ladder=[[u['k'], u['step']] for u in C['ladder']],
         bench={k: r2(v['bits']) for k, v in E.items()}, l19=dict(counting=2.171, network=2.072, counting_1m=2.733), first=r2(B['log'][0]['val']), log2V=r2(C['start']['log2V']), predicted=r2(C['start']['predicted']),
         little=C['little'], seen=C['count']['seen'], C=C['cost']['C'], seconds=round(B['seconds']), chance=r2(C['copy']['chance']), lr=[[i, min(1, (i + 1) / 300) * (.1 + .9 * .5 * (1 + __import__('math').cos(__import__('math').pi * i / 16000)))] for i in range(0, 16001, 200)])
json.dump(o, open(sys.argv[2], 'w'), ensure_ascii=False); print({k: (v if k in ('write', 'bench', 'tables', 'ladder', 'little', 'weights') else '...') for k, v in o.items()})
