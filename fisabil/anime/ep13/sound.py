# case 13 (Francesco Redi, the fly, the professor, the larva, Pasteur): effects on every move + music scene by scene.   python ep13/sound.py TL.json VOICEDIR   (run inside ep13/)
# The voice of this case: the kitchen and the summer. A fly that buzzes in fifths, glass that rings, paper and string, wet little steps, a harpsichord-like bell for Florence.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def buzz(t,d,g=.2,f=210,p0=0,p1=0,w=.06):                                                                                           # one fly: a saw that wobbles, it crosses the picture from p0 to p1
    q=tt(d);ph=np.cumsum(f*(1+w*np.sin(2*np.pi*5.3*q)+.12*(q/d-.5)))/S;x=(2*(ph%1)-1)*.6+.4*np.sin(4*np.pi*ph);x=np.convolve(x,np.ones(9)/9,'same')*np.minimum(1,np.minimum(q/.06,(d-q)/.06))*(.75+.25*np.sin(2*np.pi*31*q))
    n=3
    for i in range(n): a,b=int(i*len(x)/n),int((i+1)*len(x)/n);put(x[a:b],t+a/S,g*.42,p0+(p1-p0)*(i+.5)/n)
def buzzes(t,d,g=.16,n=4): [buzz(t+.07*i,d-.07*i,g,(180,225,262,300,200,240)[i%6],math.sin(i*2.2)*.7,math.sin(i*2.2+2)*.7) for i in range(n)]
def gls(t,f=1318.5,g=.3,p=0): put(bell(f,.9,5),t,g,p);put(clack(2.6),t,g*.5,p)                                                        # a finger on a flask
def shut(t,g=.5,p=0): put(clack(1.0),t,g,p);put(clack(.6),t+.07,g*.8,p);put(thump(120,60,.18,14),t,g*.7,p)
def bulb(t,g=.4,p=0): put(sweep(.16,[7000,3000],.6,[1,.5,0]),t,g,p);put(thump(220,90,.14,16),t,g*.7,p);put(bell(2093,.5,9),t+.02,g*.2,p)
def squish(t,g=.26,p=0): put(sweep(.13,[900,2200,700],.9,[0,1,0]),t,g,p);put(chirp(260,430,.09,6),t+.02,g*.7,p)                       # a wet little step
def crawl(t,n=5,st=.2,g=.2): [squish(t+i*st,g,-.4+.16*i) for i in range(n)]
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def yell(t,n=2,g=.2,f=700): [put(chirp(f+90*i,f*1.5+90*i,.1,4),t+i*.14,g,.2) for i in range(n)]
def huff(t,g=.24): put(sweep(.3,[1600,600],.8,[1,.4,0]),t,g)
def lampon(t,g=.4): put(clack(1.5),t,g);put(sweep(.4,[300,2200],.4),t,g*.4)
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def run(t,n=8,st=.11,g=.26): [put(clack(1.1+.1*(i%2)),t+i*st,g,(-1)**i*.4) for i in range(n)]
def twang(t,f=300,g=.28,p=0): put(boing(.45,f),t,g,p);put(bell(f*2,.5,8),t,g*.4,p)
def crack(t,g=.5): put(impact(),t,g*.7);[put(clack(2.2+.3*i),t+.02*i,g) for i in range(3)];[put(bell(2093+310*i,.3,12),t+.05+.05*i,g*.4,-.5+.25*i) for i in range(5)]
def rope(t,g=.3): put(sweep(.22,[900,3200],.7),t,g);put(clack(1.7),t+.2,g)
def tongue(t,g=.36): put(sweep(.25,[700,1800,700],.8,[0,1,0]),t,g);put(pop(300),t+.12,g*.7)
def stink(t,g=.24): put(chirp(320,140,.7,2),t,g);put(sweep(.8,[300,900,300],.8),t,g*.6)
def boil(t,d,g=.26): bubbles(t,d,g);hissfx(t,d,g*.4)
def flo(t,g=.2): [put(bell(f,.7,6),t+i*.13,g,-.4+.2*i) for i,f in enumerate((587.3,740,880,1174.7,880))]                              # Florence, five small bells
def water(t,d,g=.24): put(sweep(d,[2600,3400,2400],1.2),t,g*.7);bubbles(t,d,g*.7)
def sad(t,g=.24): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def D(i): return B(i)-A(i)

