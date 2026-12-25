# weak hissing sounds in the chosen takes: python weaks.py N   (reads epN/picks.json + gopK.json)
import json,sys
n=sys.argv[1]; H='/home/user/anim/ep%s/'%n; tk={int(k):v for k,v in json.load(open(H+'picks.json'))['take'].items()}; J=json.load(open(H+'full.json'))['lines']; G={}
for l in J:
    i=l[0];t=tk.get(i,0)
    if t not in G: G[t]={int(k.rsplit(':',1)[1]):v for k,v in json.load(open(H+f'gop{t}.json')).items()}
    v=G[t].get(i)
    if v is None: print('no check',i,t); continue
    for w in v:
        if w[1] in ('s','$','z','S') and (w[2][0]<.5 or w[4][0]<.5): print(i,l[1],'take',t,w[0],w[1],'first',w[2],'second',w[4])
