"""hat2.py: the same tiling as hat.py, with the family of every tile (levels 1, 2, 3), the turtle's outline, and the light pattern of the tiling (squared Fourier sum) -> hat2.json, pinwheel.png"""
from hat import *
from PIL import Image
def flat2(m,T=ident,ids=(),out=None):
    out=[] if out is None else out
    for i,(t,g) in enumerate(m.ch):
        M=mul(T,t)
        if isinstance(g,Geom): out.append((M,g.kind,ids))
        else: flat2(g,M,ids+('%d:%.1f,%.1f'%(i,M[2],M[5]),),out)
    return out
if __name__=='__main__':
    q=base()
    for _ in range(4): q=metas(patch(*q))
    A=flat2(q[0]);C=np.array([tp(M,(1,.5)) for M,_,_ in A]);c=C.mean(0);d=np.hypot(*(C-c).T);s=1/math.sqrt(abs(A[0][0][0]*A[0][0][4]-A[0][0][1]*A[0][0][3]));print(len(A),'tiles, levels',len(A[0][2]))
    R=[];D=[{} for _ in range(4)]
    for (M,k,ids),x in zip(A,d):
        if x>=62: continue
        lv=[D[L].setdefault('|'.join(ids[:len(ids)-L+1]),len(D[L])) for L in (1,2,3)]
        R.append([round(v,5) for v in (M[0]*s,M[1]*s,(M[2]-c[0])*s,M[3]*s,M[4]*s,(M[5]-c[1])*s)]+[1 if k=='H1' else 0,'HTPF'.index(k[0])]+lv)
    print(len(R),'families per level',[len(x) for x in D[1:]])
    e=[sub(hat[(i+1)%13],hat[i]) for i in range(13)];L=[math.hypot(*v) for v in e];u=min(L);T=[(0,0)]
    for v,l in zip(e,L):
        r=l/u;w=1.0 if abs(r-r3)<.01 else r*r3;T.append((T[-1][0]+v[0]/l*w,T[-1][1]+v[1]/l*w))
    print('edges',[round(l/u,3) for l in L],'turtle closes',[round(x,6) for x in T[-1]])
    P=np.array([tp(M,(1,.8)) for M,_,_ in A]);P=(P-P.mean(0))*s;r=np.hypot(*P.T);P=P[r<60];r=r[r<60];w=np.exp(-(r/30)**2);N=620;K=np.linspace(-9.5,9.5,N);ex=np.exp(1j*np.outer(K,P[:,0])).astype(np.complex64);ey=np.exp(1j*np.outer(K,P[:,1])).astype(np.complex64)
    I=np.abs((ey*w.astype(np.float32))@ex.T)**2/w.sum()**2;print('points',len(P),'brightest',np.sort(I[(K[:,None]**2+K[None]**2)>1])[-4:]);Image.fromarray((np.clip(I*14,0,1)**.55*255).astype(np.uint8)).save('/tmp/w/sim/pinwheel.png')
    pk=[(I[i,j],(j-309.5)/310,-(i-309.5)/310) for i in range(2,618) for j in range(2,618) if I[i,j]>.0032 and I[i,j]>=I[i-1:i+2,j-1:j+2].max()];pk.sort(reverse=True);PK=[]
    for v,x,y in pk:
        if all((x-a)**2+(y-b)**2>.008**2 for a,b,_ in PK): PK.append((round(x,4),round(y,4),round(float(v),4)))
        if len(PK)>=1100: break
    print('peaks',len(PK),PK[1:4],PK[-1])
    json.dump({'hat':[[round(x,5),round(y,5)] for x,y in hat],'turtle':[[round(x,5),round(y,5)] for x,y in T[:-1]],'T':R,'pk':PK},open('/tmp/w/sim/hat2.json','w'))