# ===== scene 1: the crime in the kitchen
chime(A(0)+.1,(523.3,659.3,784),.16);put(pop(520),W(0,2)-.05,.24)
put(impact(),A(1),.4);sting(W(1,3)-.05,.44);[squish(W(1,3)+.1+i*.16,.24,-.4+.2*i) for i in range(4)]
put(boing(.4,300),A(2),.28);tongue(B(2)-.3,.3)
shut(W(3,1)-.05,.5,.4);put(clack(.7),W(3,3)-.03,.4,-.3);[put(clack(.5),A(3)+.05+i*.34,.2) for i in range(2)];sting(W(3,5)-.05,.24)
put(boing(.3,520),A(4)+.05,.24);qx=W(4,2);put(chirp(420,900,.3,3),qx,.22)
put(sweep(.4,[500,2400],.5),A(5)-.05,.3);paper(A(5)+.1,.3);put(clack(.5),W(5,3)-.03,.4)
put(chirp(300,700,.3,3),A(6)+.1,.24);[squish(W(6,1)+i*.17,.22,.3) for i in range(4)]
[put(chirp(180+30*(i%2),110,.18,4),W(7,1)+i*.24,.3,-.4+.2*i) for i in range(3)];[put(chirp(1500+150*i,2100,.07,8),W(7,4)+i*.12,.22,.4) for i in range(4)]
purr(A(8)+.05,587.3,.22);put(boing(.3,440),W(8,2)-.05,.24)
crowd(A(9),D(9),.24);[put(clack(.9),A(9)+.1+i*.22,.24,-.5+.12*i) for i in range(int(D(9)/.24))]
put(sweep(.35,[2600,500],.6),A(10),.34);put(thump(110,60,.25,12),A(10)+.2,.5);chime(W(10,5)-.05,(440,554.4,659.3,880),.2)
sad(A(11)+.05,.2);heart(W(11,3)-.1,3,.4)
[put(clack(.7+.06*i),W(12,i)-.03,.45) for i in range(3)];put(impact(),W(12,2)-.05,.45);big(B(12)+.12,.7);[gls(B(12)+.35+i*.13,(1046.5,1318.5,1568,2093)[i],.24,-.6+.4*i) for i in range(4)];buzzes(B(12)+.6,1.2,.14)
# ===== scene 2: recipes for animals
paper(A(13),.34);strokes(W(13,3)-.05,6,.9,.3);put(boing(.3,440),W(13,6),.22)
put(clack(.6),A(14),.4);[put(sweep(.16,[3000,1500],.6),W(14,3)+i*.12,.24) for i in range(4)];put(sweep(.35,[900,2200],.6),W(14,5)-.05,.26)
tick(A(15),int(D(15)/.3),D(15),.26);[paper(A(15)+.4+i*.5,.22) for i in range(3)]
[put(chirp(1500+150*i,2200,.07,8),A(16)-.02+i*.11,.24,.2) for i in range(4)];big(W(16,2)-.05,.4)
put(sweep(.3,[600,2000],.5),A(17),.26);bite(W(17,5)-.05,4,.13,.24)
put(clack(.5),A(18),.4,-.3);put(clack(.42),W(18,4)-.04,.5,.3);[put(clack(2.2),W(18,2)+i*.09,.18,-.3+.1*i) for i in range(6)]
run(A(19),9,.09,.3);put(boing(.3,520),A(19)+.05,.24)
put(chirp(420,760,.3,3),A(20),.22);[squish(A(20)+.4+i*.3,.18,-.3+.2*i) for i in range(4)];sting(W(20,4)-.05,.3)
shut(A(21)-.02,.5);put(sweep(.4,[500,2400],.5),A(21)+.05,.3);lampon(W(21,2)-.04,.4);[put(bell(880,.4,9),W(21,3)+i*.1,.16) for i in range(3)]
# ===== scene 3: the physician of the court
flo(A(22),.24);[coo(A(22)+.9+i*.8,.16) for i in range(2)];put(pad([293.7,440,587.3],D(22),.3,.6),A(22),.28)
big(A(23),.46);[put(clack(.7+.06*i),W(23,2+i)-.04,.4,-.3+.3*i) for i in range(3)]
put(boing(.35,440),A(24)+.05,.26);put(sweep(.3,[700,2200],.5),W(24,3)-.05,.22)
paper(A(25),.34);put(clack(.6),W(25,2)-.04,.4)
hissfx(A(26),D(26),.3);put(chirp(220,120,.7,2),A(26)+.2,.24)
put(sweep(.3,[600,2600],.6),A(27),.28);put(clack(.9),W(27,1)-.04,.44);drip(W(27,2)+.1,.34);drip(W(27,2)+.7,.28)
hissfx(A(28),.8,.24);run(A(28)+.1,8,.09,.28);put(boing(.3,560),A(28),.24)
put(pad([220,329.6,440],D(29),.4,.7),A(29),.3);chime(W(29,6)-.05,(659.3,784,987.8,1318.5),.2)
big(A(30)-.02,.4);put(boing(.3,440),W(30,3),.22)
put(clack(.5),A(31),.44);put(sweep(.7,[300,1100],.7),A(31)+.1,.3);stink(W(31,3)-.1,.3);put(clack(1.6),W(31,4),.4)
# ===== scene 4: the wooden box
stink(A(32),.3);put(clack(1.8),A(32)+.3,.4);run(C(32,3),8,.09,.32);put(sweep(.5,[600,2600],.5),C(32,3),.28)
put(clack(.42),W(33,1)+.1,.6);put(clack(.7),C(33,3),.36);buzzes(C(33,3),B(33)-C(33,3),.15)
tick(A(34),6,W(34,2)-A(34),.3);[(put(sweep(.12,[600,1800],.4),A(34)+.1+i*.17,.22)) for i in range(5)];squish(W(34,2)-.03,.4);put(boing(.3,520),W(34,2),.24)
put(boing(.35,560),A(35)-.02,.26);purr(W(35,4),659.3,.2)
bite(A(36),6,.17,.34);crawl(C(36,2)+.1,6,.2,.24)
shut(A(37)+.5,.6);[put(thump(100,60,.2,14),A(37)+.6+i*.2,.4) for i in range(3)];put(sweep(.4,[600,1800],.5),C(37,3),.2);gls(W(37,5),1174.7,.2)
put(chirp(520,240,.8,2),A(38),.26);[put(bell(f,.8,5),W(38,2)+i*.24,.16) for i,f in enumerate((784,659.3,523.3))]
zipup(A(39)+.15,.7,.34);[put(bell(f,1.0,4),W(39,2)+i*.3,.18) for i,f in enumerate((659.3,523.3,440))]
heart(A(40)+.1,3,.36);put(pad([196,233.1,293.7],D(40),.3,.6),A(40),.26)
[put(clack(.8+.05*i),A(41)+.05+i*(C(41,3)-A(41)-.1)/8,.4,-.4+.1*i) for i in range(8)];[put(bell(587.3+60*i,.3,10),A(41)+.05+i*(C(41,3)-A(41)-.1)/8,.18) for i in range(8)];t=C(41,3);[put(thump(90,60,.15,14),t+i*.16,.4,(-1)**i*.3) for i in range(6)];crack(B(41)-.25,.3)
put(pop(260),A(42),.5);zipup(A(42)+.02,.3,.3);big(A(42)+.2,.4);buzz(A(42)+.35,C(42,3)-A(42)-.3,.3,240,-.3,.3);chime(C(42,3)+.05,(784,987.8,1174.7,1568),.24)
[put(pop(420+110*i),A(43)+.1+i*.25,.36,-.3+.3*i) for i in range(3)];put(boing(.35,440),B(43)-.1,.26)
put(impact(),A(44),.36);chime(W(44,4)-.05,(523.3,659.3,784,1046.5,1318.5),.26);buzz(W(44,5),.7,.24,280)
# ===== scene 5: who visited the meat?
put(sweep(.35,[500,2400],.5),A(45),.3);[put(clack(.6),A(45)+.1+i*.3,.26,-.4+.2*i) for i in range(5)]
buzz(A(46),1.2,.26,220,-.6,.1);[put(clack(1.6),W(46,4)+i*.16,.24) for i in range(4)]
lampon(A(47)-.03,.5);sting(A(47)+.05,.3);buzz(W(47,2)-.05,.7,.22,300);flap(C(47,1)+.2,4,.2)
put(clack(.36),A(48),.6);put(thump(80,45,.35,9),A(48),.6);heart(A(48)+.4,3,.36)
[put(sweep(.09,[1500,3200],.6,[0,1,0]),A(49)+.1+i*.11,.24,(-1)**i*.3) for i in range(12)];put(boing(.3,520),B(49)-.1,.22)
paper(A(50),.3);put(clack(.6),C(50,3),.4);purr(W(50,6),587.3,.2)
put(impact(),A(51),.36);[put(clack(.5+.06*i),W(51,2)+.1+i*.14,.4,-.4+.2*i) for i in range(5)];put(sweep(.6,[400,2600],.5),W(51,2),.3)
put(clack(.42),A(52)+.1,.5);put(sweep(.6,[1800,600],.7),W(52,3)-.05,.34);buzzes(W(52,3),.9,.14,3)
put(boing(.35,480),A(53)+.05,.26);tongue(B(53)-.3,.26)
put(impact(),A(54),.36);[put(clack(.38+.02*i),A(54)+.3+i*.12,.4) for i in range(6)];paper(W(54,2),.3)
gls(A(55)+.1,1046.5,.4);gls(W(55,2)-.04,1568,.4)
put(thump(110,60,.2,12),A(56),.5);put(boing(.35,520),C(56,3),.26);buzz(W(56,4),.7,.24,310)
warp(A(57),.8,.34);[put(clack(.7+.06*i),W(57,i)-.03,.4) for i in range(2)];big(W(57,2)-.04,.5)
# ===== scene 6: eight flasks
put(pad([261.6,329.6,392],D(58),.3,.6),A(58),.24);[gls(A(58)+.15+i*(D(58)-.35)/8,523.3*2**([0,2,4,5,7,9,11,12][i]/12),.42,-.6+.17*i) for i in range(8)]
for j,k in enumerate((None,2,3,4)): t=A(59) if k is None else C(59,k);put(sweep(.2,[1600,500],.6),t,.3);squish(t+.2,.5);gls(t+.24,(880,987.8,1174.7,1318.5)[j],.3)
[gls(A(60)+.1+i*.12,784,.26,-.5+.1*i) for i in range(4)];[gls(C(60,2)+.1+i*.12,1046.5,.26,.1+.1*i) for i in range(4)];[put(clack(.7),q,.4) for q in (A(60)+.05,C(60,2))]
[(paper(A(61)+.1+i*.22,.36),put(clack(1.0),A(61)+.38+i*.22,.34)) for i in range(4)];rope(C(61,3)+.05,.5);rope(C(61,3)+.5,.6);put(clack(.7),C(61,3)+.85,.5)
buzzes(A(62),C(62,3)-A(62),.12,3);t=C(62,3);tick(t,int((B(62)-t)/.22),B(62)-t,.3);[put(sweep(.14,[600,1900],.4),t+i*.22,.2) for i in range(int((B(62)-t)/.22))]
[put(bell(1318.5,.3,8),A(63)+i*.16,.3) for i in range(3)];put(sweep(.4,[500,2200],.5),A(63)+.1,.3);buzzes(W(63,3)-.05,B(63)-W(63,3)+.1,.24,6)
buzzes(A(64),C(64,2)-A(64),.26,6);t=C(64,2);[(put(pop(300+40*i),t+i*.18,.34,(-1)**i*.4),buzz(t+i*.18,.6,.2,170+10*i,(-1)**i*.1,(-1)**i*.8)) for i in range(5)]
buzzes(A(65),D(65),.14,3);[squish(W(65,3)-.45+i*.15,.36,-.5+.1*i) for i in range(10)];sting(W(65,3)-.05,.3)
buzzes(A(66),C(66,1)-A(66),.13,3);t=C(66,1);[paper(t+i*.24,.28,(-1)**i*.4) for i in range(int((B(66)-t)/.26))];put(clack(.4),W(66,3)-.03,.6);big(W(66,3),.4)
stink(A(67),.34);put(clack(1.8),A(67)+.05,.36);purr(W(67,2)-.03,659.3,.24)
[put(thump(210,160,.07,22),A(68)+.05+i*.21,.5) for i in range(int(D(68)/.21))];sad(W(68,3)-.1,.18)
crawl(A(69)+.1,8,.24,.24);[put(clack(2.0),A(69)+.6+i*.5,.2) for i in range(4)];put(sweep(.8,[900,2400,900],.4),A(69),.2)
[squish(A(70)+.1+i*.2,.2,.3) for i in range(5)];t=C(70,4);chime(t+.05,(659.3,784,987.8,1318.5),.3);put(clack(.6),t,.4)
# ===== scene 7: the air
put(impact(),A(71)-.02,.5);[put(clack(.5),A(71)+.05+i*.24,.36) for i in range(2)];t=C(71,2);windfx(t,B(71)-t,.3);put(chirp(500,900,.6,1.5),t+.2,.24);[put(thump(240,180,.06,22),t+.3+i*.2,.36) for i in range(3)]
[put(chirp(300,560,.18,4),A(72)+.1+i*.42,.28,-.2+.1*i) for i in range(5)];huff(A(72)+.3,.3);huff(A(72)+1.2,.3)
put(boing(.3,360),A(73)+.05,.24);steps(C(73,2),5,.3,.3,1.2);qm=C(73,2);[put(pop(500+90*i),qm+.1+i*.16,.26,-.4+.4*i) for i in range(3)]
windfx(A(74),C(74,3)-A(74),.34);put(clack(.6),A(74),.34);t=C(74,3);shut(t,.5,.4);[(put(thump(170,90,.1,16),t+.32+i*.63,.6,.4),put(boing(.2,520),t+.34+i*.63,.24,.4)) for i in range(3)]
buzzes(A(75),D(75),.13,3);[tongue(W(75,3)+i*.62,.46) for i in range(max(1,int((B(75)-W(75,3))/.62)+1))]
[tongue(A(76)+.05+i*.66,.4) for i in range(int(D(76)/.66))];buzz(A(76),D(76),.26,320,.2,.5,.12);yell(A(76),2,.2,900)
big(A(77),.4);put(sweep(.5,[600,2600,1200],.8),C(77,2)+.02,.5);flap(C(77,2)+.1,6,.36);flo(W(77,5)-.05,.18)
put(sweep(.9,[600,2600],.4),A(78),.28);t=C(78,2);windfx(t,C(78,4)-t,.44);t=C(78,4);put(boing(.4,240),t,.4);buzz(t+.05,B(78)-t,.34,250,0,0,.2);put(clack(.6),t,.4)
put(sweep(D(79)*.7,[1600,700],.7),A(79)+.2,.3);chime(A(79)+D(79)*.75,(880,1108.7,1318.5),.22);heart(W(79,3),2,.36)
buzz(A(80),.8,.3,240,.8,.1);purr(A(80)+.5,587.3,.16);buzz(C(80,3),B(80)-C(80,3),.28,270,-.5,.6);[put(clack(1.8),W(80,5)+i*.12,.2) for i in range(3)]
buzz(A(81),C(81,2)-A(81),.34,230,-.7,.7,.14);t=C(81,2);buzz(t,.5,.28,240,.4,0);put(pop(320),t+.5,.4);put(boing(.25,440),t+.52,.24)
heart(A(82),3,.34);t=C(82,3);[put(pop(700+40*(i%5)),t+.15+i*(B(82)-t-.25)/10,.24,.1*(i%5)) for i in range(10)]
lampon(W(83,1)-.1,.6);sting(W(83,1)-.05,.5);put(impact(),W(83,1)-.08,.5);yell(A(83),2,.24,520)
put(sweep(.4,[800,2400],.4),A(84),.3);[gls(A(84)+.1+i*.12,1568+80*i,.14) for i in range(5)];put(impact(),C(84,2),.4);put(boing(.35,480),C(84,2)+.05,.28)
[squish(A(85)+.05+i*.2,.24,-.5+.12*i) for i in range(7)];t=C(85,3);put(sweep(.5,[2200,700],.5),t,.32);chime(t+.4,(784,987.8,1174.7,1568),.3)
put(boing(.35,300),A(86)+.05,.24);put(chirp(420,300,.5,2),A(86)+.4,.18)
windfx(A(87),C(87,2)-A(87),.4);flap(A(87)+.3,5,.2);t=C(87,2);put(clack(.6),t,.4);chime(W(87,4)-.05,(523.3,659.3,784,1046.5),.24)
sad(A(88),.28);[put(chirp(900,500,.16,4),A(88)+.3+i*.4,.22,(-1)**i*.5) for i in range(int(D(88)/.42))];buzz(A(88),D(88),.14,190)
put(chirp(500,1300,.4,2.5),A(89)-.02,.34);put(pop(420),A(89)+D(89)*.58,.44);chime(A(89)+D(89)*.6,(659.3,830.6,987.8,1318.5,1661),.28)
purr(A(90),659.3,.26);[drip(A(90)+.3+i*.4,.2,(-1)**i*.4) for i in range(2)];t=C(90,2);stink(t,.4);put(clack(1.8),t+.1,.44)
# ===== scene 8: from the living
[squish(A(91)+.1+i*.25,.24) for i in range(5)];put(clack(.4),W(91,1)-.05,.7);put(impact(),W(91,1)-.05,.4);t=C(91,5);buzzes(t,B(91)-t,.18,4);big(W(91,7)-.12,.5)
[put(thump(180+20*(i%3),110,.09,18),A(92)+i*.2,.3,.1*(i%5)) for i in range(int(D(92)/.2))];[put(chirp(240,140,.14,5),A(92)+.2+i*.55,.24,.3) for i in range(4)];[put(chirp(1700,2300,.07,8),A(92)+.4+i*.5,.18,.5) for i in range(4)]
steps(A(93),5,.24,.4,.8);t=W(93,3)+.1;put(chirp(1200,240,.7,1.5),t,.4);put(impact(),t+.55,.6);[put(bell(1568+200*(i%2),.3,9),t+1.0+i*.14,.16,(-1)**i*.4) for i in range(6)]
put(chirp(1400,300,.5,2),A(94)+.35,.34);put(bell(330,1.0,4),A(94)+.86,.5);put(clack(.5),A(94)+.86,.6);put(boing(.35,440),A(94)+1.0,.28)
flap(A(95),4,.2);put(clack(.8),W(95,0),.36);t=C(95,4);zipup(t+.05,.42,.4);squish(t+.5,.44);sting(W(95,6)-.05,.36)
[put(clack(2.0),A(96)+.1+i*.22,.24) for i in range(3)];put(clack(.6),C(96,2),.4);put(sweep(.5,[600,1900],.4),C(96,2),.28);t=C(96,4);flap(t,4,.24);big(W(96,6)-.05,.4)
steps(A(97),4,.13,.3,.9);t=C(97,2);put(clack(.45),t+.05,.6);[put(clack(1.6),t+.4+i*.12,.26) for i in range(3)];gls(t+.85,1568,.3);put(boing(.3,520),t+.85,.22)
buzz(A(98),C(98,2)-A(98),.3,420,-.8,.2);t=C(98,2);buzz(t,C(98,4)-t,.4,560,.2,.2,.02);t=C(98,4);put(pop(620),t+.1,.4);chime(t+.4,(987.8,1318.5),.2)
[put(clack(1.5),A(99)+.5+i*.05,.5,(-1)**i*.3) for i in range(2)];put(bell(1760,.5,8),A(99)+.55,.3);crossed(A(99)+.05);big(A(99)+.7,.4)
put(boing(.4,300),A(100)+.05,.26);[put(chirp(700+100*(i%3),1000,.08,6),A(100)+.4+i*.17,.16,.4) for i in range(7)]
[put(chirp(420,260,.25,3),A(101)+.12+i*.16,.28,-.2+.3*i) for i in range(3)];t=C(101,3);[put(clack(.8),t+.38+i*.25,.44,-.1+.3*i) for i in range(3)];chime(W(101,3),(523.3,659.3,784,1046.5),.24)
# ===== scene 9: smaller than any worm
squish(A(102)+.1,.3);warp(W(102,3)-.05,1.1,.4);[put(pop(900+90*(i%6)),W(102,3)+.6+i*.09,.16,math.sin(i*2)*.6) for i in range(12)]
big(A(103)-.02,.44);boil(A(103),D(103),.24);put(clack(.42),A(103)+.3,.5)
[(put(clack(.5+.04*(i%4)),A(104)+.12+i/6.5,.46,-.4+.4*(i%3)),put(thump(140,80,.12,14),A(104)+.12+i/6.5,.36)) for i in range(9)];put(chirp(500,200,.8,2),A(104)+.4,.24)
t=A(105);put(sweep(C(105,5)-t,[500,2200,700],.6),t,.3);tick(t,int((C(105,5)-t)/.2),C(105,5)-t,.26);t=C(105,5);big(t,.5);[put(clack(.6),W(105,5+i)-.03,.5) for i in range(2)]
hissfx(W(106,2)-.4,1.1,.26);put(chirp(300,640,.9,1.4),W(106,2)-.35,.34);[put(chirp(480,400,.16,5),A(106)+.1+i*.24,.2,.5) for i in range(2)];gls(W(106,2)+.62,1568,.4)
water(A(107),D(107),.26);[put(chirp(480,380,.18,5),A(107)+.2+i*.9,.26) for i in range(2)];put(boing(.3,520),A(107)+.05,.24)
boil(A(108),C(108,2)-A(108),.34);t=C(108,2);boil(t,B(108)-t,.26);[(put(pop(500-30*i),t+.12+i*(B(108)-t-.55)/9,.44,-.6+.15*i),hissfx(t+.12+i*(B(108)-t-.55)/9,.25,.16)) for i in range(9)]
windfx(A(109),C(109,2)-A(109),.42);t=C(109,2);windfx(t,B(109)-t,.16);[(put(chirp(700,300,.4,2),t+i*.16,.18,.5),put(pop(280+20*i),t+.6+i*.16,.44,.1)) for i in range(7)]
t=A(110);tick(t,int((C(110,2)-t)/.23),C(110,2)-t,.3);[flap(t+i*.3,2,.14) for i in range(4)];put(pad([261.6,392,523.3],C(110,2)-t,.3,.5),t,.24);chime(C(110,2)+.05,(784,987.8,1318.5,1568),.28)
put(sweep(.3,[500,2600],.6),W(111,1)-.2,.34);crack(W(111,1)+.12,.8);t=C(111,3);windfx(t,B(111)-t,.26);[put(chirp(1100-60*i,500,.4,2),t+.05+i*.17,.2,-.5+.2*i) for i in range(6)]
[(put(thump(130,70,.12,14),A(112)+i*.45,.5),put(clack(1.8),A(112)+.225+i*.45,.24)) for i in range(int(D(112)/.45)+1)];[put(pop(700+60*(i%7)),A(112)+.1+i*.1,.2,math.sin(i*2)*.7) for i in range(int(D(112)/.1))]
[put(pop(500+70*i),A(113)+.1+i*.14,.24,.1+.08*i) for i in range(7)];bulb(W(113,5)-.02,.6);chime(W(113,5)+.1,(523.3,659.3,784,1046.5),.24)
put(clack(.42),A(114)+.44,.7);put(bell(740,.7,6),A(114)+.45,.36);buzzes(A(114)+.4,C(114,3)-A(114)-.4,.13,3);t=C(114,3);water(t,B(114)-t,.44)
[tongue(A(115)+i/3.2,.4) for i in range(5)];bite(A(115)+.15,5,.312,.4);put(chirp(200,120,.2,4),B(115)-.15,.34)
# ===== scene 10: the fly joins the police
heart(A(116),1,.4);buzz(A(116),C(116,1)-A(116),.2,190);t=C(116,1);lampon(t,.5);big(t+.08,.5);[put(chirp(700 if i%2 else 940,700 if i%2 else 940,.22,1),t+.15+i*.24,.12,(-1)**i*.6) for i in range(int((B(116)-t)/.25))]
put(clack(.6),A(117),.44);buzz(A(117),D(117),.22,250,-.5,.5);put(sweep(1.4,[700,2200,700],.4),W(117,2)-.05,.26)
put(pad([293.7,392,440,587.3],C(118,6)-A(118),.4,.6),A(118),.3);[put(bell(f,.9,5),A(118)+.2+i*.3,.2,-.4+.2*i) for i,f in enumerate((587.3,659.3,784,880,1174.7))];t=C(118,6);[(put(clack(1.9),t+.3+i*.14,.44,-.6+.24*i),put(bell(1760+60*i,.4,9),t+.31+i*.14,.2,-.6+.24*i)) for i in range(6)]
[put(bell(2093+130*i,.4,9),A(119)+.15+i*.24,.18,-.6+.24*i) for i in range(6)];t=C(119,3);buzzes(t,1.2,.24,6);sting(W(119,5)-.05,.4)
stink(A(120),.24);buzz(A(120),C(120,4)-A(120),.2,260);[put(sweep(.14,[900,2200],.7,[0,1,0]),A(120)+.2+i*.24,.24) for i in range(4)];t=C(120,4);put(clack(.4),t+.15,.7);put(impact(),t+.12,.6)
steps(A(121)+.2,5,.1,.36,.8);put(thump(100,55,.3,10),A(121)+.7,.6);yell(A(121)+.7,3,.22,600);crowd(A(121)+.3,1.2,.26)
[put(bell(1046.5,.4,8),A(122)+.05+i*.35,.22,.4) for i in range(2)];crawl(A(122)+.4,8,.24,.22);purr(W(122,5),659.3,.24)
bite(A(123),max(3,int((C(123,2)-A(123))/.16)),.16,.3);t=C(123,2);put(boing(.3,520),t+.05,.26);chime(W(123,5)-.05,(784,987.8,1174.7),.22)
sad(A(124),.24);t=C(124,2);put(pad([293.7,440,587.3],B(124)-t,.1,.8),t,.34);chime(t+.4,(587.3,740,880,1174.7),.24)
# ===== scene 11: is there life on Mars?
windfx(A(125),D(125),.3);servo(A(125),D(125),.4);put(pad([110,164.8,220,329.6],D(125),.5,.8),A(125),.4);[put(clack(.7),A(125)+.2+i*.3,.2,-.4+.1*i) for i in range(8)]
[put(sweep(.18,[600,2400],.6),A(126)+.15+i*.9,.36) for i in range(int(D(126)/.9)+1)];put(boing(.4,300),A(126)+.05,.24);windfx(A(126),D(126),.14)
put(sweep(.5,[600,2200],.4),A(127)+.1,.26);put(pop(440),A(127)+.42,.4);put(clack(.5),C(127,4),.5);[put(pop(340+80*i),C(127,6)+.05+i*.24,.34,.6-.2*i) for i in range(4)];put(clack(.5),B(127)-.3,.5,.3)
big(A(128),.44);run(A(128)+.05,5,.16,.26);t=C(128,3);gls(t+.05,1174.7,.4);put(chirp(1200,500,1.0,1.4),t+.15,.26);sting(W(128,3)-.05,.2)
[put(sweep(.13,[1400,3000],.7,[0,1,0]),A(129)+i*.17,.32,(-1)**i*.5) for i in range(int(D(129)/.17))];water(A(129),D(129),.3);servo(A(129),D(129),.24)
hum=W(130,4);put(sweep(hum-A(130),[400,1300],.3),A(130),.3);[put(bell(1318.5,.12,14),hum+i*.16,.34) for i in range(5)];put(impact(),hum,.4);yell(hum+.1,2,.24,1100)
sad(A(131),.3);put(clack(.42),A(131)+.3,.5);put(chirp(420,220,.8,2),B(131)-.8,.2)
# ===== scene 12: the end, and the street
[put(chirp(500+80*(i%3),700,.07,6),A(132)+.05+i*.13,.12,(-1)**i*.6) for i in range(int((C(132,5)-A(132))/.13))];t=C(132,5);[gls(t+.05+i*.1,784*2**([0,2,4,7,9,12,14,16][i]/12),.24,-.6+.17*i) for i in range(8)]
put(impact(),W(133,1)+.05,.7);put(clack(.36),W(133,1)+.06,.8);t=C(133,2);flap(t+.1,8,.44);buzz(t+.1,B(133)-t,.24,230);big(W(133,3)-.05,.4)
[put(pop(560+60*i),A(134)+.12+i*.12,.34,-.6+.3*i) for i in range(5)];sad(A(134)+.1,.16)
[coo(A(135)+.1+i*.5,.14) for i in range(3)];buzz(A(135),C(135,3)-A(135),.2,250,-.3,.5);crawl(A(135)+.1,6,.2,.2);t=C(135,3);put(clack(.5),t,.44);put(bell(740,.7,6),t+.05,.3);big(t+.1,.4)
[put(bell(1760 if i%2 else 1480,.2,10),A(136)+.05+i*.15,.24,(-1)**i*.4) for i in range(int(D(136)/.16))];put(chirp(160,110,.7,2),B(136)-.7,.34)
put(sweep(.4,[500,2600],.5),W(137,2)-.2,.34);put(impact(),W(137,2)-.03,.5)
put(sweep(max(.5,C(138,3)-A(138)),[300,1500],.4),A(138),.26);[put(sweep(.2,[500,1300],.5),A(138)+.1+i*.34,.26) for i in range(4)];t=W(138,7)+.02;put(sweep(max(.2,t-C(138,3)),[1200,3200],.3),C(138,3),.18);put(impact(),t,.7);put(pop(180),t,.8);flap(t+.05,6,.24)
water(A(139),D(139),.26);put(chirp(200,760,.9,1.4),A(139)+.3,.34);chime(A(139)+D(139)*.7,(784,987.8,1318.5),.26)
put(chirp(200,120,.7,2),A(140),.26);[(put(clack(.42+.02*i),W(140,2)+.2+i*.09,.5,(-1)**i*.6),put(thump(110,60,.12,14),W(140,2)+.2+i*.09,.4,(-1)**i*.6)) for i in range(10)]
[(buzz(A(141)+i*.22,.8,.18,220+14*i,(-1)**i*-.9,(-1)**i*-.4),put(pop(480+60*i),A(141)+i*.22+.75,.36,(-1)**i*-.4)) for i in range(6)]
windfx(A(142),D(142),.24);put(bell(196,2.4,1.6),A(142)+.2,.5);[put(clack(1.0),A(142)+D(142)*.3+i*D(142)*.7/9,.34,math.sin(i*2)*.7) for i in range(9)];put(pad([98,146.8,155.6],D(142),.4,.7),A(142),.34)
[drip(A(143)+.3+i*1.11,.44,.1) for i in range(int(D(143)/1.11)+1)];steps(A(143),int(D(143)/.42),.42,.22,.7);put(pad([98,103.8,146.8],D(143),.3,.7),A(143),.36);sting(W(143,4)-.05,.3)
heart(A(144),4,.4);put(pop(260),A(144)+.05,.3);drip(A(144)+.6,.24,.6)
put(sweep(.4,[600,2400],.5),A(145)-.02,.28);chime(W(145,0)+.1,(523.3,659.3,784,1046.5),.26)
[put(clack(.7+.06*i),W(146,i)-.03,.45) for i in range(3)];lampon(W(146,3)-.05,.44);put(impact(),W(146,3)-.05,.46)
buzz(A(147)-.1,.7,.4,280,.8,0,.16);put(pop(320),A(147)+.45,.44);[put(sweep(.08,[1500,3000],.6,[0,1,0]),A(147)+.6+i*.12,.26,(-1)**i*.3) for i in range(14)];buzz(B(147)-.05,1.0,.34,300,0,.9);big(W(147,2)-.05,.4)

