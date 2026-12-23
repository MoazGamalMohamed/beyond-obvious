# case 9 (al-Zahrawi, the oud, the foreman): effects on every move + music scene by scene.   python ep9/sound.py TL.json VOICEDIR   (run inside ep9/)
# Tunes: Cordoba and the surgeon (Ibn Al-Noor, Desert City), the oud's grief (Fairytale Waltz, Bittersweet), the monkey (Monkeys Spinning Monkeys, Run Amok), the thread line-up (Sneaky Snitch, Gaslamp Funworks),
#        the ants (Spy Glass, Scheming Weasel), the building site inside the wound (Pixel Peeker Polka, The Builder), the hidden knife (Hidden Agenda), the book on its way (Merry Go, Heroic Age)
# The voice of this case: a plucked gut string. It snaps, it slides down when the oud cries, it sews (swish + zip), and it dissolves in bubbles.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../ep1')
from mix import *
W=wc
def pluck(t,f=196.,g=.3,p=0,d=1.1,bend=0):       # Karplus-Strong gut string; bend = how far the note slides (semitones)
    n=int(S/f);r=np.random.default_rng(int(f*10)).uniform(-1,1,n);r=np.convolve(r,np.ones(5)/5,'same');m=int(d*S);y=np.zeros(m);y[:n]=r
    for a in range(n,m,n): e=min(n,m-a);q=y[a-n:a];y[a:a+e]=(.5*(q+np.roll(q,1))*.988)[:e]
    if bend: x=np.arange(m)/S;ph=np.cumsum(2**(bend*np.minimum(1,x/(d*.7))/12))/1.;y=np.interp(np.clip(ph,0,m-1),np.arange(m),y)
    y*=np.minimum(1,(d-np.arange(m)/S)/.08);put(y/np.abs(y).max(),t,g,p);put(thump(f,f*.8,.05,40),t,g*.4,p)
def snapstr(t,g=.4,p=0): put(clack(1.9),t,g,p);pluck(t,330,g,p,.8,-14)          # a string breaks
def cry(t,n=3,g=.26): [pluck(t+i*.3,392/1.122**(2*i),g,(-1)**i*.3,.7,-5) for i in range(n)]
def sew(t,n,st=.24,g=.24): [(put(sweep(.1,[2200,5200],.5,[0,1,0]),t+i*st,g,-.6+1.2*i/max(1,n-1)),put(clack(2.3),t+i*st+.08,g*.5)) for i in range(n)]
def snip(t,g=.4,p=0): put(clack(2.2),t,g,p);put(sweep(.1,[4600,2500],.4),t+.02,g*.6,p);put(clack(2.6),t+.07,g*.7,p)
def baa(t,g=.2,f=310): q=tt(.55);put(np.sign(np.sin(2*np.pi*np.cumsum(f+22*np.sin(2*np.pi*9*q))/S))*np.sin(np.pi*q/.55)**.6*.5,t,g*.6);put(chirp(f*1.02,f*.86,.55,2),t,g)
def ooh(t,n=4,g=.22): [put(chirp(330+60*i,620+80*i,.11,3),t+i*.15,g,(-1)**i*.4) for i in range(n)]     # the monkey
def croak(t,g=.3): [put(np.sign(np.sin(2*np.pi*(78+6*j)*tt(.16)))*np.hanning(len(tt(.16))),t+j*.2,g*.45) for j in range(2)];put(chirp(150,100,.35,4),t,g)
def door(t,g=.4): put(chirp(130,210,.7,2),t,g*.45);put(sweep(.7,[300,900],.5),t,g*.5);put(thump(64,40,.5,7),t+.6,g)
def stamp(t,g=.6): put(impact(),t,g*.8);put(thump(96,38,.4,8),t,g);put(clack(.4),t,g*.6)
def bricks(t,n,st=.12,g=.26): [(put(clack(.62+.05*(i%3)),t+i*st,g,-.6+1.2*i/max(1,n-1)),put(thump(130,80,.1,20),t+i*st,g*.7)) for i in range(n)]
def creak(t,g=.22,p=0): put(chirp(210,330,.18,6),t,g*.6,p);put(chirp(320,240,.16,7),t+.12,g*.5,p)
def bite(t,g=.45,p=0): put(clack(1.0),t,g,p);put(clack(1.5),t+.03,g*.8,p);put(boing(.2,420),t+.05,g*.4,p)
def purr(t,f=523.3,g=.2): chime(t,(f,f*1.26,f*1.5,f*2),g*.7)
def gust(t,d,g=.2): windfx(t,d,g)
def water(t,d,g=.16): bubbles(t,d,g*.7);put(sweep(d,[700,1100,800],.9),t,g*.5)
def poof(t,g=.34): put(sweep(.35,[900,2600,700],.8,[1,.5,0]),t,g);put(thump(150,60,.16,14),t,g)
C=lambda i,k:W(i,k)-.05

