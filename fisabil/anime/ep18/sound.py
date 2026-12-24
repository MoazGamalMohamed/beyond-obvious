# case 18 (al-Jazari's elephant clock): effects on every move + music scene by scene.   python ep18/sound.py TL.json VOICEDIR   (run inside ep18/)
# The voice of this case: copper and water. A gong, a bird that whistles, a ball that rolls and rings, a dragon on a creaking axle, drops in a dark belly, wooden gears.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def D(i): return B(i)-A(i)
def gong(t,g=.6,f=146.8,p=0): put(sum(bell(f*m,2.6,1.7+.3*i)*a for i,(m,a) in enumerate(((1,1),(1.49,.7),(2.03,.6),(2.76,.4),(3.9,.25)))),t,g*.55,p);put(clack(.6),t,g*.6,p);put(thump(120,62,.35,8),t,g*.7,p)
def birdy(t,n=3,g=.26,p=0): [[put(chirp(1500+160*j,2300+220*((i+j)%3),.075,9),t+i*.34+j*.095,g*(.7+.3*(j%2)),p) for j in range(3)] for i in range(n)]
def ballhit(t,g=.4,p=0,k=0): put(bell(1174.7*2**(k/12),.7,7),t,g,p);put(clack(1.5),t,g*.8,p)
def roll(t,d,g=.26,p=0): q=tt(d);x=np.sin(2*np.pi*(210+60*q/d)*q)*(.5+.5*np.sin(2*np.pi*17*q))*np.minimum(1,np.minimum(q/.05,(d-q)/.05));put(x,t,g*.5,p);[put(clack(1.7+.1*(i%3)),t+i*.09,g*.35,p) for i in range(int(d/.09))]
def creak(t,d=.5,g=.24,f=170): q=tt(d);put(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(np.pi*q/d)))/S))*(.5+.5*np.sin(2*np.pi*23*q))*np.sin(np.pi*q/d),t,g*.3);put(sweep(d,[500,1300,700],.3,[0,1,0]),t,g*.6)
def dragon(t,d=.5,g=.3): put(chirp(130,82,d,3),t,g);put(sweep(d,[700,1900,500],.7,[0,1,0]),t,g*.6)
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def drips(t,n,d,g=.26): [drip(t+i*d/n,g*(.7+.3*(i%2)),-.5+(i*.618%1)) for i in range(n)]
def splash(t,g=.4,p=0): put(sweep(.5,[600,3600,900],1,[1,.5,0]),t,g,p);[put(chirp(700+140*i,1500+90*i,.05,12),t+.08+i*.05,g*.4,p) for i in range(5)]
def sink(t,d=.9,g=.36): put(chirp(420,110,d,1.6),t,g*.7);bubbles(t,d,g*.7)
def gears(t,d,g=.22): [put(clack(.9+.25*(i%4)),t+i*.125,g*(1 if i%4==0 else .55),(-1)**i*.35) for i in range(max(1,int(d/.125)))]
def saw(t,n=4,st=.24,g=.24): [put(sweep(.18,[900+300*(i%2),1900],.6,[0,1,0]),t+i*st,g) for i in range(n)]
def belly(t,g=.4): put(chirp(95,60,.5,2),t,g);put(sweep(.4,[260,140],.9),t+.05,g*.6);put(chirp(70,110,.35,3),t+.45,g*.7)
def trumpet(t,g=.4): put(chirp(330,620,.28,2),t,g);put(chirp(495,930,.28,2),t,g*.6);put(chirp(620,540,.45,3),t+.27,g);put(chirp(930,810,.45,3),t+.27,g*.5)
def steps4(t,n,g=.4,st=.34): [(put(thump(88,46,.26,10),t+i*st,g,(-1)**i*.2),put(clack(.42),t+i*st,g*.5)) for i in range(n)]
def whoosh(t,g=.34,d=.5): put(sweep(d,[400,2600,700],.8),t,g)
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def sad(t,g=.24): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def ping(t,g=.26,p=0): put(bell(1318.5,.5,7),t,g,p);put(bell(1975.5,.5,7),t+.09,g*.8,p)
def rise(t,d,g=.3): put(sweep(d,[300,1700],.5,[.1,1]),t,g)
def warm(t,d,g=.34,f=(196,246.9,293.7,392)): put(pad(list(f),d,.4,.8),t,g)
def dark(t,d,g=.3,f=(98,116.5,146.8)): put(pad(list(f),d,.3,.6),t,g)
def stamp(t,g=.7): put(impact(),t,g);put(clack(.42),t,g*.9);put(thump(130,60,.2,14),t,g*.8)
def snore(t,n=1,g=.24): [(put(sweep(.6,[180,420],1.1,[0,1,.6]),t+i*1.3,g),put(chirp(520,700,.4,2),t+.65+i*1.3,g*.4)) for i in range(n)]
def drum(t,n,st=.17,g=.4): [put(thump(180 if i%3 else 120,70 if i%3 else 50,.2,14),t+i*st,g*(1 if i%3==0 else .6)) for i in range(n)]
def flute(t,g=.22,f=(587.3,698.5,880,784)): [put(np.sin(2*np.pi*q*(1+.004*np.sin(2*np.pi*5*tt(.3)))*tt(.3))*np.minimum(1,np.minimum(tt(.3)/.03,(.3-tt(.3))/.08)),t+i*.24,g) for i,q in enumerate(f)]
def pops(t,n,st=.09,g=.24,f=430): [put(pop(f+34*(i%12)),t+i*st,g,-.6+1.2*(i%10)/9) for i in range(n)]
def crumbs(t,n=6,g=.22): [put(clack(2.0+.2*(i%3)),t+i*.075,g*(1-.08*i),.2*math.sin(i*3)) for i in range(n)]

