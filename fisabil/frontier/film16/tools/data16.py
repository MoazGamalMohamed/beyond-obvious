# data16.py: measured protein shapes (Protein Data Bank, CC0) and the computed folding -> r18/letters2.json (keys fold, hb, top7, tox, lib, seq, pairs)
import numpy as np,json,base64,sys
D='/tmp/w/f16/sim/';A3=dict(ALA='A',ARG='R',ASN='N',ASP='D',CYS='C',GLN='Q',GLU='E',GLY='G',HIS='H',ILE='I',LEU='L',LYS='K',MET='M',PHE='F',PRO='P',SER='S',THR='T',TRP='W',TYR='Y',VAL='V')
def ca(f,ch):
    X=[];S='';seen=set()
    for l in open(D+f+'.pdb'):
        if l.startswith('ENDMDL'): break
        if l.startswith('ATOM') and l[12:16].strip()=='CA' and l[21]==ch and l[22:27] not in seen: seen.add(l[22:27]);X.append([float(l[30:38]),float(l[38:46]),float(l[46:54])]);S+=A3.get(l[17:20],'X')
    return np.array(X)/3.8,S
R=lambda x:[[round(float(v),3) for v in p] for p in x]
def kab(X,P):
    a=X-X.mean(0);U,_,V=np.linalg.svd(a.T@P);d=np.sign(np.linalg.det(U@V));return a@U@np.diag([1,1,d])@V
O=json.load(open('/tmp/w/r18/letters2.json'));P,seq=ca('1A3N','A');P-=P.mean(0)
tr=np.load(D+sys.argv[1]);m=len(tr);E=kab(tr[-1],P);tr=list(tr);n=len(P)
A=[None]*m;A[-1]=E
for i in range(m-2,-1,-1): A[i]=kab(tr[i],A[i+1])
A=np.array(A);print('rmsd end',np.sqrt(((A[-1]-P)**2).sum(1).mean())*3.8)
b=int(m*.86);A=np.array([a+(P-A[-1])*(0 if i<b else (lambda u:u*u*(3-2*u))((i-b)/(m-1-b))) for i,a in enumerate(A)])
# resample: equal steps of movement
d=np.r_[0,np.cumsum([np.sqrt(((A[i+1]-A[i])**2).sum(1).mean()) for i in range(m-1)])];K=150;u=np.linspace(0,d[-1],K);k=np.interp(u,d,np.arange(m));i0=k.astype(int).clip(0,m-2);w=(k-i0)[:,None,None];F=A[i0]*(1-w)+A[i0+1]*w
for _ in range(2): F[1:-1]=.25*F[:-2]+.5*F[1:-1]+.25*F[2:]
print('span',F.min(),F.max());O['fold']={'k':K,'n':n,'q':500,'b':base64.b64encode(np.round(F*500).clip(-32767,32767).astype('<i2').tobytes()).decode()};O['seq']=seq
Q=[ca('1A3N',c)[0] for c in 'ABCD'];c0=np.concatenate(Q).mean(0);fe=np.array([[float(l[30:38]),float(l[38:46]),float(l[46:54])] for l in open(D+'1A3N.pdb') if l.startswith('HETATM') and l[12:16].strip()=='FE'])/3.8
O['hb']={'c':[R(q-c0) for q in Q],'fe':R(fe-c0)};x,s=ca('1QYS','A');O['top7']=R(x-x.mean(0));a,_=ca('9BK6','A');t,_=ca('9BK6','B');c=np.concatenate([a,t]).mean(0);O['tox']={'a':R(a-c),'b':R(t-c)}
O['lib']=[R(x-x.mean(0)) for x in (ca(f,c)[0] for f,c in (('1MBN','A'),('1UBQ','A'),('2LYZ','A'),('1GFL','A'),('1CRN','A'),('1AKE','A'),('1QYS','A')))]
dd=np.linalg.norm(P[:,None]-P[None],axis=-1);O['pairs']=[[int(i),int(j)] for i in range(n) for j in range(i+40,n) if dd[i,j]<1.75][:40];print(O['pairs'])
for k,v in O.items():
    if k=='lib': print(k,[len(x) for x in v])
json.dump(O,open('/tmp/w/r18/letters2.json','w'),separators=(',',':'))
