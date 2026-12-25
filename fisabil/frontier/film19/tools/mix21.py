"""mix21.py (film 19, the parcel nobody may touch):  RR=/tmp/w/r21 FF=/tmp/w/a19 python mix21.py
The idea of this sound track: the two twins are two notes a fifth apart. Whenever they come close the notes lean towards each other, and a soft flash swallows both. The trap itself is a quiet, floating ring of glass tones."""
from snd import *
NA,NB=587.3,392.0
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def hop(t,p=0,g=.07): boing(t-.08,g,330,p)
def twin(t,g=.05): bell(t,NB,g,1.8,-.35,.92);bell(t+.16,NA,g,1.8,.35,.92)
def flash(t,g=1.0): whoosh(t-.30,.45,700,2600,.10*g,(0,0),.85,.2);boom(t+.05,.20*g,70,.6);bell(t+.06,1174.7,.045*g,2.2,0,.94);bell(t+.10,880,.035*g,2.4,0,.94)
def sparkle(t,n=14,d=1.1,g=.028): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def ring(a,b,g=.030): n=max(1,int((b-a)/.42));[bell(a+i*.42,(587.3,739.9,880,739.9)[i%4],g,1.6,.6*np.sin(i*1.1),.93) for i in range(n)]
def motor(a,b,g=.050):
    d=b-a;x=ar(d);v=(np.sin(2*np.pi*52*x)+.5*np.sin(2*np.pi*78*x+1)+.25*np.sin(2*np.pi*104*x))*(.82+.18*np.sin(2*np.pi*8.5*x))
    put(a,v*np.minimum(1,np.minimum(x*1.4,(x[-1]-x)*2)),g,0,.1)
