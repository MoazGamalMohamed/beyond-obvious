# case 25 (the telegraph that wrote with no battery, 1859): effects on every move + music scene by scene.   python ep25/sound.py TL.json VOICEDIR   (run inside ep25/)
# The voice of this case: the tick of the telegraph (short and long), a soft crackle, the hum of a big magnet, warm brass for the Sun, a small trembling needle.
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

def crackle(t,d=.6,g=.12): [put(sweep(.04,[4200,1400],.6,[1,.3]),t+d*(i*.618%1),g*(.5+.5*((i*3)%4)/3),-.5+(i*.38%1)) for i in range(int(d*14))]
def mag(t,d=1.0,g=.2,k=0): put(pad([f*2**(k/12) for f in (110,164.8,220)],d,.25,.5),t,g);put(sweep(d,[200,420,220],.5,[.2,1,.2]),t,g*.5)
def sunw(t,d=1.2,g=.24,k=0): put(pad([f*2**(k/12) for f in (174.6,220,261.6,349.2)],d,.2,.5),t,g)
def shiver(t,d=.6,g=.12): [put(bell(1568+90*(i%2),.12,18),t+i*.05,g*(.6+.4*(i%3)/2)) for i in range(int(d/.05))]
def ticks(t,n=4,st=.25,g=.2): [put(clack(1.3+.25*(i%2)),t+i*st,g) for i in range(n)]
def purr(t,d=.9,g=.12): [put(thump(70,52,.05,40),t+i*.06,g*(1+.4*math.sin(i*.6))) for i in range(int(d/.06))]
def scarfw(t,d=.9,g=.26): put(sweep(d,[500,1500,600],1.0,[.1,1,.1]),t,g);flap(t+.05,max(2,int(d/.15)),g*.5)
def lampon(t,g=.22): put(clack(1.6),t,g);put(bell(1046.5,.9,4),t+.03,g*.8);put(bell(1568,.7,5),t+.1,g*.6)
import math

