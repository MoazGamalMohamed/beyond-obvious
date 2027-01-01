import random
from collections import deque
def ws(n,k,m,seed):
    R=random.Random(seed); A=[set() for _ in range(n)]
    E=[(i,(i+j)%n) for j in range(1,k//2+1) for i in range(n)]
    for a,b in E: A[a].add(b);A[b].add(a)
    for a,b in R.sample(E,m):
        while 1:
            c=R.randrange(n)
            if c!=a and c not in A[a]: break
        A[a].discard(b);A[b].discard(a);A[a].add(c);A[c].add(a)
    return A
def L(A):
    n=len(A);s=0;c=0
    for v in range(0,n,1):
        d=[-1]*n;d[v]=0;q=deque([v])
        while q:
            u=q.popleft()
            for w in A[u]:
                if d[w]<0:d[w]=d[u]+1;q.append(w)
        s+=sum(x for x in d if x>0);c+=sum(1 for x in d if x>0)
    return s/c
def C(A):
    t=0
    for v in range(len(A)):
        N=list(A[v]);k=len(N)
        if k<2: continue
        t+=2*sum(1 for i in range(k) for j in range(i) if N[j] in A[N[i]])/k/(k-1)
    return t/len(A)
for m in [0,5,10,25,50,100,250,500,5000]:
    r=[(L(g),C(g)) for g in (ws(1000,10,m,s) for s in range(3))]
    print(m, [round(sum(x[i] for x in r)/3,3) for i in (0,1)], [round(x[0],1) for x in r])
