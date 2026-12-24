# case 37 (Barry Marshall and the bent little one): effects on every move + music scene by scene.   python ep37/sound.py TL.json VOICEDIR   (run inside ep37/)
# The voice of this case: bubbles in a cup, a kneading stomach, tails that whirr like a small boat, the soft slam of folders, foam.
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
def beat(t,n=4,st=.2,g=.2): [put(sweep(st*.9,[360,900,300],.9,[.1,1,.1]),t+i*st,g*(1 if i%2==0 else .8),-.25+.5*(i%2)) for i in range(n)]      # a big slow wing
def glide(t,d=1.2,g=.24): put(sweep(d,[500,1500,1900,1100],.55,[.1,1,.8,.1]),t,g);put(pad([392,493.9,587.3],d,.3,.5),t,g*.6)
def feather(t,g=.14): put(sweep(.6,[2400,3300,2000],.4,[0,1,0]),t,g);put(bell(1760,.5,7),t+.3,g*.5)
def cabin(t,g=.22): put(bell(880,1.1,3.4),t,g);put(bell(698.5,1.3,3.2),t+.32,g)
def click(t,n=1,st=.28,g=.3): [(put(clack(1.7),t+i*st,g),put(clack(1.1),t+i*st+.05,g*.7)) for i in range(n)]
def bill(t,n=6,st=.075,g=.22): [put(clack(1.25+.12*(i%3)),t+i*st,g*(.7+.3*(i%2)),.1) for i in range(n)]
def thunder(t,g=.4): put(thump(64,38,.9,3),t,g);put(sweep(1.0,[200,420,120],1.1,[.2,1,.1]),t,g*.7);[put(clack(.35+.05*(i%3)),t+.1+i*.09,g*.35,-.4+(i*.618%.8)) for i in range(7)]
def tumble(t,n=5,d=1.0,g=.22): [(put(sweep(.16,[500,1700,500],.8,[0,1,0]),t+i*d/n,g,-.4+.8*(i%2)),bo(t+i*d/n+.05,300+50*(i%3),g*.5,.14)) for i in range(n)]
def hay(t,g=.34): put(thump(120,60,.22,12),t,g);put(sweep(.5,[1200,2600,700],1.1,[1,.6,.05]),t,g*.8);bo(t+.12,240,g*.5,.4)
def quill(t,n=5,d=.8,g=.18): strokes(t,n,d,g)
def snip(t,n=2,g=.22): [(put(clack(1.9),t+i*.2,g),put(sweep(.06,[2600,4000],.5,[.4,1]),t+i*.2-.05,g*.5)) for i in range(n)]
def germ(t,n=4,g=.2): bub(t,n,.09,g);put(chirp(420,760,.16,4),t+.05,g*.5)
def foam(t,d=1.2,g=.2): put(sweep(d,[900,2600,1800],1.0,[.2,1,.4]),t,g);[put(pop(520+70*(i%9)),t+d*(i*.618%1),g*(.35+.25*(i%3)/2),-.5+(i*.38%1)) for i in range(int(d*16))]
def motor(t,d=1.0,g=.14): [put(thump(120,84,.05,40),t+i*.052,g*(1+.4*(i%2))) for i in range(int(d/.052))];put(sweep(d,[300,520,420],.8,[.3,1,.6]),t,g*.7)
def dough(t,n=3,st=.34,g=.22): [(squish(t+i*st,g*.8),put(thump(120,70,.16,14),t+i*st+.05,g)) for i in range(n)]
def burn(t,d=.9,g=.14): sizz(t,d,g);dark(t,d,g*1.1)
def canary(t,n=3,g=.12): [put(chirp(2300+200*(i%2),3000,.1,8),t+i*.16,g,.3) for i in range(n)]
def stat(t,d=.6,g=.08): put(sweep(d,[3000,5200,3600],1.4,[.5,1,.4]),t,g)
# ===== scene 1: the doctor and the cup
bub(A(0)+.05,5,.12,.2);t=C(0,3);rise(t-.1,.5,.2);germ(t+.1,6,.2)
sniff(A(1)+.05,2,.2);t=C(1,2);wv(t,.9,.18);bo(t+.4,420,.18)
germ(A(2)+.05,8,.18);t=C(2,3);cheer(t,.7,.16);hops(t+.1,6,.8,.2)
pops(A(3)+.05,12,.06,.14);t=C(3,2);bz(t,1.0,.12);bo(t+.5,700,.16)
door(A(4)+.02,.3);feet(A(4)+.1,5,.1,.22);t=C(4,3);sting(t,.2)
gulp(A(5)+.1,.34);gulp(A(5)+.5,.3);t=C(5,2);bub(t,8,.12,.22);whoosh(t+.2,.2,.7)
ping(A(6)+.05,.2);t=C(6,2);dash(t,.5,.24);board(t+.4,.26);bo(t+.5,300,.18)
low(A(7)+.02,.7,.2);t=C(7,1);germ(t,6,.2);fanf(t+.3,.16);door(t+.1,.16)
hush(A(8)+.05,.5,.14);t=C(8,2);bub(t,4,.14,.2);bo(t+.3,240,.2)
gulp(A(9)+.3,.26);t=C(9,3);[door(t+i*.3,.24) for i in range(3)]
heart(A(10)+.05,1,.8,.34);t=C(10,3);hollow(t,.2);radar(t+.2,1.0,.12)
stamp(A(11)+.1,.2);big(B(11)-.35,.3,(392,493.9,587.3,784))
# ===== scene 2: Perth and the crying stomach
chime(A(12)+.05,(523.3,659.3,784,1046.5),.16);waves(A(12)+.3,1.4,.18);t=C(12,6);phone(t,3,.12);snap(t+.6,.18);click(t+1.0,2,.24,.18)
carh(A(13)+.1,.14);hops(A(13)+.2,6,1.5,.3);t=C(13,3);rush(t,.8,.26)
hollow(A(14)+.05,.14);t=C(14,3);burn(t,.9,.16);bo(t+.1,820,.16)
squish(A(15)+.05,.2);sad(A(15)+.3,.16);t=C(15,3);burn(t,1.0,.16);ticks(t+.2,3,.34,.12)
drip(A(16)+.05,.2);sad(A(16)+.2,.14);t=C(16,2);fire(t,.8,.18);ping(t+.4,.16)
tag(A(17)+.4,.24);low(A(17)+.1,.5,.2);t=C(17,4);pops(t,16,.055,.14)
dough(A(18)+.05,3,.34,.24);t=C(18,4);dough(t,3,.3,.22);corns(t+.2,8,.8,.16)
[(put(pop(470+50*i),A(19)+.25+i*.16,.18),plate(A(19)+.27+i*.16,.08)) for i in range(10)]
sizz(A(20)+.05,.8,.16);t=C(20,3);munch(t,4,.26);iron(t+.1,.22)
bo(A(21)+.05,520,.18);t=C(21,2);bub(t,4,.16,.18);sizz(t+.2,.7,.1)
squish(A(22)+.05,.22);chime(A(22)+.3,(523.3,659.3,784),.14);t=C(22,3);[bo(t+i*.3,430+60*i,.15) for i in range(4)]
rush(A(23)+.05,.5,.22);t=C(23,4);sting(t,.18);feet(t+.1,5,.1,.18)
# ===== scene 3: the chief and his list
book(A(24)+.05,.3);t=C(24,2);[card(t+i*.24,.24) for i in range(3)]
ping(A(25)+.05,.16);t=C(25,3);paper(t,.24);[clunk(t+.15+i*.1,.1) for i in range(5)]
drum(A(26)+.02,3,.17,.24);t=C(26,3);shiver(t,.8,.14);bo(t+.2,640,.16)
shiver(A(27)+.05,1.0,.12);t=C(27,4);shiver(t,.8,.14);twist(t+.05,1.0,.2)
drum(A(28)+.02,3,.17,.24);t=C(28,3);fire(t,.9,.2);bub(t+.2,5,.14,.16)
drips(A(29)+.05,4,.8,.2);sad(A(29)+.1,.14);t=C(29,2);drips(t,7,1.2,.18);bo(t+.7,360,.16)
sizz(A(30)+.05,.8,.16);snap(A(30)+.2,.18);t=C(30,3);paper(t,.22);stamp(t+.35,.4)
wheel(A(31)+.05,1.1,.16);servo(A(31)+.2,.4,.12);t=C(31,3);bo(t,620,.2);sizz(t+.1,.6,.12)
ticks(A(32)+.05,3,.3,.14);hollow(A(32)+.3,.16)
warm(A(33)+.02,.8,.2);t=C(33,1);pour(t,.6,.16);gulp(t+.6,.2);t=C(33,3);beadn(t,5,.6,.18);gulp(t+.7,.24)
breath(A(34)+.05,.9,.22);chime(A(34)+.3,(659.3,830.6,987.8),.12);t=C(34,2);sting(t,.2);burn(t+.1,.8,.16)
[bo(A(35)+.05+i*.36,360+40*i,.16) for i in range(4)];t=C(35,4);stat(t,.5,.1);yawn(t+.4,.18);munch(t+.9,3,.14)
ticks(A(36)+.1,4,.3,.16);t=C(36,5);feet(t,6,.1,.18);hollow(t+.2,.18);germ(t+.4,3,.14)
# ===== scene 4: the man in the basement
low(A(37)+.02,.9,.22);feet(A(37)+.2,7,.13,.14);t=C(37,3);lampon(t,.2);scope(t+.2,.2)
board(A(38)+.05,.22);t=C(38,3);turn_(t,.2);germ(t+.3,4,.16)
turn_(A(39)+.02,.2);[squish(A(39)+.3+i*.22,.12) for i in range(3)];t=C(39,3);plate(t+.05,.24);germ(t+.2,4,.18);bo(t+.5,560,.14)
germ(A(40)+.05,5,.18);t=C(40,2);lampon(t+.05,.2);warm(t,.9,.2);creak(t+.3,.3,.12)
board(A(41)+.03,.3);t=C(41,2);splash(t,.22);bub(t+.2,6,.13,.18);bo(t+.5,480,.14)
[card(A(42)+.05+i*.2,.2) for i in range(7)];t=C(42,5);[(put(pop(520+40*i),t+i*.12,.18)) for i in range(7)]
sad(A(43)+.05,.16);drip(A(43)+.7,.16)
feet(A(44)+.02,5,.1,.18);board(A(44)+.5,.2);t=C(44,3);[ping(t+i*.17,.12,-.5+.25*i) for i in range(5)]
fanf(A(45)+.05,.18);hops(A(45)+.4,2,.6,.16);t=C(45,3);[put(pop(460+30*i),t+i*.07,.16) for i in range(12)]
count(A(46)+.05,1.1,.16);t=C(46,4);book(t,.26);quill(t+.2,6,.9,.2)
tape(A(47)+.05,.7,.18);low(A(47)+.6,.6,.16);t=C(47,5);[put(pop(480+34*i),t+i*.06,.17) for i in range(12)];chime(t+.8,(523.3,659.3,784),.14)
[put(pop(470+30*i),A(48)+.1+i*.1,.16) for i in range(9)];hollow(A(48)+1.1,.12)
turn_(A(49)+.05,.2);pads(A(49)+.2,5,.18,.16);t=C(49,3);[card(t+i*.16,.22) for i in range(4)];ping(t+.7,.18)
board(A(50)+.03,.26);t=C(50,3);feet(t,5,.12,.18);door(t+.6,.22);hollow(t+.7,.16)
# ===== scene 5: the dishes and the holiday
swish(A(51)+.05,.26);t=C(51,3);plate(t,.24);germ(t+.2,4,.16)
squish(A(52)+.05,.18);t=C(52,1);door(t,.22);warm(t+.1,.9,.2);t=C(52,2);hollow(t,.18);bo(t+.5,300,.14)
munch(A(53)+.05,3,.18);bo(A(53)+.6,340,.18)
[clunk(A(54)+.1+i*.3,.18) for i in range(3)];t=C(54,3);[card(t+i*.24,.22) for i in range(2)]
carh(A(55)+.05,.14);rush(A(55)+.4,.8,.2);t=C(55,4);[(card(t+i*.17,.18),put(pop(520+40*i),t+i*.17+.08,.12)) for i in range(5)]
waves(A(56)+.02,1.4,.22);bo(A(56)+.3,560,.16);t=C(56,3);chime(t,(659.3,830.6,987.8),.16);turn_(t+.3,.18)
door(A(57)+.05,.3);beam(A(57)+.3,.8,.16);t=C(57,3);chime(t,(523.3,659.3,784,1046.5),.2);stars(t+.1,7,.8,.1)
yawn(A(58)+.05,.18);germ(A(58)+.4,3,.14);t=C(58,4);[squish(t+i*.42,.12) for i in range(3)];low(t,.9,.14)
ticks(A(59)+.05,4,.3,.18);t=C(59,3);germ(t,8,.18);sand_(t+.2,3,.14)
clunk(A(60)+.05,.28);ping(A(60)+.3,.18);t=C(60,2);sizz(t,.8,.12);hollow(t+.3,.16)
# ===== scene 6: the questioning
lampon(A(61)+.05,.24);creak(A(61)+.3,.5,.16);t=C(61,3);drip(t,.18);sting(t+.2,.16)
sizz(A(62)+.05,.7,.12);motor(A(62)+.1,.8,.12);t=C(62,4);squish(t,.22);hush(t+.3,.6,.14)
motor(A(63)+.05,.9,.2);t=C(63,2);motor(t,1.3,.22);waves(t+.1,1.1,.18)
twist(A(64)+.05,.9,.2);t=C(64,3);creak(t,.4,.22);creak(t+.4,.4,.24);board(t+.85,.22)
hush(A(65)+.05,.6,.16);bo(A(65)+.4,640,.14);t=C(65,3);breath(t,.9,.24);drips(t+.2,6,.9,.14)
sizz(A(66)+.05,.5,.14);shrink(A(66)+.6,.7,.2);sad(A(66)+1.0,.12)
tag(A(67)+.3,.24);breath(A(67)+.1,.8,.16);t=C(67,3);wheel(t,1.0,.18);[clunk(t+.1+i*.26,.14) for i in range(3)];ding(t+.9,.16)
sniff(A(68)+.05,2,.22);bo(A(68)+.6,460,.16);t=C(68,3);brus(t,3,.26,.24);bub(t+.5,4,.14,.14)
rumble(A(69)+.02,.7,.24);stones(A(69)+.2,6,.8,.2);t=C(69,3);twist(t,.8,.16);stones(t+.3,5,.7,.18)
sizz(A(70)+.05,.7,.18);glide(A(70)+.1,.7,.16);t=C(70,4);snap(t,.2);sad(t+.3,.16)
door(A(71)+.1,.3);creak(A(71)+.2,.5,.22);t=C(71,5);feet(t,4,.1,.18);sizz(t+.2,.6,.14)
bo(A(72)+.05,380,.18);warm(A(72)+.1,.8,.14);t=C(72,3);hollow(t,.2);ticks(t+.2,3,.3,.12)
# ===== scene 7: nobody believes them
feet(A(73)+.05,9,.11,.2);clunk(A(73)+.5,.16);t=C(73,3);[put(pop(430+34*(i%7)),t+i*.05,.09) for i in range(12)];lampon(t+.1,.14)
turn_(A(74)+.05,.18);t=C(74,3);cheer(t,.9,.18);[bo(t+i*.22,420+50*(i%3),.13) for i in range(4)]
letter(A(75)+.05,.24);swish(A(75)+.5,.2);t=C(75,5);door(t,.3);paper(t+.2,.24);bo(t+.4,300,.2);sad(t+.6,.14)
card(A(76)+.4,.24);bo(A(76)+.8,560,.14)
[card(A(77)+.05+i*.13,.16) for i in range(6)];t=C(77,3);servo(t,.6,.16);ding(t+.7,.24)
heart(A(78)+.05,1,.8,.3);t=C(78,3);germ(t,5,.18);squish(t+.5,.16)
door(A(79)+.05,.22);feet(A(79)+.3,4,.14,.16);t=C(79,3);[squish(t+i*.24,.1) for i in range(3)];bo(t+.6,420,.14)
hush(A(80)+.05,.7,.16);bo(A(80)+.5,260,.18);t=C(80,3);feet(t,10,.07,.2);clunk(t+.7,.18)
fanf(A(81)+.05,.2);t=C(81,3);glide(t,.7,.2);ping(t+.4,.24)
ticks(A(82)+.05,4,.24,.12);hush(A(82)+.2,.7,.14);t=C(82,3);hush(t,.7,.16);plate(t+.3,.12);bo(t+.6,320,.14)
bell1(A(83)+.05,.22);[put(pop(500+50*i),A(83)+.3+i*.12,.16) for i in range(4)];t=C(83,3);plate(t,.2);bo(t+.3,620,.18)
# ===== scene 8: the volunteer
radar(A(84)+.05,1.0,.14);ping(A(84)+.5,.16);t=C(84,3);chime(t,(523.3,659.3,784,1046.5),.2);stars(t+.1,6,.7,.09)
gulp(A(85)+.1,.34);gulp(A(85)+.45,.32);gulp(A(85)+.8,.28);t=C(85,3);creak(t,.4,.2);ticks(t+.2,5,.3,.18)
canary(A(86)+.05,3,.12);warm(A(86)+.1,.9,.18);t=C(86,3);snore(t,1,.18);germ(t+.6,4,.12)
bo(A(87)+.05,520,.18);board(A(87)+.2,.18);t=C(87,2);sw(t,1,.2);t=C(87,4);chime(t,(659.3,830.6,987.8,1318.5),.18);clunk(t+.2,.18)
[card(A(88)+.05+i*.2,.24) for i in range(3)];t=C(88,3);canary(t,5,.14);flap(t,6,.18);wv(t+.2,.9,.14)
sniff(A(89)+.05,2,.24);t=C(89,3);wv(t,.9,.18);bo(t+.4,300,.18)
sniff(A(90)+.05,1,.18);t=C(90,2);put(sweep(.18,[2600,3800],1.0,[.4,1]),t+.05,.2);put(sweep(.18,[2600,3800],1.0,[.4,1]),t+.35,.2);chime(t+.5,(659.3,987.8),.14)
rumble(A(91)+.05,.8,.26);bub(A(91)+.3,5,.14,.2);t=C(91,4);feet(t,11,.075,.24);door(t+.85,.3)
bo(A(92)+.05,340,.2);fanf(A(92)+.3,.16);t=C(92,4);brus(t,4,.26,.24);burn(t+.2,.9,.14)
[card(A(93)+.05+i*.11,.18) for i in range(10)];t=C(93,4);radar(t,.9,.16);stat(t+.1,.5,.07)
sting(A(94)+.05,.24);burn(A(94)+.1,.7,.18);t=C(94,2);germ(t,12,.2);hops(t+.1,7,.8,.18)
chime(A(95)+.05,(523.3,659.3,784),.14);t=C(95,1);door(t+.2,.24);t=C(95,3);bo(t,260,.24);burn(t,.7,.16)
fanf(A(96)+.05,.24);cheer(A(96)+.2,.7,.18);t=C(96,3);turn_(t,.2);germ(t+.2,4,.18)
bo(A(97)+.05,480,.18);t=C(97,3);[card(t+i*.2,.22) for i in range(4)];ping(t+.9,.18)
gulp(A(98)+.2,.26);beadn(A(98)+.05,3,.2,.14);t=C(98,3);feet(t,9,.09,.2);door(t+.8,.24);breath(t+.9,.6,.16)
# ===== scene 9: does it hold for everybody
hollow(A(99)+.05,.16);t=C(99,4);turn_(t,.18);burn(t+.1,.7,.14);ping(t+.5,.14)
stamp(A(100)+.1,.36);sting(A(100)+.15,.18);t=C(100,3);chime(t,(523.3,659.3,784,1046.5),.16);feet(t+.1,3,.14,.14)
book(A(101)+.05,.24);bo(A(101)+.5,320,.16)
ping(A(102)+.05,.18);t=C(102,3);[(creak(t+i*.2,.16,.1),beadn(t+.05+i*.2,2,.1,.12)) for i in range(4)]
hops(A(103)+.05,7,1.0,.2);feet(A(103)+.1,8,.12,.12);t=C(103,3);[put(pop(500+44*i),t+i*.05,.16) for i in range(12)];cheer(t+.4,.8,.16)
[card(A(104)+.05+i*.09,.14) for i in range(14)];t=C(104,3);chime(t,(523.3,659.3,784,1046.5),.2);stars(t+.1,7,.9,.1)
click(A(105)+.05,1,.2,.3);off(A(105)+.1,.2);cheer(A(105)+.3,.9,.22);fanf(A(105)+.4,.16)
cheer(A(106)+.05,.5,.16);shiver(A(106)+.2,.5,.12);t=C(106,3);shiver(t,.9,.16);bo(t+.3,640,.14)
warm(A(107)+.05,.9,.18);t=C(107,5);iron(t,.2);door(t+.2,.22);cheer(t+.3,.6,.14)
sad(A(108)+.05,.14);leaf(A(108)+.4,.7,.16);bo(A(108)+.9,420,.16)
beadn(A(109)+.05,3,.4,.2);bo(A(109)+.5,300,.18);sad(A(109)+.8,.12);t=C(109,6);chime(t,(659.3,830.6,987.8),.16)
rise(A(110)+.05,.6,.18);ping(A(110)+.6,.18);t=C(110,5);exh(t,1.0,.24);stretch(t+.1,1.0,.18)
stretch(A(111)+.05,.7,.2);bo(A(111)+.6,700,.16);t=C(111,2);[put(pop(480+60*i),t+i*.13,.18) for i in range(5)]
gulp(A(112)+.2,.26);tag(A(112)+.4,.18);t=C(112,2);motor(t,.9,.14);bub(t,9,.1,.22);t=C(112,5);exh(t,.9,.22);bub(t+.2,5,.14,.12)
sting(A(113)+.05,.2);bub(A(113)+.1,9,.13,.2);sad(A(113)+.8,.12)
# ===== scene 10: the prize
leaf(A(114)+.05,1.0,.16);ticks(A(114)+.1,6,.16,.12);t=C(114,4);fanf(t,.28);cheer(t+.3,1.2,.24);stars(t+.3,8,1.0,.1)
drum(A(115)+.02,3,.17,.16);t=C(115,2);bo(t,300,.2)
sting(A(116)+.05,.18);stamp(A(116)+.3,.2);t=C(116,2);stat(t,.4,.08);[bo(t+i*.24,420+50*i,.14) for i in range(3)]
drips(A(117)+.05,5,.8,.16);feet(A(117)+.8,8,.09,.22);door(A(117)+1.5,.22)
feet(A(118)+.05,9,.12,.16);bo(A(118)+.4,520,.16);t=C(118,4);turn_(t,.2);germ(t+.2,6,.18)
hollow(A(119)+.05,.18);t=C(119,2);waves(t,1.4,.24);bo(t+.5,460,.12)
# ===== scene 11: the kitchen trick
triad(A(120)+.05,.18);t=C(120,3);pour(t,1.1,.24);t=C(120,6);plate(t+.1,.2);sand_(t+.7,3,.18);bub(t+1.0,5,.09,.16)
foam(A(121)+.03,1.0,.24);bo(A(121)+.2,620,.14);t=C(121,2);foam(t,1.2,.26);squish(t+.4,.18);dash(t+.3,.5,.16)
sizz(A(122)+.05,.6,.14);foam(A(122)+.6,.8,.16);chime(A(122)+1.0,(523.3,659.3),.14);t=C(122,4);breath(t,.8,.2);germ(t+.3,5,.16)
yawn(A(123)+.05,.2);foam(A(123)+.4,.8,.12);bo(A(123)+.9,280,.14)
[board(A(124)+.05+i*.2,.2) for i in range(3)];t=C(124,3);feet(t-.05,5,.09,.18);ping(t+.5,.24);sting(t+.55,.16)
sad(A(125)+.05,.16);clunk(A(125)+.5,.16);t=C(125,2);warm(t,1.0,.24);yawn(t+.3,.14)
stamp(A(126)+.1,.26);t=C(126,2);bo(t,300,.22);clunk(t+.3,.3);board(t+.6,.3)
[put(pop(470+40*i),A(127)+.1+i*.12,.16) for i in range(8)];scope(A(127)+.2,.14)
bo(A(128)+.05,420,.2);bub(A(128)+.3,3,.14,.14);fanf(A(128)+.6,.18)
sniff(A(129)+.02,2,.22);dash(A(129)+.4,.7,.22);feet(A(129)+.4,10,.08,.2)
# ===== scene 12: closed
book(A(130)+.15,.3);stamp(A(130)+.6,.4);big(A(130)+.62,.28,(392,493.9,587.3,784));t=C(130,2);gulp(t+.4,.28);cheer(t+.5,.8,.2)
hollow(A(131)+.05,.16);t=C(131,5);put(pop(560),t+.02,.2);bub(t+.1,4,.12,.14);feet(t+.5,4,.12,.12);bo(t+.9,300,.14)
feet(A(132)+.05,12,.08,.22);bo(A(132)+.1,640,.16);creak(A(132)+.02,.3,.16);t=C(132,4);chime(t,(659.3,987.8),.14)
[put(pop(480+60*i),A(133)+.08+i*.13,.2) for i in range(6)];ping(A(133)+.9,.16)
paper(A(134)+.05,.24);dark(A(134)+.1,.9,.18);t=C(134,3);fire(t,1.0,.22);crackle(t,1.0,.18);t=C(134,5);creak(t,.4,.22);clunk(t+.35,.28);crackle(t,.8,.12)
hollow(A(135)+.05,.2);[breath(A(135)+.2+i*.4,.4,.12) for i in range(3)];bo(A(135)+.8,560,.14)
triad(A(136)+.05,.2);canary(A(136)+.6,3,.1)
stamp(A(137)+.1,.18);big(B(137)-.35,.3,(392,493.9,587.3,784))
[clunk(A(138)+.02+i*.16,.24) for i in range(3)];germ(A(138)+.5,4,.18);canary(B(138)+.2,2,.08);[clunk(B(138)+.7+i*.16,.2) for i in range(2)]

