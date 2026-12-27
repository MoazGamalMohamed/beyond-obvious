# case 8 (Mendeleev, Lecoq, Gallium, Argon): effects on every move + music scene by scene.   python ep8/sound.py TL.json VOICEDIR   (run inside ep8/)
# Tunes: the empty chairs (Frost Waltz / Spy Glass), Mendeleev (Sneaky Adventure), the cards (The Builder), Gallium (Fluffing a Duck), Lecoq (Gaslamp Funworks), the duel (Hidden Agenda / Comic Hero), the sleepy gases (Midnight Tale), his mother (Wholesome), the balloon (Run Amok)
# The voice of this case: a velvet chair that creaks, a card that snaps on the wood, a drop of metal that pings.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
def creak(t,g=.22,p=0): put(chirp(210,330,.18,6),t,g*.6,p);put(chirp(320,240,.16,7),t+.12,g*.5,p);put(thump(90,48,.2,12),t+.2,g,p)      # somebody sits down
def card(t,g=.32,p=0): put(clack(1.25),t,g,p);put(sweep(.08,[3200,900],.5),t-.03,g*.6,p)
def cards(t,n,st,g=.26): [card(t+k*st,g*(.85+.15*(k%2)),-.6+1.2*k/max(1,n-1)) for k in range(n)]
def ping(t,g=.22,f=1568): put(bell(f,1.0,5,),t,g);put(bell(f*1.5,.6,8),t+.03,g*.5)      # liquid metal
def drops(t,n,d,g=.2,f=900): [put(pop(f*(1+.12*(k%4))),t+k*d/n,g,math.sin(k*2)*.6) for k in range(n)]
def snore(t,n=2,st=.95,g=.15): [(put(chirp(165,112,.5,3),t+i*st,g),put(sweep(.35,[1800,900],.4),t+i*st+.5,g*.6)) for i in range(n)]
def fire(t,d,g=.2): put(sweep(d,[500,900,600],.9),t,g);[put(clack(1.8+.2*(k%3)),t+k*.11,g*.4,math.sin(k)*.5) for k in range(int(d/.11))]
def door(t,g=.4): put(chirp(130,210,.7,2),t,g*.45);put(sweep(.7,[300,900],.5),t,g*.5);put(thump(64,40,.5,7),t+.6,g)
def stamp(t,g=.6): put(impact(),t,g*.8);put(thump(96,38,.4,8),t,g);put(clack(.4),t,g*.6)
def hoofs(t,n,st=.13,g=.24): [put(clack(.62 if k%2 else .5),t+k*st,g,-.3+.2*(k%4)) for k in range(n)]
def bells(t,n,st=.26,g=.09): [put(bell(2093 if k%2 else 2349,.35,9),t+k*st,g,math.sin(k)*.3) for k in range(n)]
def gust(t,d,g=.2): windfx(t,d,g)
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
C=lambda i,k:W(i,k)-.05

