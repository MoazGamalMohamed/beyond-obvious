"""mix13.py (film 11, one letter):  RR=/tmp/w/r13 FF=/tmp/w/k11 python mix13.py
The idea of this sound track: every letter is one small note; the wrong letter is the note that never fits (a semitone off), and it is heard whenever it is seen. When it is changed the tune is whole for the first time."""
from snd import *
MEL=[587.3,740,880,1174.7]; BAD=622.3
def gleam(t,n=16,d=1.1,g=.045): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def wrong(t,g=.07): bell(t,BAD,g,1.3,.1,.8);tone(t+.02,.9,BAD,BAD*.985,g*.5,3,.05,.6,.1,.5)
def whole(t,g=.06): [bell(t+i*.13,m,g,1.5,-.4+.27*i,.9) for i,m in enumerate(MEL)]
def bubble(t,n,g):
    for i in range(n): pop(t+i*.17+.1*R.random(),R.uniform(260,620),g,R.uniform(-.7,.7))
def ink(a,b,g=.05):
    t=a
    while t<b: d=.12+.10*R.random();q=ar(d);put(t,bp(nz(d),2200,5200)*np.sin(np.pi*q/d)**2,g,R.uniform(-.3,.3),.2);t+=d+.05
def beat(a,b,p=.95,g=.26):
    t=a
    while t<b: boom(t,g,54,.28);boom(t+.24,g*.6,48,.28);t+=p
