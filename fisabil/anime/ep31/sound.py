# case 31 (Percy Spencer, who melted the sweet?): effects on every move + music scene by scene.   python ep31/sound.py TL.json VOICEDIR   (run inside ep31/)
# The voice of this case: the hum of the tube, a wobbling whistle for the wave, popping corn, the little bell of the oven.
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
def mw(t,d=1.0,g=.12): put(pad([120,120.7,240,361],d,.12,.2),t,g);put(pad([60,60.4],d,.12,.2),t,g*.7)
def corns(t,n=8,d=1.0,g=.24):
    for i in range(n): x=(i*.618+.13*(i%3))%1;pops(t+d*x,1,.05,g*(.7+.3*((i*7)%4)/4),420+50*((i*5)%7))
def wv(t,d=.9,g=.18,k=0): put(sweep(d,[360*2**(k/12),620*2**(k/12),420*2**(k/12),700*2**(k/12),480*2**(k/12)],.35,[0,1,0]),t,g);put(chirp(430*2**(k/12),560*2**(k/12),d*.8,9),t+.03,g*.45)
def sizz(t,d=.8,g=.14): put(sweep(d,[3200,2600,3400],1.0,[0,1,0]),t,g);drips(t+.1,4,d*.8,g*.8)
def icy(t,g=.16): [put(bell((1318,1568,1760)[i%3],.4,9),t+i*.09,g,-.2+.2*i) for i in range(3)]
def ding(t,g=.26): put(bell(1175,.9,4),t,g);put(bell(1760,.7,5),t+.02,g*.5)

