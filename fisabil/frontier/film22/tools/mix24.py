"""mix24.py (film 22, the film of the sky):  RR=/tmp/w/r24 FF=/tmp/w/s22 python mix24.py
The idea of this sound track: the camera's soft double click keeps the time of the whole film; everything it finds is one bell. A quiet sky at first, a sky full of bells at the end."""
from snd import *
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def lock(t,g=.06): chord(t,[293.7,440,587.3,739.9],g,2.4,.03)
def click(t,g=.07,p=0): tick(t,760,g,p-.05);tick(t+.08,540,g*.85,p+.05)
def bells(a,b,n,g=.022,k=2): [bell(a+i*(b-a)/n,PENTA[(i*4)%9]*k,g,1.4,-.8+1.6*((i*5)%n)/n,.92) for i in range(n)]
def motor(a,d,f0=70,f1=180,g=.05): tone(a,d,f0,f1,g,3,.15,.4,0,.35);whoosh(a,d,140,620,g*2,(-.3,.3),.5,.35)
def crick(a,b,g=.008): [put(a+.2+i*.42,np.sin(2*np.pi*4200*ar(.16))*(np.sin(2*np.pi*32*ar(.16))**2)*np.sin(np.pi*ar(.16)/.16),g,.6-1.2*(i%2),.5) for i in range(max(1,int((b-a-.4)/.42)))]
Z=T['still22'];wind(Z['a'],Z['e'],.035);crick(Z['a'],Z['e']);hum(Z['a'],Z['e'],73.4,.05);bell(Z['s'],587.3,.040,2.4,.2,.93)
Z=T['boil22'];hum(Z['a'],Z['e'],55,.10);whoosh(Z['b']-.3,1.8,120,700,.17,(-.5,.5),.5,.5);boom(Z['b'],.30,44,1.2);bells(Z['b'],Z['e']-.2,14,.024)
Z=T['burst22'];hum(Z['a'],Z['e'],49,.09);boom(Z['x'],.40,38,1.5);put(Z['x'],bp(nz(1.6),200,2400)*np.exp(-ar(1.6)*2.4)*np.minimum(1,ar(1.6)*8),.08,0,.5);whoosh(Z['r']-.2,1.1,400,1500,.12,(-.7,.7),.4,.4);tone(Z['n'],1.2,220,165,.026,3,.1,.7,0,.6)
Z=T['passed22'];hum(Z['a'],Z['e'],98,.04);whoosh(Z['a'],.9,900,300,.12,(.6,-.2),.3,.4);boing(Z['q']-.12,.05,360,0)
Z=T['needle22'];hum(Z['a'],Z['e'],73.4,.05);whoosh(Z['t']-.2,1.2,900,2600,.06,(-.2,.2),.5,.5);bell(Z['n']+.1,1174.6,.045,2.0,0,.92)
Z=T['wall22'];hum(Z['a'],Z['e'],49,.09);boom(Z['i']+.04,.62,36,1.4);rubble(Z['i']+.08,1.0,.10,26)
Z=T['title22'];boom(Z['a']+.1,.46,40,1.4);whoosh(Z['a'],1.2,900,160,.17,(0,0),.35);[click(Z['a']+.35+i*.16,.05) for i in range(5)];lock(Z['a']+.95,.055)
Z=T['mirror22'];hum(Z['a'],Z['e'],82.4,.055);whoosh(Z['a'],1.4,300,1200,.12,(-.4,.4),.5,.5);bell(Z['m'],880,.045,2.4,0,.94);n=20;[bell(Z['f']-.3+i*(Z['n']+.6-Z['f'])/n,PENTA[(i*2)%9]*2,.017,1.0,-.7+1.4*i/n,.9) for i in range(n)]
Z=T['car22'];hum(Z['a'],Z['e'],73.4,.055);boom(Z['c']-.05,.20,60,.8);click(Z['c']+.3,.08);tone(Z['k'],.25,392,392,.028,3,.02,.1,.2,.3);tone(Z['k']+.3,.3,392,392,.028,3,.02,.12,.2,.3)
Z=T['smile22'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,420,0);[tick(Z['s']+i*.22,1000,.04) for i in range(3)];click(Z['s']+.75,.12);lock(Z['s']+.80,.04)
Z=T['screens22'];hum(Z['a'],Z['e'],73.4,.05);n=30;d_=(Z['s']+.5-Z['a']-.2)/n;[pop(Z['a']+.2+i*d_,300+16*i,.030,-.8+1.6*((i*7)%n)/n) for i in range(n)];lock(Z['s']+.3,.05)
Z=T['wide22'];wind(Z['a'],Z['e'],.05);hum(Z['a'],Z['e'],61.7,.065);whoosh(Z['w']-.4,1.8,150,600,.12,(-.7,.7),.6,.5);tone(Z['s'],1.0,294,220,.024,3,.1,.5,0,.5);crick(Z['a'],Z['e'],.006)
Z=T['jump22'];hum(Z['a'],Z['e'],82.4,.05);motor(Z['j']-.1,max(.8,Z['s']-Z['j']),70,190,.055);boom(Z['s']-.05,.16,70,.5);click(Z['s'],.07);bell(Z['n'],1174.6,.032,2.6,.2,.94)
Z=T['tons22'];hum(Z['a'],Z['e'],55,.09);[motor(Z['t']-.15+i*1.1,.75,55,150,.06) for i in range(max(1,int((Z['e']-Z['t'])/1.1)))];[boom(Z['t']+.55+i*1.1,.20,50,.6) for i in range(max(1,int((Z['e']-Z['t']-.3)/1.1)))]
Z=T['next22'];hum(Z['a'],Z['e'],98,.045);click(Z['a']+.5,.10);boing(Z['q']-.12,.05,460,0);click(Z['q2']+.15,.10)
Z=T['tiles22'];wind(Z['a'],Z['e'],.03);hum(Z['a'],Z['e'],73.4,.05);n=int((Z['e']-Z['a']-.5)/.21);[(click(Z['a']+.25+i*.21,.040,-.6+1.2*((i*5)%9)/9),bell(Z['a']+.27+i*.21,PENTA[(i*3)%9]*2,.014,1.0,-.6+1.2*((i*5)%9)/9,.9)) for i in range(n)]
Z=T['comp22'];hum(Z['a'],Z['e'],98,.045);[tick(Z['a']+.2+i*.12,1200+150*(i%3),.018,.4*((i%3)-1)) for i in range(int((Z['e']-Z['a']-.4)/.12))];whoosh(Z['l']-.2,.9,400,1500,.09,(-.5,.2),.4,.4);click(Z['l']+.7,.06)
Z=T['erase22'];hum(Z['a'],Z['e'],61.7,.065);whoosh(Z['w']-.1,Z['x']-Z['w'],2600,500,.12,(.7,-.7),.4,.4);boom(Z['x'],.20,60,.9);bell(Z['x'],880,.075,2.8,.1,.94);lock(Z['x']+.08,.055)
Z=T['alert22'];hum(Z['a'],Z['e'],73.4,.055);[tick(Z['a']+.2+i*.25,1000+250*(i%2),.030) for i in range(int((Z['e']-Z['a']-.3)/.25))];bells(Z['m']-.1,Z['r']+1.0,16,.024)
Z=T['start22'];wind(Z['a'],Z['e'],.04);hum(Z['a'],Z['e'],73.4,.06);motor(Z['b']-.8,1.3,50,110,.05);boom(Z['b']+.2,.24,56,1.0);lock(Z['b']+.2,.075)
Z=T['fall22'];c=Z['c']+.25;boom(c,.60,38,1.6);rubble(c+.05,1.6,.14,42);whoosh(c+.05,2.4,900,200,.24,(-.5,.5),.3,.6);n=26;[bell(c+.7+i*2.6/n,PENTA[(i*2)%9]*(1+(i>12)),.036,1.8,.7-1.4*i/n,.93) for i in range(n)];whoosh(Z['m']-.3,2.0,160,700,.14,(-.8,.8),.5,.5);lock(Z['m'],.075)
Z=T['many22'];hum(Z['a'],Z['e'],55,.07);n=46;[tick(Z['s']+(Z['k']+.3-Z['s'])*(i/n)**.8,900+500*((i*7)%11)/11,.022,-.9+1.8*((i*7)%n)/n) for i in range(n)];bells(Z['s'],Z['k']+.3,18,.020);lock(Z['k']+.35,.055)
Z=T['dizzy22'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.06,330,0);[tone(Z['h']+i*.42,.42,392+60*(i%2),452-60*(i%2),.018,2,.08,.12,.4*(-1)**i,.4) for i in range(int((Z['e']-Z['h'])/.42))]
Z=T['tower22'];hum(Z['a'],Z['e'],55,.08);boom(Z['b']+.05,.26,50,.9);whoosh(Z['d']-.3,1.8,150,900,.12,(-.5,.5),.7,.4);[tick(Z['d']+i*.2,1100,.035,.5) for i in range(int((Z['e']-Z['d']-.2)/.2))]
Z=T['three22'];hum(Z['a'],Z['e'],61.7,.06);[(whoosh(q-.2,1.6,500,1800,.08,(-.6+.5*i,.6-.5*i),.5,.5),bell(q,[587.3,739.9,880][i],.045,2.6,-.4+.4*i,.94)) for i,q in enumerate((Z['o'],(Z['o']+Z['n'])/2,Z['n']))]
Z=T['tens22'];hum(Z['a'],Z['e'],73.4,.055);whoosh(Z['a']+.1,2.0,400,1800,.08,(.7,-.7),.5,.5);bells(Z['a']+.2,Z['e']-.4,20,.024)
Z=T['name22'];wind(Z['a'],Z['e'],.03);crick(Z['a'],Z['e'],.006);pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8],.06,.6,.8);bell(Z['s'],587.3,.050,2.8,.2,.94);bell(Z['w'],739.9,.035,2.8,-.2,.94)
Z=T['gal22'];hum(Z['a'],Z['e'],55,.08);whoosh(Z['f']-.5,2.2,140,900,.13,(-.7,.7),.6,.6);tone(Z['h'],max(1.2,Z['e']-Z['h']-.2),110,116,.034,3,.5,.6,0,.6);tone(Z['h'],max(1.2,Z['e']-Z['h']-.2),165,164,.020,3,.5,.6,.2,.6)
Z=T['dark22'];hum(Z['a'],Z['e'],49,.09);tone(Z['a']+.2,Z['e']-Z['a']-.4,98,104,.030,3,.5,.7,0,.6);bell(Z['k'],440,.040,2.6,0,.94)
Z=T['reel22'];pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8],.06,.6,.8);n=int((Z['e']-Z['a']-.4)/.115);[tick(Z['a']+.2+i*.115,820+80*(i%2),.020,.3*(-1)**i) for i in range(n)];lock(Z['k'],.06)
Z=T['gift22'];wind(Z['a'],Z['e'],.03);pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8,220],.07,.7,.9);boom(Z['s'],.24,50,1.2);whoosh(Z['s']-.4,2.0,200,1400,.11,(-.5,.5),.6,.6);bells(Z['s'],Z['e']-.4,16,.030)
Z=T['ready22'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,460,0);click(Z['y']-.05,.09);pop(Z['y']+.05,520,.07)
Z=T['qc22'];hum(Z['a'],Z['e'],55,.085);n=int((Z['e']-Z['a']-.4)/.17);[tick(Z['a']+.2+i*.17,[900,1340,760,1120,980][(i*3)%5],.030,-.6+1.2*((i*5)%8)/8) for i in range(n)];[tone(Z['m']+i*.35,.16,220,185,.022,3,.02,.08,-.3+.3*i,.3) for i in range(3)]
Z=T['fix22'];hum(Z['a'],Z['e'],73.4,.07);whoosh(Z['s']-.1,1.8,200,1500,.12,(0,0),.5,.5);[bell(Z['s']+i*.09,PENTA[i%9]*(1+(i>8)),.030,1.6,-.6+1.2*i/14,.93) for i in range(14)];chord(Z['e']-2.0,[146.8,220,293.7,440],.07,2.0,.05)
# ---- music
seg('Long_Note_Two',.1,A('boil22')+.2,28,-.2,.5,.3);seg('Investigations',A('boil22'),A('passed22')+.2,8,-.6,.3,.3);seg('Frost_Waltz',A('passed22'),A('needle22')+.2,24,-.6,.3,.3);seg('Echoes_of_Time_v2',A('needle22'),T['wall22']['i']+.1,4,-.4,.4,.2);seg('Impact_Prelude',T['title22']['a'],A('mirror22')+.2,60,-.2,.2,.5)
seg('Floating_Cities',A('mirror22'),A('smile22')+.3,30,-.4,.4,.4);seg('Frost_Waltz',A('smile22'),A('screens22')+.2,40,-.5,.3,.3);seg('Take_the_Lead',A('screens22'),A('wide22')+.3,8,-.6,.3,.3);seg('Echoes_of_Time_v2',A('wide22'),A('jump22')+.2,40,-.4,.3,.3);seg('Investigations',A('jump22'),A('tons22')+.2,54,-.6,.3,.3)
seg('Take_the_Lead',A('tons22'),A('comp22')+.3,40,-.5,.3,.4);seg('Investigations',A('comp22'),T['erase22']['x']+.1,8,-.6,.3,.2);seg('Dreams_Become_Real',T['erase22']['x'],A('start22')+.3,40,-.4,.3,.4);seg('Ascending_the_Vale',A('start22'),T['fall22']['c']+.1,40,-.3,.4,.1);seg('Heroic_Age',T['fall22']['c']+.2,A('many22')+.4,60,.1,.2,.5)
seg('Take_the_Lead',A('many22'),A('dizzy22')+.2,60,-.5,.3,.3);seg('Frost_Waltz',A('dizzy22'),A('tower22')+.2,60,-.5,.3,.3);seg('Investigations',A('tower22'),A('three22')+.2,54,-.5,.3,.3);seg('Floating_Cities',A('three22'),A('name22')+.3,60,-.4,.4,.4);seg('Dreams_Become_Real',A('name22'),A('gal22')+.3,70,-.2,.5,.4);seg('Long_Note_Two',A('gal22'),A('reel22')+.3,28,-.2,.4,.4)
seg('Ascending_the_Vale',A('reel22'),A('ready22')+.4,60,-.1,.5,.5);seg('Frost_Waltz',A('ready22'),A('qc22')+.2,24,-.5,.3,.3);seg('Echoes_of_Time_v2',A('qc22'),T['fix22']['e'],40,-.3,.4,1.2)
finish()
