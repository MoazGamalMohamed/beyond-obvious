# case 16 (Mary Anning, the sleeper in the cliff, Tray, Cuvier): effects on every move + music scene by scene.   python ep16/sound.py TL.json VOICEDIR   (run inside ep16/)
# The voice of this case: stone and tide. A small hammer on rock, bones that ring like a xylophone, a huge slow breath behind the wall, surf, a dog's paws.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def D(i): return B(i)-A(i)
def tap(t,n=3,st=.22,g=.4,p=0): [(put(clack(1.25+.08*(i%2)),t+i*st,g,p),put(bell(2349,.16,18),t+i*st,g*.3,p)) for i in range(n)]      # her hammer on rock
def bone(t,f=880,g=.36,p=0): put(bell(f,.22,16),t,g,p);put(clack(1.4),t,g*.5,p)                                                       # one bone, like a xylophone bar
def bones(t,n,d,g=.34,f=523.3): [bone(t+i*d/n,f*2**([0,2,4,7,9,12,14,16,19,21][i%10]/12),g,-.6+1.2*i/max(1,n-1)) for i in range(n)]
def breath(t,d=1.8,g=.4): put(sweep(d*.45,[120,420],.9,[0,1,.6]),t,g);put(sweep(d*.55,[380,90],.9,[.6,1,0]),t+d*.45,g);put(chirp(62,48,d*.5,1.2),t+d*.45,g*.5)
def surf(t,d,g=.22):
    n=max(1,int(round(d/1.9)))
    for i in range(n): put(sweep(d/n,[500,2300,600],1.1,[.05,1,.1]),t+i*d/n,g,(-1)**i*.35)
def deep(t,d,g=.24): bubbles(t,d,g*.7);put(sweep(d,[300,520,280],.9),t,g*.6)
def rocks(t,d=.9,g=.5): put(chirp(130,48,d,1.8),t,g);[put(clack(.4+.12*(i%4)),t+i*d/9,g*(.9-.07*i),math.sin(i*3)*.6) for i in range(9)];put(sweep(d,[1400,300],1.2,[1,.4,0]),t,g*.6)
def paws(t,n=5,g=.26): [put(clack(1.9+.2*(i%2)),t+i*.09,g,(-1)**i*.2) for i in range(n)]
def bark(t,n=2,g=.4,f=420): [(put(chirp(f*1.5,f*.8,.09,6),t+i*.2,g),put(sweep(.09,[1800,700],.8,[1,.4,0]),t+i*.2,g*.7)) for i in range(n)]
def whine(t,g=.2): put(chirp(700,980,.25,2),t,g);put(chirp(980,620,.35,2),t+.24,g)
def reed(t,n=5,d=.7,g=.26): [put(sweep(.1,[3600,1700],.45,[0,1,0]),t+i*d/n,g*(.7+.3*(i%2)),-.3+.6*i/max(1,n-1)) for i in range(n)]
def rub(t,n=5,g=.3): [put(sweep(.11,[1400,700,1400],.8,[0,1,0]),t+i*.12,g,(-1)**i*.2) for i in range(n)]
def coins(t,n=5,g=.24): [put(bell(2093+260*(i%3),.3,11),t+i*.07,g,(-1)**i*.4) for i in range(n)]
def gull(t,g=.14,p=0): [put(chirp(1500,980,.16,3),t+i*.21,g*(1-.2*i),p) for i in range(3)]
def lampon(t,g=.4): put(clack(1.5),t,g);put(sweep(.4,[300,2200],.4),t,g*.4)
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def whoosh(t,g=.34,d=.5): put(sweep(d,[400,2600,700],.8),t,g)
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def sad(t,g=.24): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def fire(t,d,g=.3): put(sweep(d,[500,900,600],1.4),t,g*.8);[put(clack(2.2+.2*(i%3)),t+i*.11+.03*math.sin(i*7),g*.7,math.sin(i*2)*.6) for i in range(int(d/.11))]
def crowdup(t,g=.3): put(chirp(300,700,.4,2),t,g*.6);crowd(t,.9,g)
def clap(t,d,g=.24): [put(sweep(.05,[2600,1500],.9,[1,.4,0]),t+i*.047+.012*math.sin(i*5),g*(.6+.4*math.sin(i*2.1)**2),math.sin(i*1.7)*.8) for i in range(int(d/.047))]
def ping(t,g=.26,p=0): put(bell(1318.5,.5,7),t,g,p);put(bell(1975.5,.5,7),t+.09,g*.8,p)
def rise(t,d,g=.3): put(sweep(d,[300,1700],.5,[.1,1]),t,g)
def warm(t,d,g=.34,f=(196,246.9,293.7,392)): put(pad(list(f),d,.4,.8),t,g)
def stamp(t,g=.7): put(impact(),t,g);put(clack(.42),t,g*.9);put(thump(130,60,.2,14),t,g*.8)
def gavel(t,g=.6): put(clack(.5),t,g);put(clack(.5),t+.24,g);put(thump(150,80,.14,16),t+.24,g*.7)

