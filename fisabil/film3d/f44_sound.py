"""Story sounds of film 44, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A small yellow taxi with wings on a green sea, and the loudest passenger of all time: his jelly wobbles, his ring rolls round the Earth, needles jump, a town forgets to wake up;
a night without music for the people of the shore; a cup of tea with a very tired sound; dust that paints the sky, firemen who chase the sun; one spider on one thread of silk; a baby island with a hiccup;
and a whisper on a leaf. Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 43."""
import numpy as np
import sfx as FX
import f43_sound                                                   # registers the sounds of films 5 to 43 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _swish, _flap
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f32_sound import _noise, _add, _t, _z, _hit, _ping, moves, _creak, _boom

SR = FX.SR
R = np.random.default_rng(44000)
sin, pi = np.sin, np.pi


def _jelly(f=90, d=.5, a=1.):
    """A big soft belly wobbles."""
    n = int(d * SR)
    u = np.arange(n) / SR
    return a * _tone(((0, f), (d, f * .8)), d, .02, .8 * d) * (.55 + .45 * sin(2 * pi * 11 * u))


def _prop(d, f0=26, f1=26, a=.5):
    """The propeller: soft knocks, faster or slower, over a breath of air."""
    n = int(d * SR)
    ph = np.cumsum(np.linspace(f0, f1, n)) / SR
    return a * (_noise(n, 90, 620) * (.35 + .65 * np.clip(sin(2 * pi * ph), 0, 1) ** 2)) * _env(d, (0, 0), (.1 * d, 1), (.8 * d, 1), (d, 0))


def _flapw(a=1.):
    """One beat of the taxi's cloth wings."""
    x = _z(.35)
    _add(x, 0, _swish(.24, 110, 800), .9 * a)
    _add(x, .02, _hit(.05, 180, 800, 50), .4 * a)
    return x


def _bell(f=784, d=.9, a=.5):
    """The taxi's round brass bell."""
    x = _z(d)
    _add(x, 0, _ping(f, d, 6), a)
    _add(x, 0, _ping(f * 2.01, .5 * d, 11), .22 * a)
    return x


def _pen(d, v=9, a=.5):
    """A pen scratches on slow paper."""
    n = int(d * SR)
    return a * _noise(n, 700, 2300) * (.3 + .7 * np.abs(sin(2 * pi * v * np.arange(n) / SR))) * _env(d, (0, 0), (.05 * d, 1), (.9 * d, 1), (d, 0))


def _sea(d, a=.6):
    """Quiet water, one long swell."""
    n = int(d * SR)
    u = np.arange(n) / SR
    return a * _noise(n, 90, 620) * (.45 + .55 * sin(pi * u / d) ** 2) * _env(d, (0, 0), (.3 * d, 1), (.7 * d, 1), (d, 0))


def _gulp(a=1.):
    return a * _tone(((0, 330), (.07, 150), (.16, 260)), .18, .01, .06)


def _roll(d, f=44, a=1.):
    """The great ring goes by: a wide soft roll of thunder."""
    x = _z(d)
    _add(x, 0, _boom(f, d * .95, 1.6 / d * 2), 1.1 * a)
    _add(x, 0, _swish(d * .9, 45, 340), .8 * a)
    return x


def taxisink():
    """A small taxi sits down to its wings in the water: somebody very heavy got in; the flag of the meter falls: ding."""
    return _seq(3.0, [(.0, _sea(1.4), .5), (.8, _jelly(70, .9), .8), (.85, _pour(1.1, 160, 900), .7), (1.5, _creak(.5, 95, 60), .5), (2.2, _wood(200), .6), (2.25, _bell(784), .7)])


def mirroreye():
    """A mirror is turned on its joint; a huge eye blinks: once, twice."""
    return _seq(2.0, [(.0, _creak(.3, 260, 330), .4), (.6, _jelly(120, .3), .5), (1.2, _jelly(120, .3), .5), (.65, _tone(((0, 196), (.5, 185)), 1.2, .1, .6), .2)])


def bellytouch():
    """A claw on a belly like a drum: he, the taxi, everything trembles."""
    return _seq(2.2, [(.0, _boom(62, .6, 5), .9), (.1, _jelly(80, 1.6), .7), *[(.2 + .09 * i, _hit(.03, 300, 1200, 90), .3 - .012 * i) for i in range(18)]])


def drumstairs():
    """Loud, louder: each step of the stair is a deeper, bigger drum."""
    return _seq(2.6, [*[(.05 + .40 * i, _boom(150 - 22 * i, .4 + .1 * i, 9 - i), .5 + .14 * i) for i in range(5)], (2.05, _roll(.5, 40), .8)])


def shellpay():
    """Pockets of jelly are turned out: a splash, a shell; in the shell the sea."""
    return _seq(2.6, [(.0, _jelly(140, .35), .5), (.4, _drip(480), .7), (.8, _wood(320, 34), .6), (1.2, _sea(1.35), .7)])


def bigcard():
    """A postcard as big as a sail turns over in the wind."""
    return _seq(2.2, [(.0, _swish(.9, 120, 900), .8), (.25, _sheet(.5), .8), (.8, _flapw(), .8), (1.2, _swish(.9, 200, 1200), .4)])


def islandclick():
    """A camera on its three legs: click; behind the smile a cloud begins to growl."""
    return _seq(2.8, [(.05, _click(560), 1.), (.12, _wood(240, 40), .5), (.7, _boom(46, 2.0, 1.8), .9), (.7, _swish(2.0, 60, 300), .6)])


def taxistart():
    """The bell, and the propeller winds itself up; wings beat, the water lets go."""
    return _seq(3.2, [(.0, _bell(784), .8), (.3, _prop(2.8, 6, 34), .9), *[(.8 + .30 * i, _flapw(), .5) for i in range(7)], (1.2, _pour(1.0, 260, 1500), .5)])


def theword():
    """He breathes in, all is still... and he says his one word."""
    return _seq(4.6, [(.0, _swish(1.0, 70, 480) * np.linspace(.2, 1.7, int(1.0 * SR)), 1.), (1.15, _boom(36, 3.4, .95), 1.7), (1.15, _hit(.7, 55, 620, 6), 1.2), (1.2, _swish(3.0, 45, 380), 1.4), (1.9, _boom(30, 2.6, 1.2), .8)])


def shiplift():
    """A ring under a ship: she rises like on a carpet, a sail bangs, a bell rings by itself."""
    return _seq(3.0, [(.0, _roll(1.8, 42), .9), (.5, _creak(.7, 80, 120), .6), (1.1, _hit(.14, 90, 900, 20), 1.), (1.1, _boom(70, .5, 8), .7), (1.5, _bell(620), .6), (1.9, _bell(620), .4)])


def earspressed():
    """Everything goes dull, as behind two hands; a pipe falls into the soup."""
    return _seq(2.2, [(.0, _hum(98, 1.6, .5), .7), (.9, _drip(300), .9), (.92, _hit(.05, 200, 900, 50), .5), (1.4, _wood(170), .4)])


def logpen():
    """A pen on an open log book; the lamp swings, one drop of ink."""
    return _seq(2.6, [(.0, _pen(1.1), .7), (.3, _creak(.5, 140, 160), .25), (1.3, _pen(.7), .6), (2.15, _drip(420), .8)])


def nailears():
    """He unscrews an ear of iron; a spring jumps out; he pushes it back in, quickly."""
    return _seq(2.4, [*[(.05 + .16 * i, _creak(.10, 420 + 40 * i, 460 + 40 * i), .35) for i in range(4)], (.85, _tone(((0, 220), (.08, 520), (.2, 330), (.34, 470), (.5, 390)), .6, .005, .3), .6), (1.7, _wood(260, 34), .8)])


