import sys,re,ast
n,f=sys.argv[1:3]
d=ast.literal_eval(open(f).read().strip().splitlines()[-1]); d={k:v for k,v in d.items() if k and v}
for a in sys.argv[3:]:   # LINE=TAKE overrides
    l,t=map(int,a.split('='))
    for v in d.values():
        if l in v: v.remove(l)
    if t: d.setdefault(t,[]).append(l)
p=f'/home/user/anim/ep{n}/mkpicks.py'; s=open(p).read(); s2=re.sub(r'for k,v in \{.*?\}\.items\(\):\n    for i in v',f'for k,v in {d}.items():\n    for i in v',s,count=1,flags=re.S); open(p,'w').write(s2); print({k:len(v) for k,v in d.items()}, s!=s2)
