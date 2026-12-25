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
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
