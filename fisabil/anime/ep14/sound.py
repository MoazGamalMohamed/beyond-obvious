# case 14 (John Snow, the pump, the bad smell, Henry Whitehead): effects on every move + music scene by scene.   python ep14/sound.py TL.json VOICEDIR   (run inside ep14/)
# The voice of this case: a street of iron and water. A pump handle that squeaks in fifths, door knockers, drops, a fat lazy trombone for the smell, chalk-dry strokes for the black lines.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def buzz(t,d,g=.2,f=210,p0=0,p1=0,w=.06):                                                                                           # one fly: a saw that wobbles, it crosses the picture from p0 to p1
    q=tt(d);ph=np.cumsum(f*(1+w*np.sin(2*np.pi*5.3*q)+.12*(q/d-.5)))/S;x=(2*(ph%1)-1)*.6+.4*np.sin(4*np.pi*ph);x=np.convolve(x,np.ones(9)/9,'same')*np.minimum(1,np.minimum(q/.06,(d-q)/.06))*(.75+.25*np.sin(2*np.pi*31*q))
    n=3
    for i in range(n): a,b=int(i*len(x)/n),int((i+1)*len(x)/n);put(x[a:b],t+a/S,g*.42,p0+(p1-p0)*(i+.5)/n)
def buzzes(t,d,g=.16,n=4): [buzz(t+.07*i,d-.07*i,g,(180,225,262,300,200,240)[i%6],math.sin(i*2.2)*.7,math.sin(i*2.2+2)*.7) for i in range(n)]
def gls(t,f=1318.5,g=.3,p=0): put(bell(f,.9,5),t,g,p);put(clack(2.6),t,g*.5,p)                                                        # a finger on a flask
def shut(t,g=.5,p=0): put(clack(1.0),t,g,p);put(clack(.6),t+.07,g*.8,p);put(thump(120,60,.18,14),t,g*.7,p)
def bulb(t,g=.4,p=0): put(sweep(.16,[7000,3000],.6,[1,.5,0]),t,g,p);put(thump(220,90,.14,16),t,g*.7,p);put(bell(2093,.5,9),t+.02,g*.2,p)
def squish(t,g=.26,p=0): put(sweep(.13,[900,2200,700],.9,[0,1,0]),t,g,p);put(chirp(260,430,.09,6),t+.02,g*.7,p)                       # a wet little step
def crawl(t,n=5,st=.2,g=.2): [squish(t+i*st,g,-.4+.16*i) for i in range(n)]
def bite(t,n=3,st=.17,g=.32): [(put(clack(.9+.1*(i%2)),t+i*st,g*.8),put(sweep(.1,[1800,900],.8,[0,1,0]),t+i*st+.02,g)) for i in range(n)]
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def yell(t,n=2,g=.2,f=700): [put(chirp(f+90*i,f*1.5+90*i,.1,4),t+i*.14,g,.2) for i in range(n)]
def huff(t,g=.24): put(sweep(.3,[1600,600],.8,[1,.4,0]),t,g)
def lampon(t,g=.4): put(clack(1.5),t,g);put(sweep(.4,[300,2200],.4),t,g*.4)
def drip(t,g=.3,p=0): put(chirp(900,1700,.07,10),t,g,p);put(bell(1568,.4,10),t+.05,g*.25,p)
def run(t,n=8,st=.11,g=.26): [put(clack(1.1+.1*(i%2)),t+i*st,g,(-1)**i*.4) for i in range(n)]
def twang(t,f=300,g=.28,p=0): put(boing(.45,f),t,g,p);put(bell(f*2,.5,8),t,g*.4,p)
def crack(t,g=.5): put(impact(),t,g*.7);[put(clack(2.2+.3*i),t+.02*i,g) for i in range(3)];[put(bell(2093+310*i,.3,12),t+.05+.05*i,g*.4,-.5+.25*i) for i in range(5)]
def rope(t,g=.3): put(sweep(.22,[900,3200],.7),t,g);put(clack(1.7),t+.2,g)
def tongue(t,g=.36): put(sweep(.25,[700,1800,700],.8,[0,1,0]),t,g);put(pop(300),t+.12,g*.7)
def stink(t,g=.24): put(chirp(320,140,.7,2),t,g);put(sweep(.8,[300,900,300],.8),t,g*.6)
def boil(t,d,g=.26): bubbles(t,d,g);hissfx(t,d,g*.4)
def flo(t,g=.2): [put(bell(f,.7,6),t+i*.13,g,-.4+.2*i) for i,f in enumerate((587.3,740,880,1174.7,880))]                              # Florence, five small bells
def water(t,d,g=.24): put(sweep(d,[2600,3400,2400],1.2),t,g*.7);bubbles(t,d,g*.7)
def sad(t,g=.24): [put(bell(f,.8,4),t+i*.22,g) for i,f in enumerate((587.3,554.4,493.9))]
def D(i): return B(i)-A(i)
def creak(t,g=.3,p=0,f=520): put(chirp(f,f*1.5,.16,5),t,g,p);put(chirp(f*1.45,f*.95,.18,5),t+.2,g*.8,p);put(clack(.7),t+.36,g*.6,p)   # the pump handle: up, down, iron
def pumpit(t,n=2,g=.26,p=0): [(creak(t+i*.75,g,p),put(sweep(.4,[2600,3400,1800],1.0,[0,1,0]),t+.3+i*.75,g*.6,p)) for i in range(n)]
def knock(t,n=3,g=.6,p=0): [(put(clack(.42),t+i*.19,g,p),put(thump(150,80,.12,16),t+i*.19,g*.8,p)) for i in range(n)]              # a door knocker
def fatslide(t,d=.5,f=150,g=.3,p=0):                                                                                                    # the bad smell: a fat trombone slide
    q=tt(d);ph=np.cumsum(f*(1+.28*np.sin(np.pi*q/d))*(1+.03*np.sin(2*np.pi*7*q)))/S;x=np.tanh(3*np.sin(2*np.pi*ph))+.4*np.sin(4*np.pi*ph);x=np.convolve(x,np.ones(15)/15,'same')*np.minimum(1,np.minimum(q/.03,(d-q)/.1));put(x,t,g*.5,p)
