# case 30 (Abu Bakr al-Razi, who hung the meat?): effects on every move + music scene by scene.   python ep30/sound.py TL.json VOICEDIR   (run inside ep30/)
# The voice of this case: creaking string, small flies, oud notes, wind on the hill, the scratch of a pen.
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

def sniff(t,n=2,g=.2): [put(sweep(.17,[900,2300],.7,[.2,1,0]),t+i*.24,g,-.1+.2*i) for i in range(n)]
def tally(t,n=4,st=.16,g=.22): [(put(clack(1.5),t+i*st,g),put(sweep(.07,[1500,2600],.4,[.3,1,0]),t+i*st,g*.4)) for i in range(n)]
def squish(t,g=.2): put(sweep(.26,[400,1000,300],.6,[0,1,0]),t,g);put(chirp(200,320,.18,6),t+.05,g*.8)
def swing(t,n=2,g=.13): [creak(t+i*.5,.3,g*(1 if i%2==0 else .7)) for i in range(n)]
def fl(t,d=.9,g=.1): put(pad([262,264.5,523],d,.1,.3),t,g)
def bed(t,g=.2): put(thump(130,70,.2,10),t,g);hush(t+.08,.3,g*.6)

# ===== scene 1: something hangs in the streets
windfx(.05,1.0,.16);twang(.2,.18);t=C(0,6);swing(t,2,.14);bo(t+.3,320,.18)
rope(A(1)+.1,3,.3,.14);t=C(1,6);feet(t,7,.13,.16);hollow(t+.4,.14)
fanf(A(2),.2);t=C(2,2);feet(t,4,.14,.22);creak(t+.3,.3,.16)
suspect(A(3));feet(A(3)+.2,6,.2,.14);t=C(3,5);sniff(t,2,.24);t=C(3,6);strokes(t,6,.7,.2)
stamp(A(4)+.05,.24);t=C(4,6);twist(t,.7,.2);bo(t+.5,300,.2)
sting(A(5)+.03,.18);bo(A(5),700,.18);t=C(5,3);low(t,.8,.22);ping(t+.6,.16)
put(boing(.4,360),A(6)+.1,.24);t=C(6,3);sad(t,.22)
hollow(A(7),.2);t=C(7,3);[ping(t+i*.3,.12) for i in range(3)]
drum(A(8),3,.14,.2);t=C(8,2);book(t,.26);sting(t+.4,.18)
swish(A(9),.18);t=C(9,2);bo(t,420,.18);feet(t+.3,4,.12,.14)
hush(A(10),.5,.18);t=C(10,2);radar(t,1.3,.16)
fanf(A(11),.2);big(B(11)-.4,.36,(392,493.9,587.3,784))
# ===== scene 2: the market
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));crowd(A(12)-.9,2.4,.2);t=C(12,3);[put(bell((784,987.8,880)[i%3],.4,8),t+i*.24,.12,-.5+.25*i) for i in range(5)];crowd(t,1.6,.16)
feet(A(13),5,.13,.2);stamp(W(13,2),.24)
coins(A(14)+.2,7,.16);t=C(14,4);bz2(t,5,1.2,.1);sad(t+.4,.14)
bo(A(15),640,.2);t=C(15,3);bz2(t,4,1.0,.1);put(sweep(.12,[2600,700],.6,[1,.4,0]),t+.6,.24);munch(t+.8,2,.18)
board(A(16)+.05,.22);[ping(A(16)+.4+i*.14,.1,-.5+.3*i) for i in range(4)]
stamp(A(17)+.35,.22);crowd(A(17)+.2,.7,.1);t=C(17,3);stamp(t+.3,.22);drips(t+.1,4,.9,.14)
stamp(A(18)+.35,.22);feet(A(18)+.5,4,.14,.12);t=C(18,4);stamp(t+.3,.22);windfx(t,1.0,.2)
[pops(A(19)+.2+i*.17,1,.1,.24,440+70*i) for i in range(4)];triad(W(19,2)+.5,.18)
feet(A(20),4,.14,.18);t=C(20,3);swing(t,2,.16);lampon(t+.1,.2)
strokes(A(21)+.2,6,.9,.18);t=C(21,4);[put(clack(2.4),t+.2+i*.05,.09) for i in range(10)];swish(t+.2,.18)
swish(A(22)+.1,.2);bo(A(22)+.4,520,.18)
creak(A(23)+.2,.5,.2);t=C(23,3);sway(t,1.1,.18);sad(t+.4,.14)
sting(A(24)+.03,.18);t=C(24,2);feet(t,7,.2,.22);paper(t+.6,.18)
# ===== scene 3: the man with the notebook
radar(A(25),.7,.14);strokes(A(25)+.2,4,.6,.16);t=C(25,3);sniff(t+.1,3,.24)
stamp(A(26)+.04,.24);put(boing(.35,480),A(26)+.3,.22);sniff(W(26,3),2,.16)
low(A(27),.7,.2);t=C(27,4);fanf(t,.24)
warm(A(28),1.0,.22);t=C(28,4);big(t,.3,(523.3,659.3,784,1046.5));cheer(t+.1,.9,.14)
[twang(A(29)+.2+i*.28,.24,(0,4,7,4,0)[i],-.3+.15*i) for i in range(5)];t=C(29,5);heart(t+.1,2,.7,.3);warm(t,1.0,.18)
[put(thump(150,90,.14,16),A(30)+.2+i*.2,.34) for i in range(5)];twang(W(30,3),.2,-5)
hollow(A(31),.22);swing(A(31)+.3,2,.12)
dark(A(32),.9,.2);t=C(32,4);board(t,.24);[stamp(t+.4+i*.24,.12) for i in range(3)]
bo(A(33),420,.2);t=C(33,3);coins(t+.1,8,.18)
munch(A(34)+.2,2,.2);t=C(34,3);put(sweep(.7,[200,420,180],1.0,[0,1,0]),t,.24);pour(t+.4,.7,.12)
[bo(A(35)+.1+i*.16,360+60*i,.12,.2) for i in range(5)];t=C(35,4);drum(t,3,.12,.22);ping(t+.6,.22)
windfx(A(36),1.2,.26);t=C(36,3);hush(t,.7,.18);hollow(t+.2,.14)
sting(A(37)+.03,.16);lampon(W(37,3),.24);creak(W(37,3)+.2,.4,.14)
fanf(A(38),.24);t=C(38,2);low(t,.8,.22);windfx(t+.2,.9,.2);bo(t+.5,560,.14)
big(A(39),.2);t=C(39,3);put(boing(.4,420),t,.24);twist(t+.2,.6,.14)
# ===== scene 4: a fair test
drips(A(40),4,.9,.14);squish(C(40,2),.2);t=C(40,4);stamp(t+.1,.22);snap(t+.3,.18);t=C(40,7);fanf(t-.4,.22);board(t,.3);big(t+.1,.26,(523.3,659.3,784,1046.5))
warm(A(41),.8,.2);t=C(41,2);[(ping(t+.15+i*.28,.16),put(clack(1.4),t+.15+i*.28,.2)) for i in range(4)]
put(chirp(330,280,.4,14),A(42)+.2,.2);ping(W(42,3),.2);t=C(42,4);creak(t+.1,.7,.22);[put(bell(660,.5,7),t+.3+i*.4,.12) for i in range(3)];stamp(t+1.0,.18)
tick(A(43),6,.7,.24);bell1(A(43)+.7,.16);t=C(43,4);swish(t,.24);rope(t+.2,3,.24,.14)
[(creak(A(44)+.1+i*.14,.2,.12),pops(A(44)+.1+i*.14,1,.1,.18,460+60*i)) for i in range(4)];t=C(44,4);[stamp(t+.08+i*.13,.16) for i in range(4)]
squish(A(45)+.2,.22);squish(A(45)+.6,.18);bz2(A(45)+.3,3,.8,.08);t=C(45,3);lampon(t,.28);triad(t+.1,.2)
stamp(W(46,2)-.05,.34);big(W(46,2),.28,(392,523.3,659.3,784))
bo(A(47),640,.2);munch(W(47,3),3,.24);swing(A(47)+.3,2,.12)
sting(A(48)+.02,.2);snap(C(48,1),.26);t=C(48,3);creak(t,1.0,.24);drips(t+.2,5,1.0,.2);rumble(t+.4,.7,.2)
bz2(A(49),4,.9,.1);sip(A(49)+.4,.16);t=C(49,3);board(t+.05,.24);ping(t+.4,.22)
stamp(A(50)+.03,.26);t=C(50,2);bz2(t,6,1.2,.1);[pops(t+i*.2,1,.1,.14,520) for i in range(4)]
sad(A(51),.22);t=C(51,3);sway(t,1.2,.16);hollow(t+.3,.14)
warm(A(52),.9,.22);t=C(52,2);[ping(t+.2+i*.3,.12,-.3+.3*i) for i in range(3)];put(chirp(600,900,.2,6),t+.8,.12)
# ===== scene 5: the race
drum(A(53),5,.12,.28);fanf(A(53)+.2,.2);t=C(53,2);cheer(t,1.2,.26);put(sweep(.4,[1500,2600],.2,[1,1,0]),t,.12)
rise(A(54),.9,.2);bell1(W(54,2),.24);t=C(54,3);tick(t,4,.8,.2);snore(t+.2,1,.12)
[put(sweep(.34,[160,260,120],1.0,[0,1,0]),A(55)+.2+i*.4,.3) for i in range(2)];t=C(55,3);[put(thump(100,60,.24,10),t+i*.16,.34) for i in range(4)];bo(t+.2,240,.18,.5)
bell1(A(56)+.1,.24);bell1(A(56)+.4,.2);t=C(56,3);squish(t+.2,.24);sad(t+.6,.18);t=C(56,6);drips(t,6,1.0,.18);breath(t+.2,.8,.16)
bo(A(57),700,.2);t=C(57,3);cheer(t,.7,.12);[put(chirp(500,800,.18,6),t+.1+i*.24,.12) for i in range(3)]
bz2(A(58),4,.9,.1);squish(A(58)+.3,.22);t=C(58,3);creak(t+.1,.5,.16);squish(t+.3,.22);low(t+.5,.7,.16)
sting(A(59)+.02,.22);t=C(59,3);hush(t,.6,.2);feet(t+.5,5,.12,.14)
dark(A(60),.8,.18);lampon(W(60,1),.28);t=C(60,3);windfx(t,1.0,.22);triad(t+.2,.18)
fanf(A(61),.24);t=C(61,2);[ping(t+.1+i*.2,.14,-.4+.2*i) for i in range(5)];put(chirp(700,1100,.22,5),t+.6,.12)
windfx(A(62),.9,.28);[put(sweep(.16,[900,500],.7,[0,1,0]),A(62)+.1+i*.2,.12) for i in range(4)];t=C(62,2);feet(t,4,.25,.26);t=C(62,4);fl(t,1.0,.12);ping(t+.2,.2)
warm(A(63),1.0,.24);t=C(63,3);[stamp(t+.05+i*.15,.16) for i in range(3)];fanf(t+.3,.24);cheer(t+.4,.9,.18)
bo(A(64),760,.2);fanf(A(64)+.1,.2);t=C(64,2);brass(t+.1,.28);cheer(t+.2,1.0,.2)
suspect(A(65));t=C(65,4);rise(t,D(65)*.4,.3);hush(t+.3,.5,.16)
[pops(A(66)+i*.11,1,.1,.18,420+50*(i%7)) for i in range(12)];cheer(A(66),1.1,.2);t=C(66,3);sad(t,.24)
[put(chirp(900+80*i,1300+80*i,.12,8),A(67)+.1+i*.17,.14,-.5+.2*i) for i in range(6)];t=C(67,3);hollow(t,.2);swish(t+.3,.16)
warm(A(68),.8,.2);drips(A(68)+.3,4,.7,.16);t=C(68,2);[pops(t+.1+i*.2,min(8,2**i),.03,.17,400+60*i) for i in range(6)];rise(t,1.2,.2)
low(A(69),.7,.18);t=C(69,4);[pads(t+i*.2,1,.1,.24) for i in range(6)];radar(t+.6,.7,.14)
# ===== scene 6: the year breaks the story
book(A(70)+.05,.3);strokes(A(70)+.3,5,.8,.16);t=C(70,4);door(t+.1,.3);creak(t+.1,.7,.18);cheer(t+.4,.9,.2)
fanf(A(71),.2);t=C(71,2);feet(t,8,.12,.22);munch(t+.7,2,.14)
snap(A(72)+.02,.26);sting(A(72)+.05,.2);t=C(72,3);dark(t,1.0,.24);hollow(t+.2,.2)
rise(A(73),.9,.26);t=W(73,4);stamp(t-.05,.4);boom(t,.3);[ping(t+.4+i*.2,.1) for i in range(3)]
feet(A(74),4,.2,.16);board(A(74)+.05,.22);t=C(74,4);tape(t,.8,.22);iron(t+.6,.24)
twist(A(75),1.0,.26);rush(A(75)+.1,1.1,.26);[tick(A(75)+.1,8,.9,.18)];t=C(75,4);zap(t,4,.18);bo(t+.2,520,.2)
lampon(A(76),.26);[drip(A(76)+.3+i*.22,.16) for i in range(3)];t=C(76,3);stamp(t+.05,.24);bo(t+.4,340,.18)
suspect(A(77));t=C(77,4);[hollow(t+i*.4,.12,2*i) for i in range(2)];whisper(t,1.1,.14)
book(A(78)+.05,.3);paper(A(78)+.4,.22);t=C(78,3);count(t,1.0,.16);rise(t,1.0,.2);iron(t+1.0,.26)
strokes(A(79)+.1,8,1.1,.22);hollow(A(79)+.9,.16);t=C(79,5);feet(t,7,.11,.2);whoosh(t,.2,.7)
bo(A(80),560,.18);chime(A(80)+.2,(587.3,740,880),.14);t=C(80,4);rumble(t,.8,.24);stones(t+.2,6,.8,.2)
warm(A(81),.7,.18);t=C(81,4);[hollow(t+i*.35,.13,-2*i) for i in range(3)]
warm(A(82),1.0,.24);t=C(82,3);creak(t+.1,.6,.2);bo(t+.3,420,.12);iron(t+.6,.22);ping(t+.9,.2)
snap(A(83)+.05,.3);sad(A(83)+.2,.2);t=C(83,2);[put(clack(.6+.2*i),t+.05+i*.06,.3) for i in range(4)];sad(t+.3,.22)
# ===== scene 7: the big book
hollow(A(84),.2);t=C(84,4);radar(t,1.2,.16);drum(t,3,.14,.18)
creak(A(85)+.2,.5,.18);t=C(85,4);boom(t+.35,.44);big(t+.45,.3,(392,493.9,587.3,784))
[creak(A(86)+i*.3,.24,.18) for i in range(3)];put(thump(110,60,.2,10),A(86)+.1,.34);t=C(86,3);munch(t+.1,5,.3);bo(t+.7,260,.18)
paper(A(87)+.05,.26);[pops(A(87)+.2+i*.14,1,.1,.16,440+40*i) for i in range(8)];t=C(87,3);[paper(t+.05+i*.17,.18) for i in range(6)];strokes(t+.2,5,.7,.14)
sting(A(88)+.02,.16);lampon(W(88,2),.26);t=C(88,3);feet(t,6,.1,.14);snap(t+.5,.2)
[(ping(A(89)+.2+i*.13,.12,-.8+.1*i),pour(A(89)+.2+i*.13,.12,.06)) for i in range(6)];t=C(89,3);low(t,.9,.24);hollow(t+.3,.14)
stamp(A(90)+.05,.26);bo(A(90),300,.18);t=C(90,2);crowd(t,.9,.14);[pops(t+.1+i*.12,1,.1,.18,460+40*i) for i in range(7)]
warm(A(91),.7,.2);t=C(91,2);hollow(t,.2);sip(t+.3,.16);t=C(91,4);tick(t,4,.8,.2);[ping(t+.6,.18)]
creak(A(92)+.1,.6,.2);iron(A(92)+.4,.2);t=C(92,3);[paper(t+.05+i*.1,.16) for i in range(9)];count(t,1.0,.12);big(t+.9,.3,(523.3,659.3,784,1046.5))
[put(chirp(500+90*i,900+90*i,.2,6),A(93)+.1+i*.22,.12) for i in range(4)];drips(A(93)+.2,4,.8,.16);t=C(93,3);[ping(t+.3+i*.1,.12,-.7+.1*i) for i in range(6)];triad(t+1.0,.2)
fanf(A(94),.22);bo(W(94,2),420,.18);t=C(94,3);count(t,1.0,.2);[pops(t+i*.07,1,.05,.14,420+30*(i%8)) for i in range(14)];ping(t+1.05,.26)
hollow(A(95),.22);t=C(95,3);pops(t+.1,2,.2,.22,430);low(t+.4,.7,.18)
sting(A(96)+.02,.2);sad(A(96)+.2,.18);t=C(96,4);munch(t+.2,3,.24);sad(t+.6,.16)
count(A(97),1.3,.22);rise(A(97),1.2,.22);ping(A(97)+1.3,.24);t=C(97,4);strokes(t,8,1.2,.22);[ping(t+.4+i*.3,.12) for i in range(3)]
count(A(98),.9,.2);[pops(A(98)+.1+i*.06,1,.05,.14,560+20*(i%6)) for i in range(12)];t=C(98,3);snap(t+.15,.34);stamp(t+.2,.34)
radar(A(99),.8,.16);ping(W(99,1),.2);t=C(99,3);swish(t+.1,.28);put(thump(100,60,.24,10),t+.6,.34)
# ===== scene 8: the twins
drum(A(100),4,.12,.24);t=C(100,4);fanf(t,.22);[bo(t+.1+i*.16,440+70*i,.18,.2) for i in range(2)];cheer(t+.3,.8,.16)
rise(A(101),.8,.28);t=C(101,2);[pops(t+.02+i*.04,1,.04,.16,380+30*(i%9)) for i in range(18)];t=C(101,4);bo(t,600,.22);ping(t+.4,.16)
bo(A(102),760,.2);cheer(A(102)+.2,.6,.12);t=C(102,4);twist(t,1.0,.24);feet(t,8,.1,.14)
stamp(W(103,2)-.05,.3);stamp(W(103,5)-.05,.3)
whoosh(A(104),.26,.6);whoosh(A(104)+.4,.22,.6);t=C(104,3);twist(t,1.1,.24);[ping(t+.2+i*.25,.1) for i in range(4)]
drum(A(105),2,.2,.2);t=C(105,3);hollow(t,.22);tick(t+.2,3,.7,.18)
zap(A(106),4,.24);sad(A(106)+.5,.18);creak(A(106)+.1,.4,.14)
stamp(A(107)+.04,.34);t=C(107,2);lampon(t,.28);sting(W(107,5)-.05,.26);bo(t+.3,360,.18)
bo(A(108),520,.2);t=C(108,2);warm(t,.8,.18);cheer(t+.2,.6,.12);ping(t+.6,.16)
[put(clack(1.7),A(109)+i*.06,.14) for i in range(9)];heart(A(109),2,.36,.24);t=C(109,2);sway(t,1.1,.2);low(t+.2,.9,.16);t=C(109,4);lampon(t,.26);sting(W(109,5)-.1,.22)
snap(A(110)+.05,.24);sad(A(110)+.3,.18);t=C(110,2);[swish(t+.1+i*.32,.2) for i in range(4)];triad(t+1.0,.18)
book(A(111)+.05,.28);bo(A(111)+.4,440,.12,.2);bo(A(111)+.6,520,.12,.2);t=C(111,3);[paper(t+.05+i*.12,.16) for i in range(8)];warm(t+.2,1.2,.22)
count(A(112),1.0,.18);rush(A(112),1.0,.2);t=C(112,3);[put(pop(700-22*i),t+.1+i*.06,.16,-.6+.05*i) for i in range(22)];big(t+1.4,.3,(523.3,659.3,784,1046.5))
boom(A(113)+.25,.34);iron(A(113)+.25,.24);feet(A(113)+.5,6,.09,.2);t=W(113,5)-.1;stamp(t,.36);fanf(t+.1,.28);cheer(t+.2,1.2,.28)
feet(A(114),9,.13,.16);bo(A(114)+.2,560,.16);t=C(114,3);whoosh(t+.05,.3,.6);bo(t+.6,300,.22)
# ===== scene 9: blood with the cough
dark(A(115),1.0,.22);t=C(115,3);[put(sweep(.18,[500,1400,400],.9,[0,1,0]),t+.2+i*.42,.3) for i in range(3)];drip(t+1.0,.2)
[door(A(116)+.1+i*.4,.2) for i in range(3)];feet(A(116),7,.17,.14);t=C(116,3);[bo(t+i*.13,360+40*i,.12,.2) for i in range(5)];hollow(t+.4,.16)
radar(A(117),.8,.16);t=C(117,3);ping(t+.2,.18);low(t+.1,.6,.14);t=C(117,5);tick(t,3,.7,.2);sting(t+.2,.14)
waves(A(118),1.2,.18);sip(A(118)+.3,.22);sip(A(118)+.8,.2);t=C(118,4);warm(t,.9,.18);[drip(t+.2+i*.25,.16) for i in range(4)]
sting(A(119)+.02,.22);t=C(119,3);dark(t,1.3,.26);waves(t+.2,1.2,.16);drips(t+.4,4,.9,.16)
squish(A(120)+.05,.28);bo(A(120)+.2,300,.22);t=C(120,2);waves(t,1.2,.24);put(chirp(500,900,.3,5),t+.4,.14);t=C(120,5);squish(t+.1,.24);bo(t+.3,260,.16)
sting(A(121)+.02,.2);bo(A(121),620,.18);t=C(121,2);stamp(t+.05,.2);squish(t+.2,.18);t=C(121,5);bed(t+.1,.24);warm(t+.1,1.0,.24)
fanf(A(122),.2);squish(W(122,1),.18);t=C(122,3);munch(t+.1,6,.26);squish(t+.5,.14)
bo(A(123),460,.2);[put(clack(2.0),A(123)+.4+i*.09,.14) for i in range(5)];t=C(123,3);bloom(t+.05,7,.9,.2);bo(t+.7,300,.18)
sniff(A(124)+.1,3,.22);t=C(124,3);warm(t,1.0,.26);waves(t,1.0,.12);t=C(124,5);squish(t,.18);rise(t,.8,.24)
squish(A(125)+.1,.24);snap(A(125)+.3,.18);t=C(125,2);squish(t+.1,.22);chime(t+.2,(587.3,740,880),.14);t=C(125,4);put(sweep(.2,[500,1700,400],1.0,[0,1,0]),t+.02,.36);whoosh(t+.1,.3,.5);bo(t+.6,560,.22)
fanf(A(126),.24);cheer(A(126)+.2,.9,.2);t=C(126,3);warm(t,1.0,.24)
waves(A(127),1.0,.14);bo(A(127)+.2,420,.16);t=C(127,4);swish(t+.1,.2);squish(t+.3,.14)
# ===== scene 10: for whoever has no doctor
feet(A(128),6,.16,.18);t=C(128,3);coins(t+.1,8,.16);low(t+.6,.7,.16)
[(ping(A(129)+.2+i*.28,.16),pour(A(129)+.15+i*.28,.2,.08)) for i in range(3)];snap(C(129,3),.24);t=C(129,4);strokes(t,9,1.2,.24);paper(t+1.0,.18)
hollow(A(130),.2);swing(A(130)+.2,1,.1);t=C(130,2);stamp(t+.1,.34);big(t+.2,.3,(392,493.9,587.3,784))
feet(A(131),5,.16,.16);t=C(131,2);[pops(t+.05+i*.06,1,.05,.14,400+20*(i%12)) for i in range(20)];warm(t,1.1,.2)
hollow(A(132),.16);[pops(A(132)+.4+i*.09,1,.05,.2,520+40*i) for i in range(8)];t=C(132,5);[bo(t+.1+i*.4,360-60*i,.18,.3) for i in range(2)];sad(t+.7,.12);t=C(132,8);fanf(t-.1,.24)
crowd(A(133),.8,.14);bo(A(133)+.1,720,.2);t=C(133,4);feet(t,6,.11,.2);[pops(t+.4+i*.12,1,.1,.18,440+50*i) for i in range(5)];munch(t+1.0,2,.18)
# ===== scene 11: the case is closed
[put(clack(1.9),A(134)+.2+i*.24,.24) for i in range(3)];strokes(A(134)+.4,4,.6,.12);t=C(134,3);sad(t,.2);swing(t+.3,1,.12)
chime(A(135),(587.3,740,880,1174.7),.18);hush(A(135)+.3,.9,.14);t=C(135,4);[pops(t+.1+i*.1,1,.1,.2,440+60*i) for i in range(4)];lampon(t+.5,.24)
low(A(136),.5,.16);ping(A(136)+.5,.2);rise(A(136)+.1,.6,.18);t=C(136,3);creak(t+.1,.5,.18);iron(t+.3,.16);t=C(136,5);strokes(t,7,.8,.24)
cheer(A(137),1.0,.24);[snap(A(137)+.15+i*.23,.2) for i in range(4)];t=C(137,3);feet(t,5,.12,.16);t2=t+(G(138)-t)*.62;snap(t2,.36);ping(t2+.1,.2)
run(A(138),.9,.28,.13);stamp(A(138)+.05,.24);t=C(138,2);coins(t+.05,14,.2);rise(t,1.0,.18)
sniff(A(139),2,.2);sad(A(139)+.5,.16);t=C(139,4);count(t,1.0,.18);creak(t+.3,.7,.2);iron(t+1.0,.18)
paper(A(140),.22);t2=A(140)-.1+(C(140,2)-A(140)+.1)*.5+.18;stamp(t2,.5);big(t2+.03,.3,(392,493.9,587.3,784));t=C(140,2);windfx(t,1.0,.18);swing(t+.2,2,.14);t=C(140,6);twist(t,.6,.16);hollow(t+.3,.22)
[(boom(C(141,2+i)+.02,.2),ping(C(141,2+i)+.1,.16)) for i in range(3)];t=C(141,5);fanf(t,.28);big(t+.3,.34,(523.3,659.3,784,1046.5))
bo(A(142),600,.2);tick(A(142)+.4,3,.7,.16);t=C(142,4);bz2(t,6,1.2,.1);[put(sweep(.12,[2600,700],.6,[1,.4,0]),t+.3+i*.4,.22) for i in range(3)]
fanf(A(143),.18);t=C(143,2);[put(thump(140,90,.1,18),t+.1+i*.3,.24) for i in range(4)];hollow(t+.3,.18)
swish(A(144),.22);strokes(A(144)+.3,9,1.2,.22);ping(B(144)-.2,.2)
dark(A(145),.9,.18);[put(pad([110,111.5,220],.5,.1,.2),A(145)+i*.45,.18) for i in range(3)];t=C(145,3);honey(t+.1,.2);drips(t+.3,6,1.2,.22);low(t+.5,1.0,.18)
put(boing(.5,560),A(146)+.03,.26);sting(A(146)+.05,.2);t=C(146,2);tape(t+.05,.7,.24);boom(t+.5,.26)
fire(A(147),.8,.24);snap(C(147,1),.3);t=C(147,3);[hollow(t+.05+i*.4,.14,2*i) for i in range(2)];warm(t+.3,1.0,.2)
windfx(A(148),1.2,.2);fanf(A(148),.2);big(B(148)-.4,.36,(392,493.9,587.3,784))
snore(A(149)+.1,1,.22);t=C(149,2);door(t+.05,.24);ping(t+.2,.12);bed(t+.5,.2);door(t+(END-t)*.86,.34)