# ===== music
SC=[(0,'Carefree',0,0),(1,'Hidden_Agenda',0,2),(2,'Sneaky_Snitch',0,1),(3,'Spy_Glass',0,2),(5,'Quirky_Dog',0,0),(7,'Fluffing_a_Duck',0,0),(9,'Gaslamp_Funworks',0,1),(10,'Heroic_Age',0,1),(11,'Investigations',0,2),
 (13,'Merry_Go',0,0),(14,'Pixel_Peeker_Polka_-_faster',0,-1),(16,'Monkeys_Spinning_Monkeys',0,0),(17,'Quirky_Dog',32,0),(18,'Scheming_Weasel_faster',0,-1),(20,'Investigations',32,2),(21,'Hidden_Agenda',32,2),
 (22,'Fairytale_Waltz',0,1),(23,'Fanfare_for_Space',0,1),(24,'Fluffing_a_Duck',32,0),(25,'Sneaky_Adventure',0,1),(28,'Run_Amok',0,0),(29,'Pamgaea',0,1),(31,'Sneaky_Snitch',32,1),
 (32,'Run_Amok',32,0),(33,'Investigations',48,2),(35,'Carefree',32,0),(36,'Hyperfun',0,-1),(37,'Sneaky_Adventure',32,1),(38,'Frost_Waltz',0,1),(40,'Midnight_Tale',0,2),(41,'Hidden_Agenda',48,2),(42,'Heroic_Age',32,1),(43,'Merry_Go',32,0),(44,'Investigations',16,2),
 (45,'Spy_Glass',32,2),(47,'Gaslamp_Funworks',32,1),(48,'Hidden_Agenda',16,2),(49,'Fluffing_a_Duck',16,0),(50,'The_Builder',0,1),(52,'Sneaky_Snitch',48,1),(53,'Quirky_Dog',48,0),(55,'Fairytale_Waltz',32,1),(56,'Scheming_Weasel_faster',32,-1),(57,'Heroic_Age',16,1),
 (58,'The_Builder',32,1),(60,'Pixel_Peeker_Polka_-_faster',32,-1),(61,'Sneaky_Adventure',48,1),(63,'Merry_Go',16,0),(65,'Spy_Glass',48,2),(67,'Quirky_Dog',16,0),(68,'Bittersweet',0,2),(69,'Investigations',0,2),
 (71,'Comic_Hero',0,-1),(72,'Gaslamp_Funworks',48,1),(73,'Sneaky_Snitch',16,1),(74,'The_Builder',48,1),(75,'Hyperfun',32,-1),(76,'Run_Amok',48,0),(77,'Heroic_Age',48,1),(78,'Magic_Escape_Room',0,1),(80,'Fluffing_a_Duck',48,0),(82,'Hidden_Agenda',0,2),(83,'Comic_Hero',16,-1),(84,'Investigations',32,2),(86,'Quirky_Dog',32,0),(87,'Pamgaea',32,1),(88,'Midnight_Tale',32,2),(89,'Wholesome',0,1),(90,'Monkeys_Spinning_Monkeys',32,0),
 (91,'Heroic_Age',0,1),(92,'Merry_Go',48,0),(93,'Sneaky_Snitch',0,1),(95,'Magic_Escape_Room',32,1),(97,'Spy_Glass',16,2),(98,'Investigations',48,2),(99,'Hyperfun',16,-1),(100,'Wholesome',32,1),
 (102,'Floating_Cities',0,3),(103,'Pixel_Peeker_Polka_-_faster',16,-1),(105,'Fanfare_for_Space',16,1),(106,'Frost_Waltz',32,1),(107,'Carefree',16,0),(108,'The_Builder',16,1),(110,'Dreamy_Flashback',0,1),(111,'Hidden_Agenda',32,2),(112,'Monkeys_Spinning_Monkeys',16,0),(113,'Fairytale_Waltz',16,1),(115,'Hyperfun',48,-1),
 (116,'Investigations',16,2),(117,'Gaslamp_Funworks',16,1),(118,'Enchanted_Valley',0,2),(119,'Spy_Glass',32,2),(120,'Hidden_Agenda',48,2),(121,'Run_Amok',16,0),(122,'Carefree',48,0),(124,'Wholesome',16,1),
 (125,'Floating_Cities',32,3),(126,'Quirky_Dog',0,0),(127,'Investigations',32,2),(128,'Heroic_Age',32,1),(129,'Merry_Go',0,0),(130,'Sneaky_Adventure',16,1),(131,'Bittersweet',16,2),
 (132,'Pamgaea',16,1),(133,'Heroic_Age',48,1),(134,'Midnight_Tale',16,2),(135,'Carefree',0,0),(136,'Fluffing_a_Duck',0,0),(137,'Investigations',0,2),(138,'Magic_Escape_Room',16,1),(139,'Pixel_Peeker_Polka_-_faster',48,-1),(141,'Hyperfun',0,-1),(142,'Lightless_Dawn',0,3),(144,'Sneaky_Snitch',32,1),(145,'Heroic_Age',16,1),(146,'Investigations',16,2),(147,'Merry_Go',32,0)]
D2={78:4,85:3,111:3}   # lines where the tune changes in the middle, at this word
D3={78:('Quirky_Dog',48,0),85:('Heroic_Age',16,1),111:('Scheming_Weasel_faster',16,-1)}
SS=[i for i,*_ in SC]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1; last=i in (11,21,31,44,57,69,90,100,115,124,131)
    if i in D2: c=C(i,D2[i]); cue(m,a,c,ss=ss,g=g,fo=.04); m,ss,g=D3[i]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
