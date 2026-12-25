# blender -b -P near.py -- SCENE.py CODE : every shot, what is near a hand, at three times
import sys,importlib.util,math,json
sys.path[:0]=['/home/user/film3d','/tmp/near']
import bpy, kit as K, render_tl as RT
from mathutils import Vector
import grip as G
a=sys.argv[sys.argv.index('--')+1:]
T=RT.Timeline(f'/tmp/film/{a[1]}/final/timeline.json')
sp=importlib.util.spec_from_file_location('sc','/home/user/film3d/'+a[0]); sc=importlib.util.module_from_spec(sp); sp.loader.exec_module(sc)
G.table.d={}
sh=sc.shots(T)
only=a[2].split(',') if len(a)>2 else None
def box(o):
    V=[]
    for c in [o]+list(o.children_recursive):
        if c.type in('MESH','CURVE') and not c.hide_render: V+=[c.matrix_world@Vector(v) for v in c.bound_box]
    if not V: return None
    return Vector([min(v[i] for v in V) for i in range(3)]),Vector([max(v[i] for v in V) for i in range(3)])
for i,s in enumerate(sh):
    n=getattr(s['f'],'shot',''); t1=sh[i+1]['t0'] if i+1<len(sh) else T.dur
    if only and n not in only: continue
    K.new_scene((64,36),1)
    try: an=s['f'](RT.State(),T)
    except Exception as e: print('[near]',a[0][:-3],n,'ERR',e); continue
    seen={}
    for u in (.05,.3,.6,.95):
        t=s['t0']+u*(t1-s['t0'])
        try: an(t,t-s['t0'],u)
        except Exception as e: print('[near]',n,'ERR',e); break
        bpy.context.view_layer.update()
        H=[]
        for j,r in enumerate(sorted((o for o in bpy.data.objects if o.type=='ARMATURE' and o.name.startswith('RIG')),key=lambda o:o.name)):
            for sd,x in(('L',1),('R',-1)):
                b=r.pose.bones['ORG-Finger_Middle1.'+sd]; H.append(('Z%s%s'%(j or '',sd),r.matrix_world@b.head,1))
        for o in bpy.data.objects:
            if o.name.startswith('b_hand.'): H.append(('B'+('L' if o.name[7]=='1' else 'R'),o.matrix_world@Vector((0,0,-.1)),1))
        for o in bpy.data.objects:
            if o.parent or o.type in('LIGHT','CAMERA','ARMATURE') or o.name.startswith(('burghi','GEO','WGT','CTL')): continue
            b=box(o)
            if not b: continue
            size=(b[1]-b[0]).length
            if size>1.7 or size<.03: continue
            for h,p,_ in H:
                q=Vector([max(b[0][k],min(b[1][k],p[k])) for k in range(3)])
                d=(q-p).length
                if d<.30: seen.setdefault((h,o.name),[]).append('%.2f@%.1f'%(d,t-s['t0']))
    print('[near]',a[0][:-3],n,'%.1f'%(t1-s['t0']),'|',' ; '.join(f'{h} {o} '+','.join(v) for (h,o),v in list(seen.items())[:9]),flush=True)
