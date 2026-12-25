"""Film 10: every shot in which somebody holds a thing."""
import json,os,glob
T='/home/user/film3d/grips.json'
d=json.load(open(T)) if os.path.exists(T) else {}
def Z(side,obj,how,p=(0,0,0),**k): return dict(who="Z",side=side,obj=obj,how=how,p=p,**k)
def B(side,obj,how,p=(0,0,0),**k): return dict(who="B",side=side,obj=obj,how=how,p=p,**k)
X,Y,U,NX,D=(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,0,-1)
n=lambda k:os.path.basename(glob.glob('/home/user/film3d/f10%02d_*.py'%k)[0])[:-3]+"."
def dur(film,i):
    L=json.load(open('/tmp/film/Q%02d/final/timeline.json'%film))["lines"][i]["words"]
    return L[-1]["t1"]-L[0]["t0"]+.3
two=lambda o,x,y=0,z=0,w=.02:[B(1,o,"edge",p=(x,y,z),nrm=Y,inn=NX,w=w),B(-1,o,"edge",p=(-x,y,z),nrm=Y,inn=X,w=w)]
d.update({
n(1)+"s_back":[Z(1,"ck","edge",p=(0,0,-.108),nrm=Y,inn=U,w=.03,off=(0,.10,-.04))],
n(2)+"s_mop":[B(1,"mop","rod",p=(0,0,.80),r=.018),B(-1,"mop","rod",p=(0,0,1.10),r=.018)],
n(2)+"s_bucket":[B(1,"bk","side",p=(.25,0,.24),nrm=X,w=.12,t1=.72*dur(2,6)),B(-1,"bk","side",p=(-.25,0,.24),nrm=NX,w=.12,t1=.72*dur(2,6))],
n(3)+"s_count":[B(1,"try","edge",p=(0,-.285,0),nrm=U,inn=Y,w=.02)],
n(3)+"s_move":[B(-1,"pn","rod",p=(.012,0,.07),r=.012)],
n(4)+"s_egg":[B(1,"ec","rod",p=(0,0,.05),r=.017)],
n(4)+"s_left":[Z(1,"br","rod",p=(.004,0,.42),r=.015,rot=(None,None,.6))],
n(4)+"s_sofa":[B(1,"bil","rod",p=(.09,0,.01),axis=X,r=.035),B(-1,"bil","rod",p=(-.09,0,.01),axis=X,r=.035)],
n(4)+"s_summer":[Z(1,"fn","edge",p=(0,0,.02),nrm=Y,inn=U,w=.014)],
n(5)+"s_rival":[B(-1,"sg#0","rod",p=(0,-.20,0),axis=Y,r=.058),B(1,"sg#1","rod",p=(0,-.20,0),axis=Y,r=.058)],
n(5)+"s_city":[B(-1,"tr","rod",p=(0,0,0),r=.020)],
n(6)+"s_key":[B(1,"rg","rod",p=(.30,0,0),r=.014),B(-1,"rg","rod",p=(-.30,0,0),r=.014)],
n(7)+"s_shut":[B(-1,"rg","rod",p=(0,.17,0),axis=X,r=.012)],
n(7)+"s_please":[B(1,"pd","rod",p=(0,0,-.05),r=.016)],
n(7)+"s_bad":two("bk",.215,-.025,0,.03),
n(8)+"s_bar":[B(-1,"gls","rod",p=(0,0,.30),r=.075)],
n(8)+"s_tub":[B(1,"rl","edge",p=(.034,0,-.05),nrm=Y,inn=NX,w=.02)],
n(9)+"s_where":[B(-1,"mg","rod",p=(0,0,-.08),r=.032)],
n(9)+"s_all":[B(1,"fg","rod",p=(0,0,-.03),r=.014)],
n(10)+"s_when":[B(1,"ky","rod",p=(0,0,.115),axis=X,r=.010)],
n(10)+"s_book":[B(-1,"pn","rod",p=(.010,0,.06),r=.014)],
n(11)+"s_lamps":[B(1,"cph","edge",p=(.235,0,.03),nrm=U,inn=NX,w=.04),B(-1,"cph","edge",p=(-.235,0,.03),nrm=U,inn=X,w=.04)],
n(11)+"s_tub":[B(-1,"tw","edge",p=(0,0,.95),nrm=X,inn=D,w=.08)],
n(11)+"s_secret":[B(1,"pb","tray",p=(0,0,0),nrm=U,t1=.55)],
n(12)+"s_quick":[B(1,"bel","tray",p=(0,0,0),nrm=U)],
n(12)+"s_tray":[B(1,"pl","tray",p=(0,0,-.024),nrm=U)],
n(13)+"s_fence":[B(1,"tr","tray",p=(0,0,-.01),nrm=U)],
n(13)+"s_answer":[B(1,"bx","side",p=(.30,0,.15),nrm=X,w=.12),B(-1,"bx","side",p=(-.30,0,.15),nrm=NX,w=.12)],
n(14)+"s_last":[B(1,"tp","rod",p=(-.33,0,.15),r=.022)],
n(14)+"s_sign":[B(1,"hm","rod",p=(0,0,0),r=.022)],
n(14)+"s_cut":[B(1,"sh#1","rod",p=(-.64,0,.23),axis=(-.89,0,.46),r=.035),B(-1,"sh#0","rod",p=(-.64,0,-.23),axis=(-.89,0,-.46),r=.035)],
n(15)+"s_fish":[Z(1,"ln","rod",p=(0,0,.02),axis=X,r=.010)],
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
