# scenes 2-12: music + effects + voices -> mix2.wav. Music: "Investigations" Kevin MacLeod, CC BY 4.0. Same chain as sound.py.
import json,math,subprocess,re,sys
from sfx import *
T=json.load(open(sys.argv[1]));VOD=sys.argv[2];L=T['lines'];END=T['end'];N=int(END*S)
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

# scene 2: the clue
wh(A(0)-.1,.3);put(chirp(600,1200,.18,7),w(0,1),.12);chime(w(0,2),(784,1046.5),.12)
wh(A(1),.35,-.5);wh(w(1,3),.4,.5);put(bell(880,.9,4),w(1,1),.12,.5);put(bell(660,.9,4),w(1,4),.12,-.5)
for i in range(5): put(pop(420+70*i),w(2,3)-.1+i*.16,.4,-.2+.1*i);put(clack(.9+.1*i),w(2,3)-.1+i*.16,.35)
wh(A(3),.3);splat(w(3,3)-.08,.75);put(boing(.5,150),w(3,3)+.05,.45)
wh(A(4),.25);put(chirp(1300,500,.4,4),w(4,1),.10);put(bell(988,1.4,3),w(4,3),.18);snap(w(4,3)-.05,.4)
put(riser(.5),w(5,2)-.5,.25);put(impact(),w(5,2)-.02,.42);chime(w(5,2),(523.3,659.3,784,987.8,1318.5),.13)
put(boing(.4,240),A(6)-.08,.4);put(clack(.6),w(6,3)-.1,.7);put(clack(.5),w(6,3)+.06,.6)
wh(A(7),.3,-.3);put(pop(260),w(7,1),.35);[splat(w(7,4)+i*.13,.2,(-1)**i*.4) for i in range(5)]
wh(A(8),.35,.4);put(sweep(.22,[1500,5000],.6),w(8,1)-.05,.4);crossed(w(8,2)+.18)
put(pad([196,246.9,293.7],1.6,.3,.7),A(9),.28);put(chirp(700,420,.5,4),B(9)-.1,.14)
wh(A(10),.3,.3);put(pad([110,116.5,164.8],1.6,.05,1.0),w(10,1),.4);put(chirp(500,240,.4,5),B(10),.14)
# scene 3: thickness
suspect(A(11)-.1)
put(sweep(B(12)-A(12),[500,1400,900],.6),A(12),.22)
for i in range(7): put(pop(380+60*i),w(12,1)+(B(12)-w(12,1))*(.12+.115*i),.35)
wh(w(13,1)-.1,.35,.5);put(bell(1175,1,4),w(13,2),.14,.4);wh(w(13,4)-.1,.35,-.5);put(bell(587,1,4),w(13,5),.16,-.4)
put(impact(),w(14,0)-.06,.5)
for i in range(5): put(pop(420+70*i),w(14,3)-.1+i*.08,.35,-.5);put(pop(420+70*i),w(14,3)-.06+i*.08,.35,.5)
wh(A(15)-.05,.3);crossed(w(15,2)-.04)
# scene 4: flaws
suspect(A(16)-.1)
[put(pop(500+60*i),w(17,0)+i*.09,.3,(-1)**i*.5) for i in range(5)];[put(sweep(.13,[3000,8000],.4,[0,1,0]),w(17,1)+i*.12,.35,(-1)**i*.4) for i in range(3)];splat(w(17,2),.5);splat(w(17,2)+.17,.4)
put(riser(.8),w(18,4)-.8,.2);chime(w(18,4)-.05,(784,1175,1568),.16)
for i in range(16): splat(A(19)+i*(B(19)-A(19)+.1)/16,.32,math.sin(i*2.3)*.7)
put(clack(.8),w(20,1),.5);put(clack(.7),w(20,3),.5);put(riser(B(20)-A(20)),A(20),.22)
c=w(21,1)-.05;put(sweep(.45,[6000,400],.7,[1,.6,.2,0]),c,.5);put(boing(.5,300),c+.1,.2)
chime(w(22,1),(523.3,659.3,784,1046.5,1318.5,1568),.17,.07,2.0);put(impact(),w(22,1)-.06,.45);put(pad([261.6,329.6,392],2.2,.1,1.4),w(22,1),.3)
[put(clack(1.5+.1*i),w(23,1)+i*.06,.4,(-1)**i*.5) for i in range(8)]
wh(A(24)-.05,.3);crossed(w(24,1)-.04)
put(pad([98,116.5,146.8,174.6],B(25)-A(25)+.3,.4,.4),A(25),.42);heart(A(25)+.3,4,.4)
# scene 5: ball and Sun
c=w(26,1)-.1;wh(c-.1,.6,-.3);put(thump(330,120,.2,18),c,.95);put(clack(.75),c,.8);put(sweep(w(26,3)-c+.9,[2400,700,1600],.5),w(26,3)-.1,.35)
[put(boing(.22,300+60*i),A(27)+i*.35,.22,(-1)**i*.3) for i in range(int((B(27)-A(27))/.35)+1)]
for i in range(8): put(chirp(700+90*i,1300+90*i,.12,9),w(28,1)+i*.14,.13,-.6+.17*i)
D=(B(29)-A(29))/5
[ (put(thump(170,80,.18,18),A(29)+i*D,.5,-.5+.25*i),put(bell(784*1.12**i,.7,5),A(29)+i*D+.05,.12,-.5+.25*i)) for i in range(5)]
put(sweep(.35,[1000,6000],.5),w(30,1)-.12,.45);chime(w(30,2),(659.3,987.8,1318.5),.14)
put(thump(330,120,.2,18),w(31,1)-.05,.9);crossed(w(31,1)+.06);wh(w(31,1)+.1,.5,-.5)
suspect(A(32)-.1);wh(w(32,4)-.1,.35);put(sweep(.8,[500,2600],.6),w(32,5),.25)
[put(sweep(.1,[4000,7000],.4,[0,1,0]),A(33)+i*.13,.28,math.sin(i)) for i in range(int((w(33,3)-A(33))/.13))];put(impact(),w(33,3)-.1,.5);wh(w(33,4),.35)
crossed(w(34,0)+.05);c=w(34,2)-.1;put(sweep(.7,[3000,200],.8,[.6,1,.5,0]),c,.5);put(thump(110,40,.9,6),c+.45,.7);heart(c+.55,3,.45,.36)
# scene 6: the forgotten witness
for k in (2,4,6): wh(w(35,k)-.22,.4,(-1)**k*.4);crossed(w(35,k))
put(pad([110,130.8,155.6,207.7],B(37)-A(36)+.3,.5,.3),A(36),.42);[put(sweep(.2,[2500,5000],.4),A(36)+i*.13,.25) for i in range(3)];chime(A(36)+.45,(880,1108.7),.10);heart(A(37),3,.5)
c=w(38,1)-.05;put(riser(.7),c-.7,.35);put(impact(),c,.9);chime(c,(523.3,784,1046.5,1568),.16,.05,1.8)
chime(A(39),(1046.5,1318.5,1568,2093),.10,.09,1.6);x=R.standard_normal(int((B(39)-A(39))*S));cr=sosfilt(butter(2,[500,2400],'band',fs=S,output='sos'),x)*(.6+.4*np.sin(tt(B(39)-A(39))[:len(x)]*19));put(cr/np.abs(cr).max()*np.sin(np.linspace(0,np.pi,len(cr)))**.6,A(39),.35)
c=w(40,3)-.1;[put(pop(600+180*i),c+.1*i,.45,[-.5,.5,0][i]) for i in range(3)];put(chirp(300,900,.3,5),c,.25)
# scene 7: the decisive experiment
put(impact(),A(41)-.15,.7);put(pad([130.8,164.8,196,246.9],B(41)-A(41)+.4,.1,.6),A(41)-.1,.35)
put(sweep(w(42,3)-A(42),[400,1200],.5),A(42),.22);c=w(42,3)-.12;put(clack(.5),c,.8);put(bell(440,2,2),c,.26);put(sweep(.4,[900,3500],.5),c,.3)
heart(A(43),1);[put(thump(210,110,.1,30),A(43)+i*.16,.35,-.5+.12*i) for i in range(6)];put(clack(.45),w(43,2)-.05,.8)
c=w(44,2)-.08
for i in range(4):
    q=tt(.32);put(np.sin(2*np.pi*(620+190*np.sign(np.sin(2*np.pi*3.1*q)))*q)*.6*np.sin(np.pi*q/.32),A(44)+i*.34,.20)
