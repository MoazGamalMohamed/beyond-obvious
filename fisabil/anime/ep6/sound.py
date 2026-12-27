# case 6 (Ibn al-Nafis, Galen's book, the Heart): effects on every move + music scene by scene.   python ep6/sound.py TL.json VOICEDIR   (run inside ep6/)
# Tunes: the secret door (Spy Glass), Damascus and Ibn al-Nafis (Ibn Al-Noor / Desert City), Galen (Gaslamp Funworks), the busy Heart (Monkeys Spinning Monkeys / The Builder), the ride through the body (Run Amok / Hyperfun), the lungs (Enchanted Valley), the case (Investigations).
# The voice of this case: the beat of the heart, a door and then a door.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
def splash(t,g=.4,p=0): put(sweep(.45,[1400,5200,900],.9,[0,1,.5,.2,0]),t,g,p);put(thump(150,60,.2,14),t,g*.7,p)
def door(t,g=.7,creak=0):
    if creak: put(chirp(110,75,creak,2.5),t-creak,g*.3)
    put(clack(.35),t,g);put(thump(95,45,.25,12),t,g*.7)
def knock(t,n=3,g=.6,st=.2): [put(clack(.42),t+i*st,g) for i in range(n)]
def lub(t,n,st=.8,g=.5): [(put(thump(84,42,.3,13),t+i*st,g),put(clack(.32),t+i*st,g*.25),put(thump(74,40,.25,15),t+i*st+.26*st,g*.65)) for i in range(n)]     # one door, then the other
def book(t,g=.5): put(clack(.38),t,g);paper(t+.05,g*.6)
def rush(t,d,g=.36): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[180,1400],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.15,(d-q)/.4).clip(0))*(.7+.3*np.sin(2*np.pi*1.4*q));put(x/np.abs(x).max(),t,g)     # blood on the move
def breath(t,d,up=1,g=.34): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[500,3200] if up else [300,2000],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)]/d;x*=(q**1.2*(1-q)**.4 if up else q**.25*(1-q)**1.1);put(x/np.abs(x).max(),t,g)
def snore(t,n=2,st=.95,g=.15): [(put(chirp(165,112,.5,3),t+i*st,g),put(sweep(.35,[1800,900],.4),t+i*st+.5,g*.6)) for i in range(n)]

