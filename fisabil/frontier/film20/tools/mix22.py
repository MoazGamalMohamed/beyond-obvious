"""mix22.py (film 20, the clicks of the whales):  RR=/tmp/w/r22 FF=/tmp/w/b20 python mix22.py
The idea of this sound track: the only drum of the whole film is the whale. Its codas (two slow clicks, three quick ones; or five even ones) keep the time; everything round them is water and long, low tones."""
from snd import *
R1=[0,.30,.60,.74,.88];R2=[0,.19,.38,.57,.76]
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def click(t,g=.09,p=0,w=.35): put(t,bp(nz(.045),1300,6500)*np.exp(-ar(.045)*95),g,p,w);put(t,np.sin(2*np.pi*210*ar(.07))*np.exp(-ar(.07)*60),g*.8,p,w)
def coda(t,P=R1,g=.09,p=0,w=.35,k=1.0): [click(t+x*k,g*(1 if i else 1.1),p,w) for i,x in enumerate(P)]
def deep(a,b,g=.10): hum(a,b,49,g*.8);whoosh(a,b-a,110,260,g*.7,(-.3,.3),.5,.6)
def bub(a,b,g=.022): n=max(1,int((b-a)/.16));[pop(a+i*.16+.05*((i*7)%5)/5,300+70*((i*5)%7),g*(.5+.5*((i*3)%4)/4),-.4+.8*((i*11)%9)/9) for i in range(n)]
def song(t,g=.05,p=0): tone(t,1.6,150,95,g,4,.4,.8,p,.7);tone(t+.5,1.4,225,150,g*.6,3,.4,.7,p,.8)
def sparkle(t,n=14,d=1.1,g=.026): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def lock(t,g=.06): chord(t,[293.7,440,587.3,739.9],g,2.4,.03)
Z=T['sleep20'];deep(Z['a'],Z['e'],.13);bub(Z['a']+.4,Z['e'],.012);song(Z['s']+.2,.028,.3)
Z=T['knock20'];deep(Z['a'],Z['e'],.10);whoosh(Z['w']-.2,1.3,120,420,.14,(.4,-.2),.6,.6);coda(Z['k'],R1,.15,-.1)
Z=T['calf20'];hum(Z['a'],Z['e'],98,.04);bub(Z['a']+.1,Z['a']+1.0,.03);[click(Z['q']-.02+x,.05,0) for x in (0,.18,.36)]
Z=T['brain20'];deep(Z['a'],Z['e'],.08);bell(Z['b']-.1,587.3,.05,2.2,0,.93);sparkle(Z['b'],16,1.5,.020)
Z=T['huh20'];deep(Z['a'],Z['e'],.09);bub(Z['a'],Z['e'],.018);coda(Z['a']+.3,R1,.11,.3);coda(Z['a']+2.2,R1,.08,.3)
Z=T['wall20'];deep(Z['a'],Z['e'],.10);coda(Z['a']+.3,R1,.06,-.4);boom(Z['i']+.04,.62,36,1.4);rubble(Z['i']+.08,1.0,.10,26);bub(Z['i']+.2,Z['e'],.030)
Z=T['title20'];boom(Z['a']+.1,.46,40,1.4);whoosh(Z['a'],1.2,900,160,.17,(0,0),.35);coda(Z['a']+.7,R1,.12,-.5);coda(Z['a']+2.3,R1,.09,.3);lock(Z['a']+1.0,.055)
Z=T['dive20'];hum(Z['a'],Z['e'],55,.09);whoosh(Z['a'],Z['e']-Z['a'],700,90,.17,(.4,-.1),.5,.5);bub(Z['a'],Z['e']-1.0,.024);[click(Z['l']+x,.09,0,.5) for x in (0,.45,.9,1.35)]
Z=T['dark20'];hum(Z['a'],Z['e'],41.2,.12);coda(Z['a']+.3,R1,.12,-.6,.5);coda(Z['a']+1.5,R1,.07,.6,.5,.95);coda(Z['a']+2.3,R1,.12,-.5,.5);coda(Z['a']+3.5,R1,.08,.5,.5,.95);lock(Z['b']+.2,.045)
Z=T['clans20'];hum(Z['a'],Z['e'],73.4,.055);coda(Z['a']+.3,R1,.10,-.6);coda(Z['a']+1.3,R2,.10,.6);coda(Z['a']+2.3,R1,.06,-.6)
Z=T['two20'];hum(Z['a'],Z['e'],98,.04);coda(Z['w']-.1,R1,.12,-.4,.25,.9);coda(Z['y']+.35,R2,.12,.4,.25,.9)
Z=T['drone20'];wind(Z['a'],Z['e'],.05);d_=Z['e']-Z['a'];x_=ar(d_);put(Z['a'],(np.sin(2*np.pi*(182*x_+1.2*np.sin(2*np.pi*.7*x_)))+.5*np.sin(2*np.pi*364*x_))*(.8+.2*np.sin(2*np.pi*23*x_))*np.sin(np.pi*x_/d_)**.5,.020,.2,.15);whoosh(Z['a']+.4,1.0,500,2600,.10,(-.3,-.3),.3,.4);pop(Z['k']+.10,240,.13,0);put(Z['k']+.12,bp(nz(.35),700,3500)*np.exp(-ar(.35)*9),.07,0,.2)
Z=T['stick20'];hum(Z['a'],Z['e'],98,.04);pop(Z['q']-.05,300,.09);pop(Z['q']+.06,420,.07);bub(Z['a']+.3,Z['e'],.018);coda(Z['h']-.7,R1,.08,.5);coda(Z['h']+.8,R1,.06,.5)
Z=T['many20'];hum(Z['a'],Z['e'],73.4,.055);n=int((Z['e']-Z['a']-.4)/.11);[click(Z['a']+.2+i*.11+.03*((i*7)%5)/5,.018+.022*i/n,-.9+1.8*((i*13)%17)/17,.4) for i in range(n)];lock(Z['n']+.6,.05)
Z=T['ask20'];hum(Z['a'],Z['e'],82.4,.05);n=int((Z['e']-Z['a']-.3)/.17);[tick(Z['a']+.15+i*.17,1300+300*((i*3)%4)/4,.016,-.5+((i*5)%7)/7) for i in range(n)];bell(Z['n']+.4,440,.045,2.2,0,.93)
Z=T['rhythm20'];hum(Z['a'],Z['e'],98,.045);coda(Z['r']-.1,R1,.10,-.4,.25,.7);coda(Z['p']-.1,R1,.09,-.1,.25,.45);coda(Z['o']-.1,R1,.09,.2,.25,.55);bell(Z['o']+.45,1174.7,.06,1.6,.3,.9);[bell(Z[q]-.05,v,.045,1.4,-.4,.9) for q,v in (('r',587.3),('p',739.9),('o',880))]
Z=T['mix20'];hum(Z['a'],Z['e'],73.4,.055);[(pop(Z['a']+.2+j*.13,380+50*j,.05,-.5+.2*j)) for j in range(6)];n=50;[bell(Z['m']-.6+1.9*i/n,PENTA[(i*4)%9]*(1+(i%2)),.018,.9,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];lock(Z['m']+1.3,.055)
Z=T['letters20'];hum(Z['a'],Z['e'],98,.045);[(tick(Z['a']+.45+i*.22,420-30*i,.10,(.4,0,-.4)[i]),boom(Z['a']+.45+i*.22,.07,120,.2)) for i in range(3)];t2=Z['w']+.52*(Z['e']-Z['w']);[(whoosh(q,.5,400,1200,.07,(-.2,.2),.6,.3),tick(q+.52,440,.09,.2),tick(q+.55,380,.07,-.2),bell(q+.55,v,.05,1.4,0,.9)) for q,v in ((Z['w']-.35,587.3),(t2,739.9))]
Z=T['fast20'];hum(Z['a'],Z['e'],82.4,.05);[click(Z['a']+.2+x*1.2,.09,-.3,.2) for x in R1];coda(Z['f'],R1,.09,0,.2,.45);[tick(Z['d']-.2+i*.09,900+120*i,.035,-.3+.2*i) for i in range(4)];tone(Z['s']+.2,.8,146.8,146.8,.045,6,.06,.35,0,.3)
Z=T['vowel20'];hum(Z['a'],Z['e'],73.4,.05);[(tone(Z[q],.9,f,f*.97,.040,7,.08,.4,p,.35),tone(Z[q],.9,h,h*.98,.022,2,.08,.4,p,.4),bell(Z[q],b,.045,2.0,p,.92)) for q,f,h,p,b in (('l',146.8,740,.4,587.3),('y',146.8,2200,-.4,880))]
Z=T['proud20'];hum(Z['a'],Z['e'],98,.04);boing(Z['q']-.12,.06,330,0);whoosh(Z['s']+.1,.9,250,1100,.13,(-.5,.5),.5,.4);bub(Z['a'],Z['e'],.030)
Z=T['babble20'];hum(Z['a'],Z['e'],98,.045);n=int((Z['m']-Z['a']-.3)/.13);[click(Z['a']+.2+i*.13+.05*((i*7)%5)/5,.030+.016*((i*3)%4),-.4+.8*((i*5)%7)/7,.2) for i in range(n)];coda(Z['m']-.8,R1,.08,.5);coda(Z['m']+.1,R1,.10,-.3,.3,.8);lock(Z['m']+.9,.045)
Z=T['birth20'];wind(Z['a'],Z['e'],.05);pad(Z['a'],Z['e']-Z['a'],[146.8,220,293.7],.06,.8,.8);d_=Z['e']-Z['a'];x_=ar(d_);put(Z['a'],np.sin(2*np.pi*182*x_)*np.sin(np.pi*x_/d_)**.5,.010,.3,.15);whoosh(Z['b']-.1,1.2,400,2200,.13,(0,0),.3,.5);lock(Z['b']+.2,.06)
Z=T['sink20'];hum(Z['a'],Z['e'],55,.09);whoosh(Z['a']+.1,Z['e']-Z['a'],500,110,.15,(-.1,.1),.6,.4);bub(Z['a']+.2,Z['e'],.026);tone(Z['l'],1.2,330,220,.024,3,.1,.7,0,.6)
Z=T['lift20'];pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8],.07,.6,.5);whoosh(Z['a']+.1,Z['u']-Z['a']+.3,120,900,.15,(-.3,0),.8,.3);whoosh(Z['n']-.4,1.2,160,700,.12,(.5,0),.6,.4);song(Z['n'],.026,-.4);bub(Z['a'],Z['e'],.018);bell(Z['u']+.2,587.3,.05,2.2,0,.93);bell(Z['h'],739.9,.05,2.4,.2,.93)
Z=T['fam20'];pad(Z['a'],Z['e']-Z['a'],[73.4,110],.06,.5,.5);[coda(Z['p']-.2+j*.30*3,R1,.075-.006*j,(-.7,.7,-.3,.4)[j%4],.4,.5) for j in range(4) if Z['p']+j*.9<Z['e']];n=20;[bell(Z['p']-.2+i*.12,PENTA[(i*3)%9],.018,1.2,-.8+1.6*((i*7)%n)/n,.9) for i in range(n)]
Z=T['what20'];deep(Z['a'],Z['e'],.09);n=26;[click(Z['a']+.3+i*(Z['n']-Z['a']-.4)/n,.028,-.7+1.4*((i*7)%n)/n,.45) for i in range(n)];bell(Z['y'],440,.045,2.6,0,.94)
Z=T['predict20'];wind(Z['a'],Z['e'],.05);hum(Z['a'],Z['e'],73.4,.05);[(click(Z['a']+.2+(Z['p']-Z['a']-.2)*(i+1)/11,.07,.6-.13*i,.25),bell(Z['a']+.2+(Z['p']-Z['a']-.2)*(i+1)/11,PENTA[min(i,8)],.026,1.0,.6-.13*i,.9)) for i in range(10)];whoosh(Z['d']-.7,1.9,220,1700,.17,(0,0),.5,.6);put(Z['d']+.2,bp(nz(1.4),500,3800)*np.exp(-ar(1.4)*2.6),.085,0,.3);boom(Z['d']+.3,.22,52,1.0)
Z=T['fall20'];c=Z['c']+.25;coda(Z['c']-1.0,R1,.16,0,.3);boom(c,.60,38,1.6);rubble(c+.05,1.6,.14,42);whoosh(c+.05,2.4,900,200,.24,(-.5,.5),.3,.6);coda(Z['c']+.7,R1,.12,0,.5);coda(Z['s']-.1,R1,.14,0,.5);bub(c+.1,Z['e'],.030);n=40;[bell(c+.5+i*2.4/n,PENTA[(i*5)%9]*(1+(i%3==0)),.022,1.1,-.9+1.8*((i*7)%n)/n,.9) for i in range(n)];lock(Z['s']+.1,.07);song(Z['s']+.6,.035,0)
Z=T['left20'];hum(Z['a'],Z['e'],82.4,.05);[coda(Z['a']+.2+j*.28,P,.035,-.5,.25,.3) for j,P in enumerate((R1,R2,[0,.15,.55,.7],[0,.4,.55,.7,1.05]))];lock(Z['l'],.045);bell(Z['m'],440,.05,2.6,.4,.94)
Z=T['now20'];hum(Z['a'],Z['e'],98,.04);bub(Z['a'],Z['e'],.016);pop(Z['q']-.08,520,.05)
Z=T['listen20'];hum(Z['a'],Z['e'],98,.045);tone(Z['q']-.05,.3,520,390,.03,2,.02,.15,.3,.3);coda(Z['l']+.1,R1,.06,-.4,.25);lock(Z['l']+.5,.045)
Z=T['earth20'];wind(Z['a'],Z['e'],.05);pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8,220],.07,.8,.8);put(Z['w']-.8,bp(nz(1.6),300,2400)*np.sin(np.pi*ar(1.6)/1.6),.05,.4,.4);coda(Z['w']-.1,R1,.08,.4,.5);sparkle(Z['l'],20,2.0,.020)
Z=T['scroll20'];hum(Z['a'],Z['e'],55,.09);n=16;[put(Z['a']+.4+i*.22,bp(nz(.05),2500,7500)*np.exp(-ar(.05)*70),.022*(.5+.5*((i*3)%4)/4),-.5+((i*7)%9)/9,.2) for i in range(n)];boom(Z['b'],.30,46,1.3)
Z=T['ash20'];hum(Z['a'],Z['e'],55,.09);tone(Z['a']+.3,max(.6,Z['h']+.6-Z['a']),1200,1600,.014,2,.3,.4,0,.5);[bell(Z['h']-.4+i*.17,PENTA[i%9]*2,.026,1.4,-.7+1.4*i/9,.92) for i in range(9)];chord(Z['e']-2.0,[293.7,440,587.3,880],.055,2.6,.06);boom(Z['e']-2.0,.36,40,1.5)
# ---- music
seg('Long_Note_Two',.1,A('calf20')+.2,28,-.2,.5,.3);seg('Frost_Waltz',A('calf20'),A('brain20')+.2,24,-.6,.3,.3);seg('Echoes_of_Time_v2',A('brain20'),T['wall20']['i']+.1,4,-.4,.4,.2);seg('Impact_Prelude',T['title20']['a'],A('dive20')+.2,60,-.2,.2,.5)
seg('Floating_Cities',A('dive20'),A('clans20')+.3,30,-.4,.4,.4);seg('Frost_Waltz',A('clans20'),A('drone20')+.2,60,-.6,.3,.3);seg('Investigations',A('drone20'),A('many20')+.2,8,-.6,.3,.3);seg('Floating_Cities',A('many20'),A('rhythm20')+.2,60,-.4,.3,.3);seg('Take_the_Lead',A('rhythm20'),A('letters20')+.2,8,-.6,.3,.3)
seg('Investigations',A('letters20'),A('vowel20')+.2,54,-.6,.3,.3);seg('Dreams_Become_Real',A('vowel20'),A('proud20')+.2,40,-.4,.3,.3);seg('Frost_Waltz',A('proud20'),A('birth20')+.2,24,-.6,.3,.4);seg('Ascending_the_Vale',A('birth20'),A('sink20')+.2,60,-.1,.5,.4);seg('Echoes_of_Time_v2',A('sink20'),A('lift20')+.2,40,-.4,.3,.3);seg('Dreams_Become_Real',A('lift20'),A('what20')+.3,70,-.1,.4,.5);seg('Long_Note_Two',A('what20'),A('predict20')+.2,60,-.4,.4,.4)
seg('Impact_Prelude',A('predict20'),T['fall20']['c']+.1,40,-.5,.4,.1);seg('Heroic_Age',T['fall20']['c']+.8,A('left20')+.4,56,.8,.9,.7);seg('Floating_Cities',A('left20'),A('now20')+.2,30,-.5,.4,.3);seg('Frost_Waltz',A('now20'),A('earth20')+.3,24,-.5,.3,.4);seg('Dreams_Become_Real',A('earth20'),A('scroll20')+.3,40,.1,.5,.6);seg('Echoes_of_Time_v2',A('scroll20'),E,4,-.3,.4,.8)
finish()
