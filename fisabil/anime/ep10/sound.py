# case 10 (Wegener, Mezo, Marie Tharp): effects on every move + music scene by scene.   python ep10/sound.py TL.json VOICEDIR   (run inside ep10/)
# Tunes: the theft (Sneaky Snitch, Hidden Agenda), Wegener (Heroic Age, Merry Go), the professor (Gaslamp Funworks, Scheming Weasel), little Mezo (Fluffing a Duck, Quirky Dog),
#        Pangaea (Enchanted Valley, Wholesome), the snowball fight (Pixel Peeker Polka, Run Amok), Greenland (Frost Waltz, Dreamy Flashback, Bittersweet), Marie Tharp (Magic Escape Room, Floating Cities), the crack (Lightless Dawn, Spy Glass)
# The voice of this case: rock. It grinds when a continent moves, it clicks when two shores fit, and it bubbles when it is young.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
C=lambda i,k:W(i,k)-.05
def grind(t,d,g=.3,p=0):                          # a land slides: low rumble + gravel
    x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[45,240],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=(.6+.4*np.sin(2*np.pi*7*q))*np.minimum(1,np.minimum(q/.12,(d-q)/.15));put(x/np.abs(x).max(),t,g,p)
    [put(clack(.35+.1*(i%3)),t+.05+i*.11,g*.28,math.sin(i*1.7)*.6) for i in range(int(d/.11)-1)]
def click(t,g=.5,p=0): put(clack(.8),t,g,p);put(thump(150,70,.18,14),t,g,p);chime(t+.03,(587.3,880),g*.28)       # two shores fit
def rip(t,d=.6,g=.34): put(sweep(d,[1500,5200,3000],.9,[.4,1,.7,0]),t,g);[put(clack(2+.2*(i%4)),t+i*.045,g*.4,math.sin(i)*.6) for i in range(int(d/.045))]
def snowhit(t,g=.42,p=0): put(sweep(.2,[1800,500],1.0,[1,.3,0]),t,g,p);put(thump(120,60,.14,16),t,g*.8,p)
def throw(t,g=.26,p=0): put(sweep(.22,[700,2600],.5,[0,1,.2]),t,g,p)
def gust(t,d,g=.2): windfx(t,d,g)
def water(t,d,g=.16): bubbles(t,d,g*.7);put(sweep(d,[700,1100,800],.9),t,g*.5)
def crunch(t,n,st=.3,g=.26): [put(sweep(.13,[900,2400,700],.9,[0,1,.4,0]),t+i*st,g,(-1)**i*.25) for i in range(n)]           # boots on snow
def ping(t,g=.26,back=.7): put(bell(1174.7,.9,4),t,g,-.3);put(bell(1174.7,.9,4),t+back,g*.45,.4)                             # the ship's sound and its echo
def yip(t,n=2,g=.2): [put(chirp(620+90*i,980+90*i,.09,4),t+i*.13,g,.2) for i in range(n)]                                    # Mezo
def sob(t,n=3,g=.2): [put(chirp(760/1.12**i,560/1.12**i,.2,4),t+i*.24,g,(-1)**i*.2) for i in range(n)]
def harrumph(t,g=.26): put(chirp(170,105,.22,4),t,g);put(np.sign(np.sin(2*np.pi*88*tt(.16)))*np.hanning(len(tt(.16))),t+.2,g*.35)
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def poof(t,g=.34): put(sweep(.35,[900,2600,700],.8,[1,.5,0]),t,g);put(thump(150,60,.16,14),t,g)
def door(t,g=.4): put(chirp(130,210,.6,2),t,g*.45);put(thump(64,40,.5,7),t+.5,g)
def pencil(t,n,st=.12,g=.2): [put(sweep(.09,[4200,2600],.4,[0,1,0]),t+i*st,g,(-1)**i*.3) for i in range(n)]
def ice(t,g=.3): put(chirp(2400,700,.18,7),t,g*.5);put(clack(2.4),t,g);put(bell(1864.7,.8,7),t+.02,g*.35)
def lava(t,d,g=.26): put(pad([55,82.4],d,.2,.4),t,g);[put(chirp(95+30*(i%3),190+40*(i%3),.13,6),t+.1+i*.17,g*.8,math.sin(i*2.1)*.5) for i in range(int(d/.17)-1)]
def lid(t,g=.4,p=0): put(bell(466.2,1.0,5),t,g*.6,p);put(clack(1.2),t,g,p);put(bell(622.3,.6,8),t+.05,g*.35,p)

