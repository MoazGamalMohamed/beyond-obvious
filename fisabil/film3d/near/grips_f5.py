"""Film 5: every shot in which somebody holds a thing."""
import json,os
T='/home/user/film3d/grips.json'
d=json.load(open(T)) if os.path.exists(T) else {}
def Z(side,obj,how,p=(0,0,0),**k): return dict(who="Z",side=side,obj=obj,how=how,p=p,**k)
def B(side,obj,how,p=(0,0,0),**k): return dict(who="B",side=side,obj=obj,how=how,p=p,**k)
X,Y,U=(1,0,0),(0,1,0),(0,0,1)
d.update({
"f501_june.s_june":[Z(1,"shv","rod",p=(0,0,.35),r=.018,off=(0,.22,0)),Z(-1,"shv","rod",p=(0,0,.78),r=.018)],
"f501_june.s_go":[Z(1,"lan","rod",p=(0,0,.39),axis=X,r=.010)],
"f501_june.s_calendar":[B(1,"cal","edge",p=(-.21,.02,-.10),nrm=Y,inn=X,w=.05)],
"f502_colours.s_red":[B(1,"cne","rod",p=(0,0,-.24),r=.045,rot=(None,None,0))],
"f502_colours.s_lick":[B(1,"cne","rod",p=(0,0,-.26),r=.045)],
"f503_spots.s_veil":[Z(1,"cl","side",p=(0,0,-1),nrm=(0,.3,-1),w=.14)],
"f503_spots.s_blow":[B(1,"bp#1","rod",p=(-1.20,0,0),axis=X,r=.028),B(-1,"bp#0","rod",p=(-1.20,0,0),axis=X,r=.028)],
"f503_spots.s_no":[Z(-1,"lid","edge",p=(.24,-.25,.01),nrm=U,inn=(-.7,.7,0),w=.04,body=(-.27,.02,0)),Z(1,"lid","edge",p=(.30,.18,.01),nrm=U,inn=(-.85,-.5,0),w=.04)],
"f504_door.s_small":[B(1,"tap","edge",p=(-.035,0,1.0),nrm=Y,inn=X,w=.02,t0=.5,ease=.3)],
"f505_contest.s_remote":[B(1,"rc","edge",p=(0,-.10,0),nrm=X,inn=Y,w=.07)],
"f505_contest.s_plug":[B(1,"plg","rod",p=(0,-.03,0),axis=Y,r=.05)],
"f505_contest.s_chin":[B(1,"can","rod",p=(0,0,.045),r=.024),B(-1,"can","rod",p=(0,0,.115),r=.024)],
"f505_contest.s_true":[Z(1,"can","rod",p=(0,0,.11),r=.024)],
"f506_asleep.s_cup":[B(1,"cup","edge",p=(-.10,-.47,.03),nrm=U,inn=(.2,1,0),w=.03),B(-1,"cup","edge",p=(-.47,.05,.03),nrm=U,inn=X,w=.03)],
"f507_cannons.s_pirate":[B(1,"sg","rod",p=(0,-.10,0),axis=Y,r=.046)],
"f507_cannons.s_gift":[B(1,"gf","side",p=(.17,0,-.02),nrm=X,w=.20),B(-1,"gf","side",p=(-.17,0,-.02),nrm=(-1,0,0),w=.20)],
"f507_cannons.s_ear":[B(1,"hn","rod",p=(0,0,.28),r=.062)],
"f508_tenth.s_head":[B(-1,"hat","edge",p=(.20,.33,.012),nrm=U,inn=(-.5,-1,0),w=.03,t0=.62,ease=.2)],
"f508_tenth.s_cry":[B(1,"sc","rod",p=(0,0,.06),r=.045)],
"f509_dark.s_match":[Z(1,"mt","rod",p=(0,0,.0),r=.006)],
"f509_dark.s_pier":[B(-1,"hat","edge",p=(.05,-.36,.014),nrm=U,inn=Y,w=.03,t0=.7,ease=.3)],
"f510_monster.s_down":[B(1,"umb","rod",p=(0,0,-.80),r=.018,rot=(None,None,0))],
"f510_monster.s_hair":[B(1,"cm","rod",p=(-.30,0,0),axis=X,r=.016)],
"f511_world.s_umbrella":[B(1,"bl","edge",p=(-.09,0,-.08),nrm=Y,inn=X,w=.02)],
"f511_world.s_spy":[B(1,"sg","rod",p=(0,-.14,0),axis=Y,r=.05)],
"f511_world.s_tower":[B(1,"umb","rod",p=(0,0,-.55),r=.014),B(-1,"umb","rod",p=(0,0,-.40),r=.014)],
"f511_world.s_desk":[B(1,"st","rod",p=(0,0,.15),r=.035)],
"f512_horse.s_feed":[Z(1,"hay","rod",p=(0,0,-.09),r=.024,body=(.22,-.10,0))],
"f513_ice.s_letter":[B(1,"lt","edge",p=(-.10,0,-.13),nrm=Y,inn=(.3,0,1),w=.02,off=(.10,0,-.20))],
"f513_ice.s_mic":[B(1,"mc","rod",p=(0,0,-.20),r=.022)],
"f514_monster.s_tilt":[B(1,"bk","edge",p=(0,0,-.36),nrm=Y,inn=U,w=.07),B(-1,"bk","edge",p=(-.27,0,-.05),nrm=Y,inn=X,w=.07)],
"f514_monster.s_pot":[Z(1,"tp","rod",p=(.250,0,.14),r=.017),Z(-1,"cu","edge",p=(-.064,0,.075),nrm=X,inn=(0,0,-1),w=.01)],
"f514_monster.s_horror":[B(1,"tp","side",p=(.155,0,.08),nrm=X,w=.16),B(-1,"tp","side",p=(-.155,.05,.08),nrm=(-1,.3,0),w=.16)],
"f515_summer.s_shout":[B(1,"mg","rod",p=(0,-.20,-.18),axis=Y,r=.016)],
"f515_summer.s_late":[B(1,"wt","edge",p=(0,0,-.20),nrm=Y,inn=U,w=.06),B(-1,"cne","rod",p=(0,0,-.24),r=.045)],
"f515_summer.s_wire":[Z(1,"wgr","rod",p=(0,0,0),r=.019)],
"f515_summer.s_you":[Z(1,"ql","rod",p=(.006,0,.05),r=.008,body=(0,-.12,0))],
})
json.dump(d,open(T,'w'),ensure_ascii=False,indent=1)
