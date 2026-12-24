# case 15 (al-Idrisi, the silver world, the dirham, captain Murjan): effects on every move + music scene by scene.   python ep15/sound.py TL.json VOICEDIR   (run inside ep15/)
# The voice of this case: silver and salt water. Thin bells for the coin and the plate, ropes and planks for the ships, a dry reed pen on paper, one enormous fish.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def D(i): return B(i)-A(i)
def silver(t,g=.24,p=0,f=1568): [put(bell(f*m,1.3/m**.4,4),t+.012*i,g/(1+i*.7),p) for i,m in enumerate((1,1.51,2.02,2.74))]           # the plate rings
def shiver(t,d,g=.16,p=0): [put(bell(2637+90*(i%2),.12,16),t+i*.07,g*(.7+.3*(i%3)/2),p+.1*(-1)**i) for i in range(int(d/.07))]      # the little dirham trembles
def coins(t,n=5,g=.24): [put(bell(2093+260*(i%3),.3,11),t+i*.07,g,(-1)**i*.4) for i in range(n)]
def spin(t,d=.9,g=.26): [put(bell(1760,.12,14),t+d*(1-(1-i/14)**1.8),g*(1-.04*i),math.sin(i)*.3) for i in range(14)]               # a coin that spins and settles
def water(t,d,g=.24): put(sweep(d,[2600,3400,2400],1.2),t,g*.7);bubbles(t,d,g*.7)
def surf(t,d,g=.22):
    n=max(1,int(round(d/1.9)))
    for i in range(n): put(sweep(d/n,[500,2300,600],1.1,[.05,1,.1]),t+i*d/n,g,(-1)**i*.35)
def plank(t,g=.3,p=0): put(chirp(210,300,.22,4),t,g,p);put(chirp(300,190,.26,4),t+.24,g*.8,p)                                        # a hull that creaks
def reed(t,n=5,d=.7,g=.26): [put(sweep(.1,[3600,1700],.45,[0,1,0]),t+i*d/n,g*(.7+.3*(i%2)),-.3+.6*i/max(1,n-1)) for i in range(n)]     # the reed pen
def rub(t,n=5,g=.3): [put(sweep(.11,[1400,700,1400],.8,[0,1,0]),t+i*.12,g,(-1)**i*.2) for i in range(n)]
def whale(t,d=.9,g=.36,f=95): put(chirp(f,f*2.1,d*.5,2),t,g);put(chirp(f*2.1,f*.8,d*.5,2),t+d*.5,g)
def sneeze(t,g=.6): put(sweep(.5,[400,1500],.8,[0,1]),t-.5,g*.45);put(sweep(.5,[5200,900],1.1,[1,.5,0]),t,g);put(impact(),t,g*.8);bubbles(t+.05,.7,g*.7)
def gull(t,g=.14,p=0): [put(chirp(1500,980,.16,3),t+i*.21,g*(1-.2*i),p) for i in range(3)]
def knots(t,n,st=.16,g=.34,p=0): [put(clack(1.0+.06*i),t+i*st,g,p) for i in range(n)]
def lampon(t,g=.4): put(clack(1.5),t,g);put(sweep(.4,[300,2200],.4),t,g*.4)
def horn(t,g=.3,fs=(220,293.7,370)):                                                                                                   # the king's brass
    for i,f in enumerate(fs):
        d=.17 if i<len(fs)-1 else .5; q=tt(d);ph=2*np.pi*f*q;x=np.tanh(2.2*(np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph)))*np.minimum(1,np.minimum(q/.02,(d-q)/.09));put(np.convolve(x,np.ones(9)/9,'same'),t+i*.17,g*.4)
def baa(t,g=.2,f=330,p=0): q=tt(.5);ph=np.cumsum(f*(1+.05*np.sin(2*np.pi*9*q)))/S;put(np.tanh(2*np.sin(2*np.pi*ph))*(.6+.4*np.sin(2*np.pi*9*q))*np.minimum(1,np.minimum(q/.05,(.5-q)/.15)),t,g*.5,p)
def huff(t,g=.24): put(sweep(.3,[1600,600],.8,[1,.4,0]),t,g)
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def sad(t,g=.24): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def fire(t,d,g=.3): put(sweep(d,[500,900,600],1.4),t,g*.8);[put(clack(2.2+.2*(i%3)),t+i*.11+.03*math.sin(i*7),g*.7,math.sin(i*2)*.6) for i in range(int(d/.11))]
def crowdup(t,g=.3): put(chirp(300,700,.4,2),t,g*.6);crowd(t,.9,g)
def whoosh(t,g=.34,d=.5): put(sweep(d,[400,2600,700],.8),t,g)
def ping(t,g=.26,p=0): put(bell(1318.5,.5,7),t,g,p);put(bell(1975.5,.5,7),t+.09,g*.8,p)                                             # a phone message
def beep(t,g=.2,p=0,f=1480): put(chirp(f,f,.09,3),t,g,p);put(chirp(f*1.25,f*1.25,.09,3),t+.13,g,p)                                 # a satellite
def ball(t,g=.3,n=3): [put(boing(.22,300+60*i),t+i*.18,g*(1-.2*i)) for i in range(n)]

