"""pack.py RESULTS VECTORS.npz VOCAB.json OUT.json : what the pages of the film need"""
import json, sys
import numpy as np
J = lambda n: json.load(open(f'{sys.argv[1]}/{n}.json')); t, f, a, s = J('twin'), J('facts'), J('ask'), J('small'); w = json.load(open(sys.argv[3]))['words']; W = np.load(sys.argv[2])['W']; r2 = lambda v: [round(float(x), 2) for x in v]
json.dump(dict(twin=dict(first=t['first'], rank=t['rank'], cos=t['cos']), arrow={k: r2(W[w.index(v)]) for k, v in dict(coffee='القهوة', tea='الشاي', moon='القمر').items()}, flat=f['flat'], profile=list(f['profile'].values()), metro=list(f['metro'].values()),
    capitals=a['capitals'], small=dict(long=s['cloud60'], short=s['cloud5'], rms=[s['60']['rms'], s['5']['rms']])), open(sys.argv[4], 'w'), ensure_ascii=False); print(t['first'], a['capitals'], s['60']['rms'], s['5']['rms'])