put(chirp(900,220,.25,6),c,.4);put(boing(.4,190),c+.12,.35)
put(impact(),A(45)-.08,.75);put(bell(440,2.4,1.6),A(45),.28);put(bell(880,2,2),A(45)+.04,.12)
chime(w(46,2),(523.3,659.3,784),.15);put(impact(),w(46,2)-.04,.4)
put(sweep(.8,[600,3000,1500],.5),A(47)-.05,.45);put(bell(740,2,2),w(47,1)+.1,.24)
put(impact(),A(48)-.08,.5);put(chirp(420,1500,.6,2.4),w(48,2)-.08,.22);put(bell(1480,1.6,3),w(48,3),.18)
wh(w(49,0)-.05,.4,-.4);wh(w(49,2)-.05,.4,.4);[put(thump(240,140,.07,30),A(49)+.2+i*.13,.25,math.sin(i)) for i in range(14)]
put(boing(.5,330),A(50)-.05,.4);put(chirp(1100,180,.6,3),w(50,1),.3)
[wh(A(51)+.05+j*.14,.3,.5) for j in range(3)];put(thump(300,140,.15,18),A(51)+.75,.6);put(chirp(500,1300,.3,6),A(51)+.8,.3)
wh(A(52),.35,.5);put(chirp(300,120,.5,4),w(52,4)-.05,.35);put(clack(.5),w(52,4)+.2,.7)
# scene 8: the reveal
z=A(54)-.1;put(pad([55,82.4,110,116.5],z-A(53)+.25,.3,.03),A(53)-.25,.5);put(bell(2637,1.4,3),w(53,2)-.05,.2);put(riser(1.2),z-1.2,.4)
put(impact(),z,1.0);put(sweep(.4,[600,4500],.8),z-.1,.5);c=w(54,1)-.1;put(boing(.5,280),c,.4);put(clack(.4),c,.7)
[put(chirp(500+80*i,760+80*i,.12,8),A(55)+i*.28,.14,math.sin(i)) for i in range(int((B(55)-A(55))/.28))]
put(sweep(1.0,[300,2600],.6),w(56,1)-.3,.35);[put(bell([659,784,988][i%3],.8,5),w(56,2)-.1+i*.11,.12,(-1)**i*.5) for i in range(9)]
c=w(57,5)-.12;put(riser(1.1),c-1.1,.45);[put(clack(.8+.05*i),c-.9+i*.08,.3) for i in range(11)]
put(impact(),c,1.0);put(sweep(.7,[7000,700],.9),c,.45);chime(c+.05,(523.3,659.3,784,1046.5,1318.5,1568,2093),.18,.05,2.2);[put(pop(520+150*i),c+.08+.09*i,.5,[-.6,0,.6][i]) for i in range(3)]
put(boing(.35,240),w(58,1),.25);c=w(58,3)-.1;[put(pop(480+140*i),c+i*.09,.45,-.5) for i in range(3)];put(clack(.45),c,.9);put(impact(),c,.5)
put(sweep(A(60)-A(59),[400,2600,1200],.6),A(59)-.1,.4);chime(w(59,3),(659.3,784,1046.5,1318.5),.13,.09)
wh(A(60),.3);put(bell(1568,1.4,3),w(60,2),.18);put(clack(.9),A(60)+.35,.5)
c=w(61,0)-.05;put(riser(.6),c-.45,.3);put(impact(),c+.15,.5);chime(c+.2,(523.3,659.3,784,1046.5,1318.5,1568,2093),.18,.06,2.4)
put(pad([130.8,196,261.6,329.6,392],A(63)-A(62)+.1,.4,.7),A(62)-.1,.5);[put(bell([1046.5,1318.5,1568,1975.5][i%4],1.4,3),A(62)+i*.36,.08,math.sin(i*2)) for i in range(int((B(62)-A(62))/.36)+1)]
put(sweep(.2,[2500,700],.8),A(63)-.12,.5);put(thump(150,55,.4,10),A(63)+.06,.9);c=w(63,1)-.02;put(impact(),c,1.0);put(clack(.35),c,1.0)
# scene 9: everyday
rainfx(B(63)+.3,A(65)-B(63)-.3,.16);put(chirp(2200,700,.3,5),w(64,0)-.38,.2);put(boing(.35,420),w(64,0)-.02,.35);put(chirp(900,1700,.1,12),w(64,0),.35)
put(sweep(B(65)-A(65),[700,3600],.5),A(65),.3);chime(A(65)+(B(65)-A(65))*.4,(1318.5,),.2);chime(w(65,3),(784,1046.5,1318.5,1568),.14,.06)
wh(A(66),.3);put(clack(.9),w(66,1),.4)
put(impact(),A(67)-.06,.6);put(boing(.5,140),A(67),.45)
c1=w(68,2)-.42;put(thump(300,140,.18,16),c1,.8);put(chirp(500,1500,.4,5),c1,.3);c=w(68,4)-.1;gulp(c+.2,.7);gulp(c+.42,.6);[put(clack(.6),c+.7+i*.2,.35) for i in range(3)]
[put(clack(.8),w(69,1)+.06+i*.48,.8) for i in range(2)];put(pad([523.3,784,1046.5],1.6,.3,.6),A(69)-.1,.12)
[(put(bell([440,554.4,659.3][i],1.6,2.4),w(70,i)-.04,.3,[-.6,0,.6][i]),put(thump(200,80,.2,16),w(70,i)-.04,.4)) for i in range(3)];put(sweep(1.2,[400,7000],.7),w(70,3)-.1,.4);chime(w(70,5)-.05,(880,1108.7,1318.5,1760),.15)
# scene 10: thirty years
paper(A(71)-.05,.4);chime(w(71,1),(784,988),.12);c=w(71,2)-.15;put(impact(),c,.95);put(pad([73.4,87.3,110,116.5],B(71)-c+.3,.02,.4),c,.5);[paper(c+.1+i*.13,.34,math.sin(i*1.7)*.7) for i in range(int((B(71)-c)/.13))];put(clack(.5),w(71,3),.6)
put(chirp(500,900,.25,6),B(72)-.1,.14)
D=w(73,3)-.15-A(73)+.1;[put(sweep(.09,[3000,1500],.5,[0,1,0]),A(73)-.1+D*(i+1)/31,.4,.4) for i in range(30)];tick(A(73)-.1,int(D/.16),D,.25);put(pad([110,130.8,164.8],D,.6,.2),A(73)-.1,.3);c=w(73,3)-.05;put(bell(196,2.4,1.6),c,.4);put(chirp(700,1300,.2,7),c+.55,.14)
c=A(74)-.1;put(impact(),c,.75);chime(c,(523.3,659.3,784,1046.5,1318.5,1568,2093),.18,.06,2.2);put(pad([261.6,329.6,392,523.3],B(74)-c+.2,.05,.5),c,.35)
[put(clack(1.7),A(75)+i*.075,.22,(-1)**i*.3) for i in range(12)];put(chirp(1000,350,.5,4),B(75)-.1,.18)
# scene 11: the hidden member
def snore(t,g=.22): put(sweep(.8,[200,520,240],.35),t,g);put(chirp(900,1250,.35,3),t+.95,g*.35)
snore(A(76)-.1,.3);put(pad([146.8,174.6,220],A(79)-A(76),.6,.5),A(76),.30);put(chirp(500,760,.25,6),A(77),.13);put(sweep(1.0,[250,700],.5),w(78,0)+.3,.3);heart(w(78,1)-.1,2,.4)
D=w(79,5)-A(79);tick(A(79),int(D/.09),D,.28);put(sweep(D,[500,3000,900],.6),A(79)-.1,.4);put(impact(),w(79,5)-.1,.5);chime(w(79,7),(587.3,784,880),.12,.12,2)
D=(B(80)-A(80))*.95/3;[(wh(A(80)+i*D+.05,.25,-.4+.4*i),put(chirp(300+140*i,520+240*i,.4,3),A(80)+i*D+.3*D,.22,-.4+.4*i),put(bell([523.3,659.3,784][i],1,4),A(80)+i*D+.8*D,.14)) for i in range(3)]
c=w(81,2)-.2;put(sweep(.9,[2500,400],.6),c,.35);put(pad([55,58.3,82.4],A(82)-c+.1,.3,.05),c,.55);heart(c+.4,3,.4)
c=w(82,1)-.1;put(riser(c-A(82)+.5),A(82)-.3,.5);put(chirp(300,2400,c-A(82)+.3,.6),A(82)-.1,.16);put(impact(),c,1.0);zap(c,.6,.25)
c=w(83,3)-.15;put(impact(),c,.8);put(boing(.4,300),c+.1,.3);put(sweep(1.0,[300,900,500],.5),c,.35);chime(c,(392,466.2,587.3),.13,.07)
c=w(84,4)-.15;put(sweep(.5,[500,6000],.5),c,.5);put(bell(1175,1.5,3),c+.45,.2);[put(chirp(1500,1500,.05,2),c+.6+i*.4,.10) for i in range(4)]
wh(w(85,0),.35,-.5);wh(w(85,4),.35,.5);c=w(85,7);put(clack(1.0),c,1.0);[put(chirp(1900,1900,.045,2),c+.06+i*.09,.10,-.3) for i in range(6)];chime(c+.1,(1318.5,1760,2093),.13)
put(boing(.35,300),A(86),.25);chime(w(86,2),(784,988,1318.5),.14)
# scene 12: the next case
x=R.standard_normal(int((A(89)-A(87)+.2)*S));hs=sosfilt(butter(2,[700,3200],'band',fs=S,output='sos'),x);d=len(hs)/S;hs=hs/np.abs(hs).max()*(.55+.45*np.sin(2*np.pi*.45*tt(d)[:len(hs)]))*np.minimum(1,np.minimum(tt(d)[:len(hs)]/.4,(d-tt(d)[:len(hs)])/.1));put(hs,A(87)-.25,.32)
put(pad([110,123.5,164.8,185],A(89)-A(88),.8,.1),A(88)-.1,.4);put(sweep(1.2,[400,1600,400],.5),w(88,5)-.2,.25)
heart(A(89),2,.5);c=w(89,3)-.12;put(riser(.8),c-.8,.35);put(impact(),c,.95);coo(c+.25,.38);put(boing(.4,260),A(90),.35);coo(B(90)-.05,.25)
wh(A(91),.35,.5);paper(w(91,1)-.1,.5);put(sweep(.6,[600,4000],.6),w(91,1),.3);chime(w(91,2),(523.3,659.3,784,1046.5),.14)
put(thump(120,50,.5,8),A(92)-.12,.7);chime(B(92),(784,988,1175),.10)
OFF=B(93)+.25;CARD=B(93)+1.55;put(clack(.7),OFF,.9);snore(OFF+.25,.4);put(impact(),CARD,.5);chime(CARD+.1,(523.3,659.3,784,1046.5,1318.5),.14);snore(CARD+2.6,.22);snore(CARD+5.0,.18)