def tuba(t,g=.3,fs=(116.5,146.8,174.6)): [fatslide(t+i*.17,.2,f,g) for i,f in enumerate(fs)]
def ink(t,g=.4,p=0): put(sweep(.13,[1800,3600,1500],.9,[0,1,0]),t,g,p);put(clack(.9),t+.1,g*.7,p)                                      # one black stroke of the pen
def pour(t,d,g=.3): put(sweep(d,[1200,2600,3200],1.1),t,g*.7);bubbles(t,d,g)
def coins(t,n=5,g=.24): [put(bell(2093+260*(i%3),.3,11),t+i*.07,g,(-1)**i*.4) for i in range(n)]
def cart(t,d,g=.22): [(put(clack(.8+.1*(i%2)),t+i*.15,g,(-1)**i*.3)) for i in range(int(d/.15))]
def crowdup(t,g=.3): put(chirp(300,700,.4,2),t,g*.6);crowd(t,.9,g)

# ===== scene 1: the empty street
windfx(A(0),D(0),.3);[put(clack(.5),A(0)+.35+i*.5,.34,-.5+.3*i) for i in range(4)];put(pad([146.8,220,261.6],D(0),.4,.7),A(0),.3)
[knock(A(1)+.12+i*(D(1)-.5)/5,2,.5,-.6+.3*i) for i in range(5)];put(chirp(260,150,D(1),1),A(1),.16)
[put(clack(1.9),A(2)+i*.06,.3,-.6+.24*i) for i in range(6)];put(boing(.3,440),A(2)+.05,.24)
tuba(A(3)+.05,.34);t=C(3,3);big(t,.4);fatslide(t+.06,.6,130,.34)
t=C(4,3);[put(pop(400+50*i),A(4)+.05+i*.1,.24,-.6+.2*i) for i in range(7)];[tick(C(4,3),3,.4,.26)];put(clack(.45),C(4,4)+.05,.5);[paper(C(4,5)+i*.05,.24,-.5+.12*i) for i in range(6)]
lampon(A(5)-.02,.5);[put(chirp(900,860,.14,5),A(5)+.4+i*1.1,.12) for i in range(2)]
[put(clack(.8),A(6)+.1+i*.4,.26,-.6+.25*i) for i in range(5)];tuba(W(6,2)-.05,.3,(146.8,174.6,220,293.7))
sting(W(7,2)-.05,.34);heart(A(7)+.1,3,.3)
windfx(A(8),D(8),.34);creak(W(8,3)-.1,.34);put(pad([196,233.1,293.7],D(8),.3,.7),A(8),.28)
pumpit(A(9)+.1,2,.3);steps(A(9)+.1,5,.24,.24,.9);t=C(9,4);chime(t,(784,987.8,1174.7,1568),.26);[put(pop(700+60*i),t+.05*i,.2,-.6+.2*i) for i in range(7)]
steps(A(10),3,.24,.44,.8);lampon(A(10)+.7,.4)
[put(pop(300+22*i),A(11)+.03*i,.16,math.sin(i*2)*.7) for i in range(22)];sting(W(11,3)-.05,.24)
[put(clack(.7+.06*i),W(12,i)-.03,.45) for i in range(3)];put(impact(),W(12,2)-.05,.45);big(B(12)+.12,.7);creak(B(12)+.5,.34,-.4);tuba(B(12)+.95,.3)
# ===== scene 2: a city above its own waste
water(A(13),C(13,3)-A(13),.24);put(bell(196,2.0,2),A(13)+.1,.3);t=C(13,3);put(sweep(.6,[1800,300],.8),t,.4);bubbles(t+.3,B(13)-t-.3,.34)
tuba(A(14),.34,(146.8,174.6,220));[fatslide(A(14)+.6+i*.4,.2,(174.6,146.8)[i%2],.24,(-1)**i*.5) for i in range(int((D(14)-.6)/.4))]
stink(A(15),.24);t=W(15,3);put(pop(500),t,.5);put(boing(.4,620),t+.02,.4)
paper(A(16),.24);t=W(16,3);put(sweep(.8,[500,1500,400],.8),A(16)+.2,.3);put(chirp(420,200,.9,2),t,.28)
[put(boing(.2,500+40*i),A(17)+.05+i*.2,.14,-.5+.25*i) for i in range(5)];t=C(17,3);[hissfx(t+i*.24,.18,.4) for i in range(int((B(17)-t)/.24))]
big(A(18)-.02,.4);chime(W(18,3)-.05,(659.3,784,987.8,1318.5),.26)
put(clack(.6),A(19),.36);put(boing(.3,440),W(19,3)-.05,.26);paper(W(19,3)-.08,.24)
tuba(A(20)-.02,.34);[hissfx(A(20)+.6+i*.4,.2,.2) for i in range(2)]
t=C(21,4);put(clack(.42),A(21),.5);heart(A(21)+.3,2,.4);put(sweep(.5,[1600,300],.7),t+.1,.34);bubbles(t+.4,B(21)-t-.4,.34);[squish(t+.2+i*.16,.2) for i in range(4)]
# ===== scene 3: the quiet doctor
big(A(22),.46);[put(clack(.7+.06*i),W(22,1+i)-.04,.4,-.3+.3*i) for i in range(2)];put(sweep(.25,[600,2000],.5),A(22)+D(22)*.45,.24)
t=C(23,3);[put(clack(.4),A(23)+.1+i*.785,.5,.4) for i in range(int((t-A(23))/.785)+1)];hissfx(t,.7,.18);chime(t+.1,(523.3,659.3,784),.22)
put(boing(.35,440),A(24),.24);t=W(24,2);[put(chirp(120,70,.5,1.5),t+.1+i*.7,.4) for i in range(int((B(24)-t)/.7)+1)]
purr(W(25,2)-.05,523.3,.3)
put(pad([98,146.8,155.6],D(26),.4,.7),A(26),.34);[drip(A(26)+.3+i*.55,.3,(-1)**i*.6) for i in range(int(D(26)/.55))]
bite(A(27)+.1,5,.24,.3);t=C(27,5);creak(t+.1,.34);drip(t+.6,.44)
put(boing(.3,620),A(28),.3);water(A(28),D(28),.4);[squish(A(28)+.1+i*.13,.26,(-1)**i*.3) for i in range(int(D(28)/.13))]
strokes(A(29)+.05,7,.9,.34);crowdup(C(29,4),.4);[put(chirp(420+60*(i%2),360,.09,6),C(29,4)+.1+i*.13,.24,(-1)**i*.4) for i in range(6)];t=C(29,5);put(clack(.42),t,.4);windfx(t,B(29)-t,.24)
[hissfx(A(30)+.1+i*.42,.2,.34) for i in range(3)];tuba(W(30,2)-.05,.34)
sting(W(31,3)-.05,.4);t=C(31,5);crowd(t,B(31)-t,.3);pumpit(t+.05,1,.2)
# ===== scene 4: every door, and the map
put(pad([146.8,174.6,220],D(32),.5,.9),A(32),.42);[put(bell(293.7,1.6,2),A(32)+.4+i*1.5,.18) for i in range(3)]
cart(A(33),C(33,2)-A(33),.34);steps(A(33),6,.18,.3,.9);put(boing(.25,440),C(33,2),.16)
put(clack(.42),A(34),.4);t=C(34,4);[put(pop(500+14*i),t+.06+i*(B(34)-t-.5)/24,.22,math.sin(i*2)*.6) for i in range(24)]
[knock(A(35)-.05+i*(C(35,3)-A(35)+.05)/4,3,.7,-.4+.25*i) for i in range(4)];t=C(35,3);[(put(clack(.6),t+i*.1,.3,-.6+.3*i),put(chirp(500+50*i,760,.12,6),t+.1+i*.1,.18,-.6+.3*i)) for i in range(5)]
put(clack(.6),A(36),.3);drip(A(36)+.5,.44)
[hissfx(A(37)+.05+i*.28,.15,.3) for i in range(5)];put(boing(.35,440),W(37,3)-.05,.26)
paper(A(38)+.05,.6);put(sweep(.6,[500,1800],.6),A(38)+.05,.3);t=C(38,4);strokes(t+.12,4,B(38)-t-.2,.4)
put(pad([196,293.7,349.2],D(39)+.3,.6,.9),A(39),.4);ink(W(39,2)-.3,.4)
ink(A(40)+.02,.6);ink(C(40,1),.6);t=C(40,3);[ink(t+i*.0625,.3,math.sin(i)*.5) for i in range(int((B(40)-t)/.0625))];put(impact(),t,.4)
[put(clack(2.4),A(41)+i*.05,.14,math.sin(i*2)*.6) for i in range(int((C(41,4)-A(41))/.05))];sting(C(41,4),.4)
put(sweep(D(42),[300,1500],.5),A(42),.3);heart(W(42,4)-.2,2,.4)
big(A(43)+.02,.55);creak(A(43)+.2,.4);t=C(43,2);pumpit(t+.05,2,.26);crowd(t,B(43)-t,.2)
put(boing(.4,520),A(44),.34);chime(W(44,3)-.05,(784,987.8,1174.7),.24)
# ===== scene 5: the pump is questioned
lampon(A(45)-.02,.6);put(clack(.42),W(45,1)-.03,.44)
put(clack(.45),A(46),.4);t=C(46,1);pumpit(t,3,.3);t=C(46,4);big(t,.4);pour(t,B(46)-t,.4)
put(clack(.6),A(47),.3);creak(A(47)+.4,.18,.4)
[chime(W(48,i)-.04,(784+110*i,1174.7+150*i),.24) for i in range(3)];t=C(48,3);steps(t,6,.2,.26,1.0)
put(boing(.35,620),A(49),.34);t=C(49,2);put(sweep(.3,[2400,500],.6),t,.36);[put(clack(1.9),t+.1+i*.09,.24) for i in range(8)]
put(clack(1.3),A(50)+.1,.4);put(sweep(D(50),[400,1100],.4),A(50),.2)
bubbles(A(51),C(51,3)-A(51),.3);put(pad([261.6,392,523.3],C(51,3)-A(51),.3,.5),A(51),.24);put(boing(.3,330),C(51,3)+.05,.26)
chime(A(52)+.05,(784,987.8,1318.5),.3);t=W(52,3)-.05;put(clack(.42),t,.5);creak(t+.1,.24)
big(A(53),.4);tuba(A(53)+.05,.3);t=W(53,3)-.05;sad(t,.3);put(sweep(B(53)-t,[2600,3000],1.2),t,.14)
put(boing(.3,440),A(54),.24);fatslide(W(54,2)-.05,.5,110,.26,-.5)
paper(A(55),.3);t=C(55,3);put(sweep(.8,[300,1000,400],.8),t,.4);fatslide(t+.3,.5,130,.24)
[(put(pop(500+100*i),W(56,2)-.1+i*.28,.4,-.2+.3*i),gls(W(56,2)-.08+i*.28,(1046.5,1318.5,1568)[i],.2)) for i in range(3)]
lampon(A(57),.3);put(boing(.3,440),A(57)+.3,.2);t=C(57,4);windfx(t,B(57)-t,.26);sting(t+.5,.26)
# ===== scene 6: the strange cases
put(sweep(D(58)*.8,[400,1600],.5),A(58),.3);put(clack(.42),W(58,2)-.03,.4)
t=C(59,5);[put(pop(400+3*i),A(59)+.02+i*(t-A(59)-.3)/40,.18,math.sin(i*1.7)*.6) for i in range(40)];put(pad([293.7,440,587.3],B(59)-t,.4,.8),t,.4);[put(bell(587.3+80*i,.9,4),t+.4+i*.16,.18,-.4+.2*i) for i in range(5)]
tuba(A(60),.34);[knock(A(60)+.5+i*.4,2,.3,(-1)**i*.5) for i in range(2)]
creak(A(61),.3);pour(A(61)+.2,.8,.3);put(clack(.6),C(61,2),.4);drip(C(61,2)+.6,.3)
put(sweep(D(62),[500,1700,600],.6),A(62),.3);cart(A(62)+.3,D(62)-.5,.16)
[put(chirp(1700+200*(i%3),2300,.09,7),A(63)+.1+i*.23,.16,math.sin(i*2)*.6) for i in range(int((C(63,4)-A(63))/.23))];t=C(63,4);put(boing(.35,440),t,.3)
put(clack(.6),A(64),.3);t=C(64,2);drip(t+.1,.4);chime(t+.4,(587.3,740,880),.22)
cart(A(65),D(65),.44);[put(bell(1568,.2,12),A(65)+.2+i*.6,.14,.2) for i in range(int(D(65)/.6))]
put(pad([293.7,370,440],D(66),.4,.8),A(66),.36);drip(W(66,3),.3)
gls(A(67)+.3,1318.5,.34);t=C(67,3);put(clack(1.4),t+.12,.5);put(clack(1.2),t+.24,.5);sad(t+.3,.26)
put(boing(.3,520),A(68),.3);[(put(boing(.2,330+30*i),A(68)+.4+i*.63,.24,.4),fatslide(A(68)+.7+i*.63,.14,160,.24,.4)) for i in range(int((D(68)-.4)/.63))]
put(impact(),W(69,2)-.1,.5);cart(W(69,2),B(69)-W(69,2),.4)
windfx(A(70),D(70),.6);tuba(A(70),.24);put(chirp(500,1100,1.0,1.4),W(70,1)+.2,.24)
put(pad([220,261.6,329.6],D(71),.5,.8),A(71),.42);steps(A(71),6,.2,.2,1.2);creak(A(71)+D(71)*.6,.16)
[put(sweep(.2,[700,2400],.5),A(72)+.1+i*.13,.3,(-1)**i*.6) for i in range(8)];sting(W(72,4)-.05,.4)
# ===== scene 7: the handle
steps(A(73),5,.4,.4,.7);put(bell(147,2.6,1.5),A(73)+.1,.5)
[hissfx(A(74)+.1+i*.3,.18,.4) for i in range(int(D(74)/.3))];put(clack(.42),W(74,1)-.03,.5)
put(clack(.7),A(75),.24);t=C(75,2);big(t,.44);creak(t+.12,.44)
[(put(pop(420+60*i),A(76)+.2+i*(D(76)-.2)/3,.4),put(boing(.2,440+50*i),A(76)+.24+i*(D(76)-.2)/3,.16)) for i in range(3)]
put(clack(.42),A(77),.4);t=W(77,2)-.1;put(sweep(.5,[2600,300],.7),t,.36);put(pad([146.8,220],B(77)-t,.1,.5),t,.3)
put(boing(.3,220),A(78),.26);t=W(78,3)+.1;put(impact(),t+.09,.8);put(clack(.4),t+.09,.7)
t=W(79,3)-.05;[creak(A(79)+.1+i*.46,.34,.2,700) for i in range(int((t-A(79))/.46))];put(clack(.5),t,.8);put(bell(740,.9,5),t,.4);put(clack(.6),t+.9,.5,.5)
put(boing(.4,300),A(80),.3);creak(A(80)+.5,.2);steps(A(80)+.2,6,.3,.2,1)
put(boing(.3,440),A(81),.24);paper(A(81)+.2,.24)
t=C(82,1);chime(A(82),(587.3,740,880,1174.7),.28);[put(clack(.8-.02*i),t+i*(B(82)-t-.5)/16,.4,-.6+.08*i) for i in range(16)]
put(chirp(900,300,.8,1.5),A(83)+.5,.3);put(clack(.6),A(83)+.32,.4);t=C(83,4);cart(t,B(83)-t,.3)
tuba(A(84),.3);t=W(84,4)-.05;big(t,.5);crowdup(t,.4);tuba(t+.1,.3,(174.6,220,261.6,349.2))
steps(A(85),5,.2,.5,.8);sting(W(85,3)-.05,.4)
big(A(86),.5);t=C(86,2);[knock(t+.05+i*.24,1,.4,-.6+.3*i) for i in range(5)];t=C(86,6);put(clack(.42),t,.5);gls(t+.05,1318.5,.3)
# ===== scene 8: the five visits
steps(A(87),7,.24,.34,.9);[knock(A(87)+.2+i*.6,2,.4,(-1)**i*.5) for i in range(3)];t=C(87,4);[(knock(t+.02+i*(B(87)-t-.4)/5,1,.6),put(clack(1.7),t+.05+i*(B(87)-t-.4)/5,.3)) for i in range(5)]
[paper(A(88)+.1+i*.3,.24) for i in range(3)];t=C(88,2);big(t+.1,.36);put(sweep(.7,[1800,400],.6),t,.26)
crowdup(A(89),.4);big(W(89,1)-.1,.44);purr(W(89,1),659.3,.26)
drip(A(90)+.2,.34);sting(W(90,3)-.05,.36);bubbles(A(90),D(90),.16)
paper(A(91),.3);put(sweep(C(91,3)-A(91)-.4,[1700,500],.4),A(91)+.1,.24);t=C(91,3);put(sweep(.7,[400,1700],.5),t+.1,.3);put(pop(420),t+.8,.44)
[put(bell(f,1.6,3),A(92)+.1+i*.42,.2,-.3+.15*i) for i,f in enumerate((784,659.3,587.3,659.3,523.3,440))];put(pad([220,261.6,329.6],D(92),.5,.9),A(92),.34)
water(A(93),C(93,3)-A(93),.36);t=C(93,3);pour(t+.1,B(93)-t,.5)
put(pad([196,246.9,293.7],D(94)+.3,.5,.9),A(94),.4);[put(bell(587.3-40*i,1.2,3),A(94)+.3+i*.7,.16) for i in range(3)]
bubbles(A(95),D(95),.2);t=W(95,1);[put(clack(1.6),t+i*.13,.3,-.4+.12*i) for i in range(6)];put(boing(.3,440),W(95,3),.2)
zipup(A(96),.5,.4);put(pop(620),A(96)+.5,.44);t=C(96,3);crack(t+.05,.6);[put(clack(.6),t+.2+i*.08,.4,(-1)**i*.4) for i in range(6)]
[squish(A(97)+.1+i*.15,.26,-.6+1.2*i*.15/D(97)) for i in range(int(D(97)/.15))];put(chirp(500,900,.3,3),A(97)+.1,.2);t=B(97)-.7;[drip(t+i*.12,.34,.5) for i in range(5)]
sad(A(98),.36);creak(A(98)+.2,.16);[drip(A(98)+.5+i*.4,.24,(-1)**i*.4) for i in range(int(D(98)/.42))]
big(W(99,2)-.05,.44);[squish(A(99)+.2+i*.2,.14,.4) for i in range(5)]
water(A(100),D(100),.3);put(chirp(900,300,1.2,1.4),W(100,2),.24)
big(A(101),.4);t=W(101,3);crowdup(t,.44);chime(t,(523.3,659.3,784,1046.5),.26)
# ===== scene 9: three hundred thousand witnesses
put(clack(.42),A(102),.5);put(boing(.25,220),W(102,2),.24);t=C(102,4);put(thump(100,55,.3,10),t,.6);put(impact(),t,.4)
[put(pop(260+9*i),A(103)+.05+i*D(103)/46,.24,math.sin(i*1.7)*.7) for i in range(46)];big(W(103,2)-.05,.4)
[knock(A(104)+i*.26,1,.5,(-1)**i*.5) for i in range(int(D(104)/.26))]
[(put(clack(.6),A(105)+.05+i*(D(105)-.5)/7,.34,-.6+.24*i),put(sweep(.2,[1200,2600],.8),A(105)+.05+i*(D(105)-.5)/7,.24,-.6+.24*i)) for i in range(6)]
chime(A(106),(784,987.8),.24);water(A(106),C(106,4)-A(106),.3);t=C(106,4);put(sweep(.5,[1600,400],.7),t,.4);bubbles(t+.3,B(106)-t-.3,.4);fatslide(t+.5,.5,110,.24)
bubbles(A(107),D(107)*.6,.24);t=W(107,3)+.15;put(clack(.42),t,.5);[put(chirp(500,480,.12,6),t+.1+i*.16,.24) for i in range(3)]
[gls(A(108)+.1+i*.24,(1046.5,1174.7,1318.5,1568)[i],.24,-.4+.25*i) for i in range(4)];t=C(108,5);drip(t+.8,.6);chime(t+.85,(1568,2093,2637),.24)
drip(A(109)+.3,.5);put(sweep(1.1,[600,2400],.6),A(109)+.4,.26);chime(A(109)+1.0,(1318.5,1568,2093),.24);t=C(109,4);water(t,B(109)-t,.4)
t=C(110,3);[put(clack(1.8),A(110)+.05+i*.16,.34,(-1)**i*.4) for i in range(int((t-A(110))/.16))];big(t,.44);[put(chirp((520,690)[i%2],(600,800)[i%2],.09,6),t+.3+i*.14,.24,(-1)**i*.5) for i in range(6)]
t=W(111,2);[put(pop(700),t+i*1.3/37,.2,math.sin(i)*.5) for i in range(37)];gls(t+1.35,1318.5,.4)
t=W(112,2);[put(pop(380+(i%3)*14),t+i*1.2/60,.3,math.sin(i*1.3)*.7) for i in range(60)];put(impact(),t+1.25,.7);sting(t+1.27,.4)
[(put(clack(.6),A(113)+.1+i*.13,.5,.3),put(bell(392*2**(i/12),.4,8),A(113)+.12+i*.13,.24,.3)) for i in range(9)]
put(boing(.3,330),A(114),.2);t=C(114,2);sad(t+.1,.3);put(clack(.5),t+.7,.5,.4);coins(t+.75,3,.2)
# ===== scene 10: by accident
paper(A(115),.4);put(pop(420),W(115,2)-.05,.4);tuba(W(115,2),.26)
creak(A(116)+.2,.3);t=C(116,2);put(pad([174.6,220,261.6,329.6],B(116)-t+.2,.6,1.0),t,.44);put(bell(349.2,3.0,1.4),t+.3,.3)
sad(A(117),.3)
big(W(118,1)-.05,.5);chime(W(118,1),(587.3,740,880,1174.7,1480),.3);put(sweep(.8,[500,3000],.4),W(118,1)-.05,.26)
bubbles(A(119),C(119,5)-A(119),.4);fatslide(A(119)+.4,.9,90,.44);t=C(119,5);steps(t,10,.1,.44,.8);[put(chirp(700,1000,.1,5),t+.1+i*.24,.24,(-1)**i*.4) for i in range(5)]
big(A(120),.5);tuba(A(120)+.05,.4,(174.6,220,261.6,349.2,349.2));crowdup(A(120)+.7,.34)
[put(clack(.7),A(121)+.1+i*.3,.44,(-1)**i*.5) for i in range(int((C(121,5)-A(121))/.3))];put(sweep(C(121,5)-A(121),[300,700],.8),A(121),.3);t=C(121,5);crowdup(t,.44);chime(t,(659.3,784,987.8,1318.5),.26)
put(sweep(.9,[1800,500],.7),A(122)+.1,.34);fatslide(A(122)+.2,.5,160,.24,.5);water(W(122,2)-.1,B(122)-W(122,2),.44);chime(W(122,2)+.4,(784,987.8,1318.5),.24)
t=C(123,4);[put(clack(1.6),A(123)+i*(t-A(123))/30,.3,math.sin(i*.4)*.6) for i in range(30)];lampon(t,.5);sting(t+.05,.5)
put(boing(.3,520),A(124),.24);ink(W(124,2)-.1,.5);put(chirp(500,900,.24,3),W(124,2),.3)
# ===== scene 11: the map saves lives
paper(A(125),.4);t=C(125,1);[(paper(t+i*.07,.24,-.5+.2*i)) for i in range(6)];[put(chirp(980,980,.08,3),t+.6+i*.4,.16,(-1)**i*.4) for i in range(int((B(125)-t-.6)/.4))]
[(big(t,.36),put(pop(440+80*i),t+.05,.4)) for i,t in enumerate((A(126),C(126,1),C(126,2)))]
[put(chirp(1100,1100,.07,3),A(127)+.1+i*.3,.16,math.sin(i*2)*.6) for i in range(int(D(127)/.3))];put(sweep(.5,[500,2000],.5),A(127),.24)
put(boing(.35,330),A(128),.3);[put(clack(2),A(128)+.5+i*.09,.18) for i in range(8)]
pour(C(129,2)-.0,.4,.0);pour(A(129),C(129,2)-A(129),.5);[(put(sweep(.4,[3600,2400],1.0),C(129,j)+.15,.4),coins(C(129,j)+.3,4,.2)) for j in (2,3)];t=C(129,4);big(t,.55);crowdup(t+.05,.5);chime(t,(784,987.8,1174.7,1568),.28)
crowdup(A(130),.3);chime(A(130),(784,987.8,1318.5,1568,2093),.28)
purr(A(131),523.3,.24);t=C(131,2);put(clack(.42),t,.5);put(sweep(.4,[600,2200],.5),t+.1,.3);put(pop(300),t+.5,.4)
put(pad([146.8,220,293.7],D(132),.5,.8),A(132),.4);[put(pop(360+40*i),A(132)+.2+i*.12,.3,-.5+.33*i) for i in range(4)];put(chirp(600,240,1.0,1.4),W(132,3)-.2,.24)
put(bell(392,1.8,2.4),A(133)+.1,.24);creak(A(133)+.5,.2);[coo(A(133)+1.0+i*.9,.14) for i in range(2)]
# ===== scene 12: closed
put(impact(),A(134)+.27,.9);put(clack(.42),A(134)+.27,.8);t=C(134,2);big(t+.1,.5);squish(t+.2,.4)
sad(A(135),.3);fatslide(A(135)+.2,.5,120,.2)
t=W(136,3)-.1;put(chirp(900,240,.6,1.6),t,.34);put(pop(260),t+.6,.6);put(boing(.3,440),t+.62,.3)
put(clack(.42),A(137),.6);put(sweep(.3,[600,2400],.6),A(137),.3)
crowd(A(138),C(138,4)-A(138),.36);t=C(138,4);paper(t,.4);chime(W(138,5)-.05,(587.3,740,880,1174.7),.28)
big(A(139),.4);put(sweep(.6,[500,2200],.5),A(139)+.3,.34);gls(A(139)+1.0,1318.5,.3)
[put(pop(420+70*i),A(140)+.1+i*.32,.4,-.4+.16*i) for i in range(6)];[put(boing(.16,520+50*i),W(140,5)-.1+i*.08,.18,-.5+.2*i) for i in range(6)]
put(boing(.35,520),A(141),.3);put(clack(.5),W(141,3)-.1,.5);tongue(W(141,3),.3)
[put(pop(500+(i*83)%400),A(142)+.05+i*.2,.34,math.sin(i*2)*.7) for i in range(int(D(142)/.2))]
put(sweep(C(143,3)-A(143),[200,1200],.5),A(143),.4);t=C(143,3);big(t,.5);chime(t+.1,(1174.7,1480,1760,2349),.34);put(pad([293.7,440,587.3,740],B(143)-t,.3,.8),t,.4)
put(chirp(400,900,.5,2),A(144)+.4,.3);put(boing(.3,440),A(144),.2)
t=W(145,1)-.1;put(sweep(.9,[400,2400,700],.7),t,.5);chime(t+.8,(1174.7,1480,1760),.3)
put(bell(294,2.4,1.6),A(146)+.05,.44);[put(clack(.7+.06*i),W(146,i)-.03,.3) for i in range(3)]
t=W(147,2)-.1;tuba(A(147),.3);put(pop(260),t,.6);put(boing(.4,330),t+.02,.4);big(t,.4)

