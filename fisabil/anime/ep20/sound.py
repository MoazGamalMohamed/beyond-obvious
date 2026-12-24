# case 20 (Otto von Guericke's sixteen horses): effects on every move + music scene by scene.   python ep20/sound.py TL.json VOICEDIR   (run inside ep20/)
# The voice of this case: copper, rope, hooves and breath. Soft hooves and creaking ropes, a copper ball that rings, a pump that puffs, air that hisses in, and a small hollow bell for the Nothing.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
C=lambda i,k:wc(i,min(k,len(L[i]['words'])-1))-.05
def D(i): return B(i)-A(i)
def copper(t,g=.3,p=0,k=0): put(bell(523.3*2**(k/12),1.0,4),t,g,p);put(bell(1244.5*2**(k/12),.6,7),t+.005,g*.45,p);put(clack(1.2),t,g*.5,p)
def hooves(t,n,st=.15,g=.26,s=1): [put(clack((.62,.5,.7,.55)[i%4]),t+i*st+(.03 if i%2 else 0),g*(1 if i%2==0 else .7),s*(-.6+1.2*i/max(1,n))) for i in range(n)]
def snort(t,g=.18,p=0): put(sweep(.32,[300,900,260],1.1,[0,1,.2]),t,g,p);put(sweep(.2,[260,520],1,[0,.7,0]),t+.36,g*.6,p)
def creak(t,d=.4,g=.2): put(np.sign(np.sin(2*np.pi*np.cumsum(150*(1+.5*np.sin(np.pi*tt(d)/d)))/S))*np.sin(np.pi*tt(d)/d),t,g*.28)
def rope(t,n=3,st=.26,g=.2): [creak(t+i*st,.24,g*(.8+.2*(i%2))) for i in range(n)]
def pump(t,n=2,st=.5,g=.28): [(put(sweep(.26,[300,1200],.9,[0,1,.1]),t+i*st,g),put(clack(.8),t+i*st+.26,g*.8),put(sweep(.16,[900,400],.8,[0,.7,0]),t+i*st+.3,g*.6)) for i in range(n)]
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
def bellr(t,n=3,st=.22,g=.26): [put(bell(1046.5+30*(i%2),.6,5),t+i*st,g,-.2+.4*(i%2)) for i in range(n)]

