# case 28 (Erasto Mpemba, who stole the first place?): effects on every move + music scene by scene.   python ep28/sound.py TL.json VOICEDIR   (run inside ep28/)
# The voice of this case: glass clinks and ice crackle for the cold cup, bubbling for the hot one, the hum and the soft door of an old fridge.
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

def glass(t,k=0,g=.2,p=0): put(bell(1318.5*2**(k/12),.7,6),t,g,p);put(bell(2637*2**(k/12),.35,10),t+.004,g*.3,p)
def ice(t,n=6,d=.6,g=.16): [put(bell(2093+190*((i*5)%7),.22,13),t+i*d/n,g*(.6+.4*(i%2)),-.5+(i*.618%1)) for i in range(n)];[put(clack(2.2+.2*(i%3)),t+i*d/n+.02,g*.6) for i in range(n)]
def bub(t,d=.8,g=.18): [put(chirp(300+90*((i*3)%5),620+110*((i*3)%5),.06,12),t+i*.075,g*(.6+.4*(i%2)),-.4+(i*.618%.8)) for i in range(max(2,int(d/.075)))]
def fridge(t,d=1.0,g=.16): put(pad([98,147,196],d,.15,.3),t,g);[put(thump(96,80,.05,30),t+i*.09,g*.35) for i in range(int(d/.09))]
def fdoor(t,g=.28): put(thump(130,66,.18,14),t,g);put(sweep(.22,[900,300],.8,[.6,1,0]),t-.05,g*.6);glass(t+.05,-5,g*.3)
def creakd(t,g=.16): creak(t,.45,g)
def sip(t,g=.14): put(chirp(500,1100,.22,5),t,g)
def slip(t,g=.2): put(chirp(1100,420,.35,3),t,g);put(sweep(.35,[2400,900],.6,[.3,1,0]),t,g*.6)
def cheer(t,d=1.0,g=.2): crowd(t,d,g);[put(bell((784,987.8,1174.7)[i%3],.3,9),t+i*.12,g*.4,-.5+.2*i) for i in range(5)]
def laughs(t,d=1.0,g=.2): crowd(t,d,g);[bo(t+i*.13,460+70*(i%4),g*.45,.14) for i in range(int(d/.13))]
def feet(t,n,st=.1,g=.2): [put(clack(.95+.2*(i%2)),t+i*st,g*(1 if i%2==0 else .7),(-1)**i*.2) for i in range(n)]
def car(t,d=1.6,g=.2): put(pad([87.3,110,130.8],d,.2,.4),t,g);[put(thump(120,70,.05,24),t+i*.11,g*.6) for i in range(int(d/.11))]
def bz(t,d=1.0,g=.12): put(pad([233.1,235.5,466.2],d,.08,.2),t,g);[put(bell(1318.5+80*(i%2),.1,20),t+i*.07,g*.25) for i in range(int(d/.07))]
def bell1(t,g=.24): put(bell(880,1.0,4),t,g);put(bell(1760,.5,8),t,g*.4)

