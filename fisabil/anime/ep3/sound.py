# case 3 (al-Kindi): effects on every move + music scene by scene.   python ep3/sound.py TL.json VOICEDIR   (run inside ep3/)
# Tunes: al-Kindi and his city (Ibn Al-Noor / Desert City), the masks (Hidden Agenda / Sneaky Snitch), the pigeon (Fluffing a Duck), the letters' race (Pixel Peeker Polka), the sand glass (Spy Glass), the case (Investigations).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
def splash(t,g=.4,p=0): put(sweep(.45,[1400,5200,900],.9,[0,1,.5,.2,0]),t,g,p);put(thump(150,60,.2,14),t,g*.7,p)
def mask_off(t,g=.5): put(clack(.7),t,g);put(sweep(.35,[700,3800],.6),t+.02,g*.8);chime(t+.12,(659.3,784,987.8,1318.5),.13)
def keys(t,n,d,g=.18): [put(bell(2100+170*(i*5%7),.28,14),t+i*d/n,g,math.sin(i*1.9)*.7) for i in range(n)]
def strokes(t,n,d,g=.3): [put(sweep(.07,[3000,1200],.5,[0,1,0]),t+i*d/n,g,-.4+.8*i/max(1,n-1)) for i in range(n)]
def oud(t,f,g=.2): q=tt(1.1);put(sum(np.sin(2*np.pi*f*m*q)*np.exp(-q*(3.2+m*1.5))/m**1.1 for m in range(1,8))*np.minimum(1,q/.003),t,g)
def crowd_(t,d,g=.16): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[400,2600],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.3,(d-q)/.5).clip(0))*(.7+.3*np.sin(2*np.pi*2.3*q));put(x/np.abs(x).max(),t,g)

# ===== scene 1: the empty library
put(sweep(.9,[3200,700],.8),.05,.4);put(impact(),.25,.4);put(boing(.4,240),A(0)+.1,.22);wh(A(1),.35);sting(w(1,2)-.05,.45);paper(w(1,2),.4);[paper(w(1,3)+.2*i,.25,(-1)**i*.6) for i in range(4)]
paper(w(2,3)-.1,.45);put(bell(440,1.2,3),w(2,4),.12);[put(clack(1.5+.1*(i%3)),A(3)+.1+i*.13,.32,-.5+.1*i) for i in range(int((B(3)-A(3))/.13))];put(chirp(520,900,.12,9),B(3),.25);put(chirp(700,420,.16,8),B(3)+.13,.25)
wh(A(4),.35);c=w(4,4)-.05;[put(pop(360+70*i),c+i*.22,.32,-.6+.25*i) for i in range(6)];put(clack(.6),w(4,8)-.05,.5)
for i,k in ((5,1),(5,4)): wh(w(i,k)-.1,.42);put(impact(),w(i,k+1)-.05,.5);chime(w(i,k+1),(659.3,784,987.8),.1)
put(pad([110,146.8,174.6],B(6)-A(6)+.4,.4,.6),A(6),.35);[splash(w(6,5)+i*.27,.34,(-1)**i*.6) for i in range(5)];splash(A(7),.45);put(chirp(300,200,.5,6),w(7,1),.2);[put(pop(300+120*i),w(7,3)+i*.14,.18) for i in range(5)]
# ===== scene 2: Baghdad, the philosopher
c=A(8)-.05;put(impact(),c,.5);[oud(c+.05+i*.14,f,.2) for i,f in enumerate((146.8,185,220,293.7))];wh(A(9),.35);put(impact(),w(9,2)-.05,.5);chime(w(9,3),(587.3,740,880),.12)
for k,f in ((2,None),(3,(293.7,370,440)),(4,(1568,2093,2637)),(5,None)):
    wh(w(10,k)-.12,.34,-.6+.35*k);put(clack(.7),w(10,k),.4)
    if f and k==3: [oud(w(10,3)+.05+i*.1,q,.18) for i,q in enumerate(f)]
    if f and k==4: chime(w(10,4)+.05,f,.1)