# ===== scene 1: the empty table
big(A(0),.5);silver(A(0)+.02,.34);t=C(0,2);put(sweep(.5,[4000,400],.8),t,.44);put(pop(260),t+.12,.6);put(pad([146.8,220,261.6],B(0)-t+.3,.3,.8),t,.34)
put(boing(.35,440),A(1),.26);[put(clack(1.0),C(1,2)+i*.2,.24,(-1)**i*.4) for i in range(5)]
whoosh(A(2),.3);t=C(2,3);silver(t,.44);chime(t+.05,(784,1174.7,1568,2349),.24)
silver(A(3)+.05,.24,0,1174.7);t=C(3,2);put(impact(),t+.12,.5);[put(clack(.6),t+.15+i*.35,.3,(-1)**i*.5) for i in range(3)]
[(whoosh(t,.34,.4),silver(t+.1,.24,p,f)) for t,p,f in ((C(4,1),-.4,1318.5),(C(4,2),0,1174.7),(C(4,3),.4,1568))];surf(C(4,1),.8,.3)
surf(A(5),C(5,3)-A(5),.3);t=C(5,3);put(sweep(.4,[3000,800],1),t,.5);[drip(t+.35+i*.2,.34,(-1)**i*.4) for i in range(4)]
steps(A(6),7,.36,.3,.7);put(bell(196,2.4,1.6),A(6)+.1,.26);put(sweep(D(6),[500,1100,500],.4),A(6),.14)
put(sweep(D(7),[1700,900,2300],.4),A(7)+.1,.4);put(clack(.42),B(7)-.3,.5);put(chirp(330,240,.5,3),B(7)-.25,.24)
t=C(8,2);put(sweep(.25,[800,3000],.7),t-.05,.34);shiver(t+.1,B(8)-t,.24)
shiver(A(9),C(9,3)-A(9),.2);t=C(9,3);sad(t,.26);coins(t+.6,3,.16)
silver(A(10)+.1,.3,-.4);silver(C(10,3),.34,.4,1174.7);sting(C(10,3)+.05,.3)
sting(W(11,2)-.05,.34);reed(C(11,2)+.15,5,.8,.34)
big(A(12),.5);[put(clack(.7+.06*i),W(12,i)-.03,.4) for i in range(3)];put(impact(),B(12)-.1,.5);silver(B(12)+.15,.4);surf(B(12)+.3,1.6,.3)
# ===== scene 2: the king who wanted the shape of the world
whoosh(A(13),.44,.9);surf(A(13)+.6,C(13,3)-A(13)-.4,.34);t=C(13,3);[tick(t,6,.12,.24)];put(sweep(B(13)-t,[2600,400],.6),t,.34)
surf(A(14),D(14),.3);[plank(A(14)+.3+i*1.2,.24,(-1)**i*.4) for i in range(3)];gull(A(14)+.5,.18,.5);t=C(14,4);[put(pop(520+90*i),t+i*.18,.34,-.5+.33*i) for i in range(4)]
horn(A(15)-.02,.44);big(A(15)+.3,.3);t=C(15,3);ball(t+.1,.24);purr(W(15,6),523.3,.24)
paper(A(16),.4);t=C(16,3);[(put(chirp(500+70*i,700+70*i,.12,6),t+.05+i*.15,.24,(-1)**i*.6)) for i in range(6)];[paper(t+.1+i*.3,.24,(-1)**i*.4) for i in range(3)]
put(chirp(190,90,.8,2),A(17)+.1,.4);t=C(17,3);put(boing(.35,440),t,.26);[put(clack(1.5),t+.2+i*.12,.2) for i in range(5)]
[put(chirp(900-60*i,1300-60*i,.09,6),C(18,2)+.1+i*.22,.12+.05*i,-.6+.3*i) for i in range(5)];huff(A(18)+.2,.2);put(chirp(200,90,.5,2),B(18)-.4,.34)
drip(A(19)+.15,.6);t=C(19,2);put(sweep(.4,[2600,500],.9,[1,.4,0]),t-.1,.34);bite(t+.3,3,.16,.4)
put(clack(.42),A(20),.5);t=W(20,4)-.05;[put(pop(620+90*i),t+i*.14,.5,(-1)**i*.4) for i in range(2)];big(t+.3,.3)
[put(boing(.16,420+30*(i%2)),A(21)+.1+i*.26,.24,-.2+.12*i) for i in range(int(D(21)/.27))]
big(A(22)-.02,.6);horn(A(22)+.05,.3,(293.7,370,440,587.3));t=C(22,2);reed(t+.1,4,.6,.3);whoosh(C(22,4),.34);surf(C(22,4),B(22)-C(22,4),.3)
steps(A(23),5,.24,.34,.8);t=C(23,2);[(put(clack(1.6),t+i*.085,.24,-.5+.065*i),put(sweep(.12,[700,1800],.6),t+i*.085,.16,-.5+.065*i)) for i in range(16)];chime(t+1.45,(784,987.8,1318.5),.2)
crowd(A(24),C(24,3)-A(24),.34);coins(A(24)+.5,5,.2);t=C(24,3);surf(t,B(24)-t,.5);gull(t+.4,.2,.4)
bite(A(25)+.1,int(D(25)/.24),.23,.4);put(chirp(160,310,.2,6),B(25)-.25,.4)
steps(A(26),4,.28,.4,.6);t=C(26,2);put(chirp(500,340,.3,4),t+.1,.34);put(chirp(420,300,.3,4),t+.5,.34);put(boing(.3,330),t+.05,.24)
horn(A(27)-.02,.4);t=C(27,2);big(t,.4);ball(t+.2,.3);t=C(27,5);put(sweep(.6,[500,2600,900],.8),t,.44);paper(t+.4,.4)
reed(A(28),3,.4,.3);t=C(28,1);put(impact(),t,.34);put(clack(.42),W(28,3)-.03,.44)
[put(clack(.42),W(29,i)-.03,.34) for i in (0,4)];sting(W(29,4)-.02,.34)
paper(A(30)+.1,.3);rub(A(30)+.3,3,.2);t=C(30,3);big(t,.6);put(sweep(.4,[600,2600],.5),t-.1,.3)
crowdup(A(31),.3);t=C(31,3);put(sweep(.4,[2400,500],.8),t+.05,.4);[put(boing(.14,440+50*i),t+.3+i*.17,.2) for i in range(4)]
# ===== scene 3: every witness alone
put(clack(.4),A(32),.7);put(chirp(200,130,.9,3),A(32)+.05,.4);steps(A(32)+.6,7,.22,.3,.9);crowdup(A(32)+.7,.3)
put(clack(.42),A(33),.4);t=C(33,3);knots(t+.05,int((B(33)-t)/.15),.15,.36);put(sweep(B(33)-t,[700,1500],.4),t,.2)
big(A(34),.4);surf(A(34),D(34),.24);t=C(34,3);chime(t,(784,987.8,1174.7,1568,1975.5),.3);coins(t+.2,6,.24)
whale(A(35)+.2,1.0,.5);t=C(35,4);put(sweep(.5,[300,1800,200],.9),t,.6);gulp(t+.35,.8);put(impact(),t+.5,.5)
put(bell(98,1.6,2),A(36),.4);bubbles(A(36),D(36),.24);put(boing(.3,440),W(36,2),.2)
[put(sweep(.07,[2200,3200],.6,[0,1,0]),A(37)+.05+i*.08,.24,(-1)**i*.3) for i in range(5)];sneeze(C(37,1)+.2,.8)
put(clack(.6),A(38),.3);t=C(38,2);put(sweep(1.0,[300,1100,400],.8),t,.4);put(clack(.42),t+.95,.6)
[lampon(A(39)+.1+i*(C(39,4)-A(39)-.2)/6,.34) for i in range(6)];t=C(39,4);big(t,.4);crowdup(t+.1,.34)
[(put(pop(440+110*i),A(40)+.2+i*.4,.4,-.4+.4*i),put(bell(784+190*i,.7,5),A(40)+.22+i*.4,.2)) for i in range(3)];reed(A(40)+1.5,4,.6,.34)
put(chirp(320,240,.2,4),A(41)+.1,.3);put(chirp(240,340,.2,4),A(41)+.4,.3);rub(W(41,2)-.05,6,.44)
put(boing(.3,520),A(42),.26);whale(A(42)+.5,.6,.2,150)
put(clack(.42),A(43),.4);t=C(43,3);rub(t,8,.5);put(sweep(.4,[2400,400],.6),t+.8,.3)
sad(A(44),.36);t=C(44,1);chime(t+.1,(523.3,659.3,784),.2);whale(t+.5,1.0,.26,120)
t3=[A(45),C(45,1),C(45,2),C(45,3)];[(put(pop(400+90*i),t,.4),knots(t+.05,5,.09,.36,-.5+.5*i)) for i,t in enumerate(t3[:3])];big(t3[3],.5);chime(t3[3]+.05,(784,784,784,1568),.3)
put(clack(.42),A(46),.6);t=C(46,2);reed(t,8,B(46)-t,.44)
# ===== scene 4: fifteen years of questions, eight cousins
[put(clack(1.4),A(47)+.1+i*.16,.24,(-1)**i*.4) for i in range(int((C(47,4)-A(47))/.17))];t=C(47,4);[(put(clack(.5+.03*i),t+i*(B(47)-t-.3)/15,.44),put(bell(392*2**(i/12),.3,9),t+i*(B(47)-t-.3)/15,.16)) for i in range(15)]
hissfx(A(48),D(48),.24);put(chirp(500,240,.7,2),A(48)+.6,.24);tick(A(48),4,.45,.2)
put(pad([146.8,174.6,261.6],D(49),.4,.8),A(49),.34);t=C(49,4);[put(pop(360+45*i),t+i*(B(49)-t-.2)/8,.44,-.7+.2*i) for i in range(8)]
[(put(clack(.44),A(50)+.1+i*.2,.5,(-1)**i*.4)) for i in range(int((C(50,4)-A(50))/.2))];t=C(50,4);surf(t,B(50)-t+.2,.44);plank(t+.2,.34)
surf(A(51),D(51),.36);t=C(51,3);windfx(t,B(51)-t,.3);sting(t+.4,.24)
surf(A(52),C(52,2)-A(52),.34);t=C(52,2);put(pad([110,116.5,164.8],B(52)-t,.3,.8),t,.44);t=C(52,5);[put(clack(1.8),t+i*.08,.4,-.7+.2*i) for i in range(8)];put(chirp(300,120,.7,2),t+.2,.26)
put(clack(.42),A(53),.44);t=C(53,3);put(boing(.4,300),t,.34);put(chirp(320,140,.7,2),t+.15,.3)
surf(A(54),C(54,3)-A(54),.3);t=C(54,3);[baa(t+.05+i*.33,.34,300+40*(i%3),(-1)**i*.5) for i in range(5)]
fire(A(55),C(55,2)-A(55),.3);t=C(55,2);bite(t,2,.2,.4);put(sweep(.4,[2600,500],.9),t+.5,.44);[put(boing(.2,260+30*i),t+.55+i*.14,.2) for i in range(4)]
huff(A(56)+.1,.3);[huff(A(56)+.4+i*.3,.18) for i in range(3)];baa(B(56)-.35,.24,360,.3)
[put(pop(440+110*i),A(57)+.15+i*.3,.4,-.5+.5*i) for i in range(3)];t=C(57,3);put(clack(.6),t,.4);sting(t+.05,.34)
put(clack(.42),A(58),.5);t=C(58,3);steps(t,5,.22,.34,.8);t=C(58,6);put(bell(587.3,1.4,3),t,.4);[put(pop(500+30*i),t+.1+i*.07,.24,-.6+.17*i) for i in range(8)]
put(pad([196,246.9,293.7],D(59),.4,.8),A(59),.34);t=C(59,4);put(clack(.6),t,.44);chime(t+.05,(587.3,740,880),.24)
# ===== scene 5: seven belts, seventy sheets
steps(A(60),5,.3,.4,.7);big(W(60,3)-.05,.44);put(sweep(D(60),[300,1400],.4),A(60),.24)
[(put(sweep(.18,[600+220*i,1600+220*i],.5),A(61)+.2+i*(C(61,4)-A(61)-.3)/7,.34),put(bell(392*2**(i*2/12),.6,6),A(61)+.22+i*(C(61,4)-A(61)-.3)/7,.24)) for i in range(7)];t=C(61,4);fire(t,.8,.24);windfx(t+.8,B(61)-t-.8,.4)
[(paper(A(62)+.1+i*(D(62)-.3)/10,.34,-.6+.13*i),put(pop(400+30*i),A(62)+.12+i*(D(62)-.3)/10,.2,-.6+.13*i)) for i in range(10)]
[put(pop(360+(i%10)*30+(i//10)*20),A(63)+.05+i*(C(63,4)-A(63)-.2)/70,.16,math.sin(i)*.5) for i in range(70)];t=C(63,4);horn(t,.3,(392,523.3,659.3));chime(t+.4,(784,987.8,1318.5),.24)
whoosh(A(64),.34,.8);big(W(64,2)-.05,.44)
put(pop(420),A(65)+.1,.5);put(sweep(.3,[3200,1200],.8),A(65)+.3,.26);t=C(65,3);put(pop(560),t+.05,.5);windfx(t,B(65)-t,.4);chime(t+.1,(1568,2093,2637),.2)
put(boing(.35,330),A(66),.3);t=C(66,2);put(sweep(.4,[700,2200,700],.5),t,.3);put(clack(1.4),t+.4,.3)
put(sweep(.5,[2600,700],.5),A(67),.24);put(clack(1.9),W(67,3)-.03,.5);put(bell(1568,.8,6),W(67,3),.3)
put(chirp(700,1100,.2,5),A(68)+.1,.3);t=C(68,2);put(sweep(.9,[250,900],.7),t,.4);put(chirp(200,420,.9,2),t,.34);plank(t+.5,.24,.5)
put(clack(.42),A(69),.5);t=C(69,3);coins(t,8,.4);put(sweep(.4,[2400,600],.7),t+.4,.34)
[(put(clack(.42),A(70)+.2+i*.55,.6,-.4+.4*i),put(thump(140,70,.16,16),A(70)+.2+i*.55,.5)) for i in range(3)]
fire(A(71),C(71,3)-A(71),.5);t=C(71,3);horn(t,.4);big(t+.3,.34)
put(sweep(C(72,3)-A(72),[600,1400,900],1.2),A(72),.44);hissfx(A(72)+.6,1.0,.34);t=C(72,3);put(impact(),t+.1,.7);silver(t+.12,.44);put(clack(.5),t+.6,.4)
[(put(clack(2.0),A(73)+.05+i*.17,.4,-.4+.06*i),put(bell(2093+80*(i%4),.18,13),A(73)+.06+i*.17,.2,-.4+.06*i)) for i in range(int(D(73)/.175))]
# ===== scene 6: who said north is up?
put(boing(.35,520),A(74),.3);t=C(74,2);put(sweep(.6,[500,2400,500],.7),t,.4);sting(t+.4,.24)
put(clack(.42),A(75),.4);t=C(75,3);put(chirp(500,2200,1.0,1.4),t,.3);windfx(t,B(75)-t,.44)
[put(sweep(.14,[1400,2600],.5,[0,1,0]),A(76)+.05+i*.17,.24) for i in range(int(D(76)/.18))];put(boing(.25,440),W(76,3),.2)
[put(clack(1.0+.1*(i%3)),A(77)+.1+i*.2,.3,-.6+.2*i) for i in range(7)];put(bell(392,1.0,4),A(77)+.1,.24)
reed(A(78),6,C(78,3)-A(78),.36);t=C(78,3);[put(pop(440+110*i),t+.05+i*.25,.4,-.6+.4*i) for i in range(4)]
put(pad([196,293.7,392,587.3],D(79)+.2,.4,.9),A(79),.5);t=C(79,2);[put(boing(.2,360+60*i),t+.1+i*.25,.24,math.sin(i*2)*.6) for i in range(5)]
put(boing(.35,440),A(80),.3);t=C(80,4);whoosh(t-.05,.5,.5);button(t+.5,329.6,.34)
put(clack(.42),A(81),.3);t=C(81,2);[whoosh(t+.1+i*.55,.3,.45) for i in range(int((B(81)-t)/.6))]
put(clack(.55),A(82),.44);put(bell(784,.4,9),A(82)+.05,.3);t=C(82,3);ball(t+.05,.44,4);chime(t+.1,(523.3,659.3,784),.2)
put(clack(1.2),A(83)+.2,.5);[put(clack(1.6+.2*i),A(83)+.3+i*.07,.3) for i in range(3)];put(chirp(300,480,.5,2),A(83)+.7,.24);put(pad([261.6,329.6,392],D(83)-.6,.4,.7),A(83)+.6,.3)
put(boing(.35,330),A(84),.3);t=C(84,2);put(clack(1.2),t+.1,.4);bite(t+.4,3,.17,.34)
rainfx(A(85),D(85),.2);put(sweep(.25,[600,2400],.6),A(85)+.1,.34);[drip(A(85)+.4+i*.35,.3,(-1)**i*.3) for i in range(4)]
put(sweep(.7,[1600,300],.7),A(86)+.2,.34);put(impact(),W(86,2)-.03,.44);t=C(86,3);[put(clack(2.0+.1*(i%4)),t+.1+i*.11,.4,math.sin(i*2)*.5) for i in range(int((B(86)-t)/.12))]
reed(A(87),5,C(87,2)-A(87),.4);t=C(87,2);[(put(boing(.22,330+45*i),t+.1+i*(B(87)-t-.3)/5,.34,-.5+.25*i)) for i in range(5)];put(pop(300),B(87)-.15,.44)
put(sweep(C(88,4)-A(88),[400,1500],.4),A(88),.3);t=C(88,4);put(sweep(.6,[1400,300],.9),t,.34);put(boing(.3,300),t+.5,.3)
[put(clack(.8+.02*i),A(89)+.1+i*(D(89)-.4)/37,.3,-.7+.038*i) for i in range(37)];chime(B(89)-.2,(784,987.8,1318.5),.2)
[put(clack(1.6),A(90)+.1+i*.4,.24,(-1)**i*.3) for i in range(3)];big(W(90,3)-.05,.4)
put(clack(.42),A(91),.3);put(bell(1318.5,1.0,4),W(91,2),.3);t=C(91,4);put(sweep(.8,[2400,400],.6),t,.34);horn(t+.4,.24,(392,493.9,587.3))
[put(pop(380+70*(i%5)),A(92)+.1+i*.19,.3,(-1)**i*.6) for i in range(int(D(92)/.2))]
paper(A(93),.5);horn(A(93)+.05,.3);t=C(93,2);silver(t,.44);stars(t+.2,6,.9,.12)
windfx(A(94),D(94),.6);put(chirp(500,240,1.0,1.4),A(94)+.4,.24);[flap(A(94)+.2+i*.6,4,.24) for i in range(3)]
# ===== scene 7: the king is gone, the doors are broken
put(bell(147,3.0,1.3),A(95)+.05,.5);put(pad([146.8,174.6,220],D(95)+.3,.5,1),A(95),.4)
put(pad([130.8,196,233.1],D(96)+.2,.5,1),A(96),.4);silver(A(96)+.4,.16);[put(clack(.6),A(96)+1.2+i*.7,.16,.4) for i in range(2)]
fire(A(97),C(97,3)-A(97),.34);crowd(A(97),D(97),.44);t=C(97,3);put(impact(),t+.02,.9);[put(clack(.45+.1*i),t+.05+i*.05,.6,(-1)**i*.5) for i in range(5)];t=C(97,5);steps(t,9,.12,.4,.8);coins(t+.2,7,.24)
gull(A(98)+.2,.16,-.4);surf(A(98),C(98,2)-A(98),.24);t=C(98,2);put(bell(196,2.4,1.6),t,.44);put(sweep(.5,[900,300],.5),t,.24)
lampon(A(99),.44);t=C(99,2);paper(t,.4);put(clack(.42),t+.18,.6)
put(impact(),A(100),.4);t=C(100,2);bubbles(t,B(100)-t,.4);whale(t+.1,1.1,.3)
sting(A(101)+.05,.36);shiver(A(101)+.2,.8,.2,.4);t=C(101,2);put(sweep(.6,[700,2200],.4),t,.3);silver(t+.4,.34);surf(t+.4,.9,.24)
put(sweep(C(102,4)-A(102),[1500,900,1900],.4),A(102),.34);t=C(102,4);put(sweep(B(102)-t,[600,500,700],1.4),t,.5);[put(clack(.5),t+.2+i*.4,.44,(-1)**i*.3) for i in range(3)]
[huff(A(103)+.15+i*.6,.34) for i in range(3)];put(clack(.42),B(103)-.2,.5)
put(pad([146.8,220,293.7],C(104,2)-A(104),.3,.5),A(104),.34);t=C(104,2);put(sweep(1.3,[250,2600,900],1.3,[.1,1,.3]),t,.7);gull(t+.5,.14,.5)
surf(A(105),C(105,4)-A(105),.44);silver(A(105)+.3,.24);t=C(105,4);fire(t,B(105)-t,.7);put(impact(),t,.4)
hissfx(A(106),C(106,2)-A(106),.44);put(chirp(500,120,.8,1.5),A(106)+.2,.24);t=C(106,2);[(put(impact(),t+.12+i*.48,.5),coins(t+.18+i*.48,4,.34)) for i in range(int((B(106)-t)/.5))]
put(clack(.6),A(107),.34);put(pop(480),C(107,3)-.4,.4);t=C(107,3);[(put(pop(420+80*i),t+.1+i*.22,.34,(-1)**i*.5),put(boing(.2,440+40*i),t+.12+i*.22,.12)) for i in range(4)]
surf(A(108),C(108,4)-A(108),.34);plank(A(108)+.5,.3);t=C(108,4);put(sweep(.5,[1400,300],.8),t,.44);coins(t+.5,3,.24);put(clack(.9),t+.9,.3)
sad(A(109),.34);put(sweep(D(109)-.4,[3400,900],.6),A(109)+.5,.3);[put(clack(2.4),A(109)+.7+i*.06,.12,math.sin(i*2)*.5) for i in range(26)]
# ===== scene 8: the paper that beat the silver
big(A(110)-.02,.6);t=C(110,3);steps(t,8,.16,.3,.7);chime(t+.1,(587.3,740,880,1174.7),.24)
put(sweep(.5,[500,2600],.4),A(111),.34);paper(A(111)+.1,.44);chime(A(111)+.2,(587.3,880,1174.7),.24);t=C(111,2);[put(sweep(.06,[2400,4200],.5,[0,1,0]),t+i*(B(111)-t-.2)/70,.2,math.sin(i)*.6) for i in range(70)];put(impact(),B(111)-.15,.4)
[reed(A(112)+.1+i*.4,3,.3,.34) for i in range(int((C(112,3)-A(112))/.4))];t=C(112,3);[(put(clack(.5),t+.02+i*(B(112)-t-.1)/9,.44),put(bell(440*2**(i/12),.3,9),t+.03+i*(B(112)-t-.1)/9,.16)) for i in range(9)]
rainfx(A(113),C(113,3)-A(113),.3);[put(pop(380+45*i),A(113)+.05+i*(C(113,3)-A(113)-.1)/10,.36,-.5+.25*(i%5)) for i in range(10)];t=C(113,3);big(t,.44);chime(t+.1,(784,987.8,1318.5,1568),.24)
[plank(A(114)+.1+i*.45,.26,(-1)**i*.3) for i in range(int((C(114,2)-A(114))/.45))];t=C(114,2)-.05;put(impact(),t+.15,.8);silver(t+.2,.4);crowdup(t+.3,.4)
[put(pop(420+70*i),A(115)+.15+i*.2,.36,-.6+.3*i) for i in range(5)];t=C(115,4);[(put(sweep(.18,[900,2600,900],.6,[0,1,0]),t+.1+i*.31,.4,(-1)**i*.4),put(boing(.16,300),t+.25+i*.31,.2)) for i in range(int((B(115)-t)/.31))]
[put(clack(1.5),A(116)+.1+i*.07,.24,math.sin(i*2)*.6) for i in range(int((C(116,4)-A(116)-.1)/.07))];put(sweep(C(116,4)-A(116),[2400,500],.4),A(116),.24);t=C(116,4);[paper(t+.05+i*.16,.26,(-1)**i*.4) for i in range(int((B(116)-t)/.16))]
[(put(sweep(.16,[900,1900],.6,[0,1,0]),A(117)+.1+i*.42,.34),put(clack(1.2),A(117)+.28+i*.42,.24)) for i in range(int(D(117)/.42))]
t=C(118,1)-.05;put(sweep(.25,[400,2400],.6),t,.3);put(clack(.5),t+.22,.8);big(t+.22,.6);chime(t+.3,(523.3,659.3,784,1046.5,1318.5),.3)
q0,q1=A(119),C(119,3);[(put(clack(2.2),q0+i*.1,.24),put(bell(2349+70*(i%5),.12,15),q0+.01+i*.1,.14)) for i in range(int((q1-q0)/.1))];big(q1,.44);silver(q1+.05,.4)
purr(A(120),659.3,.34);silver(A(120)+.5,.2,.4)
silver(A(121),.24);t=A(121)+.5;put(sweep(.8,[1600,300],.9),t,.4);bubbles(t+.1,C(121,2)-t,.4);t=C(121,2);[(put(sweep(.25,[400,1500],.6),t+.05+i*(B(121)-t)/6.5,.34),put(bell(523.3*2**([0,2,4,7,9,12][i]/12),1.2,3),t+.08+i*(B(121)-t)/6.5,.26,-.5+.2*i)) for i in range(6)]
# ===== scene 9: four witnesses in the sky
put(clack(.6),A(122),.3);t=C(122,1);put(sweep(.4,[500,2000],.6),t+.15,.34);chime(t+.45,(784,1174.7,1568),.3)
put(boing(.35,520),A(123),.3);rub(A(123)+.2,4,.2);t=C(123,3);put(pop(560),t+.05,.5);chime(t+.1,(659.3,784,987.8,1318.5),.3)
ping(A(124)+.05,.3);[beep(A(124)+.4+i*.35,.16) for i in range(2)];t=C(124,2);[(put(pop(440),t+.05+i*.33,.44,(-1)**i*.4),put(boing(.2,440),t+.15+i*.33,.16)) for i in range(int((B(124)-t)/.33))]
put(sweep(.4,[500,2400],.5),A(125),.3);t=C(125,1);put(pad([196,293.7,440,587.3],B(125)-t+.2,.4,.9),t,.4);[beep(t+.15+i*.28,.24,-.6+.4*i,1174.7+110*i) for i in range(4)]
beep(A(126)+.1,.24,-.3);put(sweep(.6,[400,1700],.5),A(126)+.1,.34);[put(pop(500+25*i),A(126)+.5+i*.1,.2,math.sin(i*.7)*.5) for i in range(9)];t=C(126,4);[(beep(t+.05+i*(B(126)-t)/4.6,.26,(-1)**i*.5,1174.7+110*i),put(bell(523.3+130*i,.9,4),t+.05+i*(B(126)-t)/4.6,.24)) for i in range(4)]
put(sweep(C(127,2)-A(127),[500,2600],.4),A(127),.36);t=C(127,2);put(impact(),t+.1,.5);big(t+.12,.44);put(boing(.3,440),t+.4,.2)
put(pad([293.7,440,587.3],D(128),.4,.8),A(128),.44);[beep(A(128)+.3+i*.6,.18,-.6+.4*i,1318.5+120*i) for i in range(4)];stars(A(128),8,D(128),.1)
[ping(A(129)+.05+i*.24,.24,math.sin(i*2)*.6) for i in range(int(D(129)/.25))];put(chirp(160,160,D(129)-.1,2),A(129),.16)
put(clack(.42),A(130),.4);t=C(130,2);put(clack(.42),t,.6);put(clack(.42),t+.2,.5);[put(pop(360+50*i),t+.3+i*.25,.24,(-1)**i*.6) for i in range(4)]
[(ping(A(131)+i*.06,.12,math.sin(i*2)*.7)) for i in range(int((C(131,2)-A(131))/.06))];t=C(131,2);put(sweep(.4,[2600,300],.8),t,.44);put(boing(.35,330),t+.35,.3)
put(clack(.42),A(132)+.05,.6);t=C(132,2);[(put(chirp(620,820,.16,4),t+.1+i*.2,.44/(1+.45*i),[0,-.7,.7,-.4,.4,0][i%6])) for i in range(8)]
paper(A(133),.4);put(chirp(500,360,.5,3),B(133)-.4,.2);whale(A(133)+.6,.7,.14,150)
put(boing(.3,440),A(134),.24);put(sweep(D(134)-.2,[400,1700],.8,[.1,1]),A(134)+.2,.34)
# ===== scene 10: closed, and a monster asleep
put(sweep(.25,[1800,300],.8),A(135)+.1,.3);put(impact(),A(135)+.32,.9);put(clack(.42),A(135)+.32,.8);t=C(135,2);steps(t,8,.14,.34,.8);t=C(135,4);big(t,.6);crowdup(t+.1,.4)
put(bell(1046.5,1.6,2.4),A(136),.34);shiver(A(136)+.1,D(136),.2)
put(pad([196,246.9,293.7],C(137,3)-A(137),.3,.6),A(137),.34);t=C(137,3);big(t,.5);horn(t+.05,.34,(392,493.9,587.3,784));silver(t+.5,.24)
spin(A(138)+.35,.6,.34);put(pop(300),A(138)+.95,.6);coins(A(138)+1.0,3,.2);t=C(138,3);put(boing(.3,300),t,.3);sting(t+.3,.24)
put(pad([174.6,220,261.6,349.2],C(139,3)-A(139),.4,.7),A(139),.34);t=C(139,3);plank(t,.34);put(clack(.42),t+.55*(B(139)-t),.6);chime(t+.6*(B(139)-t),(659.3,784,987.8),.3)
big(A(140),.44);reed(A(140)+.4,5,.9,.36)
[reed(A(141)+.05+i*.5,4,.42,.36) for i in range(int((C(141,4)-A(141))/.5))];t=C(141,4);[(put(pop(420+80*i),t+.05+i*(B(141)-t)/4.4,.44,-.5+.33*i),put(boing(.16,440+50*i),t+.1+i*(B(141)-t)/4.4,.16)) for i in range(4)]
put(pop(360),A(142)+.38,.6);chime(A(142)+.42,(784,987.8,1318.5),.24);t=C(142,3);[(put(pop(420+45*i),t+.02+i*.15,.36,[0,-.6,.6,0,0,-.6,.6,-.6,.6][i]),put(bell(1568,.2,12),t+.04+i*.15,.12)) for i in range(9)]
[(paper(A(143)+.05+i*.1,.24,math.sin(i*2)*.6),put(clack(1.4),A(143)+.4+i*.1,.24,math.sin(i*2)*.6)) for i in range(15)]
sting(A(144)+.05,.4);t=C(144,3);put(pop(520),t,.4);[put(clack(2.0),t+.3+i*.3,.2) for i in range(2)];t=C(144,4);[put(chirp(420,260,.09,5),t+.08+i*.2,.4) for i in range(2)];t=C(144,5);put(impact(),t,.5);[put(sweep(.8,[250,520,250],.9),t+.1+i*.85,.44) for i in range(int((B(144)-t)/.85))]
shiver(A(145),.7,.1);put(sweep(D(145),[250,480,250],.9),A(145),.36);put(boing(.3,440),W(145,3),.24)
t=C(146,1);[put(clack(1.9),A(146)+.05+i*.31,.5) for i in range(max(1,int((t-A(146))/.32)))];put(impact(),t+.05,.7);put(chirp(140,70,.9,1.5),t+.1,.5);put(sweep(.3,[800,2600],.5),t+.05,.34)
surf(A(147),D(147),.34);put(bell(294,2.4,1.6),A(147)+.05,.4);[put(clack(.7+.06*i),W(147,i)-.03,.3) for i in range(3)];plank(A(147)+.6,.2)
whale(A(148)+.1,.7,.24,120);sneeze(C(148,2)+.1,1.0);put(chirp(900,240,1.0,1.4),C(148,2)+.2,.34);big(C(148,2)+.12,.4)

# ===== music
SC=[(0,'Hidden_Agenda',0,2),(1,'Quirky_Dog',0,0),(2,'Midnight_Tale',0,2),(3,'Heroic_Age',0,1),(5,'Sneaky_Snitch',0,1),(6,'Investigations',0,2),(8,'Merry_Go',0,0),(10,'Spy_Glass',0,2),(12,'Investigations',32,2),
 (13,'Desert_City',0,1),(14,'Secret_of_Tiki_Island',0,1),(15,'Fanfare_for_Space',0,1),(16,'Monkeys_Spinning_Monkeys',0,0),(17,'Sneaky_Adventure',0,1),(19,'Scheming_Weasel_faster',0,-1),(20,'Heroic_Age',32,1),(21,'Fluffing_a_Duck',0,0),(22,'Ibn_Al-Noor',0,2),(24,'Desert_City',32,1),(25,'Run_Amok',0,0),(27,'Comic_Hero',0,-1),(28,'Hidden_Agenda',32,2),(30,'Investigations',48,2),(31,'Quirky_Dog',32,0),
 (32,'The_Builder',0,1),(34,'Secret_of_Tiki_Island',32,1),(35,'Gaslamp_Funworks',0,1),(37,'Run_Amok',32,0),(38,'Spy_Glass',32,2),(40,'Ibn_Al-Noor',32,2),(42,'Sneaky_Snitch',32,1),(44,'Bittersweet',0,2),(45,'Merry_Go',32,0),(46,'Heroic_Age',48,1),
 (47,'Pixel_Peeker_Polka_-_faster',0,-1),(48,'Frost_Waltz',0,1),(49,'Dream_Catcher',0,2),(51,'Lightless_Dawn',0,3),(53,'Fluffing_a_Duck',32,0),(54,'Carefree',0,0),(55,'Hyperfun',0,-1),(56,'Sneaky_Adventure',32,1),(57,'Midnight_Tale',32,2),(59,'Wholesome',0,1),
 (60,'Ibn_Al-Noor',64,2),(62,'The_Builder',32,1),(64,'Floating_Cities',0,2),(65,'Desert_City',64,1),(66,'Comic_Hero',32,-1),(68,'Monkeys_Spinning_Monkeys',32,0),(70,'Heroic_Age',16,1),(71,'Hidden_Agenda',48,2),(72,'Magic_Escape_Room',0,1),
 (74,'Scheming_Weasel_faster',32,-1),(76,'Spy_Glass',48,2),(77,'Quirky_Dog',48,0),(78,'Enchanted_Valley',0,2),(79,'Floating_Cities',32,2),(80,'Hyperfun',32,-1),(81,'Fairytale_Waltz',0,1),
 (82,'Perspectives',0,2),(84,'Fluffing_a_Duck',48,0),(85,'Merry_Go',48,0),(86,'Magic_Escape_Room',32,1),(87,'Fairytale_Waltz',32,1),(88,'Carefree',32,0),(89,'Pixel_Peeker_Polka_-_faster',32,-1),(91,'Pamgaea',0,1),(92,'Run_Amok',48,0),(93,'Fanfare_for_Space',24,1),
 (94,'Lightless_Dawn',32,3),(95,'Bittersweet',32,2),(97,'Hidden_Agenda',0,2),(98,'Investigations',16,2),(100,'Gaslamp_Funworks',32,1),(101,'Sneaky_Adventure',48,1),(103,'Quirky_Dog',16,0),(104,'Dreamy_Flashback',0,1),(106,'Comic_Hero',16,-1),(107,'Spy_Glass',16,2),(108,'Bittersweet',16,2),
 (110,'Heroic_Age',0,1),(112,'Ibn_Al-Noor',16,2),(113,'Pamgaea',32,1),(114,'Hyperfun',16,-1),(115,'Sneaky_Snitch',48,1),(116,'Dream_Catcher',32,2),(117,'Monkeys_Spinning_Monkeys',48,0),(118,'Fanfare_for_Space',0,1),(119,'Magic_Escape_Room',16,1),(120,'Frost_Waltz',32,1),(121,'Enchanted_Valley',16,2),
 (122,'Pixel_Peeker_Polka_-_faster',16,-1),(123,'Carefree',48,0),(124,'Wallpaper',0,1),(125,'Floating_Cities',16,2),(127,'Heroic_Age',32,1),(128,'Perspectives',32,2),(129,'Run_Amok',16,0),(130,'Investigations',32,2),(131,'Scheming_Weasel_faster',16,-1),(132,'Hidden_Agenda',16,2),(133,'Merry_Go',16,0),
 (135,'Heroic_Age',0,1),(136,'Frost_Waltz',0,1),(137,'Pamgaea',16,1),(138,'Fluffing_a_Duck',16,0),(139,'Wholesome',32,1),(140,'The_Builder',16,1),(142,'Monkeys_Spinning_Monkeys',16,0),(143,'Hyperfun',48,-1),(144,'Midnight_Tale',0,2),(145,'Sneaky_Adventure',16,1),(146,'Comic_Hero',48,-1),(147,'Investigations',48,2),(148,'Gaslamp_Funworks',48,1)]
D2={51:3,71:3,105:4,113:3}   # lines where the tune changes in the middle, at this word
D3={51:('Lightless_Dawn',16,3),71:('Hidden_Agenda',32,2),105:('Lightless_Dawn',48,3),113:('Pamgaea',0,1)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
