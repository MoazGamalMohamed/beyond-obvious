"""pack.py FIT.json TRUST.json OUT.json : what the pictures of Lecture 7 need, in one small file."""
import json, os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *; F, S = json.load(open(sys.argv[1])), json.load(open(sys.argv[2]))
json.dump(dict(hub=[[h[0], h[1], h[2]] for h in HUBBLE], w=F['line']['w'], b=F['line']['b'], sn=SN, ans=[[list(map(float, a)) for a in t] for t in ANSCOMBE], boot=S['sample']), open(sys.argv[3], 'w'), separators=(',', ':'))