def lock(t,g=.06): chord(t,[293.7,440,587.3,739.9,880],g,2.4,.03)
def paper(t,g=.05,p=0): put(t,bp(nz(.16),1600,5200)*np.exp(-ar(.16)*22),g,p,.12)
Z=T['road19'];motor(Z['a'],Z['e']);wind(Z['a'],Z['e'],.06);bell(Z['p'],1174.7,.04,1.8,.2,.92)
Z=T['peek19'];motor(Z['a'],Z['e'],.022);hum(Z['a'],Z['e'],98,.04);hop(Z['q']-.05,.1,.07);ring(Z['a']+.3,Z['e'],.018)
Z=T['touch19'];pad(Z['a'],Z['e']-Z['a'],[55,82.4],.11,.3,.3);bell(Z['t'],NA,.04,1.6,.2,.92);flash(Z['w']+.1,1.0)
Z=T['anti19'];hum(Z['a'],Z['e'],73.4,.06);ring(Z['a']+.2,Z['e'],.022);lock(Z['m']+.2,.045)
Z=T['how19'];hum(Z['a'],Z['e'],98,.045);n=max(1,int((Z['e']-Z['a']-.6)/.9));[(whoosh(Z['a']+.3+i*.9,.35,400,1300,.07,(-.4,.3),.7,.2),pop(Z['a']+.62+i*.9,300-30*(i%3),.06,.1)) for i in range(n)]
Z=T['wall19'];wind(Z['a'],Z['e'],.08);motor(Z['a'],max(Z['a']+.4,Z['i']),.035);boom(Z['i']+.04,.70,36,1.3);rubble(Z['i']+.08,.9,.13,30)
Z=T['title19'];boom(Z['a']+.1,.54,40,1.3);whoosh(Z['a'],1.0,900,160,.20,(0,0),.35);twin(Z['a']+.5,.05);ring(Z['a']+.9,Z['e']-.4,.024);lock(Z['a']+1.0,.055)
Z=T['eq19'];hum(Z['a'],Z['e'],98,.045);n=max(1,int((Z['s']-Z['a']-.4)/.21));[put(Z['a']+.3+i*.21,bp(nz(.13),1800,5600)*np.sin(np.pi*ar(.13)/.13),.032*(.7+.3*(i%2)),-.1,.1) for i in range(n)];bell(Z['q'],NB,.045,1.8,-.2,.92);bell(Z['s'],NA,.045,2.0,.2,.93)
Z=T['twin19'];hum(Z['a'],Z['e'],73.4,.06);bell(Z['a']+.4,NB,.055,2,-.4,.92);whoosh(Z['t']-.4,.7,300,1500,.10,(-.3,.4),.6,.3);bell(Z['t'],NA,.055,2,.4,.92);sparkle(Z['t']+.15,10,.9,.020)
Z=T['hug19'];hum(Z['a'],Z['e'],98,.04);n=max(1,int((Z['e']-Z['a']-.2)/.45));[hop(Z['a']+.2+i*.45,-.4+.6*i/n,.035) for i in range(n)]
Z=T['no19'];hum(Z['a'],Z['e'],98,.04);hop(Z['a']+.15,.3,.06);pop(Z['i']-.1,520,.06);flash(Z['g']+.1,.55)
Z=T['begin19'];pad(Z['a'],Z['e']-Z['a'],[49,73.4],.12,.4,.4);boom(Z['a']+.3,.34,38,1.6);n=26;[bell(Z['a']+.5+i*(Z['v']-Z['a']-.5)/n,(NA,NB)[i%2]*(1+(i%4==0)),.022,1.2,-.9+1.8*((i*7)%n)/n,.92) for i in range(n)];[flash(Z['v']+i*.22,.35) for i in range(3)]
Z=T['one19'];hum(Z['a'],Z['e'],55,.07);wind(Z['a'],Z['e'],.04);bell(Z['o'],NB,.06,3.0,0,.94)
Z=T['you19'];hum(Z['a'],Z['e'],73.4,.07);sparkle(Z['s']-.1,24,2.0,.022);lock(Z['y']+.1,.06)
Z=T['why19'];hum(Z['a'],Z['e'],55,.08);wind(Z['a'],Z['e'],.04);bell(Z['k'],440,.045,2.4,0,.94)
Z=T['diff19'];hum(Z['a'],Z['e'],82.4,.05);tick(Z['d'],900,.05);[tone(Z['a']+.4+i*.9,.6,240,200,.020,3,.1,.3,(-.4,.4)[i%2],.3) for i in range(max(1,int((Z['e']-Z['a']-.6)/.9)))];twin(Z['b'],.045)
Z=T['fac19'];hum(Z['a'],Z['e'],98,.055);n=max(1,int((Z['e']-Z['a']-.4)/.55));[whoosh(Z['a']+.2+i*.55*(1-.012*i),.5,300+50*i,900+110*i,.07,(-.7,.7) if i%2 else (.7,-.7),.5,.3) for i in range(n)]
Z=T['smash19'];pad(Z['a'],Z['e']-Z['a'],[55,82.4],.10,.3,.3);whoosh(Z['a']+.1,Z['h']-Z['a']+.1,240,2200,.17,(-.8,0),.95,.1);boom(Z['h']+.2,.46,46,1.0);put(Z['h']+.2,bp(nz(.30),1500,6000)*np.exp(-ar(.30)*14),.10,0,.2);sparkle(Z['h']+.3,18,1.4,.022);twin(Z['b']+.05,.05)
Z=T['lamp19'];hum(Z['a'],Z['e'],98,.045);tick(Z['l']-.05,1500,.08);bell(Z['l'],880,.05,1.6,-.2,.92);[tick(Z['l']+.3+i*.30,1100,.035,.2) for i in range(max(1,int((Z['f']-Z['l'])/.30)+3))];tone(Z['f']+.45,.5,440,196,.030,3,.02,.3,-.2,.4)
Z=T['nowall19'];hum(Z['a'],Z['e'],73.4,.055);pop(Z['b']-.1,300,.07);whoosh(Z['w']-.2,.8,1200,300,.13,(0,0),.4,.5);ring(Z['w']+.3,Z['e'],.028)
Z=T['mag19'];hum(Z['a'],Z['e'],73.4,.06);ring(Z['a']+.1,Z['v'],.024);tone(Z['m']-.1,Z['v']-Z['m'],147,220,.026,3,.3,.4,0,.4);whoosh(Z['n']-.7,1.3,2200,240,.12,(0,.6),.4,.5)
Z=T['float19'];hum(Z['a'],Z['e'],98,.045);hop(Z['q']-.05,0,.05);ring(Z['a']+.2,Z['e'],.026);sparkle(Z['n'],10,1.0,.020)
Z=T['noise19'];hum(Z['a'],Z['e'],98,.045);d_=Z['e']-Z['a'];x_=ar(d_);put(Z['a'],np.sin(2*np.pi*(62*x_+.5*np.sin(2*np.pi*3*x_)))*(.7+.3*np.sin(2*np.pi*7*x_))*np.sin(np.pi*x_/d_)**.5,.060,-.4,.15);n=max(1,int((Z['e']-Z['d'])/.13));[tick(Z['d']+i*.13,1200+400*((i*3)%5)/5,.024,.3) for i in range(n)]
Z=T['idea19'];hum(Z['a'],Z['e'],98,.045);pop(Z['m'],560,.08);sparkle(Z['m']+.1,8,.7,.022);hop(Z['t']+.05,.1,.06)
Z=T['ask19'];hum(Z['a'],Z['e'],98,.04);motor(Z['a'],Z['e'],.020);hop(Z['q'],0,.04);hop(Z['y'],.1,.05)
Z=T['ton19'];hum(Z['a'],Z['e'],73.4,.05);[tick(Z['a']+.15+i*.16,700+60*(i%3),.040,-.2) for i in range(max(1,int((Z['t']-Z['a'])/.16)))];boom(Z['t']+.30,.42,48,.9);n=30;[bell(Z['n']-.2+i*.045,PENTA[(i*5)%9]*(1+(i%2)),.020,1.0,-.7+1.4*((i*7)%n)/n,.9) for i in range(n)]
Z=T['risk19'];pad(Z['a'],Z['e']-Z['a'],[55,82.4],.12,.3,.3);whoosh(Z['a']+.1,Z['w']-Z['a'],150,1200,.14,(-.3,.3),.9,.1);flash(Z['l'],.7)
Z=T['go19'];motor(Z['a'],Z['e'],.060);wind(Z['a'],Z['e'],.06);tick(Z['m']-.4,600,.07);whoosh(Z['m'],Z['e']-Z['m'],160,900,.15,(-.5,.5),.8,.2)
Z=T['fall19'];c=Z['c']+.25;boom(c,.62,38,1.6);rubble(c+.05,1.6,.16,46);whoosh(c+.05,2.4,900,200,.26,(-.5,.5),.3,.6);motor(Z['x']-.3,Z['e'],.030);n=46;[bell(c+.4+i*2.4/n,PENTA[(i*5)%9]*(1+(i%3==0)),.024,1.1,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];lock(Z['r']+.05,.075);twin(Z['n'],.045)
Z=T['month19'];hum(Z['a'],Z['e'],73.4,.055);n=max(4,int((Z['e']-Z['a']-.4)/.14));[tick(Z['a']+.2+i*.14,(1050,820)[i%2],.030,-.3) for i in range(n)];ring(Z['a']+.3,Z['e'],.022);lock(Z['m'],.05)
Z=T['dream19'];motor(Z['a'],Z['e'],.040);wind(Z['a'],Z['e'],.05);bell(Z['c'],587.3,.04,2.2,.3,.93);whoosh(Z['l']-.8,1.8,900,140,.10,(0,0),.3,.7)
Z=T['lab19'];hum(Z['a'],Z['e'],61.7,.05);tone(Z['a']+.3,Z['e']-Z['a']-.5,NB,NB,.014,3,.5,.6,-.4,.5);tone(Z['c'],Z['e']-Z['c']-.1,NA,NA,.014,3,.5,.6,.4,.5);twin(Z['p'],.04)
Z=T['find19'];wind(Z['a'],Z['e'],.04);hum(Z['a'],Z['e'],55,.07);bell(Z['d'],440,.045,2.4,-.2,.94);whoosh(Z['k']-.2,1.6,200,1100,.12,(0,0),.7,.5);sparkle(Z['k'],22,1.8,.022);lock(Z['w']+.1,.055)
Z=T['wave19'];hum(Z['a'],Z['e'],98,.045);twin(Z['q'],.045);sparkle(Z['f']-.1,14,1.6,.022);[hop(Z['a']+.4+i*.7,(-.3,.3)[i%2],.022) for i in range(max(1,int((Z['e']-Z['a']-.6)/.7)))]
def codas(t,n=5,g=.09,p=.3,gap=.17):
    for i in range(n): u=t+(i+(1 if i>=n-2 else 0))*gap; put(u,bp(nz(.05),1500,7000)*np.exp(-ar(.05)*90),g,p,.35)
Z=T['whale19'];hum(Z['a'],Z['e'],49,.11);whoosh(Z['a'],1.8,140,420,.16,(-.4,.4),.6,.7);codas(Z['s'],5,.09,.2)
Z=T['click19'];hum(Z['a'],Z['e'],49,.10);codas(Z['a']+.15,4,.06,-.3);codas(Z['w'],5,.08,.2);codas(Z['l']+.3,5,.07,-.2,.15);chord(Z['e']-2.0,[293.7,440,587.3,880],.055,2.6,.06);boom(Z['e']-2.0,.36,40,1.5)
# ---- music
seg('Floating_Cities',.1,A('touch19')+.1,30,-.4,.3,.3);seg('Echoes_of_Time_v2',A('touch19'),A('how19')+.3,4,-.4,.3,.3);seg('Investigations',A('how19'),T['wall19']['i']+.1,8,-.6,.3,.2);seg('Impact_Prelude',T['title19']['a'],A('eq19')+.2,60,-.2,.2,.5)
seg('Investigations',A('eq19'),A('hug19')+.2,54,-.6,.3,.3);seg('Frost_Waltz',A('hug19'),A('begin19')+.2,24,-.6,.3,.3);seg('Echoes_of_Time_v2',A('begin19'),A('you19')+.3,40,-.4,.4,.4);seg('Dreams_Become_Real',A('you19'),A('why19')+.4,40,-.3,.4,.5);seg('Long_Note_Two',A('why19'),A('fac19')+.2,28,-.4,.4,.4)
seg('Take_the_Lead',A('fac19'),A('lamp19')+.2,8,-.6,.3,.3);seg('Frost_Waltz',A('lamp19'),A('nowall19')+.2,60,-.6,.3,.3);seg('Floating_Cities',A('nowall19'),A('noise19')+.2,60,-.3,.3,.4);seg('Investigations',A('noise19'),A('idea19')+.2,8,-.6,.3,.3);seg('Frost_Waltz',A('idea19'),A('ton19')+.2,24,-.5,.3,.3);seg('Take_the_Lead',A('ton19'),A('risk19')+.2,40,-.6,.3,.3)
seg('Impact_Prelude',A('risk19'),T['fall19']['c']+.1,40,-.6,.4,.1);seg('Heroic_Age',T['fall19']['c']+.8,A('month19')+.3,56,.8,.9,.7);seg('Ascending_the_Vale',A('month19'),A('lab19')+.3,60,-.1,.5,.5);seg('Long_Note_Two',A('lab19'),A('find19')+.2,60,-.4,.4,.4);seg('Dreams_Become_Real',A('find19'),A('whale19')+.3,70,-.2,.5,.6);seg('Echoes_of_Time_v2',A('whale19'),E,4,-.3,.4,.8)
finish()
