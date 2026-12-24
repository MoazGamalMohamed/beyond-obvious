import json,sys
R={}
for k in sys.argv[1:]: R.update(json.load(open(k)))
V={'a','i','u','aa','ii','uu'}
def sc(rows):
    n=len(rows); out=[]
    for j,(w,p,o1,l1,o2,l2) in enumerate(rows):
        if j==0 or j==n-1 or p in('yy','ww'): continue
        ins=o1[1].startswith('+') and o2[1].startswith('+')
        if rows[-1][0]==w and j>=n-2 and (ins or p in V or p=='<'): continue
        if ins:  # an extra sound the ear hears inside a word: only strong, agreed ones count (moaz heard one in case 1, line 89)
            if j<n-2 and o1[1]==o2[1] and (o1[0]+o2[0])/2<-3 and p!=o1[1][1:]: out.append((round((o1[0]+o2[0])/2,1),w,p,o1[1]+'/'+o2[1]))
            continue
        out.append((round((o1[0]+o2[0])/2,1),w,p,o1[1]+'/'+o2[1]))
    out.sort(); return out
if __name__=='__main__':
    B={}
    for a,rows in R.items(): B.setdefault(int(a.rsplit(':',1)[1]),[]).append((sc(rows),a))
    for i in sorted(B):
        print('==',i)
        for s,a in sorted(B[i],key=lambda q:-sum(min(0,x[0]-3) for x in q[0])*-1): print('  ',a.split(':')[0],round(sum(min(0,x[0]-3) for x in s),1),s[:4])
