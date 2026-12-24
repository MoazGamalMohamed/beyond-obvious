# case 34 (Ørsted and the needle): effects on every move + music scene by scene.   python ep34/sound.py TL.json VOICEDIR   (run inside ep34/)
# The voice of this case: the brass needle that trembles and settles, the current running along its copper wire, the clunk of the magnet, round soft rings.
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
# ===== scene 1: the needle that turns by itself
ndl_(A(0)+.1,.7,.2);t=C(0,3);splash(t,.14);feet(t+.3,3,.13,.14)
stamp(A(1)+.1,.16);t=C(1,5);ding(t,.18)
feet(A(2)+.1,4,.2,.14);t=C(2,3);ndl_(t,1.0,.2);sting(t+.1,.14)
turn_(A(3)+.02,.3);t=C(3,2);bo(t,360,.18)
bo(A(4),660,.22);t=C(4,4);munch(t,3,.2)
boxs(A(5)+.1,.16);t=C(5,4);hollow(t,.18)
sniff(A(6)+.2,2,.2);turn_(A(6)+.9,.14)
ticks(A(7)+.1,3,.3,.16);t=C(7,2);ndl_(t+.1,1.1,.22)
exh(A(8)+.1,.6,.16);t=C(8,5);spin_(t,.8,.24);bo(t+.3,700,.18)
stretch(A(9)+.1,.4,.18);t=C(9,3);bo(t,600,.2);spin_(t+.1,.6,.18)
sting(A(10),.18);t=C(10,3);board(t+.1,.28)
drum(A(11)+.1,3,.17,.2);fanf(A(11)+.7,.18);big(B(11)-.4,.36,(392,493.9,587.3,784))
# ===== scene 2: the hall in Copenhagen
splash(A(12)+.1,.16);t=C(12,3);feet(t,5,.2,.16);fire(t+.2,.8,.1)
crowd(A(13)+.1,1.0,.14);t=C(13,3);[(put(clack(1.4),t+i*.06,.14),fire(t+i*.06,.4,.08)) for i in range(4)]
paper(A(14)+.1,.18);t=C(14,2);bell1(t,.12);t=C(14,7);triad(t,.18)
creak(A(15)+.1,.3,.16);clunk(A(15)+.1,.18);t=C(15,2);zap(t+.1,3,.12);bo(t+.2,420,.16)
dash(A(16),.5,.24);t=C(16,2);dash(t,.7,.2);t=C(16,5);dash(t,.7,.2);ding(B(16)-.1,.16)
cur_(A(17)+.1,1.0,.16);t=C(17,5);waves(t,1.1,.2)
splash(A(18)+.1,.16);t=C(18,3);bo(t,540,.2)
clunk(A(19)+.05,.34);t=C(19,2);nails_(t+.1,9,.22);clunk(t+.4,.2)
paper(A(20)+.1,.18);t=C(20,4);[clunk(t+.05+i*.1,.16) for i in range(3)]
stamp(A(21)+.1,.16);t=C(21,2);bo(t,240,.2)
zap(A(22)+.1,3,.14);t=C(22,3);dash(t,.4,.2);clunk(t+.35,.2);dash(t+.6,.4,.16)
low(A(23),.6,.16);t=C(23,4);board(t+.1,.24);warm(t+.2,.8,.2)
yawn(A(24)+.1,.18);t=C(24,4);plate(t,.18);bo(t+.1,640,.2)
# ===== scene 3: the small movement
clunk(A(25)+.2,.14);ticks(A(25)+.4,3,.28,.14);t=C(25,3);ndl_(t,.8,.16)
dash(A(26),.9,.28);t=C(26,2);cur_(t,.6,.2)
turn_(A(27),.3);bo(A(27)+.3,700,.2);t=C(27,4);stamp(t,.16)
sting(A(28),.14);t=C(28,2);dash(t,.5,.2);t=C(28,4);turn_(t,.26)
t=C(29,1);sw(t+.1,0,.3);t=C(29,3);ndl_(t,.8,.2)
turn_(A(30),.2);t=C(30,3);warm(t,.8,.2);ding(t+.3,.12)
crowd(A(31)+.1,.8,.1);t=C(31,3);snore(t,1,.16);t=C(31,5);strokes(t,5,.7,.16);quack(t+.6,2,.12)
ndl_(A(32)+.2,.5,.12);t=C(32,3);hollow(t,.16);stars(t+.2,5,.9,.07)
[paper(A(33)+.1+i*.3,.18) for i in range(3)];t=C(33,3);clunk(t+.1,.3);rumble(t+.15,.5,.2)
[put(clack(1.0+.05*(i%4)),A(34)+.1+i*.07,.16,-.4+.04*i) for i in range(20)];t=C(34,6);creak(t,.5,.22);bo(t+.3,240,.18)
sizz(A(35)+.1,1.0,.18);cur_(A(35)+.1,1.0,.14);t=C(35,3);fire(t,.8,.18)
# ===== scene 4: three suspects
drum(A(36),3,.15,.18);[(card(C(36,q)+.02,.24),board(C(36,q)+.12,.2)) for q in (2,4,5)]
bo(A(37),300,.22);t=C(37,3);creak(t,.4,.18);snore(t+.2,1,.18)
boxs(A(38)+.1,.18);t=C(38,2);sizz(t,.6,.14);t=C(38,5);windfx(t,1.0,.24)
put(bell(1480,.8,5),A(39)+.4,.2);clunk(A(39)+.4,.16);t=C(39,4);windfx(t,.8,.24);put(thump(220,140,.08,26),t+.3,.24)
hush(A(40)+.1,.8,.12);t=C(40,3);exh(t,.6,.16)
dash(A(41),.9,.26)
turn_(A(42),.28);t=C(42,3);[put(bell(1480+80*i,.4,9),t+i*.16,.14) for i in range(3)]
stamp(A(43)+.2,.28);paper(A(43)+.1,.2)
fire(A(44)+.1,1.0,.18);t=C(44,4);sw(t,0,.24);sad(t+.2,.12)
exh(A(45)+.1,.6,.14);t=C(45,3);ndl_(t,.5,.14)
stamp(A(46)+.2,.26);t=C(46,2);ding(t,.16)
clunk(A(47)+.1,.22);t=C(47,2);put(sweep(.3,[300,1800],.6,[.2,1]),t,.2);clunk(t+.2,.2)
[clunk(A(48)+.1+i*.16,.18-.02*i) for i in range(5)];door(C(48,3)+.1,.26);t=C(48,4);spin_(t+.1,.7,.18);ndl_(t+.2,.6,.18)
shiver(A(49)+.1,.7,.14);windfx(A(49),1.2,.14);t=C(49,4);shiver(t,.8,.18);windfx(t,.9,.22)
stamp(A(50)+.2,.26);t=C(50,3);sting(t,.18);zap(t+.1,3,.14)
bo(A(51),640,.2);cur_(A(51)+.1,.5,.14);t=C(51,3);stretch(t,.5,.2)
# ===== scene 5: nothing stops it
low(A(52),.6,.16);t=C(52,2);hollow(t,.18)
[put(thump(190,100,.1,20),C(53,3)+.02,.3),put(bell(1660,.7,6),C(53,4)+.02,.22),put(thump(110,60,.16,14),C(53,5)+.02,.36)];splash(C(53,6),.24)
squish(A(54)+.3,.2);t=C(54,3);clunk(t,.18);bo(t+.2,480,.18)
turn_(A(55),.26);t=C(55,2);sniff(t+.1,2,.18)
beam(A(56),1.0,.16);t=C(56,3);[beam(C(56,3+i),.35,.12,2*i) for i in range(3)];splash(C(56,5)+.1,.16)
bell1(C(57,2),.22);cur_(A(57)+.1,.6,.1);t=C(57,4);put(bell(2093,.9,6),t+.1,.22);ding(t+.3,.12)
hush(A(58)+.1,.7,.12);t=C(58,3);cur_(t,.6,.14);turn_(t+.3,.22)
clunk(A(59)+.1,.2);clunk(A(59)+.35,.2);t=C(59,3);fanf(t,.16);tw(t+.1,5,.7,.1)
rise(A(60),.5,.18);t=C(60,3);nails_(t,8,.2);clunk(t+.35,.24)
stamp(A(61)+.1,.2);clunk(A(61)+.1,.24);t=C(61,3);sting(t,.18)
bo(A(62),700,.22);t=C(62,2);nails_(t+.1,8,.2);sunw(t,.8,.16)
# ===== scene 6: the invisible circle
low(A(63),.6,.18);t=C(63,3);rings_(t,2,.16,.12);t=C(63,7);waves(t,1.1,.24)
stamp(A(64)+.2,.16);t=C(64,3);bubbles(t+.1,1.0,.2,6);bo(t+.3,260,.16)
clunk(A(65)+.2,.14);t=C(65,3);turn_(t,.28)
clunk(A(66)+.2,.14);t=C(66,3);turn_(t,.28)
swish(A(67)+.05,.2);swish(C(67,1),.2);t=C(67,3);[(bo(t+i*.45,480+60*(i%2),.16,.2),ding(t+i*.45,.08)) for i in range(4)]
low(A(68),.5,.18);t=C(68,1);flipfx(t+.1,.26)
dash(A(69),1.0,.28);t=C(69,4);boing2(t,3,.26,.18)
turn_(A(70)+.1,.28);t=C(70,5);stamp(t,.22);bo(t+.1,280,.18)
turn_(C(71,0),.18);turn_(C(71,2),.18);t=C(71,5);[put(bell(f,.4,8),t+.1+i*.42,.16) for i,f in enumerate((784,987.8,659.3))]
pops(A(72)+.1,9,.05,.18);t=C(72,3);[ding(t+.05+i*.09,.1) for i in range(8)]
sting(A(73),.14);t=C(73,1);[ndl_(t+.05+i*.06,.4,.09) for i in range(6)]
[ding(C(74,q),.2) for q in (1,3)];t=C(74,4);beads(t+.1,8,.16,.18)
rings_(A(75)+.1,4,.18,.2);t=C(75,2);rings_(t,3,.14,.18)
dash(A(76),1.1,.22);[rings_(A(76)+.2+i*.3,2,.08,.1) for i in range(4)];t=C(76,4);shrink(t+.1,.5,.14);hollow(t+.3,.12)
[bo(A(77)+.1+i*.4,500+80*i,.18,.25) for i in range(3)];t=C(77,5);ding(t,.18);tw(t,4,.5,.1)
put(sweep(1.0,[3600,5200,3000],.8,[.2,1,.2]),A(78)+.1,.18);t=C(78,3);[put(clack(2.2),t+.1+i*.045,.1,-.6+.06*i) for i in range(20)];rings_(t+.4,3,.16,.14)
t=A(79)+.45;splash(t,.3);[drip(t+.3+i*.2,.12) for i in range(4)];rings_(t+.1,3,.2,.12)
low(A(80),.7,.16);t=C(80,3);rings_(t-.1,3,.12,.14);t=C(80,6);big(t+.05,.3,(392,493.9,587.3,784))
cur_(A(81)+.1,.8,.12);bo(A(81)+.3,620,.18);rings_(A(81)+.6,2,.16,.1)
[rings_(A(82)+.1+i*.45,2,.1,.12) for i in range(4)];warm(A(82),1.0,.18)
# ===== scene 7: four pages, Paris
strokes(A(83)+.1,6,1.2,.2);t=C(83,3);[paper(t+i*.17,.2) for i in range(4)];t=C(83,6);flap(t,7,.18);whoosh(t,.22,.9)
paper(A(84)+.1,.2);t=C(84,2);[paper(t+.05+i*.12,.2) for i in range(6)];bo(t+.8,300,.16)
paper(A(85),.28);bo(A(85)+.1,700,.18);t=C(85,2);fanf(t,.14)
triad(A(86),.18);t=C(86,2);feet(t,4,.12,.14)
twang(A(87)+.2,.2,0,-.3);twang(A(87)+.45,.2,4,.3);t=C(87,2);sad(t+.1,.18);[put(thump(190,120,.06,26),t+.3+i*.16,.16) for i in range(3)]
dash(A(88),.9,.18);dash(A(88)+.12,.9,.16);t=C(88,5);rise(t,.45,.2);clunk(t+.45,.24)
dash(A(89),.5,.16);t=C(89,2);stretch(t,.5,.22);bo(t+.3,360,.16);t=C(89,3);feet(t,6,.15,.16);low(t+.1,.6,.12)
ticks(A(90)+.1,8,.2,.16);paper(A(90)+.5,.16);t=C(90,5);bo(t,260,.2);feet(t+.2,3,.18,.12)
servo(A(91)+.2,.7,.14);t=C(91,5);phone(t,4,.16);zap(t+.4,2,.12)
# ===== scene 8: the coil, the magnet with a switch, the motor
stretch(A(92)+.1,.5,.18);t=C(92,3);[creak(t+.05+i*.16,.14,.16) for i in range(6)]
[(put(sweep(.3,[500,1700,600],.6,[0,1,0]),A(93)+i*.3,.18),bo(A(93)+.15+i*.3,520+40*i,.12,.2)) for i in range(5)]
rings_(A(94)+.1,4,.24,.18);t=C(94,4);rise(t,.6,.2);rings_(t+.2,3,.12,.16)
t=C(95,2);iron(t+.1,.24);t=C(95,5);sunw(t,.9,.2);nails_(t+.1,9,.2)
t=C(96,3);sw(t,1,.36);nails_(t+.1,9,.24);t=C(96,4);sw(t,0,.36);nails_(t+.3,9,.16)
bo(A(97),280,.22);t=C(97,4);stamp(t,.28)
[put(bell(1500+200*i,.4,9),A(98)+.3+i*.25,.2) for i in range(3)];t=C(98,5);[put(bell(1300+110*((i*5)%9),.3,10),t+i*.05,.14,-.8+(i*.618%1.6)) for i in range(22)]
mag(A(99)+.05,.9,.2);servo(A(99)+.2,.8,.12);t=C(99,4);sw(t,0,.24);rumble(t+.4,.6,.36);[put(clack(.8+.2*(i%3)),t+.45+i*.07,.18) for i in range(5)]
sting(A(100),.14);t=C(100,2);spin_(t,.8,.2);ticks(t,3,.5,.2)
[(turn_(A(101)+i*.75,.18)) for i in range(3)];t=C(101,5);spin_(t,.9,.26);spin_(t+.4,.6,.2)
hum(A(102),1.0,.2);t=C(102,1);big(t+.1,.24,(392,493.9,587.3,784));t=C(102,3);spin_(t,.8,.18);bo(t+.4,520,.14)
windfx(A(103),.7,.24);t=C(103,2);put(pad([174.6,176,349],.6,.03,.1),t,.26);t=C(103,4);servo(t,.6,.2);ding(t+.5,.18);t=C(103,6);put(pad([110,111,220],.7,.1,.2),t,.24);whoosh(t,.24,.6)
bz(A(104)+.1,.9,.2);t=C(104,2);bz(t,.8,.2);spin_(t+.1,.7,.18)
bz(A(105)+.1,.6,.16);t=C(105,2);[(bo(t+i*.4,460+70*(i%3),.16,.2),bz(t+i*.4,.25,.12)) for i in range(4)]
# ===== scene 9: the two Hans Christians
feet(A(106),5,.1,.16);t=C(106,4);fanf(t,.14)
bo(A(107),620,.2);t=C(107,3);board(t+.1,.24);board(t+.35,.2)
bo(A(108),300,.14);t=C(108,3);bo(t,680,.16);t=C(108,6);book(t,.24);beads(t+.2,6,.12,.16)
quack(A(109)+.3,2,.14);sad(A(109)+.6,.16);t=C(109,4);feet(t+.1,4,.16,.18);drum(t+.1,4,.16,.12)
paper(A(110)+.1,.12);quack(A(110)+.5,2,.1);t=C(110,6);sad(t,.18);drips(t+.1,8,1.0,.16)
splash(A(111)+.1,.12);t=C(111,4);chime(t,(523.3,659.3,784,1046.5),.12);t=C(111,5);ndl_(t+.1,.6,.18);warm(t,.9,.18)
# ===== scene 10: why the north
sting(A(112),.14);t=C(112,3);turn_(t,.2);ndl_(t+.4,1.0,.16)
warm(A(113),.7,.22);t=C(113,2);triad(t,.18)
rumble(A(114)+.1,.8,.24);t=C(114,2);low(t,1.0,.24);bubbles(t+.4,1.0,.18,6)
rumble(A(115),1.0,.22);cur_(A(115)+.2,.9,.18);t=C(115,3);rings_(t,4,.2,.18);mag(t,1.0,.2)
bo(A(116),720,.24);t=C(116,3);sting(t,.14);chime(t+.1,(523.3,659.3,784,1046.5),.1)
feet(A(117)+.1,6,.18,.14);cur_(A(117)+.2,.9,.12);t=C(117,5);bo(t,560,.2);ndl_(t+.1,.6,.14)
clunk(A(118)+.1,.22);t=C(118,3);warm(t,1.0,.24);triad(t+.1,.16)
creak(A(119)+.1,.3,.12);t=C(119,2);ticks(t,4,.2,.2);put(clack(1.8),B(119)-.05,.34);put(sweep(.18,[5200,2400],.6,[1,.1]),B(119)-.03,.24)
# ===== a test at home
triad(A(120),.16);t=C(120,5);clunk(t+.05,.18);t=C(120,6);creak(t+.05,.25,.18);t=C(120,7);board(t+.05,.2)
sw(A(121)+.12,1,.32);turn_(A(121)+.2,.2);sw(min(A(121)+1.0,C(121,2)-.1),0,.28);t=C(121,2);sizz(t,.8,.2);fire(t+.2,.7,.14)
zap(A(122)+.05,4,.18);stamp(A(122)+.1,.24);t=C(122,5);stamp(t+.1,.22);dark(t,.8,.18)
# ===== scene 11: closed
[(paper(C(123,q)+.02,.2),board(C(123,q)+.5,.32)) for q in (0,3,5)]
dash(A(124),.6,.24);turn_(A(124)+.3,.22);t=C(124,2);rings_(t,4,.18,.2)
ndl_(A(125)+.2,.7,.18);t=C(125,4);creak(t,.6,.2);sunw(t+.2,1.0,.26);tw(t+.3,5,.8,.1)
[put(bell(1500+140*i,.4,9),A(126)+.1+i*.1,.16) for i in range(5)];t=C(126,4);feet(t,9,.08,.18);[put(bell(1400+110*((i*5)%9),.25,10),t+.05+i*.06,.12) for i in range(16)]
drum(A(127),3,.17,.2);t=C(127,1);book(t+.1,.36);big(t+.15,.3,(392,493.9,587.3,784));t=C(127,2);rings_(t,3,.16,.18);clunk(t+.5,.2)
low(A(128),.6,.16);t=C(128,5);rise(t,.7,.22);leaf(t+.3,.8,.18)
[pops(A(129)+.1+i*.16,1,.1,.24,480+60*i) for i in range(3)]
dark(A(130),1.0,.2);creak(A(130)+.2,.5,.12);t=C(130,3);[put(sweep(.9,[300,900,240],.8,[.1,1,.1]),t+i*.95,.24) for i in range(2)];strokes(t+.1,6,1.6,.12)
bo(A(131),700,.22);put(sweep(.9,[300,900,240],.8,[.1,1,.1]),A(131)+.3,.2);t=C(131,4);bo(t,420,.14);munch(t+.2,2,.14)
rumble(A(132),1.2,.34);t=C(132,4);fanf(t,.16)
stamp(A(133)+.1,.18);big(B(133)-.35,.3,(392,493.9,587.3,784))
spin_(A(134),.9,.24);spin_(A(134)+.8,.8,.22);bo(B(134)+.05,640,.2);spin_(B(134)+.1,.9,.16)

