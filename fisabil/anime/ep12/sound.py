# case 12 (Ahmed Zewail, Iodine, Sodium, the horse, the student): effects on every move + music scene by scene.   python ep12/sound.py TL.json VOICEDIR   (run inside ep12/)
# Tunes: the crime (Hidden Agenda, Spy Glass), the horse (Run Amok, Gaslamp Funworks), the boy (Carefree, Pamgaea), the lab (Magic Escape Room, Investigations), the small clock (Frost Waltz, Floating Cities),
#        two roads (Sneaky Adventure, The Builder), the rope (Hyperfun, Heroic Age), Sodium and Iodine (Merry Go, Scheming Weasel), the eye (Enchanted Valley), the prize (Fanfare, Wholesome, Dreamy Flashback)
# The voice of this case: clockwork and light. Time ticks, the laser rings like a glass bell, the rope between the atoms creaks and sings, hooves drum.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def shut(t,g=.5,p=0): put(clack(1.3),t,g,p);put(clack(.7),t+.07,g*.8,p);put(sweep(.25,[5200,1800],.4),t+.02,g*.3,p)
def bulb(t,g=.4,p=0): put(sweep(.16,[7000,3000],.6,[1,.5,0]),t,g,p);put(thump(220,90,.14,16),t,g*.7,p);put(bell(2093,.5,9),t+.02,g*.2,p)
def hoof(t,n=6,st=.42,g=.4):                                                                                                        # a gallop: three beats and a flight
    for i in range(n): [put(thump(150-10*j,80,.09,24),t+i*st+j*.075,g*(.8+.2*(j==2)),(-1)**j*.25) for j in range(3)]
def neigh(t,g=.24): q=tt(.7);put(np.sin(2*np.pi*np.cumsum(900-380*q/.7+90*np.sin(2*np.pi*13*q))/S)*np.minimum(1,np.minimum(q/.05,(.7-q)/.3)),t,g);put(sweep(.4,[1800,700],.9),t+.45,g*.6)
def snort(t,g=.26): put(sweep(.28,[1300,500],1.0,[1,.4,0]),t,g)
def las(t,f=1568,g=.24,p=0): put(bell(f,.7,6),t,g,p);put(sweep(.18,[6500,2500],.4,[1,.3,0]),t,g*.7,p)                                 # one flash of laser light
def amb(t,g=.26,p=-.3): las(t,1046.5,g,p)
def mint(t,g=.26,p=.3): las(t,1568,g,p)
def hum(t,d,g=.16): q=tt(d);put((np.sin(2*np.pi*220*q)+.5*np.sin(2*np.pi*331*q))*np.minimum(1,np.minimum(q/.2,(d-q)/.2)),t,g*.4)
def creak(t,d,g=.24): q=tt(d);put(np.sign(np.sin(2*np.pi*np.cumsum(26+50*q/d)/S))*np.sin(2*np.pi*np.cumsum(260+420*q/d)/S)*np.minimum(1,np.minimum(q/.05,(d-q)/.05)),t,g*.5)   # the rope is pulled
def twang(t,f=300,g=.28,p=0): put(boing(.45,f),t,g,p);put(bell(f*2,.5,8),t,g*.4,p)
def crack(t,g=.5): put(impact(),t,g);put(clack(2.2),t,g);put(clack(1.4),t+.03,g*.8);put(sweep(.3,[6000,900],.8,[1,.3,0]),t,g*.6);twang(t+.05,180,g*.5)
def clockw(t,d,g=.2,n=None): tick(t,n or max(2,int(d/.22)),d,g)
def fast(t,d,g=.16): [put(clack(2.2+.3*(i%2)),t+d*(1-(1-i/int(d*18))**.6),g,(-1)**i*.3) for i in range(int(d*18))]
def pencil(t,n,st=.12,g=.22): [put(sweep(.09,[4200,2600],.4,[0,1,0]),t+i*st,g,(-1)**i*.3) for i in range(n)]
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def yell(t,n=2,g=.2,f=700): [put(chirp(f+90*i,f*1.5+90*i,.1,4),t+i*.14,g,.2) for i in range(n)]
def huff(t,g=.24): put(sweep(.3,[1600,600],.8,[1,.4,0]),t,g)
def latch(t,g=.42,p=0): put(clack(.8),t,g,p);put(bell(880,.4,9),t+.02,g*.3,p)
def lampon(t,g=.4): put(clack(1.5),t,g);put(sweep(.4,[300,2200],.4),t,g*.4)
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def fire(t,d,g=.24): hissfx(t,d,g*.6);[put(clack(1.8+.3*(i%3)),t+i*.11,g*.5,math.sin(i*2)*.5) for i in range(int(d/.11))]
def tele(t,n=2,g=.3): [put(bell(f,.12,14),t+i*.05+j*.62,g*.6) for j in range(n) for i,f in enumerate((1318.5,1568)*4)]                 # an old telephone
def run(t,n=8,st=.11,g=.26): [put(clack(1.1+.1*(i%2)),t+i*st,g,(-1)**i*.4) for i in range(n)]
def ice(t,g=.3,p=0): put(bell(2637,.3,14),t,g,p);put(clack(2.4),t,g*.6,p)
def projector(t,d,g=.16): [put(clack(1.9),t+i*.062,g,-.2) for i in range(int(d/.062))]
def splash(t,g=.4): put(sweep(.35,[2600,700],.9,[1,.5,0]),t,g);bubbles(t+.1,.7,g*.6)
def curtain(t,g=.34): put(sweep(.8,[500,1700,800],.7),t,g)
def dots(t,n,st=.09,g=.2,f=784): [put(bell(f*2**((i*7%12)/12),.4,9),t+i*st,g,-.5+(i%6)*.2) for i in range(n)]

