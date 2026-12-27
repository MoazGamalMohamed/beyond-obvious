"""pack.py RESULTS OUT.json : what the pages of the film need"""
import json, sys
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); r, s, l, b, g = J('recall'), J('slope'), J('latch'), J('bag'), J('gate'); mean = lambda v: sum(a for a, _ in v) / len(v)
json.dump(dict(right={k: [[int(T), round(mean(v), 3)] for T, v in r[k].items()] for k in r}, back={k: s[k]['slope'][::-1] for k in ('plain0', 'gated0')}, right60=s['plain']['right60'], bag={d: [[int(n), round(v['digit'], 3)] for n, v in q.items()] for d, q in b.items()},
    trade=[[a, b] for a, b in zip(l['push'], l['slope'])], w=l['w'], door=dict(memory=g['gated'][0]['memory'], text=g['gated'][0]['text'], place=g['gated'][0]['place'], true=g['gated'][0]['true'])), open(sys.argv[2], 'w')); print({k: mean(v) for k, v in r['plain'].items()}, {k: mean(v) for k, v in r['gated'].items()})