# ===== scene 1: three empty chairs
put(pad([73.4,110,146.8],A(1)-.2,.3,.6),.05,.34);crowd(.1,1.5,.14);c=C(0,1);put(sweep(.5,[2200,500],.6),c,.3);sting(c,.4);creak(W(0,2),.3);purr(C(0,3),523.3,.2)
bubbles(W(1,2)-.1,1.0,.22);put(boing(.35,300),B(1)-.1,.22);[put(clack(.5+.1*i),W(2,i)-.03,.4) for i in range(3)];gust(W(2,3)-.1,1.0,.2)
put(sweep(.4,[700,2200],.5),A(3)-.05,.3);put(bell(784,.8,5),W(3,1),.2);bal=W(3,2);put(chirp(330,220,.4,4),bal,.2);put(clack(1.5),bal+.3,.3);spring(A(4),340,.24);sting(W(4,2)-.05,.35)
steps(A(5)-.05,3,.22,.3,.6);ping(W(5,3),.28);drops(W(5,4),5,.7,.22);put(boing(.35,420),A(6)-.05,.24);gulp(B(6)-.05,.32)
strokes(W(7,2)-.05,7,.9,.3);purr(W(7,3),659.3,.16);put(impact(),C(7,6),.4);c=A(8)-.05;put(thump(60,30,1.0,4),c,.5);gust(c,2.0,.2);bells(c+.3,7,.24);hoofs(c+.3,12)
stamp(C(9,0),.5);chime(W(9,1),(392,523.3,659.3),.12);[put(clack(2.2),W(9,2)+i*.18,.3,(-1)**i*.3) for i in range(5)];put(sweep(.3,[600,1800],.5),A(10),.24);cards(W(10,2)-.05,4,.12,.2)
[put(chirp(2400+300*(i%3),3400,.09,3),W(11,2)+i*.13,.15,(-1)**i*.4) for i in range(8)];put(boing(.4,240),B(11)-.05,.24)
put(pad([82.4,123.5,164.8],B(12)-A(12)+.4,.2,.6),A(12)-.05,.34);[creak(W(12,1)+i*.28,.24,-.4+.4*i) for i in range(3)];[put(clack(.7+.06*i),W(13,i)-.03,.45) for i in range(3)];put(impact(),W(13,3)-.05,.45);big(B(13)+.42,.7);[creak(B(13)+.6+i*.14,.2,-.4+.4*i) for i in range(3)]
# ===== scene 2: the guests who cannot sit still
c=C(14,0);put(riser(.8),c,.22);chime(W(14,3),(392,523.3,659.3,784,1046.5),.14);stars(W(14,3),6,.8,.1);put(boing(.35,380),A(15),.24);spring(W(15,1),300,.2)
[(put(pop(500+130*k),W(16,k)-.03,.34,-.5+.5*k),put(bell(523.3*1.26**k,.6,6),W(16,k),.2,-.5+.5*k)) for k in range(3)];splat(W(17,0)-.05,.4);gulp(B(17)-.1,.3)
crowd(A(18),1.8,.16);steps(A(18),8,.17,.26,1.0);crowd(A(19)-.05,1.3,.3);[put(chirp(500+90*(i%4),760,.12,3),A(19)+i*.12,.12,(-1)**i*.6) for i in range(10)]
stars(A(20),6,.8,.12,2093);put(bell(1046.5,1.2,3),W(20,1),.2);put(boing(.35,520),B(20)-.05,.2);fire(A(21),1.0,.2);put(sweep(.5,[700,200],.6),W(21,2),.24);gulp(W(21,4),.24)
c=A(22)-.05;put(impact(),c,.7);put(thump(60,26,1.0,4),c,.8);fire(c+.1,1.2,.3);splat(c+.15,.4)
put(sweep(1.2,[400,1600],.4),A(23),.24);put(chirp(330,880,.9,2),W(23,1),.16);spring(A(24)-.05,420,.26);gust(W(24,1),.9,.22);[put(boing(.25,300+40*i),W(24,1)+i*.22,.14) for i in range(3)]
crowd(A(25),2.4,.24);[put(clack(.5+.1*(i%4)),A(25)+i*.13,.26,math.sin(i*2)*.6) for i in range(14)];put(sweep(.3,[1600,500],.5),W(25,2)-.05,.24)
tune=(523.3,587.3,659.3,698.5,784,880,987.8,1046.5);c=C(26,2);[put(bell(f,.6,6),c+.05+i*.16,.18,-.6+.17*i) for i,f in enumerate(tune)];put(clack(.6),A(26),.3)
[put(chirp(420-40*(i%3),300,.14,3),A(27)+i*.16,.18,(-1)**i*.5) for i in range(6)];crowd(A(27),1.6,.26);cards(W(27,3)-.05,5,.13,.2)
# ===== scene 3: the cards, the cheese that was not visited
cards(A(28)-.05,8,.16,.34);strokes(W(29,0)-.05,5,.7,.3);bal=W(29,1);put(chirp(330,220,.35,4),bal,.2);put(clack(1.5),bal+.25,.3);fire(W(29,2),.7,.16)
stars(A(30),5,.8,.11,1760);purr(W(30,2),784,.16);put(boing(.3,440),B(30)-.05,.18);tick(A(31),5,1.1,.24);put(bell(659.3,.9,5),W(31,2),.2);steps(W(31,5),4,.2,.3,.7)
put(sweep(.35,[400,1900],.5),A(32)-.05,.32);chime(W(32,1),(523.3,659.3,784,1046.5),.16)
strokes(W(33,1)-.05,9,1.2,.32);paper(W(33,3),.32);c=C(33,5);gust(c,1.4,.22);bells(c,3,.4,.07);put(chirp(420,300,.5,3),c+.4,.14)
sting(C(34,0),.45);put(thump(74,34,.6,6),W(34,4)-.05,.45);put(bell(196,1.6,2.4),W(34,4),.24)
cards(A(35)-.05,10,.17,.32);c=C(36,0);put(riser(max(.3,W(36,1)-c)),c,.2);[(put(bell(f,1.0,4),W(36,k)-.02,.26,-.4+.4*j),card(W(36,k)-.03,.36)) for j,(k,f) in enumerate(((1,659.3),(4,784),(6,987.8)))]
[(put(bell(523.3*2**(k/7),.4,7),A(37)+k*.17,.16),card(A(37)+k*.17,.2)) for k in range(7)];put(bell(1046.5,1.0,4),W(37,6),.22);spring(W(37,5),380,.18)
bubbles(A(38),1.4,.12);put(chirp(300,220,.8,2),A(38),.12);put(boing(.35,260),B(38)-.05,.22);cards(A(39)-.05,7,.1,.26);c=C(39,2);put(sweep(.4,[600,2400],.6),c,.34);put(impact(),c+.05,.35);cards(c+.15,7,.09,.26)
[creak(A(40)+.1+i*.22,.24,-.6+.2*i) for i in range(7)];chime(W(40,4)-.05,(392,493.9,587.3,784),.14)
# ===== scene 4: the families
put(thump(70,44,.5,6),A(41)-.05,.5);fire(A(41),1.4,.2);sting(W(41,2)-.05,.3);c=C(41,3);hissfx(c,1.3,.3);put(impact(),c+.1,.4)
bubbles(C(42,1),.8,.3);hissfx(C(42,1),.7,.2);[put(clack(1.1+.1*(i%2)),C(42,3)+i*.08,.24,-.6+.1*i) for i in range(10)];c=C(42,5);put(impact(),c,.6);fire(c,1.0,.3);put(boing(.35,330),A(43),.22);splat(W(43,3)-.05,.3)
put(pad([69.3,98,138.6],B(44)-A(44)+.3,.2,.6),A(44)-.05,.34);hissfx(W(44,3),1.0,.18)
c=C(45,2);[put(bell(f,.9,5),c+.1+i*.12,.16) for i,f in enumerate((523.3,659.3,784))];put(clack(.8),c+.45,.3);[put(sweep(.12,[4200,3000],.4),C(45,6)+i*.15,.24) for i in range(4)];purr(W(45,7),659.3,.18)
spring(A(46),440,.28);put(thump(90,40,.4,8),W(46,2)-.05,.36);[put(clack(1.8),W(46,4)+i*.11,.24) for i in range(4)]
# ===== scene 5: reserved
c=A(47)-.05;put(sweep(.4,[2400,400],.8),c,.4);put(clack(.35),c+.3,.5);c=C(47,2);[creak(c+.1+i*.24,.32,(-1)**i*.4) for i in range(5)];put(boing(.4,190),B(47)-.05,.24)
creak(W(48,0),.3);put(sweep(.35,[600,1700],.5),C(48,3),.28);[put(pop(520+90*k),C(48,4)+.1+k*.18,.24,-.4+.4*k) for k in range(3)];splat(W(49,1)-.05,.34);[put(boing(.22,360-30*i),A(49)+i*.24,.16) for i in range(4)]
put(chirp(220,180,.7,2),A(50),.14);snore(A(50)+.2,1,.9,.14);c=C(50,4);put(sweep(.5,[500,2600,900],.6),c+.25,.4);put(boing(.3,300),c+.25,.24);creak(c+.85,.34,.5)
stamp(W(51,2)-.06,.7);stamp(W(51,3)+.1,.7);[put(sweep(.22,[500,1300],.5),A(52)+i*.3,.24,(-1)**i*.5) for i in range(5)];put(boing(.35,240),B(52)-.05,.2)
put(thump(64,34,.8,5),A(53)-.05,.45);c=C(53,1);put(pad([98,146.8,196],1.6,.2,.6),c,.26);stars(c,5,1.0,.1);c=C(53,5);gust(c,1.6,.2);tick(c+.2,4,1.2,.16)
put(sweep(.35,[600,2200],.5),A(54)-.05,.28);[put(pop(400+110*i),W(54,2)-.03+i*.13,.28,-.4+.4*i) for i in range(3)];c=C(54,3);splat(c+.1,.4);put(boing(.4,330),c+.15,.26)
put(riser(1.2),A(55)-.05,.2);chime(W(55,4),(440,554.4,659.3,880),.16);[put(bell(1318.5+200*i,.6,7),W(55,5)+i*.12,.14) for i in range(3)]
# ===== scene 6: portraits of people nobody has seen
crowd(A(56),1.6,.16);put(pad([82.4,123.5,164.8],B(56)-A(56)+.2,.3,.6),A(56)-.05,.3);strokes(C(56,7),12,1.4,.34);[put(pop(440+110*i),C(56,7)+.35+i*.3,.26,-.2+.3*i) for i in range(3)]
put(sweep(.8,[700,2200],.5),A(57)+.3,.26);ping(W(57,3),.2,1174.7);c=C(57,5);[put(bell(784 if i%2 else 659.3,.4,7),c+.1+i*.21,.16,(-1)**i*.5) for i in range(5)]
[put(thump(110+30*i,70+20*i,.25,9),A(58)+i*.12,.34,-.5+.5*i) for i in range(3)];put(chirp(300,220,.4,4),C(58,3),.2);put(clack(.7),W(58,5),.34);put(chirp(420,620,.4,4),C(58,6),.2);put(clack(1.4),W(58,8),.34)
bubbles(W(59,1),1.0,.24);drops(W(59,1)+.3,4,.8,.2);c=C(59,3);put(clack(.5),c,.4);put(sweep(.5,[600,3400],.5),c+.08,.32);sting(c+.55,.36)
purr(W(60,2),523.3,.14);creak(W(60,4),.26);c=C(60,5);put(sweep(.4,[900,2200],.5),c+.2,.26);creak(c+.6,.28);ring(A(61)+.1,2,.22);put(boing(.35,300),B(61)-.05,.22)
[put(chirp(430-40*(i%3),300,.14,3),A(62)+i*.15,.2,(-1)**i*.5) for i in range(7)];crowd(A(62),1.3,.3);strokes(C(62,2)+.1,8,1.4,.3)
put(thump(58,30,1.2,3.5),W(63,2)-.05,.6);put(pad([73.4,110,146.8],2.0,.2,.6),A(63)-.05,.34);bubbles(A(64),1.4,.12);chime(W(64,3),(523.3,659.3,784),.14);gulp(B(64)-.1,.34)
# ===== scene 7: Gallium
[(paper(A(65)+.12+i*.21,.26,-.6+.24*i),put(clack(1.0+.05*i),A(65)+.18+i*.21,.26)) for i in range(6)];c=C(65,3);gust(c,1.6,.18);[creak(c+.3+i*.45,.18,-.4+.4*i) for i in range(3)]
chime(A(66),(392,493.9,587.3),.12);gust(A(66),1.4,.12);c=C(66,2);fire(c,1.4,.16);servo(c+.2,.5,.14);put(bell(880,.9,5),W(66,3),.18)
c=A(67)-.05;put(impact(),c,.5);sting(c,.4);[(ping(C(67,1)+.05+i*.32,.3,1318.5*(1+.26*i)),put(sweep(.4,[900,3800],.4),C(67,1)+.05+i*.32,.24)) for i in range(2)]
big(A(68),.6);crowd(A(68),1.2,.2);c=C(68,2);ping(c+.05,.34);put(boing(.35,420),c+.1,.24);chime(W(68,3),(523.3,659.3,784,1046.5),.16)
door(A(69)-.05,.44);[put(pop(700+90*i),A(69)+.5+i*.14,.2) for i in range(4)];purr(W(69,3),587.3,.16);spring(A(70),380,.24);steps(A(70),3,.2,.26,1.0)
c=A(71)-.05;put(sweep(.4,[2600,600],.8),c,.4);sting(c,.4);drops(W(71,3),7,.9,.3,760);put(chirp(700,300,.6,3),W(71,3),.18)
put(pad([110,164.8,220],B(72)-A(72)+.2,.3,.6),A(72)-.05,.24);[put(clack(1.8),A(72)+.3+i*.4,.12) for i in range(3)];c=C(72,3);bubbles(c,1.0,.26);ping(c+.2,.3);put(chirp(600,240,.9,2),c+.1,.2)
drops(A(73),9,1.1,.32,700);splat(W(73,3)-.05,.36);ping(B(73)-.1,.2);big(A(74)-.05,.4);paper(C(74,2),.3);put(bell(1174.7,.9,5),C(74,2)+.22,.24)
put(thump(64,34,.8,5),A(75)-.05,.4);creak(W(75,1),.24);c=C(75,4);put(sweep(.45,[600,1900],.5),c,.3);creak(c+.5,.4);ping(c+.52,.3);crowd(c+.5,1.6,.34);big(c+.55,.6)
# ===== scene 8: the duel by letter
paper(A(76)+.2,.32);tick(A(76),4,1.0,.2);c=C(76,4);put(thump(58,28,1.0,4),c,.6);sting(c,.5)
c=A(77)-.05;put(impact(),c,.6);put(thump(52,26,1.4,3),c,.7);strokes(c+.3,4,.4,.24);c=C(77,4);put(sweep(1.3,[500,2400,900],.6),c+.05,.4);hoofs(c+.1,9,.13,.2);put(clack(.5),c+1.3,.4)
put(boing(.35,260),A(78)-.05,.24);ping(W(78,2),.26);spring(W(78,2),420,.18);c=C(78,4);put(impact(),c,.5);put(clack(.35),c+.15,.5)
put(pad([65.4,98,130.8],B(79)-A(79)+.4,.3,.6),A(79)-.1,.4);gust(A(79),2.2,.24);put(thump(50,28,1.6,2.6),W(79,2)-.05,.7);put(bell(196,2.2,1.8),W(79,3),.26)
crowd(A(80),1.8,.3);[put(clack(2.0+.2*(i%3)),A(80)+i*.13,.16,math.sin(i)*.4) for i in range(10)];put(boing(.3,440),B(80)-.05,.2)
put(sweep(.4,[500,2000],.6),A(81)-.05,.34);put(impact(),W(81,2)-.05,.4);c=C(81,3);bubbles(c,1.9,.32);strokes(c+.1,12,1.5,.24)
bubbles(A(82),.5,.24);put(chirp(330,220,.5,4),W(82,1),.2);tick(W(82,1),6,1.2,.24);put(sweep(.4,[900,300],.5),W(82,2),.24);c=C(82,4);put(clack(1.6),c+1.05,.34);put(thump(70,36,.6,6),c,.3)
put(bell(659.3,1.4,3),W(83,1)-.05,.26);c=C(83,3);put(chirp(500,140,1.2,2),c,.26);put(boing(.4,180),B(83)-.1,.26)
put(sweep(.8,[500,2200],.5),A(84),.34);spring(W(84,2),300,.22);c=C(84,4);purr(c+.1,493.9,.16);tick(c,4,1.0,.14)
[put(sweep(.2,[700,1600],.5),A(85)+i*.2,.2,(-1)**i*.6) for i in range(8)];put(boing(.4,210),B(85)-.05,.28);[put(clack(1.1+.15*(i%3)),A(86)-.05+i*.09,.3,-.2+.12*i) for i in range(6)];c=C(86,2);[put(chirp(900+200*(i%3),1400,.12,3),c+i*.16,.1,(-1)**i*.5) for i in range(7)];chime(W(86,5),(440,554.4,659.3,880),.14)
# ===== scene 9: two more guests, the party
[(paper(A(87)+.1+i*.28,.26,-.5+.33*i),put(bell(523.3*1.122**i,.5,7),A(87)+.12+i*.28,.14)) for i in range(4)];door(C(87,3),.5);put(sweep(.9,[400,1900],.5),C(87,3)+.1,.3)
big(A(88)-.02,.5);c=C(88,2);bells(c,6,.24,.09);hoofs(c,9,.15,.3);gust(c,1.4,.14);big(A(89)+.1,.5);c=C(89,3);[put(bell(f,.5,6),c+i*.15,.14) for i,f in enumerate((392,493.9,587.3,784,587.3,784))]
strokes(A(90),4,.5,.24);put(bell(880,.6,6),W(90,2),.18);c=C(90,3);put(sweep(.35,[500,1700],.5),c,.28);put(bell(1174.7,1.0,5),c+.48,.26)
put(thump(90,44,.4,8),A(91)+.15,.4);put(chirp(330,240,.6,3),A(91)+.2,.18);c=C(91,2);put(sweep(.8,[600,1500],.4),c+.1,.24);tick(c+.1,7,.8,.2);put(bell(1318.5,.9,5),c+.95,.24)
put(riser(1.0),A(92)-.05,.24);c=C(92,3);zap(c+.1,.5,.26);[put(pop(700+80*i),c+.6+i*.09,.24,-.6+.24*i) for i in range(6)];stars(c+.3,6,.9,.1)
[put(pop(420+100*i),A(93)+.05+i*.15,.28,-.5+.5*i) for i in range(3)];[paper(C(93,2)+i*.15,.26,-.5+.5*i) for i in range(3)];[(stamp(C(93,4)+.15+i*.12,.34),put(bell(784*1.26**i,.9,5),C(93,4)+.18+i*.12,.2)) for i in range(3)]
[put(chirp(420,180,.35,4),A(94)+.1+i*.17,.22,-.5+.3*i) for i in range(4)];c=C(94,3);crowd(c,2.0,.34);big(c+.1,.6);big(A(95),.8);crowd(A(95),1.6,.4);[put(pop(500+60*i),A(95)+.1+i*.1,.2,math.sin(i*2)*.7) for i in range(9)]
put(sweep(.4,[1800,300],.7),A(96)-.05,.34);put(clack(1.4),W(96,1),.3);put(boing(.4,200),B(96)-.05,.28)
# ===== scene 10: the lazy gases, the swapped pair, the numbers
put(pad([87.3,130.8,174.6],B(97)-A(97)+.3,.3,.6),A(97)-.05,.36);door(C(97,2)-.2,.3);hissfx(C(97,2),1.4,.12);[put(pop(300+30*i),C(97,2)+.2+i*.2,.2,-.5+.33*i) for i in range(4)]
[put(pop(620),A(98)+i*.3,.14,(-1)**i*.7) for i in range(4)];put(chirp(300,200,.6,2),W(98,2),.12);c=C(98,4);put(sweep(.3,[600,1500],.5),c+.1,.24);put(boing(.35,180),c+.6,.22)
put(impact(),A(99)-.05,.45);put(clack(.35),W(99,1),.5);sting(C(99,5),.5);put(thump(56,28,1.0,4),C(99,5),.5)
gust(A(100),2.6,.22);[put(bell(1046.5+140*i,.5,8),A(100)+.2+i*.3,.09,math.sin(i*1.4)*.8) for i in range(7)];purr(A(101),659.3,.2);spring(W(101,2),400,.2)
[put(pop(380+50*i),A(102)+i*.1,.24,-.5+.5*i) for i in range(3)];put(bell(784,1.0,4),W(102,1),.2);chime(C(102,3),(349.2,440,523.3,698.5),.16);put(sweep(.35,[500,1400],.6),A(103)+.1,.32);put(clack(.4),A(103)+.3,.4);[(card(C(103,3)+.45+i*.16,.36),put(bell(523.3*1.19**i,.7,6),C(103,3)+.46+i*.16,.18)) for i in range(4)]
[creak(A(104)+.1+i*.15,.2,-.5+.5*i) for i in range(3)];snore(W(104,2),2,1.0,.18);put(pad([73.4,110,146.8],1.4,.2,.6),A(105)-.05,.3);[put(clack(1.7),A(105)+.1+i*.13,.22) for i in range(8)];c=C(105,3);put(sweep(.6,[500,2200,700],.6),c+.25,.36);creak(c+.95,.3,.5);creak(c+1.05,.3,-.5)
put(chirp(330,190,.5,4),A(106)+.2,.24);put(thump(80,40,.5,7),A(106)+.65,.4);put(chirp(420,640,.4,4),A(106)+.4,.16);c=C(106,4);put(sweep(.5,[1800,700],.5),c+.1,.26);creak(c+.6,.28)
sting(A(107)-.05,.4);put(boing(.4,300),B(107)-.05,.28);[put(pop(520+90*i),A(108)+.1+i*.13,.22,-.4+.27*i) for i in range(4)];c=C(108,3);put(sweep(.4,[600,1800],.6),c+.2,.34);put(impact(),c+.8,.45);[put(clack(.6+.1*i),c+.8+i*.08,.3) for i in range(5)]
steps(A(109)-.05,4,.2,.32,.7);put(bell(587.3,1.0,4),W(109,2),.22);c=C(109,3);zap(c+.05,.9,.36);[put(bell(880*1.0595**(2*i),.5,7),c+.3+i*.08,.16,-.3+.1*i) for i in range(7)]
put(clack(.35),C(110,2)+.2,.5);put(impact(),C(110,2)+.2,.4);c=C(110,3);[[put(pop(560+90*i),c+.1+i*.22+j*.08,.28,-.5+.5*i) for j in range(i+1)] for i in range(3)];c=C(110,6);put(riser(1.0),c,.3);put(thump(54,30,1.4,3),c+.3,.5);stars(c,8,1.2,.11)
put(bell(523.3,1.0,4),W(111,1)-.03,.32);[put(bell(659.3,1.0,4),W(111,3)-.03+j*.16,.3) for j in range(2)];[put(bell(392*2**(i/12),.4,8),C(111,4)+.03+i*.035,.12,-.8+.09*i) for i in range(18)]
# ===== scene 11: the dream, the mother, the balloon
snore(A(112),1,1.0,.18);put(pad([130.8,196,261.6],B(112)-A(112)+.3,.4,.8),A(112),.3);stars(A(112)+.5,14,1.6,.1);put(boing(.35,320),A(113),.22);put(clack(1.6),W(113,2)-.03,.36);spring(B(113)-.1,260,.18)
tick(A(114),10,1.4,.26);cards(A(114)+.1,8,.17,.2);c=C(114,4);crowd(c,1.4,.3);[put(chirp(430,300,.14,3),c+i*.16,.18,(-1)**i*.5) for i in range(6)]
[put(pop(640-34*i),A(115)+.15+i*.17,.24,-.7+.13*i) for i in range(11)];put(boing(.4,440),B(115)-.05,.22)
hoofs(A(116)-.05,int((W(116,5)-A(116))/.12),.12,.32);bells(A(116),int((W(116,5)-A(116))/.24),.24,.1);gust(A(116),2.6,.26);c=C(116,5);steps(c,5,.2,.28,.7);gust(c,1.4,.16)
c=A(117)+.38;put(impact(),c,.6);put(thump(60,30,.8,5),c,.8);put(clack(.35),c,.6);c=C(117,3);hoofs(c,11,.13,.28);bells(c,6,.24,.09);c=C(117,5);door(c-.05,.4);big(c+.35,.7);crowd(c+.3,1.2,.3)
put(riser(.6),A(118)-.1,.2);chime(W(118,1),(523.3,659.3,784,1046.5,1318.5),.18);stars(W(118,2),8,.9,.12)
put(pad([65.4,98,130.8],1.9,.4,.6),A(119)-.05,.4);put(sweep(1.1,[1400,300],.5),A(119)+.1,.26);c=C(119,5);put(sweep(.7,[500,1900],.5),c+.1,.3);put(boing(.35,260),c+.8,.26)
[put(chirp(150,190,.3,3),A(120)+i*.35,.22) for i in range(5)];[put(chirp(520,560,.25,2),A(120)+.1+i*.35,.08) for i in range(5)];c=C(120,4);creak(c+.05,.4);creak(c+.5,.36);put(thump(70,40,.5,6),B(120)-.1,.4)
put(clack(.5),A(121)-.05,.4);c=A(121)+.6;put(boing(.35,300),c,.34);put(sweep(.7,[600,2400,700],.6),c+.05,.34);put(thump(90,38,.4,8),c+.72,.55);put(clack(.4),c+.72,.4);c=C(121,5);put(sweep(1.4,[300,1900],.6),c,.4);gust(c,1.6,.24)
put(boing(.35,360),A(122),.2);[put(chirp(900-120*i,700-120*i,.16,3),W(122,4)-.1+i*.13,.16) for i in range(4)];gust(A(123),2.4,.24);[put(chirp(300,360,.2,3),A(123)+i*.4,.14) for i in range(5)];put(boing(.4,170),B(123)-.05,.28)
gust(A(124)-.05,1.6,.2);c=C(124,2);put(pad([73.4,110,146.8,220],2.0,.3,.8),c,.44);stars(c+.1,8,1.4,.1,1046.5);c=C(124,4);put(chirp(900,240,.85,1.5),c,.24);put(thump(80,36,.5,7),c+.9,.6);big(c+1.0,.5);crowd(c+1.0,1.2,.3)
# ===== scene 12: today, the question, the cheese, the next case
crowd(A(125),2.4,.4);put(riser(1.0),A(125)-.05,.2);[put(pop(360+25*(i%14)),A(125)+.1+i*.06,.13,math.sin(i*1.7)*.8) for i in range(36)];door(A(126)-.05,.4);big(C(126,3),.7)
put(bell(784,1.0,4),W(127,1),.2);put(boing(.35,300),W(127,2),.2);[(put(clack(2.2),C(127,5)+.1+i*.2,.36),put(sweep(.1,[4500,2500],.4),C(127,5)+.1+i*.2,.2)) for i in range(int((B(127)-W(127,4))/.2)+2)]
put(pop(420),A(128),.3);[put(pop(420+30*(i%16)),A(128)+.25+i*.045,.18,math.sin(i*1.3)*.8) for i in range(32)];purr(W(128,3),523.3,.14);c=A(129)+.42;put(clack(.7),c,.5);put(bell(1046.5,1.4,3),c+.05,.3);stars(c+.05,8,.8,.13)
stamp(A(130)+.32,.8);purr(A(130)+.45,587.3,.2);c=C(130,2);put(bell(880,1.0,4),c+.4,.26);[creak(c+.9+i*.2,.22,.5) for i in range(3)];put(boing(.4,160),c+1.35,.22)
put(pad([98,146.8,196],B(131)-A(131)+.4,.3,.8),A(131)-.05,.3);c=C(131,4);put(sweep(.9,[500,1500],.4),c,.22);ping(c+1.0,.28);c=A(132)-.05;put(sweep(.35,[500,2400],.7),c+.1,.42);put(impact(),W(132,2)-.05,.5)
put(riser(1.0),A(133)-.05,.24);stars(A(133)+.3,8,1.0,.12);c=C(133,4);put(pop(520),c,.32);[put(clack(1.7),c+.25+i*.17,.26) for i in range(5)]
put(boing(.35,420),A(134),.22);big(W(134,2)-.05,.55);strokes(A(135),9,1.4,.26);snore(A(136),1,1.0,.2);c=C(136,2);[put(clack(.9+.2*(i%2)),c+.05+i*.14,.3) for i in range(7)];gulp(B(136)+.05,.3)
[put(pop(520+70*i),A(137)+.15+i*.12,.28,-.2+.14*i) for i in range(6)];ring(W(137,3),1,.2);put(sweep(.5,[500,1700],.5),A(138)-.05,.34);big(A(138)+.55,.5);c=C(138,4);put(chirp(600,150,.8,2),c,.28);[put(pop(300+20*i),c+.1+i*.07,.2,math.sin(i)*.6) for i in range(9)];put(boing(.4,180),B(138)-.05,.26)
stamp(W(139,2)+.06,.8);big(W(139,2)+.16,.5);put(pad([73.4,103.8,146.8],B(140)-A(140)+.4,.4,.8),A(140)-.05,.4);put(chirp(300,520,.8,2),A(140)+.2,.14);c=C(140,3);[put(bell(1568*.89**i,.7,6),c+.5+i*.26,.18,-.4+.16*i) for i in range(6)]
put(boing(.35,280),A(141),.22);put(sweep(.5,[400,1600],.5),W(141,1),.2);c=C(142,0);[put(bell(f,.9,4),c+.05+i*.17,.17,(-1)**i*.3) for i,f in enumerate((293.7,349.2,440,523.3,440,587.3))];drops(c+.4,5,.8,.14,1100);c=C(142,2);put(pad([73.4,110,146.8],1.8,.3,.6),c,.34);put(bell(1318.5,1.4,3),W(142,4)-.05,.26)
spring(A(143),360,.26);chime(W(143,0),(523.3,659.3,784),.14);put(sweep(.8,[600,2200],.4),W(143,1),.2);[put(clack(.7+.06*i),W(144,i)-.03,.45) for i in range(3)];put(impact(),W(144,3)-.05,.45)
[creak(A(145)+i*.18,.2,-.5+.5*i) for i in range(3)];snore(W(145,2)-.05,1,.95,.2);put(boing(.4,380),A(146)-.05,.3);creak(A(146)+.5,.4);snore(B(146)+.6,3,1.0,.18);button(END-.55,261.6,.24)

