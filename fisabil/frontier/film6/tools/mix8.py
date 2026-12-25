"""mix8.py (film 6, an eye as big as the Earth):  RR=/tmp/w/r8 FF=/tmp/w/e6 python mix8.py
The idea of this sound track: the black hole is one very deep, soft breath. Every telescope has its own note; at the wall all eight notes sound together for the first time, and that chord comes back at the end."""
from snd import *
EIGHT=[196,261.6,329.6,392,493.9,587.3,659.3,784]                       # one note for each telescope
def hole(a,b,g=.2):                                                     # the deep breath of the black hole
    d=b-a;q=ar(d);e=np.minimum(1,q/.8)*np.minimum(1,(d-q)/.6)
    for p in(-.5,.5): put(a,lp(nz(d),150)*(.65+.35*np.sin(2*np.pi*q/4.2+p))*e,g*1.6,p,.3)
    put(a,(np.sin(2*np.pi*41.2*q)+.6*np.sin(2*np.pi*61.7*q))*e*.5,g,0,.3)
def snipbreath(t): q=ar(.5);put(t,bp(nz(.5),900,2600)*np.sin(np.pi*q/.5)**2,.05,0,.2)
def ice(t,g=.05,p=0): bell(t,R.choice([1568,1760,2093,2349]),g,.35,p,.7)
T_=T
Z=T['swallow'];hole(Z['a'],Z['e'],.26);whoosh(Z['s']-.9,2.2,900,90,.34,(-.7,0),.6,.6);boom(Z['s']+.35,.5,38,1.2);[whoosh(Z['s']+2.2+i*1.5,1.3,1300,180,.09,([-.8,.8][i%2],0),.75,.6) for i in range(5)];tone(Z['n']-.2,1.6,196,98,.05,1,.3,.6)
Z=T['ask'];pad(Z['a'],Z['e']-Z['a'],[98,146.8],.06,.5,.5);shutter(Z['f'],.55,-.2);[tick(Z['p']+i*.045,900+30*i,.05,-.2) for i in range(14)];tone(Z['p']+.9,.7,330,196,.06,1,.05,.3,-.2);boing(Z['p']+.95,.10,170,-.2)
Z=T['title6'];boom(Z['a']+.12,.6,40,1.3);whoosh(Z['a'],1.0,200,900,.24,(0,0),.75);[bell(Z['a']+.35+i*.11,f,.055,1.4,-.7+.2*i) for i,f in enumerate(EIGHT)];pad(Z['a']+.1,Z['e']-Z['a']+.3,[65.4,98,130.8],.13,.05,1.2)
Z=T['gas'];hole(Z['a'],Z['e'],.20);whoosh(Z['g']-.3,2.0,260,900,.22,(-.7,.7),.5,.5);chord(Z['g'],[392,493.9,587.3],.05,1.1,.09);tone(Z['d'],1.6,130.8,65.4,.10,1,.1,.5);boom(Z['d'],.3,42,.8)
Z=T['orange'];wind(Z['a'],Z['e'],.05,(120,320));[bell(Z['a']+.3+i*.33,PENTA[(i*3)%9],.022,.7,np.sin(i)*.7,.9) for i in range(6)];whoosh(Z['o']-.4,.5,900,300,.12,(.4,.1),.7);pop(Z['o']+.08,300,.32,.1);boing(Z['o']+.14,.16,180,.1);plink(Z['m']+.1,.10,620,.1)
Z=T['wide'];whoosh(Z['d']-.7,1.5,130,620,.34,(.2,.7),.7,.6);chord(Z['d'],[261.6,392,523.3],.06,1.2,.1);whoosh(Z['w']-.5,.6,420,140,.30,(0,0),.8);boom(Z['w']+.02,.8,36,1.2);rubble(Z['w']+.03,1.0,.16,40)
Z=T['pieces'];[tick(Z['c']+i*.09,700+80*i,.10,.1+.08*i) for i in range(8)];whoosh(Z['p']-.2,1.6,240,900,.26,(.6,-.4),.6,.5);[(bell(Z['n']+i*.20,EIGHT[i],.085,.9,-.7+.2*i,.6),pop(Z['n']+i*.20,340+35*i,.10,-.7+.2*i)) for i in range(8)]
Z=T['peaks'];wind(Z['a'],Z['e'],.14,(220,620));[boing(Z['a']+.15+i*.12,.08,200+40*i,-.5+.5*i) for i in range(3)]
Z=T['pole'];wind(Z['a'],Z['e'],.20,(320,900));[tick(Z['a']+.3+i*.075,1500+200*(i%2),.035,.1) for i in range(int((Z['e']-Z['a']-.5)/.075))];[ice(Z['a']+.3+i*.42,.035,np.sin(i*2.)*.7) for i in range(int((Z['e']-Z['a']-.4)/.42))]
Z=T['spin'];whoosh(Z['a'],Z['e']-Z['a']+.2,160,520,.24,(-.7,.7),.6,.5);[bell(Z['f']-.4+i*.17,EIGHT[(i*3)%8],.045,.7,np.sin(i*1.3)*.7,.7) for i in range(int((Z['e']-Z['f']+.2)/.17))]
Z=T['clocks'];o=Z['o']
for k,(p,ph,per) in enumerate(((-.6,.0,.37),(-.2,.17,.41),(.25,.29,.33),(.6,.08,.45))):
    t=Z['a']+.15+ph
    while t<o-.05: tick(t,900+140*k,.075,p);t+=per
