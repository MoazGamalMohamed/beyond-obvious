"""mix20.py (film 18, the map of a brain):  RR=/tmp/w/r20 FF=/tmp/w/x18 python mix20.py
The idea of this sound track: every nerve cell has one tiny bell. One cell is one bell, a forest is a shower of them, and when the sugar arrives the bells play a tune by themselves."""
from snd import *
B5=[293.7,440,587.3,739.9,880]
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def hop(t,p=0,g=.07): boing(t-.08,g,330,p)
def buzz(a,d,f=205,g=.030,p=0):
    x=ar(d);put(a,np.sign(np.sin(2*np.pi*(f+14*np.sin(2*np.pi*5*x))*x))*.5*np.sin(np.pi*x/d)**.6*(.8+.2*np.sin(2*np.pi*28*x)),g,p,.15)
def sparkle(t,n=14,d=1.1,g=.030): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def cells(a,b,dt=.09,g=.020): n=max(1,int((b-a)/dt));[bell(a+i*dt,PENTA[(i*7)%9]*(1+(i%2)),g*(.6+.4*((i*5)%7)/7),.9,-.9+1.8*((i*5)%13)/13,.9) for i in range(n)]
def lock(t,g=.07): chord(t,B5,g,2.4,.03)
def paper(t,g=.06,p=0): put(t,bp(nz(.16),1600,5200)*np.exp(-ar(.16)*22),g,p,.12)
def pen(a,b,g=.030): [put(a+i*.24,bp(nz(.2),2200,6000)*np.sin(np.pi*ar(.2)/.2),g*(.7+.3*(i%2)),-.1+.2*(i%2),.1) for i in range(max(1,int((b-a)/.24)))]
Z=T['catch18'];buzz(Z['a']+.05,.8,205,.036,-.3);hum(Z['a'],Z['e'],98,.04);pop(Z['a']+.95,420,.05);whoosh(Z['r'],Z['e']-Z['r'],300,900,.10,(.5,0),.8,.3)
Z=T['slow18'];pad(Z['a'],Z['e']-Z['a'],[55,82.4],.12,.3,.3);whoosh(Z['a'],Z['e']-Z['a'],420,120,.18,(.5,-.1),.6,.5);[pop(Z['a']+.3+i*.55,190-12*i,.045,.2) for i in range(int((Z['e']-Z['a']-.3)/.55))]
Z=T['see18'];hum(Z['a'],Z['e'],73.4,.06);whoosh(Z['a'],.8,200,1400,.14,(0,0),.5,.5);cells(Z['a']+.2,Z['d'],.10,.020);bell(Z['d']+.02,587.3,.08,2.2,0,.93);chord(Z['d']+.05,[293.7,440,587.3],.06,2.0,.02)
Z=T['jump18'];buzz(Z['j']-.05,1.0,215,.045,-.4);whoosh(Z['j']+.15,.45,500,1700,.13,(.5,0),.7,.3);hop(Z['j']+.02,-.1,.07);boom(Z['j']+.55,.10,90,.3)
Z=T['seed18'];hum(Z['a'],Z['e'],82.4,.05);whoosh(Z['a'],Z['b']-Z['a']+.5,900,200,.13,(0,0),.4,.5);cells(Z['a'],Z['b'],.12,.014);[boom(Z['b']+.1+i*.09,.07,110-6*i,.25) for i in range(4)];bell(Z['b']+.6,1174.7,.045,1.8,0,.92)
Z=T['ask18'];hum(Z['a'],Z['e'],61.7,.07);bell(Z['m'],440,.05,2,-.3,.92);cells(Z['c'],Z['l'],.07,.020);sparkle(Z['l'],16,1.4,.024)
Z=T['wall18'];wind(Z['a'],Z['e'],.08);buzz(Z['a']+.1,max(.3,Z['i']-Z['a']-.1),205,.030,-.3);boom(Z['i']+.04,.70,36,1.3);rubble(Z['i']+.08,.9,.13,30)
Z=T['title18'];boom(Z['a']+.1,.54,40,1.3);whoosh(Z['a'],1.0,900,160,.20,(0,0),.35);cells(Z['a']+.3,Z['e']-.6,.08,.018);lock(Z['a']+.9,.06);buzz(Z['a']+1.6,.9,210,.020,.5)
Z=T['worm18'];hum(Z['a'],Z['e'],98,.05);[tone(Z['a']+.2+i*.62,.5,196+22*(i%3),240,.030,4,.1,.2,-.3+.2*(i%4),.4) for i in range(int((Z['e']-Z['a']-.4)/.62))];[pop(Z['n']-.2+i*.05,420+60*(i%6),.022,-.6+1.2*((i*7)%22)/22) for i in range(22)]
Z=T['pens18'];hum(Z['a'],Z['e'],98,.045);pen(Z['a']+.2,Z['m']-.2);[paper(Z['m']-.4+i*(Z['e']-Z['m']+.2)/20,.05,(-.5,.5)[i%2]) for i in range(20)]
Z=T['proud18'];hum(Z['a'],Z['e'],98,.045);pop(Z['a']+.1,560,.07);buzz(Z['a']+.1,.35,215,.022,.2);whoosh(Z['i']-.3,.8,250,1100,.11,(0,0),.6,.4);cells(Z['i'],Z['e'],.06,.016)
Z=T['tree18'];hum(Z['a'],Z['e'],73.4,.06);n=18;[bell(Z['a']+.2+i*(Z['h']-Z['a'])/n,PENTA[i%9]*(1+i//9),.022,1.2,-.6+1.2*i/n,.9) for i in range(n)];whoosh(Z['h']-.1,1.3,120,420,.20,(.8,.2),.6,.5);boom(Z['h']+.6,.22,46,1.0)
Z=T['lost18'];hum(Z['a'],Z['e'],55,.09);wind(Z['a'],Z['e'],.05);[tone(Z['a']+.5+i*1.0,.4,150,132,.026,5,.05,.15,(-.6,.6)[i%2],.3) for i in range(int((Z['e']-Z['a']-.6)))];bell(Z['g'],880,.05,2.2,.2,.93)
Z=T['slice18'];hum(Z['a'],Z['e'],73.4,.055);tone(Z['c']-.1,1.0,1200,900,.018,2,.1,.4,0,.5);whoosh(Z['c']-.1,1.2,1800,3200,.10,(-.6,.6),.5,.3);[paper(Z['n']-.2+i*.07,.045,-.7+1.4*i/22) for i in range(22)];lock(Z['n']+.1,.045)
Z=T['photo18'];hum(Z['a'],Z['e'],98,.045);n=int((Z['n']-Z['a'])/.24);[(tick(Z['a']+.15+i*.24,1500,.05,(-.4,.4)[i%2]),tick(Z['a']+.21+i*.24,900,.035,(-.4,.4)[i%2])) for i in range(max(1,n))];m=40;[tick(Z['n']+i*(Z['e']-Z['n']-.1)/m,1100+500*((i*7)%5)/5,.026,-.9+1.8*((i*11)%m)/m) for i in range(m)];whoosh(Z['n'],Z['e']-Z['n'],250,1500,.14,(0,0),.7,.5)
Z=T['follow18'];hum(Z['a'],Z['e'],73.4,.055);tone(Z['f'],Z['e']-Z['f'],294,440,.026,3,.3,.5,-.2,.5);n=int((Z['e']-Z['p']+.2)/.16);[bell(Z['p']-.2+i*.16,PENTA[i%9]*(1+(i%2)),.026,1.0,-.6+1.2*((i*3)%7)/7,.9) for i in range(n)]
Z=T['years18'];wind(Z['a'],Z['e'],.07);hum(Z['a'],Z['e'],61.7,.05);n=int((Z['e']-Z['a']-.2)/.5);[tick(Z['a']+.2+i*.5,(1050,820)[i%2],.055,-.4) for i in range(n)];k=26;[paper(Z['a']+.5+i*(Z['e']-Z['a']-.6)/k,.040,-.8+1.6*((i*7)%k)/k) for i in range(k)];boom(Z['n']+.05,.30,46,1.0)
Z=T['pc18'];hum(Z['a'],Z['e'],98,.045);pop(Z['a']+.08,520,.09);bell(Z['a']+.12,1174.7,.05,1.4,0,.9);n=int((Z['e']-Z['a']-.4)/.11);[paper(Z['a']+.35+i*.11,.032,(-.7,.7)[i%2]) for i in range(n)];[hop(Z['i']+.1+i*.52,0,.035) for i in range(2)]
Z=T['color18'];hum(Z['a'],Z['e'],98,.05);cells(Z['c'],Z['w']-.2,.05,.022);whoosh(Z['c'],Z['w']-Z['c'],300,1800,.10,(-.6,.6),.6,.4);tone(Z['w']+.05,.45,330,262,.05,3,.02,.25,.1,.3);tone(Z['w']+.42,.6,262,196,.05,3,.02,.35,.1,.3)
Z=T['wrong18'];hum(Z['a'],Z['e'],73.4,.055);tick(Z['c']+.12,2400,.09);put(Z['c']+.12,bp(nz(.10),1800,6500)*np.exp(-ar(.10)*40),.12,0,.15);tone(Z['c']+.2,.8,392,196,.030,3,.02,.4,.3,.4);whoosh(Z['g']-.45,.6,250,700,.09,(.6,0),.7,.3);pop(Z['g']+.62,240,.12);tone(Z['g']+.62,.35,180,120,.05,3,.01,.2,0,.2)
Z=T['sorry18'];hum(Z['a'],Z['e'],82.4,.045);tone(Z['a']+.15,.5,294,220,.035,3,.05,.3,0,.4);[hop(Z['a']+.5+i*.62,(-.3,.3)[i%2],.025) for i in range(int((Z['e']-Z['a']-.6)/.62))]
Z=T['crowd18'];hum(Z['a'],Z['e'],73.4,.06);n=44;[bell(Z['a']+.2+i*(Z['e']-Z['a']-.6)/n,PENTA[(i*5)%9]*(1+(i%2)),.020,1.0,-.9+1.8*((i*11)%n)/n,.9) for i in range(n)];whoosh(Z['m']-.3,2.0,220,1300,.13,(-.5,.5),.7,.6)
Z=T['fix18'];hum(Z['a'],Z['e'],98,.05);n=int((Z['e']-Z['a']-.2)/.13);[tick(Z['a']+.1+i*.13,900+300*((i*3)%4)/4,.018,-.7+1.4*((i*5)%7)/7) for i in range(n)];[bell(Z['o']+i*.42,PENTA[i%9]*(1+i//9),.034,1.4,-.5+1.0*(i%5)/5,.9) for i in range(max(1,int((Z['e']-Z['o']-.2)/.42)))];lock(Z['n']+.1,.05)
Z=T['hush18'];pad(Z['a'],Z['e']-Z['a'],[55,82.4],.12,.3,.3);whoosh(Z['a']+.1,Z['e']-Z['a'],150,1300,.18,(-.3,.3),.95,.1);[tick(Z['a']+.3+i*.33,500-40*(i%3),.05,-.5+.25*(i%5)) for i in range(int((Z['e']-Z['a']-.4)/.33))];buzz(Z['a']+.2,.9,205,.016,.1)
Z=T['full18'];c=Z['c']+.25;boom(c,.62,38,1.6);rubble(c+.05,1.6,.16,46);whoosh(c+.05,2.4,900,200,.26,(-.5,.5),.3,.6);n=46;[bell(c+.3+i*2.4/n,PENTA[(i*5)%9]*(1+(i%3==0)),.026,1.1,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];lock(Z['m']+.05,.075)
Z=T['num18'];hum(Z['a'],Z['e'],73.4,.06);cells(Z['a']+.1,Z['l'],.07,.020);cells(Z['l']-.2,Z['e'],.04,.018);bell(Z['n'],587.3,.05,2.0,-.2,.92);chord(Z['l']+.3,[293.7,440,587.3],.055,2.2,.08)
Z=T['me18'];hum(Z['a'],Z['e'],98,.045);pop(Z['h'],560,.08);sparkle(Z['h']+.05,10,1.0,.022);buzz(Z['h']+.2,.5,220,.024,.2)
Z=T['wire18'];wind(Z['a'],Z['e'],.06);buzz(Z['a']+.1,Z['e']-Z['a']-.2,205,.030,.1);tone(Z['p'],Z['n']-Z['p']+.7,220,660,.026,3,.2,.5,0,.4);[tick(Z['a']+.3+i*.12,1300,.018,-.5) for i in range(int((Z['n']-Z['a'])/.12))];lock(Z['n']+.35,.06)
Z=T['sugar18'];hum(Z['a'],Z['e'],61.7,.06);whoosh(Z['l']-.2,1.0,900,260,.10,(0,0),.6,.4);bell(Z['l']+.3,880,.045,1.6,0,.9);tone(Z['g'],max(.3,Z['s']-Z['g']-.1),1400,900,.016,2,.05,.2,.1,.5);pop(Z['s']-.08,300,.10,.1);sparkle(Z['s'],20,1.8,.028)
Z=T['eat18'];hum(Z['a'],Z['e'],73.4,.06);n=40;[bell(Z['a']+.1+i*(Z['l']-Z['a']+.5)/n,PENTA[(i*4)%9]*(1+(i%2)),.020+.012*i/n,1.0,-.8+1.6*((i*7)%n)/n,.9) for i in range(n)];[bell(Z['l']+.55+i*.21,PENTA[(0,2,4,5,4,2,4,7,5,4)[i%10]],.045,1.3,.1,.92) for i in range(max(1,int((Z['e']-Z['l']-.8)/.21)))];boom(Z['l']+.25,.28,46,1.2);[pop(Z['n']+.5+i*.40,360,.045,.5) for i in range(3)]
Z=T['cord18'];hum(Z['a'],Z['e'],61.7,.08);whoosh(Z['c']-.7,2.0,200,900,.18,(0,0),.6,.7);cells(Z['a']+.2,Z['e']-.3,.08,.018);lock(Z['c']+.3,.06)
Z=T['roads18'];hum(Z['a'],Z['r'],73.4,.06);cells(Z['a']+.1,Z['r']-.2,.045,.022);whoosh(Z['r']-.9,1.6,1200,150,.12,(0,0),.3,.7);hum(Z['r'],Z['e'],55,.07);wind(Z['r'],Z['e'],.05);bell(Z['t'],440,.035,2.4,0,.93)
Z=T['you18'];wind(Z['a'],Z['e'],.05);hum(Z['a'],Z['e'],55,.08);n=60;[bell(Z['a']+.2+i*(Z['n']-Z['a']+.8)/n,PENTA[(i*7)%9]*(1+(i%2)),.012+.012*i/n,1.1,-.9+1.8*((i*13)%n)/n,.9) for i in range(n)];boom(Z['n']+.4,.34,42,1.5);lock(Z['n']+.42,.065)
Z=T['tease18'];hum(Z['a'],Z['e'],98,.045);buzz(Z['a']+.05,.5,215,.030,-.2);pop(Z['b'],560,.08);[hop(Z['b']+.2+i*.45,.1,.03) for i in range(2)]
Z=T['truck18'];x_=ar(Z['e']-Z['a']);put(Z['a'],(np.sin(2*np.pi*52*x_)+.5*np.sin(2*np.pi*78*x_+1))*(.8+.2*np.sin(2*np.pi*9*x_))*np.minimum(1,np.minimum(x_*1.2,(x_[-1]-x_)*2)),.055,0,.1);wind(Z['a'],Z['e'],.05);bell(Z['p'],1174.7,.04,1.8,.2,.92);[boom(Z['t']+i*.8,.10,70,.3) for i in range(2)]
Z=T['box18'];hum(Z['a'],Z['e'],55,.10);tone(Z['a']+.1,Z['e']-Z['a']-1.0,220,330,.022,4,.6,.8,.2,.6);bell(Z['t'],1174.7,.05,1.8,.2,.92);chord(Z['g']+.55,[293.7,440,587.3,880],.060,2.8,.06);boom(Z['g']+.55,.40,40,1.5)
# ---- music
seg('Investigations',.1,A('see18')+.1,8,-.6,.3,.3);seg('Floating_Cities',A('see18'),A('jump18')+.2,30,-.3,.3,.3);seg('Frost_Waltz',A('jump18'),A('ask18')+.3,24,-.6,.3,.4);seg('Echoes_of_Time_v2',A('ask18'),T['wall18']['i']+.1,4,-.4,.4,.2);seg('Floating_Cities',A('title18'),A('worm18')+.3,2,.2,.3,.6)
seg('Frost_Waltz',A('worm18'),A('tree18')+.2,60,-.6,.3,.3);seg('Long_Note_Two',A('tree18'),A('slice18')+.2,28,-.4,.4,.4);seg('Investigations',A('slice18'),A('years18')+.2,54,-.6,.3,.3);seg('Long_Note_Two',A('years18'),A('pc18')+.1,60,-.5,.3,.3);seg('Investigations',A('pc18'),A('crowd18')+.2,30,-.6,.3,.3)
seg('Dreams_Become_Real',A('crowd18'),A('hush18')+.2,40,-.3,.6,.4);seg('Impact_Prelude',A('hush18'),T['full18']['c']+.1,40,-.6,.4,.1);seg('Heroic_Age',T['full18']['c']+.8,A('me18')+.3,56,.8,.9,.7);seg('Frost_Waltz',A('me18'),A('sugar18')+.2,24,-.5,.3,.3)
seg('Echoes_of_Time_v2',A('sugar18'),T['eat18']['l']+.2,4,-.4,.4,.2);seg('Ascending_the_Vale',T['eat18']['l']+.3,A('roads18')+.4,60,.1,.6,.6);seg('Long_Note_Two',A('roads18'),A('you18')+.2,28,-.4,.4,.4);seg('Dreams_Become_Real',A('you18'),A('tease18')+.2,40,-.2,.5,.4);seg('Investigations',A('tease18'),A('truck18')+.2,8,-.6,.3,.3);seg('Dreams_Become_Real',A('truck18')-.1,E,160,-.4,.6,.6)
finish()
