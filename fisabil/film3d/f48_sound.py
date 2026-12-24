"""Story sounds of film 48, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A sea that shines by itself: its light has a sound of its own (_glow: three soft tones that swell like breath), heard small in a bucket, wide over the sea, and going out at dawn.
Water, tin, paper, needles of electric meters; a crow at the very end.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 47."""
import numpy as np
import sfx as FX
import f47_sound                                                   # registers the sounds of films 5 to 47 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _flap, _plop
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f44_sound import _jelly, _prop, _bell, _pen, _sea, _gulp, _roll
from f46_sound import _swish, _ping, _clap, _drum, _ooh, _paws, _tarr, _heart, _spr
from f45_sound import _ice, _shat, _crk, _teeth, _bee, _cric, _steam, _motor
from f32_sound import _noise, _add, _t, _z, _hit, moves, _creak, _boom
from f32_sound import _ping as _one

SR = FX.SR
R = np.random.default_rng(48000)
sin, pi = np.sin, np.pi


def _glow(d=2., k=1., a=.5):
    """The light of the sea: three soft tones, one after another, that swell and sink like breath."""
    x = _z(d + .6)
    for i, f in enumerate((196, 294, 392)):
        _add(x, .16 * d * i, _tone(((0, f * k), (d, f * k * 1.003)), d * (1 - .16 * i), .35 * d, .4 * d), a / (1 + .4 * i))
    return x


def _needle(n=4, a=.5):
    """An electric meter whose needle strikes the stop."""
    x = _z(.13 * n + .4)
    for i in range(n):
        _add(x, .13 * i, _click(430 + 30 * (i % 2)), a)
    return x


def _tin(f=310, a=.6):
    """A tin bucket is touched."""
    x = _z(.8)
    _add(x, 0, _bell(f, .6), a)
    _add(x, 0, _hit(.06, 120, 700, 36), a)
    return x


def _caw(a=.5, f=300):
    """A crow, round and not harsh."""
    x = _z(.5)
    for q, g in ((1, .5), (1.5, .28), (2.02, .18)):
        _add(x, 0, _tone(((0, f * q), (.08, f * q * 1.12), (.3, f * q * .82)), .32, .03, .12), a * g)
    _add(x, .02, _grit(.26, 60, 500, 1500), a * .3)
    return x


def meterlamp():
    """A lamp on the sea; a needle strikes the stop."""
    return _seq(3.6, [(.0, _sea(3.2), .5), (.4, _glow(2.6), .6), (1.2, _needle(6), .5), (2.3, _creak(.4, 170, 210), .25)])


def switchhunt():
    """Click here, click there: it stays bright."""
    return _seq(3.4, [(.0, _click(520), .7), (.5, _click(480), .7), (1.0, _click(540), .7), (1.5, _glow(1.4), .6), (2.5, _hit(.1, 90, 420, 24), .5)])


def nobodyshore():
    """A torch sweeps an empty horizon."""
    return _seq(3.4, [(.0, _swish(1.3, 120, 600), .4), (1.4, _swish(1.3, 600, 120), .4), (.4, _sea(2.6), .4), (2.4, _peep(520), .3)])


def capstring():
    """A cap too tight; a whistle; stop, everybody."""
    return _seq(3.4, [(.1, _spr(240, .4), .5), (.7, _tone(((0, 880), (.1, 990), (.5, 880)), .55, .03, .1), .16), (1.4, _wood(220, 20), .7), (1.8, _wood(200, 20), .7), (2.4, _ooh(175, .7), .4)])


def sackoflight():
    """A sack over the shoulder; drops of light on tiptoe."""
    return _seq(3.6, [*[(.1 + .38 * i, _hit(.05, 110, 520, 34), .4) for i in range(6)], *[(.3 + .38 * i, _ping([523, 659, 587][i % 3], .5, 8), .25) for i in range(6)], (2.7, _plop(230), .4)])


def milkpour():
    """A jug as large as a cloud; the sea turns white."""
    return _seq(3.8, [(.0, _pour(2.6, 200, 900), .6), (.6, _glow(2.4), .6), (2.7, _plop(140), .6)])


def billunrolls():
    """A bill rolls out over the sea."""
    return _seq(3.6, [(.0, _roll(1.2, 80), .4), *[(.1 + .15 * i, _sheet(.2), .45) for i in range(12)], (2.4, _pen(.4), .6), (2.9, _hit(.12, 80, 380, 20), .6)])


def whopaysit():
    """A coin dropped into the sea: plop."""
    return _seq(3.2, [(.1, _ping(880, .5, 8), .3), (.6, _plop(260), .7), (1.0, _glow(1.2, 1.5), .4), (2.2, _tone(((0, 262), (.4, 220)), .5, .05, .2), .25)])


def fishwithnapkin():
    """A fish looks out: it was not me."""
    return _seq(3.2, [(.0, _plop(200), .7), (.3, _bub(), .5), (1.2, _tone(((0, 330), (.2, 440), (.5, 330)), .6, .05, .2), .25), (2.3, _plop(170), .7)])


def sevensailors():
    """Ropes, a sail, seven at once."""
    return _seq(3.8, [(.0, _creak(.7, 120, 150), .5), (.6, _flap(), .6), (1.2, _sea(2.4), .5), *[(1.4 + .14 * i, _wood(240 + 16 * i, 24), .35) for i in range(7)]])


def whatthen():
    """A telescope pulled out, and out, and out."""
    return _seq(3.2, [*[(.0 + .4 * i, _click(400 + 60 * i), .6) for i in range(5)], (2.2, _spr(260, .5), .4)])


def suddenlight():
    """Black water; and then, all at once."""
    return _seq(4.0, [(.0, _hum(((0, 73), (1.4, 73)), 1.6, .4), .4), (1.4, _boom(65, .5, 2.6), .6), (1.5, _glow(2.2, 1.), .9), (2.2, _ooh(196, 1.1), .5)])


def screaminchest():
    """A scream shut in a chest."""
    return _seq(3.2, [(.0, _tone(((0, 392), (.2, 784), (.7, 740)), .8, .03, .1), .18), (.8, _wood(120, 12), .9), (1.0, _tone(((0, 370), (.8, 330)), .9, .02, .3), .08), (2.2, _creak(.4, 240, 280), .4)])


def captainlog():
    """A lamp swings; a pen; the hour written down."""
    return _seq(3.8, [(.0, _creak(.5, 180, 160), .3), (.4, _pen(1.3), .7), (2.0, _tock(480), .5), (2.4, _tock(440), .5), (2.9, _sheet(.35), .5)])


def sailsheadover():
    """The stars below, the sea above."""
    return _seq(3.6, [(.0, _swish(1.2, 160, 800), .4), (.7, _tone(((0, 330), (1.4, 165)), 1.6, .1, .5), .25), (2.0, _ping([784, 659, 523], 1.1, 4), .35)])