# ===== scene 1: something melts in a pocket
hum(A(0),1.2,.14);mw(A(0)+.1,1.3,.08);t=C(0,5);drips(t,3,.8,.18);twang(t,.14)
stamp(C(1,1),.18);snap(C(1,2)+.3,.24);t=C(1,3);snap(t+.25,.2);sting(t+.05,.12)
squish(A(2)+.05,.24);sizz(A(2)+.2,.9,.12);t=C(2,3);bo(t,560,.2);drips(t+.1,4,.8,.2)
bo(A(3),380,.2);t=C(3,2);drips(t,4,.7,.2);munch(t+.3,2,.2)
sting(A(4)+.02,.18);t=C(4,2);feet(t,3,.12,.14);squish(t+.2,.2)
radar(A(5),1.0,.14);t=C(5,4);hush(t,.6,.18);hollow(t+.2,.16)
wv(A(6),1.1,.2);t=C(6,3);wv(t,.9,.18,4);whisper(t+.1,.8,.12)
bo(A(7),640,.2);t=C(7,2);windfx(t,.9,.2);wv(t+.2,.7,.12,3)
squish(A(8)+.1,.2);t=C(8,3);windfx(t,.8,.16);icy(t+.2,.14)
suspect(A(9));t=C(9,3);ping(t+.1,.16);t=C(9,5);mw(t,.8,.12);ding(t+.7,.2)
sting(A(10)+.02,.16);t=C(10,3);door(t,.24);icy(t+.2,.14)
fanf(A(11),.2);big(B(11)-.4,.36,(392,493.9,587.3,784))
# ===== scene 2: the scene of the crime
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));waves(A(12)-.5,1.4,.18);t=C(12,4);paper(t,.2);stamp(t+.2,.2)
tape(A(13)+.1,.7,.2);t=C(13,3);radar(t,.8,.14);ping(t+.4,.16)
sniff(A(14),3,.24);t=C(14,2);swish(t,.2);bo(t+.1,520,.2);squish(t+.3,.16)
bo(A(15),700,.22);t=C(15,2);sad(t,.2)
radar(A(16),.7,.14);t=C(16,2);twist(t,.6,.14);ping(t+.4,.18)
coins(A(17)+.1,5,.18);t=C(17,2);[ping(t+i*.12,.1,-.3+.15*i) for i in range(5)];t=C(17,4);heart(t,2,.5,.26)
pen(A(18),6,.7,.2);t=C(18,3);squish(t+.1,.22);warm(t,.8,.16)
hollow(A(19),.18);t=C(19,4);fire(t,.9,.18);rise(t,.8,.18)
bo(A(20),480,.2);t=C(20,2);swish(t,.2);bo(t+.2,620,.18)
warm(A(21),.9,.18);t=C(21,2);feet(t,8,.08,.16);munch(t+.4,3,.18)
fanf(A(22),.18);t=C(22,2);tick(t,3,.6,.18);feet(t+.2,6,.08,.14)
stamp(C(23,0)+.1,.18);t=C(23,2);lampon(t,.24);warm(t,.7,.18);t=C(23,4);swish(t,.26);off(t+.35,.2)
bo(A(24),240,.2);t=C(24,3);door(t,.22);hush(t+.1,.5,.14)
sting(A(25)+.02,.2);t=C(25,3);mw(t,1.1,.14);radar(t+.2,.9,.12)
# ===== scene 3: the engineer who asked why
ping(A(26),.18);t=C(26,3);dial(t,5,.09,.16);mw(t,.9,.1)
wv(A(27),1.0,.2);t=C(27,4);radar(t,1.3,.16);[ping(t+.4+i*.5,.12) for i in range(2)]
bo(A(28),540,.2);t=C(28,2);splash(t+.1,.2);bo(t+.3,700,.16)
hollow(A(29),.16);t=C(29,2);[book(t+i*.22,.16) for i in range(3)]
door(A(30)+.1,.18);t=C(30,3);[crank(t+i*.5,4,.09,.14) for i in range(3)];t=C(30,6);[ping(t+i*.09,.1) for i in range(12)]
splash(A(31),.22);bell1(A(31)+.3,.18);t=C(31,3);waves(t,1.1,.18);paper(t+.7,.18)
fanf(A(32),.18);t=C(32,4);[book(t+.05+i*.24,.2) for i in range(4)]
book(A(33),.18);t=C(33,5);snore(t,1,.18)
crank(A(34),7,.09,.2);t=C(34,3);coins(t,6,.16);iron(t+.3,.14)
bo(A(35),600,.22);swish(A(35)+.2,.2);t=C(35,3);munch(t,2,.18);squish(t+.3,.14)
ping(A(36),.18);warm(A(36)+.4,.8,.18)
hush(A(37),.6,.14);yawn(A(37)+.3,.16);t=C(37,3);bo(t,260,.2)
stamp(A(38)+.05,.2);t=C(38,5);rise(t-.4,.5,.2);big(t+.3,.3,(392,523.3,659.3,784))
# ===== scene 4: the corn jumps
fanf(A(39),.2);t=C(39,2);coins(t+.1,6,.16)
bo(A(40),560,.2);t=C(40,2);run(t,.9,.2,.09);coins(t+.2,5,.12)
[put(clack(2.2),A(41)+.1+i*.06,.12) for i in range(8)];t=C(41,4);fire(t,.6,.16);stamp(t+.45,.22)
bo(A(42),220,.18);hush(A(42)+.2,.5,.12);t=C(42,3);fanf(t,.18);swish(t+.1,.18)
tick(A(43),3,.8,.2);mw(A(43),1.0,.12);t=C(43,2);bo(t+.2,300,.18);[put(clack(2),t+.3+i*.07,.12) for i in range(6)]
corns(A(44)+.05,8,.8,.24);t=C(44,2);corns(t,7,.7,.24);bo(t+.2,520,.14);t=C(44,4);munch(t+.1,3,.24)
corns(A(45),16,1.5,.26);t=C(45,5);twist(t,.6,.14);ping(t+.6,.18)
sad(A(46),.2);t=C(46,2);[put(clack(2.6),t+.2+i*.12,.12) for i in range(7)];munch(t+.6,2,.2)
sting(A(47)+.02,.16);t=C(47,3);radar(t,.7,.14);drip(t+.6,.26)
mw(A(48),1.0,.12);[drip(A(48)+.2+i*.2,.16) for i in range(4)];t=C(48,4);rise(t,.8,.26);[put(clack(2),t+.1+i*.06,.12) for i in range(9)];pops(t+(A(49)-t)*.62,1,.05,.4,380)
bo(A(49),560,.18);munch(A(49)+.2,3,.24);t=C(49,3);hollow(t,.18);drip(t+.4,.12)
pen(A(50),8,.8,.22);drip(W(50,4),.26);t=C(50,5);ping(t+.1,.2)
# ===== scene 5: the noble egg
card(A(51),.2);[put(bell((784,988,1175)[i],.5,7),A(51)+.1+i*.12,.14) for i in range(3)];t=C(51,3);iron(t+.1,.18,2);bo(t+.3,420,.16)
warm(A(52),.7,.18);t=C(52,2);taps(t,3,.5,.18)
crank(A(53),9,.07,.2);iron(A(53)+.9,.18);t=C(53,3);mw(t,.9,.16);radar(t+.3,.8,.12)
bo(A(54),300,.18);t=C(54,3);bo(t,360,.22);bo(t+.3,420,.18);t=C(54,5);creak(t,.7,.18);dark(t+.2,.7,.18)
sizz(A(55),1.0,.12);[put(boing(.2,300+40*i),A(55)+.3+i*.2,.12) for i in range(4)];t=C(55,3);rise(t,1.0,.28);waves(t,.9,.14)
swish(A(56),.22);boxs(A(56)+.4,.22);t=C(56,2);shiver(t,.8,.16);taps(t+.1,6,.7,.12)
boom(A(57)-.02,.3);squish(A(57)+.12,.3);t=C(57,2);bo(t,260,.18);drips(t+.2,4,.9,.2)
bo(A(58),620,.2);t=C(58,3);snap(t+.1,.2);munch(t+.4,2,.18)
sizz(A(59),1.2,.14);rise(A(59)+.2,.9,.2);t=C(59,5);iron(t+.1,.28);key(t+.2,4,.16)
taps(A(60)+.1,8,1.1,.24);hush(A(60)+.2,.8,.14);t=C(60,4);boom(t+.12,.3);fanf(t+.3,.2)
stamp(A(61)+.05,.26);t=C(61,4);sting(t,.2);stamp(t+.15,.22)
fanf(A(62),.2);t=C(62,3);wv(t,.8,.16);sizz(t+.2,.8,.14);corns(t+.3,5,.8,.14)
# ===== scene 6: the wave shows itself
suspect(A(63));t=C(63,2);radar(t,.9,.16);wv(t+.5,.6,.12,5)
lampon(A(64),.26);wv(A(64)+.1,.9,.2);t=C(64,3);wv(t,.9,.18,-3);sad(t+.4,.12)
swing(A(65)+.1,1,.12);triad(A(65)+.4,.2);wv(A(65)+.5,.8,.12,7);t=C(65,4);hush(t,.7,.16);wv(t+.2,.7,.1,3)
squish(A(66)+.1,.22);wv(A(66)+.2,.7,.12);t=C(66,3);windfx(t,.8,.18);icy(t+.3,.14)
whoosh(A(67)+.1,.2,.7);t=C(67,3);splash(t+.4,.28);wv(t+.5,.7,.16,5)
drip(A(68)+.1,.26);rise(A(68)+.3,.6,.16);t=C(68,2);[bo(t+.05+i*.43,480+80*(i%2),.16,.25) for i in range(4)];ticks(t,6,.21,.14)
ping(W(69,1),.2);ping(W(69,2),.2);t=C(69,3);twist(t,.9,.16);[put(clack(2.2),t+.2+i*.2,.1) for i in range(5)]
[swish(A(70)+.1+i*.48,.16) for i in range(3)];t=C(70,3);[bo(t+.05+i*.46,400+140*(i%2),.16,.25) for i in range(3)]
bo(A(71)+.05,520,.24);t=C(71,2);bo(t+.05,420,.24);t=C(71,4);[boxs(t+.1+i*.28,.24) for i in range(5)];[bo(t+.12+i*.28,500+50*i,.1,.15) for i in range(5)]
hollow(A(72),.18);t=C(72,2);wv(t,.8,.2,7)
count(A(73),1.5,.22);wv(A(73),1.2,.1,5);ding(A(73)+1.5,.18);t=C(73,4);tick(t,2,.9,.24);ding(t+.95,.24)
[put(bell(880+110*(i%3),.3,9),A(74)+i*.16,.1,-.5+.2*i) for i in range(6)];bo(A(74),300,.18);t=C(74,2);ticks(t,6,.2,.16);[bo(t+i*.4,460+70*i,.14,.25) for i in range(3)]
[boxs(A(75)+.1+i*.12,.12) for i in range(12)];t=C(75,4);warm(t,1.4,.28);rise(t,1.2,.24)
# ===== scene 7: the ice cube that never dances
ticks(A(76),6,.21,.16);icy(A(76)+.4,.16);t=C(76,4);stamp(t+.1,.2);fanf(t+.3,.22);icy(t+.4,.14)
yawn(A(77),.18);t=C(77,2);stretch(t,.9,.2);creak(t+.3,.6,.14);icy(t+.9,.12)
icy(A(78),.2);rise(A(78)+.2,.8,.14);t=C(78,5);wv(t,.9,.16);[icy(t+.2+i*.3,.08) for i in range(3)]
tick(A(79),4,1.0,.18);icy(A(79)+.2,.12);t=C(79,4);waves(t,1.2,.2);drips(t,7,1.2,.2)
fanf(A(80),.26);cheer(A(80)+.2,.8,.16);t=C(80,2);big(t,.28,(523.3,659.3,784,1046.5));cheer(t+.1,.9,.2)
drips(A(81),4,.9,.22);bo(A(81),500,.16);t=C(81,3);radar(t,.6,.14);drip(t+.5,.24)
drips(A(82),4,.7,.2);swish(A(82)+.3,.14);t=C(82,2);[iron(t+.1+i*.6,.18) for i in range(2)];stretch(t+.2,.7,.16)
crowd(A(83),1.1,.18);t=C(83,3);fire(t,.9,.18);rise(t,.8,.18)
stamp(A(84)+.2,.26);wv(A(84)+.3,.6,.14);t=C(84,3);wv(t,1.0,.2,2);shrink(t+.6,.6,.2);yawn(t+.9,.12)
wv(A(85),1.1,.2);[ping(A(85)+.2+i*.12,.08) for i in range(6)];t=C(85,3);[(boxs(t+.15+i*.26,.2),bo(t+.15+i*.26,320+60*i,.12,.2)) for i in range(6)]
sizz(A(86),.9,.18);bo(A(86)+.1,720,.22);t=C(86,3);icy(t+.1,.2);shiver(t+.2,.8,.16)
hollow(A(87),.16);lampon(A(87)+.3,.22);t=C(87,3);owl(t+.1,.16);tick(t,3,.8,.12)
wv(A(88),.8,.18);t=C(88,3);mw(t,(C(88,5)-t)*.55,.18);off(t+(C(88,5)-t)*.55,.26);ding(t+(C(88,5)-t)*.58,.2);t=C(88,5);pops(t+.1,1,.05,.26,620);hush(t+.12,.6,.18)
sad(A(89),.24);t=C(89,2);lampon(t+.1,.28);triad(t+.2,.18)
# ===== scene 8: the metal box
mw(A(90),.8,.12);sting(A(90)+.02,.16);t=C(90,2);[wv(t+.1+i*.22,.5,.12,2*i) for i in range(5)];whoosh(t,.18,.7)
wv(A(91),.9,.18,4);swish(A(91)+.4,.16);t=C(91,3);run(t,1.0,.2,.1);whoosh(t+.2,.22,.5);wv(t+.4,.7,.14,7)
fanf(A(92),.18);iron(A(92)+.5,.16);t=C(92,3);whoosh(t+(A(93)-t)*.3,.2,.4);door(t+(A(93)-t)*.55,.36);iron(t+(A(93)-t)*.56,.26)
icy(A(93),.14);wv(A(93)+.2,.7,.16);t=C(93,3);[iron(t+.12+i*.24,.18,2*(i%3)) for i in range(6)];wv(t,1.2,.12,5)
[iron(A(94)+.1+i*.22,.14,2*(i%3)) for i in range(7)];t=C(94,4);[(whoosh(t+.05+i*.4,.16,.35),warm(t+.1+i*.4,.3,.12)) for i in range(3)]
[ping(A(95)+.2+i*.15,.1) for i in range(3)];taps(A(95)+.4,3,.4,.18);t=C(95,4);wv(t,.8,.14);bo(t+.2,480,.16)
radar(A(96),.8,.16);t=C(96,3);[(boxs(t+.1+i*.9,.2),wv(t+.15+i*.9,.5,.16,-2)) for i in range(2)]
stretch(A(97)+.1,1.0,.2);[ping(A(97)+.2+i*.1,.08,-.6+.1*i) for i in range(12)];t=C(97,4);[(wv(t+i*.8,.5,.14),bo(t+.4+i*.8,300,.2)) for i in range(2)]
[put(sweep(.5,[1800,2600,1900],.4,[0,1,0]),A(98)+.1+i*.3,.12) for i in range(4)];chime(A(98)+.4,(1046.5,1318,1568),.14);t=C(98,5);mw(t,1.0,.12);triad(t+.3,.18)
swish(A(99)+.15,.28);wv(A(99)+.4,.6,.16,3);t=C(99,3);splash(t+.1,.2);[bo(t+.3+i*.2,500+60*i,.1,.2) for i in range(3)]
hollow(A(100),.16);warm(W(100,3),.9,.24);t=C(100,5);icy(t+.05,.22);windfx(t+.1,.6,.12)
mw(A(101),1.0,.14);creak(A(101)+.2,.7,.1);t=C(101,3);twist(t,1.0,.18);[ping(t+.15+i*.2,.12) for i in range(6)]
twist(A(102),.9,.2);bo(A(102)+.2,520,.16);t=C(102,3);[iron(t+.1+i*.14,.1,2*i) for i in range(4)];munch(t+.5,4,.22)
# ===== scene 9: the giant oven
run(A(103),.6,.22,.1);t=C(103,2);boom(A(103)+1.0,.3);boom(t+.1,.24);creak(t+.3,.8,.18);mw(t+.2,1.0,.14)
fanf(A(104),.2);iron(A(104)+.4,.14);t=C(104,6);paper(t,.24);paper(t+(A(105)-t)*.4,.24);stamp(t+(A(105)-t)*.4,.18)
stretch(A(105)+.1,.8,.18);ping(A(105)+.9,.16);t=C(105,3);creak(t,.8,.22);count(t+.1,1.4,.18);boom(t+.7,.22)
feet(A(106),3,.12,.16);bo(A(106)+.3,400,.16);t=C(106,3);door(t+.1,.24);creak(t+.2,.4,.16);t=C(106,5);lead(t,.2);boom(t+.15,.2)
coins(A(107),18,.2);t=C(107,3);bo(t,620,.22);iron(t+.1,.16);creak(t+.2,.4,.14)
pops(W(108,1),1,.05,.24,520);pops(W(108,2),1,.05,.24,640);t=C(108,5);hollow(t+.1,.18);tick(t+.2,2,.5,.12)
boom(A(109)+.25,.22);boom(A(109)+1.2,.2);creak(A(109)+.3,.5,.14);t=C(109,4);crowd(t,1.1,.16);feet(t,7,.13,.16);coins(t+.3,4,.1)
[bo(A(110)+.1+i*.28,300+90*i,.18,.25) for i in range(5)];t=C(110,5);[paper(t+i*.09,.12) for i in range(10)];stamp(C(110,8)-.15,.2);t=C(110,8);ding(t+.3,.26);warm(t,1.0,.22)
sting(A(111)+.02,.16);bo(A(111)+.1,700,.2);t=C(111,3);fanf(t,.16);sad(t+.5,.18)
bo(A(112),540,.18);heart(A(112)+.3,2,.5,.2);t=C(112,3);sizz(t,1.0,.14);ding(t+.7,.24)
feet(A(113),3,.13,.14);t=C(113,3);paper(t+.05,.24);ping(t+.4,.18)
coin(A(114)+.05,1,.1,.3);coin(W(114,1)+.02,1,.1,.3);t=C(114,2);feet(t,9,.16,.16);[coin(t+.2+i*.4,1,.1,.16) for i in range(4)]
sting(A(115)+.02,.2);coin(A(115)+.4,2,.12,.2);t=C(115,3);stamp(t+.05,.28);drum(t+.2,3,.14,.2)
warm(A(116),1.0,.24);t=C(116,4);rise(t,.5,.18);lampon(t+.5,.3);triad(t+.55,.24)
# ===== scene 10: chocolate measures light
fanf(A(117),.22);t=C(117,3);feet(t,4,.16,.16);bo(t+.3,560,.14)
creak(A(118)+.2,.6,.16);iron(A(118)+.6,.14);t=C(118,3);whoosh(t,.18,.4);stamp(t+.5,.2);snap(t+.55,.16)
[ping(A(119)+.15+i*.16,.18) for i in range(3)];mw(A(119)+.6,1.0,.16);t=C(119,4);sizz(t,.9,.14);squish(t+.4,.2)
radar(A(120),.6,.14);t=C(120,2);creak(t,.5,.12);mw(t,.7,.1);t=C(120,5);munch(t,4,.26)
drip(A(121)+.1,.18);drip(A(121)+.3,.18);stretch(A(121)+.3,.7,.18);t=C(121,3);[ping(t+.1+i*.14,.14) for i in range(6)];stamp(W(121,5),.2)
wv(A(122),.9,.18);ping(A(122)+.3,.16);ping(A(122)+.8,.16);t=C(122,3);sting(t,.16);wv(t+.2,.7,.16,5)
[put(clack(2.0),A(123)+.2+i*.16,.1) for i in range(6)];whoosh(A(123)+.6,.16,.6);t=C(123,6);boom(t-.3,.22);put(sweep(.9,[500,2600,3400],.5,[0,1,0]),t,.24);chime(t+.2,(1046.5,1318,1568,2093),.18)
sting(A(124)+.02,.16);[pops(A(124)+.1+i*.12,1,.05,.2,440+60*i) for i in range(5)];t=C(124,3);bell1(t,.2);strokes(t+.2,6,.8,.16)
[wv(A(125)+.05+i*.16,.5,.13,(0,12,-7,7,-3)[i]) for i in range(5)];t=C(125,3);whoosh(t+.1,.16,.6);wv(t+.2,.8,.14,9);phone(t+.9,3,.12)
phone(A(126),4,.16);t=C(126,2);sizz(t,.7,.14);iron(t+.2,.14);bo(t+.1,600,.18)
warm(A(127),.8,.2);wv(A(127),.7,.14);t=C(127,2);[iron(t+.1+i*.6,.2) for i in range(3)];put(chirp(900,1100,.2,8),t+.5,.12)
boom(A(128),.24);rise(A(128),1.0,.24);chime(A(128)+.4,(523.3,784,1046.5,1318),.16);t=C(128,5);whoosh(t,.2,.9);wv(t+.2,1.0,.14,-5)
boxs(A(129)+.05,.24);paper(A(129)+.2,.2);ping(W(129,3),.22);t=C(129,4);fanf(t,.18)
# ===== scene 11: the case is closed
stamp(A(130)+.05,.2);drum(A(130)+.3,4,.13,.18);t=C(130,3);sting(t,.2);drips(t+.3,3,.8,.18)
fire(A(131),.6,.2);stamp(A(131)+.45*(C(131,2)-A(131)),.22);t=C(131,2);warm(t,.6,.2);stamp(t+.42*(C(131,4)-t),.22);t=C(131,4);squish(t,.14);stamp(t+.47*(A(132)-t),.24)
rise(A(132),.8,.2);wv(A(132)+.3,.8,.2);t=C(132,4);whoosh(t,.2,.5);squish(t+.4,.22);t=C(132,6);[boxs(t+.05+i*.1,.14) for i in range(10)];warm(t,1.0,.24)
lampon(A(133),.24);triad(A(133)+.2,.18);t=C(133,6);cheer(t,1.1,.26);[put(clack(.9),t+.05+i*.09,.12,-.5+.1*i) for i in range(11)]
mw(A(134),.9,.12);warm(A(134)+.1,.7,.16);t=C(134,4);sad(t,.24)
low(A(135),.7,.18);feet(A(135)+.2,2,.2,.12);t=C(135,4);big(t,.34,(392,523.3,659.3,784));boom(t+.02,.2)
stamp(W(136,1)-.05,.34);big(W(136,1),.28,(392,523.3,659.3,784));t=C(136,2);iron(t+.2,.2);key(t+.4*(A(137)-t),4,.22);ding(t+.75*(A(137)-t),.24)
bo(A(137),560,.2);t=C(137,4);[iron(t+.05+i*.35,.12,3*i) for i in range(3)];stamp(t+.1,.14);munch(t+.7,2,.14)
fanf(A(138),.16);t=C(138,1);[pops(t+.1+i*.12*(A(139)-t),1,.05,.2,420+60*i) for i in range(5)];ping(W(138,5),.22)
[pops(A(139)+.1+i*.13,1,.05,.16,460+50*(i%5)) for i in range(9)];ping(B(139)-.2,.2)
dark(A(140),.9,.18);t=C(140,3);[pops(t+.05+i*.05,1,.05,.12,500+30*(i%8)) for i in range(12)];big(t,.22,(392,493.9,587.3,784));t=C(140,5);radar(t,.9,.16);hollow(t+.4,.2)
sting(A(141)+.02,.18);swish(A(141)+.2,.14);t=C(141,2);bo(t,680,.22);[drip(t+.1+i*.15,.14) for i in range(4)]
[bo(A(142)+.1+i*.55,440+90*(i%3),.22,.3) for i in range(4)];chime(A(142)+.2,(784,988,1175),.12);t=C(142,5);fanf(t,.2)
hum(A(143),1.0,.12);fanf(A(143),.2);big(B(143)-.4,.36,(392,493.9,587.3,784))
[ding(A(144)+.05+i*.32,.26) for i in range(3)];t=A(144)+(END-A(144))*.3;corns(t,8,.9,.2);door(A(144)+(END-A(144))*.8,.22)