# ===== scene 1: a crime nobody saw
put(impact(),.02,.5);put(sweep(.5,[600,2400],.5),.05,.26);twang(W(0,2)-.03,392,.26);purr(W(0,3),523.3,.2)
paper(A(1),.3);crack(W(1,1)-.05,.6);put(chirp(500,180,.5,3),W(1,2),.24)
put(boing(.3,520),A(2),.26);[put(chirp(110,75,.6,2),W(2,3)+i*.7,.24) for i in range(2)];twang(B(2)-.1,300,.2)
put(chirp(1800,900,.12,6),W(3,3)-.04,.26);warp(W(3,4)-.1,1.3,.34);fast(W(3,5),1.4,.2)
[put(pop(480+40*i),A(4)+i*.17,.22,-.4+.1*i) for i in range(6)];put(boing(.35,260),B(4)-.05,.26)
yell(A(5),2,.22);put(thump(110,60,.2,12),W(5,2)-.03,.44,-.4)
yell(A(6),2,.24,560);put(thump(110,60,.2,12),W(6,2)-.03,.44,.4)
lampon(A(7)-.02,.4);put(clack(.6),W(7,1),.36);put(sweep(.6,[400,1400],.6),W(7,1),.24)
drip(W(8,2)-.05,.26);shut(W(8,5)-.05,.44);put(chirp(900,200,.4,3),B(8)-.2,.22)
put(sweep(.6,[400,2600],.4),A(9),.3);hum(A(9),B(9)-A(9),.2);c=C(9,3);amb(c+.3);mint(c+.5);bulb(c+.55,.4)
put(boing(.35,440),A(10)+.05,.26);purr(W(10,3),659.3,.16)
put(sweep(.5,[500,2200],.5),A(11),.26);clockw(W(11,2)-.05,.7,.24,4);put(clack(.4),W(11,3)+.1,.6);sting(W(11,3)+.1,.32)
[put(clack(.7+.06*i),W(12,i)-.03,.45) for i in range(3)];put(impact(),W(12,2)-.05,.45);big(B(12)+.12,.7);bulb(B(12)+.2,.4);fast(B(12)+.4,1.0,.18)
# ===== scene 2: two photographs and nothing between them
paper(A(13),.3);put(clack(.7),W(13,2)-.03,.4,-.4);put(clack(.7),W(13,4)-.03,.4,.4)
purr(W(14,1),587.3,.2);put(thump(90,50,.3,10),W(14,4)-.03,.5);put(chirp(500,160,.5,3),W(14,5),.24)
flap(W(15,1)-.1,8,.3);put(sweep(.6,[400,2400],.5),W(15,1),.26);put(boing(.3,520),B(15)-.05,.24)
put(clack(.8),A(16),.3);put(sweep(.3,[900,2600],.5),W(16,2)-.05,.24);sting(W(16,5)-.05,.3)
put(boing(.4,300),A(17)+.05,.28);purr(W(17,2),523.3,.2)
steps(A(18),4,.34,.34,.6);put(sweep(.4,[700,2400],.5),W(18,3)-.05,.26)
bubbles(A(19),1.4,.24);put(chirp(200,420,.5,2.4),W(19,1),.24)
hissfx(A(20),.8,.2);put(chirp(300,180,.4,3),W(20,1)-.05,.22);fire(C(20,2),1.0,.36);put(chirp(160,460,.8,1.6),C(20,4)+.05,.3);put(pop(300),B(20)-.05,.34)
latch(W(21,1)-.03,.38,-.5);latch(W(21,3)-.03,.38,.5);put(clack(.4),W(21,4)-.03,.6);put(pad([73.4,110,130.8],1.5,.05,.9),W(21,5)-.05,.4)
# ===== scene 3: does a horse fly?
crowd(A(22),B(22)-A(22),.28);[yell(A(22)+.2+i*.5,2,.18,520+80*i) for i in range(4)]
hoof(A(23),5,.42,.46);windfx(A(23),1.8,.16);put(boing(.35,440),B(23)-.05,.24)
neigh(A(24)-.02,.24);snort(W(24,3)-.1,.26)
flap(A(25)+.1,12,.3);put(boing(.35,360),B(25)-.05,.24)
[put(clack(.6+.05*i),A(26)+.1+i*.17,.4,-.4+.25*i) for i in range(4)];put(sweep(.5,[400,2600],.5),W(26,2)-.05,.34);purr(W(26,3),659.3,.2);put(thump(110,60,.25,12),B(26)-.12,.5)
hoof(A(27),2,.36,.46);windfx(A(27),1.0,.24);c=C(27,4);latch(c+.05,.4);chime(W(27,6),(523.3,659.3,784),.18)
[put(clack(.8+.04*(i%4)),A(28)+.05+i*.11,.32,-.6+.1*i) for i in range(12)];c=C(28,4);[put(bell(880*2**((i*2%12)/12),.4,9),c+.05+i*.1,.2,-.5+.1*i) for i in range(10)]
hoof(A(29),4,.4,.44);[(put(bell(1174.7,.2,14),A(29)+.3+i*.22,.2,-.5+.15*i),shut(A(29)+.33+i*.22,.3,-.5+.15*i)) for i in range(7)]
hoof(A(30),4,.4,.34);[bulb(A(30)+.2+i*.5,.3,.5) for i in range(3)];snort(B(30)-.1,.24)
put(sweep(.3,[800,2600],.5),A(31),.26);pencil(W(31,1)-.05,3,.1,.3);purr(W(31,1)+.2,659.3,.22)
neigh(A(32)-.02,.22);crowd(W(32,3),1.0,.3);big(W(32,4)-.04,.4)
[put(clack(1.2),A(33)+.05+i*.1,.22) for i in range(16)];chime(W(33,3),(523.3,659.3,784,987.8),.18)
# ===== scene 4: the boy
run(A(34),12,.1,.24);put(boing(.35,520),B(34)-.05,.24)
windfx(A(35),2.0,.1);[drip(A(35)+.3+i*.6,.16,(-1)**i*.5) for i in range(3)];[put(pop(560+60*i),W(35,6)+i*.18,.24,-.3+.2*i) for i in range(4)]
put(pop(520),W(36,2)-.05,.3);fire(W(36,3),1.0,.3)
put(clack(.5),A(37),.4);steps(A(37)+.1,5,.2,.3,.8);c=C(37,3);[put(bell(1568+130*i,.4,9),c+.05+i*.07,.2,-.4+.2*i) for i in range(5)];steps(c+.1,4,.2,.28,.9)
put(boing(.4,300),A(38)+.05,.28);fire(A(38),.8,.16)
hissfx(A(39),1.2,.24);bubbles(A(39)+.1,1.0,.22);c=C(39,4);put(sweep(.25,[1200,6500],.8),c+.12,.34);fire(c+.35,.8,.24)
c=C(40,2);put(sweep(.6,[300,2200],.9),A(40)+.05,.5);put(impact(),A(40)+.05,.5);fire(A(40)+.1,.9,.4);put(boing(.4,220),c+.1,.28);huff(c+.4,.22)
sting(A(41),.36);put(thump(120,60,.2,12),A(41)+.05,.5);[put(clack(.6),W(41,k)-.03,.36,p) for k,p in ((4,-.4),(6,.4))]
put(sweep(.8,[500,1700],.5),A(42)+.1,.26);put(clack(.7),B(42)-.1,.36)
put(boing(.35,420),A(43)+.05,.22);put(clack(.4),W(43,2)-.05,.5);put(chirp(300,140,.3,4),W(43,2),.26)
paper(W(44,3)-.15,.4);big(W(44,3)-.03,.44);crowd(W(44,3),1.2,.16)
put(pad([110,164.8,220,277.2],B(45)-A(45)+.2,.3,.6),A(45),.3);chime(W(45,1),(440,554.4,659.3,880),.18)
# ===== scene 5: California
steps(A(46),7,.24,.32,.6);c=C(46,4);hum(c,1.4,.3);put(sweep(1.4,[400,1400,900],.7),c,.34)
big(A(47)+.1,.34);put(sweep(1.4,[300,900,300],.7),A(47)+.3,.24)
put(clack(.4),A(48),.44);chime(W(48,2),(523.3,659.3,784),.18);c=C(48,3);servo(c,1.4,.3);put(bell(784,.8,5),c+1.3,.24)
put(sweep(.2,[1800,600],.6),A(49)+.38,.28,-.4);put(pop(300),A(49)+.55,.36,-.4);put(sweep(.2,[1800,600],.6),A(49)+.78,.28,.4);put(pop(340),A(49)+.95,.36,.4);c=C(49,4);put(chirp(140,220,.6,3),c,.24);[put(chirp(900+120*i,1300+90*i,.07,7),c+.3+i*.12,.16,.5) for i in range(5)]
put(sweep(.25,[1800,700],.6),A(50),.26);put(pop(420),A(50)+.25,.34);stars(A(50)+.4,7,1.2,.12)
hum(A(51),W(51,3)-A(51),.24);put(chirp(900,300,.5,3),W(51,3)-.5,.24);zap(W(51,3),.9,.3);put(chirp(420,170,.5,3),B(51)-.1,.26)
[put(chirp(1100+100*i,1500,.07,7),A(52)+.5+i*.25,.16,-.3+.3*i) for i in range(3)];put(chirp(300,900,.7,2),W(52,3)-.1,.26);t=B(52)-.06;put(sweep(.5,[5200,900],1.0,[1,.6,0]),t,.8);put(impact(),t,.5);put(thump(200,70,.3,10),t,.6)
twang(A(53),392,.22);creak(W(53,4)-.3,.45,.3);crack(W(53,4)+.18,.4)
paper(A(54),.32);[put(pop(430+50*i),A(54)+.3+i*.1,.26,-.4+.16*i) for i in range(6)]
[(put(sweep(.4,[900,4200,900],.6,[0,1,0]),A(55)+.05+i*.59,.4,(-1)**i*.5),run(A(55)+.05+i*.59,5,.06,.22),shut(A(55)+.45+i*.59,.3)) for i in range(max(1,int((B(55)-A(55))/.59)))]
# ===== scene 6: how small is it?
warp(A(56),B(56)-A(56),.3);clockw(A(56),B(56)-A(56),.3,14)
put(boing(.35,440),A(57)+.05,.24);[ice(A(57)+.3+i*.3,.24,-.2+.2*i) for i in range(3)];bubbles(B(57)-.3,.6,.4)
[(put(sweep(.3,[500,1500],.9),A(58)+i*.455,.32),put(chirp(200+60*i,320+80*i,.3,3),A(58)+.05+i*.455,.26)) for i in range(max(1,int((B(58)-A(58))/.455)))]
warp(A(59),W(59,3)-A(59),.3);c=C(59,3);windfx(c,B(59)-c+.2,.3);hoof(c,5,.4,.34);[put(sweep(.36,[300,1400,300],.6,[0,1,0]),c+i*.42,.28,math.sin(i)) for i in range(5)];put(thump(60,34,.8,4),c,.5)
put(chirp(500,260,.5,2),A(60)+.1,.22);[put(chirp(110,75,.6,2),B(60)-.1+i*.7,.24) for i in range(1)];clockw(A(60),1.6,.16,5)
hoof(A(61),4,.38,.34);hum(A(61),1.8,.2);c=C(61,1);put(sweep(.7,[900,7000,1200],.6,[0,1,0]),c+.1,.5);chime(c+.4,(784,987.8,1318.5),.2)
[(put(sweep(.2,[1400,4000,1400],.5,[0,1,0]),A(62)+.25+(i+1)*(B(62)-A(62)-.5)/7.5-.1,.3,(-1)**i*.5),put(clack(1.0),A(62)+.25+(i+1)*(B(62)-A(62)-.5)/7.5,.4)) for i in range(7)]
put(sweep(.3,[700,2400],.5),A(63)+.1,.26);c=C(63,3);put(thump(66,36,.6,6),c,.5);put(pop(620),c+.5,.32,-.4);huff(c+1.0,.26)
huff(A(64),.26);[put(thump(180,110,.1,18),A(64)+.2+i*.31,.24) for i in range(5)];put(chirp(500,240,.5,3),B(64)-.2,.22)
# ===== scene 7: a finger or a flash?
put(sweep(.3,[600,2600],.6),A(65),.3);yell(A(65)+.05,2,.2);put(clack(.7),B(65)-.1,.34)
put(chirp(130,90,W(66,2)-A(66),1),A(66),.34);creak(A(66)+.15,.4,.24);crack(A(66)+.4,.3);run(A(66)+.6,8,.08,.24);c=C(66,2);put(clack(.6),c+.24,.5);shut(c+.34,.5);put(boing(.4,200),c+.75,.3)
put(sweep(.35,[700,2200],.6),A(67)+.45,.34);put(clack(.6),A(67)+1.2,.4,-.6);put(clack(.5),A(67)+1.32,.26,-.7);c=C(67,4);[amb(c+.3+i*.55,.34) for i in range(3)]
rainfx(A(68),W(68,3)-A(68),.36);t=A(68)+.35;put(impact(),t,.6);put(thump(60,30,1.2,3),t+.05,.8);put(sweep(.9,[4000,300],1.0,[1,.4,0]),t,.6);c=C(68,3);put(pad([293.7,440,587.3,880],1.8,.05,.9),c,.36);dots(c,9,.16,.18,1174.7)
[drip(A(69)+.1+i*.22,.2,-.5+.2*i) for i in range(5)];[put(pop(520+60*i),W(69,3)-.05+i*.05,.24,-.4+.15*i) for i in range(6)]
[(bulb(W(70,1)+i*(B(70)-W(70,1))/4,.3+.04*i),put(bell(523.3*2**(i*4/12),.8,6),W(70,1)+i*(B(70)-W(70,1))/4,.24)) for i in range(4)]
[(bulb(A(71)+i*.42,.32,(-1)**i*.3),put(thump(110,55,.18,12),A(71)+i*.42,.55)) for i in range(max(1,int((B(71)-A(71)+.2)/.42)))]
# ===== scene 8: two roads
put(bell(784,.5,8),A(72)+.05,.26);amb(W(72,2)-.05,.44);put(sweep(.5,[900,6000],.6),W(72,2)-.05,.36);c=C(72,4);put(clack(.4),c,.6);crowd(c,1.2,.24);creak(c+.1,.9,.2)
mint(W(73,2)-.5,.34);shut(W(73,2)-.02,.56);bulb(W(73,2),.44);put(pad([293.7,440,587.3],1.0,.05,.5),W(73,2),.24)
fast(A(74),W(74,4)-A(74)+.3,.24);t=W(74,4)+.35;crack(t,.44);[twang(t+.05+i*.07,240+70*i,.24,-.5+.25*i) for i in range(5)]
put(bell(1318.5,.3,10),A(75),.2);put(chirp(300,420,.3,3),W(75,2)-.04,.2);t=B(75)-.12;put(sweep(.35,[900,7000,1400],.7),t,.46);put(sweep(.8,[1400,500],.6),t+.2,.3);put(boing(.4,340),t+.3,.28)
put(boing(.3,440),W(76,2)-.04,.24);c=C(76,3);windfx(c,1.2,.12);put(clack(.5),c+.1,.34);put(chirp(420,640,.3,3),B(76)-.1,.24)
amb(A(77),.3);mint(A(77)+.02,.3);hum(A(77),1.4,.24);put(bell(1046.5,.8,6),A(77)+.93,.32,.5);[put(bell(1568,.3,10),A(77)+.18+i*.2,.18) for i in range(6)];c=W(77,2);big(c-.04,.44)
latch(A(78),.4);hum(A(78),2.4,.2);servo(W(78,4)-.1,1.0,.4);[mint(A(78)+.3+i*.7,.16) for i in range(4)]
[put(clack(2.0),A(79)+.1+i*.1,.24,-.2) for i in range(7)];c=C(79,2);servo(c+.3,.5,.26);put(bell(2093,.6,8),c+.8,.26)
d=B(80)-A(80)+.2;amb(A(80),.24);put(bell(1046.5,.9,6),A(80)+d*.43,.4,.4);bulb(A(80)+d*.43,.24);mint(A(80)+.1,.2);put(bell(1568,.9,6),A(80)+d*.74,.4,.4);bulb(A(80)+d*.74,.24)
put(bell(1174.7,.5,8),A(81),.24);put(bell(1568,.5,8),A(81)+.12,.24);bite(W(81,2),5,.2,.3);purr(B(81)-.1,523.3,.2)
clockw(A(82),W(82,2)-A(82),.28,4);put(sweep(.9,[500,2600,900],.6),W(82,2)-.05,.36);twang(W(82,3)-.05,240,.24);mint(W(82,4),.26)
d=(B(83)-A(83))/4;[(servo(A(83)+i*d,d*.4,.3),shut(A(83)+i*d+d*.32,.4,-.5+.33*i),put(bell(659.3*2**(i*3/12),.6,7),A(83)+i*d+d*.4,.24)) for i in range(4)]
projector(A(84),B(84)-A(84),.3);purr(W(84,2),659.3,.22)
# ===== scene 9: the rope breaks
curtain(A(85)-.02,.3);[lampon(W(85,1)-.1+i*.08,.18) for i in range(4)];purr(W(85,3),698.5,.2);put(boing(.25,560),B(85)-.05,.2)
put(sweep(.4,[600,2000],.5),A(86),.24);chime(W(86,2),(523.3,784),.2);c=C(86,3);creak(c+.1,.8,.2);twang(W(86,6),300,.26)
[(lampon(C(87,k+2),.4),put(bell((659.3,659.3,1318.5)[k],.9,5),C(87,k+2)+.02,.4),put(thump(90,50,.3,9),C(87,k+2),.6)) for k in range(3)];put(sweep(.4,[600,2400],.5),A(87),.24)
creak(A(88),W(88,2)-A(88),.3);creak(C(88,2),.9,.4);creak(C(88,3),1.0,.5);[twang(C(88,3)+.1+i*.2,520+90*i,.22,(-1)**i*.4) for i in range(5)]
creak(A(89),W(89,3)-A(89),.5);crack(W(89,3)-.02,.8);put(sweep(.8,[4000,500],.6),W(89,3)+.05,.4,-.5);yell(W(89,3)+.2,2,.2)
fast(A(90)+.25,W(90,3)-A(90)-.1,.24);put(bell(1046.5,1.4,4),W(90,3)+.15,.44);big(W(90,3)+.15,.4)
steps(A(91),5,.09,.36,.9);[put(pop(520+60*(i%4)),A(91)+.45+i*.12,.24,math.sin(i*2)*.5) for i in range(8)];put(chirp(480,180,.7,2),W(91,1),.28)
projector(A(92),B(92)-A(92),.26);creak(A(92)+.2,1.4,.2);put(pad([110,164.8,220,277.2],B(92)-A(92),.3,.8),A(92),.34);crack(B(92)-.3,.3);chime(W(92,4),(440,554.4,659.3,880),.2)
put(clack(.7),W(93,1),.36);[put(sweep(.12,[2400,1100],.6),W(93,1)+i*.12,.34) for i in range(2)];c=C(93,3);[(twang(c+.05+i*.24,240+70*i,.24,-.3+.15*i)) for i in range(4)];put(clack(2),c+1.05,.4)
# ===== scene 10: they can't say goodbye
put(bell(196,2.0,2.2),A(94),.24);[put(bell(f,.16,12),W(94,2)+i*.1,.22) for i,f in enumerate((1046.5,1318.5,1046.5,1318.5))];steps(A(94)+.3,3,.4,.2,.7)
tele(A(95)-.1,1,.3);d=B(95)-A(95);q=tt(d);put(np.sin(2*np.pi*np.cumsum(520+160*np.sin(2*np.pi*2.2*q))/S)*np.minimum(1,np.minimum(q/.2,(d-q)/.2)),A(95),.12)
[put(bell((784,987.8,1174.7,987.8)[i%4],.3,9),A(96)+i*.17,.26,(-1)**i*.4) for i in range(int((W(96,2)-A(96))/.17))];c=C(96,2);[put(sweep(.25,[600,2200,600],.6,[0,1,0]),c+i*.6,.34,(-1)**i*.6) for i in range(3)]
put(boing(.4,440),A(97)+.05,.28);put(clack(.5),W(97,1),.4);run(W(97,1),12,.085,.34);put(sweep(.8,[800,3200],.6),W(97,1),.3)
curtain(A(98),.44);lampon(W(98,1)-.03,.34);put(bell(784,.7,6),W(98,1),.26,-.4);lampon(W(98,2)-.03,.34);put(bell(587.3,.7,6),W(98,2),.26,.4);c=C(98,3);[put(sweep(.09,[6000,4000],.6,[0,1,0]),c+.05+i*.11,.26,math.sin(i)*.3) for i in range(12)]
yell(A(99),1,.2,520);run(W(99,3),8,.1,.34);creak(W(99,3),B(99)-W(99,3)+.1,.34);put(clack(.4),W(99,2),.36)
twang(A(100)-.02,240,.4);put(sweep(.3,[3000,700],.6),A(100),.34);put(pop(480),W(100,2)-.02,.3);put(sweep(.3,[600,2000,900],.5),W(100,2),.26);put(clack(.9),W(100,2)+.33,.3)
put(clack(.4),A(101),.44);c=W(101,4)-.5;run(c,8,.1,.34);creak(c,B(101)-c+.1,.34)
twang(A(102)-.02,280,.4);put(sweep(.3,[3000,700],.6),A(102),.34);put(boing(.3,520),W(102,4)+.05,.24)
d=(B(103)-A(103)+.1)/3;[(creak(A(103)+i*d,d*.45,.26),twang(A(103)+(i+.55)*d,260+40*i,.34),put(sweep(.2,[700,2200],.6),A(103)+i*d,.3,(-1)**i*.5)) for i in range(3)]
e=(W(104,2)+.2-A(104)-.1)/10;[(put(clack(1.0),A(104)+.1+(i+1)*e,.36),twang(A(104)+.1+(i+.5)*e,300+20*i,.14,(-1)**i*.4)) for i in range(10)];crack(W(104,5),.4)
yell(A(105),2,.18,520);creak(A(105)+.3,W(105,4)-A(105)-.3,.4);twang(W(105,4)-.02,200,.36);[put(boing(.2,440),W(105,4)+.2+i*.25,.2) for i in range(2)]
put(clack(.4),A(106),.4);put(sweep(1.6,[400,1400,500],.6),A(106),.34);[put(bell(1568*2**((i*3%12)/12),.4,9),A(106)+.3+i*.16,.18,math.cos(i)) for i in range(8)];put(boing(.6,180),B(106)-.05,.28)
[put(bell(784*2**(i*2/12),.6,6),A(107)+(B(107)-A(107))*(i+.02)/5,.3,-.4+.2*i) for i in range(5)];hum(A(107),2.0,.14)
# ===== scene 11: the camera in your eye
big(A(108)+.25,.66);put(impact(),A(108)+.45,.5);crowd(A(108)+.5,1.4,.24);stars(A(108)+.6,8,1.2,.12)
put(boing(.3,440),A(109)+.05,.2);[ice(W(109,2)-.05+i*.09,.34,-.3+.12*i) for i in range(6)];splash(W(109,2)+.3,.24)
[put(clack(.8+.1*(i%2)),A(110)+.05+i*.14,.3,.6-.08*i) for i in range(16)];put(clack(.38),W(110,5)-.2,.7);creak(W(110,5)-.3,.3,.4);chime(W(110,6),(523.3,659.3,784),.2)
put(sweep(.6,[500,1800],.5),A(111)+.25,.3);c=C(111,3);latch(c-.15,.5);chime(c-.1,(659.3,784,987.8,1318.5),.24);[put(clack(1.8),c+.1+i*.07,.2,math.sin(i)*.6) for i in range(8)]
put(chirp(700,500,.25,3),A(112),.18);stars(W(112,1),6,.8,.1);c=C(112,2);put(sweep(1.6,[300,2400],.5),c,.32);projector(c+.1,1.6,.22);heart(c+.2,2,.4)
hum(A(113),1.4,.2);put(sweep(1.0,[900,4200,1800],.5),A(113),.34);c=C(113,3);amb(c,.34);bulb(c+.4,.36);creak(c+.4,.3,.34);put(boing(.4,300),c+.5,.34);yell(c+.6,2,.18,900)
fast(A(114)+.1,W(114,4)-A(114)-.3,.24);put(bell(1046.5,1.0,5),W(114,4)-.3,.3);c=C(114,4);[put(clack(1.0+.05*i),c+.05+i*(B(114)-c-.4)/13,.36,-.5+.09*i) for i in range(12)];lampon(B(114)-.2,.44);chime(B(114)-.12,(523.3,659.3,784,1046.5),.24)
[put(boing(.25,360+70*i),A(115)+i*.2,.22,(-1)**i*.4) for i in range(3)];bite(W(115,2)+.05,4,.17,.34)
put(sweep(.3,[600,2000],.6),A(116),.24);put(pop(300),W(116,3)-.1,.5);put(boing(.4,420),W(116,3),.34);shut(W(116,3)+.3,.44);shut(B(116)-.1,.4)
# ===== scene 12: before six in the morning
clockw(A(117)-.05,W(117,5)-A(117),.3,6);put(pad([73.4,110],W(117,5)-A(117),.3,.4),A(117),.24);tele(W(117,5)-.03,2,.5)
[put(chirp(110,75,.6,2),A(118)+i*.8,.26) for i in range(2)];put(clack(.6),W(118,2),.44);put(boing(.35,240),B(118)-.05,.24)
big(A(119)+.15,.74,(523.3,659.3,784,1046.5,1318.5));crowd(A(119)+.4,1.6,.3);stars(A(119)+.4,10,1.4,.12)
[put(boing(.2,440+60*i),A(120)+i*.29,.3) for i in range(3)];yell(A(120),2,.24);c=C(120,2);put(impact(),c,.5);put(sweep(.4,[800,5000],.6),c,.4)
lampon(A(121),.4);crowd(A(121)+.3,B(121)-A(121),.3);steps(A(121),2,.3,.26,.5);chime(W(121,3),(523.3,659.3,784,1046.5),.22)
fire(A(122),1.4,.26);d=B(122)-A(122);put(sweep(d,[400,1500,2600],.5),A(122)+.4,.3);put(pad([130.8,196,261.6,329.6],d,.5,.8),A(122),.36);crowd(B(122)-.6,1.0,.26)
servo(A(123),1.0,.3);lampon(W(123,2),.4);c=C(123,3);[put(chirp(2600-120*(i%4),900,.14,6),c+.05+i*.11,.18,math.sin(i*2)*.6) for i in range(12)];hum(c,1.6,.26)
put(pad([110,164.8,220,261.6],W(124,2)-A(124)+.4,.5,1.0),A(124)-.05,.4);[put(bell(1046.5,1.0,5),A(124)+.2+i*1.42,.14) for i in range(2)];c=C(124,2);run(c,8,.13,.3);put(clack(.8),c+.8,.44);amb(c+.85,.3);crowd(c+.4,1.2,.2)
run(A(125),18,.12,.24);[put(chirp(2200+200*(i%3),3200,.08,7),A(125)+.1+i*.19,.16,.6-.1*i) for i in range(10)];[put(sweep(.2,[700,2400],.5,[0,1,0]),A(125)+.3+i*.55,.3,-.3+.2*i) for i in range(4)]
v=B(126)-A(126);put(sweep(.6,[500,2400,900],.5),A(126)+.25,.34);put(pop(520),A(126)+.2+v*.5,.32);put(sweep(.8,[700,4200],.5),A(126)+.2+v*.6,.34);chime(W(126,3),(440,554.4,659.3,880,1108.7),.22)
# ===== scene 13: the film of the cake
put(clack(.6),A(127),.3);[put(clack(1.8),W(127,4)-.5+i*.05,.24) for i in range(8)];big(W(127,4)-.06,.34)
put(boing(.4,300),A(128)+.05,.3);run(W(128,1),9,.08,.3);[drip(W(128,1)+.2+i*.3,.2,(-1)**i*.4) for i in range(3)]
projector(A(129),W(129,2)-A(129)+.2,.3);put(clack(.5),W(129,2)+.15,.5);put(pad([98,146.8,185],1.0,.05,.7),W(129,2)+.1,.34)
sting(A(130),.44);lampon(A(130),.34);c=C(130,2);put(chirp(300,900,.35,3),c,.3);bite(c+.3,2,.2,.3);sting(W(130,3),.4)
put(chirp(520,240,.5,3),A(131),.28);bite(W(131,1),3,.18,.3);put(sweep(.25,[700,1800,700],.8,[0,1,0]),B(131)-.05,.34);purr(B(131),587.3,.2)
[put(clack(1.1),A(132)+.12+i*.14,.34,-.4+.4*i) for i in range(3)];put(clack(.36),W(132,1)-.05,.8);put(thump(90,44,.35,9),W(132,1)-.05,.7);chime(W(132,3),(523.3,659.3,784,1046.5),.24)
put(sweep(.4,[600,2400],.5),A(133)-.03,.28);snap(W(133,3)-.04,.44)
c=C(134,2);shut(A(134)-.02,.44);splash(A(134),.34);shut(c,.44);crowd(c,.7,.2);c=C(134,4);shut(c,.44);put(sweep(1.2,[400,1500,500],.9),c,.4);put(pad([293.7,440,587.3,880],B(134)-A(134),.05,.8),A(134),.3)
put(chirp(1200,500,.5,2),A(135),.28);shut(A(135)+.35,.4);put(pad([293.7,440,587.3],B(135)-A(135)-.3,.05,.6),A(135)+.35,.3);put(sweep(.25,[700,1800,700],.8,[0,1,0]),B(135)-.05,.3)
neigh(A(136)-.05,.24);windfx(A(136),2.0,.26);purr(W(136,2),659.3,.22)
[put(pop(420+80*i),A(137)+.15+i*.2,.36,-.5+.33*i) for i in range(4)];chime(W(137,2),(659.3,784,987.8,1318.5),.2)
put(chirp(110,160,1.0,1.5),A(138),.28);sting(W(138,3)-.05,.4);[put(chirp(300+60*(i%3),240,.08,7),W(138,3)+.4+i*.12,.2,math.sin(i)*.6) for i in range(6)]
put(clack(.6),A(139),.44);put(bell(1568,.5,8),A(139)+.05,.2);[put(chirp(340+40*(i%3),260,.09,6),W(139,3)+.1+i*.13,.24,.6-.08*i) for i in range(7)]
yell(A(140),2,.22);put(boing(.35,440),W(140,2)+.05,.24);put(sweep(.25,[700,1800,700],.8,[0,1,0]),B(140)-.1,.34)
put(sweep(1.8,[400,1600,700],.4),A(141),.26);[put(chirp(320+50*(i%3),250,.09,6),A(141)+.3+i*.22,.24,-.5+.15*i) for i in range(7)];snap(W(141,2),.36)
[put(clack(.7+.06*i),W(142,i)-.03,.45) for i in range(3)];lampon(W(142,3)-.05,.44);put(impact(),W(142,3)-.05,.46)
twang(A(143)-.02,300,.4);put(boing(.3,520),A(143)+.3,.24);run(W(143,3)+.3,10,.08,.3);put(sweep(.6,[900,3200],.6),W(143,3)+.3,.3);put(pop(260),B(143)+.35,.4);put(boing(.4,240),B(143)+.4,.28)