def eighthours():
    """A clock runs round eight times."""
    return _seq(3.8, [*[(.0 + .19 * i, _tock(520 if i % 2 else 460), .4) for i in range(14)], (2.8, _bell(392, 1.), .5)])


def eightbills():
    """Bill on bill: a stamp eight times."""
    return _seq(3.6, [*[(.1 + .32 * i, _hit(.10, 85, 420, 22), .6) for i in range(8)], *[(.2 + .32 * i, _sheet(.18), .35) for i in range(8)]])


def nowire():
    """A dive for the wire: only a weed comes up."""
    return _seq(3.6, [(.0, _plop(150), .8), (.3, _bub(), .5), (.9, _bub(), .4), (1.7, _creak(.5, 150, 230), .4), (2.5, _spr(200, .5), .6)])


def yellowflag():
    """A megaphone; an echo; a flag."""
    return _seq(3.2, [(.0, _brass(196, .4), .5), (.8, _brass(196, .3), .25), (1.4, _brass(196, .25), .12), (2.0, _flap(), .6), (2.4, _flap(), .5)])


def ropebucket():
    """A bucket goes down on a rope, and comes up full."""
    return _seq(3.8, [(.0, _roll(.8, 70), .4), (.9, _tin(290), .6), (1.1, _plop(160), .8), (1.8, _creak(.8, 130, 180), .4), (2.7, _glow(.9, 1.5), .5)])


def insidebucket():
    """Out of the bucket one looks up."""
    return _seq(3.0, [(.0, _tin(260), .5), (.5, _bub(), .4), (1.1, _glow(1.4, 1.5), .5), (2.2, _tone(((0, 294), (.3, 392)), .4, .04, .15), .25)])


def grainsoflight():
    """Small lights, one by one."""
    return _seq(3.4, [*[(.05 + .15 * i, _ping([523, 659, 587, 784, 698][i % 5], .5, 8), .22) for i in range(18)], (2.6, _tin(330), .35)])


def spoonstir():
    """A spoon goes round in tin."""
    return _seq(3.4, [*[(.0 + .36 * i, _tin(300 + 12 * (i % 3)), .45) for i in range(7)], (.0, _swish(2.4, 200, 700), .4), (2.7, _tone(((0, 392), (.5, 247)), .6, .05, .3), .25)])


def lightfades():
    """The light in the bucket goes out."""
    return _seq(3.4, [(.0, _glow(1.6, 1.5), .5), (1.2, _tone(((0, 294), (1.3, 147)), 1.6, .1, .8), .35), (2.6, _click(420), .5)])


def shakemachine():
    """A shaking machine on four springs."""
    return _seq(3.4, [*[(.0 + .13 * i, _spr(150 + 30 * (i % 4), .3), .35) for i in range(16)], (.0, _motor(2.2, 50, 62), .4), (2.6, _bell(523, .8), .5)])


def otherway():
    """A pool at the shore: a shimmer; the bucket: another."""
    return _seq(3.6, [(.0, _pour(.8, 260, 1000), .4), (.9, _ping([659, 784], .7, 6), .3), (1.6, _tin(290), .4), (2.0, _glow(1.3, 1.5), .5)])


def nospoons():
    """A sign is nailed up; a spoon flies."""
    return _seq(3.4, [(.0, _wood(260, 24), .8), (.35, _wood(280, 24), .8), (.7, _wood(300, 24), .8), (1.4, _swish(.6, 250, 1200), .5), (2.1, _plop(180), .6), (2.5, _bell(660, .5), .25)])


def wheeloflamps():
    """A wheel of suspects; it clicks to a stop."""
    return _seq(3.8, [*[(.0 + .07 * i + .006 * i * i, _click(480), .45) for i in range(17)], (3.0, _bell(523, .9), .5)])


def touchblink():
    """A finger: a flash; a finger: a flash."""
    return _seq(3.2, [(.1, _plop(300), .5), (.2, _ping(784, .4, 7), .5), (1.0, _plop(280), .5), (1.1, _ping(659, .4, 7), .5), (1.9, _plop(320), .5), (2.0, _ping(880, .4, 7), .5)])


def carkeys():
    """Keys; a chirp; two lamps wink."""
    return _seq(3.0, [(.0, _grit(.4, 36, 500, 1800), .4), (.6, _peep(780), .5), (.8, _peep(980), .5), (1.5, _wood(130, 12), .7), (2.1, _motor(.7, 44, 60), .4)])


def startleflash():
    """A shoal startles: a wave of sparks."""
    return _seq(3.4, [(.0, _hit(.14, 85, 600, 18), .7), (.1, _swish(.9, 300, 1400), .6), *[(.2 + .07 * i, _ping([523, 587, 659, 784, 880][i % 5], .4, 9), .25) for i in range(20)]])


def stairslamps():
    """A stair whose lamps go on under the feet."""
    return _seq(3.4, [*[(.05 + .42 * i, _wood(190 + 16 * i, 20), .5) for i in range(6)], *[(.10 + .42 * i, _bell(330 * 2 ** (i * 2 / 12), .8), .3) for i in range(6)]])


def hourslong():
    """No wink: the same light, for hours."""
    return _seq(4.0, [(.0, _glow(3.2), .9), (1.0, _tock(420), .3), (2.0, _tock(420), .3), (3.0, _tock(420), .3)])


def lawbreaker():
    """Hands on hips; a fine is written; it sticks."""
    return _seq(3.2, [(.0, _brass(175, .4), .4), (.6, _pen(.9), .7), (1.7, _sheet(.3), .6), (2.2, _plop(260), .5)])


def bigticket():
    """Hanging on a page above the sea."""
    return _seq(3.4, [(.0, _sheet(.5), .6), (.6, _creak(.8, 200, 260), .4), (1.7, _flap(), .5), (2.4, _swish(.4, 700, 180), .4)])


def sorrysea():
    """Sorry, says he; the sea answers with a wave."""
    return _seq(3.6, [(.0, _tone(((0, 294), (.5, 220)), .7, .08, .3), .3), (1.0, _sea(1.8), .7), (2.0, _glow(1.2), .6), (3.0, _plop(190), .4)])


def inkysky():
    """A pen writes the night on the sky."""
    return _seq(3.8, [(.0, _pen(1.2), .5), (.9, _swish(.9, 180, 700), .3), (1.8, _pen(.8), .5), (2.4, _hum(((0, 82), (1., 82)), 1.2, .4), .4)])


def debtledger():
    """A ledger with a tail; a small shriek."""
    return _seq(3.4, [(.0, _hit(.15, 70, 380, 16), .8), (.6, _sheet(.4), .5), (1.1, _sheet(.4), .5), (1.9, _tone(((0, 523), (.2, 740)), .35, .02, .1), .18), (2.5, _needle(4), .4)])


