import sys,os,time,math
sys.path.insert(0,'/home/user/film3d')
import bpy,kit as K
which=sys.argv[-1]
s=K.new_scene((960,540),12)
t0=time.time()
if which=='sub':
    K.world((.03,.16,.28),1);K.Fog(6,30,(.02,.16,.3));sub=K.submarine();K.head_beams(sub)
    K.light("AREA",(2,-2,8),1500,(.6,.85,1),5,(0,0,0));K.light("AREA",(-5,-6,1),250,(.4,.8,1),3,(0,0,0))
    sub.rotation_euler=(0,0,-.6);K.cam((.6,-8,.6),(0,0,0),40)
elif which=='ang':
    K.world((.002,.008,.018),1);K.Fog(8,20,(.001,.006,.015));a=K.anglerfish();a['jaw'].rotation_euler=(0,-.1,0)
    K.light("AREA",(2,-2,4),120,(.2,.4,1),3,(0,0,0));K.cam((-4.2,-4.6,.5),(-.45,0,.2),42)
elif which=='prey':
    K.world((.02,.08,.14),1);K.small_fish();K.light("AREA",(2,-3,3),200,(1,1,1),2,(0,0,0));K.cam((1.4,-4,.6),(-.1,0,0),42)
elif which=='snow':
    K.world((.02,.03,.04),1);r=K.presenter();print("CTRL",[b.name for b in r.pose.bones if b.name.startswith(('FK-Head','FK-Neck','FK-Upper','Jaw','FK-Spine','FK-Chest','EYE','Eye','CTR','TGT','IK-MSTR','MSTR-Eye','FK-Fore','MSTR-Wrist'))])
    print("PROPS",[(b.name,k,b[k]) for b in r.pose.bones for k in b.keys() if isinstance(b[k],(int,float))][:40])
    K.face(r,1,1,.6);K.light("AREA",(-1,-2,2.3),60,(1,.8,.6),1,(0,0,1.7));K.light("AREA",(1.5,.6,2.2),60,(.3,.8,1),1,(0,0,1.7));K.cam((.25,-1.5,1.7),(0,0,1.66),50)
s.render.filepath='/tmp/tools/l_%s.png'%which
bpy.ops.render.render(write_still=True);print("DONE",which,time.time()-t0)
