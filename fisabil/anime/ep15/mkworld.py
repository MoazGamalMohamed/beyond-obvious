# Coastlines for case 15 from Natural Earth (public domain, npm world-atlas land-50m/110m.json) -> src/worldmap.js
# MOD = today's land, lon/lat in tenths of a degree; IDR = the same coast softened the way al-Idrisi's copyists drew it, Africa running east along the south; units: x -1000..1000, y -1000..1000 (north up)
import json,math,sys
def load(f):
    t=json.load(open(f));s,tr=t['transform']['scale'],t['transform']['translate'];A=[]
    for a in t['arcs']:
        x=y=0;q=[]
        for p in a: x+=p[0];y+=p[1];q.append((x*s[0]+tr[0],y*s[1]+tr[1]))
        A.append(q)
    def ring(r):
        o=[]
        for i in r: q=A[i] if i>=0 else A[~i][::-1];o+=q if not o else q[1:]
        return o
    P=[]
    for g in t['objects']['land']['geometries']:
        for poly in ([g['arcs']] if g['type']=='Polygon' else g['arcs']): P.append([ring(r) for r in poly])
    return P
def rdp(p,e):
    if len(p)<3: return p
    a,b=p[0],p[-1];dx,dy=b[0]-a[0],b[1]-a[1];n=math.hypot(dx,dy) or 1e-9;m,k=0,0
    for i in range(1,len(p)-1):
        d=abs(dx*(a[1]-p[i][1])-(a[0]-p[i][0])*dy)/n if n>1e-6 else math.hypot(p[i][0]-a[0],p[i][1]-a[1])
        if d>m: m,k=d,i
    return rdp(p[:k+1],e)[:-1]+rdp(p[k:],e) if m>e else [a,b]
def ringS(r,e):
    n=len(r)//2;return rdp(r[:n+1],e)[:-1]+rdp(r[n:],e)
def area(r): return abs(sum(r[i][0]*r[(i+1)%len(r)][1]-r[(i+1)%len(r)][0]*r[i][1] for i in range(len(r))))/2
sys.setrecursionlimit(9000)
P=load(sys.argv[1]);mod=[]
for poly in P:
    for j,r in enumerate(poly):
        if area(r)<(.8 if j==0 else 3): continue
        if max(p[1] for p in r)<-60: continue
        q=ringS(r,.28)
        if len(q)<5: continue
        u=[q[0]]
        for a in q[1:]: # a coast that crosses the 180th meridian goes on past it instead of jumping back
            x=a[0]
            while x-u[-1][0]>180: x-=360
            while x-u[-1][0]<-180: x+=360
            u.append((x,a[1]))
        c=(min(p[0] for p in u)+max(p[0] for p in u))/2;d=-360*round(c/360);u=[(p[0]+d,p[1]) for p in u];mod.append((1 if j else 0,u))
print('modern rings',len(mod),sum(len(q) for _,q in mod))
# al-Idrisi: only the old world he knew, lon -20..142, lat -14..73
def clip(r,ax,v,sg):
    o=[]
    for i in range(len(r)):
        a,b=r[i],r[(i+1)%len(r)];ia,ib=sg*(a[ax]-v)>=0,sg*(b[ax]-v)>=0
        if ia: o.append(a)
        if ia!=ib: k=(v-a[ax])/(b[ax]-a[ax]);o.append((a[0]+k*(b[0]-a[0]),a[1]+k*(b[1]-a[1])))
    return o
def warp(p):
    lon,lat=p;X=(lon-57)/82;Y=(lat-29)/45
    X=max(-1.03,min(1.03,math.copysign(abs(X)**.92,X)));Y=max(-1.04,min(1.04,Y))
    return X,Y
idr=[]
for h,r in mod:
    for ax,v,sg in ((0,-19,1),(0,140,-1),(1,-13,1),(1,72,-1)): r=clip(r,ax,v,sg) if r else r
    if len(r)<4 or area(r)<4: continue
    # wavy, softened: resample every ~2.2 degrees, average neighbours, a bay-and-cape ripple
    d=[0]
    for i in range(1,len(r)+1): d.append(d[-1]+math.dist(r[i-1],r[i%len(r)]))
    n=max(7,int(d[-1]/2.1));s=[]
    for k in range(n):
        u=d[-1]*k/n;i=max(j for j in range(len(r)) if d[j]<=u);f=(u-d[i])/max(1e-9,d[i+1]-d[i]);a,b=r[i],r[(i+1)%len(r)];s.append((a[0]+f*(b[0]-a[0]),a[1]+f*(b[1]-a[1])))
    m=[tuple((s[k-1][c]+2*s[k][c]+s[(k+1)%n][c])/4 for c in (0,1)) for k in range(n)]
    m=[(p[0]+.45*math.sin(k*1.9),p[1]+.4*math.sin(k*2.6+1)-(1.6+1.7*math.sin(k*.83)+1.1*math.sin(k*1.7) if p[1]>70 else 0)) for k,p in enumerate(m)]
    idr.append((h,[warp(p) for p in m]))
# the long arm of Africa to the east (his southern land), hugging the rim
arm=[(33,-4),(41,-3.5),(48,-6),(56,-5),(64,-7.5),(73,-6.5),(82,-8.5),(92,-7.5),(101,-9.5),(110,-9),(119,-11),(126,-11.5),(132,-13),(132,-22),(30,-22),(28,-8)]
idr.append((0,[warp(p) for p in arm]))
print('idrisi rings',len(idr),sum(len(q) for _,q in idr))
f=lambda q,k:'['+','.join(f'{round(p[0]*k)},{round(p[1]*k)}' for p in q)+']'
o='// made by ep15/mkworld.py from Natural Earth (public domain). MOD: lon/lat x10; IDR: -1000..1000, north up. [hole, x0,y0,x1,y1,...]\n'
o+='export const MOD = ['+','.join(f'[{h},{f(q,10)}]' for h,q in mod)+'];\nexport const IDR = ['+','.join(f'[{h},{f(q,1000)}]' for h,q in idr)+'];\n'
open(sys.argv[2],'w').write(o);print(len(o))
