"""Film 6: every shot in which somebody holds a thing."""
import json,os,glob
T='/home/user/film3d/grips.json'
d=json.load(open(T)) if os.path.exists(T) else {}
def Z(side,obj,how,p=(0,0,0),**k): return dict(who="Z",side=side,obj=obj,how=how,p=p,**k)
def B(side,obj,how,p=(0,0,0),**k): return dict(who="B",side=side,obj=obj,how=how,p=p,**k)
X,Y,U,NX=(1,0,0),(0,1,0),(0,0,1),(-1,0,0)
n=lambda k:os.path.basename(glob.glob('/home/user/film3d/f6%02d_*.py'%k)[0])[:-3]+"."
ride=[Z(1,"cb","rod",p=(.62,-.17,0),axis=Y,r=.026),Z(-1,"cb","rod",p=(.62,.17,0),axis=Y,r=.026),B(1,"cb","rod",p=(-.62,.17,0),axis=Y,r=.026),B(-1,"cb","rod",p=(-.62,-.17,0),axis=Y,r=.026)]
d.update({
n(1)+"s_read":[B(1,"","edge",p=(.36,-.46,.98),nrm=Y,inn=U,w=.02,world=True),B(-1,"","edge",p=(-.36,-.46,1.00),nrm=Y,inn=U,w=.02,world=True)],
n(1)+"s_faster":[B(1,"bat","edge",p=(.47,0,.03),nrm=U,inn=NX,w=.06),B(-1,"bat","edge",p=(-.47,0,.03),nrm=U,inn=X,w=.06)],
n(1)+"s_ash":[Z(1,"cp#1","edge",p=(0,-.31,-.005),nrm=U,inn=Y,rot=(None,None,3.34))],
n(2)+"s_egg":[B(-1,"pan","rod",p=(0,.50,.066),axis=Y,r=.030)],
n(2)+"s_worst":[B(1,"pl#-1","edge",p=(-.27,0,.02),nrm=Y,inn=X,w=.10)],
n(3)+"s_first":[B(1,"hm","rod",p=(0,0,-.10),r=.022)],
n(3)+"s_eyes":[B(1,"mg","rod",p=(0,0,-.36),r=.022)],
n(4)+"s_ask":[B(1,"bx","side",p=(.115,0,-.02),nrm=X,w=.12),B(-1,"bx","side",p=(-.115,0,-.02),nrm=NX,w=.12)],
n(4)+"s_dead":[B(1,"cp#1","edge",p=(.235,-.02,.03),nrm=X,inn=U,w=.03),B(-1,"cp#1","edge",p=(-.235,-.02,.03),nrm=X,inn=U,w=.03)],
n(4)+"s_lamp":[B(1,"lb#0","rod",p=(0,0,-.040),r=.044),B(-1,"lb#1","rod",p=(0,0,-.040),r=.044)],
n(5)+"s_ear":[B(1,"hr","rod",p=(0,0,.28),r=.050)],
n(5)+"s_phone":[B(1,"ph","edge",p=(0,0,-.27),nrm=Y,inn=U,w=.04)],
n(5)+"s_riddle":[Z(1,"","rod",p=(.15,-.20,1.20),r=.026,world=True,body=(.24,-.02,0))],
n(6)+"s_push":ride,n(6)+"s_fly":ride,n(6)+"s_stop":ride,
n(6)+"s_spin":[Z(1,"cmp","tray",p=(0,.02,0),nrm=U)],
n(6)+"s_down":[B(1,"lm","rod",p=(0,0,.21),axis=X,r=.012,off=(.12,-.06,-.12))],
n(7)+"s_go":[B(1,"fg","rod",p=(0,0,-.03),r=.016),B(-1,"clk","edge",p=(0,0,-.24),nrm=Y,inn=U,w=.11)],
n(8)+"s_sun":[Z(1,"hn","rod",p=(0,0,.28),r=.022)],
n(8)+"s_hare":[B(-1,"mc","rod",p=(0,0,-.06),r=.022)],
n(8)+"s_second":[B(1,"bn","side",p=(.205,-.08,0),nrm=X,w=.15),B(-1,"bn","side",p=(-.205,-.08,0),nrm=NX,w=.15)],
n(8)+"s_tape":[B(1,"cs","side",p=(.17,0,0),nrm=X,w=.12,rot=(None,0,None)),B(-1,"cs","side",p=(-.15,0,-.08),nrm=(-1,0,-.5),w=.12)],
n(9)+"s_why":[B(-1,"sh","rod",p=(0,.04,0),axis=X,r=.020)],
n(9)+"s_hair":[B(1,"cm","rod",p=(.17,0,.07),axis=X,r=.028)],
n(9)+"s_bless":[B(1,"cp#1","edge",p=(.235,0,.03),nrm=X,inn=U,w=.03)],
n(10)+"s_where":[B(1,"cp#1","edge",p=(.235,0,.03),nrm=X,inn=U,w=.03),B(-1,"st","side",p=(-.95,0,.2),nrm=(-1,0,.1),w=.22,t0=.30,t1=.95,ease=.2)],
n(10)+"s_held":[B(1,"fm","edge",p=(0,0,-.03),nrm=Y,inn=U,w=.11)],
n(11)+"s_palette":[B(-1,"pl#-1","edge",p=(-.08,.165,0),nrm=U,inn=(0,-1,0),w=.024),B(1,"br","rod",p=(0,0,-.05),r=.016)],
n(12)+"s_plinth":[B(1,"to","rod",p=(0,0,-.08),r=.040,t1=.52,ease=.1),B(-1,"to","rod",p=(0,0,-.08),r=.040,t0=.76,t1=1.14,ease=.1),B(1,"to","rod",p=(0,0,-.08),r=.040,t0=1.38,ease=.1)],
n(13)+"s_museum":[B(-1,"ds","rod",p=(0,0,.02),r=.016)],
n(13)+"s_who":[B(-1,"to","rod",p=(0,0,-.02),r=.046)],
n(13)+"s_candle":[B(-1,"cn","rod",p=(0,0,.04),r=.031)],
n(13)+"s_million":[Z(1,"cn","rod",p=(0,0,.05),r=.031)],
n(13)+"s_crime":[B(1,"mg","rod",p=(0,0,-.32),r=.022)],
n(14)+"s_orrery":[B(1,"gr","rod",p=(0,-.09,.14),axis=Y,r=.016)],
n(14)+"s_pieces":[Z(1,"br","rod",p=(0,0,1.02),r=.022,body=(.22,-.1,0)),Z(-1,"br","rod",p=(0,0,1.42),r=.022)],
n(15)+"s_rings":[B(1,"mg","rod",p=(0,0,-.32),r=.022)],
n(15)+"s_you":[Z(1,"cn","rod",p=(0,0,.05),r=.031)],
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