# ===== scene 1: a machine that writes alone
dark(.1,D(0),.24);key(.15,9,.3);t=C(0,3);low(t,.5,.2);creak(t+.2,.3,.12)
bo(A(1),620,.2);key(A(1)+.2,5,.16);t=C(1,2);whoosh(t,.2,.3);bo(t+.3,480,.2)
purr(A(2),1.0,.16);t=C(2,2);strokes(t,5,.6,.16);bo(t+.7,360,.18)
crackle(A(3),.9,.16);key(A(3)+.1,4,.2);t=C(3,3);[creak(t+i*.35,.22,.14) for i in range(2)]
rise(A(4),.7,.26);big(A(4)+.5,.24,(293.7,349.2,440,587.3));t=C(4,5);[put(bell(440,1.0,3),t+i*.42,.14) for i in range(2)]
[put(chirp(2100+240*(i%3),2700+200*(i%2),.09,9),A(5)+.1+i*.16,.08,-.4+.2*(i%5)) for i in range(7)];t=C(5,3);[put(bell(1760,.08,16),t+i*.06,.09) for i in range(12)]
crowd(A(6),D(6)*.7,.1);paper(A(6)+.3,.24);t=C(6,4);ping(t,.14)
flash=C(7,3);rise(A(7),.5,.2);[put(sweep(.2,[1200,4200],.5,[1,.2]),flash+i*.22,.2) for i in range(2)];t=C(7,5);low(t,.8,.2);sad(t+.1,.12)
hollow(A(8),.16);t=C(8,4);put(boing(.3,340),t,.2)
[(whoosh(C(9,i)-.05,.2,.25),put(clack(.8),C(9,i)+.2,.28)) for i in (0,3,6)]
mag(A(10),D(10),.2);[ping(A(10)+.1+i*.28,.1,-.6+.3*i) for i in range(5)];t=C(10,2);key(t,8,.22)
fanf(A(11),.2);key(A(11)+.3,4,.2);t=C(11,3);big(t+.5,.34,(392,493.9,587.3,784))
# ===== scene 2: a word travels along a wire
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));[put(bell(1318.5,.1,14),A(12)+.05+i*.07,.12) for i in range(7)];t=C(12,2);snap(t,.2);t=C(12,4);waves(t,1.2,.2)
run(A(13)+.1,D(13)*.8,.14,.12);t=C(13,5);[put(clack(1.6),t+i*.3,.26) for i in range(4)]
key(A(14),6,.28);t=C(14,2);key(t,6,.16);put(bell(1318.5,.8,5),t+.6,.16)
bo(A(15),640,.2);t=C(15,4);[put(boing(.16,520+70*i),t+i*.13,.16) for i in range(4)];ping(t+.5,.18)
key(A(16),6,.26);t=C(16,2);ticks(t,8,.22,.14);t=C(16,6);[put(boing(.16,420+60*i),t+i*.14,.16) for i in range(4)]
mag(A(17),1.2,.18,5);run(A(17)+.3,1.2,.12,.09);t=C(17,5);off(t,.34);hush(t+.4,.5,.1)
creak(A(18),.4,.14);t=C(18,6);rise(t,.4,.26);crackle(t,.6,.16);t=C(18,8);low(t,.6,.22)
key(A(19),7,.26);t=C(19,2);snap(t+.2,.28);snap(C(19,5)+.1,.28);crackle(C(19,5)+.15,.4,.12)
low(A(20),.6,.18);hush(A(20)+.4,.6,.1);t=C(20,6);sting(t,.22);key(t+.45,8,.36);crackle(t+.45,.7,.14)
key(A(21),5,.24);t=C(21,4);fanf(t+.15,.24);pops(t+.4,4,.1,.16)
tick(A(22),8,1.3,.2);key(A(22)+.1,8,.16);t=C(22,3);hollow(t,.16);key(t+.4,5,.18)
# ===== scene 3: three suspects
[(whoosh(A(23)+i*.26,.18,.22),put(clack(.7),A(23)+.2+i*.26,.28,.4-.4*i)) for i in range(3)];t=C(23,3);suspect(t)
purr(A(24),1.2,.18);t=C(24,2);snore(t,1,.14);ticks(t+.2,5,.3,.12)
boom(A(25)+.1,.3);t=C(25,3);crackle(t,.8,.16);bo(t+.3,700,.18);ping(t+.6,.14)
hush(A(26),.9,.14);stars(A(26)+.2,8,.9,.1);t=C(26,4);boom(t,.4);low(t+.7,.7,.2)
waves(A(27),1.4,.24);t=C(27,3);[put(sweep(.5,[400,1100],.5,[.2,1]) if i%2==0 else sweep(.5,[1100,400],.5,[1,.2]),t+i*.55,.2) for i in range(3)]
stamp(A(28)+.1,.26);stamp(A(28)+.35,.24);t=C(28,3);scarfw(t,1.0,.2);dark(t+.2,1.0,.2)
warm(A(29),1.2,.24);beam(A(29)+.1,1.0,.14);t=C(29,2);windfx(t,1.2,.24);t=C(29,6);[put(chirp(700,900,.12,5),t+.1+i*.2,.12,.2) for i in range(3)]
yawn(A(30)+.2,.2);creak(A(30)+.8,.3,.12);t=C(30,3);fire(t,1.2,.24);[put(clack(1.2),t+.3+i*.2,.14) for i in range(3)]
pops(A(31),2,.3,.24,480);t=C(31,4);warm(t,1.0,.22);bo(t,820,.18)
hollow(A(32),.18);t=C(32,3);board(t,.36);spot=t;low(t+.1,.5,.14)
# ===== scene 4: the needle that danced
[put(bell(f,1.0,3),A(33)+i*.3,.16) for i,f in enumerate((659.3,523.3,587.3,392))];t=C(33,5);door(t,.28);creak(t+.05,.6,.18)
ping(A(34),.18);shiver(A(34)+.1,.5,.1);t=C(34,3);pen(t,6,1.0,.18)
bo(A(35),560,.2);t=C(35,2);shiver(t,.6,.12)
[put(boing(.2,440+80*(i%3)),A(36)+i*.22,.18,(-1)**i*.3) for i in range(5)];t=C(36,3);pen(t,10,.9,.24);snap(t+.7,.2)
rumble(A(37)+.4,1.2,.38);mag(A(37),D(37),.24);t=C(37,4);quakefx(t,.8,.22)
hush(A(38),.5,.12);t=C(38,4);shiver(t,.6,.16);ping(t+.6,.18)
rise(A(39),.6,.22);tick(A(39)+.2,5,.9,.2)
sunw(A(40),1.0,.2);t=C(40,3);count(t,.7,.2);[put(bell(880,.8,4),t+.75,.2)]
shiver(A(41),.5,.12);t=C(41,2);fanf(t,.22);pops(t+.2,8,.1,.2)
key(A(42),4,.18);t=C(42,3);snore(t,1,.12);ping(t+.6,.18);rise(t+.5,.5,.18)
# ===== scene 5: Carrington draws the Sun
[put(chirp(2200,2700,.09,9),A(43)+i*.2,.06,-.4+.3*i) for i in range(4)];sunw(A(43),1.4,.2);t=C(43,5);pen(t,6,.9,.24)
bo(A(44),300,.2);t=C(44,5);beam(t,1.3,.24);board(t+1.0,.24)
stamp(A(45)+.1,.4);sting(A(45)+.1,.2);[(snap(C(45,k),.24),put(clack(.7),C(45,k)+.2,.3)) for k in (4,5)]
[put(pop(520+30*i),A(46)+.3+i*.24,.2,-.3+.1*i) for i in range(6)];t=C(46,4);[book(t+.05+i*.14,.2) for i in range(6)]
bo(A(47),700,.2);t=C(47,3);munch(t+.2,4,.24)
rumble(A(48),1.0,.28);t=C(48,3);rush(A(48)+.3,1.4,.2);big(t+.3,.24,(261.6,329.6,392,523.3))
sting(A(49),.24);t=C(49,2);put(sweep(.4,[1200,5200],.6,[1,.2]),t,.28);lampon(t+.05,.2);t=C(49,4);put(sweep(.4,[1600,6000],.6,[1,.2]),t,.26);big(t,.3,(523.3,659.3,880,1318.5))
scarfw(A(50),.8,.16);bo(C(50,3),360,.18);t=C(50,5);[creak(t+i*.4,.3,.16) for i in range(3)]
run(A(51),D(51)*.45,.26,.11);t=C(51,3);tick(t,9,D(51)*.45,.24);run(t,.9,.18,.12)
low(A(52),1.0,.24);t=C(52,3);[put(clack(1.1),t+i*D(52)*.55/7.5,.26,-.4+.2*i) for i in range(5)];sad(B(52)-.6,.18)
ping(A(53),.2);t=A(53)+D(53)*.5;pops(t,5,.05,.18,700);sad(t+.3,.2)
# ===== scene 6: a second witness
board(A(54),.3);t=C(54,4);hollow(t,.16)
beam(A(55),1.2,.18);t=C(55,2);stretch(t,.4,.18);t=C(55,5);fanf(t,.24)
board(A(56)+.05,.3);board(A(56)+.3,.3);t=C(56,3);strokes(t,3,.4,.16);ping(t+.4,.2)
pen(A(57),8,1.0,.24);t=C(57,4);rush(t,.4,.2);put(bell(1046.5,1.0,3),t+.4,.24);shiver(t+.5,.5,.14)
fanf(A(58),.26);[put(boing(.18,520),A(58)+i*.36,.16) for i in range(4)]
rush(A(59),1.8,.2);ticks(A(59)+.4,10,.12,.1);t=C(59,4);big(t,.32,(196,293.7,392,587.3))
sunw(A(60),1.4,.24);t=C(60,3);chime(t,(784,987.8,1174.7),.14)
rise(A(61),.7,.24);t=C(61,2);run(t,.5,.16,.09);waves(t+.3,1.2,.2);fire(t+.5,.9,.18)
# ===== scene 7: the hair of the Sun
sunw(A(62),1.2,.26,2);brass(A(62),.2);t=C(62,4);[put(sweep(.22,[1800,3000],.5,[.2,1,.1]),t+i*.3,.14) for i in range(4)]
bo(A(63),760,.22);t=C(63,3);fire(t,1.0,.24)
sunw(A(64),1.2,.24,2);t=C(64,4);mag(t,1.4,.28);[twang(t+.1+i*.2,.16,3*i) for i in range(4)]
hush(A(65),.8,.14);t=C(65,4);fire(t,.9,.22);[drip(t+.1+i*.14,.14,-.5+.14*i) for i in range(8)]
[put(boing(.22,300+60*(i%2)),A(66)+i*.45,.18,(-1)**i*.3) for i in range(4)];t=C(66,4);rush(t,1.0,.24);[whoosh(t+i*.35,.18,.3) for i in range(3)]
pen(A(67),4,.6,.16);t=C(67,3);run(t,1.0,.22,.09);fanf(t+.7,.18)
twist(A(68),.8,.24);t=C(68,2);twist(t,.9,.26);creak(C(68,3),.7,.24)
[creak(A(69)+i*.3,.24,.2) for i in range(3)];snap(C(69,2),.26);snap(C(69,3),.22)
rumble(A(70),.8,.24);stretch(A(70)+.1,.6,.2);t=C(70,3);low(t,1.0,.24);breath(t+.2,.8,.16)
creak(A(71)+.2,.7,.26);t=C(71,5);stretch(t,.5,.28);creak(t,.5,.24);t=C(71,6);boom(t,.5);snap(t,.4);crackle(t+.05,.9,.2)
lampon(A(72)+.05,.26);big(A(72)+.1,.36,(523.3,784,1046.5,1568));t=C(72,2);beam(t,1.6,.22);[put(clack(1.2),t+i*D(72)*.62/8.6+.1,.22) for i in range(8)]
# ===== scene 8: the scarf flies
scarfw(A(73)+.1,1.4,.34);bo(A(73),440,.2);windfx(A(73)+.4,1.2,.24)
rush(A(74),1.6,.3);mag(A(74),1.6,.2);t=C(74,5);run(t,1.2,.24,.1);scarfw(t,1.0,.2)
tick(A(75),6,D(75)*.8,.22);bo(A(75),580,.18)
snore(A(76),1,.12);[put(clack(.8),A(76)+.3+i*D(76)*.14,.24,.4-.4*i) for i in range(3)];t=C(76,4);count(t,D(76)*.45,.18);run(t,D(76)*.45,.14,.07);big(t+D(76)*.44,.34,(392,493.9,587.3,784))
bo(A(77),520,.18);scarfw(C(77,2),.8,.26);t=C(77,5);[put(sweep(.2,[2200,3400],.6,[.2,1,.1]),t+i*.3,.2,(-1)**i*.3) for i in range(5)];rush(t+.4,1.2,.24)
mag(A(78),D(78),.26,3);t=C(78,4);[whoosh(t+i*.3,.18,.35) for i in range(3)];ping(t+.2,.14)
warm(A(79),1.4,.28);waves(A(79)+.1,1.3,.14);bo(A(79),860,.16)
warm(A(80),.8,.2);t=C(80,2);drum(t,9,.21,.42);rumble(t,1.0,.2)
drum(A(81),4,.2,.3);[(put(boing(.26,400+90*i),C(81,3+i),.24,(-1)**i*.4),put(thump(150,60,.2,14),C(81,3+i)+.12,.34)) for i in range(3)]
[put(sweep(.12,[4200,1500],.6,[1,.3]),A(82)+i*.24,.16,-.5+.16*i) for i in range(6)];[ping(A(82)+.12+i*.3,.12,-.4+.2*i) for i in range(4)];t=C(82,5);beam(t,1.4,.28);big(t+.1,.3,(293.7,440,587.3,880))
# ===== scene 9: a magnet that moves pushes the current
hollow(A(83),.18);key(A(83)+.2,6,.2)
bo(A(84),660,.2);t=C(84,3);crackle(t,.6,.14);splat(t+.5,.18);put(chirp(500,1200,.2,4),t+.4,.14)
whoosh(A(85),.2);t=C(85,1);twang(t,.24,2);t=C(85,3);iron(t,.26,5);t=C(85,5);snap(t,.24);stamp(t+.1,.34)
off(A(86),.24);snore(A(86)+.4,1,.16);hush(C(86,3),.7,.1)
rush(A(87),.5,.24);mag(A(87),.7,.18);t=C(87,2);[(whoosh(t+i*.39,.18,.3),lampon(t+.1+i*.39,.16)) for i in range(3)]
[mag(A(88)+i*.9,.8,.24,i*2) for i in range(3)];t=C(88,3);run(t,1.2,.2,.08);ping(t+.2,.14)
run(A(89),D(89)*.95,.26,.08);[creak(A(89)+i*.4,.2,.1) for i in range(4)];t=C(89,4);rise(t,.8,.26);lampon(t+.7,.26)
stretch(A(90)+.2,.6,.26);t=C(90,4);big(t+.3,.36,(196,293.7,392,587.3));mag(t,1.4,.28)
[put(clack(.7),A(91)+.2+i*D(91)*.15,.28,.4-.2*i) for i in range(5)];rush(A(91)+.2,1.0,.18);ping(B(91)-.3,.2)
bo(A(92),460,.2);beam(A(92)+.1,1.2,.24);t=C(92,2);crackle(t,.7,.14);fanf(t+.2,.18)
purr(A(93),.6,.16);bo(A(93)+.3,620,.14);t=C(93,4);quakefx(t,1.3,.32);mag(t,1.3,.24)
# ===== scene 10: Lord Kelvin says no
crowd(A(94),1.0,.14);steps(A(94)+.2,3,.3,.24,.8);t=C(94,5);stamp(t-.05,.5);sting(t,.2)
brass(A(95),.24,0,-7);t=C(95,2);rush(t,1.0,.2);t=C(95,5);stamp(t,.24);bo(t+.3,240,.2)
[put(boing(.12,260),A(96)+i*.16,.14) for i in range(5)];creak(A(96)+.5,.3,.14)
paper(A(97),.3);[paper(A(97)+.2+i*.16,.18) for i in range(4)];pen(A(97)+.3,7,.8,.16);t=C(97,3);hush(t,1.2,.16);low(t,.8,.2)
warm(A(98),.9,.2);t=C(98,3);windfx(t,1.6,.28);flap(t+.2,5,.18);put(chirp(2300,2900,.1,8),t+.5,.09)
flap(A(99),7,.18);[put(chirp(2200+200*i,2800,.09,9),A(99)+.2+i*.3,.08) for i in range(3)];bo(C(99,3),720,.18)
flap(A(100),4,.16);ping(C(100,2),.14);t=C(100,5);flap(t,9,.24);rise(t,.6,.22);[put(chirp(2100+120*(i%4),2700,.09,9),t+i*.1,.07,-.5+.12*i) for i in range(8)]
[put(clack(1.5),A(101)+i*D(101)*.045,.18) for i in range(9)];t=C(101,3);[paper(t+i*.385,.26) for i in range(4)]
[put(pop(380+44*i),A(102)+i*D(102)*.8/13,.18,-.6+.1*i) for i in range(12)];t=C(102,3);fanf(t+.2,.2)
brass(A(103),.18,0,-7);t=C(103,3);scarfw(t,1.2,.32);rush(t,1.2,.24);bo(t+.4,300,.2)
# ===== scene 11: eyes in space
rumble(A(104),1.4,.42);fire(A(104),1.4,.26);t=C(104,5);scarfw(t,1.0,.24);[put(bell(1760,.12,14),t+i*.25,.12) for i in range(4)]
brass(A(105),.22,0,2);[(snap(A(105)+.3+i*1.25,.28),ping(A(105)+.32+i*1.25,.14)) for i in range(int(D(105)/1.25))]
low(A(106),1.0,.2);put(clack(.9),A(106)+D(106)*.42,.3);t=C(106,5);beam(t,.8,.18);rush(t+.2,1.2,.3)
[put(thump(140,70,.12,18),A(107)+i*.24,.3) for i in range(3)];t=C(107,2);stretch(t,.5,.2);put(clack(1.0),t+.5,.3)
[put(bell(1318.5 if i%2 else 988,.18,12),A(108)+i*.22,.14) for i in range(8)];rush(C(108,2),1.0,.2)
fanf(A(109),.22);t=C(109,3);[put(pop(520+60*i),t+i*.2,.24,.4-.2*i) for i in range(5)];chime(t+1.0,(784,987.8,1318.5),.18)
# ===== scene 12: if it came back today
dark(A(110),D(110),.26);scarfw(A(110)+.2,1.2,.22);hollow(C(110,4),.16)
windfx(A(111),1.4,.28);scarfw(A(111)+.3,1.0,.24);t=C(111,5);[off(t+i*D(111)*.08,.26) for i in range(6)];low(t+.4,1.4,.24)
[put(thump(150,80,.12,18),A(112)+.05+i*.16,.26,.5-.2*i) for i in range(6)];big(A(112)+.4,.22,(196,233.1,293.7,392));t=C(112,3);tick(t,10,1.4,.18);fire(t+.2,1.0,.12)
sad(A(113),.2);drips(A(113)+.2,5,1.2,.24)
mag(A(114),1.2,.18,7);crackle(A(114)+.2,.8,.1);t=C(114,3);[put(bell((1318.5,1568,1760)[i%3],.2,12),t+i*.13,.12,-.6+.13*i) for i in range(9)]
stars(A(115),6,.8,.1);t=A(115)+D(115)*.75;ping(t,.2);warm(t,.8,.18);ticks(A(115)+.3,6,.3,.1)
sunw(A(116),2.0,.34);chime(A(116)+.4,(659.3,784,987.8),.16)
fanf(A(117),.2);t=C(117,3);[put(sweep(.2,[1800,3000],.5,[.2,1,.1]),t+i*.25,.16) for i in range(3)];bo(t+.5,600,.18)
# ===== scene 13: the man without a face
hollow(A(118),.18);t=C(118,3);board(t,.3);creak(t+.3,.3,.14)
bo(A(119),340,.22);t=C(119,2);paper(t,.32);put(clack(.7),t+.35,.24)
[paper(A(120)+i*D(120)*.055,.18) for i in range(9)];tick(A(120),10,1.2,.14);t=C(120,3);sad(t+.1,.2)
paper(A(121),.3);t=C(121,5);scarfw(t,.6,.24);sting(t+.4,.22);bo(t+.6,280,.2)
bo(A(122),520,.24);t=C(122,1);stamp(t,.2);bo(t+.3,240,.18)
key(A(123),6,.18);[put(clack(2.0),A(123)+i*.13,.12) for i in range(9)];t=C(123,5);ping(t+.1,.2);put(clack(1.6),t+.75,.3);put(clack(1.7),t+.84,.26)
board(A(124),.34);t=A(124)+D(124)*.4;paper(t,.26);rise(t,.5,.2);bo(t+.5,700,.18)
lampon(A(125)+.4,.26);t=C(125,4);beam(t,1.4,.28);pen(t+.1,6,1.0,.2);big(t+1.0,.34,(523.3,659.3,784,1046.5))
lampon(A(126),.22);fanf(C(126,2),.26)
# ===== scene 14: the case is closed
stamp(A(127)+.1,.5);t=C(127,2);paper(t,.24);sunw(t+.3,1.4,.3);big(t+.6,.34,(392,493.9,587.3,784))
creak(A(128),.5,.22);t=A(128)+D(128)*.18;boom(t,.4);snap(t,.34);t=C(128,3);key(t,9,.34);crackle(t+.1,.7,.12)
bo(A(129),600,.2);t=C(129,3);paper(t,.24);key(t+.3,7,.2);sunw(t,1.2,.16)
yawn(A(130),.22);[put(bell(f,1.0,3),A(130)+.5+i*.26,.12) for i,f in enumerate((784,659.3,587.3,523.3))]
pops(A(131)+.05,3,.14,.24,520);[put(clack(1.9),A(131)+.3+i*.09,.14) for i in range(14)];ping(B(131)-.3,.2)
# ===== scene 15: the horse that counts, the lost scarf
[put(clack(.55),A(132)+.3+i*(D(132)-.5)/5.99,.4,.3) for i in range(5)];t=C(132,4);ping(t,.2)
[book(A(133)+i*.12,.16) for i in range(6)];bo(C(133,2),620,.2)
rise(A(134),.6,.24);t=C(134,3);whisper(t,1.1,.24);suspect(t+.2)
fanf(A(135),.2);key(A(135)+.2,5,.2);t=C(135,3);big(t+.6,.36,(392,493.9,587.3,784))
bo(A(136),480,.24);t=C(136,2);sunw(t,1.4,.24);bo(t+.7,360,.2);scarfw(B(136)-.1,.8,.18);bo(B(136)+.35,760,.2)

