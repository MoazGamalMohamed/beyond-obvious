"""pack.py DESCENT.json DICE.json SADDLE.json EDGE.json OUT.json : what the pictures of Lecture 8 need, in one small file."""
import json, sys
D, I, S, E = [json.load(open(p)) for p in sys.argv[1:5]]; r = lambda P, n=2: [[round(a, n) for a in p] for p in P]
out = dict(H=D['Mpc']['H'], best=D['Mpc']['best'], lam=D['Mpc']['lam'], Q=D['Mpc']['Q'], L=D['Mpc']['L'], Hly=D['Mly']['H'], bestly=D['Mly']['best'], std=dict(best=D['standard']['best']), beta=D['Mpc']['beta'], eball=D['Mpc']['eta_ball'],
           p49=r(D['eta_0.49']['path'][:41]), p50=r(D['eta_0.5']['path'][:41]), p05=r(D['eta_0.05']['path'][:61]), ball=D['ball'], full=I['neuron']['full'], batch=[[round(a, 4) for a in p] for p in I['neuron']['batch']], cool=I['walk']['cooled'], hot=I['walk']['constant'], mean=I['walk']['mean'],
           saddle=r(S['path_0.0001'], 4), up=S['all_up'], edge={k: dict(L=[round(x, 4) for x in v['L'][::10]], S=[round(x, 3) for x in v['S']]) for k, v in E['runs'].items()})
json.dump(out, open(sys.argv[5], 'w'), separators=(',', ':'))