put(sweep(.9,[900,2600,1200],.4),A(11),.26);button(B(11)+.02,293.7,.2)
c=w(142,3)-.1;[put(bell(1318*2**((i*5%12)/12),.35,12),c+i*(A(143)-.3-c)/40,.07,math.sin(i*1.3)*.8) for i in range(40)];put(sweep(.7,[700,2400],.4),A(143),.26);put(pop(520),w(143,3),.35)
put(pad([98,146.8,196],1.6,.3,.7),A(12),.32);tick(w(12,3),6,1.6,.3);hissfx(w(12,3)-.1,1.6,.12);[put(clack(.9+.08*i),w(13,0)+.3+i*.2,.3,-.5+.25*i) for i in range(5)];zipup(w(13,4)-.05,.4,.3)
wh(A(14),.3);put(impact(),B(14)+.35,.55);[put(pop(300+60*i),B(14)+.45+i*.09,.25,math.sin(i*2)*.7) for i in range(9)]
# ===== scene 3: all the keys
put(pop(480),A(15),.35);keys(w(15,2),16,B(15)-w(15,2)+.3,.13);put(clack(.5),w(15,2)+.2,.5)
D=(B(127)-w(127,5)+.1)/3;[(put(boing(.22,300+50*i),w(127,5)+i*D,.3),put(thump(130,60,.15,18),w(127,5)+i*D+.24,.4)) for i in range(3)];put(sweep(.4,[900,2600],.5),w(128,1),.3);put(clack(.6),w(128,2)-.05,.55);chime(w(128,2)+.05,(784,1046.5),.12)
keys(w(129,2),27,B(129)-w(129,2)+.1,.15);keys(A(130),8,.8,.14);c=w(130,2)-.05;put(boing(.35,260),c,.3);[(put(chirp(620,980,.09,12),c+.1+i*.24,.22),put(chirp(900,560,.1,11),c+.19+i*.24,.2)) for i in range(4)]
wh(A(131),.35);sting(w(131,2)-.05,.45);put(boing(.4,380),B(131)-.1,.22)
[put(pop(330+18*i),A(16)+.05+i*.055,.2,-.8+.06*i) for i in range(28)];c=w(16,3);[put(clack(1.2+.02*i),c+i*.045,.22,-.8+.06*i) for i in range(28)];put(clack(.4),w(16,6)-.05,.8)
D=(B(17)-w(17,2)+.3)/30;[put(clack(1.0+.02*i),w(17,2)+i*D,.34,-.7+.05*(i%30)) for i in range(30)];put(riser(.8),B(17)-.5,.22);put(boing(.5,300),A(18),.28)
keys(A(19),40,w(19,5)-A(19),.13);c=w(19,5)-.05;put(sweep(1.6,[1800,120],.8),c,.4);put(pad([82.4,98,123.5],B(19)-c+.3,.3,.6),c,.4);put(thump(110,40,.6,7),w(19,8),.6)
put(sweep(.35,[500,1400],.4),A(20)+.05,.25);put(thump(160,70,.25,10),B(20)-.15,.5);wh(A(21),.3);put(clack(.35),w(21,8)-.02,.8);put(pad([110,138.6,164.8],1.4,.3,.8),w(21,8),.28)
wh(A(22),.3);strokes(w(22,3),12,1.0,.32);chime(B(22)-.15,(784,1046.5,1318.5),.1)
# ===== scene 4: the suspects
suspect(A(23)-.1);[put(clack(.85+.03*i),w(23,2)+i*.09,.3,-.8+.1*i) for i in range(17)]
c=A(24)-.05;put(clack(.5),c,.8);put(impact(),c,.5);put(bell(196,1.1,3),B(24)+.05,.12);tick(A(25)-.35,3,1.0,.35);button(B(25)+.02,196,.24)
wh(A(26),.3);coo(w(26,1)+.05,.28);coo(B(27)-.1,.2);sting(A(28)-.05,.42);coo(B(28)-.05,.34)
wh(w(29,1)-.1,.35,-.5);wh(w(29,2),.3,.5);put(sweep(.8,[300,900],.5),w(29,5),.3);chime(w(29,5)+.1,(587.3,740,880),.13);put(pop(420),A(30),.35);put(pop(560),w(30,1),.3)
[put(chirp(170,120,.5,3),w(31,3)+i*.75,.14) for i in range(2)];[put(boing(.16,340+60*i),w(32,1)+i*.34,.28,-.4+.4*i) for i in range(4)];put(boing(.5,250),A(33)+.05,.32);[put(clack(1.6),A(33)+.4+i*.3,.2) for i in range(3)]
wh(A(34),.3);c=w(34,5)-.05;put(impact(),c,.6);strokes(c+.1,6,B(34)-c,.45);chime(B(34)-.1,(784,987.8,1318.5),.13)
# ===== scene 5: a book to count
paper(w(35,4)-.1,.45);put(boing(.5,240),A(36),.28);wh(w(36,1),.3);put(clack(.5),A(37)-.02,.4);chime(w(37,2),(1046.5,1318.5),.12);wh(w(37,3)-.1,.3);button(B(38)+.02,261.6,.24)
[paper(w(39,2)+i*(B(39)-w(39,2)+.2)/7,.35,(-1)**i*.4) for i in range(7)]
c=A(40);D=B(40)-c;[put(clack(1.5+.2*(i%2)),c+i*D/34,.24+.004*i,math.sin(i)*.5) for i in range(34)];put(impact(),B(40)-.1,.6);chime(B(40)-.05,(659.3,784,987.8,1318.5),.14)
[(put(boing(.3,260+40*i),A(41)+.15+i*.5,.26,-.4+.4*i)) for i in range(3)];q=tt(.5);[put(np.sign(np.sin(2*np.pi*(310+14*np.sin(2*np.pi*9*q))*q))*np.sin(np.pi*q/.5)*.4,w(41,2)+i*.55,.07) for i in range(2)]
# the race
put(clack(.35),A(42)-.05,.6);[put(bell(523.3,.35,9),A(42)+.05+i*.42,.18) for i in range(2)];put(bell(1046.5,1.0,4),B(42),.2);crowd_(A(42),B(44)-A(42)+.5,.2);[put(clack(.8+.2*(i%2)),A(43)-.2+i*.11,.22) for i in range(int((B(44)-A(43)+.4)/.11))]
chime(w(43,3)-.05,(523.3,659.3,784,1046.5),.18);put(impact(),w(43,3)-.05,.4);wh(w(44,1)-.1,.35);wh(w(44,3)-.1,.35);put(pop(400),A(45),.35);put(boing(.3,320),w(45,2),.2)
wh(A(46),.3);[(put(impact(),w(46,k)-.05,.45),put(pop(500+90*(k-4)),w(46,k)-.03,.4),put(clack(.8),w(46,k)+.12,.4)) for k in (4,5,6) if k<len(L[46]['words'])]
put(chirp(420,260,.5,3),A(47),.16);[put(thump(100,60,.12,18),A(47)+.2+i*.45,.35) for i in range(4)];put(impact(),w(48,1)-.05,.5);chime(w(48,2),(1318.5,1568,2093),.13);[put(pop(520+80*i),A(49)+.2+i*.3,.26,-.3+.15*i) for i in range(6)]
# ===== scene 6: count the masks
chime(A(50),(523.3,659.3,784),.14);wh(w(50,4)-.05,.35);[put(pop(340+60*i),w(50,4)+i*.1,.26,math.sin(i*2)*.6) for i in range(9)]
def count(i,n,k=0,g=.2):
    a=A(i) if not k else w(i,k);D=(B(i)-a+.2)/n
    for j in range(n): put(bell(587.3*2**(j/12),.5,7),a+j*D,g,-.5+j/max(1,n-1))
