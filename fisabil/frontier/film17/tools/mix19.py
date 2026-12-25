"""mix19.py (film 17, a ball crosses the wall):  RR=/tmp/w/r19 FF=/tmp/w/t17 python mix19.py
The idea of this sound track: a wall has one low, dull note (stone); a particle has one small high bell. When it crosses, the bell is heard dull inside the stone, then clear again on the other side: the ear hears the passage."""
from snd import *
B5=[293.7,440,587.3,739.9,880]
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def hop(t,p=0,g=.07): boing(t-.08,g,330,p)
def bub(a,b,dt=.5,g=.03): [pop(a+i*dt,380+110*((i*5)%5),g,-.6+1.2*((i*3)%7)/7) for i in range(max(0,int((b-a)/dt)))]
def stone(t,g=.3,p=0): boom(t,g,62,.35); put(t,bp(nz(.18),300,1100)*np.exp(-ar(.18)*28),g*.45,p,.15)
def cross(t,g=.07,d=.5): bell(t,880,g,.5,-.5,.85); tone(t+.08,d,440,440,g*.55,4,.05,.15,0,.5); bell(t+d,880,g,1.8,.5,.92); bell(t+d+.09,1174.7,g*.7,1.6,.6,.92)
def sparkle(t,n=14,d=1.1,g=.030): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def wave(a,b,g=.10): [put(a+i*.42,bp(nz(.9),300,1400)*np.sin(np.pi*ar(.9)/.9)**2,g*(.6+.4*(i%2)),-.5+.25*(i%5),.3) for i in range(max(1,int((b-a)/.42)))]
def lock(t,g=.07): chord(t,B5,g,2.4,.03)
Z=T['throw17'];wind(Z['a'],Z['e'],.05);[(whoosh(h-.55,.5,500,1500,.10*g,(.3,0),.7,.3),stone(h,.34*g),whoosh(h+.05,.6,1500,500,.08*g,(0,.3),.4,.4),put(h+.73,bp(nz(.09),500,2200)*np.exp(-ar(.09)*45),.16*g,.1,.1)) for h,g in ((Z['h'],1),(Z['k'],.75))];[tone(Z['a']+.4+i*.9,.12,1900+300*(i%3),2300,.014,2,.01,.05,-.7,.6) for i in range(3)]
Z=T['dive17'];whoosh(Z['a'],Z['e']-Z['a'],1400,180,.22,(-.4,.4),.45,.6);hum(Z['a'],Z['e'],55,.07);n=16;[pop(Z['a']+.15+i*(Z['s']-Z['a'])/n,300+34*i,.04,-.8+1.6*((i*7)%n)/n) for i in range(n)];bell(Z['s']+.6,880,.05,1.6,0,.9)
Z=T['never17'];hum(Z['a'],Z['e'],61.7,.07);boom(Z['a']+.1,.18,46,.8);[stone(Z['q']+.2+i*.62,.10,(-.3,.3)[i%2]) for i in range(max(1,int((Z['q2']-Z['q']-.2)/.62)))]
Z=T['hello17'];hum(Z['a'],Z['e'],98,.045);pop(Z['a']+.08,520,.09);bell(Z['a']+.12,1174.7,.05,1.4,.4,.9);whoosh(Z['b']+.12,.6,250,900,.12,(-.3,.3),.6,.3);stone(Z['b']+.7,.16);hop(Z['b']+.05,.3,.05)
Z=T['title17'];boom(Z['a']+.1,.54,40,1.3);whoosh(Z['a'],1.0,900,160,.20,(0,0),.35);wave(Z['a']+.3,Z['e']-.3,.06);cross(Z['a']+(Z['e']-Z['a'])*.44,.075,.45);lock(Z['a']+(Z['e']-Z['a'])*.44+.6,.05)
Z=T['cross17'];hum(Z['a'],Z['e'],82.4,.05);dt=(Z['b']-.25-Z['h']+.3)/3;[(stone(Z['h']-.3+i*dt,.13,-.1),bell(Z['h']-.3+i*dt+.02,880,.03,.6,-.4,.85)) for i in (0,1,2,4,5) if Z['h']-.3+i*dt<Z['e']-.1];cross(Z['h']-.3+3*dt,.08,.28)
Z=T['nohole17'];hum(Z['a'],Z['e'],98,.045);[put(Z['a']+.2+i*.45,bp(nz(.35),1800,5200)*np.sin(np.pi*ar(.35)/.35),.030,-.5+.25*(i%5),.2) for i in range(int((Z['e']-Z['a']-.3)/.45))];tone(Z['h']+.1,.5,392,523,.030,3,.03,.25,0,.4)
Z=T['wave17'];hum(Z['a'],Z['e'],73.4,.06);tone(Z['v']-.35,.6,880,220,.035,2,.03,.3,-.3,.6);wave(Z['v']-.2,Z['e'],.13);bell(Z['v'],587.3,.06,2.0,-.2,.9)
Z=T['fade17'];hum(Z['a'],Z['e'],73.4,.06);wave(Z['a'],Z['w'],.14);n=9;[tone(Z['w']-.5+i*.17,.16,440,440,.050*np.exp(-i*.38),4,.03,.08,-.2+.05*i,.4) for i in range(n)]
Z=T['thin17'];hum(Z['a'],Z['e'],73.4,.06);wave(Z['a'],Z['e'],.08);bell(Z['l'],880,.045,2.2,.5,.93);bell(Z['l']+.3,1174.7,.035,2.0,.6,.93)
Z=T['find17'];hum(Z['a'],Z['e'],98,.05);pop(Z['f'],560,.11);lock(Z['f']+.02,.075);sparkle(Z['f'],12,.9,.028);[hop(Z['f']+.55+i*.57,.2,.03) for i in range(2)]
Z=T['sun17'];hum(Z['a'],Z['e'],55,.10);whoosh(Z['s']-.6,1.4,160,620,.18,(-.3,.4),.6,.6);boom(Z['s'],.26,42,1.2)
Z=T['core17'];hum(Z['a'],Z['e'],61.7,.09);put(Z['a'],bp(nz(Z['e']-Z['a']),120,700)*np.minimum(1,np.minimum(ar(Z['e']-Z['a'])*3,(Z['e']-Z['a']-ar(Z['e']-Z['a']))*3)),.10,0,.3);n=int((Z['e']-Z['a']-.2)/.085);[pop(Z['a']+.1+i*.085,260+60*((i*7)%6),.024,-.9+1.8*((i*5)%11)/11) for i in range(n)]
Z=T['repel17'];hum(Z['a'],Z['e'],61.7,.08);k=0
while True:
    q=(k*3.1416+1.5708-.3)/2.1
    if Z['a']+q>Z['e']-.15: break
    tone(Z['a']+q-.3,.6,180,320,.045,3,.12,.3,0,.5);boom(Z['a']+q,.16,70,.4);k+=1
