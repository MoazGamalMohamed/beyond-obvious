"""Film 7: every shot in which somebody holds a thing (scenes 1-3; the rest is added below as it is checked)."""
import json,os
T='/home/user/film3d/grips.json'
d=json.load(open(T)) if os.path.exists(T) else {}
def Z(side,obj,how,p=(0,0,0),**k): return dict(who="Z",side=side,obj=obj,how=how,p=p,**k)
def B(side,obj,how,p=(0,0,0),**k): return dict(who="B",side=side,obj=obj,how=how,p=p,**k)
X,Y,U=(1,0,0),(0,1,0),(0,0,1)
import glob
n=lambda k:os.path.basename(glob.glob('/home/user/film3d/f7%02d_*.py'%k)[0])[:-3]
d.update({
n(1)+".s_age":[Z(1,"mag","rod",p=(0,0,-.27),r=.02)],
n(2)+".s_what":[B(1,"bin","side",p=(.155,-.04,0),nrm=X,w=.11),B(-1,"bin","side",p=(-.155,-.04,0),nrm=(-1,0,0),w=.11)],
n(2)+".s_polite":[B(1,"pot","rod",p=(-.200,0,.11),r=.016)],
n(3)+".s_two":[B(1,"spn","rod",p=(0,0,-.08),r=.011)],
n(3)+".s_rain":[Z(-1,"um","rod",p=(0,0,-.50),r=.012,t1=1.6)],
n(3)+".s_thin":[B(1,"po","rod",p=(.40,0,-.03),axis=X,r=.016),B(-1,"po","rod",p=(-.40,0,-.03),axis=X,r=.016)],
n(4)+".s_read":[Z(1,"mag","rod",p=(0,0,-.29),r=.02)],
n(4)+".s_hurt":[B(1,"di","rod",p=(-.045,0,0),axis=X,r=.05)],
n(4)+".s_film":[B(1,"bk","tray",p=(0,0,-.16),nrm=U)],
n(5)+".s_same":[B(1,"ck#0","rod",p=(0,0,-.04),r=.028),B(-1,"ck#1","rod",p=(0,0,-.04),r=.028)],
n(7)+".s_medal":[B(1,"md","edge",p=(0,0,.25),nrm=Y,inn=(0,0,-1),w=.02,t1=.7)],
n(7)+".s_note":[B(1,"vio#-1","rod",p=(0,2.6,.10),axis=Y,r=.030),B(-1,"bw","rod",p=(-1.95,0,-.02),axis=X,r=.020)],
n(9)+".s_spice":[B(-1,"sk#0","rod",p=(0,0,-.02),r=.07),B(1,"sk#1","rod",p=(0,0,-.02),r=.07)],
n(9)+".s_soil":[B(1,"pl","tray",p=(0,0,0),nrm=U)],
n(10)+".s_sofa":[B(-1,"mag","rod",p=(0,0,-.25),r=.02)],
n(11)+".s_date":[B(1,"tf","edge",p=(-1.42,-.50,0),nrm=U,inn=X,w=.10,t0=.45,body=(.26,.10,0)),B(-1,"tf","edge",p=(-1.42,-.86,0),nrm=U,inn=X,w=.10,t0=.45)],
n(12)+".s_cut":[B(1,"ck","edge",p=(0,0,-.19),nrm=Y,inn=U,w=.07)],
n(14)+".s_drawer":[B(-1,"dr","rod",p=(-.72,-.17,.48),axis=X,r=.03),B(1,"dr","rod",p=(-.50,-.17,.48),axis=X,r=.03)],
n(14)+".s_bigger":[B(1,"sto","side",p=(.17,0,0),nrm=X,w=.12),B(-1,"sto","side",p=(-.17,0,0),nrm=(-1,0,0),w=.12)],
n(14)+".s_tuesday":[B(-1,"dr","rod",p=(0,0,.10),r=.072)],
n(14)+".s_today":[B(-1,"ph","edge",p=(0,0,-.13),nrm=Y,inn=U,w=.02)],
n(12)+".s_axe":[B(-1,"ax","rod",p=(0,0,-.36),r=.028)],
n(14)+".s_dark":[dict(who="Z",side=1,obj="ln",how="rod",p=[0,0,-.05],r=.03,t0=2.0)],
n(15)+".s_leaf":[B(1,"pn","rod",p=(0,0,.10),r=.018),B(-1,"fo","edge",p=(-.06,.01,-.215),nrm=Y,inn=U,w=.03)],
n(15)+".s_family":[B(1,"ph","edge",p=(0,0,-.195),nrm=Y,inn=U,w=.03)],
n(15)+".s_map":[B(1,"","edge",p=(.865,-.76,.80),nrm=Y,inn=(-1,0,0),w=.02,world=True,t0=.5),B(-1,"","edge",p=(-.865,-.76,.80),nrm=Y,inn=X,w=.02,world=True,t0=.5)],
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