def bandageband():
    """A row of hammocks; a trumpet that nobody hears; tea cups."""
    return _seq(2.6, [(.0, _creak(.5, 120, 140), .4), (.4, _brass(294, .4), .7), (.85, _brass(370, .3), .6), (1.2, _brass(294, .5), .6), (1.9, _ping(1180, .3, 14), .3), (2.1, _ping(1320, .3, 14), .3)])


def cushionshot():
    """A whisper into a cushion: it shoots off, and all its feathers come down."""
    return _seq(2.8, [(.0, _swish(.5, 300, 1200), .3), (.6, _boom(58, .8, 4), 1.), (.62, _swish(.5, 160, 1300), 1.), *[(1.2 + .16 * i, _swish(.25, 500, 1500), .16) for i in range(9)]])


def sandlimit():
    """Golden sand jumps in a tube: low, higher, at the limit it knocks on the floor."""
    return _seq(2.6, [*[(.05 + .24 * i, _grit(.2, 90, 500, 1900, .5 + .07 * i), .6) for i in range(9)], *[(.05 + .24 * i, _boom(90 - 4 * i, .2, 14), .25 + .07 * i) for i in range(9)]])


def abacusbar():
    """Beads nudge each other: knock, knock; then one push, and they all fly."""
    return _seq(2.4, [*[(.05 + .10 * i, _click(500 + 30 * (i % 4)), .5) for i in range(9)], (1.25, _swish(.3, 150, 1200), .8), (1.4, _hit(.3, 180, 1500, 12), 1.), *[(1.5 + .06 * i, _click(R.uniform(380, 760)), .5) for i in range(10)]])


def glasswall():
    """A wall of air comes over the sea, chairs and barrels before it."""
    return _seq(3.2, [(.0, _roll(3.0, 38), 1.2), *[(.6 + .28 * i, _wood(R.uniform(110, 260), 24), .5) for i in range(8)], (1.6, _creak(.5, 90, 70), .4)])


def airbrake():
    """Brakes in the middle of the air; behind, something soft flops against the seat."""
    return _seq(2.2, [(.0, _creak(.5, 420, 230), .4), (.0, _prop(.6, 30, 8), .6), (.55, _jelly(75, .8), 1.), (.6, _boom(66, .4, 9), .7), (1.5, _wood(330, 36), .5), (1.75, _wood(330, 36), .5)])


def queuepush():
    """He spits in his hands and pushes the last one: a bump goes through a very long row."""
    return _seq(2.6, [(.0, _swish(.2, 500, 1500), .4), (.3, _swish(.2, 500, 1500), .4), *[(.75 + .11 * i, _hit(.05, 160, 800, 50), .75 - .03 * i) for i in range(15)], (.8, _peep(420), .3)])


def hathop():
    """Hat after hat hops up and lands on the next head."""
    return _seq(2.4, [*[(.05 + .18 * i, _tone(((0, 300 + 14 * i), (.06, 470 + 18 * i)), .09, .008, .04), .4) for i in range(12)], *[(.15 + .18 * i, _hit(.04, 200, 900, 70), .4) for i in range(12)]])


def paperboatpass():
    """A paper boat goes from hand to hand, light as nothing."""
    return _seq(2.2, [*[(.05 + .30 * i, _sheet(.22), .45) for i in range(6)], *[(.10 + .30 * i, _tone(392 * 2 ** ([0, 2, 4, 7, 9, 12][i] / 12), .25, .02, .15), .2) for i in range(6)]])


def clawthrough():
    """A claw goes right through him; he giggles; a cap falls after it."""
    return _seq(2.2, [(.0, _jelly(150, .4), .6), *[(.5 + .13 * i, _peep(520 + 60 * (i % 2)), .4) for i in range(6)], (1.5, _jelly(110, .3), .5), (1.8, _hit(.06, 180, 700, 45), .6)])


def sealletter():
    """A suitcase clicks open; one enormous letter goes on its way."""
    return _seq(2.2, [(.0, _click(600), .8), (.12, _click(520), .8), (.35, _sheet(.6), .8), (.9, _swish(.6, 300, 1300), .4), (1.5, _wood(140, 18), .7)])


def oldtaxi():
    """A lamp falls on its spring, a wheel squeaks away, steam."""
    return _seq(2.8, [(.0, _tone(((0, 260), (.09, 480), (.2, 300), (.3, 420)), .4, .005, .2), .5), (.5, _creak(.25, 520, 600), .3), (.85, _creak(.25, 520, 600), .3), (1.2, _creak(.25, 520, 600), .25), (1.5, _swish(.9, 500, 2000), .4), (2.3, _wood(170), .7)])


def pitchdash():
    """A whistle, and three football pitches lie behind him; nets blow out."""
    return _seq(2.2, [(.0, _tone(((0, 1180), (.1, 1240), (.35, 1200)), .38, .02, .08), .28), (.5, _swish(.35, 120, 1500), 1.), (.72, _swish(.35, 120, 1500), .9), (.94, _swish(.4, 120, 1500), .9), (1.4, _tock(620), .7)])


def beltclicks():
    """Belts: click, click, and one as long as a ship's rope; a lever, and off."""
    return _seq(2.8, [(.05, _click(640), .8), (.4, _click(560), .8), (.75, _creak(.5, 150, 220), .5), (.8, _jelly(120, .5), .5), (1.4, _wood(150), .8), (1.5, _prop(1.3, 14, 40), 1.), (1.5, _swish(1.2, 100, 1100), .6)])


def eveningcanal():
    """Evening on a canal: water at the boats, a small church bell."""
    return _seq(3.0, [(.0, _sea(2.8), .45), (.4, _bell(523, 1.4), .3), (1.3, _bell(523, 1.4), .25), (.9, _creak(.3, 170, 150), .2)])


def gassnore():
    """A red gas holder breathes like a sleeper: in, and out through a small whistle."""
    return _seq(3.0, [(.0, _swish(1.3, 70, 420), .8), (1.4, _tone(((0, 410), (.6, 370), (1.2, 300)), 1.3, .15, .4), .28), (1.4, _swish(1.3, 200, 900), .3), (2.7, _boom(98, .3, 9), .5)])


def pipeworks():
    """Copper pipes hum, a valve, and a pen that starts to write."""
    return _seq(2.8, [(.0, _hum(131, 2.0, .4), .6), (.2, _creak(.4, 300, 380), .3), (.7, _bub(), .6), (.95, _bub(), .6), (1.2, _bub(), .6), (1.5, _pen(1.2, 5), .5)])


def needlesnore():
    """A needle in a night cap snores very finely."""
    return _seq(2.6, [(.0, _tone(((0, 520), (.7, 610)), .8, .2, .3), .22), (1.0, _tone(((0, 600), (.7, 430)), .8, .1, .4), .24), (2.0, _swish(.5, 150, 600), .4)])


def cobblewave():
    """A ring runs up the street: stones jump, shutters fly open one after another."""
    return _seq(3.0, [(.0, _roll(2.6, 45), .9), *[(.3 + .14 * i, _hit(.05, 180, 1000, 50), .6) for i in range(14)], *[(.5 + .30 * i, _wood(R.uniform(150, 240), 26), .6) for i in range(7)]])


def needlewake():
    """The needle wakes: up, down, over the edge of the paper, over the wall."""
    return _seq(2.8, [(.0, _tone(((0, 300), (.12, 900), (.2, 700)), .24, .005, .08), .5), (.2, _pen(1.6, 22), 1.), (.3, _creak(.4, 400, 700), .3), (.9, _creak(.4, 700, 350), .3), (1.8, _sheet(.8), .8)])


