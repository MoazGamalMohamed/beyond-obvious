# case 11 (Rosalind Franklin, Raymond Gosling, the thread, Watson): effects on every move + music scene by scene.   python ep11/sound.py TL.json VOICEDIR   (run inside ep11/)
# Tunes: the unsigned picture (Hidden Agenda, Spy Glass), Rosalind (Magic Escape Room, Pamgaea), hungry Raymond (Fluffing a Duck, Quirky Dog), the thread (Hyperfun, Monkeys Spinning Monkeys, Merry Go),
#        sixty hours (Sneaky Adventure, Carefree), the dark room (Lightless Dawn, Enchanted Valley), Cambridge (Gaslamp Funworks, Scheming Weasel), the zip (The Builder, Heroic Age), her last scene (Dreamy Flashback, Bittersweet, Wholesome)
# The voice of this case: water and light. The thread squelches and twangs, the X-rays hum, and every photograph lands with the clack of a shutter.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def shut(t,g=.5,p=0): put(clack(1.3),t,g,p);put(clack(.7),t+.07,g*.8,p);put(sweep(.25,[5200,1800],.4),t+.02,g*.3,p)           # a camera shutter
def bulb(t,g=.4,p=0): put(sweep(.16,[7000,3000],.6,[1,.5,0]),t,g,p);put(thump(220,90,.14,16),t,g*.7,p);put(bell(2093,.5,9),t+.02,g*.2,p)   # an old flash bulb
def squelch(t,g=.34,p=0): put(sweep(.16,[500,1500,600],.6,[0,1,0]),t,g,p);put(chirp(190,420,.13,7),t+.03,g*.8,p)              # wet thread
def twang(t,f=300,g=.26,p=0): put(boing(.4,f),t,g,p);squelch(t+.04,g*.7,p)
def goo(t,d,g=.24): put(chirp(170,560,d,1),t,g*.8);[squelch(t+i*.24,g*.7,(-1)**i*.3) for i in range(max(1,int(d/.24)))]           # stretching
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def drops(t,n,st=.22,g=.26): [drip(t+i*st,g*(.8+.2*(i%2)),math.sin(i*2)*.6) for i in range(n)]
def splash(t,g=.4): put(sweep(.35,[2600,700],.9,[1,.5,0]),t,g);bubbles(t+.1,.7,g*.6)
def ray(t,d,g=.2): q=tt(d);put((np.sign(np.sin(2*np.pi*100*q))*.4+np.sin(2*np.pi*200*q))*np.minimum(1,np.minimum(q/.1,(d-q)/.12)),t,g*.5);put(sweep(d,[1800,5200,1800],.3),t,g*.7)      # X-ray tube
def dots(t,n,st=.09,g=.2,f=784): [put(bell(f*2**((i*7%12)/12),.4,9),t+i*st,g,-.5+(i%6)*.2) for i in range(n)]
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def pencil(t,n,st=.12,g=.22): [put(sweep(.09,[4200,2600],.4,[0,1,0]),t+i*st,g,(-1)**i*.3) for i in range(n)]
def drawer(t,g=.4): put(sweep(.35,[300,900],.7),t,g*.7);put(clack(.5),t+.3,g)
def wire(t,n=4,st=.13,g=.24): [put(bell(1244.5*2**((i*3%8)/12),.5,8),t+i*st,g,(-1)**i*.4) for i in range(n)]                  # the wire model
def crash(t,g=.5): put(impact(),t,g);wire(t+.02,9,.06,g*.5);[put(clack(.6+.1*(i%4)),t+.05+i*.07,g*.6,math.sin(i)*.7) for i in range(8)]
def yell(t,n=2,g=.2): [put(chirp(700+90*i,1050+90*i,.1,4),t+i*.14,g,.2) for i in range(n)]                                    # the thread
def huff(t,g=.24): put(sweep(.3,[1600,600],.8,[1,.4,0]),t,g)
def dryer(t,d,g=.24): q=tt(d);put(np.sin(2*np.pi*np.cumsum(180+60*np.minimum(1,q/.3))/S)*np.minimum(1,np.minimum(q/.12,(d-q)/.12)),t,g*.35);put(sweep(d,[1400,2600,2400],.9),t,g)
def tickt(t,n,d,g=.24): tick(t,n,d,g)
def zips(t,d=.7,g=.36): put(sweep(d,[800,4800],.5),t,g*.7);[put(clack(2+.2*(i%3)),t+i*.03,g*.35,-.4+.8*i*.03/d) for i in range(int(d/.03))]
def latch(t,g=.42,p=0): put(clack(.8),t,g,p);put(bell(880,.4,9),t+.02,g*.3,p)
def lampon(t,g=.4): put(clack(1.5),t,g);put(sweep(.4,[300,2200],.4),t,g*.4)
def engine(t,d,g=.24): q=tt(d);put(np.sin(2*np.pi*np.cumsum(64+30*q/d)/S)*(.6+.4*np.sign(np.sin(2*np.pi*17*q)))*np.minimum(1,np.minimum(q/.2,(d-q)/.2)),t,g)