# ===== music
SC=[(0,'Hidden_Agenda',0,2),(1,'Quirky_Dog',0,0),(3,'Run_Amok',0,-1),(4,'Lightless_Dawn',0,3),(5,'Fluffing_a_Duck',0,0),(6,'Gaslamp_Funworks',0,1),(7,'Spy_Glass',0,2),(9,'Investigations',0,2),(11,'Heroic_Age',0,1),
 (12,'Merry_Go',0,0),(13,'Sneaky_Adventure',0,1),(15,'Monkeys_Spinning_Monkeys',0,0),(17,'The_Builder',0,1),(18,'Scheming_Weasel_faster',0,-1),(20,'Hidden_Agenda',16,2),(21,'Carefree',0,0),(22,'Magic_Escape_Room',0,1),
 (23,'Sneaky_Snitch',0,1),(24,'Wallpaper',0,1),(25,'Comic_Hero',0,-1),(26,'Investigations',16,2),(28,'Quirky_Dog',16,0),(29,'Frost_Waltz',0,1),(30,'Wholesome',0,1),(31,'Pixel_Peeker_Polka_-_faster',0,-1),(32,'Spy_Glass',16,2),
 (33,'Fairytale_Waltz',0,1),(35,'Mischief_Maker',0,1),(36,'Hyperfun',0,-1),(37,'Magic_Escape_Room',16,1),(38,'Midnight_Tale',0,2),(40,'Sneaky_Snitch',16,1),(41,'Merry_Go',16,0),(42,'Investigations',32,2),
 (43,'Wholesome',16,1),(45,'Hidden_Agenda',32,2),(46,'The_Builder',16,1),(47,'Monkeys_Spinning_Monkeys',16,0),(48,'Floating_Cities',0,2),(49,'Lightless_Dawn',16,3),(50,'Sneaky_Adventure',16,1),(51,'Run_Amok',16,-1),(52,'Bittersweet',0,2),(53,'Fluffing_a_Duck',16,0),
 (54,'Spy_Glass',32,2),(55,'Carefree',16,0),(57,'Magic_Escape_Room',32,1),(58,'Hyperfun',16,-1),(59,'Fanfare_for_Space',0,1),(60,'Wallpaper',16,1),(61,'Comic_Hero',16,-1),
 (62,'Gaslamp_Funworks',16,1),(63,'Quirky_Dog',32,0),(64,'Enchanted_Valley',0,2),(65,'Dream_Catcher',0,2),(66,'Merry_Go',32,0),(67,'Pixel_Peeker_Polka_-_faster',16,-1),(68,'Scheming_Weasel_faster',16,-1),(69,'Fluffing_a_Duck',32,0),(70,'Perspectives',0,2),(71,'Heroic_Age',16,1),(72,'Fanfare_for_Space',16,1),
 (73,'Fairytale_Waltz',16,1),(74,'Run_Amok',32,-1),(75,'Sneaky_Snitch',32,1),(76,'Comic_Hero',32,-1),(77,'Carefree',32,0),(78,'Floating_Cities',16,2),(79,'Secret_of_Tiki_Island',0,1),(80,'Hidden_Agenda',48,2),(81,'Hyperfun',32,-1),(82,'Frost_Waltz',16,1),
 (83,'Investigations',48,2),(84,'Quirky_Dog',48,0),(85,'The_Builder',32,1),(86,'Dreamy_Flashback',0,1),(87,'Magic_Escape_Room',48,1),(89,'Run_Amok',48,-1),(90,'Heroic_Age',32,1),(91,'Sneaky_Adventure',32,1),(92,'Wholesome',32,1),(93,'Fanfare_for_Space',32,1),
 (94,'Sneaky_Snitch',48,1),(95,'Gaslamp_Funworks',32,1),(96,'Mischief_Maker',16,1),(97,'Spy_Glass',48,2),(98,'Frost_Waltz',32,1),(99,'Fluffing_a_Duck',48,0),(100,'Carefree',48,0),(101,'The_Builder',48,1),(102,'Wallpaper',32,1),(103,'Comic_Hero',24,-1),
 (104,'Heroic_Age',48,1),(105,'Merry_Go',48,0),(106,'Floating_Cities',32,2),(107,'Mischief_Maker',32,1),(108,'Hidden_Agenda',24,2),(109,'Monkeys_Spinning_Monkeys',32,0),
 (110,'Lightless_Dawn',32,3),(111,'Midnight_Tale',16,2),(112,'Bittersweet',16,2),(113,'Quirky_Dog',24,0),(114,'Pixel_Peeker_Polka_-_faster',32,-1),(115,'Perspectives',16,2),(116,'Enchanted_Valley',16,2),(117,'Fairytale_Waltz',32,1),
 (118,'Dream_Catcher',16,2),(119,'Mischief_Maker',48,1),(120,'Dreamy_Flashback',16,1),(121,'Sneaky_Snitch',24,1),(122,'Gaslamp_Funworks',48,1),(123,'Investigations',24,2),(124,'Hyperfun',48,-1),(125,'Fanfare_for_Space',48,1),(126,'Wholesome',24,1),
 (127,'Heroic_Age',24,1),(128,'Scheming_Weasel_faster',32,-1),(129,'Carefree',24,0),(130,'Wallpaper',48,1),(131,'Fluffing_a_Duck',24,0),
 (132,'Merry_Go',24,0),(133,'Monkeys_Spinning_Monkeys',48,0),(134,'Hidden_Agenda',40,2),(135,'Heroic_Age',40,1),(136,'Fairytale_Waltz',48,1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