# ===== scene 1: two cups go into a fridge
creakd(.1,.16);feet(.2,8,.13,.18);t=C(0,3);glass(t,-3,.24);ice(t+.1,4,.4,.12);t=C(0,5);bub(t,.9,.22);bo(t+.1,520,.14)
glass(A(1)+.05,0,.2);bub(A(1)+.1,.5,.16);t=C(1,1);sting(t,.18);bo(t,640,.16)
bo(A(2),760,.2);t=C(2,2);triad(t,.18)
ice(A(3),4,.4,.12);glass(A(3)+.1,-5,.2);t=C(3,5);whoosh(t,.28,.45);feet(t+.1,6,.08,.16);slip(t+.4,.16)
fanf(A(4),.26);cheer(A(4)+.3,1.0,.16);t=C(4,3);breath(t,.4,.2);breath(t+.5,.4,.2);bub(t,.6,.12)
stamp(A(5)+.05,.28);t=C(5,2);feet(t,10,.1,.2);whoosh(t+.2,.2,.6);bell1(t+.7,.14)
cheer(A(6),1.0,.16);feet(A(6),9,.1,.18);t=C(6,5);chime(t,(587.3,740,880),.2);boom(t+.05,.22);[ping(t+.4+i*.1,.1,-.4+.2*i) for i in range(5)]
creakd(A(7),.18);fridge(A(7),1.0,.12);t=C(7,4);laughs(t,1.4,.26)
warm(A(8),.8,.2);t=C(8,1);sting(t+.1,.12)
bo(A(9),660,.18);t=C(9,2);ice(t,4,.4,.12);t=C(9,4);triad(t,.22);munch(t+.4,3,.18)
suspect(A(10));t=C(10,3);lampon(t,.2);bub(t+.1,.7,.18)
fanf(A(11),.2);t=C(11,3);big(t+.5,.34,(392,493.9,587.3,784))
# ===== scene 2: the scene of the crime
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));glass(A(12)-1.0,0,.16);windfx(A(12),1.0,.2);ice(A(12)+.3,5,.6,.1);t=C(12,5);fdoor(t-.02,.3);off(t+.05,.2);shiver(t+.3,.7,.12)
fridge(A(13),.9,.2);bo(A(13)+.1,330,.14);t=C(13,2);[tick(t+i*.25,2,.2,.12) for i in range(3)]
bo(A(14),720,.18);t=C(14,1);tick(t,5,.7,.16)
low(A(15),.5,.2);t=C(15,2);creakd(t,.16);t=C(15,4);fdoor(t-.03,.36);off(t+.04,.24);[pops(t+.4+i*.14,1,.1,.18,520+90*i) for i in range(4)]
bo(A(16),420,.16);t=C(16,2);snore(t,1,.2)
lampon(A(17),.2);ice(A(17)+.1,4,.4,.1);t=C(17,4);rise(t-.1,.7,.18);ping(t+.7,.18)
bub(A(18),.6,.18);t=C(18,1);rise(t-.2,.8,.24);t=C(18,4);bub(t,1.2,.26);fire(t,1.0,.18)
feet(A(19),10,.12,.18);t=C(19,5);whoosh(t,.22,.5);feet(t,6,.09,.16);bo(t+.4,560,.14)
bo(A(20),600,.18);glass(A(20)+.3,-3,.14);t=C(20,4);sad(t,.2)
sad(A(21),.18);[drip(A(21)+.2+i*.17,.12,-.5+.2*i) for i in range(6)];t=C(21,5);ice(t-.03,8,.35,.24);put(clack(2.0),t,.3)
hollow(A(22),.18);t=C(22,2);feet(t-.3,12,.11,.18);t=C(22,3);sting(t,.12)
fanf(A(23),.2);t=C(23,4);put(pad([110,138.6,164.8],1.6,.15,.5),t,.22);whoosh(t,.22,.8)
# ===== scene 3: the school in the hills
big(A(24),.24,(293.7,392,493.9,587.3));t=C(24,1);crowd(t,.8,.12);feet(t,8,.13,.12);bell1(t+.3,.14);t=C(24,4);[paper(t+i*.13,.14) for i in range(7)]
crowd(A(25),.9,.16);[put(clack(.8),A(25)+.2+i*.2,.16,-.5+.2*i) for i in range(6)];t=C(25,2);triad(t,.16)
bo(A(26),760,.2);[bo(A(26)+.3+i*.2,560+60*i,.1,.16) for i in range(4)];t=C(26,4);bell1(t,.14)
warm(A(27),.6,.18);t=C(27,2);board(t+.1,.24);t=C(27,5);drip(t,.18);glass(t+.1,-7,.14)
bub(A(28),1.0,.26);fire(A(28),.8,.14);t=C(28,2);pour(t,.8,.16);[put(bell(2400+120*(i%5),.12,18),t+i*.05,.08) for i in range(14)];t=C(28,4);tick(t,7,1.0,.2)
sad(A(29),.16);tick(A(29)+.2,6,1.0,.16);t=C(29,1);bo(t,280,.2,.5)
creakd(A(30),.16);[put(clack(1.0+.1*i),A(30)+.2+i*.12,.18) for i in range(8)];t=C(30,3);feet(t,12,.1,.2);bo(t+.5,360,.14)
low(A(31),.4,.16);t=C(31,1);snap(t+.1,.2);t=C(31,5);whoosh(t,.18,.35);board(t+.35,.26);t=C(31,7);bo(t,680,.18)
[put(clack(1.0+.1*i),A(32)+.1+i*.07,.14) for i in range(7)];ping(A(32)+.6,.22);t=C(32,3);bub(t,1.1,.28);sting(t+.1,.14)
whoosh(A(33),.18,.4);board(A(33)+.4,.3);bub(A(33)+.45,.5,.16);t=C(33,2);fanf(t,.2)
creak(A(34),.6,.22);fridge(A(34)+.1,.8,.2);t=C(34,3);boom(t,.24);fire(t+.1,.9,.2);bo(t+.1,820,.16)
tick(A(35),8,1.0,.24);t=C(35,3);creakd(t,.2);rise(t,.9,.22)
fanf(A(36),.24);ice(A(36)+.1,7,.6,.2);t=C(36,3);pour(t,.8,.18);sad(t+.4,.16)
bo(A(37),600,.18);swish(A(37)+.2,.12);t=C(37,3);put(boing(.4,300),t,.2);sip(t+.3,.16)
rise(A(38),.4,.16);t=C(38,2);strokes(t,5,.7,.2);feet(t+.2,6,.1,.12);ping(t+.9,.16)
stamp(A(39)+.05,.3);t=C(39,4);[put(clack(.5),t+i*.2,.24) for i in range(3)];t=C(39,7);snap(t-.05,.26);boom(t,.2)
low(A(40),.7,.2);book(A(40)+.6,.26);t=C(40,4);hollow(t,.2);warm(t,1.0,.18)
# ===== scene 4: a name becomes a joke
waves(A(41),1.4,.2);bell1(A(41)+.2,.18);feet(A(41)+.1,7,.12,.16);t=C(41,3);triad(t,.18)
pour(A(42),.9,.2);bub(A(42)+.2,.7,.14);t=C(42,5);whoosh(t,.22,.5);bell1(t+.3,.16)
fanf(A(43),.18);munch(A(43)+.4,3,.16);t=C(43,2);bo(t,380,.2);sad(t+.3,.14)
[paper(A(44)+i*.11,.16) for i in range(7)];t=C(44,2);rise(t,1.0,.22);hollow(t+.6,.16)
rise(A(45),.35,.16);t=C(45,2);feet(t,14,.1,.18);whoosh(t+.6,.18,.5);ice(t+1.2,4,.3,.14)
stamp(A(46)+.05,.26);t=C(46,3);put(pad([130.8,196,261.6],1.2,.2,.5),t,.2);bo(t+.3,320,.14)
laughs(A(47),1.2,.3);t=C(47,3);stamp(t+.05,.22);laughs(t+.2,1.0,.2)
strokes(A(48),5,.5,.18);t=C(48,1);snap(t,.24);t=C(48,4);laughs(t,1.1,.24)
sad(A(49),.22);t=C(49,2);bo(t,300,.18,.4);laughs(t+.3,.8,.12)
drum(A(50),4,.17,.24);warm(A(50),.8,.2);t=C(50,2);put(clack(.6),t,.24);ice(t+.2,4,.4,.12)
hush(A(51),.5,.14);warm(A(51)+.1,.9,.2);t=C(51,5);suspect(t)
board(A(52)+.1,.24);t=C(52,2);whoosh(t,.16,.4);bub(t+.1,.5,.18);glass(t+.5,0,.18);t=C(52,4);whoosh(t,.16,.4);glass(t+.45,-5,.2);fdoor(t+.8,.26)
# ===== scene 5: the guest
car(A(53),1.6,.24);[put(clack(.6),A(53)+.2+i*.23,.14) for i in range(5)];t=C(53,5);big(t,.24,(392,493.9,587.3,784))
warm(A(54),.7,.2);board(A(54)+.3,.22);t=C(54,3);hollow(t,.16)
rise(A(55),.35,.2);crowd(A(55)+.2,.5,.1);t=C(55,4);glass(t,-5,.22);glass(t+.18,0,.22);ping(t+.5,.18)
glass(A(56),-5,.2);t=C(56,2);bub(t,1.0,.26);t=C(56,5);ice(t,8,.8,.2);bo(t+.6,560,.16)
hush(A(57),.7,.12);bz(A(57)+.2,.9,.1);t=C(57,2);laughs(t,1.4,.32)
drum(A(58),4,.12,.26);bo(A(58)+.1,240,.2);t=C(58,2);fanf(t,.24)
hollow(A(59),.18)
warm(A(60),.7,.2);t=C(60,4);[bo(t+i*.16,620+90*i,.14,.18) for i in range(2)];ice(t+.3,4,.4,.12)
bo(A(61),340,.16);t=C(61,2);[put(clack(.8),t+i*.12,.18) for i in range(3)];rise(t+.3,.8,.22);chime(t+1.0,(587.3,740,880),.2)
car(A(62),1.0,.2);t=C(62,3);glass(t,-5,.2);bub(t+.1,.5,.16);fanf(t+.1,.18)
fanf(A(63),.24);t=C(63,5);creakd(t,.2);t=C(63,7);big(t,.28,(392,523.3,659.3,784))
bo(A(64),600,.2);t=C(64,4);triad(t,.22);[pops(t+.1+i*.1,1,.1,.16,520+70*i) for i in range(4)]
# ===== scene 6: the great race
board(A(65)+.1,.22);glass(A(65)+.2,-5,.2);glass(A(65)+.4,0,.2);t=C(65,2);pour(t,1.0,.24);ping(t+.9,.2)
cheer(A(66),1.4,.26);fanf(A(66)+.1,.2);t=C(66,5);drum(t,8,.12,.28)
ice(A(67),4,.4,.12);t=C(67,4);snore(t,1,.24);put(thump(110,70,.2,12),t,.2)
bub(A(68),.7,.24);t=C(68,2);[bo(t+i*.16,440+80*(i%3),.18,.16) for i in range(4)];t=C(68,3);whoosh(t,.2,.4);whoosh(t+.3,.2,.4);t=C(68,4);[bo(t+i*.25,360+60*i,.2,.2) for i in range(5)]
put(clack(1.8),A(69)+.02,.3);cheer(A(69)+.1,.9,.2);feet(A(69)+.2,8,.09,.2);t=C(69,2);put(sweep(1.3,[2600,500],.7,[.3,1,.2]),t,.26);rise(t+.3,.6,.1)
[(put(thump(170,90,.12,18),C(70,j),.34),bell1(C(70,j)+.01,.2)) for j in range(3)];t=C(70,3);feet(t,9,.09,.2);cheer(t+.2,.9,.16)
breath(A(71),.7,.22);snore(A(71)+.8,1,.16)
feet(A(72),9,.1,.2);bo(A(72)+.1,620,.14);t=C(72,3);windfx(t,1.1,.22);feet(t,7,.13,.18);ice(t+.3,4,.6,.1)
big(A(73),.38,(523.3,659.3,784,1046.5));cheer(A(73)+.1,1.3,.3);t=C(73,3);ice(t,9,.6,.26);fanf(t+.2,.2)
paper(A(74),.16);t=C(74,2);bell1(t,.18);t=C(74,5);crank(t,8,.1,.18);whoosh(t+.2,.14,.5);t=C(74,7);stamp(t,.18)
drum(A(75),3,.14,.2);bo(A(75)+.1,300,.16);t=C(75,4);cheer(t,1.0,.22);flap(t+.1,5,.14)
[(fdoor(A(76)+D(76)*.13*i+.02,.22),glass(A(76)+D(76)*.13*i+.2,i*2,.14)) for i in range(3)];t=C(76,2);fanf(t,.26);cheer(t+.2,1.1,.2)
# ===== scene 7: three suspects
stamp(A(77)+.05,.28);t=C(77,3);swish(t,.2);[put(clack(1.2),t+.2+i*.2,.18) for i in range(3)];bo(t+.5,520,.12)
warm(A(78),.7,.18);t=C(78,3);[(boom(t+.1+i*.22,.16),put(clack(.6),t+.12+i*.22,.24)) for i in range(4)]
suspect(A(79));t=C(79,3);[put(clack(.8),t+i*.17,.16) for i in range(5)];breath(t+.1,.9,.2)
breath(A(80),.8,.2);drips(A(80)+.3,5,.9,.18);t=C(80,5);low(t,1.0,.26);[drip(t+i*.13,.12) for i in range(6)]
feet(A(81),8,.09,.2);t=C(81,1);whoosh(t,.24,.6);board(t+.8,.34);[drip(t+.85+i*.06,.16,-.5+.2*i) for i in range(6)]
breath(A(82),.8,.26);creak(A(82)+.4,.6,.14);bo(A(82)+1.1,280,.18);t=C(82,4);strokes(t,6,.6,.16);stamp(t+.7,.2)
suspect(A(83));ice(A(83)+.2,6,.6,.14);t=C(83,2);ice(t,8,1.0,.14)
fridge(A(84),.7,.14);hush(A(84)+.2,.6,.14);t=C(84,3);[(rise(t+i*.24,.18,.12),put(thump(140,90,.07,26),t+.18+i*.24,.18)) for i in range(5)]
[fire(A(85)+.1,.8,.14),drips(A(85)+.2,6,1.0,.16)];t=C(85,3);boom(t,.18);glass(t+.05,-5,.24);shiver(t+.2,.5,.14)
snore(A(86),1,.2);t=C(86,4);bo(t,780,.2);sad(t+.3,.12)
sting(A(87),.22);put(sweep(1.2,[400,1500,500,1500],.7,[.3,1,.6,1]),A(87)+.2,.2);t=C(87,3);bub(t,1.0,.2);put(sweep(1.4,[300,900,300],.8,[.2,1,.2]),t,.2)
bub(A(88),.9,.22);bo(A(88)+.2,420,.16,.4);t=C(88,4);rise(t,.5,.24);t=C(88,6);low(t,.6,.26)
warm(A(89),.7,.2);bub(A(89)+.3,.6,.14);t=C(89,3);[breath(t+i*.3,.35,.16) for i in range(4)];fire(t,1.0,.12)
windfx(A(90),1.8,.26);creak(A(90)+.2,.7,.26);boom(A(90)+.85,.16);shiver(A(90)+1.0,.8,.12)
# ===== scene 8: the last suspect
[snap(A(91)+i*.14,.22) for i in range(3)];suspect(A(91)+.5);t=C(91,3);bub(t,.5,.14);bo(t+.2,640,.14)
drum(A(92),3,.1,.3);t=C(92,2);boom(t,.34);sting(t+.05,.26);glass(t+.1,-7,.2)
stamp(A(93)+.02,.26);t=C(93,2);sad(t,.24);[drip(t+.3+i*.2,.16) for i in range(3)]
board(A(94)+.1,.26);t=C(94,2);put(sweep(1.0,[1800,400],.6,[.4,1]),t,.22);[tick(t+i*.25,2,.2,.12) for i in range(4)];hollow(t+.9,.16);t=C(94,5);pour(t,.8,.2)
bo(A(95),900,.24);t=C(95,1);glass(t+.2,2,.18);ice(t+.4,4,.4,.12)
hollow(A(96),.18);[put(bell(1568+120*(i%4),.15,14),A(96)+.4+i*.09,.07,-.5+(i*.618%1)) for i in range(12)];t=C(96,4);ping(t,.26);t=C(96,6);ice(t-.1,14,.9,.24);big(t+.3,.24,(784,987.8,1174.7,1568))
feet(A(97),9,.12,.18);cheer(A(97)+.2,.6,.1);t=C(97,4);bo(t,300,.2);[tick(t+.3+i*.3,2,.2,.14) for i in range(3)]
[put(clack(.7),A(98)+.1+i*.45,.18) for i in range(4)];t=C(98,4);swish(t,.16);glass(t+.4,-3,.2)
feet(A(99),11,.09,.2);whoosh(A(99)+.5,.2,.5);t=C(99,3);ice(t-.05,10,.35,.3);big(t,.28,(523.3,659.3,784,1046.5))
warm(A(100),.9,.22);t=C(100,4);lampon(t,.2);sad(t+.3,.18)
# ===== scene 9: sometimes
book(A(101)+.1,.24);triad(A(101)+.3,.16);t=C(101,3);bo(t,560,.18);[put(bell(740,.4,8),t+.3+i*.3,.12,(-1)**i*.5) for i in range(2)]
sting(A(102),.16);t=C(102,3);[(glass(t+.05+i*D(102)*.032,(i*2)%12-6,.12,-.6+(i%5)*.3)) for i in range(20)]
[bell1(A(103)+.1+i*.12,.12) for i in range(5)];t=C(103,3);[glass(t+i*.05,(i%5)*2-5,.12,-.6+(i%5)*.3) for i in range(15)];cheer(t+.3,.9,.12)
fanf(A(104),.22);t=C(104,3);[put(clack(1.0),t+i*.16,.2) for i in range(4)];bell1(t+.3,.16)
[tick(A(105)+.1+i*.3,2,.2,.14) for i in range(3)];swish(A(105)+.3,.12);t=C(105,5);feet(t,10,.09,.18);cheer(t+.6,1.0,.2);glass(t+.9,-5,.2)
bo(A(106),420,.16);t=C(106,3);[put(clack(.5),t+i*.2,.26) for i in range(3)];stamp(t+.7,.22)
sting(A(107),.18);t=C(107,3);low(t,.8,.2);ping(t+.7,.14);t=C(107,6);ice(t,7,.5,.2);fanf(t+.2,.14)
feet(A(108),12,.12,.18);glass(A(108)+.3,0,.12);t=C(108,4);[glass(t+i*D(108)*.007,(i*3)%14-7,.07,-.7+1.4*((i*7)%20)/20) for i in range(60)]
drum(A(109),4,.13,.22);t=C(109,3);big(t-.1,.28,(392,493.9,587.3,784));[bell1(t+i*.09,.09) for i in range(8)]
bo(A(110),320,.18);t=C(110,3);windfx(t,1.6,.3);[whoosh(t+i*.45,.14,.5) for i in range(3)]
windfx(A(111),1.4,.26);fridge(A(111),1.0,.12);t=C(111,4);sad(t,.18)
cheer(A(112),1.0,.24);bo(A(112)+.1,760,.18);t=C(112,3);[(whoosh(t+i*.87,.16,.3),(bub if i%2==0 else ice)(t+.05+i*.87)) for i in range(2)]
hollow(A(113),.18);t=C(113,2);[creak(t+i*.5,.35,.14) for i in range(2)];t=C(113,5);big(t-.05,.36,(392,493.9,587.3,784))
# ===== scene 10: the name of a boy
windfx(A(114),1.2,.22);feet(A(114)+.2,4,.26,.12);t=C(114,3);put(sweep(1.2,[500,1700,900],.7,[.2,1,.3]),t,.22);glass(t+.4,-5,.18);glass(t+.9,3,.22)
ping(A(115)+.1,.2);rise(A(115)+.2,.7,.16);t=C(115,5);beam(t,1.4,.22);[put(bell(1568*2**((i%5)/6),.2,12),t+.1+i*.11,.08,-.5+.1*i) for i in range(10)]
hollow(A(116),.18);t=C(116,3);feet(t,14,.09,.2);put(boing(.4,420),t+.2,.12);bell1(t+1.1,.2)
crowd(A(117),.7,.14);t=C(117,4);book(t,.28);big(t,.36,(523.3,659.3,784,1046.5))
fanf(A(118),.28);pops(A(118)+.1,8,.06,.18);t=C(118,3);cheer(t,1.5,.32);[put(clack(1.1),t+i*.13,.12,(-1)**i*.5) for i in range(10)]
sad(A(119),.16);t=C(119,3);warm(t,1.0,.22);creakd(t+.1,.12);strokes(t+.4,3,.4,.14)
warm(A(120),.9,.24);t=C(120,4);munch(t+.2,5,.24);bell1(t+.1,.14)
strokes(A(121),9,1.4,.22);paper(A(121)+.2,.14);t=C(121,5);board(t,.22);t=C(121,7);fanf(t,.26);bell1(t+.4,.18)
hollow(A(122),.18);t=C(122,4);paper(t,.18);rise(t+.2,.5,.2);big(t+.5,.26,(587.3,740,880,1174.7))
strokes(A(123),7,1.1,.2);put(pad([146.8,220,293.7],1.4,.2,.5),A(123),.2);t=C(123,3);tape(t,1.0,.14);put(sweep(1.2,[300,2200],.6,[.2,1]),t,.2);bell1(t+1.1,.2)
bo(A(124),620,.16);t=C(124,3);hush(t,.7,.14);[tick(t+.2+i*.4,1,.1,.18) for i in range(3)]
swish(A(125),.14);t=C(125,3);[put(bell(659.3*2**(i/6),.4,7),t+i*.14,.16) for i in range(4)];t=C(125,5);fanf(t,.26);boom(t,.16)
warm(A(126),.8,.2);glass(A(126)+.4,-5,.16);t=C(126,4);put(chirp(1100,1500,.9,2),t+.2,.1);bub(t,1.2,.26);fire(t+.1,.9,.14)
# ===== scene 11: the case is closed
creakd(A(127)+.1,.18);t=C(127,2);fdoor(t-.08,.3);big(t-.02,.36,(392,493.9,587.3,784));t=C(127,3);glass(t,-5,.16);glass(t+.15,0,.16)
bo(A(128),320,.18);drum(A(128),4,.15,.2);t=C(128,3);fanf(t,.26);boom(t,.2)
sting(A(129),.14);t=C(129,2);[pops(t+.1+i*.22,1,.1,.22,460+70*i) for i in range(3)];hollow(t+.8,.14)
[munch(A(130)+D(130)*.2*i,1,.26) for i in range(1,5)];bo(A(130)+.1,760,.16);t=C(130,6);bub(t,.6,.14);put(boing(.5,200),t+.1,.22)
strokes(A(131),8,1.0,.2);t=C(131,2);[pops(t+.05+i*.1,1,.1,.22,440+50*i) for i in range(6)];ping(B(131)-.2,.2)
hush(A(132),.6,.14);t=C(132,3);bz(t,1.6,.16);[bo(t+.2+i*.3,520+60*(i%2),.1,.16) for i in range(5)];t=C(132,7);paper(t,.24);steps(t+.2,8,.09,.12,1.2);chime(t+.9,(587.3,740,880),.16)
bo(A(133),820,.22);sip(A(133)+.3,.14);t=C(133,3);whoosh(t,.24,.6);bz(t+.1,1.0,.12)
fanf(A(134),.22);t=C(134,1);bz(t,1.2,.14);put(sweep(1.2,[600,1500,600,1500],.6,[.3,1,.4,1]),t,.14);big(t+.8,.24,(523.3,659.3,784,1046.5))
fanf(A(135),.2);bz(A(135)+.2,1.0,.07);t=C(135,3);big(t+.5,.36,(392,493.9,587.3,784))
fridge(A(136),1.4,.2);creakd(A(136)+.1,.14);t=C(136,4);shiver(t,1.0,.16);windfx(t,1.0,.16);t2=t+(END-t)*.78;fdoor(t2,.4);off(t2+.05,.24)

