# rep.py FILE < JSON {line: [[old,new],..]} : exact replacements on given lines
import sys,json
f=sys.argv[1]; L=open(f).read().split('\n'); J=json.load(sys.stdin)
for n,ps in J.items():
    i=int(n)-1
    for a,b in ps:
        if a not in L[i]: print('MISSING',n,a); continue
        L[i]=L[i].replace(a,b)
open(f,'w').write('\n'.join(L))
