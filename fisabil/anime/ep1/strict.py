# strict.py N [TAG]: consonants that BOTH listeners hear differently (or miss), without the usual false alarms (sounds added at the end of a word, vowels, final h, article hamza); also every consonant that both hear as the SAME other letter (يطرق heard as يترك)
import json,sys,re
n=sys.argv[1];tag=sys.argv[2] if len(sys.argv)>2 else '_fin';th=float(sys.argv[3]) if len(sys.argv)>3 else -.8
g=json.load(open(f'/home/user/anim/ep{n}/gop{tag}.json'));import os;F={l[0]:l for l in json.load(open(os.environ.get('FULL') or f'/home/user/anim/ep{n}/full.json'))['lines']}
V=('a','i','u','aa','ii','uu')
out=[]
for k,E in g.items():
    i=int(k.rsplit(':',1)[1]);b=[]
    for j,e in enumerate(E):
        w,p,x,_,y=e[0],e[1],e[2],e[3],e[4]
        nxt=j+1>=len(E) or E[j+1][0]!=w; first=j==0 or E[j-1][0]!=w
        if p in V or x[1].startswith('+') and y[1].startswith('+'): continue
        if nxt and p in('h','<','yy','ww','t'): continue
        if first and p=='<': continue
        if p=='yy' and x[1]=='-': continue
        same=x[1]==y[1] and x[1] not in V and x[1] not in ('-','<') and not x[1].startswith('+')
        if p in('E','H') and (x[0]+y[0])/2<2.4 and min(x[0],y[0])<1.2 and not(x[0]<0 and y[0]<0): b.append((min((x[0]+y[0])/2,.4),f"{w} WEAK {p}>{x[1]}/{y[1]} {x[0]:.1f},{y[0]:.1f}")); continue
        if (x[0]<0 and y[0]<0 and (x[0]+y[0])/2<th) or (same and (x[0]+y[0])/2<.5): b.append(((x[0]+y[0])/2,f"{w} {p}>{x[1]}/{y[1]} {x[0]:.1f},{y[0]:.1f}"))
    if b: out.append((min(b)[0],i,F[i][1],F[i][3],' ; '.join(t for _,t in sorted(b))))
for o in sorted(out): print(f"{o[0]:.1f} | {o[1]} {o[2]} | {o[3]} | {o[4]}"[:260])
