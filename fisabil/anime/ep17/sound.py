# case 17 (the frog that danced, Galvani, Lucia, Volta, the electric ray): effects on every move + music scene by scene.   python ep17/sound.py TL.json VOICEDIR   (run inside ep17/)
# The voice of this case: sparks and tap shoes. A frog that croaks, kicks and taps; discs that ring one tone higher each; a current that hums; two hearts of drum.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def D(i): return B(i)-A(i)
def croak(t,g=.34,f=150,n=2,p=0): [[put(chirp(f*(1+.05*j),f*.78,.032,8),t+i*.26+j*.036,g*(.6+.4*math.sin(j)),p) for j in range(5)] for i in range(n)]
def kick(t,g=.5,p=0): put(boing(.3,340),t,g*.8,p);put(clack(.8),t+.03,g,p);put(sweep(.12,[700,2400],.6,[0,1,0]),t,g*.6,p)
def taps(t,d,st=.14,g=.34): [put(clack([1.5,1.9,1.3,1.9][i%4]),t+i*st,g*(1 if i%4==0 else .6),(-1)**i*.25) for i in range(max(1,int(d/st)))]                    # his tap shoes
def cast(t,d,st=.2,g=.26): [put(clack(2.4),t+i*st+(.05 if i%2 else 0),g,.4) for i in range(max(1,int(d/st)))]
def spark(t,g=.4,p=0): put(sweep(.07,[6500,2400],.8,[1,.5,0]),t,g,p);put(clack(2.6),t,g*.9,p);put(sweep(.09,[5200,3000],.9,[0,1,0]),t+.07,g*.5,p)
def hum(t,d,g=.2,f=98): put(pad([f,f*1.5,f*2.02],d,.25,.35),t,g);[put(sweep(.05,[4200,3000],.8,[0,1,0]),t+i*.19+.03*math.sin(i*5),g*.35,math.sin(i*2)*.6) for i in range(int(d/.19))]
def crank(t,d,g=.24): [put(clack(1.1+.15*(i%3)),t+i*.12,g*(.7+.3*(i%2))) for i in range(int(d/.12))];put(sweep(d,[300,900,1200],.5,[.2,1,.8]),t,g*.5)
def thunder(t,g=.6): put(sweep(.16,[7000,1200],1,[1,.6,0]),t,g);put(chirp(95,38,1.6,1.6),t+.05,g);put(sweep(1.6,[420,120],1.3,[1,.6,.4,0]),t+.05,g*.7)
def disc(t,k=0,g=.4,p=0): put(bell(523.3*2**([0,2,4,7,9,12,14,16,19,21,24][k%11]/12),.7,8),t,g,p);put(clack(1.2),t,g*.8,p)
def discs(t,n,d,g=.3): [disc(t+i*d/n,i,g,-.4+.8*i/max(1,n-1)) for i in range(n)]
def deep(t,d,g=.24): bubbles(t,d,g*.7);put(sweep(d,[300,520,280],.9),t,g*.6)
def whoosh(t,g=.34,d=.5): put(sweep(d,[400,2600,700],.8),t,g)
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def sad(t,g=.24): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def crowdup(t,g=.3): put(chirp(300,700,.4,2),t,g*.6);crowd(t,.9,g)
def clap(t,d,g=.24): [put(sweep(.05,[2600,1500],.9,[1,.4,0]),t+i*.047+.012*math.sin(i*5),g*(.6+.4*math.sin(i*2.1)**2),math.sin(i*1.7)*.8) for i in range(int(d/.047))]
def ping(t,g=.26,p=0): put(bell(1318.5,.5,7),t,g,p);put(bell(1975.5,.5,7),t+.09,g*.8,p)
def rise(t,d,g=.3): put(sweep(d,[300,1700],.5,[.1,1]),t,g)
def warm(t,d,g=.34,f=(196,246.9,293.7,392)): put(pad(list(f),d,.4,.8),t,g)
def stamp(t,g=.7): put(impact(),t,g);put(clack(.42),t,g*.9);put(thump(130,60,.2,14),t,g*.8)
def snore(t,n=1,g=.24): [(put(sweep(.6,[180,420],1.1,[0,1,.6]),t+i*1.3,g),put(chirp(520,700,.4,2),t+.65+i*1.3,g*.4)) for i in range(n)]
def lampon(t,g=.4): put(clack(1.5),t,g);put(sweep(.3,[300,2200],.4),t,g*.3)
def dub(t,g=.5): put(thump(78,46,.18,14),t,g);put(thump(66,42,.16,15),t+.2,g*.7)
def dubs(t,d,r=.8,g=.5): [dub(t+i*r,g) for i in range(max(1,int(d/r)))]
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)

# ===== scene 1: something kicked the plate
tick(A(0),3,.42,.22);t=C(0,4);kick(t,.6);put(bell(1244,.8,6),t+.05,.6);[put(clack(1.6+.2*(i%2)),t+.75+i*.09*(1-.05*i),.4-.04*i,.3) for i in range(7)]
put(boing(.35,560),A(1),.34);bite(C(1,2),3,.4,.36)
steps(A(2),3,.24,.24);t=C(2,2);put(sweep(.25,[600,2200],.6),t,.3);croak(t+.35,.3)
put(boing(.3,480),A(3),.24);t=C(3,2);crossed(t+.5);put(pad([146.8,174.6,220],B(3)-t,.2,.6),t,.24)
rise(A(4),C(4,2)-A(4),.2);kick(C(4,2),.6,.2);kick(C(4,4),.6,.3);sting(C(4,4)+.1,.24)
taps(A(5),C(5,2)-A(5),.15,.34);t=C(5,2);[put(pop(440+70*i),t+i*.2,.24,-.4+.2*i) for i in range(5)]
steps(A(6),4,.32,.22,.6);t=C(6,2);[put(clack(.7),t+.1+i*.16,.44) for i in range(4)];put(clack(.45),t+.8,.5)
croak(A(7)+.02,.3);snore(A(7)+.4,1,.2);t=C(7,3);put(boing(.4,300),t,.4)
put(boing(.35,620),A(8),.36);t=C(8,2);whoosh(t,.4,.6);steps(t,8,.08,.26,1.3)
[put(sweep(.18,[900,1500,900],.4,[0,1,0]),A(9)+.1+i*.36,.24,(-1)**i*.4) for i in range(int(D(9)/.36))]
croak(A(10)+.02,.24);t=C(10,2);[put(clack(1.0),t+i*.18,.24) for i in range(3)];put(sweep(.5,[1800,3000,1500],.4,[0,1,0]),B(10)-.7,.2)
sting(A(11)+.05,.4);taps(C(11,3),B(11)-C(11,3),.15,.4)
stamp(B(11)+.18,.8);spark(B(11)+.3,.5,-.4);spark(B(11)+.5,.5,.4);chime(B(11)+.36,(293.7,440,587.3,880),.34);taps(B(11)+.7,1.5,.14,.34)
# ===== scene 2: the house of sparks
warm(A(12),D(12),.3);t=C(12,6);crank(t-.1,B(12)-t,.3);[spark(t+.15+i*.34,.34,(-1)**i*.5) for i in range(3)]
chime(A(13)+.1,(587.3,784,987.8),.24);t=C(13,2);put(clack(.42),t,.44);purr(t+.2,587.3,.3)
