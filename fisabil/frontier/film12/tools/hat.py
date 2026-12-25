"""hat.py: the 'hat' tile (Smith, Myers, Kaplan, Goodman-Strauss 2023), laid by substitution of the four metatiles H, T, P, F -> hat.json: list of [a,b,c,d,e,f,kind] (affine maps), checked with shapely: no overlap, no gap"""
import json,math,sys
import numpy as np
r3=math.sqrt(3);hr3=r3/2;pt=lambda x,y:(x,y);hexPt=lambda x,y:(x+.5*y,hr3*y)
def mul(A,B): return (A[0]*B[0]+A[1]*B[3],A[0]*B[1]+A[1]*B[4],A[0]*B[2]+A[1]*B[5]+A[2],A[3]*B[0]+A[4]*B[3],A[3]*B[1]+A[4]*B[4],A[3]*B[2]+A[4]*B[5]+A[5])
def tp(M,P): return (M[0]*P[0]+M[1]*P[1]+M[2],M[3]*P[0]+M[4]*P[1]+M[5])
def inv(T): d=T[0]*T[4]-T[1]*T[3];return (T[4]/d,-T[1]/d,(T[1]*T[5]-T[2]*T[4])/d,-T[3]/d,T[0]/d,(T[2]*T[3]-T[0]*T[5])/d)
rot=lambda a:(math.cos(a),-math.sin(a),0,math.sin(a),math.cos(a),0);trans=lambda x,y:(1,0,x,0,1,y)
def rotAbout(p,a): return mul(trans(*p),mul(rot(a),trans(-p[0],-p[1])))
def matchSeg(p,q): return (q[0]-p[0],p[1]-q[1],p[0],q[1]-p[1],q[0]-p[0],p[1])
def matchTwo(p1,q1,p2,q2): return mul(matchSeg(p2,q2),inv(matchSeg(p1,q1)))
def inter(p1,q1,p2,q2):
    d=(q2[1]-p2[1])*(q1[0]-p1[0])-(q2[0]-p2[0])*(q1[1]-p1[1]);u=((q2[0]-p2[0])*(p1[1]-p2[1])-(q2[1]-p2[1])*(p1[0]-p2[0]))/d;return (p1[0]+u*(q1[0]-p1[0]),p1[1]+u*(q1[1]-p1[1]))
sub=lambda p,q:(p[0]-q[0],p[1]-q[1]);add=lambda p,q:(p[0]+q[0],p[1]+q[1])
ident=(1,0,0,0,1,0)
hat=[hexPt(*q) for q in [(0,0),(-1,-1),(0,-2),(2,-2),(2,-1),(4,-2),(5,-1),(4,0),(3,0),(2,2),(0,3),(0,2),(-1,2)]]
class Geom:
    def __init__(s,kind): s.kind=kind;s.shape=hat;s.ch=[]
class Meta:
    def __init__(s,shape,w): s.shape=shape;s.w=w;s.ch=[]
    def add(s,T,g): s.ch.append([T,g])
    def ev(s,n,i): T,g=s.ch[n];return tp(T,g.shape[i])
    def recentre(s):
        c=(sum(p[0] for p in s.shape)/len(s.shape),sum(p[1] for p in s.shape)/len(s.shape));t=(-c[0],-c[1]);s.shape=[add(p,t) for p in s.shape];M=trans(*t);s.ch=[[mul(M,T),g] for T,g in s.ch]
H1h,Hh,Th,Ph,Fh=(Geom(k) for k in ('H1','H','T','P','F'))
def base():
    Ho=[pt(0,0),pt(4,0),pt(4.5,hr3),pt(2.5,5*hr3),pt(1.5,5*hr3),pt(-.5,hr3)];H=Meta(Ho,2)
    H.add(matchTwo(hat[5],hat[7],Ho[5],Ho[0]),Hh);H.add(matchTwo(hat[9],hat[11],Ho[1],Ho[2]),Hh);H.add(matchTwo(hat[5],hat[7],Ho[3],Ho[4]),Hh)
    H.add(mul(trans(2.5,hr3),mul((-.5,-hr3,0,hr3,-.5,0),(.5,0,0,0,-.5,0))),H1h)
    To=[pt(0,0),pt(3,0),pt(1.5,3*hr3)];T=Meta(To,2);T.add((.5,0,.5,0,.5,hr3),Th)
    Po=[pt(0,0),pt(4,0),pt(3,2*hr3),pt(-1,2*hr3)];P=Meta(Po,2);P.add((.5,0,1.5,0,.5,hr3),Ph);P.add(mul(trans(0,2*hr3),mul((.5,hr3,0,-hr3,.5,0),(.5,0,0,0,.5,0))),Ph)
    Fo=[pt(0,0),pt(3,0),pt(3.5,hr3),pt(3,2*hr3),pt(-1,2*hr3)];F=Meta(Fo,2);F.add((.5,0,1.5,0,.5,hr3),Fh);F.add(mul(trans(0,2*hr3),mul((.5,hr3,0,-hr3,.5,0),(.5,0,0,0,.5,0))),Fh)
    return H,T,P,F