# ===== scene 1: half an hour is stolen
gong(.02,.5);dark(A(0),D(0),.34);t=C(0,2);whoosh(t,.44,.45);put(clack(1.2),t+.2,.4);tick(t+.4,3,.5,.3)
put(boing(.35,560),A(1),.3);t=C(1,3);[put(sweep(.16,[700,1500,600],.7,[0,1,0]),t+i*.28,.26,(-1)**i*.3) for i in range(4)];tick(t,4,.26,.24)
windfx(A(2),D(2),.24);t=C(2,3);gong(t,.3,196);stars(t+.2,4,.9,.13)
tick(A(3),4,.32,.3);t=C(3,3);gong(t,.6);gong(t+.6,.45)
sting(A(4)+.02,.34);t=C(4,2);put(chirp(900,1000,.5,1),t,.08);[put(clack(2.6),t+.2+i*.13,.16,.4) for i in range(6)]
stamp(A(5)+.02,.34);t=C(5,2);drum(t,4,.24,.5);t=C(5,4);sad(t,.24)
put(boing(.3,520),A(6),.24);t=C(6,2);tick(t,4,.24,.32);belly(t+.4,.3)
trumpet(A(7)-.02,.24);t=C(7,3);put(sweep(.4,[500,1400],.5),t,.2);ballhit(t+.4,.24)
sting(A(8)+.04,.34);t=C(8,2);put(boing(.35,430),t,.3)
rise(A(9),.6,.24);t=C(9,4);pops(t,1);birdy(C(9,6),1,.24);dragon(C(9,7),.5,.3)
dragon(A(10)+.02,.4,.24);t=C(10,2);gulp(t+.7,.4);put(bell(1568,.5,8),t+.2,.2)
sting(A(11)+.05,.4);tick(A(11)+.3,3,.4,.3);t=C(11,4);[put(sweep(.18,[900,1500,900],.4,[0,1,0]),t+i*.3,.24,(-1)**i*.4) for i in range(3)]
crumbs(A(12)+.2,5,.2);t=C(12,3);crossed(t+.3)
gong(B(12)+.14,.85);stamp(B(12)+.16,.6);birdy(B(12)+.5,2,.24,-.3);roll(B(12)+1.0,.5,.3);ballhit(B(12)+1.5,.4);dragon(B(12)+1.6,.5,.3);gong(B(12)+2.1,.5)
# ===== scene 2: the workshop between two rivers
windfx(A(13),1.2,.2);bubbles(A(13)+.2,1.4,.24);t=C(13,5);chime(t,(293.7,440,587.3,880),.3)
gears(A(14),D(14),.28);t=C(14,3);chime(t,(440,587.3,880),.3);saw(A(14)+.2,2,.3,.2)
put(clack(.42),C(15,3),.44);t=C(15,3);tick(t,4,.24,.26);pops(t,5,.22,.2)
gears(A(16),C(16,2)-A(16),.24);t=C(16,2);put(boing(.3,420),t,.24);snore(C(16,4),1,.2)
sad(A(17)+.05,.2);t=C(17,3);put(sweep(.3,[1500,400],.6),t,.24)
t=C(18,2);put(bell(440,1.2,4),t,.34);put(clack(.7),C(18,3),.5);saw(C(18,4),3,.22,.3)
servo(A(19)+.05,.7,.2);t=C(19,2);[put(sweep(.12,[900,1700,800],.6,[0,1,0]),t+i*.17,.24) for i in range(5)];put(boing(.35,330),t+.3,.3)
steps4(A(20),3,.4,.36);t=C(20,3);gong(t+.1,.34,196);tick(t,3,.4,.24)
stamp(A(21)+.02,.3);t=C(21,2);hissfx(t,1.0,.2);belly(t+.4,.4)
steps(A(22),4,.26,.22,.9);t=C(22,2);[put(clack(1.4+.2*(i%2)),t+.1+i*.14,.3) for i in range(6)];put(boing(.3,260),t+1.0,.24)
[put(clack(.5),C(23,k),.5) for k in (0,2,4)];t=C(23,4);[put(clack(.8),t+.35+i*.2,.3) for i in range(3)]
rise(A(24),D(24),.24);t=C(24,2);ping(t,.24);tick(t+.2,3,.34,.24)
# ===== scene 3: the show that should have happened
put(sweep(.7,[500,2200],.7),A(25),.3);drum(A(25)+.05,6,.13,.34);t=C(25,3);flute(t,.24)
creak(A(26)+.1,.5,.24,240);birdy(C(26,1),4,.32)
creak(A(27)+.05,.4,.3);t=C(27,4);flap(t,4,.34);put(chirp(1300,900,.25,4),t,.24)
t=C(28,1);put(clack(1.5),t-.1,.3);put(chirp(1500,500,.4,1.5),t,.24);ballhit(t+.42,.5);ballhit(t+.62,.3,.2,3);ballhit(t+.75,.2,.3,5)
dragon(A(29),.4,.3);t=C(29,2);ballhit(t,.44);put(clack(.8),t+.1,.5);gulp(C(29,3),.24)
creak(A(30),.8,.4,120);t=C(30,2);ballhit(t+.3,.5);put(bell(392,1.0,5),t+.35,.4)
put(boing(.3,440),A(31)+.1,.3);t=C(31,2);gong(t,.75);gong(t+.55,.6)
trumpet(A(32),.44);t=C(32,2);stars(t,5,.8,.15);put(bell(1568,.5,7),t+.2,.24)
sting(A(33),.2);t=C(33,3);put(chirp(500,900,.18,3),t,.34);put(chirp(880,700,.5,2),t+.2,.36)
[put(clack(.7+.1*i),A(34)+.1+i*.2,.4,-.5+.25*i) for i in range(5)];t=C(34,2);sad(t,.24);put(sweep(.4,[1200,400],.6),t+.4,.2)
tick(A(35),4,.34,.34);rise(C(35,2),B(35)-C(35,2),.24)
# ===== scene 4: everyone is waiting for someone
steps(A(36),3,.24,.24);t=C(36,3);crossed(t+.1)
put(boing(.35,600),A(37)+.05,.24);t=C(37,2);creak(t+.3,.4,.24,140)
dragon(A(38),.45,.3);t=C(38,2);tick(t,3,.34,.24);ballhit(t+.3,.2)
put(boing(.3,520),A(39),.24);t=C(39,3);put(chirp(1300,850,.25,4),t+.1,.3);put(sweep(.4,[1400,500],.5),t+.35,.2)
creak(A(40),.35,.24);t=C(40,2);put(chirp(1200,1500,.2,4),t,.24)
t=C(41,1);put(sweep(.6,[300,1500],.2),t,.2);put(chirp(440,660,.3,4),t+.3,.24)
[put(clack(.8+.08*i),A(42)+.1+i*.17,.34,-.6+.17*i) for i in range(7)];t=C(42,4);belly(t,.2);ring(t+.3,1,.24)
[put(bell(392*2**([0,2,4,7,9][i]/12),.6,8),A(43)+.05+i*.12,.34,-.4+.2*i) for i in range(5)];t=C(43,2);steps(t,4,.2,.24);put(sweep(.5,[400,1900],.4),t,.24)
put(chirp(900,160,D(44),.8),A(44),.24);windfx(A(44),D(44),.24);t=C(44,3);put(thump(100,50,.5,6),t,.4);bubbles(t,.8,.24)
trumpet(A(45)+.02,.24);belly(C(45,0),.3);t=C(45,2);crossed(t+.05)
sting(A(46),.3);t=C(46,4);[put(clack(.8),t+i*.12,.34) for i in range(5)];put(boing(.3,300),t+.5,.24)
t=C(47,1);put(chirp(340,180,.6,1.5),t,.24);creak(t,.7,.34,110);steps(C(47,3),4,.24,.24)
# ===== scene 5: inside the belly
dark(A(48),D(48),.36);drips(A(48)+.1,4,D(48),.34)
drips(A(49),2,.6,.24);t=C(49,3);put(boing(.3,430),t,.24);gulp(t+.4,.3);gulp(t+.8,.3)
gulp(A(50)+.1,.4);gulp(A(50)+.55,.4);trumpet(C(50,2),.2);belly(C(50,1)+.3,.24)
rise(A(51),.5,.24);warm(A(51),D(51),.3);t=C(51,2);bubbles(t,1.2,.3);heart(t+.2,2,.4)
put(clack(.9),C(52,1),.4);put(bell(523.3,.8,6),C(52,1),.3);t=C(52,2);put(boing(.35,520),t,.3);belly(t+.3,.3)
steps(A(53)+.05,3,.24,.24);t=C(53,3);put(sweep(.8,[1200,300],.5),t,.24);drips(t+.3,3,.8,.24)
sting(A(54)+.03,.34);drip(C(54,1),.4);t=C(54,2);put(clack(.4),t,.5);put(bell(311,.6,7),t+.05,.3)
put(clack(.7),C(55,1),.4);t=C(55,2);chime(t,(440,587.3,740,880),.34);tick(t+.2,4,.26,.34)
steps4(A(56),2,.34,.4);t=C(56,3);put(chirp(700,1500,.2,5),t+.1,.34);drip(t+.3,.3)
# ===== scene 6: the hole that counts
warm(A(57),D(57),.24);bubbles(A(57),C(57,4)-A(57),.3);[drip(C(57,4)+i*.28,.34,-.3+.2*i) for i in range(5)]
put(chirp(300,220,.5,2),C(58,0),.3);put(chirp(250,160,.7,1.6),C(58,2),.36);put(chirp(190,100,.8,1.4),C(58,3),.4);bubbles(A(58),D(58),.24)
rise(A(59),C(59,2)-A(59),.34);t=C(59,2);splash(t,.55);sink(t+.1,.9,.44);put(impact(),t,.34)
put(sweep(.18,[600,2600],.3),C(60,0),.3);put(chirp(330,660,.2,6),C(60,0)+.1,.34);t=C(60,2);birdy(t,1,.24);creak(t+.2,.3,.3);gong(t+.5,.5)
birdy(C(61,0),1,.3,-.6);creak(C(61,1),.3,.34);put(chirp(1300,850,.25,4),C(61,2),.34);dragon(C(61,3),.4,.34);gong(C(61,4)+.1,.6)
tick(A(62),4,.3,.3);t=C(62,3);gong(t,.4,196);chime(t+.2,(587.3,784,987.8),.24)
drip(A(63)+.05,.4);t=C(63,2);steps4(t,4,.4,.32);trumpet(t+.5,.24)
sad(A(64)+.1,.24);t=C(64,3);put(sweep(.6,[1400,300],.5),t,.24);put(clack(.42),t+.6,.34)
rise(A(65)+.05,D(65),.3);put(boing(.4,300),C(65,3),.34)
splash(C(66,0),.5);sink(C(66,0)+.1,.5,.34);t=C(66,2);tick(t,9,.09,.34);steps(t,8,.1,.2,1.3)
put(chirp(1200,600,.5,3),A(67)+.05,.24);[drip(C(67,2)+i*.4,.24) for i in range(2)]
put(chirp(260,200,.9,1),A(68),.24);drip(A(68)+.5,.3);t=C(68,2);snore(t,1,.34)
snore(A(69),1,.3);t=C(69,2);sting(t,.44);crossed(t+.3)
# ===== scene 7: try it at home
chime(A(70),(587.3,784,987.8,1174.7),.3);t=C(70,3);put(pop(500),t,.34);t=C(70,6);splash(t,.3)
put(pop(700),C(71,0)+.1,.4);put(clack(2.2),C(71,0)+.1,.4);t=C(71,2);tick(t,5,.24,.4)
[(put(bell(f,.5,8),C(72,k),.4),drip(C(72,k)+.05,.24)) for k,f in enumerate((523.3,587.3,659.3))];t=C(72,3);bubbles(t,.8,.24);put(boing(.3,480),t+.2,.24)
drip(A(73)+.1,.4);tick(C(73,2),4,.18,.3);t=C(73,3);sink(t,.7,.4);put(bell(392,.8,6),t+.5,.3)
drip(A(74)+.05,.4,-.3);drip(A(74)+.2,.4,.3);tick(C(74,1),6,.1,.3);t=C(74,3);sink(t,.5,.44);put(bell(523.3,.8,6),t+.3,.3)
pops(A(75)+.15,10,.07,.34,520);t=C(75,3);splash(t,.4);bubbles(t+.2,.8,.4);put(boing(.35,260),t+.4,.24)
gears(A(76),C(76,3)-A(76),.24);[(sink(C(76,k),.35,.3),put(clack(.7),C(76,k)+.3,.4)) for k in (3,5,7)]
put(boing(.35,520),A(77)+.05,.24);[splash(C(77,3)+i*.26,.24,-.4+.4*i) for i in range(3)]
put(clack(.42),A(78)+.05,.4);t=C(78,2);bubbles(t,1.3,.4);purr(t+.2,523.3,.24)
# ===== scene 8: hours that stretch
t=C(79,2);warp(t,.9,.24);tick(A(79),4,.26,.24);put(boing(.4,240),t+.3,.24)
warm(A(80),D(80),.24);[put(bell(440*2**([0,2,4,5,7,9,11,12,14,16,17,19][i]/12),.4,9),C(80,3)+i*.09,.24,-.6+.1*i) for i in range(12)];chime(C(80,6),(784,987.8),.24);windfx(C(80,7),.8,.24)
put(chirp(400,900,D(81),.6),A(81)+.1,.2);stars(C(81,2),5,1,.14)
put(chirp(200,520,.8,1),C(82,1),.4);put(boing(.6,150),C(82,1)+.1,.34);warm(C(82,3),1,.24)
put(chirp(620,200,.5,2),C(83,0),.4);put(boing(.3,520),C(83,0)+.3,.3);windfx(A(83),D(83),.3)
put(sweep(.9,[500,1400,500],.8,[0,1,0]),A(84),.24);t=C(84,3);bubbles(t,.8,.3);put(chirp(700,240,.35,3),C(84,1),.4)
[put(thump(120,60,.2,12),A(85)+.1+i*.18,.4,-.4+.2*i) for i in range(5)];gong(C(85,3),.34,196);t=C(85,4);tick(t,3,.4,.3);tick(C(85,5),8,.09,.3)
belly(A(86),.34);t=C(86,2);[put(clack(.42),t+i*.36,.34) for i in range(4)];sad(C(86,4),.24)
# ===== scene 9: who lifts the bowl, who eats the balls
crossed(C(87,0)+.1);sink(C(87,3)-.2,.8,.34);t=C(87,4);rise(t,.5,.34);put(boing(.3,480),t+.4,.24)
put(boing(.3,640),A(88)+.05,.24);t=C(88,3);[put(clack(1.8+.2*(i%2)),t+i*.16,.24) for i in range(6)];bubbles(t,.9,.24)
put(clack(.42),A(89),.4);t=C(89,2);[put(clack(.8),t+i*.24,.24*(1-.2*i)) for i in range(4)];drip(t+.5,.3)
tick(A(90),3,.3,.24);t=C(90,4);[ballhit(t+i*.16,.34,-.5+.2*i,i) for i in range(6)];gulp(t+.9,.4)
sting(A(91),.4);t=C(91,3);ballhit(t,.34);gulp(t+.35,.55)
dragon(A(92),.5,.36);t=C(92,3);gears(t,B(92)-t,.34);put(clack(.7),t+.05,.5)
stamp(A(93),.3);t=C(93,2);put(clack(.42),t,.4);put(sweep(.3,[3000,1200],.8,[1,.3,0]),t+.2,.34)
dragon(A(94),.4,.24);t=C(94,2);drum(t,6,.12,.34);rise(t,B(94)-t,.24)
# ===== scene 10: the dragon is the hero
put(chirp(1500,500,.35,1.5),A(95),.24);ballhit(C(95,1),.5);gulp(C(95,3),.24);t=C(95,4);put(chirp(240,120,.6,2),t,.44);put(thump(100,46,.4,8),t+.4,.5)
creak(A(96),.9,.44,110);put(sweep(.8,[1300,300],.4),A(96),.24)
put(sweep(.4,[400,1800],.25),A(97),.24);[put(clack(1.4),C(97,2)+i*.12,.34) for i in range(4)];put(chirp(330,500,.2,6),C(97,3),.3)
put(chirp(400,190,.5,2),C(98,0),.34);creak(C(98,0),.5,.34,130);t=C(98,2);put(chirp(190,520,.6,1.6),t,.4);splash(t+.2,.34)
[creak(C(99,1)+i*.45,.35,.34,[150,210][i%2]) for i in range(4)];purr(C(99,1),523.3,.24)
splash(C(100,0),.5);bubbles(C(100,0),.8,.34);t=C(100,3);put(boing(.4,230),t,.34);chime(t+.2,(587.3,784,987.8),.24)
sink(C(101,0),.5,.34);ballhit(C(101,2),.5);t=C(101,3);ballhit(t,.34);put(chirp(200,600,.6,1.6),C(101,4),.4);chime(C(101,5),(587.3,740,880,1174.7),.34)
[put(bell(440*2**([0,4,7,12][i]/12),.9,5),A(102)+.1+i*.42,.4,[0,.5,0,-.5][i]) for i in range(4)];whoosh(C(102,3),.34,.7)
gears(A(103),D(103),.3);birdy(C(103,1),1,.2);gong(C(103,2),.34);t=C(103,3);roll(t,1.0,.34);[ballhit(t+i*.22,.24,.4,i) for i in range(4)]
trumpet(A(104)+.02,.2);chime(C(104,2),(392,523.3,659.3,784),.34);t=C(104,3);sad(t+.1,.24);dragon(t+.4,.4,.2)
sad(A(105),.2);t=C(105,3);ballhit(t+.2,.44);gulp(t+.6,.3);purr(t+.7,587.3,.3)
put(bell(1174.7,.8,6),C(106,1),.4);put(sweep(.3,[600,2400],.6),C(106,1),.3);t=C(106,4);tick(t,3,.3,.3);[put(clack(.8+.1*i),A(106)+1+i*.15,.24) for i in range(4)]
# ===== scene 11: the machines of the workshop
gears(A(107),D(107),.34);t=C(107,3);creak(t,.5,.34,120)
put(boing(.35,520),A(108),.34);t=C(108,3);splash(t,.34);bubbles(t+.1,1.0,.4)
servo(A(109),.6,.24);chime(C(109,1),(587.3,880),.24);bubbles(C(109,2),.8,.34);t=C(109,5);servo(t,.5,.24);put(sweep(.3,[900,2200],.7,[0,1,0]),t+.4,.3)
put(boing(.3,600),A(110)+.05,.24);[put(bell(1318.5+60*i,.35,10),C(110,2)+i*.07,.3,.3) for i in range(9)]
bubbles(A(111),1.0,.24);drum(C(111,2),4,.2,.4);flute(C(111,3),.3)
put(clack(.5),A(112)+.05,.4);t=C(112,3);[put(clack(1.0+.3*(i%3)),t+i*.14,.34) for i in range(max(1,int((C(112,6)-t)/.14)))];drum(C(112,6),7,.14,.55)
flute(A(113),.3);drum(A(113),5,.2,.3);t=C(113,3);put(bell(1568,.5,8),t,.3);put(clack(.7),t+.1,.4)
stamp(A(114),.4);belly(C(114,1),.44);t=C(114,3);sad(t+.1,.3)
chime(A(115),(293.7,440,587.3,740),.34);t=C(115,3);[servo(t+i*.28,.24,.24) for i in range(4)];pops(t,4,.28,.3)
# ===== scene 12: the pump
bubbles(A(116),1.0,.34);[creak(C(116,1)+i*.4,.3,.24,[130,190][i%2]) for i in range(3)];t=C(116,3);put(sweep(.9,[500,2600],.8,[.3,1,.4]),t,.34);splash(C(116,5),.34)
gears(A(117),C(117,3)-A(117),.34);[put(thump(120+40*(i%2),60,.2,12),C(117,3)+i*.3,.44,(-1)**i*.3) for i in range(5)]
[(put(sweep(.25,[400,1800],.8,[1,.4,0]),C(118,k),.5),put(thump(130,60,.2,12),C(118,k),.44)) for k in (1,3)];splash(C(118,1)+.1,.3,.4);splash(C(118,3)+.1,.3,-.4)
q=tt(1.4);put(np.sign(np.sin(2*np.pi*np.cumsum(46+50*(q/1.4))/S))*np.minimum(1,q/.1)*np.minimum(1,(1.4-q)/.3)*.5,A(119)+.1,.3);t=C(119,4);[put(thump(150,60,.14,16),t+i*.16,.44) for i in range(max(1,int((B(119)-t)/.16)))]
put(chirp(420,420,.25,1),C(120,0)+.35,.24);put(chirp(330,330,.25,1),C(120,0)+.35,.24);t=C(120,3);steps4(t,3,.4,.26);trumpet(t+.5,.24)
stamp(A(121)+.03,.3);trumpet(C(121,2),.4);put(boing(.4,240),C(121,3),.24)
# ===== scene 13: the book
put(boing(.3,420),A(122)+.05,.24);t=C(122,2);windfx(t,1.6,.44);sad(t+.6,.2);t=C(122,6);paper(t,.5);chime(t+.2,(440,587.3,880),.3)
strokes(A(123),5,C(123,2)-A(123),.34);t=C(123,2);pops(t,min(50,int((C(123,4)-t)/.045)),.045,.24,460);t=C(123,4);[put(sweep(.2,[900+300*i,2600],.6,[0,1,0]),t+i*.2,.34,-.4+.2*i) for i in range(5)];chime(t+.3,(587.3,740,880,1174.7),.3)
strokes(A(124),3,.7,.3);t=C(124,3);[put(clack(.8+.16*i),t+i*.07,.4,-.6+.17*i) for i in range(8)]
paper(A(125),.4);bubbles(C(125,1),.6,.2);t=C(125,2);put(sweep(.5,[1600,300],.5),t,.3);sad(t+.2,.24)
tick(A(126),10,.12,.34);warp(A(126)+.1,C(126,3)-A(126),.3);t=C(126,3);paper(t,.6);big(t+.15,.34,(293.7,440,587.3,880))
servo(A(127),.9,.3);[put(clack(.7+.1*(i%3)),A(127)+.2+i*.22,.4) for i in range(6)];t=C(127,5);gong(t,.8);gong(t+.5,.6);crowd(t+.3,1.2,.3)
# ===== scene 14: ideas from every land
stars(A(128),4,.8,.16);t=C(128,2);trumpet(t,.34);chime(t+.4,(784,987.8,1174.7),.24)
steps4(A(129),3,.34,.3);trumpet(C(129,1),.24);t=C(129,3);dragon(t,.7,.44);gong(t+.3,.34,220);t=C(129,6);bubbles(t,1.4,.4);flute(t+.3,.24,(659.3,784,880,987.8))
[put(bell(587.3*2**([0,2,4,7,9][i]/12),.8,6),A(130)+.1+i*.22,.36,-.4+.2*i) for i in range(5)];t=C(130,5);rise(t,.5,.4);big(t+.5,.44)
# ===== scene 15: the thief in the hole
put(chirp(700,130,1.2,1),A(131)+.1,.3);whoosh(A(131)+.1,.4,1.0);t=C(131,4);[put(sweep(.12,[1200,2000,900],.6,[0,1,0]),t+i*.16,.3,(-1)**i*.4) for i in range(4)];ping(t+.6,.24,.4)
tick(A(132),3,.3,.3);dark(A(132),D(132),.34);t=C(132,2);sting(t,.4);[drip(t+.3+i*.2,.2) for i in range(2)]
put(chirp(300,700,.3,3),A(133),.2);put(thump(90,40,.5,6),C(133,1),.4);t=C(133,2);[put(clack(.8),t+i*.1,.34) for i in range(6)]
[put(boing(.25,240+40*i),C(134,1)+i*.35,.34) for i in range(2)];put(pop(480),C(134,2),.4);t=C(134,3);chime(t+.2,(784,987.8,1174.7,1568),.4);stars(t+.3,5,.8,.18)
big(A(135)+.02,.5,(293.7,349.2,440,587.3));t=C(135,1);stamp(t+.2,.34);put(boing(.4,200),t+.5,.24)
bite(A(136)+.05,4,.2,.44);belly(A(136)+.8,.24);t=C(136,2);trumpet(t,.24);put(boing(.35,620),t+.3,.3)
sad(A(137)+.05,.3);t=C(137,2);belly(t,.5);bite(t+.7,3,.18,.4);warm(t,1.4,.2)
crumbs(A(138)+.1,9,.4);t=C(138,2);put(chirp(900,250,.26,2),t-.05,.3);stamp(t+.2,.6);put(clack(.5),t+.2,.6)
[drip(A(139)+.1+i*.2,.24,-.6) for i in range(5)];[drip(A(139)+.3+i*.6,.4,.6) for i in range(2)];t=C(139,3);put(chirp(200,420,B(139)-t,.4),t,.3);gong(C(139,6),.44);tick(t,5,.3,.3)
put(sweep(C(140,3)-A(140),[3200,500,3600],.6,[.4,1,.4]),A(140),.4);[put(chirp(1400,700,.06,6),A(140)+i*.09,.24) for i in range(int((C(140,3)-A(140))/.09))];t=C(140,3);crossed(t);ping(t+.5,.44)
strokes(A(141),4,.8,.5);crumbs(A(141)+.3,6,.3);t=C(141,2);tick(t,5,.36,.34)
sink(A(142),.9,.44);bubbles(A(142),1.1,.3);dragon(A(142)+.05,.3,.2);t=C(142,2);[(put(clack(.7+.1*i),t+i*.24,.44,-.5+.25*i),put(bell(440*2**([0,4,7,9,12][i]/12),.5,8),t+i*.24,.3)) for i in range(5)]
put(sweep(.7,[500,2400],.7),A(143),.4);drum(A(143),9,.11,.4);trumpet(C(143,1),.4)
t0=B(143)+.12;t1=A(144)-.1;d=t1-t0;birdy(t0+.05,3,.4);creak(t0+d*.18,.5,.4);put(chirp(1500,500,.4,1.5),t0+d*.34,.34);ballhit(t0+d*.44,.55);creak(t0+d*.5,.5,.5,110);ballhit(t0+d*.64,.44);[gong(t0+d*.72+i*.3,.95-.1*i) for i in range(2)]
gong(A(144)+.05,.6);crowd(A(144),1.0,.3);t=C(144,2);[put(clack(1.0),t+.1+i*.12,.4,-.4+.4*i) for i in range(3)];chime(t+.5,(587.3,784,987.8,1174.7),.4);put(bell(2093,.4,10),t+.7,.24)
t=C(145,1);stamp(t+.1,.9);big(t+.14,.34);t=C(145,2);put(clack(.42),t+.2,.6);[put(bell(311+20*i,.5,8),t+.2+i*.03,.24) for i in range(4)];t=C(145,4);big(t,.55);stars(t+.2,6,1,.18);whoosh(t,.4,.6)
# ===== scene 16: a small idea, a question, the next case
warm(A(146),D(146),.4,(220,277.2,329.6,440));gears(A(146),C(146,3)-A(146),.24);t=C(146,4);chime(t,(880,1108.7,1318.5),.34);stars(t+.2,4,.9,.14)
gears(A(147),1.0,.24);t=C(147,3);d=max(.45,(A(148)-.1-t)/4);[(creak(t+i*d,.18,.34,300),put([pop(520),boing(.3,300),pop(700),bell(784,.6,7)][i],t+i*d+.12,.5)) for i in range(4)]
put(boing(.3,560),A(148),.3);t=C(148,2);creak(t-.1,.2,.4,280);[put(pop(420+50*(i%5)),t+i*.13,.4,(-1)**i*.5) for i in range(max(3,int((B(148)-t)/.13)))];purr(t+.3,587.3,.24)
roll(A(149),D(149),.24);[ping(A(149)+.2+i*.42,.3,-.4+.3*i) for i in range(4)]
dark(A(150),C(150,3)-A(150),.4,(110,130.8,164.8));t=A(150)+.3;put(clack(1.5),t,.4);t=C(150,3);stamp(t,.44);bubbles(t+.4,.8,.24)
put(boing(.35,600),A(151)+.05,.24);[put(clack(1.0),A(151)+.3+i*.2,.24,-.3+.3*i) for i in range(3)]
sting(C(152,1),.44);bubbles(C(152,1),.9,.24);t=C(152,3);big(t,.4,(392,493.9,587.3,784));crowd(t,B(152)-t,.44);[put(sweep(.05,[2600,1500],.9,[1,.4,0]),t+.4+i*.055,.24,math.sin(i*1.7)*.8) for i in range(int(max(0,B(152)-t-.4)/.055))]
sting(A(153),.24);t=C(153,3);[put(clack(2.0),t+.1+i*.06,.24) for i in range(16)];windfx(t,1.2,.2)
gong(A(154)+.05,.6);gong(A(154)+.6,.45);t=C(154,3);crumbs(t,4,.2);tick(t,3,.4,.24);t=C(154,6);crossed(t+.2);chime(t+.3,(440,587.3,880),.3)
trumpet(A(155)+.03,.34);t=C(155,2);tick(t,4,.3,.3);birdy(t+.6,2,.3,-.3);ballhit(t+1.2,.3);gong(B(155)+.25,.8)

