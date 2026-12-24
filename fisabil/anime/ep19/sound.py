# case 19 (Fleming's mould): effects on every move + music scene by scene.   python ep19/sound.py TL.json VOICEDIR   (run inside ep19/)
# The voice of this case: glass and jelly. Clinking dishes, soft bubbles, a puff of spores, a swaggering double bass for the germ gang, a bookcase machine that drips and rings.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def D(i): return B(i)-A(i)
def glass(t,g=.26,p=0,k=0): put(bell(1760*2**(k/12),.6,8),t,g,p);put(bell(2637*2**(k/12),.4,10),t+.01,g*.5,p);put(clack(1.9),t,g*.5,p)
def clinks(t,n,st=.12,g=.22): [glass(t+i*st,g*(.75+.25*(i%2)),-.5+(i*.618%1),(i*5)%7) for i in range(n)]
def bass(t,seq=(0,3,5,6),st=.22,g=.36): [put(sum(np.sin(2*np.pi*98*2**(s/12)*m*tt(st*1.5))*a for m,a in((1,1),(2,.4),(3,.15)))*np.exp(-tt(st*1.5)*7)*np.minimum(1,tt(st*1.5)/.008),t+i*st,g) for i,s in enumerate(seq)]   # the gang walks
def puff(t,g=.24,p=0): put(sweep(.35,[300,1400,500],.9,[0,1,0]),t,g,p);put(chirp(420,760,.18,5),t+.03,g*.4,p)
def soft(t,g=.2,f=(523.3,659.3,784)): chime(t,f,g)                       # the shy mould
def melt(t,d=.8,g=.3): put(chirp(330,90,d,1.6),t,g*.6);bubbles(t,d,g*.8)
def drip(t,g=.28,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def drips(t,n,d,g=.24): [drip(t+i*d/n,g*(.7+.3*(i%2)),-.5+(i*.618%1)) for i in range(n)]
def splash(t,g=.36,p=0): put(sweep(.5,[600,3600,900],1,[1,.5,0]),t,g,p);[put(chirp(700+140*i,1500+90*i,.05,12),t+.08+i*.05,g*.4,p) for i in range(5)]
def bricks(t,n,st=.16,g=.36): [(put(clack(.5+.06*(i%4)),t+i*st,g),put(thump(120,70,.12,20),t+i*st,g*.6)) for i in range(n)]
def whoosh(t,g=.3,d=.5): put(sweep(d,[400,2600,700],.8),t,g)
def pops(t,n,st=.09,g=.22,f=430): [put(pop(f+34*(i%12)),t+i*st,g,-.6+1.2*(i%10)/9) for i in range(n)]
def ping(t,g=.24,p=0): put(bell(1318.5,.5,7),t,g,p);put(bell(1975.5,.5,7),t+.09,g*.8,p)
def rise(t,d,g=.28): put(sweep(d,[300,1700],.5,[.1,1]),t,g)
def warm(t,d,g=.32,f=(196,246.9,293.7,392)): put(pad(list(f),d,.4,.8),t,g)
def dark(t,d,g=.28,f=(98,116.5,146.8)): put(pad(list(f),d,.3,.6),t,g)
def stamp(t,g=.6): put(impact(),t,g);put(clack(.42),t,g*.9);put(thump(130,60,.2,14),t,g*.8)
def snore(t,n=1,g=.2): [(put(sweep(.6,[180,420],1.1,[0,1,.6]),t+i*1.3,g),put(chirp(520,700,.4,2),t+.65+i*1.3,g*.4)) for i in range(n)]
def drum(t,n,st=.17,g=.36): [put(thump(180 if i%3 else 120,70 if i%3 else 50,.2,14),t+i*st,g*(1 if i%3==0 else .6)) for i in range(n)]
def sad(t,g=.22): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def doorbell(t,g=.36): put(bell(987.8,.9,4),t,g);put(bell(784,1.1,3.5),t+.26,g)
def hum(t,d,g=.2): servo(t,d,g*.7);drips(t+.1,max(2,int(d/.4)),d,g*.9);[put(clack(1.1+.2*(i%3)),t+i*.25,g*.5,(-1)**i*.4) for i in range(int(d/.25))]
def mice(t,n=4,st=.16,g=.18): [put(chirp(1500+120*(i%3),1900+90*(i%2),.06,10),t+i*st,g,-.6+1.2*(i%4)/3) for i in range(n)]
def snip(t,n=2,st=.22,g=.3): [(put(sweep(.09,[2400,4200],.5,[0,1,0]),t+i*st,g),put(clack(2.2),t+i*st+.07,g*.7)) for i in range(n)]
def tape(t,d,g=.24): [put(clack(2.2+.2*(i%3)),t+i*.05,g*(1-i*.05/d*.6)) for i in range(max(1,int(d/.05)))]
def count(t,d,g=.2): [put(clack(1.5+.8*i*.05/d),t+i*.05,g) for i in range(int(d/.05))]

# ===== scene 1: half the city has vanished
glass(.03,.34);whoosh(.1,.24,.7);t=C(0,4);soft(t,.28,(392,587.3,784,987.8));crowd(t,.8,.14)
crowd(A(1),1.0,.2);pops(A(1),10,.06);t=C(1,2);put(boing(.3,560),t,.22);glass(t+.1,.22)
put(boing(.3,480),A(2),.2);t=C(2,2);chime(t,(523.3,659.3,784,1046.5),.26);pops(t+.2,5)
warm(A(3),D(3),.24);t=C(3,2);whoosh(t,.34,.8);melt(t+.3,.8,.24)
windfx(A(4),D(4),.2);tick(A(4)+.2,3,.6,.2)
melt(A(5),1.0,.34);t=C(5,2);stamp(t,.3);dark(t,1.2,.3)
sting(A(6)+.03,.34);t=C(6,2);splash(t+.15,.3);bubbles(t+.3,.7,.24)
put(boing(.35,620),A(7),.26);t=C(7,2);bass(t,(0,3,5,6,5,3),.16);puff(t+.1,.2)
glass(A(8),.24);t=C(8,3);soft(t,.26);t=C(8,5);[puff(t+i*.14,.2,(-1)**i*.4) for i in range(3)]
put(boing(.3,700),A(9),.24);t=C(9,1);soft(t,.28,(784,659.3,523.3))
sting(A(10)+.03,.3);t=C(10,3);big(t,.3,(392,493.9,587.3,784));crowd(t,B(10)-t,.26)
crossed(C(11,3)+.2);ping(A(11)+.2,.2)
stamp(B(11)+.14,.6);big(B(11)+.18,.4,(392,493.9,587.3,784));bass(B(11)+.7,(0,3,5,6,7,6,5,3),.16,.4);clinks(B(11)+1.9,4,.1,.24)
# ===== scene 2: the untidy doctor
windfx(A(12),1.2,.16);[ring(A(12)+.4,1,.14)];t=C(12,5);clinks(t,5,.13,.2);t=C(12,7);ping(t,.24)
put(clack(.5),A(13),.36);t=C(13,2);clinks(t,6,.09,.24)
put(boing(.3,520),A(14),.24);t=C(14,2);pops(t,5,.1);put(clack(.7),t+.3,.3)
chime(A(15),(392,493.9,587.3,784),.28);t=C(15,2);whoosh(t,.3,.4);pops(t+.35,5,.07,.24)
glass(A(16)+.2,.26);t=C(16,2);[pops(t+i*.3,3+2*i,.05,.2) for i in range(3)]
put(boing(.3,600),A(17),.24);t=C(17,2);pops(t,6,.12,.24,520);soft(t+.5,.18)
put(clack(.42),A(18)+.1,.4);t=C(18,4);windfx(t,1.2,.2);[put(chirp(1700,1300,.12,6),t+.3+i*.3,.12,.5) for i in range(2)]
clinks(A(19),4,.16,.2);t=C(19,6);snore(t,1,.16);tick(t,3,.4,.18)
glass(A(20)+.1,.28);t=C(20,3);put(boing(.35,430),t,.24);t=C(20,5) if len(L[20]['words'])>5 else B(20)-.4;ping(t,.22)
put(boing(.3,540),A(21),.22);t=C(21,4);creak=lambda t,d=.4,g=.2:put(np.sign(np.sin(2*np.pi*np.cumsum(170*(1+.5*np.sin(np.pi*tt(d)/d)))/S))*np.sin(np.pi*tt(d)/d),t,g*.3);creak(t);bubbles(t+.3,.7,.2)
big(A(22)+.1,.24);crossed(C(22,2)-.05);t=C(22,4);soft(t,.18)
paper(A(23)+.1,.24);t=C(23,2);stamp(t+.2,.4);rise(t+.4,.6,.2)
# ===== scene 3: the city in the dish
zipup(A(24)+.1,.4,.26);t=C(24,3);warp(t,.8,.34)
put(boing(.35,760),A(25),.24);t=C(25,2);crowd(t,.8,.16);pops(t,6)
bass(A(26),(0,3,5,6,5,3),.17,.4);t=C(26,4);stamp(t,.34);t=C(26,6);clinks(t,5,.08,.2)
soft(A(27),.2);t=C(27,3);gulp(t+.2,.34);put(boing(.3,480),t+.4,.2)
chime(A(28),(784,987.8,1174.7),.24);t=C(28,2);bass(t,(0,-1,-3),.2,.36)
bass(A(29),(0,3,0,5),.18);t=C(29,2);put(chirp(300,900,.4,3),t,.3);put(pop(600),t+.42,.36);t=C(29,5);tick(t,5,.16,.2)
chime(A(30),(523.3,659.3,784,1046.5),.24);pops(A(30)+.4,4,.2)
pops(A(31),16,.07,.22);t=C(31,4);crowd(t,1.0,.24);bubbles(t,.8,.2)
zipup(A(32)+.1,.3,.2);t=C(32,4);drum(t,8,.13,.3);crowd(t,.9,.2)
dark(A(33),D(33),.3);t=C(33,4);put(chirp(1900,1500,.12,6),t+.3,.18);t=C(33,6);sad(t,.22);heart(t+.2,2,.3,.6)
# ===== scene 4: the empty circle
ping(A(34)+.1,.22);t=C(34,3);rise(t,.7,.24);soft(t+.6,.24,(587.3,784,1174.7))
melt(A(35),.7,.28);t=C(35,2);crowd(t,.7,.2);chime(t,(659.3,784,987.8),.22)
puff(A(36),.24);t=C(36,2);[put(sweep(.3,[500,1500,500],.6,[0,1,0]),t+i*.3,.2,(-1)**i*.4) for i in range(2)]
bass(A(37),(6,5,3,0),.2,.32);t=C(37,3);stamp(t+.2,.3);sad(t+.3,.18)
put(clack(.42),A(38)+.2,.4);put(clack(.42),A(38)+.42,.4);t=C(38,3);steps(t,3,.26,.24)
pops(A(39),3,.12,.2);t=C(39,3);put(boing(.3,640),t,.24)
glass(A(40)+.1,.2);t=C(40,3);puff(t,.26);t=C(40,5);rise(t,.8,.24);drips(t+.2,4,.8,.2)
crossed(A(41)+.04);t=C(41,2);creak(t);puff(t+.3,.2);t=C(41,4);drip(t+.1,.4);dark(t,1.0,.24)
# ===== scene 5: who let it in
sting(A(42)+.03,.3);t=C(42,2);put(boing(.35,360),t,.3);tick(t+.3,3,.2,.18)
[creak(A(43)+i*.35,.3,.24) for i in range(2)];t=C(43,2);[put(sweep(.12,[900,1700],.4,[0,1,0]),t+i*.18,.16) for i in range(4)]
sting(A(44)+.03,.3);t=C(44,2);put(boing(.4,300),t,.34);ping(t+.5,.24)
put(boing(.35,700),A(45),.26);t=C(45,2);soft(t,.2)
[put(sweep(.16,[900,3000],.8,[0,1,.2]),A(46)+.35+i*.6,.26) for i in range(2)];t=C(46,3);put(chirp(1500,300,.7,1.5),t,.24);t=C(46,7);splash(t+.04,.44)
put(boing(.4,240),A(47),.28);t=C(47,2);rise(t,.4,.2)
melt(A(48)+.1,.9,.3);t=C(48,4);[ (put(clack(.8),t+.2+i*.18,.3,-.4+.4*i),put(sweep(.16,[1200,2600,900],.6,[0,1,0]),t+.4+i*.3,.18)) for i in range(3)]
drips(A(49),5,.9,.26);t=C(49,3);splash(t,.36);splash(t+.4,.24);mice(t+.3,3,.12,.12)
put(clack(.6),A(50)+.2,.24);t=C(50,5);steps(t,4,.18,.34)
steps(A(51),5,.17,.34);t=C(51,3);clinks(t,6,.12,.2);[puff(t+.2+i*.3,.14) for i in range(2)]
put(boing(.4,760),A(52),.28);t=C(52,2);[creak(t+i*.12,.2,.16) for i in range(4)];pops(t+.1,4,.12)
puff(A(53),.36);pops(A(53)+.05,8,.05,.18,700);t=C(53,2);glass(t+.2,.16);put(boing(.3,520),t+.1,.2);t=C(53,5);windfx(t,1.2,.24);chime(t,(523.3,587.3,659.3,784,880),.2)
put(boing(.35,620),A(54),.24);t=C(54,2);[put(sweep(.22,[500,1100],1,[0,1,0]),t+i*.35,.2) for i in range(4)]
# ===== scene 6: the weather is an accomplice
clinks(A(55),4,.2,.22);t=C(55,3);[put(clack(.5),t+.06+i*.06,.24,-.6+1.2*(i%4)/3) for i in range(8)];stamp(t+.5,.3)
put(boing(.3,560),A(56),.24);t=C(56,1);windfx(t,1.2,.18);soft(t,.2,(440,554.4,659.3));gulp(t+.5,.24)
paper(A(57)+.2,.3);paper(A(57)+.8,.26);t=C(57,5);big(t+.3,.28);ping(t+.4,.2)
windfx(A(58),1.2,.2);soft(A(58)+.2,.2,(987.8,1174.7,1568));t=C(58,3);warm(t,1.2,.3);pops(t,6,.12)
[put(clack(1.2),A(59)+i*.1,.24,-.5+i*.12) for i in range(9)];t=C(59,3);windfx(t,1.0,.3);put(chirp(900,300,.9,1),t,.12);t=C(59,5);put(clack(.42),t+.6,.6);chime(t+.6,(784,987.8,1174.7),.26)
sting(A(60)+.03,.26);t=C(60,2);put(boing(.4,300),t,.24);[put(clack(.6),t+.2+i*.2,.26) for i in range(3)]
stamp(C(61,0),.28);stamp(C(61,1),.28);stamp(C(61,2),.28);t=C(61,3);creak(t+.2,.5,.3);t=C(61,6);[glass(t+i*.07,.22,(-1)**i*.5,-i) for i in range(7)];sad(t+.3,.2)
stars(A(62)+.2,5,.9,.13);t=C(62,3);[put(sweep(.2,[900,2600,900],.8,[0,1,0]),t+i*.25,.22,(-1)**i*.3) for i in range(4)];bubbles(t,1.0,.22)
put(boing(.35,680),A(63),.24);t=C(63,1);big(t,.4);crowd(t,B(63)-t,.24)
put(boing(.25,420),A(64),.16);t=C(64,3);rise(t,.6,.2);t=C(64,6);chime(t,(392,493.9,587.3,784,987.8),.3);warm(t,1.4,.28)
# ===== scene 7: the shy suspect speaks
put(clack(.42),A(65)+.05,.4);dark(A(65),1.0,.2);t=C(65,3);put(boing(.3,380),t,.24);pops(t+.2,4)
soft(A(66),.22);t=C(66,2);puff(t+.1,.24);soft(t+.3,.22,(784,987.8,1174.7))
[creak(A(67)+i*.4,.35,.26) for i in range(3)];t=C(67,5);drum(t,3,.5,.4);put(chirp(120,75,.8,2),t+.3,.3)
ping(A(68)+.1,.18);tick(A(68)+.3,3,.3,.18)
splash(A(69),.24);glass(A(69)+.1,.24);t=C(69,2);drips(t,6,D(69)*.6,.26)
glass(A(70)+.1,.2);t=C(70,3);bubbles(t,.8,.26);gulp(t+.4,.24)
put(boing(.35,300),A(71),.26);t=C(71,2);chime(t,(659.3,784,1046.5),.24);[put(clack(1.4),t+.3+i*.2,.2) for i in range(2)]
warm(A(72),D(72),.24);t=C(72,5);big(t,.55);stars(t+.2,6,.9,.15)
drips(A(73),6,1.6,.26);count(A(73)+.2,1.3,.12);t=C(73,4);rise(t,.8,.24);melt(t+.2,.7,.2)
soft(A(74),.2,(659.3,587.3,523.3));t=C(74,2);stamp(t,.3);big(t,.3);[whoosh(t+.2+i*.1,.16,.3) for i in range(3)]
# ===== scene 8: the wall
tick(A(75),4,.24,.22);t=C(75,3);warp(t,.9,.4)
stamp(A(76)+.02,.3);bass(A(76)+.1,(0,3,5),.16);t=C(76,2);bricks(t,5,.27,.36);t=C(76,5);bricks(t,8,.13,.34)
[creak(A(77)+i*.4,.35,.24) for i in range(3)];heart(A(77),3,.3,.4);t=C(77,4)+.25;put(impact(),t,.44);splash(t,.4);[put(clack(.5),t+.1+i*.06,.24,(-1)**i*.6) for i in range(9)]
[put(sweep(.25,[500,900],.3,[0,1,0]),A(78)+.1+i*.28,.2) for i in range(3)];put(boing(.45,240),A(78)+D(78)*.45,.36)
[(put(sweep(.2,[700,1700,700],.6,[0,1,0]),A(79)+i*.26,.2,(-1)**i*.5),put(clack(.9),A(79)+.14+i*.26,.24)) for i in range(max(2,int(D(79)/.26)))]
steps(A(80),4,.2,.24,1.1);t=C(80,2);zipup(t+.1,.3,.28);put(pop(620),t+.35,.4);stars(t+.4,4,.6,.13)
put(clack(.5),A(81)+.3,.4);t=C(81,2);[put(boing(.4,260-30*i),t+i*.35,.28) for i in range(3)];put(sweep(.5,[400,1200],.4),t,.2)
[put(sweep(.4,[300,800,300],.5,[0,1,0]),A(82)+.1+i*.45,.24) for i in range(3)];put(boing(.35,340),A(82)+.6,.2)
put(chirp(120,240,D(83)*.5,1),A(83),.3);t=C(83,2);[creak(t+i*.2,.2,.2) for i in range(4)];put(boing(.3,420),t+.3,.2)
sting(A(84)+.02,.34);splash(A(84)+.2,.34);t=C(84,2);steps(t,5,.13,.34);t=C(84,4);steps(t,6,.12,.34);[put(boing(.25,400+90*i),t+i*.2,.24) for i in range(3)]
put(boing(.3,520),A(85),.22);t=C(85,2);bubbles(t,.8,.24);sad(t+.2,.2)
ping(A(86)+.1,.2);t=C(86,4);warm(t,1.6,.26);[put(boing(.25,500-40*i),t+.2+i*.4,.18) for i in range(3)]
chime(A(87),(587.3,784,987.8),.24);t=C(87,3);[put(boing(.4,300+60*(i%2)),t+i*.6,.32) for i in range(2)];stars(t+.2,4,.8,.13)
# ===== scene 9: ten sleeping years, then three men
drips(A(88),4,1.4,.26);glass(A(88)+.1,.18);t=C(88,4);put(chirp(420,140,.8,1.4),t,.26);bubbles(t+.2,.7,.2)
strokes(A(89)+.1,6,.9,.24);t=C(89,3);steps(t,7,.18,.22);sad(t+.4,.16)
snore(A(90)+.1,1,.24);t=C(90,2);[put(clack(1.0+.06*i),t+i*(B(90)-t+.4)/10.5,.28) for i in range(10)];windfx(t,1.2,.16)
bass(A(91),(0,3,5,6,7),.15,.4);t=C(91,3);crowd(t,1.2,.24);big(t,.3)
paper(A(92)+.3,.34);puff(A(92)+.6,.2);t=C(92,4);stamp(t,.4);t=C(92,5);stamp(t,.4);chime(t+.1,(587.3,784,987.8),.24)
zap(A(93)+.1,.5,.2);put(clack(.5),A(93)+.5,.36);t=C(93,2);[put(clack(.7+.2*i),t+i*.16,.3,(-1)**i*.5) for i in range(6)];put(boing(.3,420),t+.6,.24);hum(t+.9,.7,.2)
chime(A(94),(523.3,659.3,784,1046.5),.28);t=C(94,3);put(bell(196,1.2,3),t+.2,.3);drip(t+.7,.3)
put(boing(.35,640),A(95),.24);t=C(95,2);pops(t,6,.13,.24)
# ===== scene 10: a bed for the mould, a machine from a bookcase
dark(A(96),D(96),.34);windfx(A(96),1.4,.2);t=C(96,3);put(clack(.5),t+.2,.3);mice(t+.4,3,.14,.14);sad(t+.6,.16)
[put(clack(.8+.1*(i%3)),A(97)+.1+i*.18,.34,-.6+.3*i) for i in range(5)];t=C(97,5);[put(bell(880-60*i,.4,9),t+.1+i*.14,.2,-.5+.2*i) for i in range(6)]
put(boing(.3,480),A(98),.22);t=C(98,2);crossed(t);[put(boing(.25,620),t+.3+i*.25,.2) for i in range(2)]
[put(sweep(.14,[1500,3000,1500],.6,[0,1,0]),A(99)+i*.18,.2,(-1)**i*.3) for i in range(5)];stars(A(99)+.3,4,.6,.13);soft(C(99,2),.18)
bricks(A(100),4,.3,.3);t=C(100,3) if len(L[100]['words'])>4 else A(100)+.8;doorbell(t+.2,.34);t=C(100,5);hum(t,B(100)-t+.3,.3);chime(t,(392,523.3,659.3),.22)
soft(A(101),.24,(523.3,659.3,784,880));t=C(101,4);big(t,.5);crowd(t,1.0,.3);[put(sweep(.05,[2600,1500],.9,[1,.4,0]),t+.4+i*.06,.18,math.sin(i*1.7)*.8) for i in range(12)]
put(chirp(200,700,D(102)*.55,1),A(102),.2);bubbles(A(102),D(102)*.6,.34);count(A(102)+.1,D(102)*.5,.14);t=C(102,4);heart(t,2,.3,.6);drip(t+.5,.24)
splash(A(103)+.1,.34);t=C(103,2);glass(t+.15,.34,0,5);put(boing(.3,700),t+.4,.2)
# ===== scene 11: the night of the eight mice
dark(A(104),D(104),.34,(110,130.8,164.8));tick(A(104),4,.4,.2);t=C(104,3);[put(pop(520+40*i),t+i*.09,.3,-.6+1.2*(i%4)/3) for i in range(8)]
sad(A(105)+.1,.18);t=C(105,2);[drip(t+.1+i*(B(105)-t)/4,.4,-.6+.4*i) for i in range(4)]
put(boing(.25,560),A(106),.16);mice(A(106)+.2,3,.24,.12);t=C(106,3);heart(t,3,.36,.4)
tick(A(107),4,.5,.24);snore(A(107)+.9,1,.14);t=C(107,4);tick(t,6,.2,.3);warp(t+.2,.9,.16)
warm(A(108),1.4,.3,(220,277.2,329.6,440));t=C(108,2);[put(boing(.25,520+60*(i%3)),t+i*.17,.24,-.6+.4*(i%4)) for i in range(8)];mice(t+.2,8,.14,.2);chime(t,(523.3,659.3,784,1046.5),.3);t=C(108,6);dark(t,.9,.2);ping(t+.3,.24)
big(A(109)+.03,.6);crowd(A(109),D(109),.36);t=C(109,2);stars(t,6,.9,.18);drum(t,6,.13,.34)
steps(A(110),6,.22,.34);[put(chirp(784*2**(s/12),784*2**(s/12)*1.02,.13,6),A(110)+.2+i*.2,.16) for i,s in enumerate((0,4,7,4,9,7))];t=C(110,4);put(boing(.4,460),t,.34);put(sweep(.3,[600,2400],.5),t,.2)
put(boing(.35,560),A(111),.24);[put(sweep(.12,[900,2000,900],.6,[0,1,0]),A(111)+.4+i*.25,.18) for i in range(3)]
# ===== scene 12: the first patient
warm(A(112),D(112),.24);t=C(112,4);[ping(t+i*(B(112)-t)/4,.22,-.4+.25*i) for i in range(4)]
[drip(A(113)+i*.42,.34-.08*i) for i in range(3)];t=C(113,3);dark(t,1.6,.4,(98,116.5,146.8));put(bell(392,1.6,2),t+.2,.24)
sad(A(114)+.1,.24)
stamp(A(115)+.05,.24);t=C(115,4);put(chirp(110,190,.6,1),t,.3);stamp(t+.7,.4)
warp(A(116),.9,.24);ping(A(116)+.5,.18);put(sweep(.25,[400,1300,500],1,[0,1,0]),C(116,5),.34);put(boing(.2,340),C(116,6),.28);pops(C(116,7),4,.08,.28)
put(boing(.35,700),A(117),.24);t=C(117,4);whoosh(t+.1,.3,.6);put(clack(.42),t+.9,.44)
# ===== scene 13: the golden melon
crowd(A(118),D(118),.24);pops(A(118),5,.14);t=C(118,3);rise(t,.8,.34);drum(t,5,.15,.34);t=C(118,5);big(t,.75);stars(t+.2,6,.9,.18);crowd(t,.9,.3)
ping(A(119)+.2,.24);t=C(119,3);chime(t,(392,523.3,659.3,784,1046.5),.36);warm(t,1.2,.3)
soft(A(120),.24);t=C(120,2);[creak(t+.1+i*.25,.24,.24) for i in range(2)];stamp(t+.75,.44)
count(A(121),.9,.2);pops(A(121),12,.06);t=C(121,3);rise(t,.8,.3);t=C(121,5);big(t,.7);put(impact(),t,.4)
[glass(A(122)+i*.12,.2,math.sin(i*1.7)*.7,(i*3)%8) for i in range(max(4,int((C(122,3)-A(122))/.12)))];t=C(122,3);whoosh(t,.3,.7);[puff(t+.3+i*.16,.16,(-1)**i*.5) for i in range(5)];chime(t+.4,(523.3,659.3,784,1046.5),.26)
put(boing(.35,620),A(123),.24);t=C(123,2);put(boing(.6,260),t+.3,.2);soft(t+.5,.18)
warm(A(124),D(124),.28,(174.6,220,261.6,349.2));t=C(124,4);[put(chirp(1700,1400,.1,7),t+i*.26,.14,.5) for i in range(3)];puff(t+.3,.18);t=C(124,6);glass(t+.1,.28);chime(t+.2,(523.3,659.3,784),.26)
# ===== scene 14: the boss comes back
dark(A(125),D(125),.44);put(chirp(70,180,.9,1.2),A(125),.34);bubbles(A(125),.9,.24);t=C(125,4);paper(t+.1,.24);bass(t,(0,3,5,6),.16,.36)
[put(bell(520,.4,9),A(126)+.18+i*.52,.24) for i in range(3)];[put(clack(.5),A(126)+.18+i*.52,.36) for i in range(3)];t=C(126,4);snip(t+.35,1,.2,.5);stamp(t+.45,.36)
put(boing(.25,360),A(127),.16);t=C(127,3);big(t,.4,(392,493.9,587.3,784));crowd(t,1.2,.34)
drip(A(128)+.45,.36);pops(A(128)+.7,5,.09,.2);t=C(128,4);drum(t,8,.17,.44);[put(clack(.5),t+.1+i*.39,.3) for i in range(3)]
put(sweep(.3,[900,1900],.6,[0,1,.4]),A(129)+.1,.16);t=A(129)+D(129)*.62;put(sweep(.3,[3000,900],1,[1,.5,0]),t,.36);put(thump(200,90,.2,14),t,.3)
crossed(A(130)+.06);t=C(130,3) if len(L[130]['words'])>6 else A(130)+.8;put(boing(.45,220),t,.3);t=C(130,4);[put(boing(.25,520),t+.2+i*.75,.26) for i in range(2)]
chime(A(131),(523.3,659.3,784),.26);[put(pop(620+30*i),A(131)+.35+i*.12,.24) for i in range(6)];t=C(131,4);crossed(t+.2);t=C(131,6);[drip(t+.1+i*.1,.34) for i in range(3)]
put(boing(.4,420),A(132),.24);sad(A(132)+.3,.2);t=C(132,2);drips(t,4,1.2,.2)
# ===== scene 15: whose medal
tape(A(133),D(133)*.45,.24);t=C(133,3);big(t,.5);crowd(t,B(133)-t,.4)
[put(clack(.6+.05*(i%6)),A(134)+i*.04,.24,-.7+1.4*(i%6)/5) for i in range(18)];t=C(134,3);crowd(t,B(134)-t,.4);chime(t,(392,523.3,659.3,784,1046.5),.32);warm(t,1.6,.3)
whoosh(A(135),.24,.6);soft(A(135)+.3,.22);t=C(135,3);put(clack(.7),t+.1,.24);sad(t+.3,.16)
[stamp(A(136)+.15+i*.3,.3) for i in range(3)];[put(bell(1046.5+130*i,.7,5),A(136)+.2+i*.3,.22) for i in range(3)];t=C(136,4);glass(t+.4,.34);put(boing(.3,380),t+.6,.22)
stamp(A(137)+.03,.4);t=C(137,1);hum(t,B(137)-t+.2,.24)
[put(bell(261.6*m,2.0,2),A(138)+.1,.26/m) for m in (1,1.5,2)];t=C(138,2);whoosh(t,.24,.3);crowd(t+.3,.8,.24);t=C(138,3);count(t,.9,.18);big(t+.9,.44)
clinks(A(139),5,.32,.24);[put(clack(.5),A(139)+.4+i*.35,.24) for i in range(4)];t=C(139,5);rise(t,.7,.26);ping(t+.7,.24)
paper(A(140)+.1,.3);stamp(A(140)+.5,.7);t=C(140,2);put(bell(1244.5,.5,7),t,.3);put(clack(.5),t+.1,.3);t=C(140,4);big(t,.5);stars(t+.2,6,.9,.18)
ping(A(141)+.1,.2);t=C(141,3);creak(t,.4,.34);soft(t+.3,.2,(311.1,370,440));bubbles(t+.4,.7,.2)
[put(boing(.22,600+40*i),A(142)+i*.22,.24) for i in range(4)];t=C(142,3);sting(t,.34);creak(t+.2,.4,.24);puff(t+.5,.24)
[put(pop(520+90*i),A(143)+.2+i*.22,.36,-.5+.34*i) for i in range(4)];ping(A(143)+1.1,.24)
# ===== scene 16: a ball that will not open
dark(A(144),C(144,3)-A(144),.34,(110,130.8,164.8));t=C(144,3);put(bell(146.8,2.2,2),t+.05,.5);stamp(t+.1,.4);warm(t+.2,1.4,.24)
put(boing(.35,700),A(145),.26);t=C(145,2);[creak(t+i*.22,.2,.24) for i in range(4)];put(boing(.4,260),t+.95,.2)
[(put(clack(.7+.1*(i%3)),A(146)+i*.09,.24,(-1)**i*.5),put(thump(130,70,.1,20),A(146)+i*.09,.24)) for i in range(int((C(146,5)-A(146))/.09))];t=C(146,5);[creak(t+i*.25,.25,.24) for i in range(3)];stamp(t+.8,.34)
[put(bell(196,.5,6),A(147)+.2+i*.35,.34) for i in range(3)]
t=C(148,0);put(pop(300),t+.1,.6);whoosh(t+.1,.4,.5);t=C(148,2);ping(t+.1,.24);t=C(148,5);[put(pop(480+60*i),t+.1+i*.2,.24) for i in range(3)];tick(t,3,.3,.2);t=C(148,8);crossed(t+.15);gulp(t+.3,.2)
soft(A(149),.24,(523.3,659.3,784));t=C(149,2);chime(t,(784,659.3,523.3,392),.3);snore(B(149)+.4,2,.22)

# ===== music
SC=[(0,'Dream_Catcher',0,2),(1,'Quirky_Dog',0,0),(3,'Lightless_Dawn',0,3),(6,'Hidden_Agenda',0,2),(7,'Scheming_Weasel_faster',0,-1),(8,'Sneaky_Snitch',0,1),(10,'Run_Amok',0,0),(11,'Investigations',0,2),
 (12,'Gaslamp_Funworks',0,1),(14,'Fluffing_a_Duck',0,0),(15,'Carefree',0,0),(18,'Secret_of_Tiki_Island',0,1),(19,'Midnight_Tale',0,2),(21,'Monkeys_Spinning_Monkeys',0,0),(22,'Investigations',32,2),
 (24,'Magic_Escape_Room',0,1),(26,'Hyperfun',0,-1),(28,'Mischief_Maker',0,1),(30,'Merry_Go',0,0),(31,'Pixel_Peeker_Polka_-_faster',0,-1),(33,'Bittersweet',0,2),
 (34,'Spy_Glass',0,2),(37,'Sneaky_Adventure',0,1),(39,'Fluffing_a_Duck',32,0),(40,'Hidden_Agenda',32,2),
 (42,'Scheming_Weasel_faster',32,-1),(44,'Sneaky_Snitch',32,1),(46,'Run_Amok',32,0),(48,'Heroic_Age',0,1),(49,'Quirky_Dog',32,0),(50,'The_Builder',0,1),(52,'Mischief_Maker',32,1),(53,'Fairytale_Waltz',0,1),(54,'Monkeys_Spinning_Monkeys',32,0),
 (55,'Investigations',48,2),(56,'Secret_of_Tiki_Island',32,1),(57,'Magic_Escape_Room',32,1),(58,'Frost_Waltz',0,1),(60,'Hidden_Agenda',48,2),(61,'Spy_Glass',32,2),(62,'Carefree',32,0),(64,'Dreamy_Flashback',0,1),
 (65,'Wholesome',0,1),(67,'Comic_Hero',0,-1),(69,'Merry_Go',32,0),(71,'Fluffing_a_Duck',48,0),(72,'Fanfare_for_Space',0,1),(74,'Hyperfun',32,-1),
 (75,'Spy_Glass',48,2),(76,'The_Builder',32,1),(78,'Quirky_Dog',48,0),(79,'Gaslamp_Funworks',32,1),(80,'Sneaky_Snitch',48,1),(82,'Monkeys_Spinning_Monkeys',48,0),(83,'Scheming_Weasel_faster',48,-1),(84,'Run_Amok',48,0),(85,'Midnight_Tale',32,2),(86,'Wholesome',32,1),(87,'Merry_Go',48,0),
 (88,'Bittersweet',32,2),(90,'Dream_Catcher',32,2),(91,'Hyperfun',48,-1),(92,'Heroic_Age',32,1),(93,'The_Builder',48,1),(95,'Carefree',48,0),
 (96,'Lightless_Dawn',32,3),(97,'Mischief_Maker',48,1),(98,'Fluffing_a_Duck',16,0),(100,'Gaslamp_Funworks',48,1),(101,'Pamgaea',0,1),(102,'Sneaky_Adventure',32,1),(103,'Quirky_Dog',16,0),
 (104,'Midnight_Tale',48,2),(106,'Hidden_Agenda',16,2),(107,'Dreamy_Flashback',32,1),(108,'Enchanted_Valley',0,2),(109,'Pixel_Peeker_Polka_-_faster',32,-1),(110,'Monkeys_Spinning_Monkeys',16,0),
 (112,'Wholesome',48,1),(113,'Bittersweet',48,2),(115,'Heroic_Age',48,1),(116,'Magic_Escape_Room',48,1),(117,'Fluffing_a_Duck',24,0),
 (118,'Merry_Go',16,0),(119,'Fairytale_Waltz',32,1),(120,'Comic_Hero',32,-1),(122,'Pamgaea',32,1),(123,'Carefree',16,0),(124,'Enchanted_Valley',32,2),
 (125,'Lightless_Dawn',16,3),(126,'Scheming_Weasel_faster',16,-1),(127,'Investigations',16,2),(128,'Run_Amok',16,0),(129,'Quirky_Dog',64,0),(130,'Hyperfun',16,-1),(131,'Wholesome',16,1),(132,'Sneaky_Snitch',16,1),
 (133,'Fanfare_for_Space',32,1),(135,'Mischief_Maker',16,1),(137,'The_Builder',16,1),(138,'Heroic_Age',16,1),(139,'Dreamy_Flashback',48,1),(140,'Fanfare_for_Space',16,1),(141,'Sneaky_Adventure',16,1),(143,'Carefree',64,0),
 (144,'Hidden_Agenda',64,2),(145,'Monkeys_Spinning_Monkeys',64,0),(146,'Run_Amok',48,0),(147,'Midnight_Tale',64,2),(148,'Spy_Glass',16,2),(149,'Fairytale_Waltz',48,1)]
D2={118:5,121:5,140:4}
D3={118:('Fanfare_for_Space',48,1),121:('Pixel_Peeker_Polka_-_faster',16,-1),140:('Pamgaea',16,1)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