# ===== scene 1: a continent is missing
put(impact(),.02,.5);grind(.05,1.3,.42);sting(.02,.45);c=C(0,3);[put(clack(.9),c+.05+i*.2,.2,-.5+.3*i) for i in range(5)];put(chirp(260,180,.5,3),c+.1,.18)
lid(A(1)+.1,.2);[put(thump(110,60,.12,16),A(1)+.25+i*.32,.36) for i in range(4)];put(boing(.3,420),W(1,4)-.05,.26);snap(B(1)-.1,.4)
put(clack(.5),A(2)-.03,.4);put(sweep(.5,[500,2600],.5),A(2),.24);c=C(2,2);snap(c,.45);put(bell(784,.8,6),c+.05,.2);yip(W(2,3),2,.2)
sob(W(3,1),2,.2);yip(W(3,3)-.1,1,.18);grind(W(3,5)-.3,1.0,.36);water(W(3,6)-.1,1.2,.2);sob(B(3)-.2,2,.18)
put(boing(.35,380),A(4),.24);[water(W(4,1)+i*.45,.5,.2) for i in range(3)]
yip(A(5),2,.22);water(W(5,1),1.0,.2);c=C(5,5);put(sweep(.4,[2400,700],.4),c,.24);tick(c+.05,6,.7,.26);put(boing(.3,300),B(5)-.05,.22)
[(put(thump(90,50,.25,10),W(6,k)-.03,.45,p),put(bell(f,.8,5),W(6,k),.2,p)) for k,f,p in ((3,587.3,-.5),(5,784,.5))];paper(A(6),.24)
water(A(7)+.1,1.4,.2);strokes(A(7)+.2,5,1.2,.22);c=C(7,4);put(impact(),c,.4);grind(c+.05,1.0,.34);click(W(7,8)-.05,.5)
rip(A(8)+.05,.6,.34);gust(A(8)-.05,1.4,.16);c=C(8,2);put(impact(),c,.45);click(B(8)-.15,.45);purr(W(8,3),587.3,.16)
put(sweep(.6,[500,2600],.5),A(9)-.05,.26);chime(A(9)+.05,(392,587.3,784),.16);gust(W(9,2)-.05,1.0,.16);grind(W(9,5)-.05,1.1,.36);put(impact(),W(9,6),.4)
harrumph(A(10)-.02,.3);[put(clack(.5),W(10,2+k)-.02,.34) for k in range(2)];grind(W(10,2),1.2,.3);put(chirp(500,900,.3,3),B(10)-.05,.22)
[put(chirp(330+40*(i%4),260+40*(i%4),.1,5),A(11)+.05+i*.12,.17,math.sin(i*1.9)*.7) for i in range(int((W(11,4)-A(11))/.12))];tick(W(11,2),10,.8,.2);c=C(11,4);put(pad([98,146.8],1.2,.1,.6),c,.28);put(clack(.4),c+.05,.4)
put(pad([73.4,110,146.8],B(12)-A(12)+.3,.3,.6),A(12)-.05,.32);put(sweep(.7,[2400,500],.4),W(12,3)-.05,.26);bubbles(W(12,4),1.0,.24);put(boing(.25,520),B(12)-.1,.24);put(boing(.25,620),B(12)+.05,.2)
[put(clack(.7+.06*i),W(13,i)-.03,.45) for i in range(3)];put(impact(),W(13,3)-.05,.45);big(B(13)+.42,.7);grind(B(13)+.5,1.0,.3)
# ===== scene 2: the atlas and the two shores
gust(A(14)-.05,1.8,.18);[put(bell(1568,.6,7),A(14)+.3+i*.55,.1,.4) for i in range(3)];crunch(A(14)+.2,5,.3,.2)
door(A(15)-.05,.3);[paper(W(15,1)+i*.34,.34,-.4+.4*i) for i in range(3)]
put(clack(1.1),W(16,1)-.03,.36,-.4);put(bell(587.3,.8,5),W(16,1),.2,-.4);c=C(16,2);put(sweep(.25,[800,2600],.6),c,.26);put(clack(1.1),W(16,4)-.03,.36,.4);put(bell(784,.8,5),W(16,4),.2,.4)
put(boing(.35,300),W(17,2)-.05,.28);c=C(17,3);put(sweep(.25,[900,2400],.6),c,.24);put(boing(.4,460),W(17,5)-.05,.28)
grind(A(18),W(18,3)-A(18)+.3,.36);click(W(18,3)+.25,.6);purr(W(18,3)+.3,523.3,.18)
heart(A(19)+.05,3,.36,.5);purr(A(19)+.1,659.3,.16);put(boing(.3,520),W(19,3)-.05,.24);put(clack(1.6),W(19,2)-.03,.3)
put(clack(.6),W(20,3)-.03,.38);put(boing(.4,210),W(20,3),.22);c=C(20,4);gust(c,1.2,.14);put(pop(520),W(20,5),.24);put(boing(.25,560),W(20,6)-.02,.26);put(boing(.25,660),W(20,6)+.18,.24)
[put(clack(.8),A(21)+.35+i*.18,.3) for i in range(3)];purr(W(21,1),587.3,.16);put(sweep(.5,[700,2400],.5),W(21,3)-.05,.24)
snap(A(22)-.03,.5);put(sweep(.4,[2800,900],.4),A(22),.24);sting(W(22,4)-.1,.34);put(boing(.3,340),B(22)-.05,.22)
chime(W(23,1),(523.3,659.3,784),.16);c=C(23,3);gust(c,1.8,.28);put(chirp(600,1500,1.0,1.5),c+.1,.16);flap(c+.3,6,.24)
harrumph(A(24),.3);gust(W(24,2)-.1,.8,.18);c=C(24,3);put(thump(80,40,.35,9),W(24,5)-.05,.55);[put(clack(.5+.1*i),W(24,5)+.05+i*.09,.3) for i in range(4)]
steps(A(25)-.02,5,.3,.36,.45);put(sweep(.4,[400,1500],.5),A(25),.2);c=C(25,3);[put(thump(130,70,.12,16),c+.08+i*.2,.34,-.4+.2*i) for i in range(5)];harrumph(B(25)-.1,.28)
# ===== scene 3: the torn newspaper
paper(A(26),.34);rip(W(26,3)-.1,.7,.44)
grind(A(27)+.1,.8,.2);click(W(27,2)-.05,.4);put(boing(.4,240),W(27,5)-.05,.26);put(sweep(.4,[2200,900],.4),W(27,4),.2)
put(chirp(400,900,.5,2),A(28),.18);[(put(sweep(.12,[1600,3600],.5),W(28,3)-.1+i*.16,.24,-.4+.2*i),put(clack(1.2+.1*i),W(28,3)+i*.16,.3)) for i in range(6)];purr(B(28)-.2,587.3,.18)
snap(A(29)-.02,.4);purr(W(29,2),523.3,.16);c=C(29,3);bubbles(c,.9,.2);put(bell(1046.5,1.0,5),W(29,5)-.02,.22);put(boing(.3,500),B(29)-.05,.24)
paper(A(30)-.02,.3);strokes(W(30,2),5,.7,.28);c=W(30,4)-.05;put(impact(),c,.42);[put(thump(100-8*i,50,.2,12),c+.05+i*.12,.32,-.4+.2*i) for i in range(5)]
[put(thump(120+10*i,60,.14,14),A(31)+.1+i*.2,.28,-.7+.14*i) for i in range(int((B(31)-A(31))/.2))];click(W(31,4)-.05,.4);put(sweep(1.0,[600,2400],.4),W(31,4),.2)
[(put(thump(95+12*i,50,.18,12),W(32,1)-.05+i*.22,.4,-.5),put(thump(95+12*i,50,.18,12),W(32,1)+.05+i*.22,.36,.5)) for i in range(6)];click(B(32)-.1,.4)
put(pop(520),A(33),.26);put(chirp(900,400,.18,4),W(33,2)-.1,.22);put(clack(1.5),W(33,2),.32);[put(boing(.25,420+100*i),W(33,3+2*i)-.03,.24,-.4+.8*i) for i in range(2)]
put(sweep(.4,[500,2200],.5),A(34)-.02,.26);strokes(W(34,1),4,.6,.26);yip(W(34,4),3,.22)
# ===== scene 4: Mezo, the lid of the pot, the bridge
yip(A(35),2,.24);big(W(35,1)-.03,.36,(523.3,659.3,784));put(thump(70,38,.4,8),W(35,5)-.05,.5);put(clack(1.0),W(35,5)+.25,.3)
put(boing(.35,460),A(36)+.05,.24);put(chirp(900,1300,.2,3),B(36)-.1,.2)
put(chirp(300,600,.4,3),A(37),.2);lid(W(37,3)-.03,.5);[lid(W(37,4)+.2+i*.22,.24,(-1)**i*.4) for i in range(3)];sob(B(37)-.05,2,.18)
sob(A(38),2,.2);c=C(38,2);bubbles(c,1.2,.28);hissfx(c,1.0,.14);put(boing(.35,300),B(38)-.05,.22)
[(put(sweep(.18,[900,2400],.8),W(39,k)-.12,.36,p),put(thump(120,60,.18,12),W(39,k),.42,p),yip(W(39,k)+.15,1,.2)) for k,p in ((2,-.5),(6,.5))]
water(A(40),1.6,.24);[put(pop(500+90*i),A(40)+.3+i*.24,.18) for i in range(4)];put(clack(.5),W(40,4)-.03,.4);put(boing(.35,220),W(40,5)-.05,.24)
harrumph(A(41),.26);crunch(A(41)+.1,4,.24,.18);c=C(41,3);[put(thump(90-8*i,40,.3,9),c+.05+i*.2,.42) for i in range(4)];water(c+.3,1.5,.34)
water(A(42),1.6,.16);put(chirp(500,900,.3,3),W(42,2),.2);tick(W(42,3),4,1.0,.26);put(boing(.35,260),B(42)-.05,.24)
water(A(43),1.4,.24);put(pop(420),W(43,2)-.02,.3);put(pop(560),W(43,3)-.02,.3);put(boing(.4,340),W(43,5)-.05,.3)
put(chirp(900,600,.12,5),W(44,1)-.05,.3);put(chirp(860,560,.12,5),W(44,1)+.12,.26);water(W(44,2),.8,.3);put(boing(.3,520),B(44)-.12,.32)
put(chirp(900,150,.6,2),A(45),.26);snowhit(W(45,2)+.05,.4);c=C(45,3);put(bell(392,1.6,3),c+.05,.24);put(pad([110,164.8],1.0,.2,.5),c,.24)
put(chirp(400,800,.4,2),A(46),.18);heart(W(46,3),4,.34,.34);bubbles(W(46,4),.9,.24);put(clack(1.4),B(46)-.12,.36);purr(B(46)-.08,659.3,.16)
# ===== scene 5: ice under the sun of Africa
gust(A(47),1.6,.14);put(pad([146.8,220,293.7],1.6,.3,.6),A(47),.2);put(sweep(.8,[2600,900],.5),W(47,2),.24)
[put(chirp(900-60*i,500-40*i,.14,5),A(48)+.1+i*.26,.2) for i in range(5)];splat(B(48)-.15,.3)
put(sweep(.6,[900,3400,1200],.8),W(49,3)-.35,.42);put(impact(),W(49,3)-.02,.42);ice(W(49,1),.3);stars(W(49,3),5,.7,.1)
grind(A(50),B(50)-A(50),.42);[ice(W(50,k)-.03,.26) for k in (1,3)];put(sweep(.8,[4200,2600],.4),W(50,4)-.1,.26)
[put(chirp(220,140,.5,3),A(51)+.2+i*.8,.2) for i in range(3)];put(boing(.35,430),B(51)-.05,.24)
[(put(thump(110,55,.2,12),W(52,k)-.03,.45,p),put(sweep(.35,[4000,2200],.4),W(52,k),.24,p)) for k,p in ((3,.2),(5,.6))]
ice(A(53)+.05,.34);put(sweep(.5,[3200,900],.8),W(53,1),.24);c=C(53,3);[put(pop(420+80*i),c+.06+i*.14,.26,-.5+.25*i) for i in range(5)];gust(c,1.0,.1)
servo(A(54),B(54)-A(54),.2);[put(thump(100,60,.12,14),A(54)+.3+i*.5,.3,-.4+.4*i) for i in range(3)];put(bell(987.8,.6,5),A(54),.18);put(bell(784,.6,5),A(54)+.18,.18)
put(clack(.5),W(55,2)-.03,.4);grind(W(55,3)-.05,1.6,.4);put(sweep(1.4,[500,1900],.4),W(55,3),.22)
grind(A(56)+.05,1.6,.4);[click(W(56,3)-.05+i*.22,.3) for i in range(4)];[ice(W(56,5)+i*.1,.22) for i in range(3)]
grind(A(57),W(57,3)-A(57),.34);click(W(57,3),.5);big(W(57,5)-.05,.62)
[put(pop(480+70*i),A(58)+.15+i*.2,.24,-.6+.2*i) for i in range(6)];purr(W(58,4),587.3,.18)
# ===== scene 6: the hall and the snowballs
[put(chirp(180+20*(i%3),140,.12,5),A(59)+.05+i*.16,.14,math.sin(i*2)*.7) for i in range(5)];put(clack(.5),W(59,3)-.03,.4);grind(W(59,4)-.02,1.2,.4)
harrumph(A(60),.3);[throw(A(60)+.25+i*.13,.28,-.6+.15*i) for i in range(9)];[snowhit(A(60)+.5+i*.16,.3,math.sin(i*2)*.7) for i in range(8)]
throw(W(61,1)-.1,.34);snowhit(W(61,1)+.18,.5);harrumph(W(61,6),.24);put(boing(.3,260),B(61)-.05,.22)
throw(W(62,1)-.1,.34);put(sweep(.2,[1200,3000],.5),W(62,2),.24);snowhit(W(62,3),.5,.3);paper(W(62,3)+.03,.28,.3)
[throw(A(63)+i*.2,.2,(-1)**i*.6) for i in range(4)];[snowhit(W(63,2)+i*.26,.36,-.2+.1*i) for i in range(4)];put(boing(.3,440),B(63)-.05,.24)
put(pop(560),W(64,2)-.02,.32);put(clack(1.0),W(64,4)-.05,.42);purr(W(64,4),659.3,.2);put(boing(.3,520),B(64)-.03,.22)
grind(A(65),1.8,.42);put(thump(70,34,.6,6),W(65,1)-.03,.6);sting(W(65,2)-.03,.5);put(pad([82.4,123.5],1.6,.1,.6),W(65,4),.28)
put(clack(.4),A(66)-.03,.5);tick(A(66)+.2,5,1.6,.24);put(bell(196,1.6,2.4),W(66,4),.24);gust(A(66)+.2,1.6,.1)
put(sweep(1.2,[400,1200,500],.5),A(67),.26);c=C(67,3);chime(c+.05,(392,587.3,784),.16);put(sweep(.8,[1400,400],.4),c,.22)
pencil(A(68),7,.12,.24);put(bell(987.8,.5,7),W(68,0)+.4,.2);[put(sweep(.16,[2400,3600],.3,[0,1,0]),W(68,2)+i*.24,.24) for i in range(5)];harrumph(B(68)-.1,.24)
[put(chirp(240+20*i,330+24*i,.3,3),A(69)+i*.45,.24) for i in range(4)];put(boing(.45,180),W(69,3)-.02,.28)
put(clack(.6),W(70,1)-.03,.4);c=W(70,4)-.05;put(impact(),c,.45);tick(c,18,1.0,.24);[put(clack(.7+.04*(i%8)),c+i*.05,.24,math.sin(i*1.1)*.7) for i in range(20)]
put(chirp(500,250,.4,3),W(71,2)-.05,.24);c=C(71,3);put(impact(),c,.42);grind(c+.05,1.1,.36);put(bell(293.7,1.4,3),W(71,4),.24)
# ===== scene 7: Greenland
gust(A(72)-.05,2.6,.2);water(W(72,4),1.4,.24);put(chirp(155,150,1.0,1.5),W(72,5)-.1,.24);[ice(W(72,6)+i*.3,.2) for i in range(2)]
gust(A(73),1.6,.22);purr(W(73,3),587.3,.2);crunch(A(73)+.2,3,.3,.24);[put(clack(1.8),W(73,5)+i*.09,.2) for i in range(4)]
[put(clack(1.9+.1*(i%2)),A(74)+.02+i*.07,.2,(-1)**i*.2) for i in range(12)];ice(W(74,2),.36);put(boing(.3,480),B(74)-.03,.22)
gust(A(75),1.8,.24);put(pad([98,146.8],1.6,.3,.6),A(75),.24);c=C(75,3);put(clack(.7),c+.1,.36);crunch(c+.3,3,.28,.24)
crunch(A(76)+.05,8,.24,.28);gust(A(76),2.6,.26);[put(bell(392+40*i,.5,7),W(76,2)+i*.13,.16) for i in range(5)];c=C(76,4);[ice(c+.1+i*.22,.28,) for i in range(4)];put(chirp(700,120,1.0,1.5),c+.2,.24)
door(A(77)-.05,.44);gust(A(77),1.0,.24);[put(bell(1318.5+120*i,.4,9),W(77,3)+i*.14,.16) for i in range(3)];water(W(77,4),.7,.18);purr(B(77)-.1,523.3,.18)
stars(A(78)+.2,16,1.8,.12);tick(W(78,2),10,.8,.12);chime(W(78,4),(523.3,659.3,784,1046.5,1318.5),.18)
crunch(A(79)+.05,8,.34,.24);gust(A(79),3.2,.26);put(pad([110,164.8,220],2.2,.5,.9),W(79,4),.3)
gust(A(80),1.6,.14);sob(W(80,1),2,.18);put(pad([98,146.8,196],2.0,.4,.8),W(80,2),.24);put(bell(784,1.4,3),W(80,4),.12)
gust(A(81),2.2,.12);put(pad([130.8,196,261.6,329.6],2.6,.6,.9),A(81),.3);[put(bell(f,1.6,3),W(81,3)+i*.4,.13) for i,f in enumerate((784,659.3))];ice(W(81,4),.2)
grind(A(82),1.3,.3);[ice(A(82)+.2+i*.3,.18) for i in range(3)];c=C(82,2);grind(c,1.6,.44);put(thump(56,34,.9,5),c+.05,.4)
put(pad([146.8,220,293.7,370],1.8,.4,.9),A(83)-.02,.32);put(bell(587.3,1.8,3),A(83)+.05,.2);put(sweep(1.0,[500,1700],.4),A(83),.2)
# ===== scene 8: Marie Tharp
[ice(A(84)+.05+i*.085,.2) for i in range(20)];put(pad([87.3,130.8],2.0,.2,.7),A(84),.24);put(clack(.4),W(84,4)-.03,.42)
put(clack(.6),A(85)-.02,.4);put(sweep(.4,[700,2400],.5),A(85),.26);bubbles(W(85,3),1.0,.26);put(sweep(.8,[1600,400],.4),W(85,4),.22)
chime(A(86),(440,554.4,659.3,880),.2);put(impact(),A(86),.36);c=C(86,2);pencil(c+.05,8,.14,.28);water(c+.4,1.0,.16)
put(clack(.4),W(87,1)-.03,.44);put(chirp(165,155,.8,2),W(87,4)-.1,.24);c=C(87,5);pencil(c+.05,7,.15,.28);water(c+.2,1.2,.16)
put(boing(.3,420),A(88)+.05,.24);[water(W(88,1)+i*.5,.4,.22) for i in range(3)];purr(W(88,4),587.3,.2);put(pop(600),B(88)-.1,.24)
ping(W(89,2)-.05,.34,.75);ping(W(89,4),.28,.7);water(A(89),2.0,.16)
ping(A(90)+.1,.32,.5);ping(W(90,1),.3,1.2);put(chirp(500,120,1.0,1.6),W(90,4)-.05,.22);water(A(90),1.8,.14)
[(put(clack(1.1+.1*i),W(91,k)-.03,.4,-.4+.4*i),put(bell(523.3*2**(i*3/12),.7,5),W(91,k),.18)) for i,k in enumerate((0,2,4))];put(sweep(.7,[500,2600],.5),W(91,5)-.1,.32);grind(W(91,5),.9,.34);big(W(91,6)-.03,.42)
put(sweep(1.8,[400,2400,900],.4),A(92),.26);[put(thump(110,60,.16,12),W(92,1)+i*.13,.26,-.6+.13*i) for i in range(10)];water(W(92,6)-.05,1.0,.24)
rip(W(93,2)-.1,.7,.38);put(impact(),W(93,3)-.03,.46);lava(W(93,4),1.4,.32);grind(W(93,5)-.05,1.0,.36)
harrumph(W(94,1),.26);[put(sweep(.14,[1500,2600,1300],.6,[0,1,0]),W(94,2)+i*.17,.3,(-1)**i*.4) for i in range(6)]
[(paper(A(95)+.05+i*.36,.28,-.3+.2*i),pencil(A(95)+.15+i*.36,2,.1,.24)) for i in range(4)];put(clack(.5),W(95,3)-.03,.44);put(bell(587.3,1.0,4),B(95)-.12,.2)
[put(thump(66,36,.3,8),W(96,1)+i*.24,.42,math.sin(i*2)*.6) for i in range(4)];[put(pop(380+36*i),W(96,4)+i*.09,.24,-.7+.14*i) for i in range(11)];click(B(96)-.12,.44)
[put(clack(.5),A(97)+.03+i*.2,.46) for i in range(3)];put(impact(),A(97)+.4,.3);purr(W(97,4),659.3,.2);put(boing(.35,460),B(97)-.05,.26)
# ===== scene 9: down into the crack
put(clack(.6),A(98)-.02,.4);water(A(98),2.2,.3);put(chirp(420,130,1.8,1.4),W(98,1),.24);servo(A(98)+.2,1.8,.16);ping(W(98,3),.24,.6)
[water(A(99)+i*.6,.5,.26) for i in range(4)];put(chirp(700,240,1.4,1.4),W(99,3)-.05,.22);chime(W(99,5),(784,987.8,1174.7),.16)
lava(A(100),W(100,3)-A(100),.36);hissfx(W(100,4)-.05,.9,.34);put(clack(.5),W(100,5)+.05,.42);put(thump(80,42,.4,8),W(100,6),.5);purr(W(100,6),523.3,.16)
lava(A(101),1.4,.28);put(pop(620),W(101,1)-.02,.32);purr(W(101,2),659.3,.2);[put(pop(480+80*i),W(101,4)+i*.22,.24) for i in range(3)]
[put(bell(f,1.4,4),A(102)+.05+i*.24,.18,-.3+.2*i) for i,f in enumerate((784,659.3,523.3,784))];put(boing(.3,600),B(102)-.1,.24)
grind(A(103),B(103)-A(103),.4);[put(chirp(300,700,.4,2),W(103,3)+i*.25,.2,(-1)**i*.7) for i in range(3)]
put(pop(700),W(104,3)-.02,.32);chime(W(104,3),(1046.5,1318.5),.14);[put(pop(600-70*i),W(104,3)+.2+i*.17,.22,-.6+.24*i) for i in range(5)];put(thump(90,50,.3,9),W(104,7)-.04,.5);harrumph(B(104)-.1,.24)
servo(A(105),B(105)-A(105),.24);[put(clack(.8+.1*(i%2)),A(105)+.1+i*.2,.22) for i in range(9)];put(boing(.3,360),W(105,3)-.03,.24)
put(sweep(.12,[2600,900],.5),A(106),.2);[put(clack(1.4),W(106,2)-.05+i*.12,.42) for i in range(2)];sting(W(106,3)-.05,.4);put(bell(1568,.6,7),W(106,2),.2)
put(pad([73.4,110,146.8],B(107)-A(107)+.3,.2,.6),A(107)-.02,.34);put(sweep(.7,[1800,300],.5),W(107,1)-.05,.3);lava(W(107,2),1.2,.34);put(impact(),W(107,3)-.05,.44)
lava(A(108),1.6,.36);put(sweep(.5,[400,1600],.5),W(108,1)-.1,.26);c=C(108,3);bubbles(c,1.8,.34);lid(c+.2,.24);lid(W(108,5),.2);hissfx(W(108,5),.8,.2)
lid(A(109),.5);yip(W(109,1),3,.24);[put(clack(1.6),W(109,2)+i*.08,.22) for i in range(8)];lid(B(109)-.12,.34)
put(sweep(.5,[500,2600],.5),W(110,1)-.1,.28);big(W(110,3)-.03,.5);sting(W(110,1),.3);put(boing(.35,330),B(110)-.05,.24)
[(put(sweep(.16,[700,2400],.5,[0,1,0]),A(111)+.05+i*.34,.3,(-1)**i*.5),put(clack(.9),A(111)+.15+i*.17,.2)) for i in range(6)];put(sweep(.8,[500,1400,500],.5),A(111),.2);put(boing(.3,520),B(111)-.05,.24)
# ===== scene 10: as slow as your nails
put(clack(.5),A(112)-.03,.44);put(chirp(700,300,.3,3),W(112,1),.24);c=C(112,2);put(sweep(.3,[800,2600],.6),c,.26);put(chirp(300,520,1.4,1),c+.1,.2);grind(c+.1,1.2,.22)
put(boing(.3,480),A(113),.24);tick(W(113,1),4,1.0,.28);put(boing(.3,260),B(113)-.05,.22)
tick(A(114),14,B(114)-A(114),.24);put(chirp(280,820,B(114)-A(114),1),A(114)+.05,.2);grind(W(114,2),1.2,.34)
gust(A(115),1.0,.1);grind(W(115,3)-.05,1.0,.3);[(put(thump(140,70,.16,14),W(115,6)-.05+i*.2,.5,-.4+.4*i),put(clack(1.0+.1*i),W(115,6)-.05+i*.2,.36)) for i in range(3)];chime(B(115)-.1,(587.3,784,987.8),.16)
[put(bell(1760,.14,18),A(116)+.1+i*.22,.17,-.5+.12*i) for i in range(9)];put(sweep(.5,[1200,3600],.3),W(116,2)-.05,.24);click(B(116)-.1,.34)
harrumph(A(117),.26);put(chirp(900,240,.9,1.6),W(117,2)-.05,.28);put(clack(.4),W(117,4)-.03,.4);put(boing(.3,300),B(117)-.04,.22)
put(sweep(.4,[1800,900],.5),A(118),.24);put(pad([130.8,196,261.6,329.6],2.0,.3,.8),A(118),.3);put(bell(523.3,1.4,3),W(118,2),.2)
# ===== scene 11: the slowest crash in the world
put(impact(),A(119),.4);[(put(thump(110,55,.16,13),A(119)+.3+i*.42,.46,(-1)**i*.3)) for i in range(5)];grind(A(119)+.2,1.8,.26);big(W(119,4)-.03,.4)
water(A(120),2.0,.3);gust(A(120),2.0,.16);put(chirp(330,420,.6,2),W(120,2),.18);purr(B(120)-.1,523.3,.14)
put(boing(.3,440),A(121),.24);water(A(121),1.2,.18);put(pop(560),W(121,1)+.5,.3);[put(chirp(420,330,.2,4),W(121,2)+i*.24,.2) for i in range(2)];put(clack(.9),W(121,2),.34)
grind(A(122)-.02,W(122,1)-A(122)+.2,.4);put(impact(),W(122,1)+.12,.7);put(thump(60,30,.8,5),W(122,1)+.12,.7);[put(clack(.5+.1*(i%4)),W(122,1)+.2+i*.06,.3,math.sin(i*2)*.7) for i in range(10)];put(chirp(120,420,1.0,1.4),W(122,3)-.4,.3);[put(thump(90+14*i,50,.2,12),W(122,3)-.3+i*.13,.4,-.5+.16*i) for i in range(7)]
[put(clack(1.3),A(123)-.03+i*.1,.3) for i in range(2)];put(bell(1046.5,.7,6),A(123),.22);put(chirp(500,560,.5,2),W(123,2),.18);[put(sweep(.2,[500,300],.8,[0,1,0]),W(123,5)-.1+i*.32,.2,.5) for i in range(3)];put(boing(.35,220),B(123)-.05,.24)
gust(A(124),2.2,.32);crunch(A(124)+.15,4,.34,.24);c=C(124,5);put(sweep(.3,[900,3400],.5),c,.32);big(c+.05,.42,(659.3,784,1046.5,1318.5));water(W(124,6)-.05,1.0,.2)
gust(A(125),1.6,.18);put(sweep(.3,[600,2200],.7),A(125)+.05,.32);put(pop(400),A(125)+.25,.3);water(W(125,1),.9,.12);put(boing(.35,460),B(125)-.05,.26)
water(A(126),1.2,.34);grind(A(126)+.1,2.0,.36);put(sweep(2.0,[300,3000],.4),A(126)+.1,.28);gust(A(126)+1.2,1.4,.24);big(B(126)-.3,.42)
steps(A(127)+.05,10,.24,.34,.5);[put(boing(.2,320+40*(i%3)),W(127,2)+i*.45,.18,-.5+.3*i) for i in range(4)];purr(W(127,5),587.3,.18)
grind(A(128)+.1,2.2,.34);stars(A(128),9,1.8,.1);click(W(128,4),.4);click(B(128)-.1,.4)
yip(A(129),2,.24);sob(A(129)+.4,2,.16);put(thump(110,60,.18,12),W(129,2)-.04,.5);water(W(129,2),1.4,.18);[put(chirp(700,1100,.12,4),B(129)-.1+i*.16,.2,.6) for i in range(2)]
# ===== scene 12: you were right
gust(A(130),2.4,.2);put(clack(.5),W(130,0)-.02,.34);put(pad([110,164.8,220],2.2,.4,.7),A(130),.28);put(bell(440,1.4,3),W(130,2),.16)
gust(A(131),2.8,.24);put(pad([146.8,220,293.7,440],2.8,.3,.9),A(131),.3);chime(W(131,4)-.03,(587.3,880,1174.7),.2);grind(W(131,5),1.2,.3);[put(bell(1318.5,1.4,3),B(131)-.1+i*.35,.09/(i+1),(-1)**i*.6) for i in range(3)]
stars(A(132)-.05,8,1.0,.13);purr(A(132),523.3,.2);[put(clack(.8),A(132)+.4+i*.17,.2) for i in range(2)];paper(W(132,2)-.05,.34);click(W(132,4)-.03,.3)
[throw(A(133)+.1+i*.5,.22,(-1)**i*.6) for i in range(5)];snowhit(W(133,6)-.05,.5,-.3);put(boing(.3,480),B(133)-.03,.22)
put(clack(.4),W(134,1)-.03,.55);paper(A(134),.34);put(thump(70,40,.3,9),W(134,1),.5);put(sweep(.6,[1800,300],.5),W(134,2)-.08,.3);lava(W(134,3),1.6,.34);put(boing(.25,520),W(134,5),.2)
put(boing(.3,440),A(135),.24);put(chirp(500,900,.4,3),W(135,3)-.1,.22);throw(W(135,3)+.15,.44);snowhit(W(135,3)+.6,.7);put(impact(),W(135,3)+.6,.4)
snowhit(A(136),.5);put(clack(.7),W(136,2),.36);[put(chirp(200+24*i,150+20*i,.12,5),W(136,3)+i*.16,.24) for i in range(6)];purr(B(136)-.1,523.3,.16)
# ===== scene 13: the question, the invitation, the next case
put(clack(.5),A(137)-.03,.4);put(sweep(.4,[600,2400],.5),W(137,1)-.05,.26);put(impact(),W(137,2)-.03,.42);chime(W(137,3),(523.3,784),.16)
[put(chirp(330+40*(i%4),260+40*(i%4),.1,5),W(138,3)-.1+i*.12,.18,math.sin(i*1.9)*.7) for i in range(8)];c=W(138,5)-.05;put(np.sin(2*np.pi*np.cumsum(70+60*tt(1.5)/1.5)/S)*np.minimum(1,tt(1.5)/.3)*np.minimum(1,(1.5-tt(1.5))/.4)*(.6+.4*np.sign(np.sin(2*np.pi*19*tt(1.5)))),c,.24);gust(c,1.6,.24);big(W(138,7)-.03,.42)
put(boing(.3,460),A(139),.26);[put(pop(500+60*i),W(139,2)+i*.09,.26,-.4+.13*i) for i in range(7)];purr(W(139,2)+.2,659.3,.2);put(clack(1.2),W(139,4),.3)
sob(A(140),3,.24);lid(W(140,3)-.03,.44);bubbles(W(140,4),1.0,.26)
[put(pop(460+70*i),A(141)+.2+i*.14,.3,-.2+.2*i) for i in range(5)];purr(W(141,3),587.3,.18)
put(pad([98,146.8,185],B(142)-A(142)+.2,.2,.7),A(142),.32);water(W(142,3)-.1,1.2,.2);put(sweep(1.1,[500,2600],.4),W(142,4)-.2,.26);sting(W(142,5)-.05,.4);chime(W(142,6),(440,554.4,659.3,880),.18)
[(snap(A(143)+.05+i*.476,.42),put(sweep(.3,[5200,2200],.4),A(143)+.05+i*.476,.24)) for i in range(max(2,int((B(143)-A(143))/.476)))];put(boing(.3,500),B(143)-.04,.24)
put(pad([110,130.8,164.8],B(144)-A(144)+.2,.3,.7),A(144),.28);put(sweep(1.2,[2600,900],.5),A(144)+.5,.24);put(bell(392,1.6,3),W(144,5),.2)
put(sweep(.35,[700,2600],.5),A(145)-.05,.26);put(pop(640),W(145,0)+.05,.34);purr(W(145,2),587.3,.2)
[put(clack(.7+.06*i),W(146,i)-.03,.45) for i in range(3)];put(impact(),W(146,3)-.05,.46);gust(A(146),2.0,.2);put(bell(523.3,1.6,3),B(146),.18)
[put(thump(110,55,.12,14),A(147)+.05+i*.2,.38,(-1)**i*.4) for i in range(int((END-.6-A(147))/.2))];lid(W(147,3)-.03,.4);[lid(W(147,3)+.4+i*.4,.18) for i in range(4)];yip(B(147)+.1,3,.24)

