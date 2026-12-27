import json,sys
sys.path.insert(0,'/tmp')
R={}
for k in sys.argv[1:]: R.update(json.load(open(k)))
V={'a','i','u','aa','ii','uu'}
S=[]
for a,rows in R.items():
    i=int(a.rsplit(':',1)[1]); n=len(rows)
    for j,(w,p,o1,l1,o2,l2) in enumerate(rows):
        if j==0 or j==n-1: continue
        ins=o1[1].startswith('+') and o2[1].startswith('+')
        m=(o1[0]+o2[0])/2
        lastw=rows[-1][0]==w and j>=n-2
        if lastw and (ins or p in V or p=='<'): continue
        S.append((round(m,1),i,w,p,o1,o2,ins))
S.sort()
for s in S[:75]: print(*s)
