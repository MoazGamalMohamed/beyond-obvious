# case 4 (Becquerel and Marie Curie): effects on every move + music scene by scene.   python ep4/sound.py TL.json VOICEDIR   (run inside ep4/)
# Tunes: the dark drawer (Spy Glass / Lightless Dawn), Becquerel and his Paris (Gaslamp Funworks), the suspects (Sneaky Snitch / Hidden Agenda), Marie (Enchanted Valley / The Builder), the race (Run Amok), the case (Investigations).
# The voice of this case: the ticking of the rays (geiger).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
w0=w
def w(i,k): return w0(i,min(k,len(L[i]['words'])-1))
def geiger(t,d,rate=14,g=.22,seed=5,ramp=0):
    q=np.random.default_rng(seed);x=0
    while x<d:
        u=x/d;r=rate*(1+ramp*u);put(clack(2.2+.5*q.random()),t+x,g*(.6+.6*q.random()),q.uniform(-.6,.6));x+=q.exponential(1/r)
def shutter(t,g=.6): put(clack(1.5),t,g);put(clack(1.0),t+.07,g*.8);put(sweep(.25,[1800,5200],.4),t+.09,g*.4)
def poofl(t,g=.5): put(thump(120,50,.25,12),t,g);put(sweep(.5,[6000,900],.9,[1,.4,.1,0]),t,g*.7)      # flash powder
def dev(t,d,g=.14): hissfx(t,d,g);chime(t+d*.5,(440,554.4,659.3),g*.6,.12,1.6)                            # a picture slowly appearing
def thunder(t,g=.6): put(thump(70,30,1.2,3),t,g);x=R.standard_normal(int(1.6*S));x=sosfilt(butter(2,[40,420],'band',fs=S,output='sos'),x);q=tt(1.6)[:len(x)];put(x/np.abs(x).max()*np.exp(-q*2.4),t,g*.8)
def bubbles(t,d,g=.2,n=None):
    n=n or int(d*7)
    for i in range(n): put(chirp(260+90*(i*5%7),520+110*(i*3%5),.07,14),t+i*d/n,g*(.6+.4*math.sin(i*1.7)**2),math.sin(i*2.1)*.6)
def popc(t,g=.45,p=0): put(pop(430+60*(int(t*37)%6)),t,g,p);put(clack(1.1),t,g*.5,p)
def crowd_(t,d,g=.16): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[400,2600],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.3,(d-q)/.5).clip(0))*(.7+.3*np.sin(2*np.pi*2.3*q));put(x/np.abs(x).max(),t,g)
def steps(t,n,st=.3,g=.4,f=.7): [put(clack(f+.1*(i%2)),t+i*st,g,(-1)**i*.25) for i in range(n)]
def handbell(t,g=.22): [put(bell(1568*(1+.01*(i%2)),.5,7),t+i*.09,g*(1-.06*i)) for i in range(8)]