def jetrace():
    """A jet engine howls with all its might; next to it one word, and it shrinks."""
    return _seq(3.2, [(.0, _swish(1.6, 300, 1900), .9), (.0, _tone(((0, 480), (1.0, 760), (1.6, 740)), 1.7, .4, .3), .16), (1.6, _boom(38, 1.5, 2.2), 1.2), (1.7, _tone(((0, 740), (.7, 180)), .8, .02, .3), .22)])


def cafebells():
    """Cups at the ears, tea stands crooked; little bells that nobody hears."""
    return _seq(2.4, [*[(.05 + .15 * i, _ping(R.uniform(780, 1250), .25, 16), .25) for i in range(9)], (1.5, _hit(.05, 300, 1300, 60), .5), (1.7, _drip(560), .4)])


def canalsinks():
    """The water leaves without a word: boats sit down on the mud."""
    return _seq(3.2, [(.0, _pour(1.6, 120, 700), .6), (1.2, _creak(.7, 95, 70), .5), (1.9, _boom(58, .8, 4), .7), (2.4, _hit(.05, 180, 700, 45), .4), (2.6, _hit(.05, 180, 700, 45), .3)])


def blackwater():
    """Night on a black sea, and hardly a breath."""
    return _seq(3.4, [(.0, _sea(3.3), .4)])


def seaheave():
    """Deep below something sinks, and the water lifts its back."""
    return _seq(3.4, [(.0, _boom(34, 3.0, 1.3), .7), (.4, _swish(2.8, 45, 240), .6)])


def starsout():
    """A dark line rises, very slowly, without a sound; only the taxi's boards."""
    return _seq(3.2, [(.0, _tone(((0, 55), (3., 65)), 3.1, 1.4, 1.2), .30), (1.4, _creak(.4, 105, 95), .18)])


def tenfloors():
    """Water climbs in a glass, floor after floor."""
    return _seq(3.0, [(.0, _tone(((0, 98), (2.6, 147)), 2.8, .8, .8), .22), *[(.25 + .24 * i, _drip(260 + 14 * i), .22) for i in range(10)]])


def stillposts():
    """Still water where a village was; one drop."""
    return _seq(3.2, [(.0, _sea(3.1), .3), (1.9, _drip(330), .3)])


def lampsea():
    """Small lamps are set on the water, one after another."""
    return _seq(3.6, [(.0, _sea(3.5), .28), (.8, _tone(220, 2.4, 1.0, 1.2), .10), (1.4, _tone(262, 2.0, .9, 1.0), .07)])


def capoff():
    """A cap is taken off; a small switch; the lamps go out."""
    return _seq(2.6, [(.0, _swish(.5, 180, 600), .25), (1.0, _click(420), .3), (1.5, _click(380), .25), (2.0, _click(340), .2)])


def foldlamp():
    """A leaf is folded into a lamp and let down on the water."""
    return _seq(2.8, [(.0, _sheet(.4), .28), (.6, _sheet(.35), .25), (1.6, _drip(380), .28), (1.7, _sea(1.0), .3)])


def firstlight():
    """Oars of cloth unfold, drops fall; it goes on."""
    return _seq(3.0, [(.0, _sea(2.4), .3), (.8, _flapw(), .35), (1.3, _flapw(), .35), (1.0, _prop(1.9, 10, 22), .3), (1.5, _drip(500), .25), (1.8, _drip(560), .2)])


def mapsnap():
    """A map as wide as two arms flaps, folds, flies into a face."""
    return _seq(2.2, [(.0, _sheet(.5), .7), (.6, _sheet(.4), .7), (1.2, _swish(.35, 200, 1200), .7), (1.5, _hit(.08, 250, 1100, 35), .8)])


def hourhand():
    """A huge clock lets four hours run; at the fourth a small island."""
    return _seq(2.6, [*[(.05 + .16 * i, _tock(480 if i % 2 else 560), .6) for i in range(11)], (1.9, _bell(660), .5)])


def beachalarm():
    """A spy glass snaps out, a bell in a watch tower, running feet."""
    return _seq(2.8, [(.0, _click(520), .7), (.12, _click(620), .7), *[(.45 + .22 * i, _bell(700 if i % 2 else 640, .5), .5) for i in range(6)], *[(.9 + .13 * i, _hit(.04, 160, 700, 55), .5) for i in range(14)]])


def toycannon():
    """A toy ship shoots rings of wool: puff, puff; somebody lifts his hat."""
    return _seq(2.4, [(.0, _boom(110, .3, 12), .8), (.0, _swish(.4, 200, 1000), .5), (.7, _boom(120, .3, 12), .8), (.7, _swish(.4, 200, 1000), .5), (1.5, _peep(480), .35), (1.8, _swish(.3, 300, 1000), .3)])


def tapesnap():
    """A tape measure runs, runs, ends, and whips back."""
    return _seq(2.4, [(.0, _pen(1.4, 26), .6), (1.45, _wood(240, 30), .6), (1.65, _swish(.35, 300, 1900), .8), (1.98, _hit(.06, 300, 1400, 50), .9)])


def eargate():
    """Somebody very tired climbs into an ear and rings at its edge."""
    return _seq(2.8, [*[(.05 + .36 * i, _jelly(110, .28), .5) for i in range(4)], (1.6, _swish(.5, 250, 900), .35), (2.0, _bell(880, .7), .6)])


def shoutacross():
    """One shout runs over hills and rivers and lifts a hat."""
    return _seq(2.6, [(.0, _brass(247, .5), .9), (.4, _swish(1.6, 130, 800), .6), *[(.6 + .24 * i, _hit(.05, 180, 800, 45), .35) for i in range(5)], (2.0, _peep(560), .5)])


def recordcloth():
    """A strip of cloth rolls out: over the others, off the stage, out of the picture."""
    return _seq(2.4, [(.0, _swish(1.9, 160, 1000), .7), *[(.1 + .17 * i, _hit(.05, 140, 600, 45), .5) for i in range(11)], (2.0, _brass(392, .35), .6)])


def deflate():
    """He sighs himself smaller and smaller, down to the size of a pillow."""
    return _seq(2.8, [(.0, _swish(1.6, 180, 1100), .7), (.0, _tone(((0, 175), (1.6, 392)), 1.7, .1, .4), .2), (1.75, _jelly(170, .4), .7), (2.1, _wood(210, 28), .5)])


def stethoscope():
    """He listens at a head: knock; at a seat; he shakes the little one like a box of sweets."""
    return _seq(2.6, [(.05, _wood(300, 34), .6), (.35, _wood(300, 34), .6), (.9, _hit(.05, 180, 700, 45), .5), *[(1.4 + .12 * i, _jelly(210, .12), .5) for i in range(7)]])


def downsteps():
    """Step by step down below the red mark, softer and softer."""
    return _seq(2.8, [*[(.05 + .32 * i, _tone(523 * 2 ** (-2 * i / 12), .3, .02, .18), .5 * .74 ** i) for i in range(8)]])


def hideseek():
    """Hide and seek: a cap that hops, a lid, a wrong guess."""
    return _seq(2.4, [(.0, _creak(.3, 240, 300), .4), (.4, _wood(180), .6), (.9, _peep(620), .35), (1.1, _peep(700), .35), (1.7, _hit(.05, 200, 800, 50), .5), (1.8, _jelly(180, .3), .5)])


def cupboardticks():
    """A cupboard full of small scales for the air: each ticks for itself."""
    return _seq(2.8, [(.0, _creak(.5, 180, 230), .4), *[(.5 + .11 * i + .02 * (i % 3), _tock(R.uniform(420, 820)), .35) for i in range(19)]])