Z=T['shine17'];hum(Z['a'],Z['e'],61.7,.08);cross(Z['x']-.05,.085,.70);c=Z['l']-.1;boom(c,.50,38,1.6);whoosh(c-.05,1.9,300,2400,.24,(-.3,.3),.25,.7);chord(c+.05,[293.7,440,587.3,880],.075,2.8,.05)
Z=T['you17'];wind(Z['a'],Z['e'],.06);[tone(Z['a']+.4+i*.8+(i%2)*.15,.11,2000+260*(i%3),2500,.014,2,.01,.05,-.6+.4*(i%4),.6) for i in range(int((Z['e']-Z['a']-.5)/.8))];sparkle(Z['n'],10,1.4,.018)
Z=T['big17'];hum(Z['a'],Z['e'],61.7,.07);whoosh(Z['b']-.65,.7,300,1200,.12,(.5,0),.8,.2);stone(Z['b']+.05,.40);hop(Z['b']+.10,.1,.10);[boom(Z['b']+.6+i*.55,.13*.6**i,70,.3) for i in range(2)]
Z=T['count17'];hum(Z['a'],Z['e'],82.4,.05);n=34;[pop(Z['k']-.5+i*(Z['e']-Z['k']+.3)/n,320+50*((i*7)%9),.030,-.9+1.8*((i*11)%n)/n) for i in range(n)];whoosh(Z['k']-.5,1.6,220,1400,.16,(-.5,.5),.7,.5)
Z=T['wall17'];wind(Z['a'],Z['e'],.08);boom(Z['i']+.04,.70,36,1.3);rubble(Z['i']+.08,.9,.13,30)
Z=T['team17'];hum(Z['a'],Z['e'],98,.04);n=int((Z['e']-Z['a']-.2)/.24);[tick(Z['a']+.1+i*.24,900+200*(i%2),.020,-.5) for i in range(n)];bell(Z['c'],587.3,.045,1.8,0,.9)
Z=T['chip17'];hum(Z['a'],Z['e'],98,.045);bell(Z['c']+.2,880,.05,1.6,0,.9);whoosh(Z['b']-.6,.9,300,900,.08,(0,0),.7,.3);n=20;[bell(Z['b']+i*(Z['f']-Z['b']+.4)/n,PENTA[(i*4)%9]*2,.018,.7,-.6+1.2*((i*7)%n)/n,.9) for i in range(n)];put(Z['b'],bp(nz(Z['e']-Z['b']),2500,7000)*np.hanning(len(ar(Z['e']-Z['b']))),.045,0,.4)
Z=T['pairs17'];hum(Z['a'],Z['e'],73.4,.055);r_=__import__('random').Random(4);[pop(Z['a']+r_.random()*(Z['d']-Z['a']),300+400*r_.random(),.024,-.9+1.8*r_.random()) for i in range(26)];[(chord(Z['d']-.05+i*.42,[293.7,440,587.3],.030,.5,.0),boom(Z['d']-.05+i*.42,.09,66,.2)) for i in range(max(1,int((Z['e']-Z['d'])/.42)))]
Z=T['one17'];hum(Z['a'],Z['e'],98,.05);n=30;[bell(Z['q']+i*(Z['o']-Z['q'])/n,PENTA[(i*5)%9],.018,.7,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];lock(Z['o']+.15,.085);hop(Z['o']+.15,0,.05)
Z=T['hill17'];hum(Z['a'],Z['e'],73.4,.055);n=int((Z['e']-Z['a']-.4)/1.047);[tone(Z['a']+.3+i*1.047,.8,(196,262)[i%2],(262,196)[i%2],.030,3,.1,.3,(-.4,.4)[i%2],.5) for i in range(n)];hop(Z['j']+.05,0,.06);boom(Z['j']+.5,.15,60,.4)
Z=T['wait17'];hum(Z['a'],Z['e'],61.7,.05);n=int((Z['e']-Z['a']-.2)/.5);[tick(Z['a']+.2+i*.5,(1050,820)[i%2],.075,-.4) for i in range(n)]
Z=T['needle17'];hum(Z['a'],Z['j'],61.7,.05);[tick(Z['a']+.1+i*.5,(1050,820)[i%2],.075,-.4) for i in range(max(0,int((Z['j']-Z['a']-.3)/.5)))];tick(Z['j']+.02,1700,.16);boom(Z['j']+.03,.36,50,.8);chord(Z['j']+.05,[440,587.3,880],.085,2.2,.02);[tone(Z['j']+.04+i*.24*.5,.10,900-60*i,700,.022,3,.01,.05,0,.3) for i in range(4)]
Z=T['through17'];c=Z['c'];hum(Z['a'],c,55,.10);whoosh(Z['a'],c-Z['a']+.2,200,1200,.22,(-.4,.4),.9,.2);boom(c,.55,38,1.6);whoosh(c+.05,3.0,900,200,.28,(-.5,.5),.3,.6);n=46;[bell(c+i*2.4/n,PENTA[(i*5)%9]*(1+(i%3==0)),.026,1.1,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];lock(c+.04,.085);stone(Z['n']+.9,.12)
Z=T['felt17'];hum(Z['a'],Z['e'],61.7,.06);[stone(Z['f']+i*.45,.10,(-.3,.3)[i%2]) for i in range(max(1,int((Z['e']-Z['f']-.1)/.45)))];hop(Z['a']+.3,.4,.04)
Z=T['nobel17'];hum(Z['a'],Z['e'],73.4,.055);lock(Z['a']+.55,.07);sparkle(Z['n']-.3,26,2.2,.028);d=Z['e']-Z['n']+.2;put(Z['n']-.2,bp(nz(d),900,3600)*np.sin(np.pi*np.minimum(1,ar(d)/d))*(.6+.4*np.abs(np.sin(2*np.pi*6.5*ar(d)))),.055,0,.3)
Z=T['qc17'];hum(Z['a'],Z['e'],98,.055);n=int((Z['e']-Z['a']-.3)/.14);[bell(Z['a']+.2+i*.14,PENTA[(8-i)%9]*(1+(i%2)),.022,.8,-.6+1.2*((i*5)%7)/7,.9) for i in range(n)]
Z=T['never2_17'];wind(Z['a'],Z['e'],.06);hum(Z['a'],Z['e'],55,.08);whoosh(Z['a']+.3,Z['e']-Z['a']-.3,160,1500,.16,(-.6,.6),.85,.3);[tone(Z['a']+.5+i*1.1,.35,150,130,.030,5,.05,.15,.1,.2) for i in range(3)]
Z=T['head17'];hum(Z['a'],Z['e'],73.4,.05);stone(Z['a']+.12,.22,.3);[bell(Z['a']+.3+i*.16,PENTA[(i*3)%9]*2,.020,.8,.5+.1*(i%3),.9) for i in range(7)]
Z=T['map17'];hum(Z['a'],Z['e'],73.4,.06);n=int((Z['e']-Z['a']-.2)/.075);[bell(Z['a']+.1+i*.075,PENTA[(i*7)%9]*(1+(i%2)),.016+.008*i/n,.9,-.9+1.8*((i*5)%13)/13,.9) for i in range(n)];whoosh(Z['a'],Z['m']-Z['a']+.8,220,1500,.17,(-.5,.5),.7,.6);chord(Z['m']+.4,[293.7,440,587.3],.055,2.2,.08)
Z=T['fly17'];hum(Z['a'],Z['e'],98,.05)
for a_,d_ in ((Z['f']-.35,.75),(Z['f']+2.15,.5)):
    x_=ar(d_);put(a_,np.sign(np.sin(2*np.pi*(205+14*np.sin(2*np.pi*5*x_))*x_))*.5*np.sin(np.pi*x_/d_)**.6*(.8+.2*np.sin(2*np.pi*28*x_)),.030,(-.3,.4)[a_>Z['f']],.15)
chord(Z['f']+1.1,[293.7,440,587.3,880],.055,2.4,.08)
# ---- music
seg('Frost_Waltz',.1,A('never17')+.2,24,-.8,.3,.3);seg('Investigations',A('never17'),A('title17')+.1,8,-.7,.3,.3);seg('Floating_Cities',A('title17'),A('nohole17')+.3,2,.2,.3,.6);seg('Investigations',A('nohole17'),A('wave17')+.2,54,-.6,.3,.3)
seg('Long_Note_Two',A('wave17'),A('find17')+.2,28,-.4,.4,.4);seg('Floating_Cities',A('find17'),A('sun17')+.2,30,-.4,.3,.4);seg('Echoes_of_Time_v2',A('sun17'),T['shine17']['l']-.1,4,-.4,.4,.2);seg('Ascending_the_Vale',T['shine17']['l']+.3,A('big17')+.2,60,.2,.6,.5)
seg('Investigations',A('big17'),T['wall17']['i']+.1,30,-.6,.3,.2);seg('Dreams_Become_Real',A('team17'),A('hill17')+.2,40,-.4,.6,.4);seg('Long_Note_Two',A('hill17'),A('needle17')+.1,60,-.5,.3,.3);seg('Impact_Prelude',A('needle17'),T['through17']['c']-.05,40,-.6,.4,.1);seg('Heroic_Age',T['through17']['c']+.6,A('felt17')+.3,56,.8,.9,.7)
seg('Frost_Waltz',A('felt17'),A('nobel17')+.2,60,-.6,.3,.3);seg('Ascending_the_Vale',A('nobel17'),A('never2_17')+.3,20,.2,.5,.6);seg('Investigations',A('never2_17'),A('map17')+.2,8,-.6,.4,.4);seg('Dreams_Become_Real',A('map17')-.1,E,160,-.4,.7,.6)
finish()