# ===== music
SC=[(0,'Spy_Glass',0,2),(3,'Comic_Hero',0,-1),(7,'Hidden_Agenda',0,2),(11,'Heroic_Age',0,1),(12,'Frost_Waltz',0,1),(16,'Hyperfun',0,-1),(19,'Scheming_Weasel_faster',0,-1),(23,'Investigations',0,2),(25,'Lightless_Dawn',0,2),(27,'Run_Amok',0,-1),(32,'Dreamy_Flashback',0,1),(34,'The_Builder',0,1),(36,'Sneaky_Snitch',0,1),(41,'Pixel_Peeker_Polka_-_faster',0,-1),(44,'Quirky_Dog',0,0),(47,'Monkeys_Spinning_Monkeys',0,0),(50,'Sneaky_Adventure',0,1),(52,'Magic_Escape_Room',0,1),(56,'Floating_Cities',0,2),(61,'Mischief_Maker',0,1),(63,'Midnight_Tale',0,1),(67,'Fairytale_Waltz',0,1),(71,'Perspectives',0,2),(75,'Fanfare_for_Space',0,1),(81,'Wallpaper',0,1),(83,'Gaslamp_Funworks',0,1),(87,'Merry_Go',0,0),(92,'Carefree',0,1),(96,'Hyperfun',30,-1),(100,'Run_Amok',30,-1),(106,'Wholesome',0,1),(109,'Bittersweet',0,2),(112,'Enchanted_Valley',0,2),(116,'Fluffing_a_Duck',0,0),(120,'Pamgaea',0,1),(123,'Heroic_Age',30,1),(128,'Dream_Catcher',0,1),(130,'Lightless_Dawn',20,2),(133,'Heroic_Age',0,1),(134,'Merry_Go',20,0)]
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
