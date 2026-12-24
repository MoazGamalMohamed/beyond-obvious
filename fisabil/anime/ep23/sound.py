# case 23 (Inge Lehmann hears the heart of the Earth): effects on every move + music scene by scene.   python ep23/sound.py TL.json VOICEDIR   (run inside ep23/)
# The voice of this case: a running postman, his slow swaying brother, a needle on paper, trembling ground, oat boxes, and an iron heart that rings like a very deep bell.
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

# ===== scene 1: the letters of an earthquake
quakefx(.1,.9,.3);t=C(0,3);[letter(t+i*.28,.2) for i in range(3)];flap(t+.2,5)
run(A(1),D(1),.2);t=C(1,3);put(sweep(1.2,[300,900,240],.7,[.1,1,.2]),t,.3);bo(t+.6,760,.2)
bo(A(2),620,.22);t=C(2,3);chime(t+.2,(659.3,830.6,987.8,1318.5),.22)
hush(A(3),.5,.14);t=C(3,3);heart(t+.1,2,.7,.42);dark(t,1.2,.2)
dark(A(4),D(4),.26);t=C(4,3);flap(t,4,.14);low(t+.6,.8,.26)
[put(clack(.6),A(5)+.4+i*.17,.24) for i in range(3)];creak(C(5,2),.5,.2)
hollow(A(6),.16);t=C(6,2);letter(t,.3);t=C(6,4);boom(t+.3,.4)
bo(A(7),340,.24);t=C(7,4);sad(t,.18);bo(B(7)-.3,250,.2)
[put(clack(1.2+.2*(i%3)),A(8)+.3+i*.12,.1) for i in range(5)];t=C(8,3);stamp(t+.2,.3);t=C(8,5);rise(t-.2,.4,.2);ping(t+.3,.24)
pen(A(9)+.2,4,.6,.2);t=C(9,4);chime(t+.2,(523.3,659.3,784,1046.5),.2)
dark(A(10),D(10)+.2,.28);put(sweep(.7,[300,900,300],.8,[0,1,0]),A(10)+.6,.2);t=C(10,4);heart(t+.2,2,.8,.4)
fanf(A(11),.22);t=C(11,3);big(t+.5,.36,(392,493.9,587.3,784))
# ===== scene 2: the girl and the floor
big(A(12)-1.6,.3,(523.3,659.3,784,1046.5));bikeb=lambda t,g=.18:[put(bell(2093,.35,9),t+i*.12,g) for i in range(2)];bikeb(A(12)+.4);bikeb(A(12)+1.6,.13)
warm(A(13),1.8,.26);[put(chirp(2100+200*(i%3),2600,.09,8),A(13)+.3+i*.4,.09,.5) for i in range(5)];paper(C(13,3),.2)
t=C(14,1);quakefx(t,1.4,.44);[put(bell(1760+160*(i%4),.2,14),t+.1+i*.11,.1,-.5+(i*.618%1)) for i in range(10)]
bo(A(15),560,.22);t=C(15,6);[bikeb(t+i*.35,.16) for i in range(3)];run(t,.8,.1,.14)
rumble(A(16),.9,.14);t=C(16,3);twang(t,.2,3);[ping(t+.4+i*.3,.12,-.5+.5*i) for i in range(3)]
[put(bell(1046.5,.5,6),A(17)+.1+i*.22,.18) for i in range(3)];t=C(17,3);steps(t,10,.1,.2);pops(t+.3,6,.1,.16)
[put(sweep(.2,[900,1900,900],.8,[0,1,0]),A(18)+.1+i*.22,.2) for i in range(4)];t=C(18,2);[snap(t+i*.2,.16) for i in range(3)];t=C(18,3);boxs(t+.15,.4);whoosh(t+.2,.24)
bo(A(19),640,.2);t=C(19,3);boxs(t-.25,.4);big(t+.2,.28,(659.3,784,987.8,1318.5));t=C(19,4);[snap(t+.1+i*.2,.18) for i in range(4)]
low(A(20)+.3,.8,.16);[paper(A(20)+.2+i*.5,.18) for i in range(max(2,int(D(20)/.5)))];sad(B(20)-.5,.14)
stamp(A(21),.24);t=C(21,1);rise(t,.5,.24);[boxs(t+.1+i*.16,.24) for i in range(4)]
bo(A(22),420,.22);t=C(22,3);[put(clack(1.0),t+i*.12,.16) for i in range(4)];bo(B(22)-.35,560,.2)
# ===== scene 3: the machine that writes
count(A(23),.7,.16);t=C(23,1);door(t,.34);creak(t+.2,.6,.2);tick(t+.4,6,.25,.16)
needle(A(24),D(24)*.5,.18);t=C(24,3);quakefx(t,1.0,.36);needle(t,1.0,.2)
[(boxs(A(25)+.15+i*.5,.34),bo(A(25)+.1+i*.5,600,.2)) for i in range(max(2,int(D(25)*.55/.5)))];needle(C(25,2),.7,.18);bo(B(25)-.3,480,.18)
needle(A(26),.8,.2);t=C(26,3);put(sweep(1.4,[1400,700,1700],.4,[.6,1,.2]),t,.16);twang(t+.9,.18,5)
ping(C(27,1),.2);paper(C(27,2),.26);t=C(27,3);lead(t+.1,.5);creak(t+.2,.6,.2)
quakefx(A(28),1.2,.42);t=C(28,3);iron(t+.1,.28,5);warm(t,1.0,.2)
snore(A(29)+.2,1,.16);bo(A(29),300,.2);t=C(29,2);ping(t+.2,.2);chime(t+.4,(784,987.8,1318.5),.16)
needle(A(30),.7,.18);t=C(30,3);[ping(t+.1+i*.35,.18,-.6+.6*i) for i in range(3)];stamp(t+1.2,.34)
windfx(A(31),1.2,.12);t=C(31,5);pen(t,4,.6,.16);bo(B(31)-.2,360,.16)
fanf(A(32),.24);t=C(32,4);bo(t+.1,420,.22);low(t+.3,.5,.18)
# ===== scene 4: two brothers
quakefx(A(33),1.0,.42);t=C(33,3);boom(t,.36);run(t+.1,1.0,.22);sway(t+.3,1.2,.14)
bo(A(34),520,.2);t=C(34,2);put(sweep(.25,[1600,500],.7,[1,.4,0]),t,.26);t=C(34,3);put(boing(.5,300),t,.3);t=C(34,4);put(sweep(.6,[400,3200],.7,[.3,1,0]),t,.34);run(t,.6,.24)
sway(A(35),D(35),.2);t=C(35,2);[bo(t+i*.45,300+90*(i%2),.18,.4) for i in range(4)];creak(t+.2,.6,.14)
run(A(36),D(36)*.4,.24);t=C(36,2);[put(bell(f,.4,6),t+i*.16,.18,-.4+.2*i) for i,f in enumerate((784,987.8,784,1174.7,987.8))]
run(A(37),D(37),.18);t=C(37,4);stones(t,6,.6,.26);t=C(37,5);bubbles(t,.6,.24);t=C(37,6);fire(t,.6,.2);iron(t+.1,.2,7)
sway(A(38),.7,.18);t=C(38,2);waves(t,1.4,.24);bo(t+.5,260,.22);drip(t+.9,.24)
ping(A(39),.24);t=C(39,3);boxs(t+.7,.44);put(boing(.5,200),t+.72,.28);run(t,.6,.14)
run(A(40),D(40)*.4,.16);t=C(40,2);put(sweep(.4,[1800,500],.8,[1,.4,0]),t,.24);t=C(40,6);bubbles(t,.5,.24);ping(t+.3,.2)
warm(A(41),1.6,.3);[bo(A(41)+.5+i*.25,560+40*i,.14) for i in range(3)];chime(C(41,3),(523.3,659.3,784),.18)
fanf(A(42),.2);t=C(42,2);paper(t,.26);boxs(t+.6,.3);ping(t+.7,.18)
# ===== scene 5: the sea of iron
put(sweep(1.2,[300,900,300],.8,[0,1,0]),A(43),.24);t=C(43,5);tick(t,12,.12,.2);[ping(t+.2+i*.3,.1,-.6+.4*i) for i in range(4)]
tick(A(44),6,.2,.16);t=C(44,1);put(sweep(.4,[400,1500],.8,[.2,1,0]),t,.24);bo(t+.3,340,.22);t=C(44,3);snore(t+.3,2,.16);windfx(t,1.2,.14)
low(A(45),1.0,.26);bubbles(A(45)+.4,1.4,.2);fire(A(45)+.5,1.2,.16);t=C(45,6);sway(t,1.2,.18);door(t+.9,.26)
bo(A(46),640,.24);t=C(46,3);[put(chirp(620,460,.12,5),t+.2+i*.3,.2,.4) for i in range(2)];bubbles(t,.7,.18)
boom(A(47),.36);stamp(A(47)+.3,.28);bo(C(47,3),420,.18)
steps(A(48),6,.12,.16);t=C(48,5);rise(t-.2,.4,.2);bubbles(t+.1,.6,.22);iron(t+.2,.2,3)
run(A(49),D(49)*.4,.18);t=C(49,2);put(sweep(.5,[1600,900,1300],.6,[.4,1,0]),t,.24);t=C(49,4);chime(t,(987.8,1318.5,1568),.16);waves(t+.3,.9,.14)
[whoosh(A(50)+.1+i*.16,.12,.4) for i in range(8)];t=C(50,5);dark(t,1.8,.36);low(t,1.0,.28)
windfx(A(51),1.6,.2);[put(clack(2.0),A(51)+.2+i*.06,.1) for i in range(12)];swish(C(51,2),.24)
# ===== scene 6: the letter in the shadow
[put(chirp(520-20*(i%2),470,.3,14),A(52)+.2+i*.6,.13,-.5+i*.5) for i in range(3)];t=C(52,4);quakefx(t,1.6,.5);[bo(t+.1+i*.2,560+60*(i%3),.16) for i in range(6)]
put(sweep(.7,[300,3000],.7,[.2,1,0]),A(53),.34);run(A(53),D(53),.22);t=C(53,4);ping(t+.4,.22)
[paper(A(54)+.05+i*.17,.2,) for i in range(max(4,int(D(54)/.17)))];boxs(B(54)-.3,.26)
rise(A(55),.35,.22);t=C(55,2);put(sweep(.5,[500,1300],.4,[.3,1,.2]),t,.2);twang(t+.4,.22,4);ping(t+.6,.18)
boom(A(56)+.4,.4);dark(A(56),1.4,.28);t=C(56,5);[bo(t+i*.18,420+70*i,.14) for i in range(5)]
bo(A(57),640,.24);letter(A(57)+.2,.24);t=C(57,4);tape(t,.5,.22);stamp(t+.7,.3)
[drip(A(58)+.2+i*.35,.18,(-1)**i*.5) for i in range(5)];t=C(58,4);book(t+.3,.36);bo(A(58),360,.18)
ping(A(59),.2);t=C(59,2);put(boing(.6,240),t,.26);quakefx(t+.1,.6,.18);t=C(59,5);dark(t,.9,.26)
# ===== scene 7: is the machine broken?
suspect(A(60)-.02);creak(A(60)+.5,.6,.2);t=C(60,2);twang(t,.24,-3);[put(clack(.7),t+.3+i*.12,.2) for i in range(4)]
rise(A(61),.3,.18);t=C(61,1);put(sweep(.3,[600,3600,900],1.0,[.2,1,0]),t,.36);[put(clack(1.6),t+.1+i*.03,.12,-.6+.1*i) for i in range(12)]
[(put(bell(1174.7+196*i,.5,6),t,.24,-.4+.4*i),steps(t-.3,3,.1,.18)) for i,t in enumerate((C(62,1),C(62,3),C(62,5)))]
needle(A(63),.8,.2);t=C(63,4);[ping(t+.1+i*.22,.18,-.4+.4*i) for i in range(3)];tick(t,4,.2,.18)
[(put(sweep(.26,[600,3200,900],1.0,[.2,1,0]),A(64)+.35+i*1.1,.24,-.3),put(sweep(.26,[700,3400,900],1.0,[.2,1,0]),A(64)+.39+i*1.1,.18,.4)) for i in range(max(1,int(D(64)/1.1)))]
stamp(A(65),.24);t=C(65,3);put(sweep(.4,[900,300],.6,[.4,1,0]),t-.1,.2);[put(clack(.5),t-.05+i*.05,.2) for i in range(6)];big(t+.2,.32)
# ===== scene 8: the edge
suspect(A(66)-.02);bubbles(A(66)+.6,1.0,.2);low(C(66,2),.7,.24)
[bo(A(67)+.2+i*.3,300+60*i,.14) for i in range(3)];t=C(67,3);put(sweep(1.0,[500,1300,500],.6,[.2,1,.1]),t,.28);run(t,1.0,.16)
run(A(68),D(68)*.45,.2);t=C(68,3);put(sweep(1.0,[1200,300],.6,[1,.5,.1]),t,.24);[put(clack(.9),t+i*.22,.12*(1-.15*i)) for i in range(5)];sad(B(68)-.5,.16)
stamp(A(69),.3);t=C(69,5);needle(t,1.0,.26);boom(t+.2,.4);twang(t+.3,.24,-5)
paper(A(70),.2);t=C(70,3);stamp(t,.42);ping(t+.2,.22)
low(A(71),.7,.22);t=C(71,4);bo(t+.1,520,.2);[put(clack(.6),t+.3+i*.15,.2) for i in range(3)]
hollow(A(72),.16);t=C(72,2);[(boxs(t+.05+i*.2,.2),put(bell(784+110*i,.4,7),t+.05+i*.2,.14,-.5+.25*i)) for i in range(5)]
# ===== scene 9: the boxes
tick(A(73),6,.14,.14);t=C(73,3);snap(t+.1,.34);bubbles(t+.2,.4,.14);bo(C(73,4),460,.18)
[boxs(A(74)+.15+i*.35,.24) for i in range(max(2,int(D(74)/.35)))];[creak(A(74)+.3+i*.8,.3,.16) for i in range(2)]
[boxs(A(75)+.05+i*.06,.16) for i in range(12)];munch(C(75,1),3,.24);bo(B(75)-.3,300,.18)
pen(A(76),6,D(76)*.35,.24);t=C(76,5);[(paper(t+i*.25,.18),boxs(t+.18+i*.25,.16)) for i in range(5)]
[boxs(A(77)+.05+i*D(77)/9,.24) for i in range(5)];t=C(77,3);warm(t,1.6,.26);[put(chirp(2200,2700,.08,8),t+.3+i*.4,.09,.5) for i in range(4)]
bo(A(78),420,.2);put(bell(1568,.5,6),A(78)+.3,.16);t=C(78,3);big(t+.1,.34,(523.3,659.3,784,1046.5));flap(t+.2,4,.12)
tick(A(79),8,.12,.24);t=C(79,3);put(sweep(.25,[2200,500],.6,[.4,1,0]),t,.26);boxs(t+.25,.4);t=C(79,5);tick(t,10,.1,.22);ping(t+.4,.2)
stamp(A(80),.3);bo(A(80)+.3,300,.18);t=C(80,4);bubbles(t,.5,.2);chime(t+.2,(659.3,784,987.8),.2);waves(t+.3,1.0,.2)
bo(A(81),260,.24);sad(A(81)+.3,.18);t=C(81,2);creak(t,.5,.24);drips(t+.2,5,.8,.2)
[put(bell(784+98*(i%5),.25,10),A(82)+i*.08,.1,-.7+(i*.618%1)*1.4) for i in range(int(D(82)*.55/.08))];t=C(82,3);rise(t-.1,.7,.26);chime(t+.6,(523.3,659.3,784,1046.5),.22)
# ===== scene 10: a ball inside the ball
hollow(A(83),.18);warm(A(83),1.6,.2);t=C(83,4);boom(t,.3);[ping(t+.4+i*.2,.12,-.4+.4*i) for i in range(3)]
[(boxs(t,.36),iron(t,.2,k)) for t,k in ((A(84),0),(C(84,1),5),(C(84,3),10))];put(boing(.6,360),B(84)-.6,.2)
run(A(85),D(85)*.6,.24);t=C(85,4);run(t,.25,.26,.05);iron(t+.24,.6);boom(t+.24,.5)
bo(A(86),300,.28);[ping(A(86)+.3+i*.2,.14,(-1)**i*.5) for i in range(5)];iron(C(86,3)+.3,.24)
put(sweep(.8,[900,1800,700],.6,[.3,1,.1]),A(87),.28);run(A(87)+.2,D(87)*.7,.16);t=C(87,4);ping(t+.3,.26)
steps(A(88),6,.1,.18);t=C(88,3);boxs(t-.4,.36);put(bell(740,1.0,3),t+.15,.4);put(clack(.4),t+.15,.4)
fanf(A(89),.3);pops(A(89)+.2,8,.07,.2);t=C(89,2);whoosh(t,.3,.4);big(t+.6,.4,(523.3,659.3,784,1046.5));pops(t+.7,8,.07,.18)
pen(A(90),7,D(90)*.45,.2);tick(C(90,3),6,.12,.2);t=C(90,5);stamp(t,.34);chime(t+.2,(659.3,830.6,987.8,1318.5),.22)
rise(A(91),.8,.2);t=C(91,4);iron(t,.4);heart(t+.3,2,.7,.46);t=C(91,5);dark(t,1.4,.3)
[put(clack(.4),A(92)+.1+i*.2,.36) for i in range(3)];creak(A(92)+.4,1.0,.28);t=C(92,1);iron(t+.2,.44);warm(t,1.6,.32,(130.8,196,261.6,329.6))
# ===== scene 11: the iron heart
[put(clack(1.8),A(93)+.1+i*.06,.1) for i in range(14)];bo(C(93,2),240,.22);iron(B(93)-.4,.22,-5)
put(sweep(1.4,[900,240],.5,[.4,1,.3]),A(94),.24);creak(A(94)+.2,.9,.16);t=C(94,4);[iron(t+.2+i*.84,.3) for i in range(max(1,int((B(94)-t)/.84)))]
pops(A(95),2,.3,.2);t=C(95,4);rise(t-.1,.2,.2);boom(t+.3,.46);iron(t+.32,.34);bo(t+.7,520,.18)
fire(A(96),1.4,.26);warm(A(96),1.6,.26);t=C(96,2);big(t,.28,(392,493.9,587.3,784))
bo(A(97),620,.22);t=C(97,3);[drip(t+i*.2,.24,-.3) for i in range(5)];put(sweep(.8,[700,250],.7,[.4,1,0]),t,.18)
low(A(98),.6,.2);t=C(98,3);put(sweep(.35,[1800,300],.8,[.3,1,.4]),t-.1,.34);boom(t+.24,.6);creak(t+.5,.7,.3);iron(t+.3,.3,-3)
stamp(A(99),.24);t=C(99,2);[creak(t+i*.2,.24,.2) for i in range(3)];boom(t+.3,.3);t=C(99,3);put(sweep(.7,[300,120],.8,[.3,1,.4]),t,.34);[boxs(t+.6+i*.05,.16) for i in range(6)]
bo(A(100),300,.26);creak(A(100)+.1,.5,.22);t=C(100,2);twang(t,.24,4);chime(t+.2,(784,987.8,1174.7),.18)
warm(A(101),D(101)*.9,.36,(174.6,220,261.6,349.2));heart(C(101,3),2,.8,.36);chime(C(101,4),(698.5,880,1046.5),.18)
# ===== scene 12: the shortest title
paper(A(102)+.2,.28);t=C(102,3);swish(t,.22);[put(thump(150 if i%2 else 110,60,.12,18),t+i*.09,.18) for i in range(9)]
bo(A(103),560,.2);t=C(103,3);tape(t,1.2,.3);put(sweep(1.0,[500,1800],.6,[.3,1,.2]),t,.18)
ping(A(104),.18);t=C(104,2);stamp(t+.05,.5);big(t+.15,.3,(523.3,659.3,784))
[(paper(A(105)+.05+i*.2,.18),boxs(A(105)+.2+i*.2,.12)) for i in range(max(4,int(D(105)*.65/.2)))];t=C(105,6);bo(t,640,.26);put(boing(.5,300),t+.3,.2)
warm(A(106),1.2,.24);t=C(106,2);whoosh(t,.34,.6);boom(t+.6,.44);chime(t+.7,(523.3,659.3,784,1046.5),.24)
pen(A(107),4,.6,.12);warm(A(107),1.6,.2);t=C(107,5);[paper(t+.05+i*.1,.16) for i in range(10)];ping(t+1.1,.24)
chime(A(108),(784,987.8,1174.7,1568),.2);t=C(108,4);steps(t,5,.12,.16);coins(t+.4,7,.16)
fanf(A(109),.24);pops(A(109)+.2,6,.08,.18);t=C(109,3);[paper(t+.1+i*.2,.2) for i in range(6)];tick(t,8,.2,.12)
put(bell(1568,.4,8),A(110)+.3,.18);warm(A(110),1.6,.24);t=C(110,2);snore(t+.2,2,.14);heart(t+.1,2,.9,.24)
# ===== scene 13: the proof, a long life
count(A(111),D(111)*.4,.18);whoosh(A(111),.24,.9);t=C(111,2);[(boxs(t+.35+i*.12,.26),put(bell(1760,.1,16),t+.6+i*.15,.14,-.4+.4*i)) for i in range(3)]
[(run(A(112)+i*.62,.3,.2,.06),iron(A(112)+.34+i*.62,.3,(0,2,4,5)[i%4]),bo(A(112)+.36+i*.62,380,.14)) for i in range(max(2,int(D(112)/.62)))]
[bo(A(113)+.1+i*.25,360+40*i,.12) for i in range(4)];t=C(113,3);iron(t,.36);heart(t+.2,2,.7,.38);t=C(113,6);stamp(t,.34);ping(t+.15,.24)
bo(A(114),640,.2);pops(A(114)+.2,8,.12,.22);fanf(C(114,1),.2)
steps(A(115),8,.14,.16);t=C(115,3);put(sweep(1.6,[900,2200,800],.8,[.2,1,.2]),t,.28);[put(sweep(.24,[1400,2800],.8,[0,1,0]),t+.2+i*.4,.14,(-1)**i*.5) for i in range(4)]
count(A(116),C(116,5)-A(116),.16);warm(A(116),1.8,.24);t=C(116,5);big(t+.2,.42,(523.3,659.3,784,1046.5));pops(t+.3,8,.07,.18)
[put(clack(1.5+.3*(i%3)),A(117)+.1+i*.13,.2,-.2+.4*(i%2)) for i in range(int(D(117)*.85/.13))];put(bell(2093,.6,6),B(117)-.35,.24);t=C(117,4);chime(t,(659.3,784,987.8),.18)
pen(A(118),6,D(118)*.65,.24);bo(B(118)-.5,220,.24);snore(B(118)-.3,1,.12)
# ===== scene 14: the shield
hollow(A(119),.18);t=C(119,2);put(sweep(1.0,[1200,260],.5,[.3,1,.3]),t,.24);heart(t+.5,2,.7,.36)
[put(sweep(.6,[300,900,300],.7,[0,1,0]),A(120)+i*.5,.24,(-1)**i*.5) for i in range(max(2,int(D(120)*.55/.5)))];bubbles(A(120)+.2,1.0,.14);t=C(120,4);rise(t,.5,.26);hum(t+.4,1.4,.3,3);chime(t+.6,(784,987.8,1174.7,1568),.2)
windfx(A(121),D(121),.3);hum(A(121)+.2,1.4,.24,-2);t=C(121,3);[ping(t+i*.22,.13,-.5+.3*i) for i in range(4)];put(sweep(.9,[1800,700],.8,[.4,1,.1]),t,.24)
warm(A(122),1.4,.28);t=C(122,4);bo(t+.1,600,.2);ping(t+.5,.2)
put(sweep(1.0,[1600,400],.5,[.4,1,.3]),A(123),.2);fire(A(123)+.5,1.0,.28);t=C(123,2);sad(t+.3,.2);snap(t+1.0,.2)
ping(A(124),.16);t=C(124,1);quakefx(t,1.0,.24);[put(bell(1760,.12,16),t+.2+i*.2,.12,(-1)**i*.4) for i in range(4)];t=C(124,4);quakefx(t,.9,.28);needle(t+.1,.9,.2)
[flap(A(125)+.1+i*.4,3,.13) for i in range(4)];stars(A(125)+.2,6,1.2,.08);t=C(125,4);warm(t,1.6,.28);ping(t+.3,.16)
fanf(A(126),.2);t=C(126,6);[put(clack(.42),t+i*.34,.44,.3) for i in range(max(3,int((B(126)-t)/.34)+1))]
[put(clack(.42),A(127)+.2+i*.3,.22,.4) for i in range(3)];t=C(127,3);[put(sweep(.4,[160,320,130],1.1,[.2,1,.1]),t+.1+i*.45,.36) for i in range(2)];bo(B(127)-.3,320,.18)
# ===== scene 15: case closed
fanf(A(128),.26);t=C(128,2);book(t,.26);stamp(t+(B(128)-t)*.7,.6);chime(t+(B(128)-t)*.7+.1,(523.3,659.3,784,1046.5),.2)
bo(A(129),560,.22);big(C(129,1),.26,(659.3,784,987.8));t=C(129,3);[ping(t+.1+i*.16,.14,-.6+.25*i) for i in range(5)]
sway(A(130),D(130)*.5,.2);munch(A(130)+.8,3,.18);t=C(130,3);put(sweep(.6,[300,700,300],.5,[0,1,0]),t,.16);bo(t+.4,300,.18)
warm(A(131),1.5,.28);t=C(131,5);[boxs(t+.1+i*.4,.26,) for i in range(3)];sway(t+.2,.8,.14)
hush(A(132),.6,.14);heart(A(132)+.5,2,.8,.34);t=C(132,5);chime(t,(523.3,659.3,784,1046.5),.24)
[put(bell(f,1.0,3),A(133)+.1+i*.3,.18) for i,f in enumerate((784,659.3,523.3,392))];owl(B(133)-.4,.12)
[flap(A(134)+i*.3,3,.12) for i in range(5)];chime(C(134,3),(523.3,659.3,784),.2)
# ===== scene 16: how does the eye see?
hollow(A(135),.16);t=C(135,6);rise(t-.1,.4,.2);put(sweep(.5,[600,1900],.6,[.3,1,0]),t+.1,.24);ping(t+.5,.24)
bo(A(136),640,.22);t=C(136,3);put(boing(.4,520),t,.24);ping(t+.2,.24);chime(C(136,4),(784,987.8,1174.7),.16)
bo(A(137),420,.18);t=C(137,5);put(clack(.7),t-.1,.44);low(t,1.0,.32);[put(clack(1.9),t+.4+i*.2,.12) for i in range(3)]
boxs(A(138)+.02,.44);put(boing(.5,180),A(138)+.05,.26);[ping(A(138)+.3+i*.18,.12,(-1)**i*.4) for i in range(4)]
dark(A(139),D(139)*.6,.28);t=C(139,3);creak(t,.8,.28);steps(t+.4,4,.26,.24);t=C(139,7);rise(t-.2,.4,.24);put(sweep(.8,[500,1700,600],.6,[.2,1,.1]),t,.26);big(t+.4,.3,(392,466.2,587.3,784))
fanf(A(140),.22);t=C(140,3);big(t+.9,.36,(392,493.9,587.3,784))
iron(A(141),.24);t=C(141,4);warm(t,2.0,.24,(130.8,196,261.6,329.6));snore(t+.8,2,.14);heart(t+.4,3,.9,.3)