# ===== music
SC=[(0,'Lightless_Dawn',0,3),(2,'Sneaky_Snitch',0,1),(5,'Investigations',0,2),(6,'Heroic_Age',0,1),(7,'Hidden_Agenda',0,2),(9,'Carefree',0,0),(10,'Midnight_Tale',0,2),(12,'Investigations',32,2),
 (13,'Gaslamp_Funworks',0,1),(14,'Merry_Go',0,0),(15,'Run_Amok',0,0),(16,'Spy_Glass',0,2),(17,'Fluffing_a_Duck',0,0),(18,'Fairytale_Waltz',0,1),(19,'Hidden_Agenda',32,2),(20,'Quirky_Dog',0,0),(21,'Sneaky_Adventure',0,1),
 (22,'Heroic_Age',32,1),(23,'The_Builder',0,1),(24,'Scheming_Weasel_faster',0,-1),(25,'Frost_Waltz',0,1),(26,'Dreamy_Flashback',0,1),(28,'Hyperfun',0,-1),(29,'Pixel_Peeker_Polka_-_faster',0,-1),(30,'Monkeys_Spinning_Monkeys',0,0),(31,'Hidden_Agenda',48,2),
 (32,'Bittersweet',0,2),(34,'Investigations',48,2),(35,'The_Builder',32,1),(37,'Quirky_Dog',32,0),(38,'Spy_Glass',32,2),(39,'Enchanted_Valley',0,2),(40,'Magic_Escape_Room',0,1),(41,'Sneaky_Adventure',32,1),(43,'Heroic_Age',48,1),(44,'Carefree',32,0),
 (45,'Investigations',16,2),(46,'Fluffing_a_Duck',32,0),(49,'Monkeys_Spinning_Monkeys',32,0),(50,'Magic_Escape_Room',32,1),(52,'Merry_Go',32,0),(53,'Comic_Hero',0,-1),(54,'Quirky_Dog',48,0),(55,'Hidden_Agenda',16,2),(56,'Spy_Glass',48,2),
 (58,'Sneaky_Snitch',32,1),(60,'Run_Amok',32,0),(61,'The_Builder',48,1),(62,'Gaslamp_Funworks',32,1),(64,'Fairytale_Waltz',32,1),(65,'Hyperfun',32,-1),(66,'Frost_Waltz',32,1),(68,'Pixel_Peeker_Polka_-_faster',32,-1),(70,'Scheming_Weasel_faster',32,-1),(71,'Dreamy_Flashback',32,1),(72,'Investigations',0,2),
 (73,'Hidden_Agenda',0,2),(74,'Comic_Hero',16,-1),(75,'Sneaky_Adventure',48,1),(76,'Quirky_Dog',16,0),(77,'Midnight_Tale',32,2),(78,'Sneaky_Snitch',48,1),(79,'Heroic_Age',16,1),(80,'Fluffing_a_Duck',48,0),(81,'Spy_Glass',16,2),(84,'Merry_Go',48,0),(85,'Heroic_Age',0,1),(86,'Hyperfun',16,-1),
 (87,'The_Builder',16,1),(88,'Magic_Escape_Room',48,1),(89,'Carefree',48,0),(90,'Investigations',32,2),(91,'Hidden_Agenda',32,2),(92,'Bittersweet',16,2),(95,'Spy_Glass',0,2),(97,'Sneaky_Snitch',16,1),(98,'Frost_Waltz',16,1),(99,'Pamgaea',0,1),(100,'Fluffing_a_Duck',16,0),(101,'Heroic_Age',32,1),
 (102,'Comic_Hero',32,-1),(103,'Hyperfun',0,-1),(104,'Run_Amok',48,0),(105,'Gaslamp_Funworks',48,1),(107,'Quirky_Dog',0,0),(108,'Magic_Escape_Room',16,1),(110,'Pixel_Peeker_Polka_-_faster',48,-1),(111,'Midnight_Tale',0,2),(113,'Heroic_Age',48,1),(114,'Sneaky_Adventure',16,1),
 (115,'Scheming_Weasel_faster',16,-1),(116,'Enchanted_Valley',16,2),(118,'Heroic_Age',16,1),(119,'Run_Amok',16,0),(120,'Monkeys_Spinning_Monkeys',48,0),(121,'Pamgaea',32,1),(122,'Merry_Go',16,0),(123,'Investigations',48,2),(124,'Carefree',16,0),
 (125,'Spy_Glass',32,2),(128,'Sneaky_Snitch',0,1),(129,'Pamgaea',16,1),(130,'Hyperfun',48,-1),(131,'Quirky_Dog',32,0),(132,'Bittersweet',0,2),(133,'Fairytale_Waltz',16,1),
 (134,'Heroic_Age',0,1),(135,'Frost_Waltz',0,1),(136,'Carefree',0,0),(137,'Run_Amok',0,0),(138,'Hidden_Agenda',48,2),(139,'Hyperfun',32,-1),(141,'Fluffing_a_Duck',0,0),(142,'Monkeys_Spinning_Monkeys',16,0),(143,'Fanfare_for_Space',0,1),(144,'Sneaky_Snitch',48,1),(145,'Heroic_Age',32,1),(146,'Investigations',0,2),(147,'Merry_Go',0,0)]
D2={9:4,27:5,33:2,114:2}   # lines where the tune changes in the middle, at this word
D3={9:('Fairytale_Waltz',48,1),27:('Investigations',16,2),33:('Hidden_Agenda',0,2),114:('Frost_Waltz',48,1)}
SC=calm(SC)
for n,(i,m,ss,g) in enumerate(SC):
    a=0 if n==0 else G(i); b=(A(SC[n+1][0])-.05) if n+1<len(SC) else END-.1
    for j in [j for j in D2 if j>=i and (n+1>=len(SC) or j<SC[n+1][0]) and C(j,D2[j])-a>=4 and b-C(j,D2[j])>=5]: c=C(j,D2[j]); cue(m,a,c,ss=ss,g=g,fi=.03,fo=.04); m,ss,g=D3[j]; a=c
    cue(m,a,b,ss=ss,g=g,fi=.004 if n==0 else .03,fo=.05 if n+1<len(SC) else .8)
finish()