count(51,13);put(riser(1.0),w(52,2)-.3,.24);[put(sweep(.4,[400,900+300*i],.5),w(52,0)+i*.18,.25) for i in range(3)];heart(w(52,3),2,.5,.4)
def reveal(t): put(impact(),t,.8);mask_off(t,.5);crowd_(t+.05,1.3,.14);put(sweep(1.2,[900,6000],.7,[1,.6,.3,0]),t,.3)
reveal(A(53)-.04);put(clack(.5),w(53,1),.4);count(54,10,0,.18);reveal(A(55)-.04);[put(clack(.9+.2*(i%2)),w(55,1)+i*.22,.3) for i in range(6)];count(56,6,1,.2);reveal(w(56,3)-.04)
[put(clack(.5),A(57)+i*.16,.5,-.4+.4*i) for i in range(3)];chime(w(57,3),(523.3,659.3,784,1046.5),.17);crowd_(w(57,3),1.0,.14)
# ===== scene 7: the twins, then the mind
put(sweep(.6,[1600,500],.6),A(58),.32);hissfx(w(58,3)-.1,B(58)-w(58,3)+.6,.2);tick(w(58,3),5,1.2,.35)
servo(A(59),.6,.14);count(59,4,2,.16);count(59,4,4,.16) if len(L[59]['words'])>5 else 0;put(clack(.6),B(59)+.1,.5);sting(A(60)-.05,.42);[wh(w(60,2)+i*.35,.28,(-1)**i*.6) for i in range(3)]
paper(A(61),.35);put(sweep(.8,[1200,300],.5),w(61,2),.28);put(pad([110,130.8,164.8],1.6,.3,.8),w(61,3),.32);[splash(A(62)+.2+i*.45,.28,(-1)**i*.5) for i in range(4)]
servo(w(63,1),.8,.2);put(clack(.35),w(63,1)-.02,.6);c=w(63,3)-.05;chime(c,(523.3,659.3,784,1046.5,1318.5),.17);put(sweep(1.0,[600,5000],.6),c,.3)
[put(boing(.16,420+60*i),A(132)+.2+i*.3,.2) for i in range(3)];c=w(132,3)-.05;sting(c,.42);zap(c+.05,.5,.22);wh(A(133),.3);[put(boing(.2,300+40*i),w(133,2)+i*.32,.24) for i in range(3)];put(boing(.5,200),w(133,6)-.15,.4);put(sweep(.6,[500,3400],.5),w(133,6)-.05,.4)
[put(pop(500+130*(i*3%5)),A(134)+i*.13,.22,math.sin(i*2)*.7) for i in range(12)];put(sweep(.35,[1200,3000,900],.5),w(134,2)-.05,.25)
paper(A(64),.3);put(sweep(.7,[500,1800],.4),w(64,1),.26);[put(clack(1.1) if k not in (2,6) else pop(300),w(65,k)-.02,.45,.6-.2*k) for k in range(len(L[65]['words']))]
put(pop(560),A(66),.35);coo(w(66,3)-.05,.34);c=A(67)-.05;put(impact(),c,.8);chime(c,(523.3,784,1046.5,1568),.18);flap(c+.1,6,.32);coo(B(67)-.1,.32);wh(w(67,1)-.08,.4)
reveal(A(68)-.04);c=w(68,3)-.05;wh(c,.35);put(clack(.6),c+.1,.5);put(clack(.45),A(69)-.02,.7);[put(clack(1.6),w(69,2)+i*.1,.35) for i in range(6)];coo(B(69),.3)
wh(A(70),.3);put(sweep(.6,[600,1500],.4),w(70,3),.25);reveal(A(71)-.04);c=A(72);[(put(clack(.7+.05*i),c+i*.11,.4,math.sin(i*2)*.7),put(bell(784*2**((i*7%12)/12),.5,8),c+i*.11+.04,.09,-math.sin(i*2)*.7)) for i in range(14)]
D=(B(73)-w(73,3))/5;[put(clack(1.0+.1*i),w(73,2)+i*.12,.45,.5-.25*i) for i in range(5)];put(impact(),w(73,3)-.04,.6);chime(w(73,3),(659.3,784,987.8),.14)
[(put(pop(420+40*i),w(74,i)-.03,.24),paper(w(74,i),.12)) for i in range(len(L[74]['words']))];c=w(74,5)-.05;put(impact(),c,.5);put(clack(.4),c,.6)
# ===== scene 8: across the river before sunrise
sting(A(75)-.05,.4);wh(A(76),.35);put(pad([146.8,185,220],1.8,.4,.7),A(76),.3);[put(clack(.7+.1*(i%2)),A(77)-.1+i*.16,.4) for i in range(int((B(78)-A(77)+.2)/.16))];wh(w(78,1),.3);crowd_(A(78),B(79)-A(78)+.3,.13);put(sweep(1.0,[400,1800],.5),w(78,2),.28);[put(pop(460+110*i),w(79,1)+i*.14,.24) for i in range(4)]
splash(A(80)-.25,.5);hissfx(A(80),B(82)-A(80)+.3,.10);put(boing(.4,260),w(80,2),.28);[wh(A(81)+.3+i*.5,.26,(-1)**i*.8) for i in range(4)];put(sweep(B(82)-A(82)+.4,[500,1500,500,1500],.4),A(82),.24)
[splash(w(135,k),.34,p) for k,p in ((0,0),(2,.7),(3,-.7)) if k<len(L[135]['words'])];put(boing(.35,300),A(136),.25);[put(pop(420+120*i),w(136,min(i*2,3)),.3,(-1)**i*.6) for i in range(2)];put(pad([110,146.8,174.6],B(137)-A(137),.3,.4),A(137),.32);tick(A(137),9,B(137)-A(137),.35);hissfx(w(137,2)-.1,1.1,.2)
c=A(83)-.05;put(impact(),c,.6);put(pad([98,146.8,196],1.6,.1,.8),c,.35);[put(clack(.4),A(84)+.15+i*.28,.6) for i in range(3)];paper(A(85),.4);put(riser(.8),w(85,2),.22)
[put(clack(.9+.1*i),w(86,i)-.02,.45) for i in range(3)];put(impact(),w(86,2)-.05,.75);coo(B(86)+.05,.32);put(boing(.5,420),A(87)-.02,.3);put(bell(2637,1.0,5),w(87,2),.18);chime(w(87,3),(1568,2093,2637),.09)
c=A(88)-.35;put(clack(.5),c-.2,.7);servo(c,.7,.25);put(clack(.35),c+.5,.8);chime(A(88),(523.3,659.3,784,1046.5,1318.5,1568),.18,.07,2.2);put(pad([130.8,164.8,196,261.6],2.6,.1,1.2),A(88),.4)
# ===== scene 9: what really happened
wh(A(89),.25);put(pad([110,146.8,174.6],B(89)-w(89,4)+.6,.3,.7),w(89,4)-.05,.34);c=w(90,1)-.05;[paper(c+i*.12,.28,(-1)**i*.7) for i in range(8)];put(sweep(.8,[700,3200],.6),w(90,5)-.1,.35);chime(w(90,6),(659.3,784,987.8,1318.5),.14)
paper(A(91),.35);[put(bell(880*2**((i*4%12)/12),.7,6),w(91,2)+i*.16,.10,math.sin(i*2)*.6) for i in range(9)];c=w(92,1)-.05;put(sweep(.5,[4200,500],.8),c,.45);put(thump(140,50,.3,12),c,.5);put(boing(.4,300),A(93)+.05,.25)
put(pad([98,116.5,146.8],B(94)-A(94)+.4,.4,.7),A(94),.35);tick(A(94)+.1,7,B(94)-A(94),.28);put(sweep(1.0,[2400,1200],.4),w(94,2),.12);wh(A(144),.3);coo(B(144)-.1,.32)
[put(clack(.9),A(95)+.15+i*.38,.3) for i in range(4)];put(impact(),w(95,2)-.05,.35);c=w(95,6)-.08 if len(L[95]['words'])>6 else B(95)-.5;put(impact(),c,.5);chime(c,(784,987.8,1318.5),.15)
wh(A(96),.3);c=w(96,2)-.05;put(clack(.6),c,.6);put(boing(.3,340),c+.05,.22);[put(sweep(.4,[600,1600],.4),A(97)+i*.28,.2) for i in range(3)];strokes(w(97,3),8,1.0,.28);sting(w(97,7)-.05,.4);put(clack(.4),w(97,7),.7)
D=(B(98)-w(98,1))/30;[put(pop(300+14*i),w(98,1)+i*D,.17,-.8+.055*i) for i in range(30)];put(impact(),w(98,5)-.05,.5);[wh(A(99)+i*.5,.24,(-1)**i*.6) for i in range(3)]
D=(w(100,2)-A(100)-.1)/19;[put(pop(300+18*i),A(100)+i*D,.17) for i in range(19)];put(impact(),w(100,1)+.3,.5);button(B(100)+.02,293.7,.22);coo(B(100)+.3,.22)
# Holmes and the dancing men
c=A(138)-.05;put(impact(),c,.45);[put(clack(.8+.2*(i%2)),w(138,2)+i*.16,.3,-.7+.12*i) for i in range(12)];put(sweep(.5,[500,1400],.4),w(138,3),.24);put(sweep(.3,[2400,700],.5),A(139)+.05,.3);put(thump(170,80,.2,14),A(139)+.35,.5);button(B(139)+.02,246.9,.22)
D=(w(140,2)-A(140))/6;[put(bell(659.3*2**(i/12),.4,8),A(140)+i*D,.17,-.6+.2*i) for i in range(6)];c=w(140,3)-.05;put(impact(),c,.7);chime(c,(523.3,659.3,784,1046.5,1318.5),.17);crowd_(c,1.3,.16);put(clack(.9),w(141,1),.35);chime(w(141,2),(784,1046.5),.12)
# ===== scene 10: the phone in your pocket
put(boing(.3,300),A(101),.22);[put(pop(620+70*(i%4)),A(102)+.1+i*.13,.25,math.sin(i*2)*.7) for i in range(9)];c=w(102,4)-.05;put(impact(),c,.55);chime(c,(784,1046.5,1318.5),.13);[put(clack(1.0+.1*i),w(103,3)+i*.13,.4) for i in range(5)];put(sweep(.4,[2600,700],.5),w(103,4)-.1,.3)
suspect(A(104)-.1);[put(sweep(.12,[3000,1400],.5,[0,1,0]),w(104,2)+i*.2,.35) for i in range(4)];wh(A(105),.3);c=w(105,4)-.05;[(put(clack(.7+.07*i),c+i*.3,.45),wh(c+i*.3,.22,(-1)**i*.5)) for i in range(int((B(105)-c)/.3)+1)]
for k in (1,3,5): 
    if k<len(L[145]['words']): put(impact(),w(145,k)-.05,.4);put(clack(.8),w(145,k),.45);chime(w(145,k)+.04,(659.3*2**((k-1)/6),987.8*2**((k-1)/6)),.12)
