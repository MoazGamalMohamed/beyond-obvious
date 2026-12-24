# case 21 (al-Biruni and the mountain that measured the Earth): effects on every move + music scene by scene.   python ep21/sound.py TL.json VOICEDIR   (run inside ep21/)
# The voice of this case: wind on a height, a brass astrolabe that clicks and rings, small stones that roll, camel bells, a pen on paper, and a measuring tape that runs out and snaps back.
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

# ===== scene 1: one man measured the whole Earth
windfx(.05,1.4,.16);tape(.1,.7,.2);t=C(0,2);boom(t,.4);warm(t,1.2,.3)
rope(A(1),2,.24,.2);t=C(1,1);[put(sweep(.3,[400,1100,400],.7,[0,1,0]),t+i*.34,.18,(-1)**i*.5) for i in range(3)]
low(A(2)+.1,.6,.22);t=C(2,2);whoosh(t,.24,.6);ping(t+.4,.18)
bo(A(3),460);suspect(C(3,1)-.05)
steps(A(4),4,.2,.24);t=C(4,4);windfx(t,1.0,.24);stamp(t+.1,.34)
rumble(A(5),.7,.34);t=C(5,3);stones(t,7,.9,.24);bo(t+.2,300,.2)
hollow(A(6),.2);bo(C(6,2),620)
dark(A(7),1.4,.26);t=C(7,3);chime(t,(392,466.2,587.3,784),.2);rise(t+.2,.7,.16)
windfx(A(8),.9,.2);t=C(8,3);brass(t,.28);warm(t,.9,.22)
steps(A(9),6,.12,.26);t=C(9,2);whoosh(t,.3,.5);bo(t+.4,700,.16)
dark(A(10),1.2,.24);t=C(10,4);crossed(t+.1);ping(t+.4,.16)
stamp(A(11)+.1,.34);t=C(11,3);big(t+.12,.4,(392,493.9,587.3,784));tape(t+.6,.7,.2);snap(t+1.35,.26);brass(t+1.7,.3)
# ===== scene 2: a boy who asks about everything
windfx(A(12),1.3,.16);stars(A(12)+.2,6,1.2,.07);t=C(12,4);camelb(t,4,.3,.15);warm(t,1.2,.24)
steps(A(13),4,.18,.2);t=C(13,3);[ping(t+i*.26,.15,-.4+.4*i) for i in range(3)]
fanf(A(14),.24);t=C(14,4);bo(t,560,.24);ping(t+.2,.2)
bo(A(15),440);put(chirp(500,300,.2,5),C(15,2),.2)
count(A(16),min(1.0,D(16)*.6),.16);t=C(16,2);[ping(t+i*.17,.15,-.6+.4*i) for i in range(4)]
stars(A(17),5,.9,.07);t=C(17,3);pen(t,5,.7,.2);t=C(17,6);chime(t,(523.3,659.3,784),.2);dial(t+.3,5,.08,.18)
steps(A(18),6,.16,.24);t=C(18,2);[put(clack(.8+.3*(i%3)),t+i*.13,.26,-.5+.25*i) for i in range(5)];bo(t+.5,380,.2)
dark(A(19),D(19)*.5,.24);t=C(19,4);hollow(t,.2,-2);stars(t+.3,4,.8,.06)
hollow(A(20),.22);t=C(20,3);tick(t,5,.24,.22);tick(t+.12,5,.24,.14)
rise(A(21),.8,.2);t=C(21,5);tape(t,.9,.2);ping(t+.95,.2)
[put(bell(880+110*(i%2),.16,9),A(22)+.1+i*.09,.14) for i in range(8)];t=C(22,4);paper(t,.26);bo(t+.3,640,.18)
suspect(A(23)-.02);t=C(23,3);dial(t,4,.08,.18)
chime(A(24),(784,987.8),.24);ping(A(24)+.3,.18,.4);t=C(24,2);dark(t,1.2,.28);bo(t+.3,340,.2)
stars(A(25),5,.8,.08);put(chirp(420,640,.2,5),C(25,2),.2)
drip(A(26)+.3,.3);bubbles(A(26)+.4,.8,.22);t=C(26,5);drips(t,5,1.1,.24)
put(clack(.8),A(27)+.2,.3,-.3);put(clack(.8),A(27)+.5,.3,.3);t=C(27,2);drips(t,8,1.0,.24);rise(t,.7,.14)
stamp(A(28)+.05,.4);t=C(28,2);[put(bell(2093+180*i,.4,9),t+.1+i*.05,.13,-.4+.2*i) for i in range(5)];sad(t+.4,.16)
stones(A(29),3,.4,.24);warm(A(29)+.4,1.3,.24)
boom(A(30),.3);t=C(30,4);rise(t,.6,.2);big(t+.3,.3,(440,554.4,659.3,880))
bo(A(31),420);t=C(31,3);rumble(t,.8,.32);put(chirp(300,180,.4,3),t+.1,.18)
# ===== scene 3: the long way through the desert
windfx(A(32),1.5,.22);camelb(A(32)+.2,5,.3,.16);pads(A(32),7,.22,.18)
pads(A(33),5,.2,.2);whoosh(A(33)+.1,.2,.5);t=C(33,4);pads(t,5,.2,.2);whoosh(t,.2,.5)
creak(A(34),.4,.24);t=C(34,2);[book(t+.1+i*.22,.24) for i in range(4)]
pads(A(35),6,.2,.18);t=C(35,5);ping(t,.26);chime(t+.1,(523.3,784),.16)
bo(A(36),640);t=C(36,2);[put(sweep(.2,[600,1400,600],.7,[0,1,0]),t+i*.24,.16,(-1)**i*.5) for i in range(2)]
snort=lambda t,g=.16:(put(sweep(.3,[300,800,260],1.1,[0,1,.2]),t,g),put(sweep(.2,[260,500],1,[0,.7,0]),t+.34,g*.6))
snort(A(37),.15);t=C(37,2);[put(clack(1.4),t+i*.1,.2,-.4+.1*i) for i in range(7)];bo(t+.7,300,.2)
tape(A(38),.8,.22);t=C(38,3);count(t,1.0,.18);big(t+1.05,.3,(523.3,659.3,784,1046.5))
ping(A(39),.2);t=C(39,2);[put(bell(1760+90*i,.3,8),t+.1+i*.12,.13) for i in range(4)];camelb(t+.7,2,.3,.16);tick(t+1.3,4,.2,.18)
steps(A(40),4,.2,.22);t=C(40,4);windfx(t,1.0,.2);sad(t+.1,.2)
stamp(A(41)+.1,.34);warm(A(41)+.3,1.3,.28)
bo(A(42),520);camelb(A(42)+.3,3,.2,.18);snort(B(42)-.2,.12)
# ===== scene 4: the horizon runs away
windfx(A(43),1.2,.2);steps(A(43),6,.2,.2);t=C(43,4);stamp(t,.24);warm(t,1.0,.22)
rumble(A(44),.6,.3);windfx(A(44),.8,.2);t=C(44,2);low(t,.8,.18);ping(t+.6,.16)
bo(A(45),330);rumble(A(45)+.1,.5,.24);chime(C(45,3),(659.3,830.6,987.8),.22)
bo(A(46),600);[ping(C(46,2)+i*.3,.13,-.3+.6*i) for i in range(2)]
steps(A(47),5,.16,.28);stones(A(47)+.2,4,.7,.16);t=C(47,3);windfx(t,1.0,.24);brass(t+.2,.26)
whoosh(A(48),.26,.4);t=C(48,3);steps(t,5,.12,.24);bo(t+.5,680,.18)
steps(A(49),7,.13,.24);t=C(49,2);whoosh(t,.28,.6);bo(t+.3,420,.2)
hollow(A(50),.2);t=C(50,3);windfx(t,1.2,.22);low(t+.2,1.0,.24);warm(t,1.4,.2)
stamp(A(51),.3);t=C(51,4);bo(t,460,.28);bo(t+.4,520,.2)
dark(A(52),1.0,.2);rise(A(52)+.3,.9,.2);t=C(52,5);chime(t,(523.3,659.3,784,1046.5),.24)
# ===== scene 5: two angles
suspect(A(53));t=C(53,3);tape(t,.7,.22);snap(t+.75,.24)
rope(A(54),2,.2,.2);t=C(54,1);[put(thump(180-10*i,90,.1,18),t+i*.14,.24) for i in range(6)];creak(t+.2,.6,.2)
[put(chirp(700+90*(i%3),900,.08,9),A(55)+.1+i*.13,.14) for i in range(6)];t=C(55,3);rumble(t,.3,.4);stones(t+.2,10,1.2,.3)
whoosh(A(56),.24,.4);bo(A(56)+.3,340,.18);t=C(56,4);triad(t,.22);ping(t+.6,.2)
stamp(A(57),.24);brass(A(57)+.4,.24);t=C(57,6);pen(t,5,.6,.24);ping(t+.7,.2)
steps(A(58),7,.17,.26);t=C(58,4);brass(t,.26,.2,3)
steps(A(59),4,.17,.2);t=C(59,2);low(t,1.0,.2);triad(t+.3,.18,5)
chime(A(60),(784,1046.5),.2);t=C(60,2);low(t,.9,.18);sad(t+.4,.16)
triad(A(61),.2);t=C(61,1);tape(t,.7,.2);t=C(61,3);bo(t,520,.24);pops(t+.2,4,.1,.18)
bo(A(62),620);put(chirp(420,700,.2,5),B(62)-.1,.18)
triad(A(63),.24,-5);t=C(63,1);stamp(t+.1,.24);warm(t,1.0,.24)
tape(A(64),1.0,.24);t=C(64,4);boom(t,.34);fanf(t+.2,.2)
rumble(A(65),.5,.28);fanf(A(65)+.3,.22);t=C(65,4);bo(t,300,.24);stones(t+.2,4,.5,.18)
# ===== scene 6: the horizon goes down
steps(A(66),8,.15,.26);rise(A(66),.9,.18);stones(A(66)+.5,3,.5,.14)
for k in (0,2,3): t=C(67,k);bo(t,520+60*k,.22);steps(t+.1,3,.12,.18)
rumble(A(68),.4,.26);t=C(68,3);[put(sweep(.4,[500,1300,500],.6,[0,1,0]),t+i*.36,.18,(-1)**i*.6) for i in range(3)]
windfx(A(69),1.3,.22);t=C(69,1);warm(t,1.6,.32);chime(t+.3,(523.3,659.3,784,1046.5),.18)
brass(A(70),.3);t=C(70,2);dial(t,8,.09,.22)
low(A(71),.8,.16);t=C(71,4);ping(t,.2);put(pad([392,493.9],1.1,.1,.5),t,.24)
low(A(72),1.0,.3);bo(A(72)+.6,320,.2);t=C(72,2);ping(t+.1,.16)
steps(A(73),4,.15,.24);t=C(73,2);low(t,1.0,.28);windfx(t,.9,.18)
dial(A(74),4,.09,.2);t=C(74,3);hollow(t,.24,3);warm(t,1.2,.2)
bo(A(75),760);put(bell(2093,.5,8),C(75,1),.18);put(chirp(420,640,.2,5),B(75)-.1,.16)
ping(A(76),.18);t=C(76,3);boom(t,.36);rise(t+.2,.7,.18)
# ===== scene 7: orange, watermelon, Earth
stars(A(77),4,.6,.08);t=C(77,4);bo(t,520,.28);drip(t+.3,.22)
bo(A(78),600);t=C(78,2);put(sweep(.6,[1400,400],.6,[.3,1,0]),t,.3);bo(t+.5,340,.24)
low(A(79),1.1,.34);t=C(79,2);ping(t+.4,.2)
bo(A(80),300,.3);t=C(80,2);low(t,.8,.26);ping(t+.6,.18)
rumble(A(81),.9,.3);t=C(81,3);low(t,.4,.16);ping(t+.5,.14)
[bo(A(82)+.2+i*.45,620-90*i,.2) for i in range(4)];t=C(82,4);chime(t,(523.3,659.3,784,1046.5),.22)
put(clack(.7),A(83)+.45,.44);big(A(83)+.48,.44);t=C(83,4);fanf(t,.2)
bo(A(84),420);t=C(84,3);chime(t,(659.3,784,987.8),.2)
triad(A(85),.24,-7);boom(A(85),.24);t=C(85,3);brass(t,.26)
rush(A(86),1.0,.26);dark(A(86)+.2,1.4,.26);t=C(86,3);stamp(t+.2,.3);ping(t+.4,.2)
hollow(A(87),.2,-4);t=C(87,2);bo(t,580)
pen(A(88),7,.8,.2);t=C(88,2);[put(bell(1568+200*i,.4,8),t+i*.12,.16) for i in range(3)];steps(t+.4,3,.16,.22,1.1)
# ===== scene 8: the answer
pen(A(89),5,.5,.26);[pen(C(89,k),4,.4,.26) for k in (1,2)];t=C(89,3);big(t+.1,.44);warm(t,1.4,.28)
drum(A(90),8,.15,.26);tape(A(90)+.2,1.3,.22);t=C(90,6);boom(t,.4);fanf(t+.15,.24)
stars(A(91),4,.7,.08);t=C(91,3);tape(t,.7,.2);ping(t+.8,.24);ping(t+1.0,.2,.4)
bo(A(92),440);t=C(92,3);chime(t,(523.3,659.3,784),.2)
snort(A(93),.15);t=C(93,4);sad(t,.2);camelb(t+.3,2,.3,.12)
rumble(A(94),.5,.26);t=C(94,4);[put(clack(.9+.1*(i%3)),t+i*.11,.24,-.4+.1*(i%8)) for i in range(9)];crowd(t,1.0,.16)
fanf(A(95),.26);t=C(95,3);chime(t,(784,987.8,1174.7),.2);bo(t+.3,640,.2)
put(sweep(.25,[2400,500],.6,[1,.6,0]),A(96),.3);stamp(A(96)+.1,.34);t=C(96,3);dark(t,1.4,.32);suspect(t)
# ===== scene 9: someone lifted the horizon
rumble(A(97),.9,.24);[put(thump(120,70,.08,20),A(97)+i*.12,.16) for i in range(9)];t=C(97,6);servo(t,.7,.16);ping(t+.7,.22)
servo(A(98),.6,.14);t=C(98,2);low(t,.9,.3);bo(t+.7,300,.22)
rumble(A(99),.6,.4);t=C(99,2);boom(t,.34);t=C(99,4);creak(t,.5,.22);rise(t,.6,.16)
servo(A(100),.5,.14);t=C(100,2);rise(t,1.0,.28);ping(t+.9,.18)
suspect(A(101)-.02);bo(A(101)+.4,500,.2)
warm(A(102),1.3,.26);t=C(102,5);[put(clack(.7+.1*i),t+.05+i*.09,.26,-.5+.2*i) for i in range(6)];brass(t+.6,.22)
dark(A(103),1.4,.3);rise(A(103)+.2,.9,.2);t=C(103,4);breath(t,.9,.22);hollow(t+.3,.18,5)
rush(A(104),.9,.32);bo(A(104)+.4,560,.2);chime(C(104,2),(659.3,784,987.8),.18)
bo(A(105),380);t=C(105,3);stamp(t,.26);breath(t+.3,.7,.18)
breath(A(106),.8,.26);bo(A(106)+.4,300,.28);t=C(106,5);rise(t,.8,.28);ping(t+.8,.24)
warm(A(107),.9,.24);t=C(107,1);rise(t,.5,.22);bo(t+.5,520,.24);breath(t,.7,.16)
drip(A(108)+.4,.32);bubbles(A(108)+.4,.7,.24);t=C(108,5);put(clack(1.3),t,.34);t=C(108,7);whoosh(t,.24,.3);ping(t+.3,.26)
sad(A(109),.18);t=C(109,5);bo(t,820,.18);dial(t+.2,3,.08,.14)
# ===== scene 10: two mistakes shake hands
splat(A(110)+.1,.32,-.4);splat(A(110)+.35,.32,.4);t=C(110,3);rope(t,5,.24,.24)
rise(A(111),1.0,.26);rumble(A(111)+.3,.7,.24);t=C(111,3);put(sweep(.9,[200,700],.6,[.2,1]),t,.26)
creak(A(112),.6,.26);t=C(112,3);low(t,.8,.28);put(chirp(700,1200,.5,3),t+.1,.14)
drum(A(113),10,.13,.28);rope(A(113)+.1,3,.26,.2);t=C(113,5);bo(t,620,.22)
splat(A(114)+.1,.3,-.4);bo(A(114)+.3,320,.22);t=C(114,3);whoosh(t,.26,.25);stamp(t+.26,.46);big(t+.3,.34)
fanf(A(115),.2);pops(A(115)+.1,8,.08,.16);t=C(115,3);chime(t,(523.3,659.3,784,1046.5),.24)
[put(clack(.8+.2*(i%2)),A(116)+.1+i*.2,.32,-.4+.13*i) for i in range(6)];t=C(116,4);triad(t,.22);t=C(116,7);big(t+.1,.36)
bo(A(117),420,.16);t=C(117,4);windfx(t,1.2,.2);warm(t,1.6,.34)
# ===== scene 11: triangles today, and the beach
stars(A(118),6,1.0,.09);[put(bell(1568,.1,12),A(118)+.4+i*.28,.14,-.5+.5*i) for i in range(3)];warp(C(118,3),.5,.12)
drum(A(119),7,.16,.26);triad(A(119),.18);t=C(119,4);[put(bell(1318.5,.12,10),t+i*.14,.14) for i in range(4)]
waves(A(120),1.4,.2);[bo(A(120)+.2+i*.4,620,.12) for i in range(3)]
waves(A(121),1.6,.26);t=C(121,2);pads(t,3,.2,.24);waves(t+.6,1.3,.2)
waves(A(122),1.2,.16);t=C(122,4);tape(t,.9,.24);put(bell(740,.7,4),t+.95,.24)
bo(A(123),560);t=C(123,3);steps(t,7,.1,.22);put(sweep(.5,[1200,500,2400],.8,[0,1,0]),t+.8,.22);bubbles(t+.9,.5,.24)
rise(A(124),.4,.22);stamp(A(124)+.4,.28);t=C(124,2);tape(t,.8,.24);put(bell(740,.7,4),t+.85,.2)
fanf(A(125),.24);t=C(125,2);chime(t,(659.3,784,987.8),.2);bo(t+.3,520,.18)
waves(A(126),1.6,.24);put(bell(392,1.0,3),A(126)+.3,.22);t=C(126,3);low(t,1.2,.26)
bo(A(127),400);t=C(127,2);put(bell(392,.8,3),t,.2);waves(t,1.0,.16)
# ===== scene 12: case closed
put(sweep(.2,[3000,700],.7,[0,1,.3]),A(128),.3);stamp(A(128)+.22,.6);t=C(128,2);chime(t,(523.3,659.3,784),.2);t=C(128,4);rumble(t,.5,.24);warm(t,1.0,.24)
rumble(A(129),.4,.2);[put(sweep(.16,[1500,2600],.6,[0,1,0]),A(129)+.1+i*.3,.16) for i in range(4)];chime(C(129,1),(784,987.8,1174.7),.16)
[book(A(130)+.1+i*.13,.2) for i in range(min(16,int(D(130)/.13)))];rise(A(130)+.3,1.2,.14)
paper(A(131),.3);t=C(131,3);sad(t,.18);bo(t+.5,360,.16)
stars(A(132),7,1.4,.09);t=C(132,5);stamp(t,.3);big(t+.05,.34,(440,554.4,659.3,880))
windfx(A(133),1.0,.16);t=C(133,2);[ping(t+i*.2,.17,-.3+.3*i) for i in range(3)]
bo(A(134),620);t=C(134,2);fanf(t,.24);pops(t+.1,5,.1,.18)
# ===== scene 13: the question, the next case
tape(A(135),.5,.2);t=C(135,2);warm(t,1.6,.3);ping(t+.4,.2)
chime(A(136),(784,987.8,1174.7),.2);t=C(136,2);[bo(t+i*.22,480+60*i,.16) for i in range(4)]
pops(A(137),8,.14,.2);chime(C(137,3),(523.3,659.3,784),.2)
tape(A(138),.6,.2);snap(A(138)+.65,.22);t=C(138,3);low(t,.35,.26);boom(t+.4,.5);[put(bell(1400-120*i,.3,8),t+.5+i*.07,.13) for i in range(5)]
hollow(A(139),.2,-3);t=C(139,2);creak(t,.4,.2);bo(t+.4,700,.16)
dark(A(140),1.6,.34);windfx(A(140)+.2,1.4,.2);t=C(140,3);creak(t,.7,.26);put(bell(880,.8,4),t+.8,.18)
sting(A(141),.26);bo(A(141)+.4,520,.2);t=C(141,3);whoosh(t,.26,.5);stamp(t+.3,.24)
crossed(C(142,2)+.1);t=C(142,3);big(t+.1,.36);ping(t+.4,.22)
windfx(A(143),1.4,.14);snore(C(143,2),3,.18);chime(C(143,3)+.4,(784,659.3,523.3,392),.2)