# ===== scene 1: the door nobody has seen
lub(.1,5,.62,.55);put(pad([82.4,123.5,130.8],A(1)-.2,.2,.6),.05,.34);chime(W(0,1),(440,554.4,659.3),.09);c=W(0,3)-.05;door(c,.8,.5);sting(c,.4);put(boing(.35,360),A(1),.24);put(bell(1568,.5,7),W(1,3),.22);put(bell(1244.5,.7,6),W(1,3)+.18,.2)
[book(W(2,k)-.03,.6) for k in (0,2,4)];put(impact(),W(2,4)-.05,.4);[(paper(A(3)+.15+i*.26,.3,(-1)**i*.6),put(clack(1.6),A(3)+.25+i*.26,.2)) for i in range(8)]
spring(A(4),300,.2);[put(sweep(.12,[800,1700],.5),A(5)+.1+i*.16,.24,-.6+.2*i) for i in range(6)];put(pad([98,104,146.8],B(5)-A(5)+.3,.2,.5),A(5),.3);put(clack(.4),W(6,1)-.03,.55);c=W(6,2)-.05;put(sweep(.9,[2600,300],.8),c,.36);[put(clack(1.0+.2*(i%3)),c+i*.05,.22,math.sin(i)*.6) for i in range(12)]
c=A(7)-.08;put(impact(),c,.45);D=(W(7,2)-A(7)+.3)/8;[put(clack(.5+.05*i),A(7)+i*D,.4,-.7+.2*i) for i in range(8)];chime(W(7,3),(587.3,740,880),.13);put(impact(),W(7,3)-.05,.45);wh(A(8),.4);put(bell(2637,.9,5),W(8,1)-.03,.2);put(sweep(.25,[2200,5200],.4),W(8,1)-.05,.3)
c=A(9)-.12;[paper(c+i*.08,.3) for i in range(4)];put(thump(70,30,1.1,3.4),A(9),.7);sting(W(9,2)-.05,.55);spring(A(10),420,.28);[put(clack(1.5),A(10)+.2+i*.13,.24) for i in range(4)];book(W(10,2)+.12,.8)
rush(A(11),B(11)-A(11)+.2,.24);[put(pop(380+50*(i%5)),W(11,2)+i*.12,.24,-.5+.08*i) for i in range(10)];sting(W(11,2)-.05,.4);wh(A(12),.3);put(impact(),B(12)+.35,.55);door(B(12)+.4,.6);lub(B(12)+.9,3,.62,.4)
# ===== scene 2: four rooms
c=W(13,2)-.05;put(impact(),c,.5);lub(W(13,2),4,.7,.45);put(clack(.6),W(13,5)-.03,.4);D=(B(14)-W(14,1)+.2)/4;[(put(clack(.5),W(14,1)+i*D,.5,-.4+.8*(i%2)),chime(W(14,1)+i*D+.03,(523.3*(1.122**(2*i)),),.16)) for i in range(4)];spring(A(15),300,.22);put(bell(880,.4,9),W(15,1),.18)
put(impact(),A(16)-.05,.5);put(sweep(.4,[500,1800],.5),W(16,3)-.05,.3);lub(W(16,4),2,.6,.5);put(boing(.4,460),A(17),.28);D=.16;[put(thump(90,48,.16,16),A(18)+i*D,.5,(-1)**i*.35) for i in range(int((B(18)-A(18))/D))];put(clack(1.8),B(18)+.05,.5)
put(sweep(1.0,[600,300],.3),A(19),.2);[put(sweep(.7,[500,1600,400],.4),A(19)+i*.8,.14,(-1)**i*.6) for i in range(2)];put(boing(.4,220),B(19)-.1,.22)
rush(A(20),B(20)-A(20),.22);door(W(20,1)-.05,.4);put(pad([82.4,98,123.5],B(20)-A(20),.3,.4),A(20),.28);chime(W(21,3),(659.3,784,987.8,1318.5),.15);door(W(21,1)-.05,.4);wh(A(22),.26);servo(W(22,2),.6,.14);put(clack(.5),W(23,1),.4);put(sweep(.5,[500,2200],.4),W(23,3)-.05,.28);put(impact(),W(23,4)-.05,.3)
wh(A(24),.28);door(W(24,3)-.05,.7);rush(A(24),B(24)-A(24),.16);put(pad([98,116.5,146.8],B(24)-W(24,4)+.5,.2,.6),W(24,4),.34);spring(W(24,5)-.05,240,.2)
# ===== scene 3: Galen's famous answer
c=A(25)-.05;put(impact(),c,.55);put(thump(70,30,.8,4),c,.5);D=(B(25)-W(25,4))/9;[put(pop(520+60*(i%4)),W(25,4)+i*D,.28,math.sin(i*2)*.6) for i in range(9)]
put(impact(),A(26)-.05,.5);crowd(W(26,1),B(26)-W(26,1)+.4,.22);chime(W(26,1),(523.3,659.3,784),.13);door(W(27,1)-.05,.4);hissfx(W(27,1),1.0,.2);put(bell(1318.5,.6,6),W(27,3),.22);[put(clack(.9),A(28)+.1+i*.2,.24) for i in range(4)];spring(A(28),280,.2)
[put(clack(1.6+.2*(i%2)),W(29,0)+i*.1,.24) for i in range(8)];[put(sweep(.28,[700,1500,600],.5),W(29,2)+i*.32,.28) for i in range(3)];gulp(B(29)-.05,.4);put(sweep(.8,[600,1700],.4),A(30),.24);[put(clack(1.6),W(30,1)+i*.22,.2,(-1)**i*.6) for i in range(3)]
put(boing(.3,380),A(31),.18);[put(chirp(1100,700,.06,14),W(31,1)+i*.27,.26,(-1)**i*.5) for i in range(5)];put(clack(.5),W(31,3),.4);paper(A(32),.35);[put(sweep(.12,[2600,900],.5),W(32,3)+i*.22,.24) for i in range(2)];button(B(32)+.02,233.1,.24)
[put(clack(1.3),W(33,1)+i*.18,.22,math.sin(i*2)*.7) for i in range(8)];put(boing(.35,220),W(33,4)-.05,.28);sting(W(33,4)-.05,.34);book(W(34,1)-.03,.55);put(sweep(.7,[900,300],.4),W(34,1),.24)
c=W(35,2)-.05;put(clack(.4),c,.5);knock(W(35,3)-.04,3,.6,.19);chime(B(35)-.1,(587.3,740,880),.12);strokes(W(36,0),12,1.6,.3);[paper(W(36,1)+i*.2,.26,(-1)**i*.6) for i in range(5)];[put(clack(1.1),W(36,3)+i*.07,.34) for i in range(7)];door(W(36,4)-.03,.5)
spring(A(37),340,.24);put(sweep(.18,[900,3600],.6),W(37,4)-.05,.36);put(boing(.4,520),W(37,4)+.05,.3)
# ===== scene 4: into the heart
wh(A(38),.32);chime(W(38,1),(659.3,784,987.8,1318.5),.14);c=B(38)-.35;warp(c,1.5,.44);put(sweep(1.3,[3200,300],.6),c,.36);c=A(39)-1.5;splash(c,.6);put(thump(90,40,.6,6),c,.6);bubbles(c+.1,1.4,.26)
rush(A(39)-1.4,B(41)-A(39)+1.6,.13);lub(A(39)-.9,9,.78,.34);put(chirp(900,1500,.2,8),A(39),.18);knock(W(40,3)-.02,3,.8,.2);[put(chirp(3400,3700,.05,12),A(41)+i*.22,.05) for i in range(5)];put(boing(.35,220),B(41)-.1,.24)
put(sweep(.18,[900,3800],.6),W(42,1)-.08,.42);splat(W(42,1)+.08,.55);[put(boing(.22,300+50*i),A(43)+.1+i*.3,.3) for i in range(3)];put(clack(.4),W(43,2)-.03,.5);put(pop(900),B(43)-.03,.45);servo(A(44),.7,.18);put(clack(.7),W(44,1)-.03,.5);[put(clack(1.5),W(44,2)+i*.12,.26) for i in range(6)]
splash(A(45),.5);rush(A(45),2.4,.26);splash(W(45,3),.36,.4);tick(W(45,4),4,1.2,.28);put(bell(330,.8,5),A(46),.24);put(clack(.7),B(46)+.05,.4);c=W(47,1)-.05;put(impact(),c,.65);door(W(47,2),.6);[put(clack(.5),W(47,k)-.03,.5) for k in (4,6)];chime(B(47)-.1,(523.3,659.3,784),.14)
put(thump(70,30,.9,4),A(48),.6);sting(A(48)-.05,.4);book(W(48,1),.6);strokes(W(48,2),3,.5,.24);put(clack(.5),W(49,1),.45);put(sweep(.9,[500,350],.3),W(49,2),.24);put(impact(),W(49,3)-.05,.65);put(bell(196,1.6,2.4),W(49,4)-.03,.26)
# ===== scene 5: the real doors
door(W(50,1)-.03,.75);put(pad([98,116.5,146.8],B(50)-W(50,2)+.3,.2,.6),W(50,2),.32);steps(W(50,3)-.05,5,.2,.32,.9);wh(A(51),.26);put(bell(1568,.5,8),W(51,1),.14);put(sweep(1.0,[400,900,400],.35),W(51,1),.22);rush(A(51),2.4,.14)
D=(B(52)-W(52,1))/4;[door(W(52,2)-.05+i*.13,.4) for i in range(4)];chime(W(52,2)+.1,(523.3,659.3,784,1046.5),.14);put(clack(.35),W(52,5),.6)
rush(W(53,1),1.0,.36);door(W(53,4)-.04,.7);put(boing(.3,260),W(53,4)+.05,.22);c=W(54,3)-.05
def cymbal(t,g=.5): x=R.standard_normal(int(1.3*S));x=sosfilt(butter(2,[3200,12000],'band',fs=S,output='sos'),x);q=tt(1.3)[:len(x)];put(x/np.abs(x).max()*np.exp(-q*4.2),t,g);put(clack(.5),t,g*.6)
cymbal(W(54,2)-.03,.42);cymbal(c,.36);lub(c+.3,2,.7,.6);spring(A(55),300,.2);[door(W(55,k),.4) for k in (2,3)];wh(A(56),.22);lub(W(56,3),4,.8,.5);door(W(57,0)-.02,.8);door(W(57,2)-.02,.8);lub(B(57)+.1,2,.8,.6)
[put(clack(.9),A(58)+.1+i*.11,.24,math.sin(i*2)*.7) for i in range(8)];put(bell(1568,.4,9),W(58,1)+.2,.16);put(boing(.35,220),W(58,5),.26);button(B(58)+.02,220,.24)
# ===== scene 6: the ride
sting(A(59)-.05,.45);door(W(59,1)-.03,.6,.3);rush(A(59),B(60)-A(59),.26);lub(W(59,3),3,.5,.6);put(riser(1.2),A(60)-.1,.4);c=W(60,1)-.02;put(impact(),c,1.0);put(thump(64,28,1.0,4),c,.8);put(sweep(1.6,[300,4200,900],.7),c,.55);rush(c,B(61)-c+.6,.42)
[put(sweep(.5,[600,2600,700],.6),A(61)-.8+i*.55,.36,(-1)**i*.8) for i in range(int((B(61)-A(61)+.8)/.55))];put(chirp(700,1300,.5,4),A(61),.16);wh(A(62),.4);chime(W(62,1),(659.3,784,987.8),.13);chime(W(62,3),(784,987.8,1318.5),.13);rush(A(62),2.0,.28)
sting(A(63)-.05,.6);[put(thump(80,44,.2,12),W(63,1)+i*.24,.5) for i in range(5)];put(chirp(180,90,.6,3),A(64)+.1,.3);put(boing(.4,200),W(64,3),.26);[put(sweep(.2,[600,1500],.6),W(65,1)+i*.22,.32,(-1)**i*.6) for i in range(3)];gulp(B(65)-.1,.6)
put(chirp(800,1500,.18,9),A(66),.2);put(clack(.6),W(66,1),.4);paper(W(66,3),.35);chime(W(66,4),(784,987.8),.12);put(pop(420),A(67),.35);put(bell(784,.6,6),W(67,2),.16);[put(sweep(.18,[600,1700],.6),A(68)+i*.3,.32,(-1)**i*.6) for i in range(3)];c=B(68)+.08;gulp(c,.8);put(thump(110,50,.3,10),c+.1,.6);put(chirp(300,130,.35,4),c+.7,.26);put(pop(900),c+1.0,.6);put(sweep(.5,[500,3200],.6),c+1.0,.4);splat(c+1.05,.4)
c=W(69,3)-.05;put(sweep(.6,[500,1800],.5),A(69),.24);put(pop(300),c,.6);put(sweep(.7,[3200,400],.7),c+.05,.34);D=(B(70)-A(70)+.2)/26;[put(pop(420+30*(i%9)),A(70)+i*D,.22,math.sin(i*2.1)*.8) for i in range(26)];chime(W(70,4),(784,987.8,1318.5),.12)
put(sweep(1.2,[500,2400],.4),W(71,1)-.05,.32);[put(clack(.8),W(71,5)+i*.28,.45,(-1)**i*.7) for i in range(3)];spring(A(72),340,.22);put(clack(.8),W(72,4),.5);put(pop(700),W(72,4)+.25,.3)
# ===== scene 7: the new clothes
stars(A(73),9,B(73)-A(73)+.3,.08);rush(A(73),2.2,.12);breath(W(74,2)-.05,1.2,1,.44);c=W(74,4);breath(c-.05,1.5,0,.44);c=B(74)+.35;breath(c,1.5,1,.34);breath(c+1.6,1.7,0,.34);put(sweep(1.6,[300,700],.3),A(75)-.1,.24);put(boing(.4,200),W(75,2)-.05,.3)
[put(pop(560+50*(i%5)),W(76,1)+i*.12,.24,math.sin(i*2)*.6) for i in range(9)];chime(W(76,4),(659.3,784,987.8,1318.5),.16);put(sweep(.8,[900,3800],.5),W(76,3)-.05,.28);spring(A(77),440,.24);chime(W(77,2),(784,987.8,1174.7),.12)
[(put(sweep(.35,[500,1900],.5),W(78,1)+i*.3,.28,(-1)**i*.5),put(thump(140,70,.16,14),W(78,1)+.2+i*.3,.35)) for i in range(4)];put(sweep(.6,[1800,600],.6),A(79),.3);put(chirp(3200,3600,.5,3),W(79,2),.05);put(boing(.4,220),W(79,2),.24)
c=A(80);[put(sweep(.6,[500,1800],.4),c+i*.55,.24,-.6+.35*i) for i in range(4)];lub(W(80,3),2,.7,.4);put(bell(1318.5,.8,5),W(80,6),.18);door(W(81,1)-.03,.65);c=W(81,4)-.05;put(riser(.6),c-.6,.24);big(c,.75);put(sweep(1.0,[400,1800,500],.5),c,.34)
[put(clack(.9+.1*(i%2)),A(82)+i*.24,.34,-.4+.1*i) for i in range(8)];[put(sweep(.25,[1800,5200],.3),W(82,2)+i*.26,.26) for i in range(3)];crowd(W(82,1),1.4,.12)
# ===== scene 8: the trial
def gavel(t,n=2): [(put(clack(.38),t+i*.22,.9),put(thump(120,60,.2,12),t+i*.22,.5)) for i in range(n)]
gavel(A(83)-.3,3);put(clack(.35),W(83,2),.6);sting(W(83,4)-.05,.35);wh(A(84),.26);put(sweep(.9,[500,1500],.4),W(84,2),.24);put(boing(.35,300),W(84,7)-.05,.24);[put(sweep(.22,[500,1300,500],.6),A(85)+.1+i*.24,.32) for i in range(8)]
put(boing(.35,360),A(86),.24);put(sweep(.8,[500,2200],.4),W(86,1),.26);put(clack(.8),W(86,2),.4);servo(W(87,2),.6,.16);put(bell(1318.5,.5,7),W(87,3),.18);put(clack(.35),W(87,6)-.03,.8);put(thump(80,36,.5,7),W(87,6),.5)
[put(clack(1.1+.1*(i%2)),W(88,1)+i*.16,.28,.1*i-.6) for i in range(10)];put(bell(1568,.4,9),W(88,4),.16);put(riser(.6),W(89,1)-.6,.24);c=W(89,1)-.05;put(impact(),c,.7);put(sweep(1.4,[300,3200,400],.6),c,.44);put(thump(70,30,.6,6),W(89,5)-.03,.6)
put(thump(90,44,.3,10),A(90),.6);put(thump(90,44,.3,10),W(90,1),.7);put(bell(2093,.7,6),W(90,1)+.2,.2);put(chirp(420,260,.4,4),A(91),.2);put(clack(1.6),W(91,4)-.03,.4);chime(W(92,1),(587.3,740,880,1174.7),.14);put(pad([146.8,185,220],B(92)-A(92)+.2,.3,.6),A(92),.3)
# ===== scene 9: the passages nobody had seen
put(pop(620),A(93),.4);put(bell(1568,.6,6),W(93,1),.18);put(sweep(.8,[500,1300],.4),W(93,2),.2);strokes(W(94,1),7,1.1,.32);[put(pop(700+60*i),W(94,3)+i*.13,.22) for i in range(5)]
[put(boing(.15,360+70*(i%3)),A(95)+.1+i*.24,.24,(-1)**i*.5) for i in range(8)];button(B(95)+.02,246.9,.22);put(clack(.45),W(96,1)-.03,.6);tick(W(96,2),5,1.3,.28);put(bell(330,.9,4),W(96,3),.14)
D=(W(97,3)-A(97))/4;[(put(clack(.6),A(97)+i*D,.45,-.6+.4*i),hissfx(A(97)+i*D+.05,D*.9,.12)) for i in range(4)];c=W(97,4)-.05;put(thump(80,34,.6,6),c,.8);put(impact(),c,.5);chime(c+.1,(784,987.8,1318.5),.13)
wh(A(98),.26);servo(W(98,1),.6,.16);put(chirp(230,180,.18,14),W(98,4),.4);put(chirp(250,190,.18,14),W(98,4)+.24,.36);put(chirp(240,170,.22,14),B(99)+.0,.42);spring(A(99),300,.18)
put(riser(.5),W(100,1)-.55,.22);big(W(100,1)-.05,.6);stars(W(100,2),9,1.4,.09);D=(B(101)-A(101))/14;[put(pop(440+40*(i%4)),A(101)+i*D,.26,-.7+.1*i) for i in range(14)];spring(A(102),300,.2);put(bell(1318.5,.6,6),W(102,3),.2)
put(impact(),A(103)-.05,.5);[put(clack(.45),W(103,k)-.03,.5) for k in (3,5)];door(W(104,0)-.03,.6);c=W(104,2)-.05;put(sweep(.7,[2600,200],.7),c,.36);[put(clack(.6),c+.1+i*.06,.35) for i in range(6)];door(W(104,3)-.03,.55,.3);big(W(104,6)-.05,.75);wh(A(105),.24);put(clack(.5),W(105,1),.35);put(impact(),W(105,2)-.05,.7);chime(W(105,2),(523.3,659.3,784,1046.5),.15)
# ===== scene 10: the lost book
sting(W(106,3)-.05,.55);put(sweep(.7,[2600,250],.7),W(106,3)-.05,.4);spring(A(107),260,.3);put(clack(.4),W(107,1)-.03,.6);snore(A(108)+.1,3,1.0,.17);D=(B(108)-W(108,3)+.2)/7;[(put(sweep(.22,[3000,700],.6),W(108,3)-.1+i*D,.3,-.7+.2*i)) for i in range(7)];put(pad([98,146.8,174.6],B(108)-A(108)+.3,.4,.6),A(108),.28)
crowd(A(109)+.1,1.4,.2);put(bell(1046.5,.9,5),W(109,2),.22);snore(B(109)-.4,1,.9,.16);wh(A(110),.26);[strokes(W(110,2)+i*.45,3,.35,.28) for i in range(3)];put(impact(),W(111,2)-.05,.5);strokes(W(111,3)-.05,8,1.3,.32);chime(B(111)-.15,(587.3,740,880,1174.7),.14)
lub(A(112),3,.62,.5);[put(clack(1.5),W(112,1)+i*.12,.26) for i in range(8)];D=(B(113)-A(113)+.1)/7;[put(thump(74+4*i,36,.35,8),A(113)+i*D,.62,-.7+.23*i) for i in range(7)];splash(W(114,2)-.05,.75);bubbles(W(114,2)+.2,1.2,.24);put(boing(.3,300),A(114),.18)
[put(clack(.7),A(115)+i*.13,.28) for i in range(8)];hissfx(W(115,1),1.0,.24);put(boing(.5,160),B(115)-.2,.3);D=(B(116)-W(116,2)+.2)/5;[put(bell(880*(1.09**i),.6,7),W(116,2)+i*D,.2,-.5+.25*i) for i in range(5)];tick(A(117),4,1.1,.24);spring(W(117,3)-.05,240,.22)
c=W(118,1)-.05;big(c,.85);[put(sweep(.6,[500,1600,500],.5),W(118,2)+i*.55,.32,(-1)**i*.7) for i in range(3)];put(sweep(1.2,[500,1300,500,1300],.4),A(119),.28);put(boing(.6,180),W(119,1),.3)
steps(W(120,2),5,.24,.34,.6);[put(clack(1.2+.05*i),W(120,5)+i*.09,.26) for i in range(12)];put(clack(.6),B(120)-.05,.5);snore(B(120),1,.8,.13);put(impact(),W(121,2)-.05,.5);chime(W(121,2),(587.3,740,880),.13);breath(W(121,3)-.1,.7,0,.5);put(sweep(.7,[4200,900],.8),W(121,3),.32);chime(W(121,4),(659.3,784,987.8,1318.5),.14)
put(chirp(260,420,.5,3),A(122)-.05,.18);tick(W(122,2),3,.7,.28);put(bell(1568,1.0,5),B(122),.18);big(W(123,1)-.05,.65);[put(clack(.9+.1*(i%2)),B(123)-.2+i*.2,.28) for i in range(4)]
# ===== scene 11: the door before birth
put(chirp(420,220,.6,3),A(124),.18);lub(W(124,4),2,.8,.36);put(pad([98,146.8,155.6],B(125)-A(125)+.2,.2,.4),A(125),.3);[put(clack(1.7),A(125)+i*.3,.14,(-1)**i*.7) for i in range(4)];door(W(125,4)-.03,.7,.45);[put(boing(.16,400+70*(i%3)),A(126)+.05+i*.22,.26,(-1)**i*.5) for i in range(9)];crowd(A(126),1.6,.12)
bubbles(A(127),B(127)-A(127)+.3,.14);lub(A(127)+.1,6,.46,.36);stars(A(127),8,3.0,.07,1046.5);rush(W(128,1),1.8,.22);door(W(128,4)-.03,.4);chime(W(128,5),(784,987.8),.11);door(W(129,3)-.03,.55);put(sweep(.8,[500,2400],.5),W(129,6)-.05,.32);put(bell(1318.5,.9,5),W(129,6)+.3,.2)
put(clack(.4),W(130,2)-.03,.7);put(boing(.5,200),W(130,3)-.05,.3);button(B(130)+.02,233.1,.24);tick(A(131),6,1.6,.26);c=W(131,2)
for i in range(3): q=tt(.5);put(sum(np.sin(2*np.pi*np.cumsum((520+130*np.sin(np.pi*q/.5))*m)/S)/m for m in (1,2,3,4))*np.sin(np.pi*q/.5)**.5*.35,c+.05+i*.62,.3)     # the first cry
breath(W(132,0),1.0,1,.46);c=W(132,4)-.05;door(c,1.0,.35);put(impact(),c,.7);D=(B(133)-W(133,1))/8;[door(W(133,1)+i*D,.26) for i in range(8)];put(bell(784,.7,6),W(133,4),.16)
[put(bell(q,.55,7),A(134)+i*.19,.17) for i,q in enumerate((523.3,523.3,587.3,523.3,698.5,659.3))];stars(W(134,1),10,1.4,.09);c=W(135,1)-.05;put(clack(.35),c,.9);put(impact(),c,.65);door(W(135,3)-.02,.95)
# ===== scene 12: the last surprise
put(pad([82.4,98,146.8],B(136)-A(136)+.2,.3,.5),A(136),.34);heart(A(136)+.1,5,.42,.62);put(riser(.8),W(136,5)-.8,.24);sting(W(136,5)-.05,.6);c=A(137)-.03;put(impact(),c,.7);put(boing(.6,170),c+.1,.36);lub(W(137,3),4,.5,.6);door(W(137,2)-.03,.6,.3)
crowd(A(138),2.0,.18);chime(A(138)+.05,(523.3,659.3,784,1046.5,1318.5),.17);[put(boing(.15,420+60*(i%3)),W(138,1)+i*.22,.24) for i in range(6)];book(W(139,1),.45);put(clack(.45),W(139,3)-.03,.55);chime(W(139,5),(659.3,784,987.8,1318.5),.16);put(impact(),W(139,6)-.05,.5)
wh(A(140),.3);put(impact(),W(140,2)-.05,.6);lub(A(141),3,.8,.4);rush(W(141,1),1.6,.16);tick(W(141,5),5,1.6,.34);put(bell(1318.5,.5,7),W(141,5),.18);put(bell(392,1.2,4),W(141,7),.2)
stars(A(142),9,B(142)-A(142),.08);put(sweep(1.6,[700,300],.3),W(142,5)-.05,.24);tick(W(142,7),5,1.0,.3);[put(bell(1568*(1+.01*(i%2)),.35,8),W(143,2)+i*.07,.18) for i in range(9)];put(boing(.4,240),B(143)-.05,.24);[put(sweep(.13,[700,1800],.5),A(144)+i*.17,.28,-.7+.13*i) for i in range(10)];[put(clack(1.5),A(144)+i*.17,.24) for i in range(10)];sting(W(144,3)-.05,.4)
wh(A(145),.3);chime(A(145)+.1,(784,1046.5,1318.5),.14);put(clack(.6),W(145,1),.4);[put(clack(.7+.06*i),W(146,i)-.03,.45) for i in range(3)];put(impact(),W(146,3)-.05,.4);door(A(147)-.02,.6,.3);put(bell(1568,.5,7),W(147,2),.2);chime(W(147,4),(784,987.8,1318.5),.14);put(boing(.4,300),B(147)-.1,.26);button(B(147)+.2,261.6,.26)

