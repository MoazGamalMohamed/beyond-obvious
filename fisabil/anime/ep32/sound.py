# case 32 (Barbara McClintock, who sprinkled the corn?): effects on every move + music scene by scene.   python ep32/sound.py TL.json VOICEDIR   (run inside ep32/)
# The voice of this case: the springs of the jumper, the small whistle of the coach, wet brush strokes, bubbling cells.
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

def hop(t,k=0,g=.24): bo(t,(420+70*k),g,.32);put(clack(1.2),t+.02,g*.4)
def boing2(t,n=2,st=.4,g=.22): [hop(t+i*st,i%3,g) for i in range(n)]
def whi(t,g=.13): [put(chirp(1500,1580,.12,26),t+i*.13,g) for i in range(3)];put(chirp(1560,1420,.34,20),t+.4,g)
def brus(t,n=3,st=.24,g=.2): [put(sweep(st*.9,[700,1500,800] if i%2 else [900,600,1300],.7,[.2,1,.2]),t+i*st,g,(-1)**i*.3) for i in range(n)]
def bub(t,n=4,st=.16,g=.18): [put(chirp(260+60*(i%4),420+80*(i%3),.1,14),t+i*st,g,-.4+.25*i) for i in range(n)]
def split(t,g=.22): stretch(t,.5,g);squish(t+.42,g)
def leaf(t,d=.8,g=.16): windfx(t,d,g);paper(t+.1,g*.8)
# ===== scene 1: who sprinkled the corn?
swish(A(0)+.05,.2);t=C(0,4);sting(t,.16);pops(t+.1,7,.07,.16)
bo(A(1),620,.2);t=C(1,5);swish(t,.18);ding(t+.3,.16)
bo(A(2),520,.18);t=C(2,3);fanf(t,.16);ping(t+.4,.14)
splash(A(3),.22);drips(A(3)+.3,3,.6,.18);t=C(3,4);brus(t,3,.22,.18)
squish(A(4),.18);t=C(4,2);bo(t,300,.2);sad(t+.2,.16)
pops(A(5)+.1,8,.08,.18);t=C(5,5);stamp(t+.1,.18);stamp(t+.5,.14)
hop(A(6),0);t=C(6,3);hop(t,2);whoosh(t+.1,.16,.4)
bo(A(7),700,.18);t=C(7,3);bub(t,5,.15,.2);squish(t+.5,.14)
radar(A(8),.8,.14);t=C(8,5);hollow(t+.05,.18)
door(A(9)+.1,.24);t=C(9,5);warm(t,.8,.2);hop(C(9,8),2,.26)
swish(A(10),.18);t=C(10,4);munch(t+.05,3,.2);bo(t,560,.16)
fanf(A(11),.2);big(B(11)-.4,.36,(392,493.9,587.3,784))
# ===== scene 2: the field by the sea
waves(A(12),1.6,.2);leaf(A(12)+.4,1.0,.16);t=C(12,4);triad(t+.2,.18)
leaf(A(13),.8,.2);t=C(13,5);bo(t,600,.2);munch(t+.2,2,.16)
swish(A(14),.16);t=C(14,4);warm(t,.8,.22);leaf(t,.6,.12)
fanf(A(15),.14);t=C(15,4);hush(t,.6,.14);qb=t
[digs(A(16)+.1,2,.4,.2)];t=C(16,2);pops(t+.1,3,.16,.18);t=C(16,4);hollow(t+.1,.14)
munch(A(17)+.1,4,.22);t=C(17,3);bo(t,540,.2)
leaf(A(18),.7,.18);t=C(18,4);card(t+.1,.24);card(t+.4,.18)
paper(A(19)+.1,.26);t=C(19,2);paper(t+.1,.24);bo(t+.3,340,.16)
strokes(A(20)+.1,4,.7,.18);t=C(20,3);[put(bell((784,988,1175)[i],.5,7),t+.1+i*.14,.14) for i in range(3)]
hollow(A(21),.16);ping(C(21,3),.16)
warm(A(22),.6,.18);t=C(22,2);pops(t+.1,6,.08,.2);t=C(22,8);sad(t,.16)
fanf(A(23),.18);t=C(23,2);stamp(t+.1,.18);stamp(t+.35,.16);stamp(t+.6,.18)
munch(A(24),3,.18);t=C(24,2);rainfx(t,.8,.18);t=C(24,4);warm(t,.8,.24)
bo(A(25),660,.2);t=C(25,3);swish(t,.16)
# ===== scene 3: three suspects
radar(A(26),.8,.16);t=C(26,2);swish(t,.16);[put(clack(1.6),t+.2+i*.2,.14) for i in range(3)]
swish(A(27),.16);t=C(27,3);stretch(t,.5,.16);squish(t+.4,.18)
stamp(A(28)+.1,.2);t=C(28,3);warm(t,.7,.2);ping(t+.2,.14)
rainfx(A(29),1.0,.2);t=C(29,4);pops(t,4,.09,.18);t=C(29,6);bo(t,300,.16)
warm(A(30),1.0,.24);t=C(30,2);ding(t,.16);t=C(30,6);pops(t,4,.12,.16)
fanf(A(31),.16);t=C(31,2);[ping(t+.1+i*.3,.13) for i in range(3)]
low(A(32),.7,.2);t=C(32,4);sting(t,.18);hollow(t+.2,.14)
warm(A(33),.6,.18);t=C(33,3);radar(t,.8,.14)
boom(A(34),.22);t=C(34,2);pops(t,5,.09,.18);t=C(34,5);ding(t,.18)
[put(clack(1.9),A(35)+.1+i*.07,.14,-.4+.1*i) for i in range(9)];sizz(A(35)+.2,.7,.12);t=C(35,4);bo(t,480,.2)
book(A(36)+.1,.2);t=C(36,4);paper(t,.2);triad(t+.3,.16)
# ===== scene 4: the ten threads
swish(A(37),.14);ping(C(37,2),.14)
servo(A(38),.4,.14);t=C(38,1);ticks(t,6,.16,.18);t=C(38,4);owl(t+.1,.14)
sad(A(39),.2);t=C(39,5);fanf(t,.2);cheer(t+.1,.8,.16)
munch(A(40)+.1,3,.2);t=C(40,5);[board(t+.05+i*.1,.12) for i in range(8)]
bub(A(41)+.1,5,.16,.2);radar(A(41)+.3,.7,.12)
rise(A(42),.8,.22);squish(A(42)+.3,.16);t=C(42,3);[put(bell(523.3*2**(i/12*1.5),.5,7),t+.05+i*.1,.14,-.5+.1*i) for i in range(10)]
bo(A(43),300,.2);[ping(A(43)+.2+i*.3,.1) for i in range(3)];t=C(43,3);[card(t+.05+i*.14,.13) for i in range(10)]
rise(A(44)+.2,.7,.2);board(A(44)+.8,.24);t=C(44,3);book(t+.1,.28);paper(t+.6,.2)
[ping(A(45)+.05+i*.18,.1) for i in range(5)];t=C(45,4);triad(t,.2);warm(t,.8,.18)
bo(A(46),640,.22);t=C(46,1);squish(t+.1,.2);munch(t+.4,2,.18)
brus(A(47),2,.24,.2);t=C(47,2);stretch(t,.6,.2);t=C(47,4);leaf(t,.7,.2)
drum(A(48),3,.17,.2);t=C(48,4);beads(t,6,.12,.2)
beads(A(49),5,.12,.18);t=C(49,2);sting(t,.16);bo(t+.3,240,.18)
stamp(A(50)+.05,.2);crowd(A(50)+.2,1.0,.12);t=C(50,5);[(put(clack(1.4),t+.05+i*.09,.2,-.5+.15*i)) for i in range(7)]
low(A(51),.6,.18);t=C(51,2);creak(t+.1,.6,.18);iron(t+.6,.16);bo(t+.3,280,.14)
# ===== scene 5: the painter in the cell
rise(A(52),1.0,.24);warp(A(52)+.2,.8,.14);t=C(52,5);bub(t,6,.12,.2);bo(t+.2,680,.18)
bo(A(53),420,.2);t=C(53,1);squish(t+.1,.24);creak(t+.3,.7,.18);[squish(t+.7+i*.25,.14) for i in range(2)]
door(A(54)+.05,.24);bo(A(54)+.2,360,.2);t=C(54,2);triad(t,.18);t=C(54,5);lampon(t,.2);ping(t+.3,.14)
swish(A(55),.2);bo(A(55)+.1,420,.16);t=C(55,2);[brus(t+.05+i*.36,2,.17,.2) for i in range(3)]
low(A(56),.6,.2);t=C(56,4);creak(t,.5,.18);sad(t+.3,.2)
stamp(A(57)+.05,.18);snore(A(57)+.3,1,.12);t=C(57,5);bo(t,330,.22);ding(t+.4,.14)
bo(A(58),560,.22);t=C(58,1);squish(t,.18);yawn(t+.2,.16);t=C(58,3);[creak(t+.05+i*.3,.25,.16) for i in range(3)]
swish(A(59),.16);t=C(59,3);leaf(t,.8,.18);hop(t+.1,1,.24);hop(t+.7,2,.2)
creak(A(60)+.1,.6,.2);paper(A(60)+.3,.2);t=C(60,3);brus(t,3,.2,.14);sad(t+.3,.16)
snap(A(61)+.1,.24);creak(A(61)+.2,.4,.16);t=C(61,2);bub(t,3,.16,.16);hollow(t,.12);t=C(61,5);warm(t,.8,.2)
sad(A(62),.18);t=C(62,2);[hop(t+.1+i*(A(63)-t)/3.3,i,.22) for i in range(3)]
squish(A(63)+.1,.2);munch(A(63)+.4,3,.2);creak(A(63)+.2,.5,.12)
hollow(A(64),.16);pops(A(64)+.3,8,.1,.16);t=C(64,3);snore(t,1,.18)
whi(A(65)+.05,.14);bo(A(65)+.5,640,.16);t=C(65,2);hop(t,2,.3);t=C(65,3);boing2(t,3,.42,.2);door(t+1.0,.16)
snap(A(66)+.1,.22);ding(A(66)+.4,.24);t=C(66,2);swish(t,.2);bo(t+.1,460,.16);t=C(66,4);brus(t,5,.2,.22);warm(t,.8,.18)
rise(A(67),.8,.22);chime(A(67)+.7,(523.3,784,1046.5),.14);t=C(67,4);low(t,.7,.16);ding(t+.3,.2)
radar(A(68),.6,.12);t=C(68,2);stretch(t,.6,.2);split(t+.4,.2)
# ===== scene 6: one family, one spot
bub(A(69),1,.1,.24);split(C(69,2)-.1,.22);split(C(69,4)-.1,.24);t=C(69,5);pops(t,16,.05,.18);triad(t+.3,.18)
warm(A(70),.8,.2);phone(A(70)+.2,1,.08);t=C(70,2);[bo(t+.1+i*.5,(400,640)[i%2],.18) for i in range(3)]
rise(A(71),.9,.2);t=C(71,4);radar(t,.6,.14);ding(t+.4,.2)
cheer(A(72),.6,.16);t=C(72,1);boom(t,.28);squish(t+.1,.16);t=C(72,5);ping(t+.05,.24)
hollow(A(73),.16);t=C(73,2);[hop(t+.05+i*(A(74)-t)/4.3,i%3,.2) for i in range(4)]
hop(A(74)+.1,2,.28);squish(A(74)+.5,.18);t=C(74,3);d=B(74)-t;split(t+d*.2,.2);split(t+d*.52,.22);boom(t+d*.7,.2)
snore(A(75),1,.18);d=C(75,3)-A(75);[squish(A(75)+d*q,.12) for q in (.34,.68)];t=C(75,3);bo(t,700,.2);hop(t+.35,2,.24);t=C(75,5);ping(t+.1,.24)
ding(A(76),.2);ticks(A(76)+.2,5,.22,.2);t=C(76,3);[(hop(t+.05+i*.25,2-i,.18),put(thump(150-20*i,80,.2,12),t+.3+i*.25,.3-.07*i)) for i in range(3)]
fanf(A(77),.18);t=C(77,4);book(t,.24);[pops(t+.1+i*.12,1,.05,.18,420+50*i) for i in range(5)]
[squish(A(78)+.1+i*.3,.18) for i in range(3)];t=C(78,4);squish(t+.1,.22);warm(t,.5,.16);squish(t+.55,.16);lampon(t+.5,.16)
# ===== scene 7: the coach with the whistle
hollow(A(79),.16);whi(A(79)+.6,.1)
sting(A(80)+.02,.16);t=C(80,4);low(t,.8,.22);dark(t+.2,.8,.18)
[digs(A(81)+.35,5,.7,.24)];snore(A(81)+1.0,1,.1);t=C(81,4);swish(t,.16);radar(t+.2,.7,.12);bo(t+.7,280,.16)
sip(A(82)+.2,.18);warm(A(82),.8,.18);t=C(82,3);bo(t,380,.2);bo(t+.4,320,.16)
leaf(A(83),1.2,.2);stars(A(83)+.2,6,1.0,.07);t=C(83,5);pops(t,14,.06,.2);triad(t+.5,.18)
drum(A(84),4,.15,.24);door(A(84)+.1,.2);t=C(84,3);fanf(t,.22);t=C(84,5);ding(t,.2);whi(t+.4,.12)
beat=lambda t,k:(put(thump(170,80,.16,14),t,.3),put(bell(659.3*2**(k/12),.4,7),t,.16))
beat(A(85),0);beat(C(85,1),4);t=C(85,2);whi(t-.1,.12);hop(t+.35,2,.3);whoosh(t+.4,.18,.6);t=C(85,4);cheer(t,1.0,.2);fanf(t+.1,.18)
crowd(A(86),.8,.14);t=C(86,2);paper(t+.1,.24);corns(t+.3,6,.6,.2)
bo(A(87),460,.2);bo(A(87)+.3,560,.18);t=C(87,3);whi(t,.14);t=C(87,5);boing2(t,2,.6,.26)
boing2(A(88),2,.6,.24);t=C(88,3);hop(t+.25,1,.26);whoosh(t+.3,.18,.7);ding(t+1.0,.18)
boom(A(89),.26);stamp(A(89)+.4,.24);t=C(89,2);[board(t+.1+i*.3,.24) for i in range(2)];sting(t+.7,.14)
hop(A(90),2,.3);hop(A(90)+.2,1,.22);t=C(90,1);board(t+.3,.3);creak(t+.1,.3,.16);boing2(t+.2,4,.45,.2)
swish(A(91),.12);ticks(A(91)+.3,4,.24,.18)
[(board(A(92)+.05+i*.13*max(1,(C(92,2)-A(92))/1.1),.16),ping(A(92)+.07+i*.13*max(1,(C(92,2)-A(92))/1.1),.1)) for i in range(6)];t=C(92,2);waves(t,.8,.14);digs(t+.2,3,.7,.2);t=C(92,5);windfx(t,1.0,.2);icy(t+.2,.14);strokes(t+.3,4,.7,.14)
# ===== scene 8: the silent hall
warm(A(93),1.2,.24);d=C(93,7)-A(93);stamp(A(93)+min(.6,d*.4),.24);t=C(93,7);steps(t,3,.26,.2);crowd(t,1.0,.12)
board(A(94)+.1,.18);t=C(94,2);strokes(t,5,.5,.18);hop(t+.6,2,.24);ding(t+1.2,.18)
[put(clack(1.1),A(95)+.1+i*.26,.22) for i in range(4)];hush(A(95)+.9,.6,.12);t=C(95,4);bz(t,.7,.08);feet(t+.3,8,.11,.16)
bo(A(96),280,.2);t=C(96,3);book(t,.2);[hop(t+.15+i*.35,i,.2) for i in range(3)]
[put(clack(1.0),A(97)+.05+i*.15,.2,(-1)**i*.4) for i in range(7)];t=C(97,3);low(t,.7,.18);[bo(t+.1+i*.22,300-14*i,.12,.2) for i in range(5)]
warm(A(98),1.4,.26);hop(A(98)+.4,1,.16);hop(A(98)+1.1,2,.14);t=C(98,6);windfx(t,1.0,.18);hollow(t+.1,.16)
sad(A(99),.18);t=C(99,3);swish(t,.2);ding(t+.3,.18);t=C(99,5);munch(t,4,.24)
warm(A(100),.8,.22);t=C(100,3);leaf(t,1.0,.2);waves(t+.2,1.0,.14);feet(t+.1,6,.2,.1);t=C(100,7);triad(t,.2)
feet(A(101),7,.22,.14);warm(A(101)+.4,1.0,.22);t=C(101,5);chime(t,(523.3,659.3,784),.12);waves(t,1.0,.12)
digs(A(102)+.1,5,.8,.22);t=C(102,2);d=C(102,5)-t;[(windfx(t+d*(.25+.5*i),.4,.16),waves(t+d*.5*i,.4,.12)) for i in range(2)];t=C(102,5);d=(A(103)-t)*.85;[board(t+.05+i*d/12,.13) for i in range(12)]
fanf(A(103),.18);t=C(103,3);[pops(t+.05+i*(B(103)-t)*.2,5,.05,.15,400+60*i) for i in range(4)]
# ===== scene 9: it is everywhere; the prize and the walnuts
flap(A(104),6,.2);whoosh(A(104),.2,.5);t=C(104,4);bub(t,6,.13,.2);hop(t+.3,1,.24);hop(t+.9,2,.2)
hop(A(105),1,.28);bz(A(105)+.4,.9,.08);t=C(105,3);d=(A(106)-t)*.85/3;[(hop(t+i*d,i,.24),bloom(t+i*d+d*.6,4,.3,.12)) for i in range(3)]
sad(A(106),.2);t=C(106,4);boing2(t,3,.5,.24);fanf(t+.1,.14)
swish(A(107),.18);put(chirp(330,440,.3,4),A(107)+.3,.14);t=C(107,3);warm(t,.7,.2);bo(t+.2,520,.14)
d=(C(108,5)-A(108))*.8;[paper(A(108)+i*d/9,.13) for i in range(9)];count(A(108),d,.12);t=C(108,5);warm(t,1.0,.22);[put(chirp(1500+200*(i%2),2100,.1,12),t+.3+i*.24,.08,.4) for i in range(4)]
crackle(A(109),.6,.16);robo(A(109),2,.08);t=C(109,2);cheer(t,1.2,.2);fanf(t,.2);t=C(109,5);big(t+.1,.34,(523.3,659.3,784,1046.5));ding(t+.4,.2)
bo(A(110),560,.2);warm(A(110)+.2,.8,.18);t=C(110,3);[put(clack(.8+.1*(i%3)),t+.45+i*.12,.24,-.3+.1*i) for i in range(6)]
ticks(A(111),4,.22,.2);iron(A(111),.12);t=C(111,2);leaf(t,.6,.16);[put(clack(.8),t+.35+i*.25,.22) for i in range(4)];t=C(111,5);heart(t,2,.3,.6);warm(t,.7,.2)
swish(A(112),.12);t=C(112,2);d=(A(113)-t)*.7;count(t,d,.14);chime(t+d,(523.3,784,1046.5),.18)
drum(A(113),5,.13,.2);fanf(A(113)+.6,.26);cheer(A(113)+.7,1.5,.2)
leaf(A(114),1.0,.18);waves(A(114)+.2,1.2,.14);t=C(114,3);ding(t+.3,.24);sting(t,.12)
# ===== scene 10: half of your book
[creak(A(115)+.3+i*.2,.16,.16) for i in range(3)];board(A(115)+.4,.16);t=C(115,3);bo(t,300,.18);whoosh(t+.6,.24,.5);ping(t+1.0,.16)
[hop(A(116)+.1+i*.14,i%3,.16) for i in range(5)];t=C(116,3);bub(t,4,.14,.18);bo(t+.1,600,.18)
bo(A(117),700,.22);bub(A(117)+.4,4,.16,.18);t=C(117,3);munch(t,5,.24)
rise(A(118),1.0,.2);bub(A(118)+.2,5,.18,.16);t=C(118,5);d=(A(119)-t)*.8;[paper(t+i*d/7,.16) for i in range(7)]
book(A(119),.24);triad(A(119)+.4,.16);t=C(119,2);snore(t,1,.18);dark(t,.8,.12)
boing2(A(120),3,.35,.22);t=C(120,3);munch(t,5,.26);creak(t+.1,.4,.12)
warm(A(121),.7,.2);t=C(121,2);snore(t,2,.18);hush(t+.3,.8,.12)
[put(clack(.7),A(122)+.1+i*.3,.24) for i in range(3)];creak(A(122)+.2,.5,.14);t=C(122,3);[creak(t+.1+i*.5,.35,.18) for i in range(3)];yawn(t+.5,.16)
swish(A(123),.16);t=C(123,2);d=(A(124)-t)*.75/3.4;[rise(t+i*d,d*.9,.16) for i in range(4)];[ding(t+(i+1)*d,.12+.03*i) for i in range(3)]
creak(A(124)+.1,.3,.2);stones(A(124)+.4,8,.7,.26);boom(A(124)+.4,.28);t=C(124,3);book(t,.24);paper(t+.4,.24);triad(t+.3,.16)
pops(A(125)+.1,9,.1,.16);t=C(125,3);[pops(t+.05+i*(A(126)-t)*.07,1,.05,.22,400+45*i) for i in range(8)]
fanf(A(126),.2);board(A(126)+.1,.2);t=C(126,4);strokes(t,7,.9,.22);cheer(t+.8,.6,.14)
# ===== scene 11: the solution
big(A(127),.28,(392,493.9,587.3,784));t=C(127,3);sting(t,.2);pops(t+.2,6,.07,.16)
[(swish(q,.16),stamp(q+(e-q)*.42,.26)) for q,e in ((A(128),C(128,2)),(C(128,2),C(128,4)),(C(128,4),A(129)))]
fanf(A(129),.18);hop(A(129)+.3,1,.22);t=C(129,3);squish(t+.35,.2);snap(t+.3,.2);low(t+.5,.5,.18);t=C(129,6);hop(t,2,.3);chime(t+.4,(523.3,784,1046.5),.18)
bo(A(130),300,.22);t=C(130,1);triad(t,.2);ping(t+.4,.14)
ping(A(131),.18);ping(A(131)+.3,.14);t=C(131,2);[put(clack(2.2),t+.1+i*.35,.2,(-1)**i*.5) for i in range(5)];cheer(t,1.2,.18)
warm(A(132),1.2,.26);waves(A(132)+.2,1.2,.12);t=C(132,4);hush(t,.7,.14);chime(t+.2,(523.3,659.3,784),.12)
swish(A(133),.18);stamp(W(133,1)-.05,.34);big(W(133,1),.28,(392,523.3,659.3,784));t=C(133,2);iron(t+.4,.2);key(t+.45,4,.22);ding(t+.8,.22)
dark(A(134),.7,.18);t=C(134,3);[pops(t+.05+i*.06,1,.05,.14,460+30*i) for i in range(8)];bo(t+.5,680,.22);munch(t+.8,2,.18)
hollow(A(135),.16);warm(A(135)+.2,.9,.14);t=C(135,3);stars(t,6,1.2,.09);chime(t+.2,(784,988,1175),.12)
[pops(A(136)+.1+i*.13,1,.05,.16,460+50*(i%5)) for i in range(8)];ping(B(136)-.2,.2)
swish(A(137),.16);t=C(137,3);bo(t,420,.22);rise(t+.4,.7,.2);t=C(137,5);big(t,.22,(392,493.9,587.3,784));stars(t+.2,8,1.4,.09);dark(t,1.0,.14)
bo(A(138),580,.2);stars(A(138)+.2,4,.8,.08);t=C(138,3);[creak(t+.1+i*.45,.3,.18) for i in range(3)]
hollow(A(139),.18);stars(A(139)+.3,6,1.0,.08);t=C(139,5);fanf(t,.2)
waves(A(140),1.2,.16);fanf(A(140),.2);big(B(140)-.4,.36,(392,493.9,587.3,784))
bo(A(141),340,.22);feet(A(141)+.1,5,.14,.16);t=C(141,3);d=(END-.5-t)/5;[hop(t+i*d,i%3,.28) for i in range(5)];cheer(END-.9,.7,.16)