def threejumps():
    """Three cities on their rails; three needles leap with a bang."""
    return _seq(2.6, [(.1, _hit(.10, 160, 1300, 30), .9), (.12, _pen(.5, 24), .5), (.9, _hit(.10, 180, 1400, 30), .9), (.92, _pen(.5, 24), .5), (1.7, _hit(.10, 200, 1500, 30), .9), (1.72, _pen(.6, 24), .5)])


def streetsnores():
    """A whole street snores; over the roofs only a shimmer; steps of a watchman."""
    return _seq(3.2, [(.0, _swish(1.1, 80, 380), .6), (1.2, _swish(1.1, 120, 520), .5), *[(.3 + .42 * i, _hit(.05, 200, 900, 50), .4) for i in range(6)], (1.4, _tone(((0, 330), (1.0, 392)), 1.3, .5, .6), .12)])


def wavecloth():
    """A banner waves at sleeping roofs; one cat answers."""
    return _seq(2.6, [*[(.05 + .30 * i, _flapw(), .55) for i in range(6)], (2.0, _tone(((0, 520), (.15, 720), (.4, 480)), .45, .05, .2), .28)])


def fiftyflags():
    """The ring runs over the globe; wherever it passes, a needle jumps."""
    return _seq(2.8, [(.0, _swish(2.6, 80, 420), .5), *[(.1 + 2.3 * (i / 26) ** .9, _click(420 + 16 * i), .5) for i in range(26)]])


def gearbath():
    """The meter spits gears like coins; he bathes in them; a case turned over: one button."""
    return _seq(2.8, [*[(.02 + .055 * i, _ping(R.uniform(500, 1050), .2, 18), R.uniform(.12, .30)) for i in range(34)], (.0, _creak(.5, 300, 420), .3), (2.4, _wood(520, 44), .7)])


def thirtyways():
    """A signpost creaks; out of every arrow hops the same small voice."""
    return _seq(2.6, [(.0, _creak(.4, 160, 210), .5), *[(.5 + .075 * i, _peep(420 + 24 * (i * 7 % 24)), .28) for i in range(24)]])


def eightwheels():
    """Eight steering wheels at once; one springs off and rolls away."""
    return _seq(2.6, [*[(.05 + .13 * i, _creak(.14, 220 + 45 * (i % 5), 260 + 45 * (i % 5)), .3) for i in range(10)], (1.5, _tone(((0, 240), (.08, 560), (.2, 340)), .3, .005, .15), .6), *[(1.8 + .11 * i, _wood(190 + 8 * i, 30), .4 - .05 * i) for i in range(6)]])


def pebblering():
    """A pebble falls into a basin; the circle runs on over the floor and lifts the tiles."""
    return _seq(2.8, [(.05, _drip(440, .8), 1.), (.08, _hit(.05, 200, 900, 50), .5), (.4, _swish(2.2, 90, 520), .4), *[(1.1 + .12 * i, _click(380 + 20 * i), .4) for i in range(11)]])


def ribbonmelon():
    """A ribbon slides over the middle of a melon and suddenly shrinks: aha."""
    return _seq(2.4, [(.0, _swish(1.2, 350, 1300), .35), (.2, _tone(((0, 262), (1.0, 392)), 1.1, .1, .1), .25), (1.35, _tone(((0, 392), (.2, 880)), .25, .01, .08), .4), (1.8, _peep(740), .5)])


def purseclose():
    """On the other side the ring draws together: tighter, brighter, a point."""
    return _seq(2.8, [(.0, _swish(2.0, 80, 600) * np.linspace(.2, 1.5, int(2.0 * SR)), .8), (.0, _tone(((0, 110), (2.0, 440)), 2.05, .4, .05), .3), (2.05, _bell(880, .7), .7), (2.05, _boom(66, .6, 5), .6)])


def nosedive():
    """He turns the propeller by hand and dives through three floors of cloud."""
    return _seq(2.6, [(.0, _prop(.6, 8, 24), .7), (.5, _tone(((0, 660), (1.7, 220)), 1.8, .1, .4), .16), *[(.8 + .45 * i, _swish(.5, 150, 1100), .7) for i in range(3)], (2.1, _swish(.5, 80, 500), .6)])


def llamachew():
    """High in the mountains: thin wind, somebody chews and looks up."""
    return _seq(2.6, [(.0, _swish(2.5, 220, 800), .35), *[(.2 + .30 * i, _hit(.08, 180, 700, 35), .45) for i in range(5)], (1.9, _tone(((0, 330), (.3, 392)), .45, .05, .2), .25)])


def bumperkiss():
    """Two taxis brake nose to nose: bonk; two caps are lifted at the same moment."""
    return _seq(2.4, [(.0, _prop(.8, 28, 8), .7), (.0, _creak(.4, 380, 260), .3), (.85, _wood(130, 12), 1.), (.86, _bell(700, .4), .4), (1.4, _swish(.2, 300, 1000), .4), (1.42, _peep(500), .4), (1.8, _peep(500), .4)])


def twomelt():
    """Finger tip to finger tip: two become one, and go on through each other."""
    return _seq(2.8, [(.0, _tone(294, 1.5, .4, .4), .22), (.1, _tone(440, 1.4, .5, .4), .18), (1.3, _jelly(130, .7), .7), (1.4, _tone(((0, 294), (.6, 587)), 1.2, .1, .8), .28)])


def earwhisper():
    """Someone tiny whispers into an ear of iron."""
    return _seq(2.2, [*[(.05 + .17 * i, _swish(.15, 500, 1700), .30) for i in range(9)], (1.6, _drip(620), .35)])


def roadribbon():
    """Day and night change places over a small driving taxi."""
    return _seq(2.8, [(.0, _prop(2.7, 20, 20), .6), *[(.3 + .6 * i, _swish(.6, 150, 700), .35) for i in range(4)], (1.9, _tone(((0, 330), (.6, 494)), .8, .2, .4), .15)])


def teahiss():
    """Tea on a hot wheel: hiss; and an egg."""
    return _seq(2.4, [(.0, _swish(.25, 150, 700), .4), (.3, _noise(int(1.2 * SR), 600, 2300) * np.linspace(1, 0, int(1.2 * SR)) ** 1.4, .7), (1.6, _hit(.05, 250, 1100, 60), .5), (1.75, _pen(.6, 14), .4)])


def pendulum():
    """The Earth hangs in a clock and swings; the last tick is a bell."""
    return _seq(3.0, [*[(.05 + .40 * i, _tock(440 if i % 2 else 540), .8) for i in range(6)], *[(.05 + .40 * i, _swish(.38, 70, 300), .4) for i in range(6)], (2.4, _bell(587, .6), .6)])


def plumpwater():
    """He is set down in front of his own door: plump. Only bubbles."""
    return _seq(2.6, [(.1, _drip(230, .9), 1.), (.12, _hit(.09, 130, 900, 25), .7), *[(.7 + .17 * i, _bub(), .6) for i in range(9)]])


def outlinefall():
    """An outline of gold: two of three peaks fall to dust."""
    return _seq(2.8, [(.0, _tone(196, 1.0, .3, .6), .2), (.7, _grit(1.1, 70, 300, 1500), .7), (.75, _boom(60, .7, 5), .6), (1.5, _grit(1.2, 70, 300, 1500), .6), (1.55, _boom(52, .9, 4), .7)])


def divingbell():
    """A brass bell goes down: no floor here, and none there."""
    return _seq(3.0, [(.0, _bell(294, 1.8, .6), .5), *[(.4 + .22 * i, _bub(), .5) for i in range(11)], (.0, _tone(((0, 98), (2.8, 62)), 2.9, .5, .8), .3)])