[wh(A(106)+i*.45,.22,(-1)**i*.7) for i in range(4)];chime(w(106,4),(784,987.8,1318.5),.15);q=B(107)-w(107,3)+.5;[put(clack(.8+.9*((i*7)%11)/11),A(107)+i*.06,.2,math.sin(i*2.3)*.8) for i in range(int((B(107)-A(107)+.2)/.06))];put(sweep(B(146)-A(146)+.3,[700,1300,600,1400,500],.4),A(146),.26);[put(bell(1760+200*(i%3),.3,10),A(146)+.2+i*.22,.08,math.sin(i*2)) for i in range(8)]
# ===== scene 11: Morse and the phone that guesses
def dit(t,d,g=.13): q=tt(d);put(np.sin(2*np.pi*700*q)*np.minimum(1,np.minimum(q/.005,(d-q)/.005)),t,g)
t=A(108)+.1
for i,d in enumerate((.07,.07,.2,.07,.2,.2,.07,.07)): dit(t,d);t+=d+.09
c=w(108,9)-.05 if len(L[108]['words'])>9 else B(108)-.5;put(impact(),c,.5);dit(c+.12,.09,.2);[put(clack(1.5),A(109)+.1+i*.12,.32) for i in range(8)];sting(w(109,4)-.05,.42);put(sweep(.8,[500,1100,500],.4),w(109,5),.24)
strokes(w(110,1),9,1.2,.35);[put(clack(.6+.1*(i%2)),w(110,4)+i*.14,.32) for i in range(int((B(110)-w(110,4))/.14))];put(chirp(700,720,.35,3),w(110,4)-.05,.18);put(boing(.35,300),w(111,2),.25);chime(w(111,3),(784,987.8,1318.5),.13)
put(pad([146.8,185,220,293.7],B(112)-A(112)+.5,.5,.8),A(112)-.05,.38);[put(bell(1175*2**((i*5%12)/12),1.0,4),A(112)+.2+i*.24,.07,math.sin(i*2)*.7) for i in range(12)]
# ===== scene 12: your turn, the next case
c=w(113,2)-.05;wh(A(113),.3);put(impact(),c,.6);D=(B(114)-A(114))/12;[put(pop(420+30*i),A(114)+i*D,.24,.7-.11*i) for i in range(12)];put(clack(.5),A(115)-.02,.6);tick(A(115)+.2,8,A(116)-A(115)-.2,.32)
put(boing(.35,360),A(116),.28);put(clack(1.7),w(116,3)-.02,.4);[put(pop(520+60*(i%5)),A(117)+.1+i*.15,.25,math.sin(i*2)*.6) for i in range(10)];wh(A(118),.25);chime(w(118,2),(1318.5,1568,2093,2637),.13);put(sweep(.8,[900,2800,1300],.4),A(119),.26);put(pop(420),B(119),.28)
put(clack(.4),A(120)-.02,.5);servo(w(120,1)-.05,.7,.2);sting(w(120,2)-.05,.5);put(pad([98,104,155.6],B(120)-A(120)+.5,.3,.8),A(120),.35);put(pop(360),A(121),.3)
put(clack(.9),A(122),.4);[(put(clack(.5),w(122,k),.7),put(sweep(.2,[4000,900],.6),w(122,k)-.02,.35)) for k in (2,4) if k<len(L[122]['words'])]
wh(A(123),.3);paper(w(123,1)-.1,.45);chime(A(123)+.1,(784,1046.5,1318.5),.14);[put(clack(.7+.06*i),w(124,min(i,len(L[124]['words'])-1))-.03,.45) for i in range(3)];put(boing(.45,440),A(125)-.02,.3);button(B(125)+.05,220,.24)
put(pad([130.8,164.8,196],B(126)-A(126)+.4,.3,.5),A(126),.3);c=B(126)+.35;put(impact(),c,.8);put(sweep(1.2,[5000,400],.8,[1,.5,.2,0]),c,.35);put(bell(196,2.2,2),c+.05,.16)

