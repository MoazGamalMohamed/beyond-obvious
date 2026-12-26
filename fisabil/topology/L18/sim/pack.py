"""pack.py RESULTS OUT.json : the numbers of the three simulations of Lecture 18 in the short form that the board pages read. Pictures are kept as bytes."""
import json, sys
import numpy as np

R, O = sys.argv[1:3]; J = lambda n: json.load(open(f'{R}/{n}.json')); r = lambda x, n=4: np.asarray(x, float).round(n).tolist()
F, S, W = (J(n) for n in ('film', 'bar', 'pictures')); c = F['cone']; E = np.array(c['bare']['E']); keep = slice(2, 42)

out = dict(par=dict(F['P'], r=F['r'], J=F['J']), chain=dict(N=F['chain']['N'], tz=r(F['chain']['tz'], 6), law=r(F['chain']['law'], 6)))
out['cone'] = dict(k=r(c['k'], 3)[::2], edge=round(c['edge'], 3), E=r(E[::2, keep], 3), low=r(np.array(c['bare']['low'])[::2, keep], 2), face=r(np.array(c['bare']['face'])[::2, keep], 2))
out['levels'] = dict(J=r(F['levels']['J'], 3)[::2], E=r(F['levels']['E'], 4)[::2], tz=round(F['levels']['tz'], 4)); out['floors'] = {k: r(v['s']) for k, v in F['floors'].items()}
out['map'] = dict(N=F['map']['N'], J=r(F['map']['J'], 3), C=F['map']['C'], tz=r(F['map']['tz'], 4))
out['field'] = [r([q['J'], (q['up'] + q['down']) / 2, (q['left'] + q['right']) / 2], 3) for q in S['field']]; out['flip'] = [r([q['p'], (q['up'] + q['down']) / 2, (q['left'] + q['right']) / 2], 3) for q in S['flip']]
out['wall'] = dict(share=r([w[1] for w in S['wall']['each']], 3), up=r(S['wall']['up'], 2), down=r(S['wall']['down'], 2)); q = S['warm']; out['warm'] = dict(kT=q['kT'], gap=q['gap'], **{k: dict(along=r(q[k]['along'], 5), hall=r(q[k]['hall'], 4), slope=round(q[k]['slope'], 3)) for k in ('clean', 'rough')})
out['pic'] = W; json.dump(out, open(O, 'w'), separators=(',', ':')); print('packed', round(len(json.dumps(out)) / 1000), 'kB', {k: len(json.dumps(v)) // 1000 for k, v in out.items()})
