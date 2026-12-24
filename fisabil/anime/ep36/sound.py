# case 36 (Abbas ibn Firnas and the missing tail): effects on every move + music scene by scene.   python ep36/sound.py TL.json VOICEDIR   (run inside ep36/)
# The voice of this case: wings that beat, long gliding breaths of air, the soft bill of the stork, seat-belt chimes, thunder from a copper sheet.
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
# ===== scene 1: a man in feathers on a hill
cheer(A(0)+.05,.9,.2);t=C(0,3);beat(t,4,.22,.2)
bo(A(1)+.05,620,.18);feather(A(1)+.4,.16);t=C(1,3);rise(t,.8,.22);windfx(t+.3,.8,.16)
fanf(A(2)+.05,.2);t=C(2,4);ticks(t,6,.12,.18);ding(t+.8,.2)
[board(A(3)+.3+i*.3,.16) for i in range(3)];t=C(3,4);bo(t,300,.22);shiver(t+.3,.6,.14)
[put(pop(480+80*i),C(4,i)+.05,.26) for i in range(3)];t=C(4,3);feet(t,6,.09,.2);whoosh(t+.5,.34,.7);glide(t+.8,.9,.2)
cheer(A(5)+.02,1.1,.22);t=C(5,2);glide(t,1.1,.24);stars(t+.2,6,.8,.08)
glide(A(6)+.05,1.2,.22);t=C(6,5);brus(t,4,.2,.2);bo(t+.5,680,.14)
hollow(A(7),.18);t=C(7,2);low(t,.7,.22)
bo(A(8),420,.2);t=C(8,3);hollow(t,.16);tick(t+.2,4,.22,.2)
glide(A(9)+.05,.8,.22);t=C(9,3);low(t,.4,.24);hay(t+.5,.36)
drum(A(10),3,.17,.3);t=C(10,3);boom(t,.32);feather(t+.5,.16)
stamp(A(11)+.1,.24);t=B(11)+.12;fanf(t+.1,.24);beat(t+.3,5,.24,.26);feather(t+1.2,.16);chime(t+1.9,(523.3,659.3,784,1046.5),.16)
# ===== scene 2: the house with a sky inside
warm(A(12)+.05,1.0,.22);t=C(12,3);spin_(t,1.3,.18);t=C(12,8);ding(t,.2)
[board(A(13)+.1+i*.2,.2) for i in range(3)];t=C(13,3);creak(t,.5,.2)
door(A(14)+.05,.2);t=C(14,1);zap(t+.2,3,.16);thunder(t+.4,.34)
zap(A(15)+.1,2,.14);bo(A(15)+.5,660,.2);t=C(15,3);thunder(t,.42)
stars(A(16)+.1,8,1.2,.1);t=C(16,3);crank(t,7,.1,.18);thunder(t+.8,.24);chime(t+.3,(659.3,830.6,987.8,1318.5),.14)
stars(A(17)+.05,8,1.0,.1);t=C(17,2);drips(t,4,.8,.18);flipfx(t+.4,.16)
drips(A(18)+.1,6,1.0,.24);ding(A(18)+1.0,.16);t=C(18,4);fire(t,.7,.18);plate(t+.7,.24)
plate(A(19)+.05,.22);t=C(19,3);sand_(t,2,.2);bo(t+.7,560,.18)
crank(A(20)+.1,5,.1,.18);t=C(20,2);quill(t,4,.5,.2);t=C(20,3);chime(t,(523.3,659.3,784,1046.5),.16)
fanf(A(21)+.05,.2);t=C(21,3);bo(t,340,.24);hay(t+.4,.24)
creak(A(22)+.05,.6,.22);bo(A(22)+.4,240,.2);t=C(22,2);sting(t+.2,.16)
paper(A(23)+.05,.24);spin_(A(23)+.2,.8,.16);t=C(23,4);hollow(t,.16)
# ===== scene 3: the flight, told again
brus(A(24)+.05,4,.2,.18);[feather(A(24)+.2+i*.25,.12) for i in range(3)];t=C(24,3);stretch(t,.7,.24);beat(t+.6,3,.2,.24)
bell1(A(25)+.05,.2);bell1(A(25)+.5,.18);t=C(25,4);cheer(t,1.0,.24);feet(t,9,.09,.16)
coin(A(26)+.2,4,.12,.24);t=C(26,2);boxs(t+.1,.2);ding(t+.4,.2)
drum(A(27),2,.2,.2);t=C(27,1);feet(t,8,.08,.24);t=C(27,2);bo(t,520,.24);t=C(27,3);glide(t,1.0,.28)
airw(A(28)+.05,.9,.2);t=C(28,2);low(t,.7,.22);bo(t+.3,260,.2)
glide(A(29)+.05,1.1,.22);t=C(29,3);rise(t,.7,.24);t=C(29,6);airw(t,.7,.18);ding(t+.3,.18)
glide(A(30)+.05,.9,.22);t=C(30,3);stretch(t,.8,.2);t=C(30,5);low(t,.7,.2);ping(t+.6,.18)
glide(A(31)+.05,1.1,.22);t=C(31,3);feet(t+.1,12,.07,.12);[put(pop(700+60*i),t+.3+i*.12,.16) for i in range(4)]
rise(A(32)+.1,.8,.24);t=C(32,3);rush(t,1.0,.34);sting(t+.3,.16)
bo(A(33)+.05,360,.18);t=C(33,3);low(t,.6,.2);hop(t+.4,0,.18)
tape(A(34)+.05,.4,.14);t=C(34,3);hollow(t,.18)
stretch(A(35)+.1,.8,.24);beat(A(35)+.5,3,.2,.18);t=C(35,5);flipfx(t,.28);rush(t+.1,.6,.2)
hay(A(36)+.1,.4);t=C(36,3);bo(t,300,.2);feet(t+.2,4,.16,.14)
# ===== scene 4: three suspects
[(paper(C(37,q)+.02,.2),board(C(37,q)+.25,.28)) for q in (3,4,5)];sting(A(37),.18)
airw(A(38)+.02,.8,.2);bo(A(38)+.3,520,.14);t=C(38,3);windfx(t,.9,.22)
dark(A(39),.8,.2);t=C(39,1);whoosh(t,.22,.5)
bo(A(40),440,.18);t=C(40,3);ding(t+.2,.18);t=C(40,5);flap(t,6,.2)
strokes(A(41)+.05,3,.5,.18);t=C(41,2);flap(t,5,.22);flap(t+.9,5,.22)
flap(A(42)+.05,4,.2);feather(A(42)+.5,.2);t=C(42,3);bed(t+.2,.2);ding(t+.5,.2)
triad(A(43)+.05,.18);t=C(43,3);airw(t,.9,.22);t=C(43,5);wheel(t,1.0,.2);creak(t+.1,.6,.16)
feather(A(44)+.05,.18);t=C(44,3);plate(t,.18);hollow(t+.3,.14)
bo(A(45),700,.22);t=C(45,2);boxs(t+.1,.2);feather(t+.4,.16)
[feather(A(46)+.05+i*.09,.07) for i in range(10)];t=C(46,3);ticks(t,3,.3,.16);hollow(t+.5,.14)
chime(A(47),(659.3,830.6,987.8),.16);t=C(47,1);snap(t+.5,.18);t=C(47,3);beat(t,5,.15,.2);[put(chirp(1500+200*i,1900+160*i,.12,5),t+.3+i*.2,.12,-.4+.4*i) for i in range(3)]
beat(A(48)+.05,4,.18,.18);bed(A(48)+.8,.16);t=C(48,3);ding(t+.2,.24);stamp(t+.5,.2)
strokes(A(49)+.05,4,.8,.16);t=C(49,2);[put(clack(.9),t+i*.22,.26) for i in range(3)]
glide(A(50)+.05,1.0,.22);t=C(50,4);stamp(t+.2,.26);ding(t+.4,.2)
[ding(A(51)+.15+i*.3,.18) for i in range(3)];t=C(51,3);hollow(t,.18)
hush(A(52)+.05,.8,.16);t=C(52,3);sting(t,.2);heart(t+.2,2,.6,.28)
bo(A(53),560,.18);t=C(53,2);hollow(t,.14);t=C(53,4);tick(t,3,.2,.18)
ding(A(54)+.1,.18);t=C(54,1);rise(t,.8,.26);bill(t+.7,6,.07,.2)
# ===== scene 5: the expert
cabin(A(55)+.02,.24);t=C(55,2);bill(t,7,.07,.2);t=C(55,5);click(t+.1,3,.26,.28)
whisper(A(56)+.05,.9,.12);t=C(56,2);put(sweep(1.0,[400,1600,1200],.6,[.1,1,.2]),t,.18);bo(t+.5,600,.14)
beat(A(57)+.05,4,.22,.22);t=C(57,4);bed(t+.3,.2);t=C(57,7);bo(t,640,.2);[creak(t+.3+i*.3,.24,.14) for i in range(3)]
cabin(A(58)+.05,.16);t=C(58,3);stretch(t+.2,1.0,.18)
lampon(A(59)+.05,.22);rise(A(59)+.2,.7,.22)
bo(A(60),620,.2);put(pop(560),A(60)+.4,.2)
lampon(A(61)+.05,.22);stretch(A(61)+.2,.7,.24);beat(A(61)+.7,2,.24,.24)
bo(A(62),660,.2);beat(A(62)+.3,3,.14,.18)
lampon(A(63)+.05,.22);t=C(63,2);[put(bell(587.3*2**(i/12*2),.4,8),t+i*.07,.14,-.4+.13*i) for i in range(7)];t=C(63,5);glide(t,.8,.18);bed(t+.8,.2);ding(t+.9,.18)
hollow(A(64)+.05,.22);t=C(64,1);bo(t+.2,320,.16)
hush(A(65)+.05,.6,.14);t=C(65,2);drum(t,3,.2,.22);heart(t+.6,1,.6,.24)
spin_(A(66)+.05,1.0,.2);t=C(66,3);sad(t,.22);feather(t+.6,.14)
[board(C(67,q)+.1,.24) for q in (0,2)];t=C(67,4);sting(t,.22);boom(t+.2,.4)
stamp(A(68)+.05,.24);low(A(68)+.3,.9,.26);t=C(68,2);hollow(t+.2,.2)
bo(A(69),700,.22);t=C(69,2);purr(t+.1,1.0,.16);hush(t+.3,.6,.12);put(bell(784,.9,4),t+.8,.12)
# ===== scene 6: the tail is questioned
door(A(70)+.05,.2);bo(A(70)+.4,760,.18);t=C(70,4);feet(t,4,.1,.12);bo(t+.4,820,.14)
sting(A(71)+.05,.2);t=C(71,3);stamp(t+.2,.26);heart(t+.5,1,.6,.24)
sad(A(72)+.05,.2);t=C(72,3);ticks(t,6,.24,.2);put(sweep(1.4,[400,1100,500],.5,[0,1,0]),t,.16);drip(t+1.4,.14)
bo(A(73),540,.18);t=C(73,2);ping(t,.18)
fanf(A(74)+.05,.16);[put(pop(520+80*i),A(74)+.3+i*.2,.2) for i in range(2)];t=C(74,2);creak(t+.1,.6,.18);swing(t+.4,2,.16);ding(t+1.0,.18)
paper(A(75)+.05,.28);t=C(75,2);snip(t,3,.2);paper(t+.6,.24);t=C(75,6);hollow(t,.16)
tumble(A(76)+.05,5,.9,.24);t=C(76,2);[put(thump(90,54,.16,14),t+i*.2,.24,(-1)**i*.3) for i in range(6)];waves(t,1.1,.16)
paper(A(77)+.05,.24);t=C(77,3);put(pop(640),t+.2,.24);ping(t+.4,.2)
glide(A(78)+.05,1.1,.26);t=C(78,3);waves(t,1.2,.18);glide(t+.2,1.0,.18)
low(A(79)+.1,.6,.22);t=C(79,3);airw(t,.7,.2);t=C(79,5);rise(t,.5,.22);ding(t+.6,.2)
bo(A(80),560,.18);t=C(80,3);stretch(t+.1,.6,.18);[put(clack(.9),t+.7+i*.12,.16) for i in range(3)]
drum(A(81),3,.17,.24);t=C(81,2);glide(t,.7,.18);bed(t+.6,.18)
glide(A(82)+.05,.9,.2);t=C(82,2);[put(bell(587.3*2**(i/12*2),.4,8),t+i*.07,.14,-.4+.13*i) for i in range(7)];t=C(82,5);beat(t,2,.26,.24);bed(t+.7,.2);cabin(t+.8,.14)
stretch(A(83)+.05,.6,.2);t=C(83,3);low(t,.5,.24);hay(t+.6,.26)
chime(A(84),(523.3,659.3,784,1046.5),.16);t=C(84,4);purr(t,.6,.14);stars(t,5,.7,.08)
bill(A(85)+.05,5,.08,.2);t=C(85,3);tape(t+.1,.7,.24);ding(t+.9,.16)
bo(A(86)+.05,520,.2);t=C(86,2);chime(t,(659.3,830.6,987.8,1318.5),.18);stars(t+.1,4,.5,.08)
# ===== scene 7: the witness who does not like him
paper(A(87)+.05,.2);t=C(87,3);flap(t,5,.14);hollow(t+.3,.16)
book(A(88)+.05,.28);t=C(88,3);[put(bell(523.3*2**((i%5)*2/12),.5,6),t+i*.16,.15,-.5+i*.12) for i in range(9)];quill(t+1.2,5,.8,.2)
feet(A(89)+.05,9,.1,.2);t=C(89,2);door(t,.24);yawn(t+.3,.2);ticks(t+.2,3,.3,.12)
sting(A(90)+.05,.18);t=C(90,3);shrink(t,.5,.16);ping(t+.5,.2)
bo(A(91),260,.24);t=C(91,3);put(clack(.6),t+.3,.26);creak(t+.4,.4,.2);board(t+.9,.24)
fanf(A(92)+.05,.18);t=C(92,4);quill(t,6,.9,.24);bo(t+.7,460,.16)
bo(A(93)+.05,540,.2);t=C(93,2);thunder(t,.3);bo(t+.4,420,.16);t=C(93,4);beat(t,5,.14,.2);cheer(t+.3,.9,.22)
sting(A(94)+.05,.2);t=C(94,3);paper(t,.24);ping(t+.4,.22)
quill(A(95)+.05,3,.5,.2);t=C(95,3);glide(t,1.0,.32);whoosh(t+.2,.28,.6);t=C(95,6);hush(t,.5,.14);feather(t+.3,.18);bo(t+.8,360,.12)
put(pop(500),A(96)+.4,.26);t=C(96,2);flap(t,7,.22);put(chirp(500,980,.4,3),t,.16)
cheer(A(97)+.02,.9,.24);t=C(97,2);stamp(t+.1,.24);fanf(t+.3,.2)
[bed(A(98)+.05+i*.1,.1) for i in range(5)];t=C(98,2);creak(t,.5,.2);low(t+.1,.5,.26);stamp(t+.6,.26)
quill(A(99)+.05,7,1.0,.28);t=C(99,2);paper(t,.24);feet(t+.2,7,.11,.2);door(t+1.0,.24)
lampon(A(100)+.05,.18);t=C(100,3);[paper(t+i*.35,.16) for i in range(3)];warm(t,1.0,.18)
# ===== scene 8: the same mistake again
spin_(A(101)+.05,1.2,.18);t=C(101,5);rainfx(t,1.0,.1);[put(chirp(330,280,.26,5),t+.2+i*.5,.14,-.4+.6*i) for i in range(2)]
fanf(A(102)+.05,.18);t=C(102,2);tent(t,.7,.22);snap(t+.5,.18);t=C(102,5);beat(t,3,.18,.26)
bo(A(103),600,.18);t=C(103,2);hollow(t,.18);ticks(t+.3,2,.3,.14)
hollow(A(104)+.05,.16);t=C(104,2);cat(t+.1,.22);bo(t+.6,420,.14)
glide(A(105)+.05,1.3,.28);ticks(A(105)+.2,9,.13,.14);t=C(105,4);rush(t,.5,.26);splash(t+.75,.36);quack(t+1.0,3,.2);drips(t+1.1,5,.7,.2)
wheel(A(106)+.05,1.0,.14);creak(A(106)+.2,.4,.2);t=C(106,2);sad(t,.18);creak(t+.5,.4,.18)
bo(A(107),700,.24);t=C(107,2);paper(t,.18);ping(t+.4,.2)
[(paper(C(108,q)+.02,.16),board(C(108,q)+.2,.26)) for q in (0,2)];snap(C(108,2)+.4,.22);t=C(108,3);hollow(t,.16)
letter(A(109)+.05,.2);squish(A(109)+.5,.14);t=C(109,3);whoosh(t,.24,.6);spin_(t+.3,1.0,.18);t=C(109,7);spin_(t-.2,.7,.2);board(t+.6,.26)
# ===== scene 9: the tail gets its invitation
strokes(A(110)+.05,3,.5,.16);t=C(110,3);feet(t,5,.1,.14);glide(t+.4,1.0,.26);t=C(110,6);creak(t,.3,.14);creak(t+.4,.3,.14);ding(t+.7,.2)
letter(A(111)+.05,.26);bo(A(111)+.5,780,.2);t=C(111,3);fanf(t,.24);stars(t+.1,7,.8,.1)
put(sweep(1.6,[300,1500,900],.6,[.1,1,.2]),A(112)+.05,.24);t=C(112,2);ping(t,.18);t=C(112,4);stamp(t+.2,.32);cabin(t+.5,.14)
servo(A(113)+.1,.5,.18);t=C(113,3);servo(t,.5,.2);rise(t,.6,.2);t=C(113,5);servo(t+.1,.5,.2);low(t+.1,.6,.2)
bo(A(114),620,.16);t=C(114,2);hollow(t,.18)
glide(A(115)+.05,1.2,.28);t=C(115,2);robo(t,6,.18);creak(t+.5,.3,.12);robo(t+.9,6,.16)
bo(A(116),520,.18);t=C(116,3);triad(t,.16);t=C(116,5);carh(t,.12);whoosh(t+.2,.32,.8);cheer(t+.3,.9,.16)
cheer(A(117)+.05,1.0,.22);t=C(117,3);sad(t,.18);bo(t+.5,340,.16)
# ===== scene 10: try it with a straw
triad(A(118)+.05,.18);t=C(118,3);put(pop(640),t+.1,.26);t=C(118,5);paper(t,.24);paper(t+.25,.2);ding(t+.6,.18)
whoosh(A(119)+.05,.26,.45);t=C(119,3);tumble(t-.3,5,.9,.24);[put(clack(1.4),t+.7+i*.1,.2) for i in range(3)]
paper(A(120)+.05,.2);t=C(120,2);squish(t,.18);squish(t+.5,.18);ping(t+1.0,.18);t=C(120,5);whoosh(t,.3,.5)
glide(A(121)+.02,.7,.3);t=C(121,2);bed(t+.25,.34);fanf(t+.4,.22);cheer(t+.5,.8,.2)
glide(A(122)+.05,.9,.22);t=C(122,4);bo(t,380,.18);t=C(122,6);board(t,.3);sting(t+.1,.18)
ding(A(123)+.05,.16);t=C(123,3);creak(t,.5,.22);bed(t+.4,.2);breath(t+.6,.8,.22)
# ===== scene 11: closed
drum(A(124),3,.17,.24);t=C(124,3);rise(t-.2,.6,.22);boom(t+.4,.32);chime(t+.7,(523.3,659.3,784,1046.5),.18)
sad(A(125)+.05,.16);t=C(125,2);letter(t+.2,.24);bo(t+.7,700,.16)
warm(A(126)+.05,1.0,.24);t=C(126,4);[glide(t+i*.42,.6,.14+.03*i) for i in range(4)];put(sweep(1.0,[300,1500,900],.6,[.1,1,.2]),t+1.5,.2)
carh(A(127)+.2,.1);triad(A(127)+.5,.18);t=C(127,6);stars(t,8,1.0,.1);gal_(t,1.4,.24)
hop(A(128)+.1,0,.2);hop(A(128)+.7,1,.2);t=C(128,3);hollow(t,.2);bo(t+.5,760,.16)
drum(A(129),3,.17,.22);t=C(129,1);book(t+.1,.36);big(t+.15,.3,(392,493.9,587.3,784));t=C(129,2);lampon(t+.1,.22);hollow(t+.6,.22);feather(t+1.2,.18)
hollow(A(130)+.05,.16);t=C(130,3);ticks(t,3,.3,.16);t=C(130,6);rainfx(t,1.3,.2);drips(t+.1,6,1.0,.2)
bo(A(131),640,.18);t=C(131,2);put(sweep(.7,[500,2200,1600],1.0,[.2,1,.3]),t,.26);t=C(131,4);splash(t,.26);drips(t+.2,5,.9,.24)
[(flap(A(132)+.05+i*.2,3,.14),put(pop(480+60*i),A(132)+.25+i*.2,.2)) for i in range(4)]
dark(A(133),1.0,.2);t=C(133,3);sting(t,.2);t=C(133,4);bub(t,4,.12,.22);gulp(t+.6,.34)
gulp(A(134)+.1,.3);bo(A(134)+.6,560,.2);t=C(134,2);bub(t,6,.13,.2);bo(t+.5,760,.14)
bub(A(135)+.05,5,.16,.16);t=C(135,2);hollow(t,.2);bo(t+.5,300,.18)
stamp(A(136)+.1,.18);big(B(136)-.35,.3,(392,493.9,587.3,784))
cabin(A(137)+.02,.24);t=C(137,2);bed(t+.2,.22);bill(t+.5,5,.08,.18);t=C(137,4);click(t,3,.24,.24);[put(chirp(1500+200*i,1900+160*i,.12,5),t+.8+i*.18,.14,-.4+.4*i) for i in range(3)];cabin(B(137)+.05,.18)

