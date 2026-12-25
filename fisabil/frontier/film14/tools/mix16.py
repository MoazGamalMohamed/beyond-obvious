"""mix16.py (film 14, he walked by a thought):  RR=/tmp/w/r16 FF=/tmp/w/v14 python mix16.py
The idea of this sound track: the thought is a quick little run of five rising notes, and the foot answers with two low steps. When the cord is cut the run breaks off in the middle and nobody answers. After the bridge the whole run is heard again, and the steps come back."""
from snd import *
RUN=[440,587.3,659.3,880,1174.7]
def think(t,n=5,dt=.075,g=.05,p0=-.4,p1=.4): [bell(t+i*dt,RUN[i],g,.9,p0+(p1-p0)*i/4,.9) for i in range(n)]
def step(t,g=.20,p=0): boom(t,g,82,.28);tick(t,420,g*.25,p)
def answer(t,g=.20,dt=.36): step(t,g,-.2);step(t+dt,g*.9,.2)
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def hop(t,p=0,g=.07): boing(t-.08,g,330,p)
def zap(t,d=.5,g=.05,p=0): put(t,bp(nz(d),1800,5200)*np.exp(-ar(d)*5)*(.5+.5*np.sign(np.sin(2*np.pi*43*ar(d)))),g,p,.25)
def gait(a,b,dt,g=.15): [step(a+i*dt,g,(-1)**i*.2) for i in range(max(0,int((b-a)/dt)))]
def sparkle(t,n=14,d=1.1,g=.032): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
Z=T['step14'];hum(Z['a'],Z['e'],98,.045);[step(Z['m']+.25+.46*(i+.8),.20,.3) for i in range(4)];tone(Z['k'],.8,520,300,.028,3,.03,.4,.2,.3)
Z=T['run14'];whoosh(Z['a'],Z['e']-Z['a'],260,1800,.26,(-.5,.5),.8,.5);n=18;[whoosh(Z['a']+.05+i*(Z['e']-Z['a'])/n,.22,700,1500,.05,((-1)**i*.6,(-1)**i*-.4),.5,.2) for i in range(n)];think(Z['r'],5,.10,.055);answer(Z['f']+.15)
Z=T['spark14'];pop(Z['a']+.25,420,.10,-.4);think(Z['a']+.1);whoosh(Z['v']-.05,.85,600,2200,.13,(-.5,.5),.4,.4);hop(Z['v']+.8,0,.06)
Z=T['title14'];boom(Z['a']+.35,.54,40,1.3);whoosh(Z['a'],1.2,900,160,.22,(0,0),.35);chord(Z['a']+.6,[293.7,440,587.3,880],.05,1.6,.10);think(Z['a']+1.0,5,.10,.05);answer(Z['a']+1.65)
Z=T['cord14'];hum(Z['a'],Z['e'],82.4,.05);whoosh(Z['a'],Z['e']-Z['a'],220,900,.14,(0,0),.5,.7);[bell(Z['a']+.3+i*.24,PENTA[8-i%9],.030,1.0,-.3+.06*i,.9) for i in range(int((Z['e']-Z['a']-.5)/.24))];bell(Z['n'],587.3,.05,1.8,0,.9)
Z=T['threads14'];hum(Z['a'],Z['e'],110,.05);sparkle(Z['a']+.1,34,Z['e']-Z['a']-.4,.024);whoosh(Z['o']-.1,1.6,400,1900,.15,(-.6,.6),.5,.6)
Z=T['foot14'];tone(Z['a']+.1,.5,150,200,.05,3,.05,.2,0,.2);hop(Z['a']+.35,0,.08);[step(Z['w']+np.pi/8*(i+1),.19) for i in range(4)]
Z=T['bike14'];wind(Z['a'],Z['e'],.10);x=Z['a'];v=.10
while x<Z['e']-.15: tick(x,1900,.050*np.exp(-(x-Z['a'])*.35),.2);x+=v;v*=1.085
boom(Z['f'],.20,60,.8)
Z=T['cut14'];hum(Z['a'],Z['c'],110,.05);boom(Z['c']+.1,.56,40,1.2);zap(Z['c']+.08,.5,.08);tone(Z['c']+.15,1.8,440,90,.045,2,.03,1.4,.2,.6);[tick(Z['c']+.4+i*.13,760-40*i,.05,.1+.08*i) for i in range(9)]
Z=T['alone14'];hum(Z['a'],Z['e'],65.4,.07);think(Z['a']+.1,3,.13,.04);[bell(Z['q2']+.05+i*.42,440,.030*.6**i,1.6,.4+.2*i,.97) for i in range(3)]
Z=T['sleep14'];tone(Z['a']+.1,.8,180,120,.045,3,.05,.4,0,.2);[tone(Z['n']+.35+i*.9,.8,130,95,.032,4,.25,.35,.1,.3) for i in range(max(1,int((Z['e']-Z['n']-.2)/.9)))]
Z=T['gap14'];wind(Z['a'],Z['e'],.08);hum(Z['a'],Z['e'],55,.08);think(Z['h'],3,.14,.035,-.6,-.2);tone(Z['f']+.1,.7,130,95,.03,4,.2,.3,.6,.3);boom(Z['g']+.05,.50,38,1.4)
Z=T['wall14'];wind(Z['a'],Z['e'],.06);boom(Z['i']+.04,.70,36,1.3);rubble(Z['i']+.08,.9,.13,30)
Z=T['zap14'];hum(Z['a'],Z['e'],73.4,.05);zap(Z['z'],.7,.075);zap(Z['z']+.55,.5,.05,.2);tone(Z['z'],Z['m']-Z['z'],110,220,.035,6,.1,.2,0,.3);gait(Z['m']+.1,Z['e'],.48,.20)
Z=T['boss14'];t=Z['a']+.75
while t<Z['e']-.1: tick(t,900,.09,-.4);tone(t,.16,196,196,.05,6,.01,.05,-.4,.1);boing(t+.22,.065,190,.4);step(t+.64,.16,.4);t+=.82
tone(Z['n'],.7,392,262,.03,3,.05,.4,.1,.4)
Z=T['bridge14'];hum(Z['a'],Z['e'],98,.05);n=26;[tick(Z['b']-.45+i*1.0/n,900+36*i,.05,-.6+1.2*i/n) for i in range(n)];whoosh(Z['b']-.5,1.3,300,1600,.18,(-.6,.6),.7,.5);chord(Z['b']+.5,[293.7,440,587.3],.06,2.0,.06)
Z=T['ear14'];whoosh(Z['a'],Z['o']-Z['a']+.2,1200,300,.13,(.4,0),.5,.4);tick(Z['o']+.25,1500,.10);boom(Z['o']+.25,.22,70,.5);[tone(Z['h']-.3+i*.27,.5,392,440,.022,2,.15,.25,0,.6) for i in range(max(1,int((Z['e']-Z['h'])/.27)))];think(Z['h'],5,.09,.045)
Z=T['heard14'];pop(Z['a']+.1,420,.09);think(Z['a']+.15,5,.08,.05);sparkle(Z['h'],16,1.2,.035);[hop(Z['a']+.5+i*.48,0,.04) for i in range(4)]
Z=T['whisper14'];put(Z['a'],bp(nz(Z['e']-Z['a']),3200,7500)*np.minimum(1,ar(Z['e']-Z['a'])*3)*(.55+.45*np.sin(2*np.pi*3.1*ar(Z['e']-Z['a']))),.016,0,.3);hum(Z['a'],Z['e'],61.7,.06);tone(Z['w'],.9,520,740,.028,3,.05,.4,.1,.5)
Z=T['learn14'];n=int((Z['k']-Z['a']-.1)/.12);[tick(Z['a']+.1+i*.12,1200+130*((i*7)%5),.032,-.3+.6*(i%2)) for i in range(n)];[(bell(Z[k],f,.065,1.6,p,.9),bell(Z[k]+.12,f*1.5,.05,1.6,p,.9)) for k,f,p in (('k',440,-.2),('f',587.3,.3))]
Z=T['leap14'];tone(Z['j']-.45,.4,160,120,.05,3,.05,.1,-.5,.2);whoosh(Z['j']-.1,Z['n']-Z['j']+.5,300,2200,.24,(-.7,.7),.5,.4);[bell(Z['j']+i*.11,RUN[min(4,i)]*(1 if i<5 else 2),.05,1.2,-.6+.2*i,.9) for i in range(6)];boom(Z['n']+.38,.40,55,.8);chord(Z['n']+.4,[440,659.3,880],.055,1.8,.05)
Z=T['chip14'];whoosh(Z['a'],Z['c']-Z['a']+.2,900,300,.12,(0,0),.5,.3);tick(Z['c']+.1,1300,.10);[zap(Z['k']-.1+i*.45,.22,.035,-.4+.4*i) for i in range(3)];n=16;[bell(Z['k']-.1+i*.06,PENTA[i%9]*(1 if i<9 else 2),.030,1.0,-.7+1.4*i/n,.9) for i in range(n)]
Z=T['wake14'];tone(Z['a']+.05,.45,140,330,.05,3,.05,.12,0,.2);think(Z['a']+.2);[step(Z['h']-.1+np.pi/7.5*(i+1),.19,(-1)**i*.3) for i in range(int((Z['e']-Z['h'])/.42))]
Z=T['one14'];hum(Z['a'],Z['e'],65.4,.07);[(boom(Z['a']+.3+i*.95,.17,54,.25),boom(Z['a']+.52+i*.95,.10,48,.25)) for i in range(int((Z['e']-Z['a']-.5)/.95))];think(Z['t'],5,.16,.045);whoosh(Z['o']-.2,Z['e']-Z['o']+.3,180,1100,.20,(0,0),.95,.3)
Z=T['fall14'];c=Z['c'];gait(Z['g']+.02,c,.42,.30);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);chord(Z['x']+.1,[293.7,440,587.3,739.9,880],.075,2.4,.05);think(Z['x']+.4,5,.11,.05);answer(Z['x']+1.1,.24);sparkle(Z['x']+1.6,14,1.2,.028)
Z=T['free14'];wind(Z['a'],Z['e'],.07);gait(Z['a']+.1,Z['e'],.85,.13);think(Z['f']-.05,5,.10,.045);think(Z['c'],5,.09,.05);answer(Z['c']+.55,.16,.42)
Z=T['stairs14'];wind(Z['a'],Z['e'],.05);n=max(1,int((Z['f']-Z['u'])/.30));[(step(Z['u']-.2+i*.30,.13,(-1)**i*.2),bell(Z['u']-.2+i*.30,PENTA[i%9],.035,.9,-.2,.9)) for i in range(n)];chord(Z['f']+.1,[293.7,440,587.3,739.9],.06,2.2,.06)
Z=T['off14'];hum(Z['a'],Z['e'],82.4,.05);gait(Z['a']+.1,Z['e'],.95,.13);tick(Z['o'],700,.12);tone(Z['o'],.6,660,110,.04,3,.01,.4,0,.4);chord(Z['o']+.7,[293.7,440,587.3],.045,2.0,.10)
Z=T['grow14'];hum(Z['a'],Z['e'],73.4,.06);n=22;[bell(Z['o']-.1+i*(Z['e']-Z['o']-.4)/n,PENTA[(i*2)%9]*(1+(i>11)),.030,1.3,-.6+1.2*i/n,.95) for i in range(n)];whoosh(Z['o'],Z['e']-Z['o'],240,1000,.13,(-.5,.5),.7,.5)
Z=T['not14'];wind(Z['a'],Z['e'],.10);hum(Z['a'],Z['e'],65.4,.06);bell(Z['n']+.1,440,.045,2.4,0,.95);tone(Z['t'],1.2,196,164.8,.025,2,.4,.7,0,.6)
Z=T['cup14'];hum(Z['a'],Z['e'],98,.045);[zap(Z['h']-.3+i*.2,.14,.022,.4) for i in range(3)];think(Z['h']-.1,5,.12,.045,.6,0);tick(Z['c'],1500,.09);put(Z['c'],bp(nz(.12),1800,5200)*np.exp(-ar(.12)*40),.07,.1,.2);chord(Z['c']+.15,[440,587.3,880],.06,2.2,.06)
Z=T['finale14'];wind(Z['a'],Z['e'],.05);think(Z['a']+.3,5,.10,.05);tone(Z['f']-.25,.3,180,300,.04,3,.03,.1,0,.2);boom(Z['f']+.35,.40,50,1.0);chord(Z['f']+.38,[293.7,440,587.3,880],.07,2.4,.05);whoosh(Z['l']-.5,1.3,250,1200,.16,(0,0),.5,.6);rubble(Z['b']-.6,.8,.06,18);tone(Z['b'],1.2,220,196,.035,2,.1,.8,-.4,.6)
Z=T['next14'];hum(Z['a'],Z['e'],61.7,.08);wind(Z['a'],Z['e'],.05);boom(Z['o']-.05,.36,44,1.1);whoosh(Z['o']-.2,1.9,200,1500,.20,(-.5,.5),.6,.6);n=26;[bell(Z['o']+i*.07,PENTA[(i*3)%9]*(1 if i<12 else 2),.030,1.3,-.8+1.6*((i*7)%n)/n,.95) for i in range(n)];chord(Z['f']+.2,[293.7,440,587.3,880],.06,2.4,.06)
# ---- music
seg('Investigations',.1,A('run14')+.2,8,-.8,.3,.4);seg('Frost_Waltz',A('run14'),A('title14')+.1,24,-.7,.3,.3);seg('Floating_Cities',A('title14'),A('cord14')+.3,2,.2,.3,.6);seg('Dreams_Become_Real',A('cord14'),A('bike14')+.2,40,-.6,.4,.5)
seg('Long_Note_Two',A('bike14'),A('alone14')+.2,28,-.4,.6,.4);seg('Echoes_of_Time_v2',A('alone14'),T['wall14']['i']+.1,4,-.6,.4,.2);seg('Investigations',A('zap14'),A('bridge14')+.2,54,-.7,.3,.3);seg('Frost_Waltz',A('bridge14'),A('whisper14')+.2,60,-.7,.3,.3)
seg('Investigations',A('whisper14'),A('leap14')+.2,8,-.8,.3,.3);seg('Floating_Cities',A('leap14'),A('one14')+.2,30,-.5,.3,.4);seg('Impact_Prelude',A('one14'),T['fall14']['c']-.05,40,-.6,.4,.1);seg('Heroic_Age',T['fall14']['c']+.7,A('off14')+.3,56,.8,.9,.9)
seg('Dreams_Become_Real',A('off14'),A('not14')+.2,160,-.5,.5,.5);seg('Long_Note_Two',A('not14'),A('cup14')+.2,60,-.4,.5,.5);seg('Ascending_the_Vale',A('cup14'),A('next14')+.3,60,.4,.6,1.0);seg('Dreams_Become_Real',A('next14')-.1,E,40,-.5,.7,.6)
finish()
