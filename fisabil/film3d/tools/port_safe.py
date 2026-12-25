import bpy,sys,time
from mathutils import Vector
f,rig,out=sys.argv[-3:]
bpy.ops.wm.open_mainfile(filepath=f,use_scripts=False)
s=bpy.context.scene
for o in list(s.objects):
    if o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
r=bpy.data.objects[rig]
hb=[b for b in r.pose.bones if 'head' in b.name.lower() and b.name.lower().startswith(('org','def','str','head'))]
print("HEAD",[b.name for b in hb][:10])
h=Vector((0,0,r.matrix_world.translation.z+1.6)) if not hb else r.matrix_world@hb[0].tail
print("POS",h)
s.render.engine='CYCLES';s.cycles.samples=16;s.cycles.use_denoising=True;s.cycles.max_bounces=4
s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage=640,720,100;s.render.use_simplify=True;s.render.simplify_subdivision_render=1
c=bpy.data.objects.new('c',bpy.data.cameras.new('c'));s.collection.objects.link(c);s.camera=c;c.data.lens=45
c.location=h+Vector((.4,-1.7,.05));c.rotation_euler=(h-c.location).to_track_quat('-Z','Y').to_euler()
def L(p,e,col):
    l=bpy.data.objects.new('l',bpy.data.lights.new('l','AREA'));s.collection.objects.link(l);l.location=h+Vector(p);l.data.energy=e;l.data.size=1;l.data.color=col;l.rotation_euler=(h-l.location).to_track_quat('-Z','Y').to_euler()
L((-1.2,-1.5,.8),60,(1,.85,.7));L((1.5,.8,.8),90,(.3,.7,1));L((1.2,-1.5,-.2),12,(.5,.7,1))
w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.01,.03,.06,1)
s.view_settings.view_transform='AgX';s.render.use_sequencer=False;s.render.use_compositing=False;s.render.film_transparent=False
s.render.image_settings.file_format='PNG'
a=time.time();s.render.filepath=out;bpy.ops.render.render(write_still=True);print("T",time.time()-a)
