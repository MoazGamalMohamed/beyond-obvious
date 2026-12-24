# case 27 (al-Khwarizmi, the man in the phone): effects on every move + music scene by scene.   python ep27/sound.py TL.json VOICEDIR   (run inside ep27/)
# The voice of this case: stone digits that click like beads, a creaking balance with silver coins, a scratching reed pen, a chirpy phone.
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

# ===== scene 1: who chose this film?
phone(.12,4,.2);t=C(0,2);sting(t,.2);bo(t+.3,640,.16)
rise(A(1),.5,.2);t=C(1,2);warm(t,1.0,.24);chime(t+.2,(587.3,740,880),.16)
bo(A(2),680,.2);t=C(2,3);[board(t+i*.22,.24) for i in range(3)];creak(t+.6,.3,.14)
steps(A(3),4,.24,.2,.8);t=C(3,4);[phone(t+i*.16,2,.1) for i in range(5)]
phone(A(4),3,.18);t=C(4,3);crank(t,6,.09,.14);phone(t+.5,4,.12)
[(whoosh(C(5,j)-.05,.14,.25),stamp(C(5,j)+.05,.26)) for j in (1,3,5)];t=C(5,6);lampon(t,.2);ping(t+.1,.2)
suspect(A(6));t=C(6,3);zap(t,3,.1);bo(t+.3,420,.18)
crowd(A(7),1.2,.2);t=C(7,6);hollow(t,.18);t=C(7,8);sting(t,.16)
drum(A(8),6,.14,.28);t=C(8,6);fanf(t,.26);t=C(8,8);fanf(t,.24);boom(t+.3,.24)
hollow(A(9),.16);t=C(9,3);low(t,.8,.24);[drip(t+.2+i*.14,.1,-.4+.2*i) for i in range(4)]
rush(A(10),1.0,.2);t=C(10,6);tape(t,.5,.14);bo(t+.5,520,.18);warm(t+.4,.9,.2)
fanf(A(11),.2);t=C(11,3);big(t+.5,.34,(392,493.9,587.3,784))
# ===== scene 2: inside the phone
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));phone(A(12)-1.0,6,.12);t=C(12,2);rush(t,.7,.26);t=C(12,4);[door(t+i*.34,.2) for i in range(3)]
phone(A(13),4,.18);t=C(13,3);off(t,.18);t=C(13,5);hush(t,.7,.16)
snap(A(14)+.1,.24);t=C(14,3);snore(t,1,.2);bo(t+.7,360,.16)
steps(A(15),4,.24,.16,.7);t=C(15,3);strokes(t,4,.6,.18);suspect(t+.2)
paper(A(16),.24);t=C(16,3);book(t,.34);t=C(16,6);[drip(t+i*.05,.08,-.6+.12*(i%10)) for i in range(22)]
phone(A(17),3,.14);t=C(17,3);[put(bell(1760,.5,9),t+i*.34,.12,-.4+.4*i) for i in range(3)];t=C(17,5);hollow(t,.16)
steps(A(18),4,.24,.18,.8);t=C(18,4);board(t,.3);t=C(18,8);big(t,.28,(392,493.9,587.3,784));beam(t,.9,.14)
bo(A(19),700,.2);t=C(19,3);triad(t,.18);bo(t+.5,520,.16)
crank(A(20),6,.1,.16);t=C(20,2);digs(t,5,.7,.2);t=C(20,3);ping(t+.6,.18)
hollow(A(21),.14);t=C(21,3);suspect(t);tag(t+.6,.18)
# ===== scene 3: the wrong names
book(A(22),.3);t=C(22,4);rush(t,1.0,.2);[paper(t+.2+i*.2,.14) for i in range(3)]
crowd(A(23),.7,.14);t=C(23,3);dig(t,0,.24);shiver(t+.3,.5,.1);t=C(23,6);boom(t-.1,.22)
bo(A(24),620,.2);t=C(24,3);sad(t,.2);[paper(t+.3+i*.12,.14) for i in range(4)]
crowd(A(25),.6,.12);t=C(25,2);fanf(t,.24);t=C(25,4);drum(t-.3,4,.13,.24)
fanf(A(26),.28);drum(A(26)+.4,6,.14,.26);t=C(26,3);digs(t,5,.7,.22);t=C(26,5);bo(t,360,.2);whoosh(t+.2,.16,.3)
steps(A(27),5,.2,.2,.8);t=C(27,3);[(door(t+i*.62,.24),low(t+.25+i*.62,.4,.16)) for i in range(3)]
hollow(A(28),.18);t=C(28,3);shrink(t,.5,.2);t=C(28,4);bo(t,300,.2);crunch(t+.4,2,.14)
sting(A(29),.22);t=C(29,3);book(t,.26);book(t+.3,.3);t=C(29,6);chime(t,(440,587.3,698.5),.16)
bo(A(30),720,.18);t=C(30,2);tick(t,6,.8,.18)
rise(A(31),.7,.22);t=C(31,2);rush(t,.9,.3);big(t+.5,.26,(293.7,392,493.9,587.3))
# ===== scene 4: Baghdad
big(A(32),.26,(293.7,369.9,440,587.3));waves(A(32)+.3,1.6,.2);t=C(32,5);crowd(t,1.0,.16);camelb(t+.2,3,.34,.1);t=C(32,6);[book(t+i*.2,.16) for i in range(3)]
door(A(33),.22);t=C(33,3);[strokes(t+i*.24,3,.2,.14) for i in range(4)];paper(t+.7,.2)
[(put(clack(1.2),C(34,j)-.02,.24),bead(C(34,j)+.02,n,.2)) for n,j in enumerate((0,3,5))];t=C(34,6);bo(t,460,.16)
bo(A(35),760,.2);t=C(35,1);count(t,.7,.16);digs(t,4,.6,.16)
warm(A(36),1.2,.26);t=C(36,4);big(t,.24,(392,493.9,587.3,784));t=C(36,5);strokes(t,3,.4,.16);ping(t+.4,.14)
bo(A(37),640,.16);t=C(37,1);tag(t,.2);t=C(37,2);fanf(t,.24);pops(t+.2,6,.07,.16)
rush(A(38),.9,.16);t=C(38,4);windfx(t,1.2,.18);camelb(t+.2,4,.3,.12)
warm(A(39),.7,.18);t=C(39,3);bo(t,520,.18);phone(t+.4,3,.12)
bo(A(40),380,.2);t=C(40,2);crowd(t,1.1,.18);waves(t+.2,1.0,.12)
phone(A(41),5,.2);bo(A(41)+.4,600,.18);t=C(41,2);phone(t,6,.12)
chime(A(42),(587.3,740,880),.18);t=C(42,3);sting(t,.2);strokes(t+.2,4,.6,.16)
# ===== scene 5: the unknown in the sack
hollow(A(43),.16);t=C(43,2);suspect(t);t=C(43,7);bo(t,680,.2);put(clack(.6),t+.1,.2)
stamp(A(44)+.2,.26);t=C(44,3);sting(t,.2);bo(t+.3,520,.14)
bo(A(45),820,.2);[bo(A(45)+.3+i*.24,600+60*(i%2),.12,.18) for i in range(3)];t=C(45,2);swish(t,.16);t=C(45,5);[(bo(t+i*.32,560+40*i,.16,.18),board(t+.1+i*.32,.14)) for i in range(4)]
bal(A(46)+.2,.7,.24);t=C(46,3);coin(t,3,.14,.24);t=C(46,5);bal(t-.1,.4,.16);t=C(46,6);coin(t,10,.06,.18)
hush(A(47),.6,.12);bal(A(47)+.2,.5,.12);t=C(47,2);bo(t,640,.18);creak(t+.3,.4,.14)
t=C(48,1);[(whoosh(t+i*.14,.1,.2),coin(t+i*.14,1,.1,.2)) for i in range(3)];t=C(48,4);[(whoosh(t+i*.14,.1,.2),coin(t+i*.14,1,.1,.2)) for i in range(3)];bal(t+.5,.5,.18)
warm(A(49),.8,.22);t=C(49,4);digs(t-.1,7,.7,.24);ping(t+.7,.2)
bo(A(50),900,.22);t=C(50,2);snap(t,.2);fanf(t+.1,.2);t=C(50,4);sad(t,.18)
stamp(A(51)+.1,.24);t=C(51,3);coin(t,2,.1,.18);t=C(51,5);coin(t,2,.1,.18);bal(t+.2,.5,.16)
bo(A(52),700,.18);t=C(52,1);snap(t+.2,.22);munch(t+.5,2,.2);t=C(52,5);snap(t+.1,.22);munch(t+.4,3,.2)
warm(A(53),.6,.18);t=C(53,2);[crunch(t+i*.6,2,.26) for i in range(3)];bal(t+.3,.8,.18)
# ===== scene 6: mending what is broken
sting(A(54),.24);t=C(54,4);put(sweep(.35,[2600,700],.8,[1,.3]),t+.1,.24);coin(t+.4,2,.16,.18)
sad(A(55),.2);t=C(55,2);[(coin(t+i*.4,1,.1,.22),low(t+.05+i*.4,.35,.12)) for i in range(2)]
bal(A(56)+.1,.6,.2);t=C(56,2);hollow(t,.14);t=C(56,4);coin(t,5,.1,.22)
lampon(A(57),.2);warm(A(57),.8,.2);t=C(57,4);coin(t+.1,2,.12,.28);t=C(57,5);coin(t+.1,2,.12,.28);bal(t+.3,.5,.18);ping(t+.7,.2)
bo(A(58),620,.18);t=C(58,2);[put(clack(1.4),t+i*.2,.24) for i in range(2)];tape(t+.4,.5,.16)
fanf(A(59),.18);t=C(59,5);big(t-.05,.38,(392,493.9,587.3,784));t=C(59,7);[(put(clack(.6),t+i*.4,.26),ping(t+.12+i*.4,.12,-.4+.4*i)) for i in range(3)]
fanf(A(60),.24);[bo(A(60)+.3+i*.2,700+50*i,.14,.18) for i in range(3)];t=C(60,4);digs(t,7,.6,.18)
waves(A(61),1.0,.14);t=C(61,3);tape(t,.4,.14);t=C(61,7);tag(t-.1,.24)
bo(A(62),560,.18);t=C(62,1);tape(t,.5,.16);t=C(62,3);strokes(t,5,.6,.18);t=C(62,5);bo(t,820,.18)
# ===== scene 7: the garden that was not a square
strokes(A(63),6,.9,.2);t=C(63,3);[put(clack(.7),t+i*.07,.16,-.4+.1*i) for i in range(9)];t=C(63,5);hollow(t,.16)
bo(A(64),760,.2);stretch(A(64)+.3,.8,.2);t=C(64,3);shrink(t,.4,.18);bo(t+.3,300,.16)
[put(clack(.6+.1*(i%3)),A(65)+.15+i*.045,.14,-.5+.03*i) for i in range(30)];t=C(65,2);tape(t,.4,.16);t=C(65,5);dig(t,2,.24);dig(t+.12,4,.24)
[put(clack(.7+.1*(i%3)),A(66)+D(66)*(.12+.72*i/39),.14,-.5+(i*.618%1)) for i in range(39)];ping(A(66)+D(66)*.86,.24)
bo(A(67),520,.18);t=C(67,3);hollow(t,.2);sting(t+.4,.14)
warm(A(68),.8,.18);t=C(68,3);low(t,.5,.2);t=C(68,6);strokes(t-.4,3,.4,.16)
rise(A(69),.4,.2);t=C(69,2);[put(clack(.55+.12*(i%3)),t+i*max(.9,D(69)*.45)/25,.2,-.4+(i*.618%.8)) for i in range(25)];t=C(69,5);fanf(t+.2,.2)
big(A(70),.34,(523.3,659.3,784,1046.5));t=C(70,4);count(t,D(70)*.35,.14);ping(t+D(70)*.36,.24)
bo(A(71),660,.16);[put(clack(1.1),A(71)+.2+i*.05,.14,-.5+.06*i) for i in range(16)];t=C(71,3);digs(t,4,.5,.2)
tape(A(72)+.1,.6,.2);t=C(72,2);[(low(t+.1+i*.1,.3,.12),put(clack(.5),t+.35+i*.1,.2)) for i in range(5)]
digs(A(73)+.1,3,.5,.28);t=C(73,2);lampon(t,.22);big(t+.2,.3,(392,493.9,587.3,784))
sad(A(74),.18);bo(A(74)+.1,540,.16);t=C(74,3);steps(t,8,.14,.18,.9);whoosh(t+.6,.18,.5)
[paper(A(75)+.2+i*.35,.22) for i in range(3)];t=C(75,4);strokes(t,8,1.1,.22)
# ===== scene 8: what is it good for?
bo(A(76),640,.18);t=C(76,3);[dig(t+i*.09,(i*3)%10,.12,-.6+.15*(i%9)) for i in range(12)];sad(t+.5,.16)
warm(A(77),.7,.2);t=C(77,3);crowd(t,.9,.18);coin(t+.1,6,.09,.16);t=C(77,5);tape(t,.8,.2);steps(t+.1,5,.16,.16,.8)
[bo(A(78)+i*.22,300+70*(i%3),.18,.22) for i in range(5)];creak(A(78)+.2,.8,.2);t=C(78,2);snap(t+.1,.24);snap(t+.5,.24);t=C(78,4);[(board(t+i*.14,.24),ping(t+.05+i*.14,.12,-.4+.4*i)) for i in range(3)]
bo(A(79),760,.2);t=C(79,2);swish(t-.2,.22);munch(t+.5,4,.22)
# ===== scene 9: nine shapes and a small circle
[book(A(80)+.1+i*.25,.12) for i in range(2)];t=C(80,3);sting(t,.2);book(t+.1,.24);t=C(80,6);paper(t,.24);digs(t+.15,10,.9,.22)
waves(A(81),1.5,.26);creak(A(81)+.3,.5,.12);t=C(81,3);digs(t,9,max(.8,(C(81,5)-t)*.85),.26);t=C(81,5);rumble(t,.5,.16);bo(t+.5,560,.2)
hollow(A(82),.2);bo(A(82)+.1,480,.12);t=C(82,3);[shiver(t+i*.28,.2,.1) for i in range(3)];drip(t+.9,.14)
drum(A(83),4,.16,.26);t=A(83)+D(83)*.3;board(t,.24);t=C(83,4);fanf(t,.24);big(t+.3,.26,(392,493.9,587.3,784))
dig(A(84),0,.34);t=C(84,1);rumble(t,.4,.14);dig(t+.35,4,.34);t=C(84,3);coin(t,9,.055,.18);t=C(84,5);rumble(t,.35,.14);dig(t+.35,7,.34);t=C(84,6);[put(bell(1700+130*((i*5)%7),.25,10),t-.1+i*.7/60,.1,-.6+(i*.618%1.2)) for i in range(60)]
hollow(A(85),.14);t=C(85,2);stretch(t,1.0,.28);boom(t+.9,.26);bo(t+.2,760,.14)
crowd(A(86),.8,.14);put(bell(523.3,1.2,3),A(86)+.2,.12);t=C(86,2);strokes(t,9,D(86)*.45,.22)
[(strokes(A(87)+i*D(87)*.5/9,1,.1,.2),bead(A(87)+i*D(87)*.5/9,i,.14)) for i in range(9)];t=C(87,3);[bo(t+i*.09,420+30*i,.1,.16) for i in range(9)];ping(t+.9,.16)
[bead(A(88)+.1+i*D(88)*.4/45,i%10,.1,-.6+.13*(i%10)) for i in range(45)];t=C(88,4);bo(t,260,.22);[put(sweep(.25,[600,1400],.6,[.2,1,.1]),t+.2+i*.2,.12,(-1)**i*.5) for i in range(5)]
warm(A(89),.6,.2);t=C(89,2);[dig(t-.05+i*.22,(0,2,4)[i],.34,-.3+.3*i) for i in range(3)];fanf(t+.7,.2)
bo(A(90),440,.18);swish(A(90)+.2,.18);t=C(90,3);hollow(t,.2);suspect(t+.2)
# ===== scene 10: the name goes travelling
steps(A(91),7,.17,.22,.9);t=C(91,2);strokes(t,12,1.4,.22);paper(t+.2,.14)
book(A(92),.26);beam(A(92)+.3,.9,.12);t=C(92,4);bo(t,520,.18);t=C(92,5);big(t-.05,.3,(392,493.9,587.3,784))
bo(A(93),420,.18);t=C(93,1);boom(t,.24);bo(t+.2,300,.16);t=C(93,2);[(bo(t+.1+i*1.1,340+60*i,.2,.25),whoosh(t+.15+i*1.1,.16,.3)) for i in range(max(1,int((B(93)-t)/1.1)))]
crowd(A(94),.9,.16);strokes(A(94)+.3,4,.6,.14);t=C(94,4);whoosh(t-.05,.26,.6);t=C(94,6);board(t+.15,.3);ping(t+.2,.16)
[whoosh(A(95)+.1+i*.1,.08,.25) for i in range(9)];[put(clack(.5),A(95)+.7+i*.1,.14) for i in range(7)];t=C(95,4);digs(t,6,.8,.24);t=C(95,6);fanf(t,.22)
warm(A(96),.7,.2);drips(A(96)+.3,4,.7,.12);t=C(96,3);whoosh(t+.3,.2,.4);t=C(96,5);board(t+.2,.24);bo(t+.35,460,.16)
low(A(97),1.2,.26);[drip(A(97)+.3+i*.14,.08,-.5+.12*i) for i in range(8)];steps(A(97),6,.2,.14,.8);t=C(97,2);lampon(t,.24);hollow(t+.3,.2)
steps(A(98),7,.18,.2,.9);windfx(A(98),1.0,.12);t=C(98,7);big(t-.05,.4,(392,493.9,587.3,784));pops(t+.2,8,.06,.16)
bo(A(99),420,.18);t=C(99,3);sting(t,.16);t=C(99,4);sad(t,.18)
hollow(A(100),.18);bo(A(100)+.2,260,.18);t=C(100,4);whoosh(t,.26,.5);put(bell(1318.5,.8,5),t+.6,.2);t=C(100,6);shrink(t,.8,.24);[put(bell(1568,.3,9),t+.4+i*.2,.14*(1-.2*i)) for i in range(4)]
# ===== scene 11: the sandwich machine
bo(A(101),620,.18);t=C(101,3);hollow(t,.18);t=C(101,4);bo(t,780,.16);triad(t+.3,.14)
[(board(A(102)+.15+i*.28,.26),dig(A(102)+.2+i*.28,i*2,.18)) for i in range(3)];t=C(102,2);hops(t,5,max(1.0,(B(102)-t)*.92),.22);fanf(B(102)-.1,.18)
[board(A(103)+.05+i*.18,.22) for i in range(3)];t=C(103,2);strokes(t,8,1.0,.22);t=C(103,5);on(t,.3);robo(t+.3,5,.14)
robo(A(104),6,.16);crank(A(104)+.2,6,.12,.16);t=C(104,2);robo(t,5,.12);t=C(104,5);crank(t,5,.11,.14)
dig(A(105)+.1,2,.34);t=C(105,2);chime(t,(587.3,740,880),.16);t=C(105,5);swish(t-.3,.14);put(thump(150,90,.1,20),t+.02,.24)
stamp(A(106)+.3,.4);bo(A(106)+.45,240,.24);creak(A(106)+.7,.4,.16);robo(A(106)+1.0,4,.14)
bo(A(107),660,.18);[whoosh(A(107)+.2+i*.3,.12,.25) for i in range(3)];t=C(107,5);creak(t-.1,.35,.2);t=C(107,6);bo(t,700,.2);ping(t+.1,.2)
robo(A(108),4,.14);paper(A(108)+.3,.2);t=C(108,3);low(t,.8,.24);off(t+.1,.2);[ping(t+.2+i*.1,.08,-.5+.2*i) for i in range(6)]
strokes(A(109),10,D(109)*.45,.22);t=C(109,4);[(dig(t+i*.28,i*2,.24),board(t+.03+i*.28,.18)) for i in range(3)];ping(t+.95,.18)
big(A(110),.26,(293.7,392,493.9,587.3));t=C(110,5);rumble(t-.05,1.2,.26);[put(bell(1046.5*2**((i%12)/12),.2,12),t+i*1.1/70,.08,-.7+1.4*i/70) for i in range(70)];big(t+1.2,.3,(523.3,659.3,784,1046.5))
hops(A(111)+.05,5,max(.8,(C(111,2)-A(111))*.92),.24);t=C(111,2);[(bo(t+i*(B(111)-t)*.92/5,220+30*i,.2,.22),put(thump(110,60,.14,16),t+(i+.85)*(B(111)-t)*.92/5,.3)) for i in range(5)]
hops(A(112)+.05,5,max(.7,(C(112,2)-A(112))*.92),.2);phone(A(112),4,.12);t=C(112,2);phone(t,3,.12);bo(t+.3,420,.18);[bo(t+.7+i*.2,560-50*i,.1,.18) for i in range(3)]
# ===== scene 12: who chose this film?
hollow(A(113),.16);dark(A(113),.8,.16);t=C(113,2);[put(clack(1.4),t+i*.06,.14,-.6+.1*(i%13)) for i in range(14)];t=C(113,5);sting(t-.1,.24)
phone(A(114),5,.18);bo(A(114)+.1,600,.16);t=C(114,2);dig(t,0,.26);tape(t+.2,1.0,.14);[put(clack(1.8),t+.3+i*.08,.1) for i in range(12)]
dig(A(115),2,.26);rise(A(115)+.1,.9,.12);t=C(115,3);off(t,.24);t=C(115,4);dig(t,4,.26);[pops(t+.2+i*.2,1,.1,.2,460+50*i) for i in range(5)]
sting(A(116),.24);bo(A(116)+.1,820,.2);t=C(116,2);flap(t,6,.18);bo(t+.5,640,.14);munch(t+1.0,2,.16)
suspect(A(117));t=C(117,2);hollow(t,.16)
crowd(A(118),.6,.12);key(A(118)+.1,8,.16);t=C(118,2);[(stamp(t+.2+i*.417,.26),crank(t+.35+i*.417,2,.06,.08)) for i in range(max(2,int((B(118)-t)/.417)))]
crank(A(119),10,.1,.2);creak(A(119)+.2,.4,.12);t=C(119,3);[drip(t+i*.08,.12,-.6) for i in range(9)];drip(t+.85,.18,.6);sad(t+1.0,.2)
warm(A(120),1.2,.28);t=C(120,3);[(chime(t+i*.22,(587.3,740),.1),drip(t+i*.22,.12,-.5+.25*i)) for i in range(5)]
phone(A(121),4,.14);whoosh(A(121)+.3,.2,.4);t=C(121,5);lampon(t,.2);t=C(121,7);[creak(t+i*.3,.22,.12) for i in range(3)];chime(t+.2,(523.3,659.3,784,987.8),.16)
# ===== scene 13: his name is everywhere
[(swish(A(122)+.1+i*.32,.12),bo(A(122)+.2+i*.32,520+70*i,.18,.18)) for i in range(3)];t=C(122,5);bo(t,380,.2);coin(t+.4,2,.2,.14)
[(put(clack(1.5),A(123)+.1+i*.15,.24),dig(A(123)+.12+i*.15,i*2,.12)) for i in range(3)];t=C(123,3);paper(t,.24);[drip(t+.1+i*.05,.09,-.6+.12*(i%10)) for i in range(18)];t=C(123,6);whoosh(t,.16,.3);t=C(123,9);ping(t,.26);lampon(t+.05,.18)
beam(A(124),1.6,.2);hollow(A(124)+.2,.16);t=C(124,4);board(t,.3);big(t+.1,.28,(392,523.3,659.3,784))
warm(A(125),1.4,.28);t=C(125,3);[bo(t+i*.12,460+50*i,.12,.18) for i in range(5)];crowd(t+.3,1.0,.12);fanf(t+.6,.2)
# ===== scene 14: the case is closed
t=A(126)+.4;whoosh(t-.15,.26,.25);stamp(t+.06,.44);t=C(126,2);creak(t+.1,.5,.22);t=C(126,5);big(t-.05,.38,(392,493.9,587.3,784))
bo(A(127),360,.2);[ping(A(127)+.5+i*.2,.08) for i in range(3)];t=C(127,5);run(t,1.6,.2,.14);phone(t+.2,6,.08)
sting(A(128),.14);t=C(128,1);paper(t,.24);strokes(t+.4,6,1.2,.18);t=C(128,5);hollow(t,.16)
fanf(A(129),.2);t=C(129,3);munch(t,6,.24);t=C(129,6);snore(t+.1,1,.22)
[(pops(A(130)+.1+i*.16,1,.1,.24,440+50*i)) for i in range(5)];ping(B(130)-.2,.2)
# ===== scene 15: hot against cold
warm(A(131),.8,.2);t=C(131,2);shiver(t,.6,.1);t=C(131,3);[put(sweep(.4,[500,900,500],.7,[.2,1,.2]),t+i*.45,.14) for i in range(3)];t=C(131,5);door(t,.22);t=C(131,6);crowd(t,1.1,.2);[bo(t+i*.09,440+36*(i%7),.08,.14) for i in range(12)]
bo(A(132),860,.2);chime(A(132)+.2,(784,987.8,1174.7),.16);t=C(132,3);snap(t,.18)
fanf(A(133),.22);t=C(133,1);run(t,1.4,.22,.09);fire(t,.9,.14);shiver(t+.4,.6,.08);t=C(133,2);big(t+.3,.28,(523.3,659.3,784,1046.5))
fanf(A(134),.2);t=C(134,3);big(t+.5,.36,(392,493.9,587.3,784))
phone(A(135),4,.18);bo(A(135)+.1,620,.16);[pops(A(135)+.3+i*.12,1,.1,.16,460+60*i) for i in range(4)];ping(B(135)-.15,.22)