# ===== music
SC=[(0, 'Investigations', 0, 2), (1, 'Hyperfun', 0, -1), (2, 'Fluffing_a_Duck', 0, 0), (3, 'Sneaky_Snitch', 0, 1), (4, 'The_Builder', 0, 1), (5, 'Spy_Glass', 0, 2), (6, 'Quirky_Dog', 0, 0), (7, 'Scheming_Weasel_faster', 0, -1), (8, 'Dreamy_Flashback', 0, 1), (9, 'Sneaky_Adventure', 0, 1), (10, 'Mischief_Maker', 0, 1), (11, 'Heroic_Age', 0, 1), (12, 'Carefree', 0, 0), (13, 'Monkeys_Spinning_Monkeys', 0, 0), (14, 'Wallpaper', 0, 1), (15, 'Pixel_Peeker_Polka_-_faster', 0, -1), (16, 'Secret_of_Tiki_Island', 0, 1), (17, 'Run_Amok', 0, -1), (18, 'Gaslamp_Funworks', 0, 1), (19, 'Dreamy_Flashback', 16, 1), (20, 'Merry_Go', 0, 0), (21, 'Sneaky_Adventure', 16, 1), (22, 'Comic_Hero', 0, -1), (23, 'Scheming_Weasel_faster', 16, -1), (24, 'Hyperfun', 16, -1), (25, 'Mischief_Maker', 16, 1), (26, 'Spy_Glass', 16, 2), (27, 'Magic_Escape_Room', 0, 1), (28, 'Fluffing_a_Duck', 16, 0), (29, 'Heroic_Age', 16, 1), (30, 'Quirky_Dog', 16, 0), (31, 'Enchanted_Valley', 0, 2), (32, 'The_Builder', 16, 1), (33, 'Wholesome', 0, 1), (34, 'Carefree', 16, 0), (35, 'Dreamy_Flashback', 32, 1), (36, 'Sneaky_Snitch', 16, 1), (37, 'Gaslamp_Funworks', 16, 1), (38, 'Monkeys_Spinning_Monkeys', 16, 0), (39, 'Spy_Glass', 32, 2), (40, 'Sneaky_Adventure', 32, 1), (41, 'Floating_Cities', 0, 2), (42, 'Wholesome', 16, 1), (43, 'Run_Amok', 16, -1), (44, 'Magic_Escape_Room', 16, 1), (45, 'Mischief_Maker', 32, 1), (46, 'Secret_of_Tiki_Island', 16, 1), (47, 'Heroic_Age', 32, 1), (48, 'Fluffing_a_Duck', 32, 0), (49, 'Investigations', 16, 2), (50, 'Quirky_Dog', 32, 0), (51, 'Lightless_Dawn', 0, 3), (52, 'Wallpaper', 16, 1), (53, 'Gaslamp_Funworks', 32, 1), (54, 'Comic_Hero', 16, -1), (55, 'Bittersweet', 0, 2), (56, 'Carefree', 32, 0), (57, 'Monkeys_Spinning_Monkeys', 32, 0), (58, 'Spy_Glass', 48, 2), (59, 'Frost_Waltz', 0, 1), (60, 'Run_Amok', 32, -1), (61, 'Heroic_Age', 48, 1), (62, 'Hyperfun', 32, -1), (63, 'Fanfare_for_Space', 0, 1), (64, 'Mischief_Maker', 48, 1), (65, 'Sneaky_Adventure', 48, 1), (66, 'The_Builder', 32, 1), (67, 'Pixel_Peeker_Polka_-_faster', 16, -1), (68, 'Sneaky_Snitch', 32, 1), (69, 'Dream_Catcher', 0, 2), (70, 'Heroic_Age', 24, 1), (71, 'Monkeys_Spinning_Monkeys', 48, 0), (72, 'Dreamy_Flashback', 48, 1), (73, 'Investigations', 32, 2), (74, 'Bittersweet', 16, 2), (75, 'Wallpaper', 32, 1), (76, 'Scheming_Weasel_faster', 32, -1), (77, 'Midnight_Tale', 0, 2), (78, 'Comic_Hero', 24, -1), (79, 'Lightless_Dawn', 16, 3), (80, 'Enchanted_Valley', 16, 2), (81, 'Frost_Waltz', 16, 1), (82, 'Wholesome', 32, 1), (83, 'Spy_Glass', 24, 2), (84, 'Quirky_Dog', 48, 0), (85, 'The_Builder', 48, 1), (86, 'Fluffing_a_Duck', 48, 0), (87, 'Wholesome', 48, 1), (88, 'Sneaky_Snitch', 48, 1), (89, 'Hyperfun', 48, -1), (90, 'Merry_Go', 16, 0), (91, 'Dream_Catcher', 16, 2), (92, 'Carefree', 48, 0), (93, 'Pixel_Peeker_Polka_-_faster', 32, -1), (94, 'Wallpaper', 48, 1), (95, 'Mischief_Maker', 24, 1), (96, 'Secret_of_Tiki_Island', 32, 1), (97, 'The_Builder', 24, 1), (98, 'Spy_Glass', 8, 2), (99, 'Heroic_Age', 8, 1), (100, 'Magic_Escape_Room', 32, 1), (101, 'Gaslamp_Funworks', 48, 1), (102, 'Hyperfun', 24, -1), (103, 'Pixel_Peeker_Polka_-_faster', 48, -1), (104, 'Run_Amok', 48, -1), (105, 'Sneaky_Adventure', 24, 1), (106, 'Monkeys_Spinning_Monkeys', 24, 0), (107, 'Heroic_Age', 0, 1), (108, 'Comic_Hero', 8, -1), (109, 'Dreamy_Flashback', 24, 1), (110, 'Quirky_Dog', 24, 0), (111, 'Fanfare_for_Space', 16, 1), (112, 'Floating_Cities', 16, 2), (113, 'Hidden_Agenda', 0, 2), (114, 'Wholesome', 24, 1), (115, 'Dreamy_Flashback', 8, 1), (116, 'Investigations', 48, 2), (117, 'Spy_Glass', 0, 2), (118, 'Carefree', 24, 0), (119, 'Scheming_Weasel_faster', 48, -1), (120, 'Bittersweet', 32, 2), (121, 'Secret_of_Tiki_Island', 48, 1), (122, 'Wholesome', 8, 1), (123, 'Fluffing_a_Duck', 24, 0), (124, 'Sneaky_Snitch', 24, 1), (125, 'Enchanted_Valley', 32, 2), (126, 'Fanfare_for_Space', 32, 1), (127, 'Monkeys_Spinning_Monkeys', 8, 0), (128, 'Hyperfun', 8, -1), (129, 'Gaslamp_Funworks', 24, 1), (130, 'Heroic_Age', 16, 1), (131, 'Wholesome', 0, 1), (132, 'Quirky_Dog', 8, 0), (133, 'Pixel_Peeker_Polka_-_faster', 24, -1), (134, 'Scheming_Weasel_faster', 24, -1), (135, 'Dream_Catcher', 32, 2), (136, 'Comic_Hero', 32, -1), (137, 'Wallpaper', 24, 1), (138, 'Monkeys_Spinning_Monkeys', 0, 0), (139, 'Run_Amok', 24, -1), (140, 'Fairytale_Waltz', 0, 1), (141, 'Fanfare_for_Space', 48, 1), (142, 'Fluffing_a_Duck', 8, 0), (143, 'Sneaky_Snitch', 8, 1), (144, 'Carefree', 8, 0), (145, 'Dreamy_Flashback', 0, 1), (146, 'Mischief_Maker', 8, 1), (147, 'Investigations', 24, 2), (148, 'Heroic_Age', 32, 1), (149, 'Sneaky_Snitch', 0, 1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
