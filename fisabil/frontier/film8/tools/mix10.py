"""mix10.py (film 8, the golden mirror):  RR=/tmp/w/r10 FF=/tmp/w/w8 python mix10.py
The idea of this sound track: every step that goes right is one soft click of a lock and one golden note; the notes climb a scale through the film, the last one sounds when the eighteen stars become one."""
from snd import *
def lockclick(t,g=.10,pan=0): tick(t,1500,g,pan);tick(t+.045,760,g*1.1,pan)
def gold(t,k=0,g=.05,pan=0): f=PENTA[k%9]*(1 if k<9 else 2);bell(t,f,g,1.5,pan,.9);bell(t+.02,f*2,g*.35,1.2,-pan,.9)
def gleam(t,n=18,d=1.1,g=.05): [bell(t+i*d/n,PENTA[(i*4)%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def buzz(a,b,g=.05,pan=0):
    d=b-a;q=ar(d);f=196+9*np.sin(2*np.pi*q*4.3)+5*np.sin(2*np.pi*q*9.7);p=2*np.pi*np.cumsum(f)/S;put(a,(np.sin(p)+.5*np.sin(2*p)+.28*np.sin(3*p))*(.75+.25*np.sin(2*np.pi*q*23))*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.3),g,pan,.25)
def air(a,b,g=.05): pad(a,b-a,[49,73.4,98],g*2.2,.7,.6)
Z=T['eye8'];air(Z['a'],Z['e'],.05);gleam(Z['a']+.15,16,1.9,.040);whoosh(Z['a']+.1,2.0,300,1300,.12,(-.6,.6),.6,.8)
Z=T['bee8'];air(Z['a'],Z['e'],.05);buzz(Z['a'],Z['e'],.055,-.1);[tone(Z['a']+.2+i*.62,1.1,220,196,.030,1,.1,.5,.4*(-1)**i,.7) for i in range(int((Z['e']-Z['a'])/.62))]
Z=T['locks8'];n=int((Z['e']-Z['a']-.3)/.055);[lockclick(Z['a']+.15+i*.055+R.uniform(-.01,.01),.030*(.5+R.random()),R.uniform(-.9,.9)) for i in range(n)];air(Z['a'],Z['e'],.07);boom(Z['n'],.36,46,.9)
Z=T['single8'];tone(Z['o'],.9,185,175,.07,1,.03,.4,0,.5);[tone(Z['o']+.25+i*.46,.20,330,320,.035,1,.01,.10,0,.4) for i in range(int((Z['b']-Z['o']-.2)/.46)+1)];boom(Z['b'],.66,38,1.2);[lockclick(Z['b']+.15+R.random()*1.4,.05*R.uniform(.4,1),R.uniform(-.8,.8)) for _ in range(46)];whoosh(Z['b']+.1,1.6,700,130,.24,(0,0),.2,.5)
Z=T['title8'];boom(Z['a']+.12,.58,40,1.3);whoosh(Z['a'],1.2,900,160,.24,(0,0),.35);chord(Z['a']+.5,[293.7,440,587.3,880],.05,1.3,.12);gleam(Z['a']+.8,14,1.3,.045)
Z=T['wish8'];wind(Z['a'],Z['e'],.05);[bell(Z['g']-.6+i*.085,PENTA[(i*5)%9]*2,.022,1.0,R.uniform(-.8,.8),.95) for i in range(26)];chord(Z['g'],[293.7,440,587.3],.04,1.8,.12)
Z=T['wide8'];[tick(Z['a']+.2+i*.25,300,.07,-.4+.02*i) for i in range(int((Z['h']-Z['a']-.25)/.25))];boom(Z['h'],.62,60,.6);chord(Z['h'],[523.3,1046.5,1318.5],.05,.7,.0);boing(Z['h']+.10,.14,170,0);[pop(Z['h']+.35+i*.06,500+60*i,.05,-.3+.1*i) for i in range(5)]
Z=T['fold8'];[whoosh(Z['a']+.1+i*.42,.5,1400,2600,.10,(-.5+.3*i,-.3+.3*i),.4,.3) for i in range(4)];[lockclick(Z['p']+.05+i*.18,.09,-.4+.4*i) for i in range(3)];whoosh(Z['p']+.25,Z['e']-Z['p']-.45,300,120,.22,(-.7,0),.8,.4);boom(Z['e']-.28,.5,52,.8)
Z=T['court8'];p=1/.75;[(pop(Z['a']+i*p,260,.12,.4*(-1)**i),tick(Z['a']+i*p,700,.05,.4*(-1)**i)) for i in range(1,int((Z['e']-Z['a'])/p)+1)];whoosh(Z['u']-.3,Z['t']-Z['u']+.8,200,800,.24,(-.4,.4),.6,.6);boom(Z['t']+.3,.3,56,.5);wind(Z['a'],Z['e'],.04)
Z=T['hair8'];air(Z['a'],Z['e'],.06);[(whoosh(Z['a']-.1+i*.22,.7,1200,2400,.07,(.8,.1),.5,.6),gold(Z['a']+.4+i*.22,i,.040,.4-.2*i)) for i in range(5)];whoosh(Z['h']-.8,.9,500,160,.18,(-.3,-.3),.8,.5);boom(Z['h']+.1,.28,58,.5)
Z=T['screws8'];pad(Z['a'],Z['e']-Z['a'],[55,58.3],.16,.3,.4);[tick(Z['a']+i*.07,180+30*(i%3),.030,.3*(-1)**i) for i in range(int((Z['e']-Z['a'])/.07))]
for i in range(60): t=Z['s']+.55+R.random()*2.1;(t<Z['e']) and (bell(t,R.uniform(1500,3100),.022*R.uniform(.5,1),.35,R.uniform(-.7,.7),.5),tick(t,R.uniform(1700,2600),.035,R.uniform(-.7,.7)))
Z=T['far8'];whoosh(Z['a']+.2,Z['n']-Z['a'],240,900,.26,(-.3,.3),.65,.8);air(Z['a'],Z['e'],.07);[tick(Z['a']+.3+i*.09,900+6*i,.022,np.sin(i*.3)*.5) for i in range(int((Z['n']-Z['a'])/.09))];tone(Z['n']+.1,1.2,220,165,.05,1,.1,.5,0,.7)
Z=T['nope8'];whoosh(Z['w']-.55,.55,700,150,.28,(0,0),.9);boom(Z['w'],.82,35,1.3);rubble(Z['w']+.02,1.1,.17,45)
# ---- the launch: a low roar that grows under the voice, no crackle
Z=T['launch8'];t0=Z['i']-.8;d=Z['e']-t0;q=ar(d);en=np.minimum(1,q/1.1)*np.minimum(1,(d-q)/.5)
for p,ph in((-.5,0),(.5,1.3)): put(t0,(lp(nz(d),150)*2.4+lp(nz(d),520)*.6)*(.8+.2*np.sin(2*np.pi*q*3.1+ph))*en,.34,p,.35)
boom(t0+.1,.5,38,1.4);chord(Z['i']+.4,[196,293.7,392,587.3],.05,2.0,.1);[bell(Z['a']+.3+i*.5,2093+150*(i%3),.010,.3,.6,.8) for i in range(4)]
Z=T['breath8'];pad(Z['a'],Z['e']-Z['a'],[98,147],.05,.5,.5);[tick(Z['a']+.15+i*.16,1800+200*(i%3),.012,R.uniform(-.7,.7)) for i in range(int((Z['b']-Z['a']-.4)/.16))];d=.85;q=ar(d);put(Z['b']-.45,bp(nz(d),500,1500)*np.sin(np.pi*q/d)**2*(.4+.6*q/d),.16,0,.5);[boom(Z['b']+.75+i*.80,.20,50,.25) for i in range(3) if Z['b']+.75+i*.8<Z['e']]
Z=T['shield8'];air(Z['a'],Z['e'],.06);lockclick(Z['a']+.2,.10,-.3);whoosh(Z['a']+.1,1.3,180,420,.16,(-.4,0),.6,.5);whoosh(Z['o']-.1,Z['e']-Z['o'],260,900,.22,(0,.5),.7,.6);lockclick(Z['e']-.35,.12,.3);gold(Z['e']-.33,0,.06)
Z=T['taut8'];dt=max(.12,(Z['e']-.5-Z['a']-.35)/5);[(whoosh(Z['a']+.30+i*dt,.42,500,1700,.12,(-.7,.7),.6,.5),lockclick(Z['a']+.35+i*dt+.36,.10,.1*i),gold(Z['a']+.35+i*dt+.37,1+i,.055,-.4+.2*i)) for i in range(5)]
Z=T['wings8'];air(Z['a'],Z['e'],.06)
for a,b,k,p in((Z['l']-.5,Z['l']+1.1,6,-.5),(Z['r']-.4,Z['r']+.75,7,.5)): whoosh(a,b-a,260,560,.16,(p*1.4,p),.5,.5);lockclick(b,.15,p);gold(b+.02,k,.09,p);boom(b,.24,60,.4)
Z=T['safe8'];chord(Z['s'],[293.7,370,440,587.3,880],.08,2.0,.05);boom(Z['s'],.4,46,1.0);gleam(Z['s']+.1,26,2.2,.045)
Z=T['dots8'];bell(Z['a']+.55,880,.05,1.6,0,.95);[bell(Z['n']-.05+i*.055,880*(1+.03*((i*7)%5-2)),.030,.7,-.8+.09*i,.9) for i in range(18)];tone(Z['n']+1.0,.8,220,175,.05,1,.05,.3,0,.5)
Z=T['quarrel8'];[boing(Z['p']+.1+i*.5,.07,240,-.4) for i in range(3)];[boing(Z['q']+.1+i*.5,.07,300,.4) for i in range(3)]
Z=T['alone8'];[tone(Z['a']+.2+i*.13,.9,196+23*((i*5)%18),205+23*((i*5)%18),.018,1,.08,.4,-.8+.09*i,.7) for i in range(18)]
Z=T['nudge8'];whoosh(Z['h']-.3,.9,2200,3600,.10,(-.3,.1),.4,.4);[tick(Z['h']+.2+i*.035,2100+18*i,.040,-.2+.012*i) for i in range(60) if Z['h']+.2+i*.035<Z['e']-.1];[tick(Z['a']+.3+i*.3,700,.03,.2) for i in range(6)]
Z=T['one8'];whoosh(Z['a']+.1,Z['o']-Z['a'],300,1500,.20,(-.7,0),.85,.8);[bell(Z['a']+.2+i*(Z['o']-Z['a']-.3)/18,880*(1+.03*((i*7)%5-2)*(1-i/18)),.026,.6,(-.8+.09*i)*(1-i/18),.9) for i in range(18)];chord(Z['o']+.1,[293.7,440,587.3,880,1174.7],.08,2.2,.0);boom(Z['o']+.1,.34,50,.9);gleam(Z['o']+.2,14,1.0,.045)
Z=T['fall8'];c=Z['c'];whoosh(Z['a'],c-Z['a'],180,900,.24,(-.4,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);chord(Z['x'],[293.7,370,440,587.3,739.9,880],.07,1.8,.10);[gleam(c+.5+i*.75,12,.7,.036) for i in range(4)]
Z=T['dawn8'];whoosh(Z['a'],Z['d']-Z['a']+.4,260,1000,.22,(.4,0),.6,.8);[bell(Z['a']+.1+i*.12,PENTA[(i*4)%9],.026,.9,np.sin(i)*.7,.95) for i in range(int((Z['d']-Z['a'])/.12))];chord(Z['d'],[146.8,220,293.7,440],.06,1.8,.15)
Z=T['road8'];whoosh(Z['a']+.1,Z['e']-Z['a']-.6,300,1100,.18,(-.9,.5),.75,.8);[bell(Z['a']+.2+i*.17,PENTA[(i*3)%9],.024,.9,-.8+.06*i,.95) for i in range(int((Z['e']-Z['a']-.7)/.17))];gold(Z['e']-.54,8,.10,.3);chord(Z['e']-.53,[587.3,880,1174.7],.05,1.2,.02)
Z=T['lamp8'];whoosh(Z['b']-.15,.6,400,1500,.20,(.3,.5),.4);boom(Z['b']+.02,.5,52,.9);chord(Z['b']+.03,[392,587.3,784,1174.7],.08,1.5,.0);d=Z['e']-Z['b'];q=ar(d);put(Z['b'],lp(nz(d),380)*(.6+.4*np.sin(2*np.pi*q*5.7))*np.minimum(1,q/.2)*np.minimum(1,(d-q)/.4),.20,.4,.3)
Z=T['wake8'];air(Z['a'],Z['e'],.08);D=Z['y']-Z['w']+.6;[gold(Z['w']-.1+D*((i+.5)/30),(i*4)%14,.030,np.sin(i*2.1)*.8) for i in range(30)];tone(Z['y']+.1,1.2,294,330,.04,1,.1,.5,0,.7)
Z=T['crowd8'];wind(Z['a'],Z['e'],.05);[bell(Z['a']+.2+i*.05,PENTA[R.integers(9)]*(1+(i%2)),.012,.6,R.uniform(-.9,.9),.9) for i in range(int((Z['g']-Z['a'])/.05))];chord(Z['g'],[220,293.7,440,587.3,739.9],.07,2.2,.12);boom(Z['g'],.3,48,.9)
Z=T['finale8'];wind(Z['a'],Z['e'],.06);n=26;[(tick(Z['a']+.2+i*(Z['s']+.6-Z['a'])/n,420,.05,-.3),bell(Z['a']+.2+i*(Z['s']+.6-Z['a'])/n,PENTA[min(8,i*9//n)]*(1+(i%2)),.026,.6,-.3+.02*i,.8)) for i in range(n)];boom(Z['s']+.05,.3,46,.9);chord(Z['s']+.1,[293.7,370,440,587.3,739.9],.06,1.4,.07);gleam(Z['s']+.4,14,1.2,.034)
Z=T['next8'];d=Z['e']-Z['a'];q=ar(d);put(Z['a'],lp(nz(d),130)*(.7+.3*np.sin(2*np.pi*q*.9))*np.minimum(1,q/.8)*np.minimum(1,(d-q)/.8),.40,-.3,.4);whoosh(Z['s']-.5,1.7,300,1100,.16,(-.6,.4),.6,.7);boom(Z['s'],.3,46,.8);[bell(Z['b']+i*.12,PENTA[(i*4)%9],.03,.9,-.6+.12*i,.9) for i in range(9)]
# ---- music
seg('Echoes_of_Time_v2',.1,A('locks8')+.2,4,-.6,.6,.5);seg('Investigations',A('locks8'),T['single8']['b']-.05,54,-1.2,.3,.15);seg('Floating_Cities',A('title8'),A('wide8')+.2,2,0,.4,.6);seg('Take_the_Lead',A('wide8'),A('hair8')+.3,54,-1.0,.3,.6)
seg('Frost_Waltz',A('hair8'),A('screws8')+.2,24,-1.0,.4,.4);seg('Impact_Prelude',A('screws8'),T['nope8']['w']-.05,8,-1.0,.3,.15);seg('Majestic_Hills',A('launch8'),A('breath8')+.2,20,-.2,.4,.6);seg('Long_Note_Two',A('breath8'),A('shield8')+.4,28,-1.0,.4,.6)
seg('Heroic_Age',A('shield8'),A('dots8')+.2,8,-.8,.7,.9);seg('Investigations',A('dots8'),A('quarrel8')+.2,0,-1.0,.3,.3);seg('Take_the_Lead',A('quarrel8'),A('alone8')+.2,90,-.9,.2,.4);seg('Echoes_of_Time_v2',A('alone8'),T['one8']['o']+.2,60,-.6,.4,.4)
seg('Impact_Prelude',T['one8']['o']+.9,T['fall8']['c']-.05,40,-.8,.4,.1);seg('Heroic_Age',T['fall8']['c']+.7,A('dawn8')+.3,56,.8,.9,.9);seg('Dreams_Become_Real',A('dawn8'),A('lamp8')+.3,160,0,.6,.7);seg('Take_the_Lead',A('lamp8'),A('wake8')+.3,126,-.8,.2,.7)
seg('Floating_Cities',A('wake8'),A('crowd8')+.3,60,0,.6,.8);seg('Ascending_the_Vale',A('crowd8'),A('next8')+.3,60,.4,.8,1.0);seg('Impact_Prelude',A('next8')-.1,E,40,-.5,.7,.6)
finish()
