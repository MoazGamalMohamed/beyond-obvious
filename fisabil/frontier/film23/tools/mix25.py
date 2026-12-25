"""mix25.py (film 23, the computer that corrects itself):  RR=/tmp/w/r25 FF=/tmp/w/y23 python mix25.py
The idea of this sound track: every grain is one note of a chord. An error is a note that slides out of tune; the guards pull it back. Alone it is one shaky note, at the end the whole chord holds."""
from snd import *
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def lock(t,g=.06): chord(t,[293.7,440,587.3,739.9],g,2.4,.03)
def sour(t,g=.03,d=.8,p=0): tone(t,d,587.3,540,g,2,.03,.4,p,.4)
def fix(t,g=.035,p=0): tone(t,.5,540,587.3,g,1,.03,.2,p,.4);bell(t+.4,587.3,g*1.2,1.6,p,.92)
def bells(a,b,n,g=.022,k=2): [bell(a+i*(b-a)/n,PENTA[(i*4)%9]*k,g,1.4,-.8+1.6*((i*5)%n)/n,.92) for i in range(n)]
def bits(a,b,g=.022,st=.12): [tick(a+i*st,[900,1340,760,1120,980][(i*3)%5],g,-.6+1.2*((i*5)%8)/8) for i in range(max(1,int((b-a)/st)))]
def ring_(t,g=.05): [tick(t+i*.09,1568,g*(1-.12*i),.2) for i in range(4)]
Z=T['forget23'];hum(Z['a'],Z['e'],55,.09);bits(Z['a']+.1,Z['f']-.1,.030);lock(Z['a']+.7,.055);whoosh(Z['f']-.1,1.6,1600,300,.14,(-.4,.7),.3,.5);sour(Z['f']+.05,.035,1.4);boom(Z['f'],.16,60,.7)
Z=T['sorry23'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,300,0);tone(Z['e']-.6,.4,440,392,.02,2,.03,.2,.2,.3)
Z=T['bubble23'];hum(Z['a'],Z['e'],73.4,.055);bells(Z['a']+.2,Z['b'],8,.020);[pop(Z['b']-.1+i*.13,900+120*((i*5)%4),.045,-.6+.24*i) for i in range(6)]
Z=T['warm23'];hum(Z['a'],Z['e'],73.4,.055);put(Z['w'],bp(nz(Z['e']-Z['w']),200,1200)*np.sin(np.pi*ar(Z['e']-Z['w'])/(Z['e']-Z['w']))**.5,.012,.3,.3);tone(Z['r']-.1,max(.8,Z['l']-Z['r']+.2),58,66,.05,3,.1,.2,0,.3);sour(Z['l'],.04,1.4,-.2);whoosh(Z['l'],1.0,900,300,.08,(-.2,-.6),.3,.4)
Z=T['copy23'];hum(Z['a'],Z['e'],82.4,.05);tone(Z['c']-.1,max(.8,Z['s']-Z['c']+.4),180,420,.03,3,.1,.2,-.4,.3);pop(Z['s'],260,.08,.4);[tone(Z['f']-.05+i*.26,.18,196,185,.035,3,.02,.08,0,.3) for i in range(2)]
Z=T['look23'];hum(Z['a'],Z['e'],73.4,.055);whoosh(Z['a']+.05,.8,300,1300,.09,(.7,0),.4,.4);bell(Z['n']+.35,1174.6,.035,1.8,.1,.92);sour(Z['f'],.045,1.2);boom(Z['f'],.12,70,.5)
Z=T['wall23'];hum(Z['a'],Z['e'],49,.09);boom(Z['i']+.04,.62,36,1.4);rubble(Z['i']+.08,1.0,.10,26)
Z=T['title23'];boom(Z['a']+.1,.46,40,1.4);whoosh(Z['a'],1.2,900,160,.17,(0,0),.35);bits(Z['a']+.3,Z['a']+1.4,.028,.08);lock(Z['a']+1.0,.06)
Z=T['idea23'];hum(Z['a'],Z['e'],98,.045);scratch(Z['a']+.1,max(.5,Z['i']-Z['a']-.1),.030,1500,4200,9,.2);bell(Z['i'],880,.05,2.4,.2,.93);scratch(Z['n'],max(1.0,Z['e']-Z['n']-.6),.028,1500,4200,8,-.2)
Z=T['share23'];hum(Z['a'],Z['e'],73.4,.055);whoosh(Z['s']-.2,1.6,300,1600,.12,(0,0),.5,.5);n=25;[bell(Z['s']+i*(Z['t']+.6-Z['s'])/n,PENTA[(i*2)%9]*(1+(i%3==2)),.026,1.6,-.8+1.6*((i*7)%n)/n,.92) for i in range(n)];lock(Z['t']+.5,.06)
Z=T['guards23'];hum(Z['a'],Z['e'],82.4,.055);[pop(Z['g']-.3+i*.13,360+60*i,.07,-.5+.25*i) for i in range(5)];tone(Z['n'],.9,220,208,.024,3,.1,.4,0,.4)
Z=T['ask23'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,260,0);[tick(Z['y']+.55+i*.2,1000+200*i,.05,-.4+.8*i) for i in range(2)]
Z=T['wrong23'];hum(Z['a'],Z['e'],73.4,.055);bells(Z['a']+.2,Z['w']-.1,4,.018);sour(Z['w'],.05,1.2,.1);[ring_(Z['q']+i*.55,.045) for i in range(3)]
Z=T['find23'];hum(Z['a'],Z['e'],73.4,.055);whoosh(Z['a']+.1,Z['p']-Z['a'],300,1500,.08,(-.6,.2),.7,.3);click=tick(Z['p'],760,.07,0);fix(Z['p']+.12,.045,.1);lock(Z['p']+.55,.055);tone(Z['n'],.8,196,185,.02,3,.1,.3,0,.4)
Z=T['thanks23'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,380,0);bells(Z['r']-.1,Z['r']+.9,7,.032)
Z=T['slip23'];hum(Z['a'],Z['e'],82.4,.055);[ring_(Z['w']-.1+i*.38,.034) for i in range(4)];boing(Z['w']+.1,.05,220,.3);sour(Z['w']+.2,.025,1.0,-.3)
Z=T['grow23'];hum(Z['a'],Z['e'],55,.09);n=16;[tone(Z['b']+i*(Z['e']-Z['b']-.6)/n,.7,587.3*[1,.84,1.12,.75][i%4],540*[1,.84,1.12,.75][i%4],.010+.0014*i,2,.03,.3,-.8+1.6*((i*7)%n)/n,.4) for i in range(n)];whoosh(Z['b']-.2,2.2,160,800,.12,(-.6,.6),.7,.4)
Z=T['years23'];hum(Z['a'],Z['e'],82.4,.05);n=int((Z['e']-Z['a']-.3)/.16);[tick(Z['a']+.15+i*.16,900+200*(i%2),.028,-.3+.6*(i%2)) for i in range(n)];bell(Z['e']-.7,587.3,.040,2.0,0,.93)
Z=T['cold23'];hum(Z['a'],Z['e'],61.7,.06);whoosh(Z['c']-.1,2.4,2400,700,.07,(-.6,.6),.4,.5);n=18;[bell(Z['c']+i*(Z['f']+.3-Z['c'])/n,[2349,2637,3136,2794][i%4],.010,.9,-.8+1.6*((i*7)%n)/n,.9) for i in range(n)]
Z=T['teams23'];hum(Z['a'],Z['e'],73.4,.06);[(boom(q-.02,.20,70-10*i,.6),chord(q+.05,[293.7,440,587.3][:i+1]+[739.9]*(i==2),.055,2.0,.03)) for i,q in enumerate((Z['s1'],Z['s2'],Z['s3']))]
Z=T['half23'];hum(Z['a'],Z['e'],82.4,.05);[[pop(Z['a']+.2+i*.55+j*.055,520-60*i,.022*(1-.02*j),-.5+.5*i) for j in range([16,8,4][i])] for i in range(3)];tone(Z['d'],1.0,392,196,.028,1,.05,.4,0,.4);lock(Z['h'],.065)
Z=T['fall23'];c=Z['c']+.25;boom(c,.60,38,1.6);rubble(c+.05,1.6,.14,42);whoosh(c+.05,2.4,900,200,.24,(-.5,.5),.3,.6);n=28;[bell(c+.9+i*2.8/n,PENTA[(i*2)%9]*(1+(i>13)),.034,1.8,.7-1.4*i/n,.93) for i in range(n)];lock(Z['s'],.08)
Z=T['live23'];hum(Z['a'],Z['e'],73.4,.055);D=(Z['e']-Z['a']-.3)/2.4;tone(Z['a']+.1,D,587.3,560,.014,3,.2,.5,-.5,.4);sour(Z['a']+D,.030,.9,-.5);pad(Z['a']+.1,Z['e']-Z['a']-.1,[293.7,440],.022,.3,.4,.4);bell(Z['m']+.1,880,.05,2.6,.3,.93)
Z=T['ion23'];hum(Z['a'],Z['e'],55,.08);[(tick(Z['a']+.3+i*.625,1500,.030,.3),bell(Z['a']+.32+i*.625,PENTA[(i*4)%9]*2,.018,1.2,.3,.9)) for i in range(int((Z['e']-Z['a']-.4)/.625))];lock(Z['x'],.05)
Z=T['five23'];hum(Z['a'],Z['e'],61.7,.06);n=40;[tick(Z['a']+.15+i*(Z['f']-Z['a'])/n,1300+300*((i*7)%5)/5,.014,-.9+1.8*((i*11)%n)/n) for i in range(n)];[bell(Z['f']-.3+i*.13,[587.3,659.3,784,880,1046.5][i],.045,2.0,-.6+.3*i,.93) for i in range(5)]
Z=T['awake23'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,300,0);[tick(Z['a']+.3+i*.4,900+150*(i%2),.035,-.5+.25*(i%5)) for i in range(int((Z['e']-Z['a']-.4)/.4))]
Z=T['one23'];hum(Z['a'],Z['e'],73.4,.055);n=30;d_=(Z['n']+.9-Z['s'])/n;[pop(Z['s']-.1+i*d_,300+14*i,.030,-.8+1.6*((i*7)%n)/n) for i in range(n)];lock(Z['n']+.8,.055)
Z=T['dream23'];hum(Z['a'],Z['e'],55,.07);whoosh(Z['d']-.3,2.6,140,900,.13,(-.7,.7),.6,.6);bells(Z['d'],Z['e']-.4,20,.020)
Z=T['cure23'];hum(Z['a'],Z['e'],73.4,.055);[(pop(q-.1,420,.06,p),bell(q+.05,f,.045,2.4,p,.93)) for q,f,p in((Z['d'],587.3,-.4),(Z['m'],739.9,.4))];lock(Z['m']+.6,.045)
Z=T['fallb23'];pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8],.05,.5,.8);n=int((Z['n']-Z['a']-.4)*6.5/np.pi);[step(Z['a']+.25+i*np.pi/6.5,.06,60) for i in range(n)];boom(Z['n']+.12,.26,60,.6);sour(Z['n']+.1,.035,1.4,.1)
Z=T['care23'];pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8,220],.06,.5,.9);[step(Z['a']+.1+i*.14,.05,64) for i in range(5)];fix(Z['h'],.045);chord(Z['w']+.1,[293.7,370,440,587.3,739.9],.07,2.8,.05)
Z=T['near23'];hum(Z['a'],Z['e'],98,.045);boing(Z['q']-.12,.05,260,0);bell(Z['n']+.4,587.3,.04,2.2,0,.93)
Z=T['jet23'];wind(Z['a'],Z['e'],.05);hum(Z['a'],Z['e'],55,.07);whoosh(Z['a']+.1,2.0,160,900,.15,(-.8,.3),.6,.5);whoosh(Z['f']-.4,2.2,300,2200,.14,(-.6,.8),.4,.5);boom(Z['f'],.22,44,1.0)
Z=T['calm23'];wind(Z['a'],Z['e'],.03);hum(Z['a'],Z['e'],73.4,.055);whoosh(Z['a']+.2,max(2.4,Z['n']-Z['a']+1.2),160,420,.06,(-.8,.8),.5,.6);boom(Z['n']-.1,.07,60,.5);chord(Z['e']-2.0,[146.8,220,293.7,440],.07,2.0,.05)
# ---- music
seg('Echoes_of_Time_v2',.1,A('sorry23')+.2,4,-.3,.5,.3);seg('Investigations',A('sorry23'),A('bubble23')+.2,8,-.6,.3,.3);seg('Floating_Cities',A('bubble23'),A('copy23')+.3,30,-.4,.4,.4);seg('Investigations',A('copy23'),A('look23')+.2,54,-.6,.3,.3);seg('Echoes_of_Time_v2',A('look23'),T['wall23']['i']+.1,40,-.4,.4,.2);seg('Impact_Prelude',T['title23']['a'],A('idea23')+.2,60,-.2,.2,.5)
seg('Dreams_Become_Real',A('idea23'),A('guards23')+.3,40,-.4,.3,.4);seg('Investigations',A('guards23'),A('wrong23')+.2,8,-.6,.3,.3);seg('Take_the_Lead',A('wrong23'),A('thanks23')+.3,8,-.6,.3,.3);seg('Frost_Waltz',A('thanks23'),A('slip23')+.2,24,-.6,.3,.3);seg('Investigations',A('slip23'),A('years23')+.2,54,-.6,.3,.3)
seg('Long_Note_Two',A('years23'),A('teams23')+.3,28,-.2,.4,.4);seg('Take_the_Lead',A('teams23'),A('half23')+.2,40,-.5,.3,.3);seg('Ascending_the_Vale',A('half23'),T['fall23']['c']+.1,40,-.3,.4,.1);seg('Heroic_Age',T['fall23']['c']+.2,A('live23')+.4,60,.1,.2,.5)
seg('Dreams_Become_Real',A('live23'),A('ion23')+.3,70,-.3,.4,.4);seg('Take_the_Lead',A('ion23'),A('awake23')+.3,60,-.5,.3,.3);seg('Frost_Waltz',A('awake23'),A('one23')+.2,60,-.5,.3,.3);seg('Floating_Cities',A('one23'),A('cure23')+.3,60,-.4,.4,.4);seg('Ascending_the_Vale',A('cure23'),A('fallb23')+.4,60,-.3,.4,.5)
seg('Dreams_Become_Real',A('fallb23'),A('near23')+.4,40,.0,.6,.5);seg('Frost_Waltz',A('near23'),A('jet23')+.2,24,-.5,.3,.3);seg('Take_the_Lead',A('jet23'),A('calm23')+.3,40,-.4,.3,.4);seg('Echoes_of_Time_v2',A('calm23'),T['calm23']['e'],40,-.3,.4,1.2)
finish()