# ===== music
cue('Hidden_Agenda',0,A(8)-.1,hit=.25,ss=0,g=2,fi=.02,fo=.2)
cue('Ibn_Al-Noor',G(8),A(12)-.1,ss=0,g=2,fo=.4)
cue('Spy_Glass',G(12),A(14)-.08,ss=16,g=1,fo=.12);cue('Investigations',G(14),A(15)-.12,hit=B(14)+.35,ss=0,g=2,fo=.35)
cue('Monkeys_Spinning_Monkeys',G(15),A(16)-.1,ss=0,g=0,fo=.15);cue('Hidden_Agenda',G(16),A(19)-.05,ss=32,g=2,fo=.15);cue('Run_Amok',G(19),w(19,5)-.05,ss=0,g=0,fo=.05)
cue('Desert_City',G(21),A(23)-.12,ss=8,g=2,fi=.3,fo=.1)
cue('Sneaky_Snitch',G(23),A(26)-.08,ss=0,g=1,fo=.1);cue('Fluffing_a_Duck',G(26),A(28)-.05,ss=0,g=1,fo=.05)
cue('Sneaky_Snitch',G(29),A(34)-.1,ss=32,g=1,fo=.15);cue('Investigations',G(34),A(36)-.1,hit=w(34,5)-.05,ss=16,g=2,fo=.2);cue('Fluffing_a_Duck',G(37),A(39)-.1,ss=32,g=1,fo=.15)
cue('The_Builder',G(39),A(41)-.1,ss=8,g=1,fo=.1);cue('Frost_Waltz',G(41),A(42)-.1,ss=0,g=1,fo=.05)
cue('Pixel_Peeker_Polka_-_faster',G(42),A(47)-.1,ss=0,g=0,fo=.1);cue('Wholesome',G(47),A(50)-.1,ss=0,g=1,fo=.25)
cue('Comic_Hero',G(50),A(52)-.05,ss=2,g=1,fo=.1);cue('Comic_Hero',A(53)-.04,A(58)-.1,ss=24,g=2,fi=.004,fo=.15)
cue('Spy_Glass',G(58),A(62)-.1,ss=0,g=1,fo=.15);cue('Ibn_Al-Noor',G(63),A(132)-.08,ss=24,g=2,fo=.1);cue('Quirky_Dog',G(132),A(64)-.12,ss=0,g=1,fo=.2)
cue('Midnight_Tale',G(64),A(67)-.1,ss=8,g=1,fo=.05);cue('Fluffing_a_Duck',A(67)-.05,A(70)-.1,ss=48,g=2,fi=.004,fo=.1)
cue('Investigations',G(70),A(75)-.1,hit=A(71)-.04,ss=24,g=2,fo=.12)
cue('Desert_City',G(76),A(80)-.3,ss=40,g=3,fo=.2);cue('Carefree',G(80),A(137)-.08,ss=0,g=1,fo=.1);cue('Spy_Glass',G(137),A(86)-.05,ss=32,g=2,fo=.05)
cue('Fluffing_a_Duck',B(86)+.02,A(88)-.6,ss=0,g=2,fo=.1);cue('Heroic_Age',A(88)-.05,A(89)+.6,ss=56,g=2,fi=.004,fo=.8)
cue('Dreamy_Flashback',G(89)+.5,A(94)-.1,ss=0,g=3,fi=.5,fo=.2);cue('Midnight_Tale',G(94),A(96)-.1,ss=24,g=2,fo=.15);cue('Ibn_Al-Noor',G(96),A(138)-.1,ss=48,g=2,fo=.12)
cue('Gaslamp_Funworks',G(138),A(101)-.1,ss=0,g=1,fo=.2)
cue('Hyperfun',G(101),A(104)-.08,ss=0,g=0,fo=.05);cue('Sneaky_Snitch',G(104),A(105)-.1,ss=0,g=2,fo=.05);cue('Hyperfun',G(105),A(108)-.1,ss=24,g=0,fo=.2)
cue('Quirky_Dog',G(108),w(109,4)-.06,ss=16,g=1,fo=.05);cue('Merry_Go',G(110),A(112)-.1,ss=0,g=1,fo=.2)
cue('Enchanted_Valley',G(112),A(113)-.05,ss=48,g=3,fi=.4,fo=.15);cue('Investigations',w(113,2)-.05,A(115)-.05,ss=0,g=2,fi=.004,fo=.15);cue('Pixel_Peeker_Polka_-_faster',G(116),A(118)-.1,ss=32,g=-1,fo=.2)
cue('Ibn_Al-Noor',G(118),A(120)-.05,ss=0,g=2,fo=.08);cue('Hidden_Agenda',A(120)+.0,A(123)-.1,ss=0,g=2,fo=.1);cue('Investigations',G(123),END-.7,ss=24,g=2,fo=.12)
finish()
