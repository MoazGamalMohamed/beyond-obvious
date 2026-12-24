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
put(boing(.3,520),A(14),.24);t=C(14,3);put(sweep(.25,[600,1800],.6),t,.34);stamp(t+.25,.3)
[croak(A(15)+.2+i*.3,.24,150+20*i,1,-.5+.5*i) for i in range(4)]
ping(A(16)+.1,.24);t=C(16,3);[put(sweep(.2,[700,1500,700],.4,[0,1,0]),t+.1+i*.4,.24,(-1)**i*.3) for i in range(5)];croak(B(16)-.5,.2)
crank(A(17),C(17,2)-A(17),.4);t=C(17,3);spark(t,.7);zap(t+.03,.4,.44);big(t+.05,.24)
croak(C(18,1),.24);t=C(18,3);crank(t,.5,.24);put(sweep(D(18)*.3,[500,1300],.4,[0,1,0]),t+.2,.24)
put(bell(2637,.6,7),C(19,2),.24);put(bell(3136,.3,9),C(19,3),.34);t=C(19,4);rise(t-.3,.3,.3);t=C(19,7);spark(t,.7,.5);zap(t,.4,.4);kick(t+.06,.5,-.4)
kick(A(20)+.08,.6);whoosh(A(20)+.1,.4);t=C(20,2);put(boing(.4,280),t+.1,.4)
[put(pop(420+30*i),A(21)+.2+i*.1,.24,-.6+.11*i) for i in range(11)];t=C(21,3);chime(t,(659.3,880,1108.7,1318.5),.34);stars(t+.2,5,.8,.14)
[put(clack(1.3+.03*(i%12)),A(22)+.1+i*.07,.24,math.sin(i)*.5) for i in range(int((C(22,3)-A(22)-.15)/.07))];t=C(22,3);taps(t,B(22)-t,.14,.4);cast(t,B(22)-t,.28,.24)
kick(A(23)+.4,.34);put(clack(.6),C(23,2),.4);t=C(23,3);[(paper(t+.05+i*.13,.34,-.6+.4*i),put(clack(.5),t+.3+i*.13,.4,-.6+.4*i)) for i in range(4)]
[(put(sweep(.16,[900,2600],.6),C(24,i)-.08,.34,-.6+.4*i),put(pop(f),C(24,i)+.06,.4,-.6+.4*i)) for i,f in ((0,300),(1,620),(2,460),(3,360))];spark(C(24,1)+.1,.3,-.2);put(bell(880,.5,8),C(24,2)+.1,.3,.2);croak(C(24,3)+.12,.3,150,1,.6)
[put(boing(.14,420),A(25)+.05+i*.2,.24) for i in range(2)];t=C(25,2);sad(t,.24);put(thump(110,50,.25,9),B(25)-.35,.6)
# ===== scene 3: the ghost
put(chirp(420,640,.8,1),A(26)+.1,.2);put(chirp(640,380,.8,1),A(26)+.7,.16);t=C(26,2);put(clack(.6),t+.05,.5);put(boing(.3,440),t+.2,.3)
steps(A(27)+.1,4,.24,.2,1.1);put(chirp(300,560,1.0,1),C(27,2),.2);t=C(27,4);put(sweep(.3,[2400,500],.8),t+.3,.3);stamp(t+.55,.7);put(sweep(.5,[1200,300],1.2,[1,.4,0]),t+.6,.34)
crank(A(28),C(28,3)-A(28),.24);t=C(28,3);put(clack(.7),t+.25,.4);put(sweep(.9,[1200,200],.5,[1,.5,0]),t+.3,.4);snore(t+1.0,1,.2)
put(clack(1.2),C(29,1),.24);t=C(29,2);put(pad([196,233.1,293.7],B(29)-t,.3,.6),t,.24);snore(t+.4,1,.2)
crank(A(30)+.1,D(30)-.3,.4);spark(B(30)-.25,.6)
kick(A(31)+.03,.6);put(boing(.4,260),A(31)+.2,.34);t=C(31,3);croak(t+.1,.24);put(sweep(.3,[600,300],.5),t,.2)
tick(A(32)+.1,4,.3,.3);t=C(32,4);put(chirp(560,320,.6,2),t,.24);crossed(t+.45);steps(t+.7,3,.18,.2,1.0)
sad(A(33)+.05,.3);t=C(33,1);put(clack(2.0),C(33,3),.4);put(sweep(.1,[5000,8000],.5,[0,1,0]),C(33,3)+.05,.4);put(boing(.3,330),B(33)-.5,.24)
# ===== scene 4: the storm
crank(A(34),C(34,2)-A(34),.24);spark(C(34,1),.5);t=C(34,2);spark(t+.1,.34,-.5);thunder(t+.5,.4)
put(sweep(.6,[300,900],.7),A(35),.24);t=C(35,4);thunder(t,.6);rainfx(t,B(35)-t+.1,.2)
rainfx(A(36),D(36),.24);windfx(A(36),D(36),.24);put(clack(1.2),A(36)+.3,.34);[put(sweep(.12,[1300,2400],.5,[0,1,0]),C(36,3)+i*.2,.24,-.4+.2*i) for i in range(5)]
rainfx(A(37),D(37),.3);thunder(A(37)+.3,.7);t=C(37,2);windfx(t,B(37)-t,.44);flap(t+.1,7,.3)
stamp(A(38)+.05,.5);rainfx(A(38),D(38),.2);t=C(38,4);thunder(t+.1,.9);put(sweep(.4,[300,2600,500],1,[1,.4,0]),t+.15,.4)
rainfx(A(39),D(39),.16);[put(clack(2.0),A(39)+.3+i*.075,.2) for i in range(10)];steps(A(39)+.05,3,.1,.24,1.3);put(boing(.3,300),C(39,4),.24)
[(spark(C(40,i),.5),thunder(C(40,i)+.04,.5),kick(C(40,i)+.05,.4)) for i in (0,4)];t=C(40,2);thunder(t,.4);put(sweep(.5,[500,1900,500,1900],.5,[.3,1,.6,.3]),t,.34);rainfx(A(40),D(40),.2)
rainfx(A(41),D(41),.24);thunder(C(41,2),.7);taps(C(41,3),B(41)-C(41,3),.13,.44)
put(clack(.5),C(42,1)+.1,.5);[put(bell(660+50*i,.3,12),C(42,1)+.15+i*.07,.24,-.4+.15*i) for i in range(6)];t=C(42,4);purr(t,440,.24);snore(t+.3,1,.24)
put(boing(.35,520),A(43),.4);t=C(43,2);chime(t+.2,(523.3,659.3,784,1046.5),.3);[put(sweep(.08,[3800,5200,3600],.3,[0,1,0]),t+.4+i*.17,.2,.5) for i in range(4)]
# ===== scene 5: a sunny day on the railing
birds=lambda t,n=4,g=.16:[put(chirp(2600+300*(i%3),3400+200*(i%2),.07,2),t+i*.19,g,.6-.3*i) for i in range(n)]
birds(A(44)+.1,4);[(put(clack(1.0),C(44,2)+.05+i*.22,.34,-.6+.3*i),croak(C(44,2)+.1+i*.22,.2,150+12*i,1,-.6+.3*i)) for i in range(5)]
[put(bell(f,1.0,5),A(45)+.05+i*.09,.34) for i,f in enumerate((1046.5,1568,2093))]
[(put(pop(420+90*i),C(46,k),.4,-.5+.5*i),crossed(C(46,k)+.25)) for i,k in enumerate((0,2,4))];put(boing(.25,240),B(46)-.4,.24)
tick(A(47),6,.26,.24);t=C(47,4);put(chirp(330,190,.8,2),t+.1,.24);snore(t+.5,1,.24)
[put(clack(1.0+.1*(i%4)),A(48)+.1+i*.1,.24,.3) for i in range(int((C(48,2)-A(48)-.1)/.1))];t=C(48,2);put(sweep(.4,[400,900],.7),t+.2,.24);put(bell(740,.9,6),t+.68,.6);spark(t+.7,.7);kick(t+.76,.5,.5)
taps(A(49),D(49),.14,.4);[flap(A(49)+.2+i*.4,3,.2,(-1)**i*.6) for i in range(3)];chime(A(49)+.05,(784,987.8,1174.7,1568),.24)
birds(A(50)+.1,5);t=C(50,4);[put(clack(1.0),t+.1+i*.39,.34) for i in range(4)];[put(boing(.13,360+60*(i%2)),t+.1+i*.39,.24,.4) for i in range(4)]
taps(A(51),D(51),.15,.3);[(put(pop(500+100*j),C(51,k),.34,-.2+.5*j),crossed(C(51,k)+.2)) for j,k in enumerate((1,3))]
rise(A(52),D(52)*.24,.3);crossed(A(52)+(C(52,3)-A(52))*.3+.14);t=C(52,3);put(sweep(.4,[500,1400],.7),t+.05,.34);put(clack(.5),t+.45,.4);spark(t+.5,.4,.4);big(t+.2,.5);clap(t+.4,B(52)-t-.4,.16)
put(sweep(.3,[500,250],.6),A(53)+.1,.24);put(clack(.9),A(53)+.4,.3);zap(A(53)+.2,.5,.2);purr(C(53,3),523.3,.3)
# ===== scene 6: electricity inside
chime(A(54)+.05,(587.3,739.9,880,1174.7),.3);t=C(54,3);put(sweep(.8,[400,1500],.4,[.2,1,.4]),t,.3);hum(t+.6,B(54)-t-.5,.3)
hum(A(55),C(55,3)-A(55),.2,87);snore(A(55)+.4,1,.2);t=C(55,5);put(boing(.2,700),t,.4);spark(t+.03,.6);[put(bell(784*2**(i/6),.3,10),t+.12+i*.08,.24,-.6+.13*i) for i in range(9)];kick(t+.95,.34,.5)
lampon(C(56,1),.5);[(put(clack(1.7),C(56,2)+i*.2,.3),put(sweep(.06,[4200,3000],.8,[0,1,0]),C(56,2)+i*.2,.34)) for i in range(4)];croak(B(56)-.3,.24)
t=C(57,1);stamp(t,.5);chime(t+.05,(440,659.3,880,1318.5),.4);t=C(57,2);stamp(t,.6);spark(t+.1,.5,-.6);spark(t+.3,.5,.6);taps(t+.3,.8,.14,.3)
strokes(A(58)+.05,7,.8,.3);t=C(58,1);paper(t,.4);kick(t+.25,.3);t=C(58,3);thunder(t,.6);[put(thump(100+10*(i%2),60,.12,14),t+.1+i*.12,.5) for i in range(8)];[paper(t+.2+i*.2,.24,(-1)**i*.6) for i in range(5)]
crowd(A(59),D(59),.3);[put(pop(380+60*i),A(59)+.08+i*.12,.34,-.7+.28*i) for i in range(6)];croak(B(59)-.6,.2)
put(boing(.4,260),A(60)+.05,.4);t=C(60,3);[(put(boing(.12,340+50*(i%4)),t+i*.14,.3,-.7+.1*i),put(clack(1.1),t+.07+i*.14,.24,-.7+.1*i)) for i in range(int((B(60)-t)/.14))]
steps(A(61),9,.09,.34,1.3);whoosh(A(61)+.1,.34);t=C(61,3);purr(t+.1,392,.3);[croak(t+.4+i*.3,.24,140+20*i,1,(-1)**i*.6) for i in range(3)]
windfx(A(62),C(62,3)-A(62),.24);stars(A(62)+.1,4,1.0,.14);t=C(62,3);paper(t+.1,.34);put(clack(.7),t+.05,.3);t=C(62,7);put(pad([110,130.8,155.6],1.0,.02,.6),t,.44);put(clack(.42),t,.44)
# ===== scene 7: Volta
big(A(63)+.02,.44);whoosh(A(63)+.1,.3);t=C(63,2);put(pop(300),t+.03,.5);ping(t+.3,.3);[put(sweep(.1,[900,1500],.4,[0,1,0]),t+.7+i*.5,.2) for i in range(2)]
put(clack(1.0),A(64)+.3,.3);put(bell(1244,.4,8),A(64)+.6,.24);t=C(64,3);taps(t,B(64)-t,.14,.44);cast(t,B(64)-t,.28,.3)
clap(A(65),C(65,2)-A(65),.44);t=C(65,2);rise(t,.5,.2);[put(bell(1760,.3,10),t+.6+i*.35,.3) for i in range(int((B(65)-t-.6)/.35))]
taps(A(66),C(66,2)-A(66),.11,.44);t=C(66,2);put(boing(.2,240),t+.3,.24,-.6);t=C(66,5);spark(t,.6,.5);chime(t+.05,(659.3,830.6,987.8,1318.5),.34);taps(t+.1,B(66)-t,.12,.44)
put(bell(587.3,.8,6),C(67,1),.5,-.5);put(bell(440,.8,6),C(67,2),.5,.5)
clap(A(68)+.05,.7,.2);purr(A(68)+.3,587.3,.3);t=C(68,3);rise(t+.1,.6,.24);t=C(68,6);spark(t,.7);zap(t+.02,.7,.4);put(bell(587.3,.7,6),t,.3,-.4);put(bell(880,.7,6),t,.3,.4)
[put(clack(2.0),A(69)+i*.075,.16,-.6) for i in range(int(D(69)/.075))];croak(A(69)+.02,.24);put(boing(.3,380),C(69,2),.24)
t=C(70,1);put(clack(1.0),t,.4);[put(bell(1568,.5,6),t+.05+i*.13,.44,.3) for i in range(5)];kick(t+.05,.4,.3)
put(pad([130.8,155.6,196],C(71,2)-A(71),.05,.3),A(71),.4);t=C(71,2);big(t,.6);stars(t+.1,6,1.0,.18)
put(sweep(D(72)*.6,[300,800],.5,[.2,1,.5]),A(72)+.2,.24);put(bell(587.3,.5,8),A(72)+.3,.24,.3);put(bell(1760,.5,8),A(72)+.5,.24,.5);put(boing(.35,520),B(72)-.6,.3)
splat(C(73,0)+.12,.4,-.2);splat(C(73,2)+.12,.4,.2);t=C(73,3);spark(t+.05,.4);t=C(73,4);zap(t,.6,.34);[put(boing(.12,620-40*i),t+.1+i*.13,.34,(-1)**i*.4) for i in range(6)]
bite(A(74)+.05,4,.5,.44);purr(C(74,3),659.3,.34)
put(boing(.3,440),A(75),.24);[put(chirp(520+40*(i%2),420,.09,4),A(75)+.3+i*.14,.16) for i in range(5)];put(clack(1.5),A(75)+.9,.24);put(chirp(300,180,.4,2),A(75)+1.1,.2)
# ===== scene 8: two teams
whistle=lambda t,g=.34:[put(chirp(2300+60*(i%2),2360,.05,3),t+i*.045,g) for i in range(9)]
whistle(A(76)+.05,.24);stamp(C(76,2),.5)
crowd(A(77),D(77),.4);[croak(A(77)+.1+i*.22,.24,140+15*(i%3),1,(-1)**i*.6) for i in range(5)];t=C(77,2);[put(bell(740+110*(i%4),.4,9),t+.05+i*.14,.3,(-1)**i*.6) for i in range(8)];[put(clack(.8),A(77)+.1+i*.4,.3) for i in range(6)]
stamp(A(78)+.05,.5);put(bell(587.3,.7,6),C(78,3),.34,-.5);put(bell(440,.7,6),C(78,3)+.12,.34,.5)
warm(A(79),C(79,4)-A(79),.3);t=C(79,5);sting(t,.4);chime(t+.05,(440,587.3,880),.3)
t0=A(80)+.3;put(sweep(C(80,3)-t0,[500,1600,700],.8,[.3,1,.5]),t0,.34);[put(bell(440+90*(i%3),.6,8),t0+.5+i*.2,.34,-.3+.15*i) for i in range(6)];[(put(pop(360),C(80,k),.34,p),crossed(C(80,k)+.3)) for k,p in ((3,-.4),(5,.4))]
put(boing(.35,480),A(81)+.05,.34);put(chirp(330,560,.35,2),B(81)-.45,.24)
put(sweep(C(82,4)-A(82)-.3,[1200,400],.4,[.3,1,.4]),A(82)+.2,.24);splat(C(82,4)-.35,.3);t=C(82,4);[put(clack(1.0),t+.1+i*.3,.3) for i in range(int((B(82)-t)/.3))];rise(t+.2,B(82)-t-.1,.3)
kick(A(83)+.07,.7);put(thump(180,70,.16,16),A(83)+.2,.7);whoosh(A(83)+.22,.44,.6);t=C(83,4);big(t,.5);taps(t+.2,B(83)-t-.2,.14,.34)
t=A(84)+.28;put(sweep(.25,[1200,500],.9,[1,.5,0]),t,.44);whistle(t+.05,.34);crowdup(t+.05,.5);clap(t+.2,D(84)-.4,.3);[put(thump(140-20*i,70,.12,16),t+.7+i*.28,.4,.3) for i in range(2)]
put(pad([146.8,174.6,207.7],C(85,2)-A(85),.05,.4),A(85),.34);[kick(A(85)+.25+i*.63,.2,.5) for i in range(2)];t=C(85,2);stamp(t+.2,.6);put(sweep(.3,[400,1600],.7),t+.05,.34)
bubbles(A(86)+.1,.8,.24);spark(A(86)+.6,.34,.4);t=C(86,5);put(boing(.3,300),t,.5);whoosh(t+.05,.44,.5)
[put(sweep(1.0,[500,1500,500],1.0,[0,1,0]),A(87)+i*.9,.24,(-1)**i*.4) for i in range(2)];put(bell(2093,.4,9),A(87)+.4,.2);put(bell(2489,.4,9),A(87)+.6,.2);croak(B(87)-.5,.2)
put(sweep(.4,[3000,5000],.6,[0,1,0]),A(88)+.1,.14);t=C(88,3);deep(t,B(88)-t,.5);put(pad([82.4,98,123.5],B(88)-t+.3,.3,.8),t,.5);sting(t+.75,.34)
# ===== scene 9: the ray
deep(A(89),D(89),.4);zap(A(89)+.1,D(89)-.3,.44);[spark(A(89)+.15+i*.33,.4,(-1)**i*.6) for i in range(4)]
bubbles(A(90),1.2,.3);t=C(90,2);stamp(t,.6);thunder(t+.05,.3);t=C(90,3);hum(t,B(90)-t,.4,82);rise(t+.1,.5,.24)
deep(A(91),D(91),.24);put(boing(.3,520),A(91)+.1,.3);t=C(91,2);steps(t,4,.13,.2,1.4);rise(t+.2,B(91)-t-.1,.24)
zap(A(92),.8,.6);thunder(A(92),.34);[spark(A(92)+.05+i*.12,.4,(-1)**i*.6) for i in range(5)];t=C(92,2);[put(bell(1318.5*2**([0,4,7,12,7,4][i%6]/12),.4,8),t+i*.13,.3,math.sin(i)*.7) for i in range(int((B(92)-t)/.13))]
deep(A(93),D(93),.3);bubbles(A(93)+.3,1.4,.4);put(chirp(200,110,.9,1.6),B(93)-1.1,.3)
bubbles(A(94),D(94),.24);put(sweep(.3,[800,1500],.6),A(94)+.3,.24);put(bell(1568,.5,9),A(94)+.6,.24)
discs(A(95)+.05,12,C(95,2)-A(95)-.1,.24);t=C(95,5);[disc(t+.12+i*.143,i,.4) for i in range(int((B(95)-t-.1)/.143))]
[disc(A(96)+.1+i*.31,i,.3,.4) for i in range(int((C(96,3)-A(96)-.1)/.31))];t=C(96,3);rise(t-.2,.4,.24);t=C(96,5);big(t,.6);lampon(t,.4)
[splat(A(97)+.05+i*.167,.24,.3) for i in range(6)];put(bell(1568,.5,8),A(97)+1.1,.34)
[(put(clack(.9),A(98)+.1+i*.13,.44,-.3+.1*i),put(bell(660+70*(i%3),.25,12),A(98)+.1+i*.13,.24)) for i in range(6)];[put(clack(1.6),A(98)+1.0+i*.09,.2) for i in range(6)]
deep(A(99),D(99),.24);chime(A(99)+.15,(784,987.8,1318.5),.24);put(boing(.3,300),B(99)-.4,.24)
# ===== scene 10: the first battery
disc(A(100)+.35,4,.6);stars(A(100)+.4,4,.9,.14);t=C(100,4);disc(t+.55,0,.8);stamp(t+.55,.4)
paper(C(101,1)+.05,.44);t=C(101,2);put(sweep(C(101,4)-t+.3,[900,1600,900],.7,[.2,1,.4]),t,.34);bubbles(t+.1,.8,.3);[put(clack(2.6),C(101,3)+i*.06,.2,-.4) for i in range(12)];disc(B(101)-.12,2,.5);splat(B(101)-.12,.3)
[(disc(C(102,k)+.2,2*j+1,.6),disc(C(102,k)+.27,2*j+2,.5),stamp(C(102,k)+.2,.24)) for j,k in enumerate((1,2,3))]
discs(A(103)+.05,14,C(103,2)-A(103)-.15,.24);discs(C(103,3),7,.5,.3);discs(C(103,5),12,.6,.34);[stamp(x,.34) for x in (A(103)+.75,C(103,3)+.5,C(103,5)+.62)]
put(sweep(.7,[300,1300],.4),A(104)+.15,.3);t=C(104,3);[put(chirp(210-20*i,150-15*i,.28,2),t+.1+i*.3,.34) for i in range(4)];[put(clack(1.8),t+.1+i*.11,.24,.3) for i in range(9)]
rise(A(105)+.4,D(105)-.3,.4);[put(clack(1.0),A(105)+.2+i*.32,.24) for i in range(5)]
t=A(106);zap(t,C(106,3)-t,.6);stamp(t+.02,.7);[spark(t+.1+i*.15,.5,(-1)**i*.6) for i in range(5)];t=C(106,3);hum(t,B(106)-t+.2,.5);chime(t+.1,(392,587.3,784,1174.7),.3)
t=C(107,1);spark(t-.05,.8);zap(t,.5,.44);t=C(107,3);put(sweep(.8,[2600,300],.7,[1,.3,0]),t,.34);t=C(107,4);deep(t,B(107)-t+.2,.5);hum(t,B(107)-t+.2,.34,130.8);warm(t,B(107)-t+.2,.4,(261.6,329.6,392,523.3))
big(A(108)+.05,.7);clap(A(108)+.3,D(108)-.3,.3);crowdup(A(108)+.4,.34);hum(A(108)+.2,D(108)-.2,.2)
put(boing(.35,440),A(109)+.05,.3);put(sweep(.6,[500,900],.4),A(109)+.4,.3)
stamp(A(110)+.03,.7);whistle(A(110)+.1,.3);t=C(110,3);put(pop(300),t+.05,.4,-.4);t=C(110,4);put(pop(620),t+.05,.4,.4);crossed(t+.35)
hum(A(111),.8,.24);[ (put(pop(400+100*j),C(111,k),.44,-.2+.3*j)) for j,k in enumerate((2,4,6))];ring(C(111,2)+.1,1,.24);put(chirp(120,190,.7,1.4),C(111,4)+.1,.34);[put(clack(1.6+.2*(i%2)),C(111,6)+.1+i*.11,.3,.5) for i in range(5)]
put(sweep(.4,[700,1700],.6),A(112)+.05,.24);t=C(112,5);stamp(t,.6);chime(t+.05,(523.3,659.3,784,1046.5),.4);spark(t+.1,.34)
taps(A(113),C(113,5)-A(113),.16,.24);t=C(113,5);kick(t+.08,.6);big(t+.15,.4)
# ===== scene 11: who was right?
t=C(114,1);big(t,.6);crowdup(t,.5);clap(t+.1,C(114,3)-t,.3);t=C(114,3);rainfx(t,B(114)-t+.1,.2);sad(t+.2,.34)
crowd(A(115),C(115,3)-A(115),.34);clap(A(115)+.1,C(115,3)-A(115)-.1,.2);t=C(115,3);windfx(t,B(115)-t,.3);[drip(t+.5+i*.7,.24,.5) for i in range(2)];croak(B(115)-.5,.16)
warm(A(116),D(116),.34,(220,277.2,329.6,440));dub(A(116)+.5,.34)
put(pad([174.6,220,261.6],D(117)+.3,.5,1),A(117),.4);tick(A(117),3,.5,.16);t=C(117,2);put(sweep(.7,[1800,400],.5,[1,.3,0]),t+.4,.24)
[put(bell(f,1.0,4),A(118)+.1+i*.3,.3) for i,f in enumerate((523.3,466.2,392,349.2))];drip(A(118)+1.4,.3)
[put(clack(1.0+.1*(i%2)),A(119)+.05+i*.075,.24,math.sin(i)*.4) for i in range(int((C(119,4)-A(119))/.075))];whoosh(A(119)+.1,.34,1.4);put(bell(880,.8,6),C(119,3),.34);t=C(119,4);put(clack(.8),t+.1,.4,-.4);put(clack(.8),t+.3,.4,.2);hum(t+.4,B(119)-t-.3,.2)
for i in range(3):
    t=A(120)+i*1.21
    if t+.6<B(120)+.3: spark(t+.28,.5,-.4);put(clack(1.4),t+.32,.44);ping(t+.33,.34);put(clack(1.4),t+.66,.4)