# ===== scene 1: the drawer in the dark
put(pad([73.4,110,116.5],A(2)-.2,.3,.6),.1,.34);sting(A(0)-.08,.42);heart(A(0)+.9,3,.35,.7);put(boing(.2,520),A(1)-.04,.2);[put(clack(1.8),A(1)+.25+i*.22,.12,-.4+.8*(i%2)) for i in range(4)]
put(sweep(.5,[500,1100],.4),A(2)-.1,.22);put(clack(.35),w(2,3)-.04,.75);put(clack(.5),w(2,3)+.12,.5);tick(w(2,4),4,1.2,.22)
c=w(3,1)-.05;servo(A(3)-.05,.6,.2);put(clack(.4),c,.5);dev(w(3,2),1.1,.2);put(impact(),w(3,3)-.05,.6);geiger(w(3,2),1.4,9,.16)
put(boing(.3,330),A(4)-.02,.24);[(put(clack(.6),w(5,k)-.03,.55),put(sweep(.2,[3600,800],.6),w(5,k)-.05,.3)) for k in (1,3,5)];put(pad([82.4,123.5,130.8],B(5)-A(5)+.3,.3,.6),A(5),.3)
[put(chirp(170,115,.5,3),w(6,1)+i*.7,.14) for i in range(2)];put(thump(150,70,.2,12),w(6,3)-.03,.45);button(B(6)+.02,220,.2)
put(clack(.9),A(7)-.12,.6);put(sweep(.4,[900,5200],.5),A(7)-.1,.32);put(clack(.45),w(7,0)+.2,.4);put(boing(.4,260),w(7,3),.22)
# Paris
c=A(8)-.08;put(impact(),c,.45);chime(c+.05,(523.3,659.3,784,1046.5),.13);[put(clack(.8+.15*(i%2)),c+.5+i*.17,.22,-.7+.1*i) for i in range(12)];put(sweep(1.3,[300,700],.3),w(8,2),.16)
wh(A(9),.34);put(impact(),w(9,1)-.05,.5);chime(w(9,2),(587.3,740,880),.12);[put(clack(.5+.08*i),w(9,3)+i*.2,.35,-.5+.2*i) for i in range(5)];put(sweep(1.0,[500,2600],.4),w(9,5)-.1,.24)
[(put(pop(420+90*i),w(10,k)-.02,.32,-.4+.8*i),put(clack(.6),w(10,k)+.05,.4)) for i,k in enumerate((1,3))];[put(clack(.45+.1*(i%3)),A(11)+.1+i*.16,.35,math.sin(i*2)*.7) for i in range(int((B(11)-A(11))/.16))]
sting(A(12)-.05,.5);put(pad([98,104,155.6],B(12)-A(12)+.2,.2,.5),A(12),.34);wh(A(13),.3);put(impact(),B(13)+.35,.55);poofl(B(13)+.36,.45);dev(B(13)+.5,1.2,.18)
# ===== scene 2: light draws, the stone answers
wh(A(14),.3);put(clack(.7),w(14,2)-.03,.4);[put(sweep(.12,[2600,1300],.5,[0,1,0]),w(14,4)+i*.17,.28,-.4+.2*i) for i in range(5)]
put(pop(520),A(15),.32);chime(w(15,1),(784,987.8,1174.7),.11);[(put(clack(.8),w(16,k)-.03,.5)) for k in (0,2)];put(pad([110,146.8],B(16)-A(16)+.1,.2,.3),A(16),.24);tick(w(16,2),4,.9,.25)
c=A(17)-.35;put(sweep(.18,[900,3800],.7),c-.05,.35);put(sweep(.3,[5200,700],.95,[1,.5,.1,0]),c+.12,.55);poofl(c+.3,.4);shutter(c+.28,.4);button(B(17)+.02,233.1,.22)
put(pop(380),w(18,1),.3);gulp(w(18,2),.45);gulp(w(18,3)+.1,.35);put(sweep(.9,[500,3000],.4),w(18,5)-.1,.3);chime(w(18,6),(659.3,880,1108.7,1318.5),.14)
[put(bell(1568*2**((i*5%12)/12),.7,7),A(19)+.05+i*.15,.1,math.sin(i*2)*.8) for i in range(14)]
[paper(A(20)+.2+i*.5,.38,(-1)**i*.5) for i in range(5)];put(clack(.6),B(20)-.1,.4);put(clack(.4),w(21,2)-.02,.65);put(sweep(1.2,[700,2400],.3),w(21,4)-.1,.22);chime(w(21,5),(523.3,659.3,784),.12)
tick(A(22),4,1.2,.28);dev(w(22,1),1.2,.16);c=w(23,1)-.05;put(impact(),c,.55);sting(c,.3);zap(w(23,4)-.05,.45,.28);paper(w(23,4),.4);geiger(w(23,3),1.6,16,.2)
[put(bell(2200,.18,16),A(137)+.3+i*.12,.14,-.5+.12*i) for i in range(8)];put(bell(2637,1.0,5),w(137,4)-.05,.26);put(clack(.9),w(137,4),.5);[put(clack(1.5),A(138)+i*.17,.2,-.6+.15*i) for i in range(8)];zap(w(138,1),.35,.16)
c=w(139,1)-.05;put(bell(1760,.9,5),c,.24);put(clack(.4),c,.6);[put(clack(2.0),w(139,3)+i*.055,.2,.5*math.sin(i)) for i in range(24)];chime(B(139)-.2,(784,987.8,1318.5),.14)
paper(A(24),.35);zap(w(24,0)+.05,.3,.2);put(boing(.35,300),w(24,2),.25);[paper(w(24,3)+i*.18,.28,(-1)**i*.5) for i in range(4)]
put(pop(420),A(25),.3);put(pad([130.8,164.8,196,261.6],B(25)-w(25,2)+.5,.1,.6),w(25,2)-.05,.4);put(impact(),w(25,4)-.05,.4);chime(w(25,4),(523.3,659.3,784,1046.5),.14)
thunder(A(26)-.1,.6);wh(w(26,1)-.1,.35);rainfx(A(26)+.3,B(27)-A(26),.16);thunder(w(27,2)-.1,.4);servo(w(27,3)-.05,.5,.2);put(clack(.35),w(27,4)-.02,.8);put(clack(.5),w(27,4)+.12,.4)
servo(w(28,1)-.1,.8,.2);tick(w(28,3),5,1.6,.24);c=w(29,2)-.05;put(riser(.7),c-.7,.22);put(impact(),c,.8);geiger(c,2.0,30,.26,7,-.6);chime(c+.1,(440,554.4,659.3,880),.14)
# ===== scene 3: four suspects
suspect(A(30)-.1);[put(clack(.8+.05*i),w(30,1)+i*.16,.4,-.6+.4*i) for i in range(4)]
crossed_=lambda t:(put(clack(.5),t,.7),put(impact(),t,.45))
c=w(31,2)-.05;suspect(A(31)-.1);put(pad([130.8,196,261.6],1.0,.05,.6),c,.3);thunder(w(32,1)-.1,.35);rainfx(A(32),B(32)-A(32)+.2,.2);[put(chirp(700,420,.16,8),w(32,3)+i*.2,.2,(-1)**i*.5) for i in range(3)];crossed_(B(32)+.02)
suspect(A(33)-.1);chime(w(33,2),(987.8,1318.5,1568),.12);put(sweep(.5,[3000,250],.5),w(34,1)-.05,.38);[put(clack(1.6),w(34,3)+i*.12,.3) for i in range(2)];put(clack(1.7),w(35,1)-.03,.45);put(sweep(.35,[2600,200],.5),w(35,1)+.1,.34);crossed_(B(35)+.02)
wh(A(36),.28);hissfx(w(36,2)-.1,1.6,.26);put(sweep(.9,[500,1600,700],.5),w(36,5)-.1,.26);splat(w(36,6)-.03,.45);put(bell(1976,.8,6),w(37,2)-.04,.26);put(clack(1.2),w(37,2)-.02,.4);[splat(w(37,4)+i*.3,.3,(-1)**i*.4) for i in range(3)];crossed_(B(37)-.05)
tick(A(38)-.1,4,1.0,.28);c=A(39)-.04;put(impact(),c,.6);dev(c,1.2,.2);chime(w(39,2),(659.3,784,987.8),.13);geiger(c,1.8,18,.18,9)
wh(A(40),.3);[(put(clack(.55),w(40,k)-.03,.55),put(sweep(.2,[3600,700],.6),w(40,k)-.05,.3)) for k in (5,9)];put(impact(),w(40,3)-.05,.35);put(boing(.35,280),w(41,1),.25);put(chirp(110,70,.6,3),w(41,3)-.05,.35);button(B(41)+.02,220,.22)
put(pad([82.4,98,123.5],B(42)-A(42)+.3,.3,.6),A(42),.36);heart(A(42)+.2,5,.42,.62);geiger(w(42,4),1.6,10,.18,11,1.5);put(clack(.6),w(42,6),.3)
# ===== scene 4: every stone in the dark
[put(clack(.45+.07*(i%4)),w(43,1)+i*.14,.4,-.7+.2*(i%8)) for i in range(9)];put(sweep(.4,[2600,500],.4),w(43,3)-.05,.3);put(boing(.4,240),A(44),.22);put(pop(300),w(44,3),.28);[put(clack(1.7),w(44,3)+.2+i*.3,.18) for i in range(2)]
[put(bell(1318*2**((i*4%12)/12),.6,8),w(45,2)+i*.13,.12,math.sin(i*2)*.6) for i in range(9)];put(boing(.6,180),w(45,5)-.05,.32);wh(A(46),.3);put(clack(.35),w(46,0),.5);c=w(46,4)-.05;put(impact(),c,.65);dev(c,1.2,.2);geiger(c,2.0,22,.22,13)
[(put(clack(.8),w(47,min(k,3))+.1*k,.35)) for k in range(5)];put(riser(.8),w(47,5)-.75,.2);sting(w(47,5)-.05,.38)
c=w(48,1)-.06;put(impact(),c,.9);put(sweep(1.2,[900,6000],.7,[1,.6,.3,0]),c,.4);chime(c,(392,523.3,659.3,784),.16);geiger(c,1.4,34,.22,15);[put(clack(.9),w(49,1)-.05+i*.16,.6) for i in range(2)];put(clack(.35),w(49,1)+.3,.6);handbell(B(49)-.2,.12)
put(boing(.4,300),A(50),.22);[put(pop(360+80*i),w(50,2)+i*.2,.28) for i in range(4)];tick(A(51),14,B(51)-A(51)-.6,.26);geiger(A(51),B(51)-A(51)+.3,9,.16,17);[put(thump(60,34,.4,9),w(51,k)-.05,.35) for k in (1,3)];put(clack(.5),w(51,6)-.03,.4)
put(chirp(260,120,.7,3),A(52)+.2,.22);put(thump(150,60,.25,10),B(52)-.15,.45)
crowd_(A(53),B(53)-A(53)+.2,.18);[shutter(w(53,5)+i*.35,.34) for i in range(3)];[put(clack(1.8+.3*(i%3)),w(53,6)+i*.07,.3,math.sin(i)*.6) for i in range(9)];shutter(A(54)-.05,.4);[put(clack(1.6+.2*i),w(54,1)+i*.12,.3) for i in range(5)];chime(w(54,4),(784,987.8,1174.7),.1)
put(sweep(.9,[1300,400],.4),A(55),.22);servo(w(55,3)-.1,.5,.18);put(clack(.35),w(55,4)-.02,.7);[put(chirp(180,120,.5,3),w(55,4)+.2,.13)];c=w(55,6)-.05;put(clack(.5),c-.15,.6);put(sweep(.8,[500,4200],.6),c-.1,.36);chime(c,(523.3,659.3,784,1046.5,1318.5),.17)
# ===== scene 5: Marie wants a number
put(impact(),A(56)-.05,.5);chime(w(56,1),(659.3,830.6,987.8),.13);[put(clack(.6+.12*(i%2)),w(56,2)+i*.13,.28,.8-.12*i) for i in range(14)];put(sweep(.6,[1700,1400],.2),w(56,4),.12)
paper(w(57,3)-.05,.4);put(clack(.5),w(57,4)-.02,.65);chime(w(57,5),(523.3,659.3,784),.15);[put(pop(520+70*i),A(58)+.1+i*.16,.24,(-1)**i*.5) for i in range(6)]
put(clack(1.0),w(59,2)-.03,.4);put(clack(.6),w(59,4)-.03,.5);[put(clack(1.3+.1*(i%2)),w(59,6)-.3+i*.05,.3) for i in range(8)];put(bell(1174.7,.8,6),w(59,6),.2)
zap(w(60,4)-.05,.8,.3);geiger(w(60,1),1.8,20,.16,19);servo(w(61,2)-.05,.7,.16);[put(bell(1760,.25,12),w(61,5)+i*.16,.12) for i in range(4)];put(clack(.8),w(61,3),.35)
hissfx(w(62,0)-.05,.5,.28);put(sweep(.4,[5200,2200],.7),w(62,1)-.05,.28);[put(clack(.4+.1*(i%2)),w(62,2)-.05+i*.11,.5) for i in range(4)];put(clack(.35),w(62,4)-.02,.7);put(bell(587.3,.8,5),w(62,4),.2)
put(riser(.6),w(63,3)-.65,.2);c=w(63,3)-.05;put(impact(),c,.6);warp(c-.1,.6,.26);chime(c+.1,(440,659.3,880),.14)
put(boing(.35,360),A(64),.3);[popc(w(64,2)+i*.17,.28,(-1)**i*.4) for i in range(5)];hissfx(w(64,3),.6,.18);[put(clack(1.9),w(65,3)+i*.04,.16,math.sin(i)*.8) for i in range(34)];wh(w(65,4),.28);put(pad([146.8,185,220,293.7],1.6,.3,.8),w(65,4),.34)
c=w(66,2)-.06;put(clack(.5),w(66,1),.4);put(impact(),c,.8);geiger(c,2.0,30,.24,21,-.5);chime(w(66,3),(523.3,659.3,784,1046.5),.16)
# ===== scene 6: the stone that is too strong
put(clack(.4),w(67,4)-.02,.7);c=w(67,5)-.05;put(boing(.4,260),c,.32);put(sweep(.4,[500,3200],.5),c,.3);geiger(c,1.4,40,.22,23)
[put(thump(120,60,.2,12),A(68)+.2+i*.4,.36) for i in range(3)];put(sweep(1.2,[400,900],.5),A(68)+.1,.2);[(put(impact(),w(68,min(k,6))+.14*j,.36)) for j,k in enumerate((4,5,6))];put(boing(.5,200),B(68)-.2,.3)
[put(clack(1.0+.3*(i%3)),A(69)+i*.08,.3) for i in range(int((B(69)-A(69))/.08))];put(boing(.3,480),w(69,2),.26);[(put(clack(.6),w(70,k)-.03,.5),put(bell(784*(1.12**j),.5,8),w(70,k)+.05,.16)) for j,k in enumerate((0,3,5))]
sting(w(71,3)-.05,.45);put(pad([82.4,98,123.5],B(71)-A(71)+.2,.2,.5),A(71),.32);put(sweep(.5,[3000,600],.4),w(72,0)+.1,.22);sting(w(72,3)-.05,.5);put(boing(.4,220),B(72)-.05,.24)
[put(chirp(3600,3900,.05,12),A(73)+i*.16,.05,(-1)**i*.7) for i in range(8)];c=w(73,2)-.05
def fall(t): put(impact(),t,.75);put(clack(.7),t,.5);put(sweep(.35,[700,3800],.6),t,.4);chime(t+.1,(659.3,784,987.8,1318.5),.15);geiger(t,1.0,26,.18,int(t))
fall(c);put(impact(),w(74,1)-.05,.4);[put(bell(q,1.1,4),w(74,3)+i*.14,.13) for i,q in enumerate((587.3,740,880,1174.7))];[put(clack(1.0),A(75)+.1+i*.2,.24,-.5+.15*i) for i in range(7)];tick(w(75,2),3,.6,.26)
hissfx(A(76),B(76)-A(76)+.2,.14);fall(w(76,3)-.05);c=w(77,1)-.06;put(impact(),c,.9);put(sweep(1.4,[700,6500],.7,[1,.6,.3,0]),c,.4);D=(B(77)-w(77,4))/20;[put(pop(300+22*i),w(77,4)+i*D,.2,-.7+.07*i) for i in range(20)];chime(B(77)-.1,(523.3,659.3,784,1046.5,1318.5),.16)
put(boing(.4,300),A(78),.24);[put(clack(1.5),w(78,2)+i*.22,.24,(-1)**i*.5) for i in range(4)];put(chirp(330,180,.5,4),A(79)+.05,.2);crowd_(w(79,3)-.1,1.0,.16)
# ===== scene 7: four years in a leaking shed
steps(A(80),4,.3,.3);[put(thump(90+8*(i%4),40,.35,9),w(80,2)+i*.24,.48,(-1)**i*.5) for i in range(7)];hissfx(w(80,3),1.0,.2)
rainfx(A(81),B(84)-A(81),.12);thunder(w(81,3)-.1,.3);[put(chirp(1100+200*(i%3),700,.05,14),w(81,4)+i*.23,.3,(-1)**i*.6) for i in range(int((A(83)-w(81,4))/.23))];put(chirp(330,300,.6,2.5),B(82)-.05,.22);put(boing(.25,330),w(82,1),.18)
bubbles(A(83),B(83)-A(83)+.2,.26);put(sweep(.5,[2600,900],.5),w(83,3)-.05,.28);put(bell(1174.7,.6,7),w(83,5),.2);put(sweep(.5,[600,1900],.5),w(83,7)-.05,.3);bubbles(A(84),1.4,.24);gulp(w(84,1),.4);put(boing(.5,160),w(84,4)-.05,.3)
[put(sweep(.55,[300,520,300],.6,[0,1,0]),A(85)+i*.55,.3,math.sin(i*1.6)*.5) for i in range(int((B(85)-A(85))/.55)+1)];bubbles(A(85),B(85)-A(85),.14);put(clack(.3),w(85,6)-.02,.6);put(bell(330,.9,4),w(85,6),.18)
hissfx(w(86,1)-.1,.9,.18);[put(chirp(3400,3800,.05,12),w(86,3)+i*.14,.05) for i in range(6)];[wh(w(86,4)+i*.32,.26,(-1)**i*.7) for i in range(3)];put(pad([110,146.8,220],B(86)-A(86)+.3,.4,.8),A(86),.3)
put(thump(80,36,.7,5),w(87,3)-.05,.5);put(sweep(1.0,[2000,200],.4),w(87,3)+.1,.24);chime(w(87,5),(1318.5,1568,2093,2637),.12);c=w(88,1)-.05;put(bell(1568,1.2,4),c,.22);[put(clack(2.3),w(88,3)+i*.07,.2,math.sin(i)*.4) for i in range(8)]
put(boing(.5,300),A(89),.3);put(thump(120,40,.4,8),w(89,1)-.03,.5);put(boing(.3,520),B(89)-.1,.24)
# ===== scene 8: the light that should not be touched
put(clack(.9),A(90)-.15,.5);put(sweep(.5,[3200,400],.4),A(90)-.12,.3);put(pad([146.8,185,220,277.2],B(92)-A(90),.8,.8),A(90),.42)
[put(bell(1318.5*2**((i*7%12)/12),1.4,3),w(91,1)+i*.21,.11,math.sin(i*2)*.8) for i in range(12)];geiger(A(91),B(91)-A(91),6,.08,25);chime(A(92),(1568,1975.5,2349.3),.1);put(boing(.25,460),w(92,2),.18)
sting(A(93)-.05,.6);put(clack(.5),w(93,1),.5);geiger(A(93),1.6,36,.24,27);put(sweep(.25,[2000,900],.4),w(94,2)-.05,.3);tick(w(94,3),6,1.0,.26);geiger(w(94,1),2.0,10,.14,29,1)
[paper(w(95,1)+i*.09,.18) for i in range(10)];hissfx(w(95,3)-.05,.9,.34);sting(w(95,3)-.05,.4);put(chirp(900,1500,.25,6),B(95)-.1,.2);put(boing(.3,260),A(96),.2);chime(w(96,2),(987.8,1318.5),.1);sting(w(96,3)-.05,.45)
put(pad([98,116.5,146.8],B(97)-A(97)+.4,.4,.7),A(97),.34);paper(w(98,0)-.05,.4);put(clack(.4),w(98,0)+.4,.4);geiger(w(98,4)-.1,B(98)-w(98,4)+.6,18,.24,31);put(pad([110,130.8,164.8],B(98)-w(98,2),.3,.8),w(98,2),.32)
# ===== scene 9: into the atom
c=w(99,3)-.05;warp(c-.2,1.1,.42);put(impact(),B(99)-.05,.45);[put(clack(.9+.1*(i%5)),w(100,2)+i*.05,.24,math.sin(i*2)*.7) for i in range(int((B(100)-w(100,2)+.2)/.05))];put(thump(90,50,.3,9),w(100,3),.4)
[put(boing(.16,300+50*i),A(101)+.1+i*.22,.24,(-1)**i*.5) for i in range(6)];put(sweep(.5,[250,320],.4),A(101),.22);put(riser(.6),w(102,1)-.65,.26);c=w(102,1)-.05;put(impact(),c,.95);put(thump(70,30,.8,5),c,.6);zap(c,.4,.24);[wh(w(102,2)+i*.2,.34,(-1)**i*.8) for i in range(4)]
[wh(A(103)+i*.24,.24,(-1)**i*.8) for i in range(4)];[put(clack(2.0),w(103,5)+i*.05,.24,math.sin(i*1.7)*.6) for i in range(28)];dev(w(103,6),1.0,.16)
rng_=np.random.default_rng(4);[popc(A(104)+.1+float(x),.42,float(rng_.uniform(-.7,.7))) for x in np.sort(rng_.random(13)*(B(104)-A(104)))];wh(A(105),.24);tick(w(105,2),5,1.2,.26);put(boing(.2,440),B(105)-.35,.2);popc(B(105)+.05,.6)
D=(B(106)-w(106,3)+.1)/10;[popc(w(106,3)+i*D,.4,-.7+.15*i) for i in range(10)];put(clack(.5),B(106)+.12,.4);tick(A(107),5,B(107)-A(107),.34);put(boing(.3,320),w(107,2),.22)
put(clack(.35),w(108,1)-.03,.6);tick(w(108,2),6,1.4,.32);c=w(108,6)-.05;put(impact(),c,.6);put(pad([130.8,164.8,196,261.6],2.4,.1,1.0),c,.42);[(put(sweep(.2,[1200,3400],.5),A(109)+.12+i*(w(109,2)-A(109))/4,.26),put(pop(480+60*i),A(109)+.15+i*(w(109,2)-A(109))/4,.3)) for i in range(4)];put(pop(760),w(109,2),.3);chime(w(109,4),(784,987.8,1174.7,1568),.14)
put(pop(560),A(110),.3);button(B(110)+.02,261.6,.24)
# the race of the three brothers
tick(A(140),4,1.0,.24);sting(w(140,1)-.05,.34);crowd_(A(141),B(141)-A(141)+.4,.24);put(impact(),w(141,1)-.05,.4);[put(pop(420+110*i),w(141,1)+i*.17,.3,-.5+.5*i) for i in range(3)];put(clack(.3),B(141)+.02,.75)
crowd_(A(142),B(142)-A(142),.16);[put(thump(80,44,.2,12),A(142)+i*.27,.55,-.5+.1*i) for i in range(int((w(142,3)-A(142))/.27))];c=w(142,4)-.05;paper(c,.5);put(thump(120,50,.3,10),c+.05,.6);put(boing(.4,230),c+.1,.28);put(boing(.4,420),A(143),.24);put(chirp(420,300,.4,4),w(143,3),.18)
put(sweep(1.1,[500,900,450],.4),w(144,1)-.1,.32);[put(sweep(.35,[2200,3600],.4),w(144,2)+i*.42,.2,-.6+.5*i) for i in range(3)];put(clack(.3),w(144,5)-.04,.85);put(thump(70,34,.5,7),w(144,5)-.04,.6)
[put(clack(.9+.2*(i%2)),A(145)+i*.11,.28) for i in range(int((w(145,4)-A(145))/.11))];paper(w(145,2),.45);c=w(145,5)-.04;put(bell(392,1.2,4),c,.34);put(impact(),c,.5);crowd_(c,.9,.14)
put(bell(2637,1.0,5),w(146,1)-.05,.24);put(riser(.5),w(146,3)-.5,.22);c=w(146,3)-.05;put(impact(),c,.8);chime(c,(523.3,659.3,784,1046.5),.17);put(clack(.3),A(147)+.05,.8);[put(clack(.8),A(147)+.12+i*.1,.4) for i in range(4)];poofl(w(147,2)-.03,.45);shutter(w(147,2)-.05,.45)
# ===== scene 10: he is still among us
put(pad([98,104,146.8],B(111)-A(111)+.3,.3,.5),A(111),.32);[put(clack(1.7),w(111,2)+i*.24,.18,(-1)**i*.7) for i in range(4)];sting(w(112,3)-.05,.5);put(boing(.35,360),w(112,3),.26);put(boing(.5,180),A(113),.34);gulp(w(113,2),.5)
c=w(114,4)-.05;D=(B(114)-c)/15;[(popc(c+i*D,.34,-.7+.1*i)) for i in range(15)];D=(B(115)-w(115,3)+.3)/36;[put(pop(420+12*i),w(115,3)-.1+i*D,.17,math.sin(i*2)*.8) for i in range(36)];geiger(w(115,3),1.0,40,.2,33)
put(sweep(.6,[500,3600],.6),w(116,1)-.05,.36);[zap(w(116,3)+i*.24,.18,.2) for i in range(3)];put(impact(),w(116,1),.45);warp(A(117)-.05,.8,.3);put(pad([82.4,110,164.8],B(117)-A(117),.4,.8),A(117),.42);bubbles(w(117,4),1.6,.2,9);put(thump(60,30,.9,4),w(117,3),.45)
wh(A(148),.26);hissfx(w(148,3)-.1,.7,.14);[put(bell(2960,.14,10),w(148,3)+.1+i*.22,.22) for i in range(3)];put(pop(520),A(149),.3);chime(w(149,3),(784,987.8,1318.5),.13)
c=w(118,2)-.05;put(sweep(.9,[1600,3000],.3),c,.2);[put(bell(1174.7,.12,14),w(118,3)+i*.42,.15) for i in range(3)];c=w(118,6)-.05;zap(c,.3,.2);chime(w(118,8),(659.3,784,987.8,1318.5),.15)
# ===== scene 11: the page nobody asked about
put(sweep(.4,[2400,600],.5),A(119),.3);paper(w(119,3)-.1,.5);[put(sweep(.16,[900,2400],.6),w(120,2)+i*.09,.22,math.sin(i)*.6) for i in range(12)];tick(w(120,2),8,1.1,.28);shutter(w(120,5)-.05,.5);dev(w(120,7)-.1,.8,.18)
paper(w(121,2),.4);put(clack(.4),w(121,3)+.3,.55);put(boing(.4,220),B(121)-.05,.24);[put(chirp(3300,3500,.04,12),A(122)+.1+i*.3,.05,(-1)**i*.7) for i in range(6)];put(boing(.3,380),w(122,3),.22)
put(clack(.6),w(123,1)-.03,.45);put(pad([110,130.8,164.8],B(123)-w(123,2)+.3,.2,.7),w(123,2),.34);put(sweep(.4,[2400,500],.4),w(123,5)-.05,.26);c=w(124,1)-.05;put(clack(.35),c,.9);put(impact(),c,.7);poofl(c+.02,.35)
c=A(125)-.05;chime(c,(523.3,659.3,784,1046.5,1318.5,1568),.18,.07,2.2);crowd_(c,B(125)-c+.6,.24);[put(clack(1.4+.2*(i%3)),c+.3+i*.07,.2,math.sin(i*2)*.8) for i in range(26)];put(impact(),w(125,2)-.05,.5);chime(w(126,1),(659.3,784,987.8,1318.5),.17);put(clack(.7),w(126,3),.4)
put(boing(.5,300),A(127),.3);put(chirp(420,200,.6,3),B(127)-.2,.22);button(B(127)+.12,196,.2)
# ===== scene 12: your turn, the next case
wh(A(128),.3);put(impact(),w(128,2)-.05,.6);put(clack(.9),w(129,0)-.03,.6);put(sweep(.5,[3000,400],.4),w(129,1),.28);[put(bell(1175*2**((i*5%12)/12),1.0,4),w(129,4)+i*.2,.09,math.sin(i*2)*.7) for i in range(9)]
put(pad([98,146.8,155.6],B(130)-A(130)+.4,.3,.6),A(130),.36);put(sweep(1.6,[400,1500,500],.4),w(130,2)-.1,.28);put(boing(.4,260),w(130,4)-.05,.24);[put(sweep(.3,[500,900],.4),w(131,1)+i*.34,.2) for i in range(3)];heart(A(131),2,.35,.5)
put(boing(.2,320),A(132),.14);[put(sweep(.1,[3200,1300],.5,[0,1,0]),w(132,4)-.1+i*.15,.34,-.4+.12*i) for i in range(7)];put(clack(1.2),B(132)-.05,.45);wh(A(133),.3);chime(A(133)+.1,(784,1046.5,1318.5),.14);paper(w(133,1)-.1,.4)
[put(clack(.7+.06*i),w(134,i)-.03,.45) for i in range(3)];put(impact(),w(134,3)-.05,.4);dev(A(135)-.05,1.4,.2);chime(w(135,1),(784,987.8,1174.7),.13);c=A(136)-.04;put(impact(),c,.55);put(boing(.6,180),c+.1,.34);sting(w(136,2)-.05,.4);button(B(136)+.1,185,.26)