def balloonmount():
    """A balloon hisses itself empty, and the mountain on it breaks in and sinks."""
    return _seq(3.0, [(.0, _noise(int(1.3 * SR), 400, 1700) * np.linspace(.9, .3, int(1.3 * SR)), .5), (1.0, _creak(.4, 130, 80), .6), (1.35, _crunch(), 1.), (1.6, _boom(46, 1.2, 3), 1.)])


def capnest():
    """A cap for a nest, a little belt: click; and up over the cliff."""
    return _seq(2.6, [(.0, _swish(.4, 200, 700), .4), (.6, _click(620), .6), (.9, _prop(1.6, 12, 28), .6), (1.1, _flapw(), .5), (1.5, _flapw(), .5), (.4, _tone(((0, 262), (.4, 330), (.8, 392)), 1.2, .1, .5), .18)])


def carousel():
    """A merry go round of gauges; at each one a pen leaps."""
    return _seq(3.0, [(.0, _tone(392, .35, .02, .2), .28), (.35, _tone(494, .3, .02, .2), .22), (.65, _tone(494, .3, .02, .2), .22), (1.0, _tone(440, .35, .02, .2), .28), (1.35, _tone(523, .3, .02, .2), .22), (1.65, _tone(523, .3, .02, .2), .22), *[(.2 + .6 * i, _pen(.3, 22), .5) for i in range(4)], (2.3, _wood(260, 30), .6)])


def pigeonturn():
    """A row of pigeons turns all its heads at once."""
    return _seq(2.2, [*[(.05 + .10 * i, _tone(((0, 330 + 10 * (i % 4)), (.08, 300), (.16, 350)), .2, .03, .08), .28) for i in range(9)], (1.4, _swish(.2, 300, 1100), .6), (1.45, _click(480), .5)])


def cloudstairs():
    """From cloud to cloud, every step a smaller echo of the first."""
    return _seq(2.8, [*[(.05 + .34 * i, _jelly(90 * 1.16 ** i, .4), .85 * .72 ** i) for i in range(8)]])


def cupclimb():
    """He climbs out of a tea cup; a wool hat slips down to his feet."""
    return _seq(2.4, [(.0, _drip(520), .6), (.25, _ping(990, .5, 9), .35), (.7, _jelly(220, .2), .5), (1.0, _jelly(230, .2), .5), (1.5, _swish(.5, 250, 900), .5)])


def goldseeds():
    """Seed after seed is nudged, sways and passes it on."""
    return _seq(2.8, [*[(.05 + .10 * i, _tone(330 * 2 ** ([0, 3, 7, 10, 12, 15, 19][i % 7] / 12), .3, .03, .2), .16) for i in range(24)], (.0, _swish(2.7, 250, 900), .2)])


def teabageyes():
    """He salutes proudly, and falls asleep in the middle of it: head on the horn."""
    return _seq(2.8, [(.0, _wood(260), .5), (.5, _tone(((0, 330), (.6, 220)), .8, .1, .4), .25), (1.5, _wood(150, 16), .8), (1.52, _brass(233, .7), 1.), (1.52, _brass(294, .7), .7)])


def sevenpegs():
    """Seven little hills on a line, each quieter; then nothing."""
    return _seq(2.8, [*[(.05 + .30 * i, _wood(190 + 12 * i, 22), .9 * .74 ** i) for i in range(7)], (2.2, _swish(.5, 300, 900), .15)])


def emptycase():
    """A small case, open, empty; one button; a drop on the meter."""
    return _seq(2.6, [(.0, _creak(.3, 260, 220), .3), (.6, _wood(520, 40), .4), (1.2, _drip(470), .5), (1.9, _drip(430), .4)])


def seedrise():
    """A seed lies still on a hand; then it trembles, and rises."""
    return _seq(3.0, [(.0, _swish(2.9, 200, 700), .15), (.9, _tone(((0, 392), (.8, 440), (1.8, 587)), 2.0, .5, .9), .22), (1.4, _tone(((0, 294), (1.2, 330)), 1.5, .5, .8), .14)])


def nailboard():
    """The blinds go down; a nail is driven in; a sniff."""
    return _seq(2.6, [(.0, _swish(.5, 200, 900), .6), (.5, _wood(150, 20), .5), (.9, _wood(280, 30), .9), (1.15, _wood(290, 30), .9), (1.4, _wood(310, 30), .9), (2.0, _swish(.3, 400, 1500), .4)])


def slowslippers():
    """One step. A rest. A step. A snail goes past."""
    return _seq(3.0, [(.05, _swish(.35, 250, 900), .5), (.35, _hit(.05, 140, 600, 45), .5), (1.3, _swish(.35, 250, 900), .5), (1.6, _hit(.05, 140, 600, 45), .5), (2.0, _tone(((0, 300), (.6, 340)), .8, .2, .3), .14), (2.6, _swish(.35, 250, 900), .4)])


def dustsneeze():
    """Feather dusters, a tickle, a sneeze: everything is grey again."""
    return _seq(2.6, [*[(.05 + .16 * i, _swish(.15, 400, 1500), .4) for i in range(6)], (1.1, _tone(((0, 330), (.35, 520)), .4, .1, .05), .3), (1.6, _swish(.35, 200, 1900), 1.), (1.6, _boom(90, .3, 10), .6)])


def skyladder():
    """Rung after rung, past the kites, past the geese; he sits down on the edge of the sky."""
    return _seq(2.8, [*[(.05 + .20 * i, _wood(200 * 1.05 ** i, 32), .5) for i in range(9)], (1.1, _brass(330, .2), .4), (1.35, _brass(311, .2), .4), (2.1, _swish(.6, 200, 700), .5), (2.2, _jelly(150, .3), .3)])


def sunsetdrawers():
    """Latches click; drawer after drawer unfolds, each with its own warm tone."""
    return _seq(2.8, [(.0, _click(560), .7), (.12, _click(620), .7), *[(.45 + .32 * i, _creak(.14, 200 + 20 * i, 240 + 20 * i), .3) for i in range(6)], *[(.5 + .32 * i, _tone(262 * 2 ** ([0, 4, 7, 11, 12, 16][i] / 12), .8, .05, .5), .2) for i in range(6)]])


def bigbrush():
    """A brush as wide as a broom draws a colour over the whole sky."""
    return _seq(2.8, [(.0, _drip(320), .4), (.3, _swish(1.1, 250, 1300), .7), (1.5, _swish(1.1, 250, 1500), .7), (.4, _tone(((0, 220), (1.0, 330)), 1.2, .2, .4), .18), (1.6, _tone(((0, 262), (1.0, 392)), 1.1, .2, .4), .18)])


def madsky():
    """Tongues of gold over the whole sky; he conducts."""
    return _seq(3.0, [*[(.05 + .22 * i, _tone(196 * 2 ** ([0, 7, 12, 16, 19, 16, 24, 19, 12, 7, 16][i] / 12), .6, .04, .4), .2) for i in range(11)], (.0, _swish(2.9, 90, 700), .5)])


def sketchrain():
    """Pen, brush, pen: sketches fly from him like leaves."""
    return _seq(2.8, [*[(.05 + .30 * i, _pen(.22, 16), .5) for i in range(9)], *[(.2 + .32 * i, _sheet(.3), .4) for i in range(8)]])


def potatocat():
    """The cloth comes off: a potato with whiskers. The cat turns away."""
    return _seq(2.4, [(.0, _swish(.4, 200, 1100), .7), (.5, _brass(392, .25), .6), (1.1, _tone(((0, 620), (.12, 760), (.45, 440)), .5, .04, .2), .32), (1.8, _hit(.05, 180, 700, 45), .5)])