# ===== music
SC=[(0,'Hyperfun',0,-1),(1,'Desert_City',0,1),(2,'Sneaky_Snitch',0,1),(3,'Spy_Glass',0,2),(4,'Pixel_Peeker_Polka_-_faster',0,-1),(5,'Investigations',0,2),(6,'Quirky_Dog',0,0),(7,'Hidden_Agenda',0,2),(8,'Fanfare_for_Space',0,1),(9,'Lightless_Dawn',0,3),(10,'Run_Amok',0,-1),(11,'Heroic_Age',0,1),
 (12,'Magic_Escape_Room',0,1),(13,'Pixel_Peeker_Polka_-_faster',16,-1),(14,'Fluffing_a_Duck',0,0),(15,'Investigations',16,2),(16,'Desert_City',16,1),(17,'Carefree',0,0),(18,'Spy_Glass',16,2),(19,'Monkeys_Spinning_Monkeys',0,0),(20,'Hyperfun',16,-1),(21,'Hidden_Agenda',16,2),
 (22,'Midnight_Tale',0,2),(23,'Scheming_Weasel_faster',0,-1),(24,'Quirky_Dog',16,0),(25,'Gaslamp_Funworks',0,1),(26,'Fanfare_for_Space',16,1),(27,'Sneaky_Adventure',0,1),(28,'Bittersweet',0,2),(29,'Investigations',32,2),(30,'Merry_Go',0,0),(31,'Heroic_Age',16,1),
 (32,'Desert_City',32,1),(33,'Ibn_Al-Noor',0,1),(34,'Wallpaper',0,1),(35,'Fluffing_a_Duck',16,0),(36,'Ibn_Al-Noor',16,1),(37,'Monkeys_Spinning_Monkeys',16,0),(38,'Desert_City',48,1),(39,'Carefree',16,0),(40,'Quirky_Dog',32,0),(41,'Pixel_Peeker_Polka_-_faster',32,-1),(42,'Wholesome',0,1),
 (43,'Spy_Glass',32,2),(44,'Hidden_Agenda',32,2),(45,'Sneaky_Snitch',16,1),(46,'The_Builder',0,1),(47,'Mischief_Maker',0,1),(48,'The_Builder',16,1),(49,'Magic_Escape_Room',16,1),(50,'Run_Amok',16,-1),(51,'Wallpaper',16,1),(52,'Merry_Go',16,0),(53,'Fluffing_a_Duck',32,0),
 (54,'Investigations',48,2),(55,'Bittersweet',16,2),(56,'Sneaky_Adventure',16,1),(57,'The_Builder',32,1),(58,'Quirky_Dog',48,0),(59,'Heroic_Age',32,1),(60,'Hyperfun',32,-1),(61,'Gaslamp_Funworks',16,1),(62,'Monkeys_Spinning_Monkeys',32,0),
 (63,'Ibn_Al-Noor',32,1),(64,'Sneaky_Snitch',32,1),(65,'The_Builder',48,1),(66,'Wallpaper',32,1),(67,'Mischief_Maker',16,1),(68,'Magic_Escape_Room',32,1),(69,'Comic_Hero',0,-1),(70,'Fanfare_for_Space',32,1),(71,'Merry_Go',32,0),(72,'Scheming_Weasel_faster',16,-1),(73,'Heroic_Age',48,1),(74,'Run_Amok',32,-1),(75,'Ibn_Al-Noor',48,1),
 (76,'Quirky_Dog',24,0),(77,'Desert_City',24,1),(78,'Comic_Hero',16,-1),(79,'Fluffing_a_Duck',48,0),
 (80,'Secret_of_Tiki_Island',0,1),(81,'Pamgaea',0,1),(82,'Mischief_Maker',32,1),(83,'Comic_Hero',32,-1),(84,'The_Builder',24,1),(85,'Hyperfun',48,-1),(86,'Gaslamp_Funworks',32,1),(87,'Fairytale_Waltz',0,1),(88,'Run_Amok',48,-1),(89,'Wholesome',16,1),(90,'Sneaky_Adventure',32,1),
 (91,'Pamgaea',16,1),(92,'Magic_Escape_Room',48,1),(93,'Scheming_Weasel_faster',32,-1),(94,'Gaslamp_Funworks',48,1),(95,'Fairytale_Waltz',16,1),(96,'Merry_Go',48,0),(97,'Perspectives',0,2),(98,'Fanfare_for_Space',48,1),(99,'Carefree',32,0),(100,'Lightless_Dawn',16,3),
 (101,'Monkeys_Spinning_Monkeys',48,0),(102,'Wholesome',32,1),(103,'Fluffing_a_Duck',24,0),(104,'Pixel_Peeker_Polka_-_faster',8,-1),(105,'Wallpaper',48,1),(106,'Quirky_Dog',40,0),(107,'Sneaky_Snitch',48,1),(108,'Hyperfun',24,-1),(109,'Ibn_Al-Noor',24,1),(110,'Heroic_Age',24,1),(111,'Merry_Go',24,0),(112,'Pixel_Peeker_Polka_-_faster',24,-1),
 (113,'Hidden_Agenda',48,2),(114,'Hyperfun',40,-1),(115,'Investigations',24,2),(116,'Run_Amok',24,-1),(117,'Spy_Glass',48,2),(118,'Scheming_Weasel_faster',48,-1),(119,'Midnight_Tale',16,2),(120,'Enchanted_Valley',0,2),(121,'Dream_Catcher',0,2),
 (122,'Carefree',48,0),(123,'The_Builder',40,1),(124,'Floating_Cities',0,2),(125,'Wholesome',48,1),(126,'Heroic_Age',40,1),(127,'Mischief_Maker',48,1),(128,'Dreamy_Flashback',0,1),(129,'Fluffing_a_Duck',40,0),(130,'Wallpaper',24,1),
 (131,'Frost_Waltz',0,1),(132,'Monkeys_Spinning_Monkeys',24,0),(133,'Comic_Hero',48,-1),(134,'Heroic_Age',8,1),(135,'Pixel_Peeker_Polka_-_faster',40,-1)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
