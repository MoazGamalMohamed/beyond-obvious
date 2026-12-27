# case 5 (Le Verrier, Galle, Newton): effects on every move + music scene by scene.   python ep5/sound.py TL.json VOICEDIR   (run inside ep5/)
# Tunes: the runaway planet (Spy Glass / Floating Cities), Le Verrier and his pen (The Builder / Gaslamp Funworks), Newton (Heroic Age), Galle's night (Enchanted Valley / Dream Catcher), Neptune (Fanfare for Space / Fairytale Waltz), the cake thief (Fluffing a Duck).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
def pull(t,d=.7,g=.3,p=0): q=tt(d);put(np.sin(2*np.pi*np.cumsum(90+50*(q/d)**2+6*np.sin(2*np.pi*7*q))/S)*np.sin(np.pi*q/d)**.6,t,g,p);put(sweep(d,[300,1100],.4),t,g*.6,p)     # the sound of this case: something invisible pulls
def letter_(t): paper(t,.42);put(clack(.7),t+.18,.35)
def violin(t,n=5,g=.12):
    for i in range(n):
        q=tt(.42);f=(440,554.4,659.3,880,659.3,554.4)[i%6];x=sum(np.sin(2*np.pi*f*m*q+.5*np.sin(2*np.pi*5.5*q))/m for m in range(1,9));put(x*np.sin(np.pi*q/.42)**.5,t+i*.36,g*.4,-.3+.15*i)
def dog(t,g=.35): [put(chirp(520,240,.11,9),t+i*.24,g) for i in range(2)]