Z=T['letters11'];[bell(Z['a']+.15+i*.055,MEL[R.integers(4)]*(1+R.integers(2)),.016,.5,R.uniform(-.9,.9),.8) for i in range(int((Z['b']-Z['a']-.3)/.055))];whoosh(Z['a']+.1,Z['b']-Z['a'],180,1100,.24,(-.5,.2),.85,.8);wrong(Z['b'],.10);boom(Z['b'],.40,42,1.0);hum(Z['a'],Z['e'],73.4,.06)
Z=T['cradle11'];hum(Z['a'],Z['e'],98,.05);beat(Z['a']+.35,Z['e']-.3);[bell(Z['a']+.5+i*.42,[880,740,587.3,659.3][i%4],.028,.9,-.3,.9) for i in range(int((Z['e']-Z['a']-.6)/.42))];wrong(Z['d']+.2,.045)
Z=T['inside11'];whoosh(Z['a'],Z['i']-Z['a']+.2,220,1300,.24,(-.6,.2),.8,.7);hum(Z['a'],Z['e'],73.4,.07);wrong(Z['i']+.15,.06);bubble(Z['a']+.3,6,.05)
Z=T['pen11'];whoosh(Z['a']+.02,.55,400,1400,.12,(-.7,0),.6,.3);pop(Z['a']+.55,420,.12,0);boing(Z['a']+.60,.08,260,0);[pop(Z['a']+.95+i*.449,340+30*(i%2),.045,0) for i in range(int((Z['e']-Z['a']-1)/.449))];whoosh(Z['l']+.3,.7,500,1600,.10,(-.3,.3),.5,.4);gleam(Z['l']+.5,10,.6,.03)
Z=T['title11'];boom(Z['a']+.12,.56,40,1.3);whoosh(Z['a'],1.2,900,160,.24,(0,0),.35);chord(Z['a']+.5,[293.7,440,587.3,880],.05,1.3,.12);whole(Z['a']+1.1,.05);gleam(Z['a']+1.2,14,1.2,.03)
Z=T['book11'];hum(Z['a'],Z['e'],110,.05);whoosh(Z['a'],Z['b']-Z['a']+.4,220,800,.22,(-.5,0),.8,.7);bubble(Z['a']+.2,8,.05);chord(Z['b']+.1,[440,659.3,880],.05,1.6,.1);[bell(Z['b']+.4+i*.09,PENTA[i%9],.020,.5,R.uniform(-.5,.5),.8) for i in range(12)]
Z=T['word11'];[bell(Z['f']+i*.10,m,.055,1.0,-.3+.2*i,.8) for i,m in enumerate(MEL)];whoosh(Z['n']-.32,.42,500,1500,.16,(0,0),.7,.3);boom(Z['n']+.02,.62,40,1.1);wrong(Z['n']+.05,.09)
Z=T['liver11'];hum(Z['a'],Z['e'],110,.05);t=Z['a']+.1
while t<Z['s']-.1: d=.30;q=ar(d);put(t,bp(nz(d),1800,4200)*np.sin(np.pi*q/d)**2,.05,R.uniform(-.5,.5),.2);t+=.449
[pop(Z['s']+.05+i*.07,300-30*i,.08,-.5+.25*i) for i in range(5)];tone(Z['s'],1.0,330,165,.05,2,.05,.5,0,.4);bubble(Z['s']+.3,10,.06)
Z=T['poison11'];hum(Z['a'],Z['e'],61.7,.09);beat(Z['a']+.2,Z['e']-.2,1.05,.30);bubble(Z['a']+.1,16,.07);wrong(Z['g']+.1,.04)
Z=T['lights11'];hum(Z['a'],Z['e'],73.4,.05);water=ar(Z['e']-Z['a']);put(Z['a'],lp(nz(Z['e']-Z['a']),500)*(.6+.4*np.sin(2*np.pi*water*.35))*np.minimum(1,water/.6)*np.minimum(1,water[::-1]/.6),.06,0,.5);[(bell(Z['h']+o*.22,[880,740,659.3,587.3,440][o],.05,1.8,-.6+.3*o,.95),whoosh(Z['h']+o*.22-.1,.5,900,300,.05,(-.6+.3*o,-.6+.3*o),.3,.3)) for o in range(5)]
Z=T['years11'];wind(Z['a'],Z['e'],.08);n=9;[boom(Z['a']+.3+i*(Z['e']-Z['a']-.6)/n,.20,60,.35) for i in range(n)];whoosh(Z['a'],Z['e']-Z['a'],250,700,.16,(-.5,.5),.6,.7)
Z=T['nope11'];beat(Z['a']+.2,Z['w']-.4,.95,.22);whoosh(Z['w']-.45,.45,700,150,.28,(0,0),.9);boom(Z['w'],.80,35,1.3);rubble(Z['w']+.02,1.0,.16,40);boing(Z['w']+.1,.07,240,.4)
Z=T['race11'];t=Z['a']+.1
while t<Z['e']-.1: boom(t,.20,74,.12);tick(t+.15,1500,.05,0);t+=.31
whoosh(Z['r']-.4,1.6,300,1200,.18,(-.4,.4),.6,.6);chord(Z['d'],[293.7,440,587.3],.045,1.5,.05)
Z=T['idea11'];hum(Z['a'],Z['e'],98,.06);whoosh(Z['p']-.3,Z['c']-Z['p']+.4,400,1300,.13,(-.7,0),.6,.4);wrong(Z['l'],.05);boom(Z['x']+.15,.34,50,.8);whole(Z['x']+.15,.065);whoosh(Z['x']+.15,1.0,500,1700,.12,(0,0),.3,.5)
Z=T['lost11'];wind(Z['a'],Z['e'],.06);[pop(Z['a']+.25+i*.52,360+60*(i%2),.06,-.3+.6*(i%2)) for i in range(int((Z['e']-Z['a']-.4)/.52))];whoosh(Z['b']-.3,Z['e']-Z['b'],250,700,.16,(0,0),.7,.7)
Z=T['guide11'];n=int((Z['k']-Z['a'])/.10);[tick(Z['a']+.1+i*.10,900+300*(i%2),.04,-.4+.4*i/n) for i in range(n)];whoosh(Z['a'],Z['k']-Z['a']+.1,300,1000,.14,(-.6,0),.7,.5);pop(Z['k']+.1,520,.14,0);[bell(Z['k']+.12+i*.03,MEL[i%4]*(1+i//10),.022,.6,.5-.05*i,.8) for i in range(20)]
Z=T['bubble11'];n=26;d=Z['f']-Z['l'];[pop(Z['l']+i*d/n,260+16*i,.055,R.uniform(-.6,.6)) for i in range(n)];hum(Z['a'],Z['e'],110,.05);chord(Z['f']+.12,[440,659.3,880],.055,1.4,.05);bubble(Z['a']+.2,8,.05)
Z=T['ride11'];hum(Z['a'],Z['e'],82.4,.06);whoosh(Z['a']+.1,Z['e']-Z['a']-.2,280,800,.16,(-.4,.4),.5,.8);boing(Z['a']+.15,.08,200,0);bubble(Z['a']+.3,10,.06);[pop(Z['g']+i*.12,440+80*i,.06,.2) for i in range(3)]
Z=T['months11'];[(whoosh(m-.2,.4,600,1500,.12,(.4,-.2),.6,.2),bell(m+.12,h,.06,1.0,0,.8),boom(m+.1,.26,60,.4)) for m,h in ((Z['m1'],587.3),(Z['m2'],740))];[(tick(Z['m3']-.30+i*.16,1500,.06,0),bell(Z['m3']-.25+i*.16,[880,987.8,1108.7,1174.7][i],.05,.9,0,.8)) for i in range(4)];t=Z['a']+.1
while t<Z['e']-.1: boom(t,.16,78,.10);t+=.285
Z=T['lab11'];hum(Z['a'],Z['e'],110,.045);n=24;q0=Z['a']+.3;D_=Z['o']+.1-q0;[bell(q0+(i/24*.85+.06)*D_,[587.3,659.3,740,880,987.8,1174.7][i%6]*(1+i//12),.030,.8,-.7+1.4*((i%8)/8),.85) for i in range(n)];bubble(Z['a']+.2,14,.05);chord(Z['o']+.15,[440,587.3,880],.05,1.3,.05)
Z=T['stamp11'];h=Z['s']+.22;whoosh(h-.40,.40,600,200,.18,(-.2,-.2),.9,.2);boom(h,.62,52,.7);rubble(h+.01,.25,.06,10);chord(h+.25,[587.3,740,880],.05,1.4,.05);[tick(Z['w']+i*.09,1300+80*i,.07,.2+.06*i) for i in range(7)]
Z=T['drip11'];hum(Z['a'],Z['e'],98,.05);[(tone(q+.05,.5,900,500,.03,1,.02,.4,0,.4),pop(q+1.35,300,.14,0),bell(q+1.37,880,.05,1.6,0,.95)) for q in (Z['d'],Z['d2']) if q+1.35<Z['e']+.6];[pop(q+.04,620,.09,0) for q in (Z['d'],Z['d2'])];gleam(Z['a']+.4,14,1.6,.018)
Z=T['river11'];hum(Z['a'],Z['e'],73.4,.08);whoosh(Z['a'],Z['e']-Z['a'],220,1200,.26,(-.5,.5),.7,.8);beat(Z['a']+.15,Z['e']-.1,.72,.28);[bell(Z['a']+.1+i*.05,PENTA[R.integers(9)],.016,.4,R.uniform(-.8,.8),.8) for i in range(int((Z['e']-Z['a']-.2)/.05))]
Z=T['found11'];whoosh(Z['a'],Z['q']-Z['a']+.3,300,1200,.14,(.7,.2),.7,.4);pop(Z['q']+.25,520,.10,.2);wrong(Z['h'],.07);whoosh(Z['e']-.7,.7,400,1900,.18,(0,0),.95,.5)
Z=T['fall11'];c=Z['c'];whoosh(Z['a'],c-Z['a'],180,900,.24,(-.4,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);whoosh(Z['x']+.1,.7,400,1500,.14,(0,0),.6,.4);whole(Z['x']+.62,.085);chord(Z['x']+.6,[293.7,370,440,587.3,739.9,880],.07,2.0,.05);[gleam(c+.5+i*.75,12,.7,.03) for i in range(3)]
Z=T['clean11'];hum(Z['a'],Z['e'],110,.05);t=Z['b']+.1;i=0
while t<Z['e']-.1: d=.28;q=ar(d);put(t,bp(nz(d),1800,4200)*np.sin(np.pi*q/d)**2,.05,(-1)**i*.4,.2);t+=.39;i+=1
[pop(Z['b']+.0+i*.06,420+50*i,.08,-.5+.25*i) for i in range(5)];gleam(Z['b']+.2,18,1.4,.034)
Z=T['eat11'];[(pop(Z['m']-.02+i*.11,380+50*i,.10,-.4+.1*i),bell(Z['m']+i*.11,PENTA[i+2],.035,.8,-.4,.8)) for i in range(4)];[whoosh(Z['l']-.35+i*.16,.4,500,1300,.08,(.4,.5),.6,.2) for i in range(2)];[bell(Z['l']+i*.18,[880,1174.7][i],.05,1.2,.4,.9) for i in range(2)]
Z=T['watch11'];hum(Z['a'],Z['e'],98,.045);beat(Z['a']+.3,Z['e']-.3,.95,.18);[tick(Z['a']+.4+i*.95,1100,.035,.4) for i in range(int((Z['e']-Z['a']-.5)/.95))]
Z=T['walk11'];wind(Z['a'],Z['e'],.06);p=np.pi/6.82;t=np.ceil(Z['a']/p)*p
while t<Z['e']-.2: d=.10;q=ar(d);put(t,bp(nz(d),500,1800)*np.exp(-q*40),.06,0,.2);t+=p
chord(Z['w'],[293.7,440,587.3,739.9],.055,2.2,.10);[bell(Z['a']+.5+i*.6,[2093,2349,2637,2349][i%4],.012,.3,.6-.3*(i%3),.9) for i in range(int((Z['e']-Z['a']-.6)/.6))]
Z=T['many11'];wind(Z['a'],Z['e'],.05);whoosh(Z['a']+.1,Z['e']-Z['a']-.3,300,900,.16,(-.6,.6),.5,.8);[bell(Z['a']+.3+i*.12,PENTA[(i*4)%9]*(1+(i%2)),.024,.9,R.uniform(-.7,.7),.9) for i in range(int((Z['e']-Z['a']-.6)/.12))]
Z=T['finale11'];wind(Z['a'],Z['e'],.06);boom(Z['l']-.05,.26,46,.8);nD=6;[pop(Z['l']+.05+(Z['f']-.20-Z['l'])*i/max(1,nD-1),500+60*i,.08,.2) for i in range(nD)];f=Z['f']+.22;boom(f,.36,48,.8);whole(f,.07);chord(f+.1,[293.7,370,440,587.3,739.9],.07,2.0,.06);gleam(f+.3,14,1.2,.03);ink(Z['a']+.2,Z['f']-.5,.03)
Z=T['next11'];hum(Z['a'],Z['e'],73.4,.07);whoosh(Z['a'],Z['s']-Z['a']+.2,200,900,.22,(0,0),.9,.7);boom(Z['s']+.05,.36,40,1.2);[tone(Z['i']-.15+i*.03,.6,400+90*i,800+140*i,.014,1,.05,.4,-.6+.2*i,.5) for i in range(7)];boom(Z['i']+.25,.50,38,1.4);chord(Z['i']+.25,[440,659.3,880],.05,1.5,.05);[pop(Z['p']-.1+i*.12,340+40*i,.07,(-.5,.6,.4)[i]) for i in range(3)]
# ---- music
seg('Impact_Prelude',.1,A('pen11')+.1,8,-.8,.3,.4);seg('Frost_Waltz',A('pen11'),A('title11')+.1,24,-.7,.2,.3);seg('Floating_Cities',A('title11'),A('liver11')+.3,2,.2,.3,.6);seg('Investigations',A('liver11'),A('poison11')+.2,54,-1.0,.3,.3)
seg('Long_Note_Two',A('poison11'),A('years11')+.3,28,-.5,.5,.7);seg('Echoes_of_Time_v2',A('years11'),T['nope11']['w']-.05,4,-.5,.4,.15);seg('Take_the_Lead',A('race11'),A('idea11')+.2,90,-.8,.3,.4);seg('Dreams_Become_Real',A('idea11'),A('bubble11')+.2,160,-.3,.4,.5)
seg('Frost_Waltz',A('bubble11'),A('months11')+.2,60,-.6,.3,.3);seg('Take_the_Lead',A('months11'),A('drip11')+.2,54,-.8,.3,.5);seg('Impact_Prelude',A('drip11'),T['fall11']['c']-.05,60,-.7,.4,.1);seg('Heroic_Age',T['fall11']['c']+.7,A('watch11')+.3,56,.8,.9,.9)
seg('Echoes_of_Time_v2',A('watch11'),A('walk11')+.3,60,-.6,.4,.5);seg('Ascending_the_Vale',A('walk11'),A('next11')+.3,60,.5,.6,1.0);seg('Long_Note_Two',A('next11')-.1,E,28,-.6,.7,.6)
finish()
