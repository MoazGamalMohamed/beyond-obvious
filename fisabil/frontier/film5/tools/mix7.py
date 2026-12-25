"""mix7.py (film 5, first sound):  RR=/tmp/w/r7 FF=/tmp/w/s5 python mix7.py
The idea of this sound track: everything the child sees is mute or far away and dull, until the wall falls. From there on every picture has its true sound, clear and close."""
from snd import *
def dull(a,b,g=.10): pad(a,b-a,[55,82.4],g,.5,.5)           # what is left when nothing is heard: a low hum
def rainfx(a,b,g=.16):
    d=b-a;q=ar(d);e=np.minimum(1,q/.5)*np.minimum(1,(d-q)/.5)
    for p in(-.6,.6): put(a,bp(nz(d),700,3800)*e,g*.5,p,.2);put(a,lp(nz(d),500)*e,g*.7,p,.2)
    for _ in range(int(d*26)): plink(a+R.random()*(d-.1),.028*R.uniform(.4,1),R.uniform(700,1700),R.uniform(-.8,.8))
def drumhit(t,g=.8,f=58): q=ar(1.8);put(t,(np.sin(2*np.pi*np.cumsum(f*(1+.7*np.exp(-q/.06)))/S)*env(q,.003,.42)+.4*np.sin(2*np.pi*f*1.59*q)*env(q,.003,.20)+lp(nz(1.8),700)*env(q,.002,.03)*.8)*.8,g,0,.5)
def bird(t,g=.05,pan=0,f=2300):
    for k in range(int(R.integers(2,5))): d=.09+.05*R.random();q=ar(d);h=2*np.pi*np.cumsum(f*(1+.18*np.sin(np.pi*q/d)*(1 if k%2 else -1)))/S;put(t+k*.14,np.sin(h)*np.sin(np.pi*q/d)**1.5,g,pan,.6)
def carpass(t,d,g=.3,l2r=1): q=ar(d);u=q/d;e=np.exp(-((u-.5)/.17)**2);put(t,(lp(nz(d),700)*.8+np.sin(2*np.pi*np.cumsum(92*(1-.12*np.tanh((u-.5)*9)))/S)*.35)*e,g,l2r*np.linspace(-.9,.9,len(q)),.15)
def snipfx(t,g=.2,pan=.4):
    for dt,lo in((0,2200),(.075,3000)): q=ar(.11);put(t+dt,bp(nz(.11),lo,lo*2.1)*env(q,.012,.028),g,pan,.15)
    q=ar(.25);put(t+.09,np.sin(2*np.pi*2750*q)*env(q,.002,.05)*.25,g,pan,.3)