# ===== music
SC=[(0,'Hyperfun',0,-1),(4,'Run_Amok',0,-1),(7,'Sneaky_Snitch',0,1),(11,'Heroic_Age',0,1),(12,'Carefree',0,0),(14,'Bittersweet',0,1),(17,'Investigations',0,1),(20,'Mischief_Maker',0,0),(24,'Scheming_Weasel_faster',0,0),(28,'Fluffing_a_Duck',0,0),(33,'Quirky_Dog',0,0),(36,'Hidden_Agenda',0,2),(38,'Magic_Escape_Room',0,1),(41,'Monkeys_Spinning_Monkeys',0,-1),(44,'The_Builder',0,0),(47,'Pamgaea',0,0),(51,'Gaslamp_Funworks',0,0),(55,'Carefree',30,0),(57,'Enchanted_Valley',0,1),(60,'Sneaky_Adventure',0,0),(62,'Secret_of_Tiki_Island',0,1),(65,'Perspectives',0,1),(69,'Lightless_Dawn',0,2),(73,'Wallpaper',0,0),(75,'Bittersweet',30,1),(78,'Investigations',30,1),(81,'Comic_Hero',0,-1),(84,'Heroic_Age',30,0),(86,'Merry_Go',0,0),(88,'Pixel_Peeker_Polka_-_faster',0,-1),(91,'Run_Amok',25,-1),(93,'Hidden_Agenda',30,1),(96,'Fanfare_for_Space',0,0),(99,'Dreamy_Flashback',0,1),(102,'Wholesome',0,0),(105,'Fluffing_a_Duck',25,0),(109,'Fairytale_Waltz',0,0),(112,'The_Builder',30,0),(114,'Fanfare_for_Space',30,0),(115,'Scheming_Weasel_faster',25,0),(118,'Dream_Catcher',0,1),(120,'Hyperfun',30,-1),(124,'Magic_Escape_Room',30,1),(127,'Wholesome',30,0),(130,'Comic_Hero',25,-1),(131,'Pixel_Peeker_Polka_-_faster',25,-1),(134,'Midnight_Tale',0,1),(136,'Heroic_Age',45,0),(138,'Sneaky_Snitch',30,1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