def windowbells():
    """A window flies open, night caps, little bells, a bucket on a head."""
    return _seq(2.6, [*[(.05 + .28 * i, _wood(R.uniform(170, 260), 28), .5) for i in range(5)], *[(.2 + .14 * i, _bell(560 + 60 * (i % 3), .3), .25) for i in range(10)], (1.7, _pour(.7, 260, 1500), .7), (2.1, _bell(420, .4), .6)])


def enginerun():
    """A fire engine of brass, drawn by its own firemen."""
    return _seq(2.8, [*[(.05 + .17 * i, _hit(.05, 150, 700, 50), .6) for i in range(15)], *[(.1 + .34 * i, _bell(660, .4), .5) for i in range(7)], (.0, _swish(2.6, 300, 1100), .3)])


def sunjog():
    """The sunset jogs away over the hill on short legs."""
    return _seq(2.4, [*[(.05 + .17 * i, _tone(((0, 196 + 22 * (i % 2)), (.08, 294 + 22 * (i % 2))), .13, .01, .06), .4 - .014 * i) for i in range(13)], (1.8, _swish(.5, 250, 1000), .3)])


def popcornsky():
    """They sit down in a row and look; popcorn; a curtain goes aside."""
    return _seq(2.8, [*[(.05 + .16 * i, _hit(.08, 150, 600, 35), .5) for i in range(5)], *[(1.0 + .09 * i, _hit(.02, 600, 2000, 150), .4) for i in range(8)], (1.8, _swish(.9, 250, 1200), .6)])


def moonwipe():
    """A cloth squeaks over the cheek of the moon; still blue."""
    return _seq(2.4, [(.0, _creak(.25, 420, 520), .3), (.35, _creak(.25, 420, 520), .3), (.7, _creak(.25, 420, 520), .3), (1.2, _tone(((0, 247), (.5, 233)), 1.0, .1, .5), .28), (1.9, _drip(500), .4)])


def bouncersieve():
    """Red balls are caught and thrown aside, blue ones slip through."""
    return _seq(2.6, [*[(.05 + .16 * i, _hit(.05, 180, 900, 45), .6) for i in range(12)], *[(.12 + .22 * i, _tone(((0, 520), (.1, 780)), .13, .01, .06), .24) for i in range(10)]])


def grainrock():
    """A grain of sand as heavy as a rock; magnifier on magnifier on magnifier."""
    return _seq(2.6, [(.0, _creak(.5, 110, 160), .5), (.6, _boom(64, .5, 7), .8), *[(1.2 + .28 * i, _ping(700 + 120 * i, .3, 13), .35) for i in range(4)]])


def hairlog():
    """A hair lies like a felled tree; a hundred grains line up on it."""
    return _seq(2.8, [(.0, _creak(.4, 90, 70), .5), (.35, _boom(56, .9, 4), .9), *[(1.0 + .055 * i, _click(400 + 12 * i), .3) for i in range(28)]])


def screwshiver():
    """He shivers until his screws rattle; the thermometer sneezes."""
    return _seq(2.6, [*[(.05 + .05 * i, _click(R.uniform(520, 820)), .3) for i in range(30)], (1.8, _tone(((0, 520), (.2, 760)), .25, .05, .04), .3), (2.05, _swish(.3, 300, 1900), .8)])


def veilshade():
    """Balls of light fall on a shade of dust and bounce back softly."""
    return _seq(2.8, [*[(.05 + .16 * i, _tone(((0, 440 + 30 * (i % 5)), (.07, 660 + 30 * (i % 5))), .16, .008, .1), .24) for i in range(15)], (.0, _swish(2.7, 120, 500), .3)])


def fridgelight():
    """He laughs himself crooked; a fridge door; inside someone hums. The door closes again, slowly."""
    return _seq(3.0, [*[(.05 + .14 * i, _peep(330 + 40 * (i % 2)), .4) for i in range(6)], (1.0, _creak(.35, 200, 280), .4), (1.1, _hum(98, 1.3, .4), .5), (2.5, _hit(.1, 120, 600, 25), .7)])


def ashlanding():
    """A bow runs up on ash; a boot goes in up to the knee."""
    return _seq(2.6, [(.0, _pour(.7, 160, 900), .5), (.5, _swish(.8, 200, 1000), .7), (1.4, _hit(.12, 130, 600, 25), .7), (1.9, _tone(((0, 160), (.15, 90), (.3, 220)), .35, .02, .1), .5)])


def ashpour():
    """He lifts a stone: ash; a cap: ash; a drawer: it runs out of him."""
    return _seq(2.8, [(.0, _swish(.4, 200, 800), .4), (.5, _hit(.08, 140, 600, 35), .5), (1.0, _swish(.4, 200, 800), .4), (1.5, _creak(.2, 240, 280), .35), (1.7, _grit(1.0, 90, 500, 1800), .6)])


def dominoscholars():
    """On hands and knees: shuffle, shuffle, stop. And the others run into him."""
    return _seq(2.6, [*[(.05 + .20 * i, _swish(.18, 250, 900), .45) for i in range(7)], (1.55, _hit(.07, 150, 700, 40), .8), (1.72, _hit(.07, 150, 700, 40), .7), (1.89, _hit(.07, 150, 700, 40), .6), (2.2, _peep(700), .35)])


def curtaintrio():
    """Three curtains: a cardboard roar, a snap of teeth, a hero's horn."""
    return _seq(3.4, [(.0, _swish(.4, 250, 1200), .5), (.35, _tone(((0, 110), (.3, 147), (.7, 92)), .8, .05, .3), .6), (.35, _swish(.7, 120, 600), .5), (1.2, _swish(.4, 250, 1200), .5), (1.6, _click(420), 1.), (1.8, _click(420), 1.), (2.2, _swish(.4, 250, 1200), .5), (2.6, _brass(294, .2), .8), (2.8, _brass(392, .5), .9)])


def tinyhammock():
    """In a crack in the rock a hammock of silk; a very small hello."""
    return _seq(2.8, [(.0, _swish(1.0, 90, 400), .4), (.7, _creak(.3, 420, 460), .15), (1.3, _tone(((0, 660), (.12, 880)), .3, .02, .18), .3), (1.6, _tone(((0, 784), (.12, 988)), .4, .02, .25), .3)])


def pocketpages():
    """Pockets turned out; a trip book: page, page, page."""
    return _seq(2.6, [(.0, _swish(.25, 300, 1100), .5), (.3, _swish(.25, 300, 1100), .5), (.7, _hit(.06, 160, 700, 40), .5), *[(.95 + .22 * i, _sheet(.2), .6) for i in range(6)], (2.35, _peep(800), .25)])


def silkflight():
    """One silver thread on the hand of the air; far below, water."""
    return _seq(3.4, [(.0, _swish(3.3, 180, 800), .35), (.3, _tone(((0, 440), (1.2, 587), (2.4, 494)), 2.8, .7, 1.1), .20), (.9, _tone(((0, 294), (1.8, 392)), 2.3, .7, 1.0), .14)])


def domelift():
    """A dome of silver is lifted off a plate: nothing."""
    return _seq(2.4, [(.0, _ping(880, 1.0, 5), .4), (.05, _swish(.5, 250, 1000), .3), (1.1, _tone(((0, 294), (.3, 277), (.7, 220)), 1.0, .05, .5), .28)])