# ===== music
cue('Hidden_Agenda',0,W(0,3)-.05,ss=0,g=2,fi=.004,fo=.04);cue('Sneaky_Snitch',W(0,3)-.05,A(2)-.06,ss=0,g=1,fo=.05);cue('Spy_Glass',G(2),A(3)-.05,ss=0,g=2,fo=.04);cue('Bittersweet',G(3),A(4)-.05,ss=0,g=2,fo=.04);cue('Fluffing_a_Duck',G(4),A(6)-.06,ss=0,g=0,fo=.05)
cue('Investigations',G(6),A(8)-.05,ss=0,g=2,fo=.03);cue('Heroic_Age',G(8),A(10)-.05,ss=48,g=1,fo=.04);cue('Gaslamp_Funworks',G(10),W(11,4)-.05,ss=0,g=1,fo=.03);cue('Hidden_Agenda',W(11,4)+.25,A(13)-.06,ss=32,g=2,fo=.05);cue('Investigations',G(13),A(14)-.1,ss=32,g=2,fo=.12)
cue('Frost_Waltz',G(14),A(16)-.05,ss=0,g=1,fo=.05);cue('Spy_Glass',G(16),A(17)-.05,ss=32,g=2,fo=.04);cue('Quirky_Dog',G(17),A(18)-.05,ss=0,g=0,fo=.04);cue('Merry_Go',G(18),A(20)-.05,ss=0,g=0,fo=.05);cue('Carefree',G(20),A(22)-.05,ss=0,g=0,fo=.05);cue('Sneaky_Adventure',G(22),A(23)-.05,ss=0,g=1,fo=.04);cue('Merry_Go',G(23),A(24)-.05,ss=32,g=0,fo=.04);cue('Gaslamp_Funworks',G(24),A(26)-.12,ss=32,g=1,fo=.12)
cue('Magic_Escape_Room',G(26),A(28)-.05,ss=0,g=1,fo=.05);cue('Heroic_Age',G(28),A(29)-.05,ss=0,g=1,fo=.04);cue('Monkeys_Spinning_Monkeys',G(29),A(30)-.05,ss=0,g=0,fo=.04);cue('The_Builder',G(30),A(33)-.05,ss=0,g=1,fo=.05);cue('Quirky_Dog',G(33),A(34)-.05,ss=32,g=0,fo=.04);cue('Spy_Glass',G(34),A(35)-.08,ss=64,g=2,fo=.08)
cue('Fluffing_a_Duck',G(35),A(37)-.05,ss=16,g=0,fo=.05);cue('Monkeys_Spinning_Monkeys',G(37),A(39)-.05,ss=16,g=0,fo=.05);cue('Investigations',G(39),A(40)-.05,ss=48,g=2,fo=.04);cue('Enchanted_Valley',G(40),A(41)-.05,ss=0,g=2,fo=.04);cue('Gaslamp_Funworks',G(41),A(42)-.05,ss=64,g=1,fo=.04);cue('Sneaky_Snitch',G(42),A(43)-.05,ss=32,g=1,fo=.04);cue('Fluffing_a_Duck',G(43),A(45)-.05,ss=32,g=0,fo=.04);cue('Hidden_Agenda',G(45),A(46)-.05,ss=0,g=2,fo=.05);cue('Enchanted_Valley',G(46),A(47)-.12,ss=32,g=2,fo=.12)
cue('Desert_City',G(47),A(48)-.05,ss=0,g=2,fo=.04);cue('Hyperfun',G(48),A(49)-.05,ss=0,g=-1,fo=.04);cue('Heroic_Age',G(49),A(51)-.05,ss=32,g=1,fo=.05);cue('Sneaky_Adventure',G(51),A(52)-.05,ss=16,g=1,fo=.04);cue('Spy_Glass',G(52),A(54)-.05,ss=16,g=2,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(54),A(55)-.05,ss=0,g=-1,fo=.04);cue('Merry_Go',G(55),A(57)-.05,ss=16,g=0,fo=.05);cue('Enchanted_Valley',G(57),A(59)-.12,ss=64,g=3,fo=.12)
cue('Heroic_Age',G(59),A(60)-.05,ss=64,g=1,fo=.03);cue('Run_Amok',G(60),A(63)-.05,ss=0,g=0,fo=.04);cue('Pixel_Peeker_Polka_-_faster',G(63),A(65)-.05,ss=16,g=-1,fo=.04);cue('Scheming_Weasel_faster',G(65),A(66)-.06,ss=0,g=-1,fo=.02);cue('Hidden_Agenda',A(66)+.3,A(67)-.05,ss=48,g=2,fi=.1,fo=.05);cue('Sneaky_Adventure',G(67),A(68)-.05,ss=32,g=1,fo=.04);cue('Gaslamp_Funworks',G(68),A(69)-.05,ss=16,g=1,fo=.04);cue('Quirky_Dog',G(69),A(70)-.05,ss=16,g=0,fo=.04);cue('Hyperfun',G(70),A(71)-.05,ss=32,g=-1,fo=.04);cue('Heroic_Age',G(71),A(72)-.12,ss=16,g=1,fo=.12)
cue('Frost_Waltz',G(72),A(74)-.05,ss=32,g=1,fo=.05);cue('Hyperfun',G(74),A(75)-.05,ss=16,g=-1,fo=.05);cue('Dreamy_Flashback',G(75),A(77)-.05,ss=0,g=3,fo=.05);cue('Merry_Go',G(77),A(78)-.05,ss=48,g=0,fo=.05);cue('Frost_Waltz',G(78),A(79)-.1,ss=64,g=1,fo=.12);cue('Bittersweet',G(79),A(82)-.1,ss=16,g=2,fi=.1,fo=.12);cue('Dreamy_Flashback',G(82),A(84)-.12,ss=32,g=3,fo=.14)
cue('Lightless_Dawn',G(84),A(85)-.05,ss=16,g=3,fo=.03);cue('Magic_Escape_Room',G(85),A(88)-.05,ss=16,g=1,fo=.05);cue('Carefree',G(88),A(89)-.05,ss=32,g=0,fo=.04);cue('Floating_Cities',G(89),A(91)-.05,ss=0,g=3,fo=.05);cue('Magic_Escape_Room',G(91),A(93)-.05,ss=32,g=1,fo=.04);cue('Spy_Glass',G(93),A(94)-.05,ss=48,g=2,fo=.03);cue('Gaslamp_Funworks',G(94),A(95)-.05,ss=48,g=1,fo=.03);cue('The_Builder',G(95),A(96)-.05,ss=32,g=1,fo=.04);cue('Heroic_Age',G(96),A(97)-.05,ss=80,g=1,fo=.04);cue('Comic_Hero',G(97),A(98)-.12,ss=0,g=-1,fo=.12)
cue('Floating_Cities',G(98),A(99)-.05,ss=32,g=3,fo=.04);cue('Fluffing_a_Duck',G(99),A(100)-.05,ss=48,g=0,fo=.04);cue('Lightless_Dawn',G(100),A(101)-.05,ss=48,g=3,fo=.04);cue('Enchanted_Valley',G(101),A(103)-.05,ss=16,g=2,fo=.05);cue('The_Builder',G(103),A(105)-.05,ss=48,g=1,fo=.04);cue('Pixel_Peeker_Polka_-_faster',G(105),A(106)-.05,ss=32,g=-1,fo=.04);cue('Run_Amok',G(106),A(107)-.05,ss=32,g=0,fo=.02);cue('Hidden_Agenda',G(107),A(108)-.05,ss=32,g=2,fo=.04);cue('Desert_City',G(108),A(109)-.05,ss=48,g=2,fo=.03);cue('Monkeys_Spinning_Monkeys',G(109),A(110)-.05,ss=32,g=0,fo=.03);cue('Sneaky_Snitch',G(110),A(111)-.05,ss=16,g=1,fo=.03);cue('Run_Amok',G(111),A(112)-.08,ss=16,g=0,fo=.03)
cue('Carefree',G(112),A(114)-.05,ss=16,g=0,fo=.04);cue('Pamgaea',G(114),A(116)-.05,ss=0,g=1,fo=.05);cue('Floating_Cities',G(116),A(117)-.05,ss=48,g=3,fo=.04);cue('Gaslamp_Funworks',G(117),A(118)-.05,ss=0,g=1,fo=.05);cue('Wholesome',G(118),A(119)-.1,ss=0,g=1,fo=.12)
cue('Comic_Hero',G(119),A(120)-.05,ss=16,g=-1,fo=.04);cue('Merry_Go',G(120),A(122)-.05,ss=64,g=0,fo=.03);cue('Heroic_Age',G(122),A(123)-.05,ss=0,g=1,fo=.04);cue('Quirky_Dog',G(123),A(124)-.05,ss=48,g=0,fo=.04);cue('Fanfare_for_Space',G(124),A(125)-.05,ss=0,g=1,fo=.04);cue('Carefree',G(125),A(126)-.05,ss=48,g=0,fo=.04);cue('Heroic_Age',G(126),A(127)-.05,ss=48,g=1,fo=.04);cue('Pamgaea',G(127),A(129)-.05,ss=32,g=1,fo=.04);cue('Fluffing_a_Duck',G(129),A(130)-.12,ss=0,g=0,fo=.12)
cue('Frost_Waltz',G(130),A(131)-.06,ss=16,g=1,fo=.06);cue('Heroic_Age',G(131),A(133)-.05,ss=64,g=1,fo=.05);cue('Merry_Go',G(133),A(134)-.05,ss=0,g=0,fo=.05);cue('Sneaky_Snitch',G(134),A(135)-.05,ss=48,g=1,fo=.04);cue('Hyperfun',G(135),A(137)-.1,ss=0,g=-1,fo=.1)
cue('Investigations',G(137),W(138,5)-.05,ss=0,g=2,fo=.04);cue('Heroic_Age',W(138,5)-.05,A(139)-.06,ss=48,g=1,fo=.05);cue('Monkeys_Spinning_Monkeys',G(139),A(141)-.05,ss=0,g=0,fo=.04);cue('Carefree',G(141),A(142)-.08,ss=32,g=0,fo=.08)
cue('Lightless_Dawn',G(142),A(143)-.05,ss=32,g=3,fo=.03);cue('Hyperfun',G(143),A(144)-.05,ss=16,g=-1,fo=.03);cue('Hidden_Agenda',G(144),A(145)-.05,ss=0,g=2,fo=.05);cue('Merry_Go',G(145),A(146)-.05,ss=16,g=0,fo=.05);cue('Investigations',G(146),A(147)-.05,ss=0,g=2,fo=.03);cue('Run_Amok',G(147),END-.5,ss=0,g=0,fo=.4)
finish()