def jugsail():
    """A jug sails past; its lid nods."""
    return _seq(3.6, [(.0, _sea(3.0), .5), (.5, _ice(620, .5), .4), (1.4, _ice(660, .5), .4), (2.2, _pour(.8, 220, 900), .5)])


def biscuitdip():
    """A biscuit large as a door: dip; it breaks."""
    return _seq(3.6, [(.0, _creak(.5, 130, 110), .4), (.6, _plop(120), .9), (1.4, _bub(), .4), (2.0, _crunch(), .7), (2.4, _plop(130), .8)])


def submarinebow():
    """Rivets, a hatch; an old gentleman of brass."""
    return _seq(3.8, [(.0, _motor(1.6, 40, 46), .5), (.8, _bub(), .5), (1.7, _creak(.5, 150, 200), .5), (2.4, _bell(262, 1.1), .5), (3.0, _wood(180, 16), .5)])


def breakfastsea():
    """A spoon, a napkin, a sea for breakfast."""
    return _seq(3.2, [(.0, _tin(520), .4), (.5, _swish(.4, 250, 1000), .5), (1.1, _tin(560), .4), (1.7, _gulp(), .7), (2.4, _ooh(220, .5), .4)])


def captainwalks():
    """Boots on planks; a rail; quiet."""
    return _seq(3.6, [*[(.0 + .42 * i, _wood(140, 14), .6) for i in range(5)], (2.2, _creak(.6, 140, 120), .4), (2.6, _sea(1.0), .4)])


def nobodybelieves():
    """Doors: one, two, three; shut."""
    return _seq(3.4, [(.0, _wood(120, 11), .9), (.5, _wood(130, 11), .9), (1.0, _wood(140, 11), .9), (1.9, _creak(.5, 230, 180), .4), (2.6, _hit(.1, 80, 360, 22), .6)])


def eyefromabove():
    """High over the sea a big eye opens."""
    return _seq(3.8, [(.0, _swish(1.4, 120, 500), .4), (1.2, _creak(.5, 280, 340), .3), (1.9, _bell(392, 1.2), .5), (2.1, _glow(1.2, .75), .6)])


def satyawns():
    """High above the crumbs of the cities: a yawn, an eye."""
    return _seq(3.8, [(.0, _ooh(147, 1.1), .4), (1.2, _creak(.4, 300, 360), .3), (1.8, _ping([523, 784], 1.2, 4), .35), (2.6, _glow(.9), .5)])


def cakethief():
    """A cold cupboard hums; a bite; somebody looks."""
    return _seq(3.4, [(.0, _hum(((0, 98), (2.4, 98)), 2.6, .4), .4), (.6, _crunch(), .4), (1.1, _gulp(), .5), (2.0, _tone(((0, 330), (.3, 233)), .4, .03, .2), .3), (2.6, _plop(200), .4)])


def sunteacosy():
    """Wool over the sun, once, twice, three times."""
    return _seq(3.6, [(.0, _swish(.6, 220, 900), .6), (.8, _swish(.6, 200, 800), .6), (1.6, _swish(.6, 180, 700), .6), (2.6, _ping(784, 1.0, 5), .35)])


def roofride():
    """Over the roofs on a satellite; a cat."""
    return _seq(3.4, [(.0, _prop(1.8, 14, 18), .3), (.6, _swish(.9, 200, 900), .4), (1.7, _tone(((0, 440), (.2, 587), (.5, 440)), .6, .05, .2), .16), (2.5, _click(520), .5)])


def darkroomline():
    """Ladders on wheels; pictures on a line."""
    return _seq(3.6, [(.0, _roll(1.4, 64), .5), *[(.3 + .3 * i, _click(560 - 20 * i), .4) for i in range(7)], (2.4, _sheet(.3), .5), (2.8, _roll(.6, 70), .4)])


def drumroof():
    """A drum, higher and higher; the lamp."""
    return _seq(3.4, [*[(.0 + .055 * i, _hit(.05, 95, 460, 30), .22 + .012 * i) for i in range(30)], (1.9, _spr(180, .6), .6), (2.4, _ice(560, .5), .6)])


def threeplates():
    """A plate out of the tray, three times."""
    return _seq(3.8, [*[(.0 + 1.05 * i, _pour(.4, 300, 1200), .5) for i in range(3)], *[(.55 + 1.05 * i, _ping([523, 587, 698][i], .9, 5), .4) for i in range(3)], (3.2, _clap(.4, 10), .3)])


def clapmachine():
    """Six hands clap; a barrel gives way."""
    return _seq(3.6, [(.0, _clap(2.2), .8), (.2, _motor(2.0, 40, 52), .3), (2.4, _crunch(), .7), (2.6, _hit(.16, 70, 380, 16), .7), (3.0, _clap(.5), .5)])


def feltsea():
    """The light runs over a carpet, up the wall."""
    return _seq(3.6, [(.0, _plop(210), .6), (.4, _glow(2.6), .8), (.6, _swish(2.2, 140, 700), .4)])


def shadowmonster():
    """A monster on the wall! it has two claws."""
    return _seq(3.4, [(.0, _boom(55, .6, 2.4), .7), (.7, _ooh(131, .9), .5), (2.0, _click(520), .5), (2.4, _tone(((0, 392), (.3, 262)), .4, .03, .2), .25)])


def biglensdown():
    """A tube lets itself down."""
    return _seq(3.4, [(.0, _motor(1.6, 56, 40), .4), (.2, _creak(1.0, 170, 120), .4), (1.8, _click(440), .7), (2.3, _ping(659, .9, 6), .35)])


def grainlens():
    """One grain of rice; a crowd on it."""
    return _seq(3.4, [(.0, _wood(420, 32), .4), (.6, _swish(.6, 180, 700), .4), *[(1.2 + .12 * i, _hit(.04, 170, 700, 44), .3) for i in range(12)]])


def selflight():
    """One of them glows; applause of the small."""
    return _seq(3.4, [(.0, _drum(.7), .5), (.8, _glow(1.6, 2.), .6), (1.6, _clap(1.2, 20), .35)])


def buttonclimb():
    """A switch as high as a tree; a hop; click."""
    return _seq(3.6, [*[(.0 + .3 * i, _hit(.07, 120 + 18 * i, 600, 30), .45) for i in range(6)], (2.0, _spr(220, .5), .5), (2.6, _click(380), .9), (2.7, _glow(.6, 1.5), .4)])


def kitcheninside():
    """A kitchen in a cell: a pan, oil, a drop, light."""
    return _seq(3.6, [(.0, _bub(), .6), (.4, _bub(), .5), (.9, _ice(560, .4), .4), (1.4, _plop(260), .6), (2.0, _glow(1.2, 1.5), .7)])


