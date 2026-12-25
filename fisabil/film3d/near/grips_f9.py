"""Film 9: every shot in which somebody holds a thing."""
import json,os,glob
T='/home/user/film3d/grips.json'
d=json.load(open(T)) if os.path.exists(T) else {}
def Z(side,obj,how,p=(0,0,0),**k): return dict(who="Z",side=side,obj=obj,how=how,p=p,**k)
def B(side,obj,how,p=(0,0,0),**k): return dict(who="B",side=side,obj=obj,how=how,p=p,**k)
X,Y,U,NX,NY=(1,0,0),(0,1,0),(0,0,1),(-1,0,0),(0,-1,0)
n=lambda k:os.path.basename(glob.glob('/home/user/film3d/f9%02d_*.py'%k)[0])[:-3]+"."
d.update({
n(2)+"s_life":[B(1,"mp","edge",p=(.49,0,.08),nrm=Y,inn=NX,w=.02),B(-1,"mp","edge",p=(-.49,0,.08),nrm=Y,inn=X,w=.02)],
n(2)+"s_egg":[B(-1,"pl","tray",p=(0,0,0),nrm=U)],
n(2)+"s_track":[Z(1,"flg","rod",p=(0,0,.12),r=.015,body=(.13,-.10,0))],
n(3)+"s_hands":[B(-1,"hat","edge",p=(0,.235,-.03),nrm=U,inn=NY,w=.05,t0=1.4)],
n(4)+"s_nopull":[Z(1,"mag","rod",p=(0,0,.97),axis=X,r=.049,body=(.40,-.06,0))],
n(4)+"s_redcard":[B(1,"cd","edge",p=(0,0,-.18),nrm=Y,inn=U,w=.02)],
n(5)+"s_try":[B(1,"bl","rod",p=(0,0,.10),axis=X,r=.022)],
n(6)+"s_strong":[B(-1,"pf","rod",p=(0,0,.05),axis=Y,r=.018)],
n(6)+"s_where":[B(1,"bl","rod",p=(0,0,-.275),r=.016,t1=.75,ease=.15)],
n(6)+"s_wet":[Z(1,"","rod",p=(-.55,-.52,1.034),axis=X,r=.034,world=True,body=(.12,-.16,0)),Z(-1,"","rod",p=(-.70,-.502,1.004),axis=X,r=.034,world=True)],
n(6)+"s_unclear":[Z(1,"nb","edge",p=(.198,0,-.06),nrm=Y,inn=NX,w=.026,body=(0,-.08,0)),Z(-1,"nb","edge",p=(-.198,0,-.06),nrm=Y,inn=X,w=.026)],
n(7)+"s_rest":[B(1,"ft","rod",p=(0,0,-.05),r=.012)],
n(8)+"s_news":[B(-1,"np","edge",p=(0,0,-.39),nrm=Y,inn=U,w=.01)],
n(8)+"s_hollow":[Z(1,"ln","rod",p=(0,0,.054),axis=X,r=.008,body=(.10,-.06,0))],
n(8)+"s_mirror":[B(1,"mr","rod",p=(0,.02,-.20),r=.020)],
n(10)+"s_flip":[B(1,"pn","rod",p=(0,-.004,.07),r=.022)],
n(10)+"s_cup":[B(-1,"cu","rod",p=(0,0,.12),r=.047)],
n(11)+"s_phones":[B(1,"bn","rod",p=(.07,0,0),r=.038)],
n(12)+"s_rain":[Z(1,"um","rod",p=(0,0,.12),r=.013)],
n(12)+"s_thickq":[B(1,"ca","edge",p=(-.50,0,-.04),nrm=Y,inn=U,w=.04)],
n(12)+"s_fourth":[Z(1,"pv","edge",p=(.47,0,.68),nrm=Y,inn=NX,w=.03,body=(0,-.14,0)),Z(-1,"pv","edge",p=(-.47,0,.68),nrm=Y,inn=X,w=.03)],
n(13)+"s_speed":[B(1,"gn","rod",p=(-.02,0,-.13),r=.030)],
n(13)+"s_mad":[B(-1,"sk#0","rod",p=(0,-.05,-.015),axis=(0,-.96,-.28),r=.013),B(1,"sk#1","rod",p=(0,-.05,-.015),axis=(0,-.96,-.28),r=.013)],
n(14)+"s_butter":[B(-1,"knf","rod",p=(-.18,0,0),axis=X,r=.037)],
n(14)+"s_notice":[B(1,"mg","rod",p=(0,0,.06),r=.033),B(-1,"flg","rod",p=(0,0,.30),r=.015)],
n(15)+"s_karen":[Z(1,"ln","rod",p=(0,0,.054),axis=X,r=.008)],
n(15)+"s_better":[B(1,"mc","rod",p=(.10,0,.023),axis=X,r=.026)],
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
