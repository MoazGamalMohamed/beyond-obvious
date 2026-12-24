# case 35 (Foucault and the ball): effects on every move + music scene by scene.   python ep35/sound.py TL.json VOICEDIR   (run inside ep35/)
# The voice of this case: the soft swish of the heavy ball with a deep ring at each end, little sticks that fall, the wire that creaks, the turning of the Earth as a low round chord.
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
def inh(t,d=.7,g=.16): put(sweep(d,[300,900],.7,[.1,1]),t,g);put(pad([293.7,440],d,.2,.2),t,g*.8)
def exh(t,d=.8,g=.16): put(sweep(d,[900,260],.7,[1,.1]),t,g);put(pad([220,329.6],d,.1,.5),t,g*.8)
def tw(t,n=5,d=.7,g=.1): stars(t,n,d,g)
def plate(t,g=.22): put(bell(2489,.6,8),t,g*.5);put(clack(1.9),t,g);put(bell(1661,.4,9),t+.03,g*.3)
def globe(t,g=.2): put(bell(523.3,1.6,2.6),t,g);put(bell(1244.5,.9,5),t+.01,g*.4)
def gal_(t,d=1.2,g=.24): put(pad([146.8,220,293.7,440],d,.4,.7),t,g);stars(t+.1,6,d*.8,.06)
def scope(t,g=.2): servo(t,.7,g*.6);creak(t+.1,.5,g*.7);put(thump(80,50,.3,8),t+.65,g)
def fast(t,n=6,st=.13,g=.12): [(inh(t+2*i*st,st,g),exh(t+(2*i+1)*st,st,g)) for i in range(n//2)]
def ndl_(t,d=.8,g=.2): [put(bell(1760+60*(i%2),.35,9),t+i*.07,g*(1-i*.07/d)*.6,.1) for i in range(int(d/.07))];put(bell(880,.9,4),t+d,g*.8)      # she trembles, then stands still
def turn_(t,g=.24): put(sweep(.3,[500,1900,900],.8,[.1,1,.1]),t,g);ndl_(t+.22,.5,g*.8)
def cur_(t,d=.8,g=.16): put(pad([116.5,233.1,349.2],d,.06,.2),t,g);[put(bell(1568*2**((i%4)/12),.12,18),t+i*.06,g*.5,-.6+1.2*(i*.06/d)) for i in range(int(d/.06))]
def dash(t,d=.6,g=.2): cur_(t,d,g*.8);put(sweep(d,[700,2600,1200],.7,[.2,1,.1]),t,g)
def clunk(t,g=.3): put(thump(150,80,.12,18),t,g);put(bell(330,.5,6),t+.01,g*.5);put(clack(.6),t,g*.6)
def rings_(t,n=3,st=.16,g=.18): [(put(bell(f,1.1,3.2),t+i*st,g,-.4+.4*i),put(sweep(.4,[400,1100,500],.5,[0,1,0]),t+i*st,g*.4)) for i,f in enumerate((523.3,659.3,784,1046.5)[:n])]
def sw(t,o=1,g=.3): put(clack(1.5 if o else 1.0),t,g);put(clack(.8),t+.04,g*.7);(cur_(t+.05,.4,g*.5) if o else low(t+.05,.4,g*.6))
def nails_(t,n=9,g=.2): [put(bell(1500+190*((i*4)%7),.2,14),t+i*.035,g*(1-.05*i),-.4+(i*.618%.8)) for i in range(n)]
def spin_(t,d=1.0,g=.16): [put(sweep(d/6,[500+60*i,1500+90*i,500+60*i],.6,[0,1,0]),t+i*d/6.3,g) for i in range(6)]
def quack(t,n=2,g=.16): [put(chirp(330,240,.14,12),t+i*.24,g) for i in range(n)]
def sg(t,n=2,g=.18,st=1.45): [(put(sweep(1.0,[260,760,260],.9,[0,1,0]),t+i*st,g,(-1)**i*.35),put(bell(174.6,1.2,2.6),t+i*st+.9,g*.35,(-1)**i*.4)) for i in range(n)]      # the ball goes over and comes back
def peg(t,g=.36,k=0): put(clack(.7+.1*k),t,g);put(clack(1.1),t+.07,g*.6);put(thump(200,120,.08,24),t+.01,g*.7)
def pegs(t,n,st=.2,g=.32): [peg(t+i*st,g*(.8+.2*(i%2)),i%4) for i in range(n)]
def globe(t,d=1.2,g=.24,k=0): put(pad([f*2**(k/12) for f in (130.8,196,261.6,329.6)],d,.25,.6),t,g);put(sweep(d,[220,520,260],.7,[.1,1,.1]),t,g*.6)
def wheel(t,d=1.0,g=.18): put(sweep(d,[900,2300,2600],.35,[.2,1,.6]),t,g*.7);put(pad([392,394,784],d,.1,.3),t,g*.6)
def sand_(t,n=3,g=.18): [put(sweep(.5,[2400,3600,2200],.6,[0,1,0]),t+i*.6,g,(-1)**i*.3) for i in range(n)]
# ===== scene 1: the ball that changes its way
sg(A(0)+.1,2,.2);t=C(0,4);ticks(t,4,.2,.18)
brass(A(1)+.05,.26);t=C(1,4);iron(t,.2);triad(t+.4,.16)
[peg(A(2)+.1+i*.11,.14,i%4) for i in range(10)]
sg(A(3)+.05,2,.2,1.0);bo(A(3)+.3,520,.14)
peg(A(4)+.05,.44);sting(A(4)+.2,.18);t=C(4,3);swish(t,.2)
bo(A(5),380,.22);t=C(5,4);put(sweep(.5,[600,2000],.5,[.2,1]),t,.2);brass(t+.4,.16)
peg(A(6)+.1,.44,2);t=C(6,3);breath(t,.7,.2);bo(t+.5,640,.14)
hollow(A(7),.18);t=C(7,3);low(t,.6,.18)
pegs(A(8)+.2,2,.7,.3);t=C(8,3);pegs(t,5,.22,.34)
sting(A(9),.2);feet(A(9)+.3,8,.09,.16)
drum(A(10),3,.17,.3);t=C(10,4);boom(t,.34);heart(t+.3,2,.6,.24)
stamp(A(11)+.1,.24);t=B(11)+.12;fanf(t+.1,.24);sg(t+.3,1,.24);pegs(t+.55,9,.14,.34);chime(t+1.9,(523.3,659.3,784,1046.5),.16)
# ===== scene 2: a cellar in Paris
globe(A(12),1.0,.18);t=C(12,3);owl(t+.1,.16);door(t+.7,.22);t=C(12,6);ticks(t,4,.3,.16)
whisper(A(13)+.1,1.0,.12);t=C(13,2);snore(t,1,.18)
door(A(14)+.05,.22);t=C(14,3);triad(t,.18);t=C(14,6);board(t+.1,.2);bo(t+.2,300,.14)
creak(A(15)+.1,.6,.24);t=C(15,2);iron(t,.2,3);t=C(15,4);[creak(t+i*.25,.24,.22) for i in range(3)]
bo(A(16),300,.24);t=C(16,3);fanf(t,.18);brass(t+.4,.2)
rope(A(17)+.1,3,.2,.18);t=C(17,3);sizz(t+.1,.6,.18);fire(t+.2,.8,.16);snap(t+1.0,.24)
fire(A(18)+.1,.6,.16);bo(A(18)+.5,560,.18);t=C(18,2);feet(t+.1,3,.14,.12)
shiver(A(19)+.2,.8,.16);t=C(19,3);sg(t,1,.16);t=C(19,5);low(t,.6,.24);boxs(t+.4,.24)
chime(A(20),(523.3,659.3,784,1046.5),.16);t=C(20,2);swish(t,.16);windfx(t+.4,.6,.16)
sg(A(21)+.05,3,.26,.95);t=C(21,6);warm(t,.8,.2)
strokes(A(22)+.2,3,.9,.2);t=C(22,1);ping(t+.5,.16)
sg(A(23)+.1,1,.14);t=C(23,2);yawn(t,.18);t=C(23,5);munch(t+.1,3,.18)
ticks(A(24)+.1,10,.12,.24);t=C(24,4);hollow(t,.18)
sting(A(25),.22);t=C(25,3);put(sweep(.5,[600,2000],.5,[.2,1]),t,.2);bo(t+.5,680,.18)
[pops(A(26)+.1+i*.22,1,.1,.24,420+50*i) for i in range(4)];t=C(26,4);swish(t,.2);sg(t+.2,1,.18)
# ===== scene 3: the wire
drum(A(27),2,.17,.26);t=C(27,2);creak(t,.5,.22);lampon(t+.1,.18)
bo(A(28),440,.22);t=C(28,1);[creak(t+i*.3,.28,.2) for i in range(3)]
hollow(A(29),.14);twist(A(29)+.2,1.1,.22);t=C(29,3);wheel(t,.9,.14)
triad(A(30),.16);t=C(30,2);crank(t,8,.1,.24);creak(t+.2,.7,.2)
twist(A(31)+.05,1.0,.24);t=C(31,4);twist(t,.8,.2);stars(t+.3,5,.8,.08)
wheel(A(32)+.05,.9,.18);t=C(32,4);sg(t,1,.2);brass(t+.5,.18)
wheel(A(33)+.2,.7,.16);t=C(33,3);put(sweep(.5,[600,2000],.5,[.2,1]),t,.2);ping(t+.4,.2)
globe(A(34)+.05,.7,.14);t=C(34,4);shiver(t,.8,.2);t=C(34,6);wheel(t,.9,.22);crank(t,6,.08,.16)
wheel(A(35)+.05,.8,.22);t=C(35,2);shiver(t,1.0,.18)
sg(A(36)+.05,1,.18);t=C(36,4);key(t,5,.2);chime(t+.4,(659.3,830.6,987.8,1318.5),.18)
bo(A(37),660,.22);t=C(37,3);[creak(t+i*.24,.24,.22) for i in range(3)]
hollow(A(38),.2);t=C(38,6);heart(t,2,.6,.28);low(t+.2,.9,.18)
flipfx(A(39)+.1,.22);bo(A(39)+.9,600,.18)
# ===== scene 4: the turning table
tag(A(40)+.05,.2);t=C(40,3);crank(t,7,.1,.22);t=C(40,5);sg(t,1,.16)
feet(A(41)+.1,5,.1,.22);bo(A(41)+.7,520,.18);t=C(41,2);triad(t,.18);bo(t+.4,700,.16)
sg(A(42)+.1,1,.18);t=C(42,3);crank(t,9,.1,.2);wheel(t+.1,1.0,.14)
wheel(A(43)+.1,1.0,.18);t=C(43,4);bo(t,620,.16);sg(t+.2,1,.14)
flipfx(A(44)+.05,.16);t=C(44,3);sg(t,1,.18);ping(t+.4,.18)
wheel(A(45)+.05,.6,.16);t=C(45,3);flipfx(t,.18);t=C(45,6);drum(t,3,.17,.26);sting(t+.3,.14)
chime(A(46),(523.3,659.3,784),.14);t=C(46,3);crank(t,8,.1,.22);globe(t+.3,1.0,.18)
bo(A(47),420,.2);t=C(47,2);hollow(t,.16)
warm(A(48),1.0,.24);t=C(48,4);ticks(t,4,.16,.18);triad(t+.6,.18)
# ===== scene 5: the house turns, and all of Paris
whoosh(A(49),.24,.6);t=C(49,2);door(t+.2,.2);t=C(49,5);sg(t,1,.2)
rumble(A(50)+.1,.8,.36);t=C(50,3);globe(t,1.0,.26);creak(t+.2,.6,.18)
quakefx(A(51)+.05,.6,.2);t=C(51,2);snore(t+.1,1,.2)
[board(C(52,q)+.05,.22) for q in (0,1,2)];t=C(52,2);globe(t+.1,1.1,.26)
yawn(A(53)+.05,.2);t=C(53,2);globe(t,1.0,.2);bo(t+.4,480,.12)
fanf(A(54),.24);t=C(54,2);sg(t,1,.16);t=C(54,4);globe(t+.1,1.1,.26)
bo(A(55),540,.18);t=C(55,3);hollow(t,.18)
wheel(A(56)+.1,.9,.16);t=C(56,5);ticks(t,8,.1,.2);globe(t+.3,.9,.18)
sad(A(57)+.1,.22);drips(A(57)+.7,3,.6,.16)
bo(A(58),600,.16);t=C(58,1);feet(t+.2,4,.13,.14)
beam(A(59)+.05,1.0,.16);t=C(59,3);shiver(t,.4,.1);t=C(59,5);globe(t,.9,.18)
globe(A(60)+.05,1.0,.2);t=C(60,4);boxs(t,.22);t=C(60,5);windfx(t,.6,.2);t=C(60,6);pour(t,.6,.18);ding(t+.5,.14)
flyby(A(61)+.05,1.1,.22);t=C(61,3);drip(t,.22);t=C(61,4);flyby(t,.8,.18)
hollow(A(62),.14);t=C(62,1);carh(t+.2,.12)
globe(A(63)+.05,.8,.2);t=C(63,3);flyby(t,.8,.24);whoosh(t+.3,.32,.7)
cheer(A(64)+.05,1.0,.22);t=C(64,4);fanf(t,.2);bo(t+.5,380,.16)
# ===== scene 6: the highest ceiling in Paris
flap(A(65)+.1,4,.12);t=C(65,3);[letter(t+i*.12,.16) for i in range(5)];windfx(t+.2,.8,.2)
fanf(A(66)+.05,.22);t=C(66,3);card(t,.26);globe(t+.3,1.0,.2)
bo(A(67),300,.2);t=C(67,2);snort(t,.2);put(clack(.6),t+.3,.2)
windfx(A(68)+.1,.7,.16);t=C(68,2);rise(t,.9,.26);triad(t+.7,.16)
stretch(A(69)+.05,.9,.24);t=C(69,3);ping(t,.24);count(t+.2,.8,.12)
bo(A(70),620,.22);t=C(70,3);rise(t,.7,.24);creak(t+.3,.5,.2)
brass(A(71)+.05,.28);iron(A(71)+.5,.24);t=C(71,3);chime(t,(659.3,830.6,987.8,1318.5),.2);stars(t+.1,6,.7,.09)
ping(A(72)+.2,.2);t=C(72,3);sand_(t,3,.24);sg(t,2,.14,1.0)
bo(A(73),340,.2);t=C(73,5);[put(thump(90,50,.18,14),t+.05+i*.3,.34) for i in range(2)]
sg(A(74)+.05,2,.24,.9);t=C(74,3);sand_(t,2,.24)
sand_(A(75)+.1,1,.26);t=C(75,2);sand_(t,2,.26);bo(t+.6,540,.14);t=C(75,6);sand_(t,1,.26);sting(t+.2,.18)
globe(A(76)+.05,1.0,.26);creak(A(76)+.5,.6,.2);t=C(76,4);bo(t,740,.24);feet(t+.1,6,.08,.18)
beads(A(77)+.1,4,.14,.14);t=C(77,2);globe(t,.9,.18);bo(t+.5,460,.12)
sg(A(78)+.05,1,.18);t=C(78,3);globe(t,1.0,.24);triad(t+.4,.18)
off(A(79)+.1,.28);t=C(79,2);hush(t,.5,.14);off(t+.3,.2);t=C(79,4);brass(t,.18);creak(t+.4,.3,.16);ticks(t+.8,3,.25,.16)
ticks(A(80)+.05,5,.2,.18);bo(A(80)+.9,260,.18)
# ===== scene 7: why is it slower in Paris? the top and the middle of the Earth
bo(A(81),420,.2);board(A(81)+.3,.2);t=C(81,3);ticks(t,8,.14,.22);t=C(81,6);low(t,.8,.22)
ding(A(82)+.05,.24);t=C(82,2);ticks(t,9,.12,.2);t=C(82,5);ding(t,.18);ticks(t+.15,3,.16,.2)
bo(A(83),320,.24);dark(A(83)+.2,.8,.2)
sting(A(84)+.05,.18);globe(A(84)+.2,.8,.16);t=C(84,4);put(sweep(.6,[500,2000],.5,[.2,1]),t,.24);ping(t+.5,.2)
fire(A(85)+.05,.8,.16);rise(A(85)+.3,1.2,.26);t=C(85,3);chime(t,(523.3,659.3,784,1046.5),.16)
windfx(A(86)+.05,1.0,.24);put(thump(80,50,.3,8),A(86)+.1,.34);t=C(86,2);put(chirp(190,130,.5,2),t,.16);globe(t+.4,.9,.18)
crunch(A(87)+.05,3,.2);sg(A(87)+.2,1,.18);t=C(87,5);[put(bell((523.3,659.3,784,659.3)[i%4],.4,7),t+i*.16,.2,-.4+.27*(i%4)) for i in range(8)];wheel(t,1.0,.12)
wheel(A(88)+.05,1.1,.16);sg(A(88)+.2,1,.18);t=C(88,4);ding(t+.3,.24);t=C(88,6);munch(t+.1,2,.1);bo(t+.2,240,.18)
shiver(A(89)+.02,.9,.26);windfx(A(89)+.1,.7,.16);t=C(89,2);warm(t,.9,.28);triad(t+.3,.16)
put(sweep(.7,[2000,500],.5,[1,.3]),A(90)+.3,.26);t=C(90,3);ping(t-.1,.2);t=C(90,4);flap(t,4,.12);[put(chirp(1500+200*i,1900+160*i,.12,5),t+.3+i*.22,.12,-.4+.4*i) for i in range(4)]
creak(A(91)+.1,.8,.2);t=C(91,4);sg(t,1,.16);t=C(91,5);yawn(t,.18)
feet(A(92)+.05,3,.14,.14);bo(A(92)+.5,560,.14);t=C(92,4);hollow(t,.16)
yawn(A(93)+.05,.2);creak(A(93)+.8,.6,.18);t=C(93,4);bo(t,240,.2)
wheel(A(94)+.05,1.1,.18);crank(A(94)+.1,9,.12,.16);t=C(94,4);wheel(t,.4,.18);stamp(t+.45,.3)
ping(A(95)+.1,.2);t=C(95,1);triad(t,.18);t=C(95,3);sg(t,2,.18);sand_(t+.2,2,.16)
breath(A(96)+.05,.6,.2);bo(A(96)+.4,360,.14);t=C(96,2);swish(t,.2);put(pop(520),t+.4,.2)
fanf(A(97)+.05,.18);t=C(97,2);put(pop(640),t+.05,.24);chime(t+.15,(659.3,830.6,987.8,1318.5),.2)
bo(A(98),620,.18);globe(A(98)+.3,.9,.2);t=C(98,4);ping(t,.26);bo(t+.3,420,.12)
# ===== scene 8: a thousand years ago
sg(A(99)+.05,1,.18);t=C(99,3);[put(clack(2.4-.1*i),t+i*.1,.24-.012*i) for i in range(12)];put(sweep(1.1,[2200,300],.7,[.3,1,.2]),t,.26)
[(put(clack(1.0),A(100)+.08+i*.52,.32),put(bell(1568,.5,7),A(100)+.09+i*.52,.18)) for i in range(3)];t=C(100,3);brass(t,.26);triad(t+.2,.18);t=C(100,5);hollow(t,.14)
bo(A(101),560,.16);hollow(A(101)+.4,.16)
globe(A(102)+.05,1.1,.26);t=C(102,4);stars(t,6,.8,.08);t=C(102,6);wheel(t-.1,.4,.16);stamp(t+.25,.3)
cheer(A(103)+.02,.7,.2);t=C(103,1);chime(t,(523.3,659.3,784,1046.5),.2);globe(t+.2,.8,.16)
door(A(104)+.05,.18);t=C(104,1);brass(t,.24);t=C(104,2);triad(t,.16);t=C(104,3);hollow(t,.18);ticks(t+.6,4,.25,.14)
[bo(A(105)+.1+i*.2,360+90*i,.16) for i in range(3)];t=C(105,3);iron(t,.24);sand_(t+.2,2,.2);fanf(t+.4,.16)
# ===== scene 9: a ball in your pocket
shrink(A(106)+.2,.6,.22);t=C(106,3);wheel(t,1.2,.26);spin_(t+.2,1.0,.16)
wheel(A(107)+.05,1.0,.22);creak(A(107)+.2,.6,.16);t=C(107,4);stamp(t+.1,.3);chime(t+.3,(523.3,659.3,784,1046.5),.16)
stretch(A(108)+.05,1.0,.24);bo(A(108)+1.0,300,.2)
waves(A(109)+.05,1.4,.24);put(pad([146.8,220],.7,.08,.2),A(109)+.4,.22);t=C(109,3);flyby(t,1.1,.26);wheel(t+.2,.7,.14)
phone(A(110)+.05,4,.18);t=C(110,2);zap(t,2,.12);shiver(t+.1,1.3,.2);t=C(110,6);sg(t,2,.2,.7);shiver(t+.2,.6,.12)
bo(A(111),700,.24);brass(A(111)+.2,.18);t=C(111,3);phone(t,5,.18)
swish(A(112)+.05,.24);phone(A(112)+.3,3,.12);t=C(112,3);shiver(t,.8,.22);bo(t+.2,580,.14);t=C(112,6);flyby(t,.8,.2);swish(t+.2,.22)
cheer(A(113)+.05,.9,.2);carh(A(113)+.4,.1);t=C(113,2);fanf(t,.22);bo(t+.5,340,.18)
# ===== scene 10: try it yourself
triad(A(114)+.05,.18);t=C(114,3);creak(t,.3,.16);ding(t+.5,.24);stars(t+.6,5,.7,.08)
sg(A(115)+.02,1,.24);t=C(115,2);sg(t,2,.18,1.0);feet(t+.1,8,.24,.16)
sg(A(116)+.05,2,.2,1.0);t=C(116,3);wheel(t,1.0,.16);bo(t+.2,640,.18);stars(t+.4,5,.7,.08)
sg(A(117)+.05,2,.2,1.1);t=C(117,2);[ping(t+i*.14,.16,-.4+.4*i) for i in range(3)];sg(t+.5,1,.14)
iron(A(118)+.05,.18);brass(A(118)+.3,.22,0,4);t=C(118,2);cheer(t,1.1,.26)
# ===== scene 11: closed
[(paper(C(119,q)+.02,.2),board(C(119,q)+.4,.34)) for q in (1,3,5)]
globe(A(120)+.05,1.2,.3);whoosh(A(120)+.2,.24,.8);t=C(120,4);bo(t,560,.2);cheer(t+.1,.9,.2);globe(t+.1,1.1,.18)
sad(A(121)+.02,.14);t=C(121,1);globe(t,1.0,.26);fanf(t+.2,.14)
waves(A(122)+.05,1.4,.22);t=C(122,4);put(pad([146.8,220],.8,.08,.2),t+.1,.26);waves(t,1.3,.18)
put(pop(480),A(123)+.5,.24);munch(A(123)+.7,3,.22);t=C(123,3);bo(t,300,.2);munch(t+.4,2,.14)
drum(A(124),3,.17,.22);t=C(124,1);book(t+.1,.36);big(t+.15,.3,(392,493.9,587.3,784));t=C(124,2);key(t,6,.22);brass(t+.5,.24);sg(t+.7,1,.16)
hollow(A(125)+.05,.16);t=C(125,4);wheel(t,1.0,.2);run(t+.1,1.0,.12)
carh(A(126)+.1,.12);t=C(126,4);flyby(t,1.0,.24);bo(t+.7,700,.2)
[pops(A(127)+.1+i*.16,1,.1,.24,480+60*i) for i in range(4)]
dark(A(128),1.0,.2);t=C(128,3);windfx(t,1.3,.34);flap(t+.1,8,.2);t=C(128,6);creak(t,.4,.2);hollow(t+.2,.24)
bo(A(129),700,.22);t=C(129,2);flap(t,8,.16);bo(t+.3,480,.14)
sg(A(130)+.05,1,.16);t=C(130,2);strokes(t,5,1.0,.18);hollow(t+.4,.14)
stamp(A(131)+.1,.18);big(B(131)-.35,.3,(392,493.9,587.3,784))
globe(A(132)+.05,1.2,.28);t=C(132,4);fanf(t,.22);bo(B(132)+.05,520,.18);globe(B(132)+.1,.7,.18)

# ===== music
SC=[(0,'Hidden_Agenda',0,2),(3,'Carefree',0,0),(7,'Spy_Glass',0,2),(11,'Heroic_Age',0,1),(12,'Midnight_Tale',0,2),(15,'Fluffing_a_Duck',0,0),(20,'Dreamy_Flashback',0,1),(23,'Sneaky_Snitch',0,1),(27,'Investigations',0,2),(31,'Pixel_Peeker_Polka_-_faster',0,-1),(34,'The_Builder',0,1),(38,'Lightless_Dawn',0,2),(40,'Merry_Go',0,0),(45,'Quirky_Dog',0,0),(49,'Sneaky_Adventure',0,1),(53,'Wholesome',0,1),(56,'Floating_Cities',0,2),(60,'Wallpaper',0,1),(62,'Run_Amok',0,-1),(65,'Fanfare_for_Space',0,1),(70,'Comic_Hero',0,-1),(74,'Fairytale_Waltz',0,1),(78,'Perspectives',0,2),(81,'Scheming_Weasel_faster',0,-1),(85,'Enchanted_Valley',0,2),(89,'Frost_Waltz',0,1),(90,'Secret_of_Tiki_Island',0,1),(95,'Hyperfun',0,-1),(99,'Desert_City',0,1),(102,'Dream_Catcher',0,2),(106,'Magic_Escape_Room',0,1),(110,'Monkeys_Spinning_Monkeys',0,0),(114,'Gaslamp_Funworks',0,1),(117,'Mischief_Maker',0,1),(119,'Pamgaea',0,1),(122,'Bittersweet',0,2),(125,'Carefree',30,0),(128,'Lightless_Dawn',30,2),(131,'Heroic_Age',16,1)]
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