# ===== music
SC=[(0,'Midnight_Tale',0,2),(1,'Sneaky_Snitch',0,1),(2,'Ibn_Al-Noor',0,2),(5,'Fluffing_a_Duck',0,0),(7,'Spy_Glass',0,2),(9,'Hidden_Agenda',0,2),(11,'Desert_City',0,1),
 (13,'Ibn_Al-Noor',32,2),(16,'The_Builder',0,1),(19,'Quirky_Dog',0,0),(21,'Scheming_Weasel_faster',0,-1),(23,'Investigations',0,2),
 (25,'Fairytale_Waltz',0,1),(28,'Merry_Go',0,0),(32,'Desert_City',16,1),(33,'Hyperfun',0,-1),(34,'Hidden_Agenda',32,2),
 (36,'Sneaky_Adventure',0,1),(39,'Monkeys_Spinning_Monkeys',0,0),(42,'Carefree',0,0),(43,'Spy_Glass',32,2),(45,'Fluffing_a_Duck',32,0),(47,'Mischief_Maker',0,1),
 (48,'Lightless_Dawn',0,3),(50,'Quirky_Dog',32,0),(51,'Enchanted_Valley',0,2),(52,'Sneaky_Snitch',32,1),(55,'Heroic_Age',0,1),
 (57,'Magic_Escape_Room',0,1),(59,'Run_Amok',0,0),(61,'Pixel_Peeker_Polka_-_faster',0,-1),(63,'Heroic_Age',32,1),(65,'Hyperfun',32,-1),(67,'Dreamy_Flashback',0,1),(69,'Sneaky_Adventure',32,1),
 (70,'Carefree',32,0),(72,'Monkeys_Spinning_Monkeys',32,0),(75,'Run_Amok',32,0),(76,'The_Builder',32,1),(78,'Secret_of_Tiki_Island',0,1),
 (79,'Dream_Catcher',0,2),(82,'Pamgaea',0,1),(84,'Quirky_Dog',48,0),(85,'Desert_City',32,1),(86,'Scheming_Weasel_faster',32,-1),
 (87,'Investigations',32,2),(89,'Mischief_Maker',32,1),(91,'Comic_Hero',0,-1),(94,'Hidden_Agenda',48,2),
 (95,'Gaslamp_Funworks',0,1),(98,'Merry_Go',32,0),(100,'Enchanted_Valley',32,2),(102,'Fairytale_Waltz',32,1),(104,'Heroic_Age',48,1),(106,'Spy_Glass',48,2),
 (107,'Gaslamp_Funworks',32,1),(108,'Pixel_Peeker_Polka_-_faster',32,-1),(111,'Ibn_Al-Noor',64,2),(113,'Fluffing_a_Duck',48,0),(115,'Pamgaea',32,1),
 (116,'The_Builder',48,1),(119,'Hyperfun',48,-1),(120,'Monkeys_Spinning_Monkeys',48,0),
 (122,'Wholesome',0,1),(123,'Fairytale_Waltz',48,1),(125,'Carefree',48,0),
 (126,'Dreamy_Flashback',32,1),(127,'Fanfare_for_Space',0,1),(128,'Quirky_Dog',16,0),(129,'Desert_City',48,1),(130,'Wholesome',32,1),
 (131,'Lightless_Dawn',32,3),(133,'Sneaky_Snitch',48,1),(135,'Run_Amok',48,0),(136,'Fluffing_a_Duck',16,0),(138,'Magic_Escape_Room',32,1),(140,'Investigations',48,2),(141,'Midnight_Tale',32,2),(142,'Hyperfun',16,-1),(144,'Pixel_Peeker_Polka_-_faster',48,-1),(145,'Heroic_Age',16,1),
 (146,'Wholesome',48,1),(147,'Merry_Go',48,0),(149,'Carefree',16,0),(150,'Hidden_Agenda',16,2),(152,'Fanfare_for_Space',32,1),(153,'Sneaky_Snitch',16,1),(154,'Ibn_Al-Noor',16,2)]
D2={4:2,59:2,126:3,139:3,152:3}
D3={4:('Lightless_Dawn',16,3),59:('Comic_Hero',32,-1),126:('Fanfare_for_Space',16,1),139:('Gaslamp_Funworks',48,1),152:('Fanfare_for_Space',32,1)}
SC=[x for x in SC if x[0]!=152]+[(152,'Hidden_Agenda',24,2)];SC.sort()
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    # the show without words after line 143 gets its own burst
    if i<=143 and (n+1>=len(SC) or SC[n+1][0]>143) and A(144)-B(143)>1.6: c=B(143)+.1; cue(m,a,c,ss=ss,g=g,fi=.03,fo=.05); m,ss,g='Heroic_Age',0,4; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