def saltshaker():
    """A shaker with a sea in it; it never ends."""
    return _seq(3.6, [(.0, _grit(.35, 46, 500, 1700), .5), (.5, _grit(.35, 46, 500, 1700), .5), (1.0, _grit(.35, 46, 500, 1700), .5), (1.6, _pour(1.4, 400, 1500), .4)])


def rowsdune():
    """Rows and rows up the hill."""
    return _seq(3.6, [(.0, _pour(2.4, 300, 1300), .4), (.8, _glow(2.0), .5), (2.6, _swish(.6, 160, 600), .4)])


def hugebook():
    """A book as large as a hut falls on him."""
    return _seq(3.4, [(.0, _creak(.6, 120, 100), .4), (.8, _hit(.25, 50, 420, 11), 1.), (1.2, _sheet(.5), .5), (2.0, _tone(((0, 294), (.4, 196)), .5, .04, .25), .3), (2.6, _wood(260, 24), .4)])


def longpunch():
    """A tape of cards; a needle; nobody there."""
    return _seq(3.4, [*[(.0 + .12 * i, _click(400 + 40 * (i % 3)), .35) for i in range(15)], (2.2, _flap(), .5), (2.7, _peep(500), .3)])


def alonebeam():
    """One, with a tiny torch: hello?"""
    return _seq(3.6, [(.0, _hum(((0, 98), (2.6, 98)), 2.8, .5), .4), (.8, _tone(((0, 494), (.3, 587)), .5, .06, .2), .2), (2.0, _tone(((0, 494), (.3, 587)), .5, .06, .2), .1), (2.8, _bub(), .3)])


def weedshy():
    """Flowers; she goes behind the weed."""
    return _seq(3.2, [(.0, _swish(.3, 250, 1000), .4), (.4, _tarr(), .4), (1.3, _creak(.3, 220, 280), .3), (1.8, _swish(.5, 300, 1200), .5), (2.5, _plop(260), .4)])


def postcups():
    """A small letter, and one more, and one more."""
    return _seq(3.6, [*[(.0 + .33 * i, _sheet(.18), .4) for i in range(9)], *[(.12 + .33 * i, _wood(300 + 20 * (i % 4), 26), .35) for i in range(9)]])


def shutterask():
    """A shutter flies open: is anybody there?"""
    return _seq(3.2, [(.0, _wood(170, 14), .8), (.1, _wood(190, 14), .8), (.8, _tone(((0, 330), (.4, 494)), .6, .05, .2), .3), (2.0, _wood(170, 14), .8), (2.2, _wood(200, 14), .6)])


def letterfill():
    """Letters fill the water: here! here!"""
    return _seq(3.8, [*[(.0 + .11 * i, _sheet(.15), .3) for i in range(22)], *[(.6 + .22 * i, _ping([523, 587, 659, 698, 784][i % 5], .5, 7), .3) for i in range(12)]])


def bubblecrowd():
    """One becomes two, two become a crowd."""
    return _seq(3.6, [*[(.05 + 1.9 * (1 - .9 ** i), _plop(200 + 14 * i), .5) for i in range(16)], (2.2, _bub(), .5), (2.7, _ooh(262, .6), .35)])


def batonthree():
    """A baton on wood: one, two."""
    return _seq(3.8, [(.1, _wood(420, 30), .8), (.5, _wood(420, 30), .8), (1.2, _drum(1.2), .5), (2.5, _swish(.3, 250, 1100), .5), (2.9, _hum(((0, 131), (.7, 147)), .8, .5), .4)])


def threeandlight():
    """Three: and all of them at once."""
    return _seq(4.4, [(.0, _boom(65, .5, 2.4), .8), (.1, _glow(3.2), 1.), (.15, _glow(2.6, 2.), .4), (.5, _clap(1.8), .6), *[(.6 + .11 * i, _ping([523, 659, 784, 1047][i % 4], .6, 7), .25) for i in range(16)]])


def goldscales():
    """Light on one pan, bread on the other."""
    return _seq(3.4, [(.0, _creak(.8, 150, 180), .4), (.8, _glow(1.2, 1.5), .5), (1.6, _bell(440, .8), .4), (2.4, _creak(.5, 180, 150), .4)])


def silvercover():
    """A curtain; a silver cover is lifted."""
    return _seq(3.4, [(.0, _swish(.8, 200, 900), .5), (.8, _drum(.7), .5), (1.6, _ice(520, .9), .5), (1.8, _tarr(), .6), (2.6, _glow(.7, 1.5), .4)])


def laughroll():
    """He laughs before the joke; he rolls away."""
    return _seq(3.6, [*[(.0 + .22 * i, _ooh(262 - 10 * (i % 2), .18), .5) for i in range(7)], (.9, _roll(1.4, 58), .5), (2.6, _hit(.12, 85, 420, 20), .6), (3.0, _ooh(247, .2), .4)])


def neonsign():
    """A sign buzzes on; a small ladder."""
    return _seq(3.4, [(.0, _bee(.5, 110, .3), .4), (.7, _bee(.3, 110, .3), .4), (1.1, _glow(1.8, 1.), .7), (2.3, _bub(), .4), (2.7, _wood(240, 20), .4)])


def waiterlist():
    """A waiter lists what there is; a pen waits."""
    return _seq(3.4, [(.0, _bell(784, .7), .4), (.5, _pen(.7), .6), (1.4, _sheet(.3), .5), (1.9, _pen(.5), .6), (2.7, _plop(230), .4)])


def politegulp():
    """Welcome! gulp. A hiccup of light."""
    return _seq(3.4, [(.0, _bell(587, .7), .4), (.7, _tone(((0, 330), (.2, 392)), .4, .04, .15), .3), (1.4, _gulp(), 1.), (2.1, _swish(.3, 250, 900), .4), (2.7, _plop(300), .5), (2.75, _ping([659, 880], .6, 7), .35)])


def panwall():
    """A wall of pans; an eye at the window."""
    return _seq(3.6, [*[(.05 + .14 * i, _ice(420 + 30 * (i % 6), .4), .35) for i in range(12)], (1.9, _roll(.4, 90), .5), (2.4, _boom(60, .4, 2.6), .5), (2.9, _tone(((0, 294), (.3, 392)), .4, .04, .2), .2)])


def bellyparlour():
    """A cup, a sofa, a warm hum."""
    return _seq(3.8, [(.0, _heart(), .5), (1.0, _heart(), .5), (2.0, _heart(), .5), (.5, _ice(760, .4), .35), (1.4, _spr(150, .4), .3), (2.6, _gulp(), .4)])