big(C(120,2),.4)
stars(A(121)+.05,6,1.4,.18);warm(A(121),D(121),.44,(261.6,329.6,392,493.9))
put(sweep(.4,[500,1300],.6),A(122)+.1,.24);chime(A(122)+.4,(523.3,659.3,784,987.8),.3)
hum(A(123),C(123,3)-A(123),.3);spark(A(123)+.3,.4,-.3);kick(C(123,3)-.25,.24,.4);t=C(123,3);[spark(t+.1+i*.3,.44,(-1)**i*.4) for i in range(5)];put(bell(587.3,.6,7),t,.34,-.4);put(bell(880,.6,7),t+.1,.34,.4)
rise(A(124)+.5,C(124,5)-A(124)-.4,.24);t=C(124,5)-.2;put(clack(.6),t+.45,.6);lampon(t+.47,.5);big(t+.5,.6)
# ===== scene 12: you are electric too
[put(clack(.7),A(125)+.1+i*.11,.3) for i in range(8)];t=A(125)+(C(125,3)-A(125))*.55;put(pop(300),t+.05,.6);chime(t+.1,(659.3,830.6,987.8,1318.5),.4);t=C(125,5);spark(t,.6,.5);hum(t,B(125)-t,.34)
[spark(A(126)+.1+i*.22,.4,(-1)**i*.6) for i in range(4)];put(boing(.3,560),A(126),.3);t=C(126,2);[lampon(t+.1+i*.333,.34) for i in range(int((B(126)-t)/.333))]
[put(sweep(.06,[1500,2300],.4,[0,1,0]),A(127)+.1+i*.24,.24) for i in range(int((C(127,2)-A(127))/.24))];t=C(127,2);n=11;d=B(127)-t-.55;[put(bell(523.3*2**(i*2/12/1.2),.25,12),t+.1+i*d/n,.3,-.4+.08*i) for i in range(n)];spark(B(127)-.5,.6,.4);chime(B(127)-.48,(1046.5,1318.5,1568),.34)
put(chirp(110,170,D(128),1),A(128),.34);[put(sweep(.4,[500,1500,400],.9,[0,1,0]),A(128)+.2+i*.7,.3,(-1)**i*.6) for i in range(3)];zap(A(128)+.3,1.0,.4);whoosh(A(128)+.3,.5,.9)
dubs(A(129)+.1,D(129)-.2,.588,.7);put(boing(.3,600),A(129)+.05,.24)
dubs(A(130),D(130),.74,.6);[(spark(A(130)+.02+i*.74,.44,.2),put(bell(1174.7,.5,7),A(130)+.05+i*.74,.24)) for i in range(int(D(130)/.74)+1)]
[dub(A(131)+i*.417,.5) for i in range(int(D(131)/.417))];[put(clack(1.6),A(131)+.1+i*.045,.16,.4) for i in range(int(D(131)*.6/.045))];big(A(131)+D(131)*.63,.6)
taps(A(132),D(132),.143,.44);cast(A(132),D(132),.286,.3);crowd(A(132),D(132),.24);dubs(A(132),D(132),.57,.3)
# ===== scene 13: the heart that forgot
t=A(133);dub(t+.05,.6);dub(t+.8,.6);dub(t+1.3,.4);dub(t+1.45,.24);put(clack(.6),t+D(133)*.72,.4,.4);put(clack(.9),t+D(133)*.8,.3,.5);put(pad([146.8,174.6,207.7],D(133)*.6,.3,.6),t+D(133)*.4,.34)
put(sweep(D(134)*.4,[400,1100],.5),A(134)+.3,.24);t=A(134)+D(134)*.55;put(sweep(D(134)*.25,[700,1800],.4),t,.24);t=A(134)+D(134)*.8;spark(t,.4);dubs(t,B(134)-t+.2,.77,.7);chime(t+.05,(784,987.8,1174.7),.3)
put(clack(.9),A(135)+.12,.4,.4);put(sweep(.3,[500,1200],.6),A(135)+.1,.24);lampon(C(135,1),.4);chime(C(135,2),(523.3,659.3,1046.5),.34)
dubs(A(136),D(136),.667,.6);[put(boing(.14,330),A(136)+.05+i*.667,.24,-.4) for i in range(4)];chime(C(136,2),(440,587.3,880),.34)
[(spark(A(137)+i*.667,.4,-.5),dub(A(137)+.333+i*.667,.6),put(sweep(.05,[2600,1500],.9,[1,.4,0]),A(137)+.333+i*.667,.4,.5)) for i in range(int(D(137)/.667)+1)]
dubs(A(138),C(138,4)-A(138),.77,.4);warm(A(138),D(138),.34);t=C(138,4);d=(B(138)-t)*.72;[put(bell(784*2**([0,2,4,7,9,12][i%6]/12),.3,10),t+.05+i*d/43,.16+.002*i,-.6+.028*i) for i in range(43)];big(t+d+.05,.5)
dubs(A(139),D(139),.9,.5);warm(A(139),D(139),.5,(261.6,329.6,392,523.3));clap(C(139,2),.7,.14)
# ===== scene 14: closed
t=C(140,1);stamp(t+.06,1.0);gv=t+.3;chime(gv,(523.3,659.3,784,1046.5),.24);t=C(140,5);spark(t,.7,.4);whoosh(t,.44);put(chirp(500,1100,.6,1.5),t+.05,.24);big(t+.1,.34)
kick(C(141,2)-.03,.6,-.3);t=C(141,2)+.05;put(chirp(90,150,.7,2),t,.5);put(sweep(.7,[300,2200],.8,[.2,1,.5]),t,.4);warm(t+.2,B(141)-t,.5,(293.7,370,440,587.3))
put(sweep(.4,[500,1400],.6),A(142)+.2,.24);put(sweep(.06,[2600,1200],1,[1,.4,0]),A(142)+.7,.7);put(clack(.6),A(142)+.7,.6);chime(A(142)+.75,(440,554.4,659.3,880),.34)
snore(A(143)+.05,2,.24);croak(B(143)-.4,.2)
steps(A(144),int(D(144)/.39),.39,.24,1.3);crowd(A(144)+.3,D(144)-.3,.3);clap(C(144,2),B(144)-C(144,2),.2)
put(clack(1.8),A(145)+.35,.6);lampon(A(145)+.4,.5);t=C(145,1);big(t,.5);taps(t,B(145)-t,.143,.5);cast(t,B(145)-t,.286,.34);clap(t+.4,B(145)-t-.4,.24);crowdup(t+.1,.4)
hum(A(146),C(146,5)-A(146),.24);[spark(A(146)+.2+i*.5,.34,.3) for i in range(4)];t=C(146,5);[(lampon(t+.05+i*.42,.34),spark(t+.03+i*.42,.4,-.6+.4*i),put(pop(400+90*i),t+.05+i*.42,.34,-.6+.4*i)) for i in range(4) if t+i*.42<B(146)]
[spark(A(147)+.22+i*.14,.5) for i in range(3)];lampon(A(147)+.45,.6);put(sweep(.9,[200,500],1.0,[.2,1,.5]),A(147)+.45,.34);put(bell(1318.5,.9,6),B(147)-.4,.44)
[put(pop(400+60*(i%5)),A(148)+.1+i*.23,.34,-.2+.12*i) for i in range(8)];ping(C(148,3),.34)
# ===== scene 15: the elephant that beats time
trumpet=lambda t,g=.4:(put(chirp(330,620,.28,2),t,g),put(chirp(495,930,.28,2),t,g*.6),put(chirp(620,540,.45,3),t+.27,g),put(chirp(930,810,.45,3),t+.27,g*.5))
put(pad([110,130.8,164.8],C(149,3)-A(149),.3,.4),A(149),.34);tick(A(149)+.1,4,.4,.24);t=C(149,3);stamp(t,.5);trumpet(t+.1,.34);[(put(bell(293.7,1.2,4),t+.05+i*.625,.5),put(bell(587.3,1.0,5),t+.05+i*.625,.3)) for i in range(int((B(149)-t)/.625)+1)]
put(boing(.35,620),A(150),.4);t=C(150,1);steps(t,3,.25,.2,1.2);put(chirp(280,220,.4,2),t+.7,.24);tick(t,3,.5,.2)
put(chirp(180,240,.35,2),A(151)+.05,.4);t=A(151)+.35;[put(clack(1.0+.2*(i%3)),t+i*.12,.34,math.sin(i)*.3) for i in range(int((C(151,3)-t)/.12))];put(bell(1568,.4,9),t+.6,.34);t=C(151,3);put(bell(880,.5,6),t+.1,.24);chime(t+.4,(587.3,784,987.8),.24)
windfx(A(152),D(152),.24);stars(A(152),6,D(152),.14);t=C(152,3);sting(t,.4);spark(t+.25,.3)
put(sweep(.5,[1500,400],.7),A(153)+.1,.24);snore(A(153)+.3,1,.2);t=B(153)-.1;put(clack(1.5),t,.6);put(sweep(.5,[1200,200],.5,[1,.4,0]),t,.24);snore(t+.4,1,.34);croak(t+1.7,.2,140,1)