# scene 13: questioning the witness
put(thump(120,50,.5,8),0,.6);put(pad([110,130.8,164.8],w(94,4),.5,.3),.1,.38);put(clack(1.2),.9,.16,-.3)
c=w(94,4)-.1;put(impact(),c,.55);put(bell(2093,1.4,3),c+.2,.16)
[put(boing(.3,260+50*i),A(95)+.06+i*.1,.16,-.5+.3*i) for i in range(4)];c=w(95,3)-.12;chime(c,(784,1046.5,1318.5,1568),.16);put(pop(500),c,.4)
put(pad([92.5,110,138.6],w(96,2)-A(96),.05,.1),A(96),.4);c=w(96,2)-.1;put(boing(.5,280),c,.45);[put(bell([1046.5,1318.5,1568,1318.5,1760][i],.9,4),c+.12+i*.16,.15,(-1)**i*.4) for i in range(5)]
wh(A(97),.35,-.3);put(clack(1.1),A(97)+.35,.3);put(impact(),w(97,3)-.1,.4)
for i in range(9): put(chirp(1700+90*(i%4),2300,.07,14),A(98)+.05+i*.13,.13,math.sin(i*2)*.8);put(thump(330,240,.04,40),A(98)+.1+i*.13,.2,math.sin(i))
put(pad([98,116.5,138.6],w(98,3)-A(98),.2,.1),A(98),.35);c=w(98,3)-.1+.26;put(impact(),c,1.0);put(clack(.4),c,1.0);put(bell(220,1.6,2),c+.02,.25);put(clack(1.2),c+.28,.7)
put(pop(700),A(99)+.05,.3,-.5);put(pop(900),A(99)+.3,.3,-.5);put(pop(500),w(99,1)-.06,.4,.5);c=w(99,4)-.08;put(clack(1.0),c,.7);put(sweep(.35,[800,3200],.6),c,.35);put(chirp(500,1400,.2,7),c+.12,.2)
put(sweep(w(100,5)-w(100,2),[400,5200],.6),w(100,2),.36);chime(w(100,2),(1046.5,1568,2093),.12);c=w(100,5)-.1;put(impact(),c,.7);put(bell(3136,2.2,1.4),c,.13);put(bell(3322,2.2,1.4),c,.09)
[put(sweep(.09,[2500,5200],.4,[0,1,0]),A(101)+.05+i*(B(101)-A(101))*.75/14,.35,.5) for i in range(12)];put(chirp(900,350,.35,5),w(101,4)-.1,.3)
put(pad([146.8,220,293.7],B(102)-A(102),.5,.6),A(102),.36);chime(w(102,2)-.05,(587.3,784,987.8,1174.7,1568),.15,.12,2.0)
put(impact(),A(103)-.08,.45);wh(w(103,2)-.2,.45,.5);c=w(103,4)-.08;put(sweep(w(103,7)-c,[3000,300,2600],.6),c,.4);tick(c,int((w(103,7)-c)/.07),w(103,7)-c,.3);put(impact(),w(103,7)-.15,.75);chime(w(103,7)-.1,(523.3,784,1046.5),.14)
put(pad([110,146.8,164.8],w(104,4)-A(104)+.4,.4,.4),A(104),.3);[(put(sweep(.2,[600,2600],.5),w(104,5)+i*.28-.05,.35,-.4),put(bell([784,987.8,1174.7][i],1.2,3.5),w(104,5)+i*.28,.16,-.4)) for i in range(3)]
put(sweep(.7,[700,4200],.5),A(105),.35,.3);[(put(pop(420+120*i),w(105,3)+i*.08,.4,.4),put(bell([784,987.8,1174.7][i],1.0,3.5),w(105,3)+i*.08,.13,.4)) for i in range(3)];chime(w(105,5)-.1,(1174.7,1568),.13)
put(chirp(700,1300,.2,7),A(106),.16);c=w(106,3)-.12;put(boing(.3,300),c,.3);paper(c,.35);put(sweep(.12,[3500,6500],.5),w(106,5)-.1,.5);snap(w(106,5)+.02,.6)
put(impact(),A(107)-.06,.6);put(sweep(.8,[500,6000,800],.8),w(107,2)-.15,.6)
# scene 14: the glass raindrop, the blue sky
put(chirp(1500,600,.2,8),A(108)+.2,.25);wh(w(108,3)-.15,.45,.5);[put(boing(.28,260+60*i),w(108,7)-.12+i*.16,.34,.5-.5*i) for i in range(3)];put(sweep(.7,[6000,3500],.3),w(108,7)+.3,.14)
put(chirp(2200,900,.14,9),A(109)+.15,.25);put(boing(.3,420),w(109,3)-.1,.3);put(sweep(.3,[900,3500],.6),w(109,3)-.05,.3)
D=w(110,5)-.3-A(110);x=R.standard_normal(int(D*S));g_=sosfilt(butter(2,[380,1500],'band',fs=S,output='sos'),x)*(.55+.45*np.sin(tt(D)[:len(x)]*58));put(g_/np.abs(g_).max()*np.minimum(1,(D-tt(D)[:len(x)])/.15),A(110)+.1,.30);[put(chirp(260+40*i,620+90*i,.09,10),A(110)+.2+i*D/9,.22,(-1)**i*.3) for i in range(9)]
wh(w(110,5)-.1,.3,.5);[put(thump(180,90,.1,25),w(110,5)+.1+i*.24,.35) for i in range(3)];put(clack(.6),w(110,7)-.1,.5);put(sweep(.5,[900,4200],.5),w(110,7)+.05,.35);chime(w(110,8),(587.3,880,1174.7),.13)
put(impact(),A(111)-.05,.45);chime(A(111),(784,987.8,1318.5),.13);put(sweep(B(111)-w(111,1),[600,3600],.5),w(111,1),.28)
for k_,f_ in ((w(112,0)+.2,330),(w(112,4)+.15,250),(w(112,8)+.15,420)): put(boing(.42,f_),k_-.02,.5);put(bell(f_*4,1.0,4),k_,.14)
put(sweep(1.2,[500,2600,900],.5),A(112)-.05,.28);[put(pop(520+150*i),w(112,8)+.25+i*.09,.4,-.5) for i in range(3)]
put(sweep(1.1,[300,1700],.4),A(113)+.1,.30);put(pad([261.6,329.6,392],B(113)-A(113)+.2,.4,.4),A(113),.22)
[put(boing(.16,340+40*(i%3)),A(114)+i*.18,.15) for i in range(int((w(114,2)-A(114))/.18))];c=w(114,2)-.15;put(chirp(500,2600,.4,3),c,.35);put(sweep(.4,[900,6000],.7),c,.45,.5)
D=B(114)-w(114,3);[put(pop(500+97*(i*7%9)),w(114,3)+D*(i/26)**.8,.30,math.sin(i*2.4)*.8) for i in range(26)];chime(w(114,7),(784,1046.5,1318.5,1568),.13)
put(sweep(w(115,6)-w(115,2),[2600,500],.5),w(115,2),.3);[put(chirp(1500-90*i,2300-90*i,.13,8),w(115,4)-.1+i*.1,.16,-.3-.05*i) for i in range(8)];c=w(115,6);put(impact(),c+.1,.45);chime(c+.1,(440,554.4,659.3),.15)
put(pad([174.6,220,261.6,329.6],B(116)-A(116)+.4,.3,.5),A(116)-.1,.4);put(boing(.35,220),w(116,3),.25)
# scene 15: the telescope
chime(A(117),(1046.5,1568),.13);put(sweep(.7,[700,3000],.5),A(117)+.1,.3);c=w(117,4)-.1;[put(bell([659.3,784,987.8][i],1.0,4),c+.35+i*.1,.14,-.3+.3*i) for i in range(3)];put(sweep(.7,[4500,900],.6),c,.35)
q=tt(B(118)-A(118));put(np.sin(2*np.pi*(320*q+9*np.sin(2*np.pi*2.2*q)))*np.sin(np.pi*q/q[-1]),A(118),.12);put(boing(.4,200),A(118),.25)
c=w(119,0)+.22;wh(c-.18,.4,-.3);put(thump(300,90,.25,14),c,1.0);put(clack(.5),c,.8);put(chirp(1800,250,.8,2.6),c+.05,.3,-.5);c=w(119,2)-.1;wh(c,.45,.5);put(clack(.8),c+.2,.7);put(sweep(.5,[1200,6000],.5),c+.4,.32);chime(c+.85,(1046.5,1318.5,2093),.15)
chime(A(120)+.1,(784,987.8,1174.7),.11);put(pop(700),w(120,2)-.05,.35);put(bell(2093,1.6,3),w(120,2)+.45,.16)
put(sweep(1.1,[120,420,160],.7),A(121)+.25,.7);put(thump(80,45,.6,6),A(121)+1.3,.7);put(pad([130.8,196,261.6,329.6],B(121)-A(121),.4,.6),A(121),.4);chime(w(121,3),(1046.5,1318.5,1568,2093),.12,.1)
put(pad([110,164.8,220,277.2],B(122)-A(122)+.5,.3,.7),A(122)-.1,.45);[put(bell([1760,2093,2637,2349][i%4],1.4,3),A(122)+.1+i*.3,.07,math.sin(i*2)) for i in range(6)]
# scene 16: fingerprints of light
c=A(123)-.13;put(impact(),c,.9);put(clack(.45),c,.8);c=w(123,1)-.1;put(sweep(.6,[900,5000],.5),c,.35);[put(sweep(.06,[3000,5000],.4,[0,1,0]),c+.1+i*.11,.28,math.sin(i)) for i in range(10)];chime(w(123,3)-.05,(784,987.8,1318.5),.14)
c=w(124,1)-.05;put(chirp(300,1500,.12,10),c,.4);put(pop(600),c+.08,.5);put(boing(.4,240),c+.2,.3)
[(put(sweep(.25,[500,2400],.5),A(125)+.08+i*.12,.3,.5-.5*i),put(bell([659.3,784,987.8][i],1.0,4),w(125,2)+i*.25,.15,.5-.5*i)) for i in range(3)]
for k_ in (0,2): c=w(126,k_)+.06;put(impact(),c,.75);put(clack(.5),c,.8);[put(bell(1318.5+110*i,.4,7),c+.12+i*.05,.07) for i in range(9)]
put(pad([82.4,123.5,164.8],w(127,3)-A(127),.8,.1),A(127),.5);put(riser(1.0),w(127,3)-1.1,.35);c=w(127,3)-.12;wh(c-.05,.4);put(impact(),c+.28,.6);put(bell(1174.7,2.6,1.6),c+.28,.24);put(bell(1244.5,2.6,1.6),c+.3,.10)
put(chirp(400,700,.2,6),A(128)+.05,.18);put(boing(.3,380),A(128)-.03,.25)
paper(A(129)-.05,.45);[put(chirp(520-30*i,300,.16,8),A(129)+.32+i*.22,.17,(-1)**i*.6) for i in range(4)];c=w(129,5)-.1;put(impact(),c,.7);chime(c,(523.3,659.3,784,1046.5,1318.5),.17);
[put(pop(380+37*(i*5%8)),A(130)+.1+i*.13,.22,math.sin(i)*.3) for i in range(int((w(130,4)-A(130))/.13))];c=w(130,4)-.1;put(sweep(.7,[700,2600],.6),c,.4);c+=.7;put(impact(),c,.75);chime(c,(659.3,784,987.8,1318.5),.17)
[put(pop(500+60*i),A(131)+i*.08,.3,(-1)**i*.5) for i in range(5)];put(sweep(1.2,[400,1500],.4),A(131)+.3,.25);put(chirp(900,1900,.5,2.5),w(131,2),.12)
put(pad([146.8,220,293.7,370],B(132)-A(132)+.4,.5,.7),A(132)-.1,.45);[(put(bell([1046.5,1318.5,1568][i],1.6,3),w(132,2)-.1+i*.3+.1,.15,.2+.2*i),put(sweep(.3,[1500,4500],.4),w(132,2)-.1+i*.3,.2,.3)) for i in range(3)]
# scene 17: past the other end
put(sweep(.8,[400,2400],.4),w(133,1)-.1,.3);put(bell(880,1.2,3),w(133,1)+.35,.18)
c=w(134,1)-.1;put(impact(),c,.8);zap(c,.4,.2);chime(c,(784,932.3,1174.7),.14);put(clack(.7),w(134,2)-.05,.6)
c=w(135,3)-.15;put(sweep(.3,[600,4500],.7),c,.45);D=B(136)-c;q=tt(B(135)-c+.2);put(np.sign(np.sin(2*np.pi*(205*q+1.5*np.sin(2*np.pi*3*q))))*.4*np.sin(np.pi*q/q[-1]),c+.1,.13)
chime(A(136),(1046.5,1318.5),.11);put(boing(.3,330),w(136,3)-.08,.25);c=w(136,5)-.1;put(sweep(.4,[4000,600],.7),c,.35);q=tt(max(.8,w(136,8)-c+.5));put(np.sign(np.sin(2*np.pi*np.cumsum(np.linspace(260,150,len(q)))/S))*.4*np.minimum(1,(q[-1]-q)/.2),c,.13,.3)
[put(bell(1568,.35,8),w(136,8)-.1+i*.12,.16,-.6+.2*i) for i in range(7)];put(thump(200,90,.15,18),B(136)-.1,.5)
[put(pop(420+80*i),A(137)+i*.05,.28,-.6+.2*i) for i in range(7)];put(sweep(1.2,[500,2600,700],.5),A(137),.25);chime(w(137,3)-.05,(784,987.8,1174.7,1568),.15)