# ===== scene 1: the planet that runs away
put(pad([98,146.8,155.6],2.6,.1,.8),.05,.36);put(sweep(1.6,[500,2600,900],.5),.05,.34);sting(W(0,2)-.05,.45);pull(W(0,2),1.0,.32,.4);spring(A(1),330,.24);[put(clack(1.5),A(1)+.3+i*.2,.22,(-1)**i*.5) for i in range(3)]
wh(A(2),.28);tick(W(2,3),8,1.5,.32);put(clack(.5),B(2)-.05,.5);pull(W(3,2)-.05,.9,.4,-.3);put(pad([82.4,98,123.5],B(3)-A(3)+.3,.3,.6),A(3),.34);spring(A(4),460,.28);[put(pop(500+90*i),W(4,2)+i*.16,.28,-.4+.8*i) for i in range(2)]
c=A(5)-.05;put(clack(.35),c,.8);put(impact(),c,.4);[paper(W(5,2)+i*.14,.32,(-1)**i*.5) for i in range(4)];sting(W(5,3)-.05,.4)
c=A(6)-.08;put(impact(),c,.45);chime(c+.05,(523.3,659.3,784,1046.5),.13);[put(clack(.8+.15*(i%2)),c+.4+i*.17,.2,.7-.1*i) for i in range(12)];wh(A(7),.34);put(impact(),W(7,1)-.05,.5);strokes(W(7,2),6,.9,.3);put(sweep(.4,[500,2400],.4),W(7,4)-.05,.24)
put(clack(.5),W(8,2),.4);put(sweep(.6,[1600,300],.4),W(8,3),.26);splat(W(8,3)+.55,.2);spring(A(9),300,.24);chime(W(9,3),(784,987.8,1174.7),.11);sting(A(10)-.05,.5);pull(W(10,1)-.05,.9,.36)
wh(A(11),.3);put(impact(),B(11)+.35,.55);strokes(B(11)+.45,8,1.0,.3)
# ===== scene 2: the victim
c=A(12)-.05;put(impact(),c,.45);put(clack(.5),c+.1,.5);chime(W(12,2),(587.3,740,880),.13);stars(A(131),8,B(131)-A(131),.08);violin(W(131,1)-.1,6,.17);violin(W(132,2)-.05,5,.17);spring(A(132),360,.22)
[put(clack(.6+.12*(i%3)),W(133,1)+i*.17,.4,(-1)**i*.4) for i in range(6)];put(sweep(.6,[700,2200],.4),W(133,3),.22);put(sweep(.8,[3200,800],.5),W(133,6)-.05,.32);chime(W(133,6),(1046.5,1318.5),.1)
put(sweep(B(134)-A(134),[280,420,280,420],.3),A(134),.22);[put(chirp(170,115,.55,3),W(134,4)+i*.8,.14) for i in range(2)];put(thump(120,60,.25,10),W(135,1)-.03,.4);spring(W(135,3)-.05,420,.26);chime(W(135,3),(784,987.8),.1)
tick(A(13),6,1.6,.26);put(sweep(1.6,[400,1200],.3),W(13,1),.2);[put(bell(523.3*2**(i/12*2),.5,7),W(13,2)+i*.17,.14) for i in range(9)];spring(W(14,3)-.05,240,.28);put(pop(620),W(14,6),.32);[put(sweep(.12,[2600,900],.5),W(14,6)+.2,.3)]
strokes(A(15),5,.9,.32);[put(clack(1.0),W(15,k)-.03,.4) for k in (1,2)];chime(B(15)-.3,(784,987.8,1318.5),.12);tick(A(16),4,1.2,.32);spring(W(16,2)-.05,220,.26);put(impact(),W(16,3)-.05,.35)
put(sweep(.7,[500,2600],.6),W(17,3)-.05,.36,.4);put(sweep(.9,[2200,300],.6),W(18,2)-.05,.36,-.4);button(B(19)+.02,233.1,.24);[put(bell(1568*(1+.01*(i%2)),.4,8),A(19)+.05+i*.09,.16) for i in range(7)]
put(sweep(1.0,[900,300],.3),W(20,1),.2);[put(clack(1.5),W(20,3)+i*.1,.22) for i in range(3)];put(sweep(.8,[400,1500],.3),W(20,5),.24);spring(A(21),330,.2);put(clack(.35),W(22,1)-.03,.75);put(impact(),W(22,1)-.03,.4);put(riser(.7),W(22,5)-.7,.22);sting(W(22,5)-.05,.45)
# ===== scene 3: three suspects
suspect(A(23)-.1);[put(clack(.8+.05*i),W(23,1)+i*.18,.4,-.6+.6*i) for i in range(3)];suspect(A(24)-.1);[put(clack(1.3),W(24,2)+i*.2,.22,(-1)**i*.6) for i in range(5)]
[put(pop(360+60*i),W(25,1)+i*.12,.26,-.7+.2*i) for i in range(8)];put(boing(.4,240),B(25)-.1,.22);[put(pop(500+60*(i%3)),W(26,1)+i*.14,.22,math.sin(i*2)*.6) for i in range(7)];suspect(A(27)-.1);put(clack(.35),W(27,2),.6)
c=A(28)-.05;put(impact(),c,.55);chime(c+.05,(392,523.3,659.3),.13);[put(thump(180,80,.16,14),W(28,3)+i*.17,.36,(-1)**i*.4) for i in range(4)];wh(A(29),.26);put(clack(.8),W(29,4),.4)
[pull(W(30,k)-.05,.55,.36,-.5+k*.25) for k in (1,)];put(thump(110,50,.3,10),W(30,3)-.03,.5);pull(W(31,1)-.05,.6,.34,-.5);pull(W(31,4)-.05,.6,.34,.3);put(thump(190,80,.15,14),W(31,6)-.03,.5);pull(W(32,1)-.05,.8,.38);spring(B(32)-.15,440,.26)
suspect(A(33)-.1);put(pad([82.4,98,146.8],B(34)-A(33),.4,.7),A(33),.36);put(sweep(1.8,[300,1500],.4),A(34),.26);stars(W(34,2),7,1.2,.06)
# ===== scene 4: the hidden magnet
wh(A(35),.28);put(sweep(1.6,[500,700,600],.35),W(35,3)-.05,.26);[put(clack(1.9),W(35,3)+i*.13,.14,-.6+.1*i) for i in range(12)];spring(A(36),380,.3);steps(W(36,2),6,.12,.4,1.1);put(clack(.35),B(36),.55)
c=W(37,1)-.05;put(sweep(.4,[800,2600],.5),c,.3);put(impact(),W(37,3)-.05,.6);[put(bell(880*(1+.5*i),.8,6),W(37,3)+i*.07,.14) for i in range(3)];pull(W(38,2)-.05,.8,.3);put(clack(1.6),W(38,4),.4);chime(W(38,5),(659.3,784,987.8),.13)
put(sweep(1.0,[400,1600],.4),W(39,1),.24);pull(W(39,2),.9,.34,.4);sting(W(39,5)-.05,.4);pull(W(40,4)-.05,.6,.4,.5);put(sweep(.7,[500,3400],.6),W(40,5)-.05,.4,.4);pull(W(41,3)-.05,.6,.4,-.5);put(sweep(.8,[2600,300],.6),W(41,4)-.05,.4,-.4)
dog(A(42),.4);[put(clack(1.0+.2*(i%2)),W(42,2)+i*.09,.26,math.sin(i)*.4) for i in range(14)];put(sweep(.5,[600,3200],.6),W(42,2),.3,.5);dog(W(42,6)-.1,.34);put(sweep(.5,[2600,500],.6),W(42,6),.3,-.5);put(thump(130,55,.3,10),B(42)-.1,.5)
# ===== scene 5: months of numbers
stars(A(43),12,B(43)-A(43)+.4,.09);put(sweep(1.0,[400,1700],.3),W(43,4),.2);steps(W(44,1),6,.2,.3,.6);put(clack(.8),W(44,4),.35);chime(B(44)-.2,(784,1046.5),.1);[(put(impact(),W(45,k)-.05,.36),put(clack(.8),W(45,k),.4)) for k in (0,2,4)]
[put(clack(.9),W(46,k)-.02,.45) for k in (0,2)];put(clack(.45),W(46,3)-.02,.7);put(sweep(.25,[3200,700],.6),W(46,3)+.1,.3);[strokes(W(46,6)+i*.3,3,.24,.3) for i in range(3)]
[put(pop(400+100*i),W(47,0)+i*.15,.3,-.5+.5*i) for i in range(3)];[put(clack(1.4+.1*(i%5)),W(47,2)+i*.055,.2,math.sin(i*2)*.8) for i in range(30)];put(thump(80,40,.6,6),W(47,4),.4);[paper(A(48)+.1+i*.16,.22,(-1)**i*.6) for i in range(7)]
put(clack(.4),A(49),.5);[put(sweep(.12,[1500,2600],.5,[0,1,0]),W(49,2)+i*.13,.3) for i in range(5)];put(clack(.9),W(49,4)-.03,.5);button(B(49)+.02,220,.24)
[paper(A(50)+.1+i*.17,.24,math.sin(i)*.6) for i in range(int((B(50)-A(50))/.17))];strokes(W(50,2),10,1.4,.3);big(A(51)-.05,.7);put(clack(.35),W(51,4)-.03,.7);put(bell(1568,1.2,4),W(51,4),.2);splat(W(52,1)-.03,.3);spring(B(52)-.1,220,.22)
put(pad([98,116.5,146.8],B(53)-A(53)+.3,.3,.6),A(53),.34);paper(W(53,4),.35);put(boing(.35,260),W(53,2),.18)
# ===== scene 6: the letter and the birthday
put(clack(.45),A(54)-.02,.6);[put(sweep(.35,[500,1500],.4),W(54,2)+i*.3,.24,-.5+.5*i) for i in range(3)];put(sweep(1.2,[900,500],.3),A(55),.18);[put(chirp(300,280,.12,8),A(55)+.2+i*.4,.12) for i in range(3)];spring(A(56),260,.24);put(chirp(260,120,.7,3),W(56,2)-.05,.18)
strokes(A(57)+.1,6,.8,.32);letter_(W(57,1)-.05);[put(sweep(.13,[900,2000],.5,[0,1,0]),W(57,3)+i*.16,.26,-.7+.12*i) for i in range(12)];put(bell(880,.7,6),W(57,6),.14)
letter_(A(58)-.05);[put(clack(1.7+.2*(i%2)),W(58,4)+i*.06,.24) for i in range(14)];heart(W(58,3),2,.4,.4);paper(A(59)-.05,.35);put(sweep(.7,[400,1700],.4),W(59,2),.26);put(bell(1568,1.0,5),W(59,6)-.03,.18);chime(W(59,8),(659.3,784,987.8,1318.5),.14)
put(clack(.35),W(60,2)-.03,.7);sting(W(60,4)-.05,.35);put(boing(.3,220),W(60,4),.2);[put(clack(1.5+.2*(i%3)),W(61,4)+i*.08,.3,math.sin(i*2)*.7) for i in range(8)];[put(bell(q,.5,7),W(61,3)+i*.2,.17) for i,q in enumerate((523.3,523.3,587.3,523.3,698.5,659.3))]
put(pop(700),A(62),.35);put(clack(1.6),A(62)+.05,.4);chime(W(62,3),(784,987.8,1174.7,1568),.14);put(sweep(.6,[1300,500],.4),A(63),.2);put(clack(.5),W(63,4),.4);big(W(63,5)-.05,.5,(587.3,740,880))
# ===== scene 7: the night of the map
put(pad([110,164.8,220],B(65)-A(64),.8,.8),A(64)-.05,.36);[put(chirp(3400,3800,.05,12),A(64)+.2+i*.3,.05,(-1)**i*.7) for i in range(6)];servo(A(65)-.1,.7,.2);stars(W(65,1),16,B(65)-W(65,1)+.3,.10);tick(A(66),4,1.2,.24);spring(W(66,2)-.05,320,.2)
paper(W(67,3)-.05,.45);put(clack(.5),W(67,3)+.25,.45);chime(W(67,4),(659.3,784,987.8),.12);servo(W(68,1),.6,.15);put(bell(1318.5,.5,7),W(68,2),.14);paper(W(68,5),.3);strokes(W(68,7),4,.6,.22)
[(put(bell(1318.5,.6,7),W(69,k)-.03,.18,-.4),put(clack(1.3),W(69,k+1)-.03,.45,.4)) for k in (1,3)];put(bell(1318.5,.6,7),W(70,0)-.03,.16);spring(W(70,2)-.05,360,.28);gulp(B(70)-.05,.4)
heart(A(71),4,.5,.6);put(riser(1.0),B(71)-1.0,.22);put(pad([98,104,155.6],B(71)-A(71)+.2,.3,.3),A(71),.34);c=W(72,2)-.05;big(c,.95);put(thump(70,30,.8,5),c,.5);put(clack(.4),W(72,3),.5)
put(sweep(.4,[2600,700],.5),A(73),.28);put(clack(.35),W(73,1)-.03,.6);spring(W(73,3)-.05,240,.26);crowd(W(73,1),1.0,.14);tick(A(74),4,1.0,.24);chime(W(74,2),(523.3,659.3,784,1046.5),.15);letter_(W(74,7)-.05)
wh(A(75),.26);[put(pop(420+80*i),W(75,3)+i*.12,.22) for i in range(2)];put(sweep(.7,[600,2200],.4),W(76,1)-.05,.26);put(bell(1568,1.0,5),W(76,4),.18);chime(B(76)-.1,(784,987.8,1318.5),.12)
# ===== scene 8: it moved
tick(A(77),5,1.4,.26);put(sweep(.8,[700,1500],.5),W(77,4)-.05,.34,.4);put(pop(640),W(77,4),.3);stars(A(78),6,1.4,.08);steps(W(78,5)-.05,5,.17,.36,.9);put(sweep(.8,[400,900],.4),W(78,4),.2);strokes(A(79),5,.7,.3);letter_(W(79,1)-.05);big(W(79,3)-.05,.6)
put(clack(.4),W(80,1)-.03,.6);put(impact(),W(80,2)-.05,.45);put(sweep(.3,[1600,4000],.5),W(80,2),.28);[put(clack(1.0),W(81,k)-.03,.4) for k in (2,)];[put(bell(1318.5,.5,7),W(81,4)+i*.35,.17,-.4+.8*i) for i in range(2)];put(chirp(180,120,.5,3),W(81,6),.14);spring(A(82),320,.22);put(pop(560),W(82,3),.3)
paper(W(83,3)-.05,.4);put(boing(.3,240),W(83,1),.18);[put(sweep(.16,[900,2300],.6),A(136)+i*.1,.22,math.sin(i)*.6) for i in range(12)];sting(W(136,7)-.05,.45);put(impact(),A(137)-.03,.45);put(boing(.5,180),W(137,1)-.03,.3);put(chirp(700,300,.4,4),W(137,2),.18)
strokes(W(138,0),4,.6,.3);put(clack(.6),W(138,2),.45);put(bell(1318.5,.7,6),W(138,4),.18);spring(B(138)-.1,260,.2);wh(A(84),.28);strokes(W(84,5)-.05,7,1.0,.3);sting(W(84,4)-.05,.3)
sting(A(85)-.05,.5);put(clack(.35),W(85,1)-.03,.7);[put(pop(300+40*i),W(85,2)+i*.1,.24) for i in range(4)];put(clack(.7),W(86,3),.4);chime(W(86,5),(659.3,784,987.8),.13);tick(A(87),4,1.2,.24)
put(riser(.6),W(88,1)-.65,.24);big(W(88,1)-.05,1.0);[put(sweep(.9,[500,1400,500],.5,[0,1,.4,0]),W(88,1)+.2+i*.7,.3,(-1)**i*.5) for i in range(3)];put(impact(),A(89)-.05,.4);[put(clack(.5),A(89)+.3+i*.3,.35) for i in range(3)]
put(clack(.35),W(90,0)-.03,.8);put(clack(.35),W(90,0)+.2,.5);spring(W(90,5)-.05,300,.24);button(B(90)+.02,261.6,.24)
# ===== scene 9: a visit to Neptune
put(riser(.9),A(91)-.2,.3);warp(W(91,2)-.4,1.1,.4);zipup(W(91,3)-.05,.4,.32);[put(clack(1.2),W(91,4)+i*.12,.26) for i in range(3)];put(sweep(2.2,[900,2600],.3),A(92),.26);tick(W(92,5),4,1.4,.28);put(pad([110,164.8,220],B(92)-A(92),.4,.7),A(92),.32)
spring(A(93),340,.24);put(sweep(.7,[600,1900],.4),W(93,1),.22);put(clack(1.7),W(93,2)-.03,.4);hissfx(W(93,2),.7,.14);windfx(A(94)-.2,B(95)-A(94)+.6,.46);put(sweep(1.0,[500,3000,700],.6),W(94,2)-.05,.4,.6);put(sweep(1.4,[300,1200,300],.5),A(95),.36);[put(chirp(700+90*i,1000,.14,8),W(95,2)-.1+i*.2,.18,(-1)**i*.7) for i in range(4)]
put(pad([110,146.8,220,277.2],B(139)-A(139)+.3,.4,.8),A(139),.38);[put(bell(2093*2**((i*7%12)/12),.7,7),W(139,3)+i*.12,.13,math.sin(i*2)*.8) for i in range(16)];put(bell(2637,.9,5),A(140),.22);spring(W(140,1),300,.24);put(bell(420,.7,6),W(140,2)-.03,.28);put(clack(.5),W(140,2),.5)
tick(A(96),3,.9,.22);gulp(W(97,1),.5);put(sweep(.6,[1800,300],.5),W(97,3)-.05,.28);put(sweep(.8,[600,3200],.5),W(97,4)-.05,.3);chime(W(97,6),(784,987.8,1318.5),.13);gulp(W(98,2),.5);[put(pop(520+70*i),W(98,3)+i*.14,.26) for i in range(4)]
put(sweep(1.5,[1200,400],.4),W(141,2)-.05,.3,-.4);put(boing(.35,220),W(141,4)-.05,.2);[put(clack(1.8),W(142,2)+i*.12,.3) for i in range(4)];sting(W(143,1)-.05,.5);put(sweep(.35,[700,3400],.6),W(143,1)-.1,.42);put(clack(.6),W(143,1)+.25,.5);put(clack(.35),W(143,5)-.03,.6)
put(sweep(B(99)-W(99,2),[500,900,500,900,500],.35),W(99,2),.26);tick(W(99,2),12,B(99)-W(99,2),.24);[put(bell(1046.5*(1+i*.12),.8,6),B(99)-.5+i*.12,.16) for i in range(3)]
# ===== scene 10: the planet that was never there
put(pad([98,116.5,146.8],B(101)-A(100),.4,.6),A(100),.34);put(sweep(1.0,[500,1800],.4),W(100,2)-.05,.26);pull(W(100,5)-.05,1.0,.34,.4);steps(A(101),4,.2,.3,.6);sting(W(101,3)-.05,.45)
suspect(A(102)-.1);put(impact(),W(102,4)-.05,.7);hissfx(W(102,4),1.0,.22);chime(W(102,4),(440,554.4,659.3),.13);[put(sweep(.5,[500,900],.4),A(103)+.1+i*.5,.22,(-1)**i*.6) for i in range(5)];tick(W(103,3),8,1.2,.28);tick(A(104),4,1.2,.22)
c=A(105)-.03;put(clack(.35),c,.8);put(impact(),c,.55);put(sweep(1.2,[2600,150],.7),W(105,4)-.05,.4);put(pad([73.4,110,116.5],1.8,.1,.9),W(105,4),.34);sting(A(106)-.05,.45);[paper(W(106,2)+i*.12,.3,(-1)**i*.6) for i in range(5)];put(clack(.4),W(106,2)-.03,.6)
chime(W(107,1),(784,1046.5),.12);sting(W(107,3)-.05,.4);put(boing(.4,200),W(107,5)-.05,.26);put(impact(),A(108)-.05,.5);put(clack(.4),W(108,3)-.02,.7);put(clack(.4),W(108,3)+.18,.6);button(B(108)+.02,196,.24)
wh(A(109),.34);big(W(109,1)-.05,.75);strokes(W(109,2)-.05,5,.7,.3);put(sweep(1.6,[700,180],.5),W(110,4)-.1,.36);put(pad([82.4,123.5,164.8],B(110)-A(110)+.3,.3,.7),A(110),.38);put(thump(60,28,1.0,4),W(110,4),.5)
put(bell(987.8,.8,5),W(111,4)-.03,.2);put(clack(.7),W(111,1),.4);put(impact(),W(111,6)-.05,.55);chime(W(111,7),(523.3,659.3,784,1046.5),.14)
put(sweep(2.0,[300,700,350],.4),W(144,1)-.05,.3);stars(W(144,2),12,1.8,.08);[pull(W(145,2)-.1+i*.3,.6,.32,(-1)**i*.6) for i in range(2)];put(pad([65.4,98,103.8],B(146)-A(146)+.4,.4,.8),A(146),.44);heart(W(146,3),4,.42,.6);put(sweep(1.4,[900,200],.5),W(146,2)-.05,.26)
put(clack(.4),A(147),.6);[paper(W(147,1)+i*.12,.34,(-1)**i*.5) for i in range(3)];strokes(W(147,3)-.05,4,.5,.34)
# ===== scene 11: stars that dance
wh(A(112),.28);chime(W(112,2),(659.3,784,987.8,1174.7),.13);put(sweep(.7,[500,1500,500],.4),W(113,1)-.05,.28);put(sweep(.7,[500,1500,500],.4),W(113,1)+.65,.24);put(pop(700),W(113,5)-.03,.35);put(impact(),W(113,5)-.05,.3)
[put(boing(.16,360+60*(i%3)),A(114)+.05+i*.26,.24,(-1)**i*.5) for i in range(5)];pull(W(115,2)-.05,.6,.3,.4);[put(sweep(.45,[500,1100],.4),W(115,4)+i*.42,.24,(-1)**i*.6) for i in range(4)];D=(B(116)-W(116,2)+.2)/22;[put(pop(420+20*i),W(116,2)+i*D,.2,math.sin(i*2.1)*.8) for i in range(22)]
spring(A(117),330,.24);c=W(118,1)-.05;put(clack(.35),c,.9);put(impact(),c,.7);chime(c+.05,(523.3,659.3,784,1046.5),.17)
# ===== scene 12: the cake thief
c=A(119)-.04;sting(c,.6);put(sweep(.5,[600,2600],.5),c,.3);put(boing(.5,200),W(119,3)-.05,.28);steps(W(120,1),5,.17,.34,.9);[splat(W(120,3)+i*.18,.2,-.3+.3*i) for i in range(3)];spring(A(121),420,.24);[put(clack(1.7),W(121,1)+i*.16,.22) for i in range(3)]
strokes(A(122),5,.7,.3);put(sweep(.4,[2400,600],.5),W(122,2)-.05,.3);put(impact(),W(122,3)-.05,.65);put(boing(.4,300),W(122,3)+.1,.28);wh(A(123),.3);put(impact(),W(123,2)-.05,.6)
[put(sweep(.7,[400,900,400],.4),A(124)+.2+i*.8,.2,(-1)**i*.5) for i in range(4)];stars(W(124,4),6,1.4,.08);put(clack(.5),W(125,3),.35);put(clack(.35),W(125,4)-.03,.7);put(chirp(110,75,1.0,2.5),W(125,4),.2);heart(W(125,5),4,.6,.5)
heart(A(126),2,.5,.5);[paper(W(127,1)+i*.12,.26,math.sin(i)*.6) for i in range(5)];wh(W(127,5),.3);put(clack(.35),W(127,8)-.03,.85);put(impact(),W(127,8)-.05,.55);wh(A(128),.3);put(clack(.6),W(128,1),.45);put(chirp(110,80,.8,2.5),W(128,2)-.05,.2)
[put(clack(.7+.06*i),W(129,i)-.03,.45) for i in range(3)];put(impact(),W(129,3)-.05,.4);put(chirp(500,260,.4,4),A(130),.2);gulp(W(130,2),.45);pull(W(130,5)-.05,.9,.4);put(boing(.45,300),B(130)-.1,.28);button(B(130)+.2,220,.26)