def grasswave():
    """One blade, then ten, then a whole wave of green comes out of the ash."""
    return _seq(3.0, [(.0, _tone(((0, 330), (.1, 494)), .25, .01, .12), .4), *[(.5 + 2.2 * (i / 36) ** .7, _tone(330 * 2 ** ([0, 2, 4, 7, 9, 12, 14, 16][i % 8] / 12), .14, .008, .09), .16) for i in range(36)], (.8, _swish(2.1, 250, 1100), .4)])


def coconutdance():
    """Palms pop up; birds land; one drums on a coconut."""
    return _seq(3.0, [*[(.05 + .12 * i, _tone(((0, 180), (.08, 420)), .12, .008, .05), .4) for i in range(6)], *[(.8 + .16 * i, _wood(240 if i % 4 else 170, 26), .6 if i % 2 == 0 else .4) for i in range(13)], *[(1.0 + .33 * i, _peep(880 + 90 * (i % 3)), .25) for i in range(6)]])


def tubboils():
    """A blissful bath; then the sea begins to boil round the tub, and the duck jumps."""
    return _seq(3.2, [(.0, _hum(((0, 220), (.4, 262), (.9, 247)), 1.1, .4), .5), *[(.7 + 2.3 * (i / 40) ** .6, _bub(), .4 + .012 * i) for i in range(40)], (1.6, _peep(560), .5), (2.1, _peep(600), .5), (2.6, _peep(640), .5)])


def islandborn():
    """A tip comes out of the water, breathes, opens its eyes: hic."""
    return _seq(3.2, [(.0, _pour(1.8, 140, 900), .7), (.2, _boom(44, 1.6, 2.2), .7), (1.7, _swish(.5, 150, 700), .5), (2.5, _tone(((0, 262), (.07, 440)), .14, .01, .06), .7), (2.55, _boom(98, .25, 14), .4)])


def stampbaby():
    """A stamp on a birth certificate; a rattle of pumice."""
    return _seq(2.6, [(.0, _swish(.3, 150, 700), .5), (.32, _boom(105, .3, 15), .9), *[(1.0 + .13 * i, _grit(.1, 110, 600, 2000), .9) for i in range(10)], (2.3, _peep(560), .35)])


def tinyword():
    """He breathes in, and in; everybody holds his ears; and then: peep. Plop."""
    return _seq(3.4, [(.0, _swish(1.4, 70, 500) * np.linspace(.2, 1.6, int(1.4 * SR)), .9), (.2, _tone(((0, 60), (1.2, 98)), 1.25, .4, .05), .5), (1.75, _peep(980), .8), (2.7, _drip(620), .8)])


def smokeschool():
    """Puff: a circle. Puff: a square. Puff. The needle writes along."""
    return _seq(3.0, [*[(.05 + .95 * i, _swish(.4, 200, 900), .6) for i in range(3)], *[(.05 + .95 * i, _tone(((0, 196), (.1, 294 + 40 * i)), .2, .02, .1), .35) for i in range(3)], *[(.5 + .95 * i, _pen(.35, 12), .4) for i in range(3)]])


def seacradle():
    """The sea rocks a cradle; a mobile turns; somebody hums."""
    return _seq(3.8, [(.0, _sea(3.7), .4), *[(.3 + .8 * i, _ping([784, 659, 587, 523][i], 1.0, 4), .22) for i in range(4)], (.4, _hum(((0, 196), (.9, 247), (1.9, 220), (2.8, 196)), 3.1, .4), .4)])


def newfare():
    """The water swells, bursts: somebody new, with a snorkel. Taxi!"""
    return _seq(3.0, [(.0, _tone(((0, 70), (.8, 130)), .85, .3, .05), .5), (.8, _pour(1.2, 200, 1500), .9), (.8, _boom(54, 1.0, 4), .9), (1.5, _jelly(150, .5), .6), (1.9, _bell(784), .6), (2.2, _bell(784), .5)])


def slowglobe():
    """A globe spins, spins, slows down; one pin."""
    return _seq(2.8, [*[(.02 + .035 * i + .0016 * i * i, _click(460), .35) for i in range(30)], (2.4, _wood(420, 40), .8), (2.42, _tone(((0, 660), (.1, 880)), .25, .01, .12), .25)])


def bearcup():
    """Far in the north: cups begin to dance; a bear puts a paw to his ear; snow slides off the roof."""
    return _seq(3.2, [(.0, _swish(3.0, 250, 900), .25), (.6, _roll(2.0, 46), .5), *[(.8 + .10 * i, _ping(R.uniform(820, 1150), .15, 20), .22) for i in range(13)], (2.0, _swish(.8, 120, 700), .7), (2.7, _hit(.12, 90, 400, 20), .7)])


def sheetover():
    """Whispering; a sheet is thrown over him: a table, nothing else; a vase."""
    return _seq(2.8, [*[(.05 + .16 * i, _swish(.14, 500, 1600), .25) for i in range(6)], (1.3, _swish(.5, 180, 1000), .8), (2.0, _wood(230, 22), .5), (2.3, _drip(500), .3)])


def satflashes():
    """Tourists in orbit: click, and click, and click."""
    return _seq(2.6, [*[(.10 + .42 * i, _click(560 + 50 * (i % 3)), .8) for i in range(6)], *[(.14 + .42 * i, _swish(.2, 500, 1500), .2) for i in range(6)], (.0, _tone(((0, 147), (2.4, 220)), 2.5, .6, .8), .2)])


def soundtraffic():
    """Rush hour of small sounds: a bell, a kettle, a laugh, a bird; a whistle on the roof."""
    return _seq(3.2, [(.1, _bell(700, .5), .4), (.5, _tone(((0, 780), (.5, 1040)), .6, .1, .15), .18), *[(1.0 + .12 * i, _peep(560 + 50 * (i % 2)), .3) for i in range(5)], (1.7, _tone(((0, 1100), (.08, 1320), (.16, 1080), (.26, 1380)), .32, .02, .1), .2), (2.3, _tone(((0, 960), (.3, 990)), .36, .02, .06), .25), (2.3, _swish(.8, 200, 900), .3)])


def leafwhisper():
    """The loudest sound of history whispers on a leaf; a thread answers like a string."""
    return _seq(3.4, [(.1, _swish(.5, 500, 1500), .28), (.7, _swish(.5, 500, 1500), .22), (1.2, _tone(587, 1.6, .02, 1.3), .22), (1.22, _tone(880, 1.3, .02, 1.1), .10), (2.4, _drip(640), .35)])


def billcarpet():
    """A bill of paper runs over the bonnet, over the deck, and does not end."""
    return _seq(3.0, [(.0, _pen(2.0, 24), .6), (.0, _sheet(.9), .5), (.9, _sheet(.9), .5), (2.1, _bell(660, .6), .7), (2.5, _wood(520, 44), .5)])


def iceship():
    """A ship of ice comes out of the mist, groans, and yawns."""
    return _seq(4.2, [(.0, _sea(4.0), .5), (.3, _creak(1.0, 62, 85), .6), (1.4, _creak(.7, 95, 70), .5), (2.3, _brass(98, 1.4, .6), .9), (2.35, _tone(((0, 147), (.7, 196), (1.4, 131)), 1.5, .3, .5), .25), (.8, _ping(1046, .8, 6), .14), (1.9, _ping(1175, .8, 6), .12)])