for i in range(int((Z['e']-o)/.5)+1): [tick(o+i*.5,900+140*k,.075,-.6+.4*k) for k in range(4)];bell(o+i*.5,[523.3,659.3,784,1046.5][i%4],.07,.9,0)
Z=T['clouds'];wind(Z['a'],Z['e'],.13,(160,420));bell(Z['k'],523.3,.08,1.,-.3);[bell(Z['l']+i*.08,f,.06,1.1,-.7+.2*i) for i,f in enumerate(EIGHT)];whoosh(Z['l']-.3,1.2,300,1100,.16,(-.5,.5),.5)
Z=T['look'];[tone(Z['l']-.75+i*.05,.75,120+9*i,170+9*i,.035,1,.1,.2,-.7+.17*i,.3) for i in range(9)];tick(Z['l']+.05,420,.35);boom(Z['l']+.05,.34,48,.7);chord(Z['l']+.1,EIGHT[1:7],.06,1.7,.05);whoosh(Z['l']+.1,1.6,400,1500,.14,(-.4,.5),.6,.6)
Z=T['drives'];[tick(Z['a']+.15+i*.055,420+40*(i%6),.09,-.6+.022*i) for i in range(int(min(38,(Z['n']-Z['a'])/.055)))];tone(Z['n'],.9,240,130,.06,1,.05,.3,.3);boing(Z['n']+.05,.10,160,.4)
Z=T['plane'];d=Z['e']-Z['a']+.3;q=ar(d);e=np.minimum(1,q/.6)*np.minimum(1,(d-q)/.5);[put(Z['a']-.1,(lp(nz(d),380)*1.0+bp(nz(d),700,1600)*.12)*e,.34,p,.2) for p in(-.4,.4)];put(Z['a']-.1,np.sin(2*np.pi*92*q)*e,.05,0,.2);whoosh(Z['a']-.1,1.5,220,800,.22,(-.8,.4),.5)
Z=T['doubt'];pad(Z['a'],Z['e']-Z['a'],[73.4,110,116.5],.11,.6,.5);bell(Z['v'],587.3,.09,1.2,.3);tone(Z['w'],1.3,233,175,.07,1,.1,.5,.3,.5);whoosh(Z['w']-.2,1.2,500,160,.14,(.5,0),.4,.6)
Z=T['rooms'];[(boom(Z['w']-.05+i*.10,.20,60+6*i,.3),tick(Z['w']-.05+i*.10,300+30*i,.14,-.4+.2*i)) for i in range(5)];q=ar(.7);put(Z['n'],bp(nz(.7),1700,4000)*np.sin(np.pi*q/.7)**1.5,.035,0,.1);[tick(Z['d']+i*.0635*1.0,1000+120*(i%2),.045,.5) for i in range(int((Z['e']-Z['d'])/.0635))]
Z=T['reveal'];[(whoosh(Z['u']-.05+i*.16,.55,900,260,.16,(-.6+.4*i,-.6+.4*i),.35,.3),bell(Z['u']+.3+i*.16,[261.6,329.6,392,523.3][i],.08,1.2,-.6+.4*i)) for i in range(4)];whoosh(Z['o']-.3,1.2,300,1200,.24,(0,0),.85);chord(Z['o']+.62,[261.6,329.6,392,523.3,659.3],.08,1.6,.0)
# ---- the wall: all eight notes together
Z=T['fall6'];c=Z['c'];whoosh(Z['a'],c-Z['a'],200,1100,.24,(0,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.20,110);whoosh(c+.1,2.8,800,140,.32,(-.4,.4),.3,.5);[bell(c+.05,f,.075,2.4,-.7+.2*i) for i,f in enumerate(EIGHT)];hole(c+.5,Z['e'],.20);chord(Z['x'],[261.6,329.6,392,523.3,659.3,784],.07,1.8,.10)
Z=T['photo'];boom(Z['a']+.15,.26,42,1.2);chord(Z['a']+.3,[196,293.7,392,587.3],.06,2.0,.14)
Z=T['room'];hole(Z['a'],Z['e'],.18);[bell(Z['p']-.6+i*.11,PENTA[8-i],.07,.9,-.5+.13*i,.7) for i in range(8)]
Z=T['eq'];[tick(Z['a']+.15+i*.05,1200+90*(i%5),.045,.6-.08*i) for i in range(15)];whoosh(Z['m'],2.1,260,1000,.22,(-.7,.4),.7,.6);[bell(Z['m']+.2+i*.13,PENTA[(i*4)%9],.04,.8,np.sin(i)*.6) for i in range(13)];chord(Z['m']+2.0,[261.6,392,523.3,659.3],.06,1.3,.06)
Z=T['machine'];[tick(Z['a']+.2+i*.09,1300+260*((i*7)%4),.04,-.6+.01*i) for i in range(int((Z['n']-Z['a']-.2)/.09))];tone(Z['n'],.35,500,380,.06,1,.02,.1,-.3);tone(Z['n']+.4,.45,380,300,.06,1,.02,.15,-.3);whoosh(Z['d']-.15,1.6,350,1100,.16,(.2,.5),.8);[bell(Z['d']-.1+i*.18,EIGHT[i],.06,.8,.1+.05*i) for i in range(8)];chord(Z['d']+1.4,[392,493.9,587.3,784],.07,1.3,.05)
Z=T['movie'];n=int((Z['e']-Z['a'])/.085);[tick(Z['a']+i*.085,620+60*(i%2),.05,-.3) for i in range(n)];whoosh(Z['w']-.4,1.5,250,900,.20,(-.7,.7),.5)
Z=T['finale6'];wind(Z['a'],Z['e'],.10);[bell(Z['n']+i*.035,f,.06,2.0,-.7+.2*i) for i,f in enumerate(EIGHT)];boom(Z['n']-.05,.3,46,.9);[tone(Z['n']-.8+i*.04,.8,110+9*i,160+9*i,.022,1,.1,.2,-.7+.17*i,.3) for i in range(9)]
Z=T['next6'];pad(Z['a'],Z['e']-Z['a']-.4,[41.2,61.7,82.4],.15,.8,1.);[whoosh(Z['a']+.5+i*.62,.7,1500,500,.05,([-.8,-.3][i%2],[.3,.8][i%2]),.5,.7) for i in range(int((Z['e']-Z['a']-1.6)/.62))];whoosh(Z['p']-.7,1.6,1400,240,.26,(-.8,.8),.45,.7);[bell(Z['p']+.05+i*.06,f,.05,1.6,.1*i,.9) for i,f in enumerate((987.8,1318.5,1661.2))];boom(Z['p'],.3,40,1.1)
# ---- music
seg('Echoes_of_Time_v2',.3,A('ask')+.2,4,-.8,1.2,.6);seg('Investigations',A('ask')+.1,A('title6')+.1,0,-1.2,.3,.3);seg('Floating_Cities',A('title6'),A('gas')+.3,2,0,.4,.6)
seg('Long_Note_Two',A('gas'),A('orange')+.3,28,-.9,.4,.5);seg('Majestic_Hills',A('orange'),T['wide']['w']-.05,2,-.5,.5,.2);seg('Impact_Prelude',T['wide']['w'],A('pieces')+.3,8,-.6,.1,.5)
seg('Take_the_Lead',A('pieces'),A('clocks')+.3,54,-.9,.3,.6);seg('Prelude_and_Action',A('clocks'),A('clouds')+.3,16,-1.,.4,.5);seg('Frost_Waltz',A('clouds'),T['look']['l']-.1,24,-1.,.4,.3);seg('Take_the_Lead',T['look']['l'],A('doubt')+.2,126,-.6,.2,.7)
seg('Impact_Andante',A('doubt'),A('rooms')+.3,20,-.7,.5,.5);seg('Investigations',A('rooms'),A('reveal')+.2,54,-1.,.3,.5);seg('Impact_Prelude',A('reveal'),T['fall6']['c']-.05,40,-.8,.3,.15)
seg('Heroic_Age',T['fall6']['c']+.7,A('eq')+.3,56,.8,.9,1.0);seg('Dreams_Become_Real',A('eq'),A('machine')+.3,160,-.2,.5,.8);seg('Investigations',A('machine'),A('movie')+.2,0,-.9,.4,.5);seg('Take_the_Lead',A('movie'),A('finale6')+.3,54,-.8,.3,.8)
seg('Ascending_the_Vale',A('finale6'),A('next6')+.3,60,.4,.8,1.0);seg('Echoes_of_Time_v2',A('next6')-.1,E,4,-.6,.7,.6)
finish()
