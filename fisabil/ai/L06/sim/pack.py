"""pack.py SIMDIR OUT.json : what the pictures of Lecture 6 need, in one small file."""
import json, sys
S = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); C, B = S('cost'), S('ball')
json.dump(dict(cost=[[n, *(float(f'{v:.3g}') for v in r)] for n, *r in C], ball=[dict(v=h['v'], m=h['L'] ** .5, g=h['g'], path=[[round(a, 3), round(b, 3)] for a, b in h['path']]) for h in B['hist'][:8]]), open(sys.argv[2], 'w'), separators=(',', ':'))
