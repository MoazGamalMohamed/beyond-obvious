# case 24 (Ibn al-Haytham, who turned the world upside down): effects on every move + music scene by scene.   python ep24/sound.py TL.json VOICEDIR   (run inside ep24/)
# The voice of this case: a dark room, a thread of light that hums, plucked strings, a vain ray that stretches, a sleepy boss brain and its small signals.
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

def run(t,d,g=.2,st=.085): [put(clack(.9+.25*(i%2)),t+i*st,g*(1 if i%2==0 else .75),(-1)**i*.15) for i in range(max(2,int(d/st)))]
def sway(t,d,g=.2): [bo(t+i*.62,250+50*(i%2),g,.5) for i in range(max(1,int(d/.62)))]
def quakefx(t,d=.7,g=.34): rumble(t,d,g);[put(clack(.8+.2*(i%3)),t+.05+i*.07,g*.32,-.5+(i*.618%1)) for i in range(int(d/.07))]
def needle(t,d=.8,g=.16): [put(sweep(.07,[2600,3600,2400],.35,[0,1,0]),t+i*.09,g*(.6+.4*(i%2)),.15) for i in range(max(2,int(d/.09)))]
def iron(t,g=.34,k=0): put(bell(110*2**(k/12),2.0,1.6),t,g);put(bell(277*2**(k/12),1.4,2.4),t+.004,g*.5);put(bell(594*2**(k/12),.7,5),t+.008,g*.2)
def boxs(t,g=.26): put(thump(210,130,.09,24),t,g);put(clack(.6),t+.01,g*.6)
def flap(t,n=4,g=.14): [put(sweep(.12,[500,1100,400],.9,[0,1,0]),t+i*.14,g,-.4+.25*i) for i in range(n)]
def letter(t,g=.24): paper(t,g);ping(t+.12,g*.7)

def beam(t,d=1.0,g=.2,k=0): put(pad([f*2**(k/12) for f in (523.3,784,1046.5)],d,.2,.5),t,g);put(sweep(d,[1200,2600,1800],.5,[.2,1,.1]),t,g*.35)
def stretch(t,d=.7,g=.24): put(chirp(260,900,d,1.5),t,g*.5);put(sweep(d,[400,2400],.5,[.2,1]),t,g*.7)
def shrink(t,d=.45,g=.22): put(chirp(900,260,d,2),t,g*.5);put(sweep(d,[2200,400],.5,[1,.2]),t,g*.6)
def flipfx(t,g=.28): put(sweep(.55,[500,2200,500],.8,[.1,1,.1]),t,g);put(boing(.4,300),t+.3,g*.8)
def off(t,g=.4): put(clack(1.0),t,g);low(t+.03,.6,g*.7)
def on(t,g=.36): put(clack(1.5),t,g);rise(t+.02,.35,g*.6);ping(t+.2,g*.5)
def beads(t,n=5,st=.16,g=.2,k=0): [put(bell(784*2**(((0,2,4,7,9)[i%5]+k)/12),.8,5),t+i*st,g,-.5+i/max(1,n-1)) for i in range(n)]
def board(t,g=.4): put(clack(.45),t,g);put(thump(150,80,.12,18),t+.01,g*.8)
def signal(t,n=6,g=.12): [put(bell((1318.5,1568,1760)[i%3],.25,12),t+i*.09,g,-.6+1.2*(i%5)/4) for i in range(n)]
def yawn(t,g=.2): put(chirp(330,190,.8,1.5),t,g);breath(t,.8,g*.5)
def pour(t,d=.8,g=.2): [drip(t+i*d/8,g*(.7+.3*(i%2)),-.3+(i*.618%.6)) for i in range(8)]
def cat(t,g=.14): put(chirp(620,880,.2,3),t,g);put(chirp(860,520,.28,3),t+.2,g)
def key(t,n=8,g=.24): [put(clack(1.5),t+a,g) for a in np.cumsum([(.09,.22,.09,.09,.22,.22,.09,.3)[i%8] for i in range(n)])]