# ===== scene 1: sixteen horses, one small ball
hooves(.05,12,.12,.3);rope(C(0,3),4,.24,.24);t=C(0,4);copper(t,.34);creak(t+.3,.5,.26)
hooves(A(1),9,.14,.28);rope(C(1,2),3,.26,.24);snort(B(1)-.1,.16,.4)
bo(A(2),560);t=C(2,2);copper(t,.24);tick(t+.2,3,.22,.2)
copper(A(3)+.1,.3,-.4);copper(C(3,2),.3,.4,5);[put(clack(.9+.3*i),C(3,3)+i*.3,.24) for i in range(3)]
bo(A(4),480);t=C(4,2);put(clack(.6),t,.3);dark(t,1.0,.24)
whoosh(A(5),.26,.6);t=C(5,3);hollow(t,.26);dark(t,1.1,.22)
hollow(A(6),.26,3);bo(A(6)+.5,700,.18)
hooves(A(7),5,.15,.22);t=C(7,3);sad(t);snort(t+.5,.14)
bo(A(8),640);t=C(8,3);[put(sweep(.3,[400,1100,400],.7,[0,1,0]),t+i*.28,.2,(-1)**i*.5) for i in range(3)]
rise(A(9),.8,.22);t=C(9,3);boom(t,.36)
bo(A(10),700);chime(C(10,2),(523.3,659.3,784),.22)
crossed(C(11,3)+.2);ping(A(11)+.2,.2)
stamp(B(11)+.14,.6);big(B(11)+.18,.4,(392,493.9,587.3,784));hooves(B(11)+.7,8,.13,.28);copper(B(11)+1.9,.36);rope(B(11)+2.1,2,.22,.2)
# ===== scene 2: the mayor who plays with a ball
windfx(A(12),1.1,.14);bellr(A(12)+.3,2,.4,.18);t=C(12,3);count(t,.8,.14)
dark(A(13),1.3,.26);sad(A(13)+.4,.16);t=C(13,4);[put(clack(.5+.06*(i%4)),t+i*.14,.3,-.5+.2*i) for i in range(6)];fanf(t+.6,.2)
fanf(A(14)+.1,.3);t=C(14,4);stamp(t,.34);crowd(t,.9,.18)
bo(A(15),620);t=C(15,1);[copper(t+i*.42,.2,-.3+.3*i,3*i) for i in range(2)]
paper(A(16)+.2,.26);stamp(A(16)+.6,.3);t=C(16,4);[put(bell(880-60*i,.6,5),t+i*.1,.12) for i in range(3)];pump(t+.4,3,.42,.26)
steps(A(17),6,.17,.26);t=C(17,3);rise(t,.5,.22);ping(t+.4,.2)
breath(A(18),1.0,.16);t=C(18,4);hollow(t,.26)
bo(A(19),560);t=C(19,2);put(bell(1760,.6,8),t,.24);ping(t+.4,.18)
breath(A(20),1.0,.24);pops(A(20)+.3,5,.1);t=C(20,3);whoosh(t,.24,.4);hollow(t+.5,.2)
paper(A(21)+.1,.26);t=C(21,2);stamp(t+.1,.34);t=C(21,3);windfx(t,1.0,.2);bo(t+.6,300,.2)
sad(A(22)+.1,.24);t=C(22,2);hollow(t,.18,-3)
stamp(A(23)+.1,.36);t=C(23,2);[put(clack(.7+.2*i),t+i*.14,.28) for i in range(3)]
# ===== scene 3: the barrel
bubbles(A(24),1.1,.3);drips(A(24),4,1.0,.2);t=C(24,3);pump(t,3,.42,.28)
bubbles(A(25),.9,.22);drips(A(25)+.3,3,.6,.2);t=C(25,4);hollow(t,.24)
pump(A(26),3,.36,.32);t=C(26,2);creak(t,.5,.26);creak(t+.5,.4,.2)
bo(A(27),420);t=C(27,2);put(chirp(900,1500,1.0,1.2),t,.14);put(chirp(1300,1900,.9,1.4),t+.1,.1);creak(t+.3,.4,.18)
[put(sweep(.35,[900,2400,900],.6,[0,1,0]),A(28)+.1+i*.32,.22,-.6+.4*i) for i in range(4)];pops(A(28)+.3,6,.14,.18)
breath(A(29),.9,.3);t=C(29,2);chime(t,(392,493.9,587.3),.24);pops(t+.2,4)
bo(A(30),640);t=C(30,3);[put(sweep(.2,[600,1400,600],.7,[0,1,0]),t+i*.26,.18,(-1)**i*.6) for i in range(3)]
crossed(A(31)+.1);creak(A(31)+.3,.4,.24);t=C(31,3);copper(t,.36);copper(t+.3,.24,.3,4)
rise(A(32),.7,.2);copper(A(32)+.4,.34);t=C(32,3);tick(t,3,.2,.2);ping(t+.5,.22)
hollow(A(33),.3,3);t=C(33,2);put(clack(.42),t+.2,.3);warm(t,1.0,.24)
pump(A(34),max(2,int(D(34)/.48)),.48,.32);breath(C(34,3),.6,.2)
creak(A(35),.5,.28);creak(A(35)+.55,.4,.24);t=C(35,3);bo(t,360,.28)
pump(A(36),2,.5,.28);dark(A(36),D(36)*.7,.26);t=C(36,5);boom(t+.2,.56)
# ===== the crushed ball: who hit it?
sting(A(37)+.03,.3);t=C(37,3);paper(t,.36);creak(t+.1,.3,.26)
paper(A(38),.34);paper(A(38)+.5,.3);t=C(38,3);creak(t,.4,.24);bo(t+.4,420,.18)
hooves(A(39),4,.16,.24);t=C(39,3);snort(t,.16);put(clack(.5),t+.3,.26)
crossed(A(40)+.15);crossed(C(40,2)+.1);t=C(40,4);crossed(t+.1);tick(t+.4,3,.18,.18)
sting(A(41)+.03,.24);t=C(41,3);rise(t,.4,.2);suspect(t+.4)
hollow(A(42),.22);t=C(42,3);bo(t,560,.2);pops(t+.2,4,.12,.16)
dark(A(43),1.3,.28);tick(A(43)+.2,4,.28,.2);t=C(43,6);whoosh(t,.3,.5);big(t+.4,.36)
bo(A(44),600);t=C(44,3);[put(pop(480+90*i),t+i*(B(44)-t)/3,.28,-.4+.4*i) for i in range(3)]
sting(A(45)+.03,.3);t=C(45,1);breath(t,.6,.24);put(clack(.5),t+.6,.36);ping(t+.7,.22)
# ===== scene 5: weighing the air
bo(A(46),520);t=C(46,3);tick(t,3,.2,.18);hollow(t+.2,.18)
hollow(A(47),.26,5);bo(A(47)+.3,760,.2)
copper(A(48)+.1,.24);put(clack(.5),A(48)+.3,.34);t=C(48,4);pump(t,2,.4,.26);t=C(48,6);put(clack(.5),t,.34);ping(t+.2,.18)
rise(A(49),.7,.28);t=C(49,2);chime(t,(523.3,659.3,784,1046.5),.32)
sting(A(50)+.03,.26);t=C(50,2);bo(t,420,.24);bo(t+.35,520,.2)
breath(A(51),.8,.26);t=C(51,2);stamp(t,.44);put(thump(80,40,.5,6),t,.4)
windfx(A(52),1.0,.16);t=C(52,2);put(clack(.42),t,.36);creak(t+.1,.4,.24);t=C(52,3);pops(t,4,.12)
bo(A(53),460);t=C(53,2);snore(t,1,.16)
chime(A(54),(392,493.9,587.3),.24);t=C(54,2);snore(t,1,.24)
bubbles(A(55),1.2,.28);warm(A(55),1.6,.26);t=C(55,4);big(t,.4);bubbles(t,.9,.26)
[put(chirp(1700+150*(i%3),2100,.08,8),A(56)+i*.16,.12,-.5+.25*i) for i in range(4)];t=C(56,2);bubbles(t,.8,.28);bo(t+.3,640,.2)
[(put(thump(110+14*i,60,.2,12),C(57,3)+i*.3,.32),breath(C(57,3)+i*.3,.3,.16)) for i in range(4)];breath(A(57),.8,.22)
ping(A(58)+.1,.2);t=C(58,3);put(clack(.42),t,.36);stamp(t+.2,.34);creak(t+.4,.3,.2)
sting(A(59)+.03,.24);t=C(59,3);bo(t,440,.24);tick(t+.2,3,.2,.16)
stamp(A(60)+.2,.34);t=C(60,2);stamp(t,.34);stamp(t+.32,.34)
bo(A(61),380,.28,.4);t=C(61,2);splat(t+.2,.3)
breath(A(62),.9,.26);t=C(62,4);whoosh(t,.28,.5);[put(sweep(.2,[500,1500],.7,[0,1,0]),t+.2+i*.2,.2,(-1)**i*.6) for i in range(3)]
[put(thump(120,70,.14,16),A(63)+.1+i*.2,.28,(-1)**i*.5) for i in range(5)];creak(C(63,2),.5,.24);t=C(63,5);bo(t,360,.2);hollow(t+.2,.14)
copper(A(64)+.1,.24);hollow(A(64)+.4,.22);t=C(64,4);dark(t,1.0,.26);breath(t+.1,.9,.24)
sting(A(65)+.03,.36);t=C(65,2);boom(t,.36);chime(t+.1,(392,523.3,659.3,784),.28)
# ===== scene 7: the show
crossed(A(66)+.2);t=C(66,3);fanf(t,.28);drum(t,6,.14,.26)
bo(A(67),620);hooves(C(67,1),5,.14,.24);t=C(67,3);ping(t,.24)
copper(A(68)+.1,.32,-.5);copper(A(68)+.4,.32,.5,5);t=C(68,3);bubbles(t,.8,.22);put(clack(.5),t,.3)
creak(A(69),.5,.2);t=C(69,3);put(sweep(.6,[300,700,300],.8,[0,1,0]),t,.2);drip(t+.3,.24)
bo(A(70),560);t=C(70,2);copper(t,.28,-.4);copper(t+.12,.26,.4,5);bo(t+.2,700,.18)
tick(A(71),3,.2,.16);t=C(71,3);pump(t,2,.36,.28)
breath(A(72),.8,.28);sad(A(72)+.2,.16);t=C(72,2);put(clack(.42),t+.2,.34);bo(t+.4,300,.18)
pump(A(73),3,.36,.3);t=C(73,3);creak(t,.3,.24);put(clack(1.2),t+.35,.4)
hollow(A(74),.28,3);t=C(74,4);[put(clack(.6),t+i*.16,.28) for i in range(3)]
creak(A(75),.4,.24);rope(C(75,3),3,.25,.24);t=C(75,3);bo(t+.3,280,.28)
fanf(A(76),.3);t=C(76,2);hooves(t,10,.1,.3);drum(t,6,.13,.28)
crowd(A(77),D(77),.3);steps(A(77),7,.14,.2);t=C(77,2);fanf(t,.2)
hooves(A(78),8,.11,.28,-1);t=C(78,3);hooves(t,8,.11,.28,1);[put(pop(420+40*i),A(78)+.1+i*.1,.16,-.6) for i in range(8)]
# ===== scene 8: pull!
hooves(A(79),4,.18,.26);snort(A(79)+.3,.16);t=C(79,3);rope(t,2,.3,.24);bo(t+.4,300,.2)
drum(A(80),7,.16,.36);t=C(80,3);stamp(t,.34);hooves(t,10,.1,.3);rope(t,3,.22,.26)
creak(A(81),.6,.28);snort(A(81)+.5,.16);t=C(81,3);sad(t,.22)
rope(A(82),5,.2,.3);t=C(82,2);hollow(t,.2);copper(t+.1,.14)
bo(A(83),700,.2);t=C(83,1);snore(t,1,.2);hollow(t+.2,.14)
[(breath(A(84)+i*.26,.35,.24),put(thump(110,60,.16,14),A(84)+i*.26,.26,(-1)**i*.6)) for i in range(5)];t=C(84,5);chime(t,(392,493.9,587.3),.24)
breath(A(85),.9,.24);t=C(85,5);creak(t-.1,.4,.24);stamp(t+.2,.4);put(chirp(420,400,.2,1),t+.4,.12)
bo(A(86),560);t=C(86,2);put(chirp(440,430,.14,1),t,.14);put(chirp(440,430,.2,1),t+.2,.14);tick(t+.4,3,.18,.16)
hooves(A(87),4,.24,.2);snort(A(87)+.6,.14);t=C(87,3);sad(t,.22);creak(t,.4,.2);crowd(t,.9,.16)
tick(A(88),4,.2,.2);t=C(88,2);ping(t,.24);ping(t+.35,.2)
bo(A(89),420,.26);t=C(89,2);[put(pop(520+60*i),t+i*.16,.22) for i in range(3)]
drum(A(90),8,.12,.24);t=C(90,3);creak(t,.24,.24);put(clack(1.4),t+.3,.36)
put(chirp(1100,1700,.7,1.2),A(91),.16);rush(C(91,2),1.3,.42)
rush(A(92),.7,.24);chime(A(92)+.2,(392,493.9,587.3,784),.28);t=C(92,4);pops(t,6,.08)
hollow(A(93),.24,-2);whoosh(A(93)+.3,.2,.5);t=C(93,2);sad(t,.24)
copper(A(94)+.3,.4,-.5);copper(A(94)+.36,.4,.5,5);t=C(94,2);big(t,.44);crowd(t,B(94)-t+.2,.34)
fanf(A(95),.3);crowd(A(95),1.4,.26);t=C(95,5);ping(t,.24);put(clack(1.8),t+.3,.3)
hooves(A(96),3,.24,.2);snort(A(96)+.3,.16);t=C(96,2);pops(t,8,.09,.24,520)
whoosh(A(97),.26,.4);t=C(97,3);copper(t,.24);hollow(t+.2,.18);t=C(97,6);chime(t,(523.3,659.3,784),.26)
# ===== scene 9: inside the Nothing
dark(A(98),D(98),.26);hollow(A(98)+.4,.26);t=C(98,5);steps(t,3,.24,.22);warp(t+.3,.7,.24)
bellr(A(99),4,.2,.3);put(clack(1.4),C(99,2)+.4,.26);t=C(99,4);pump(t,2,.4,.26)
[put(bell(1046.5,.3,9),A(100)+.2+i*.2,.16*(1-.28*i)) for i in range(4)];t=C(100,2);bo(t,420,.2)
hollow(A(101),.2,-5);t=C(101,2);put(clack(1.2),t+.3,.1)
[put(bell(784*2**(s/12),.5,6),A(102)+.1+i*.18,.24,-.5+.33*i) for i,s in enumerate((0,4,7,12))];breath(A(102),.9,.2);t=C(102,4);whoosh(t,.24,.4);t=C(102,6);put(chirp(880,220,.8,1.6),t,.18)
put(sweep(.3,[1200,400],.7,[.6,1,0]),C(103,1),.26);dark(C(103,1),1.0,.24)
crossed(A(104)+.2);crossed(C(104,2)+.2);crossed(C(104,4)+.2);t=C(104,6);bo(t,320,.24)
stars(A(105)+.2,7,1.2,.16);warm(A(105),1.8,.3,(174.6,220,261.6,349.2));t=C(105,3);hollow(t,.24,3)
# ===== scene 10: the piston and the men
fanf(A(106),.26);t=C(106,3);steps(t,8,.12,.28);crowd(t,.8,.2)
rope(A(107),3,.24,.24);t=C(107,3);copper(t,.24);creak(t+.2,.4,.2)
put(clack(1.2),A(108)+.3,.34);creak(A(108)+.1,.3,.2);t=C(108,4);drum(t,6,.14,.3);rope(t+.2,2,.2,.22)
breath(A(109),.6,.26);t=C(109,2);rush(t,.8,.28);boom(t+.5,.44)
[put(sweep(.4,[400,1700],.6,[.2,1,0]),A(110)+i*.12,.24,-.6+.24*i) for i in range(5)];crowd(A(110),1.0,.24);t=C(110,2);bo(t,660,.26);whoosh(t+.3,.22,.4)
whoosh(A(111),.24);t=C(111,4);pump(t-.3,1,.4,.24);t=C(111,6);[put(clack(.7+.1*(i%3)),t+i*.12,.28,(-1)**i*.4) for i in range(8)]
bo(A(112),440,.24);t=C(112,3);[put(bell(1568+200*(i%3),.4,9),t+i*.1,.2,-.3+.15*i) for i in range(5)]
# ===== scene 11: the weather man
bubbles(A(113),1.0,.26);t=C(113,4);rise(t,.8,.28);ping(t+.6,.2)
drips(A(114),3,.7,.2);put(clack(.7),C(114,2),.3);t=C(114,5);put(chirp(300,700,.4,1.6),t,.24);t=C(114,6);put(chirp(700,300,.4,1.6),t,.24)
bo(A(115),620);t=C(115,1);ping(t+.3,.26)
breath(A(116),.8,.18);put(chirp(700,260,.8,1.4),C(116,3),.2);t=C(116,5);windfx(t,1.4,.34);boom(t+.4,.4);rainfx(t,1.2,.12)
put(chirp(600,220,.7,1.4),A(117),.2);t=C(117,3);[put(clack(.5),t+.1+i*.16,.34,-.6+.3*i) for i in range(4)];windfx(t,1.0,.24)
put(clack(.7),A(118)+.1,.3);t=C(118,3);sad(t,.18);bo(t+.3,380,.2)
# ===== scene 12: you use it every day
whoosh(A(119),.24);t=C(119,2);pops(t,6,.12);ping(C(119,5),.22)
gulp(A(120)+.3,.24);bubbles(A(120)+.3,.8,.24);t=C(120,4);crossed(t+.1);rope(t+.2,1,.2,.2)
breath(A(121),.7,.24);t=C(121,2);rush(t,.5,.2);gulp(t+.4,.28);bubbles(t,.7,.22)
chime(A(122),(523.3,659.3,784),.24);t=C(122,3);bo(t,640,.24)
put(clack(.5),A(123)+.3,.3);splat(A(123)+.5,.26);t=C(123,3);breath(t,.6,.22);put(thump(130,70,.16,14),t+.4,.3)
put(sweep(D(124)*.9,[240,420,400],1,[.2,1,.3]),A(124),.22);t=C(124,5);[put(sweep(.14,[900,2400],.6,[0,1,0]),t+i*.12,.18) for i in range(4)]
fanf(A(125),.2);t=C(125,3);bubbles(t,.8,.3);drips(t,3,.5,.2);t=C(125,6);paper(t,.3)
drum(A(126),7,.13,.24);t=C(126,1);whoosh(t,.24,.5);t=C(126,5);big(t,.44);drip(t+.3,.2)
tick(A(127),4,.2,.2);bo(C(127,2),420,.2)
breath(A(128),.8,.28);t=C(128,2);chime(t,(392,493.9,587.3,784),.26);pops(t+.2,4)
# ===== scene 13: half the horses were enough
sting(A(129)+.03,.3);t=C(129,2);hooves(t,8,.1,.26);t=C(129,4);[put(pop(700-50*i),t+i*.08,.2,.5) for i in range(8)]
snort(A(130),.16);bo(A(130)+.2,360,.24);t=C(130,2);hooves(t,4,.16,.24);sad(t+.4,.18)
rope(A(131),3,.24,.24);put(clack(.5),C(131,3),.34);t=C(131,4);creak(t,.6,.3);rope(t+.3,3,.24,.22)
bo(A(132),560);rope(A(132)+.2,2,.24,.2);t=C(132,3);snore(t,1,.14)
put(thump(120,70,.16,14),A(133)+.3,.34);creak(A(133)+.4,.4,.24);t=C(133,3);creak(t,.5,.3);put(thump(120,70,.16,14),t+.2,.34)
hooves(A(134),10,.1,.28);t=C(134,4);fanf(t,.3);crowd(t,1.0,.3)
snort(A(135),.16);bo(A(135)+.3,340,.2);t=C(135,2);hooves(t,3,.2,.22);sad(t,.18)
# ===== scene 14: case closed
paper(A(136)+.1,.3);stamp(A(136)+.4,.66);t=C(136,2);copper(t,.36,-.5);copper(t+.06,.36,.5,5);big(t+.1,.44);stars(t+.2,6,.9,.16)
hollow(A(137),.24,3);ping(C(137,2),.24);t=C(137,3);suspect(t);breath(t+.4,.8,.26)
hollow(A(138),.24,5);pops(A(138)+.3,4);t=C(138,2);tick(t,3,.2,.16)
ping(A(139)+.1,.16);t=C(139,2);dark(t,.9,.2);t=C(139,5);put(clack(.5),t,.34);creak(t+.1,.3,.22);t=C(139,7);big(t,.44);breath(t,.8,.2)
warm(A(140),D(140),.32,(174.6,220,261.6,349.2));breath(A(140)+.2,1.2,.24);t=C(140,3);chime(t,(392,493.9,587.3),.24)
# ===== scene 15 + 16: a question, and the next case
ping(A(141)+.1,.26);t=C(141,2);rise(t,.7,.26);tick(t+.5,3,.2,.2)
[put(boing(.25,240+30*(i%2)),A(142)+.1+i*.24,.24) for i in range(3)];t=C(142,2);boom(t+.3,.34);bellr(t+.7,2,.16,.24)
[put(pop(520+90*i),A(143)+.2+i*.22,.32,-.5+.34*i) for i in range(4)];ping(A(143)+1.1,.22)
dark(A(144),1.2,.32,(110,130.8,164.8));t=C(144,4);[put(clack(1.6),t+i*.09,.2,-.6+.12*i) for i in range(10)];warm(t+.3,1.3,.28)
steps(A(145),6,.17,.3);t=C(145,3);sad(t,.2);bo(t+.2,320,.2)
crossed(A(146)+.12);t=C(146,1);steps(t,3,.2,.28);windfx(t+.2,1.2,.24);t=C(146,4);warm(t,1.4,.3);stars(t+.2,4,.8,.14)
crossed(C(147,3)+.2);ping(A(147)+.2,.22);big(C(147,3)+.1,.36)
hollow(A(148),.26,3);t=C(148,1);put(chirp(900,200,.6,1.6),t,.2);t=C(148,2);hollow(t,.26,-4);chime(t+.4,(784,659.3,523.3,392),.24)

