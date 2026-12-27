import json,sys
R={}
for k in sys.argv[1:]: R.update(json.load(open(k)))
G=set('TSDZqxgHE*^'); V={'a','i','u','aa','ii','uu'}
def sig(rows):
    out=[]; n=len(rows)
    for j,(w,p,o1,l1,o2,l2) in enumerate(rows):
        if j<2 and p in('<','a','i'): continue
        if p in ('yy','ww') : continue
        a,b=o1[0],o2[0]; mn=(a+b)/2
        out.append((mn,min(a,b),w,p,o1[1]+'/'+o2[1],round(a,1),round(b,1),j==n-1 or rows[-1][0]==w))
    return sorted(out)
if __name__=='__main__':
    S=[]
    for a,rows in R.items():
        i=int(a.rsplit(':',1)[1]); s=[x for x in sig(rows) if not(x[7] and x[3] in V)]
        S.append((s[0][0],i,s[:3]))
    S.sort()
    for v,i,s in S[:60]: print(i,' | '.join(f"{x[2]} {x[3]}->{x[4]} {x[5]},{x[6]}" for x in s))
