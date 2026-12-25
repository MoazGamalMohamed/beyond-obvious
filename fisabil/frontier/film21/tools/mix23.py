"""mix23.py (film 21, the burnt book):  RR=/tmp/w/r23 FF=/tmp/w/j21 python mix23.py
The idea of this sound track: the book is dry rustle and soft crackle; every letter that is read is one plucked string. Alone at first, a whole harp at the end."""
from snd import *
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def pluck(t,f=293.7,g=.07,p=0,d=1.6): x=ar(d);put(t,(np.sin(2*np.pi*f*x)+.45*np.sin(4*np.pi*f*x)*np.exp(-x*3)+.22*np.sin(6*np.pi*f*x)*np.exp(-x*6))*np.exp(-x*3.2)*np.minimum(1,x*350),g,p,.55)
def harp(t,n=8,step=.09,g=.05,up=1): [pluck(t+i*step,PENTA[(i if up else n-1-i)%9]*(1+(i>=9)),g,-.5+i/n) for i in range(n)]
def paper(a,b,g=.05,p=0): n=max(1,int((b-a)/.16));[put(a+i*.16+.05*((i*7)%5)/5,bp(nz(.13),1400,6000)*np.sin(np.pi*ar(.13)/.13)*(.4+.6*((i*5)%4)/3),g,p+.3*((i%3)-1),.25) for i in range(n)]
def crack(a,b,g=.05): n=max(1,int((b-a)/.10));[put(a+i*.10+.05*((i*7)%9)/9,bp(nz(.03),900,4200)*np.exp(-ar(.03)*150),g*(.3+.7*((i*5)%7)/6),-.6+1.2*((i*11)%13)/13,.25) for i in range(n)]
def fire(a,b,g=.05): put(a,bp(nz(b-a),150,900)*np.sin(np.pi*ar(b-a)/(b-a))**.4,g,0,.3);crack(a,b,g*.7)
def lock(t,g=.06): chord(t,[293.7,440,587.3,739.9],g,2.4,.03)
Z=T['volc21'];hum(Z['a'],Z['e'],49,.10);wind(Z['a'],Z['e'],.05);boom(Z['b']-.05,.42,34,1.8);put(Z['b'],bp(nz(2.0),50,420)*np.exp(-ar(2.0)*1.3)*np.minimum(1,ar(2.0)*6),.22,0,.5);crack(Z['b']+.3,Z['e'],.035)
Z=T['bury21'];hum(Z['a'],Z['e'],49,.09);whoosh(Z['a'],Z['e']-Z['a'],120,420,.17,(-.3,.3),.7,.5);rubble(Z['h'],1.4,.06,20);paper(Z['a']+.2,Z['h'],.03)
Z=T['char21'];hum(Z['a'],Z['e'],55,.08);fire(Z['a'],Z['k']+.3,.07);bell(Z['v'],440,.05,2.2,0,.93);boom(Z['k'],.16,60,.6)
Z=T['wood21'];hum(Z['a'],Z['e'],98,.03);fire(Z['a'],Z['e'],.035);boing(Z['q']-.12,.06,240,0);boom(Z['n']-.02,.14,90,.3)
Z=T['crumb21'];hum(Z['a'],Z['e'],55,.07);paper(Z['o']-.1,Z['c'],.05,.2);crack(Z['c']-.2,Z['c']+1.7,.09);put(Z['c'],bp(nz(1.5),1500,7000)*np.exp(-ar(1.5)*2.4),.05,.2,.3);tone(Z['c']+.2,1.4,330,196,.028,3,.1,.7,0,.6)
Z=T['wall21'];hum(Z['a'],Z['e'],49,.09);boom(Z['i']+.04,.62,36,1.4);rubble(Z['i']+.08,1.0,.10,26)
Z=T['title21'];boom(Z['a']+.1,.46,40,1.4);whoosh(Z['a'],1.2,900,160,.17,(0,0),.35);paper(Z['a']+.3,Z['a']+1.5,.04);lock(Z['a']+.9,.055)
Z=T['knife21'];hum(Z['a'],Z['e'],73.4,.055);put(Z['k']-.35,bp(nz(.5),3000,8000)*np.sin(np.pi*ar(.5)/.5)**2,.035,.4,.4);paper(Z['k'],Z['l']+.6,.05,.1);[whoosh(Z['l']+.2+i*.22,.5,500,1800,.045,(-.4+.2*i,.2),.5,.3) for i in range(5)]
Z=T['roll21'];hum(Z['a'],Z['e'],98,.04);pop(Z['q']-.08,300,.09);boing(Z['q']-.02,.05,300,.2);paper(Z['l']-.2,Z['l']+.4,.05)
Z=T['thru21'];hum(Z['a'],Z['e'],73.4,.055);whoosh(Z['t']-.4,1.2,300,1500,.10,(-.2,.2),.5,.5);[bell(Z['t']-.2+i*.10,PENTA[i%9]*2,.022,1.4,-.6+1.2*i/12,.92) for i in range(12)]
Z=T['years21'];hum(Z['a'],Z['e'],82.4,.05);n=int((Z['e']-Z['a']-.3)/.16);[tick(Z['a']+.15+i*.16,900+200*(i%2),.028,-.3+.6*(i%2)) for i in range(n)];wind(Z['a'],Z['e'],.04);bell(Z['e']-.7,587.3,.045,2.0,0,.93)
Z=T['beam21'];hum(Z['a'],Z['e'],61.7,.065);tone(Z['r'],max(.6,Z['e']-Z['r']-.2),220,222,.022,3,.3,.4,0,.4);whoosh(Z['r']-.1,.7,500,3000,.12,(-.7,.6),.3,.35);n=int((Z['w']-Z['d']+.4)/.11);[bell(Z['d']-.2+i*.11,PENTA[(i*2)%9],.024,1.1,.3+.4*((i*5)%7)/7,.9) for i in range(n)]
Z=T['black21'];hum(Z['a'],Z['e'],49,.09);paper(Z['a']+.2,Z['i'],.025);whoosh(Z['p']-.5,1.6,900,90,.16,(0,0),.5,.5);tone(Z['p'],1.4,220,147,.028,3,.1,.7,0,.6)
Z=T['here21'];hum(Z['a'],Z['e'],55,.06);pop(Z['a']+.2,420,.09);pop(Z['a']+.34,560,.07);tone(Z['s'],.35,390,560,.03,2,.02,.15,.2,.3)
Z=T['world21'];hum(Z['a'],Z['e'],98,.05);n=int((Z['w']-Z['a']+.6)/.07);[tick(Z['a']+.1+i*.07,1100+300*((i*3)%4)/4,.020,-.9+1.8*((i*7)%11)/11) for i in range(n)];harp(Z['r']-.2,6,.10,.03);boom(Z['p']-.05,.18,70,.6);lock(Z['p']+.02,.07);sparkle_=[bell(Z['p']+.1+i*.07,PENTA[(i*4)%9]*2,.022,1.2,-.8+1.6*i/14,.9) for i in range(14)]
Z=T['stare21'];hum(Z['a'],Z['e'],82.4,.05);n=int((Z['e']-Z['a']-.3)/.5);[tick(Z['a']+.2+i*.5,1000+250*(i%2),.045,-.6) for i in range(n)]
Z=T['crack21'];hum(Z['a'],Z['e'],55,.08);crack(Z['a']+.3,Z['e']-.2,.055);tone(Z['k'],1.6,293.7,311,.020,3,.4,.6,0,.6)
Z=T['ink21'];hum(Z['a'],Z['e'],73.4,.055);whoosh(Z['i']-.5,.8,200,1800,.13,(0,0),.7,.3);boom(Z['i']-.02,.20,60,.8);pluck(Z['i'],293.7,.13,0,2.6);lock(Z['i']+.12,.06);boing(Z['i']+.3,.04,440,.3)
Z=T['teach21'];hum(Z['a'],Z['e'],98,.05);n=32;d_=(Z['e']-Z['a']-.6)/n;[(tick(Z['a']+.3+i*d_,1400,.018,-.5+(i%8)/8),pluck(Z['a']+.3+i*d_,PENTA[(i*4)%9],.035,-.4+.1*(i%8),.9) if (i*7)%5<2 else None) for i in range(n)]
Z=T['night21'];wind(Z['a'],Z['e'],.030);n=int((Z['e']-Z['a']-.4)/.42);[put(Z['a']+.2+i*.42,np.sin(2*np.pi*4200*ar(.16))*(np.sin(2*np.pi*32*ar(.16))**2)*np.sin(np.pi*ar(.16)/.16),.008,.6-1.2*(i%2),.5) for i in range(n)];pad(Z['a'],Z['e']-Z['a'],[73.4,110],.055,.6,.6);harp(Z['l']-.1,14,.10,.055)
Z=T['word21'];hum(Z['a'],Z['e'],73.4,.06);crack(Z['a'],Z['r'],.02);d_=(Z['r']+.3-Z['a']-.15)/8;[pluck(Z['a']+.3+i*d_,[293.7,329.6,392,440,493.9,587.3,659.3,880][i],.085,-.5+i/8,2.2) for i in range(8)];lock(Z['y'],.07)
Z=T['cloth21'];hum(Z['a'],Z['e'],98,.045);whoosh(Z['a'],1.0,300,1400,.15,(-.4,.4),.4,.4);harp(Z['a']+.1,8,.07,.05);[pop(Z['w']-.25+i*.09,420+70*i,.05,-.5+.3*i) for i in range(4)];boom(Z['a']+.35,.14,80,.4)
Z=T['fall21'];c=Z['c']+.25;boom(c,.60,38,1.6);rubble(c+.05,1.6,.14,42);whoosh(c+.05,2.4,900,200,.24,(-.5,.5),.3,.6);n=26;[pluck(c+.7+i*2.4/n,PENTA[(i*2)%9]*(1+(i>12)),.050,.7-1.4*i/n,1.6) for i in range(n)];paper(Z['x'],Z['e']-.6,.035,-.2);lock(Z['s'],.07)
Z=T['unroll21'];hum(Z['a'],Z['e'],73.4,.055);boom(Z['b']-.3,.18,60,.8);whoosh(Z['b']-.4,max(1.0,Z['l']-Z['b']+.8),300,1600,.13,(-.6,.6),.6,.5);paper(Z['b']-.2,Z['l']+.5,.04,.2);n=22;d_=(Z['l']+.4-Z['b'])/n;[pluck(Z['b']+i*d_,PENTA[(i*3)%9]*(1+(i%4==3)),.055,-.6+1.2*i/n,1.5) for i in range(n)];lock(Z['n'],.065)
Z=T['text21'];wind(Z['a'],Z['e'],.035);pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8],.06,.6,.8);fire(Z['a'],Z['b'],.045);n=7;[(tick(Z['a']+.15+i*(Z['e']-Z['a'])/6.2,240,.05,0),pluck(Z['a']+.15+i*(Z['e']-Z['a'])/6.2,PENTA[i],.055,-.2,2.0)) for i in range(6)];lock(Z['h'],.06)
Z=T['glad21'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,300,0);harp(Z['a']+.2,7,.13,.035)
Z=T['name21'];hum(Z['a'],Z['e'],61.7,.065);bell(Z['n'],440,.045,2.4,0,.94);pluck(Z['t'],293.7,.06,.2,2.2);tone(Z['t']+.2,1.3,294,247,.022,3,.1,.7,0,.6)
Z=T['many21'];hum(Z['a'],Z['e'],55,.09);whoosh(Z['a'],Z['e']-Z['a'],120,500,.12,(-.2,.2),.6,.6);paper(Z['h'],Z['e']-.2,.022);bell(Z['w'],440,.045,2.4,0,.94)
Z=T['lost21'];pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8],.065,.6,.8);n=34;[pluck(Z['a']+.3+i*(Z['e']-Z['a']-1.0)/n,PENTA[(i*4)%9]*(1+(i%3==2)),.020+.030*i/n,-.8+1.6*((i*7)%n)/n,1.6) for i in range(n)];lock(Z['r'],.05)
Z=T['go21'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.06,400,0);[pop(Z['l']-.1+i*.14,420+90*i,.05,.1*i) for i in range(4)];harp(Z['l']+.2,6,.08,.04)
Z=T['dome21'];wind(Z['a'],Z['e'],.05);hum(Z['a'],Z['e'],55,.08);put(Z['a']+.2,bp(nz(2.6),70,300)*np.sin(np.pi*ar(2.6)/2.6),.10,.2,.5);boom(Z['n'],.30,46,1.3);[bell(Z['f']-.2+i*.13,PENTA[(i*4)%9]*2,.020,1.4,-.9+1.8*((i*5)%14)/14,.93) for i in range(14)]
Z=T['cam21'];hum(Z['a'],Z['e'],55,.09);whoosh(Z['a']+.1,1.4,120,600,.13,(-.4,.4),.5,.5);[(tick(q,700,.07,-.1),tick(q+.09,520,.06,.1)) for q in (Z['c'],Z['s']-.05)];[bell(Z['s']-.2+i*.16,PENTA[i%9]*2,.024,1.4,-.7+1.4*i/9,.92) for i in range(9)];chord(Z['e']-2.0,[293.7,440,587.3,880],.055,2.6,.06);boom(Z['e']-2.0,.36,40,1.5)
# ---- music
seg('Long_Note_Two',.1,A('wood21')+.2,28,-.2,.5,.3);seg('Investigations',A('wood21'),A('crumb21')+.2,8,-.6,.3,.3);seg('Echoes_of_Time_v2',A('crumb21'),T['wall21']['i']+.1,4,-.4,.4,.2);seg('Impact_Prelude',T['title21']['a'],A('knife21')+.2,60,-.2,.2,.5)
seg('Echoes_of_Time_v2',A('knife21'),A('roll21')+.2,40,-.4,.3,.3);seg('Investigations',A('roll21'),A('thru21')+.2,54,-.6,.3,.3);seg('Floating_Cities',A('thru21'),A('beam21')+.3,30,-.4,.4,.4);seg('Take_the_Lead',A('beam21'),A('black21')+.2,8,-.6,.3,.3);seg('Long_Note_Two',A('black21'),A('here21')+.2,60,-.2,.4,.3)
seg('Frost_Waltz',A('here21'),A('world21')+.2,24,-.6,.3,.3);seg('Take_the_Lead',A('world21'),A('stare21')+.2,40,-.6,.3,.3);seg('Investigations',A('stare21'),A('crack21')+.2,8,-.6,.3,.3);seg('Long_Note_Two',A('crack21'),T['ink21']['i']+.1,28,-.2,.4,.2);seg('Dreams_Become_Real',T['ink21']['i'],A('teach21')+.3,40,-.3,.3,.4)
seg('Floating_Cities',A('teach21'),A('night21')+.2,60,-.4,.3,.4);seg('Dreams_Become_Real',A('night21'),A('cloth21')+.2,70,-.2,.5,.3);seg('Frost_Waltz',A('cloth21'),A('fall21')+.2,60,-.5,.3,.3);seg('Impact_Prelude',A('fall21'),T['fall21']['c']+.1,40,-.5,.4,.1);seg('Heroic_Age',T['fall21']['c']+.8,A('unroll21')+.4,56,.8,.9,.7)
seg('Ascending_the_Vale',A('unroll21'),A('text21')+.4,60,-.1,.5,.5);seg('Dreams_Become_Real',A('text21'),A('glad21')+.3,40,-.1,.5,.4);seg('Frost_Waltz',A('glad21'),A('name21')+.2,24,-.5,.3,.3);seg('Long_Note_Two',A('name21'),A('lost21')+.3,28,-.2,.4,.4);seg('Ascending_the_Vale',A('lost21'),A('go21')+.2,30,-.1,.5,.3);seg('Frost_Waltz',A('go21'),A('dome21')+.2,60,-.5,.3,.3);seg('Echoes_of_Time_v2',A('dome21'),E,4,-.3,.4,.8)
finish()
