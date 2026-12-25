"""mix14.py (film 12, a star in a grain):  RR=/tmp/w/r14 FF=/tmp/w/n12 python mix14.py
The idea of this sound track: the two hearts are two notes a semitone apart that rub against each other; pressed together they slide until they are one and the same note, and that note is the star. It is heard first in the sun, and for the first time on earth when the grain lights."""
from snd import *
ONE=587.3;PA=[293.7,440,587.3,739.9,880]
def gleam(t,n=16,d=1.1,g=.045): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def two(t,d,g=.035,one=False):                     # the two hearts: apart (they beat against each other) or gliding into one note
    tone(t,d,ONE*1.06,ONE if one else ONE*1.06,g,2,.05,.5,-.35,.5);tone(t,d,ONE*.94,ONE if one else ONE*.94,g,2,.05,.5,.35,.5)
def star(t,g=.07): chord(t,PA,g,2.4,.05);bell(t,ONE,g*1.2,2.6,0,.95);gleam(t+.15,18,1.5,.03)
def shoot(t,d,g=.20): whoosh(t,d,500,2200,g,(-.8,0),.9,.3);whoosh(t,d,450,2000,g*.8,(.8,0),.9,.3);tone(t,d,180,520,.035,2,.10,.1,0,.4)
def beat(a,b,p=.95,g=.24):
    t=a
    while t<b: boom(t,g,54,.28);boom(t+.24,g*.6,48,.28);t+=p