# ===== scene 1: the eye in the cliff
breath(A(0),1.9,.44);tap(A(0)+.05,2,.3,.24);t=C(0,3);big(t,.6);sting(t+.05,.5)
put(boing(.35,520),A(1),.3);t=C(1,3);rise(t,.8,.3);put(boing(.3,440),t+.5,.24)
tick(A(2),3,.34,.24);t=C(2,2);put(clack(.42),t,.5);breath(t+.2,B(2)-t,.4)
t=C(3,1);[bone(t+i*.09,1318+90*(i%3),.3,-.6+.13*i) for i in range(9)];t=C(3,2);[bone(t+i*.06,1568+80*(i%4),.24,-.7+.1*i) for i in range(14)];sting(t+.2,.24)
[put(sweep(.12,[3800,6400],.4,[0,1,.2,0]),A(4)+.1+i*.13,.24,-.5+.12*i) for i in range(8)];t=C(4,2);[(put(bell(3136,.5,8),t+.1+i*.16,.24,(-1)**i*.4),put(clack(1.8),t+.1+i*.16,.3)) for i in range(4)]
[put(sweep(.1,[5200,3400],.6,[0,1,0]),A(5)+.05+i*.13,.2,(-1)**i*.6) for i in range(int((C(5,3)-A(5))/.13))];sting(C(5,3),.4)
[put(sweep(.1,[5200,3400],.6,[0,1,0]),A(6)+.05+i*.14,.16,(-1)**i*.4) for i in range(5)];t=C(6,3);[put(boing(.16,420+30*(i%2)),t+i*.22,.24) for i in range(3)];steps(t+.8,8,.09,.24,1.2)
breath(A(7),1.6,.5);t=C(7,4);[put(clack(1.5-.08*i),t+i*.16,.34) for i in range(9)];put(chirp(500,120,1.2,1.4),t+.3,.24)
put(pad([146.8,174.6,220],D(8),.4,.8),A(8),.34);t=C(8,4);[(put(clack(.6),t+.1+i*.28,.4,(-1)**i*.5)) for i in range(4)];put(sweep(.3,[2400,500],.8),B(8)-.35,.3)
gulp(A(9)+.3,.6);coins(A(9)+.7,3,.2);put(boing(.3,440),W(9,2),.24)
steps(A(10),4,.3,.36,.7);t=C(10,3);lampon(t-.1,.4);put(boing(.3,520),t+.1,.24);[bone(t+.2+i*.09,784*2**(i/12),.24,-.6+.11*i) for i in range(12)]
[tick(A(11),4,.4,.24)];t=C(11,3);sting(t,.5);tap(t+.3,2,.3,.4)
stamp(B(11)+.18,.8);chime(B(11)+.3,(293.7,440,587.3,880),.34);surf(B(11)+.5,2.0,.3)
# ===== scene 2: the girl with the hammer
surf(A(12),D(12),.4);gull(A(12)+.3,.2,.5);t=C(12,4);whoosh(t-.1,.44,.7);[flap(t+.5+i*.4,4,.24) for i in range(3)]
big(A(13)-.02,.5);t=C(13,2);tap(t+.05,3,.2,.5)
put(boing(.3,520),A(14),.3);put(pop(560),A(14)+.2,.4);t=C(14,2);put(sweep(.2,[1800,300],.8),t,.34);splat(t+.2,.5);put(boing(.35,300),t+.4,.3)
warm(A(15),C(15,3)-A(15),.34);tap(A(15)+.3,3,.4,.24);t=C(15,3);put(pad([146.8,174.6,220],C(15,5)-t,.3,.7),t,.4);t=C(15,5);[(paper(t+.05+i*.17,.34,(-1)**i*.4),put(clack(.6),t+.15+i*.17,.24)) for i in range(int((B(15)-t)/.18))]
tap(A(16)+.1,3,.26,.4);t=C(16,1);[put(pop(420+80*i),t+.1+i*.2,.34,-.5+.25*i) for i in range(5)];t=C(16,5);coins(t,6,.34);put(bell(1568,.8,6),t+.5,.24)
[put(pop(300+70*i),A(17)+.05+i*.22,.44,[-.7,.7,-.4,.4,0,.6][i%6]) for i in range(int(D(17)/.23))];put(chirp(300,520,.3,3),B(17)-.35,.24)
t=C(18,2);[(put(pop(440+40*i),t+i*.12,.34,-.6+.2*i)) for i in range(7)];tap(t+.5,4,.18,.4)
put(boing(.35,480),A(19),.3);chime(A(19)+.2,(784,987.8,1318.5),.24);[put(sweep(.12,[900,2000],.5,[0,1,0]),A(19)+.5+i*.14,.2) for i in range(4)]
bite(A(20)+.02,1,.2,.6);put(clack(1.0),A(20)+.05,.7);put(bell(2637,.5,9),A(20)+.06,.4);t=C(20,3);put(clack(.42),t,.5);put(thump(120,60,.2,14),t+.2,.4)
chime(A(21)+.1,(659.3,880,1174.7),.24);t=C(21,2);deep(t,B(21)-t,.44);put(pad([196,293.7,440],B(21)-t+.2,.3,.8),t,.34)
put(boing(.3,440),A(22)+.05,.3);t=C(22,2);put(chirp(200,90,.8,2),t,.3);rocks(t+.2,.8,.4)
put(sweep(C(23,3)-A(23),[300,900],.7),A(23),.3);t=C(23,3);surf(t,1.2,.6);big(t+.1,.5);deep(t+.7,B(23)-t-.6,.44)
put(boing(.3,520),A(24),.24);t=C(24,1);bubbles(t,1,.3);put(chirp(300,620,.2,4),t+.4,.24);put(boing(.25,360),t+.7,.24)
put(pad([174.6,220,261.6],D(25)+.2,.4,.8),A(25),.34);put(sweep(D(25)-.2,[900,200],.6),A(25)+.1,.34);put(thump(110,55,.25,10),B(25)-.25,.5)
[(put(thump(120-8*i,60,.2,13),W(26,i)-.02,.6),put(sweep(.25,[900,250],1.0),W(26,i)-.04,.4)) for i in range(5)]
tick(A(27),5,.24,.24);t=C(27,2);[bone(t+.1+i*.12,523.3*2**([0,3,7,10,12,15][i]/12),.4,-.5+.2*i) for i in range(6)];big(t+.85,.4)
put(sweep(.3,[600,1800],.6),A(28)+.1,.3);t=C(28,3);put(clack(.8),t,.6);put(clack(.8),t+.25,.5);put(chirp(280,160,.4,3),t+.6,.24)
drip(A(29)+.1,.4);chime(A(29)+.2,(1046.5,1318.5,1568),.24);t=C(29,3);purr(t,659.3,.4);put(bell(1046.5,1.4,3),t+.3,.3)
put(clack(.6),A(30),.34);put(sweep(.25,[1800,600],.7),A(30)+.2,.3);t=C(30,2);put(pad([220,277.2,329.6],B(30)-t+.2,.3,.8),t,.36);stars(t+.2,4,.9,.12)
# ===== scene 3: a head without a body
steps(A(31),3,.3,.4,.8);t=C(31,2);rocks(t,.6,.5);put(boing(.4,300),t+.1,.34);bone(t+.6,440,.5)
put(clack(.42),A(32),.4);rise(A(32)+.2,C(32,3)-A(32),.24);t=C(32,3);[bone(t+i*.08,392*2**(i/12),.4,-.6+.12*i) for i in range(11)];big(t+.95,.34)
put(chirp(320,520,.3,3),A(33)+.1,.24);t=C(33,2);rocks(t,1.0,.44);put(clack(.42),t+.9,.5)
put(pad([146.8,174.6,220],D(34),.3,.7),A(34),.34);t=C(34,3);[(put(clack(.6),t+i*.32,.6,-.6+.6*i),put(thump(150,80,.2,14),t+i*.32,.44,-.6+.6*i)) for i in range(3)]
[(put(sweep(.2,[900,2800],.6),t-.03,.44,p),put(pop(f),t+.12,.44,p)) for t,p,f in ((C(35,2),-.5,440),(C(35,4),0,560),(C(35,6),.5,330))];fire(C(35,6)+.1,.5,.3)
crowdup(A(36),.3);big(C(36,2)-.02,.44);fire(C(36,2)+.1,.7,.44)
tap(A(37),int((C(37,3)-A(37))/.2),.2,.4);[put(sweep(.12,[2000,900],.6,[0,1,0]),A(37)+.1+i*.4,.2) for i in range(4)];t=C(37,3);put(chirp(420,180,.7,2),t,.34);put(clack(.42),t+.6,.4)
surf(A(38),1.0,.6);t=C(38,2);rocks(t,1.3,.7);bite(t+.1,3,.24,.44)
put(chirp(500,900,.2,4),A(39)+.05,.34);t=C(39,3);[bone(t+i*.07,440*2**([0,2,4,5,7,9,11,12][i%8]/12),.4,-.5+.14*i) for i in range(8)];big(t+.5,.44)
breath(A(40),C(40,2)-A(40)+.4,.4);t=C(40,2);[put(chirp(150,90,.35,3),t+.1+i*.4,.4) for i in range(2)];put(boing(.3,440),t+.9,.24)
tap(A(41)-.02,3,.16,.6);rub(C(41,1),4,.5);t=C(41,2);put(bell(784,1.4,3),t,.34);tick(t+.2,3,.24,.24)
[tap(A(42)+.05+i*.4,2,.14,.36,(-1)**i*.4) for i in range(int((C(42,3)-A(42))/.4))];t=C(42,3);bones(t,14,.9,.44,392);big(t+.9,.6)
put(pad([146.8,220,293.7,440],D(43)+.3,.4,.8),A(43),.44);t=C(43,2);[(lampon(t+i*.24,.5),put(bell(392*2**([0,4,7,12,16][i]/12),.9,4),t+i*.24,.34,-.6+.3*i)) for i in range(5)]
put(boing(.35,560),A(44)+.1,.3);t=C(44,1);[(put(pop(420+120*i),t+.1+i*.3,.5),splat(t+.12+i*.3,.24)) for i in range(2)]
steps(A(45),3,.26,.4,.8);coins(A(45)+.8,8,.36);t=C(45,4);[bite(t+.1+i*.5,2,.16,.3) for i in range(int((B(45)-t)/.5))]
put(sweep(.3,[400,2600],.6),A(46),.4);sting(A(46)+.3,.4);bite(W(46,2),2,.16,.4)
[(coins(A(47)+.05+i*.2,1,.4),put(pop(360+60*i),A(47)+.13+i*.2,.34,-.5+.2*i)) for i in range(int((C(47,2)-A(47)+.4)/.2))];purr(B(47)-.5,523.3,.3)
# ===== scene 4: the sleeper talks, the three suspects
breath(A(48)-.1,1.4,.5);[put(boing(.12,520+40*(i%2)),A(48)+.2+i*.17,.24) for i in range(5)];put(chirp(90,170,.5,2),W(48,1),.4)
put(sweep(.3,[500,3200],.7),A(49)-.03,.5);sting(A(49)+.1,.5);put(boing(.35,600),W(49,1),.34)
put(thump(100,60,.2,12),A(50),.4);t=C(50,2);breath(t,1.0,.4);t=C(50,4);put(clack(.5),t,.4);tick(t+.1,4,.2,.34)
[put(clack(1.7),A(51)+.05+i*.06,.26,math.sin(i)*.5) for i in range(int(D(51)/.06))];rise(A(51),D(51),.24);big(B(51)-.15,.5)
sad(A(52),.34);put(chirp(240,90,.7,2),W(52,1),.34)
put(boing(.25,420),A(53),.24);put(clack(1.1),A(53)+.3,.3);t=C(53,3);bones(t,7,.6,.4);put(clack(.42),W(53,5),.5)
gavel(A(54)-.02,.6);t=C(54,2);bite(t,2,.2,.6);t=C(54,3);paper(t,.6);[paper(t+.15+i*.12,.34,(-1)**i*.5) for i in range(3)]
steps(A(55)+.3,5,.16,.36,.7);t=C(55,4);[(put(sweep(.35,[600,1900,500],.8),t+.05+i*.4,.4,(-1)**i*.4)) for i in range(int((B(55)-t)/.4))];bubbles(t,B(55)-t,.3)
put(boing(.3,260),A(56),.34);put(thump(90,50,.25,10),A(56)+.35,.5);t=C(56,3);whoosh(t,.44,.8);bubbles(t,B(56)-t,.44)
gavel(A(57)-.02,.6);t=C(57,2);splat(t,.44);bubbles(t+.1,.9,.44);drip(t+.3,.4)
[put(pop(500+60*i),C(58,2)+.05+i*.14,.3,-.3+.2*i) for i in range(4)];t=C(58,6)-.2;put(sweep(.5,[2600,700],.9,[.2,1,0]),t,.4);put(boing(.3,440),t+.3,.3)
deep(A(59),C(59,3)-A(59),.4);rise(A(59)+.2,C(59,3)-A(59)-.2,.34);t=C(59,3);surf(t,.8,.6);put(sweep(.6,[2400,500],1.0,[1,.5,0]),t+.1,.5)
[put(chirp(1800+200*(i%2),2700,.09,6),A(60)+.1+i*.13,.24,(-1)**i*.3) for i in range(5)];surf(A(60)+.2,.8,.4);t=C(60,2);chime(t+.1,(784,1174.7,1568),.3);put(bell(2093,.6,7),W(60,3),.24)
rise(A(61),C(61,2)-A(61),.34);big(A(61),.24);t=C(61,2);fire(t,.6,.24);put(boing(.3,520),t+.4,.24);put(sweep(.5,[1200,300],.9,[1,.3,0]),B(61)-.3,.24)
deep(A(62),C(62,2)-A(62),.4);t=C(62,2);put(boing(.25,560),t,.3);splat(t+.3,.3);hissfx(t+.5,.5,.4)
[(put(clack(.42),A(63)+.1+i*.3,.6,-.5+.5*i),put(sweep(.2,[1800,500],.7),A(63)+.12+i*.3,.3)) for i in range(3)];t=C(63,3);big(t,.6);stars(t+.2,5,1.0,.12)
surf(A(64),C(64,2)-A(64),.4);t=C(64,2);[put(thump(80,42,.35,7),t+.1+i*.5,.7) for i in range(int((B(64)-t)/.5))];put(chirp(180,420,.8,1.6),t+.3,.3)
t=C(65,1);stamp(t,.6);chime(t+.1,(392,523.3,659.3,784),.34);t=C(65,3);bubbles(t,.4,.3);put(pop(440),t,.4,-.4);put(pop(620),W(65,4),.44,.4)
put(boing(.3,640),A(66),.34);t=C(66,3);big(t,.5);purr(t+.1,784,.4);clap(t+.3,.7,.24)
put(chirp(170,90,.4,3),A(67)+.1,.4);t=C(67,2);put(chirp(90,60,.7,2),t+.1,.4);[drip(t+.2+i*.25,.24,(-1)**i*.4) for i in range(3)];put(boing(.3,300),B(67)-.4,.3)
# ===== scene 5: the bones talk
whoosh(A(68),.34);t=C(68,3);bones(t,6,.5,.4);put(clack(.42),t+.6,.4);tick(t+.7,2,.2,.2)
put(clack(1.1),A(69)+.1,.34);t=C(69,1);put(bell(1174.7,1.0,5),t+.1,.4);put(clack(1.6),t+.12,.5);put(bell(1174.7,.6,7),W(69,2),.24)
warm(A(70),D(70),.3,(220,329.6,440));t=C(70,2);stars(t,8,B(70)-t,.16,1568)
put(sweep(D(71),[600,160],.8),A(71),.44);bubbles(A(71)+.3,D(71)-.3,.24);put(pad([98,146.8,174.6],D(71),.4,.8),A(71),.34)
put(clack(1.1),A(72)+.05,.24);t=C(72,2);[bone(t+.02+i*.075,659.3*2**([0,2,4,5,7,9,11,12,14,16,17,19][i]/12),.36,math.sin(i*.52)*.6) for i in range(12)]
put(boing(.3,560),A(73),.3);t=C(73,3);chime(t+.1,(987.8,1318.5,1975.5),.3);put(clack(1.5),t+.05,.34)
[put(sweep(.1,[4200,6800],.4,[0,1,0]),A(74)+.1+i*.13,.24,-.4+.1*i) for i in range(8)];t=C(74,2);[put(boing(.13,480+60*(i%3)),t+.05+i*.2,.26,(-1)**i*.4) for i in range(3)];bite(B(74)-.35,1,.2,.6)
put(chirp(160,90,.5,2),A(75)+.1,.3);put(clack(.6),C(75,2),.4);gulp(C(75,2)+.2,.6)
put(boing(.35,480),A(76),.3);t=C(76,4);[put(clack(1.4-.04*i),t+i*.09,.3) for i in range(int((B(76)-t)/.09))]
[put(pop(600+50*(i%4)),A(77)+.05+i*.09,.3,math.sin(i*2)*.6) for i in range(8)];t=C(77,2);bones(t,6,.6,.36,659.3)
put(chirp(120,200,.4,2),A(78)+.1,.34);t=C(78,3);put(boing(.4,240),t,.3);[drip(t+.2+i*.2,.24,(-1)**i*.3) for i in range(3)]
put(pop(480),A(79)+.2,.4);t=C(79,4);rise(t,.7,.34);tap(t+.8,1,.2,.6)
tick(A(80),4,.36,.3);put(boing(.3,520),C(80,3),.24);tap(B(80)-.12,1,.2,.8);put(clack(.42),B(80)-.05,.5)
[put(pop(520+70*(i%4)),A(81)+.1+i*.1,.36,math.sin(i*2)*.6) for i in range(8)];big(A(81),.4);t=C(81,3);bones(t,5,.5,.36,523.3)
reed(A(82),4,.5,.36);put(clack(.42),C(82,1),.5);put(pad([146.8,174.6,220],B(82)-C(82,1)+.2,.2,.7),C(82,1),.4)
put(boing(.35,220),A(83),.34);t=C(83,3);put(chirp(110,70,.5,2),t,.4);put(sweep(.4,[900,300],.8),t+.2,.24)
purr(A(84),659.3,.34);t=C(84,2);sting(t,.6);put(boing(.5,200),t+.4,.34)
big(A(85),.44);t=C(85,2);paper(t,.4);[put(pop(440+60*i),t+.2+i*.17,.3,-.4+.2*i) for i in range(5)];chime(B(85)-.2,(784,987.8,1318.5),.24)
put(chirp(700,420,.4,3),A(86),.34);put(sweep(.07,[900,1800],.6,[0,1,0]),W(86,1),.44);put(bell(196,1.0,4),C(86,2)+.1,.34);rub(C(86,2)+.4,6,.34)
# ===== scene 6: ink from another age
drip(A(87),.5);t=C(87,2);put(sweep(.3,[600,2000],.6),t,.34);big(t+.1,.4)
deep(A(88),D(88),.44);put(sweep(.5,[1800,300],1.1,[1,.6,0]),C(88,2),.5);[put(boing(.12,360+40*(i%3)),A(88)+.2+i*.2,.2) for i in range(4)]
[drip(A(89)+.1+i*.22,.5,(-1)**i*.3) for i in range(5)];t=C(89,2);put(sweep(.7,[500,1800,400],.9),t,.4);chime(t+.4,(523.3,659.3,880),.3)
reed(A(90),int(D(90)/.14),D(90)-.1,.44)
warm(A(91),C(91,2)-A(91),.3);t=C(91,2);big(t,.4);tick(t+.2,3,.2,.24);bubbles(t+.4,.8,.3)
chime(A(92)+.05,(784,1174.7,1568),.3);put(sweep(.1,[2600,5200],.5),W(92,2),.4)
put(boing(.35,520),A(93),.3);reed(A(93)+.4,4,.5,.4);splat(B(93)-.25,.5)
# ===== scene 7: the guard with four legs
bark(A(94)-.02,2,.6);t=C(94,2);paws(t,6,.4);put(clack(.42),W(94,4),.5)
bark(A(95),1,.5,480);big(A(95)+.1,.34);t=C(95,2);paws(t,5,.34);t=C(95,4);bone(t+.05,523.3,.5);put(thump(110,60,.2,12),t+.1,.4)
tap(A(96)+.1,2,.2,.3);bone(C(96,2),784,.5);t=C(96,3);put(pad([174.6,220,261.6,329.6],B(96)-t+.2,.3,.8),t,.36);rainfx(t+.8,max(.4,B(96)-t-.8),.3)
put(boing(.3,480),A(97),.24);put(clack(.42),C(97,1),.4);t=C(97,3);whine(t+.1,.24);gulp(t+.7,.5)
[put(boing(.1,300+20*(i%2)),A(98)+.1+i*.11,.2) for i in range(int(D(98)/.12))];whine(B(98)-.5,.34)
# ===== scene 8: the impossible neck
[put(clack(1.3),A(99)+.08*i,.24) for i in range(int((C(99,2)-A(99))/.08))];t=C(99,2);put(sweep(.4,[400,2400],.6),t-.1,.44);big(t+.1,.54)
[(whoosh(t,.44,.35),steps(t+.05,5,.09,.34,1.0),put(bell(f,.4,8),t,.3)) for t,f in ((A(100),523.3),(C(100,2),659.3),(C(100,4),784))]
steps(A(101),int(D(101)/.12),.12,.3,1.1);put(chirp(300,1500,D(101),1.4),A(101),.2);put(bell(2349,.8,7),B(101)-.1,.3)
t=C(102,2);[bone(A(102)+.04+i*(C(102,3)-A(102))/35,330*2**(i/14),.32,-.7+.04*i) for i in range(35)];big(C(102,3),.44);[put(clack(1.8),C(102,3)+.1+i*.09,.24,(-1)**i*.3) for i in range(int((B(102)-C(102,3))/.09))]
[put(pop(420+60*i),A(103)+.1+i*.16,.3,-.5+.25*i) for i in range(5)];t=C(103,2);[bone(t+.05+i*.11,523.3*2**([0,2,4,5,7,9,11,12,14][i]/12),.4,-.5+.12*i) for i in range(9)]
hissfx(A(104),.7,.3);t=C(104,2);gulp(t,.8);put(boing(.4,260),t+.3,.34)
whoosh(A(105),.44,.9);flap(A(105)+.3,6,.34);t=C(105,4);put(clack(.5),t,.5);steps(t+.2,3,.24,.36,.7)
big(A(106),.34);[put(boing(.2,300+40*i),A(106)+.3+i*.2,.16) for i in range(2)];t=C(106,2);bones(t,7,.6,.4,440)
put(clack(.6),A(107),.4);rise(A(107)+.2,C(107,3)-A(107)-.2,.24);t=C(107,3);stamp(t+.12,.95);sting(t+.15,.4)
sting(A(108),.3);t=C(108,3);bite(t,3,.17,.6);put(chirp(300,160,.4,4),t-.1,.34)
put(clack(.5),A(109),.4);rocks(A(109)+.2,.5,.24);t=C(109,3);put(pad([146.8,220,293.7],B(109)-t+.2,.2,.8),t,.4);tap(t+.1,2,.24,.5)
put(pad([130.8,155.6,196],D(110),.4,.8),A(110),.4);t=C(110,2);surf(t,1.2,.7);put(sweep(.8,[2200,300],.8),t+.2,.4)
# ===== scene 9: the court of bones
put(bell(196,2.0,2),A(111),.4);steps(A(111)+.2,8,.2,.36,.6);t=C(111,4);gavel(t,.7)
put(clack(.42),A(112),.4);t=C(112,1);put(pop(400),t,.4,-.4);hissfx(W(112,4),.6,.34);crowdup(B(112)-.4,.3)
put(boing(.35,260),A(113),.34);put(clack(.42),W(113,2),.4)
[(put(clack(1.0),A(114)+.1+i*.13,.3,-.6+.1*i),put(bell(659.3+60*i,.3,9),A(114)+.1+i*.13,.16,-.6+.1*i)) for i in range(int(D(114)/.14))];rise(A(114),D(114),.24)
bone(A(115)+.05,440,.4);t=C(115,2);[(bone(t+i*.16,440*2**([2,4,5,7,9][i]/12),.5,-.4+.2*i),put(clack(.8),t+i*.16+.02,.44,-.4+.2*i)) for i in range(5)];chime(B(115)-.2,(659.3,880,1318.5),.3)
[(stamp(t,.44),put(sweep(.2,[2400,900],.6),t+.05,.34)) for t in (A(116)+.1,C(116,2)+.1,C(116,4)+.1)];chime(B(116)-.15,(784,987.8,1318.5),.24)
[put(pop(420+90*i),A(117)+.1+i*.22,.44,-.5+.25*i) for i in range(5)];t=C(117,4);breath(t,1.0,.3);put(boing(.4,220),t+.2,.24)
gavel(A(118)-.02,.6);t=C(118,2);big(t,.8);clap(t+.2,B(118)-t+.5,.34);crowdup(t+.1,.4)
sad(A(119),.3);t=C(119,2);paper(t,.6);put(sweep(.35,[5200,1800],.8,[1,.6,0]),t+.1,.5);paper(t+.45,.3)
put(clack(1.1),A(120),.4);purr(C(120,2),587.3,.34);put(bell(1568,.8,6),W(120,3),.24)
# ===== scene 10: the real crime
clap(A(121),C(121,3)-A(121),.34);chime(A(121)+.1,(784,987.8,1318.5),.24);t=C(121,3);put(sweep(.4,[2600,300],.8),t+.1,.3)
put(clack(.42),A(122),.5);windfx(A(122),D(122),.3);t=C(122,3);put(clack(.42),t,.5);sad(t+.5,.24)
lampon(A(123)+.05,.4);crowd(A(123)+.1,C(123,2)-A(123),.3);t=C(123,2);put(sweep(.5,[1800,300],.8),t,.34);put(pad([146.8,174.6,220],B(123)-t+.2,.2,.8),t,.4)
put(sweep(.3,[700,3000],.7),A(124)-.03,.44);t=C(124,2);sting(t,.7);[put(clack(.42),t+i*.4,.4) for i in range(2)]
coins(A(125)+.2,6,.34);bones(A(125)+.5,4,.5,.3);t=C(125,3);[reed(t+i*.6,4,.5,.44) for i in range(max(1,int((C(125,6)-t)/.6)))];t=C(125,5);[stamp(t+.05+i*.24,.34) for i in range(3)]
steps(A(126),4,.24,.34,.8);t=C(126,2);put(clack(.36),t+.05,.9);put(chirp(110,60,.6,2),t+.06,.5);put(clack(.7),t+.5,.4)
breath(A(127),1.2,.4);t=C(127,2);put(chirp(420,220,.6,2),t,.34);put(clack(.42),t+.6,.6);sad(t+.8,.24)
warm(A(128),D(128)+.2,.4,(146.8,220,293.7,370));surf(A(128)+.3,D(128),.3);t=C(128,4);tap(t+.1,3,.26,.5)
# ===== scene 11: the empty place
windfx(A(129),C(129,4)-A(129),.4);t=C(129,4);rocks(t,1.6,.8);put(impact(),t+.3,.7)
paws(A(130)+.1,5,.2);t=C(130,3);windfx(t,B(130)-t+.3,.36)
rainfx(A(131),C(131,2)-A(131),.34);t=C(131,2);tap(t+.3,2,.5,.44);warm(t,B(131)-t+.3,.34,(174.6,220,261.6))
put(pad([146.8,220,293.7],D(132)+.3,.4,.9),A(132),.36);breath(A(132)+.4,2.0,.4)
# ===== scene 12: where did they all go?
put(pad([146.8,174.6,233.1],D(133),.4,.8),A(133),.34);t=C(133,1);[(put(pop(620-60*i),t+.15+i*.35,.4,(-1)**i*.5),put(sweep(.3,[2200,500],.6),t+.15+i*.35,.24)) for i in range(int((B(133)-t)/.36))]
put(boing(.3,560),A(134),.3);bubbles(A(134)+.2,D(134)-.2,.36);[put(pop(500+80*i),C(134,3)+i*.14,.3) for i in range(3)]
surf(A(135),C(135,5)-A(135),.44);gull(A(135)+.4,.2,.5);[drip(A(135)+.6+i*.4,.3,(-1)**i*.5) for i in range(4)];t=C(135,5);splat(t+.1,.5);put(boing(.35,260),t+.4,.3)
put(clack(.42),A(136),.4);t=C(136,3);put(sweep(1.4,[1200,200],.7),t,.4);put(pad([130.8,155.6,196],B(136)-t+.2,.3,.9),t,.44)
sting(A(137),.5);t=C(137,3);[(put(pop(660-30*i),t+.04+i*.11,.36,-.6+.4*(i%4)),put(bell(1318-60*i,.3,9),t+.04+i*.11,.14)) for i in range(12)]
big(A(138),.5);deep(A(138),C(138,3)-A(138),.34);t=C(138,3);rocks(t,.9,.5);put(bell(147,2.0,1.6),t+.4,.4)
warm(A(139),C(139,4)-A(139)+.2,.4);chime(A(139)+.3,(587.3,740,880,1174.7),.24);t=C(139,4);[put(clack(.7+.05*i),t+.1+i*.12,.34,-.4+.1*i) for i in range(int((B(139)-t)/.13))]
# ===== scene 13: the first picture of a lost sea
rub(A(140)+.1,6,.34);reed(A(140)+.5,4,.6,.24);t=C(140,3);big(t,.54);stars(t+.2,6,1.0,.12)
put(boing(.35,220),A(141),.34);t=C(141,2);bite(t+.05,3,.2,.6);bubbles(t+.3,.6,.3)
[(paper(A(142)+.05+i*.16,.44,-.6+.4*(i%4)),coins(A(142)+.12+i*.16,1,.3)) for i in range(4)];t=C(142,2);coins(t,12,.4);purr(t+.7,587.3,.34)
chime(A(143)+.05,(659.3,784,987.8),.24);t=C(143,3);put(pop(420),t,.44);put(bell(1046.5,.8,5),t+.1,.34);put(boing(.25,480),t+.35,.24)
# ===== scene 14: the statue
put(chirp(330,330,.16,3),A(144)+.2,.3);put(chirp(392,392,.2,3),A(144)+.4,.3);t=C(144,1);warm(t,B(144)-t,.34);crowd(t,B(144)-t,.24)
put(chirp(200,90,.6,2),A(145)+.05,.34);bite(C(145,3)-.05,2,.2,.4);put(boing(.3,240),B(145)-.35,.3)
put(pop(520),A(146)+.1,.44);t=C(146,2);[(put(sweep(.09,[1600,3000],.6,[0,1,0]),t+.05+i*.13,.3,-.6+.12*i),put(bell(523.3*2**(i/12),.4,8),t+.05+i*.13,.24,-.6+.12*i)) for i in range(11)];t=C(146,6);put(clack(.42),t,.6);sting(t+.1,.24)
put(pad([174.6,220,261.6,349.2],D(147)+.6,.4,.9),A(147),.44);t=C(147,2);whoosh(t,.54,.7);big(t+.3,.8);clap(t+.6,1.6,.3)
paws(A(148)+.1,5,.24);t=C(148,3);bark(t+.4,2,.4);purr(t+.1,784,.4)
warm(A(149),D(149)+.4,.44,(196,246.9,293.7,392));surf(A(149)+.2,D(149),.3);bark(B(149)+.02,1,.24)
# ===== scene 15: her full name
put(sweep(.25,[1800,300],.8),A(150)+.1,.3);put(impact(),A(150)+.32,.9);put(clack(.42),A(150)+.32,.8);t=C(150,2);sting(t,.34);t=C(150,4);big(t,.6);deep(t+.2,B(150)-t,.4)
rub(A(151)+.05,5,.4);t=C(151,2);big(t,.8);clap(t+.4,1.2,.24);tap(W(151,3),2,.2,.44)
breath(A(152),2.0,.44);t=C(152,2);put(bell(880,1.8,2.4),t,.34);lampon(t+.2,.34)
[put(pop(420+50*i),A(153)+.1+i*.1,.3,math.sin(i*.8)*.6) for i in range(8)];t=C(153,2);paper(t,.5);put(sweep(.4,[600,2400],.5),t+.2,.34);chime(t+.5,(587.3,880,1174.7),.3)
put(boing(.25,520),A(154),.24);drip(A(154)+.2,.4)
breath(A(155),.9,.24);t=C(155,1);tap(t,1,.2,.6);big(t+.1,.5);[put(pop(560+60*(i%4)),t+.2+i*.12,.3,math.sin(i*2)*.6) for i in range(8)]
put(sweep(.3,[900,2600],.6),A(156),.4);big(C(156,2),.44);[put(boing(.14,480+80*i),C(156,2)+.3+i*.15,.24,-.4+.4*i) for i in range(3)];t=C(156,5);put(pop(420),t,.5);tick(t+.15,3,.25,.24)
reed(A(157)+.05,4,.5,.4);t=C(157,2);put(boing(.35,560),t,.34);purr(t+.2,784,.34)
[ping(A(158)+.1+i*.3,.34,math.sin(i*2)*.6) for i in range(int(D(158)/.31))]
sting(A(159)+.05,.4);t=C(159,3);put(pop(360),t,.4);lampon(t+.02,.4);t=C(159,5);zap(t,.5,.4);[(put(boing(.16,360+70*(i%3)),t+.1+i*.2,.36,(-1)**i*.4)) for i in range(5)]
put(boing(.3,520),A(160),.24);[put(boing(.13,330+60*(i%2)),A(160)+.5+i*.25,.2,.4) for i in range(int((D(160)-.5)/.25))]
t=C(161,2);put(clack(1.8),t,.5);zap(t+.04,.6,.6);put(boing(.3,330),t+.3,.4);t=C(161,3);put(clack(.5),t+.1,.5);put(chirp(330,240,.5,3),t+.2,.24)
windfx(A(162),D(162),.24);stars(A(162),6,D(162),.14);t=C(162,3);sting(t,.4);tap(t+.25,2,.3,.44)
breath(A(163)-.1,1.6,.4);t=C(163,2);[put(thump(110-6*i,55,.24,10),t+.1+i*.3,.44) for i in range(4)];breath(B(163)-.2,2.0,.5);lampon(B(163)+.9,.3)