# ===== scene 1: the oud without strings, the monkey
snapstr(.02,.6);snapstr(.16,.5,.4);snapstr(.28,.45,-.4);put(impact(),.02,.45);cry(W(0,1),3,.24)
put(boing(.35,420),A(1)-.05,.24);cry(W(1,3),4,.26);bubbles(W(1,4),.8,.24)
[pluck(A(2)+.02+i*.2,196*2**(i*5/12),.34,-.5+.25*i) for i in range(5)];c=C(2,3);[put(sweep(.12,[2400,900],.5),c+.05+i*.06,.2,-.4+.2*i) for i in range(5)];put(thump(74,34,.6,6),W(2,4)-.04,.6);pluck(W(2,4),98,.3,0,1.2,-12)
put(sweep(.5,[700,2600],.5),A(3)-.05,.26);stars(A(3)+.1,6,.9,.1);chime(W(3,2),(392,493.9,587.3),.14);croak(C(3,3)+.1,.36);croak(W(3,5),.4)
[croak(A(4)+.25+i*.5,.22) for i in range(2)];spring(A(4),380,.26);purr(W(4,2),659.3,.16)
sting(A(5)-.05,.4);put(clack(.45),W(5,1),.45);c=C(5,3);put(impact(),c,.5);ooh(c+.15,4,.24);put(chirp(500,1400,.35,3),c+.5,.24);gulp(c+.85,.4)
[put(pop(500+60*i),A(6)+.1+i*.16,.24,(-1)**i*.3) for i in range(5)];put(impact(),C(6,2),.4);put(bell(784,.9,5),W(6,3),.22)
put(chirp(700,200,.9,2),A(7),.24);gulp(W(7,2)-.05,.44);bubbles(W(7,2),.9,.22);c=C(7,3);put(pad([73.4,110,146.8],1.8,.3,.6),c,.34);tick(c,5,1.4,.26);put(bell(196,1.6,2.4),W(7,5),.24)
steps(A(8)-.05,3,.3,.34,.7);gust(A(8),1.4,.14);pluck(W(8,2),146.8,.3);pluck(W(8,4),220,.26,.3)
gust(A(9)-.05,2.0,.18);water(A(9),1.8,.18);pluck(A(9)+.1,146.8,.32,-.3);pluck(A(9)+.35,220,.3,.3);pluck(A(9)+.6,293.7,.28)
put(sweep(.4,[600,2200],.5),A(10)-.05,.28);[pluck(W(10,k)-.02,f,.28) for k,f in ((0,196),(2,293.7))];strokes(C(10,3)+.05,9,1.2,.34);put(bell(1046.5,1.0,4),B(10)-.1,.18)
put(chirp(330,880,1.6,1.4),A(11),.2);put(sweep(1.8,[500,2600],.4),A(11)-.05,.26);[pluck(A(11)+.2+i*.32,196*2**([0,3,5,7,10,12][i%6]/12),.22,-.6+.2*i) for i in range(6)];purr(W(11,3),587.3,.18)
bubbles(A(12),1.0,.16);put(pad([82.4,123.5,164.8],B(12)-A(12)+.3,.2,.6),A(12)-.05,.32);put(boing(.4,240),B(12)-.05,.24)
[put(clack(.7+.06*i),W(13,i)-.03,.45) for i in range(3)];put(impact(),W(13,3)-.05,.45);big(B(13)+.42,.7);[pluck(B(13)+.55+i*.12,196*2**([0,4,7,12][i]/12),.3,-.4+.27*i) for i in range(4)]
# ===== scene 2: Cordoba, the workshop, the two cases
gust(A(14)-.05,1.6,.16);water(A(14),1.6,.2);c=C(14,2);[paper(c+.1+i*.2,.22,-.5+.33*i) for i in range(4)];[put(chirp(2300+300*(i%3),3200,.08,3),c+.4+i*.2,.11,(-1)**i*.6) for i in range(5)]
door(A(15)-.05,.5);chime(W(15,1),(293.7,440,587.3,880),.16);put(sweep(.8,[500,2400],.5),W(15,1),.2)
put(boing(.35,300),A(16)-.05,.26);c=C(16,3);[(put(clack(.95),c+.1+i*.36,.5),put(bell(1244.5+90*i,.5,8),c+.1+i*.36,.2)) for i in range(4)];put(sweep(.8,[600,1400,700],.7),c,.18)
[put(sweep(.2,[5200,2600],.4),W(17,k)-.05,.36,-.5+.5*k) for k in range(3)];[put(clack(1.7+.2*k),W(17,k),.36,-.5+.5*k) for k in range(3)];c=C(17,3);[put(clack(1.6+.25*(i%4)),c+.05+i*.055,.22,math.sin(i*1.3)*.8) for i in range(26)];big(W(17,5),.55)
steps(A(18)+.1,6,.13,.32,1.0);put(sweep(.4,[700,2400],.6),A(18)+.35,.3);door(B(18)-.35,.34)
cry(A(19),2,.22);steps(A(19)+.1,3,.3,.26,.9);c=C(19,4);put(pad([110,164.8,220],1.6,.2,.6),c,.26);put(boing(.35,330),B(19)-.05,.2)
sew(A(20)+.05,5,.22,.24);c=C(20,4);steps(c+.05,6,.2,.26,1.1);put(chirp(500,900,.8,2),c,.14);poof(B(20)-.05,.26)
[put(clack(1.0),A(21)+.05+i*.14,.26) for i in range(5)];c=C(21,2);put(chirp(165,112,.6,3),c+.2,.2);put(sweep(.4,[1800,900],.4),c+.75,.14)
cry(A(22)+.05,5,.28);put(pad([98,146.8,196],B(22)-A(22)+.2,.3,.6),A(22),.24)
[paper(A(23)+.05+i*.2,.3,-.6+1.2*i) for i in range(2)];put(impact(),C(23,1),.45);chime(C(23,1)+.05,(392,523.3,659.3,784),.18);pluck(W(23,2),293.7,.3)
# ===== scene 3: the thread that cannot come out
sew(A(24)+.1,6,.2,.26);c=C(24,4);sew(c,3,.18,.22);purr(W(24,5),523.3,.14);put(chirp(330,1200,.6,2),W(24,7)-.05,.26);pluck(B(24)-.1,392,.24)
put(boing(.35,360),A(25),.24);put(clack(1.3),W(25,1),.24);c=C(25,3);put(sweep(.25,[800,2600],.6),c,.28);put(boing(.4,520),c+.1,.24)
put(pad([73.4,110,146.8],B(26)-A(26)+.3,.3,.6),A(26)-.05,.34);put(sweep(.5,[600,1900],.5),W(26,4)-.3,.26);put(thump(64,34,.8,5),W(26,6)-.05,.45);heart(W(26,6)+.1,1,.4)
sew(A(27)+.02,4,.2,.24);put(chirp(500,900,.5,3),W(27,2),.24);c=C(27,4);sting(c,.4);pluck(W(27,5),110,.34,0,1.4);put(boing(.4,190),B(27)-.05,.2)
door(A(28)+.1,.38);put(pop(620),W(28,1),.24);c=C(28,4);creak(c+.05,.36);put(thump(90,50,.2,12),c+.4,.34);[put(clack(1.1+.1*i),c+.45+i*.1,.22,-.3+.2*i) for i in range(4)]
[(put(chirp(420,900,.25,3),A(29)+i*.9,.28,-.4),put(clack(.8),A(29)+.45+i*.9,.34,.4)) for i in range(max(2,int((B(29)-A(29))/.9)))];put(boing(.4,210),B(29)-.05,.24)
[(pluck(A(30)+.1+i*.42,146.8,.24,(-1)**i*.4,.5,3),put(clack(1.9),A(30)+.12+i*.42,.18)) for i in range(5)];[paper(W(30,4)+i*.14,.2,-.5+.25*i) for i in range(5)];put(chirp(300,220,.5,4),B(30)-.3,.18)
put(pop(500),W(31,1),.26);put(pop(380),W(31,3),.26);c=C(31,5);[put(clack(.8),c+.02+i*.13,.4,(-1)**i*.3) for i in range(3)];put(bell(784,.8,5),c+.4,.2);put(boing(.35,440),B(31)-.05,.2)
put(clack(.45),A(32)-.03,.5);put(impact(),A(32)-.05,.4);sew(W(32,1),2,.24,.2);c=C(32,2);bubbles(c,1.0,.26);stars(c+.1,7,1.0,.12);poof(W(32,3),.34);chime(W(32,3),(587.3,740,880,1174.7),.18)
# ===== scene 4: the line-up of threads
[put(clack(.4),A(33)+.02+i*.22,.42,-.6+.4*i) for i in range(4)];put(sweep(.4,[400,1500],.5),A(33),.24);c=C(33,2);put(impact(),c,.5);put(sweep(.5,[1200,3800],.4),W(33,4)-.05,.3);chime(W(33,4),(880,1108.7,1318.5),.14)
put(sweep(.7,[1500,4200,2000],.4),A(34),.26);put(clack(1.0),W(34,1),.34);stars(W(34,2),4,.6,.1,1760);c=C(34,3);put(thump(80,40,.4,8),W(34,4)-.03,.5);creak(W(34,4),.3)
[put(chirp(500,1300,.16,3),A(35)+.1+i*.33,.24,(-1)**i*.6) for i in range(5)];splat(W(35,2)-.03,.4);bubbles(W(35,2),.7,.2)
put(clack(.6),W(36,2)-.03,.45);put(impact(),W(36,3)-.05,.4);c=C(36,4);water(c,1.6,.24);[put(pop(300),c+.4+i*.35,.2) for i in range(3)];put(boing(.35,200),B(36)-.05,.24)
chime(A(37),(659.3,880,1108.7,1318.5),.18);stars(A(37)+.1,6,.9,.12,1760);c=C(37,3);[put(clack(1.5+.1*(i%2)),c+.05+i*.1,.26,-.2+.1*i) for i in range(6)];sew(W(37,5)-.05,3,.18,.26);put(bell(1568,1.0,4),B(37)-.1,.22)
put(boing(.35,420),A(38),.22);c=C(38,3);[put(bell(1760*1.12**i,.6,6),c+.05+i*.14,.18,-.4+.2*i) for i in range(5)];put(sweep(.4,[900,5200],.5),W(38,3),.26)
put(sweep(.4,[1400,500],.6),A(39),.22);[pluck(W(39,2)+i*.16,233*2**([0,2,3,2][i]/12),.26,.4) for i in range(4)];put(chirp(240,200,.7,2),W(39,4),.2)
[put(pop(440+80*i),A(40)+.05+i*.2,.26,-.6+.4*i) for i in range(4)];c=C(40,4);[(creak(c+.05+i*.18,.24,-.6+.4*i),put(thump(90,48,.2,12),c+.2+i*.18,.28,-.6+.4*i)) for i in range(4)];put(boing(.4,180),B(40)-.05,.22)
[put(sweep(.25,[500,1900],.5),A(41)+i*.12,.22,(-1)**i*.7) for i in range(4)];spring(W(41,2)-.05,500,.3);put(chirp(900,1500,.2,3),B(41)-.1,.2)
# ===== scene 5: the big ants
put(pad([82.4,123.5,164.8],C(42,3)-A(42)+.2,.3,.6),A(42)-.05,.3);pluck(A(42),146.8,.26);c=C(42,3);sting(c,.45);[put(clack(.75+.1*(i%2)),c+.1+i*.11,.24,-.6+.1*i) for i in range(12)];put(thump(56,30,1.0,4),W(42,5)-.05,.5)
put(boing(.35,520),A(43)-.05,.3);c=C(43,1);[put(clack(1.5+.15*(i%3)),c+i*.09,.2,-.7+.1*i) for i in range(13)];put(clack(.45),W(43,3),.36)
put(sweep(.7,[500,1500],.5),A(44),.28);put(clack(.7),C(44,2)-.1,.3);c=C(44,2);bite(W(44,2)+.1,.6);put(impact(),W(44,2)+.1,.45);put(boing(.35,260),B(44)-.05,.18)
snip(W(45,1),.5);put(chirp(700,240,.4,4),W(45,2),.22);c=C(45,3);put(clack(.5),W(45,3),.5);put(bell(784,1.0,4),W(45,5),.24);put(clack(1.0),W(45,5),.4)
[put(clack(1.4),A(46)+.1+i*.16,.18) for i in range(5)];put(chirp(500,260,.6,3),W(46,1),.22);put(boing(.4,230),B(46)-.05,.26);steps(B(46)-.5,4,.14,.2,1.3)
[(bite(W(47,k)+.05,.5,-.5+.5*j),put(bell(523.3*1.19**j,.7,5),W(47,k)+.06,.2,-.5+.5*j)) for j,k in enumerate((0,2,4))];c=C(47,5);[put(pop(520+90*i),c+.05+i*.12,.28,-.5+.25*i) for i in range(5)]
[(put(clack(.8),A(48)+.2+i*(B(48)-A(48)-.3)/6,.46,-.6+.2*i),put(clack(1.6),A(48)+.26+i*(B(48)-A(48)-.3)/6,.3,-.6+.2*i)) for i in range(6)]
[bite(A(49)+.1+i*.39,.34,.4) for i in range(4)];spring(B(49)-.2,460,.26)
chime(A(50),(523.3,659.3,784,1046.5),.2);put(clack(1.7),W(50,1),.3);c=C(50,2);put(thump(74,38,.6,6),W(50,4)-.05,.5);pluck(W(50,4),146.8,.34)
[put(pop(520+30*(i%2)),A(51)+.05+i*.39,.22,.2) for i in range(5)];pluck(B(51)-.2,247,.26,0,.8,-4)
pluck(W(52,1),196,.26);poof(W(52,2),.34);c=C(52,3);[paper(c+.05+i*.2,.28,-.5+i) for i in range(2)];big(W(52,5)-.05,.5)
# ===== scene 6: the trial of the monkey, the gut string
steps(A(53),3,.2,.3,.7);ooh(W(53,2)-.05,4,.24);c=C(53,3);[put(clack(2.0),c+.05+i*.09,.26) for i in range(9)];put(thump(90,44,.4,8),W(53,4),.45);door(W(53,4),.3)
put(chirp(180,420,.7,2),A(54)+.05,.22);[(put(clack(1.5+.2*(i%3)),W(54,3)-.1+i*.09,.34,.4),put(bell(1480+130*i,.3,9),W(54,3)-.1+i*.09,.1)) for i in range(6)];c=C(54,4);baa(W(54,7)-.05,.3);put(boing(.35,280),c+.1,.22)
baa(A(55)+.1,.22);[put(thump(120,60,.12,18),A(55)+i*.35,.34) for i in range(6)];baa(B(55)-.2,.26,370)
tick(A(56),6,1.3,.3);put(chirp(300,760,.7,2),A(56),.14);c=C(56,2);tick(c,6,1.2,.3);put(chirp(330,860,.7,2),c,.14);put(sweep(.5,[1400,500],.4),B(56)-.2,.2)
put(boing(.4,240),A(57),.24);[put(chirp(210,240,.3,4),A(57)+i*.4,.14,(-1)**i*.7) for i in range(4)];put(sweep(.35,[700,2200],.6),W(57,2),.24)
put(chirp(500,1100,.3,3),W(58,0),.24);splat(W(58,2)-.03,.36,-.4);put(clack(1.6),W(58,4),.4,.4);put(bell(1318.5,.6,7),W(58,4),.2);c=C(58,5);put(pad([82.4,123.5,164.8],2.0,.2,.6),c,.34);put(sweep(.5,[600,1600],.5),W(58,5),.22);put(thump(64,30,.8,5),W(58,7)-.05,.55)
bubbles(A(59),1.8,.34);pluck(W(59,1),196,.26,0,1.0,-8);put(chirp(420,160,.7,2),W(59,1),.18);c=C(59,3);gulp(c+.05,.44);bubbles(c,1.4,.34)
c=A(60);put(bell(1568,1.2,3),c+.1,.26);[put(bell(1568*(1+.06*(i%2)),.3,9),c+.3+i*.2,.12,-.7+.17*i) for i in range(9)];put(sweep(max(1,B(60)-A(60)),[500,1300,600],.4),c,.24);put(bell(2093,1.3,3),B(60)-.1,.26)
[put(pop(520+50*(i%5)),A(61)+.05+i*.1,.2,-.7+.1*i) for i in range(14)];put(sweep(.4,[500,1700],.5),W(61,5)-.05,.22);c=C(61,6);[(snip(c+.1+i*.16,.34,-.5+.33*i)) for i in range(4)];[put(pop(700-25*i),c+.7+i*.06,.18,math.sin(i*2)*.7) for i in range(10)]
[put(clack(2.0),A(62)+.05+i*.15,.26,(-1)**i*.3) for i in range(4)];put(bell(1046.5,1.0,4),W(62,1),.2);put(boing(.35,340),B(62)-.05,.26);pluck(W(62,3),147,.24,0,.8,-6)
put(sweep(.4,[600,2600],.5),A(63)-.05,.3);chime(A(63),(392,523.3,659.3),.16);stars(A(63)+.1,5,.6,.1);c=C(63,2);put(impact(),c,.5);put(thump(120,60,.3,10),W(63,3)-.03,.5);splat(W(63,3),.3)
crowd(A(64),2.0,.24);[put(pop(360+90*i),W(64,1)-.05+i*.3,.28,-.6+.4*i) for i in range(4)];c=C(64,5);put(sweep(.35,[4000,1500],.6),W(64,7)-.35,.3);put(pop(260),W(64,7),.5);put(chirp(900,200,.6,3),W(64,7),.22)
put(riser(.8),A(65)-.05,.24);[paper(A(65)+.25+i*.09,.2) for i in range(3)];put(thump(74,40,.5,7),W(65,3)-.05,.5);big(W(65,4)-.02,.55);pluck(W(65,4),146.8,.3)
put(chirp(300,220,.5,4),A(66)+.25,.2);ooh(W(66,1),3,.2);purr(W(66,1),523.3,.14);put(boing(.35,380),B(66)-.05,.18)
# ===== scene 7: the needle
strokes(A(67)-.02,7,1.0,.34);put(bell(587.3,1.0,4),W(67,2),.2);c=C(67,3);sew(c+.05,7,.24,.28);baa(W(67,5),.14)
baa(A(68)+.02,.3);put(pop(560),A(68)+.1,.3);chime(W(68,2),(523.3,659.3,784),.16);put(boing(.35,300),B(68)-.05,.22)
put(chirp(420,260,.6,3),A(69)+.1,.22);c=C(69,2);[(put(sweep(.16,[900,2400],.5),c+.1+i*.4,.22),put(boing(.2,340-30*i),c+.24+i*.4,.22)) for i in range(4)]
creak(A(70),.26);put(clack(1.6),W(70,1),.28);c=C(70,3);[(put(sweep(.18,[900,2600],.5),c+.1+i*.42,.24),put(pop(300),c+.3+i*.42,.24)) for i in range(3)]
put(chirp(300,520,.3,4),A(71)+.1,.24);put(clack(1.2),W(71,2),.36);pluck(W(71,2),220,.26);c=C(71,3);put(sweep(.4,[900,4200],.5),W(71,5)-.2,.34);put(bell(1046.5,1.2,3),W(71,5),.3)
put(riser(.8),A(72)-.05,.22);zipup(W(72,1),.5,.3);put(impact(),W(72,2)-.02,.4);c=C(72,3);put(chirp(330,990,.7,2),c+.05,.26);chime(W(72,4),(523.3,659.3,784,1046.5),.18)
spring(A(73),380,.24);c=C(73,2);put(chirp(240,520,.5,3),c+.05,.26);put(clack(.4),c+.5,.5);put(impact(),c+.5,.4);put(thump(70,40,.3,9),B(73)-.05,.4)
# ===== scene 8: the building site inside the wound
warp(C(74,3)-.35,1.2,.44);put(chirp(1400,300,1.0,2),C(74,3),.26);put(impact(),B(74)-.1,.45);bubbles(B(74)-.1,.8,.22)
put(chirp(700,300,.5,3),A(75)+.1,.2);c=C(75,3);put(chirp(200,700,.8,2),c+.05,.26);[put(thump(58,28,.6,6),c+.5+i*.5,.6) for i in range(3)]
c=A(76)-.05;put(impact(),c,.6);[put(q_,c+.05+i*.24,.24) for i,q_ in enumerate([chirp(2300,2360,.18,2)]*2)];c=C(76,1);bricks(c+.05,8,.16,.28);[put(clack(.95),c+.2+i*.4,.34,.5) for i in range(4)]
put(boing(.35,360),A(77),.22);steps(A(77),3,.18,.26,1.0);c=C(77,2);bricks(c,8,.15,.22);put(clack(1.4),B(77)-.05,.3)
put(clack(.6),W(78,1)-.02,.45);put(bell(659.3,.9,5),W(78,2),.24);c=C(78,3);bricks(c+.05,10,.13,.28);servo(c+.1,1.4,.16);[put(clack(.95),c+.15+i*.33,.32,-.4) for i in range(5)]
bricks(A(79)+.05,7,.17,.32);c=C(79,3);[snip(c+.1+i*.3,.4,-.4+.27*i) for i in range(4)]
put(impact(),A(80)-.05,.3);put(boing(.35,520),A(80),.26);c=C(80,1);put(chirp(200,320,1.0,1.5),c+.1,.24);creak(c+.3,.36);creak(c+.8,.36)
put(chirp(2300,2360,.2,2),A(81),.22);c=C(81,3);snip(W(81,3)+.05,.42,-.3);put(clack(1.0),W(81,4)+.1,.26);snip(W(81,6)+.05,.42,.3)
put(clack(.5),A(82)-.03,.4);put(riser(.6),A(82)-.1,.22);put(impact(),W(82,1)-.05,.45);c=C(82,2);put(chirp(262,784,1.3,1.6),c+.1,.24);put(chirp(784,262,1.3,1.6),c+.5,.18);tick(c,8,1.8,.26)
[(put(clack(.8),A(83)+.1+i*.3,.22),creak(A(83)+.15+i*.3,.14)) for i in range(4)];chime(W(83,5)-.02,(523.3,659.3,784,1046.5),.2);stars(W(83,5),6,.7,.1);pluck(W(83,3),196,.28)
bricks(A(84)+.02,9,.16,.3);put(chirp(262,523,1.2,1.5),A(84)+.1,.18);c=C(84,3);put(thump(84,44,.4,8),W(84,4),.5);put(clack(.5),W(84,4),.4);purr(W(84,6),587.3,.2)
put(sweep(.35,[500,2400],.6),A(85),.34);[snip(A(85)+.3+i*.36,.36,(-1)**i*.4) for i in range(4)];put(chirp(500,1300,.4,3),W(85,2),.2)
c=A(86)-.05;put(impact(),c,.65);put(chirp(2300,2360,.3,2),c,.3);c=C(86,1);[snapstr(W(86,4)-.1+i*.18,.42,-.4+.4*i) for i in range(3)];put(chirp(300,120,.9,2),W(86,4),.24);put(thump(56,28,1.0,4),W(86,5)-.05,.6)
put(bell(784,1.0,4),A(87)+.05,.2);tick(W(87,2)-.05,5,1.2,.26);purr(W(87,4),523.3,.2);put(clack(.7),W(87,4),.3)
[paper(A(88)+.05+i*.16,.24,-.6+.2*i) for i in range(6)];bubbles(W(88,3),1.2,.26);put(chirp(700,1500,.8,2),W(88,3),.14);stars(W(88,6)-.05,6,.8,.12)
poof(A(89)-.05,.4);put(chirp(800,300,.5,3),W(89,1),.2);cry(W(89,3),2,.18);put(sweep(.4,[1200,2600],.4),W(89,3),.16)
put(chirp(2300,2360,.22,2),A(90),.24);[put(clack(.8+.1*(i%2)),A(90)+.3+i*.06,.2,-.5+.1*i) for i in range(9)];c=C(90,2);steps(c+.02,10,.15,.32,.8);[put(clack(1.4),c+.08+i*.3,.18,(-1)**i*.5) for i in range(5)]
bricks(A(91)+.2,8,.15,.3);[put(clack(.5),A(91)+.05+i*.2,.24,.5) for i in range(4)];c=C(91,2);bricks(c+.02,10,.12,.3);put(chirp(260,1100,.7,2),W(91,5)-.1,.28);[put(clack(.7+.05*i),W(91,5)+.05+i*.1,.24,-.5+.2*i) for i in range(6)];chime(B(91)-.05,(523.3,659.3,784,1046.5),.16)
steps(A(92)+.1,6,.2,.26,1.1);put(bell(1046.5,.9,5),W(92,3)-.05,.2);[put(pop(560+60*i),W(92,4)-.02+i*.12,.26) for i in range(3)];put(boing(.35,420),B(92)-.05,.2)
cry(A(93)+.02,4,.28);bubbles(W(93,1),1.1,.26);put(pad([87.3,130.8,174.6],B(93)-A(93)+.3,.3,.6),A(93),.28)
gulp(W(94,1),.4);ooh(W(94,2),3,.2);c=C(94,4);bubbles(c,1.3,.3);[snip(c+.2+i*.26,.26,-.3+.3*i) for i in range(3)]
[put(sweep(.4,[700,1800],.5),A(95)+i*.3,.24,-.5+i) for i in range(2)];put(bell(659.3,1.0,4),W(95,1),.22);put(bell(659.3,1.0,4),W(95,4),.22);c=C(95,5);big(c,.6);bubbles(c+.1,1.3,.24)
[pluck(A(96)+.05+i*.36,220/1.1225**(i),.3,(-1)**i*.3,.9,-3) for i in range(5)];put(sweep(.4,[1800,500],.5),A(96),.2)
put(boing(.35,460),A(97),.26);c=C(97,2);put(clack(.5),c,.5);put(chirp(900,1500,.3,3),c+.05,.24);put(sweep(.4,[2600,600],.6),c+.1,.26)
# ===== scene 9: thirty books, the hidden knife
put(clack(1.5),A(98)-.02,.4);put(pad([73.4,110,146.8,220],B(98)-A(98)+.4,.3,.8),A(98)-.05,.36);steps(A(98)+.4,3,.35,.28,.6);pluck(W(98,4),146.8,.34)
d=(B(99)-W(99,1)-.1)/30;[put(clack(1.0+.04*(i%10)),W(99,1)+i*d,.26,-.7+.14*(i%10)) for i in range(30)];put(bell(1046.5,1.2,3),B(99)-.05,.3);put(impact(),B(99)-.08,.35)
put(sweep(.4,[500,1900],.5),W(100,1)-.1,.3);put(thump(74,38,.6,6),W(100,2)-.05,.5);snip(W(100,2),.34);chime(W(100,3),(293.7,440,587.3),.18)
strokes(A(101)-.02,9,1.2,.34);c=C(101,3);[(put(clack(.95),c+.1+i*.3,.45),put(bell(1318.5+110*i,.6,7),c+.1+i*.3,.2)) for i in range(4)]
put(pop(620),W(102,1)-.04,.3);put(bell(1318.5,.7,6),W(102,1),.24);put(sweep(.35,[4500,1600,4200],.4),W(102,3)-.05,.42);put(impact(),W(102,3)-.05,.4);steps(W(102,4),10,.09,.3,1.1);put(sweep(.5,[900,2800],.6),W(102,4)+.1,.28)
strokes(A(103)-.02,6,.8,.26);put(bell(523.3,.8,5),W(103,1),.16);c=C(103,3);purr(c+.05,440,.2);pluck(W(103,4),220,.3);steps(W(103,4),5,.13,.18,1.2)
put(bell(587.3,1.0,4),A(104),.2);c=C(104,2);put(sweep(.35,[4500,2200],.4),W(104,4),.26);put(impact(),W(104,6)-.08,.5);put(clack(.4),W(104,6)-.05,.5)
[put(bell(392*2**([0,4,7,12][i]/12),.5,6),A(105)+.05+i*.14,.16) for i in range(4)];put(sweep(.4,[700,2400],.6),W(105,2),.24);c=C(105,5);put(thump(120,50,.3,9),W(105,5)+.1,.55);put(bell(988,.6,5),W(105,5)+.12,.22);put(chirp(500,260,.4,4),W(105,6),.24)
put(pad([69.3,98,138.6],C(106,3)-A(106)+.3,.2,.6),A(106)-.05,.38);heart(A(106)+.1,2,.5);put(sweep(.4,[5200,2400],.4),W(106,3)-.35,.26);c=C(106,3);put(sweep(.2,[4200,1800],.5),c+.1,.3);put(clack(1.2),W(106,4),.4);purr(W(106,4),587.3,.16)
[put(sweep(.2,[700,1800],.5),A(107)+.05+i*.24,.24,(-1)**i*.6) for i in range(5)];c=C(107,2);put(boing(.35,460),c,.28)
put(clack(1.8),W(108,1)-.04,.3);put(sweep(.35,[4600,1700],.4),W(108,2)-.1,.32);put(clack(.7),W(108,2)+.25,.46);c=C(108,3);put(clack(.5),W(108,3)+.25,.45);chime(W(108,5)-.03,(523.3,784,1046.5),.16)
put(pad([98,146.8,196],B(109)-A(109)+.4,.3,.8),A(109)-.05,.32);tick(A(109),4,1.0,.18);c=C(109,3);heart(W(109,5)-.05,2,.4,.5);chime(W(109,6),(392,493.9,587.3,784),.16)
purr(A(110)+.05,659.3,.24);[put(pop(700+80*i),A(110)+.1+i*.13,.2,(-1)**i*.5) for i in range(4)];c=C(110,2);put(boing(.4,220),W(110,4),.3);put(sweep(.35,[4200,1700],.4),W(110,5),.32);put(impact(),W(110,5),.3)
# ===== scene 10: the book travels
paper(A(111)-.02,.34);flap(A(111)+.1,6,.32);c=C(111,3);hoofs=lambda t,n,st=.13,g=.26:[put(clack(.62 if k%2 else .5),t+k*st,g,-.6+.1*k) for k in range(n)];hoofs(c+.02,12);put(chirp(420,760,.8,2),c+.1,.16);put(clack(.5),B(111)-.05,.4)
strokes(A(112)+.05,14,2.1,.32);put(bell(1046.5,.8,5),W(112,2),.2);[paper(W(112,3)+.1+i*.3,.24,.4) for i in range(2)]
steps(A(113)+.05,12,.14,.24,.8);put(sweep(.6,[500,1500],.5),W(113,3)-.05,.24);put(bell(880,.9,5),W(113,3),.24);put(sweep(.6,[600,1700],.5),W(113,5)-.1,.24);put(bell(1046.5,.9,5),W(113,5),.24)
d=(B(114)-A(114))/5;[(put(clack(2.0),A(114)+.1+i*d,.26,-.6+.3*i),put(sweep(.35,[700,1800,500],.7),A(114)+.1+i*d,.22,-.6+.3*i),put(bell(440*2**(i*2/12),.9,5),A(114)+.12+i*d,.2,-.6+.3*i)) for i in range(5)];put(thump(64,34,.6,6),B(114)-.05,.4)
[put(clack(1.9),W(115,3)+.02+i*.055,.22,math.sin(i*.9)*.7) for i in range(int(max(10,(B(115)-W(115,3))/.055)))];put(sweep(.35,[600,1900],.5),A(115),.2);put(impact(),B(115)-.08,.45)
[(put(thump(110+8*i,60,.12,16),A(116)+.05+i*.12,.32,(-1)**i*.4),put(pop(330+30*i),A(116)+.05+i*.12,.2)) for i in range(10)];put(boing(.4,250),B(116)-.05,.3)
put(pad([110,164.8,220],B(117)-A(117)+.4,.3,.8),A(117)-.05,.3);pluck(A(117),220,.32);paper(A(117)+.2,.24);c=C(117,2);big(c,.5);[paper(c+.1+i*.12,.22,math.sin(i*2)*.7) for i in range(7)]
# ===== scene 11: the thread's own journey
put(chirp(330,700,1.6,1.6),A(118)+.2,.2);put(sweep(1.8,[500,2200],.4),A(118),.22);[pluck(A(118)+.15+i*.28,196*2**([0,3,5,7,10,12,15][i%7]/12),.24,-.6+.2*i) for i in range(7)]
crowd(A(119),1.6,.2);[put(chirp(180+30*(i%3),230,.14,4),A(119)+.1+i*.17,.22,(-1)**i*.5) for i in range(9)];[put(pop(260+40*(i%4)),W(119,4)-.1+i*.11,.24,math.sin(i*2)*.6) for i in range(6)];splat(B(119)-.1,.3)
put(sweep(.4,[500,1900],.5),A(120)-.02,.3);put(bell(784,1.0,4),W(120,1),.24);c=C(120,2);hissfx(c+.05,1.2,.34);[put(pop(900-60*i),c+.2+i*.12,.22,math.sin(i*2)*.6) for i in range(8)];chime(W(120,4),(784,987.8,1174.7,1568),.18)
put(boing(.35,440),A(121),.24);[put(sweep(.3,[600,1100],.6),A(121)+.2+i*.4,.16,(-1)**i*.5) for i in range(4)];splat(W(121,3),.28);put(boing(.35,240),B(121)-.05,.22)
bubbles(A(122),1.4,.28);servo(A(122)+.1,1.2,.14);[put(bell(1318.5*1.12**i,.5,7),W(122,3)+i*.1,.15) for i in range(4)];c=C(122,4);water(c,1.6,.3);[put(pop(760-40*i),c+.3+i*.13,.22,math.sin(i*2)*.6) for i in range(8)]
[put(clack(.9+.05*i),W(123,3)-.05+i*.14,.32) for i in range(5)];servo(W(123,3),.8,.2);c=C(123,4);poof(W(123,5)-.02,.3);bubbles(c+.1,.9,.24);stars(W(123,6)-.05,6,.8,.12)
heart(A(124)+.05,3,.6,.5);c=W(124,2)-.05;put(chirp(260,700,.6,2),c,.26);put(clack(1.0),c+.55,.3);put(sweep(.7,[500,1700],.7),W(124,3),.24);c=C(124,4);bubbles(c+.05,1.1,.28);heart(c+.1,2,.5,.45);purr(W(124,5),587.3,.16)
[paper(A(125)+.05+i*.2,.28,(-1)**i*.4) for i in range(3)];bubbles(W(125,1),1.0,.24);put(boing(.4,300),B(125)-.05,.26)
put(pad([98,146.8,196,293.7],B(126)-A(126)+.4,.3,.8),A(126)-.05,.34);pluck(A(126)+.02,146.8,.36,-.3);pluck(W(126,2),220,.32);pluck(W(126,4),293.7,.34,.3);stars(W(126,4),7,.9,.12)
# ===== scene 12: closed; macaroni; the question; the next case
stamp(W(127,1)-.02,.8);big(W(127,1)+.05,.5);c=C(127,2);crowd(c,1.4,.24);put(bell(1046.5,1.2,3),W(127,4),.2);stars(W(127,4),6,.9,.12);put(boing(.35,260),B(127)-.05,.18)
pluck(A(128),146.8,.28);[put(clack(.75),A(128)+.3+i*.5,.28) for i in range(2)];c=C(128,2);put(sweep(.6,[600,2600],.6),c+.3,.34);put(chirp(500,1300,.6,2),c+.3,.18);purr(W(128,6),523.3,.2);[put(pop(600+70*i),W(128,5)+i*.12,.18,(-1)**i*.5) for i in range(4)]
cry(A(129)+.1,4,.28);put(boing(.35,220),B(129)-.05,.2)
purr(A(130),587.3,.16);[pluck(W(130,2)+i*.12,196*2**(i*3/12),.2,-.4+.2*i,.4,-3) for i in range(5)];c=C(130,3);[put(boing(.2,300+50*i),c+.1+i*.14,.2,-.4+.2*i) for i in range(5)];splat(W(130,4)+.1,.28)
[splat(A(131)+.1+i*.28,.3,(-1)**i*.4) for i in range(4)];put(boing(.4,160),W(131,2)-.05,.26);c=C(131,3);put(bell(880,1.0,4),c+.1,.26);put(clack(2.0),c+.3,.3);put(boing(.35,360),B(131)-.05,.22)
c=A(132)-.05;put(impact(),c,.5);ooh(c+.1,5,.3);put(sweep(.6,[500,2200],.6),c,.36);c=C(132,3);[snapstr(c+.05+i*.1,.24,.4) for i in range(2)];steps(c,8,.1,.32,.9);put(sweep(.5,[900,3200],.6),c+.1,.3)
[put(chirp(500+80*(i%2),1100,.16,3),A(133)+.1+i*.24,.26,(-1)**i*.3) for i in range(5)];gulp(B(133)-.2,.4);put(boing(.35,400),B(133),.2)
put(riser(.8),A(134)-.05,.24);put(sweep(.4,[500,2300],.6),A(134),.28);chime(W(134,2),(523.3,659.3,784,1046.5),.2);put(clack(1.2),W(134,3),.3)
d=(B(135)-A(135))/6;[(put(pop(420+70*i),A(135)+.1+i*d,.28,-.6+.24*i),poof(A(135)+.1+(i+.62)*d,.24)) for i in range(6)];put(bell(1174.7,1.2,3),B(135)-.05,.22)
[put(clack(1.7+.1*(i%3)),A(136)+.05+i*.1,.26,-.2+.04*i) for i in range(11)];put(boing(.35,420),W(136,1),.2);c=C(136,3);put(pop(560),W(136,4)-.05,.3);gulp(W(136,4)+.1,.4);poof(B(136)+.02,.3)
ring(A(137)+.05,2,.2);put(chirp(420,300,.4,4),W(137,2),.16);steps(W(137,3),6,.17,.24,1.0);door(B(137)-.35,.3)
[put(pop(520+70*i),A(138)+.1+i*.11,.28,-.4+.13*i) for i in range(7)];chime(W(138,2),(523.3,659.3,784),.16)
put(pad([73.4,103.8,146.8],B(139)-A(139)+.4,.3,.8),A(139)-.05,.4);put(sweep(.9,[1200,300],.6),A(139)+.1,.26);c=C(139,3);put(thump(50,26,1.8,2.4),W(139,5)-.08,.6);put(chirp(140,70,1.2,1.4),W(139,5),.3);sting(W(139,5)-.05,.36)
put(boing(.35,460),A(140),.26);c=C(140,2);creak(c+.05,.36);creak(c+.4,.36);splat(c+.3,.24);put(boing(.4,200),B(140)-.05,.24)
water(A(141),1.6,.3);[(put(chirp(260+40*i,340,.3,3),W(141,2)-.05+.35*i,.22,-.7+1.4*i)) for i in range(2)];c=C(141,4);put(sweep(1.6,[400,1200,500],.8),c,.34);put(pad([65.4,98,130.8],1.8,.3,.6),c,.36);bubbles(c+.1,1.2,.2)
put(clack(.6),A(142)-.02,.36);put(sweep(.8,[600,2300],.4),A(142)+.05,.22);chime(W(142,0),(523.3,659.3,784),.15);put(bell(1046.5,1.0,4),W(142,2),.2)
[put(clack(.7+.06*i),W(143,i)-.03,.45) for i in range(3)];put(sweep(.6,[600,2600],.6),W(143,3)-.3,.34);put(impact(),W(143,3)-.05,.45);gust(W(143,3),1.4,.18)
[pluck(A(144)+.05+i*.24,196*2**([0,4,7,4,2,-1,0][i%7]/12),.3,(-1)**i*.3,.7,-2) for i in range(max(5,int((B(144)-A(144))/.26)))]
[put(clack(.8),A(145)+.05+i*.22,.3,(-1)**i*.4) for i in range(5)];put(chirp(900,400,.5,3),W(145,1),.22);cry(B(145)+.15,4,.28);button(END-.55,220.0,.26)