# ===== music
SC=[(0,'Hyperfun',0,-1),(3,'Fluffing_a_Duck',0,0),(4,'Heroic_Age',0,1),(5,'Quirky_Dog',0,0),(7,'Hidden_Agenda',0,2),(9,'Scheming_Weasel_faster',0,-1),(10,'Comic_Hero',0,-1),
 (12,'Desert_City',0,2),(13,'Merry_Go',0,0),(15,'Monkeys_Spinning_Monkeys',0,0),(17,'Magic_Escape_Room',0,1),(18,'Pixel_Peeker_Polka_-_faster',0,-1),(19,'Midnight_Tale',0,2),(21,'Floating_Cities',0,2),(22,'Carefree',0,0),
 (23,'Investigations',0,2),(25,'Mischief_Maker',0,1),(26,'Sneaky_Snitch',0,1),(28,'Run_Amok',0,-1),(29,'Heroic_Age',32,1),(31,'Fluffing_a_Duck',16,0),
 (32,'Ibn_Al-Noor',0,1),(34,'Gaslamp_Funworks',0,1),(35,'Desert_City',32,2),(36,'Quirky_Dog',16,0),(38,'The_Builder',0,1),(40,'Bittersweet',0,2),(41,'Comic_Hero',16,-1),(42,'Carefree',16,0),
 (43,'Secret_of_Tiki_Island',0,1),(45,'Fairytale_Waltz',0,1),(46,'Sneaky_Adventure',0,1),(48,'Pixel_Peeker_Polka_-_faster',16,-1),(50,'Enchanted_Valley',0,2),(51,'Merry_Go',16,0),(52,'Hidden_Agenda',32,2),
 (53,'Sneaky_Snitch',16,1),(54,'Mischief_Maker',16,1),(55,'Run_Amok',16,-1),(56,'The_Builder',16,1),(58,'Magic_Escape_Room',16,1),(60,'Wholesome',0,1),(61,'Gaslamp_Funworks',16,1),(64,'Heroic_Age',48,1),(65,'Fluffing_a_Duck',32,0),
 (66,'Scheming_Weasel_faster',16,-1),(68,'Quirky_Dog',32,0),(69,'Dreamy_Flashback',0,1),(70,'Spy_Glass',0,2),(72,'Hidden_Agenda',48,2),(74,'Pamgaea',0,1),(75,'Monkeys_Spinning_Monkeys',16,0),(76,'Fanfare_for_Space',0,1),
 (77,'Carefree',32,0),(78,'Hyperfun',16,-1),(79,'Sneaky_Adventure',16,1),(82,'The_Builder',32,1),(83,'Comic_Hero',32,-1),(84,'Fairytale_Waltz',16,1),(85,'Floating_Cities',16,2),(87,'Merry_Go',32,0),
 (89,'Heroic_Age',16,1),(91,'Pamgaea',16,1),(92,'Fluffing_a_Duck',48,0),(93,'Quirky_Dog',48,0),(94,'Gaslamp_Funworks',32,1),(95,'Monkeys_Spinning_Monkeys',32,0),(96,'Lightless_Dawn',0,3),
 (97,'Investigations',16,2),(99,'Run_Amok',32,-1),(100,'Spy_Glass',16,2),(101,'Sneaky_Snitch',32,1),(102,'Ibn_Al-Noor',32,1),(103,'Lightless_Dawn',32,3),(104,'Hyperfun',32,-1),(105,'Mischief_Maker',32,1),(106,'Magic_Escape_Room',32,1),(107,'Carefree',48,0),(108,'Sneaky_Adventure',32,1),(109,'Bittersweet',16,2),
 (110,'Scheming_Weasel_faster',32,-1),(111,'Pixel_Peeker_Polka_-_faster',32,-1),(113,'Run_Amok',48,-1),(114,'Hidden_Agenda',16,2),(115,'Merry_Go',48,0),(116,'The_Builder',48,1),(117,'Dreamy_Flashback',16,1),
 (118,'Fanfare_for_Space',16,1),(119,'Comic_Hero',48,-1),(120,'Secret_of_Tiki_Island',16,1),(121,'Wholesome',16,1),(123,'Monkeys_Spinning_Monkeys',48,0),(124,'Gaslamp_Funworks',48,1),(125,'Fluffing_a_Duck',24,0),(126,'Enchanted_Valley',16,2),(127,'Fairytale_Waltz',32,1),
 (128,'Heroic_Age',24,1),(129,'Quirky_Dog',24,0),(130,'Pamgaea',32,1),(131,'Mischief_Maker',48,1),(132,'Floating_Cities',32,2),(134,'Merry_Go',24,0),
 (135,'Magic_Escape_Room',48,1),(136,'Carefree',24,0),(137,'Hyperfun',48,-1),(138,'Spy_Glass',32,2),(140,'Lightless_Dawn',16,3),(141,'Run_Amok',24,0),(142,'Comic_Hero',24,-1),(143,'Midnight_Tale',16,2)]
D2={27:2,89:3,116:4}
D3={27:('Lightless_Dawn',48,3),89:('Fanfare_for_Space',32,1),116:('Pamgaea',48,1)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
