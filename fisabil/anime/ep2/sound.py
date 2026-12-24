# case 2: music scene by scene + effects + voices -> mix.wav.   python sound.py TL.json VOICEDIR
# Music: Kevin MacLeod (incompetech.com), CC BY 4.0. Every character has his own tune: the case (Investigations), the whisper (Spy Glass / Floating Cities), the pigeons (Fluffing a Duck),
# the two scientists (Comic Hero), and every place its own mood. A tune always starts with a beat exactly on the move we see, and stops where the story holds its breath.
import json,math,subprocess,re,sys,os,hashlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from sfx import *
import librosa
T=json.load(open(sys.argv[1]));VOD=sys.argv[2];L={l['i']:l for l in T['lines']};END=T['end'];N=int(END*S)
A=lambda i:L[i]['t0'];B=lambda i:L[i]['t1'];w=lambda i,k:L[i]['words'][k][0]
fx=np.zeros((N+S*6,2),np.float32)
def put(x,t,g=1,pan=0):
    i=max(0,int(t*S));x=np.asarray(x,np.float32);n=min(len(x),len(fx)-i)
    if n<=0: return
    a=(pan+1)*math.pi/4;fx[i:i+n,0]+=x[:n]*g*math.cos(a)*1.3;fx[i:i+n,1]+=x[:n]*g*math.sin(a)*1.3
wh=lambda t,g=.34,p=0,up=1: put(sweep(.3,[600,4200] if up else [3800,600],.8),t-.12,g,p)
def chime(t,f=(523.3,659.3,784,1046.5),g=.14,st=.06,d=1.4):
    for i,q in enumerate(f): put(bell(q,d,2.8),t+i*st,g,(-1)**i*.4)
def crossed(t): put(impact(),t,.62);put(clack(.5),t+.02,.6);put(sweep(.18,[4000,900],.8),t-.05,.4)
def suspect(t): wh(t,.4,.5);put(impact(),t+.12,.6);put(pad([110,130.8,164.8],.9,.02,.7),t+.12,.32);put(clack(.7),t+.5,.4)
def heart(t,n,g=.55,st=.55):
    for k in range(n): put(thump(92,46,.3,14),t+k*st,g);put(thump(80,42,.3,15),t+k*st+.16,g*.6)
def splat(t,g=.5,p=0): put(thump(260,70,.16,22),t,g,p);put(sweep(.12,[2600,500],.9,[1,.4,0]),t,g*.8,p)
def gulp(t,g=.5): put(chirp(420,130,.13,9),t,g);put(chirp(160,310,.10,12),t+.13,g*.8)
def coo(t,g=.3): 
    for a,d in ((0,.16),(.2,.34),(.6,.2)):
        q=tt(d);put(np.sin(2*np.pi*(430*q+3.2*np.sin(2*np.pi*24*q)/6))*np.sin(np.pi*q/d)**.7,t+a,g)
def tick(t,n,d,g=.3):
    for k in range(n): put(clack(1.3 if k%2 else 1.05),t+k*d/n,g,(-1)**k*.3)
def rainfx(t,d,g): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[1200,9000],'band',fs=S,output='sos'),x);x*=np.minimum(1,np.minimum(tt(d)[:len(x)]/.25,(d-tt(d)[:len(x)])/.25));put(x/np.abs(x).max(),t,g)
def paper(t,g=.3,p=0): put(sweep(.22,[2500,7000,3000],.5,[0,1,.3,.8,0]),t,g,p)
def zap(t,d=.5,g=.3): q=tt(d);put(np.sign(np.sin(2*np.pi*92*q))*np.random.default_rng(3).random(len(q))*np.minimum(1,(d-q)/.1),t,g*.35);put(sweep(d,[3000,8000],.6),t,g)
snap=lambda t,g=.5:put(clack(1.6),t,g)


def hissfx(t,d,g=.2): x=R.standard_normal(int(d*S));x=sosfilt(butter(2,[2600,7600],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.3,(d-q)/.35).clip(0))*(.75+.25*np.sin(2*np.pi*3.1*q));put(x/np.abs(x).max(),t,g)
def flap(t,n=5,g=.3,p=0): [put(sweep(.09,[900,300],.6,[0,1,0]),t+i*.085,g*(1-.08*i),p) for i in range(n)]
def ring(t,n=1,g=.2):
    for k in range(n): q=tt(.42);put((np.sin(2*np.pi*440*q)+np.sin(2*np.pi*480*q))*.5*np.minimum(1,(.42-q)/.02)*(np.sin(2*np.pi*20*q)>-.3),t+k*.55,g)
def button(t,root=261.6,g=.3): put(sum(bell(root*m,.7,6) for m in(.5,1,1.5,2)),t,g);put(thump(root/2,root/2.2,.3,12),t,g*1.2)     # the little "ta!" that closes a joke
def sting(t,g=.5): put(impact(),t,g);put(pad([110,116.5,164.8],1.3,.02,1.0),t,g*.8)
def zipup(t,d=.35,g=.3): put(sweep(d,[500,4200],.5),t,g)
def servo(t,d,g=.12): q=tt(d);put(np.sin(2*np.pi*np.cumsum(120+60*np.sin(np.pi*q/d))/S)*np.sin(np.pi*q/d)**.5+.3*np.sign(np.sin(2*np.pi*31*q))*np.sin(np.pi*q/d),t,g)
def warp(t,d,g=.4): put(sweep(d,[300,900,5200],.6,[.1,.5,1]),t,g);q=tt(d);put(np.sin(2*np.pi*np.cumsum(60+700*(q/d)**3)/S)*(q/d)**2,t,g*.35)