T_=T
Z=T['drum'];dull(Z['a'],Z['e'],.05)                          # the blows are seen, not heard
Z=T['rainboy'];dull(Z['a'],Z['e'],.09)
Z=T['crown'];dull(Z['a'],Z['e'],.09)
Z=T['shore'];dull(Z['a'],Z['e'],.10);[tone(Z['q']+i*.42,.4,120,96,.03,1,.1,.2,0,.5) for i in range(3)]
Z=T['gene'];whoosh(Z['a'],Z['w']-Z['a'],180,620,.26,(-.6,.2),.9,.4);[bell(Z['a']+.25+i*.21,PENTA[(i*4)%9],.024,.6,np.sin(i)*.6,.8) for i in range(int((Z['w']-Z['a']-.3)/.21))];boom(Z['w'],.46,46,.8);[tick(Z['w']+.03+R.random()*.7,R.uniform(900,2100),.07,R.uniform(-.5,.5)) for _ in range(16)]
Z=T['title5'];boom(Z['a']+.12,.6,40,1.3);whoosh(Z['a'],1.0,200,900,.24,(0,0),.75);sea_(Z['a'],Z['e'],.12,460);pad(Z['a']+.1,Z['e']-Z['a']+.3,[82.4,123.5,164.8],.13,.05,1.2);chord(Z['a']+.5,[329.6,493.9,659.3,987.8],.05,1.1,.14)
Z=T['canal'];whoosh(Z['a']-.1,Z['e']-Z['a']+.3,160,900,.36,(-.4,.4),.7,.6);[drumhit(Z['a']+.35+i*.48,.10+.05*i,70) for i in range(int((Z['e']-Z['a']-.4)/.48))]
Z=T['bones'];
for i in range(int((Z['e']-Z['a']-.3)/.485)): t=Z['a']+.3+i*.485;drumhit(t,.34,74);(t>Z['b']-.2) and [tick(t+.03+k*.035,1500-260*k,.10,-.4+.4*k) for k in range(3)]
Z=T['snail'];sea_(Z['a'],Z['e'],.16,700,1.8);[tone(Z['a']+k*2.38,2.2,880,165,.05,1,.2,.4,[-.5,.5][k%2],.6) for k in range(int((Z['e']-Z['a'])/2.38)+1)];[plink(Z['w']+i*.13,.07,500+170*(i%4),-.5+.25*(i%5)) for i in range(7)]
SONG=[523.3,659.3,784,659.3,880,784,659.3,587.3]
Z=T['dance'];[bell(Z['d']-.35+i*.24,SONG[i%8],.075,.5,np.sin(i*1.3)*.6,.5) for i in range(int((Z['e']-Z['d']+.35)/.24))]
Z=T['same'];[bell(Z['a']+.05+i*.24,SONG[i%8],.075,.5,(-.6 if i%2 else .6),.5) for i in range(int((Z['e']-Z['a']-.1)/.24))]
Z=T['stuck'];[pop(Z['a']+.8+i*.115,240+70*R.random(),.075,R.uniform(-.5,.5)) for i in range(26)];tone(Z['n'],1.1,220,147,.06,1,.1,.4);boom(Z['n'],.3,48,.5)
Z=T['vacancy'];pad(Z['a'],Z['e']-Z['a'],[110,164.8],.07,.5,.5);bell(Z['n'],880,.08,.9,-.2);bell(Z['n']+.14,1318.5,.07,1.0,.2);whoosh(Z['a'],1.6,300,900,.14,(.6,-.2),.5)
Z=T['wallup'];[step(Z['a']+.2+i*.27,.16) for i in range(int((Z['w']-Z['a']-.6)/.27))];boom(Z['w']-.05,.78,36,1.2);rubble(Z['w']-.25,2.2,.22,90);whoosh(Z['w']-.45,.9,140,520,.34,(0,0),.7)
Z=T['menace'];pad(Z['a'],Z['e']-Z['a'],[41.2,43.6,61.7],.20,.4,.4);whoosh(Z['a'],Z['v']-Z['a']+.3,120,430,.36,(-.3,.1),.9,.6);boom(Z['v'],.5,40,1.0)
Z=T['tame'];pop(Z['o'],260,.3);whoosh(Z['o'],1.5,900,200,.34,(0,-.7),.15,.4);[tick(Z['c']-.6+i*.05,700+60*i,.08,-.5+.1*i) for i in range(9)];chord(Z['c'],[523.3,659.3,784,1046.5],.08,1.0,.05);boing(Z['c']+.03,.14,190);pop(Z['c']+.72,440,.26)
Z=T['big'];[tone(Z['a']+.2+i*.45,.34,190+30*i,260+30*i,.05,1,.03,.12,-.2,.2,.5) for i in range(4)];[tick(Z['a']+.3+i*.12,600+50*(i%4),.05,-.5) for i in range(14)]
Z=T['cut'];whoosh(Z['x']-.9,.9,300,1100,.18,(0,0),.8);snipfx(Z['x']-.05,.45,0);boom(Z['x'],.3,60,.4);chord(Z['x']+.05,[784,987.8,1318.5],.08,.9,.05);whoosh(Z['x']+.02,1.0,700,260,.20,(0,0),.2)
Z=T['duo'];boing(Z['q']-.12,.12,210,-.4);boing(Z['r']-.72,.14,240,.4);[pop(Z['a']+.2+i*.33,420+90*(i%3),.07,[-.4,.4][i%2]) for i in range(10)]
Z=T['plunge'];tone(Z['a']+.3,.9,260,420,.04,1,.3,.2);plink(Z['d']-.02,.42,240);plink(Z['d']+.09,.30,420,.2);q=ar(.6);put(Z['d'],lp(nz(.6),600)*env(q,.008,.12),.5,0,.5);[plink(Z['d']+.3+i*.12,.10,520+130*(i%5),np.sin(i)*.6) for i in range(12)];sea_(Z['d'],Z['e'],.14,640,2.)
Z=T['join'];whoosh(Z['a'],Z['m']-Z['a'],200,1000,.28,(-.7,0),.97);tick(Z['m'],520,.4);boom(Z['m'],.44,52,.7);chord(Z['m']+.02,[392,523.3,659.3,784,1046.5],.09,1.5,.06);whoosh(Z['m']+.95,.7,260,700,.22,(0,0),.5);[pop(Z['m']+1.4+i*.06,400+40*(i%7),.09,np.sin(i*1.7)*.5) for i in range(28)];[bell(Z['m']+2.0+i*.12,PENTA[i%9],.05,.9,np.sin(i)*.5) for i in range(10)]
Z=T['days'];dull(Z['a'],Z['e'],.08);[tick(Z['a']+.3+i*.42,[760,620][i%2],.05,.5) for i in range(int((Z['e']-Z['a']-.4)/.42))]
# ---- the first sound: silence, then one deep, round, golden note; the wall answers
Z=T['fall5'];c=Z['c'];q=ar(5.);put(c,sum(a*np.sin(2*np.pi*f*q)*env(q,.02,dd) for f,a,dd in((130.8,1,1.9),(196,.7,1.7),(261.6,.55,1.5),(329.6,.35,1.3),(523.3,.22,1.),(784,.10,.7))),.30,0,.9);boom(c,.66,36,1.3);rubble(c+.15,2.8,.20,110);whoosh(c+.1,2.8,800,140,.34,(-.4,.4),.3,.5);chord(Z['x'],[261.6,329.6,392,523.3,659.3,784],.07,1.7,.10);[bird(c+1.6+i*.42,.035,np.sin(i*2.)*.7,2100+300*(i%3)) for i in range(7)]
Z=T['hears'];sea_(Z['a'],Z['e'],.12,620,3.);chord(Z['h'],[261.6,392,523.3,659.3],.07,1.6,.10);[bird(Z['h']+.5+i*.45,.045,np.sin(i*2.)*.7,2000+350*(i%3)) for i in range(int((Z['e']-Z['h']-.6)/.45))];wind(Z['a'],Z['e'],.08)
Z=T['street'];carpass(Z['a']-.2,1.5,.42,1);carpass(Z['a']+.5,1.6,.34,-1);[tone(Z['a']+.35+k*.2,.15,466,466,.045,1,.01,.03,.4,.3,.6) for k in range(2)]
Z=T['snip'];[snipfx(Z['a']+.02+i/3.2,.22,.45) for i in range(int((Z['e']-Z['a'])*3.2))]
Z=T['ten'];[(bell(Z['k']+i*.13,PENTA[i],.10,.7,-.6+.17*i),pop(Z['k']+i*.13,360+40*i,.10,-.6+.17*i)) for i in range(8)]
Z=T['hush'];d=min(1.6,Z['e']-Z['w']);q=ar(d);put(Z['w'],bp(nz(d),1700,4200)*np.abs(np.sin(2*np.pi*2.3*q))**1.5*np.minimum(1,q/.1)*np.minimum(1,(d-q)/.3),.045,.35,.1);pad(Z['a'],Z['e']-Z['a'],[130.8,196],.05,.5,.5)
Z=T['vial'];plink(Z['a']+.25,.14,700);chord(Z['a']+.35,[392,523.3,659.3,880],.06,1.2,.08);pad(Z['a'],Z['e']-Z['a'],[98,146.8],.07,.5,.5)
Z=T['doors'];pad(Z['a'],Z['e']-Z['a'],[61.7,92.5],.12,.5,.5);tick(Z['o']-.12,420,.3);tone(Z['o']-.05,.8,150,205,.04,1,.1,.3,0,.4,.6);whoosh(Z['o'],1.4,200,800,.24,(0,0),.5);chord(Z['o']+.1,[329.6,493.9,659.3,987.8],.07,1.6,.09)
# ---- close your eyes: only true sounds, no music. rain, a bird, the sea, footsteps in the grass, a cup and a spoon
Z=T['listen'];q0=Z['s'][0]-.2;rainfx(q0,Z['e']+.2,.30);sea_(Z['s'][3]+.6,Z['e'],.30,520,3.2);[bird(t,.10,p,f) for t,p,f in((Z['s'][1],-.6,2300),(Z['s'][3]+.9,.6,2600),(Z['s'][6],-.3,2100),(Z['s'][8],.5,2450))];[bell(Z['s'][5]+i*.28,2093+90*i,.05,.35,.4,.3) for i in range(3)];[bp_ for bp_ in ()]
for i in range(6): t=Z['s'][6]+.35+i*.42;q=ar(.2);put(t,bp(nz(.2),400,1800)*env(q,.02,.04),.16,-.5+.18*i,.15)
Z=T['finale5'];wind(Z['a'],Z['e'],.10);[bird(Z['a']+.3+i*.55,.05,np.sin(i*2.)*.7,2000+300*(i%3)) for i in range(int((Z['e']-Z['a']-.4)/.55))];chord(Z['n'],[261.6,329.6,392,523.3,659.3],.06,1.2,.07);boom(Z['n']-.05,.3,46,.9)
Z=T['next5'];pad(Z['a'],Z['e']-Z['a']-.4,[41.2,61.7,82.4],.17,.8,1.);tone(Z['w']-.9,2.6,240,62,.10,1.6,.4,.8);whoosh(Z['w']-.8,2.4,900,130,.28,(.7,0),.6,.6);boom(Z['w'],.4,38,1.2)
# ---- music: none for the first 9 seconds; it waits with him
seg('Frost_Waltz',A('rainboy')+.4,A('gene')+.2,24,-1.6,1.4,.6);seg('Prelude_and_Action',A('gene'),A('title5')+.1,16,-1.,.4,.3);seg('Floating_Cities',A('title5'),A('canal')+.3,2,0,.4,.6)
seg('Take_the_Lead',A('canal'),A('snail')+.3,54,-1.2,.2,.6);seg('Majestic_Hills',A('snail'),A('dance')+.2,2,-.6,.4,.5);seg('Investigations',A('dance'),A('stuck')+.2,0,-1.4,.4,.5);seg('Long_Note_Two',A('stuck'),A('wallup')+.2,28,-1.,.4,.5)
seg('Impact_Prelude',A('wallup'),A('menace')+.2,8,-.6,.2,.4);seg('Impact_Andante',A('menace'),T['tame']['c']-.1,20,-.6,.4,.3);seg('Investigations',T['tame']['c'],A('plunge')+.2,54,-.6,.2,.5);seg('Echoes_of_Time_v2',A('plunge'),T['join']['m'],4,-.6,.5,.2)
seg('Take_the_Lead',T['join']['m'],A('days')+.3,126,-.3,.2,.9);seg('Heroic_Age',T['fall5']['c']+.9,A('ten')+.2,56,1.,1.0,1.0);seg('Majestic_Hills',A('ten'),A('vial')+.2,2,-.4,.4,.6);seg('Dreams_Become_Real',A('vial'),A('listen')+.4,160,0,.5,1.2)
seg('Ascending_the_Vale',A('finale5'),A('next5')+.3,60,.4,.8,1.0);seg('Echoes_of_Time_v2',A('next5')-.1,E,4,-.6,.7,.6)
finish()