# ===== music
SC=[(0,'Lightless_Dawn',0,3),(1,'Sneaky_Snitch',0,1),(2,'Hidden_Agenda',0,2),(3,'Run_Amok',0,0),(5,'Midnight_Tale',0,2),(6,'Scheming_Weasel_faster',0,-1),(7,'Dream_Catcher',0,2),(8,'Investigations',0,2),(9,'Quirky_Dog',0,0),(10,'Spy_Glass',0,2),(11,'Heroic_Age',0,1),
 (12,'Pamgaea',0,1),(13,'Carefree',0,0),(14,'Fluffing_a_Duck',0,0),(15,'Bittersweet',0,2),(16,'The_Builder',0,1),(17,'Merry_Go',0,0),(19,'Hyperfun',0,-1),(20,'Comic_Hero',0,-1),(21,'Floating_Cities',0,2),(22,'Spy_Glass',32,2),(23,'Secret_of_Tiki_Island',0,1),(24,'Monkeys_Spinning_Monkeys',0,0),
 (25,'Dream_Catcher',32,2),(28,'Quirky_Dog',32,0),(29,'Fairytale_Waltz',0,1),
 (31,'Gaslamp_Funworks',0,1),(32,'Investigations',32,2),(35,'Hidden_Agenda',32,2),(36,'Fluffing_a_Duck',32,0),(37,'The_Builder',32,1),(38,'Lightless_Dawn',32,3),(39,'Heroic_Age',32,1),(40,'Sneaky_Snitch',32,1),(41,'Pixel_Peeker_Polka_-_faster',0,-1),(43,'Fanfare_for_Space',0,1),(44,'Carefree',32,0),(45,'Merry_Go',32,0),(46,'Run_Amok',32,0),
 (48,'Sneaky_Adventure',0,1),(49,'Scheming_Weasel_faster',32,-1),(51,'Magic_Escape_Room',0,1),(52,'Quirky_Dog',48,0),(53,'Investigations',48,2),(54,'Hyperfun',32,-1),(56,'Secret_of_Tiki_Island',32,1),(57,'Merry_Go',48,0),(59,'Pamgaea',32,1),(60,'Monkeys_Spinning_Monkeys',32,0),(61,'Run_Amok',48,0),(62,'Fluffing_a_Duck',48,0),(63,'Heroic_Age',48,1),(65,'Fanfare_for_Space',16,1),(66,'Comic_Hero',32,-1),
 (68,'The_Builder',48,1),(70,'Dreamy_Flashback',0,1),(71,'Dream_Catcher',48,2),(72,'Magic_Escape_Room',32,1),(73,'Carefree',48,0),(74,'Sneaky_Snitch',48,1),(76,'Quirky_Dog',16,0),(77,'Spy_Glass',48,2),(78,'Fluffing_a_Duck',16,0),(79,'Sneaky_Adventure',32,1),(81,'Investigations',16,2),(83,'Scheming_Weasel_faster',48,-1),(84,'Comic_Hero',48,-1),(85,'Pixel_Peeker_Polka_-_faster',32,-1),
 (87,'Enchanted_Valley',0,2),(89,'Magic_Escape_Room',16,1),(90,'Fairytale_Waltz',32,1),(92,'Merry_Go',16,0),(93,'Run_Amok',16,0),
 (94,'Hyperfun',48,-1),(96,'Wholesome',0,1),(97,'Monkeys_Spinning_Monkeys',48,0),
 (99,'Pamgaea',48,1),(100,'Pixel_Peeker_Polka_-_faster',48,-1),(102,'Heroic_Age',16,1),(104,'Quirky_Dog',8,0),(105,'Gaslamp_Funworks',32,1),(107,'Hidden_Agenda',16,2),(108,'Scheming_Weasel_faster',16,-1),(109,'Lightless_Dawn',16,3),
 (111,'Spy_Glass',16,2),(113,'Fluffing_a_Duck',8,0),(114,'Sneaky_Adventure',48,1),(116,'The_Builder',16,1),(117,'Carefree',16,0),(118,'Fanfare_for_Space',32,1),(119,'Gaslamp_Funworks',48,1),
 (121,'Monkeys_Spinning_Monkeys',16,0),(122,'Bittersweet',32,2),(124,'Hidden_Agenda',48,2),(125,'Midnight_Tale',32,2),(127,'Bittersweet',16,2),(128,'Heroic_Age',0,1),
 (129,'Lightless_Dawn',48,3),(130,'Bittersweet',48,2),(131,'Wholesome',32,1),(132,'Dream_Catcher',16,2),
 (133,'Midnight_Tale',16,2),(134,'Hyperfun',16,-1),(135,'Secret_of_Tiki_Island',16,1),(136,'Lightless_Dawn',8,3),(138,'Floating_Cities',32,2),(139,'Wholesome',16,1),
 (140,'Enchanted_Valley',32,2),(141,'Comic_Hero',16,-1),(142,'Fairytale_Waltz',16,1),(143,'Carefree',8,0),
 (144,'Gaslamp_Funworks',16,1),(145,'Quirky_Dog',24,0),(146,'Magic_Escape_Room',48,1),(147,'Heroic_Age',32,1),(148,'Merry_Go',8,0),(149,'Wholesome',48,1),
 (150,'Fanfare_for_Space',0,1),(151,'Heroic_Age',16,1),(152,'Dream_Catcher',8,2),(154,'Fluffing_a_Duck',24,0),(155,'Pamgaea',16,1),(156,'The_Builder',8,1),(157,'Monkeys_Spinning_Monkeys',8,0),(159,'Sneaky_Snitch',16,1),(160,'Hyperfun',8,-1),(162,'Heroic_Age',48,1),(163,'Dreamy_Flashback',32,1)]
D2={99:2,136:3}
D3={99:('Pamgaea',0,1),136:('Bittersweet',8,2)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