# ===== scene 1: a photograph nobody signed
put(impact(),.02,.5);shut(.04,.5);bulb(.2,.34);chime(W(0,3),(523.3,784,1046.5),.16)
[put(chirp(500+80*i,700+60*i,.08,6),A(1)+.05+i*.16,.18) for i in range(3)];put(clack(.5),W(1,1)-.03,.3);squelch(W(1,2)-.03,.36);put(boing(.35,320),B(1)-.08,.26)
[bulb(A(2)+.1+i*.42,.34,math.sin(i*2)*.7) for i in range(4)];big(W(2,3)-.04,.32)
put(chirp(130,240,.9,2),A(3),.26);c=C(3,2);sting(c,.36);goo(c+.2,.8,.24)
twang(A(4)-.02,380,.3);chime(A(4)+.05,(784,987.8,1174.7),.16);c=C(4,3);yell(c,2,.2);put(boing(.3,260),B(4)-.06,.24)
put(sweep(.3,[600,2200],.6),A(5),.24);twang(W(5,2)-.05,240,.28);put(pop(480),W(5,3),.26)
squelch(A(6),.34);put(clack(1.6),W(6,3)-.05,.36,-.4);[put(clack(2),W(6,3)+.05+i*.06,.16,-.4) for i in range(5)];put(thump(70,36,.5,7),W(6,5)-.03,.6,.4);put(chirp(280,520,.4,3),W(6,5)+.1,.24,.4)
[(put(bell(f,.9,5),W(7,2)-.1+i*.18,.24,-.4+.4*i),put(clack(1),W(7,2)-.1+i*.18,.24,-.4+.4*i)) for i,f in enumerate((523.3,659.3,784))]
put(chirp(700,1500,.45,2),W(8,2)-.05,.24);paper(W(8,2),.28);[put(boing(.25,300+50*i),W(8,4)-.05+i*.1,.2,-.4+.4*i) for i in range(3)]
lampon(A(9)-.02,.3);[(squelch(A(9)+.3+i*.32,.22,-.5+.25*i)) for i in range(5)];c=C(9,4);put(pad([98,146.8],1.2,.1,.6),c,.3)
put(sweep(.35,[500,1800],.6),A(10)-.04,.26);purr(W(10,1),587.3,.18);c=C(10,2);put(chirp(420,520,.2,3),c+.1,.18);latch(W(10,3)-.03,.4)
put(boing(.35,420),A(11)+.05,.24);chime(W(11,3),(659.3,784),.16)
put(pad([73.4,110,146.8],B(12)-A(12)+.3,.3,.6),A(12)-.05,.32);tickt(A(12),8,1.4,.2);shut(W(12,3)-.05,.4);put(boing(.25,520),B(12)-.05,.24)
[put(clack(.7+.06*i),W(13,i)-.03,.45) for i in range(3)];put(impact(),W(13,2)-.05,.45);big(B(13)+.42,.7);bulb(B(13)+.5,.4)
# ===== scene 2: London, the laboratory, the recipe
windfx(A(14)-.05,1.8,.16);[put(bell(196,2.0,2.2),A(14)+.2+i*1.1,.2) for i in range(2)];rainfx(A(14),2.2,.1)
chime(A(15),(440,554.4,659.3,880),.2);shut(W(15,2)-.05,.44);put(sweep(.6,[800,3200],.4),W(15,4)-.05,.24)
bite(A(16)+.02,3,.17,.34);put(boing(.35,300),W(16,3)-.05,.28);bite(B(16)-.2,2,.16,.28)
yell(A(17),2,.2);put(chirp(110,75,.7,2),W(17,3)-.05,.3);put(boing(.25,560),B(17)-.05,.24)
put(clack(.4),A(18)-.02,.5);paper(A(18)+.05,.32);chime(W(18,1),(523.3,784),.16)
paper(A(19),.3);[(put(pop(560),W(19,3)-.02,.3),put(boing(.2,520),W(19,4),.18)),put(sweep(.35,[500,1500,700],.6),W(19,5)-.03,.28)];put(boing(.3,380),W(19,6),.24)
goo(A(20)+.3,1.0,.26);put(chirp(220,900,.8,1.4),W(20,1),.26);put(boing(.4,200),B(20)-.05,.28)
yell(A(21),1,.2);put(sweep(.5,[2600,500],.5),W(21,2),.28);put(thump(80,40,.35,9),W(21,4)-.03,.6);paper(W(21,4)+.04,.34)
[put(chirp(760+80*i,1000+60*i,.14,4),W(22,4)-.2+i*.24,.17,.3) for i in range(5)];put(sweep(.9,[600,2600,1000],.5),W(22,2)-.1,.28)
[put(sweep(.22,[700,2400],.4,[0,1,0]),W(23,0)+i*.22,.24,-.4+.2*i) for i in range(5)];twang(W(23,3)-.05,340,.28)
put(sweep(.7,[1800,500],.4),A(24),.22);huff(W(24,2),.22);put(boing(.3,260),B(24)-.05,.24)
# ===== scene 3: light is too big, X-rays write dots
latch(A(25),.4);put(sweep(.3,[500,2400],.5),W(25,1)-.1,.28);put(boing(.35,460),W(25,3),.26)
warp(A(26),1.2,.32);put(chirp(900,150,1.2,1.4),W(26,2)-.05,.24);[put(clack(1.8),W(26,3)+i*.05,.16,math.sin(i)*.6) for i in range(12)];squelch(B(26)-.15,.26)
[put(chirp(150,330,.6,1.6),A(27)+i*.6,.28,(-1)**i*.4) for i in range(3)];put(sweep(1.4,[400,1100,400],.6),A(27),.24);put(boing(.3,540),B(27)-.05,.22)
[put(clack(2),A(28)+.05+i*.08,.16,.4) for i in range(6)];put(thump(66,34,.45,7),W(28,4)-.05,.7);put(thump(64,34,.4,7),W(28,4)+.4,.6)
[put(thump(90,50,.2,11),A(29)+.1+i*.42,.4,-.3+.15*i) for i in range(4)];[put(clack(2),W(29,3)+i*.06,.18,.5) for i in range(8)];put(boing(.3,620),B(29)-.05,.24)
lampon(A(30)-.02,.34);ray(W(30,2)-.05,1.2,.28);c=C(30,4);[put(chirp(700+60*i,1100+60*i,.06,6),c+.05+i*.09,.18,-.6+.1*i) for i in range(12)]
ray(A(31),W(31,2)-A(31),.26);squelch(W(31,1)-.05,.28);dots(W(31,2)-.05,12,.1,.22);shut(B(31)-.1,.34)
dots(A(32),3,.14,.22,523.3);put(boing(.4,230),W(32,3)-.05,.28);put(sweep(.3,[1500,600],.5),W(32,2),.2)
put(clack(1.0),A(33)-.02,.34);[put(chirp(3400,3700,.05,8),A(33)+.4+i*.35,.08,.5) for i in range(4)];put(sweep(.7,[900,2600,1400],.6),W(33,4)-.1,.3)
windfx(A(34),2.0,.12);c=C(34,3);put(sweep(.6,[400,2200],.4),c,.24);put(bell(987.8,1.4,4),W(34,5)-.03,.22)
dots(A(35)+.1,14,.09,.24,659.3);chime(W(35,1),(659.3,830.6,987.8,1318.5),.18);c=C(35,3);[latch(c+.1+i*.13,.22,-.4+.2*i) for i in range(5)]
strokes(A(36),6,.8,.26);c=C(36,3);dots(c,8,.09,.24);put(boing(.3,360),B(36)-.05,.22)
snap(A(37)-.02,.42);dots(W(37,1),8,.12,.24,587.3);purr(B(37)-.1,587.3,.18)
# ===== scene 4: the thread has two characters
goo(A(38),1.8,.28);put(chirp(180,900,1.5,1.2),W(38,1),.22);drops(W(38,3),3,.24,.22)
put(chirp(800,300,.35,3),A(39),.26);goo(W(39,3)-.1,.8,.3);put(boing(.5,170),W(39,4),.3)
yell(A(40),2,.24);squelch(A(40),.3);sting(W(40,2)-.05,.34);big(W(40,3)-.03,.34)
snap(A(41),.4);put(clack(.7),W(41,2),.36);squelch(W(41,3),.26);latch(W(41,4),.32)
shut(A(42),.42);put(np.sign(np.sin(2*np.pi*93*tt(.35)))*np.hanning(len(tt(.35))),W(42,2)-.05,.14);c=C(42,3);[put(bell(f,.8,5),c+.1+i*.22,.22,-.4+.8*i) for i,f in enumerate((587.3,880))]
sting(A(43),.36);squelch(W(43,1),.3,-.5);squelch(W(43,1)+.2,.3,.5);c=C(43,3);put(sweep(.35,[700,2600],.5),c,.24)
dryer(A(44)+.05,1.5,.3);put(chirp(900,260,.7,1.6),W(44,2)-.05,.26);put(boing(.35,180),W(44,3),.3)
windfx(A(45),1.6,.14);[put(clack(1.1),A(45)+.1+i*.28,.18,-.3+.2*i) for i in range(4)];yell(W(45,1),1,.18);drip(W(45,3),.3)
splash(A(46)+.1,.36);gulp(W(46,1)-.05,.34);put(chirp(260,1000,.7,1.4),W(46,2)-.05,.26);twang(W(46,3),460,.24)
bubbles(A(47),1.4,.24);drops(A(47)+.2,4,.3,.22);chime(W(47,1),(784,987.8,1174.7,1568),.18);put(bell(2093,.6,8),B(47)-.1,.2)
[put(sweep(.2,[600,2600],.5),W(48,1)+i*.32,.26,-.3+.3*i) for i in range(3)];c=C(48,3);squelch(c+.2,.36);put(boing(.35,430),c+.3,.24);heart(c+.4,2,.3,.4)
shut(A(49),.34);put(sweep(.7,[800,1800,800],.5),W(49,1),.26);put(np.sign(np.sin(2*np.pi*97*tt(.4)))*np.hanning(len(tt(.4))),W(49,3),.12)
hissfx(A(50),1.6,.2);bubbles(A(50)+.1,1.6,.26);put(chirp(300,620,1.2,1),W(50,1),.16);latch(B(50)-.12,.4)
put(sweep(.4,[600,3000],.5),A(51),.3);shut(W(51,0)+.1,.36,-.5);shut(W(51,1),.36,.5);big(W(51,2)-.04,.52)
# ===== scene 5: sixty hours
latch(A(52)-.02,.34);ray(A(52)+.1,1.0,.2);put(clack(.45),W(52,3)-.04,.6);chime(W(52,4),(523.3,659.3),.16)
put(clack(.5),A(53)-.02,.4);c=C(53,3);tickt(c,16,B(53)-c,.3);put(sweep(1.2,[500,2600],.4),c,.24);[put(bell(1046.5,.5,7),c+.3+i*.45,.18) for i in range(3)]
put(chirp(420,900,.35,3),A(54),.22);put(boing(.3,330),W(54,2)-.05,.24);[put(clack(2.1),W(54,3)+i*.09,.18) for i in range(6)]
put(clack(.4),A(55)-.02,.36);put(chirp(230,170,.5,3),W(55,1),.2);put(boing(.35,250),B(55)-.05,.26)
put(chirp(300,700,.6,2),A(56),.22);[put(clack(2.2),W(56,3)-.05+i*.07,.2,-.4+.1*i) for i in range(9)];yell(B(56)-.08,3,.22)
tickt(A(57),6,1.0,.22);put(bell(784,.7,6),W(57,2)-.03,.22);c=C(57,3);bite(c,6,.16,.32);put(chirp(170,110,.4,3),B(57)-.1,.26)
tickt(A(58),6,1.0,.22);put(bell(784,.7,6),W(58,2)-.03,.22);c=C(58,3);drawer(c-.05,.24);paper(c+.2,.28);bite(c+.4,4,.16,.32);put(boing(.3,300),B(58)-.04,.24)
paper(A(59)-.02,.34);sting(W(59,1)-.05,.44);put(clack(.4),B(59)-.05,.34)
put(chirp(700,900,.2,4),A(60),.2);put(boing(.3,460),W(60,1),.24);c=C(60,2);gulp(c+.15,.5);put(chirp(520,300,.25,4),B(60)-.05,.22)
ring(A(61),2,.2);tickt(A(61),4,.6,.2);c=C(61,3);lampon(c,.34);put(pad([87.3,130.8],1.4,.1,.6),c,.3);put(clack(.4),B(61)-.1,.5)
bubbles(A(62),1.5,.18);put(pad([110,164.8,220,277.2],2.4,.5,.8),A(62),.34);drops(A(62)+.2,3,.4,.18);c=C(62,2);chime(c,(554.4,659.3,880,1108.7),.22)
dots(A(63),16,.07,.26,659.3);big(W(63,1)-.04,.62)
paper(A(64),.34);put(clack(1.1),W(64,2)-.05,.34);[put(sweep(.16,[3000,1200],.5,[0,1,0]),W(64,4)+i*.18,.3) for i in range(2)];put(boing(.4,200),B(64)-.05,.28)
# ===== scene 6: what draws an X?
steps(A(65),6,.28,.34,.5);[put(bell(523.3+80*i,.5,7),A(65)+.2+i*.34,.16,-.5+.25*i) for i in range(5)];put(sweep(.4,[600,2000],.5),W(65,4)-.05,.22)
[put(sweep(.12,[4000,2200],.4,[0,1,0]),A(66)+.02+i*.16,.34) for i in range(2)];put(clack(1.8),A(66)+.1,.3);put(sweep(.8,[500,1300,500],.7),W(66,2)-.1,.28);[put(chirp(130,90,.4,2),W(66,4)+i*.45,.22) for i in range(2)]
latch(A(67),.34);[twang(W(67,2)-.1+i*.34,280+60*i,.28) for i in range(3)]
put(chirp(260,860,.5,1.4),W(68,3)-.05,.28);put(chirp(860,260,.5,1.4),W(68,5)-.05,.28);[put(clack(1.3),W(68,k)-.03,.3) for k in (3,5)]
dots(W(69,1)-.05,9,.08,.26,523.3);put(sweep(.6,[500,2400],.4),W(69,1)-.1,.26);dots(W(69,4)-.05,9,.08,.26,659.3);put(sweep(.6,[2400,500],.4),W(69,4)-.1,.26);latch(B(69)-.08,.42)
big(W(70,1)-.04,.56);c=C(70,2);steps(c+.05,9,.15,.26,.7);put(chirp(280,900,1.2,1),c,.2)
put(sweep(.45,[3000,700],.7),A(71)-.02,.38);sting(A(71)+.05,.3);c=C(71,1);put(sweep(1.0,[500,1500,500,1500],.6),c+.1,.28);yell(c+.2,2,.22);squelch(c,.3)
put(clack(.6),W(72,1)-.04,.44);dots(A(72)+.1,5,.12,.2,392);c=C(72,3);[put(clack(1+.05*i),c+i*.11,.34,-.4+.08*i) for i in range(10)]
[(put(clack(1.0),A(73)+.04+i*(B(73)-A(73)-.1)/10,.36,-.5+.1*i),put(bell(440*2**([0,2,4,5,7,9,11,12,14,16][i]/12),.7,6),A(73)+.04+i*(B(73)-A(73)-.1)/10,.2)) for i in range(10)]
put(clack(.7),W(74,1),.36);[put(chirp(700+120*(i%3),500+100*(i%3),.18,4),W(74,2)-.05+i*.2,.2,math.sin(i*2)*.7) for i in range(6)];put(boing(.4,220),B(74)-.05,.26)
dots(A(75),10,.09,.22,587.3);c=C(75,4);snap(c+.3,.5);big(W(75,6)-.05,.5)
# ===== scene 7: Cambridge
steps(A(76)-.02,8,.19,.36,.5);put(sweep(.7,[400,1700],.5),A(76),.2);sting(W(76,3)-.05,.36);steps(W(76,4),8,.12,.3,.8)
[put(bell(392,1.8,2.5),A(77)+.1+i*.7,.2,.3) for i in range(2)];windfx(A(77),1.2,.1);c=C(77,2);wire(c+.1,7,.16,.26)
put(sweep(.18,[1600,5200,3000],.9,[.6,1,0]),A(78)-.03,.5);put(impact(),A(78),.34);c=C(78,3);big(c+.1,.34)
put(sweep(.45,[2800,700],.8),A(79)-.02,.36);[put(bell(f,.8,5),W(79,1)-.04+i*.14,.24,-.4+.4*i) for i,f in enumerate((523.3,659.3,784))];c=C(79,3);put(thump(90,48,.3,9),c+.05,.5);wire(c+.08,4,.1,.2)
tickt(A(80)-.2,3,1.0,.24);drip(B(80)-.02,.5);put(bell(1568,1.2,4),B(80)+.05,.18)
put(boing(.35,360),A(81),.26);[put(sweep(.12,[1400,2600],.6,[0,1,0]),W(81,1)+i*.18,.24,(-1)**i*.5) for i in range(3)];drip(B(81),.3)
put(clack(1.4),A(82),.34);put(chirp(420,300,.3,4),W(82,1),.22);yell(W(82,2)-.05,2,.24);put(thump(110,60,.2,12),B(82)-.08,.44)
gulp(W(83,1)-.05,.46);bubbles(A(83),1.0,.26);c=C(83,2);put(sweep(.5,[600,2400],.6),c,.3);twang(W(83,4)-.03,320,.26);chime(W(83,4),(587.3,880),.16)
put(sweep(.7,[300,1300],.7),A(84),.34);crash(W(84,1)+.05,.62);wire(W(84,2),6,.12,.24)
put(clack(.4),A(85),.44);put(chirp(170,105,.35,4),W(85,1)-.02,.26);c=C(85,2);put(clack(.5),c+.1,.5);latch(c+.3,.46);put(chirp(500,200,.4,3),B(85)-.05,.22)
[put(clack(.9+.1*i),A(86)+.1+i*.17,.3,-.4+.2*i) for i in range(5)];put(boing(.3,420),W(86,2),.28);put(boing(.3,520),B(86)-.05,.24)
# ===== scene 8: the death of the spiral
dryer(A(87),.8,.18);dots(A(87)+.2,10,.12,.18,466.2);c=C(87,3);[put(chirp(500+90*(i%4),380+70*(i%4),.2,4),c+i*.17,.18,math.sin(i*2)*.7) for i in range(6)]
put(sweep(.5,[700,1700,700],.5),A(88),.24);twang(W(88,2)-.05,300,.2);put(chirp(800,240,.6,2),B(88)-.2,.22)
pencil(W(89,0)-.02,8,.11,.3);paper(A(89),.24);c=C(89,2);put(bell(196,2.4,2),c,.34);put(pad([98,116.5,146.8],1.6,.1,.8),c,.34)
yell(A(90),1,.26);paper(A(90)+.1,.3);c=C(90,1);put(chirp(600,260,.5,3),c+.1,.24);sting(c,.24)
[put(chirp(760/1.1**i,560/1.1**i,.2,4),A(91)+i*.24,.2,(-1)**i*.2) for i in range(4)];put(np.sign(np.sin(2*np.pi*140*tt(.4)))*np.hanning(len(tt(.4))),W(91,1)+.1,.16);goo(W(91,3)-.1,.9,.32)
[squelch(A(92)+.05+i*.28,.32,(-1)**i*.4) for i in range(5)];yell(W(92,2),4,.24);put(boing(.35,520),B(92)-.05,.24)
put(clack(.8),A(93),.3);[put(chirp(900+50*(i%3),1000+60*(i%3),.06,6),W(93,3)+i*.1,.16,.5*(-1)**i) for i in range(8)];purr(B(93)-.1,523.3,.18)
[put(clack(.6+.05*i),A(94)+.05+i*.3,.38,-.3+.2*i) for i in range(3)];c=C(94,2);put(sweep(.7,[500,2600,900],.7),c,.36);[put(clack(2),c+.05+i*.05,.2,-.6+.08*i) for i in range(14)];ring(c+.2,2,.22)
# ===== scene 9: the photograph is shown
windfx(A(95),2.4,.24);put(pad([110,146.8,174.6],2.6,.4,.8),A(95),.28);c=C(95,2);[put(clack(.7+.1*i),c+.1+i*.3,.34) for i in range(3)];latch(B(95)-.1,.34)
put(clack(.5),W(96,1)-.04,.36);drawer(W(96,2)-.05,.44);chime(W(96,4),(440,554.4,659.3),.18)
put(sweep(.6,[600,2000],.6),A(97),.3);paper(W(97,0)+.1,.34);sting(W(97,2)-.05,.44)
put(boing(.35,210),W(98,1)-.04,.3);heart(W(98,2)-.1,6,.5,.24)
twang(A(99),360,.24);big(W(99,1)-.04,.5);pencil(W(99,2)-.05,9,.1,.28)
put(sweep(.3,[500,2600],.6),A(100),.32);lampon(W(100,1)-.03,.44);sting(W(100,1),.34)
paper(A(101),.3);put(clack(.4),W(101,0),.44);put(chirp(420,140,.7,2),W(101,1)-.03,.26);paper(B(101)-.08,.28)
[(paper(W(102,1)-.1+i*.42,.32,-.5+.5*i),put(pop(480+80*i),W(102,1)+i*.42,.22,-.5+.5*i)) for i in range(3)];c=W(102,4)-.05;tickt(c,8,.8,.22)
latch(W(103,2)-.05,.36);c=C(103,3);[put(clack(.6+.1*(i%2)),c+i*.17,.34,-.5+.15*i) for i in range(6)];ring(W(103,4)+.1,1,.24);put(boing(.35,200),B(103)-.05,.24)
put(bell(1046.5,.6,6),A(104)+.05,.22);put(boing(.25,420),W(104,2)-.03,.22);c=C(104,3);put(chirp(200,1300,.16,3),c+.35,.34);put(pop(620),c+.5,.36);bite(c+.6,2,.16,.3)
# ===== scene 10: two threads, the zip, the copy
put(sweep(.6,[500,1500,700],.6),A(105),.28);chime(W(105,1),(523.3,784),.18);c=C(105,2);put(thump(90,44,.3,10),c+.05,.6);put(chirp(1300,260,.6,1.6),c+.08,.3,.5)
[put(clack(1+.06*i),A(106)+.05+i*.12,.3) for i in range(5)];c=C(106,2);[(put(pop(480+90*i),c+.05+i*.22,.32,-.45+.3*i),put(bell((523.3,587.3,659.3,784)[i],.7,6),c+.05+i*.22,.2)) for i in range(4)]
latch(W(107,2)-.04,.46,-.4);latch(W(107,5)-.04,.46,.4);chime(W(107,6),(659.3,784,987.8,1318.5),.2)
[put(thump(120,64,.16,14),W(108,k)-.03,.44,p) for k,p in ((1,0),(2,-.4),(4,.4))];put(boing(.3,440),B(108)-.05,.24)
windfx(A(109),2.0,.1);put(bell(196,2.0,2.2),A(109)+.1,.16);pencil(W(109,3),10,.14,.26)
pencil(A(110),4,.12,.24);latch(W(110,0),.42);latch(W(110,2)-.03,.42);latch(W(110,5)-.03,.42);chime(W(110,5),(587.3,740,880,1174.7),.2)
steps(A(111),3,.4,.36,.5);put(pad([98,146.8,185],B(111)-A(111)+.3,.2,.6),A(111),.32);[put(bell(f,1.2,4),W(111,4)-.05+i*.3,.24) for i,f in enumerate((784,880))]
put(sweep(.4,[600,2600],.5),A(112),.26);yell(A(112)+.1,1,.22);c=C(112,3);zips(c+.05,.85,.5);chime(c+.6,(523.3,659.3,784,1046.5),.18)
[(put(pop(420+34*i),A(113)+.1+i*.16,.26,(-1)**i*.5),put(clack(1.1+.1*(i%3)),A(113)+.12+i*.16,.22,(-1)**i*.5)) for i in range(int((B(113)-A(113))/.16))];big(B(113)-.08,.46)
[put(boing(.3,440+60*i),A(114)+.05+i*.25,.26,-.5+i) for i in range(2)];c=C(114,2);put(bell(2093,.6,8),c+.1,.2,-.5);put(bell(2349,.6,8),c+.35,.2,.5);yell(c+.2,2,.2)
[(put(pop(420*2**(i/3)),A(115)+.1+i*.35,.32),[put(pop(520+60*j),A(115)+.12+i*.35+j*.03,.12,math.sin(j)*.7) for j in range(2**i)]) for i in range(4)];c=C(115,3);[put(chirp(400+50*i,900+60*i,.14,5),c+.05+i*.1,.2,-.6+.14*i) for i in range(9)];purr(W(115,5),587.3,.22)
# ===== scene 11: three articles in one journal
put(sweep(.5,[500,1800],.6),A(116),.26);[put(chirp(2000+200*(i%3),2600,.08,6),A(116)+.1+i*.16,.12,.5) for i in range(4)];c=C(116,1);[paper(c+.05+i*.26,.34,-.4+.4*i) for i in range(3)]
[paper(A(117)+i*.2,.26) for i in range(3)];put(clack(.5),W(117,2)-.03,.44);c=C(117,3);shut(c+.05,.44);purr(c+.1,523.3,.2)
[put(clack(1),A(118)+.05+i*.14,.18,-.4+.1*i) for i in range(6)];put(chirp(900,160,1.1,1.2),W(118,2),.3);put(thump(66,36,.6,6),B(118)-.1,.5)
put(boing(.35,400),A(119)+.05,.22);put(pad([98,116.5],1.6,.2,.6),W(119,2),.28)
[drawer(A(120)+.05+i*.38,.34) for i in range(4)];c=C(120,4);put(clack(.4),c+.05,.44);[put(sweep(.2,[2400,1200],.5),c+.1+i*.2,.2) for i in range(3)]
wire(A(121),5,.12,.24);purr(W(121,1),587.3,.2);c=C(121,2);latch(c+.1,.42);chime(W(121,3),(523.3,659.3,784,1046.5),.2)
put(clack(.4),A(122),.4);paper(W(122,2),.3);c=C(122,4);[(put(clack(1.6),c+i*.1,.26,math.sin(i*2)*.6),put(chirp(300+40*i,240+30*i,.1,5),c+i*.1,.16)) for i in range(8)]
[put(clack(1.2+.05*(i%5)),A(123)+.05+i*.06,.2,-.5+.06*i) for i in range(16)];put(sweep(.6,[600,2600],.5),W(123,1),.28);squelch(W(123,2),.26);big(W(123,3)-.05,.5)
# ===== scene 12: the name comes back
put(pad([110,164.8,220,261.6],B(124)-A(124)+1.0,.5,1.0),A(124)-.05,.36);[put(bell(1046.5*2**((i%5)/12),.6,7),A(124)+.1+i*.05,.08,math.sin(i)*.7) for i in range(37)];put(clack(.4),B(124)-.02,.34);put(bell(440,2.0,2.4),B(124),.2)
windfx(A(125),1.8,.12);c=C(125,3);[put(bell(f,.9,5),c+.1+i*.16,.22,-.4+.3*i) for i,f in enumerate((523.3,659.3,784))];put(pad([98,116.5,146.8],1.6,.2,.7),W(125,4)-.05,.34)
put(thump(84,44,.4,9),A(126),.6);put(chirp(500,200,.4,3),A(126)+.05,.24);[put(thump(100,56,.14,14),W(126,2)+i*.16,.4,(-1)**i*.3) for i in range(3)]
put(clack(.5),W(127,1),.34);c=C(127,4);lampon(c+.05,.44);chime(c+.1,(440,554.4,659.3,880,1108.7),.24);put(pad([110,164.8,220,277.2],1.8,.3,.9),c,.32)
[paper(A(128)+.1+i*.16,.24,-.4+.1*i) for i in range(8)];dots(W(128,3),12,.08,.2,784)
put(sweep(.4,[600,2600],.6),A(129),.26);[put(clack(1+.1*i),W(129,1)-.05+i*.13,.3,-.6+.3*i) for i in range(5)];sting(W(129,3)-.1,.34);latch(B(129)-.08,.44)
goo(A(130),1.2,.26);warp(W(130,2)-.1,1.6,.36);hissfx(B(130)-.1,.7,.36);yell(B(130),3,.24)
engine(A(131),1.8,.3);put(sweep(1.6,[300,2600],.5),A(131)+.1,.3);c=C(131,4);put(thump(80,42,.4,8),c-.1,.5);chime(W(131,5),(523.3,659.3,784,1046.5),.24)
bubbles(A(132),1.6,.22);bulb(W(132,1)+.1,.44);[put(chirp(500+160*i,800+120*i,.12,5),W(132,2)+i*.16,.22,-.4+.4*i) for i in range(3)];put(boing(.35,300),B(132)-.05,.24)
purr(A(133),523.3,.2);crowd(W(133,2),1.6,.2);chime(W(133,4),(659.3,784,987.8,1318.5),.2)
put(clack(.6),A(134),.3);put(sweep(.4,[700,2000],.5),W(134,2)-.05,.24);c=C(134,3);latch(c+.1,.4);purr(c+.2,659.3,.2)
put(clack(.38),W(135,1)-.03,.6);paper(A(135),.34);c=C(135,2);[put(bell(1318.5+60*(i%3),.25,14),c+.05+i*.09,.2,-.4+.05*i) for i in range(14)];big(B(135)-.1,.62)
# ===== scene 13: your question, the next case
put(sweep(.4,[600,2400],.5),A(136)-.03,.28);snap(W(136,3)-.04,.44);chime(W(136,4),(523.3,784),.18)
shut(W(137,1),.36);[(put(sweep(.25,[700,2600],.5),W(137,2)+i*.45-.05,.26,-.4+.4*i),shut(W(137,2)+i*.45+.1,.34,-.4+.4*i)) for i in range(3)];put(thump(60,34,.6,6),W(137,2),.4)
put(clack(.6),A(138),.4);put(chirp(110,160,1.2,1.5),A(138)+.05,.24);c=C(138,2);lampon(c,.36);bite(c+.3,3,.17,.28);put(boing(.35,260),B(138)-.05,.26)
gulp(A(139)+.05,.5);[put(clack(2),A(139)+.2+i*.07,.18,math.sin(i)*.5) for i in range(8)];put(boing(.3,230),B(139)-.05,.28)
[put(pop(460+70*i),A(140)+.1+i*.14,.3,-.3+.15*i) for i in range(5)];purr(W(140,3),587.3,.2)
put(pad([98,146.8,185],B(141)-A(141)+.2,.2,.7),A(141),.34);put(sweep(1.2,[500,3400],.5),W(141,2)-.2,.3);[shut(W(141,3)-.03+i*.07,.36) for i in range(8)];sting(W(141,3),.34)
lampon(A(142),.36);chime(W(142,1),(440,554.4,659.3,880),.22);c=C(142,3);[(put(pop(420+80*(i%4)),c+.1+i*.13,.28,math.sin(i*2)*.6),put(bell(784*2**((i*5%12)/12),.4,9),c+.1+i*.13,.16)) for i in range(9)]
[(put(clack(.9),A(143)+.1+i*.24,.26),put(boing(.2,360+60*(i%3)),A(143)+.1+i*.24,.18,(-1)**i*.4)) for i in range(4)];c=C(143,2);put(chirp(520,240,.45,3),c+.1,.26);huff(B(143)-.05,.26)
put(sweep(.4,[700,2600],.5),A(144),.26);put(chirp(150,260,.7,2),W(144,1)-.05,.26);big(W(144,2)-.04,.44);stars(W(144,2),8,1.0,.12)
[put(clack(.7+.06*i),W(145,i)-.03,.45) for i in range(3)];lampon(W(145,3)-.05,.44);put(impact(),W(145,3)-.05,.46)
yell(A(146),2,.24);dryer(A(146)+.2,END-A(146)-1.0,.3);[squelch(A(146)+.3+i*.4,.26,(-1)**i*.5) for i in range(5)];put(boing(.45,300),B(146)+.1,.3)