NEW = {f.__name__: f for f in (
    taxisink, mirroreye, bellytouch, drumstairs, shellpay, bigcard, islandclick, taxistart, theword, shiplift, earspressed, logpen, nailears, bandageband, cushionshot, sandlimit, abacusbar,
    glasswall, airbrake, queuepush, hathop, paperboatpass, clawthrough, sealletter, oldtaxi, pitchdash, beltclicks, eveningcanal, gassnore, pipeworks, needlesnore, cobblewave, needlewake, jetrace,
    cafebells, canalsinks, blackwater, seaheave, starsout, tenfloors, stillposts, lampsea, capoff, foldlamp, firstlight, mapsnap, hourhand, beachalarm, toycannon, tapesnap, eargate, shoutacross,
    recordcloth, deflate, stethoscope, downsteps, hideseek, cupboardticks, threejumps, streetsnores, wavecloth, fiftyflags, gearbath, thirtyways, eightwheels, pebblering, ribbonmelon, purseclose,
    nosedive, llamachew, bumperkiss, twomelt, earwhisper, roadribbon, teahiss, pendulum, plumpwater, outlinefall, divingbell, balloonmount, capnest, carousel, pigeonturn, cloudstairs, cupclimb,
    goldseeds, teabageyes, sevenpegs, emptycase, seedrise, nailboard, slowslippers, dustsneeze, skyladder, sunsetdrawers, bigbrush, madsky, sketchrain, potatocat, windowbells, enginerun, sunjog,
    popcornsky, moonwipe, bouncersieve, grainrock, hairlog, screwshiver, veilshade, fridgelight, ashlanding, ashpour, dominoscholars, curtaintrio, tinyhammock, pocketpages, silkflight, domelift,
    grasswave, coconutdance, tubboils, islandborn, stampbaby, tinyword, smokeschool, seacradle, newfare, slowglobe, bearcup, sheetover, satflashes, soundtraffic, leafwhisper, billcarpet, iceship)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("taxisink", .05, 0), ("mirroreye", w(1) - .15, 0), ("bellytouch", w(2) - .15, 0), ("drumstairs", w(3) - .15, 0), ("shellpay", w(4) - .15, 0),
             ("bigcard", w(5) - .15, 0), ("islandclick", w(6) - .15, 0), ("taxistart", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("theword", w(8) - .15, 0)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("shiplift", .05, 0), ("earspressed", w(1) - .15, 0), ("logpen", w(2) - .15, 0), ("nailears", w(3) - .15, 0), ("bandageband", w(4) - .15, 0),
             ("cushionshot", w(5) - .15, 0), ("sandlimit", w(6) - .15, 0), ("abacusbar", w(7) - .15, 0), ("glasswall", w(8) - .15, 0)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("airbrake", .05, 0), ("queuepush", w(1) - .15, 0), ("hathop", w(2) - .15, 0), ("paperboatpass", w(3) - .15, 0), ("clawthrough", w(4) - .15, 0),
             ("sealletter", w(5) - .15, 0), ("oldtaxi", w(6) - .15, 0), ("pitchdash", w(7) - .15, 0), ("beltclicks", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("eveningcanal", .05, 0), ("gassnore", w(1) - .15, 0), ("pipeworks", w(2) - .15, 0), ("needlesnore", w(3) - .15, 0), ("cobblewave", w(4) - .15, 0),
             ("needlewake", w(5) - .15, 0), ("jetrace", w(6) - .15, 0), ("cafebells", w(7) - .15, 0), ("canalsinks", w(8) - .15, 0)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("blackwater", .05, 0), ("seaheave", w(1) - .15, 0), ("starsout", w(2) - .15, 0), ("tenfloors", w(3) - .15, 0), ("stillposts", w(4) - .15, 0),
             ("lampsea", w(5) - .15, 0), ("capoff", w(6) - .15, 0), ("foldlamp", w(7) - .15, 0), ("firstlight", w(8) - .15, 0)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("mapsnap", .05, 0), ("hourhand", w(1) - .15, 0), ("beachalarm", w(2) - .15, 0), ("toycannon", w(3) - .15, 0), ("tapesnap", w(4) - .15, 0),
             ("eargate", w(5) - .15, 0), ("shoutacross", w(6) - .15, 0), ("recordcloth", w(7) - .15, 0), ("deflate", w(8) - .15, 0)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("stethoscope", .05, 0), ("downsteps", w(1) - .15, 0), ("hideseek", w(2) - .15, 0), ("cupboardticks", w(3) - .15, 0), ("threejumps", w(4) - .15, 0),
             ("streetsnores", w(5) - .15, 0), ("wavecloth", w(6) - .15, 0), ("fiftyflags", w(7) - .15, 0), ("gearbath", w(8) - .15, 0)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("thirtyways", .05, 0), ("eightwheels", w(1) - .15, 0), ("pebblering", w(2) - .15, 0), ("ribbonmelon", w(3) - .15, 0), ("purseclose", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("nosedive", w(5) - .15, 0), ("llamachew", w(6) - .15, 0), ("bumperkiss", w(7) - .15, 0), ("twomelt", w(8) - .15, 0)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("earwhisper", .05, 0), ("roadribbon", w(1) - .15, 0), ("teahiss", w(2) - .15, 0), ("pendulum", w(3) - .15, 0), ("plumpwater", w(4) - .15, 0),
             ("outlinefall", w(5) - .15, 0), ("divingbell", w(6) - .15, 0), ("balloonmount", w(7) - .15, 0), ("capnest", w(8) - .15, 0)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("carousel", .05, 0), ("pigeonturn", w(1) - .15, 0), ("cloudstairs", w(2) - .15, 0), ("cupclimb", w(3) - .15, 0), ("goldseeds", w(4) - .15, 0),
             ("teabageyes", w(5) - .15, 0), ("sevenpegs", w(6) - .15, 0), ("emptycase", w(7) - .15, 0), ("seedrise", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("nailboard", .05, 0), ("slowslippers", w(1) - .15, 0), ("dustsneeze", w(2) - .15, 0), ("skyladder", w(3) - .15, 0), ("sunsetdrawers", w(4) - .15, 0),
             ("bigbrush", w(5) - .15, 0), ("madsky", w(6) - .15, 0), ("sting", w(6, -1), -10), ("sketchrain", w(7) - .15, 0), ("potatocat", w(8) - .15, 0)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("windowbells", .05, 0), ("enginerun", w(1) - .15, 0), ("sunjog", w(2) - .15, 0), ("popcornsky", w(3) - .15, 0), ("moonwipe", w(4) - .15, 0),
             ("bouncersieve", w(5) - .15, 0), ("grainrock", w(6) - .15, 0), ("hairlog", w(7) - .15, 0), ("screwshiver", w(8) - .15, 0)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("veilshade", .05, 0), ("fridgelight", w(1) - .15, 0), ("ashlanding", w(2) - .15, 0), ("ashpour", w(3) - .15, 0), ("dominoscholars", w(4) - .15, 0),
             ("curtaintrio", w(5) - .15, 0), ("tinyhammock", w(6) - .15, 0), ("pocketpages", w(7) - .15, 0), ("silkflight", w(8) - .15, 0)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("domelift", .05, 0), ("grasswave", w(1) - .15, 0), ("coconutdance", w(2) - .15, 0), ("sting", w(2, -1), -10), ("tubboils", w(3) - .15, 0),
             ("islandborn", w(4) - .15, 0), ("stampbaby", w(5) - .15, 0), ("tinyword", w(6) - .15, 0), ("smokeschool", w(7) - .15, 0), ("seacradle", w(8) - .15, 0)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("newfare", .05, 0), ("slowglobe", w(1) - .15, 0), ("bearcup", w(2) - .15, 0), ("sheetover", w(3) - .15, 0), ("satflashes", w(4) - .15, 0),
             ("soundtraffic", w(5) - .15, 0), ("leafwhisper", w(6) - .15, 0), ("billcarpet", w(7) - .15, 0), ("iceship", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"s{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
