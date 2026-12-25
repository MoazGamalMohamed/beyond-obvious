"""mix9.py (film 7, a ghost under the sea):  RR=/tmp/w/r9 FF=/tmp/w/s7g python mix9.py
The idea of this sound track: the ghost makes no sound where it passes, only the thing it leaves behind rings. Under water everything is round, slow and close; silence before the flash is longer than you expect."""
from snd import *
def deep(a,b,g=.16):                                                    # the deep sea: a very low, slow swell, left and right not the same
    d=b-a;q=ar(d);e=np.minimum(1,q/.7)*np.minimum(1,(d-q)/.6)
    for p,ph in((-.6,0),(.6,1.7)): put(a,lp(nz(d),170)*(.6+.4*np.sin(2*np.pi*q/5.1+ph))*e,g*1.7,p,.3)
    put(a,(np.sin(2*np.pi*49*q)+.5*np.sin(2*np.pi*73.4*q))*e*.4,g,0,.4)
def ghostly(t,g=.06,pan=0,up=1): tone(t,.9,520,880 if up else 330,g,1,.15,.45,pan,.8,.1);tone(t+.06,.9,655,1108 if up else 415,g*.6,1,.15,.45,-pan,.8,.1)
def bubble(t,g=.10,pan=0): f=R.uniform(380,900);q=ar(.16);put(t,np.sin(2*np.pi*np.cumsum(f*(1+1.1*q/.16))/S)*env(q,.006,.045),g,pan,.6)
def bubbles(a,b,n,g=.07): [bubble(a+R.random()*(b-a),g*R.uniform(.4,1),R.uniform(-.8,.8)) for _ in range(n)]
def sonar(t,g=.08,f=1046.5): q=ar(2.4);put(t,np.sin(2*np.pi*f*q)*env(q,.006,.5),g,0,.95)
def gleam(t,n=18,d=1.1,g=.05): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
T_=T
Z=T['flood'];wind(Z['a'],Z['e'],.08);[whoosh(Z['p']-.5+i*.27,.55,1700,520,.06,(R.uniform(-.9,.2),R.uniform(-.2,.9)),.5,.7) for i in range(int((Z['e']-Z['p'])/.27)+1)];[bell(Z['p']-.3+i*.11,R.choice(PENTA)*2,.020,.5,R.uniform(-.8,.8),.9) for i in range(int((Z['e']-Z['p'])/.11))];boom(Z['n'],.36,46,.9)
Z=T['through']
for k in('w','m','g'): whoosh(Z[k]-.25,.7,1500,300,.24,(-.6,.6),.45,.5);boom(Z[k]+.22,.30,58,.5);[tick(Z[k]+.24+R.random()*.35,R.uniform(500,1300),.06,R.uniform(-.4,.4)) for _ in range(10)]
ghostly(Z['g']+.7,.05,.3)
Z=T['tease'];[whoosh(Z['a']+.35+i*1.39,.42,350,1000,.16,([-.5,.4][i%2],[.4,-.5][i%2]),.5) for i in range(2)];ghostly(Z['a']+.1,.05,.4);boing(Z['q2']+.02,.08,230,.3)
Z=T['lead'];ghostly(Z['a']+.2,.05,-.4);boom(Z['i'],.46,48,.8);pad(Z['i'],Z['o']-Z['i'],[55,82.4,87.3],.16,.6,.3);n=int((Z['o']-Z['i'])/.11);[tick(Z['i']+i*.11,230+8*i%160,.05,np.sin(i*.2)*.6) for i in range(n)];boom(Z['o'],.36,60,.6);gleam(Z['o']+.05,9,.6,.05);ghostly(Z['o']+.1,.07,.3)
Z=T['title7'];boom(Z['a']+.12,.6,40,1.3);whoosh(Z['a'],1.2,700,140,.26,(0,0),.35);deep(Z['a'],Z['e'],.12);bubbles(Z['a']+.3,Z['e']-.2,20);chord(Z['a']+.5,[293.7,440,587.3,880],.05,1.3,.15);sonar(Z['a']+1.5,.05)
Z=T['sorry'];wind(Z['a'],Z['e'],.04);[tick(Z['a']+.5*i,[820,640][i%2],.035,-.5) for i in range(int((Z['e']-Z['a'])*2))];[tick(Z['a']+.2+i*.07,2600,.014,.1) for i in range(int((Z['r']-Z['a']-.4)/.07))];tone(Z['r'],1.0,247,165,.06,1,.1,.4);ghostly(Z['n'],.05,.4)
Z=T['nope'];whoosh(Z['w']-.55,.55,700,150,.28,(0,0),.9);boom(Z['w'],.80,35,1.3);rubble(Z['w']+.02,1.1,.17,45)
Z=T['wire'];wind(Z['a'],Z['e'],.15,(160,480));MORSE='.-- .  ..-. --- ..- -. -..  .. -';t=Z['a']+.35
for ch in MORSE:                                                        # "we found it", softly, in Morse
    if t>Z['e']-.1: break
    if ch==' ': t+=.09;continue
    d=.045 if ch=='.' else .12;tone(t,d,740,740,.022,1,.008,.012,.3,.5);t+=d+.045