# ===== music
SC=[(0,'Hidden_Agenda',0,2),(1,'Sneaky_Snitch',0,1),(3,'Spy_Glass',0,2),(5,'Quirky_Dog',0,0),(6,'Lightless_Dawn',0,3),(7,'Run_Amok',0,0),(9,'Scheming_Weasel_faster',0,-1),(11,'Heroic_Age',0,1),
 (12,'Fairytale_Waltz',0,1),(14,'Carefree',0,0),(16,'The_Builder',0,1),(18,'Investigations',0,2),(20,'Fluffing_a_Duck',0,0),(22,'Monkeys_Spinning_Monkeys',0,0),(23,'Hidden_Agenda',32,2),(25,'Hyperfun',0,-1),
 (26,'Sneaky_Adventure',0,1),(28,'Gaslamp_Funworks',0,1),(29,'Spy_Glass',32,2),(30,'Pixel_Peeker_Polka_-_faster',0,-1),(32,'Merry_Go',0,0),
 (34,'Magic_Escape_Room',0,1),(36,'Midnight_Tale',0,2),(38,'Lightless_Dawn',32,3),(39,'Sneaky_Snitch',32,1),(40,'Comic_Hero',0,-1),(42,'Dreamy_Flashback',0,1),(43,'Heroic_Age',32,1),
 (44,'Pamgaea',0,1),(46,'Wholesome',0,1),(48,'Investigations',32,2),(49,'Quirky_Dog',32,0),(51,'Hyperfun',32,-1),(53,'Carefree',32,0),
 (54,'Dream_Catcher',0,2),(56,'Run_Amok',32,0),(57,'Fanfare_for_Space',0,1),(59,'Merry_Go',32,0),(60,'Scheming_Weasel_faster',32,-1),(62,'Hidden_Agenda',48,2),
 (63,'Heroic_Age',48,1),(65,'Gaslamp_Funworks',32,1),(66,'Pixel_Peeker_Polka_-_faster',32,-1),(67,'Magic_Escape_Room',32,1),(69,'Fluffing_a_Duck',32,0),(71,'Comic_Hero',32,-1),(72,'Sneaky_Adventure',32,1),(74,'Carefree',48,0),
 (76,'Hyperfun',48,-1),(79,'Fairytale_Waltz',32,1),(80,'The_Builder',32,1),(82,'Spy_Glass',48,2),(83,'Comic_Hero',48,-1),(85,'Investigations',48,2),(87,'Secret_of_Tiki_Island',0,1),(88,'Midnight_Tale',32,2),
 (89,'Lightless_Dawn',48,3),(91,'Monkeys_Spinning_Monkeys',32,0),(92,'Run_Amok',48,0),(93,'Sneaky_Snitch',48,1),(94,'Dream_Catcher',32,2),(96,'Heroic_Age',16,1),(97,'Quirky_Dog',48,0),(98,'Gaslamp_Funworks',48,1),
 (100,'The_Builder',48,1),(102,'Pixel_Peeker_Polka_-_faster',48,-1),(104,'Fluffing_a_Duck',48,0),(105,'Hidden_Agenda',16,2),(106,'Hyperfun',16,-1),(107,'Floating_Cities',0,2),(108,'Fanfare_for_Space',16,1),(109,'Sneaky_Snitch',16,1),(111,'Pamgaea',32,1),(113,'Comic_Hero',16,-1),
 (114,'Heroic_Age',0,1),(115,'Merry_Go',48,0),(116,'Wholesome',32,1),(117,'Bittersweet',0,2),(119,'Investigations',16,2),(121,'Bittersweet',32,2),(123,'Enchanted_Valley',0,2),
 (125,'Magic_Escape_Room',48,1),(126,'Quirky_Dog',16,0),(128,'Scheming_Weasel_faster',48,-1),(129,'Carefree',16,0),(130,'Dream_Catcher',48,2),(132,'Monkeys_Spinning_Monkeys',48,0),
 (133,'Lightless_Dawn',16,3),(134,'Floating_Cities',32,2),(135,'Fairytale_Waltz',48,1),(138,'Wholesome',48,1),(139,'Bittersweet',16,2),
 (140,'Heroic_Age',48,1),(141,'Pamgaea',48,1),(143,'Dreamy_Flashback',32,1),(144,'Run_Amok',16,0),(146,'Gaslamp_Funworks',16,1),(147,'Fluffing_a_Duck',16,0),(148,'Merry_Go',16,0),
 (149,'Desert_City',0,1),(151,'Heroic_Age',16,1),(153,'Dreamy_Flashback',0,1)]
D2={52:3,85:2,114:3,115:3,145:1,149:3}
D3={52:('Fanfare_for_Space',32,1),85:('Hyperfun',32,-1),114:('Bittersweet',48,2),115:('Lightless_Dawn',8,3),145:('Quirky_Dog',24,0),149:('Desert_City',16,0)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
