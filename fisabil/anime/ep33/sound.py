# case 33 (al-Sufi and the little cloud): effects on every move + music scene by scene.   python ep33/sound.py TL.json VOICEDIR   (run inside ep33/)
# The voice of this case: glass stars, a slow breath in and out, the brass globe, the creak of the big telescope.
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
# ===== scene 1: who stopped the cloud?
gal_(A(0),1.0,.16);t=C(0,3);windfx(t,.8,.18);t=C(0,6);sting(t,.16)
bo(A(1),600,.2);t=C(1,2);[windfx(t+i*.35,.35,.24) for i in range(3)]
windfx(A(2),1.4,.28);t=C(2,3);swish(t,.18);t=C(2,6);ding(t,.16)
boxs(A(3)+.1,.24);t=C(3,3);servo(t,.8,.16);windfx(t,1.0,.24)
[paper(A(4)+.1+i*.16,.18) for i in range(4)];t=C(4,3);hollow(t,.16)
[paper(A(5)+.05+i*.08,.14) for i in range(9)];t=C(5,4);sting(t,.16)
bo(A(6),640,.18);t=C(6,2);tw(t,3,.5)
ticks(A(7)+.1,4,.3,.16);t=C(7,2);ticks(t,3,.3,.12)
exh(A(8),1.0,.2);t=C(8,1);globe(t+.1,.12)
sting(A(9),.16);bo(A(9)+.2,700,.2);t=C(9,2);ticks(t,5,.14,.18)
drum(A(10)+.1,3,.17,.2);t=C(10,3);fanf(t,.18)
fanf(A(11),.2);big(B(11)-.4,.36,(392,493.9,587.3,784))
# ===== scene 2: the roof in Isfahan
gal_(A(12),1.6,.2);t=C(12,3);triad(t+.2,.16);tw(t+.3,5,.8,.08)
tw(A(13)+.1,7,.8,.09);t=C(13,4);[bed(t+.1+i*.22,.2) for i in range(3)]
swish(A(14),.16);t=C(14,2);globe(t+.1,.2);bo(t+.5,520,.16)
globe(A(15),.24);t=C(15,3);tw(t,8,.9,.09)
fanf(A(16),.14);t=C(16,5);ding(t+.1,.18)
[(ding(A(17)+.2+i*.35,.1)) for i in range(4)];t=C(17,5);[paper(t+i*.12,.14) for i in range(4)]
bo(A(18),600,.22);t=C(18,2);hollow(t+.1,.16)
stamp(A(19)+.1,.18);t=C(19,3);[paper(t+.05+i*.18,.18) for i in range(5)];t=C(19,7);tw(t,4,.6,.1)
globe(A(20),.2);t=C(20,2);stamp(t+.1,.18);bo(t+.4,300,.16)
strokes(A(21)+.1,3,.5,.18);t=C(21,2);tw(t,4,.5,.1);t=C(21,4);swish(t,.16)
low(A(22),.6,.18);t=C(22,2);sad(t+.1,.16)
stars(A(23)+.05,12,1.6,.08);t=C(23,4);warm(t,.8,.22)
munch(A(24)+.1,3,.22);t=C(24,3);bo(t,560,.22);squish(t+.3,.16)
warm(A(25),.6,.18);t=C(25,2);stamp(t+.1,.16);ding(t+.3,.14)
# ===== scene 3: the fish that looks both ways
globe(A(26),.18);t=C(26,3);splash(t,.18);tw(t+.2,4,.5,.09)
bo(A(27),620,.2);t=C(27,2);[drip(t+.1+i*.2,.2) for i in range(3)];munch(t+.6,2,.14)
swish(A(28)+.2,.18);t=C(28,5);flipfx(t,.22)
globe(A(29),.2);stamp(C(29,2),.16);t=C(29,3);flipfx(t+.1,.22)
warm(A(30),.6,.18);t=C(30,2);globe(t,.18);t=C(30,6);gal_(t,1.0,.2)
plate(A(31)+.1,.22);t=C(31,4);ding(t,.18);t=C(31,7);flipfx(t,.2)
bo(A(32),700,.22);door(C(32,2),.22);t=C(32,4);feet(t,5,.1,.18);drum(t+.4,3,.14,.14)
stamp(A(33)+.1,.2);globe(A(33)+.1,.18);t=C(33,3);bo(t,300,.18);swish(t+.2,.14)
strokes(A(34)+.1,5,.9,.18);t=C(34,5);globe(t,.14);t=C(34,7);gal_(t,.8,.16)
[card(A(35)+.1+i*.11,.14) for i in range(9)];t=C(35,4);flipfx(t,.22)
paper(A(36)+.1,.26);t=C(36,5);[pen(t+i*.25,2,.2,.18) for i in range(4)];tw(t,5,1.0,.07)
strokes(A(37)+.1,4,.7,.18);t=C(37,3);bo(t,680,.2);fanf(t+.2,.14)
# ===== scene 4: honey, dust, or a cloud
sting(A(38)+.05,.18);t=C(38,2);ping(t,.18);t=C(38,5);hollow(t,.16)
bo(A(39),540,.2);t=C(39,2);honey(t,.22);squish(t+.4,.16)
drum(A(40),3,.15,.18);[(card(C(40,3+i)+.02,.24),board(C(40,3+i)+.12,.2)) for i in range(3)]
honey(A(41)+.1,.22);t=C(41,3);gal_(t,.8,.18)
splash(A(42)+.1,.26);drips(A(42)+.4,4,.6,.18);t=C(42,3);hollow(t,.16)
windfx(A(43),1.0,.26);t=C(43,2);[ding(t+.1+i*.28,.1) for i in range(5)]
ticks(A(44)+.1,5,.2,.16);t=C(44,3);bo(t,280,.22);sad(t+.3,.14)
swing(A(45),2,.12);gal_(A(45)+.1,1.0,.16);t=C(45,3);splash(t,.14);tw(t,4,.6,.08)
low(A(46),.6,.16);t=C(46,4);gal_(t,1.0,.22)
strokes(A(47)+.1,4,.7,.18);t=C(47,3);book(t+.1,.24)
[put(clack(1.7),A(48)+.1+i*.07,.14,-.3+.07*i) for i in range(9)];t=C(48,4);bo(t,600,.18);munch(t+.2,3,.18)
hollow(A(49),.18);t=C(49,3);tw(t,4,.6,.08);sad(t+.3,.12)
low(A(50),.7,.2);t=C(50,3);swish(t,.14)
strokes(A(51)+.1,5,.8,.18);t=C(51,4);book(t+.1,.26);tw(t+.4,5,.8,.09)
# ===== scene 5: the quarrel on the mountain
whoosh(A(52)+.1,.26,.9);[paper(A(52)+.3+i*.14,.14) for i in range(5)];t=C(52,4);gal_(t,1.0,.2);t=C(52,7);scope(t,.26)
scope(A(53),.2);t=C(53,4);icy(t,.18);shiver(t+.3,.7,.14)
swish(A(54),.16);t=C(54,2);fanf(t,.16);t=C(54,5);plate(t,.2);bo(t+.3,360,.16)
radar(A(55),.7,.12);t=C(55,3);tw(t,5,.7,.09)
scope(A(56),.2);t=C(56,3);crowd(t,1.0,.2);[stamp(t+.2+i*.28,.12) for i in range(3)]
stamp(A(57)+.1,.22);t=C(57,2);paper(t+.05,.26);fanf(t+.3,.12)
paper(A(58),.2);bo(A(58)+.2,640,.2);t=C(58,3);swish(t,.14);munch(t+.2,2,.16)
door(A(59)+.1,.2);t=C(59,4);bubbles(t,.9,.18);ticks(t+.1,6,.1,.12)
warm(A(60),.7,.2);t=C(60,3);whoosh(t,.22,.8);gal_(t+.2,.9,.18)
drum(A(61),3,.17,.18);t=C(61,2);hollow(t,.18);stretch(t+.4,.5,.12)
tape(A(62)+.1,.7,.24);t=C(62,3);feet(t,8,.08,.2);tape(t,.8,.18)
snap(A(63)+.15,.4);bo(A(63)+.2,260,.24);t=C(63,2);tw(t,3,.5,.08);sad(t+.2,.16)
# ===== scene 6: the lantern trick
fanf(A(64),.2);t=C(64,2);beam(t,1.1,.24)
lampon(A(65)+.1,.26);t=C(65,3);ding(t,.2);t=C(65,5);stretch(t,.6,.14);put(bell(1046.5,.8,5),t+.5,.1)
bo(A(66),680,.2);t=C(66,2);shrink(t,.4,.16);ding(C(66,4),.2)
stamp(A(67)+.1,.2);t=C(67,2);whoosh(t,.2,.6);t=C(67,5);shrink(t,.4,.2);bo(t+.3,820,.2)
sting(A(68)+.1,.18);bo(A(68)+.2,300,.18);t=C(68,2);sad(t+.1,.24)
swish(A(69),.16);t=C(69,3);rise(t,.8,.24);crank(t+.2,7,.08,.16)
low(A(70),.8,.2);t=C(70,5);warm(t,1.2,.28);ding(t+.2,.18)
# ===== scene 7: the stars that breathe
warp(A(71)+.05,1.1,.3);[plate(A(71)+.2+i*.17,.16) for i in range(5)];t=C(71,4);triad(t+.1,.16)
swish(A(72),.14);t=C(72,3);[plate(t+.1+i*.3,.12) for i in range(2)];t=C(72,5);[ding(t+i*.13,.08) for i in range(7)]
plate(A(73)+.1,.22);squish(A(73)+.2,.2);t=C(73,3);bo(t,520,.2)
ding(A(74)+.1,.2);t=C(74,2);shrink(t,.4,.2);t=C(74,4);stretch(t,.4,.18);ding(t+.3,.2)
inh(A(75)+.05,.6,.16);t=C(75,2);inh(t,.7,.26);t=C(75,3);exh(t,.8,.26)
globe(A(76),.12);warm(A(76),.6,.16);t=C(76,3);inh(t,.7,.26);t=C(76,5);exh(t,.7,.26)
stretch(A(77),.6,.18);bo(A(77)+.4,240,.22);t=C(77,3);munch(t+.1,4,.18)
sting(A(78)+.1,.14);t=C(78,4);fast(t,8,.13,.17)
inh(A(79)+.1,1.0,.26);exh(A(79)+1.2,1.1,.26)
inh(A(80),.6,.18);t=C(80,2);fast(t,6,.12,.15);t=C(80,4);ding(t+.05,.24);[put(clack(1.5+.2*i),t+.15+i*.1,.24) for i in range(3)]
swish(A(81),.14);put(thump(80,46,.3,8),A(81)+.5,.24);t=C(81,3);[put(sweep(.09,[1200,2300],.7,[.2,1,0]),t+i*.11,.18) for i in range(7)];t=C(81,5);snore(t,1,.22)
stars(A(82)+.05,14,1.3,.07);t=C(82,3);rise(t,.8,.24);ding(t+.7,.2)
swish(A(83),.14);shrink(A(83)+.2,.8,.16);t=C(83,4);tape(t,1.0,.24)
fanf(A(84),.2);t=C(84,2);tape(t,.9,.18);stars(t+.1,9,1.0,.08)
# ===== scene 8: the night of the plate
swish(A(85),.16);t=C(85,3);windfx(t,1.0,.2);[paper(t+.1+i*.25,.12) for i in range(4)];t=C(85,6);scope(t,.24)
scope(A(86),.18);ticks(A(86)+.6,6,.16,.16);t=C(86,3);ticks(t,8,.1,.12);plate(t+.9,.24)
bo(A(87),600,.18);t=C(87,3);ding(t,.12);gal_(t,.8,.16)
sting(A(88)+.05,.24);ding(A(88)+.2,.2);t=C(88,3);strokes(t,3,.4,.2)
hollow(A(89),.18);t=C(89,3);[plate(t+.05+i*.12,.16) for i in range(4)];swish(t+.3,.16)
plate(A(90)+.05,.24);ding(A(90)+.1,.2);t=C(90,2);plate(t,.22);shrink(t+.05,.35,.18);t=C(90,4);plate(t,.24);ding(t+.1,.24)
big(A(91),.3,(440,554.4,659.3,880));t=C(91,2);stretch(t,.4,.16);shrink(t+.5,.4,.16)
globe(A(92),.12);t=C(92,4);inh(t,.6,.26);t=C(92,5);exh(t,.7,.26)
fanf(A(93),.24);cheer(A(93)+.1,.7,.14);t=C(93,1);whoosh(t+.2,.2,.6);gal_(t+.3,.8,.18)
swish(A(94),.12);t=C(94,2);inh(t,.7,.2);exh(t+.8,.7,.2);t=C(94,5);[put(clack(1.4+.03*i),t+i*.045,.12,-.5+(i%8)/8) for i in range(31)]
low(A(95),.6,.16);t=C(95,3);rise(t,.8,.26);ding(t+.75,.22)
rise(A(96),.6,.2);warm(A(96)+.1,1.0,.24);t=C(96,2);boom(t+.1,.26)
hush(A(97)+.1,.5,.18);t=C(97,4);whisper(t,.7,.12);t=C(97,6);shrink(t,.8,.2)
bo(A(98),640,.2);t=C(98,3);feet(t,5,.13,.14);door(t+.7,.16)
drum(A(99)+.05,3,.17,.2);t=C(99,3);whoosh(t,.26,.9);gal_(t+.2,1.2,.26)
# ===== scene 9: the city of stars
stamp(C(100,1)+.2,.26);t=C(100,3);bubbles(t,.4,.14);stamp(t+.4,.26)
big(A(101),.44,(293.7,440,587.3,880));t=C(101,2);gal_(t,1.6,.3)
globe(A(102),.14);warm(A(102)+.1,.8,.18);t=C(102,4);bo(t,320,.16);stamp(t+.35,.22)
gal_(A(103),1.2,.24);stars(C(103,2),9,.9,.08);t=C(103,4);fanf(t,.22)
bo(A(104),700,.2);t=C(104,2);[ding(t+i*.11,.08) for i in range(9)]
stars(A(105)+.05,12,1.0,.09);t=C(105,2);[drip(t+i*.09,.12,-.4+.1*i) for i in range(8)];t=C(105,4);yawn(t+.1,.18)
paper(A(106)+.1,.24);t=C(106,2);flap(t,8,.2);windfx(t,.9,.16)
paper(A(107)+.05,.22);sting(A(107)+.4,.18);t=C(107,2);rumble(t,.7,.26);paper(t+.05,.32);paper(t+.25,.26)
warm(A(108),.6,.18);t=C(108,3);paper(t,.24);strokes(t+.3,5,.7,.2);fanf(t+.6,.12)
hollow(A(109),.18);t=C(109,2);ticks(t,5,.2,.18)
beam(A(110)+.05,1.0,.26);t=C(110,3);[ding(t+.1+i*.4,.13) for i in range(3)];beam(t,1.0,.16);t=C(110,6);[put(thump(76,46,.24,9),t+.1+i*.4,.3) for i in range(3)]
sting(A(111)+.05,.16);bo(A(111)+.1,720,.22);t=C(111,3);snore(t+.1,1,.2)
swish(A(112),.14);t=C(112,3);leaf(t,1.0,.18);gal_(t,.8,.14)
warm(A(113),1.0,.28);tw(A(113)+.1,5,.8,.1);t=C(113,4);[put(bell(f,.9,3),t+.1+i*.2,.14) for i,f in enumerate((440,554.4,659.3))]
book(A(114)+.1,.28);triad(A(114)+.4,.16);t=C(114,5);[board(t+.05+i*.13,.16) for i in range(6)];ding(t+.9,.18)
# ===== scene 10: is she coming?
shiver(A(115),.8,.18);t=C(115,3);low(t,.8,.24);t=C(115,5);rumble(t,.9,.26)
warm(A(116),.7,.2);board(A(116)+.4,.18);t=C(116,3);whoosh(t,.3,1.0);[put(clack(1.6+.05*i),t+i*.05,.12) for i in range(14)]
sting(A(117)+.05,.22);t=C(117,2);[boxs(t+i*.16,.22) for i in range(5)];bo(t+.5,480,.2)
swish(A(118),.14);t=C(118,3);phone(t,8,.16);[ding(t+.2+i*.12,.06) for i in range(8)]
bal(A(119)+.05,1.0,.24);t=C(119,3);whoosh(t,.2,.5);ding(t+.3,.14);t=C(119,5);whoosh(t,.24,.6)
yawn(A(120),.14);warm(A(120)+.1,.7,.18);t=C(120,3);[paper(t+i*.09,.14) for i in range(10)]
fanf(A(121),.18);t=C(121,3);munch(t+.1,5,.24);bubbles(t+.2,.5,.12)
# ===== scene 11: you can see her too
swish(A(122),.16);t=C(122,5);gal_(t,.9,.2);board(t+.2,.14)
leaf(A(123)+.1,.9,.2);t=C(123,2);owl(t+.2,.16);feet(t+.2,5,.18,.14);t=C(123,5);stretch(t,.8,.14);tw(t+.3,6,.8,.1)
[off(A(124)+.25+i*.3,.24) for i in range(3)];t=C(124,3);boom(t+.15,.34);[ding(t+.4+i*.12,.1) for i in range(5)]
warm(A(125),.7,.2);t=C(125,4);whoosh(t,.24,.8);gal_(t+.2,1.0,.24)
globe(A(126),.14);t=C(126,2);tw(t,5,.8,.09);beads(t+.2,5,.13,.14)
[(paper(C(127,q)+.02,.2),board(C(127,q)+.5,.32)) for q in (0,3,5)]
low(A(128),.6,.16);t=C(128,3);whoosh(t,.24,.6);t=C(128,5);shrink(t,.5,.16)
hum(A(129),.9,.12);t=C(129,2);put(sweep(1.0,[300,900,240],.8,[.1,1,.1]),t,.34)
strokes(A(130)+.1,4,.7,.18);t=C(130,3);strokes(t,6,1.0,.2);ding(t+1.0,.12)
globe(A(131),.2);t=C(131,5);bo(t,680,.18);ding(t+.2,.18)
drum(A(132),3,.17,.2);t=C(132,1);book(t+.1,.36);big(t+.15,.3,(392,493.9,587.3,784));t=C(132,3);inh(t,.6,.2);exh(t+.7,.7,.2)
[ding(A(133)+.1+i*.17,.13) for i in range(7)];t=C(133,3);gal_(t,1.0,.24);sad(t+.2,.14)
bo(A(134),620,.18);t=C(134,2);hollow(t,.16);servo(t+.3,.6,.1)
beads(A(135),5,.12,.2);fanf(A(135)+.4,.16)
dark(A(136),1.2,.2);t=C(136,3);needle(t+.4,1.0,.24);creak(t+.5,.5,.14)
bo(A(137),700,.22);needle(A(137)+.2,.6,.16);t=C(137,3);honey(t+.1,.24)
mag(A(138),1.2,.24);needle(A(138)+.2,.9,.18);t=C(138,5);fanf(t,.16)
stamp(A(139)+.1,.18);big(B(139)-.35,.3,(392,493.9,587.3,784))
windfx(A(140),1.0,.24);t=C(140,3);boing2(t,3,.26,.18);beads(B(140)+.1,5,.12,.14)