# ===== scene 1: a whisper from the whole sky
hissfx(0,B(0)+.3,.20);wh(w(0,1)-.1,.3);put(chirp(600,1100,.2,7),w(0,1),.10);put(boing(.4,240),A(1),.3);put(riser(.5),w(1,2)-.5,.25);put(impact(),w(1,2),.4);put(pad([98,116.5,146.8],1.2,.05,.7),w(1,2),.35)
hissfx(A(2)-.1,B(3)-A(2),.22);wh(A(2),.35);zipup(w(2,3)-.1,.6,.3);wh(w(3,1)-.05,.3,-.5);chime(w(3,1),(784,1175),.10);wh(w(3,3)-.05,.3,.5);put(bell(440,1.2,3),w(3,3),.13);wh(w(3,5)-.1,.3)
snap(A(4),.5);wh(A(4),.35);flap(w(4,3),6,.35,.3);coo(B(4)-.05,.22);coo(w(5,2),.26);button(B(5)+.02,293.7,.22);[put(clack(1.4),A(6)+.05+.35*i,.5) for i in range(3)];put(sweep(.1,[5000,8000],.5,[0,1,0]),B(6)-.2,.5)
put(clack(.45),A(7)-.05,.8);wh(A(7),.3);c=w(7,3)-.1;sting(c,.45);hissfx(c,1.4,.25)
for i in (8,9): wh(A(i)-.1,.4,.4 if i==8 else -.4);put(impact(),A(i),.5);chime(w(i,2),(659.3,784,987.8),.11)
put(bell(1760,.8,4),w(9,5)+.22,.15);put(clack(1.7),w(9,5),.4);put(chirp(900,1000,.08,14),w(10,1),.2);put(clack(1.9),B(10)-.05,.35)
put(pop(420),A(11),.35);put(pop(520),w(11,1),.35);put(impact(),A(12)-.05,.6);wh(w(12,2)-.1,.4,-.5);put(boing(.35,200),w(12,3),.25)
servo(A(13),1.1,.14);put(pad([146.8,220,277.2],2.2,.4,1.0),A(13),.3);c=w(14,1)-.1;hissfx(c,B(15)-c+.4,.22);tick(A(14),4,.9,.25)
put(riser(.6),w(15,3)-.6,.2);put(boing(.45,260),A(16),.35);wh(A(17),.35)
put(impact(),A(18)-.06,.5)
# ===== scene 2: why such a big ear
wh(A(19),.3);put(pop(500),w(19,3),.3);put(sweep(.8,[700,3200],.5),A(20),.3);chime(w(20,1),(784,987.8,1318.5),.14);put(boing(.5,280),A(21),.35);put(pop(700),w(21,1),.4);put(chirp(1400,500,.5,4),w(21,3),.12)
wh(A(22)-.05,.3);[ (put(chirp(700+90*i,1500,.12,9),w(22,3)+.24*i,.22,-.5+.25*i),put(bell(1175,.5,6),w(22,3)+.24*i+.12,.09,.5-.25*i)) for i in range(5)]
put(sweep(.6,[2400,500],.6),w(23,1),.3);put(thump(160,60,.3,12),w(23,2),.45);chime(w(23,6)-.05,(784,987.8,1175,1568),.14);[put(bell(1568+130*i,.5,6),A(24)+.2+i*.16,.08,math.sin(i)) for i in range(5)]
[put(pop(330+90*i),A(25)+i*.18,.3,-.4+.4*i) for i in range(3)];[put(sweep(.5,[400,1100,400],.4),w(25,4)+i*.45,.22,(-1)**i*.5) for i in range(4)]
zipup(A(26),.5,.28);hissfx(w(26,3),B(26)-w(26,3)+.4,.24);put(chirp(300,900,.25,7),A(27),.25);hissfx(w(27,2)-.1,.7,.16);put(clack(1.2),A(28),.45);[put(chirp(1200,1250,.05,20),A(28)+.1+.12*i,.2) for i in range(4)]
sting(A(29)-.05,.4);[put(bell(523.3*1.26**i,.8,4),w(30,1)+i*.26,.18) for i in range(3)];put(sweep(1.4,[5200,2600],.4),w(30,4),.2);chime(A(31)+.1,(2093,2349,2637,3136),.09);tick(A(31)+.2,9,.9,.18)
# ===== scene 3: the city
suspect(A(32)-.1)
for i in range(14): q=tt(.16);put(np.sign(np.sin(2*np.pi*(260+70*(i*5%7))*q))*np.exp(-q*14)*.5,w(33,1)+i*(B(33)-w(33,1))/14,.10+.012*i,math.sin(i*2.1)*.8)
put(sweep(.8,[600,2600],1.0),w(33,3),.2);wh(w(34,3)-.1,.3);snap(w(34,3),.4);servo(w(35,0),B(35)-w(35,0)+.2,.22);put(clack(.4),B(35)+.05,.7);hissfx(A(36),1.0,.07);put(chirp(500,260,.5,4),w(36,3)-.05,.2);hissfx(w(36,3),.9,.24)
crossed(A(37)+.35);put(clack(.6),B(37)-.05,.6)
# ===== scene 4: the pigeons
suspect(A(38)-.1);coo(B(38)-.1,.3);coo(w(39,1),.25);flap(w(39,2),4,.25,-.4);put(boing(.4,200),w(39,3),.25)
put(bell(330,1.2,3),w(40,2),.16);[splat(w(40,2)+i*.17,.3,(-1)**i*.5) for i in range(4)];chime(A(41),(1568,1976,2349),.11);button(A(42)+.02,220,.25)
sting(A(43)-.03,.45);chime(w(44,2),(523.3,659.3,784,1046.5),.17);put(impact(),w(44,2)-.05,.45);hissfx(w(45,3)-.1,.9,.2);put(clack(.5),w(45,4)-.05,.8);wh(w(45,4),.4)
put(boing(.35,300),A(46)+.2,.3)
t=B(46)+.02
while t<A(47)-.22: put(sweep(.2,[1800,5200],.6,[0,1,.2]),t,.42,math.sin(t*9)*.6);t+=.27
put(sweep(.5,[500,2600],.5),w(47,0),.3);put(clack(.6),w(47,1),.5);q=tt(1.6);put(np.sign(np.sin(2*np.pi*(62*q+.8*np.sin(2*np.pi*9*q))))*.5*np.minimum(1,(1.6-q)/.4),w(47,3)-.1,.12);[put(clack(1.6),w(47,3)+.1+.28*i,.25) for i in range(4)]
hissfx(A(49)-.1,B(49)-A(49)+.4,.24);coo(w(51,1)-.1,.34);button(B(51)+.02,196,.26);put(boing(.5,300),A(52),.35);flap(A(52)+.2,5,.3,-.5);wh(A(53),.3,.6);flap(w(53,1),7,.22,.4);crossed(w(53,5)-.05)
# ===== scene 5: the ear itself
suspect(A(54)-.1);put(chirp(420,900,.2,8),w(54,3),.2);q=tt(1.0);put(np.sin(2*np.pi*(2300+40*np.sin(2*np.pi*6*q))*q)*np.sin(np.pi*q),w(55,3)-.05,.05);put(chirp(700,300,.7,3),B(55)-.2,.14)
[put(sweep(.3,[2500,6500],.4,[0,1,.6,0]),w(56,1)-.1+i*.42,.4,-.5+.25*i) for i in range(5)];chime(B(56)-.25,(1318.5,1760,2093),.12)
put(sweep(1.0,[4200,1400],.7),w(57,4)-.2,.35);chime(w(57,6)-.05,(1046.5,1318.5,1568,2093),.14);put(pop(520),A(58),.35);[put(pop(500+80*i),w(58,3)-.1+i*.11,.35,-.4+.4*i) for i in range(3)];put(chirp(700,1900,.4,3),B(58)-.3,.10)
hissfx(A(59)-.05,w(59,2)-A(59),.26);hissfx(w(59,2),B(60)-w(59,2),.12);put(clack(.8),w(60,1),.5);sting(w(60,3)-.05,.45);put(boing(.25,380),A(61),.25);heart(A(61)+.1,3,.4)
# ===== scene 6: the sky
suspect(A(62)-.1);put(riser(1.0),w(62,2)-.5,.25);wh(A(63),.3);put(chirp(900,240,.6,3),w(63,4)-.1,.2);put(bell(392,1.6,2.5),w(63,5),.14);hissfx(A(64),B(64)-A(64)+.3,.22);button(B(64)+.03,220,.2)
put(sweep(.9,[400,1600],.5),A(65),.25);wh(w(65,5),.4,.9);[wh(A(66)+i*.2,.26,(-1)**i*.9) for i in range(6)];hissfx(A(66),B(66)-A(66)+.3,.24)
tick(w(67,4),6,1.3,.3);tick(A(68),8,B(68)-A(68)+.4,.3);button(B(69)+.02,196,.26);put(impact(),A(70),.5);put(boing(.5,420),A(70)+.05,.3)
for k,f in ((1,(1568,2093)),(2,(784,987.8,1175)),(4,(659.3,880)),(5,(587.3,698.5))): wh(w(71,k)-.12,.36,(-1)**k*.5);chime(w(71,k),f,.12)
hissfx(A(72)-.1,B(72)-A(72)+.3,.2);[put(bell(1568*2**(-i/12),.4,8),A(73)+.1+i*.16,.10) for i in range(6)]
# ===== scene 7: the right question
crossed(w(74,2)+.02);put(clack(.35),w(74,3)-.02,.95);paper(w(74,3)-.1,.4)
wh(A(75),.3);chime(w(75,3),(587.3,740,880),.12);[put(pop(300+90*i),w(75,3)+i*.13,.35,-.6+.4*i) for i in range(4)];put(impact(),w(75,5)-.05,.55);chime(w(75,7),(784,987.8,1318.5),.14)
[put(pop(620+90*i),A(76)+.1+i*.14,.25,-.3+.3*i) for i in range(3)];put(sweep(.8,[900,300],.5),A(77),.25)
hissfx(A(78),B(78)-A(78)+.3,.2);zipup(w(78,4)-.1,.7,.32);[put(sweep(.25,[1200,3200],.5),A(79)+i*.4,.25,(-1)**i*.7) for i in range(3)];put(impact(),w(79,2)-.05,.4)
put(riser(w(80,3)-A(80)-.05),A(80),.4);c=w(80,3)-.04;put(impact(),c,.95);chime(c,(523.3,784,1046.5,1568),.18,.05,2.0);tick(c+.2,4,1.1,.4);put(boing(.4,300),A(81),.35)
# ===== scene 8: the phone
ring(A(82)-.55,2,.22);put(clack(.9),A(82)-.02,.6);wh(w(82,3)-.1,.3);wh(A(83),.35);[put(clack(.8+.1*i),w(83,1)+i*.17,.4,-.4+.2*i) for i in range(5)]
put(pop(480),A(84),.35);hissfx(w(84,1)-.1,B(84)-w(84,1)+.3,.24);put(pad([196,233.1,293.7],B(85)-A(85),.3,.4),A(85),.35);put(clack(.6),w(85,3)-.1,.7);c=A(86)-.04;put(impact(),c,.6);put(chirp(500,150,.8,3),B(86)-.1,.25)
[put(pop(500+70*(i*3%5)),A(87)+i*.12,.22,math.sin(i)*.4) for i in range(6)];[put(sweep(.2,[1800,5200],.6,[0,1,.2]),w(87,4)-.1+i*.27,.38) for i in range(4)]
# ===== scene 9: looking far is looking back
D=(B(88)-w(88,2))/8;put(sweep(.6,[700,2400],.5),A(88),.3)
[put(bell(587.3*2**(j/12),.9,4),w(88,2)+i*D,.14,-.7+.2*i) for i,j in enumerate((0,2,4,5,7,9,11,12))]
[put(bell(1175*2**(j/12),1.6,2.4),w(89,1)+i*.22,.09,math.sin(i*2)) for i,j in enumerate((0,4,7,11,14))];put(sweep(.08,[6000,8000],.6,[0,1,0]),w(90,2)-.05,.6);put(clack(1.8),w(90,2)-.02,.6)
[put(sweep(.35,[500*1.3**i,1500*1.3**i],.4),w(91,1)+i*.3,.24,(-1)**i*.4) for i in range(5)];warp(w(92,3)-1.0,1.05,.45);hissfx(A(92),B(92)-A(92),.16)
c=w(93,3)-.05;put(sweep(.6,[4200,500],.8),c-.05,.45);chime(c+.1,(523.3,659.3,784,987.8,1318.5,1568),.18,.07,2.4);put(pad([261.6,329.6,392,493.9],2.4,.1,1.4),c,.4);put(boing(.4,260),A(94),.3);put(pop(500),w(94,2),.3)
# ===== scene 10: the film runs backwards
put(sweep(.9,[300,900],.5),A(95),.25);c=w(95,4)-.1;[put(clack(1.1+.25*(i%2)),c+i*.09,.35) for i in range(int((B(95)-c)/.09))];warp(c,B(95)-c+.2,.35)
warp(A(96),B(96)-A(96)+.1,.5);put(pad([82.4,123.5,164.8,196],B(97)-A(96)+.2,.8,.2),A(96),.5);rainfx(w(96,2),B(97)-w(96,2)+.1,.16);put(chirp(500,1500,.3,5),A(97),.25);zap(w(97,2)-.05,.6,.3)
c=w(98,0)-.04;put(sweep(.35,[5200,180],.9,[1,.7,.2,0]),c,.6);put(impact(),c+.12,.7)
[put(clack(1.0+.05*i),w(98,2)+i*(B(98)-w(98,2)-.1)/14,.42,-.7+.1*i) for i in range(14)]
put(pad([146.8,220,277.2,329.6],B(99)-A(99)+.5,.6,.8),A(99)-.1,.42);[put(boing(.16,360+50*(i%4)),A(100)+.2+i*.28,.24,math.sin(i*2)*.7) for i in range(int((B(100)-A(100))/.28))]
put(sweep(1.6,[2600,700],.6),A(101),.25);put(riser(.9),w(102,1)-.9,.4);c=w(102,1)-.05;put(impact(),c,.95);put(sweep(1.4,[900,7000],.8,[1,.7,.4,0]),c,.45);chime(c,(523.3,659.3,784,1046.5,1318.5,1568,2093),.18,.05,2.4)
[put(sweep(.14,[1200,3600],.5),A(103)+.1+i*.3,.24,(-1)**i*.8) for i in range(4)];c=w(104,1)-.05;put(sweep(.5,[4200,700],.7),c-.3,.4);put(impact(),c,.6);chime(w(104,3),(659.3,987.8,1318.5),.14)
# ===== scene 11-12: how light became a whisper
put(pop(480),A(105),.3);put(sweep(.7,[1600,2600,1600],.4),w(106,0),.24);[put(sweep(.5,[500+300*i,900+400*i],.5),w(106,4)-.1+i*.42,.4) for i in range(3)];put(chirp(260,900,1.0,1.5),w(106,4),.14)
q=tt(B(107)-A(107));f=880*2**(-3*np.clip(q/q[-1],0,1));put(np.sin(2*np.pi*np.cumsum(f)/S)*np.minimum(1,(q[-1]-q)/.2),A(107)+.1,.16);put(bell(1318.5,.9,4),w(108,1),.13);put(thump(150,60,.5,8),w(108,2),.6);hissfx(w(108,3)-.1,1.0,.2)
sting(w(109,2)-.05,.45);[put(clack(1.5),A(109)+.1+i*.13,.3) for i in range(4)];put(bell(1568,1.4,3),B(109)+.05,.16);button(A(110)+.05,233.1,.22);[put(bell(523.3*1.26**i,.8,4),w(110,2)+i*.24,.17) for i in range(3)]
D=B(111)-A(111);q=tt(D);put(np.sin(2*np.pi*np.cumsum(620*2**(-2.2*q/D))/S)*np.sin(np.pi*q/D),A(111),.12);hissfx(w(111,5),B(111)-w(111,5)+.4,.2);chime(w(112,2),(784,987.8,1318.5),.13)
# ===== scene 13: case closed, hear it yourself
c=w(113,1)-.04;put(impact(),c,.9);put(clack(.4),c,.9);put(boing(.3,320),A(114),.25);chime(w(114,1),(987.8,1318.5),.10)
put(clack(.8),A(115)-.02,.6);hissfx(A(115),B(116)-A(115)+.2,.26);chime(w(116,4)-.1,(784,1046.5,1318.5),.15);chime(w(116,6),(987.8,1318.5,1568),.10);[put(clack(1.9),A(117)+.1+i*.31,.22) for i in range(6)]
wh(A(118),.3);chime(A(118)+.2,(1318.5,1568,1976,2349),.10,.1);c=w(118,3)-.02;put(impact(),c,.45);D=A(119)-c-.3
for i in range(46): put(bell(1200+90*(i*7%11),.18,16),c+.3+D*.62*(1-math.sqrt(1-i/46)),.05+.0006*i,math.sin(i*1.7)*.7)
[put(clack(1.7+.2*(i%2)),A(119)+.05+i*.19,.35) for i in range(int((B(119)-A(119))/.19)+1)]
# ===== scene 14: gold in the dust, the forgotten page
[put(sweep(.2,[1800,5200],.6,[0,1,.2]),A(120)+i*.3,.38,(-1)**i*.4) for i in range(int((w(120,3)-A(120))/.3))];c=w(120,3)-.08;chime(c,(523.3,659.3,784,1046.5,1318.5,1568),.18,.06,2.0);put(impact(),c,.5)
c=A(121)-.05;put(impact(),c,.6);chime(w(121,1),(784,987.8,1175,1568),.16);x=sweep(2.4,[1500,2600],1.2,[0,.6,1,.8,0]);put(x*(.6+.4*np.random.default_rng(5).random(len(x))),A(121),.24);put(boing(.3,260),A(122),.3);coo(B(122)-.1,.3)
wh(A(123),.3);[put(bell(1318.5+200*i,.6,5),w(123,3)+i*.12,.10) for i in range(4)];coo(B(123)-.05,.28);flap(B(123)+.1,3,.2)
paper(w(124,3)-.15,.45);put(pad([146.8,174.6,220],B(124)-A(124)+.4,.4,.6),A(124),.35);D=(w(125,4)-A(125))/16;[(put(clack(1.0+.03*i),A(125)+i*D,.36,.7-.09*(i%8)),paper(A(125)+i*D,.12)) for i in range(16)]
[put(sweep(.16,[2600,4200],.4,[0,1,0]),w(125,4)+.1+i*.21,.28,(-1)**i*.4) for i in range(8)];put(pop(480),A(126),.3);c=A(127)+.42;put(thump(120,45,.6,8),c,.8);put(clack(.35),c,.8);q=tt(.5);put(np.sin(2*np.pi*2100*q)*np.exp(-q*3)*.3,B(127)+.05,.03)
sting(w(128,2)-.05,.6);paper(A(128),.4)
# ===== scene 15: the baby picture of the universe
hissfx(A(129),B(129)-A(129),.16);c=w(129,1)-.05;chime(c,(659.3,784),.12);put(riser(1.0),A(130),.3);put(thump(90,40,1.2,3),A(130)+.1,.5);put(sweep(1.5,[400,2200],.8),A(130)+.1,.35);c=w(130,5)-.05
[put(bell(784*2**((i*5%12)/12),.8,4),c+.1+i*.12,.10,-.8+.12*i) for i in range(13)];put(boing(.35,300),w(131,2),.28);[put(pop(420+60*i),A(131)+.05+i*.09,.25,(-1)**i*.5) for i in range(5)]
[put(pop(300+60*i),A(132)+.5+i*.14,.32,-.6+.3*i) for i in range(5)];c=w(132,4);put(sweep(1.2,[400,2400],.5),c-.1,.3);chime(c+.3,(523.3,659.3,784,987.8,1175,1568),.15,.12,2.4)
for k,f in ((1,(1046.5,1318.5)),(2,(784,987.8)),(4,(523.3,659.3,784,1046.5))): wh(w(133,k)-.12,.34,(-1)**k*.4);chime(w(133,k),f,.16)
hissfx(A(134),B(134)-A(134)+.8,.14);put(pad([146.8,220,277.2,370],B(134)-A(134)+.7,.5,1.0),A(134),.35)
# ===== scene 16: the secret letter
flap(A(135)-.1,7,.32,-.6);coo(w(135,2),.2);paper(w(135,4)-.05,.45);put(boing(.3,340),w(135,5),.22);paper(A(136),.3);tick(w(136,4)-.05,8,B(136)-w(136,4)+.9,.36)
put(pad([110,138.6,164.8,207.7],B(137)-A(137)+.3,.4,.6),A(137),.3);[put(bell(1568+(i%2)*200,.7,9),A(138)+.25+i*.48,.10) for i in range(3)];[put(clack(1.5),A(138)+.24+i*.483,.45) for i in range(int((B(138)-A(138))/.483)+1)]
wh(A(139),.35);chime(w(139,1),(784,987.8,1175,1568),.16);put(impact(),w(140,3)-.05,.5);coo(w(141,1)-.1,.4);coo(w(141,1)+.55,.34);button(END-.62,293.7,.3)