# ===== music
SC=[(0,'Midnight_Tale',0,2),(1,'Pixel_Peeker_Polka_-_faster',0,0),(3,'Hidden_Agenda',0,2),(5,'Sneaky_Snitch',0,1),(6,'Investigations',0,2),(7,'Scheming_Weasel_faster',0,-1),(8,'Quirky_Dog',0,0),(10,'Spy_Glass',0,2),(11,'Heroic_Age',0,1),
 (12,'Fairytale_Waltz',0,1),(14,'Hyperfun',0,-1),(16,'Dreamy_Flashback',0,1),(17,'Carefree',0,0),(19,'Fluffing_a_Duck',0,0),(20,'Bittersweet',0,2),(21,'The_Builder',0,1),
 (23,'Gaslamp_Funworks',0,1),(25,'Monkeys_Spinning_Monkeys',0,0),(26,'Wallpaper',0,1),(28,'Run_Amok',0,-1),(29,'Sneaky_Adventure',0,1),(30,'Investigations',16,2),(31,'Merry_Go',0,0),
 (33,'Comic_Hero',0,-1),(35,'Merry_Go',16,0),(36,'Hyperfun',16,-1),(37,'Run_Amok',16,-1),(38,'Sneaky_Snitch',16,1),(39,'Quirky_Dog',16,0),(41,'Wholesome',0,1),(42,'Fluffing_a_Duck',16,0),
 (43,'Mischief_Maker',0,1),(45,'Magic_Escape_Room',0,1),(47,'Gaslamp_Funworks',16,1),(48,'Enchanted_Valley',0,2),(50,'Lightless_Dawn',0,3),(51,'Frost_Waltz',0,1),
 (52,'Carefree',16,0),(53,'Pixel_Peeker_Polka_-_faster',16,-1),(54,'The_Builder',16,1),(55,'Hidden_Agenda',32,2),(57,'Sneaky_Snitch',32,1),(58,'Scheming_Weasel_faster',16,-1),(59,'Spy_Glass',16,2),
 (60,'Investigations',32,2),(61,'Monkeys_Spinning_Monkeys',16,0),(62,'Mischief_Maker',16,1),(64,'Quirky_Dog',32,0),(65,'Fanfare_for_Space',0,1),(66,'Sneaky_Adventure',16,1),(67,'Comic_Hero',16,-1),(69,'Heroic_Age',32,1),(71,'Fluffing_a_Duck',32,0),(72,'Wallpaper',16,1),
 (73,'Perspectives',0,2),(74,'Merry_Go',32,0),(76,'The_Builder',32,1),(77,'Wholesome',16,1),(78,'Hyperfun',32,-1),(80,'Secret_of_Tiki_Island',0,1),(82,'Magic_Escape_Room',16,1),
 (83,'Dream_Catcher',0,2),(84,'Quirky_Dog',48,0),(85,'Run_Amok',32,-1),(86,'Scheming_Weasel_faster',32,-1),(87,'Pixel_Peeker_Polka_-_faster',32,-1),(88,'Carefree',32,0),(89,'Fanfare_for_Space',16,1),(90,'Gaslamp_Funworks',32,1),(91,'Floating_Cities',0,2),(92,'Pamgaea',0,1),
 (93,'Sneaky_Snitch',48,1),(94,'Heroic_Age',48,1),(95,'Mischief_Maker',32,1),(96,'Secret_of_Tiki_Island',16,1),(97,'Fluffing_a_Duck',48,0),(98,'Comic_Hero',32,-1),(99,'The_Builder',48,1),(100,'Scheming_Weasel_faster',48,-1),(101,'Bittersweet',16,2),
 (102,'Investigations',48,2),(103,'Monkeys_Spinning_Monkeys',32,0),(104,'Quirky_Dog',24,0),(106,'Heroic_Age',16,1),(107,'Perspectives',16,2),(108,'Carefree',48,0),(109,'Merry_Go',48,0),(110,'Wholesome',32,1),
 (111,'Run_Amok',48,-1),(112,'Hyperfun',48,-1),(113,'Fanfare_for_Space',32,1),(114,'Fluffing_a_Duck',24,0),(115,'Frost_Waltz',16,1),(116,'Fairytale_Waltz',16,1),(118,'Sneaky_Snitch',24,1),
 (119,'Enchanted_Valley',16,2),(120,'Floating_Cities',16,2),(121,'Pamgaea',16,1),(122,'Merry_Go',24,0),(123,'Scheming_Weasel_faster',24,-1),(124,'Magic_Escape_Room',32,1),(125,'Dreamy_Flashback',16,1),(126,'Monkeys_Spinning_Monkeys',48,0),
 (128,'Heroic_Age',24,1),(129,'Pixel_Peeker_Polka_-_faster',48,-1),(130,'Bittersweet',32,2),(131,'Wholesome',24,1),(132,'Dream_Catcher',16,2),(133,'Midnight_Tale',16,2),(134,'Carefree',24,0),
 (135,'Hidden_Agenda',48,2),(136,'Quirky_Dog',40,0),(137,'Sneaky_Adventure',32,1),(139,'Lightless_Dawn',32,3),(140,'Run_Amok',24,0),(141,'Midnight_Tale',32,2)]
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