# ===== music
cue('Frost_Waltz',0,A(3)-.06,ss=0,g=2,fi=.02,fo=.12);cue('Sneaky_Adventure',G(3),A(4)-.05,ss=0,g=1,fo=.05);cue('Quirky_Dog',G(4),A(5)-.05,ss=0,g=0,fo=.04);cue('Sneaky_Adventure',G(5),A(6)-.05,ss=8,g=1,fo=.05);cue('Fluffing_a_Duck',G(6),A(7)-.08,ss=0,g=0,fo=.06);cue('Spy_Glass',G(7),A(8)-.1,ss=0,g=2,fo=.1)
cue('Frost_Waltz',G(8),A(10)-.06,ss=32,g=2,fo=.05);cue('Sneaky_Adventure',G(10),A(11)-.05,ss=32,g=1,fo=.05);cue('Quirky_Dog',G(11),A(12)-.1,ss=16,g=0,fo=.1);cue('Investigations',G(12),A(14)-.12,hit=B(13)+.42,ss=0,g=2,fo=.35)
cue('Pamgaea',G(14),A(18)-.06,ss=0,g=1,fo=.05);cue('Merry_Go',G(18),A(20)-.06,ss=0,g=0,fo=.05);cue('Hyperfun',G(20),A(22)-.05,ss=0,g=-1,fo=.02);cue('Run_Amok',G(22),A(23)-.06,ss=0,g=0,fi=.004,fo=.05);cue('Carefree',G(23),A(25)-.06,ss=0,g=0,fo=.05);cue('Comic_Hero',G(25),A(26)-.06,ss=0,g=-1,fo=.05)
cue('Gaslamp_Funworks',G(26),A(28)-.08,ss=0,g=1,fo=.1);cue('The_Builder',G(28),A(30)-.06,ss=0,g=1,fo=.05);cue('Quirky_Dog',G(30),A(31)-.06,ss=32,g=0,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(31),A(33)-.06,ss=0,g=-1,fo=.05);cue('Frost_Waltz',G(33),A(34)-.06,ss=64,g=2,fo=.05);cue('Hidden_Agenda',G(34),A(35)-.06,ss=0,g=2,fo=.05)
cue('The_Builder',G(35),W(36,1)-.08,ss=24,g=1,fo=.05);cue('Heroic_Age',W(36,1)-.05,A(37)-.08,ss=48,g=1,fi=.004,fo=.15);cue('Merry_Go',G(37),A(39)-.06,ss=32,g=0,fo=.05);cue('Heroic_Age',G(39),A(41)-.1,ss=64,g=1,fo=.15)
cue('Mischief_Maker',G(41),A(44)-.06,ss=0,g=1,fo=.05);cue('Hidden_Agenda',G(44),W(45,2)-.06,ss=32,g=2,fo=.05);cue('Wholesome',W(45,2)-.05,A(46)-.06,ss=0,g=1,fo=.05);cue('Scheming_Weasel_faster',G(46),A(47)-.15,ss=0,g=-1,fo=.05)
cue('Sneaky_Snitch',G(47),A(49)-.06,ss=0,g=1,fo=.05);cue('Quirky_Dog',G(49),A(50)-.06,ss=0,g=0,fo=.04);cue('Sneaky_Adventure',G(50),W(51,2)-.08,ss=16,g=1,fo=.03);cue('Comic_Hero',W(51,2)+.3,A(53)-.06,ss=0,g=-1,fi=.02,fo=.05);cue('Magic_Escape_Room',G(53),A(54)-.05,ss=0,g=1,fo=.05);cue('Fluffing_a_Duck',G(54),A(55)-.06,ss=16,g=0,fo=.05);cue('Perspectives',G(55),A(56)-.1,ss=0,g=2,fo=.15)
cue('Spy_Glass',G(56),A(59)-.06,ss=0,g=2,fo=.05);cue('Investigations',G(59),A(61)-.05,ss=32,g=2,fo=.04);cue('Monkeys_Spinning_Monkeys',G(61),A(63)-.1,ss=0,g=0,fo=.08);cue('Perspectives',G(63),A(64)-.06,ss=32,g=2,fo=.05);cue('Fluffing_a_Duck',G(64),A(65)-.1,ss=32,g=0,fo=.15)
cue('Frost_Waltz',G(65),A(66)-.06,ss=0,g=2,fo=.05);cue('Gaslamp_Funworks',G(66),A(67)-.1,ss=32,g=1,fo=.05);cue('Hyperfun',A(68)-.05,A(69)-.06,ss=16,g=-1,fi=.004,fo=.05);cue('Fluffing_a_Duck',G(69),A(71)-.06,ss=0,g=0,fo=.03);cue('Run_Amok',G(71),A(72)-.05,ss=16,g=0,fo=.05);cue('Magic_Escape_Room',G(72),A(73)-.05,ss=24,g=1,fo=.05);cue('Quirky_Dog',G(73),A(74)-.06,ss=0,g=0,fo=.04);cue('Comic_Hero',G(74),A(75)-.06,ss=0,g=0,fo=.05);cue('Heroic_Age',G(75),A(76)-.15,ss=48,g=1,fo=.2)
cue('Hidden_Agenda',G(76),A(77)-.06,ss=0,g=2,fo=.03);cue('Comic_Hero',G(77),A(79)-.1,ss=32,g=0,fo=.06);cue('Lightless_Dawn',G(79),A(80)-.05,ss=0,g=3,fo=.05);cue('Merry_Go',G(80),A(81)-.06,ss=0,g=0,fo=.05);cue('Gaslamp_Funworks',G(81),W(82,4)-.1,ss=48,g=1,fo=.15);cue('Bittersweet',G(83),A(84)-.06,ss=0,g=2,fo=.05);cue('Sneaky_Adventure',G(84),A(85)-.05,ss=0,g=1,fo=.04);cue('Quirky_Dog',G(85),A(86)-.06,ss=32,g=0,fo=.05);cue('Magic_Escape_Room',G(86),A(87)-.1,ss=48,g=1,fo=.15)
cue('Pamgaea',G(87),A(90)-.06,ss=32,g=1,fo=.05);cue('The_Builder',G(90),A(93)-.06,ss=48,g=1,fo=.05);cue('Heroic_Age',G(93),A(95)-.05,ss=48,g=1,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(95),A(96)-.08,ss=0,g=0,fi=.004,fo=.02);cue('Bittersweet',G(96),A(97)-.06,ss=24,g=2,fo=.05)
cue('Sneaky_Snitch',G(97),A(98)-.06,ss=32,g=1,fo=.05);cue('Midnight_Tale',G(98),A(99)-.05,ss=0,g=2,fo=.03);cue('Comic_Hero',G(99),A(100)-.06,ss=16,g=0,fo=.05);cue('Floating_Cities',G(100),A(101)-.05,ss=20,g=3,fo=.05);cue('Midnight_Tale',G(101),A(104)-.06,ss=32,g=2,fo=.05);cue('Dream_Catcher',G(104),A(105)-.1,ss=0,g=3,fo=.1)
cue('Investigations',G(105),A(107)-.05,ss=0,g=2,fo=.04);cue('Scheming_Weasel_faster',G(107),A(109)-.06,ss=16,g=-1,fo=.05);cue('Mischief_Maker',G(109),W(110,3)-.06,ss=16,g=1,fo=.03);cue('Magic_Escape_Room',W(110,3)-.05,A(111)-.05,ss=0,g=1,fi=.004,fo=.05);cue('Hyperfun',G(111),A(112)-.1,ss=32,g=-1,fo=.15)
cue('Dreamy_Flashback',G(112),A(113)-.05,ss=0,g=3,fo=.05);cue('Quirky_Dog',G(113),A(114)-.06,ss=0,g=0,fo=.05);cue('Sneaky_Adventure',G(114),A(115)-.06,ss=32,g=1,fo=.05);cue('Wholesome',G(115),W(116,5)-.06,ss=0,g=1,fo=.05);cue('Wholesome',W(116,5)-.05,A(117)-.05,ss=32,g=1,fo=.04);cue('Bittersweet',A(117)+.6,W(117,5)-.06,ss=0,g=2,fo=.03);cue('Heroic_Age',W(117,5)-.05,A(119)-.1,ss=64,g=1,fi=.004,fo=.15)
cue('Enchanted_Valley',G(119),A(120)-.06,ss=0,g=2,fo=.05);cue('Fluffing_a_Duck',G(120),A(121)-.05,ss=0,g=0,fo=.04);cue('Comic_Hero',G(121),A(122)-.06,ss=0,g=0,fo=.05);cue('Run_Amok',G(122),A(124)-.06,ss=32,g=0,fo=.05);cue('Floating_Cities',G(124),W(124,4)-.06,ss=60,g=3,fo=.05);cue('Merry_Go',W(124,4)-.05,A(125)-.08,ss=16,g=0,fi=.004,fo=.1)
cue('Pamgaea',G(125),A(127)-.06,ss=0,g=1,fo=.05);cue('Sneaky_Adventure',G(127),A(128)-.05,ss=48,g=1,fo=.05);cue('Hyperfun',G(128),A(130)-.08,ss=0,g=-1,fo=.05);cue('Heroic_Age',G(130),A(132)-.12,ss=32,g=1,fo=.15);cue('Carefree',G(132),A(134)-.06,ss=0,g=0,fo=.05);cue('Quirky_Dog',G(134),A(136)-.05,ss=0,g=0,fo=.05);cue('Monkeys_Spinning_Monkeys',G(136),A(138)-.06,ss=16,g=0,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(138),W(138,4)-.05,ss=32,g=-1,fo=.02);cue('Bittersweet',W(138,4),A(139)-.05,ss=0,g=2,fo=.03);cue('Comic_Hero',W(139,2),A(140)-.1,ss=0,g=0,fi=.01,fo=.1)
cue('Spy_Glass',G(140),A(142)-.06,ss=32,g=2,fo=.05);cue('Ibn_Al-Noor',G(142),A(143)-.06,ss=0,g=3,fo=.05);cue('Carefree',G(143),A(144)-.06,ss=32,g=0,fo=.05);cue('Investigations',G(144),A(145)-.06,ss=0,g=2,fo=.05);cue('Midnight_Tale',G(145),A(146)-.05,ss=0,g=2,fo=.03);cue('Dream_Catcher',G(146),END-.5,ss=0,g=3,fi=.05,fo=.4)
finish()
