import bpy,sys
bpy.ops.wm.open_mainfile(filepath='/tmp/lab/dl/snow3/snow_v03.blend',use_scripts=False)
r=bpy.data.objects['RIG-Snow']
print("CB",[b.name for b in r.pose.bones if not b.name.startswith(('ORG','DEF','STR','MCH','P-','NLA','TAN','H-','ACT','IK-M','CTR-','DSP'))][:260])
print("OB",[(o.name,o.type,len(o.data.vertices) if o.type=='MESH' else 0) for o in bpy.data.objects if o.type!='ARMATURE' and not o.name.startswith('WGT')])
for b in r.pose.bones:
    for c in b.constraints:
        if c.type=='ACTION' and c.action and any(k in c.action.name for k in('Jaw','EyebrowsUp','Eyelid_Upper_Close')): print("AC",b.name,c.action.name,c.subtarget,c.transform_channel,c.min,c.max);break
