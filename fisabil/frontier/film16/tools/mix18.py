"""mix18.py (film 16, a puzzle inside your body):  RR=/tmp/w/r18 FF=/tmp/w/f16 python mix18.py
The idea of this sound track: every bead is a small note. The thread is a row of single notes that do not fit together; the right shape is the moment when the same notes sound at once as one warm chord. The machines inside the body hum and tick like soft clockwork."""
from snd import *
B5=[293.7,440,587.3,739.9,880]
def bead(t,i,g=.03,p=0): bell(t,PENTA[i%9]*(1 if i%2 else 2),g,.8,p,.9)
def row(a,b,n,g=.03,seed=3): [bead(a+(b-a)*i/n,(i*seed)%9,g,-.6+1.2*((i*5)%n)/n) for i in range(n)]
def lock(t,g=.07): chord(t,B5,g,2.4,.03)
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def hop(t,p=0,g=.07): boing(t-.08,g,330,p)
def clock(a,b,dt=.30,g=.035): [(tick(a+i*dt,700+260*(i%2),g,-.3+.6*(i%2))) for i in range(max(0,int((b-a)/dt)))]
def bub(a,b,dt=.5,g=.03): [pop(a+i*dt,380+110*((i*5)%5),g,-.6+1.2*((i*3)%7)/7) for i in range(max(0,int((b-a)/dt)))]
def sparkle(t,n=14,d=1.1,g=.030): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def crowd(t,d=1.6,g=.05): put(t,bp(nz(d),500,2600)*np.sin(np.pi*np.minimum(1,ar(d)/d))*(.75+.25*np.sin(2*np.pi*7*ar(d))),g,0,.3)
Z=T['body16'];wind(Z['a'],Z['e'],.08);hum(Z['a'],Z['e'],73.4,.05);whoosh(Z['e']-1.3,1.6,260,1800,.22,(0,0),.85,.3);[(boom(Z['a']+.5+i*.85,.14,54,.25),boom(Z['a']+.70+i*.85,.09,48,.25)) for i in range(max(1,int((Z['e']-Z['a']-.6)/.85)))]
Z=T['tiny16'];hum(Z['a'],Z['e'],98,.05);clock(Z['a']+.1,Z['e'],.20,.03);sparkle(Z['a'],22,Z['e']-Z['a']-.3,.026);bub(Z['a'],Z['e'],.45)
Z=T['air16'];hum(Z['a'],Z['e'],110,.05);[bell(Z['c']-.15+i*.22,B5[i],.055,1.4,(-.5,.5,-.4,.5)[i],.9) for i in range(4)];bub(Z['a'],Z['e'],.6)
Z=T['muscle16'];hum(Z['a'],Z['e'],73.4,.06);n=int((Z['e']-Z['a'])/.165);[tone(Z['a']+i*.165,.13,130+18*(i%4),110,.035,4,.02,.06,-.5+(i%5)*.25,.2) for i in range(n)]
Z=T['me16'];hum(Z['a'],Z['e'],98,.04);hop(Z['a']+.15,0,.06);row(Z['l']-.2,Z['e']-.1,12,.030,4)
Z=T['title16'];boom(Z['a']+.1,.54,40,1.3);whoosh(Z['a'],1.0,900,160,.20,(0,0),.35);row(Z['a']+.25,Z['a']+1.5,14,.035,5);lock(Z['a']+1.55,.06)
Z=T['string16'];hum(Z['a'],Z['e'],82.4,.05);n=int((Z['e']-Z['a']-.2)/.105);[bead(Z['a']+.15+i*.105,(i*4)%9,.026,.3-.5*i/n) for i in range(n)];[tick(Z['a']+.15+i*.21,520,.035,.4) for i in range(n//2)]
Z=T['self16'];hum(Z['a'],Z['e'],98,.05);n=20;[bead(Z['a']+.2+(Z['d']-Z['a']-.2)*(i/n)**.8,(i*5)%9,.030,-.6+1.2*i/n) for i in range(n)];whoosh(Z['f'],Z['d']-Z['f']+.3,300,1500,.12,(-.5,.5),.8,.5);lock(Z['d']+.12,.08)
Z=T['shape16'];hum(Z['a'],Z['e'],73.4,.05);bell(Z['s'],587.3,.05,1.8,0,.9);row(Z['l'],Z['w']+.2,9,.030,2);tone(Z['w']-.15,1.0,392,131,.045,2,.03,.6,0,.4);boom(Z['w']+.5,.20,55,.7)
Z=T['years16'];hum(Z['a'],Z['e'],82.4,.045);n=22;[tick(Z['a']+.35+(Z['o']-Z['a']-.3)*i/n,900+(i%2)*160,.050,-.4) for i in range(n)];[bead(Z['a']+.4+(Z['o']-Z['a']-.3)*i/11,i,.026,.4) for i in range(11)];bell(Z['o'],880,.055,2.0,.3,.9)
Z=T['ways16'];whoosh(Z['a'],Z['e']-Z['a'],240,1500,.18,(-.5,.5),.7,.5);n=int((Z['e']-Z['a']-.2)/.07);[bead(Z['a']+.1+i*.07,(i*i+3*i)%9,.012+.018*i/n,-.9+1.8*((i*7)%n)/n) for i in range(n)]
Z=T['age16'];hum(Z['a'],Z['e'],55,.09);t=Z['a']+.1;d=.22
while t<Z['e']-.15: tick(t,1000+90*(int(t*31)%6),.038,-.4+.8*(int(t*17)%5)/5);t+=d;d=max(.055,d*.955)
[tone(Z['n']+.5+i*.38,1.0,880-60*i,440-30*i,.018,2,.02,.8,-.7+.23*i,.7) for i in range(int((Z['e']-Z['n']-.6)/.38))]
Z=T['wall16'];wind(Z['a'],Z['e'],.08);boom(Z['i']+.04,.70,36,1.3);rubble(Z['i']+.08,.9,.13,30)
Z=T['please16'];hum(Z['a'],Z['e'],61.7,.07);[bell(Z['a']+.2+i*.75,[587.3,493.9,440,587.3,739.9][i%5],.026,1.6,0,.97) for i in range(int((Z['e']-Z['a'])/.75))]
Z=T['race16'];crowd(Z['a'],Z['e']-Z['a'],.045);[tick(Z['r']-1.1+i*.3,900,.07) for i in range(2)];tick(Z['r']-.5,1700,.11);n=int((Z['e']-Z['r']+.4)/.12);[boom(Z['r']-.4+i*.12,.055,95+10*(i%4),.10) for i in range(n)]
Z=T['half16'];crowd(Z['a'],1.6,.030);n=int((Z['h']-Z['a']-.6)/.13);[boom(Z['a']+i*.13,.050,95+10*(i%4),.10) for i in range(n)];[(boom(Z['h']-.55+i*.22,.17,62,.35),row(Z['h']-.5+i*.22,Z['h']-.2+i*.22,5,.022,2)) for i in range(4)];tone(Z['h']+.2,1.0,330,196,.035,3,.05,.6,0,.4)
Z=T['kin16'];wind(Z['a'],Z['e'],.06);[bell(Z['k']-.25+i*.26,B5[i],.055,1.5,-.5+.33*i,.9) for i in range(4)];[tone(Z['a']+.3+i*.13,.11,1700+260*(i%3),2200,.022,3,.01,.05,-.6,.5) for i in range(4)]
Z=T['family16'];hum(Z['a'],Z['e'],98,.05);[pop(Z['a']+.15+i*.07,340+45*i,.055,-.7+.17*i) for i in range(9)];[hop(Z['c']-.1+i*.42,0,.03) for i in range(2)]
Z=T['pair16'];hum(Z['a'],Z['e'],73.4,.05);[(bell(Z['p']-.1+i*.22,587.3,.05,1.0,-.6,.9),bell(Z['q']-.1+i*.22,880,.05,1.2,.6,.9)) for i in range(4)];whoosh(Z['p'],Z['q']-Z['p']+.3,500,1500,.09,(-.6,.6),.5,.4)
Z=T['touch16'];hum(Z['a'],Z['e'],98,.05);n=14;[bead(Z['a']+.25+(Z['t']-Z['a']-.3)*i/n,(i*5)%9,.026,-.5+i/n) for i in range(n)];bell(Z['t']+.1,587.3,.07,1.8,-.2,.9);bell(Z['t']+.1,880,.07,1.8,.2,.9)
Z=T['teach16'];hum(Z['a'],Z['e'],82.4,.05);n=int((Z['e']-Z['a']-.2)/.13);[tick(Z['a']+.1+i*.13,1200+130*((i*7)%5),.032,-.5+.9*((i%8)/8)) for i in range(n)];[bell(Z['l']-.3+i*.12,B5[i],.045,1.5,0,.9) for i in range(5)]
Z=T['learn16'];hum(Z['a'],Z['e'],73.4,.06);whoosh(Z['a'],Z['e']-Z['a'],260,900,.13,(-.7,.7),.5,.6);row(Z['a']+.1,Z['e']-.2,int((Z['e']-Z['a'])/.10),.022,4)
Z=T['again16'];crowd(Z['a'],Z['e']-Z['a'],.05);[boom(Z['a']+.3+i*.62,.13,52,.3) for i in range(int((Z['y']-Z['a']-.4)/.62))];boom(Z['y']-.1,.40,46,1.0);bell(Z['y'],880,.05,2.0,0,.9)
Z=T['curl16'];hum(Z['a'],Z['e'],110,.05);n=int((Z['e']-Z['c']-.1)/.085);[bell(Z['c']-.2+i*.085,PENTA[min(8,i*9//n)]*(1+(i%2)),.030,1.0,-.6+1.2*((i*5)%n)/n,.9) for i in range(n)];whoosh(Z['c']-.3,Z['e']-Z['c'],260,2000,.18,(-.5,.5),.9,.4)
Z=T['fall16'];c=Z['c'];boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);lock(c+.05,.085);sparkle(Z['x']-.2,18,1.4,.030)
Z=T['atom16'];hum(Z['a'],Z['e'],98,.05);whoosh(Z['a'],Z['x']-Z['a']+.1,400,1400,.14,(-.6,.6),.8,.3);tick(Z['x'],1500,.10);lock(Z['x']+.02,.065)
Z=T['ten16'];hum(Z['a'],Z['e'],65.4,.07);clock(Z['a']+.2,Z['o']-.5,.5,.045);whoosh(Z['o']-.5,1.4,300,1600,.15,(0,0),.6,.6);lock(Z['o']+.1,.06)
Z=T['open16'];hum(Z['a'],Z['e'],73.4,.06);n=44;[bell(Z['a']+.1+i*(Z['o']-Z['a'])/n,PENTA[(i*5)%9]*(1+(i%3==0)),.026,1.0,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];whoosh(Z['a'],Z['o']-Z['a']+.8,240,2000,.20,(-.6,.6),.6,.6);chord(Z['o'],[293.7,440,587.3],.055,2.2,.08)
Z=T['new16'];hum(Z['a'],Z['e'],98,.045);n=int((Z['n']-1.0-Z['a'])/.10);[(bead(Z['a']+.1+i*.10,(i*4)%9,.028,-.6+1.2*i/n),put(Z['a']+.1+i*.10,bp(nz(.07),1500,5000)*np.exp(-ar(.07)*40),.022,-.6+1.2*i/n,.1)) for i in range(n)];whoosh(Z['n']-1.0,1.2,300,1500,.12,(.4,0),.7,.4);lock(Z['n']+.2,.07)
Z=T['catch16'];hum(Z['a'],Z['e'],65.4,.06);put(Z['a']+.1,bp(nz(max(.4,Z['c']-Z['a'])),3500,8000)*np.hanning(len(ar(max(.4,Z['c']-Z['a'])))),.030,.5,.2);tick(Z['c']+.08,900,.12);boom(Z['c']+.08,.26,70,.5);chord(Z['c']+.12,[440,587.3,880],.05,1.8,.05)
Z=T['mouse16'];n=int((Z['e']-Z['a']-.2)/.16);[tick(Z['a']+.1+i*.16,1900+300*(i%3),.022,(-.4,.4)[i%2]) for i in range(n)];[tone(Z['m']+.05+i*.17,.10,1500+300*i,2100,.026,2,.01,.05,0,.3) for i in range(3)];hop(Z['m']+.02,0,.05);hop(Z['m']+.47,0,.04)
Z=T['judge16'];hum(Z['a'],Z['e'],82.4,.045);clock(Z['a']+.1,Z['l']-.5,.24,.03);[bell(Z['l']-.05+i*.09,PENTA[4+i%5]*2,.026,1.2,.3,.9) for i in range(7)];tick(Z['l'],1500,.08)
Z=T['how16'];hum(Z['a'],Z['e'],55,.08);whoosh(Z['a']+.2,Z['q']-Z['a'],900,220,.17,(-.5,.2),.5,.6);[(bead(Z['a']+.3+i*.16,8-(i*2)%9,.028,-.6+.05*i)) for i in range(int((Z['q']-Z['a']-.3)/.16))];tone(Z['q']+.2,.9,294,440,.025,3,.1,.5,0,.6)
Z=T['job16'];hum(Z['a'],Z['e'],110,.05);bub(Z['a'],Z['e'],.6);whoosh(Z['c']-.55,.7,1500,400,.09,(.5,0),.7,.3);pop(Z['c']+.12,460,.10);lock(Z['c']+.2,.065)
Z=T['breath16'];wind(Z['a'],Z['e'],.07);put(Z['b']-.4,bp(nz(1.5),500,1900)*np.sin(np.pi*ar(1.5)/1.5)**1.5,.060,0,.25);sparkle(Z['m']-.1,24,max(1,Z['e']-Z['m']-.3),.026);[(boom(Z['m']+i*.85,.12,54,.25),boom(Z['m']+.2+i*.85,.08,48,.25)) for i in range(max(1,int((Z['e']-Z['m'])/.85)))]
Z=T['finale16'];wind(Z['a'],Z['e'],.05);whoosh(Z['l']-.5,1.3,250,1200,.16,(0,0),.5,.6);boom(Z['l']+.3,.38,50,1.0);lock(Z['l']+.33,.07)
Z=T['next16'];hum(Z['a'],Z['e'],61.7,.08);[boom(Z['b']+i*.42,.12,95,.2) for i in range(max(1,int((Z['g']-.6-Z['b'])/.42)))];whoosh(Z['g']-.7,1.9,1400,240,.20,(-.5,.5),.5,.7);[bell(Z['g']-.3+i*.10,PENTA[(i*3)%9],.030,1.6,-.6+.1*i,.97) for i in range(12)];tone(Z['g'],1.4,330,440,.028,2,.4,.7,.3,.7);chord(Z['w']+.2,[293.7,440,587.3,880],.055,2.4,.08)
# ---- music
seg('Investigations',.1,A('me16')+.2,8,-.8,.3,.4);seg('Frost_Waltz',A('me16'),A('title16')+.1,24,-.7,.3,.3);seg('Floating_Cities',A('title16'),A('shape16')+.3,2,.2,.3,.6);seg('Long_Note_Two',A('shape16'),A('years16')+.2,28,-.4,.4,.4)
seg('Dreams_Become_Real',A('years16'),A('ways16')+.2,40,-.6,.4,.4);seg('Echoes_of_Time_v2',A('ways16'),T['wall16']['i']+.1,4,-.5,.4,.2);seg('Long_Note_Two',A('please16'),A('race16')+.2,60,-.5,.3,.3);seg('Investigations',A('race16'),A('kin16')+.2,54,-.6,.3,.3)
seg('Frost_Waltz',A('kin16'),A('teach16')+.2,60,-.6,.3,.3);seg('Floating_Cities',A('teach16'),A('again16')+.2,30,-.4,.3,.3);seg('Impact_Prelude',A('again16'),T['fall16']['c']-.05,40,-.6,.4,.1);seg('Heroic_Age',T['fall16']['c']+.7,A('ten16')+.3,56,.8,.9,.9)
seg('Floating_Cities',A('ten16'),A('catch16')+.2,60,-.3,.5,.4);seg('Dreams_Become_Real',A('catch16'),A('how16')+.2,160,-.5,.5,.5);seg('Long_Note_Two',A('how16'),A('job16')+.2,60,-.4,.5,.5);seg('Ascending_the_Vale',A('job16'),A('next16')+.3,60,.4,.6,1.0);seg('Dreams_Become_Real',A('next16')-.1,E,40,-.5,.7,.6)
finish()