# --- music: the one track, cut to the story; it stops where the story holds its breath
MUS=float(subprocess.run("ffprobe -v error -show_entries format=duration -of csv=p=0 ../mus/Investigations.mp3",shell=True,capture_output=True,text=True).stdout)
def mus(ss,d): r=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss:.3f}','-t',f'{d:.3f}','-i','../mus/Investigations.mp3','-af','acompressor=threshold=-26dB:ratio=3:attack=8:release=220:makeup=4','-f','f32le','-ar','48000','-ac','2','-'],capture_output=True).stdout;return np.frombuffer(r,np.float32).reshape(-1,2).copy()
M=np.zeros((N+S*6,2),np.float32)
def fade(x,a,b):
    n=max(1,min(int(a*S),len(x)//2));x[:n]*=np.linspace(0,1,n)[:,None];n=max(1,min(int(b*S),len(x)//2));x[-n:]*=np.linspace(1,0,n)[:,None];return x
pos=float(T.get('mus0',0))
def play(a,b,fi=.25,fo=.12,ss=None):
    """keep the track running from where it was; wrap round before its ending"""
    global pos
    if ss is not None: pos=ss
    while a<b-.05:
        room=MUS-4-pos
        if room<1: pos=0;room=MUS-4
        d=min(b-a,room);last=d>=b-a-.01;x=mus(pos,d+(0 if last else .5));x=fade(x,fi,fo if last else .5);i=int(a*S);n=min(len(x),len(M)-i);M[i:i+n]+=x[:n];pos+=d;a+=d;fi=.5
CUTS=[(0,w(98,3)-.02),(w(98,3)+.55,w(100,5)-.1),(A(101)-.1,A(25)-.1),(A(26)-.15,w(34,2)-.1),(A(35)-.2,A(36)-.1),(w(38,1)-.05,A(44)-.1),(A(45)-.08,A(53)-.25)]
play(*CUTS[0],fi=.05)
for a,b in CUTS[1:]: play(a,b,fi=.02)
play(w(57,5)-.12,A(62)-.1,fi=.004,ss=0);play(A(63)+.05,w(71,2)-.15,fi=.02);play(A(72)-.1,w(81,2)-.1);play(w(82,1)-.1,A(87)-.2,fi=.004,ss=0);play(w(89,3)-.12,B(93)+.25,fi=.004,ss=0);play(CARD,END,fi=.004,fo=1.2,ss=0)
lp=sosfilt(butter(2,420,'low',fs=S,output='sos'),M,axis=0);t=np.arange(len(M))/S
sp=[(A(9)-.1,A(11)-.15,.55),(A(41)-.1,A(43),.3),(A(76)-.15,A(79)-.1,.8),(A(80)-.1,w(81,2)-.1,.35)]
muf=np.zeros(len(M));
for a,b,q in sp: muf=np.maximum(muf,q*np.interp(t,[a-.15,a+.1,b-.1,b+.1],[0,1,1,0]))
M=M*(1-muf[:,None])+lp*muf[:,None]*1.5
vo=sf.read(VOD+'/vo.wav',dtype='float32')[0];V=np.zeros(len(M),np.float32);n=min(len(vo),len(V));V[:n]=vo[:n]
from soft import soft_voice,soft_fx
V=soft_voice(V,L);fx=soft_fx(fx)
rv=np.zeros((len(V),2),np.float32)
for d,g,c_ in ((.021,.16,0),(.034,.13,1),(.047,.10,0),(.061,.08,1),(.083,.055,0),(.107,.04,1)): k=int(d*S);rv[k:,c_]+=V[:-k]*g
rv=sosfilt(butter(2,[250,4200],'band',fs=S,output='sos'),rv,axis=0)
e=np.abs(V);k=int(.02*S);e=fftconvolve(e,np.ones(k)/k,'same');on=(e>.012).astype(np.float32);k=int(.28*S);on=fftconvolve(on,np.hanning(k)/np.hanning(k).sum()*1.6,'same').clip(0,1)
duck=1-.62*on;dfx=1-.5*on;bed=M*(.50*duck)[:,None]+fx*(.34*dfx)[:,None]
mx=(V[:,None]*1.0+rv*.55+bed)[:N]
sf.write('pre2.wav',mx.astype(np.float32),S,subtype='FLOAT')
def loud(f): return subprocess.run(f"ffmpeg -hide_banner -nostats -i {f} -af ebur128=peak=true:framelog=verbose -f null -",shell=True,capture_output=True,text=True).stderr
LIM='alimiter=limit=0.84:level=false:attack=4:release=80'
subprocess.run(f"ffmpeg -v error -y -i pre2.wav -af '{LIM}' p22.wav",shell=True,check=True);I=float(re.findall(r'I:\s+(-[\d.]+)',loud('p22.wav'))[-1])
subprocess.run(f"ffmpeg -v error -y -i pre2.wav -af 'volume={-14.5-I:.2f}dB,{LIM}' -c:a pcm_s16le mix2.wav",shell=True,check=True);r=loud('mix2.wav');print('was',I,'final',re.findall(r'I:\s+(-[\d.]+)',r)[-1],'peak',re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
b=bed[:N].mean(1);q=[]
for l in L: a,z=int(l['t0']*S),int(l['t1']*S);q.append((round(float(20*np.log10(np.sqrt((V[a:z]**2).mean())/(np.sqrt((b[a:z]**2).mean())+1e-6))),1),l['i']))
print('voice over bed, lowest:',sorted(q)[:10])
