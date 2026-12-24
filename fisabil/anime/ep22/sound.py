# case 22 (Henry Cavendish weighs the Earth): effects on every move + music scene by scene.   python ep22/sound.py TL.json VOICEDIR   (run inside ep22/)
# The voice of this case: a nervous wire that twangs and hums, two heavy lead brothers, a curtain that swishes, an owl, and one very small whisper.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
C=lambda i,k:wc(i,min(k,len(L[i]['words'])-1))-.05
def D(i): return B(i)-A(i)
def creak(t,d=.4,g=.2): put(np.sign(np.sin(2*np.pi*np.cumsum(150*(1+.5*np.sin(np.pi*tt(d)/d)))/S))*np.sin(np.pi*tt(d)/d),t,g*.28)
def rope(t,n=3,st=.26,g=.2): [creak(t+i*st,.24,g*(.8+.2*(i%2))) for i in range(n)]
def rush(t,d=1.0,g=.34): put(sweep(d,[2600,1700,700],.9,[.3,1,0]),t,g);windfx(t,d,g*.5)
def breath(t,d=.8,g=.22): put(sweep(d,[260,620,240],1.1,[0,1,0]),t,g)
def hollow(t,g=.22,k=0): [put(bell(f*2**(k/12),1.3,2.6),t+i*.13,g*(1-.2*i),-.3+.3*i) for i,f in enumerate((739.9,1108.7,880))]
def whoosh(t,g=.3,d=.5): put(sweep(d,[400,2600,700],.8),t,g)
def pops(t,n,st=.09,g=.22,f=430): [put(pop(f+34*(i%12)),t+i*st,g,-.6+1.2*(i%10)/9) for i in range(n)]
def ping(t,g=.24,p=0): put(bell(1318.5,.5,7),t,g,p);put(bell(1975.5,.5,7),t+.09,g*.8,p)
def rise(t,d,g=.28): put(sweep(d,[300,1700],.5,[.1,1]),t,g)
def warm(t,d,g=.32,f=(196,246.9,293.7,392)): put(pad(list(f),d,.4,.8),t,g)
def dark(t,d,g=.28,f=(98,116.5,146.8)): put(pad(list(f),d,.3,.6),t,g)
def stamp(t,g=.6): put(impact(),t,g*.8);put(clack(.42),t,g*.8);put(thump(130,60,.2,14),t,g*.8)
def boom(t,g=.5): put(impact(),t,g);put(thump(90,45,.4,8),t,g);rush(t+.05,.6,g*.4)
def snore(t,n=1,g=.2): [(put(sweep(.6,[180,420],1.1,[0,1,.6]),t+i*1.3,g),put(chirp(520,700,.4,2),t+.65+i*1.3,g*.4)) for i in range(n)]
def drum(t,n,st=.17,g=.34): [put(thump(180 if i%3 else 120,70 if i%3 else 50,.2,14),t+i*st,g*(1 if i%3==0 else .6)) for i in range(n)]
def sad(t,g=.22): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def bo(t,f=520,g=.24,d=.3): put(boing(d,f),t,g)
def drip(t,g=.26,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def drips(t,n,d,g=.22): [drip(t+i*d/n,g*(.7+.3*(i%2)),-.5+(i*.618%1)) for i in range(n)]
def count(t,d,g=.2): [put(clack(1.5+.8*i*.05/d),t+i*.05,g) for i in range(int(d/.05))]
def fanf(t,g=.28): [put(bell(f,.7,4),t+i*.12,g) for i,f in enumerate((392,523.3,659.3,784))]
def brass(t,g=.28,p=0,k=0): put(bell(880*2**(k/12),1.3,3),t,g,p);put(bell(2217*2**(k/12),.6,7),t+.004,g*.35,p)
def dial(t,n=5,st=.09,g=.2): [put(clack(2.1+.1*(i%2)),t+i*st,g,.2) for i in range(n)];brass(t+n*st,g*.9)
def stones(t,n=7,d=1.0,g=.24): [put(clack(.5+.16*((i*5)%4)),t+d*(i/n)**1.3,g*(1-.07*i),-.5+(i*.618%1)) for i in range(n)]
def rumble(t,d=.7,g=.34): put(thump(70,44,d,3),t,g);put(sweep(d,[120,260,90],.8,[0,1,0]),t,g*.5)
def camelb(t,n=4,st=.34,g=.17): [put(bell((587.3,659.3)[i%2],.5,6),t+i*st,g,-.4+.25*i) for i in range(n)]
def pads(t,n=5,st=.24,g=.2): [put(thump(150,80,.1,20),t+i*st,g*(1 if i%2==0 else .7),(-1)**i*.2) for i in range(n)]
def tape(t,d=.6,g=.22): put(sweep(d,[700,2400],.5,[.4,1]),t,g*.7);[put(clack(2.4),t+i*.045,g*.45) for i in range(int(d/.045))]
def snap(t,g=.3): put(sweep(.14,[3200,900],.6,[1,.5,0]),t,g);put(clack(1.1),t+.13,g*1.1)
def pen(t,n=6,d=.8,g=.2): strokes(t,n,d,g)
def book(t,g=.32): put(clack(.45),t,g);put(thump(150,80,.12,18),t,g*.8);paper(t+.03,g*.5)
def waves(t,d=1.4,g=.2): put(sweep(d,[300,900,350],.9,[0,1,0]),t,g);put(sweep(d,[1500,3000,1200],.8,[0,.4,0]),t+.1,g*.4)
def triad(t,g=.22,k=0): [put(bell(f*2**(k/12),.7,5),t+i*.13,g,-.4+.4*i) for i,f in enumerate((659.3,830.6,987.8))]
def low(t,d=.9,g=.26): put(sweep(d,[900,300],.6,[.2,1,.1]),t,g)
def twang(t,g=.26,k=0,p=0): put(boing(.45,330*2**(k/12)),t,g*.8,p);put(bell(990*2**(k/12),.9,5),t,g*.5,p)
def hum(t,d,g=.2,k=0): put(pad([f*2**(k/12) for f in (220,329.6,440)],d,.15,.4),t,g);put(sweep(d,[700,1100,700],.4,[0,.5,0]),t,g*.3)
def twist(t,d=1.0,g=.24): [put(boing(.22,300+46*i),t+i*d/7,g*(.6+.05*i),-.4+.12*i) for i in range(7)];creak(t+.1,d*.8,g*.7)
def lead(t,g=.44,p=0): put(thump(84,40,.36,8),t,g,p);put(clack(.3),t+.01,g*.4,p)
def hush(t,d=.5,g=.14): put(sweep(d,[2600,3400,2200],.5,[0,1,0]),t,g)
def whisper(t,d=1.2,g=.15): [hush(t+i*d/4,d/4,g*(1 if i%2==0 else .7)) for i in range(4)]
def swish(t,g=.26): put(sweep(.45,[600,1900,900],.8,[.2,1,0]),t,g);[put(clack(2.0),t+.05+i*.05,g*.35) for i in range(5)]
def owl(t,g=.2): put(chirp(410,380,.28,3),t,g);put(chirp(400,340,.5,2),t+.4,g)
def door(t,g=.34): put(thump(120,60,.2,12),t,g);put(clack(.5),t+.02,g*.7)
def heart(t,n=2,st=.8,g=.42): [(put(thump(72,44,.24,10),t+i*st,g),put(thump(64,40,.24,10),t+i*st+.22,g*.7)) for i in range(n)]
def fire(t,d=.9,g=.18): put(sweep(d,[500,1200,600],1.1,[.2,1,.2]),t,g);[put(clack(1.8+.3*(i%3)),t+i*d/9,g*.5,-.3+.6*(i*.618%1)) for i in range(9)]
def munch(t,n=3,g=.24): [put(clack(.7+.1*(i%2)),t+i*.17,g) for i in range(n)]
def coins(t,n=9,g=.18): [put(bell(1800+140*((i*5)%7),.35,9),t+i*.07,g*(1-.05*i),-.5+(i*.618%1)) for i in range(n)]
def zap(t,n=4,g=.2): [put(sweep(.09,[3800,900],.6,[1,.4,0]),t+i*.13,g,-.6+.4*i) for i in range(n)]

# ===== scene 1: the man in the hut
owl(.25,.13);windfx(.05,1.2,.12);t=C(0,2);creak(t,.5,.18);warm(t,1.1,.26)
rumble(A(1),.6,.3);[creak(A(1)+.2+i*.5,.3,.22) for i in range(2)];t=C(1,2);bo(t,420,.22);lead(t+.5,.3)
stamp(A(2)+.05,.3);t=C(2,4);bo(t,520,.2);whoosh(t+.2,.2,.4)
low(A(3)+.2,.7,.26);t=A(3)-.1+D(3)*.36+.26;boom(t,.44);put(boing(.6,150),t+.05,.3);coins(t+.1,6,.14)
twang(A(4),.26,3);t=C(4,2);hum(t,1.4,.2);twang(t+.8,.2,7)
t=C(5,3);[lead(t+i*.22,.3 if i in(0,3) else .16,-.6+.4*i) for i in range(4)];put(clack(.6),C(5,5),.34);twang(C(5,6),.26);chime(B(5)-.3,(523.3,659.3,784),.18)
suspect(A(6)-.02);[put(sweep(.25,[500,1200,500],.7,[0,1,0]),A(6)+.4+i*.5,.14,(-1)**i*.5) for i in range(3)];swish(C(6,4),.2)
bo(A(7),640,.22);t=C(7,2);hush(t,.5,.16);bo(t+.2,300,.2)
hollow(A(8),.18);t=C(8,3);put(bell(2637,.7,7),t,.2);warm(t,1.4,.24)
bo(A(9),560);creak(A(9)+.3,.5,.2);t=C(9,6);bo(t,300,.26);sad(t+.2,.14)
dark(A(10),1.6,.26);t=C(10,3);creak(t-.2,.6,.18);ping(t+.3,.15)
stamp(A(11)+.05,.3);owl(A(11)+.3,.1);t=C(11,3);big(t+.1,.38,(392,493.9,587.3,784));twang(t+.8,.18,5)
# ===== scene 2: the shyest man in London
[put(clack(.9+.2*(i%2)),A(12)+.1+i*.16,.22,-.7+.09*i) for i in range(15)];put(bell(523.3,1.4,3),A(12)+.2,.16);warm(C(12,3),1.0,.2)
steps(A(13),3,.24,.18);warm(A(13)+.5,1.0,.2);t=C(13,4);coins(t,14,.2);chime(t+.6,(784,987.8,1174.7,1568),.16)
bo(A(14),420);t=C(14,2);breath(t,.6,.2);put(chirp(900,1200,.3,24),t+.3,.12);bo(t+.7,280,.2)
pops(A(15),4,.16,.2);t=A(15)+D(15)*.3;steps(t,5,.09,.26);swish(t+.6,.2)
hush(A(16),.4,.12);t=C(16,4);pen(t,8,.9,.22);paper(t+.4,.24);paper(t+.8,.2)
paper(A(17),.34);t=C(17,2);ping(t,.16);t=C(17,4);pen(t,4,.4,.2);swish(t+.5,.26)
steps(A(18)+.2,10,.2,.24);t=C(18,3);steps(t+.1,8,.2,.18,1.2);bo(B(18)-.4,460,.16)
splash=lambda t,g=.24:(put(sweep(.4,[2400,700],.9,[1,.4,0]),t,g),bubbles(t+.1,.7,g*.8))
bo(A(19),600);t=A(19)+D(19)*.5;splash(t,.24);steps(t+.2,6,.08,.26)
hush(A(20)+.1,.4,.14);bo(A(20)+.3,280,.2);t=C(20,3);fanf(t,.22);stamp(t,.28)
suspect(A(21));t=C(21,3);boom(t,.32);hollow(t+.2,.2)
stamp(A(22),.3);t=A(22)+D(22)*.45;whoosh(t,.24,.4);bo(t+.2,340,.22)
# ===== scene 3: everything pulls everything
bo(A(23),620);t=A(23)+D(23)*.4;low(t,.6,.2);creak(t+.5,.5,.24);ping(t+.7,.16)
stamp(A(24),.18);t=C(24,4);whoosh(t,.24,.8);bo(t+.5,300,.24)
whoosh(A(25)+.1,.26,.5);put(boing(.5,190),A(25)+.6,.28);t=C(25,2);bo(t,700,.26);ping(t+.4,.18)
ping(A(26),.18);t=C(26,3);rope(t,3,.32,.22);hum(t,1.4,.16,-5)
bo(A(27),360,.26);t=A(27)+D(27)*.4;fanf(t,.28);boom(t,.24)
rumble(A(28),.4,.2);t=C(28,2);[put(clack(1.5),t+i*.16,.18,.3) for i in range(5)];bo(t+.5,320,.2)
windfx(A(29),.8,.14);t=A(29)-.1;low(C(29,2)-.55,.3,.24);put(thump(200,90,.12,18),C(29,2)-.22,.4);t=C(29,2);bo(t,560,.2);hum(t+.1,1.8,.24,3);stars(t+.2,6,1.0,.07)
bo(A(30),480);t=A(30)+D(30)*.35;rush(t,1.0,.24);ping(t+.9,.2)
hum(A(31),1.2,.13,7);t=C(31,5);breath(t,.5,.18);bo(t+.5,340,.18)
stamp(A(32)+.05,.26);t=C(32,5);boom(t,.3);[put(bell(f,1.0,4),t+.2+i*.18,.2,-.5+.33*i) for i,f in enumerate((523.3,659.3,784,1046.5))]
# ===== scene 4: the mountain
steps(A(33),9,.16,.22);windfx(A(33),1.2,.2);t=C(33,3);rumble(t,.6,.24)
rumble(A(34),.8,.4);bo(A(34)+.35,240,.26)
rope(A(35),2,.24,.18);t=A(35)+D(35)*.42;low(t,1.2,.24);creak(t+.1,.9,.22)
rumble(A(36),.3,.22);t=C(36,3);chime(t,(784,987.8,1174.7,1568),.2);[breath(t+.3+i*.28,.24,.14) for i in range(3)]
tape(A(37),.9,.2);bo(A(37)+.6,320,.2);t=C(37,4);low(t+.1,1.0,.3);sad(t+.6,.16)
warm(A(38),1.4,.22);t=C(38,3);hush(t,.4,.14);put(bell(659.3,1.0,4),t,.16)
# ===== scene 5: the boxes of a friend
ping(A(39),.2);t=C(39,3);warm(t,1.2,.26);[bo(t+.1+i*.14,520+80*i,.12) for i in range(3)]
[put(clack(.45),A(40)+.1+i*.36,.38) for i in range(4)];t=C(40,2);put(bell(293.7,1.8,2),t,.24);dark(t,1.8,.22);windfx(t+.3,1.2,.12)
door(A(41)+.25,.4);door(A(41)+.45,.34);door(A(41)+.6,.3);t=A(41)+D(41)*.5;creak(t,.7,.26)
bo(A(42),520);t=A(42)+D(42)*.4;chime(t,(659.3,784,987.8),.18);bo(t+.3,680,.2)
door(A(43)-.02,.44);[put(clack(1.2),A(43)+.1+i*.06,.2,-.6+.15*i) for i in range(8)];lead(A(43)+.3,.4);t=C(43,5);lead(t,.4,.4);bo(t+.2,220,.22)
hollow(A(44),.16);t=C(44,1);rumble(t,.4,.18);bo(t+.4,460,.16)
low(A(45)-.05,.3,.26);boom(A(45)+.2,.5);put(boing(.6,130),A(45)+.26,.3);t=C(45,5);[put(clack(1.6),t+i*.18,.26,(-1)**i*.4) for i in range(4)];sad(t+.5,.14)
[(put(clack(.5+.1*i),A(46)+.1+i*(D(46)-.7)/4,.4,-.4+.3*i),ping(A(46)+.25+i*(D(46)-.7)/4,.13)) for i in range(4)]
# ===== scene 6: the balance
twang(A(47)+.1,.18);t=A(47)+.2;put(sweep(max(.5,D(47)*.6),[2000,600],.4,[.3,1,.2]),t,.2);twang(B(47)-.3,.24,5)
twang(A(48),.26,7);t=C(48,2);twist(t,.8,.2);hum(t,1.3,.16,5)
put(clack(.6),A(49)+.2,.34);t=C(49,5);lead(t,.2,-.5);lead(t+.28,.2,.5);ping(t+.4,.14)
rumble(A(50)+.2,max(.8,D(50)*.7),.3);creak(A(50)+.4,.8,.18);lead(B(50)-.2,.24)
lead(A(51),.32,-.4);t=C(51,2);bo(t,260,.18);ping(C(51,4),.2);hum(t,1.2,.14,-7)
suspect(A(52));t=A(52)+D(52)*.55;creak(t,.9,.22);chime(t+.3,(523.3,659.3,784),.18)
bo(A(53),620);ping(A(53)+.4,.14)
dark(A(54),1.0,.18);t=A(54)+D(54)*.35;low(t,D(54)*.36,.14);put(bell(2349.3,.9,6),A(54)+D(54)*.75,.26);creak(A(54)+D(54)*.78,.5,.12)
rise(A(55),1.0,.26);t=C(55,3);boom(t+.05,.5);rush(t+.1,.9,.3);stars(t+.3,8,1.0,.08)
twang(A(56),.26,7);t=C(56,3);twist(t,1.0,.24);drips(t+.2,3,.8,.14)
# ===== scene 7: who moved the rod?
sting(A(57),.24);t=C(57,4);creak(t,1.1,.28);dark(t,1.4,.28);ping(t+.6,.14)
bo(A(58),560);t=C(58,4);[(stamp(t+.06+i*.16,.24)) for i in range(3)];suspect(t+.6)
rush(A(59),1.0,.26);t=C(59,2);bo(t,340,.24);warm(t,1.0,.2)
breath(A(60),.8,.2);t=A(60)+D(60)*.35;rush(t,1.2,.2);creak(t+.5,.8,.22);twang(t+1.0,.16)
stamp(A(61)+.05,.34);t=C(61,2);crossed(t);bo(t+.3,300,.22)
bo(A(62),480);t=C(62,2);steps(t,9,.11,.24);[ping(t+.1+i*.3,.13,-.3+.3*i) for i in range(4)]
# ===== scene 8: the closed hut
t=A(63)-.1+D(63)*.3;creak(A(63),.5,.24);door(C(63,2)-.35,.5);t=C(63,2);windfx(t,1.2,.18);owl(t+.4,.11)
t=C(64,2);[(put(sweep(.2,[900,2400,900],.9,[.4,1,0]),A(64)+D(64)*(.14+.2*i),.18),door(A(64)+D(64)*(.16+.2*i)+.1,.28)) for i in range(2)];t=C(64,4);put(sweep(.6,[500,1500],.5,[.3,1]),t,.2);put(clack(1.1),t+.62,.34)
bo(A(65),320,.2);[put(clack(2.0),A(65)+.5*i+.2,.1) for i in range(2)];t=C(65,3);warm(t,1.6,.28);chime(t+.2,(523.3,659.3,784,1046.5),.16)
steps(A(66),3,.2,.16);t=A(66)+D(66)*.3;swish(t,.22);owl(t+.7,.12)
rope(A(67),3,.42,.26);creak(A(67)+.3,1.0,.2)
[put(sweep(.6,[300,900,300],.8,[0,1,0]),A(68)+i*.62,.24,(-1)**i*.7) for i in range(max(2,int(D(68)/.62)))];bo(C(68,2),340,.2)
rise(A(69),.6,.2);t=C(69,2);sting(t,.26);[put(bell(2400+120*i,.2,10),t+.3+i*.1,.14,(-1)**i*.6) for i in range(5)]
ping(A(70),.16);whoosh(A(70)+D(70)*.38,.24,.7);lead(A(70)+D(70)*.6,.24);t=C(70,5);big(t+.1,.34);pops(t+.2,6,.08,.18)
twang(A(71),.2,5);t=A(71)+D(71)*.5;whoosh(t,.28,.4);twang(t+.4,.36,-9);lead(t+.4,.28)
twang(A(72),.28,-9);fanf(A(72)+.2,.18);t=C(72,3);sad(t,.22);drips(t+.2,4,1.0,.18)
sad(A(73),.16);drips(A(73)+.2,3,.9,.14);bo(C(73,2),300,.22)
# ===== scene 9: the quiet night (little music, much air)
low(A(74)+.3,1.2,.2);t=C(74,4);owl(t+.2,.14);windfx(t,1.2,.1)
hush(A(75),.5,.16);t=C(75,2);steps(t,2,.12,.2);creak(t+.25,.5,.16);t=C(75,4);bubbles(t,.6,.16);bo(t+.9,760,.16)
bo(A(76),680,.22);[put(chirp(700+60*(i%2),820,.06,12),A(76)+.3+i*.12,.1,(-1)**i*.4) for i in range(7)]
[lead(A(77)+.15+i*.62,.2,(-1)**i*.6) for i in range(max(2,int(D(77)/.62)))];creak(A(77)+.4,1.4,.1)
creak(A(78),1.0,.2);t=C(78,2);hollow(t,.2);dark(t,1.4,.2)
twist(A(79),1.1,.24);t=C(79,2);twist(t,.9,.26);twist(t+.95,.8,.28);rise(A(79)+.3,1.4,.18)
[put(clack(1.9),C(80,2)+i*.24,.3) for i in range(4)];t=C(80,5);big(t,.3);ping(t+.4,.2)
bo(A(81),440);t=C(81,3);put(sweep(.12,[1400,700],.6,[1,.4,0]),t+D(81)*.2,.26);put(clack(1.3),t+D(81)*.2+.1,.2);bo(t+.7,420,.14)
warm(A(82),1.6,.28);whisper(A(82)+.4,1.0,.12);t=C(82,4);whisper(t,1.4,.15);put(bell(784,1.2,3),t+.2,.14);put(bell(1174.7,1.2,3),t+.8,.16,.5)
tick(A(83),max(6,int(D(83)/.25)),.25,.2);creak(A(83)+.2,1.0,.16);t=C(83,4);put(bell(1046.5,.9,4),t+.2,.2)
bo(A(84),600);t=C(84,2);snore(t,1,.2);snore(t+max(.9,D(84)*.3),1,.2)
[put(bell(523.3*2**((0,2,4,7,9,12,14,16,19,21,24,21,19,16,14,12,24)[i]/12),.4,8),A(85)+.15+i*(D(85)*.92-.15)/17,.15,-.6+.07*i) for i in range(17)]
warm(A(86),1.8,.3);ping(A(86)+.3,.14)
# ===== scene 10: two forces
whisper(A(87),1.0,.14);t=A(87)+D(87)*.42;rise(t,.7,.22);boom(t+.7,.26);bo(t+.9,300,.16)
stamp(A(88),.2);[ping(A(88)+.2+i*.26,.15,-.5+i) for i in range(2)];t=C(88,3);twang(t,.16,9);hollow(t+.2,.14)
bo(A(89),300,.16);creak(A(89)+.2,.5,.14);t=A(89)+D(89)*.5;put(bell(2349.3,.8,6),t,.24)
t=A(90)+D(90)*.3;put(bell(1975.5,.4,8),A(90)+.2,.14);rush(t,.7,.3);boom(t+D(90)*.32,.6);rumble(t+D(90)*.32+.1,.9,.34)
fanf(A(91),.26);t=C(91,2);chime(t,(784,987.8,1174.7,1568),.18);[put(clack(1.0+.2*(i%3)),t+.3+i*.07,.12,-.6+.1*i) for i in range(12)]
stamp(A(92),.3);t=C(92,3);sad(t,.18);[lead(t+i*.3,.2) for i in range(3)]
tape(A(93),.5,.2);snap(A(93)+.55,.2);t=C(93,3);tape(t,1.4,.2);dark(t,1.6,.22);put(bell(293.7,1.2,3),t+1.4,.22)
steps(A(94)+.2,7,.18,.18);t=C(94,2);low(t,1.0,.2);bo(t+.7,340,.16)
chime(A(95),(659.3,784,987.8,1318.5),.24);t=C(95,1);whoosh(t,.2,.6);lead(t+.7,.4);put(bell(1568,.6,6),t+1.0,.2)
[put(clack(1.6+.1*(i%3)),A(96)+.1+i*(D(96)*.8)/40,.11,.2) for i in range(40)];paper(A(96)+.2,.26);t=C(96,3);book(t+.4,.3);ping(t+.7,.16)
snore(A(97),1,.14);paper(A(97)+.2,.18);t=C(97,3);bo(t,260,.22)
t=C(98,1);big(t+.05,.44);t=C(98,2);[put(bell(659.3*2**((i%8)/12),.25,10),w(98,3)-.05+i*(L[98]['words'][5][1]-w(98,3)+.15)/24,.13,-.6+.05*i) for i in range(24)];boom(B(98)-.4,.3)
stars(A(99),10,1.4,.09);t=C(99,4);stamp(t,.26);bo(t+.5,280,.22);rumble(t+.2,.5,.2)
# ===== scene 11: the hidden weight
sting(A(100),.26);t=C(100,3);[door(t+.2+i*.42,.26) for i in range(2)];bo(t+.7,240,.2)
rumble(A(101),.4,.24);t=A(101)+D(101)*.5;drips(t,3,.5,.26);creak(t+.1,.5,.18);ping(t+.7,.16)
hollow(A(102),.14);t=A(102)+D(102)*.4;drips(t,6,D(102)*.4,.24);creak(t+.3,.6,.18);t=C(102,6);ping(t+.4,.2)
suspect(A(103)-.02);[put(chirp(900+120*(i%3),1000+120*(i%3),.14,6),A(103)+.5+i*.2,.12,.5) for i in range(5)]
bo(A(104),640,.24);t=C(104,2);[bo(t+i*.2,500-60*i,.13) for i in range(3)];heart(t+.5,1,.8,.2)
dark(A(105),1.6,.28);t=C(105,3);heart(t,2,.6,.36)
bo(A(106),420);t=C(106,2);put(boing(.5,120),t,.3);lead(t+.2,.24)
[put(sweep(.35,[400,1300,400],.7,[0,1,0]),A(107)+i*.9*2*math.pi/7/.9,.2,(-1)**i*.4) for i in range(max(2,int(D(107)/.9)))];[lead(A(107)+.5+i*.9,.18) for i in range(2)];bo(A(107),340,.18)
rise(A(108),.4,.24);boom(A(108)+.3,.5);heart(A(108)+.7,1,.8,.4);t=C(108,4);lead(t,.5);t=C(108,5);fire(t,.7,.28);t=C(108,6);low(t,1.2,.34);heart(t+.6,2,.6,.4)
warm(A(109),1.6,.3);heart(A(109)+.2,2,.8,.4);t=C(109,4);chime(t,(523.3,659.3,784),.2)
[put(clack(.6),A(110)+.1+i*.5,.3) for i in range(3)];stones(A(110)+.3,4,.6,.16);t=C(110,3);whisper(t,1.4,.18);heart(t+.8,2,.7,.3)
fanf(A(111),.2);t=C(111,4);warm(t,1.4,.26);put(clack(2.3),t+.3,.16);put(chirp(1700,2100,.12,9),t+.7,.1,.6)
# ===== scene 12: a small mistake
suspect(A(112)-.02);whoosh(A(112)+.5,.16,.8);t=C(112,3);ping(t,.16)
ping(A(113),.22);t=C(113,3);pen(t+.4,3,.5,.28);bo(t+.9,300,.18)
[bo(A(114)+.1+i*.2,620+70*(i%2),.16) for i in range(4)];steps(A(114)+.2,8,.1,.2);t=A(114)+D(114)*.5;low(t,.5,.22);swish(t+.5,.34);door(t+.6,.24)
warm(A(115),1.4,.24);t=A(115)+D(115)*.3;bo(t,760,.2);ping(t+.2,.16)
tick(A(116),max(8,int(D(116)/.2)),.2,.18);t=C(116,3);[put(bell(1318.5 if i%2==0 else 987.8,.5,6),A(116)+i*D(116)/7,.14,-.6+.2*i) for i in range(7)];chime(t+.4,(523.3,659.3,784,1046.5),.18)
bo(A(117),560);t=A(117)+D(117)*.3;whoosh(t,.28,1.0);paper(t,.24);sad(B(117)-.5,.16)
# ===== scene 13: the drawers
creak(A(118),.9,.28);put(sweep(.8,[300,900],.6,[.3,1,.4]),A(118)+.1,.22);t=C(118,2);chime(t,(659.3,830.6,987.8,1318.5),.24);stars(t+.2,6,.9,.08)
put(sweep(.3,[3000,1200],.9,[1,.5,0]),A(119)+.1,.24);fire(A(119)+.3,.9,.24);t=C(119,3);fire(t,.6,.16);drips(t+.3,6,1.2,.24)
fire(A(120),.7,.2);drip(A(120)+.5,.26,.4);t=C(120,3);[bo(t+i*.14,520+80*(i%3),.14) for i in range(5)]
stamp(A(121),.26);t=C(121,3);[bubbles(t,.7,.2)];put(boing(.4,420),t+D(121)*.12,.26);[ping(t+.6+i*.2,.15,-.6+1.2*i) for i in range(2)]
pen(A(122),6,.7,.2);[lead(A(122)+.3+i*.52,.24) for i in range(max(2,int(D(122)/.52)))];paper(A(122)+.4,.22);t=C(122,3);door(t+.3,.34)
creak(A(123)+.1,.9,.28);windfx(A(123),.8,.14);t=C(123,4);boom(t,.34);zap(t+.1,6,.24)
low(A(124),.6,.16);t=A(124)+D(124)*.35;put(sweep(.8,[400,1800],.7,[.3,1,.3]),t,.24);big(t+.5,.34,(523.3,659.3,784,1046.5))
# ===== scene 14: today
[put(bell(1760,.12,16),A(125)+.1+i*.3,.12,(-1)**i*.4) for i in range(int(D(125)/.3))];twang(C(125,3),.16,7);warm(A(125),1.8,.24)
[(creak(A(126)+i*1.11,.4,.18),bo(A(126)+.5+i*1.11,720,.22),put(clack(.9),A(126)+.55+i*1.11,.26)) for i in range(max(1,int(D(126)/1.11)))]
twang(A(127),.28,5);t=C(127,3);hum(t,1.0,.2,5);fanf(t+.1,.18)
put(pad([130.8,196,261.6,329.6],D(128)+.2,.4,.8),A(128),.3);[put(bell(f,1.2,3),C(128,3)+i*.2,.16,-.6+.4*i) for i,f in enumerate((523.3,587.3,659.3,784))]
warm(A(129),1.8,.36,(130.8,196,261.6,392));t=C(129,3);bo(t,360,.2)
[put(clack(1.8+.1*(i%4)),A(130)+.1+i*(D(130)*.8)/50,.12,.4+.2*(i%2)) for i in range(50)];t=C(130,3);creak(t-.3,.8,.2);boom(B(130)-.5,.3)
chime(A(131),(659.3,784,987.8,1318.5),.22);t=C(131,3);munch(t+.3,4,.28);bo(t+1.0,340,.18)
# ===== scene 15: case closed
fanf(A(132),.24);t=C(132,2);book(t,.26);stamp(t+D(132)*.3,.6);chime(t+D(132)*.3+.1,(523.3,659.3,784,1046.5),.18)
whisper(A(133),1.4,.2);[lead(A(133)+.2+i*.4,.18,(-1)**i*.4) for i in range(2)]
warm(A(134),1.0,.22);t=C(134,2);steps(t,9,.12,.22);creak(t+.3,.6,.2);[lead(t+.2+i*.4,.2,.3) for i in range(3)]
swish(A(135)+D(135)*.3,.26);t=C(135,2);big(t,.3,(659.3,784,987.8,1318.5));[bo(t+i*.24,560+60*i,.18) for i in range(3)]
stamp(A(136),.24);t=C(136,4);hush(t,.4,.12);[bo(t+.3+i*.14,480+70*(i%3),.13,.24) for i in range(6)]
bo(A(137),300,.24);t=A(137)+D(137)*.5;put(boing(.5,160),t,.3);rumble(t+.1,.4,.18)
pops(A(138),9,.14,.2);chime(C(138,3),(523.3,659.3,784),.2)
# ===== scene 16: the heart that beats
dark(A(139),D(139)+.2,.24);t=A(139)+D(139)*.4;rumble(t,.6,.2);heart(t+.5,2,.8,.34)
bo(A(140),420,.18);[heart(A(140)+.3+i*.75,1,.8,.3) for i in range(2)]
rise(A(141),1.0,.18);t=C(141,3);boom(t,.36);heart(t+.4,2,.62,.44)
[paper(A(142)+.35+i*.91,.24,.3) for i in range(max(1,int(D(142)/.91)))];t=C(142,4);[put(clack(.8),t+i*.2,.24,-.5+.4*i) for i in range(4)];ping(t+.7,.16)
bo(A(143),640);t=C(143,2);chime(t,(659.3,830.6,987.8,1318.5),.2);munch(t+.5,3,.2);[put(clack(2.2),A(143)+.2+i*.08,.1) for i in range(8)]
fanf(A(144),.2);t=C(144,3);big(t+.9,.36,(392,493.9,587.3,784));twang(t+1.4,.16,5)
hush(A(145),.4,.12);swish(A(145)+.3,.18);t=C(145,3);warm(t,1.8,.2);owl(t+.2,.12);bo(B(145)-.25,700,.24);ping(B(145)+.05,.14)

# ===== music
SC=[(0,'Midnight_Tale',0,2),(1,'Fluffing_a_Duck',0,0),(3,'Comic_Hero',0,-1),(4,'Quirky_Dog',0,0),(5,'The_Builder',0,1),(6,'Sneaky_Snitch',0,1),(8,'Magic_Escape_Room',0,1),(9,'Scheming_Weasel_faster',0,-1),(10,'Hidden_Agenda',0,2),(11,'Heroic_Age',0,1),
 (12,'Fairytale_Waltz',0,1),(13,'Wallpaper',0,1),(14,'Monkeys_Spinning_Monkeys',0,0),(15,'Sneaky_Adventure',0,1),(17,'Gaslamp_Funworks',0,1),(18,'Pixel_Peeker_Polka_-_faster',0,-1),(19,'Merry_Go',0,0),(20,'Mischief_Maker',0,1),(21,'Floating_Cities',0,2),(22,'Run_Amok',0,-1),
 (23,'Carefree',0,0),(24,'Investigations',0,2),(25,'Hyperfun',0,-1),(26,'Wholesome',0,1),(27,'Fanfare_for_Space',0,1),(28,'Quirky_Dog',16,0),(29,'Frost_Waltz',0,1),(30,'Fluffing_a_Duck',16,0),(31,'Dreamy_Flashback',0,1),(32,'Pamgaea',0,1),
 (33,'The_Builder',16,1),(34,'Comic_Hero',16,-1),(35,'Perspectives',0,2),(36,'Merry_Go',16,0),(37,'Sneaky_Snitch',16,1),(38,'Enchanted_Valley',0,2),
 (39,'Fairytale_Waltz',16,1),(41,'Monkeys_Spinning_Monkeys',16,0),(43,'Run_Amok',16,-1),(44,'Scheming_Weasel_faster',16,-1),(46,'Gaslamp_Funworks',16,1),
 (47,'Spy_Glass',0,2),(48,'Hyperfun',16,-1),(49,'Magic_Escape_Room',16,1),(51,'Carefree',16,0),(52,'Investigations',16,2),(53,'Mischief_Maker',16,1),(54,'Dream_Catcher',0,2),(55,'Pixel_Peeker_Polka_-_faster',16,-1),(56,'Quirky_Dog',32,0),
 (57,'Hidden_Agenda',32,2),(58,'Sneaky_Adventure',16,1),(59,'Scheming_Weasel_faster',32,-1),(60,'Frost_Waltz',16,1),(61,'Comic_Hero',32,-1),(63,'Midnight_Tale',16,2),(65,'Secret_of_Tiki_Island',0,1),(66,'Fluffing_a_Duck',32,0),(67,'The_Builder',32,1),(68,'Merry_Go',32,0),(69,'Sneaky_Snitch',32,1),(71,'Heroic_Age',32,1),(72,'Bittersweet',0,1),(73,'Monkeys_Spinning_Monkeys',32,0),
 (74,'Lightless_Dawn',0,3),(76,'Wallpaper',16,0),(77,'Spy_Glass',16,2),(79,'Run_Amok',32,-1),(80,'Fanfare_for_Space',16,1),(81,'Quirky_Dog',48,0),(82,'Dream_Catcher',16,2),(83,'Gaslamp_Funworks',32,1),(85,'The_Builder',48,1),(86,'Enchanted_Valley',16,2),
 (87,'Carefree',32,0),(88,'Investigations',32,2),(90,'Heroic_Age',48,1),(91,'Hyperfun',32,-1),(92,'Mischief_Maker',32,1),(93,'Perspectives',16,2),(94,'Fluffing_a_Duck',48,0),(95,'Wholesome',16,1),(96,'Pixel_Peeker_Polka_-_faster',32,-1),(97,'Merry_Go',48,0),(98,'Fanfare_for_Space',32,1),(99,'Comic_Hero',48,-1),
 (100,'Hidden_Agenda',48,2),(101,'Secret_of_Tiki_Island',16,1),(103,'Sneaky_Snitch',48,1),(104,'Scheming_Weasel_faster',48,-1),(105,'Lightless_Dawn',32,3),(107,'Monkeys_Spinning_Monkeys',48,0),(108,'Heroic_Age',16,1),(109,'Bittersweet',16,2),(110,'Magic_Escape_Room',32,1),(111,'Pamgaea',16,1),
 (112,'Sneaky_Adventure',32,1),(114,'Run_Amok',48,-1),(115,'Fairytale_Waltz',32,1),(116,'Floating_Cities',16,2),(117,'Quirky_Dog',24,0),
 (118,'Dreamy_Flashback',16,1),(119,'Gaslamp_Funworks',48,1),(120,'Carefree',48,0),(121,'The_Builder',24,1),(122,'Mischief_Maker',48,1),(123,'Midnight_Tale',32,2),(124,'Wholesome',32,1),
 (125,'Frost_Waltz',32,1),(127,'Fluffing_a_Duck',24,0),(128,'Floating_Cities',32,2),(130,'Hyperfun',48,-1),(131,'Merry_Go',24,0),
 (132,'Heroic_Age',24,1),(133,'Sneaky_Snitch',24,1),(134,'Pixel_Peeker_Polka_-_faster',48,-1),(135,'Comic_Hero',24,-1),(136,'Monkeys_Spinning_Monkeys',24,0),
 (139,'Lightless_Dawn',48,3),(140,'Investigations',48,2),(142,'Fairytale_Waltz',48,1),(143,'Quirky_Dog',40,0),(144,'Run_Amok',24,0),(145,'Dream_Catcher',32,2)]
D2={40:2,62:2,75:4,102:3,123:4}
D3={40:('Bittersweet',32,2),62:('Carefree',24,0),75:('Fluffing_a_Duck',40,0),102:('Pamgaea',32,1),123:('Hyperfun',24,-1)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
