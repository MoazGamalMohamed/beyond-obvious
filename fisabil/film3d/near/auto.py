# blender -b -P auto.py -- SCENE.py CODE OUT.json : proposes grips for what floats near a raised hand
import sys,importlib.util,math,json,os
sys.path[:0]=['/home/user/film3d','/tmp/near']
import bpy, kit as K, render_tl as RT
from mathutils import Vector
import grip as G
a=sys.argv[sys.argv.index('--')+1:]
T=RT.Timeline(f'/tmp/film/{a[1]}/final/timeline.json')
sp=importlib.util.spec_from_file_location('sc','/home/user/film3d/'+a[0]); sc=importlib.util.module_from_spec(sp); sp.loader.exec_module(sc)
G.table.d={}
sh=sc.shots(T); out={}
R3=lambda v:[round(x,3) for x in v]
SKIP=('zsc','rib','burghi','GEO','WGT','CTL','bowl','pig','drop','sn','fl.','st.','sp.','sm.','gp','hel')
def parts(o):
    return [c for c in [o]+list(o.children_recursive) if c.type in('MESH','CURVE') and not c.hide_render]
def lbox(c):
    b=[Vector(v) for v in c.bound_box]; return [min(v[i] for v in b) for i in range(3)],[max(v[i] for v in b) for i in range(3)]
def wbox(o):
    V=[c.matrix_world@Vector(v) for c in parts(o) for v in c.bound_box]
    return (Vector([min(v[i] for v in V) for i in range(3)]),Vector([max(v[i] for v in V) for i in range(3)])) if V else None
def propose(o,h,who):
    best=None
    for c in parts(o):
        lo,hi=lbox(c); M=c.matrix_world; S=M.to_scale(); p=M.inverted()@h
        q=Vector([max(lo[i],min(hi[i],p[i])) for i in range(3)]); d=(M@q-h).length
        dim=[(hi[i]-lo[i])*abs(S[i]) for i in range(3)]; o3=sorted(range(3),key=lambda i:dim[i])
        if dim[o3[2]]<.10: continue
        kind='rod' if dim[o3[1]]<.09 and dim[o3[2]]>2.6*dim[o3[1]] else ('edge' if dim[o3[0]]<.07 and dim[o3[1]]>.10 else 'side')
        cost=d+{'rod':0,'edge':.05,'side':.10}[kind]
        if best is None or cost<best[0]: best=(cost,c,kind,lo,hi,q,dim,o3,d)
    if not best: return None
    _,c,kind,lo,hi,q,dim,o3,d=best
    mid=[(lo[i]+hi[i])/2 for i in range(3)]; ax=Vector([0,0,0]); 
    D=o.matrix_world.inverted()@c.matrix_world; N=lambda v:(o.matrix_world.to_3x3().normalized().inverted()@(c.matrix_world.to_3x3()@v).normalized())
    e=lambda i,s=1.:Vector([s if j==i else 0. for j in range(3)])
    if kind=='rod':
        i=o3[2]; L=hi[i]-lo[i]; m=min(.35*L,.07/max(1e-6,dim[i])*L); p=Vector(mid); p[i]=max(lo[i]+m,min(hi[i]-m,q[i]))
        return dict(how='rod',p=R3(D@p),axis=R3(N(e(i))),r=round(max(.008,(dim[o3[0]]+dim[o3[1]])/4),3)),c.name,d
    if kind=='edge':
        n,u,w=o3; best=None
        for i in (u,w):
            for s in (0,1):
                p=Vector(mid); p[i]=(lo,hi)[s][i]; j=w if i==u else u
                L=hi[j]-lo[j]; p[j]=max(lo[j]+.2*L,min(hi[j]-.2*L,q[j])); dd=(c.matrix_world@p-h).length
                if best is None or dd<best[0]: best=(dd,p,e(i,1. if s==0 else -1.))
        return dict(how='edge',p=R3(D@best[1]),nrm=R3(N(e(n))),inn=R3(N(best[2])),w=round(max(.01,dim[n]),3)),c.name,d
    best=None
    for i in range(3):
        for s in (0,1):
            p=Vector(mid); p[i]=(lo,hi)[s][i]; dd=(c.matrix_world@p-h).length
            if best is None or dd<best[0]: best=(dd,p,e(i,1. if s else -1.),i)
    oth=[dim[j] for j in range(3) if j!=best[3]]
    return dict(how='side',p=R3(D@best[1]),nrm=R3(N(best[2])),w=round(min(.16,min(oth)),3)),c.name,d
for i,s in enumerate(sh):
    n=getattr(s['f'],'shot',''); t1=sh[i+1]['t0'] if i+1<len(sh) else T.dur
    K.new_scene((64,36),1)
    try: an=s['f'](RT.State(),T)
    except Exception as ex: print('[auto]',n,'ERR',ex); continue
    see={}
    U=(.08,.35,.65,.92)
    for u in U:
        t=s['t0']+u*(t1-s['t0'])
        try: an(t,t-s['t0'],u)
        except Exception as ex: print('[auto]',n,'ERR',ex); break
        bpy.context.view_layer.update(); H=[]
        for j,r in enumerate(sorted((o for o in bpy.data.objects if o.type=='ARMATURE' and o.name.startswith('RIG')),key=lambda o:o.name)):
            for sd,x in(('L',1),('R',-1)):
                b=r.pose.bones['ORG-Finger_Middle1.'+sd]; w=r.pose.bones['ORG-Wrist.'+sd].head
                up=r.pose.bones['ORG-UpperArm.'+sd].head
                if (w-up).z>-.30: H.append(('Z',x,j,r.matrix_world@b.head))
        for x in(1,-1):
            for o in [q for q in bpy.data.objects if q.name.split('.')[0]=='b_hand' and q.name.split('.')[1]==str(x)]:
                A=o.parent
                if A and A.rotation_euler.x<-.8: H.append(('B',x,0,o.matrix_world@Vector((0,0,-.1))))
        for o in bpy.data.objects:
            if o.parent or o.type in('LIGHT','CAMERA','ARMATURE') or o.name.startswith(SKIP): continue
            b=wbox(o)
            if not b: continue
            sz=(b[1]-b[0]).length
            if sz>1.5 or sz<.07 or b[0].z<.05: continue
            for w,x,j,p in H:
                q=Vector([max(b[0][k],min(b[1][k],p[k])) for k in range(3)])
                if (q-p).length<.32:
                    r=propose(o,p,w)
                    if r and r[2]<.36: see.setdefault((w,x,j),{}).setdefault(o.name,[]).append((r[2],u,r[0],r[1]))
    G_=[]
    for (w,x,j),D in see.items():
        name,L=min(D.items(),key=lambda kv:(-len(kv[1]),sum(v[0] for v in kv[1])/len(kv[1])))
        if len(L)<2: continue
        g=L[len(L)//2][2]
        base=name.rsplit('.',1)[0] if name[-3:].isdigit() else name
        same=sorted(o.name for o in bpy.data.objects if o.name==base or (o.name.startswith(base+'.') and o.name[len(base)+1:].isdigit()))
        G_.append(dict(who=w,side=x,obj=base+('#%d'%same.index(name) if same.index(name) else ''),**({'n':j} if j else {}),**g))
        print('[auto]',a[0][:-3],n,'%.1f'%(t1-s['t0']),w,x,name,L[len(L)//2][3],g['how'],[round(v[0],2) for v in L],'u',[v[1] for v in L],'| also',[k for k in D if k!=name][:4],flush=True)
    if G_: out[a[0][:-3]+'.'+n]=G_
json.dump(out,open(a[2],'w'),indent=0)
