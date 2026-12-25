"""mix11.py (film 9, the ship that touched the Sun):  RR=/tmp/w/r11 FF=/tmp/w/p9 python mix11.py
The idea of this sound track: the wind of the Sun is heard from the first second, soft and warm, under everything; when the ship falls silent the wind stops too; the tone of "I am fine!" is the first sound after the silence, and the last chord is built on it."""
from snd import *
def solar(a,b,g=.10,pan=0): d=b-a;q=ar(d);put(a,bp(nz(d),160,700)*(.65+.35*np.sin(2*np.pi*q*.37+1))*np.minimum(1,q/.5)*np.minimum(1,(d-q)/.5),g,pan,.5);put(a,lp(nz(d),110)*(.7+.3*np.sin(2*np.pi*q*.6))*np.minimum(1,q/.6)*np.minimum(1,(d-q)/.6),g*1.8,-pan,.3)
def gleam(t,n=16,d=1.1,g=.045): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def paper(t,g=.07,pan=0): d=.28;q=ar(d);put(t,bp(nz(d),1400,4200)*np.sin(np.pi*q/d)**2,g,pan,.3)
def ping(t,g=.10,f=1174.7): bell(t,f,g,2.0,-.2,.9);bell(t+.03,f*.5,g*.6,2.2,.2,.9);bell(t+.42,f,g*.5,1.4,.4,.9)
Z=T['rush9'];solar(Z['a'],Z['e'],.08);whoosh(Z['a']+.05,1.9,300,1500,.26,(.8,-.6),.4,.6);whoosh(Z['s']-.1,Z['e']-Z['s'],900,300,.20,(.2,-.7),.3,.6);boom(Z['a']+.25,.34,48,.8)
Z=T['map9'];whoosh(Z['a']+.25,Z['r']-Z['a']+.2,400,1300,.18,(.6,-.5),.8,.6);bell(Z['a']+.2,880,.05,1.2,.5,.9);bell(Z['r']+.45,1174.7,.07,1.6,-.5,.9);[tick(Z['a']+.35+i*.11,900,.026,.5-.03*i) for i in range(int((Z['r']+.1-Z['a'])/.11))]
Z=T['crown9'];solar(Z['a'],Z['e'],.16);boom(Z['m'],.5,40,1.3);pad(Z['a'],Z['e']-Z['a'],[73.4,110],.10,.5,.6)
Z=T['brave9'];solar(Z['a'],Z['e'],.06);boing(Z['q']-.05,.07,300,0);[pop(Z['q2']+.05+i*.08,620+90*i,.04,.2*i-.2) for i in range(3)]
Z=T['title9'];boom(Z['a']+.12,.56,40,1.3);whoosh(Z['a'],1.2,900,160,.24,(0,0),.35);chord(Z['a']+.5,[293.7,440,587.3,880],.05,1.3,.12);whoosh(Z['a']+.6,2.2,500,1200,.10,(.9,-.9),.5,.6);gleam(Z['a']+1.0,14,1.3,.04)
Z=T['young9'];pad(Z['a'],Z['e']-Z['a'],[146.8,220],.035,.5,.6);[tick(Z['a']+.3+i*.19,1500+200*(i%2),.018,.2) for i in range(int((Z['w']-Z['a']-.4)/.19))];whoosh(Z['w']-.2,Z['e']-Z['w'],260,1000,.26,(-.3,.4),.4,.5);[paper(Z['w']+.05+i*.10,.07*(1-.02*i),R.uniform(-.8,.8)) for i in range(22) if Z['w']+.4+i*.1<Z['e']]
Z=T['library9'];whoosh(Z['a']+.05,.5,1200,600,.14,(.7,.1),.4);paper(Z['a']+.45,.12);paper(Z['a']+.8,.10,.1);p=.5;[tick(Z['l']+.1+i*p,170,.09,.1*(-1)**i) for i in range(int((Z['e']-Z['l']-.1)/p))];boom(Z['l']-.05,.22,56,.5)
Z=T['check9'];[whoosh(Z['a']+.2+i*.55,.45,700,1300,.06,(-.5+.2*i,-.3+.2*i),.5,.3) for i in range(int((Z['n']-Z['a']-.3)/.55))];[(pop(Z['n']+.05+i*.16,440+110*i,.11,-.4+.4*i),bell(Z['n']+.08+i*.16,[587.3,740,880][i],.07,1.2,-.4+.4*i,.9)) for i in range(3)]
Z=T['pin9'];solar(Z['a'],Z['e'],.05);solar(Z['w']-.3,Z['e'],.13,.2);y=Z['w'];i=0
while y<Z['e']-.1: tick(y,560+30*(i%6),.040,.1);y+=max(.09,.30-.03*i);i+=1
chord(Z['r'],[293.7,440,587.3,740],.06,1.6,.06)
Z=T['where9'];solar(Z['a'],Z['e'],.08);whoosh(Z['b']-.5,Z['e']-Z['b'],220,900,.22,(.5,-.4),.8,.8);pad(Z['b'],Z['e']-Z['b'],[110,146.8],.06,.8,.5)
Z=T['nope9'];whoosh(Z['w']-.45,.45,700,150,.28,(0,0),.9);boom(Z['w'],.80,35,1.3);rubble(Z['w']+.02,1.0,.16,40)
Z=T['melt9'];solar(Z['a'],Z['e'],.05);tone(Z['m']-.1,1.6,220,140,.05,1,.1,.6,0,.6);[(bell(Z['m']+.35+i*.22+R.uniform(-.05,.05),R.uniform(300,520),.05,.35,R.uniform(-.4,.4),.4),tick(Z['m']+.37+i*.22,260,.05)) for i in range(12) if Z['m']+.6+i*.22<Z['e']]
Z=T['oven9'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),180)*np.minimum(1,q/.4)*np.minimum(1,(d-q)/.4),.10,-.2,.2);t=Z['a']+.2
while t<Z['e']-.2: g=.030+.055*float(t>Z['w']-.8);tone(t,.09,R.uniform(260,480),R.uniform(520,900),g,1,.01,.05,R.uniform(-.1,.5),.2);t+=R.uniform(.04,.13)
bell(Z['h']-.35,1568,.05,1.2,-.3,.7);d=1.6;q=ar(d);put(Z['w']-.2,bp(nz(d),1800,5000)*np.sin(np.pi*q/d)**2,.06,.3,.4)
Z=T['parts9'];[tick(Z['a']+.15+i*.23+R.uniform(-.05,.05),1100+120*(i%4),.045,-.55) for i in range(int((Z['e']-Z['a']-.2)/.23))];[tone(Z['a']+.1+R.random()*(Z['e']-Z['a']-.3),.06,R.uniform(340,560),R.uniform(500,760),.016,1,.01,.04,.55,.2) for _ in range(70)]
Z=T['thin9'];solar(Z['a'],Z['e'],.05);[bell(Z['a']+.3+i*.5,PENTA[(i*3)%9],.030,1.2,-.6+.3*i,.95) for i in range(int((Z['e']-Z['a']-.4)/.5))]
Z=T['shield9'];solar(Z['a'],Z['b'],.17,-.2);boom(Z['f'],.42,42,1.1);whoosh(Z['b']-.65,1.2,900,300,.22,(-.6,.4),.5,.5);chord(Z['b']+.25,[392,587.3,784],.05,1.6,.05);d=Z['e']-Z['b'];q=ar(d);[bell(Z['b']+.5+i*.23,2350+260*(i%3),.012,.18,.3,.5) for i in range(int((d-.6)/.23))]
Z=T['cool9'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],bp(nz(d),300,900)*(.6+.4*np.sin(2*np.pi*q*9))*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.3),.045,.3,.2);boing(Z['a']+.35,.12,260,0);[pop(Z['q2']+.05+i*.09,520+70*i,.04) for i in range(3)]
Z=T['tilt9'];solar(Z['a'],Z['e'],.10);tone(Z['a']+.2,Z['s']-Z['a']-.1,240,330,.045,3,.2,.3,0,.4);d=Z['s']-Z['b'];q=ar(d);put(Z['b'],bp(nz(d),900,2600)*np.minimum(1,q/.1)*np.minimum(1,(d-q)/.2),.07,-.2,.3);whoosh(Z['s']-.15,.6,1600,700,.24,(.3,-.2),.2,.3);chord(Z['s']+.45,[392,587.3,784],.07,1.4,.04)
# ---- the launch at night: a low far roar, no crackle
Z=T['launch9'];t0=Z['l']-.7;d=Z['e']-t0;q=ar(d);en=np.minimum(1,q/1.2)*np.minimum(1,(d-q)/.6)
for p,ph in((.1,0),(.6,1.3)): put(t0,(lp(nz(d),140)*2.2+lp(nz(d),430)*.5)*(.8+.2*np.sin(2*np.pi*q*2.9+ph))*en,.27,p,.4)
boom(t0+.1,.4,38,1.4);chord(Z['y'],[196,293.7,392,587.3],.05,2.0,.1);[bell(Z['a']+.2+i*.31,3300+240*(i%3),.007,.10,-.5+.3*(i%4),.6) for i in range(6)]
# ---- into the Sun: everything grows, then stops
Z=T['dive9'];solar(Z['a'],Z['q']+.2,.24);whoosh(Z['a'],Z['q']-Z['a']+.1,200,900,.24,(.6,-.3),.95,.8);[bell(Z['a']+.4+i*.7,1174.7,.05*(1-.13*i),1.0,-.1,.95) for i in range(int((Z['q']-Z['a']-.4)/.7)+1)];tone(Z['q'],1.0,196,82,.09,1,.05,.7,0,.6)
Z=T['wait9'];pad(Z['a'],Z['e']-Z['a'],[98],.025,1.0,1.0);[tick(Z['a']+.3+i*.5,1000 if i%2 else 1300,.030,0) for i in range(int((Z['e']-Z['a']-.9)/.5))];bell(Z['d1'],293.7,.05,1.6,-.3,.95);bell(Z['d2'],293.7,.05,1.6,.3,.95)
Z=T['fine9'];ping(Z['a']+.12,.13);whoosh(Z['a']+.15,.8,500,1600,.18,(-.7,0),.6,.5);chord(Z['q2']+.05,[293.7,440,587.3,880,1174.7],.08,1.8,.0);[pop(Z['q']+i*.12,560+80*i,.05,-.2+.1*i) for i in range(4)]
Z=T['fall9'];c=Z['c'];whoosh(Z['a'],c-Z['a'],180,900,.24,(-.4,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);chord(Z['x'],[293.7,370,440,587.3,739.9,880],.07,1.8,.10);[gleam(c+.5+i*.75,12,.7,.034) for i in range(3)];solar(c+.8,Z['e'],.12);whoosh(Z['l']-.3,2.0,400,1300,.16,(-.6,.5),.5,.6);chord(Z['l']+1.0,[293.7,440,587.3,880,1174.7],.07,2.0,.1)
Z=T['jets9'];solar(Z['a'],Z['e'],.12)
for i in range(18): t=Z['a']+.3+i*.27+R.uniform(-.06,.06);(t<Z['e']-.5) and (whoosh(t,.55,300,1500,.05+.09*float(t>Z['j']-.2),(R.uniform(-.7,.7),R.uniform(-.7,.7)),.3,.5),bell(t,PENTA[(i*4)%9]*2,.018,.6,R.uniform(-.7,.7),.9))
Z=T['aurora9'];wind(Z['a'],Z['e'],.06);pad(Z['a'],Z['e']-Z['a'],[146.8,220,293.7,440],.06,1.0,.8);[bell(Z['a']+.2+i*.16,PENTA[(i*5)%9]*2,.020,1.6,np.sin(i*1.7)*.8,.97) for i in range(int((Z['e']-Z['a']-.5)/.16))]
Z=T['rounds9'];D=Z['f']-.25-Z['a'];[bell(Z['a']+.15+D*(.5+.5*np.sign(2*(i+.5)/30-1)*abs(2*(i+.5)/30-1)**(1/3)*(.5**(1/3))/(.5**(1/3))) if 0 else Z['a']+.15+D*(i+.5)/30,PENTA[i*9//30]*(1+(i%2)),.034,.5,np.sin(i*.9)*.7,.85) for i in range(30)];whoosh(Z['f']-.4,1.0,500,1500,.18,(-.8,.3),.6,.5);chord(Z['f']+.3,[392,587.3,784,1174.7],.06,1.4,.03)
Z=T['finale9'];wind(Z['a'],Z['e'],.05);[tick(Z['a']+.2+i*.27,330,.04,-.3) for i in range(int((Z['y']+.6-Z['a'])/.27))];d=Z['y']-Z['a']+.4;q=ar(d);put(Z['a']+.1,bp(nz(d),2400,5200)*(.5+.5*np.sin(2*np.pi*q*2.3))*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.3),.022,-.3,.2);boom(Z['y']+.3,.32,46,.9);chord(Z['b'],[293.7,370,440,587.3,739.9,1174.7],.07,1.8,.07);gleam(Z['b']+.2,14,1.2,.034)
Z=T['next9'];a=Z['a']+.2;[(tick(a+i*.5,1300,.040,.5),(i%3==0) and tick(a+i*.5+.09,900,.035,-.5)) for i in range(int((Z['e']-a-.7)/.5))];boom(Z['h']-.1,.26,50,.7);bell(Z['h'],880,.07,1.4,.5,.9);bell(Z['f'],440,.08,1.8,-.5,.9);boom(Z['f']-.1,.26,46,.8);chord(Z['f']+.8,[293.7,440,587.3],.05,1.6,.1)
# ---- music
seg('Take_the_Lead',.1,A('crown9')+.2,54,-.8,.1,.4);seg('Impact_Prelude',A('crown9'),T['brave9']['q']-.05,8,-1.0,.3,.15);seg('Floating_Cities',A('title9'),A('young9')+.3,2,.2,.3,.6);seg('Frost_Waltz',A('young9'),A('library9')+.2,24,-.9,.4,.4)
seg('Investigations',A('library9'),A('pin9')+.1,54,-1.1,.3,.3);seg('Heroic_Age',A('pin9'),A('where9')+.2,8,-.9,.3,.6);seg('Echoes_of_Time_v2',A('where9'),T['nope9']['w']-.05,4,-.6,.5,.15);seg('Investigations',A('melt9'),A('thin9')+.2,0,-1.1,.5,.4)
seg('Dreams_Become_Real',A('thin9'),A('tilt9')+.2,160,-.6,.5,.4);seg('Impact_Prelude',A('tilt9'),T['tilt9']['s']+.3,40,-1.0,.2,.3);seg('Majestic_Hills',A('launch9'),A('dive9')+.3,20,0,.6,.7);seg('Impact_Prelude',A('dive9'),T['dive9']['q']+.1,60,-.6,.5,.25)
seg('Ascending_the_Vale',A('fine9')+.2,T['fall9']['c']-.05,60,-.6,.3,.15);seg('Heroic_Age',T['fall9']['c']+.7,A('jets9')+.3,56,.8,.9,.9);seg('Take_the_Lead',A('jets9'),A('aurora9')+.3,126,-.9,.3,.6);seg('Dreams_Become_Real',A('aurora9'),A('rounds9')+.3,200,.2,.6,.6)
seg('Heroic_Age',A('rounds9'),A('finale9')+.2,20,-.7,.4,.6);seg('Ascending_the_Vale',A('finale9'),A('next9')+.3,90,.4,.8,1.0);seg('Investigations',A('next9')-.1,E,20,-.7,.7,.6)
finish()