# ===== music
SC=[(0, 'Sneaky_Snitch', 0, 1), (1, 'Fluffing_a_Duck', 0, 0), (2, 'Monkeys_Spinning_Monkeys', 0, 0), (3, 'Mischief_Maker', 0, 1), (4, 'Quirky_Dog', 0, 0), (5, 'Investigations', 0, 2), (6, 'Run_Amok', 0, -1), (7, 'Pixel_Peeker_Polka_-_faster', 0, -1), (8, 'Spy_Glass', 0, 2), (9, 'Scheming_Weasel_faster', 0, -1), (10, 'Carefree', 0, 0), (11, 'Heroic_Age', 0, 1), (12, 'Wholesome', 0, 1), (13, 'Merry_Go', 0, 0), (14, 'Dreamy_Flashback', 0, 1), (15, 'Gaslamp_Funworks', 0, 1), (16, 'Wallpaper', 0, 1), (17, 'Fluffing_a_Duck', 16, 0), (18, 'The_Builder', 0, 1), (19, 'Monkeys_Spinning_Monkeys', 16, 0), (20, 'Magic_Escape_Room', 0, 1), (21, 'Sneaky_Adventure', 0, 1), (22, 'Enchanted_Valley', 0, 2), (23, 'Hidden_Agenda', 0, 2), (24, 'Hyperfun', 0, -1), (25, 'Quirky_Dog', 16, 0), (26, 'Sneaky_Snitch', 16, 1), (27, 'Secret_of_Tiki_Island', 0, 1), (28, 'Carefree', 16, 0), (29, 'Mischief_Maker', 16, 1), (30, 'Floating_Cities', 0, 2), (31, 'Merry_Go', 16, 0), (32, 'Investigations', 16, 2), (33, 'Fairytale_Waltz', 0, 1), (34, 'Gaslamp_Funworks', 16, 1), (35, 'Fluffing_a_Duck', 32, 0), (36, 'Wholesome', 16, 1), (37, 'Wallpaper', 16, 1), (38, 'The_Builder', 16, 1), (39, 'Dreamy_Flashback', 16, 1), (40, 'Monkeys_Spinning_Monkeys', 32, 0), (41, 'Spy_Glass', 16, 2), (42, 'Enchanted_Valley', 16, 2), (43, 'Magic_Escape_Room', 16, 1), (44, 'Floating_Cities', 16, 2), (45, 'Secret_of_Tiki_Island', 16, 1), (46, 'Quirky_Dog', 32, 0), (47, 'Mischief_Maker', 32, 1), (48, 'Gaslamp_Funworks', 32, 1), (49, 'Carefree', 32, 0), (50, 'Wallpaper', 32, 1), (51, 'Scheming_Weasel_faster', 16, -1), (52, 'Comic_Hero', 0, -1), (53, 'Run_Amok', 16, -1), (54, 'Merry_Go', 32, 0), (55, 'The_Builder', 32, 1), (56, 'Sneaky_Adventure', 16, 1), (57, 'Hidden_Agenda', 16, 2), (58, 'Pixel_Peeker_Polka_-_faster', 16, -1), (59, 'Fluffing_a_Duck', 48, 0), (60, 'Sneaky_Snitch', 32, 1), (61, 'Investigations', 32, 2), (62, 'Fairytale_Waltz', 16, 1), (63, 'Monkeys_Spinning_Monkeys', 48, 0), (64, 'Spy_Glass', 32, 2), (65, 'Hyperfun', 16, -1), (66, 'Magic_Escape_Room', 32, 1), (67, 'Wholesome', 32, 1), (68, 'Secret_of_Tiki_Island', 32, 1), (69, 'Quirky_Dog', 48, 0), (70, 'Carefree', 48, 0), (71, 'Dreamy_Flashback', 32, 1), (72, 'Scheming_Weasel_faster', 32, -1), (73, 'Sneaky_Adventure', 32, 1), (74, 'Comic_Hero', 16, -1), (75, 'Hidden_Agenda', 32, 2), (76, 'Mischief_Maker', 48, 1), (77, 'Merry_Go', 48, 0), (78, 'Fluffing_a_Duck', 8, 0), (79, 'Sneaky_Snitch', 48, 1), (80, 'Investigations', 48, 2), (81, 'Gaslamp_Funworks', 48, 1), (82, 'Monkeys_Spinning_Monkeys', 8, 0), (83, 'Enchanted_Valley', 32, 2), (84, 'Fanfare_for_Space', 0, 1), (85, 'Run_Amok', 32, -1), (86, 'Quirky_Dog', 8, 0), (87, 'Carefree', 8, 0), (88, 'Pixel_Peeker_Polka_-_faster', 32, -1), (89, 'Spy_Glass', 48, 2), (90, 'Hyperfun', 32, -1), (91, 'Wallpaper', 48, 1), (92, 'Floating_Cities', 32, 2), (93, 'Heroic_Age', 16, 1), (94, 'Fairytale_Waltz', 32, 1), (95, 'Scheming_Weasel_faster', 48, -1), (96, 'Sneaky_Adventure', 48, 1), (97, 'The_Builder', 48, 1), (98, 'Bittersweet', 0, 2), (99, 'Merry_Go', 8, 0), (100, 'Wholesome', 48, 1), (101, 'Fanfare_for_Space', 16, 1), (102, 'Magic_Escape_Room', 48, 1), (103, 'Comic_Hero', 32, -1), (104, 'Run_Amok', 48, -1), (105, 'Pixel_Peeker_Polka_-_faster', 48, -1), (106, 'Fluffing_a_Duck', 24, 0), (107, 'Monkeys_Spinning_Monkeys', 24, 0), (108, 'Dreamy_Flashback', 48, 1), (109, 'Heroic_Age', 32, 1), (110, 'Quirky_Dog', 24, 0), (111, 'Enchanted_Valley', 48, 2), (112, 'Floating_Cities', 48, 2), (113, 'Fanfare_for_Space', 32, 1), (114, 'Fairytale_Waltz', 48, 1), (115, 'Hidden_Agenda', 48, 2), (116, 'Hyperfun', 48, -1), (117, 'Carefree', 24, 0), (118, 'Sneaky_Snitch', 8, 1), (119, 'Secret_of_Tiki_Island', 48, 1), (120, 'Merry_Go', 24, 0), (121, 'Wholesome', 8, 1), (122, 'Fluffing_a_Duck', 40, 0), (123, 'Mischief_Maker', 8, 1), (124, 'Dreamy_Flashback', 8, 1), (125, 'Gaslamp_Funworks', 8, 1), (126, 'Monkeys_Spinning_Monkeys', 40, 0), (127, 'Heroic_Age', 48, 1), (128, 'Comic_Hero', 48, -1), (129, 'Run_Amok', 8, -1), (130, 'Quirky_Dog', 40, 0), (131, 'Carefree', 40, 0), (132, 'Enchanted_Valley', 8, 2), (133, 'Fanfare_for_Space', 48, 1), (134, 'Investigations', 8, 2), (135, 'Floating_Cities', 8, 2), (136, 'Wallpaper', 8, 1), (137, 'Spy_Glass', 8, 2), (138, 'Scheming_Weasel_faster', 8, -1), (139, 'Sneaky_Adventure', 8, 1), (140, 'Heroic_Age', 8, 1), (141, 'Pixel_Peeker_Polka_-_faster', 8, -1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