whoosh(Z['m']-.5,Z['e']-Z['m']+.5,500,1500,.16,(.7,-.4),.8,.6)
Z=T['reactor'];pad(Z['a'],Z['e']-Z['a'],[98,147,196],.10,.4,.4);bubbles(Z['a'],Z['e'],12,.05);ghostly(Z['a']+.1,.05,-.4);h=Z['h'];boom(h,.34,60,.6);chord(h,[784,1174.7,1568,2349],.06,1.3,.03);whoosh(h,.8,1800,500,.14,(.2,.6),.1);pop(h+.25,420,.18,.5)
Z=T['answer'];[bell(Z['a']+.4+i*.5,2093+140*(i%3),.012,.3,-.6,.8) for i in range(int((Z['e']-Z['a']-.5)/.5))];chord(Z['w'],[261.6,392,523.3,659.3],.05,1.6,.12);chord(Z['k'],[293.7,440,587.3,739.9],.05,1.8,.12);ghostly(Z['k']-.3,.035,-.5)
Z=T['far'];pad(Z['a'],Z['e']-Z['a'],[73.4,110,146.8],.12,.7,.6);[bell(Z['a']+.3+i*.5,PENTA[(i*3)%9],.02,1.0,np.sin(i)*.8,.95) for i in range(int((Z['e']-Z['a']-.5)/.5))];whoosh(Z['r']-.6,1.9,300,1100,.16,(0,.2),.8,.8)
Z=T['trap'];wind(Z['a'],Z['e'],.12,(160,480));whoosh(Z['m']-.5,1.3,160,800,.28,(-.4,.4),.8,.6);[tone(Z['m']-.4+i*.08,.6,147+22*i,196+26*i,.028,1,.05,.3,-.7+.13*i,.6) for i in range(11)];tone(Z['d'],1.4,130.8,65.4,.09,1,.1,.5)
Z=T['dive'];a=Z['a'];put(a+.02,lp(nz(1.0),900)*env(ar(1.0),.01,.18),.5,0,.4);[plink(a+.05+i*.06,.10,400+130*(i%4),np.sin(i)*.6) for i in range(7)];deep(a,Z['e'],.17);bubbles(a+.1,Z['e']-.3,34,.09);tone(a+.3,Z['e']-a-.3,196,61.7,.06,1,.3,.4,0,.6);sonar(Z['b'],.06)
Z=T['lines'];deep(Z['a'],Z['e'],.15);[sonar(Z['a']+.5+i*1.9,.045) for i in range(int((Z['e']-Z['a'])/1.9))];[bell(Z['g']-.3+i*.10,[523.3,587.3,784,880,1046.5][i%5],.030,1.0,-.8+.09*i,.9) for i in range(int((Z['e']-Z['g']+.3)/.10))]
Z=T['bored'];deep(Z['a'],Z['e'],.12);bubbles(Z['a'],Z['e'],7,.06);tone(Z['q2']+.05,.55,262,165,.06,1,.05,.25,0,.4);[bubble(Z['a']+.6+i*.5,.05,-.6+.25*i) for i in range(6)]
Z=T['spark'];deep(Z['a'],Z['e'],.12);h=Z['h'];ghostly(Z['a']+.05,.05,-.5);boom(h,.50,52,.8);chord(h,[659.3,987.8,1318.5,1975.5],.07,1.4,.02);whoosh(h,Z['b']-h,260,700,.20,(-.4,.3),.8,.7);whoosh(Z['b']-.1,1.8,420,1300,.22,(-.2,.8),.6,.7);gleam(Z['b'],14,1.4,.045);tone(Z['b'],1.8,110,220,.06,1,.3,.7)
Z=T['waiting'];deep(Z['a'],Z['e'],.11);[tick(Z['a']+.3+i*.75,520,.035,.5*(-1)**i) for i in range(int((Z['e']-Z['a']-.3)/.75))];tone(Z['e']-1.3,1.0,196,147,.03,1,.3,.4,.4,.5)
Z=T['night7'];sea_(Z['a'],Z['e'],.20,460,3.6);wind(Z['a'],Z['e'],.05);whoosh(Z['e']-1.15,1.15,500,1700,.14,(-.8,.7),.85,.8)
# ---- the flash: a third of a second of nothing, then light runs from left to right
Z=T['lightup'];l=Z['l'];boom(l,.62,40,1.2);whoosh(l,2.4,320,1200,.26,(-.9,.9),.5,.7);[bell(l+.03+i*.055,PENTA[(i*5)%9]*(2 if i%4==0 else 1),.048,1.2,-.9+1.8*i/34,.9) for i in range(34)];chord(l+.1,[196,293.7,392,587.3],.06,2.0,.05);deep(l+.4,Z['e'],.10)
Z=T['saw'];[boing(Z['a']+.35+i*.45,.08,230+25*i,.1) for i in range(3)];[bell(Z['a']+.1+i*.11,PENTA[(i*2)%9],.040,.7,np.sin(i)*.7,.8) for i in range(int((Z['e']-Z['a']-.1)/.11))]
Z=T['fall7'];c=Z['c'];whoosh(Z['a'],c-Z['a'],180,900,.24,(0,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.32,(-.4,.4),.3,.5);bubbles(c+.3,Z['e']-.5,40,.08);deep(c+.4,Z['e'],.14);chord(Z['x'],[293.7,370,440,587.3,739.9,880],.07,1.8,.10);[gleam(c+.5+i*.75,12,.7,.036) for i in range(4)]
Z=T['seesaw'];[pop(Z['a']+.12+i*.03,360+60*(i%5),.055,-.7+.02*i) for i in range(28)];whoosh(Z['h']-.5,.5,900,220,.24,(.4,.5),.9);boom(Z['h'],.6,44,.9);boing(Z['h']+.05,.20,150,.2);[pop(Z['h']+.12+i*.04,520+70*(i%6),.07,-.8+.03*i) for i in range(20)]
Z=T['ballfall'];g=9.;fl=(2*2.15/g)**.5;t=Z['d']+fl;v=g*fl*.72
while v>.5 and t<Z['g']+.6: tick(t,1150,.05+.05*v,-.2);q=ar(.12);put(t,np.sin(2*np.pi*720*q)*env(q,.001,.018),.05*v,-.2,.25);t+=2*v/g;v*=.72
whoosh(Z['g']-.5,1.0,300,1500,.22,(-.3,.4),.9,.6);chord(Z['g']+.35,[587.3,880,1174.7,1760],.07,1.3,.02);boom(Z['g']+.35,.3,60,.5)
Z=T['jet'];pad(Z['a'],Z['e']-Z['a'],[41.2,61.7,82.4],.18,.5,.4);whoosh(Z['b']-.5,Z['e']-Z['b']+.6,140,520,.36,(0,0),.5,.7);boom(Z['b'],.44,38,1.1)
Z=T['unknown'];wind(Z['a'],Z['e'],.08);[bell(Z['a']+.15+i*.085,659.3+18*i,.022,.7,-.7+.035*i,.9) for i in range(40) if Z['a']+.15+i*.085<Z['n']-.3];tone(Z['n']+.1,.5,330,392,.05,1,.05,.2,0,.4);tone(Z['y']+.2,.7,392,523.3,.05,1,.05,.3,0,.4)
Z=T['grow'];deep(Z['a'],Z['e'],.12);[(pop(Z['g']-.4+i*(Z['x']+1.1-Z['g'])/41,300+13*i,.07,np.sin(i*2.4)*.7),bell(Z['g']-.4+i*(Z['x']+1.1-Z['g'])/41,392*2**((i%12)/12),.022,.6,np.sin(i*2.4)*.7,.8)) for i in range(41)]
Z=T['bye'];ghostly(Z['a']+.05,.06,-.2);whoosh(Z['q2']-.1,1.3,500,1700,.20,(0,.5),.6,.8);gleam(Z['q2']+.35,8,.6,.05)
Z=T['finale7'];deep(Z['a'],Z['e'],.12);[gleam(Z['a']+.4+i*1.5,12,1.1,.032) for i in range(4)];boom(Z['d']-.05,.3,46,.9);chord(Z['d'],[293.7,370,440,587.3,739.9],.06,1.4,.07)
Z=T['next7'];pad(Z['a'],Z['e']-Z['a']-.4,[49,73.4,98],.13,.8,1.);[tone(Z['a']+.5+i*.09,.5,180,240,.018,1,.04,.2,[-.6,.6][i>12],.4) for i in range(int((Z['m']-Z['a'])/.09))];boom(Z['m']+.8,.3,50,.7);gleam(Z['m']+.5,16,1.3,.05);[tone(Z['w']+i*.42,.22,330,294,.05,1,.02,.08,0,.5) for i in range(3)]
# ---- music
seg('Echoes_of_Time_v2',.2,A('tease')+.2,4,-.6,.8,.5);seg('Investigations',A('tease'),A('lead')+.2,54,-1.2,.2,.4);seg('Impact_Prelude',A('lead'),T['lead']['o'],8,-.8,.3,.2);seg('Investigations',T['lead']['o'],A('title7')+.1,0,-1.2,.1,.3)
seg('Floating_Cities',A('title7'),A('sorry')+.3,2,0,.4,.6);seg('Frost_Waltz',A('sorry'),T['nope']['w']-.1,24,-1.2,.4,.4);seg('Take_the_Lead',A('wire'),A('answer')+.3,54,-1.2,.3,.7);seg('Majestic_Hills',A('answer'),A('far')+.3,2,-.4,.4,.8)
seg('Long_Note_Two',A('far'),T['trap']['m']-.3,28,-.8,.5,.4);seg('Impact_Prelude',T['trap']['m']-.4,A('dive')+.2,40,-.9,.3,.5);seg('Echoes_of_Time_v2',A('dive'),A('bored')+.2,60,-.8,.5,.5);seg('Investigations',A('bored'),T['spark']['h']-.05,0,-1.2,.2,.1)
seg('Dreams_Become_Real',T['spark']['h']+.3,A('waiting')+.4,160,-.4,.7,.8);seg('Frost_Waltz',A('waiting'),A('night7')+.2,60,-1.8,.6,.8)
seg('Take_the_Lead',T['lightup']['l'],T['fall7']['c']-.05,126,-.4,.1,.15);seg('Heroic_Age',T['fall7']['c']+.7,A('seesaw')+.3,56,.8,.9,.9);seg('Investigations',A('seesaw'),A('jet')+.2,54,-1.0,.3,.5);seg('Long_Note_Two',A('jet'),A('grow')+.2,90,-.7,.5,.6);seg('Take_the_Lead',A('grow'),A('finale7')+.3,54,-1.0,.3,.8)
seg('Ascending_the_Vale',A('finale7'),A('next7')+.3,60,.4,.8,1.0);seg('Echoes_of_Time_v2',A('next7')-.1,E,4,-.6,.7,.6)
finish()