def boardsdoor():
    """Three boards, nine nails, a cook's hat."""
    return _seq(3.6, [*[(.0 + .19 * i, _wood(230 + 30 * (i % 3), 20), .7) for i in range(9)], (2.0, _swish(.6, 250, 1000), .5), (2.9, _plop(180), .5)])


def nineteen85():
    """A ship's horn, steam, a bow through light."""
    return _seq(4.2, [(.0, _brass(110, 1.1), .7), (.9, _steam(1.0), .4), (1.4, _sea(2.4), .7), (2.6, _glow(1.2), .6)])


def pressbill():
    """A press that prints fines until it smokes."""
    return _seq(3.6, [*[(.0 + .24 * i, _hit(.12, 70, 420, 18), .55) for i in range(9)], (.0, _motor(2.2, 54, 70), .4), (2.5, _steam(.7), .5), (3.0, _spr(170, .5), .5)])


def fortywindows():
    """Forty years go by in lamps and radios."""
    return _seq(3.8, [*[(.0 + .38 * i, _click(420 + 24 * i), .5) for i in range(8)], *[(.1 + .38 * i, _tone(((0, 262 + 24 * i), (.2, 262 + 24 * i)), .25, .04, .1), .18) for i in range(8)], (3.1, _bell(440, .8), .4)])


def netteapot():
    """The net comes up: a teapot."""
    return _seq(3.6, [(.0, _creak(1.0, 110, 170), .5), (1.0, _pour(.8, 240, 1000), .5), (1.7, _ice(480, .6), .7), (2.3, _tone(((0, 330), (.4, 247)), .5, .04, .2), .25), (2.9, _plop(150), .6)])


def algaring():
    """On the weed they hold a dance."""
    return _seq(3.6, [*[(.0 + .3 * i, _plop(230 + 40 * (i % 3)), .4) for i in range(10)], (.2, _glow(2.6, 1.5), .5), (3.0, _bub(), .4)])


def houseonfly():
    """A house walks off on a crane."""
    return _seq(3.4, [(.0, _motor(1.6, 44, 56), .4), (.2, _creak(1.0, 130, 190), .5), (1.7, _wood(110, 11), .9), (2.2, _wood(300, 26), .4), (2.6, _bell(523, .5), .4)])


def courtbottle():
    """A bell, chairs, a bottle on a cushion."""
    return _seq(3.6, [(.0, _bell(330, 1.0), .5), *[(.5 + .16 * i, _creak(.15, 170 + 20 * (i % 3), 160), .3) for i in range(6)], (1.8, _ice(700, .7), .5), (2.4, _glow(.9, 1.5), .5)])


def witnessknock():
    """One question: a bubble; no answer."""
    return _seq(3.4, [(.0, _wood(210, 16), .9), (.35, _wood(210, 16), .9), (1.0, _ice(620, .4), .5), (1.6, _bub(), .4), (2.4, _tock(420), .4), (2.9, _tock(420), .4)])


def sleepingwatch():
    """A hammock, a snore, the sea shines unseen."""
    return _seq(4.0, [(.0, _creak(.8, 100, 130), .4), (.8, _tone(((0, 98), (.7, 131)), .9, .3, .3), .4), (1.9, _glow(1.8), .8), (2.9, _tone(((0, 131), (.7, 98)), .9, .3, .3), .4)])


def sunshadewait():
    """A parasol; cups; the sun runs past, and past."""
    return _seq(3.6, [(.0, _flap(), .5), *[(.5 + .3 * i, _ice(600 + 40 * (i % 3), .3), .35) for i in range(5)], (1.9, _swish(.7, 160, 700), .4), (2.7, _swish(.5, 160, 700), .3)])


def ferriswheel():
    """A wheel of gondolas, one of them lit."""
    return _seq(3.8, [(.0, _creak(1.4, 120, 140), .4), *[(.0 + .3 * i, _click(440), .35) for i in range(9)], (2.8, _ping([587, 784], 1.0, 5), .4)])


def ballpenguins():
    """On top of the ball: the wrong address."""
    return _seq(3.4, [(.0, _roll(.9, 60), .5), (1.0, _tone(((0, 392), (.2, 330)), .3, .03, .1), .25), (1.4, _tone(((0, 440), (.2, 370)), .3, .03, .1), .25), (2.0, _hit(.06, 120, 500, 32), .5), (2.3, _hit(.06, 120, 500, 32), .5), (2.6, _spr(200, .4), .4)])


def umbrellatrees():
    """Trees like umbrellas over a pale sea."""
    return _seq(3.8, [(.0, _swish(1.6, 140, 500), .4), (.8, _glow(2.2), .7), (2.6, _wing(), .3), (2.9, _wing(), .3)])


def fortunesell():
    """A stall of forecasts; two flags; wrong."""
    return _seq(3.4, [(.0, _bell(587, .5), .4), (.3, _bell(698, .5), .4), (1.0, _flap(), .5), (1.4, _flap(), .5), (2.2, _brass(156, .3), .4), (2.6, _brass(139, .4), .4)])


def windrope():
    """The wind draws a line; a cloud sulks."""
    return _seq(3.8, [(.0, _swish(1.6, 160, 800), .5), (1.4, _swish(1.4, 700, 150), .5), (2.6, _bee(.5, 98, .3), .3), (3.0, _creak(.5, 200, 250), .3)])


def phonebox():
    """A phone rings; the wind answers."""
    return _seq(3.6, [(.0, _bell(698, .25), .5), (.16, _bell(698, .25), .5), (.32, _bell(698, .4), .5), (1.0, _click(420), .6), (1.4, _swish(1.6, 180, 900), .5), (3.0, _flap(), .4)])


def tablestories():
    """A board, chalk dots, whispers round a table."""
    return _seq(3.6, [*[(.0 + .22 * i, _wood(320 + 20 * (i % 4), 30), .4) for i in range(7)], (1.7, _ooh(196, .5), .3), (2.2, _ooh(220, .4), .3), (2.8, _pen(.5), .6)])


def mapsnow():
    """Maps like snow; the last one folds him."""
    return _seq(3.6, [*[(.0 + .14 * i, _sheet(.3), .35) for i in range(16)], (2.6, _hit(.14, 80, 380, 18), .5), (3.0, _sheet(.4), .6)])


def readbylight():
    """A page is turned; the light breathes."""
    return _seq(4.0, [(.0, _glow(3.0), .8), (.6, _sheet(.4), .5), (2.0, _sheet(.4), .5), (3.0, _creak(.4, 160, 190), .25)])


def bravebook():
    """Once upon a time: a horse of wood, a sword."""
    return _seq(3.6, [(.0, _sheet(.5), .5), (.6, _tarr(), .6), *[(1.4 + .18 * i, _wood(210 + 60 * (i % 2), 22), .5) for i in range(6)], (2.8, _ice(620, .5), .4)])