# ===== music
SC=[(0, 'Sneaky_Snitch', 0, 1), (2, 'Comic_Hero', 0, -1), (5, 'Floating_Cities', 0, 2), (8, 'Mischief_Maker', 0, 1), (11, 'Heroic_Age', 0, 1), (12, 'Ibn_Al-Noor', 0, 1), (18, 'Quirky_Dog', 0, 0), (21, 'Investigations', 0, 2), (24, 'Fluffing_a_Duck', 0, 0), (26, 'Spy_Glass', 0, 2), (29, 'Scheming_Weasel_faster', 0, -1), (32, 'Monkeys_Spinning_Monkeys', 0, 0), (34, 'The_Builder', 0, 1), (38, 'Hidden_Agenda', 0, 2), (42, 'Gaslamp_Funworks', 0, 1), (45, 'Dreamy_Flashback', 0, 1), (48, 'Wallpaper', 0, 1), (50, 'Bittersweet', 0, 2), (52, 'Fanfare_for_Space', 0, 1), (56, 'Run_Amok', 0, -1), (60, 'Enchanted_Valley', 0, 2), (62, 'Hyperfun', 0, -1), (64, 'Magic_Escape_Room', 0, 1), (69, 'Sneaky_Adventure', 0, 1), (71, 'Fairytale_Waltz', 0, 1), (76, 'Frost_Waltz', 0, 1), (78, 'Merry_Go', 0, 0), (82, 'Carefree', 0, 0), (85, 'Midnight_Tale', 0, 2), (88, 'Investigations', 16, 2), (91, 'Heroic_Age', 16, 1), (94, 'The_Builder', 16, 1), (97, 'Floating_Cities', 16, 2), (101, 'Fanfare_for_Space', 16, 1), (104, 'Fluffing_a_Duck', 16, 0), (106, 'Comic_Hero', 16, -1), (109, 'Dream_Catcher', 0, 2), (111, 'Quirky_Dog', 16, 0), (113, 'Desert_City', 0, 1), (115, 'Run_Amok', 16, -1), (118, 'Gaslamp_Funworks', 16, 1), (122, 'Enchanted_Valley', 16, 2), (124, 'Monkeys_Spinning_Monkeys', 16, 0), (125, 'Dreamy_Flashback', 16, 1), (127, 'Wholesome', 0, 1), (130, 'Ibn_Al-Noor', 16, 1), (133, 'Carefree', 16, 0), (136, 'Sneaky_Snitch', 16, 1), (139, 'Mischief_Maker', 16, 1)]
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