# ===== scene 1: a man on the ceiling
dark(.1,D(0),.3);t=C(0,3);steps(t-.2,8,.2,.26,1.1);flipfx(C(0,5),.26)
bo(A(1),560,.22);t=C(1,4);[put(clack(1.7+.1*(i%2)),t+i*.07,.16,-.5+.12*i) for i in range(8)]
t=C(2,1);put(boing(.5,210),t,.28);ping(t+.2,.2);t=C(2,4);boom(t+.1,.34);flipfx(t,.22)
creak(A(3)+.1,.5,.2);t=C(3,2);hollow(t,.14);board(C(3,4)-.05,.4)
bo(A(4),340,.24);t=C(4,2);flipfx(t,.32);big(t+.5,.26,(392,466.2,587.3,784))
rise(A(5),.4,.2);t=C(5,2);off(t,.3);heart(t+.5,1,.7,.3)
beam(A(6),D(6),.2);t=C(6,5);put(boing(.35,760),t,.2);[ping(t+.2+i*.16,.14,-.5+.5*i) for i in range(3)]
bo(A(7),480,.24);t=C(7,2);coins(t,6,.16);paper(t+.4,.2)
stretch(A(8),.5,.24);t=C(8,3);stretch(t,.7,.26);put(clack(.9),C(8,7)-.03,.4)
stamp(A(9)+.1,.26);t=C(9,2);flipfx(t,.26);t=C(9,4);[put(clack(.9),t+i*.16,.2) for i in range(3)]
rise(A(10),.5,.22);t=C(10,3);dark(t,1.0,.28);[put(bell(f,.8,5),t+i*.18,.16) for i,f in enumerate((587.3,554.4,440))]
fanf(A(11),.22);t=C(11,3);big(t+.5,.36,(392,493.9,587.3,784))
# ===== scene 2: the boy who asks
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));t=A(12);waves(t+.2,1.6,.2);[put(bell(f,.9,4),t+.4+i*.2,.14) for i,f in enumerate((440,466.2,554.4,587.3,659.3))]
warm(A(13),1.4,.24);t=C(13,2);bo(t,700,.18);[put(boing(.2,500+80*i),t+.3+i*.3,.14) for i in range(2)]
t=A(14);put(bell(880,.6,6),t,.2);put(bell(1174.7,.8,5),t+.16,.2)
crowd(A(15),D(15)*.8,.12);t=C(15,3);pops(t,4,.13,.2,500)
stamp(A(16),.24);t=C(16,4);bo(t,820,.18);rise(t+.2,.4,.18);ping(t+.6,.18)
pen(A(17)+.1,5,.7,.18);t=C(17,3);bo(t,560,.2);paper(t+.4,.2)
rise(A(18),.8,.28);t=C(18,4);fanf(t,.26);big(t+.4,.3,(440,554.4,659.3,880))
hush(A(19),.6,.14);t=C(19,2);stretch(t,.5,.2);t=C(19,5);ping(t,.18,-.4);ping(C(19,7),.18,.4)
whoosh(A(20),.24);t=C(20,4);put(boing(.3,420),t,.22,-.4);put(boing(.3,620),C(20,6),.22,.4)
bo(A(21),620,.24);t=C(21,2);paper(t,.26);stamp(t+.35,.24)
rise(A(22),.4,.22);t=C(22,3);whoosh(t,.28,.8);[put(bell((784,880,987.8)[i%3],.4,7),t+.1+i*.13,.13,-.6+.2*i) for i in range(6)]
# ===== scene 3: Mister Ray
brass(A(23),.2);t=C(23,3);stretch(t+.1,.9,.3);strokes(t+.9,3,.3,.14)
twang(A(24),.24,5);t=C(24,2);stretch(t,.4,.22);t=C(24,5);put(clack(1.0),t+.1,.36);t=C(24,6);shrink(t,.45,.24);ping(t+.4,.2)
bo(A(25),520,.24);t=C(25,2);put(chirp(300,1000,.18,4),t,.2);splat(t+.2,.2)
twang(A(26),.2,9);t=C(26,3);drip(t,.22);drip(t+.3,.18,.3);bo(t+.5,300,.18)
brass(A(27),.22);t=C(27,3);[put(clack(1.2),t+i*.1,.12) for i in range(9)];beads(t+.2,5,.18,.14)
book(A(28),.32);t=C(28,3);stamp(t,.3);suspect(C(28,4))
bo(A(29),330,.26);t=C(29,3);fanf(t,.18);creak(t+.5,.3,.14)
board(A(30),.34);t=C(30,2);stamp(t+.1,.36);low(t+.3,.6,.2)
# ===== scene 4: the sun hurts
rise(A(31),.6,.24);beam(A(31),1.2,.2,5);t=C(31,3);[snap(t+i*.18,.2) for i in range(2)]
sting(A(32),.32);t=C(32,3);stamp(t,.36);[put(bell(330,.4,7),t+.3+i*.24,.16) for i in range(3)]
breath(A(33),.7,.24);t=C(33,2);bo(t,300,.22);creak(t+.3,.4,.16)
stretch(A(34),.6,.22);t=C(34,5);snap(t,.26);dark(t+.1,.9,.24)
bo(A(35),560,.2);t=C(35,2);whoosh(t,.3);put(clack(.7),t+.35,.34);t=C(35,4);[put(clack(.9),t+i*.14,.2) for i in range(3)]
rise(A(36),.5,.2);t=C(36,4);off(t+.1,.3)
ping(A(37),.2);t=C(37,2);[put(boing(.2,440),t+i*.3,.16) for i in range(2)];beam(t,.9,.14)
warm(A(38),1.2,.24);t=C(38,3);stamp(t,.24);ping(t+.15,.2)
fanf(A(39),.24);t=C(39,3);stamp(t-.2,.36);on(t+.2,.24)
# ===== scene 5: the stars, and the dark
bo(A(40),640,.2);t=C(40,4);stars(t,14,1.6,.1)
[put(boing(.2,520),A(41)+i*.12,.18,-.3+.6*i) for i in range(2)];t=C(41,2);stars(t,8,.7,.12);ping(t+.2,.2)
stretch(A(42),.8,.28);t=C(42,3);shrink(t,.35,.22);[put(clack(2.0),t+.5+i*.08,.16) for i in range(7)]
run(A(43),D(43)*.45,.18,.1);t=C(43,3);breath(t,.6,.24);bo(t+.5,280,.2);drip(B(43)-.25,.24)
hollow(A(44),.16);t=C(44,3);off(t+.05,.46)
dark(A(45),1.2,.24);[put(clack(.8),A(45)+.3+i*.4,.2,-.5+.5*i) for i in range(3)];bo(B(45)-.4,360,.18)
hush(A(46),.7,.14);t=C(46,5);dark(t,1.2,.28);[put(boing(.2,240),t+.3+i*.2,.14) for i in range(2)]
bo(A(47),520,.22);t=C(47,3);[put(clack(1.4),t+i*.13,.22,-.3+.15*i) for i in range(5)]
crossed(A(48)+.05);t=C(48,2);sad(t,.2);low(t+.6,.7,.24)
boom(A(49),.38);t=C(49,2);board(t,.3);t=C(49,5);rise(t,.6,.26);ping(t+.6,.2)
# ===== scene 6: a house full of darkness
dark(A(50),D(50),.24);t=C(50,3);stamp(t,.2);t=C(50,6);door(t,.4);put(clack(1.1),t+.3,.34);[put(clack(1.2),t+.7+i*.12,.1) for i in range(6)]
bo(A(51),700,.22);t=C(51,2);pops(t,4,.1,.18);bo(t+.5,480,.18)
hollow(A(52),.16);t=C(52,3);tick(t,5,.9,.2);warm(C(52,5),1.0,.22)
board(C(53,1),.4);board(C(53,1)+.35,.36);t=C(53,2);paper(t,.24);[put(thump(170,90,.08,24),t+.2+i*.16,.26) for i in range(4)]
splat(A(54),.28);put(chirp(500,1100,.2,4),A(54)+.05,.2);t=C(54,3);bo(t,680,.24)
bo(A(55),260,.22);t=C(55,3);flap(t,4,.18);pads(t+.3,4,.16,.2)
hush(A(56),.6,.14);t=C(56,3);creak(t,.45,.24);put(clack(.9),t+.45,.34);beam(t+.5,1.3,.26)
# ===== scene 7: Light comes in
beam(A(57),1.4,.26,5);stars(A(57),8,.8,.1);t=C(57,3);chime(t,(784,987.8,1174.7,1568),.2)
bo(A(58),600,.22);t=C(58,3);tick(t,8,.8,.22);ping(t+.7,.2)
paper(A(59),.24);t=C(59,3);whoosh(t,.26);beam(t+.2,.9,.18,7);pops(t+.4,4,.12,.16,700)
warm(A(60),1.2,.24);t=C(60,4);rise(t,.4,.2);ping(t+.4,.18)
[on(A(61)+.4+i*.24,.2) for i in range(5)];t=C(61,4);beads(t,5,.13,.16)
door(C(62,1)-.1,.34);t=C(62,2);beam(t,1.2,.18);beads(t+.2,5,.15,.2)
t=C(63,1);beads(t-.2,5,.09,.2);t=C(63,3);beads(t-.2,5,.09,.2,2);t=C(63,5);put(clack(.9),t,.3);ping(t+.05,.24)
bo(A(64),520,.2);t=C(64,3);crowd(t,1.2,.18);[bo(t+i*.2,300+60*(i%3),.13) for i in range(5)]
chime(A(65),(987.8,1174.7,1318.5),.16);t=C(65,2);[whoosh(t+i*.3,.18,.3) for i in range(3)];beam(t,1.2,.14,7)
# ===== scene 8: cover one lamp
rise(A(66),.4,.2);t=C(66,2);board(t+.3,.3);ping(t+.1,.14)
bo(A(67),620,.2);t=C(67,1);board(t+.1,.42);low(t+.2,.4,.2)
t=C(68,1);shrink(t,.4,.24);put(bell(523.3,.6,6),t+.35,.18,.5);t=C(68,3);suspect(t)
bo(A(69),380,.26);t=C(69,4);drum(t,4,.12,.3);sad(t+.4,.16)
rise(A(70),.5,.22);t=C(70,2);snap(t,.24);t=C(70,4);on(t,.3);beads(t+.2,5,.1,.18)
strokes(A(71),3,.4,.18);t=C(71,4);put(sweep(.7,[600,2600],.4,[.3,1]),t,.2);twang(t+.4,.3,2);stamp(t+.7,.24)
# ===== scene 9: the strings
twang(A(72),.24);t=C(72,3);[twang(t+i*.2,.2,(0,4,7)[i],-.4+.4*i) for i in range(3)]
twang(A(73),.24,7);t=C(73,3);put(chirp(1200,420,.9,1.2),t,.12);beam(t,1.0,.18,3);ping(t+.9,.2,.3)
twang(A(74),.24,-5);t=C(74,4);put(chirp(420,1200,.9,1.2),t,.12);beam(t,1.0,.18);ping(t+.9,.24,.3)
whoosh(A(75),.26);t=C(75,3);creak(t-.2,.25,.14);put(sweep(.6,[800,2600],.4,[.3,1]),t,.22);beads(t+.3,3,.14,.14)
[twang(A(76)+i*.24,.22,(0,7)[i],-.4+.8*i) for i in range(2)];t=C(76,2);snap(t,.24);t=C(76,4);flipfx(t,.36);big(t+.5,.28,(392,493.9,587.3,784))
bo(A(77),480,.2);t=C(77,3);flipfx(t,.24);bo(t+.5,300,.18)
crowd(A(78),D(78)*.5,.12);t=C(78,3);coins(t,4,.14);t=C(78,5);beam(t,.8,.2);flipfx(t,.2)
bo(A(79),420,.22);t=C(79,2);rumble(t,.5,.2);[put(bell(1760,.3,10),t+.1+i*.14,.13) for i in range(3)]
# ===== scene 10: the hole in your face
stamp(A(80),.24);t=C(80,3);whoosh(t,.22);put(bell(1568,1.0,3),t+.2,.2)
rise(A(81),.6,.2);t=C(81,2);ping(t+.3,.22)
bo(A(82),640,.2);t=C(82,2);put(bell(659.3,.8,4),t,.24)
t=C(83,1);put(bell(659.3,.5,6),t,.2);crossed(t+.3);t=C(83,3);rush(t,.8,.3);hollow(t+.4,.2)
bo(A(84),760,.26);t=C(84,2);[put(boing(.25,420),t+i*.2,.2,-.4+.8*i) for i in range(2)]
ping(A(85),.2);t=C(85,1);chime(t-.1,(784,987.8,1174.7),.18);t=C(85,3);rush(t,.9,.24);dark(t+.2,.9,.22)
beam(A(86),.7,.2,5);t=C(86,2);shrink(t,.5,.22);t=C(86,5);stretch(t,.6,.22);dark(t-.3,.8,.18)
rise(A(87),.4,.2);t=C(87,4);off(t,.36);t=C(87,7);on(t,.38)
beam(A(88),1.0,.2);t=C(88,4);[put(sweep(.3,[900,2800],.4,[.3,1,.1]),t+i*.12,.16,-.7+.28*i) for i in range(6)];stars(t,8,.8,.09)
bo(A(89),700,.22);t=C(89,3);chime(t,(987.8,1174.7,1480),.18)
for k_,q in enumerate((1,3,5)): whoosh(C(90,q)-.2,.26,.4);put(bell((659.3,784,1046.5)[k_],.8,5),C(90,q)+.1,.24)
fanf(A(91),.24);t=C(91,3);big(t+.1,.34,(523.3,659.3,784,1046.5));beam(t+.3,1.0,.2,5)
# ===== scene 11: a new job for the ray, and a mistake
sad(A(92),.18);t=C(92,2);door(t+.4,.34);[put(clack(1.3),t+.6+i*.1,.16) for i in range(3)]
strokes(A(93)+.2,3,.6,.2);t=C(93,3);book(t,.3);chime(t+.2,(659.3,830.6,987.8),.18)
twang(A(94),.26,9);t=C(94,3);fanf(t,.2);stars(t+.2,6,.6,.1)
creak(A(95)+.1,.4,.16);t=C(95,3);boom(t,.34);tick(t+.4,4,.8,.2)
flipfx(A(96)+.3,.26);t=C(96,5);rise(t,.5,.2);[put(bell(f,.7,5),t+.4+i*.16,.18) for i,f in enumerate((587.3,698.5,880))]
strokes(A(97),4,.6,.2);t=C(97,3);bo(t,360,.2);creak(t+.3,.4,.16)
sting(A(98),.32);t=C(98,1);crossed(t+.1);bo(t+.6,200,.26)
rise(A(99),.3,.18);t=C(99,2);board(t,.4);ping(t+.3,.2)
[put(clack(1.4),A(100)+.2+i*.09,.13) for i in range(10)];t=C(100,4);put(bell(784,.8,4),t,.24);t=C(100,6);fanf(t,.22)
book(A(101),.3);t=C(101,4);strokes(t,5,.8,.2);ping(t+.9,.2)
beam(A(102),.8,.2);t=C(102,4);flipfx(t+.2,.26);t=C(102,6);stamp(t+.1,.3)
bo(A(103),300,.2);t=C(103,3);warm(t,1.6,.28,(261.6,329.6,392,523.3));chime(t+.2,(784,987.8,1174.7),.16)
bo(A(104),560,.22);t=C(104,3);flipfx(t,.26);[bo(t+.3+i*.2,300+80*i,.14) for i in range(3)]
hollow(A(105),.18);t=C(105,1);rise(t,.6,.22);[put(clack(1.0),t+.5+i*.14,.18) for i in range(3)]
# ===== scene 12: the boss in the dark
run(A(106),D(106)*.7,.18,.12);t=C(106,3);whoosh(t,.3,.9);signal(t,10,.12)
[put(clack(.6),A(107)-.35+i*.15,.34) for i in range(3)];t=C(107,3);brass(t,.26,0,-5);big(t+.2,.26,(196,246.9,293.7,392));t=C(107,5);stamp(t,.22)
hollow(A(108),.2);t=C(108,3);[put(clack(.8),t+i*.22,.2,-.5+.5*i) for i in range(3)]
yawn(A(109),.2);t=C(109,3);low(t,.8,.2);signal(t+.5,6,.1)
bo(A(110),640,.24);t=C(110,3);off(t,.24);bo(t+.5,420,.18)
signal(A(111),12,.14);t=C(111,3);curt=sweep(.6,[400,1600,700],.7,[.2,1,.2]);put(curt,t,.22);chime(t+.4,(523.3,659.3,784),.18)
bo(A(112),240,.22);t=C(112,1);flipfx(t,.22);t=C(112,3);gulp(t,.24);snap(t+.5,.2);ping(t+.6,.2)
paper(A(113),.24);t=C(113,3);strokes(t,4,.7,.2);stamp(C(113,5),.24)
# ===== scene 13: the upside down glasses, the moon
rise(A(114),.4,.2);t=C(114,2);put(clack(1.2),t+.2,.36);t=C(114,3);flipfx(t,.32);dark(t,.9,.2)
bo(A(115),260,.22);t=C(115,4);[splat(t+.1,.2),put(clack(.6),t+.35,.4),bo(t+.6,220,.2)]
bo(A(116),700,.22);t=C(116,1);snap(t,.2);t=C(116,2);[put(bell(1760,.3,10),t+i*.13,.12) for i in range(3)]
flipfx(A(117),.24);t=C(117,2);pour(t,.9,.26);splat(t+.7,.26)
[put(clack(1.3),A(118)+i*.1,.12) for i in range(5)];t=C(118,3);[put(boing(.2,520+90*(i%4)),t+i*.17,.16,-.5+.25*(i%4)) for i in range(6)];ping(B(118)-.2,.2)
yawn(A(119),.16);t=C(119,3);gulp(t,.22);brass(t+.3,.2,0,-5)
dark(A(120),1.0,.22);t=C(120,3);put(curt,t-.1,.26);[put(bell(f,.6,6),t+.2+i*.12,.18) for i,f in enumerate((587.3,622.3,554.4))]
for i in range(4): put(sweep(.22,[500,1500],.7,[.2,1]),A(121)+.1+i*.36,.24);put(clack(.8),A(121)+.3+i*.36,.16)
bo(B(121)-.3,420,.22)
whoosh(A(122),.24);t=C(122,1);put(boing(.25,520),t,.2);off(t+.2,.2);t=C(122,3);put(chirp(330,760,1.0,1),t,.14);stars(t,8,1.0,.09)
shrink(A(123),.4,.2);t=C(123,3);whoosh(t,.2);put(boing(.25,520),t+.3,.22);ping(t+.5,.2)
strokes(A(124),2,.4,.2);ping(A(124)+.4,.2,-.3);ping(A(124)+.6,.2,.3);t=C(124,3);crossed(t+.1);bo(t+.5,260,.2)
for i in range(3): put(sweep(.22,[500,1500],.7,[.2,1]),A(125)+.05+i*.4,.22)
t=C(125,2);chime(t,(523.3,622.3,784,932.3),.2);bo(B(125)-.3,300,.18)
# ===== scene 14: his rule
pen(A(126)+.1,8,1.1,.22);t=C(126,3);ping(t+.2,.2)
[whoosh(A(127)+i*.32,.24,.25) for i in range(3)];[put(clack(1.6),A(127)+.12+i*.32,.24) for i in range(3)];t=C(127,5);put(bell(1568,1.0,3),t,.22);suspect(t+.1)
stamp(A(128),.26);t=C(128,3);sad(t,.2);bo(t+.7,300,.2)
bo(A(129),240,.24);t=C(129,3);munch(t,4,.22);[put(clack(2.1),t+.7+i*.1,.12) for i in range(4)]
book(A(130),.3);[(whoosh(A(130)+.4+i*D(130)/4.4,.2,.35),put(clack(.8),A(130)+.75+i*D(130)/4.4,.24,-.5+.33*i)) for i in range(4)];warm(A(130),2.0,.2)
bo(A(131),620,.2);t=C(131,3);snap(t,.3);ping(t+.1,.18);put(sweep(.4,[2000,6000],.6,[1,.2]),t+.02,.16)
chime(A(132),(659.3,784,987.8),.16);t=C(132,2);stamp(t,.24);tick(t+.3,4,.7,.2)
board(A(133)+.05,.34);flap(A(133)+.4,6,.16);t=C(133,3);snap(t,.2);t=C(133,6);creak(t-.4,.3,.18);big(t,.26,(523.3,659.3,784,1046.5))
# ===== scene 15: a room in every phone
ping(A(134),.2);t=C(134,2);[put(bell(q,.4,8),t+i*.1,.16) for i,q in enumerate((1046.5,1318.5,1568))];t=C(134,3);rush(t,.7,.22);beam(t+.4,.8,.18)
flipfx(A(135)+.1,.24);t=C(135,4);flipfx(t,.3);ping(t+.7,.24)
bo(A(136),560,.18);t=C(136,2);board(t,.34);t=C(136,3);splat(t+.1,.16);put(clack(2.0),t+.15,.34);beam(t+.2,.4,.16);t=C(136,5);paper(t,.32)
big(A(137),.28,(659.3,784,987.8,1318.5));t=C(137,2);flipfx(t,.26);pops(t+.3,5,.1,.16)
board(C(138,1)-.05,.46);stamp(C(138,1),.4);t=C(138,2);beam(t,1.6,.22);put(sweep(.9,[600,2400],.4,[.3,1]),t,.2);t=C(138,5);flipfx(t,.32);big(t+.4,.34,(392,493.9,587.3,784))
hollow(A(139),.16);t=C(139,4);put(clack(.8),t,.3);beam(t,1.2,.18);t=C(139,6);[(whoosh(t-.2+i*.45,.18,.3),put(bell((784,880,987.8,1174.7)[i],.7,5),t+i*.45,.2)) for i in range(4)]
bo(A(140),660,.22);t=C(140,4);warm(t-.3,1.4,.28);chime(t,(784,987.8,1174.7),.18)
pops(A(141)+.05,5,.14,.26,520);t=C(141,3);ping(t+.1,.22)
# ===== scene 16: who is sending?
dark(A(142),D(142),.24);key(C(142,2),8,.3);t=C(142,5);boom(t,.34);creak(t+.3,.3,.16);key(t+.5,4,.26)
key(A(143)+.1,5,.2);t=C(143,2);cat(t+.5,.18);bo(t,420,.2)
rise(A(144),.7,.28);t=C(144,1);[put(sweep(.4,[700,2200],.4,[.2,1,.1]),t+i*.3,.2,-.6+.4*i) for i in range(4)];boom(C(144,2),.32)
fanf(A(145),.22);t=C(145,3);big(t+.9,.36,(392,493.9,587.3,784))
windfx(A(146),min(D(146)+1.0,3.4),.3);t=C(146,3);bo(t,360,.2);[put(clack(2.2),t+.4+i*.06,.14) for i in range(16)];put(clack(.7),B(146)+.35,.4)