# ===== music
SC=[(0,'Hyperfun',0,-1),(1,'Sneaky_Snitch',0,1),(2,'Fluffing_a_Duck',0,0),(3,'Frost_Waltz',0,1),(4,'Comic_Hero',0,-1),(5,'Scheming_Weasel_faster',0,-1),(6,'Magic_Escape_Room',0,1),(7,'Quirky_Dog',0,0),(8,'Dreamy_Flashback',0,1),(9,'Carefree',0,0),(10,'Hidden_Agenda',0,2),(11,'Fanfare_for_Space',0,1),
 (12,'Spy_Glass',0,2),(13,'Gaslamp_Funworks',0,1),(14,'Investigations',0,2),(15,'Merry_Go',0,0),(16,'Wallpaper',0,1),(17,'Frost_Waltz',16,1),(18,'Pixel_Peeker_Polka_-_faster',0,-1),(19,'Sneaky_Adventure',0,1),(20,'Monkeys_Spinning_Monkeys',0,0),(21,'Bittersweet',0,2),(22,'Investigations',16,2),(23,'Run_Amok',0,-1),
 (24,'Secret_of_Tiki_Island',0,1),(25,'Wholesome',0,1),(26,'Monkeys_Spinning_Monkeys',16,0),(27,'The_Builder',0,1),(28,'Carefree',16,0),(29,'Fluffing_a_Duck',16,0),(30,'Mischief_Maker',0,1),(31,'Sneaky_Snitch',16,1),(32,'Quirky_Dog',16,0),(33,'Hyperfun',16,-1),(34,'Gaslamp_Funworks',16,1),(35,'Spy_Glass',16,2),(36,'Magic_Escape_Room',16,1),(37,'Fluffing_a_Duck',32,0),(38,'Wallpaper',16,1),(39,'Scheming_Weasel_faster',16,-1),(40,'Midnight_Tale',0,2),
 (41,'Secret_of_Tiki_Island',16,1),(42,'Carefree',32,0),(43,'Monkeys_Spinning_Monkeys',32,0),(44,'Dreamy_Flashback',16,1),(45,'Sneaky_Adventure',16,1),(46,'Mischief_Maker',16,1),(47,'Run_Amok',16,-1),(48,'Quirky_Dog',32,0),(49,'Bittersweet',16,2),(50,'Heroic_Age',0,1),(51,'Investigations',32,2),(52,'The_Builder',16,1),
 (53,'Comic_Hero',16,-1),(54,'Wholesome',16,1),(55,'Hyperfun',32,-1),(56,'Pixel_Peeker_Polka_-_faster',16,-1),(57,'Sneaky_Snitch',32,1),(58,'Scheming_Weasel_faster',32,-1),(59,'Spy_Glass',32,2),(60,'Dream_Catcher',0,2),(61,'Merry_Go',16,0),(62,'Gaslamp_Funworks',32,1),(63,'Fairytale_Waltz',0,1),(64,'Fluffing_a_Duck',48,0),
 (65,'The_Builder',32,1),(66,'Fanfare_for_Space',16,1),(67,'Frost_Waltz',32,1),(68,'Run_Amok',32,-1),(69,'Hyperfun',48,-1),(70,'Pixel_Peeker_Polka_-_faster',32,-1),(71,'Lightless_Dawn',0,3),(72,'Monkeys_Spinning_Monkeys',48,0),(73,'Heroic_Age',16,1),(74,'Mischief_Maker',32,1),(75,'Quirky_Dog',48,0),(76,'Comic_Hero',32,-1),
 (77,'Scheming_Weasel_faster',48,-1),(78,'Hidden_Agenda',16,2),(79,'Sneaky_Adventure',32,1),(80,'Investigations',48,2),(81,'Run_Amok',48,-1),(82,'Wallpaper',32,1),(83,'Spy_Glass',48,2),(84,'Gaslamp_Funworks',48,1),(85,'Pixel_Peeker_Polka_-_faster',8,-1),(86,'Merry_Go',32,0),(87,'Sneaky_Snitch',48,1),(88,'Magic_Escape_Room',32,1),(89,'Perspectives',0,2),(90,'Frost_Waltz',48,1),
 (91,'Hidden_Agenda',32,2),(92,'Heroic_Age',32,1),(93,'Bittersweet',32,2),(94,'Investigations',24,2),(95,'Fluffing_a_Duck',24,0),(96,'Enchanted_Valley',0,2),(97,'Sneaky_Adventure',16,1),(98,'Fairytale_Waltz',16,1),(99,'Comic_Hero',48,-1),(100,'Dreamy_Flashback',32,1),
 (101,'Carefree',48,0),(102,'Mischief_Maker',48,1),(103,'The_Builder',48,1),(104,'Quirky_Dog',24,0),(105,'Spy_Glass',24,2),(106,'Scheming_Weasel_faster',24,-1),(107,'Hidden_Agenda',48,2),(108,'Monkeys_Spinning_Monkeys',24,0),(109,'Fanfare_for_Space',32,1),(110,'Run_Amok',24,-1),(111,'Gaslamp_Funworks',24,1),(112,'Hyperfun',24,-1),(113,'Magic_Escape_Room',48,1),
 (114,'Frost_Waltz',24,1),(115,'Floating_Cities',0,2),(116,'Merry_Go',48,0),(117,'Heroic_Age',40,1),(118,'Comic_Hero',24,-1),(119,'Bittersweet',48,2),(120,'Wholesome',32,1),(121,'The_Builder',40,1),(122,'Dream_Catcher',16,2),(123,'Pamgaea',0,1),(124,'Fluffing_a_Duck',40,0),(125,'Wholesome',48,1),(126,'Quirky_Dog',40,0),
 (127,'Fanfare_for_Space',48,1),(128,'Heroic_Age',24,1),(129,'Dreamy_Flashback',48,1),(130,'Monkeys_Spinning_Monkeys',40,0),(131,'Wallpaper',48,1),(132,'Pamgaea',16,1),(133,'Hyperfun',40,-1),(134,'Comic_Hero',40,-1),(135,'Heroic_Age',8,1),(136,'Sneaky_Snitch',8,1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
