import json,os
T='/home/user/film3d/grips.json'
d=json.load(open(T)) if os.path.exists(T) else {}
def Z(side,obj,how,p=(0,0,0),**k): return dict(who="Z",side=side,obj=obj,how=how,p=p,**k)
def B(side,obj,how,p=(0,0,0),**k): return dict(who="B",side=side,obj=obj,how=how,p=p,**k)
def L(side,W,**k): return dict(side=side,**k)
Y=(0,1,0)
d.update({
"f401_eye.s_summons":[Z(1,"scr","rod",p=(.22,-.02,.40),axis=(1,0,0),r=.045),Z(-1,"scr","rod",p=(-.22,-.02,.40),axis=(1,0,0),r=.045)],
"f402_crowd.s_toys":[B(-1,"rex","side",p=(0,.45,-.1),nrm=(0,1,0),w=.09),B(1,"sg","side",p=(0,.5,1.2),nrm=(0,0,1),w=.09)],
"f403_accused.s_tissue":[B(1,"hk","edge",p=(-.06,0,.05),nrm=Y,inn=(.8,0,-.6),w=.05)],
"f403_accused.s_law":[B(1,"bk","edge",p=(-.36,.07,-.10),nrm=Y,inn=(1,0,0),w=.06,t1=1.15,ease=.15),B(-1,"bk","edge",p=(.36,.07,-.10),nrm=Y,inn=(-1,0,0),w=.06,t1=1.15,ease=.15),
    B(1,"bk","edge",p=(.36,.07,.10),nrm=Y,inn=(-1,0,0),w=.06,t0=2.2,ease=.2),B(-1,"bk","edge",p=(-.36,.07,.10),nrm=Y,inn=(1,0,0),w=.06,t0=2.2,ease=.2)],
"f404_charge.s_howmuch":[B(-1,"pad","edge",p=(-.12,0,-.08),nrm=Y,inn=(1,0,0),w=.03),B(1,"pen","rod",p=(0,0,.13),r=.016)],
"f405_object.s_fan":[B(1,"fan","rod",p=(0,0,-.20),r=.02)],
"f405_object.s_win":[B(1,"cup","rod",p=(.245,0,.15),r=.016,off=(0,-.05,-.18),rot=(None,None,.1)),B(-1,"cup","rod",p=(-.245,0,.15),r=.016)],
"f406_line.s_taste":[B(-1,"spo","rod",p=(0,.01,-.18),r=.013)],
"f407_fish.s_mic":[B(1,"mic","rod",p=(0,0,-.18),r=.022,off=(.14,-.14,-.04))],
"f407_fish.s_diary":[B(1,"dry","edge",p=(.42,0,-.08),nrm=Y,inn=(-1,0,0),w=.05),B(-1,"dry","edge",p=(0,0,-.08),nrm=Y,inn=(1,0,0),w=.05)],
"f407_fish.s_glass":[B(1,"gg","side",p=(1,0,-.2),nrm=(1,0,-.2),w=.12),B(-1,"gg","side",p=(-1,0,-.2),nrm=(-1,0,-.2),w=.12)],
"f407_fish.s_umbrella":[B(1,"umb","rod",p=(0,0,-.55),r=.014,off=(.16,-.12,0),rot=(None,None,0))],
"f410_dust.s_bag":[B(1,"bag","edge",p=(.19,0,-.12),nrm=Y,inn=(-1,0,0),w=.02),B(-1,"bag","edge",p=(-.19,0,-.12),nrm=Y,inn=(1,0,0),w=.02)],
"f410_dust.s_closer":[Z(-1,"bag","edge",p=(-.19,0,-.16),nrm=Y,inn=(1,0,0),body=(.25,-.26,0)),Z(1,"lens","rod",p=(.145,0,-.265),axis=(-.48,0,.88),r=.020)],
"f410_dust.s_duster":[B(1,"dst","rod",p=(0,0,-.28),r=.018)],
"f401_eye.s_screw":[B(1,"screw","side",p=(.085,0,0),nrm=(1,0,0),w=.05,t0=.7,ease=.25),B(-1,"screw","side",p=(-.085,0,0),nrm=(-1,0,0),w=.05,t0=.7,ease=.25)],
"f409_hit.s_candle":[B(1,"bwig","edge",p=(.20,0,.05),nrm=Y,inn=(-1,0,0),w=.08,t0=.75)],
"f411_gone.s_dig":[B(1,"shv","rod",p=(0,0,-.08),r=.022),B(-1,"shv","rod",p=(0,0,.17),r=.022)],
"f411_gone.s_spoon":[Z(1,"spo","rod",p=(0,.01,-.20),r=.013)],
"f412_luck.s_throw":[Z(1,"dart","rod",p=(0,0,.18),r=.018,t1=2.84,ease=.2,off=(0,-.08,0))],
"f412_luck.s_candy":[B(1,"cnd","rod",p=(0,0,-.20),r=.022,rot=(None,None,0))],
"f413_verdict.s_calm":[B(1,"ext","side",p=(.10,0,-.02),nrm=(1,0,0),w=.14),B(-1,"ext","side",p=(-.10,0,-.06),nrm=(-1,0,0),w=.14)],
"f414_heir.s_eggs":[Z(1,"plt","edge",p=(.21,0,.03),nrm=(0,0,1),inn=(-1,0,0),rot=(None,None,0)),Z(-1,"plt","edge",p=(-.21,0,.03),nrm=(0,0,1),inn=(1,0,0))],
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