# ===== music
SC=[(0,'Hidden_Agenda',0,2),(2,'Sneaky_Snitch',0,1),(3,'Spy_Glass',0,2),(4,'Quirky_Dog',0,0),(5,'Merry_Go',0,0),(7,'Investigations',0,2),(9,'Magic_Escape_Room',0,1),(10,'Fluffing_a_Duck',0,0),(11,'Hidden_Agenda',48,2),(13,'Investigations',32,2),(15,'Quirky_Dog',32,0),(16,'Sneaky_Snitch',32,1),(18,'Sneaky_Adventure',0,1),(20,'Pamgaea',0,1),(21,'Spy_Glass',32,2),
 (22,'Gaslamp_Funworks',0,1),(23,'Run_Amok',0,0),(24,'Heroic_Age',0,1),(25,'Fluffing_a_Duck',32,0),(26,'Comic_Hero',0,-1),(27,'Run_Amok',32,0),(28,'The_Builder',0,1),(29,'Run_Amok',48,0),(30,'Gaslamp_Funworks',32,1),(32,'Heroic_Age',48,1),(33,'Investigations',48,2),(34,'Merry_Go',32,0),
 (35,'Carefree',0,0),(37,'Pamgaea',32,1),(39,'Sneaky_Adventure',32,1),(40,'Hyperfun',0,-1),(41,'Hidden_Agenda',32,2),(42,'Wholesome',0,1),(44,'Comic_Hero',16,-1),(45,'Wholesome',16,1),
 (46,'Floating_Cities',0,3),(47,'Carefree',32,0),(49,'Sneaky_Snitch',48,1),(50,'Fluffing_a_Duck',48,0),(51,'Spy_Glass',48,2),(52,'Quirky_Dog',48,0),(53,'Magic_Escape_Room',32,1),(54,'Investigations',16,2),(55,'Scheming_Weasel_faster',0,-1),
 (56,'Frost_Waltz',0,1),(57,'Quirky_Dog',16,0),(58,'Pixel_Peeker_Polka_-_faster',0,-1),(59,'Heroic_Age',32,1),(60,'Dreamy_Flashback',0,1),(61,'Run_Amok',16,0),(62,'Hyperfun',32,-1),(63,'Sneaky_Adventure',48,1),(64,'Bittersweet',0,2),
 (65,'Monkeys_Spinning_Monkeys',0,0),(67,'Heroic_Age',64,1),(68,'Lightless_Dawn',16,3),(69,'Pamgaea',48,1),(70,'The_Builder',32,1),(71,'Hyperfun',48,-1),
 (72,'Heroic_Age',16,1),(74,'Scheming_Weasel_faster',32,-1),(75,'Fluffing_a_Duck',16,0),(76,'Investigations',0,2),(77,'The_Builder',48,1),(79,'Magic_Escape_Room',48,1),(81,'Merry_Go',48,0),(82,'Frost_Waltz',32,1),(83,'The_Builder',16,1),
 (85,'Gaslamp_Funworks',48,1),(86,'Pamgaea',16,1),(87,'Heroic_Age',48,1),(88,'Hyperfun',16,-1),(90,'Heroic_Age',0,1),(91,'Quirky_Dog',64,0),(92,'Floating_Cities',32,3),(93,'Magic_Escape_Room',16,1),
 (94,'Gaslamp_Funworks',16,1),(95,'Pixel_Peeker_Polka_-_faster',32,-1),(97,'Run_Amok',32,0),(98,'Merry_Go',16,0),(99,'Monkeys_Spinning_Monkeys',32,0),(101,'Scheming_Weasel_faster',16,-1),(103,'Hyperfun',64,-1),(104,'Pixel_Peeker_Polka_-_faster',16,-1),(105,'Bittersweet',16,2),(106,'Fluffing_a_Duck',32,0),(107,'The_Builder',0,1),
 (108,'Fanfare_for_Space',0,1),(109,'Quirky_Dog',0,0),(110,'Sneaky_Adventure',16,1),(111,'Wholesome',32,1),(112,'Spy_Glass',16,2),(113,'Enchanted_Valley',0,3),(115,'Fluffing_a_Duck',0,0),(116,'Comic_Hero',0,-1),
 (117,'Midnight_Tale',0,2),(118,'Sneaky_Snitch',16,1),(119,'Fanfare_for_Space',16,1),(120,'Run_Amok',48,0),(121,'Heroic_Age',0,1),(122,'Wholesome',0,1),(123,'Magic_Escape_Room',0,1),(124,'Dreamy_Flashback',16,2),(125,'Pixel_Peeker_Polka_-_faster',48,-1),(126,'Wholesome',48,1),
 (127,'Carefree',16,0),(128,'Sneaky_Snitch',0,1),(129,'Hidden_Agenda',16,2),(130,'Investigations',48,2),(131,'Quirky_Dog',32,0),(132,'Heroic_Age',48,1),(133,'Investigations',0,2),(134,'Enchanted_Valley',32,2),(135,'Fluffing_a_Duck',48,0),(136,'Heroic_Age',16,1),(137,'Carefree',48,0),(138,'Lightless_Dawn',32,3),(140,'Quirky_Dog',16,0),(141,'Hidden_Agenda',48,2),(142,'Investigations',16,2),(143,'Merry_Go',0,0)]
D2={27:4,68:3,124:2}   # lines where the tune changes in the middle, at this word
D3={27:('Comic_Hero',32,-1),68:('Enchanted_Valley',16,2),124:('Heroic_Age',32,1)}
S1=[i for i,*_ in SC]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1; last=i in (12,21,34,45,55,64,71,84,93,107,116,126)
    if i in D2: c=C(i,D2[i]); cue(m,a,c,ss=ss,g=g,fo=.04); m,ss,g=D3[i]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
