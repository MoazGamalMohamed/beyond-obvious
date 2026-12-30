import random
def pr(n,k=30):
    if any(n%p==0 for p in (2,3,5,7,11,13,17,19,23,29,31,37)): return False
    d,s=n-1,0
    while d%2==0: d//=2; s+=1
    for _ in range(k):
        x=pow(random.randrange(2,n-1),d,n)
        if x in(1,n-1): continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1: break
        else: return False
    return True
random.seed(17)
def g():
    while True:
        n=random.randrange(4*10**299,10**300)|1
        if pr(n,1) and pr(n): return n
p,q=g(),g(); N=p*q; assert len(str(N))==600
print(str(p)[:16], str(q)[:16], str(N)[:37])  # the digits on the page of line 104