def booktwist():
    """The book is turned round; so is he."""
    return _seq(3.2, [(.0, _swish(.4, 200, 900), .5), (.6, _sheet(.3), .5), (1.2, _creak(.6, 200, 320), .4), (2.0, _spr(230, .5), .5), (2.6, _plop(210), .4)])


def heroonhead():
    """The hero goes on his head."""
    return _seq(3.4, [*[(.0 + .26 * i, _hit(.09, 130 - 10 * (i % 2), 560, 26), .55) for i in range(8)], (2.3, _roll(.5, 80), .4), (2.8, _hit(.15, 70, 380, 16), .6)])


def softlamp():
    """A lamp that is a pillow."""
    return _seq(3.6, [(.0, _swish(.6, 150, 500), .4), (.6, _glow(2.4), .8), (2.6, _ooh(196, .6), .3)])


def roomjar():
    """A tap in the wall: light for the room."""
    return _seq(3.6, [(.0, _creak(.4, 280, 340), .4), (.5, _pour(1.5, 240, 1000), .5), (.8, _glow(1.8, 1.5), .5), (2.9, _plop(220), .5)])


def matchfails():
    """No match, no smoke, no wire."""
    return _seq(3.8, [(.0, _grit(.2, 60, 600, 1700), .5), (.3, _swish(.4, 700, 200), .4), (1.3, _steam(.5), .4), (2.2, _click(480), .6), (2.5, _spr(260, .4), .4), (3.1, _glow(.6, 1.), .4)])


def billbirds():
    """The bills learn to fly."""
    return _seq(3.6, [*[(.0 + .16 * i, _wing(), .3) for i in range(12)], *[(.1 + .3 * i, _sheet(.2), .35) for i in range(6)], (2.7, _tone(((0, 294), (.5, 440)), .7, .08, .3), .22)])


def nobillrain():
    """A bill becomes a boat, and is let go."""
    return _seq(4.0, [(.0, _sheet(.4), .5), (.5, _sheet(.3), .5), (1.2, _plop(240), .5), (1.6, _glow(2.0), .8), (2.8, _ooh(196, .7), .3)])


def pigeonorder():
    """A pigeon in uniform; a telegram; attention!"""
    return _seq(3.6, [(.0, _wing(), .6), (.2, _wing(), .6), (.5, _hit(.08, 120, 560, 28), .6), (.9, _sheet(.5), .6), (2.0, _spr(300, .4), .6), (2.2, _brass(262, .2), .4), (2.45, _brass(349, .5), .4)])


def tapehorizon():
    """A tape measure runs to the horizon."""
    return _seq(3.8, [(.0, _roll(2.8, 90), .4), *[(.0 + .1 * i, _click(500 + 10 * (i % 4)), .22) for i in range(28)], (3.0, _steam(.5), .4)])


def giantspoon():
    """A spoon as high as a lighthouse goes in."""
    return _seq(4.0, [(.0, _creak(.8, 100, 80), .5), (.8, _boom(50, .5, 2.2), .8), (.9, _pour(.8, 160, 800), .6), (1.7, _swish(1.8, 120, 520), .6), (2.6, _creak(.8, 90, 130), .4)])


def partystops():
    """Trumpets; a shadow; the music stops."""
    return _seq(3.8, [*[(.0 + .22 * i, _brass([262, 330, 392, 330][i % 4], .18), .4) for i in range(6)], (1.4, _hum(((0, 73), (1.8, 62)), 2.0, .5), .6), (1.6, _tone(((0, 262), (.4, 196)), .6, .02, .3), .2), (2.6, _bub(), .3)])


def spooneyes():
    """In the spoon: eight small faces."""
    return _seq(3.6, [(.0, _tin(220), .5), (.7, _plop(280), .4), (1.0, _plop(320), .4), (1.3, _plop(300), .4), (1.8, _glow(1.4, 1.5), .5), (3.0, _creak(.3, 260, 220), .3)])


def valleyslight():
    """One; ten; a hundred; a land."""
    return _seq(4.4, [(.2, _ping(659, .9, 5), .5), *[(1.0 + 1.6 * (i / 24) ** .7, _ping([392, 523, 587, 659, 784][i % 5], .5, 7), .25) for i in range(24)], (1.6, _glow(2.4), 1.)])


def satwaves():
    """She waves; far above somebody waves back."""
    return _seq(3.8, [(.0, _tone(((0, 523), (.2, 659)), .4, .05, .15), .22), (.5, _tone(((0, 523), (.2, 659)), .4, .05, .15), .22), (1.2, _swish(1.2, 140, 700), .4), (2.1, _creak(.3, 300, 340), .3), (2.5, _bell(523, .8), .4), (2.8, _bell(659, .9), .4)])


def twoonspoon():
    """Two on a spoon, the shine, a small jump."""
    return _seq(4.4, [(.0, _sea(3.8), .4), (.3, _glow(3.2), .9), (2.0, _plop(230), .4), (2.8, _plop(200), .5)])


def paidinfull():
    """The great stamp; cheers."""
    return _seq(3.8, [(.0, _creak(.8, 180, 240), .4), (1.4, _hit(.3, 45, 420, 9), 1.1), (1.7, _clap(1.6), .7), (1.8, _tarr(), .7), (2.5, _glow(1.0, 1.5), .4)])


def handsoflight():
    """Two hands full of light; it runs through."""
    return _seq(3.8, [(.0, _glow(1.4), .8), (.8, _pour(.9, 260, 1100), .4), (1.6, _tone(((0, 294), (1.4, 139)), 1.7, .1, .8), .35), (3.0, _needle(3), .4)])


def sunroad():
    """A road of honey over the water."""
    return _seq(4.2, [(.0, _hum(((0, 98), (3., 131)), 3.4, .5), .4), *[(.4 + .4 * i, _bell(262 * 2 ** ([0, 4, 7, 12, 16, 19][i] / 12), 1.4), .28) for i in range(6)], (2.8, _wing(), .25)])


def pillowjetty():
    """A suitcase, a stool, a pillow; nothing."""
    return _seq(3.8, [(.0, _roll(.7, 60), .4), (.8, _wood(150, 14), .7), (1.4, _creak(.3, 220, 260), .4), (1.7, _click(420), .5), (2.4, _tone(((0, 262), (.7, 196)), .9, .1, .4), .3), (3.0, _plop(210), .3)])


def nightwheel():
    """Thirty nights go round; one flickers."""
    return _seq(3.8, [*[(.0 + .10 * i + .004 * i * i, _click(450 + 20 * (i % 2)), .4) for i in range(19)], (3.1, _bee(.2, 131, .3), .3), (3.4, _ping(587, .4, 7), .3)])