# ===== the extra lines (142-151) and the wordless moments
RG=np.random.default_rng(77)
def scratch(t,d,g=.2):
    k=t
    while k<t+d: l=.05+.09*RG.random();put(sweep(l,[2600+1800*RG.random(),4200+2400*RG.random()],.5,[0,1,.4,0]),k,g*(.6+.6*RG.random()));k+=l+.02
def rip(t,g=.4,p=0): put(sweep(.17,[1400,7600],1.0,[.2,.6,1,.3]),t,g,p);put(clack(1.5),t+.16,g*.7,p)
def steps(t,d,g=.25,r=9.):
    for k in range(int(d*r)): put(thump(230 if k%2 else 190,90,.07,30),t+k/r,g,(-1)**k*.2)
def fire(t,d,g=.2):
    x=RG.standard_normal(int(d*S));x=sosfilt(butter(2,[180,1500],'band',fs=S,output='sos'),x);q=tt(d)[:len(x)];x*=np.minimum(1,np.minimum(q/.15,(d-q)/.3).clip(0))*(.7+.3*np.sin(2*np.pi*9*q));put(x/np.abs(x).max(),t,g);[put(clack(1.2+RG.random()),t+d*RG.random(),g*.9,RG.random()-.5) for _ in range(int(d*9))]