# ===== music
cue('Hidden_Agenda',0,A(1)-.05,ss=16,g=2,fi=.004,fo=.05);cue('Sneaky_Snitch',G(1),A(2)-.05,ss=0,g=1,fo=.04);cue('Heroic_Age',G(2),A(3)-.05,ss=48,g=1,fo=.04);cue('Spy_Glass',G(3),A(4)-.05,ss=0,g=2,fo=.03);cue('Hyperfun',G(4),A(7)-.05,ss=0,g=-1,fo=.05)
cue('Comic_Hero',G(7),A(8)-.05,ss=0,g=-1,fo=.04);cue('Investigations',G(8),A(10)-.05,ss=0,g=2,fo=.05);cue('Pamgaea',G(10),A(11)-.05,ss=0,g=1,fo=.04);cue('Quirky_Dog',G(11),A(12)-.05,ss=0,g=0,fo=.04);cue('Hidden_Agenda',G(12),A(13)-.06,ss=48,g=2,fo=.05);cue('Investigations',G(13),A(14)-.1,ss=32,g=2,fo=.12)
cue('Magic_Escape_Room',G(14),A(16)-.05,ss=0,g=1,fo=.05);cue('Fluffing_a_Duck',G(16),A(18)-.05,ss=0,g=0,fo=.05);cue('Sneaky_Adventure',G(18),A(19)-.05,ss=0,g=1,fo=.04);cue('Merry_Go',G(19),A(20)-.05,ss=0,g=0,fo=.04);cue('Monkeys_Spinning_Monkeys',G(20),A(22)-.05,ss=0,g=0,fo=.05);cue('Pamgaea',G(22),A(23)-.05,ss=32,g=1,fo=.05);cue('Spy_Glass',G(23),A(25)-.1,ss=32,g=2,fo=.12)
cue('Quirky_Dog',G(25),A(26)-.05,ss=32,g=0,fo=.04);cue('Floating_Cities',G(26),A(28)-.05,ss=0,g=3,fo=.05);cue('Fluffing_a_Duck',G(28),A(30)-.05,ss=32,g=0,fo=.05);cue('Heroic_Age',G(30),A(32)-.05,ss=0,g=1,fo=.05);cue('Carefree',G(32),A(33)-.05,ss=0,g=0,fo=.04);cue('Sneaky_Adventure',G(33),A(35)-.05,ss=32,g=1,fo=.05);cue('Merry_Go',G(35),A(37)-.05,ss=32,g=0,fo=.05);cue('Magic_Escape_Room',G(37),A(38)-.1,ss=32,g=1,fo=.12)
cue('Sneaky_Snitch',G(38),A(40)-.05,ss=32,g=1,fo=.04);cue('Hyperfun',G(40),A(42)-.05,ss=32,g=-1,fo=.05);cue('Hidden_Agenda',G(42),A(44)-.05,ss=0,g=2,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(44),A(46)-.05,ss=0,g=-1,fo=.04);cue('Merry_Go',G(46),A(49)-.05,ss=64,g=0,fo=.05);cue('Investigations',G(49),A(50)-.05,ss=48,g=2,fo=.04);cue('The_Builder',G(50),A(51)-.05,ss=0,g=1,fo=.04);cue('Heroic_Age',G(51),A(52)-.1,ss=64,g=1,fo=.12)
cue('Sneaky_Adventure',G(52),A(54)-.05,ss=16,g=1,fo=.04);cue('Carefree',G(54),A(57)-.05,ss=32,g=0,fo=.05);cue('Fluffing_a_Duck',G(57),A(59)-.05,ss=48,g=0,fo=.03);cue('Scheming_Weasel_faster',G(59),A(61)-.05,ss=0,g=-1,fo=.05);cue('Lightless_Dawn',G(61),A(62)-.05,ss=16,g=3,fo=.05);cue('Enchanted_Valley',G(62),A(64)-.05,ss=0,g=3,fo=.05);cue('Quirky_Dog',G(64),A(65)-.1,ss=16,g=0,fo=.12)
cue('Spy_Glass',G(65),A(66)-.05,ss=64,g=2,fo=.04);cue('Monkeys_Spinning_Monkeys',G(66),A(67)-.05,ss=32,g=0,fo=.04);cue('Merry_Go',G(67),A(70)-.05,ss=16,g=0,fo=.05);cue('Heroic_Age',G(70),A(71)-.05,ss=32,g=1,fo=.03);cue('Hyperfun',G(71),A(72)-.05,ss=16,g=-1,fo=.04);cue('The_Builder',G(72),A(74)-.05,ss=32,g=1,fo=.04);cue('Fluffing_a_Duck',G(74),A(75)-.05,ss=16,g=0,fo=.04);cue('Heroic_Age',G(75),A(76)-.1,ss=16,g=1,fo=.12)
cue('Run_Amok',G(76),A(77)-.05,ss=0,g=0,fo=.05);cue('Gaslamp_Funworks',G(77),A(80)-.06,ss=0,g=1,fo=.03);cue('Quirky_Dog',G(81),A(82)-.05,ss=48,g=0,fo=.04);cue('Monkeys_Spinning_Monkeys',G(82),A(83)-.05,ss=16,g=0,fo=.04);cue('Magic_Escape_Room',G(83),A(84)-.05,ss=16,g=1,fo=.04);cue('Scheming_Weasel_faster',G(84),A(85)-.05,ss=32,g=-1,fo=.04);cue('Gaslamp_Funworks',G(85),A(86)-.05,ss=32,g=1,fo=.04);cue('Fluffing_a_Duck',G(86),A(87)-.1,ss=0,g=0,fo=.12)
cue('Hidden_Agenda',G(87),A(89)-.05,ss=32,g=2,fo=.05);cue('Midnight_Tale',G(89),A(90)-.05,ss=0,g=2,fo=.04);cue('Sneaky_Snitch',G(90),A(91)-.05,ss=48,g=1,fo=.04);cue('Bittersweet',G(91),A(92)-.05,ss=0,g=2,fo=.03);cue('Hyperfun',G(92),A(93)-.05,ss=48,g=-1,fo=.04);cue('Pamgaea',G(93),W(94,2)-.05,ss=0,g=1,fo=.04);cue('Run_Amok',W(94,2)-.05,A(95)-.1,ss=32,g=0,fo=.12)
cue('Frost_Waltz',G(95),A(96)-.05,ss=0,g=1,fo=.05);cue('Spy_Glass',G(96),A(98)-.05,ss=0,g=2,fo=.03);cue('Scheming_Weasel_faster',G(98),A(100)-.06,ss=16,g=-1,fo=.02);cue('Hidden_Agenda',G(101)-.02,A(102)-.05,ss=48,g=2,fi=.1,fo=.05);cue('Sneaky_Adventure',G(102),A(104)-.05,ss=48,g=1,fo=.05);cue('Fluffing_a_Duck',G(104),A(105)-.1,ss=48,g=0,fo=.12)
cue('Gaslamp_Funworks',G(105),A(107)-.05,ss=16,g=1,fo=.04);cue('The_Builder',G(107),A(108)-.05,ss=16,g=1,fo=.04);cue('Quirky_Dog',G(108),A(109)-.05,ss=0,g=0,fo=.04);cue('Magic_Escape_Room',G(109),A(111)-.05,ss=48,g=1,fo=.05);cue('Spy_Glass',G(111),A(112)-.05,ss=48,g=2,fo=.03);cue('Heroic_Age',G(112),A(114)-.05,ss=0,g=1,fo=.05);cue('Hyperfun',G(114),A(115)-.05,ss=64,g=-1,fo=.05);cue('Wholesome',G(115),A(116)-.1,ss=0,g=1,fo=.12)
cue('Merry_Go',G(116),A(117)-.05,ss=48,g=0,fo=.04);cue('Pamgaea',G(117),A(119)-.05,ss=48,g=1,fo=.05);cue('Investigations',G(119),A(121)-.05,ss=16,g=2,fo=.05);cue('Pamgaea',G(121),A(122)-.05,ss=64,g=1,fo=.05);cue('The_Builder',G(122),A(124)-.12,ss=48,g=1,fo=.15)
cue('Dreamy_Flashback',G(124),A(126)-.05,ss=0,g=2,fi=.2,fo=.05);cue('Quirky_Dog',G(126),A(127)-.05,ss=64,g=0,fo=.05);cue('Wholesome',G(127),A(128)-.05,ss=16,g=1,fo=.05);cue('Magic_Escape_Room',G(128),A(130)-.05,ss=64,g=1,fo=.04);cue('Floating_Cities',G(130),A(131)-.05,ss=32,g=3,fo=.04);cue('Fanfare_for_Space',G(131),A(132)-.05,ss=0,g=1,fo=.04);cue('Carefree',G(132),A(133)-.05,ss=48,g=0,fo=.05);cue('Wholesome',G(133),A(135)-.05,ss=32,g=1,fo=.05);cue('Heroic_Age',G(135),A(136)-.1,ss=48,g=1,fo=.12)
cue('Investigations',G(136),A(137)-.05,ss=0,g=2,fo=.04);cue('Enchanted_Valley',G(137),A(138)-.05,ss=32,g=2,fo=.04);cue('Sneaky_Snitch',G(138),A(140)-.05,ss=16,g=1,fo=.05);cue('Carefree',G(140),A(141)-.08,ss=16,g=0,fo=.08);cue('Lightless_Dawn',G(141),A(142)-.05,ss=32,g=3,fo=.04);cue('Hyperfun',G(142),A(144)-.05,ss=32,g=-1,fo=.05);cue('Merry_Go',G(144),A(145)-.05,ss=16,g=0,fo=.05);cue('Investigations',G(145),A(146)-.05,ss=0,g=2,fo=.03);cue('Run_Amok',G(146),END-.5,ss=0,g=0,fo=.4)
finish()