# ===== music
SC=[(0,'Run_Amok',0,-1),(2,'Sneaky_Snitch',0,1),(3,'Investigations',0,2),(5,'Lightless_Dawn',0,3),(6,'Fluffing_a_Duck',0,0),(7,'Quirky_Dog',0,0),(9,'Hidden_Agenda',0,2),(10,'Carefree',0,0),
 (12,'Fairytale_Waltz',0,1),(13,'Bittersweet',0,2),(14,'Heroic_Age',0,1),(15,'Monkeys_Spinning_Monkeys',0,0),(16,'Gaslamp_Funworks',0,1),(18,'Magic_Escape_Room',0,1),(19,'Merry_Go',0,0),(20,'The_Builder',0,1),(21,'Desert_City',0,2),(22,'Dreamy_Flashback',0,1),(23,'Comic_Hero',0,-1),
 (24,'Mischief_Maker',0,1),(26,'Pixel_Peeker_Polka_-_faster',0,-1),(27,'Scheming_Weasel_faster',0,-1),(29,'Pamgaea',0,1),(30,'Sneaky_Adventure',0,1),(31,'Heroic_Age',32,1),(33,'Wholesome',0,1),(34,'Gaslamp_Funworks',32,1),
 (37,'Sneaky_Snitch',32,1),(39,'Quirky_Dog',32,0),(40,'Investigations',32,2),(41,'Hidden_Agenda',32,2),(42,'Fluffing_a_Duck',32,0),(43,'Spy_Glass',0,2),(44,'Carefree',32,0),(45,'Mischief_Maker',32,1),
 (46,'Monkeys_Spinning_Monkeys',32,0),(48,'Magic_Escape_Room',32,1),(49,'Fanfare_for_Space',0,1),(50,'Scheming_Weasel_faster',32,-1),(51,'Comic_Hero',32,-1),(52,'Secret_of_Tiki_Island',0,1),(53,'Merry_Go',32,0),(55,'Enchanted_Valley',0,2),(56,'Pamgaea',32,1),
 (58,'Spy_Glass',32,2),(59,'Run_Amok',32,-1),(61,'Fluffing_a_Duck',48,0),(62,'The_Builder',32,1),(64,'Lightless_Dawn',32,3),(65,'Hidden_Agenda',48,2),
 (66,'Hyperfun',0,-1),(68,'Gaslamp_Funworks',48,1),(70,'Quirky_Dog',48,0),(71,'Sneaky_Adventure',32,1),(73,'The_Builder',48,1),(74,'Wholesome',32,1),(75,'Monkeys_Spinning_Monkeys',48,0),(76,'Heroic_Age',48,1),(78,'Pixel_Peeker_Polka_-_faster',32,-1),
 (79,'Comic_Hero',48,-1),(80,'Run_Amok',48,-1),(82,'Hidden_Agenda',16,2),(83,'Fairytale_Waltz',32,1),(84,'Pamgaea',48,1),(85,'Investigations',48,2),(86,'Merry_Go',48,0),(87,'Bittersweet',32,2),(88,'Sneaky_Snitch',48,1),(90,'Spy_Glass',48,2),(91,'Scheming_Weasel_faster',48,-1),(92,'Carefree',48,0),(93,'Dreamy_Flashback',32,1),(94,'Fanfare_for_Space',32,1),(96,'Quirky_Dog',16,0),(97,'Mischief_Maker',48,1),
 (98,'Floating_Cities',0,2),(99,'Magic_Escape_Room',48,1),(100,'Midnight_Tale',0,2),(102,'Enchanted_Valley',32,2),(103,'Lightless_Dawn',16,3),(104,'Fluffing_a_Duck',16,0),(105,'Floating_Cities',32,2),
 (106,'Hyperfun',32,-1),(108,'Spy_Glass',16,2),(109,'Comic_Hero',16,-1),(110,'Run_Amok',16,-1),(111,'The_Builder',16,1),(112,'Merry_Go',16,0),(113,'Gaslamp_Funworks',16,1),(115,'Carefree',16,0),(116,'Hidden_Agenda',64,2),(118,'Sneaky_Snitch',16,1),
 (119,'Pamgaea',16,1),(121,'Pixel_Peeker_Polka_-_faster',16,-1),(122,'Monkeys_Spinning_Monkeys',16,0),(123,'Secret_of_Tiki_Island',32,1),(125,'Magic_Escape_Room',16,1),(126,'Investigations',16,2),(128,'Wholesome',16,1),
 (129,'Scheming_Weasel_faster',16,-1),(130,'Quirky_Dog',64,0),(131,'Mischief_Maker',16,1),(133,'Sneaky_Adventure',16,1),(134,'Heroic_Age',16,1),(135,'Fluffing_a_Duck',24,0),
 (136,'Fanfare_for_Space',16,1),(138,'Dreamy_Flashback',16,1),(139,'Fairytale_Waltz',16,1),(141,'Spy_Glass',24,2),(142,'Hyperfun',16,-1),(143,'Carefree',64,0),(144,'Desert_City',32,2),(145,'Monkeys_Spinning_Monkeys',64,0),(146,'Enchanted_Valley',16,2),(147,'Run_Amok',24,0),(148,'Midnight_Tale',32,2)]
D2={36:4,139:4}
D3={36:('Lightless_Dawn',48,3),139:('Pamgaea',24,1)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
