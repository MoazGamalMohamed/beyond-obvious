"""Film 8: every shot in which somebody holds a thing (octopus arms are posed by the scenes themselves)."""
import json,os,glob
T='/home/user/film3d/grips.json'
d=json.load(open(T)) if os.path.exists(T) else {}
def Z(side,obj,how,p=(0,0,0),**k): return dict(who="Z",side=side,obj=obj,how=how,p=p,**k)
def B(side,obj,how,p=(0,0,0),**k): return dict(who="B",side=side,obj=obj,how=how,p=p,**k)
X,Y,U,NX=(1,0,0),(0,1,0),(0,0,1),(-1,0,0)
n=lambda k:os.path.basename(glob.glob('/home/user/film3d/f8%02d_*.py'%k)[0])[:-3]+"."
L=lambda k:json.load(open('/tmp/film/O%02d/final/timeline.json'%k))["lines"]
d.update({
n(1)+"s_silent":[Z(1,"nb","edge",p=(.108,-.04,0),nrm=U,inn=NX,w=.02),Z(-1,"nb","edge",p=(-.108,-.04,0),nrm=U,inn=X,w=.02)],
n(1)+"s_cuffs":[B(1,"rg","rod",p=(0,0,.13),axis=X,r=.014)],
n(4)+"s_bet":[B(1,"bel","rod",p=(0,0,.19),r=.018)],
n(5)+"s_forget":[B(-1,"can#0","rod",p=(.178,0,.105),r=.014),B(1,"can#1","rod",p=(.178,0,.105),r=.014)],
n(6)+"s_sound":[B(1,"hn","rod",p=(0,0,.16),r=.038)],
n(6)+"s_band":[B(-1,"stk#0","rod",p=(0,0,.05),r=.014),B(1,"stk#1","rod",p=(0,0,.05),r=.014,t1=.68*(L(6)[5]["t0"]-L(6)[4]["t0"]))],
n(6)+"s_copper":[Z(1,"coi","edge",p=(0,.056,0),nrm=U,inn=(0,-1,0),w=.014,rot=(1.5708,0,0),body=(.27,-.10,0),t1=L(6)[5]["words"][-1]["t0"]-L(6)[5]["t0"]-.66,ease=.12)],
n(6)+"s_rest":[B(1,"brm","rod",p=(0,0,.98),r=.018),B(-1,"brm","rod",p=(0,0,.70),r=.018)],
n(7)+"s_caught":[Z(1,"tch","rod",p=(0,0,-.10),r=.035)],
n(8)+"s_mirror":[B(-1,"mir","rod",p=(0,0,-.42),r=.032)],
n(8)+"s_twins":[B(1,"mgg","rod",p=(0,0,-.29),r=.020)],
n(8)+"s_quick":[Z(1,"plt","tray",p=(.06,.10,0),nrm=U,body=(.02,-.12,0)),Z(-1,"cll","rod",p=(0,0,.255),axis=X,r=.028)],
n(8)+"s_friend":[B(1,"cus","side",p=(.13,.115,.05),nrm=(.66,.75,0),w=.10),B(-1,"cus","side",p=(-.13,-.115,.05),nrm=(-.66,-.75,0),w=.10)],
n(9)+"s_blink":[Z(1,"stw","edge",p=(0,0,-.095),nrm=Y,inn=U,w=.04)],
n(9)+"s_how":[B(1,"fan","rod",p=(0,-.015,.03),axis=Y,r=.030,t1=.60*(L(9)[10]["t0"]-L(9)[9]["t0"]))],
n(10)+"s_seats":[B(-1,"crn","rod",p=(0,0,.07),r=.062)],
n(10)+"s_bet":[B(-1,"crn","rod",p=(0,0,.07),r=.062)],
n(13)+"s_hush":[Z(1,"lan","rod",p=(0,0,.245),axis=X,r=.008)],
n(14)+"s_eat":[B(1,"cd#0","rod",p=(0,0,0),axis=X,r=.040),B(-1,"cd#-1","edge",p=(0,-.062,0),nrm=U,inn=Y,w=.025)],
n(15)+"s_keys":[B(1,"ky","rod",p=(0,0,.055),axis=X,r=.014)],
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