servo(A(144)-.05,w(144,2)-A(144),.2);scratch(w(144,2)-.05,B(144)-w(144,2)+.2,.26)
fire(A(145)-.05,B(145)-A(145)+.25,.13);fire(w(145,4)-.1,B(145)-w(145,4)+.35,.26);put(boing(.4,420),w(145,4),.22)
put(clack(.4),w(142,1)-.08,.7);put(thump(120,50,.25,14),w(142,1)-.08,.7);put(clack(.42),w(142,1)+.14,.45);put(pad([110,130.8],1.0,.02,.7),A(142),.22)
paper(A(143),.4);paper(A(143)+.5,.3,.4);tick(A(143),5,1.7,.14);coo(B(143)-.08,.34);button(B(143)+.25,196,.2)
c=w(150,2)-.1;put(sweep(.75,[700,3600],.5),c-.5,.3,.4);put(clack(.7),c+.25,.8);put(bell(1175,.7,6),c+.25,.24);tick(A(150),4,c+.2-A(150),.2)
put(pad([146.8,220,277.2,329.6],w(146,5)-A(146)+.2,.5,.3),A(146),.32);[put(bell(784*2**(j/12),1.0,4),A(146)+.25+i*.42,.10,-.5+.25*i) for i,j in enumerate((0,4,7,11,14)) if A(146)+.25+i*.42<w(146,5)]
c=w(146,5)-.1;t1=w(146,6)-.02;put(chirp(1500,320,t1+.35-c,2),c,.2);put(sweep(t1+.35-c,[4200,700],.6),c,.35);put(thump(170,60,.3,12),t1+.35,.7);put(boing(.4,300),t1+.38,.3);flap(t1+.36,5,.32);coo(t1+.75,.2)
splat(B(147)+.01,.75);put(boing(.35,190),B(147)+.05,.22)
[put(bell(1568+160*(i*5%7),.6,6),A(148)+.2+i*.17,.07,math.sin(i*2)*.7) for i in range(int((B(148)-A(148))/.17))];chime(w(148,3)-.05,(784,987.8,1318.5,1568),.12)
[put(chirp(800+120*(i%3),1300+150*(i%2),.07,16),A(149)+.05+i*.13,.16,math.sin(i*2)*.4) for i in range(int((B(149)-A(149))/.13)+2)]
for i,t in enumerate((A(151)-.1,w(151,2)-.1,w(151,5)-.1)): put(clack(1.1),t+.02,.6);put(clack(1.5),t+.10,.45);put(sweep(.12,[5000,8000],.5,[0,1,0]),t+.02,.4);chime(t+.05,((523.3,),(659.3,987.8),(784,1046.5,1318.5,1568))[i],.16)
# Tayf on the rolling wheel
a,b=B(35)+.16,A(36)-.1;servo(a,b-a,.3);steps(a+.05,b-a-.15,.3,11);[put(boing(.22,330+60*(i%3)),a+.2+i*.42,.22,math.sin(i*2)*.4) for i in range(int((b-a-.3)/.42))]
# curling
a,b=B(46)+2.75,A(47)-.1;[put(sweep(.1,[2200,6200],.6,[0,1,.2]),a+i*.13,.32,(-1)**i*.4) for i in range(int((b-a)/.13))];put(sweep(b-a,[300,1900],.9,[.3,.7,1]),a,.3);put(chirp(400,1500,b-a,2),a,.10);put(boing(.4,260),b-.15,.35)
# the chase and the chase back
a,b=B(52)+.2,A(53)-.1;m=(a+b)/2;wh(a,.35,.5);steps(a+.1,m-a-.1,.28,10);[put(sweep(.16,[700,2600],.6,[0,1,0]),a+.35+i*.5,.35,.5-i*.3) for i in range(int((m-a-.4)/.5)+1)];flap(a,10,.2,-.4);flap(a+.95,10,.2,-.5)
put(sweep(.25,[4000,900],.8),m-.05,.5);put(boing(.3,420),m,.3);steps(m+.05,b-m-.05,.34,13);flap(m,12,.3,-.3);flap(m+1.0,10,.3,.2);coo(m+.4,.3);coo(m+1.2,.3)
# taped to the wall
a=B(56)+.18;[rip(a+i*.13+.02,.45,-.3+.2*i) for i in range(4)];[put(chirp(520,760,.09,14),a+1.0+i*.17,.16) for i in range(6)];put(pop(700),a+1.5,.2);put(pop(560),a+2.0,.2)
# the escape of the light
a,b=B(102)+.2,A(103)-.1;m=(a+b)/2;warp(a-.1,m-a+.1,.4);[put(sweep(.35,[500,2600],.5),a+.2+i*.38,.3,(-1)**i*.8) for i in range(int((m-a)/.38))];put(sweep(.4,[900,4200],.7),m-.05,.4,-.5)
for i,q in enumerate((.32,.72)): put(sweep(.22,[2600,700],.7,[0,1,0]),m+(b-m)*q,.45,-.4+.8*i);put(boing(.3,300-60*i),m+(b-m)*q+.18,.24,-.4+.8*i)
chime(b-.35,(784,1046.5,1318.5),.10)