# ===== music
SC=[(0,'Comic_Hero',0,-1),(4,'Hyperfun',0,-1),(7,'Spy_Glass',0,2),(9,'Sneaky_Snitch',0,1),(11,'Heroic_Age',0,1),(12,'Desert_City',0,1),(16,'Dreamy_Flashback',0,1),(20,'Gaslamp_Funworks',0,1),(22,'Investigations',0,2),(24,'Ibn_Al-Noor',0,1),(28,'Floating_Cities',0,2),(32,'Run_Amok',0,-1),(37,'Hidden_Agenda',0,2),(41,'Carefree',0,0),(44,'Fairytale_Waltz',0,1),(49,'The_Builder',0,1),(52,'Lightless_Dawn',0,2),(55,'Wallpaper',0,1),(59,'Merry_Go',0,0),(64,'Mischief_Maker',0,1),(67,'Magic_Escape_Room',0,1),(70,'Quirky_Dog',0,0),(75,'Pixel_Peeker_Polka_-_faster',0,-1),(78,'Dream_Catcher',0,2),(81,'Wholesome',0,1),(87,'Midnight_Tale',0,2),(91,'Scheming_Weasel_faster',0,-1),(95,'Perspectives',0,2),(97,'Fluffing_a_Duck',0,0),(101,'Enchanted_Valley',0,2),(105,'Sneaky_Adventure',0,1),(109,'Bittersweet',0,1),(110,'Fanfare_for_Space',0,1),(115,'Secret_of_Tiki_Island',0,1),(118,'Monkeys_Spinning_Monkeys',0,0),(124,'Pamgaea',0,1),(127,'Frost_Waltz',0,1),(129,'Heroic_Age',30,1),(133,'Hidden_Agenda',30,2),(136,'Comic_Hero',20,-1)]
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
