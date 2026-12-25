import sys; sys.path.insert(0,'/home/user/film3d')
import bpy,math,kit as K,sea2 as Q
def sh(n): bpy.context.scene.render.filepath='/tmp/film/M005/'+n; bpy.context.view_layer.update(); bpy.ops.render.render(write_still=True)
def setup(col):
    K.new_scene((960,540),12);K.world(col,1);K.Fog(60,100,(0,0,0),.3)
    K.light('AREA',(-4,-5,6),500,(1,.95,.9),3,(0,0,0));K.light('AREA',(5,-2,-1),260,(.3,.6,1),3,(0,0,0))
setup((.01,.05,.13));s=Q.shrimp();Q.shrimp_move(s,1.,1.);K.cam((-3.2,-4.2,1.),(.15,0,-.1),42);sh('t1.png')
setup((.005,.01,.05));c=Q.chicken_c();Q.chicken_swim(c,.5);K.cam((1.5,-6.5,1.2),(0,0,.2),45);sh('t2.png')
setup((.003,.01,.04))
j=Q.comb_jelly('cj');Q.rainbow(j[1],.3);j[0].location=(-2.4,0,.5);S=Q.siphon('sf');Q.siphon_pose(S,1.);S[0].location=(5,2,1.8);h=Q.hatchet();h[0].location=(.6,0,-.3);K.cam((0,-8,.5),(0,0,.4),42);sh('t3.png')
setup((.02,.06,.14));f=K.pbr('f',(.5,.38,.25),.9,bump=.3);K.prim('cube','f',f,None,loc=(0,0,-.1),scale=(20,20,.1),size=2)
for i,(c1,c2) in enumerate((((.9,.15,.45),(1,.5,.6)),((.35,.1,.8),(.7,.4,1)),((.95,.4,.05),(1,.75,.2)))):
    k=Q.cuke('c%d'%i,c1,c2);k[0].location=(-1.6+i*.9,0,0);Q.cuke_move(k,1,i)
l=Q.sea_lily('l',(1,.7,.05));l[0].location=(1.6,.3,0);Q.lily_move(l,1,0);b=Q.brittle('b',(1,.25,.05),(.9,.8,.7));b[0].location=(.9,-1.2,0);Q.brittle_move(b,1,0,.6)
K.cam((0,-6,1.8),(0,0,.6),42);sh('t4.png')
