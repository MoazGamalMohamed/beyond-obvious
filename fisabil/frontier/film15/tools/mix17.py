"""mix17.py (film 15, a forest made of dust):  RR=/tmp/w/r17 FF=/tmp/w/u15 python mix17.py
The idea of this sound track: the page has a small music box of four notes, soft and a little lost. The clay is one warm low wooden note. While the clay holds the page, the music box is muffled and slow. When the hands open it rings out freely, and at the end the whole forest sings the same four notes."""
from snd import *
BOX=[587.3,739.9,880,1174.7]
def box(t,n=4,dt=.17,g=.05,p=0,o=1): [bell(t+i*dt,BOX[i]*o,g,1.3,p+.12*(i-1.5),.9) for i in range(n)]
def wood(t,g=.16,p=0,f=98): boom(t,g*.8,f*.8,.35);tone(t,.5,f*2,f*2,g*.35,3,.01,.4,p,.3)
def paper(t,g=.05,p=0,d=.22): put(t,bp(nz(d),2400,8000)*np.sin(np.pi*np.minimum(1,ar(d)/d))**2,g,p,.15)
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def hop(t,p=0,g=.07): boing(t-.08,g,330,p)
def bird(t,p=0,g=.028): [tone(t+i*.13,.11,1700+260*(i%3),2300-180*(i%2),g,3,.01,.05,p,.5) for i in range(4)]
def honk(t,p=0,g=.030): [tone(t+i*.30,.17,330+30*i,300,g,6,.02,.08,p,.5) for i in range(2)]
def trump(t,g=.09): tone(t,.22,196,392,g*.7,6,.03,.05,0,.4);tone(t+.2,.95,392,349,g,6,.05,.55,0,.6)
def tread(t,g=.24): boom(t,g,48,.5);rubble(t+.02,.25,g*.12,8)
def walk(a,b,w,g=.22): dt=np.pi/2/w;[tread(a+i*dt,g*(1 if i%2 else .75)) for i in range(1,int((b-a)/dt)+1)]
def sparkle(t,n=14,d=1.1,g=.030): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
Z=T['ice15'];wind(Z['a'],Z['e'],.26);hum(Z['a'],Z['e'],73.4,.04);rubble(Z['r'],.7,.05,9)
Z=T['under15'];wind(Z['a'],Z['i'],.12);whoosh(Z['i']-.3,1.8,900,160,.22,(0,0),.5,.5);hum(Z['i'],Z['e'],61.7,.08);sparkle(Z['g']-.2,18,1.8,.030)
Z=T['page15'];hum(Z['a'],Z['e'],73.4,.05);box(Z['a']+.1);paper(Z['w'],.06);box(Z['q2']+.05,2,.24,.04)
Z=T['title15'];boom(Z['a']+.35,.54,40,1.3);whoosh(Z['a'],1.2,900,160,.22,(0,0),.35);chord(Z['a']+.6,[293.7,440,587.3,880],.05,1.6,.10);box(Z['a']+1.0,4,.13,.055)
Z=T['book15'];hum(Z['a'],Z['e'],98,.05);[paper(Z['b']-.2+i*.16,.05,-.4+.2*(i%5)) for i in range(7)];sparkle(Z['w'],14,1.2,.032)
Z=T['step15'];wind(Z['a'],Z['e'],.05);walk(Z['a'],Z['e'],2.6,.24);[paper(Z['p']-.2+i*.28,.045,(-1)**i*.4) for i in range(5)];bird(Z['a']+.5,-.6)
Z=T['tear15'];hum(Z['a'],Z['e'],65.4,.07);[(put(Z['t']-.05+i*.33,bp(nz(.24),1500,6000)*np.minimum(1,ar(.24)*30)*(.6+.4*np.sign(np.sin(2*np.pi*70*ar(.24)))),.06,(-1)**i*.4,.2)) for i in range(4)];n=9;[bell(Z['m']+i*.17,PENTA[8-i],.030*(1-i/12),1.2,-.4+.1*i,.95) for i in range(n)]
Z=T['road15'];hum(Z['a'],Z['e'],82.4,.05);[(tick(Z['a']+.35+i*.42,700+30*i,.05,-.5+.1*i)) for i in range(int((Z['m']-Z['a']-.4)/.42))];boom(Z['m']+.02,.34,50,.9)
Z=T['wall15'];wind(Z['a'],Z['e'],.08);boom(Z['i']+.04,.70,36,1.3);rubble(Z['i']+.08,.9,.13,30)
Z=T['dig15'];wind(Z['a'],Z['e'],.18);[rubble(Z['a']+.5+i*.9,.35,.07,12) for i in range(int((Z['e']-Z['a']-.5)/.9))];[tick(Z['s']+i*.22,520,.07,.2) for i in range(2)]
Z=T['search15'];hum(Z['a'],Z['e'],98,.045);[bell(Z['a']+.3+i*.31,PENTA[(i*3)%7],.028,.9,-.3+.6*(i%2),.9) for i in range(int((Z['n']-Z['a']-.3)/.31))];tone(Z['n']+.1,.7,392,262,.03,3,.05,.4,.1,.4)
Z=T['fail15'];[ (tone(t-.1,.30,220+40*i,330+40*i,.030,3,.03,.1,-.3+.2*i,.2) if i%2==0 else (tone(t,.5,262-20*i,150,.04,4,.02,.3,-.3+.2*i,.3),boom(t+.05,.22,60,.5))) for i,t in enumerate(Z['f'])];hum(Z['a'],Z['e'],73.4,.04)
Z=T['held15'];hum(Z['a'],Z['e'],61.7,.08);box(Z['a']+.1,4,.24,.030,0,.5);[wood(Z['h']+.05+i*.16,.14) for i in range(2)]
Z=T['clay15'];hum(Z['a'],Z['e'],73.4,.06);wood(Z['a']+.12,.18);wood(Z['n'],.18,0,87.3);box(Z['q2'],2,.26,.028)
Z=T['magnet15'];hum(Z['a'],Z['e'],98,.05);[wood(Z['h']-.45+i*.10,.09,-.7+1.4*((i*7)%15)/15,110+12*(i%5)) for i in range(15)];tone(Z['m']-.1,1.2,220,330,.028,4,.2,.6,0,.5)
Z=T['shield15'];whoosh(Z['a'],Z['h']-Z['a'],300,1700,.24,(-.7,.7),.5,.5);wind(Z['a'],Z['h'],.16);hum(Z['a'],Z['e'],65.4,.06);[wood(Z['h']-.35+i*.07,.10,-.8+1.6*((i*5)%14)/14,90+8*(i%6)) for i in range(14)]
Z=T['key15'];hum(Z['a'],Z['e'],98,.045);[tick(Z['y']-.4+i*.2,900+40*i,.045,-.3+.06*i) for i in range(max(1,int((Z['k']-Z['y'])/.2)))];chord(Z['k']-.05,[440,587.3,880],.06,2.0,.07);sparkle(Z['k'],12,.9,.030)
Z=T['soap15'];n=int((Z['e']-Z['a'])/.24);[put(Z['a']+.1+i*.24,bp(nz(.18),900,3600)*np.sin(np.pi*ar(.18)/.18)**2,.045,(-1)**i*.25,.1) for i in range(n)];[pop(Z['o']+i*.17,520+90*((i*5)%7),.045,-.5+((i*3)%7)/7) for i in range(int((Z['e']-Z['o'])/.17))]
Z=T['free15'];hum(Z['a'],Z['e'],98,.05);wood(Z['a']+.1,.15);wood(Z['o'],.18,0,110);whoosh(Z['o'],1.6,300,1500,.12,(0,0),.5,.6);box(Z['o']+.5,4,.15,.055);box(Z['o']+1.2,4,.12,.04,0,2)
Z=T['swarm15'];boom(Z['n']-.5,.40,50,1.1);whoosh(Z['n']-.6,Z['e']-Z['n']+.8,240,2400,.26,(-.6,.6),.45,.6);n=40;[bell(Z['n']-.45+i*(Z['e']-Z['n']+.2)/n,PENTA[(i*5)%9]*(1+(i%3==0)),.026,1.0,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];[paper(Z['n']-.4+i*.11,.03,(-1)**i*.6,.18) for i in range(16)]
Z=T['match15'];hum(Z['a'],Z['e'],110,.045);n=int((Z['e']-Z['a']-.5)/.12);[(tick(Z['a']+.3+i*.12,1300+110*((i*7)%5),.030,-.7+1.4*((i*5)%n)/n),bell(Z['a']+.3+i*.12,PENTA[(i*4)%9],.020,.8,-.7+1.4*((i*5)%n)/n,.9) if i%3==0 else None) for i in range(n)]
Z=T['three15'];[ (whoosh(p-.55,.6,1800,400,.08,(0,0),.7,.2),pop(p+.02,380+80*i,.11,-.4+.4*i),bell(p+.05,BOX[i],.06,1.4,-.4+.4*i,.9)) for i,p in enumerate(Z['p'])];hop(Z['p'][1]+.45,0,.06);honk(Z['p'][2]+.45,.4);sparkle(Z['p'][2]+.5,10,.8,.028)
Z=T['shadow15'];wind(Z['a'],Z['e'],.12);hum(Z['a'],Z['e'],55,.08);walk(Z['a'],Z['e'],2.6,.34)
Z=T['mast15'];wind(Z['a'],Z['e'],.07);walk(Z['a'],Z['e'],2.7,.30);trump(Z['m']+.62,.075);chord(Z['m'],[293.7,440,587.3],.055,2.0,.07)
Z=T['fall15'];c=Z['c'];boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);whoosh(Z['g']-.2,1.8,240,1800,.20,(-.6,.6),.6,.6);chord(Z['x']+.1,[293.7,440,587.3,739.9,880],.075,2.4,.05);box(Z['x']+.35,4,.13,.055);trump(Z['x']+.7,.05);sparkle(Z['x']+1.2,14,1.2,.028)
Z=T['forest15'];wind(Z['a'],Z['e'],.06);whoosh(Z['a'],Z['e']-Z['a'],260,900,.10,(-.4,.4),.5,.5);[bird(Z['a']+.3+i*1.15,-.7+.45*(i%4),.024) for i in range(int((Z['e']-Z['a'])/1.15))];honk(Z['a']+1.1,.3,.022);honk(Z['n'],.6,.018)
Z=T['night15'];wind(Z['a'],Z['e'],.10);walk(Z['a'],Z['e'],2.4,.16);[tone(Z['a']+.3+i*1.2,1.6,440+110*(i%3),495+110*(i%3),.016,2,.6,.8,-.5+.4*(i%3),.9) for i in range(int((Z['e']-Z['a'])/1.2))]
Z=T['unique15'];wind(Z['a'],Z['e'],.08);put(Z['a'],bp(nz(Z['e']-Z['a']),400,1400)*np.minimum(1,ar(Z['e']-Z['a'])),.018,0,.3);[honk(Z['a']+.6+i*1.3,-.4+.4*i,.020) for i in range(3)];chord(Z['n'],[293.7,440,587.3],.045,2.2,.10)
Z=T['warm15'];bird(Z['a']+.3,-.5,.02);wind(Z['n']-.6,Z['e'],.16);n=int((Z['e']-Z['w'])/.21);[pop(Z['w']+i*.21,760+120*((i*5)%5),.030,-.5+((i*3)%7)/7) for i in range(n)];put(Z['w']-.2,bp(nz(Z['e']-Z['w']+.2),500,2200)*np.linspace(0,1,len(ar(Z['e']-Z['w']+.2))),.022,0,.3)
Z=T['future15'];wind(Z['a'],Z['e'],.07);[paper(Z['p']-.3+i*.4,.03,-.6+.3*i) for i in range(5)];[bell(Z['a']+.5+i*.45,BOX[i%4]*.5*(1+(i>3)),.030,1.4,-.3+.1*i,.95) for i in range(7)];tone(Z['t']+.1,.9,440,587.3,.024,3,.1,.5,0,.5)
Z=T['thanks15'];wind(Z['a'],Z['e'],.05);box(Z['a']+.1);wood(Z['h']+.5,.20);box(Z['q2']+.1,4,.14,.05);chord(Z['q2']+.2,[293.7,440,587.3],.05,2.0,.06)
Z=T['feet15'];wind(Z['a'],Z['u'],.08);[tread(Z['a']+.2+i*.5,.10) for i in range(2)];whoosh(Z['u']-.2,Z['s']-Z['u']+.9,700,160,.16,(0,0),.5,.5);hum(Z['s']-.4,Z['e'],61.7,.07);sparkle(Z['s']-.1,24,Z['e']-Z['s'],.026)
Z=T['finale15'];bird(Z['a']+.2,-.5,.022);box(Z['a']+.3,4,.13,.05);trump(Z['l']+.15,.05);whoosh(Z['l']-.6,1.3,250,1200,.16,(0,0),.5,.6);boom(Z['l']+.35,.36,50,1.0);chord(Z['l']+.38,[293.7,440,587.3,880],.07,2.4,.05);[pop(Z['p']-.6+i*.05,420+30*(i%8),.03,.4) for i in range(16)]
Z=T['next15'];hum(Z['a'],Z['e'],61.7,.08);t=Z['a']+.65;d=.62
while t<Z['e']-.4: tick(t,900,.05,-.2);[tick(t+.07+i*.045,1100+90*i,.028,-.2+.1*i) for i in range(4)];bell(t+.1,PENTA[int(t*7)%9],.035,1.0,.2,.9);t+=d;d=max(.30,d*.95)
whoosh(Z['c']-.3,Z['e']-Z['c']+.4,200,1500,.20,(-.5,.5),.7,.6);boom(Z['c'],.36,44,1.1);chord(Z['e']-1.6,[293.7,440,587.3,880],.055,2.2,.06)
# ---- music
seg('Investigations',.1,A('under15')+.2,8,-.8,.3,.4);seg('Frost_Waltz',A('under15'),A('title15')+.1,24,-.7,.3,.3);seg('Floating_Cities',A('title15'),A('tear15')+.3,2,.2,.3,.6);seg('Long_Note_Two',A('tear15'),A('road15')+.2,28,-.4,.4,.4)
seg('Echoes_of_Time_v2',A('road15'),T['wall15']['i']+.1,4,-.5,.4,.2);seg('Investigations',A('dig15'),A('held15')+.2,54,-.7,.3,.3);seg('Frost_Waltz',A('held15'),A('magnet15')+.2,60,-.6,.3,.3);seg('Dreams_Become_Real',A('magnet15'),A('key15')+.2,40,-.6,.4,.4)
seg('Floating_Cities',A('key15'),A('swarm15')+.2,30,-.4,.3,.3);seg('Investigations',A('swarm15'),A('shadow15')+.2,8,-.6,.3,.3);seg('Impact_Prelude',A('shadow15'),T['fall15']['c']-.05,40,-.6,.4,.1);seg('Heroic_Age',T['fall15']['c']+.7,A('night15')+.3,56,.8,.9,.9)
seg('Dreams_Become_Real',A('night15'),A('warm15')+.2,160,-.5,.5,.5);seg('Long_Note_Two',A('warm15'),A('thanks15')+.2,60,-.4,.5,.5);seg('Ascending_the_Vale',A('thanks15'),A('next15')+.3,60,.4,.6,1.0);seg('Dreams_Become_Real',A('next15')-.1,E,40,-.5,.7,.6)
finish()