def knobstarfish():
    """A starfish turned, a weed pulled, a snail pressed."""
    return _seq(3.8, [(.0, _creak(.5, 240, 330), .4), (.9, _spr(170, .5), .5), (1.7, _bell(494, .5), .5), (1.9, _tone(((0, 294), (.2, 262)), .3, .03, .1), .3), (2.8, _click(520), .9), (2.9, _tone(((0, 262), (.4, 131)), .5, .02, .3), .35)])


def drawercrab():
    """Drawer after drawer; a crab shrugs."""
    return _seq(3.8, [*[(.0 + .19 * i, _wood(180 + 14 * (i % 5), 16), .5) for i in range(12)], (2.4, _click(480), .4), (2.6, _click(440), .4), (3.0, _bell(330, .8), .4)])


def mapsnail():
    """Cap, wheel, himself: too small; a snail with a flag."""
    return _seq(3.8, [(.0, _hit(.05, 140, 600, 36), .5), (.7, _roll(.4, 70), .4), (1.4, _hit(.16, 75, 400, 18), .8), (2.1, _tone(((0, 392), (.5, 247)), .7, .05, .3), .25), (3.0, _bell(660, .5), .25)])


def dreamship():
    """Three snores and one dream."""
    return _seq(4.2, [(.0, _tone(((0, 98), (.6, 123)), .8, .3, .3), .4), (1.0, _tone(((0, 110), (.6, 139)), .8, .3, .3), .35), (1.9, _tone(((0, 87), (.6, 110)), .8, .3, .3), .4), (.8, _bub(), .3), (2.4, _glow(1.6), .8)])


def spoonvault():
    """A run, a pole of a spoon, a very slow fall."""
    return _seq(4.0, [*[(.0 + .12 * i, _wood(170 + 10 * (i % 2), 16), .45) for i in range(10)], (1.3, _plop(140), .8), (1.4, _swish(.6, 180, 800), .5), (2.1, _spr(90, .8), .6), (2.8, _tone(((0, 440), (.9, 175)), 1.0, .1, .3), .25)])


def keyhopper():
    """From key to key; the bell; the carriage."""
    return _seq(3.8, [*[(.0 + .27 * i, _hit(.08, 110 + 14 * (i % 3), 620, 26), .6) for i in range(9)], (2.6, _bell(784, .9), .6), (2.9, _roll(.4, 90), .5), (3.2, _hit(.14, 75, 400, 18), .7)])


def glassbellcourt():
    """A hammer; a glass bell over nothing."""
    return _seq(3.4, [(.0, _ice(760, .9), .5), (1.4, _wood(200, 15), 1.), (1.7, _wood(200, 15), 1.), (2.5, _peep(480), .3)])


def smilescale():
    """A bucket on the scales; a smile; clang."""
    return _seq(3.8, [(.1, _tin(300), .7), (.6, _creak(.6, 160, 140), .4), (1.6, _swish(.4, 250, 900), .4), (2.1, _hit(.2, 60, 420, 14), .8), (2.3, _swish(.7, 250, 1100), .5), (3.0, _tin(240), 1.)])


def logbookforyou():
    """A log book, a clock, a globe, a pin."""
    return _seq(4.2, [(.2, _sheet(.4), .5), (1.6, _bell(587, .3), .4), (1.75, _bell(587, .3), .4), (1.9, _bell(587, .5), .4), (2.6, _swish(.5, 180, 700), .4), (3.3, _wood(380, 28), .7)])


def museumrust():
    """Steps in a hall; a spider's thread; rust."""
    return _seq(3.8, [*[(.0 + .34 * i, _wood(150 + 14 * (i % 3), 16), .4) for i in range(7)], (.5, _creak(.6, 90, 110), .4), (2.4, _ooh(220, .6), .3), (3.0, _creak(.4, 110, 90), .4)])


def switchmedal():
    """Click: the sea is off. Click: on."""
    return _seq(3.8, [(.0, _tarr(), .6), (1.2, _wood(300, 24), .4), (1.9, _click(420), 1.), (1.95, _tone(((0, 294), (.3, 147)), .4, .01, .2), .35), (2.7, _click(480), 1.), (2.75, _glow(.9), .9)])


def crowstare():
    """A crow; it only looks."""
    return _seq(3.6, [(.2, _caw(), .6), (1.2, _roll(.4, 70), .3), (1.8, _hit(.04, 200, 800, 40), .4), (2.1, _hit(.04, 200, 800, 40), .4), (2.9, _caw(.5, 270), .6), (3.1, _caw(.5, 330), .4)])


def wantedwall():
    """A pointer knocks on frame after frame."""
    return _seq(4.2, [*[(.0 + .42 * i, _wood(330 + 18 * i, 26), .7) for i in range(8)], *[(.2 + .42 * i, _hit(.05, 120, 520, 34), .3) for i in range(8)], (3.5, _caw(.5, 290), .6)])


def crowlanding():
    """One nut; and then all of them."""
    return _seq(4.4, [(.0, _wood(420, 34), .7), (.9, _caw(), .7), *[(1.4 + .20 * i, _wing(), .5) for i in range(9)], *[(1.6 + .24 * i, _caw(.5, 270 + 24 * (i % 4)), .4) for i in range(7)], (3.4, _spr(150, .5), .5)])


NEW = {f.__name__: f for f in (
    meterlamp, switchhunt, nobodyshore, capstring, sackoflight, milkpour, billunrolls, whopaysit, fishwithnapkin, sevensailors, whatthen, suddenlight, screaminchest, captainlog, sailsheadover,
    eighthours, eightbills, nowire, yellowflag, ropebucket, insidebucket, grainsoflight, spoonstir, lightfades, shakemachine, otherway, nospoons, wheeloflamps, touchblink, carkeys, startleflash,
    stairslamps, hourslong, lawbreaker, bigticket, sorrysea, inkysky, debtledger, jugsail, biscuitdip, submarinebow, breakfastsea, captainwalks, nobodybelieves, eyefromabove, satyawns, cakethief,
    sunteacosy, roofride, darkroomline, drumroof, threeplates, clapmachine, feltsea, shadowmonster, biglensdown, grainlens, selflight, buttonclimb, kitcheninside, saltshaker, rowsdune, hugebook,
    longpunch, alonebeam, weedshy, postcups, shutterask, letterfill, bubblecrowd, batonthree, threeandlight, goldscales, silvercover, laughroll, neonsign, waiterlist, politegulp, panwall,
    bellyparlour, boardsdoor, nineteen85, pressbill, fortywindows, netteapot, algaring, houseonfly, courtbottle, witnessknock, sleepingwatch, sunshadewait, ferriswheel, ballpenguins,
    umbrellatrees, fortunesell, windrope, phonebox, tablestories, mapsnow, readbylight, bravebook, booktwist, heroonhead, softlamp, roomjar, matchfails, billbirds, nobillrain, pigeonorder,
    tapehorizon, giantspoon, partystops, spooneyes, valleyslight, satwaves, twoonspoon, paidinfull, handsoflight, sunroad, pillowjetty, nightwheel, knobstarfish, drawercrab, mapsnail, dreamship,
    spoonvault, keyhopper, glassbellcourt, smilescale, logbookforyou, museumrust, switchmedal, crowstare, wantedwall, crowlanding)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def w01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("meterlamp", .05, 0), ("switchhunt", w(1) - .15, 0), ("nobodyshore", w(2) - .15, 0), ("capstring", w(3) - .15, 0), ("sackoflight", w(4) - .15, 0),
             ("milkpour", w(5) - .15, 0), ("billunrolls", w(6) - .15, 0), ("whopaysit", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("fishwithnapkin", w(8) - .15, 0)])