# ===== music
cue('Spy_Glass',0,A(4)-.05,ss=8,g=2,fi=.02,fo=.1);cue('Sneaky_Snitch',G(4),A(6)-.1,ss=0,g=1,fo=.1)
cue('Gaslamp_Funworks',G(6),A(10)-.05,ss=16,g=1,fo=.05);cue('Investigations',G(11),A(12)-.12,hit=B(11)+.35,ss=0,g=2,fo=.3)
cue('Floating_Cities',G(12),A(131)-.1,ss=0,g=3,fo=.2);cue('Fairytale_Waltz',G(131),A(134)-.1,ss=32,g=1,fo=.15);cue('Wallpaper',G(134),A(15)-.1,ss=0,g=1,fo=.15)
cue('The_Builder',G(15),A(16)-.05,ss=0,g=1,fo=.05);cue('Quirky_Dog',G(17),A(20)-.1,ss=32,g=1,fo=.15);cue('Perspectives',G(20),A(23)-.12,ss=0,g=1,fo=.05)
cue('Hidden_Agenda',G(23),A(26)-.05,ss=0,g=2,fo=.05);cue('Fluffing_a_Duck',G(26),A(27)-.1,ss=0,g=0,fo=.05);cue('Heroic_Age',A(28)-.05,A(32)-.05,ss=0,g=1,fo=.2);cue('Fluffing_a_Duck',G(32),A(33)-.1,ss=32,g=0,fo=.05);cue('Lightless_Dawn',G(33),A(35)-.1,ss=16,g=3,fo=.2)
cue('Magic_Escape_Room',G(35),W(37,3)-.06,ss=0,g=1,fo=.04);cue('Comic_Hero',W(37,3)-.05,A(39)-.1,ss=0,g=1,fi=.004,fo=.15);cue('Investigations',G(39),A(42)-.08,ss=32,g=2,fo=.05);cue('Run_Amok',G(42),A(43)-.1,ss=0,g=-1,fo=.1)
cue('Dreamy_Flashback',G(43),A(44)-.08,ss=0,g=3,fo=.15);cue('Sneaky_Adventure',G(44),A(46)-.08,ss=0,g=1,fo=.1);cue('The_Builder',G(46),A(51)-.06,ss=32,g=1,fo=.04);cue('Heroic_Age',A(51)-.05,A(52)-.03,ss=56,g=1,fi=.004,fo=.02);cue('Midnight_Tale',G(53),A(54)-.08,ss=0,g=2,fo=.1)
cue('Scheming_Weasel_faster',G(54),A(57)-.1,ss=32,g=-2,fo=.15);cue('Carefree',G(57),A(60)-.06,ss=0,g=0,fo=.05);cue('Sneaky_Snitch',G(60),A(61)-.08,ss=48,g=1,fo=.05);cue('Merry_Go',G(61),A(64)-.15,ss=16,g=0,fo=.3)
cue('Enchanted_Valley',G(64),A(66)-.1,ss=48,g=3,fi=.3,fo=.2);cue('Mischief_Maker',G(66),A(71)-.08,ss=0,g=1,fo=.05);cue('Hidden_Agenda',G(71),W(72,2)-.06,ss=32,g=2,fo=.03);cue('Fanfare_for_Space',W(72,2)-.05,A(75)-.1,ss=0,g=0,fi=.004,fo=.3)
cue('Dream_Catcher',G(75),A(79)-.08,ss=0,g=3,fo=.15);cue('Wholesome',G(79),A(81)-.08,ss=0,g=1,fo=.1);cue('Fluffing_a_Duck',G(81),A(136)-.1,ss=48,g=0,fo=.15);cue('Spy_Glass',G(136),A(84)-.08,ss=24,g=1,fo=.1);cue('Quirky_Dog',G(84),A(87)-.08,ss=0,g=0,fo=.15)
cue('Fanfare_for_Space',W(88,1)-.05,A(89)-.05,ss=24,g=1,fi=.004,fo=.1);cue('Heroic_Age',G(89),A(91)-.25,ss=8,g=0,fo=.15)
cue('Hyperfun',G(91),A(94)-.15,ss=0,g=-1,fo=.1);cue('Run_Amok',G(94),A(139)-.12,ss=24,g=-2,fo=.1);cue('Frost_Waltz',G(139),A(96)-.08,ss=0,g=2,fo=.12);cue('Secret_of_Tiki_Island',G(96),A(141)-.1,ss=0,g=1,fo=.15);cue('Sneaky_Adventure',G(141),A(99)-.1,ss=32,g=1,fo=.12);cue('Fairytale_Waltz',G(99),A(100)-.1,ss=0,g=1,fo=.3)
cue('Hidden_Agenda',G(100),A(103)-.06,ss=0,g=2,fo=.1);cue('Pixel_Peeker_Polka_-_faster',G(103),A(105)-.04,ss=32,g=-2,fo=.02);cue('Bittersweet',W(105,3)-.1,A(109)-.08,ss=0,g=2,fo=.1);cue('Investigations',G(109),A(144)-.12,hit=W(109,1)-.05,ss=24,g=2,fo=.25)
cue('Lightless_Dawn',G(144),A(147)-.05,ss=0,g=3,fo=.05);cue('Comic_Hero',G(147),A(112)-.08,ss=0,g=0,fo=.1);cue('Pamgaea',G(112),A(118)-.03,ss=0,g=1,fo=.05)
cue('Fluffing_a_Duck',G(119),A(123)-.08,ss=0,g=1,fo=.1);cue('Wallpaper',G(123),A(125)-.08,ss=24,g=1,fo=.15);cue('Hidden_Agenda',G(125),W(127,8)-.06,ss=16,g=2,fo=.03);cue('Investigations',G(128),A(130)-.05,ss=0,g=2,fo=.1);cue('Fluffing_a_Duck',G(130),END-.35,ss=32,g=0,fo=.25)
finish()
