# case 26 (Hans, the horse that counted, Berlin 1904): effects on every move + music scene by scene.   python ep26/sound.py TL.json VOICEDIR   (run inside ep26/)
# The voice of this case: hoof taps on stone, crunching carrots, a soft airy whisper that nobody hears, cards, tent cloth, small wooden beads.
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

def hoof(t,g=.34,p=0): put(thump(190,90,.09,26),t,g,p);put(clack(.62),t+.004,g*.75,p);put(clack(1.1),t+.012,g*.25,p)
def taps(t,n,d,g=.32,p=.2): [hoof(t+i*d/n,g*(1 if i%2==0 else .86),p) for i in range(n)]
def crunch(t,n=3,g=.26): [(put(sweep(.07,[2600,1200],.8,[1,.3]),t+i*.19,g),put(clack(.9+.15*(i%2)),t+i*.19+.02,g*.7)) for i in range(n)]
def airw(t,d=1.2,g=.16): [put(sweep(d/5,[2200+300*(i%3),3600,2400],.45,[0,1,0]),t+i*d/5.4,g*(.65+.35*(i%2)),-.5+i*.22) for i in range(5)];put(bell(1975.5,.8,6),t+d*.7,g*.35,.3)
def snort(t,g=.2): put(sweep(.35,[500,1100,300],1.0,[.3,1,0]),t,g);put(thump(110,70,.2,12),t,g*.6)
def card(t,g=.28): put(sweep(.1,[1800,3600],.6,[.4,1]),t,g*.7);put(clack(1.3),t+.08,g)
def tent(t,d=.8,g=.2): put(sweep(d,[260,700,300],1.0,[.1,1,.1]),t,g);flap(t+.1,max(2,int(d/.2)),g*.5)
def bead(t,k=0,g=.22,p=0): put(clack(1.0),t,g*.7,p);put(bell(784*2**(((0,2,4,7,9)[k%5]+12*(k//5))/12),.6,6),t+.005,g*.6,p)
def beadn(t,n,d,g=.22): [bead(t+i*d/n,i,g,-.5+i/max(1,n-1)) for i in range(n)]
def crank(t,n=6,st=.09,g=.2): [put(clack(1.2+.2*(i%2)),t+i*st,g) for i in range(n)]
def robo(t,n=4,g=.12): [put(bell((988,1318.5,1175,1568)[i%4],.12,16),t+i*.11,g,-.3+.2*(i%4)) for i in range(n)]
def bark(t,n=2,g=.2): [(put(chirp(420,260,.09,8),t+i*.3,g),put(thump(170,90,.08,20),t+i*.3,g*.6)) for i in range(n)]
def carh(t,g=.2): put(pad([311.1,392],.22,.02,.05),t,g);put(pad([311.1,392],.34,.02,.08),t+.3,g)

# ===== scene 1: the horse that answers
beadn(.15,5,.7,.26);t=C(0,2);beadn(t,3,.4,.26);t=C(0,3);whoosh(t,.2,.3);ping(t+.3,.16)
pops(A(1),3,.12,.2,520);t=C(1,3);hoof(t,.4);bo(t+.2,420,.18);[hoof(t+.36*i,.24,.5) for i in range(1,4)]
taps(A(2)+.05,8,max(1.2,C(2,5)-A(2)),.44,0);t=C(2,6);ping(t,.24)
warm(A(3),.7,.2);t=C(3,2);[put(clack(.9),t+i*.09,.22,-.3+.3*i) for i in range(3)];drips(t+.2,3,.4,.16);t=C(3,3);[put(bell(440,1.1,3),t+i*.5,.16) for i in range(2)]
tick(A(4),8,1.6,.24);twang(A(4)+.2,.16);twang(A(4)+.9,.16,4)
fanf(A(5),.3);t=C(5,3);whoosh(t,.22,.3);bo(t+.3,760,.2);card(t+.5,.18);t=C(5,6);hollow(t,.16)
steps(A(6),5,.24,.2,.8);t=C(6,4);[bo(t+i*.09,520+30*i,.1,.2) for i in range(5)]
sting(A(7),.2);t=C(7,3);[card(t+i*.17,.16) for i in range(5)];snort(t+.3,.2)
airw(A(8)+.2,1.3,.26);dark(A(8),1.4,.2)
whoosh(A(9),.18,.4);t=C(9,2);hush(t,.9,.18);put(bell(1318.5,.9,5),t+.5,.1)
heart(A(10),2,.8,.3);airw(C(10,3),1.1,.2)
fanf(A(11),.2);t=C(11,3);big(t+.5,.34,(392,493.9,587.3,784))
# ===== scene 2: a school with one pupil
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));airw(A(12)-1.0,.9,.2);chime(A(12),(784,987.8,1174.7),.16);t=C(12,2);rush(t,.5,.18);put(bell(880,1.0,4),t+.3,.2);put(bell(880,1.0,4),t+.7,.16)
swish(A(13),.16);t=C(13,2);snort(t+.1,.24);bo(t+.3,560,.2)
warm(A(14),.9,.22);t=C(14,2);[(card(t+i*.22,.22),bead(t+i*.22,i,.14)) for i in range(4)];t=C(14,4);crunch(t+.1,3,.2)
taps(A(15),4,1.6,.4);t=C(15,3);warm(t,1.2,.24);[ping(t+.2+i*.3,.1,-.3+.3*i) for i in range(3)]
crunch(A(16)+.6,2,.24);t=C(16,3);bo(t-.1,300,.2);bead(t+.2,2,.16)
drum(A(17),6,.14,.3);t=C(17,2);fanf(t,.18);pops(t+.3,4,.1,.16)
beadn(A(18),4,.5,.24);t=C(18,2);beadn(t,5,.5,.24);t=C(18,3);hollow(t+.1,.16)
splat(A(19)+.1,.16);bo(A(19),700,.2);t=C(19,3);snap(t,.24);sad(t+.3,.18)
t=A(20)+.05;taps(t,9,max(.9,C(20,3)-t-.1),.36);t=C(20,3)+.05;taps(t,10,max(.9,C(20,5)-t-.1),.36);t=C(20,5);big(t,.3,(523.3,659.3,784,1046.5))
crunch(A(21)+.3,3,.16);sad(A(21)+.2,.16);t=C(21,4);bo(t,820,.16);hush(t+.3,.5,.12)
# ===== scene 3: looking for the trick
steps(A(22),6,.2,.16,.7);t=C(22,4);suspect(t);lampon(t+.1,.2)
hollow(A(23),.16);t=C(23,3);[bo(t+i*.16,600+60*(i%2),.12,.16) for i in range(5)]
suspect(A(24));t=C(24,3);creak(t,.3,.12);crunch(t+.4,2,.14)
crank(A(25),6,.1,.16);t=C(25,3);fanf(t,.24);pops(t+.2,5,.09,.16)
stamp(A(26)+.2,.26);t=C(26,2);whoosh(t,.24,.35)
steps(A(27),6,.3,.26,.9);door(A(27)+.1,.26);creak(A(27)+.15,.5,.16)
hollow(A(28),.14);t=C(28,3);taps(t,4,1.1,.34);t=C(28,5);ping(t,.24);crunch(t+.2,3,.2)
crowd(A(29),.9,.14);fanf(A(29),.2);t=C(29,3);tape(t,.5,.2);stamp(t+.5,.34)
run(A(30),.6,.14,.1);t=C(30,4);creak(t,.4,.16);pen(t+.3,4,.5,.16)
windfx(A(31),.9,.18);taps(A(31)+.4,3,1.2,.26);t=C(31,4);airw(t,1.2,.26);sting(t+.2,.16)
# ===== scene 4: the man with the other question
[crunch(A(32)+.1+i*.12,1,.12) for i in range(8)];t=C(32,4);low(t,.7,.22);hollow(t+.2,.2)
chime(A(33),(659.3,784,987.8),.2);warm(A(33),1.0,.2);t=C(33,3);tape(t,.35,.16);ping(t+.4,.2)
bo(A(34),300,.2);t=C(34,4);sting(t,.26);dark(t,.9,.24);bo(t+.7,680,.18)
crank(A(35),8,.1,.18);t=C(35,3);crank(t,5,.09,.2);t=C(35,5);snap(t,.24);low(t+.05,.6,.2);t=C(35,8);snap(t,.22);crank(t+.1,6,.08,.2);put(bell(1568,.8,5),t+.2,.24)
tent(A(36),1.1,.34);creak(A(36)+.3,.4,.16);t=C(36,3);steps(t,5,.18,.16,.8)
tent(A(37),.6,.18);snort(A(37)+.4,.18);bo(C(37,3),520,.16)
board(A(38),.2);[(whoosh(A(38)+D(38)*(.62+i*.1)-.05,.12,.2),card(A(38)+D(38)*(.62+i*.1),.2)) for i in range(4)]
bo(A(39),560,.2);t=C(39,3);chime(t,(784,987.8,1174.7,1568),.2);stars(t,6,.7,.1)
# ===== scene 5: the cards
card(A(40),.2);[card(A(40)+.2+i*.12,.22) for i in range(5)];t=C(40,4);swish(t,.2)
[(whoosh(A(41)+i*.98,.16,.4),creak(A(41)+.2+i*.98,.2,.08)) for i in range(max(1,int(D(41)/.98)))];hollow(A(41)+D(41)*.55,.18)
card(A(42)+.2,.34);ping(A(42)+.4,.18);t=C(42,3)+.05;taps(t,14,max(1.4,B(42)-t),.36);low(B(42)-.4,.6,.2)
bo(A(43),520,.18);t=C(43,3);whoosh(t,.16,.4);crunch(t+.7,3,.26)
sting(A(44),.14);t=C(44,4);card(t+.15,.34);beam(t+.3,.8,.16)
taps(A(45),8,max(1.0,C(45,3)-A(45)-.2),.38);t=C(45,3);big(t,.34,(523.3,659.3,784,1046.5));pops(t+.2,8,.07,.18);snort(t+.5,.18)
card(A(46)+.2,.24);warm(A(46),.8,.18);t=C(46,4);count(t,D(46)*.36,.16);[bead(t+i*.16,i%10,.12,-.6+.12*(i%10)) for i in range(12)];ping(t+D(46)*.4,.2)
card(A(47),.24);low(A(47)+.2,.6,.18);t=C(47,3);[drip(t+.2+i*.09,.12,-.6+.12*(i%10)) for i in range(14)];sad(t+.9,.2)
off(A(48),.2);dark(A(48),.9,.2);t=C(48,3);lampon(t,.28);big(t+.2,.26,(293.7,440,587.3,880))
# ===== scene 6: two whispered numbers
board(A(49),.24);t=C(49,2);airw(t+.1,.9,.2);t=C(49,6);airw(t,.9,.2);bead(t+.8,4,.18)
pops(A(50),1,.1,.26,460);t=C(50,3);put(clack(.7),t+.2,.26);hush(t,.7,.14)
chime(A(51),(587.3,740,880),.16);[bead(A(51)+.1+i*.16,i,.16,-.6+.17*i) for i in range(8)];t=C(51,4);taps(t+.3,5,1.5,.3)
snort(A(52),.22);bo(A(52)+.3,340,.18);t=C(52,4);[paper(t+i*.12,.16) for i in range(4)];bo(t+.5,260,.18)
[hoof(A(53)+i*max(.5,(C(53,3)-A(53)))*.85/31,.16,-.6+.16*(i%8)) for i in range(31)];t=C(53,3);sad(t,.2);[bead(t+.1+i*.14,i,.18) for i in range(3)]
pops(A(54),2,.2,.24,480);t=C(54,4);[bead(t+i*.045,i%10,.12,-.6+.16*(i%8)) for i in range(29)];fanf(t+1.2,.22)
sting(A(55),.2);bo(A(55),620,.18);t=C(55,3);put(bell(330,1.2,3),t+.25,.3);put(clack(.5),t+.25,.34);shiver(t+.5,.6,.1)
rise(A(56),D(56)*.7,.2);airw(A(56)+.3,D(56)*.7,.18);t=B(56)-.5;ping(t,.22);hollow(A(56)+D(56)*.45,.14)
# ===== scene 7: ear or eye
bo(A(57),600,.18);t=C(57,2);[put(sweep(.3,[500,1200],.6,[.2,1,.1]),t+i*.28,.18,(-1)**i*.4) for i in range(5)];[bo(t+i*.45,420+90*(i%2),.12,.2) for i in range(3)]
hush(A(58),.9,.18);t=C(58,3);taps(t,6,1.5,.34);t=C(58,5);fanf(t,.26);pops(t+.1,8,.07,.18)
big(A(59),.24,(293.7,392,493.9,587.3));t=C(59,2);swish(t,.16);door(t+.35,.3);snort(t+.6,.18)
stamp(A(60)+.1,.22);t=C(60,3);[whoosh(t+i*.35,.2,.3) for i in range(4)];snort(t+.4,.22)
bo(A(61),380,.2);t=C(61,3);dark(t,.9,.2);swish(t+.3,.14)
stretch(A(62)+.1,1.0,.24);[creak(A(62)+.3+i*.45,.35,.22) for i in range(4)];snort(A(62)+1.2,.16)
low(A(63),.9,.22);tick(A(63),8,1.4,.18);t=C(63,6);lampon(t,.2);lampon(t+.4,.2);sad(t+.7,.16)
swish(A(64),.2);ping(A(64)+.35,.2);t=C(64,2);[put(bell(1046.5*2**((i%7)/12),.3,10),t+i*D(64)*.55/50,.09,-.6+.1*(i%14)) for i in range(50)];big(t+D(64)*.58,.26,(392,493.9,587.3,784))
hollow(A(65),.14);t=A(65)+D(65)*.45;whoosh(t,.3,.5);put(bell(392,1.0,3),t+.6,.24);t=C(65,5);big(t,.34,(523.3,784,1046.5,1568));stars(t,8,.8,.1)
# ===== scene 8: the man under the hat
sting(A(66),.16);t=C(66,4);rush(t,.5,.3);crank(t+.5,3,.08,.24);stamp(t+.55,.3)
[tape(A(67)+i*.24,.2,.12) for i in range(4)];bo(A(67)+.2,300,.18);t=C(67,3);bo(t,640,.2)
hollow(A(68),.12);t=C(68,3);creak(t,.6,.24);t=C(68,5);taps(t+.1,4,1.6,.32);beam(t,.7,.12)
taps(A(69),3,1.2,.26);t=C(69,3);breath(t,.7,.24);t=C(69,4);rise(t,.35,.2);ping(t+.35,.26)
bo(A(70),720,.2);t=C(70,2);tape(t,.4,.12);shiver(t+.3,.4,.08)
tick(A(71),4,.5,.18);t=C(71,2);[put(clack(2.0),t+i*.1,.2) for i in range(5)];bead(t+.55,4,.22);t=C(71,4);tape(t,.35,.16);board(t+.35,.24);ping(t+.6,.18)
[(stretch(A(72)+i*1.85,.7,.18),shrink(A(72)+.95+i*1.85,.6,.14)) for i in range(max(1,int(D(72)/1.85)))]
sad(A(73),.18);bo(A(73)+.4,280,.18);t=C(73,3);warm(t,1.0,.26);[ping(t+.2+i*.25,.12,-.4+.27*i) for i in range(4)]
t=C(74,1);creak(t,.35,.24);t=C(74,3);taps(t,5,max(.9,C(74,7)-t),.4);t=C(74,6);rise(t,.3,.22);t=C(74,7);stamp(t+.1,.36);hush(t+.3,.5,.1)
big(A(75),.34,(293.7,440,587.3,880));t=C(75,4);sad(t,.16);crunch(t+.4,3,.18);t=C(75,7);tick(t,5,1.0,.24);warm(t,1.0,.2)
# ===== scene 9: what the horse thinks
airw(A(76),.9,.16);t=C(76,4);beadn(t,5,.5,.26)
snort(A(77),.2);t=A(77)+D(77)*.35;pops(t,3,.1,.18,480);crunch(t+.5,2,.2)
creak(A(78),.4,.2);t=C(78,2);taps(t,3,.8,.36);t=C(78,3);whoosh(t,.2,.35);t=C(78,5);crunch(t,4,.32)
paper(A(79),.32);[paper(A(79)+.3+i*.2,.18) for i in range(3)];bo(C(79,2),660,.2)
crowd(A(80),1.0,.2);fanf(A(80),.2);t=C(80,2);crunch(t+.1,6,.24);bo(C(80,4),340,.18)
pen(A(81),10,C(81,4)-A(81)-.1,.2);t=C(81,4);book(t,.4);warm(t+.1,1.0,.24);beadn(t+.3,8,1.0,.12)
# ===== scene 10: making him fail
hollow(A(82),.18);tick(A(82)+.3,5,1.2,.18)
beadn(A(83)+.1,7,D(83)*.5,.24);t=C(83,5);creak(t+.05,.5,.24);taps(t+.3,3,1.0,.3)
t=A(84);taps(t,7,max(.8,wc(84,1)+.1-t),.36);t=wc(84,1)+.2;taps(t,7,max(1.2,wc(84,6)+.25-t),.42);sting(C(84,2),.24);t=C(84,6);boom(t+.2,.3)
taps(A(85),4,max(.8,C(85,3)-A(85)),.3);t=C(85,1);creak(t,.5,.18);t=C(85,3);stamp(t+.05,.28);snort(t+.4,.16)
creak(A(86)+.1,.4,.18);pen(A(86)+.4,5,.7,.18);t=C(86,3);taps(t,6,B(86)-t,.36);bo(t+.2,600,.16)
crunch(A(87)+.4,1,.14);taps(A(87)+.7,5,max(.6,C(87,4)-A(87)-.7),.32);t=C(87,4);bo(t,260,.24);taps(t+.2,6,B(87)-t-.2,.24)
steps(A(88)+.2,8,.32,.22,.8);airw(A(88),1.0,.24);airw(A(88)+1.2,1.0,.14);t=C(88,8);low(t-.1,.7,.24);hollow(t+.2,.2)
# ===== scene 11: the man who became the horse
hush(A(89),.6,.12);tick(A(89)+.2,4,.9,.14);t=C(89,3);[airw(t+i*.25,.7,.12) for i in range(3)]
sting(A(90),.16);t=C(90,3);rise(t,.6,.24);big(t+.6,.34,(293.7,349.2,440,587.3));snort(t+.7,.22)
bo(A(91),780,.2);whoosh(A(91)+.2,.16,.4);crunch(B(91)-.4,1,.2)
bead(A(92)+.2,3,.2);hush(C(92,3),.5,.14);t=C(92,5);[(put(thump(150,80,.09,22),t+.05+i*.36,.4),put(clack(.7),t+.05+i*.36,.24)) for i in range(max(2,int((B(92)-t)/.36)))]
[put(pop(420+22*(i%12)),A(93)+i*D(93)*.5/25,.16,-.6+.15*(i%9)) for i in range(25)];t=C(93,4);[bead(t+i*D(93)*.3/25,i%10,.12,-.6+.15*(i%9)) for i in range(25)];ping(B(93)-.2,.2)
t=C(94,1);rise(t,.5,.24);[bo(t+.1+i*.05,420+24*i,.05,.16) for i in range(12)];t=C(94,4);bead(t,0,.24,-.3);bead(t+.25,2,.24,.3);hush(C(94,6),.8,.1)
stamp(A(95)+.1,.34);iron(A(95)+.15,.14,7);t=C(95,5);[(put(thump(150,80,.09,22),t+i*.17,.32),bead(t+i*.17,i,.14)) for i in range(6)];bo(t+1.1,720,.22)
[creak(A(96)+.2+i*.4,.35,.2) for i in range(4)];rise(A(96)+.3,1.6,.18);t=C(96,7);twang(t-.1,.3);breath(t+.1,.9,.3);warm(t,.9,.2)
bo(A(97),340,.18);t=C(97,3);[creak(t+i*.3,.2,.14) for i in range(4)];airw(t+.2,1.2,.24)
dark(A(98),1.6,.16);[airw(A(98)+i*.5,.9,.15) for i in range(4)];chime(C(98,3),(587.3,740,880,1108.7),.16)
# ===== scene 12: he learned to read you
low(A(99),.8,.2);sad(A(99)+.4,.18);t=C(99,4);airw(t,1.0,.2);put(bell(659.3,1.2,3),t,.16)
warm(A(100),1.2,.26);t=C(100,4);airw(t,1.2,.22);chime(t+.3,(523.3,659.3,784),.16)
sad(A(101),.2);bead(C(101,2),1,.16);bead(C(101,3),0,.14)
fanf(A(102),.2);t=C(102,3);book(t,.24);[paper(t+.3+i*.4,.16) for i in range(2)];warm(t+.2,1.2,.2)
bo(A(103),700,.18);snort(A(103)+.5,.16);t=C(103,4);lampon(t,.26);big(t+.1,.36,(392,493.9,587.3,784));crowd(t+.3,1.0,.14)
snort(A(104),.24);t=C(104,3);pops(t,3,.1,.2,460);bo(t+.4,300,.18)
warm(A(105),2.0,.3);windfx(A(105),1.6,.14);chime(C(105,3),(440,523.3,659.3),.16)
# ===== scene 13: hidden whispers today
board(A(106),.24);t=C(106,5);swish(t,.24);paper(t+.35,.26);stamp(t+.75,.34)
drip(A(107)+.2,.2);snap(C(107,3),.2);t=C(107,4);pops(t,1,.1,.3,500);t=C(107,7);snap(t,.2);bo(t+.3,320,.18)
hollow(A(108)+.2,.14);hollow(A(108)+.9,.12,3);t=C(108,5);airw(t,.8,.18);t=C(108,7);low(t,.5,.18);[ping(t+.2+i*.12,.08) for i in range(3)]
bo(A(109),620,.2);crunch(A(109)+.4,2,.12);t=C(109,4);sting(t,.24);drum(t+.4,4,.2,.24)
run(A(110),D(110)*.45,.16,.11);[snort(A(110)+.2+i*.6,.12) for i in range(3)];t=C(110,4);airw(t,.9,.14);t=C(110,6);rise(t,.5,.18)
creak(A(111)+.15,.5,.2);low(A(111)+.5,.6,.16);t=C(111,4);bark(t,2,.2);count(t,D(111)*.35,.18);[put(thump(180,100,.05,30),t+.1+i*.07,.16,-.6+.12*(i%10)) for i in range(20)];stamp(t+D(111)*.36,.3)
robo(A(112),6,.16);t=C(112,4);card(t-.3,.3);ping(t,.2);t=C(112,5);card(t+.1,.3);ping(t+.3,.22)
stretch(A(113),.6,.16);t=C(113,3);tape(t-.2,.6,.18);sting(t+.4,.24)
swish(A(114),.2);t=A(114)+.8;stamp(t,.36);snap(t+.02,.2)
robo(A(115),6,.18);t=C(115,3);carh(t,.2);[bo(t+.35+i*.13,420+70*i,.2,.2) for i in range(4)]
snort(A(116),.24);carh(C(116,2),.2);warm(C(116,1),1.0,.26);[ping(C(116,2)+.4+i*.2,.1) for i in range(3)]
big(A(117)+.1,.26,(523.3,659.3,784,1046.5));t=C(117,4);creak(t,.4,.18);airw(t+.2,1.0,.2);hollow(t+.5,.22)
# ===== scene 14: the case is closed
door(A(118)+.35,.44);t=A(118)+.7;whoosh(t-.15,.26,.25);stamp(t+.05,.44);t=C(118,2);big(t,.34,(392,493.9,587.3,784));t=C(118,5);airw(t,1.0,.24);taps(t+.4,3,1.2,.28)
tick(A(119),7,1.3,.2);ping(A(119)+.6,.14);t=C(119,4);crowd(t,1.1,.2);[bo(t+i*.07,440+28*(i%9),.06,.14) for i in range(14)]
warm(A(120),1.2,.22);t=C(120,3);heart(t,3,.55,.36);airw(t+.3,1.0,.16)
bo(A(121),520,.2);[ (whoosh(C(121,j)-.05,.16,.2),put(chirp(500+140*i,900+160*i,.16,5),C(121,j)+.04,.2)) for i,j in enumerate((4,5,6))]
[(pops(A(122)+.1+i*.3,1,.1,.24,460+60*i),pen(A(122)+.3+i*.3,3,.4,.12)) for i in range(3)];ping(B(122)-.2,.2)
# ===== scene 15: the man in your phone
warm(A(123),.8,.2);t=C(123,3);chime(t,(587.3,698.5,880,1046.5),.2);waves(t+.2,1.4,.18);t=C(123,6);door(t+.1,.22);creak(t+.15,.5,.18);lampon(t+.4,.24)
[put(clack(.6),A(124)+.1+i*.24,.34,.4) for i in range(int(D(124)/.24))];paper(A(124)+.5,.2)
fanf(A(125),.2);t=C(125,1);[put(bell((1318.5,1568,1760,2093)[i%4],.3,10),t+i*.1,.12,-.6+.1*i) for i in range(12)]
fanf(A(126),.2);t=C(126,3);big(t+.5,.36,(392,493.9,587.3,784))
hoof(A(127)-.05,.3);hoof(A(127)+.1,.26);snort(A(127)+.2,.2);t=C(127,1);bo(t,420,.18);crunch(B(127)+.2,4,.24)

# ===== music
SC=[(0,'Quirky_Dog',0,0),(2,'Hidden_Agenda',0,2),(3,'Merry_Go',0,0),(4,'Sneaky_Snitch',0,1),(5,'Comic_Hero',0,-1),(6,'Investigations',0,2),(7,'Run_Amok',0,-1),(8,'Spy_Glass',0,2),(9,'Lightless_Dawn',0,3),(11,'Heroic_Age',0,1),
 (12,'Fairytale_Waltz',0,1),(13,'Monkeys_Spinning_Monkeys',0,0),(14,'Wholesome',0,1),(16,'Fluffing_a_Duck',0,0),(17,'Hyperfun',0,-1),(18,'The_Builder',0,1),(19,'Scheming_Weasel_faster',0,-1),(20,'Gaslamp_Funworks',0,1),(21,'Carefree',0,0),
 (22,'Sneaky_Adventure',0,1),(23,'Quirky_Dog',16,0),(24,'Hidden_Agenda',16,2),(25,'Comic_Hero',16,-1),(26,'Investigations',16,2),(27,'Wallpaper',0,1),(28,'Merry_Go',16,0),(29,'Pixel_Peeker_Polka_-_faster',0,-1),(30,'Sneaky_Snitch',16,1),(31,'Spy_Glass',16,2),
 (32,'Magic_Escape_Room',0,1),(33,'Enchanted_Valley',0,2),(34,'Run_Amok',16,-1),(35,'The_Builder',16,1),(36,'Gaslamp_Funworks',16,1),(37,'Fluffing_a_Duck',16,0),(38,'Investigations',32,2),(39,'Hyperfun',16,-1),
 (40,'Mischief_Maker',0,1),(41,'Sneaky_Adventure',16,1),(42,'Hidden_Agenda',32,2),(43,'Monkeys_Spinning_Monkeys',16,0),(44,'Magic_Escape_Room',16,1),(45,'Fanfare_for_Space',0,1),(46,'Heroic_Age',16,1),(47,'Bittersweet',0,2),(48,'Spy_Glass',32,2),
 (49,'Sneaky_Snitch',32,1),(50,'Scheming_Weasel_faster',16,-1),(51,'Floating_Cities',0,2),(52,'Quirky_Dog',32,0),(53,'Investigations',48,2),(54,'Fanfare_for_Space',16,1),(55,'Run_Amok',32,-1),(56,'Dream_Catcher',0,2),
 (57,'Carefree',16,0),(58,'Magic_Escape_Room',32,1),(59,'Hidden_Agenda',48,2),(60,'Comic_Hero',32,-1),(61,'Fluffing_a_Duck',32,0),(62,'Pixel_Peeker_Polka_-_faster',16,-1),(63,'Lightless_Dawn',16,3),(64,'Heroic_Age',32,1),(65,'Merry_Go',32,0),
 (66,'Spy_Glass',48,2),(67,'Mischief_Maker',16,1),(68,'Sneaky_Adventure',32,1),(69,'Frost_Waltz',0,1),(70,'Monkeys_Spinning_Monkeys',32,0),(71,'Magic_Escape_Room',48,1),(72,'The_Builder',32,1),(73,'Wholesome',16,1),(74,'Gaslamp_Funworks',32,1),(75,'Fanfare_for_Space',32,1),
 (76,'Secret_of_Tiki_Island',0,1),(77,'Quirky_Dog',48,0),(78,'Fluffing_a_Duck',48,0),(79,'Wallpaper',16,1),(80,'Carefree',32,0),(81,'Perspectives',0,2),
 (82,'Scheming_Weasel_faster',32,-1),(83,'Hidden_Agenda',24,2),(84,'Run_Amok',48,-1),(85,'Investigations',24,2),(86,'Sneaky_Snitch',48,1),(87,'Hyperfun',32,-1),(88,'Midnight_Tale',0,2),
 (89,'Mischief_Maker',32,1),(90,'Comic_Hero',8,-1),(91,'Merry_Go',48,0),(92,'Sneaky_Adventure',48,1),(93,'The_Builder',48,1),(94,'Frost_Waltz',16,1),(95,'Monkeys_Spinning_Monkeys',48,0),(96,'Gaslamp_Funworks',48,1),(97,'Fairytale_Waltz',16,1),(98,'Floating_Cities',16,2),
 (99,'Bittersweet',16,2),(100,'Wholesome',32,1),(101,'Dreamy_Flashback',0,1),(102,'Enchanted_Valley',16,2),(103,'Heroic_Age',48,1),(104,'Quirky_Dog',24,0),(105,'Perspectives',16,2),
 (106,'Investigations',40,2),(107,'The_Builder',24,1),(108,'Hidden_Agenda',40,2),(109,'Sneaky_Snitch',24,1),(110,'Carefree',48,0),(111,'Pixel_Peeker_Polka_-_faster',32,-1),(112,'Hyperfun',48,-1),(113,'Spy_Glass',24,2),(114,'Mischief_Maker',48,1),(115,'Run_Amok',24,-1),(116,'Merry_Go',24,0),(117,'Fanfare_for_Space',48,1),
 (118,'Heroic_Age',24,1),(119,'Gaslamp_Funworks',24,1),(120,'Dream_Catcher',16,2),(121,'Fluffing_a_Duck',24,0),(122,'Wallpaper',32,1),
 (123,'Secret_of_Tiki_Island',16,1),(124,'Monkeys_Spinning_Monkeys',24,0),(125,'Magic_Escape_Room',24,1),(126,'Heroic_Age',40,1),(127,'Quirky_Dog',40,0)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
