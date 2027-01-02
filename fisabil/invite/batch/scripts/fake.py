# fake.py SET: a clock with guessed times for every Short of the set, to draw before the voices are ready -> tlEEE.json
import json,sys,os
for n in sorted({l[0]//100 for l in json.load(open(f'L/{sys.argv[1]}.json'))['lines']}):
    t=.12;o={}
    for i,w,tts,show,_ in json.load(open(f'L/{sys.argv[1]}.json'))['lines']:
        if i//100!=n: continue
        W=show.split();d=len(W)*.43+.25;o[i]={'s':t,'e':t+d,'show':show,'who':w,'w':[[t+k*d/len(W),t+(k+1)*d/len(W)] for k in range(len(W))]};t+=d+.25
    p=f'tl{100+n}.json'
    if not os.path.exists(p) or 'fake' in json.load(open(p)): json.dump({'lines':o,'dur':t+.5,'fake':1},open(p,'w'),ensure_ascii=False)
    print(n,round(t+.5,1),end=' ')