# ===== music
cue('Lightless_Dawn',0,A(7)-.15,ss=0,g=1,fi=.02,fo=.05)
cue('Gaslamp_Funworks',G(8),A(12)-.05,ss=0,g=1,fo=.1);cue('Investigations',G(13),A(14)-.12,hit=B(13)+.35,ss=0,g=2,fo=.35)
cue('Fairytale_Waltz',G(14),A(16)-.05,ss=0,g=1,fo=.05);cue('Spy_Glass',G(16),A(17)-.3,ss=0,g=0,fo=.03);cue('Frost_Waltz',G(18),A(22)-.1,ss=0,g=1,fo=.2)
cue('Spy_Glass',G(22),w(23,1)-.06,ss=24,g=1,fo=.05);cue('Comic_Hero',w(23,1)-.05,A(137)-.1,ss=0,g=0,fo=.15);cue('Sneaky_Snitch',G(137),w(139,1)-.05,ss=0,g=1,fo=.05);cue('Wholesome',w(139,1)-.04,A(26)-.12,ss=0,g=0,fo=.05)
cue('Midnight_Tale',G(26)+.1,w(29,2)-.05,ss=0,g=2,fo=.05);cue('Hidden_Agenda',w(29,2)-.04,A(30)-.1,ss=16,g=2,fi=.004,fo=.15)
cue('Sneaky_Adventure',G(30),A(33)-.1,ss=0,g=1,fo=.1);cue('Sneaky_Snitch',G(33),A(36)-.1,ss=32,g=1,fo=.1);cue('Mischief_Maker',G(36),A(38)-.12,ss=0,g=1,fo=.1)
cue('Spy_Glass',G(38),A(39)-.05,ss=40,g=1,fo=.03);cue('Comic_Hero',G(39),A(42)-.1,hit=A(39)-.04,ss=24,g=1,fo=.2);cue('Hidden_Agenda',G(42),A(43)-.1,ss=48,g=3,fo=.2)
cue('Magic_Escape_Room',G(43),A(46)-.05,ss=0,g=1,fo=.1);cue('Investigations',G(46),w(48,1)-.07,ss=16,g=2,fo=.03);cue('Heroic_Age',w(48,1)-.06,A(50)-.1,ss=56,g=1,fi=.004,fo=.2)
cue('Quirky_Dog',G(50),A(53)-.1,ss=0,g=0,fo=.1);cue('Merry_Go',G(53),A(55)-.05,ss=0,g=0,fo=.15);cue('Midnight_Tale',G(55),w(55,6)-.1,ss=32,g=1,fo=.05)
cue('Enchanted_Valley',w(55,6)-.06,A(59)-.1,ss=48,g=2,fo=.2);cue('The_Builder',G(59),w(63,3)-.06,ss=0,g=1,fo=.04);cue('Floating_Cities',w(63,3)-.05,A(64)-.05,ss=20,g=2,fi=.004,fo=.05);cue('Fluffing_a_Duck',G(64),A(65)+.6,ss=0,g=1,fo=.3);cue('Heroic_Age',G(66),A(67)-.1,hit=w(66,2)-.06,ss=24,g=1,fo=.2)
cue('Scheming_Weasel_faster',G(67),A(71)-.05,ss=0,g=-1,fo=.05);cue('Hidden_Agenda',G(71),A(73)-.1,ss=0,g=2,fo=.1);cue('Investigations',G(73),A(78)-.1,hit=w(73,2)-.05,ss=24,g=2,fo=.15);cue('Sneaky_Snitch',G(78),A(80)-.1,ss=48,g=1,fo=.12)
cue('The_Builder',G(80),A(86)-.1,ss=32,g=1,fo=.2);cue('Dreamy_Flashback',G(86),A(89)-.05,ss=0,g=3,fo=.1);cue('Fluffing_a_Duck',G(89),A(90)-.25,ss=32,g=0,fo=.15)
cue('Dream_Catcher',G(90),A(93)-.06,ss=16,g=3,fi=.3,fo=.03);cue('Hidden_Agenda',G(93),A(97)-.1,ss=32,g=2,fo=.2);cue('Bittersweet',G(97),w(99,3)-.2,ss=0,g=2,fi=.3,fo=.1)
cue('Hyperfun',w(99,3)-.1,A(103)-.05,ss=0,g=-1,fo=.1);cue('Investigations',G(103),A(104)-.05,ss=40,g=1,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(104),A(108)-.1,ss=0,g=-1,fo=.15);cue('Heroic_Age',G(108),A(110)-.02,hit=w(108,6)-.05,ss=40,g=1,fo=.15)
cue('Sneaky_Adventure',G(140),A(141)-.08,ss=24,g=1,fo=.05);cue('Run_Amok',G(141),A(146)-.1,ss=0,g=-1,fo=.1);cue('Comic_Hero',w(146,3)-.05,A(111)-.1,ss=0,g=1,fi=.004,fo=.15)
cue('Spy_Glass',G(111),A(113)-.05,ss=8,g=1,fo=.05);cue('Fluffing_a_Duck',G(113),A(117)-.1,ss=16,g=0,fo=.1);cue('Floating_Cities',G(117),A(148)-.1,ss=40,g=3,fo=.2);cue('Wholesome',G(148),A(119)-.08,ss=24,g=1,fo=.1)
cue('Midnight_Tale',G(119),w(124,1)-.06,ss=48,g=2,fo=.04);cue('Fanfare_for_Space',w(124,1)-.05,A(127)-.05,ss=0,g=0,fi=.004,fo=.05)
cue('Carefree',G(128),A(130)-.1,ss=0,g=0,fo=.15);cue('Hidden_Agenda',G(130),A(133)-.08,ss=0,g=2,fo=.1);cue('Investigations',G(133),A(136)-.06,ss=0,g=2,fo=.02);cue('Fluffing_a_Duck',B(136)+.1,END-.3,ss=0,g=0,fo=.25)
finish()