# ===== music
cue('Spy_Glass',0,A(6)-.05,ss=0,g=2,fi=.02,fo=.15);cue('Ibn_Al-Noor',G(6),A(9)-.1,ss=0,g=2,fo=.05);cue('Hidden_Agenda',G(9),A(12)-.06,ss=0,g=2,fo=.1);cue('Investigations',G(12),A(13)-.12,hit=B(12)+.35,ss=0,g=2,fo=.35)
cue('Monkeys_Spinning_Monkeys',G(13),A(16)-.05,ss=0,g=0,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(16),A(20)-.1,ss=0,g=-1,fo=.15);cue('Perspectives',G(20),A(24)-.08,ss=0,g=2,fo=.12);cue('Spy_Glass',G(24),A(25)-.05,ss=32,g=1,fo=.05)
cue('Gaslamp_Funworks',G(25),A(30)-.05,ss=0,g=1,fo=.05);cue('Sneaky_Snitch',G(30),A(33)-.1,ss=0,g=1,fo=.12);cue('Gaslamp_Funworks',G(33),A(35)-.08,ss=40,g=1,fo=.1);cue('Desert_City',G(35),A(37)-.05,ss=8,g=3,fo=.05);cue('Fluffing_a_Duck',G(37),A(38)-.1,ss=0,g=0,fo=.05)
cue('Hyperfun',G(38),A(39)-1.55,ss=0,g=-1,fo=.05);cue('Secret_of_Tiki_Island',A(39)-1.4,A(42)-.05,ss=0,g=2,fo=.1);cue('Fluffing_a_Duck',G(42),A(44)-.08,ss=32,g=1,fo=.05);cue('Magic_Escape_Room',G(44),W(47,1)-.06,ss=0,g=1,fo=.04);cue('Comic_Hero',W(47,1)-.05,A(49)-.08,ss=0,g=1,fi=.004,fo=.1);cue('Ibn_Al-Noor',G(49),A(50)-.08,ss=24,g=2,fo=.2)
cue('Sneaky_Adventure',G(50),A(53)-.08,ss=0,g=1,fo=.1);cue('The_Builder',G(53),A(56)-.1,ss=0,g=1,fo=.3);cue('Wallpaper',G(58),A(59)-.06,ss=0,g=0,fo=.03)
cue('Scheming_Weasel_faster',G(59),W(60,1)-.04,ss=0,g=-1,fo=.02);cue('Run_Amok',W(60,1)-.02,A(63)-.06,ss=0,g=0,fi=.004,fo=.03);cue('Scheming_Weasel_faster',G(63),B(68)+.05,ss=32,g=-1,fo=.05)
cue('Floating_Cities',G(69),A(72)-.05,ss=20,g=3,fo=.1);cue('Merry_Go',G(72),A(73)-.1,ss=0,g=0,fo=.2);cue('Enchanted_Valley',G(73),A(75)-.05,ss=48,g=3,fi=.3,fo=.1);cue('Wholesome',G(75),A(80)-.1,ss=0,g=1,fo=.15);cue('Heroic_Age',G(80),A(82)-.05,hit=W(81,4)-.05,ss=48,g=1,fo=.05);cue('Merry_Go',G(82),A(83)-.32,ss=32,g=0,fo=.05)
cue('Gaslamp_Funworks',G(83,.35),A(84)-.06,ss=16,g=1,fo=.05);cue('Investigations',G(84),A(88)-.08,ss=0,g=2,fo=.1);cue('Monkeys_Spinning_Monkeys',G(88),A(91)-.05,ss=16,g=0,fo=.1);cue('Bittersweet',G(91),A(93)-.08,ss=0,g=2,fo=.15)
cue('Mischief_Maker',G(93),A(97)-.1,ss=0,g=1,fo=.1);cue('Dream_Catcher',G(97),A(100)-.1,ss=0,g=3,fo=.05);cue('Frost_Waltz',G(100),A(103)-.06,ss=0,g=2,fo=.05);cue('Ibn_Al-Noor',G(103),A(106)-.08,ss=48,g=2,fo=.1)
cue('Midnight_Tale',G(106),A(110)-.1,ss=0,g=2,fo=.15);cue('Fairytale_Waltz',G(110),A(113)-.05,ss=0,g=1,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(113),W(118,1)-.06,ss=32,g=-1,fo=.03);cue('Carefree',W(118,1)-.05,A(120)-.1,ss=0,g=0,fi=.004,fo=.2);cue('Desert_City',G(120),A(124)-.1,hit=W(121,2)-.05,ss=16,g=3,fo=.3)
cue('Spy_Glass',G(124),A(126)-.05,ss=48,g=1,fo=.03);cue('Quirky_Dog',G(126),A(127)-.08,ss=0,g=0,fo=.15);cue('Dreamy_Flashback',G(127),A(130)-.05,ss=0,g=3,fi=.2,fo=.05);cue('Quirky_Dog',G(130),A(131)-.05,ss=32,g=0,fo=.05);cue('Heroic_Age',G(132),A(134)-.05,hit=W(132,4)-.05,ss=24,g=1,fo=.2);cue('Fairytale_Waltz',G(134),A(136)-.1,ss=32,g=1,fo=.15)
cue('Hidden_Agenda',G(136),A(137)-.03,ss=32,g=2,fo=.02);cue('Comic_Hero',G(138),A(139)-.05,ss=24,g=0,fo=.1);cue('Ibn_Al-Noor',G(139),A(140)-.08,ss=24,g=2,fo=.1);cue('Carefree',G(140),A(142)-.1,ss=32,g=0,fo=.15);cue('Lightless_Dawn',G(142),A(144)-.05,ss=0,g=3,fo=.05);cue('Sneaky_Snitch',G(144),A(145)-.08,ss=32,g=1,fo=.05);cue('Investigations',G(145),A(147)-.06,ss=0,g=2,fo=.05);cue('Fluffing_a_Duck',G(147),END-.35,ss=0,g=1,fo=.25)
finish()
