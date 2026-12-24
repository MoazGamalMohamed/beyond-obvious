# case 29 (Karl von Frisch, a map in the dark): effects on every move + music scene by scene.   python ep29/sound.py TL.json VOICEDIR   (run inside ep29/)
# The voice of this case: a soft warm hum that trembles for the dance, round bells for the turn, honey drops, meadow air.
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

def dig(t,k=0,g=.26,p=0): put(clack(.8),t,g,p);put(thump(210,140,.07,26),t,g*.7,p);put(bell(659.3*2**(((0,2,4,7,9)[k%5]+12*(k//5))/12),.5,7),t+.006,g*.4,p)
def digs(t,n,d,g=.24): [dig(t+i*d/max(1,n),i,g,-.5+i/max(1,n-1)) for i in range(n)]
def bal(t,d=.6,g=.2): creak(t,d,g);[put(bell(1480+60*i,.4,9),t+.1+i*.11,g*.4,-.3+.3*i) for i in range(3)]
def coin(t,n=3,st=.1,g=.2): [put(bell(1900+170*((i*3)%5),.4,8),t+i*st,g,-.3+.6*(i%4)/3) for i in range(n)]
def phone(t,n=3,g=.14): [put(bell((1318.5,1760,2093,1568)[i%4],.2,12),t+i*.08,g,.1) for i in range(n)]
def splash(t,g=.22): put(sweep(.35,[400,1800,500],1.0,[.2,1,.1]),t,g);drip(t+.12,g*.8)
def hops(t,n,d,g=.24): [(bo(t+i*d/n,420+60*i,g*.7,.18),dig(t+(i+.85)*d/n,i,g)) for i in range(n)]
def tag(t,g=.24): whoosh(t,g*.8,.35);board(t+.32,g)

W=C
def cheer(t,d=1.0,g=.2): crowd(t,d,g);[put(bell((784,987.8,1174.7)[i%3],.3,9),t+i*.12,g*.4,-.5+.2*i) for i in range(5)]
def feet(t,n,st=.1,g=.2): [put(clack(.95+.2*(i%2)),t+i*st,g*(1 if i%2==0 else .7),(-1)**i*.2) for i in range(n)]
def bz(t,d=1.0,g=.12): put(pad([196,197.6,392],d,.1,.25),t,g)
def flyby(t,d=.7,g=.14): put(pad([220,222,440],d,.12,.3),t,g);put(sweep(d,[500,1300,600],.8,[.1,1,.1]),t,g*.5)
def wag(t,d=.8,g=.2,p=0): [put(pad([233.1,349.2],.055,.012,.035),t+i*.074,g*(.8+.2*(i%2)),p+(-1)**i*.2) for i in range(max(2,int(d/.074)))]
def loop(t,g=.14,k=0): [put(bell((523.3,659.3,784,659.3)[i%4]*2**(k/12),.4,7),t+i*.11,g*(1-.12*i),-.45+.3*i) for i in range(4)]
def honey(t,g=.2): put(chirp(240,150,.28,5),t,g);drip(t+.2,g*.7)
def bell1(t,g=.24): put(bell(880,1.0,4),t,g);put(bell(1760,.5,8),t,g*.4)
def sip(t,g=.14): put(chirp(500,1100,.22,5),t,g)
def bloom(t,n=6,d=.8,g=.18): [(pops(t+i*d/n,1,.1,g,480+50*(i%8)),put(bell(1046.5*2**((i%5)/6),.25,9),t+i*d/n+.05,g*.35,-.5+.2*(i%6))) for i in range(n)]
def radar(t,d=1.2,g=.14): [(put(bell(1396.9,.35,8),t+i*.42,g),put(sweep(.38,[500,900],.5,[.3,1,0]),t+i*.42,g*.3)) for i in range(max(1,int(d/.42)))]
def bz2(t,n,d,g=.08): [flyby(t+i*d/n,.45,g) for i in range(n)]

# ===== scene 1: who told them?
windfx(.05,1.2,.2);honey(.3,.2);t=C(0,5);hush(t,.7,.14);feet(t+.1,4,.18,.14)
flyby(A(1),1.0,.2);t=C(1,3);flyby(t,1.2,.18);[drip(t+.2+i*.16,.1,-.4+.2*i) for i in range(4)]
triad(A(2),.2)
tick(A(3),5,.8,.22);t=C(3,2);bz2(t,6,1.2,.14);bz(t,1.4,.14);t=C(3,5);big(t,.24,(523.3,659.3,784,1046.5));honey(t+.3,.16)
lampon(A(4),.24);sting(A(4)+.05,.14);t=C(4,4);snore(t,1,.24);bal(t,1.0,.14)
hush(A(5),.5,.14);put(boing(.4,300),W(5,2),.18);t=C(5,3);paper(t,.22);hollow(t+.2,.14)
hollow(A(6),.2);[ping(A(6)+.3+i*.14,.08,-.5+.25*i) for i in range(5)];t=C(6,5);warm(t,1.0,.2);wag(t+.1,1.0,.2)
bo(A(7),620,.18);t=C(7,2);fanf(t,.2);feet(t+.1,9,.12,.2)
[paper(A(8)+i*.09,.12) for i in range(14)];t=C(8,6);sad(t,.2)
stamp(A(9)+.05,.26);t=C(9,2);bo(t,420,.18);put(boing(.4,260),t+.3,.18)
wag(A(10)+.1,.8,.18);t=W(10,3);strokes(t,5,.6,.18);ping(t+.7,.2)
fanf(A(11),.2);t=C(11,3);big(t+.5,.34,(392,493.9,587.3,784))
# ===== scene 2: inside the hive
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));bz(A(12)-1.0,1.8,.14);bz2(A(12),4,1.0,.1);t=C(12,3);shrink(t,.5,.26);board(t+.5,.2)
stamp(A(13)+.03,.32);bz(A(13)+.1,.6,.12);t=C(13,2);snort(t+.2,.16);triad(t+.3,.16)
bo(A(14),700,.2);t=C(14,2);pour(t,1.0,.2);[pops(t+.2+i*.17,1,.1,.12,600+40*i) for i in range(5)]
[whoosh(A(15)+i*.3,.12,.4) for i in range(3)];t=C(15,4);sad(t,.18);feet(t+.4,6,.12,.14)
cheer(A(16),.8,.14);[breath(A(16)+.2+i*.4,.3,.14) for i in range(2)];t=C(16,4);feet(t,8,.14,.16);hollow(t,.18)
hollow(A(17),.24);[ping(A(17)+.3+i*.15,.07,-.6+.2*i) for i in range(6)];t=C(17,3);rise(t-.2,.9,.24);bz(t,1.4,.2)
bo(A(18),240,.2);yawn(A(18)+.2,.2);t=C(18,3);[bo(t+i*.4,300-40*i,.14,.24) for i in range(2)]
bo(A(19),600,.18)
munch(A(20)+.1,3,.24);t=C(20,2);snore(t,1,.26);t=C(20,4);honey(t,.2);munch(t+.1,3,.24)
fanf(A(21),.26);cheer(A(21)+.2,1.0,.16)
feet(A(22),8,.08,.22);whoosh(A(22),.24,.5);t=C(22,2);sting(t,.16);bell1(t,.22)
bo(A(23),640,.16);honey(W(23,3),.14);t=C(23,5);warm(t,.9,.22);wag(t+.1,.9,.2)
wag(A(24),D(24)*.42,.26);loop(W(24,5),.2)
off(A(25)+.02,.24);bo(A(25)+.2,520,.14);t=C(25,4);triad(t,.18)
hush(A(26),.4,.12);bo(A(26)+.1,360,.14);t=C(26,3);wag(t,1.1,.2);[ping(t+.2+i*.2,.1) for i in range(3)]
# ===== scene 3: Karl and the glass house
windfx(A(27),1.2,.2);warm(A(27),1.0,.2);t=C(27,4);feet(t,4,.2,.14);bz(t,.8,.12)
fanf(A(28),.22);t=C(28,6);bz2(t,5,1.0,.12);chime(t,(587.3,740,880),.18)
[bo(A(29)+i*.07,460+20*(i%4),.08,.12) for i in range(12)];t=C(29,2);triad(t,.2)
bo(A(30),540,.12);t=C(30,4);[(put(sweep(.12,[1800,900],.6,[0,1,0]),t+.1+i*.3,.2),pops(t+.2+i*.3,1,.1,.16,520+80*i)) for i in range(3)]
crowd(A(31),1.0,.2);t=C(31,3);big(t,.24,(392,523.3,659.3,784))
taps(A(32)+.1,4,.8,.2);t=C(32,5);bz(t,1.2,.16);wag(t+.2,.8,.18)
bell1(A(33),.14);t=W(33,2);loop(t,.22);loop(t+.45,.18);t=W(33,4);wag(t,.9,.26,.3)
strokes(A(34)+.1,4,.6,.2);t=W(34,3);strokes(t,4,.6,.2);honey(t+.5,.14)
sip(A(35)+.2,.18);t=C(35,3);board(t,.2);munch(t+.2,3,.2)
[book(A(36)+i*.2,.16) for i in range(6)];t=C(36,4);beam(t,1.2,.18);[paper(t+i*.13,.12) for i in range(7)]
[board(A(37)+.1+i*.22,.22) for i in range(3)];bo(A(37)+.2,820,.18);t=C(37,4);strokes(t,5,.8,.14);bo(t+.1,980,.08)
rise(A(38),D(38)*.45,.2);[tick(A(38)+i*D(38)*.05,1,.1,.14) for i in range(10)];t=C(38,5);feet(t,7,.17,.2);honey(t+.3,.12)
flyby(A(39),.6,.14);ping(A(39)+.5,.22);t=C(39,3);wag(t,1.1,.24);sting(t+.1,.12)
suspect(A(40))
stamp(A(41)+.05,.28);bz(A(41)+.1,.6,.14);t=C(41,4);bo(t,460,.2)
warm(A(42),1.0,.24);t=C(42,3);hollow(t,.16);bo(t+.2,300,.14)
tape(A(43)+.1,.9,.3);paper(A(43)+.2,.3);t=C(43,4);fanf(t,.24);cheer(t,1.0,.2)
# ===== scene 4: round = near, tremble = far
lampon(A(44),.18);loop(A(44)+.2,.16);wag(A(44)+.7,.7,.18,.4)
whoosh(A(45),.2,.5);board(A(45)+.5,.2);loop(W(45,2),.22);t=C(45,3);rise(t,.8,.2);wag(W(45,4),1.0,.26,-.2)
bo(A(46),520,.16);bo(W(46,3)-.05,240,.22,.3);t=C(46,4);strokes(t,5,.6,.18);[ping(t+.5+i*.3,.18) for i in range(3)]
cheer(A(47),1.3,.26);t=C(47,3);[put(bell(1568+190*(i%2),.12,16),t+i*.055,.13) for i in range(22)]
[loop(A(48)+.46*i,.24-.04*i) for i in range(3)];t=C(48,4);feet(t,4,.1,.18);honey(t+.4,.2)
wag(A(49),D(49)*.5,.28);t=C(49,3);windfx(t,1.2,.2);flyby(t,1.3,.2)
[(whoosh(q-.05,.16,.35),board(q+.35,.24)) for q in (A(50)+.1,W(50,2),W(50,4))];t=C(50,5);tick(t,6,.9,.26)
tick(A(51),2,.4,.26);wag(A(51)+.1,.4,.22,-.3);t=C(51,4);tick(t,8,1.8,.22);wag(t,1.6,.2,-.3);[bell1(t+.5*(i+1),.1) for i in range(3)]
wag(A(52)+.1,D(52)*.8,.26);rise(A(52)+.1,D(52)*.8,.2);ping(B(52)-.1,.2)
tick(A(53),4,.9,.28);bell1(A(53)+1.0,.22);t=C(53,3);strokes(t,8,.8,.16);rise(t,.8,.2);big(t+.8,.26,(392,493.9,587.3,784))
beads(A(54),5,.2,.16);honey(W(54,2),.18);put(pad([261.6,392,493.9],1.4,.3,.6),A(54),.16)
feet(A(55),14,.11,.18);wag(A(55),1.4,.16);[ping(A(55)+.3+i*D(55)*.14,.16,-.4+.25*i) for i in range(4)];t=C(55,5);[breath(t+i*.4,.3,.24) for i in range(3)];sad(t+.2,.14)
snore(A(56)+.2,1,.22);[ping(A(56)+.3+i*D(56)*.14,.12,-.4+.25*i) for i in range(4)];t=C(56,4);creak(t,.5,.16);snore(t+.4,1,.22)
# ===== scene 5: which way?
paper(A(57),.24);sad(W(57,2),.18);t=C(57,3);[dig(t+i*.06,i%7,.1) for i in range(12)];triad(t+.7,.18)
bell1(A(58),.18);sip(A(58)+.2,.14);t=C(58,2);[whoosh(t+i*.13,.1,.4) for i in range(6)];[put(chirp(300+90*(i%4),560+90*(i%4),.06,12),t+.3+i*.09,.12) for i in range(9)]
hush(A(59),.5,.14);bz(A(59)+.1,.8,.12);t=C(59,3);[board(t+i*.18,.24) for i in range(2)];t=C(59,5);wag(t,.9,.24);twist(t+.1,.8,.18)
warm(A(60),1.0,.18);wag(W(60,3),.6,.22,-.4);t=C(60,5);put(pad([146.8,220,293.7],1.4,.2,.5),t,.2);wag(W(60,7),.6,.22,.4)
put(sweep(D(60)*.8,[300,700],.6,[.2,1,.2]),A(61),.16);tick(A(61),8,1.6,.14);triad(A(61)+.6,.16)
put(boing(.5,340),A(62),.22);sip(A(62)+.2,.2);[put(chirp(420+60*(i%3),700,.1,9),A(62)+.5+i*.2,.12) for i in range(5)]
big(A(63),.36,(523.3,659.3,784,1046.5));sunw(A(63),1.0,.22);t=C(63,2);sunw(t,1.4,.18);wag(t+.3,1.0,.22,-.4)
off(A(64)+.02,.26);hollow(A(64),.18);on(W(64,2),.24);shiver(W(64,2),.6,.1)
whisper(A(65),.8,.16);t=C(65,2);beads(t,5,.1,.18);big(W(65,5)-.1,.32,(523.3,659.3,784,1046.5))
wag(A(66),.8,.24,-.4);t=W(66,4);flyby(t,.9,.2);strokes(t,6,.6,.16);chime(t+.6,(784,987.8,1174.7),.16)
twist(A(67)+.2,.6,.2);wag(A(67)+.4,.7,.22,-.4);t=W(67,3);flyby(t,.9,.2);ping(t+.8,.24,.4)
wag(A(68),.8,.2);t=W(68,3);whoosh(t,.3,.6);rise(t,.6,.2);big(t+.5,.26,(392,493.9,587.3,784))
fanf(A(69),.26);t=W(69,4);paper(t,.26);whoosh(t+.1,.22,.5);t=W(69,6);[put(clack(1.5),t+i*.09,.2) for i in range(3)];whoosh(t+.2,.2,.5)
drum(A(70),4,.13,.24);bo(A(70)+.5,640,.18);t=C(70,3);wag(t,D(70)*.5,.26,-.2);tick(t,4,D(70)*.45,.2);bell1(t+D(70)*.24,.16);bell1(t+D(70)*.48,.2)
[pops(A(71)+.1+i*.25,1,.1,.24,480+90*i) for i in range(3)];tick(A(71)+.2,10,D(71)*.85,.24)
yawn(A(72),.16);bo(A(72)+.3,420,.2);t=C(72,2);strokes(t,8,D(72)*.4,.16);fanf(t+D(72)*.42,.24)
sting(A(73),.16);cheer(A(73)+.1,1.1,.2)
drum(A(74),4,.12,.22);t=W(74,2);feet(t,14,.085,.24);[put(boing(.3,260+60*i),t+.1+i*.28,.18) for i in range(4)]
bell1(A(75),.18);bo(A(75)+.2,560,.14);t=C(75,4);waves(t,1.4,.24);[put(chirp(300+60*(i%4),520,.07,10),t+.2+i*.12,.12) for i in range(9)]
stamp(A(76)+.04,.28);bz(A(76)+.1,.6,.14);t=C(76,2);[put(sweep(.07,[2200,1300],.6,[0,1,0]),t+i*.085,.2) for i in range(13)];put(boing(.4,280),t+.8,.16)
# ===== scene 6: the fan of dishes
[put(clack(1.6+.08*i),A(77)+.1+i*.08,.2) for i in range(7)];t=C(77,2);paper(t,.26);whoosh(t,.22,.8);[board(t+.2+i*.11,.14) for i in range(7)]
[breath(A(78)+.1+i*.35,.3,.16) for i in range(2)];t=C(78,3);whoosh(t+.2,.2,.4);put(boing(.4,300),t+.5,.14);drip(t+.8,.14)
drum(A(79),6,.12,.24);bz(A(79),1.2,.14);triad(A(79)+.6,.16)
bell1(A(80),.2);bz2(A(80)+.1,5,1.0,.16);bo(W(80,3),280,.2);bo(W(80,5),260,.2);flyby(C(80,2),1.2,.16)
rise(A(81),.8,.2);bz(A(81),1.2,.18);[pops(A(81)+.7+i*.06,1,.1,.12,560+30*(i%6)) for i in range(12)];big(A(81)+1.0,.26,(523.3,659.3,784,1046.5))
fanf(A(82),.3);cheer(A(82)+.1,1.4,.26);t=C(82,3);flyby(t,1.2,.24);beads(t+.2,5,.13,.14)
# ===== scene 7: when the sun hides
t=W(83,3);put(sweep(1.2,[700,200],.6,[.2,1,.4]),t-.1,.24);low(t,1.0,.2);sad(t+.8,.14)
sad(A(84),.24);[put(clack(1.5),A(84)+.3+i*.2,.14,-.5+.25*i) for i in range(5)];boom(W(84,2),.18)
tent(A(85)+.3,.9,.28);whoosh(A(85)+.2,.2,.6);off(W(85,4),.16);t=W(85,6);door(t-.05,.2);beam(t,1.1,.22)
bo(A(86),360,.16);bo(W(86,2),240,.2,.3);t=C(86,3);warm(t,1.2,.24);beads(t+.2,5,.15,.14)
sting(A(87),.12);wag(W(87,2),1.0,.26);t=W(87,4);[ping(t+i*.13,.18,-.3+.3*i) for i in range(3)]
suspect(A(88));bo(A(88)+.4,560,.14)
hush(A(89),.5,.12);t=W(89,4);[dig(t-.1+i*.07,i%8,.12) for i in range(12)];t=C(89,5);bo(t,480,.16);bo(t+.4,420,.12)
rise(A(90),.9,.22);[put(bell(1568*2**((i*5%12)/12),.4,8),A(90)+.2+i*.08,.07,-.6+.1*i) for i in range(12)];t=C(90,5);bo(t,340,.16);[ping(t+.4+i*.12,.1) for i in range(4)]
beads(A(91),5,.12,.16);big(W(91,2),.28,(392,523.3,659.3,784));breath(W(91,4),.6,.14)
whoosh(A(92),.18,.5);board(A(92)+.7,.24);t=C(92,4);crank(t,9,.12,.18);wag(t+.3,1.2,.24,.4)
[whoosh(A(93)+i*.42,.16,.42) for i in range(4)];put(boing(.6,180),A(93)+.2,.2);sad(W(93,4),.14)
# ===== scene 8: the doubter and the antenna
[put(clack(.9),A(94)+.15+i*.42,.3) for i in range(3)];t=C(94,2);stamp(t+.03,.3)
breath(A(95),.4,.22);breath(A(95)+.5,.4,.18);bz(A(95),1.0,.12);t=C(95,3);[paper(t+.1+i*.12,.26) for i in range(3)];t=W(95,6);whoosh(t,.26,.5);board(t+.7,.14)
warm(A(96),1.0,.22);bo(A(96)+.3,480,.14)
put(clack(.7),A(97)+.35,.34);chime(A(97)+.4,(587.3,740,880),.16);t=C(97,3);strokes(t,4,.6,.2);triad(t+.5,.16)
rise(A(98),D(98)*.55,.2);[tick(A(98)+i*D(98)*.05,1,.1,.12) for i in range(10)];t=C(98,5);big(t,.38,(392,493.9,587.3,784));bz(t+.2,1.2,.18)
creak(A(99),.6,.2);ping(A(99)+.2,.2,-.4);board(A(99)+.4,.18);t=C(99,3);crank(t,8,.13,.12);radar(t+.1,1.6,.18)
low(A(100),.8,.2);[put(clack(.8),A(100)+.2+i*.3,.18) for i in range(4)];twang(A(100)+.4,.2)
wag(A(101),1.0,.24);bz(A(101)+.1,.9,.1);t=C(101,3);door(t+.1,.22);feet(t+.3,7,.15,.18);board(t+1.4,.22)
breath(A(102),.5,.18);strokes(W(102,1),6,.8,.16);t=W(102,3);honey(t,.2);ping(t+.2,.18)
wag(A(103),.6,.18);strokes(W(103,1),6,.7,.16);sad(W(103,3),.2)
fanf(A(104),.24);radar(A(104)+.1,.9,.18);t=C(104,2);flyby(t,1.3,.22);[ping(t+.4+i*.35,.14) for i in range(3)]
windfx(A(105),1.8,.28);[put(sweep(.16,[900,500],.7,[0,1,0]),A(105)+.3+i*.24,.12) for i in range(7)];triad(A(105)+.5,.14)
stamp(A(106)+.04,.26);bz(A(106)+.1,.7,.14);t=C(106,5);bo(t,420,.18);[put(chirp(700,900,.16,6),t+.5+i*.2,.08) for i in range(3)]
radar(A(107),1.4,.18);sting(A(107)+.2,.14);t=C(107,5);swish(t+.1,.24);warm(t+.3,1.0,.26);cheer(t+.4,.8,.12)
breath(A(108),.5,.18);chime(A(108)+.2,(587.3,740,880),.12);t=C(108,2);[dig(t+i*.05,i%9,.12) for i in range(16)];wag(t,1.0,.2);big(t+1.0,.3,(523.3,659.3,784,1046.5))
# ===== scene 9: the dance school
[put(boing(.25,420+30*(i%2)),A(109)+i*.45,.16) for i in range(4)];t=C(109,5);crunch(t,3,.24);pops(t+.1,8,.05,.16);fanf(t+.3,.2)
lampon(A(110),.22);warm(A(110)+.1,.9,.2);crowd(A(110)+.2,.8,.1)
wag(A(111),.8,.22,.3);feet(A(111),7,.1,.12);t=C(111,3);wag(t,.7,.22);rise(t,.6,.14);t=C(111,6);[put(chirp(700-60*i,500-60*i,.2,5),t+i*.17,.16) for i in range(4)]
[put(clack(1.3),A(112)+.2+i*.25,.22) for i in range(3)];strokes(A(112)+.3,5,.9,.16);t=C(112,4);paper(t,.24);big(t+.2,.26,(523.3,659.3,784,1046.5))
[pops(A(113)+.1+i*.12,1,.1,.2,620+50*i) for i in range(5)];t=C(113,4);hollow(t,.22);sad(t+.4,.14)
[wag(A(114)+i*.16,.5,.14,-.5+.33*i) for i in range(4)];t=W(114,1);[bo(t+i*.15,300-25*i,.18,.2) for i in range(4)]
crank(A(115),8,.16,.14);rise(A(115)+.2,1.2,.2);t=C(115,4);ping(t-.3,.2);strokes(t,7,.9,.16);bo(t+1.0,300,.18)
[feet(A(116)+.03*i,10,.16,.08) for i in range(3)];[put(bell((523.3,659.3,784,659.3)[i%4],.25,9),A(116)+i*.2,.12) for i in range(9)]
wag(A(117),.8,.24);loop(W(117,2),.22);loop(W(117,4),.2,5);t=C(117,5);fanf(t,.28);cheer(t,1.4,.28)
fanf(A(118),.2);t=C(118,3);snore(t+.1,1,.24);creak(t+.3,.6,.12)
windfx(A(119),1.0,.16);bz2(A(119),3,.9,.1);t=C(119,3);bz(t,1.6,.24);wag(t+.3,1.0,.2)
# ===== scene 10: the prize and the map of spring
[bo(A(120)+.1+i*.16,380+40*(i%4),.12,.18) for i in range(9)];rise(C(120,4),.5,.2);t=W(120,6);big(t,.4,(392,523.3,659.3,784));cheer(t+.1,1.3,.3)
warm(A(121),1.0,.2);honey(A(121)+.3,.14);t=C(121,4);dark(t,1.2,.14);creak(t+.2,.5,.12);bo(W(121,5),240,.2,.3)
stamp(A(122)+.04,.24);chime(W(122,3),(587.3,740,880,1174.7),.2);t=C(122,6);fanf(t,.22);put(boing(.4,320),t+.3,.18)
strokes(A(123),6,.9,.2);ping(A(123)+1.0,.18);t=C(123,3);[paper(t+.1+i*.13,.18) for i in range(4)];swish(t+.6,.18)
bell1(A(124),.14);[put(clack(1.8),A(124)+.2+i*.25,.2) for i in range(3)];t=C(124,4);strokes(t,6,.7,.16);bloom(t+.5,8,.8,.2)
rise(A(125),D(125)*.8,.24);bz(A(125),1.8,.22);bloom(A(125)+.4,14,D(125)*.8,.16);big(B(125)-.3,.24,(523.3,659.3,784,1046.5))
coins(A(126)+.1,8,.16);bo(W(126,1),300,.2);t=C(126,4);bloom(t+.1,12,1.0,.22);warm(t,1.0,.2)
pour(A(127),1.2,.2);bloom(A(127)+.4,4,.8,.2);t=C(127,3);rise(t,.6,.24);pops(t+.6,3,.08,.24,480);munch(t+1.0,2,.2)
# ===== scene 11: the case is closed
paper(A(128),.24);t=C(128,2);t2=A(128)-.1+(t-A(128)+.1)*.42+.18;stamp(t2,.5);big(t2+.03,.3,(392,493.9,587.3,784));feet(t,11,.12,.18);wag(t+.1,1.2,.2)
wag(A(129),D(129)*.42,.28);t=C(129,2);twist(t,.6,.2);ping(t+.7,.24)
drum(A(130),4,.12,.18);[pops(A(130)+.6+i*.16,1,.1,.24,440+60*i) for i in range(6)]
feet(A(131),9,.12,.22);put(boing(.4,300),A(131)+.2,.18);t=C(131,3);[(put(boing(.25,340+50*(i%3)),t+i*.18,.14),bo(t+i*.18+.09,420+60*(i%3),.1,.14)) for i in range(7)]
bz(A(132),1.6,.12);strokes(A(132)+.1,9,1.4,.2);ping(B(132)-.2,.2)
suspect(A(133));creak(A(133)+.4,.6,.2);t=C(133,3);[(rope(t+i*.22,1,.1,.18),put(thump(120,70,.1,18),t+i*.22,.2)) for i in range(5)];hollow(t+.4,.2)
bo(A(134),760,.2);sip(A(134)+.3,.18);munch(A(134)+.8,2,.18)
fanf(A(135),.26);t=C(135,1);hush(t,.6,.14);low(t+.1,1.0,.2);ping(t+.7,.2)
fanf(A(136),.2);big(W(136,3)+.2,.36,(392,493.9,587.3,784))
snore(A(137)+.1,1,.24);t=C(137,2);bo(t+.1,520,.12);honey(t+.4,.16);snore(t+(END-t)*.68,1,.26)

# ===== music
SC=[(0, 'Sneaky_Adventure', 0, 1), (1, 'Hyperfun', 0, -1), (2, 'Fluffing_a_Duck', 0, 0), (3, 'Pixel_Peeker_Polka_-_faster', 0, -1), (4, 'Quirky_Dog', 0, 0), (5, 'Investigations', 0, 2), (6, 'Magic_Escape_Room', 0, 1), (7, 'Monkeys_Spinning_Monkeys', 0, 0), (8, 'Dreamy_Flashback', 0, 1), (9, 'Carefree', 0, 0), (10, 'Hidden_Agenda', 0, 2), (11, 'Fanfare_for_Space', 0, 1), (12, 'Secret_of_Tiki_Island', 0, 1), (13, 'Comic_Hero', 0, -1), (14, 'Fluffing_a_Duck', 16, 0), (15, 'Spy_Glass', 0, 2), (16, 'Gaslamp_Funworks', 0, 1), (17, 'Lightless_Dawn', 0, 3), (18, 'Wallpaper', 0, 1), (19, 'Quirky_Dog', 16, 0), (20, 'Carefree', 16, 0), (21, 'Monkeys_Spinning_Monkeys', 16, 0), (22, 'Run_Amok', 0, -1), (23, 'Merry_Go', 0, 0), (24, 'Frost_Waltz', 0, 1), (25, 'Sneaky_Snitch', 0, 1), (26, 'Enchanted_Valley', 0, 2), (27, 'Wholesome', 0, 1), (28, 'Heroic_Age', 0, 1), (29, 'Quirky_Dog', 32, 0), (30, 'The_Builder', 0, 1), (31, 'Comic_Hero', 16, -1), (32, 'Gaslamp_Funworks', 16, 1), (33, 'Merry_Go', 16, 0), (34, 'Investigations', 16, 2), (35, 'Fluffing_a_Duck', 32, 0), (36, 'Mischief_Maker', 0, 1), (37, 'Scheming_Weasel_faster', 0, -1), (38, 'Dreamy_Flashback', 16, 1), (39, 'Spy_Glass', 16, 2), (40, 'Sneaky_Snitch', 16, 1), (41, 'Hyperfun', 16, -1), (42, 'Bittersweet', 0, 2), (43, 'Heroic_Age', 16, 1), (44, 'Magic_Escape_Room', 16, 1), (45, 'The_Builder', 16, 1), (46, 'Hidden_Agenda', 16, 2), (47, 'Pixel_Peeker_Polka_-_faster', 16, -1), (48, 'Merry_Go', 32, 0), (49, 'Frost_Waltz', 16, 1), (50, 'Investigations', 32, 2), (51, 'Wallpaper', 16, 1), (52, 'Fairytale_Waltz', 0, 1), (53, 'Fanfare_for_Space', 16, 1), (54, 'Dream_Catcher', 0, 2), (55, 'Run_Amok', 16, -1), (56, 'Midnight_Tale', 0, 2), (57, 'Spy_Glass', 32, 2), (58, 'Monkeys_Spinning_Monkeys', 32, 0), (59, 'Sneaky_Adventure', 16, 1), (60, 'Secret_of_Tiki_Island', 16, 1), (61, 'Mischief_Maker', 16, 1), (62, 'Fluffing_a_Duck', 48, 0), (63, 'Heroic_Age', 32, 1), (64, 'Lightless_Dawn', 16, 3), (65, 'Magic_Escape_Room', 32, 1), (66, 'Carefree', 32, 0), (67, 'Fairytale_Waltz', 16, 1), (68, 'Floating_Cities', 0, 2), (69, 'Wholesome', 16, 1), (70, 'Comic_Hero', 24, -1), (71, 'Scheming_Weasel_faster', 16, -1), (72, 'Quirky_Dog', 48, 0), (73, 'Hyperfun', 32, -1), (74, 'Pixel_Peeker_Polka_-_faster', 32, -1), (75, 'Gaslamp_Funworks', 32, 1), (76, 'Run_Amok', 32, -1), (77, 'The_Builder', 32, 1), (78, 'Investigations', 48, 2), (79, 'Sneaky_Adventure', 32, 1), (80, 'Hyperfun', 48, -1), (81, 'Merry_Go', 48, 0), (82, 'Heroic_Age', 48, 1), (83, 'Hidden_Agenda', 32, 2), (84, 'Bittersweet', 16, 2), (85, 'Mischief_Maker', 32, 1), (86, 'Dream_Catcher', 16, 2), (87, 'Magic_Escape_Room', 48, 1), (88, 'Sneaky_Snitch', 32, 1), (89, 'Enchanted_Valley', 16, 2), (90, 'Perspectives', 0, 2), (91, 'Floating_Cities', 16, 2), (92, 'The_Builder', 48, 1), (93, 'Fluffing_a_Duck', 24, 0), (94, 'Scheming_Weasel_faster', 32, -1), (95, 'Spy_Glass', 48, 2), (96, 'Carefree', 48, 0), (97, 'Investigations', 24, 2), (98, 'Fanfare_for_Space', 32, 1), (99, 'Sneaky_Adventure', 48, 1), (100, 'Hidden_Agenda', 48, 2), (101, 'Frost_Waltz', 32, 1), (102, 'Wallpaper', 32, 1), (103, 'Mischief_Maker', 48, 1), (104, 'Run_Amok', 48, -1), (105, 'Midnight_Tale', 16, 2), (106, 'Comic_Hero', 8, -1), (107, 'Heroic_Age', 24, 1), (108, 'Pamgaea', 0, 1), (109, 'Hyperfun', 24, -1), (110, 'Merry_Go', 24, 0), (111, 'Quirky_Dog', 24, 0), (112, 'Gaslamp_Funworks', 48, 1), (113, 'Dreamy_Flashback', 32, 1), (114, 'Pixel_Peeker_Polka_-_faster', 48, -1), (115, 'The_Builder', 24, 1), (116, 'Fairytale_Waltz', 32, 1), (117, 'Wholesome', 32, 1), (118, 'Monkeys_Spinning_Monkeys', 48, 0), (119, 'Secret_of_Tiki_Island', 32, 1), (120, 'Fanfare_for_Space', 48, 1), (121, 'Bittersweet', 32, 2), (122, 'Carefree', 24, 0), (123, 'Wholesome', 48, 1), (124, 'Magic_Escape_Room', 24, 1), (125, 'Pamgaea', 16, 1), (126, 'Heroic_Age', 8, 1), (127, 'Fluffing_a_Duck', 8, 0), (128, 'Comic_Hero', 32, -1), (129, 'Frost_Waltz', 48, 1), (130, 'Dreamy_Flashback', 48, 1), (131, 'Monkeys_Spinning_Monkeys', 24, 0), (132, 'Wallpaper', 48, 1), (133, 'Spy_Glass', 24, 2), (134, 'Scheming_Weasel_faster', 48, -1), (135, 'Hyperfun', 8, -1), (136, 'Heroic_Age', 0, 1), (137, 'Sneaky_Snitch', 48, 1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