def w02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("sevensailors", .05, 0), ("whatthen", w(1) - .15, 0), ("suddenlight", w(2) - .15, 0), ("screaminchest", w(3) - .15, 0), ("captainlog", w(4) - .15, 0),
             ("sailsheadover", w(5) - .15, 0), ("eighthours", w(6) - .15, 0), ("eightbills", w(7) - .15, 0), ("nowire", w(8) - .15, 0)])


def w03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("yellowflag", .05, 0), ("ropebucket", w(1) - .15, 0), ("insidebucket", w(2) - .15, 0), ("grainsoflight", w(3) - .15, 0), ("spoonstir", w(4) - .15, 0),
             ("lightfades", w(5) - .15, 0), ("shakemachine", w(6) - .15, 0), ("otherway", w(7) - .15, 0), ("nospoons", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def w04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("wheeloflamps", .05, 0), ("touchblink", w(1) - .15, 0), ("carkeys", w(2) - .15, 0), ("startleflash", w(3) - .15, 0), ("stairslamps", w(4) - .15, 0),
             ("hourslong", w(5) - .15, 0), ("lawbreaker", w(6) - .15, 0), ("bigticket", w(7) - .15, 0), ("sorrysea", w(8) - .15, 0)])


def w05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("inkysky", .05, 0), ("debtledger", w(1) - .15, 0), ("jugsail", w(2) - .15, 0), ("biscuitdip", w(3) - .15, 0), ("submarinebow", w(4) - .15, 0),
             ("breakfastsea", w(5) - .15, 0), ("captainwalks", w(6) - .15, 0), ("nobodybelieves", w(7) - .15, 0), ("eyefromabove", w(8) - .15, 0)])


def w06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("satyawns", .05, 0), ("cakethief", w(1) - .15, 0), ("sunteacosy", w(2) - .15, 0), ("roofride", w(3) - .15, 0), ("darkroomline", w(4) - .15, 0),
             ("drumroof", w(5) - .15, 0), ("threeplates", w(6) - .15, 0), ("clapmachine", w(7) - .15, 0), ("feltsea", w(8) - .15, 0)])


def w07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("shadowmonster", .05, 0), ("biglensdown", w(1) - .15, 0), ("grainlens", w(2) - .15, 0), ("selflight", w(3) - .15, 0), ("buttonclimb", w(4) - .15, 0),
             ("kitcheninside", w(5) - .15, 0), ("saltshaker", w(6) - .15, 0), ("rowsdune", w(7) - .15, 0), ("hugebook", w(8) - .15, 0)])


def w08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("longpunch", .05, 0), ("alonebeam", w(1) - .15, 0), ("weedshy", w(2) - .15, 0), ("postcups", w(3) - .15, 0), ("shutterask", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("letterfill", w(5) - .15, 0), ("bubblecrowd", w(6) - .15, 0), ("batonthree", w(7) - .15, 0), ("threeandlight", w(8) - .15, 0)])


def w09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("goldscales", .05, 0), ("silvercover", w(1) - .15, 0), ("laughroll", w(2) - .15, 0), ("neonsign", w(3) - .15, 0), ("waiterlist", w(4) - .15, 0),
             ("politegulp", w(5) - .15, 0), ("panwall", w(6) - .15, 0), ("bellyparlour", w(7) - .15, 0), ("boardsdoor", w(8) - .15, 0)])


def w10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("nineteen85", .05, 0), ("pressbill", w(1) - .15, 0), ("fortywindows", w(2) - .15, 0), ("netteapot", w(3) - .15, 0), ("algaring", w(4) - .15, 0),
             ("houseonfly", w(5) - .15, 0), ("courtbottle", w(6) - .15, 0), ("witnessknock", w(7) - .15, 0), ("sleepingwatch", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def w11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("sunshadewait", .05, 0), ("ferriswheel", w(1) - .15, 0), ("ballpenguins", w(2) - .15, 0), ("umbrellatrees", w(3) - .15, 0), ("fortunesell", w(4) - .15, 0),
             ("windrope", w(5) - .15, 0), ("phonebox", w(6) - .15, 0), ("sting", w(6, -1), -10), ("tablestories", w(7) - .15, 0), ("mapsnow", w(8) - .15, 0)])


def w12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("readbylight", .05, 0), ("bravebook", w(1) - .15, 0), ("booktwist", w(2) - .15, 0), ("heroonhead", w(3) - .15, 0), ("softlamp", w(4) - .15, 0),
             ("roomjar", w(5) - .15, 0), ("matchfails", w(6) - .15, 0), ("billbirds", w(7) - .15, 0), ("nobillrain", w(8) - .15, 0)])


def w13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("pigeonorder", .05, 0), ("tapehorizon", w(1) - .15, 0), ("giantspoon", w(2) - .15, 0), ("partystops", w(3) - .15, 0), ("spooneyes", w(4) - .15, 0),
             ("valleyslight", w(5) - .15, 0), ("satwaves", w(6) - .15, 0), ("twoonspoon", w(7) - .15, 0), ("paidinfull", w(8) - .15, 0)])


def w14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("handsoflight", .05, 0), ("sunroad", w(1) - .15, 0), ("pillowjetty", w(2) - .15, 0), ("sting", w(2, -1), -10), ("nightwheel", w(3) - .15, 0),
             ("knobstarfish", w(4) - .15, 0), ("drawercrab", w(5) - .15, 0), ("mapsnail", w(6) - .15, 0), ("dreamship", w(7) - .15, 0), ("spoonvault", w(8) - .15, 0)])


def w15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("keyhopper", .05, 0), ("glassbellcourt", w(1) - .15, 0), ("smilescale", w(2) - .15, 0), ("logbookforyou", w(3) - .15, 0), ("museumrust", w(4) - .15, 0),
             ("switchmedal", w(5) - .15, 0), ("crowstare", w(6) - .15, 0), ("wantedwall", w(7) - .15, 0), ("crowlanding", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"w{i:02d}": globals()[f"w{i:02d}"] for i in range(1, 16)}
