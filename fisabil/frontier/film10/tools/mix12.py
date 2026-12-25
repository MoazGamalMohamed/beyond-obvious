"""mix12.py (film 10, head and feet):  RR=/tmp/w/r12 FF=/tmp/w/c10 python mix12.py
The idea of this sound track: a soft tick runs through the whole film; low places tick slowly and deep, high places fast and bright. When the wall falls two rhythms are heard together for the first time."""
from snd import *
def tk(t,h=.5,g=.05,pan=0): tick(t,500+1500*h,g,pan)
def run(a,b,p0,p1,h0,h1,g=.05,pan=0):
    t=a
    while t<b-.05: u=(t-a)/(b-a);tk(t,h0+(h1-h0)*u,g,pan if not callable(pan) else pan(u));t+=p0+(p1-p0)*u
def gleam(t,n=16,d=1.1,g=.045): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def ring(t,d=.5,g=.05,pan=0): [bell(t+i*.055,1568 if i%2 else 1318.5,g,.25,pan,.4) for i in range(int(d/.055))]
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
Z=T['climb10'];wind(Z['a'],Z['e'],.05);run(Z['a']+.15,Z['e'],.46,.10,.0,1.0,.075,lambda u:-.4+.8*u);whoosh(Z['a']+.1,Z['e']-Z['a'],180,1100,.24,(-.5,.4),.75,.8);boom(Z['a']+.2,.34,44,.9)
Z=T['twoclocks10'];run(Z['a']+.1,Z['e'],.52,.52,.05,.05,.07,-.5);run(Z['t'],Z['e'],.19,.17,.9,.95,.055,.5);bell(Z['t'],1174.7,.05,1.2,.5,.9);boom(Z['a']+.02,.2,56,.5)
Z=T['peak10'];wind(Z['a'],Z['e'],.12);whoosh(Z['a']+.1,1.5,300,900,.18,(-.5,.3),.6,.8);run(Z['f']-.3,Z['e'],.18,.09,.9,1.0,.06,.1)
Z=T['proud10'];wind(Z['a'],Z['e'],.06);ring(Z['q2']+.06,.45,.05,0);boing(Z['a']+.15,.08,260,0)
Z=T['title10'];boom(Z['a']+.12,.56,40,1.3);whoosh(Z['a'],1.2,900,160,.24,(0,0),.35);chord(Z['a']+.5,[293.7,440,587.3,880],.05,1.3,.12);run(Z['a']+.8,Z['e']-.4,.25,.25,.5,.5,.045,0);gleam(Z['a']+1.0,14,1.3,.035);wind(Z['a'],Z['e'],.05)
Z=T['shells10'];hum(Z['a'],Z['e'],73.4,.06);run(Z['a']+.2,Z['e'],.15,.15,1.0,1.0,.03,.6);run(Z['a']+.3,Z['e'],.38,.38,.5,.5,.045,0);run(Z['a']+.4,Z['e'],1.0,1.0,.0,.0,.09,-.5);bell(Z['s'],220,.06,1.8,-.3,.9)
Z=T['ticket10'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),220)*np.minimum(1,q/.4)*np.minimum(1,(d-q)/.3),.13,0,.2);bell(Z['a']+.35,784,.06,1.0,-.3,.8);bell(Z['a']+.75,659.3,.06,1.2,-.3,.8);[whoosh(Z['b']-.15+i*.15,.45,900,2200,.10,(.7,.2),.5,.3) for i in range(2)];[pop(Z['c']-.7+i*.21,300+40*(i%2),.08,.6-.12*i) for i in range(6)]
Z=T['seat10'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),220)*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.3),.13,0,.2);tick(Z['a']+.2,1900,.10,.1);tick(Z['a']+.24,900,.08,.1);ring(Z['q2']+.05,.4,.05,.1)
Z=T['fly10'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),300)*(.8+.2*np.sin(2*np.pi*q*.7))*np.minimum(1,q/.5)*np.minimum(1,(d-q)/.5),.17,(-.2),.3);whoosh(Z['a']+.1,2.0,260,900,.18,(-.8,.7),.6,.6);pop(Z['d'],520,.10,.2);ring(Z['d']+.1,.5,.045,.2)
Z=T['diff10'];run(Z['a']+.1,Z['e'],.40,.40,.4,.4,.06,-.5);run(Z['a']+.125,Z['e'],.40,.40,.6,.6,.05,.5);whoosh(Z['l']-.35,.8,700,1400,.10,(.6,0),.6,.3);bell(Z['l']+.35,1568,.04,1.4,0,.9)
Z=T['sand10'];d=2.0;q=ar(d);put(Z['a'],bp(nz(d),1500,5200)*np.minimum(1,q/.2)*np.exp(-q*1.3),.07,-.4,.3);whoosh(Z['f']-.4,1.2,300,800,.14,(-.5,.5),.6,.5);bell(Z['s'],1760,.07,1.8,.4,.95)
Z=T['nope10'];whoosh(Z['w']-.45,.45,700,150,.28,(0,0),.9);boom(Z['w'],.80,35,1.3);rubble(Z['w']+.02,1.0,.16,40);[boing(Z['w']+.1+i*.07,.07,240+50*i,-.5+.5*i) for i in range(3)];run(Z['a']+.1,Z['w']-.3,.33,.33,.5,.5,.05,0)
Z=T['idea10'];hum(Z['a'],Z['e'],146.8,.035);chord(Z['i'],[392,587.3,784],.05,1.8,.12);whoosh(Z['i']-.3,1.0,400,1500,.12,(-.2,.3),.5,.6)
Z=T['eggs10'];hum(Z['a'],Z['e'],110,.05);[(pop(Z['l']+i*.10,420+60*i,.06,-.7+.2*i),bell(Z['l']+.05+i*.10,PENTA[i%9],.045,1.1,-.7+.2*i,.9)) for i in range(8)]
Z=T['beams10'];hum(Z['a'],Z['e'],98,.08);whoosh(Z['a']+.05,Z['x']-Z['a']+.2,250,1300,.20,(-.8,0),.8,.5);tone(Z['x'],1.6,220,440,.05,2,.2,.6,0,.7);chord(Z['h'],[440,659.3,880],.04,1.4,.06)
Z=T['pockets10'];hum(Z['a'],Z['e'],98,.05);[bell(Z['s']+R.random()*1.1,PENTA[R.integers(9)]*(1+R.integers(2)),.020,.5,R.uniform(-.8,.8),.7) for _ in range(40)];p=np.pi/6.4;t=np.ceil(Z['t']/p)*p
while t<Z['e']-.05: tk(t,.6,.08,0);bell(t,587.3,.03,.3,0,.6);t+=p
Z=T['sing10'];t=np.ceil(Z['a']/p)*p;i=0
while t<Z['e']-.05: tk(t,.5+.2*(i%2),.07,.2*(-1)**i);bell(t,[587.3,740,880,740][i%4],.035,.35,.2*(-1)**i,.6);t+=p;i+=1
Z=T['count10'];run(Z['a']+.05,Z['e'],.16,.028,.5,1.0,.035,lambda u:.5*np.sin(u*20));whoosh(Z['a'],Z['e']-Z['a']-.2,250,1500,.20,(-.4,.4),.8,.7);chord(Z['n']+.8,[293.7,440,587.3,880],.05,1.8,.05)
Z=T['cosmos10'];whoosh(Z['a'],Z['d']-Z['a']+.4,200,800,.24,(.3,0),.5,.9);hum(Z['a'],Z['e'],73.4,.10);run(Z['a']+.3,Z['e'],.5,.5,.6,.6,.07,0);boom(Z['a']+.05,.4,38,1.6);gleam(Z['a']+.5,24,3.0,.022);chord(Z['d'],[293.7,440,587.3],.06,1.6,.08)
Z=T['lift10'];[tick(Z['a']+.4+i*.11,300,.05,.4) for i in range(int((Z['u']+.4-Z['a']-.4)/.11))];tone(Z['a']+.35,Z['u']-Z['a']+.1,180,300,.035,2,.1,.2,.4,.2);run(Z['a']+.1,Z['f'],.42,.42,.4,.4,.05,0);run(Z['f'],Z['e'],.14,.12,.95,1.0,.055,.4);bell(Z['f'],1174.7,.05,1.0,.4,.9)
Z=T['mm10'];whoosh(Z['a'],Z['m']-Z['a'],300,900,.18,(.6,0),.8,.5);[tick(Z['a']+.1+i*.12,700,.03,.5-.04*i) for i in range(int((Z['m']-Z['a']-.1)/.12))];boom(Z['m']+.2,.4,58,.5);bell(Z['m'],880,.06,1.4,0,.9);boing(Z['m']+.28,.09,220,0)
Z=T['rice10'];hum(Z['a'],Z['e'],110,.05);[bell(Z['a']+.1+i*.035,PENTA[R.integers(9)]*2,.012,.4,R.uniform(-.6,.6),.8) for i in range(46)];whoosh(Z['r']-.7,.9,400,1000,.12,(.7,.3),.7,.4);boom(Z['r']+.15,.2,60,.4)
Z=T['wait10'];hum(Z['a'],Z['e'],98,.05);n=30;[tick(Z['a']+.12+i*(Z['e']-Z['a']-.5)/n,1700,.03,-.3+.02*i) for i in range(n)]
Z=T['ahead10'];hum(Z['a'],Z['h'],98,.05);run(Z['a']+.1,Z['e'],.45,.45,.1,.1,.07,-.4);run(Z['h'],Z['e'],.43,.43,.9,.9,.06,.4);tone(Z['h'],Z['d']-Z['h']+.6,294,587,.04,2,.3,.4,0,.7);chord(Z['d'],[587.3,880,1174.7],.06,1.6,.05)
Z=T['fall10'];c=Z['c'];whoosh(Z['a'],c-Z['a'],180,900,.24,(-.4,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);chord(Z['x'],[293.7,370,440,587.3,739.9,880],.07,1.8,.10);[gleam(c+.5+i*.75,12,.7,.034) for i in range(3)];run(c+1.2,Z['e'],.5,.5,.1,.1,.07,-.5);run(c+1.3,Z['e'],.21,.21,.9,.9,.05,.5)
Z=T['two10'];run(Z['a']+.1,Z['e'],.5,.5,.1,.1,.07,-.5);run(Z['a']+.15,Z['e'],.21,.21,.9,.9,.05,.5);bell(Z['z'],587.3,.06,1.4,-.4,.9);bell(Z['z']+.12,880,.06,1.4,.4,.9)
Z=T['volcano10'];wind(Z['a'],Z['e'],.06);d=Z['e']-Z['m']+.4;q=ar(d);put(Z['m']-.4,lp(nz(d),85)*(.7+.3*np.sin(2*np.pi*q*4))*np.minimum(1,q/.6)*np.minimum(1,(d-q)/.6),.30,0,.4);[ring(Z['m']+.1+i*.35,.22,.030,-.5+.5*i) for i in range(3)]
Z=T['heart10'];hum(Z['a'],Z['e'],73.4,.06);p=np.pi/5.2;whoosh(Z['a']+.1,Z['n']-Z['a']+.3,300,1100,.12,(-.7,0),.7,.5);t=Z['d']+p/2
while t<Z['e']-.1: boom(t,.30,66,.35);bell(t,440,.06,.7,0,.8);tk(t,.4,.06,0);t+=p
Z=T['mount10'];wind(Z['a'],Z['e'],.07);n=int((Z['e']-Z['a'])/.24);[(tick(Z['a']+.1+i*.24,420,.05,-.2+.02*i),bell(Z['a']+.1+i*.24,PENTA[min(8,i*9//n)]*(1+(i%2)),.030,.6,-.4+.8*i/n,.85)) for i in range(n)];chord(Z['s'],[293.7,440,587.3],.05,1.8,.1)
Z=T['finale10'];wind(Z['a'],Z['e'],.07);run(Z['a']+.2,Z['e'],.5,.5,.5,.5,.045,-.3);boom(Z['f']-.05,.3,46,.9);chord(Z['f'],[293.7,370,440,587.3,739.9],.07,1.8,.07);gleam(Z['f']+.2,14,1.2,.034)
Z=T['next10'];hum(Z['a'],Z['e'],110,.05);[bell(Z['a']+.4+i*.17,PENTA[(i*2)%9],.030,.7,-.6+.08*i,.9) for i in range(int((Z['l']-Z['a']-.6)/.17))];tone(Z['l'],1.2,233,220,.08,2,.05,.6,0,.6);boom(Z['l'],.36,46,.9);[bell(Z['b']+i*.24,[880,740,587.3,659.3,587.3][i%5],.040,.9,-.2,.9) for i in range(5)];run(Z['r'],Z['e']-.6,.28,.14,.8,1.0,.05,.4)
# ---- music
seg('Echoes_of_Time_v2',.1,A('proud10')+.2,4,-.5,.3,.5);seg('Take_the_Lead',A('proud10'),A('title10')+.1,54,-1.0,.2,.3);seg('Floating_Cities',A('title10'),A('ticket10')+.3,2,.2,.3,.6);seg('Frost_Waltz',A('ticket10'),A('diff10')+.2,24,-.7,.4,.4)
seg('Investigations',A('diff10'),T['nope10']['w']-.05,54,-1.1,.3,.15);seg('Dreams_Become_Real',A('idea10'),A('sing10')+.2,160,-.2,.5,.6);seg('Take_the_Lead',A('sing10'),A('cosmos10')+.2,90,-.8,.2,.5);seg('Heroic_Age',A('cosmos10'),A('lift10')+.2,8,-.6,.5,.5)
seg('Investigations',A('lift10'),A('wait10')+.2,0,-1.0,.3,.4);seg('Impact_Prelude',A('wait10'),T['fall10']['c']-.05,8,-.8,.4,.1);seg('Heroic_Age',T['fall10']['c']+.7,A('volcano10')+.3,56,.8,.9,.9);seg('Impact_Prelude',A('volcano10'),A('heart10')+.2,60,-1.0,.4,.5)
seg('Echoes_of_Time_v2',A('heart10'),A('mount10')+.3,60,-.5,.4,.6);seg('Ascending_the_Vale',A('mount10'),A('next10')+.3,60,.4,.8,1.0);seg('Long_Note_Two',A('next10')-.1,E,28,-.6,.7,.6)
finish()
