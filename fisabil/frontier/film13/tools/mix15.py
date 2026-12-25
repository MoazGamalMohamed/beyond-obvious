"""mix15.py (film 13, the shape that never repeats):  RR=/tmp/w/r15 FF=/tmp/w/q13 python mix15.py
The idea of this sound track: the square has four notes that come back again and again; the hat has a melody read off a row of the real tiling (which family each tile belongs to), so it never comes back. Tiles click like stones on a wooden table."""
from snd import *
import json
H=json.load(open('/tmp/w/sim/hat2.json'))['T'];ROW=[q[7]*2+q[6] for q in sorted((q for q in H if abs(q[5])<2.2),key=lambda q:q[2])]   # the row of the tiling that sings
def clack(t,g=.09,p=0,f=520): put(t,bp(nz(.05),900,3600)*np.exp(-ar(.05)*90),g,p,.15);pop(t,f,g*.8,p)
def same(t,n,dt=.16,g=.045): [bell(t+i*dt,[440,587.3,493.9,587.3][i%4],g,.6,-.3+.2*(i%4),.7) for i in range(n)]
def never(t,n,dt=.14,g=.04,k0=0,o=1): [bell(t+i*dt,PENTA[ROW[(k0+i)%len(ROW)]%9]*o,g,1.0,-.6+1.2*((i*5)%n)/n,.9) for i in range(n)]
def gleam(t,n=16,d=1.1,g=.04): [bell(t+i*d/n,PENTA[ROW[i%len(ROW)]%9]*(2 if i%3==0 else 1),g,1.0,-.8+1.6*i/n,.9) for i in range(n)]
def hum(a,b,f=110,g=.05): pad(a,b-a,[f,f*1.5],g,.4,.4)
def hop(t,p=0,g=.07): boing(t-.08,g,330,p)
def rain(t0,t1,n,g=.06): [clack(t0+(t1-t0)*(i/n)**.8,g*R.uniform(.6,1),R.uniform(-.8,.8),420+260*R.random()) for i in range(n)]
Z=T['floor13'];hum(Z['a'],Z['e'],98,.045);same(Z['r']-.05,4);same(Z['r2']-.05,8);[clack(Z[k]+d,.08,p) for k,d,p in (('r',.2,-.4),('r',.55,-.1),('r2',.2,.1),('r2',.55,.4),('r2',.86,.6))]
Z=T['one13'];hum(Z['a'],Z['e'],73.4,.06);whoosh(Z['a'],Z['o']-Z['a'],200,800,.18,(-.3,.1),.8,.6);boom(Z['o'],.36,44,1.0);never(Z['n']-.3,9,.17,.045)
Z=T['endless13'];wind(Z['a'],Z['e'],.05);rain(Z['a']+.1,Z['n']+.4,34,.07);whoosh(Z['l'],Z['e']-Z['l'],200,1100,.20,(-.5,.5),.7,.6);never(Z['n'],12,.11,.03,9)
Z=T['proud13'];hop(Z['a']+.35,0,.10);clack(Z['a']+.5,.10);tone(Z['n'],.8,520,300,.03,3,.03,.4,.2,.3);[tick(Z['n']+.1+i*.13,900+150*(i%2),.05,-.3+.6*(i%2)) for i in range(5)]
Z=T['title13'];boom(Z['a']+.35,.54,40,1.3);whoosh(Z['a'],1.2,900,160,.22,(0,0),.35);rain(Z['a']+.4,Z['a']+1.6,18,.045);chord(Z['a']+.6,[293.7,440,587.3,880],.05,1.6,.10);never(Z['a']+1.0,14,.10,.028,21)
Z=T['square13'];n=26;[clack(Z['a']+.2+i*.055,.055,-.7+1.4*i/n,460) for i in range(n)];same(Z['f'],4,.17,.035);same(Z['r'],8,.13,.04)
Z=T['bored13'];hum(Z['a'],Z['e'],82.4,.04);tone(Z['a']+.1,.9,220,150,.045,3,.05,.4,0,.2);boing(Z['k'],.06,180,.1);same(Z['q2']+.05,4,.2,.022)
Z=T['bees13'];[tone(Z['a'],Z['e']-Z['a'],f,f*1.04,.018,5,.3,.3,p,.2) for f,p in ((176,-.5),(196,.1),(221,.6))];[clack(Z['a']+.1+i*.05,.035,-.5+i*.05,640) for i in range(20)];same(Z['r'],8,.13,.035)
Z=T['wang13'];hum(Z['a'],Z['e'],61.7,.08);bell(Z['f'],587.3,.06,1.8,0,.9);whoosh(Z['n']-.8,1.9,180,1300,.26,(-.5,.5),.7,.7);rain(Z['n']-.4,Z['n']+1.1,46,.055);boom(Z['n']+1.05,.44,44,1.1)
Z=T['less13'];[(pop(Z['a']+.12+i*.09,360+50*i,.08,-.6+.24*i)) for i in range(6)];whoosh(Z['t']-.35,.6,1400,260,.16,(0,0),.5,.4);boom(Z['t'],.36,52,.7);[bell(Z['t']+.05+i*.14,[587.3,880][i],.07,1.6,-.3+.6*i,.9) for i in range(2)]
Z=T['single13'];hum(Z['a'],Z['e'],65.4,.07);d=1/2.4;[tone(Z['a']+i*d,.34,300+70*((i*5)%7),360+70*((i*3)%7),.020,1,.04,.2,(-1)**i*.3,.4) for i in range(int((Z['e']-Z['a']-.2)/d))];bell(Z['o'],880,.05,2.0,0,.95)
Z=T['years13'];wind(Z['a'],Z['e'],.08);[whoosh(Z['a']+.1+i*.33,.5,500,1700,.075,((-1)**i*.7,(-1)**i*-.2),.5,.4) for i in range(int((Z['i']-Z['a']-.4)/.33))];boom(Z['i']+.04,.68,36,1.3);rubble(Z['i']+.08,.9,.13,30)
Z=T['man13'];hum(Z['a'],Z['e'],98,.045);clack(Z['n']-.4,.07,.2);chord(Z['p']-.2,[293.7,440,587.3],.04,1.8,.12);[tick(Z['a']+.3+i*.9,1400,.022,.6) for i in range(int((Z['e']-Z['a']-.3)/.9))]
Z=T['draw13'];hum(Z['a'],Z['e'],82.4,.05);tick(Z['l']-.05,1700,.07,.2);n=13;st=(Z['n']+.75-Z['l'])/n;[bell(Z['l']+i*st,PENTA[ROW[i]%9],.045,.9,-.4+.06*i,.9) for i in range(n)];boom(Z['n']+.8,.34,50,.8)
Z=T['hello13'];pop(Z['a']+.1,300,.10,-.4);whoosh(Z['a'],.6,400,1700,.13,(-.7,0),.6,.3);clack(Z['a']+.5,.11);rain(Z['a']+.7,Z['a']+1.5,16,.035);whoosh(Z['k']-.1,.85,500,1600,.12,(-.4,.4),.5,.3);hop(Z['k']+.75,0,.08)
Z=T['cut13'];t=Z['a']+.15
while t<Z['e']-.1: put(t,bp(nz(.13),2400,7000)*np.exp(-ar(.13)*26),.060,.35,.2);tick(t+.12,2100,.030,.35);t+=.349
[clack(Z['a']+.62+i*.42,.06,-.4+.3*(i%4)) for i in range(int((Z['e']-Z['a']-.6)/.42))]
Z=T['lay13'];st=(Z['e']-Z['a']-.5)/6;[(clack(Z['a']+(i+.72)*st,.12,.2-.1*i),bell(Z['a']+(i+.72)*st,PENTA[ROW[13+i]%9],.045,1.2,.2-.1*i,.9)) for i in range(6)];whoosh(Z['n'],Z['r']-Z['n']+.6,400,1500,.09,(0,0),.5,.5)
Z=T['more13'];rain(Z['a']+.5,Z['n']-.1,30,.085);never(Z['n'],10,.12,.04,19);whoosh(Z['a'],Z['e']-Z['a'],180,700,.14,(0,0),.6,.8)
Z=T['mail13'];wind(Z['a'],Z['e'],.11);whoosh(Z['a']-.1,1.8,350,1300,.16,(-.7,.3),.4,.5);whoosh(Z['c'],1.6,300,1000,.12,(-.2,.3),.5,.6);bell(Z['q']+.45,880,.06,1.8,.2,.95);pop(Z['q']+.4,420,.06,.2)
Z=T['prove13'];hum(Z['a'],Z['e'],55,.09);wind(Z['a'],Z['e'],.05);[tone(Z['p']+i/1.4,1.5,196,174.6,.028,2,.3,1.0,0,.8) for i in range(int((Z['e']-Z['p'])*1.4))];bell(Z['n'],440,.05,2.4,0,.95)
Z=T['family13'];hum(Z['a'],Z['e'],73.4,.05);[(pop(Z['f']-.2+i*.07,300+60*(i%5),.08,-.7+1.4*((i*3)%10)/10)) for i in range(12)];chord(Z['f'],[293.7,440,587.3],.055,1.8,.06)
Z=T['bigger13'];hum(Z['a'],Z['e'],61.7,.08);[(whoosh(Z[k]-.3,1.2,170,900,.20,(-.5,.5),.5,.7),boom(Z[k]+.05,g,48-6*i,1.0),chord(Z[k],[x*2**(-i/12*0) for x in ([293.7,440,587.3],[293.7,440,587.3,880])[i]],.055,2.0,.05)) for i,(k,g) in enumerate((('b',.40),('b2',.52)))];never(Z['n'],14,.10,.030,33,2)
Z=T['eight13'];st=(Z['p']-Z['a']-.2)/8;[(whoosh(Z['a']+.1+i*st,st,250,900,.11,(-.7,.7),.5,.5),tick(Z['a']+.1+(i+.5)*st,1200,.07,0),bell(Z['a']+.1+(i+.5)*st,293.7*2**(PENTA[i%9]*0+i/12),.035,.7,0,.8)) for i in range(8)];chord(Z['p'],[293.7,440,587.3,880],.075,2.2,.05);boom(Z['p'],.40,46,1.0);gleam(Z['p']+.1,16,1.2,.03)
Z=T['fall13'];c=Z['c'];whoosh(Z['a'],c-Z['a'],180,900,.24,(-.4,0),.95);boom(c,.72,36,1.3);rubble(c+.12,2.6,.18,100);whoosh(c+.1,2.8,800,140,.30,(-.4,.4),.3,.5);rain(c+.4,c+2.0,24,.05);chord(Z['x']+.1,[293.7,440,587.3,739.9,880],.075,2.4,.05);never(Z['x']+.4,16,.10,.03,5)
Z=T['glory13'];wind(Z['a'],Z['e'],.07);never(Z['a']+.2,int((Z['e']-Z['a']-.6)/.19),.19,.030,11);whoosh(Z['n']-.3,2.0,250,1000,.14,(-.5,.5),.5,.6)
Z=T['turtle13'];n=int((Z['t']-Z['a'])/.63);[boom(Z['a']+.3+i*.63,.13,90,.2) for i in range(n)];hop(Z['s'],-.3,.07);boing(Z['t'],.07,200,.3);bell(Z['t']+.3,587.3,.05,1.5,.3,.9)
Z=T['crystal13'];hum(Z['a'],Z['e'],82.4,.06);[bell(Z['c']-.3+i*.05,PENTA[ROW[i]%9]*2,.018,.8,-.6+.02*i,.95) for i in range(26)];tone(Z['l']-.2,.6,300,900,.035,2,.05,.3,-.4,.4);whoosh(Z['l'],1.5,500,2300,.17,(-.3,.7),.4,.6);gleam(Z['l']+.15,24,1.4,.032)
Z=T['tools13'];[(clack(Z[k]+.1,g,p,f),boom(Z[k]+.1,.14,95,.2)) for k,g,p,f in (('p',.11,-.4,520),('s',.13,.4,820),('w',.06,0,300))];rain(Z['m']+.05,Z['m']+1.2,30,.06);whoosh(Z['m']-.1,1.6,220,1100,.18,(-.4,.4),.5,.6);chord(Z['m'],[293.7,440,587.3],.05,1.8,.06)
Z=T['finale13'];wind(Z['a'],Z['e'],.05);clack(Z['n']+.18,.17,-.1,420);boom(Z['n']+.2,.36,48,1.0);chord(Z['n']+.25,[293.7,440,587.3,880],.07,2.4,.05);whoosh(Z['n']+.2,2.4,250,1200,.16,(0,0),.4,.8);never(Z['n']+.5,18,.12,.030,27)
Z=T['next13'];hum(Z['a'],Z['e'],73.4,.07);beat=[Z['a']+.3+i*.9 for i in range(int((Z['e']-Z['a']-.8)/.9))];[(boom(t,.17,54,.25),boom(t+.22,.10,48,.25)) for t in beat];whoosh(Z['t'],Z['f']-Z['t']+.1,300,1700,.16,(0,0),.9,.5);bell(Z['t'],1174.7,.045,1.6,0,.95);[boom(Z['f']+.05+i*.79,.22,80,.25) for i in range(4)];chord(Z['f'],[440,659.3,880],.05,2.0,.06)
# ---- music
seg('Investigations',.1,A('one13')+.2,8,-.8,.3,.4);seg('Frost_Waltz',A('one13'),A('title13')+.1,24,-.7,.3,.3);seg('Floating_Cities',A('title13'),A('square13')+.3,2,.2,.3,.6);seg('Investigations',A('square13'),A('wang13')+.2,54,-.7,.3,.3)
seg('Echoes_of_Time_v2',A('wang13'),A('single13')+.2,4,-.6,.3,.3);seg('Long_Note_Two',A('single13'),T['years13']['i']+.1,28,-.5,.4,.2);seg('Dreams_Become_Real',A('man13'),A('mail13')+.2,40,-.5,.5,.4);seg('Frost_Waltz',A('mail13'),A('prove13')+.2,60,-.8,.3,.3)
seg('Long_Note_Two',A('prove13'),A('family13')+.2,60,-.5,.4,.4);seg('Impact_Prelude',A('family13'),T['fall13']['c']-.05,40,-.7,.4,.1);seg('Heroic_Age',T['fall13']['c']+.7,A('turtle13')+.3,56,.8,.9,.9);seg('Floating_Cities',A('turtle13'),A('tools13')+.2,30,-.5,.4,.4)
seg('Ascending_the_Vale',A('tools13'),A('next13')+.3,60,.4,.6,1.0);seg('Dreams_Become_Real',A('next13')-.1,E,160,-.5,.7,.6)
finish()