# ===== music
SC=[(0, 'Investigations', 0, 2), (1, 'Sneaky_Snitch', 0, 1), (2, 'Run_Amok', 0, -1), (3, 'Fluffing_a_Duck', 0, 0), (4, 'Quirky_Dog', 0, 0), (5, 'Spy_Glass', 0, 2), (6, 'Dreamy_Flashback', 0, 1), (7, 'Monkeys_Spinning_Monkeys', 0, 0), (8, 'Investigations', 16, 2), (9, 'Mischief_Maker', 0, 1), (10, 'Pixel_Peeker_Polka_-_faster', 0, -1), (11, 'Heroic_Age', 0, 1), (12, 'Carefree', 0, 0), (13, 'Sneaky_Adventure', 0, 1), (14, 'Fluffing_a_Duck', 16, 0), (15, 'Scheming_Weasel_faster', 0, -1), (16, 'Wallpaper', 0, 1), (17, 'Quirky_Dog', 16, 0), (18, 'Spy_Glass', 16, 2), (19, 'Gaslamp_Funworks', 0, 1), (20, 'Monkeys_Spinning_Monkeys', 16, 0), (21, 'Wholesome', 0, 1), (22, 'Pixel_Peeker_Polka_-_faster', 16, -1), (23, 'Sneaky_Snitch', 16, 1), (24, 'Mischief_Maker', 16, 1), (25, 'Investigations', 32, 2), (26, 'Comic_Hero', 0, -1), (27, 'Floating_Cities', 0, 2), (28, 'Fluffing_a_Duck', 32, 0), (29, 'Wallpaper', 16, 1), (30, 'Bittersweet', 0, 2), (31, 'Enchanted_Valley', 0, 2), (32, 'Wholesome', 16, 1), (33, 'Frost_Waltz', 0, 1), (34, 'The_Builder', 0, 1), (35, 'Hyperfun', 0, -1), (36, 'Spy_Glass', 32, 2), (37, 'Scheming_Weasel_faster', 16, -1), (38, 'Heroic_Age', 16, 1), (39, 'Gaslamp_Funworks', 16, 1), (40, 'Run_Amok', 16, -1), (41, 'Magic_Escape_Room', 0, 1), (42, 'Quirky_Dog', 32, 0), (43, 'Secret_of_Tiki_Island', 0, 1), (44, 'Monkeys_Spinning_Monkeys', 32, 0), (45, 'Comic_Hero', 16, -1), (46, 'Mischief_Maker', 32, 1), (47, 'Investigations', 48, 2), (48, 'Dreamy_Flashback', 16, 1), (49, 'Pixel_Peeker_Polka_-_faster', 32, -1), (50, 'Sneaky_Snitch', 32, 1), (51, 'Frost_Waltz', 16, 1), (52, 'Carefree', 16, 0), (53, 'The_Builder', 16, 1), (54, 'Scheming_Weasel_faster', 32, -1), (55, 'Spy_Glass', 48, 2), (56, 'Fluffing_a_Duck', 48, 0), (57, 'Hyperfun', 16, -1), (58, 'Monkeys_Spinning_Monkeys', 48, 0), (59, 'Magic_Escape_Room', 16, 1), (60, 'Run_Amok', 32, -1), (61, 'Dream_Catcher', 0, 2), (62, 'Heroic_Age', 32, 1), (63, 'Sneaky_Adventure', 16, 1), (64, 'Mischief_Maker', 48, 1), (65, 'Dreamy_Flashback', 32, 1), (66, 'Investigations', 24, 2), (67, 'Gaslamp_Funworks', 32, 1), (68, 'Pixel_Peeker_Polka_-_faster', 48, -1), (69, 'Wallpaper', 32, 1), (70, 'Quirky_Dog', 48, 0), (71, 'Hyperfun', 32, -1), (72, 'Spy_Glass', 24, 2), (73, 'Comic_Hero', 24, -1), (74, 'Fluffing_a_Duck', 24, 0), (75, 'Enchanted_Valley', 16, 2), (76, 'Fanfare_for_Space', 0, 1), (77, 'Scheming_Weasel_faster', 48, -1), (78, 'Frost_Waltz', 32, 1), (79, 'Sneaky_Snitch', 48, 1), (80, 'Heroic_Age', 48, 1), (81, 'Mischief_Maker', 24, 1), (82, 'The_Builder', 32, 1), (83, 'Carefree', 32, 0), (84, 'Secret_of_Tiki_Island', 16, 1), (85, 'Investigations', 8, 2), (86, 'Monkeys_Spinning_Monkeys', 24, 0), (87, 'Dream_Catcher', 16, 2), (88, 'Spy_Glass', 8, 2), (89, 'Bittersweet', 16, 2), (90, 'Run_Amok', 48, -1), (91, 'Fluffing_a_Duck', 8, 0), (92, 'The_Builder', 48, 1), (93, 'Quirky_Dog', 24, 0), (94, 'Pixel_Peeker_Polka_-_faster', 24, -1), (95, 'Sneaky_Snitch', 24, 1), (96, 'Scheming_Weasel_faster', 24, -1), (97, 'Wallpaper', 48, 1), (98, 'Dreamy_Flashback', 48, 1), (99, 'Monkeys_Spinning_Monkeys', 8, 0), (100, 'Spy_Glass', 0, 2), (101, 'Fairytale_Waltz', 0, 1), (102, 'Hyperfun', 48, -1), (103, 'Fanfare_for_Space', 16, 1), (104, 'Comic_Hero', 8, -1), (105, 'Heroic_Age', 24, 1), (106, 'Mischief_Maker', 8, 1), (107, 'Scheming_Weasel_faster', 8, -1), (108, 'Sneaky_Adventure', 32, 1), (109, 'Gaslamp_Funworks', 48, 1), (110, 'Wholesome', 32, 1), (111, 'Bittersweet', 32, 2), (112, 'Carefree', 48, 0), (113, 'Investigations', 0, 2), (114, 'Quirky_Dog', 8, 0), (115, 'Run_Amok', 24, -1), (116, 'Enchanted_Valley', 32, 2), (117, 'Comic_Hero', 32, -1), (118, 'The_Builder', 24, 1), (119, 'Secret_of_Tiki_Island', 32, 1), (120, 'Fluffing_a_Duck', 0, 0), (121, 'Wallpaper', 24, 1), (122, 'Sneaky_Snitch', 8, 1), (123, 'Fanfare_for_Space', 32, 1), (124, 'Monkeys_Spinning_Monkeys', 0, 0), (125, 'Gaslamp_Funworks', 24, 1), (126, 'Hyperfun', 24, -1), (127, 'Carefree', 24, 0), (128, 'Floating_Cities', 16, 2), (129, 'Spy_Glass', 16, 2), (130, 'Hidden_Agenda', 0, 2), (131, 'Sneaky_Snitch', 0, 1), (132, 'Dreamy_Flashback', 24, 1), (133, 'Gaslamp_Funworks', 8, 1), (134, 'Bittersweet', 48, 2), (135, 'Wallpaper', 8, 1), (136, 'Heroic_Age', 8, 1), (137, 'Pixel_Peeker_Polka_-_faster', 8, -1), (138, 'Carefree', 8, 0), (139, 'Wholesome', 48, 1), (140, 'Magic_Escape_Room', 32, 1), (141, 'Mischief_Maker', 0, 1), (142, 'Spy_Glass', 32, 2), (143, 'Fanfare_for_Space', 48, 1), (144, 'Hyperfun', 8, -1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