# ===== music
cue('Fairytale_Waltz',0,A(1)-.05,ss=0,g=1,fi=.02,fo=.05);cue('Quirky_Dog',G(1),A(2)-.06,ss=0,g=0,fo=.05);cue('Sneaky_Snitch',G(2),A(3)-.06,ss=0,g=1,fo=.05);cue('Heroic_Age',G(3),W(3,3)-.08,ss=48,g=0,fo=.02);cue('Quirky_Dog',W(3,3)-.05,A(5)-.08,ss=16,g=0,fi=.01,fo=.06)
cue('Hidden_Agenda',G(5),W(5,3)-.06,ss=0,g=2,fo=.04);cue('Monkeys_Spinning_Monkeys',W(5,3)-.05,A(7)-.06,ss=0,g=0,fi=.004,fo=.05);cue('Investigations',G(7),A(9)-.1,ss=0,g=2,fo=.15);cue('Desert_City',G(9),A(12)-.08,ss=0,g=2,fo=.1);cue('Investigations',G(12),A(14)-.12,hit=B(13)+.42,ss=0,g=2,fo=.35)
cue('Ibn_Al-Noor',G(14),A(16)-.06,ss=8,g=3,fo=.05);cue('Comic_Hero',G(16),A(17)-.06,ss=0,g=-1,fo=.05);cue('Desert_City',G(17),A(18)-.05,ss=16,g=2,fo=.03);cue('Run_Amok',G(18),A(19)-.06,ss=0,g=0,fi=.004,fo=.05)
cue('Sneaky_Adventure',G(19),A(20)-.06,ss=0,g=1,fo=.05);cue('Ibn_Al-Noor',G(20),A(21)-.05,ss=32,g=3,fo=.04);cue('Quirky_Dog',G(21),A(22)-.06,ss=0,g=0,fo=.05);cue('Fairytale_Waltz',G(22),A(23)-.08,ss=16,g=1,fo=.05);cue('Mischief_Maker',G(23),A(24)-.1,ss=0,g=1,fo=.12)
cue('Wholesome',G(24),A(25)-.06,ss=0,g=1,fo=.05);cue('Fluffing_a_Duck',G(25),A(26)-.08,ss=0,g=0,fo=.05);cue('Spy_Glass',G(26),A(28)-.06,ss=0,g=2,fo=.05);cue('Fluffing_a_Duck',G(28),A(29)-.05,ss=16,g=0,fo=.04);cue('Hidden_Agenda',G(29),A(31)-.06,ss=0,g=2,fo=.05);cue('Quirky_Dog',G(31),A(32)-.06,ss=32,g=0,fo=.05);cue('Magic_Escape_Room',G(32),A(33)-.1,ss=0,g=1,fo=.12)
cue('Sneaky_Snitch',G(33),A(34)-.06,ss=0,g=1,fo=.05);cue('Gaslamp_Funworks',G(34),A(35)-.06,ss=0,g=1,fo=.04);cue('Run_Amok',G(35),A(36)-.06,ss=16,g=0,fo=.05);cue('Sneaky_Snitch',G(36),A(37)-.06,ss=16,g=1,fo=.05);cue('Merry_Go',G(37),A(39)-.06,ss=0,g=0,fo=.05);cue('Gaslamp_Funworks',G(39),A(40)-.05,ss=32,g=1,fo=.05);cue('Sneaky_Snitch',G(40),A(41)-.06,ss=32,g=1,fo=.05);cue('Scheming_Weasel_faster',G(41),A(42)-.12,ss=0,g=-1,fo=.12)
cue('Spy_Glass',G(42),A(43)-.05,ss=32,g=2,fo=.03);cue('Scheming_Weasel_faster',G(43),A(44)-.06,ss=16,g=-1,fo=.05);cue('Hidden_Agenda',G(44),A(46)-.06,ss=32,g=2,fo=.05);cue('Bittersweet',G(46),A(47)-.06,ss=0,g=2,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(47),A(49)-.06,ss=0,g=-1,fo=.05);cue('Comic_Hero',G(49),A(50)-.06,ss=16,g=-1,fo=.05);cue('Ibn_Al-Noor',G(50),A(51)-.06,ss=64,g=3,fo=.05);cue('Sneaky_Adventure',G(51),A(53)-.12,ss=16,g=1,fo=.15)
cue('Monkeys_Spinning_Monkeys',G(53),W(53,3)-.05,ss=16,g=0,fo=.04);cue('Spy_Glass',W(53,3)-.05,A(54)-.05,ss=0,g=2,fo=.04);cue('Gaslamp_Funworks',G(54),A(55)-.05,ss=48,g=1,fo=.04);cue('Hyperfun',G(55),A(56)-.05,ss=0,g=-1,fo=.04);cue('Investigations',G(56),A(57)-.05,ss=32,g=2,fo=.05);cue('Quirky_Dog',G(57),A(58)-.05,ss=0,g=0,fo=.05);cue('Hidden_Agenda',G(58),A(59)-.06,ss=0,g=2,fo=.05)
cue('Mischief_Maker',G(59),A(60)-.06,ss=16,g=1,fo=.05);cue('Merry_Go',G(60),A(61)-.05,ss=16,g=0,fo=.05);cue('The_Builder',G(61),A(62)-.06,ss=0,g=1,fo=.05);cue('Fluffing_a_Duck',G(62),A(63)-.05,ss=0,g=0,fo=.04);cue('Heroic_Age',G(63),A(64)-.06,ss=64,g=0,fo=.04);cue('Monkeys_Spinning_Monkeys',G(64),W(64,5)-.06,ss=32,g=0,fo=.04);cue('Hidden_Agenda',W(64,5)-.05,A(65)-.06,ss=0,g=2,fo=.05);cue('Desert_City',G(65),A(66)-.06,ss=32,g=2,fo=.05);cue('Wholesome',G(66),A(67)-.1,ss=16,g=1,fo=.12)
cue('Ibn_Al-Noor',G(67),A(68)-.05,ss=96,g=3,fo=.05);cue('Hyperfun',G(68),A(69)-.05,ss=16,g=-1,fo=.05);cue('Sneaky_Adventure',G(69),A(70)-.06,ss=32,g=1,fo=.05);cue('Quirky_Dog',G(70),A(71)-.05,ss=16,g=0,fo=.05);cue('Mischief_Maker',G(71),A(72)-.05,ss=32,g=1,fo=.05);cue('Heroic_Age',G(72),A(73)-.06,ss=48,g=1,fo=.05);cue('Carefree',G(73),A(74)-.08,ss=0,g=0,fo=.08)
cue('Magic_Escape_Room',G(74),A(75)-.05,ss=0,g=1,fo=.05);cue('Comic_Hero',G(75),A(76)-.06,ss=0,g=-1,fo=.02);cue('Pixel_Peeker_Polka_-_faster',G(76),A(78)-.05,ss=0,g=-1,fi=.004,fo=.04);cue('The_Builder',G(78),A(80)-.05,ss=24,g=1,fo=.04);cue('Scheming_Weasel_faster',G(80),A(81)-.05,ss=0,g=-1,fo=.05);cue('Pixel_Peeker_Polka_-_faster',G(81),A(82)-.06,ss=32,g=-1,fo=.05)
cue('Run_Amok',G(82),A(83)-.05,ss=0,g=0,fo=.05);cue('Heroic_Age',G(83),A(84)-.05,ss=48,g=1,fo=.05);cue('The_Builder',G(84),A(85)-.06,ss=48,g=1,fo=.05);cue('Run_Amok',G(85),A(86)-.06,ss=32,g=0,fo=.02);cue('Comic_Hero',G(86),A(87)-.08,ss=32,g=0,fo=.06);cue('Ibn_Al-Noor',G(87),A(88)-.05,ss=32,g=3,fo=.05);cue('Dream_Catcher',G(88),A(89)-.06,ss=0,g=3,fo=.05);cue('Bittersweet',G(89),A(90)-.05,ss=0,g=2,fo=.04)
cue('Pixel_Peeker_Polka_-_faster',G(90),A(91)-.05,ss=48,g=-1,fo=.05);cue('The_Builder',G(91),A(92)-.06,ss=0,g=1,fo=.05);cue('Carefree',G(92),A(93)-.06,ss=16,g=0,fo=.05);cue('Fairytale_Waltz',G(93),A(94)-.05,ss=32,g=1,fo=.05);cue('Monkeys_Spinning_Monkeys',G(94),A(95)-.05,ss=48,g=0,fo=.05);cue('Heroic_Age',G(95),A(96)-.06,ss=64,g=1,fo=.05);cue('Fairytale_Waltz',G(96),A(97)-.05,ss=48,g=1,fo=.03);cue('Quirky_Dog',G(97),A(98)-.12,ss=0,g=0,fo=.1)
cue('Desert_City',G(98),A(99)-.05,ss=0,g=2,fo=.05);cue('Merry_Go',G(99),A(100)-.05,ss=32,g=0,fo=.05);cue('Ibn_Al-Noor',G(100),A(102)-.05,ss=128,g=3,fo=.04);cue('Run_Amok',G(102),A(103)-.06,ss=16,g=0,fo=.05);cue('Wholesome',G(103),A(105)-.06,ss=0,g=1,fo=.05);cue('Gaslamp_Funworks',G(105),A(106)-.06,ss=0,g=1,fo=.05);cue('Hidden_Agenda',G(106),A(107)-.05,ss=0,g=2,fo=.04)
cue('Scheming_Weasel_faster',G(107),A(108)-.05,ss=16,g=-1,fo=.05);cue('Spy_Glass',G(108),A(109)-.06,ss=64,g=2,fo=.05);cue('Wholesome',G(109),W(110,2)-.06,ss=32,g=1,fo=.05);cue('Sneaky_Snitch',W(110,2)-.05,A(111)-.1,ss=0,g=1,fo=.1)
cue('Desert_City',G(111),A(112)-.05,ss=32,g=2,fo=.05);cue('Gaslamp_Funworks',G(112),A(113)-.05,ss=16,g=1,fo=.05);cue('Pamgaea',G(113),A(114)-.05,ss=0,g=1,fo=.05);cue('Merry_Go',G(114),A(116)-.06,ss=0,g=0,fo=.05);cue('Fluffing_a_Duck',G(116),A(117)-.06,ss=16,g=0,fo=.05);cue('Ibn_Al-Noor',G(117),A(118)-.1,ss=160,g=3,fo=.12)
cue('Sneaky_Adventure',G(118),A(119)-.05,ss=0,g=1,fo=.05);cue('Scheming_Weasel_faster',G(119),A(120)-.06,ss=0,g=-1,fo=.04);cue('Heroic_Age',G(120),A(121)-.05,ss=48,g=1,fo=.05);cue('Quirky_Dog',G(121),A(122)-.05,ss=0,g=0,fo=.05);cue('Pamgaea',G(122),A(124)-.05,ss=32,g=1,fo=.05);cue('Magic_Escape_Room',G(124),A(125)-.06,ss=16,g=1,fo=.05);cue('Hyperfun',G(125),A(126)-.06,ss=0,g=-1,fo=.05);cue('Desert_City',G(126),A(127)-.12,ss=48,g=2,fo=.12)
cue('Heroic_Age',G(127),A(128)-.06,ss=32,g=1,fo=.05);cue('Ibn_Al-Noor',G(128),A(129)-.06,ss=8,g=3,fo=.05);cue('Fairytale_Waltz',G(129),A(130)-.05,ss=0,g=1,fo=.05);cue('Fluffing_a_Duck',G(130),A(132)-.05,ss=0,g=0,fo=.02);cue('Monkeys_Spinning_Monkeys',G(132),A(134)-.08,ss=0,g=0,fi=.004,fo=.06)
cue('Carefree',G(134),A(136)-.06,ss=0,g=0,fo=.05);cue('Quirky_Dog',G(136),A(137)-.05,ss=0,g=0,fo=.05);cue('Wholesome',G(137),A(138)-.05,ss=0,g=1,fo=.05);cue('Carefree',G(138),A(139)-.1,ss=32,g=0,fo=.08)
cue('Spy_Glass',G(139),A(140)-.05,ss=32,g=2,fo=.04);cue('Fluffing_a_Duck',G(140),A(141)-.05,ss=32,g=0,fo=.04);cue('Floating_Cities',G(141),A(142)-.06,ss=20,g=3,fo=.05);cue('Pamgaea',G(142),A(143)-.06,ss=48,g=1,fo=.05);cue('Investigations',G(143),A(144)-.06,ss=0,g=2,fo=.05);cue('Fairytale_Waltz',G(144),A(145)-.05,ss=0,g=1,fo=.05);cue('Fluffing_a_Duck',G(145),END-.5,ss=0,g=0,fo=.4)
finish()