# ===== music
MD=os.path.dirname(os.path.abspath(__file__))+'/../mus/';CA='/tmp/mcache';os.makedirs(CA,exist_ok=True);META={}
def meta(n):
    if n in META: return META[n]
    c=f'{CA}/{n}.json'
    if not os.path.exists(c):
        r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',MD+n+'.mp3','-af','ebur128=framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr;y,s=librosa.load(MD+n+'.mp3',sr=22050);o=librosa.onset.onset_strength(y=y,sr=s);_,b=librosa.beat.beat_track(onset_envelope=o,sr=s,units='time');k=librosa.time_to_frames(b,sr=s);st=o[np.minimum(k,len(o)-1)]
        json.dump(dict(I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1]),beats=[round(float(x),3) for x in b],st=[round(float(x),2) for x in st],len=len(y)/s),open(c,'w'))
    META[n]=json.load(open(c));return META[n]
M=np.zeros((N+S*6,2),np.float32);CUES=[]
def fade(x,a,b):
    n=max(1,min(int(a*S),len(x)//2));x[:n]*=np.linspace(0,1,n)[:,None]**1.0;n=max(1,min(int(b*S),len(x)//2));x[-n:]*=np.linspace(1,0,n)[:,None];return x
def cue(n,a,b,hit=None,ss=0,g=0,fi=.03,fo=.25,exact=False):
    """play tune n from a to b (seconds of the film); one of its strong beats near ss + (hit-a) falls exactly on `hit`"""
    m=meta(n);hit=a if hit is None else hit;want=ss+hit-a
    if not exact:
        c=[(abs(t-want)-.12*s_/(max(m['st'])+1e-6)*4,t) for t,s_ in zip(m['beats'],m['st']) if abs(t-want)<1.6 and t-(hit-a)>=0]
        if c: ss=min(c)[1]-(hit-a)
    d=b-a
    if ss+d>m['len']-.5: d=m['len']-.5-ss;print('SHORT',n,a,b)
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-t',f'{d+fo:.3f}','-i',MD+n+'.mp3','-af',f"volume={-21-m['I']+g:.2f}dB,acompressor=threshold=-24dB:ratio=2.5:attack=12:release=240:makeup=2",'-f','f32le','-ar','48000','-ac','2','-'],capture_output=True).stdout
    x=fade(np.frombuffer(r,np.float32).reshape(-1,2).copy(),fi,fo);i=int(max(0,a)*S);k=min(len(x),len(M)-i);M[i:i+k]+=x[:k];CUES.append((round(a,1),round(b,1),n,round(ss,2)))
G=lambda i,x=.08:A(i)-x
cue('Spy_Glass',0,A(4)-.15,hit=w(0,1),ss=0,g=1,fo=.12)
cue('Fluffing_a_Duck',G(4),A(7)-.12,ss=0,fo=.1)
cue('Comic_Hero',G(7),A(13)-.1,hit=A(8),ss=2,g=1,fo=.4)
cue('Floating_Cities',G(13),w(16,0)-.05,ss=8,fi=.4,fo=.1)
cue('Investigations',G(17),A(19)-.12,hit=A(18)-.06,ss=0,g=2,fo=.35)
cue('Merry_Go',G(19),A(25)-.1,ss=0,fo=.35)
cue('Midnight_Tale',G(25),A(28)-.12,ss=0,fo=.1);cue('Midnight_Tale',G(29),B(31)+.1,ss=24,fo=.3)
cue('Hidden_Agenda',G(32),A(37)-.05,ss=0,g=2,fo=.08)
cue('Fluffing_a_Duck',G(38),w(40,1)-.05,ss=16,fo=.15);cue('Fluffing_a_Duck',w(44,2)-.08,A(46)-.1,ss=32,g=1,fo=.08);cue('Fluffing_a_Duck',B(46)-.02,A(48)-.1,ss=0,g=3,fo=.08);cue('Fluffing_a_Duck',G(52),A(54)-.12,ss=40,g=1,fo=.2)
cue('The_Builder',G(54),A(59)-.1,ss=8,fo=.4)
cue('Sneaky_Adventure',G(62),A(64)-.05,ss=0,g=1,fo=.12);cue('Sneaky_Adventure',G(65),A(68)-.1,ss=16,g=1,fo=.1)
cue('Fairytale_Waltz',G(71),A(74)-.1,ss=16,g=2,fo=.2)
cue('Investigations',G(75),w(79,2)-.1,ss=16,g=1,fo=.12)
cue('Run_Amok',G(82),A(85)-.1,ss=0,g=0,fo=.25);cue('Quirky_Dog',G(87),A(88)-.12,ss=0,g=1,fo=.2)
cue('Floating_Cities',G(88),w(93,2)-.05,ss=40,fi=.3,fo=.1)
cue('Run_Amok',w(95,4)-.1,w(98,0)-.04,ss=48,g=1,fo=.02)
cue('Enchanted_Valley',G(99),w(102,0)-.05,ss=8,g=2,fi=.5,fo=.1);cue('Heroic_Age',w(102,1)-.05,w(146,5)-.12,ss=56,g=1,fi=.01,fo=.12);cue('Fluffing_a_Duck',w(146,6)+.33,A(105)-.1,ss=0,g=1,fo=.2)
cue('Carefree',G(105),A(109)-.05,ss=0,fo=.08);cue('Carefree',G(111),A(113)-.1,ss=32,fo=.12)
cue('Investigations',w(113,1)-.04,A(115)-.1,ss=0,g=2,fi=.004,fo=.2)
cue('Pixel_Peeker_Polka_-_faster',G(115),w(118,3)-.1,ss=0,g=-1,fo=.2);cue('Pixel_Peeker_Polka_-_faster',w(118,3)-.05,A(120)-.1,ss=32,g=0,fo=.2)
cue('Comic_Hero',w(120,3)-.08,A(122)-.1,ss=24,g=2,fi=.004,fo=.15);cue('Fluffing_a_Duck',G(122),A(124)-.1,ss=0,g=1,fo=.2)
cue('Frost_Waltz',G(124),A(128)-.05,ss=0,g=2,fo=.06)
cue('Enchanted_Valley',G(129),A(135)-.12,hit=w(130,5)-.05,ss=48,g=3,fi=.5,fo=.8)
cue('Scheming_Weasel_faster',G(135),A(137)-.1,ss=0,g=1,fo=.12);cue('Ibn_Al-Noor',G(137),A(138)-.08,ss=0,g=2,fo=.1)
cue('Investigations',G(139),END-.7,hit=w(140,3)-.05,ss=24,g=2,fo=.12)
for c in CUES: print(*c)
vo=sf.read(VOD+'/vo.wav',dtype='float32')[0];V=np.zeros(len(M),np.float32);n=min(len(vo),len(V));V[:n]=vo[:n]
from soft import soft_voice,soft_fx
V=soft_voice(V,list(T['lines']));fx=soft_fx(fx)
rv=np.zeros((len(V),2),np.float32)
for d,g,c_ in ((.021,.16,0),(.034,.13,1),(.047,.10,0),(.061,.08,1),(.083,.055,0),(.107,.04,1)): k=int(d*S);rv[k:,c_]+=V[:-k]*g
rv=sosfilt(butter(2,[250,4200],'band',fs=S,output='sos'),rv,axis=0)
e=np.abs(V);k=int(.02*S);e=fftconvolve(e,np.ones(k)/k,'same');on=(e>.012).astype(np.float32);k=int(.28*S);on=fftconvolve(on,np.hanning(k)/np.hanning(k).sum()*1.6,'same').clip(0,1)
duck=1-.62*on;dfx=1-.5*on;bed=M*(.60*duck)[:,None]+fx*(.34*dfx)[:,None]
mx=(V[:,None]*1.0+rv*.55+bed)[:N]
sf.write('pre.wav',mx.astype(np.float32),S,subtype='FLOAT')
def loud(f): return subprocess.run(f"ffmpeg -hide_banner -nostats -i {f} -af ebur128=peak=true:framelog=verbose -f null -",shell=True,capture_output=True,text=True).stderr
LIM='alimiter=limit=0.84:level=false:attack=4:release=80'
subprocess.run(f"ffmpeg -v error -y -i pre.wav -af '{LIM}' p2.wav",shell=True,check=True);I=float(re.findall(r'I:\s+(-[\d.]+)',loud('p2.wav'))[-1])
subprocess.run(f"ffmpeg -v error -y -i pre.wav -af 'volume={-14.5-I:.2f}dB,{LIM}' -c:a pcm_s16le mix.wav",shell=True,check=True);r=loud('mix.wav');print('was',I,'final',re.findall(r'I:\s+(-[\d.]+)',r)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
b=bed[:N].mean(1);q=[]
for l in L.values(): a,z=int(l['t0']*S),int(l['t1']*S);q.append((round(float(20*np.log10(np.sqrt((V[a:z]**2).mean())/(np.sqrt((b[a:z]**2).mean())+1e-6))),1),l['i']))
print('voice over bed, lowest:',sorted(q)[:10])