Z=T['grain12'];hum(Z['a'],Z['e'],73.4,.07);whoosh(Z['a']+.05,Z['i']-Z['a'],160,900,.24,(-.4,.1),.85,.8);boom(Z['i'],.40,42,1.0);bell(Z['n'],ONE,.07,2.0,0,.95);gleam(Z['n']+.05,12,.7,.022)
Z=T['hot12'];hum(Z['a'],Z['e'],61.7,.08);put(Z['a'],lp(nz(Z['e']-Z['a']),320)*np.linspace(.3,1,len(ar(Z['e']-Z['a']))),.10,0,.4);whoosh(Z['h']-.3,1.1,220,900,.20,(-.5,.4),.6,.5);[bell(Z['x']+i*.13,440*2**(i/6),.045,1.0,-.5+.2*i,.8) for i in range(6)];boom(Z['x']+.75,.42,44,.9)
Z=T['earth12'];wind(Z['a'],Z['e'],.05);chord(Z['a']+.2,[293.7,440,659.3],.045,1.8,.08);whoosh(Z['s']-.2,1.4,250,900,.14,(.5,-.2),.5,.6);bell(Z['u'],880,.05,1.6,.2,.9)
Z=T['push12'];two(Z['a']+.1,Z['h']-Z['a'],.035);boing(Z['q']-.12,.09,300,-.3);pop(Z['h'],420,.12,.2);boing(Z['h']+.05,.11,240,.3);whoosh(Z['h'],.7,900,260,.14,(0,.7),.2,.4);boing(Z['q2']-.1,.07,360,-.3)
Z=T['title12'];boom(Z['a']+.12,.56,40,1.3);whoosh(Z['a'],1.2,900,160,.24,(0,0),.35);chord(Z['a']+.5,[293.7,440,587.3,880],.05,1.3,.12);bell(Z['a']+1.1,ONE,.06,1.8,0,.95);gleam(Z['a']+1.2,14,1.2,.028)
Z=T['sun12'];hum(Z['a'],Z['e'],55,.10);put(Z['a'],lp(nz(Z['e']-Z['a']),260),.10,0,.5);whoosh(Z['a'],Z['h']-Z['a']+.4,180,800,.22,(-.4,.2),.8,.7);two(Z['h'],Z['e']-Z['h'],.028,True)
Z=T['hug12'];two(Z['a']+.1,Z['h']-Z['a']+.1,.035,True);pop(Z['h']+.05,300,.10,0);star(Z['l'],.055);whoosh(Z['w']-.1,1.1,400,1500,.13,(0,.5),.3,.6)
Z=T['flee12'];two(Z['a']+.1,Z['f']-Z['a'],.03);[(whoosh(Z['f']+i*.22-.05,.45,500,1500,.10,(0,(-1)**i*.8),.3,.2),boing(Z['f']+i*.22,.06,260+40*i,(-1)**i*.5)) for i in range(5)]
Z=T['quarrel12'];hum(Z['a'],Z['e'],98,.045);[boing(q-.10,.08,f,p) for q,f,p in ((Z['q'],340,-.4),(Z['q2'],230,.4))];[tick(Z['n']+.1+i*.30,900+200*(i%2),.05,-.4+.8*(i%2)) for i in range(int((Z['n2']-Z['n'])/.30))];two(Z['n2']-.4,.8,.03)
Z=T['weigh12'];hum(Z['a'],Z['e'],49,.10);whoosh(Z['s']-.4,1.6,700,140,.26,(0,0),.5,.7);boom(Z['s']+.5,.50,38,1.3);[tick(Z['u']+.1+i*.28,1200,.045,.1) for i in range(int((Z['e']-Z['u']-.2)/.28))];pop(Z['e']-.35,520,.08,0)
Z=T['light12'];hum(Z['a'],Z['e'],82.4,.05);tick(Z['l']-.05,1500,.08,0);bell(Z['l'],880,.06,1.3,0,.9);[(tone(Z['b']+i*.09,.35,900+60*i,1500+60*i,.020,1,.02,.3,np.cos(i*2.1)*.8,.4)) for i in range(14)];shoot(Z['d']-.6,.7,.16);boom(Z['d']+.1,.36,50,.8)
Z=T['squeeze12'];hum(Z['a'],Z['s'],82.4,.05);whoosh(Z['v']-.1,Z['f']-Z['v'],240,1700,.20,(0,0),.95,.5);[bell(Z['s']+i*.14,587.3*2**(i/12),.030,.5,(-1)**i*.3,.7) for i in range(int((Z['f']-Z['s']-.1)/.14))];put(Z['h'],lp(nz(Z['f']-Z['h']),500)*np.linspace(.1,1,len(ar(Z['f']-Z['h']))),.12,0,.3);boom(Z['f'],.55,42,1.1);star(Z['f']+.05,.05)
Z=T['pancake12'];shoot(Z['w']-.5,.6,.14);whoosh(Z['w'],Z['p']-Z['w'],900,200,.18,(-.4,.4),.7,.4);tone(Z['p']-.55,.55,620,190,.06,2,.03,.2,.2,.3);boom(Z['p'],.30,70,.3);put(Z['p'],bp(nz(.35),300,1600)*np.exp(-ar(.35)*14),.16,.1,.2);boing(Z['p']+.1,.12,200,.1)
Z=T['hall12'];hum(Z['a'],Z['e'],55,.09);whoosh(Z['a'],Z['f']-Z['a'],180,900,.24,(-.6,.5),.6,.8);[boom(Z['b']+i*.42,.24,60,.5) for i in range(4)];chord(Z['f'],[293.7,440,587.3],.05,1.6,.08);[bell(Z['b']+.2+i*.10,PENTA[(i*4)%9],.016,.5,-.8+.07*i,.9) for i in range(22)]
Z=T['fail12'];shoot(Z['r']-.3,.6,.22);boom(Z['r']+.32,.40,46,.7);tone(Z['n']-.05,1.4,392,196,.05,2,.05,.6,0,.5);whoosh(Z['n'],1.3,500,140,.12,(0,.2),.2,.6);tick(Z['n']+1.0,700,.05,.1)
Z=T['years12'];wind(Z['a'],Z['e'],.08);n=11;[tick(Z['a']+.3+i*(Z['i']-Z['a']-.5)/n,1000+150*(i%2),.05,-.3+.6*(i%2)) for i in range(n)];[whoosh(Z[k]-.2,.8,250,800,.13,(-.5,.5),.5,.5) for k in ('y','y2')];boom(Z['i']+.12,.66,36,1.2);rubble(Z['i']+.14,.8,.12,26)
Z=T['polish12'];hum(Z['a'],Z['e'],110,.045);t=Z['g']-.9
while t<Z['l']-.1: d=.32;q=ar(d);put(t,bp(nz(d),2400,6000)*np.sin(np.pi*q/d)**2,.035,R.uniform(-.4,.4),.2);t+=.42
gleam(Z['g']+.1,10,.7,.026);tick(Z['l']-.03,1600,.07,0);bell(Z['l'],1174.7,.05,1.8,0,.95);whoosh(Z['l']-.2,.8,700,2200,.10,(-.5,.5),.4,.4)
Z=T['freeze12'];wind(Z['a'],Z['e'],.10);[tick(Z['f']+.1+i*.09*(1+.5*R.random()),2600+900*R.random(),.028,R.uniform(-.7,.7)) for i in range(24)];[bell(Z['c']+i*.11,[1174.7,1396.9,1760,2093][i%4],.018,.8,-.6+.13*i,.95) for i in range(10)]
Z=T['shiver12'];wind(Z['a'],Z['e'],.08);[tick(Z['a']+.15+i*.075,1700+200*(i%2),.032,.25*(-1)**i) for i in range(int((Z['e']-Z['a']-.3)/.075))];boing(Z['q']-.1,.05,210,.2)
Z=T['night12'];hum(Z['a'],Z['e'],61.7,.07);t=Z['a']+.2
while t<Z['e']-.1: tick(t,1000 if int(round((t-Z['a']-.2)))%2 else 1250,.060,0);t+=1.0
beat(Z['n'],Z['e']-.2,1.0,.20);whoosh(Z['m'],Z['e']-Z['m'],160,700,.16,(0,0),.95,.7)
Z=T['fire12'];boom(Z['g'],.50,44,1.0);[tone(Z['g']+i*.012,.5,700+20*i,1300+20*i,.010,1,.02,.35,-.9+1.8*i/47,.4) for i in range(48)];whoosh(Z['g'],Z['o']-Z['g'],350,2100,.26,(-.6,0),.9,.5);whoosh(Z['g'],Z['o']-Z['g'],300,1900,.22,(.6,0),.9,.5);beat(Z['t'],Z['o']-.1,.5,.30);boom(Z['o'],.60,40,1.2)
Z=T['agree12'];two(Z['a']+.05,Z['h']-Z['a']+.2,.035,True);[bell(Z['q']+i*.16,[880,987.8,1174.7][i],.04,.9,-.2+.2*i,.9) for i in range(3)];pop(Z['h']+.15,320,.11,0);whoosh(Z['h'],Z['e']-Z['h'],250,1700,.18,(0,0),.98,.4)
Z=T['fall12'];c=Z['c'];whoosh(Z['a'],c-Z['a'],180,900,.24,(-.4,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);star(Z['x']+.1,.085)
Z=T['star12'];hum(Z['a'],Z['e'],73.4,.06);bell(Z['a']+.2,ONE,.05,2.4,0,.95);[bell(Z['l']+i*.11,PENTA[(i*2)%9]*2,.022,1.0,R.uniform(-.7,.7),.95) for i in range(10)];whoosh(Z['n']-.2,1.2,700,200,.12,(0,0),.3,.6)
Z=T['more12'];hum(Z['a'],Z['e'],98,.05);[pop(Z['i']-.1+i*.09,340+40*i,.06,-.4) for i in range(4)];n=14;[bell(Z['m']+i*.07,440*2**(i/8),.035,.7,.3,.85) for i in range(n)];chord(Z['b'],[440,587.3,880],.06,1.8,.05);boom(Z['b'],.32,52,.7)
Z=T['again12'];[(shoot(Z['a']+.15+i*.62,.35,.11),boom(Z['a']+.52+i*.62,.30,50,.6),bell(Z['a']+.52+i*.62,[440,493.9,587.3][i%3],.05,1.2,-.4+.4*(i%3),.9)) for i in range(max(1,int((Z['f']-Z['a']-.4)/.62)))];[bell(Z['f']+i*.16,[587.3,739.9,880,1174.7][i],.065,1.6,-.3+.2*i,.9) for i in range(4)];boom(Z['f']+.5,.40,44,1.0)
Z=T['hungry12'];hum(Z['a'],Z['e'],55,.09);tone(Z['l'],Z['e']-Z['l'],92,70,.06,4,.3,.6,0,.3);t=Z['m']
while t<Z['e']-.15: pop(t,170,.10,.1);t+=.36
Z=T['road12'];wind(Z['a'],Z['e'],.07);n=int((Z['s']-Z['a'])/.48);[put(Z['a']+.2+i*.48,bp(nz(.12),400,1500)*np.exp(-ar(.12)*34),.08,(-1)**i*.15,.2) for i in range(n)];whoosh(Z['s']-.2,1.3,300,1100,.15,(-.4,.4),.5,.5);bell(Z['b'],ONE,.06,2.0,0,.95);chord(Z['b']+.05,[293.7,440],.045,1.8,.05)
Z=T['city12'];hum(Z['a'],Z['e'],73.4,.06);n=26;[bell(Z['l']-.3+i*.07,PENTA[(i*4)%9]*(1+i%2),.022,.9,-.8+1.6*((i*7)%n)/n,.95) for i in range(n)];whoosh(Z['c']-.3,Z['e']-Z['c'],220,900,.16,(-.5,.5),.6,.6)
Z=T['finale12'];wind(Z['a'],Z['e'],.05);chord(Z['g'],[293.7,440,587.3],.05,1.8,.08);two(Z['b']-.2,Z['h']-Z['b']+.4,.03,True);boom(Z['h']+.15,.36,46,.9);star(Z['h']+.2,.08)
Z=T['next12'];hum(Z['a'],Z['e'],73.4,.07);whoosh(Z['a'],Z['t']-Z['a']+.1,200,900,.20,(0,0),.9,.7);boom(Z['t']+.1,.44,40,1.2);put(Z['t']+.1,bp(nz(.25),900,3200)*np.exp(-ar(.25)*26),.10,0,.3);n=int((Z['n']+1.5-Z['f'])/.085);[(tick(Z['f']+i*.085,800+130*((i*5)%7),.030,-.8+1.6*((i*11)%n)/n)) for i in range(n)];chord(Z['n'],[440,659.3,880],.05,2.0,.06);boom(Z['n']+.3,.34,42,1.2)
# ---- music
seg('Impact_Prelude',.1,A('push12')+.1,8,-.8,.3,.4);seg('Frost_Waltz',A('push12'),A('title12')+.1,24,-.7,.2,.3);seg('Floating_Cities',A('title12'),A('flee12')+.3,2,.2,.3,.6);seg('Frost_Waltz',A('flee12'),A('weigh12')+.2,60,-.7,.3,.3)
seg('Investigations',A('weigh12'),T['squeeze12']['f'],54,-1.0,.3,.2);seg('Frost_Waltz',A('pancake12'),A('hall12')+.2,30,-.8,.2,.3);seg('Echoes_of_Time_v2',A('hall12'),A('fail12')+.2,4,-.5,.4,.3);seg('Long_Note_Two',A('fail12'),A('polish12')+.3,28,-.5,.5,.7)
seg('Dreams_Become_Real',A('polish12'),A('night12')+.2,160,-.4,.4,.5);seg('Impact_Prelude',A('night12'),T['fall12']['c']-.05,60,-.6,.4,.1);seg('Heroic_Age',T['fall12']['c']+.7,A('hungry12')+.3,56,.8,.9,.9)
seg('Long_Note_Two',A('hungry12'),A('road12')+.3,40,-.6,.4,.5);seg('Ascending_the_Vale',A('road12'),A('next12')+.3,60,.5,.6,1.0);seg('Floating_Cities',A('next12')-.1,E,30,-.5,.7,.6)
finish()