def patch(H,T,P,F):
    R=[['H'],[0,0,'P',2],[1,0,'H',2],[2,0,'P',2],[3,0,'H',2],[4,4,'P',2],[0,4,'F',3],[2,4,'F',3],[4,1,3,2,'F',0],[8,3,'H',0],[9,2,'P',0],[10,2,'H',0],[11,4,'P',2],[12,0,'H',2],[13,0,'F',3],[14,2,'F',1],[15,3,'H',4],[8,2,'F',1],[17,3,'H',0],[18,2,'P',0],[19,2,'H',2],[20,4,'F',3],[20,0,'P',2],[22,0,'H',2],[23,4,'F',3],[23,0,'F',3],[16,0,'P',2],[9,4,0,2,'T',2],[4,0,'F',3]]
    S=dict(H=H,T=T,P=P,F=F);ret=Meta([],H.w)
    for r in R:
        if len(r)==1: ret.add(ident,S[r[0]])
        elif len(r)==4:
            po=ret.ch[r[0]][1].shape;TT=ret.ch[r[0]][0];p=tp(TT,po[(r[1]+1)%len(po)]);q=tp(TT,po[r[1]]);n=S[r[2]];np_=n.shape;ret.add(matchTwo(np_[r[3]],np_[(r[3]+1)%len(np_)],p,q),n)
        else:
            cP=ret.ch[r[0]];cQ=ret.ch[r[2]];p=tp(cQ[0],cQ[1].shape[r[3]]);q=tp(cP[0],cP[1].shape[r[1]]);n=S[r[4]];np_=n.shape;ret.add(matchTwo(np_[r[5]],np_[(r[5]+1)%len(np_)],p,q),n)
    return ret
def metas(pa):
    b1=pa.ev(8,2);b2=pa.ev(21,2);rb=tp(rotAbout(b1,-2*math.pi/3),b2);p72=pa.ev(7,2);p252=pa.ev(25,2);ll=inter(b1,rb,pa.ev(6,2),p72);w=sub(pa.ev(6,2),ll);nH=[ll,b1];w=tp(rot(-math.pi/3),w);nH.append(add(nH[1],w));nH.append(pa.ev(14,2));w=tp(rot(-math.pi/3),w);nH.append(sub(nH[3],w));nH.append(pa.ev(6,2))
    H=Meta(nH,pa.w*2);[H.add(*pa.ch[c]) for c in (0,9,16,27,26,6,1,8,10,15)]
    nP=[p72,add(p72,sub(b1,ll)),b1,ll];P=Meta(nP,pa.w*2);[P.add(*pa.ch[c]) for c in (7,2,3,4,28)]
    nF=[b2,pa.ev(24,2),pa.ev(25,0),p252,add(p252,sub(ll,b1))];F=Meta(nF,pa.w*2);[F.add(*pa.ch[c]) for c in (21,20,22,23,24,25)]
    AAA=nH[2];BBB=add(nH[1],sub(nH[4],nH[5]));CCC=tp(rotAbout(BBB,-math.pi/3),AAA);T=Meta([BBB,CCC,AAA],pa.w*2);T.add(*pa.ch[11]);[m.recentre() for m in (H,P,F,T)];return H,T,P,F
def flat(m,T=ident,out=None):
    out=[] if out is None else out
    for t,g in m.ch:
        M=mul(T,t)
        if isinstance(g,Geom): out.append((M,g.kind))
        else: flat(g,M,out)
    return out
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 4;q=base()
    for _ in range(n): q=metas(patch(*q))
    A=flat(q[0]);C=np.array([tp(M,(1,.5)) for M,_ in A]);c=C.mean(0);d=np.hypot(*(C-c).T);k=float(sys.argv[2]) if len(sys.argv)>2 else 60;A=[(M,g) for (M,g),x in zip(A,d) if x<k];s=1/math.sqrt(abs(A[0][0][0]*A[0][0][4]-A[0][0][1]*A[0][0][3]))
    print(len(A),'tiles, mirrored',sum(M[0]*M[4]-M[1]*M[3]<0 for M,_ in A))
    json.dump({'hat':[[round(x,5),round(y,5)] for x,y in hat],'T':[[round(v,5) for v in (M[0]*s,M[1]*s,(M[2]-c[0])*s,M[3]*s,M[4]*s,(M[5]-c[1])*s)]+[0 if g!='H1' else 1] for M,g in A]},open('/tmp/w/sim/hat.json','w'))
    try:
        from shapely.geometry import Polygon
        from shapely.ops import unary_union
        P=[Polygon([tp(M,p) for p in hat]) for M,_ in A if math.hypot(M[2]-c[0],M[5]-c[1])<14];U=unary_union(P);print('sum of areas',round(sum(p.area for p in P),3),'area of the union',round(U.area,3),'holes',len(getattr(U,'interiors',[])))
    except ImportError: print('no shapely')
