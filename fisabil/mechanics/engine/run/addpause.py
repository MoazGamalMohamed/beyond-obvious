import json,sys,os
f=sys.argv[1]; add={}
d=json.load(open(os.environ['TMPD']+'/tl.json'))['lines']
for a in sys.argv[2:]:
    t,x=map(float,a.split(':')); c=[(v['s'],k) for k,v in d.items() if v['s']<t]; s,k=max(c); add[str(int(k))]=x; print(t,k,round(d[k]['e'],2),x)
out=[]
for l in open(f,encoding='utf8'):
    p=l.split('|',2)
    if p[0].isdigit() and str(int(p[0])) in add: p[1]=f'{float(p[1])+add[str(int(p[0]))]:.1f}'; l='|'.join(p)
    out.append(l)
open(f,'w',encoding='utf8').writelines(out)
