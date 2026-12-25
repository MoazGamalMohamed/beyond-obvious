"""mix5.py (film 3, water from the air):  RR=/tmp/w/r5 FF=/tmp/w/g3 python mix5.py"""
from snd import *
drip=lambda t,g=.2,f=900,pan=0:(plink(t,g,f,pan),tick(t,f*1.7,g*.2,pan))
def patter(a,b,n,g=.05,lo=700,hi=1700): [plink(a+(b-a)*R.random(),g*R.uniform(.4,1),R.uniform(lo,hi),R.uniform(-.8,.8)) for _ in range(n)]
def giggle(t,n=4,g=.05): [pop(t+i*.09,R.uniform(620,900),g,R.uniform(-.5,.5)) for i in range(n)]
Z=T['dry'];wind(Z['a'],Z['e'],.30,(160,520));pad(Z['a'],Z['b']-Z['a'],[55,82.4],.12,1.,.6);boom(Z['b']+.05,.36,46,.9);whoosh(Z['b']-.3,1.8,300,1400,.24,(-.6,.6),.4,.5);patter(Z['b'],Z['e'],34,.07)
Z=T['hello'];giggle(Z['a']+.05,5,.06);[pop(Z['n']+i*.33,560+60*i,.10,[-.4,0,.4][i%3]) for i in range(3)];patter(Z['q'],Z['e'],16,.045);whoosh(Z['q'],1.4,300,700,.12,(-.5,.5),.5)
Z=T['veil'];pad(Z['a'],Z['e']-Z['a'],[65.4,98,130.8],.16,.4,.6);whoosh(Z['w']-.2,2.2,250,1300,.28,(-.7,.7),.5,.5);chord(Z['w']+.2,[392,493.9,587.3,784],.06,1.4,.13)
Z=T['gulp'];pop(Z['a']+.35,300,.2);[tone(Z['a']+.5+i*.34,.16,190,330,.12,.7,.02,.06) for i in range(3)];wind(Z['a'],Z['e'],.14)
Z=T['title3'];boom(Z['a']+.12,.6,41,1.3);whoosh(Z['a'],1.0,200,900,.26,(0,0),.75);pad(Z['a']+.1,Z['e']-Z['a']+.3,[82.4,123.5,164.8],.14,.05,1.2);chord(Z['a']+.5,[329.6,493.9,659.3,987.8],.05,1.1,.14);patter(Z['a']+.3,Z['e'],18,.06)
Z=T['house'];wind(Z['a'],Z['e'],.14,(200,460));[tick(Z['r']+.05+i*.17,420+60*(i%2),.10,.2) for i in range(int((Z['e']-Z['r'])/.17))];pop(Z['r'],480,.16)
Z=T['tap'];[tick(Z['a']+.25+i*.5,1300,.05) for i in range(int((Z['w']-Z['a']-.3)/.5))];tone(Z['w']-.35,.4,300,170,.05,1,.05,.1);d=Z['e']-Z['w'];q=ar(d);put(Z['w'],bp(nz(d),500,2600)*(.7+.3*np.sin(q*9)*np.sin(q*3.1))*np.minimum(1,q/.12)*np.minimum(1,(d-q)/.3),.10,0,.25);patter(Z['w'],Z['e'],int(d*7),.09,420,1100);chord(Z['w']+.05,[523.3,659.3,784],.06,.9,.08)
Z=T['library'];pad(Z['a'],Z['e']-Z['a'],[49,73.4],.12,.8,.6);[tick(Z['a']+.4+i*.62,260,.10,-.3+.1*i) for i in range(5)];whoosh(Z['b']-.1,.7,500,1500,.16,(-.3,.3),.4);tone(Z['b'],1.2,196,294,.06,1,.4,.4);chord(Z['b']+.2,[293.7,440,587.3],.05,1.2,.16);whoosh(Z['m']-.2,1.8,300,1400,.18,(-.4,.4),.5,.6);[bell(Z['m']+i*.36,PENTA[(i*4)%9],.04,1.0,np.sin(i*2.)*.7,.9) for i in range(int((Z['e']-Z['m'])/.36))]
Z=T['blocks'];d=Z['e']-Z['a'];n=int(d*8);[(tick(Z['a']+.2+(d-.9)*(i/n),[520,640,760][i%3],.10,R.uniform(-.6,.6)),bell(Z['a']+.2+(d-.9)*(i/n),PENTA[(i*2)%9],.018,.25,0,.4)) for i in range(n)];chord(Z['e']-.7,[523.3,659.3,784,1046.5],.05,.7,.05)
Z=T['crumble']
for c in(Z['c'],Z['c2']): tone(c-.35,.4,420,300,.05,1,.05,.05);rubble(c,1.5,.20,60);whoosh(c,1.5,900,180,.26,(-.3,.3),.25,.4);boom(c+.35,.34,48,.5);boing(c+.7,.10,150)
[tick(Z['r']+.05+i*.09,560+30*(i%4),.09,R.uniform(-.5,.5)) for i in range(int((Z['c2']-Z['r']-.2)/.09))]
Z=T['stands'];chord(Z['a']+.1,[261.6,392,523.3,659.3,784,1046.5],.07,1.5,.07);boom(Z['a']+.08,.4,50,.8);whoosh(Z['a']+.4,Z['e']-Z['a']-.3,200,520,.20,(-.7,.7),.6,.5);pad(Z['a'],Z['e']-Z['a'],[130.8,196,261.6],.10,.3,.6)
Z=T['pitch'];tick(Z['a']+.15,1500,.08);d=Z['f']-Z['u'];whoosh(Z['u']-.1,d,250,1500,.30,(-.7,.7),.7,.4);[tick(Z['u']+d*(i/60)**.8,500+9*i,.07,np.sin(i*.8)*.8) for i in range(60)];chord(Z['f']-.05,[392,523.3,659.3,784],.08,1.2,.04);boom(Z['f'],.36,50,.6)
Z=T['grain'];wind(Z['a'],Z['l'],.12);[bell(Z['l']+i*.085,PENTA[(i*3)%9],.04,.4,np.sin(i)*.7,.6) for i in range(14)];giggle(Z['g'],3,.08);giggle(Z['q']+.1,5,.05)
Z=T['nightin'];wind(Z['a'],Z['h'],.13,(140,360));pad(Z['a'],Z['e']-Z['a'],[55,82.4,110],.12,.8,.8);[pop(t+.05,420+70*i,.22,[-.3,.3,0][i]) for i,t in enumerate((Z['h'],Z['p'],Z['q']))];d=Z['f']+.8-Z['q2'];[pop(Z['q2']+d*(i/16)**.8,R.uniform(420,820),.10,R.uniform(-.7,.7)) for i in range(16)];chord(Z['f']+.5,[392,493.9,587.3],.05,.9,.08)
Z=T['sunout'];tone(Z['a'],Z['q']-Z['a'],98,196,.09,1.3,.6,.2,0,.4);chord(Z['a']+.5,[293.7,370,440,587.3],.04,1.4,.18);[pop(Z['g']+i*.055,R.uniform(500,980),.09,R.uniform(-.8,.8)) for i in range(20)];whoosh(Z['g'],Z['e']-Z['g']+.2,300,1500,.30,(-.4,.6),.6)
Z=T['cold'];d=Z['c']-Z['a'];q=ar(d);put(Z['a'],bp(nz(d),900,3000)*np.minimum(1,q/.4)*np.minimum(1,(d-q)/.3),.05,0,.4);patter(Z['c'],Z['e']-.5,22,.09,900,1900);drip(Z['c']+.05,.3,740);tone(Z['c']+1.1,max(.3,Z['e']-Z['c']-1.1),700,340,.05,1.2,.1,.05)
Z=T['device'];wind(Z['a'],Z['e'],.12);[drip(Z['a']+.35+i*.59,.22,620+40*(i%3),.4) for i in range(int((Z['e']-Z['a']-.4)/.59))];pop(Z['k'],400,.16,-.3);pop(Z['c'],480,.16,.3)
Z=T['death'];wind(Z['a'],Z['s'],.30,(150,480));boom(Z['s'],.26,52,.4);tone(Z['s']+.2,1.6,220,98,.05,1,.3,.4);d=Z['m']-Z['s'];q=ar(d);put(Z['s'],np.sin(2*np.pi*3100*q)*(np.sin(2*np.pi*15*q)>.2)*(np.sin(2*np.pi*.8*q)>.1)*np.minimum(1,q)*np.minimum(1,(d-q)/.5),.006,.5,.3);tone(Z['m'],Z['e']-Z['m'],130.8,196,.08,1,.5,.3);chord(Z['m']+.2,[293.7,440,587.3],.04,1.2,.2)
Z=T['fall3'];wind(Z['a'],Z['d'],.14);tone(Z['a']+.1,Z['d']-Z['a']-.1,1100,420,.05,1.6,.2,.03);drip(Z['d'],.5,620);d=Z['c']-Z['d'];[tick(Z['d']+.25+(d-.3)*R.random(),R.uniform(300,700),.10,R.uniform(-.5,.5)) for _ in range(16)];rubble(Z['c'],Z['x']-Z['c']+.2,.24,40);whoosh(Z['c'],max(.3,Z['x']-Z['c']),120,700,.45,(0,0),.97);boom(Z['x'],.70,36,1.2);rubble(Z['x']+.05,3.4,.24,130);whoosh(Z['x'],3.0,900,150,.40,(-.4,.4),.4,.5);d=Z['e']-Z['x'];q=ar(d);put(Z['x'],lp(nz(d),900)*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.8),.16,0,.4);chord(Z['x']+.5,[261.6,392,523.3,659.3,784,1046.5],.06,1.4,.11)
Z=T['cup'];d=Z['f']-Z['a'];[plink(Z['a']+.1+d*(i/18),.12,520+28*i,.2) for i in range(18)];chord(Z['f']+.03,[659.3,784,1046.5],.06,.8,.05);[tone(Z['d']+.25+i*.32,.15,200,340,.11,.7,.02,.06) for i in range(4)]
Z=T['hill'];wind(Z['a'],Z['e'],.14,(200,460));n=int((Z['e']-Z['w'])/.13);[bell(Z['w']-.3+i*.13,PENTA[(i*4)%9]*.5,.035,1.0,np.sin(i*1.7)*.8,.9) for i in range(n)];boom(Z['w'],.3,48,1.0);pad(Z['w']-.3,Z['e']-Z['w']+.4,[130.8,196,261.6,329.6],.11,.6,.6)
Z=T['smoke'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),260)*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.4),.22,-.4,.3);[pop(Z['a']+.5+i*.17,R.uniform(340,620),.10,.3) for i in range(int((d-.6)/.17))]
Z=T['fuel'];d=Z['e']-Z['a'];whoosh(Z['a'],d,260,520,.22,(-.6,.6),.5);tone(Z['a'],d,110,147,.05,1,.3,.3)
Z=T['home'];wind(Z['a'],Z['e'],.12);patter(Z['a']+.2,Z['e'],26,.05);whoosh(Z['a'],Z['e']-Z['a'],250,900,.18,(-.7,.7),.6,.5);chord(Z['a']+.3,[329.6,392,493.9,659.3],.05,1.2,.16)
Z=T['finale3'];wind(Z['a'],Z['e'],.13);chord(Z['a']+.4,[261.6,329.6,392,523.3,659.3],.05,1.1,.08);[(pop(Z['v']+i*.14,560+50*i,.13,-.4),) for i in range(5)];bell(Z['q']+.3,659.3,.06,.6,-.3);bell(Z['q']+.5,1046.5,.07,.9,-.3)
Z=T['next3'];d=E-Z['a']-.4;pad(Z['a'],d,[41.2,61.7,82.4],.16,.6,1.);whoosh(Z['a']+.3,d-.5,200,900,.26,(-.8,.1),.92);[tick(Z['a']+.5+i*.4,980,.05,-.3+.05*i) for i in range(int((d-.8)/.4))]
# ---- music
seg('Frost_Waltz',.2,A('gulp')+.2,2,-.3,1.0,.6);seg('Floating_Cities',A('title3'),A('house')+.3,2,0,.4,.8);seg('Dreams_Become_Real',A('house')-.1,T['tap']['w'],48,-.6,.6,.4);seg('Take_the_Lead',T['tap']['w']-.1,A('library')+.3,54,-.8,.2,.9)
seg('Echoes_of_Time_v2',A('library'),A('blocks')+.3,4,-.4,.7,.9);seg('Investigations',A('blocks'),T['crumble']['c'],0,-.8,.3,.15);seg('Investigations',T['crumble']['r']-.1,T['crumble']['c2'],20,-.8,.3,.15);seg('Majestic_Hills',A('stands')-.1,A('pitch')+.3,2,0,.3,.9);seg('Take_the_Lead',A('pitch'),A('grain')+.4,78,-.6,.3,.9)
seg('Long_Note_Two',A('grain'),A('nightin')+.4,28,-1.2,.6,.9);seg('Frost_Waltz',A('nightin'),A('sunout')+.3,40,-.5,.7,.8);seg('Investigations',A('sunout'),A('device')+.2,54,-.6,.4,.6);seg('Floating_Cities',A('device'),A('death')+.3,66,-.4,.3,1.0)
seg('Prelude_and_Action',A('death')-.1,T['fall3']['d']-.05,16,-.3,.6,.25);hs=56-(T['fall3']['x']-T['fall3']['d']-.2);seg('Heroic_Age',T['fall3']['d']+.2,A('hill')+.2,hs,1.2,1.0,1.0);seg('Dreams_Become_Real',A('hill')-.1,A('smoke')+.3,160,.4,.5,.9);seg('Take_the_Lead',A('smoke'),A('home')+.3,126,-.6,.3,.9)
seg('Ascending_the_Vale',A('home')-.1,A('next3')+.3,60,.3,.6,1.0);seg('Impact_Andante',A('next3')-.1,E,8,-.6,.6,.6)
finish()