# ===== music
SC=[(0,'Lightless_Dawn',0,2),(1,'Quirky_Dog',0,0),(2,'Hidden_Agenda',0,2),(4,'Sneaky_Snitch',0,1),(5,'Ibn_Al-Noor',0,1),(6,'Investigations',0,2),(7,'Monkeys_Spinning_Monkeys',0,0),(8,'Scheming_Weasel_faster',0,-1),(9,'Spy_Glass',0,2),(11,'Heroic_Age',0,1),
 (12,'Desert_City',0,1),(14,'Wholesome',0,1),(15,'Fluffing_a_Duck',0,0),(16,'Hyperfun',0,-1),(17,'Pixel_Peeker_Polka_-_faster',0,-1),(18,'Ibn_Al-Noor',20,1),(20,'Investigations',16,2),(21,'Carefree',0,0),(22,'Sneaky_Adventure',0,1),
 (23,'Fairytale_Waltz',0,1),(24,'Gaslamp_Funworks',0,1),(25,'Fluffing_a_Duck',16,0),(26,'Fairytale_Waltz',16,1),(27,'Mischief_Maker',0,1),(28,'Desert_City',20,1),(29,'Quirky_Dog',16,0),(30,'Heroic_Age',16,1),
 (31,'Pamgaea',0,1),(32,'Hidden_Agenda',16,2),(33,'Merry_Go',0,0),(34,'Ibn_Al-Noor',40,1),(35,'Sneaky_Snitch',16,1),(36,'Dreamy_Flashback',0,1),(37,'Monkeys_Spinning_Monkeys',16,0),(38,'Magic_Escape_Room',0,1),(39,'Comic_Hero',0,-1),
 (40,'Enchanted_Valley',0,2),(41,'Floating_Cities',0,2),(42,'Run_Amok',0,-1),(43,'Hyperfun',16,-1),(44,'Midnight_Tale',0,2),(45,'Scheming_Weasel_faster',16,-1),(46,'Hidden_Agenda',32,2),(47,'Quirky_Dog',32,0),(48,'Bittersweet',0,2),(49,'Heroic_Age',32,1),
 (50,'Desert_City',44,1),(51,'Carefree',16,0),(52,'Ibn_Al-Noor',60,1),(53,'Sneaky_Snitch',32,1),(54,'Merry_Go',16,0),(56,'Lightless_Dawn',16,3),
 (57,'Magic_Escape_Room',16,1),(58,'Pixel_Peeker_Polka_-_faster',16,-1),(59,'Dream_Catcher',0,2),(60,'Desert_City',64,1),(61,'The_Builder',0,1),(62,'Perspectives',0,2),(63,'Investigations',32,2),(64,'Monkeys_Spinning_Monkeys',32,0),(65,'Frost_Waltz',0,1),
 (66,'Wallpaper',0,1),(67,'Fluffing_a_Duck',32,0),(68,'Hidden_Agenda',48,2),(69,'Run_Amok',16,-1),(70,'Mischief_Maker',16,1),(71,'Comic_Hero',16,-1),
 (72,'The_Builder',16,1),(73,'Gaslamp_Funworks',16,1),(75,'Magic_Escape_Room',32,1),(76,'Fanfare_for_Space',0,1),(77,'Quirky_Dog',48,0),(78,'Wholesome',16,1),(79,'Hyperfun',32,-1),
 (80,'Ibn_Al-Noor',80,1),(82,'Sneaky_Adventure',16,1),(83,'Spy_Glass',16,2),(84,'Scheming_Weasel_faster',32,-1),(85,'Midnight_Tale',16,2),(86,'Perspectives',16,2),(87,'Wallpaper',16,1),(88,'Floating_Cities',16,2),(89,'Merry_Go',32,0),(90,'Fairytale_Waltz',32,1),(91,'Heroic_Age',48,1),
 (92,'Bittersweet',16,2),(93,'Dreamy_Flashback',16,1),(94,'Gaslamp_Funworks',32,1),(95,'Investigations',48,2),(96,'Pamgaea',16,1),(98,'Sneaky_Snitch',48,1),(99,'Desert_City',84,1),(100,'Secret_of_Tiki_Island',0,1),(102,'Dream_Catcher',16,2),(103,'Wholesome',32,1),(104,'Fluffing_a_Duck',48,0),(105,'Hidden_Agenda',24,2),
 (106,'Sneaky_Adventure',32,1),(107,'Mischief_Maker',32,1),(108,'Lightless_Dawn',32,3),(109,'Wallpaper',32,1),(110,'Carefree',32,0),(111,'Magic_Escape_Room',48,1),(112,'Quirky_Dog',24,0),(113,'Ibn_Al-Noor',100,1),
 (114,'The_Builder',32,1),(115,'Run_Amok',32,-1),(116,'Pixel_Peeker_Polka_-_faster',32,-1),(117,'Hyperfun',48,-1),(118,'Merry_Go',48,0),(119,'Mischief_Maker',48,1),
 (120,'Midnight_Tale',32,2),(121,'Fairytale_Waltz',48,1),(122,'Enchanted_Valley',16,2),(124,'Spy_Glass',32,2),(125,'Gaslamp_Funworks',48,1),
 (126,'Desert_City',104,1),(127,'Heroic_Age',24,1),(128,'Scheming_Weasel_faster',48,-1),(129,'Monkeys_Spinning_Monkeys',48,0),(130,'Fanfare_for_Space',16,1),(131,'Comic_Hero',32,-1),(132,'Investigations',24,2),(133,'Sneaky_Snitch',24,1),
 (134,'Floating_Cities',32,2),(135,'Perspectives',32,2),(136,'The_Builder',48,1),(137,'Carefree',48,0),(138,'Fanfare_for_Space',32,1),(139,'Dreamy_Flashback',32,1),(140,'Wholesome',24,1),(141,'Fluffing_a_Duck',24,0),
 (142,'Hidden_Agenda',40,2),(143,'Quirky_Dog',40,0),(144,'Spy_Glass',48,2),(145,'Heroic_Age',40,1),(146,'Bittersweet',32,2)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
