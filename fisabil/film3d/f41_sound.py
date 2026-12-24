"""Story sounds of film 41, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

An old lady who lives in a well: a windlass, wet rope, a tail that writes; two thousand years of lanterns; mud that boils, a grater as high as a door, four hundred fish and a sofa; a leaf of glass
that becomes a thread; a ship with a ruler, jars that get smaller, a comma that blinks; a sea without a shore; a silver dress, a stomach that says plop; rain, a cow, a snail that brakes; a lift with
a thousand floors; spies with aerials, an iron heart; a door of weed that stays shut; and at the end a bucket that comes up again, and a night of red sand with a nest in it.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 40."""
import numpy as np
import sfx as FX
import f40_sound                                                   # registers the sounds of films 5 to 40 as well
from f40_sound import _flap, _seq, _bub, _env, _g, _tone
from f32_sound import _noise, _add, _t, _z, _hit, _ping, moves, _creak, _boom

SR = FX.SR
R = np.random.default_rng(41000)
sin, pi = np.sin, np.pi


def _drip(f=520, a=.5):
    """One drop into deep water: a short tone that slides up."""
    return a * _tone(((0, f), (.05, f * 1.5), (.12, f * 1.9)), .14, .004, .10)


def _swish(l_, lo=160, hi=800):
    n = int(l_ * SR)
    return _noise(n, lo, hi) * np.hanning(n)


def _plop(f=170):
    """Something goes into water."""
    x = _z(.6)
    _add(x, 0, _boom(f, .16, 20), .8)
    _add(x, .02, _swish(.35, 200, 1100), .5)
    for i in range(4):
        _add(x, .14 + i * .07, _drip(R.uniform(330, 700)), .35)
    return x


def _lady(p, d, a=.5):
    """The voice of the old lady: a soft bent tone, a bow on wet glass."""
    return a * _tone(p, d, min(.2, d / 4), min(.6, d / 2), .012)


def windlass():
    """The handle of a well goes round: wood, a latch that clicks, a chain, drops far below."""
    d = 3.8
    x = _z(d)
    for i in range(11):
        t = .03 + i * .32
        _add(x, t, _creak(.24, 130 + 10 * (i % 3), 175 + 12 * (i % 2)), .32)
        _add(x, t + .15, _hit(.03, 350, 1300, 90), .38)
        _add(x, t + R.uniform(.1, .28), _drip(R.uniform(500, 850)), .22)
    return x


def wetrope():
    """Hand over hand: a long wet thing slides over a rim and lies down in loops."""
    d = 3.2
    x = _z(d)
    for i in range(7):
        _add(x, .03 + i * .42, _swish(.36, 150, 700 + 60 * i), .55)
        _add(x, .30 + i * .42, _hit(.09, 120, 600, 35), .42)
    return x


def eyesopen():
    """Two round eyes open: a small wet sound, twice; then a slap of a tail."""
    d = 2.4
    x = _z(d)
    for i, t in enumerate((.05, .32)):
        _add(x, t, _drip(300 + 80 * i, .8), .9)
    _add(x, 1.55, _hit(.16, 140, 1300, 26), 1.)
    _add(x, 1.56, _boom(130, .14, 24), .8)
    for i in range(7):
        _add(x, 1.7 + i * .07, _drip(R.uniform(450, 900)), .25)
    return x


def ladybows():
    """She rises out of the water, drops fall, she bows and says a word without a word."""
    d = 3.0
    x = _z(d)
    for i in range(10):
        _add(x, R.uniform(.02, 1.5), _drip(R.uniform(420, 900)), .3)
    _add(x, .5, _lady(((0, 196), (.6, 294), (1.3, 262), (1.9, 220)), 2.), .7)
    return x


def centurywell():
    """From the bottom of a well: day and night run over the hole, breath after breath, each a little lower."""
    d = 4.6
    x = _z(d)
    for i in range(9):
        t = .02 + i * .46
        _add(x, t, _swish(.5, 90, 380 + 40 * (i % 2)), .42)
        _add(x, t + .1, _ping((392, 330)[i % 2] * .97 ** i, .7, 6, (1, .2)), .26)
        _add(x, t + .3, _drip(420 - 12 * i), .30)
    return x


def broombath():
    """A brush sweeps wet stones; snap, a gnat is gone; a coin that is not there falls: one dull tock."""
    d = 3.2
    x = _z(d)
    for i in range(6):
        _add(x, .03 + i * .24, _swish(.20, 300, 1300), .40)
    _add(x, 1.65, _hit(.05, 200, 1100, 60), .8)
    _add(x, 2.3, _boom(120, .2, 20), .6)
    return x


def manycandles():
    """A very long breath over very many candles; one small puff; and a cough."""
    d = 3.6
    x = _z(d)
    n = int(2.1 * SR)
    _add(x, .05, _noise(n, 160, 900) * np.interp(np.arange(n), (0, .2 * n, .8 * n, n), (0, 1, .6, 0)), .42)
    _add(x, 2.3, _hit(.12, 200, 900, 24), .5)
    for t in (2.8, 3.05):
        _add(x, t, _hit(.12, 130, 700, 26), .55)
    return x


def writes():
    """A wet body writes on the grass: one long stroke, a curl, and the dot."""
    d = 3.0
    x = _z(d)
    _add(x, .02, _swish(.9, 180, 900), .42)
    _add(x, .05, _lady(((0, 165), (.7, 247), (1.3, 330), (1.8, 220)), 1.9), .55)
    _add(x, .9, _swish(.7, 220, 1100), .36)
    _add(x, 2.15, _boom(150, .12, 26), .8)
    _add(x, 2.17, _ping(523, .6, 8, (1, .3, .1)), .4)
    return x


def spiralaunts():
    """Three pictures of the family: a cork comes out, a stair winds up, a shell hums."""
    d = 3.4
    x = _z(d)
    _add(x, .05, _creak(.4, 200, 380), .32)
    _add(x, .5, _boom(210, .1, 30), .9)
    for i in range(9):
        _add(x, .95 + i * .11, _hit(.05, 200 + 40 * i, 700 + 60 * i, 55), .40)
    _add(x, 2.05, _tone(((0, 147), (1.2, 151)), 1.25, .3, .5, .02), .42)
    return x


def lanternsround():
    """Two thousand years of people with lanterns climb round a hill: handles squeak, feet, stones are lifted and put back."""
    d = 4.4
    x = _z(d)
    for i in range(22):
        _add(x, .03 + i * .19, _hit(.07, 100, 520, 40), .34 + .1 * (i % 2))
    for i in range(7):
        _add(x, .1 + i * .58, _creak(.16, 330 + 25 * (i % 3), 390), .16)
    for i in range(5):
        _add(x, .5 + i * .78, _boom(95 + 9 * i, .14, 24), .5)
    return x


def babyward():
    """The night bell of a hospital; cards run under a thumb; a shrug."""
    d = 3.2
    x = _z(d)
    _add(x, .03, _ping(740, .9, 6, (1, .3, .1)), .55)
    for i in range(24):
        _add(x, .8 + i * .055, _hit(.03, 300, 1300, 90), .26)
    _add(x, 2.4, _tone(((0, 262), (.2, 294), (.5, 220)), .55, .06, .2), .32)
    return x


def tubgallop():
    """A copper bath on wheels at a gallop: rattle, splash, rattle, two geese."""
    d = 3.8
    x = _z(d)
    t = .02
    while t < d - .3:
        for k, a in ((0, 1.), (.09, .6), (.18, .8)):
            _add(x, t + k, _ping(188 + R.uniform(-9, 9), .16, 20, (1, .5, .2)), .30 * a)
            _add(x, t + k, _hit(.05, 120, 700, 50), .42 * a)
        _add(x, t + .2, _swish(.18, 250, 1200), .28)
        t += .36
    for t in (1.1, 1.45, 2.3):
        _add(x, t, np.tanh(2 * _tone(((0, 330), (.10, 300), (.2, 250)), .22, .02, .08)), .22)
    return x


def mudboil():
    """A bath of thick mud: slow round bubbles; out of each a small rising thing."""
    d = 4.0
    x = _z(d)
    for i in range(11):
        t = .03 + i * .34
        _add(x, t, _tone(((0, 88), (.10, 190 + 8 * i)), .13, .01, .05), .85)
        _add(x, t + .12, _tone(((0, 230 + 18 * i), (.20, 420 + 20 * i)), .22, .02, .1), .22)
    return x


def mudjump():
    """Three steps, a turn in the air, and into the mud like a stone."""
    d = 2.8
    x = _z(d)
    for i in range(3):
        _add(x, .03 + i * .20, _boom(150 + 15 * i, .10, 30), .7)
    _add(x, .65, _tone(((0, 260), (.3, 520), (.65, 210)), .68, .05, .1), .30)
    _add(x, 1.36, _boom(58, .6, 7), 1.)
    _add(x, 1.36, _hit(.4, 90, 700, 9), .8)
    for i in range(6):
        _add(x, 1.75 + i * .15, _tone(((0, 90), (.08, 170)), .10, .01, .04), .45)
    return x


def mudout():
    """The mud lifts, holds on, lets go: a long suck and a pop; then drops."""
    d = 2.8
    x = _z(d)
    n = int(1.1 * SR)
    _add(x, .03, _noise(n, 80, 480) * np.linspace(0, 1, n) ** 1.6, .7)
    _add(x, .2, _tone(((0, 70), (.9, 130)), .95, .3, .05), .5)
    _add(x, 1.15, _boom(165, .14, 24), 1.)
    for i in range(7):
        _add(x, 1.4 + i * .17, _hit(.07, 100, 500, 40), .36)
    return x


def ladywrites():
    """She lays herself down as a word: stroke, stroke, a loop; under it a firm line."""
    d = 3.0
    x = _z(d)
    for i, (l_, f) in enumerate(((.45, 196), (.45, 165), (.7, 220))):
        t = .03 + i * .55
        _add(x, t, _swish(l_, 170, 900), .42)
        _add(x, t, _lady(((0, f), (l_, f * 1.2)), l_ + .1), .4)
    _add(x, 1.95, _lady(((0, 147), (.5, 139)), .7), .7)
    _add(x, 2.45, _boom(98, .25, 14), .8)
    return x


def oddscale():
    """A shop balance: the jar of mud stands well; a small rolled idea is laid down; bang, and something flies to the ceiling."""
    d = 3.0
    x = _z(d)
    _add(x, .05, _ping(294, .8, 7, (1, .4, .2)), .42)
    _add(x, .9, _hit(.05, 300, 1200, 60), .4)
    _add(x, 1.1, _boom(76, .4, 9), 1.)
    _add(x, 1.1, _ping(220, .9, 6, (1, .5, .3)), .42)
    _add(x, 1.18, _tone(((0, 240), (.4, 620)), .42, .03, .1), .26)
    _add(x, 1.72, _hit(.20, 100, 700, 18), .7)
    return x


def rubrock():
    """A long wet back on a stone, up and down, with pleasure; flakes ring like small gold."""
    d = 3.6
    x = _z(d)
    for i in range(6):
        _add(x, .03 + i * .5, _swish(.44, 140, 620 + 120 * (i % 2)), .55)
    for i in range(16):
        _add(x, .5 + i * .18 + R.uniform(0, .05), _ping((523, 587, 659, 784)[i % 4], .35, 11, (1, .2)), .16)
    return x


def bigrater():
    """A back of tin on a grater as high as a door: up, down, up, down."""
    d = 3.2
    x = _z(d)
    for i in range(7):
        l_ = .36
        n = int(l_ * SR)
        u = np.arange(n) / SR
        f = 46 + 14 * (i % 2)
        _add(x, .03 + i * .42, _noise(n, 300, 1400) * (.5 + .5 * np.sign(sin(2 * pi * f * u))) * np.hanning(n), .42)
        _add(x, .03 + i * .42, _creak(l_, 190 + 50 * (i % 2), 240 - 40 * (i % 2)), .18)
    return x


def rustheap():
    """A small heap of rust trickles down; a tiny cap is set on it; silence; a brush."""
    d = 3.2
    x = _z(d)
    for i in range(26):
        _add(x, .02 + 1.0 * R.random() ** .8, _hit(.03, 350, 1500, 90), .22)
    _add(x, 1.3, _boom(230, .06, 45), .5)
    _add(x, 2.3, _swish(.3, 300, 1300), .42)
    _add(x, 2.7, _swish(.3, 300, 1300), .36)
    return x


def heavystone():
    """Three great men pull at a stone; ropes groan; then a child picks it up: pip."""
    d = 4.0
    x = _z(d)
    for i in range(3):
        _add(x, .03 + i * .8, _creak(.6, 82 + 7 * i, 120 + 9 * i), .55)
        _add(x, .10 + i * .8, _boom(66, .3, 9), .5)
    _add(x, 2.75, _tone(((0, 392), (.12, 587)), .2, .01, .1), .45)
    for i in range(4):
        _add(x, 3.05 + i * .2, _hit(.05, 300, 1000, 50), .32)
    return x


def fishsleeve():
    """One fish out of the sleeve, one out of the collar, one out of the pocket."""
    d = 2.8
    x = _z(d)
    for i in range(4):
        t = .05 + i * .6
        _add(x, t, _tone(((0, 210 + 30 * i), (.16, 420 + 40 * i)), .2, .02, .06), .4)
        _add(x, t + .18, _hit(.10, 130, 900, 30), .66)
        _add(x, t + .30, _hit(.06, 130, 800, 40), .36)
    return x


def dreamsail():
    """Inside a dream: a bed sails over pillows; a lullaby that leans, a clock without hands."""
    d = 4.4
    x = _z(d)
    for i, f in enumerate((262, 311, 370, 415, 370, 311, 294)):
        _add(x, .05 + i * .55, _tone(((0, f), (.5, f * .965)), .85, .2, .4, .015), .30)
    n = int(4.2 * SR)
    _add(x, .02, _noise(n, 90, 360) * (.5 + .5 * sin(2 * pi * .45 * np.arange(n) / SR)), .20)
    return x


def fishslide():
    """A mountain of four hundred fish gives way: slap, slap, faster, all of them; the last one."""
    d = 4.0
    x = _z(d)
    for i in range(70):
        t = .1 + 2.6 * (i / 70) ** .7
        _add(x, t, _hit(R.uniform(.06, .12), 110, R.uniform(500, 1200), R.uniform(26, 45)), .34)
    _add(x, .6, _boom(52, 1.6, 2.5), .55)
    _add(x, 3.4, _hit(.12, 130, 900, 28), .7)
    return x


def roomfills():
    """A room fills up with water to the ceiling; everything floats; the lamp still hums."""
    d = 4.2
    x = _z(d)
    n = int(3.4 * SR)
    c = np.arange(n) / n
    _add(x, .02, _noise(n, 100, 520) * np.interp(c, (0, .3, .8, 1), (0, .8, 1, 0)), .42)
    _add(x, .1, _tone(((0, 98), (3.2, 247)), 3.4, .5, .6, .01), .30)
    _bub(x, 26, .8, 4.0, .34, (220, 700))
    return x


def glassleaves():
    """Hundreds of thin leaves of glass drift in the sea: they touch, very softly."""
    d = 4.4
    x = _z(d)
    S_ = (523, 587, 698, 784, 880, 1046)
    for i in range(34):
        _add(x, .02 + i * .115 + R.uniform(0, .06), _ping(S_[int(R.integers(6))], .7, 6.5, (1, .12)), .15 * R.uniform(.5, 1.2))
    n = int(4.2 * SR)
    _add(x, .02, _noise(n, 80, 300) * np.hanning(n), .22)
    return x


def leafshrinks():
    """A leaf of glass becomes a thread: a clear tone gets narrow and round and long; at the end it wriggles."""
    d = 4.0
    x = _z(d)
    _add(x, .05, _tone(((0, 392), (1.2, 523), (2.4, 698), (2.8, 698)), 2.9, .4, .3, .006), .40)
    _add(x, .05, _tone(((0, 588), (1.2, 654), (2.4, 698)), 2.6, .4, .3, .006), .20)
    for i in range(6):
        _add(x, 2.95 + i * .13, _tone(((0, 500), (.05, 640), (.10, 500)), .12, .02, .04), .34)
    return x


def moonsunroom():
    """Nights and days run past a window while somebody waits: tick, moon, tick, sun."""
    d = 3.8
    x = _z(d)
    for i in range(8):
        _add(x, .03 + i * .46, _hit(.04, 300, 1000, 70), .42)
        _add(x, .20 + i * .46, _ping((330, 494)[i % 2], .6, 7, (1, .25)), .26)
    return x


def globespin():
    """A globe as high as a man gets a push: it rumbles on its axis; a net misses."""
    d = 3.4
    x = _z(d)
    n = int(3.0 * SR)
    c = np.arange(n) / n
    _add(x, .02, _noise(n, 70, 420) * (.6 + .4 * sin(2 * pi * np.cumsum(9 * (1 - .75 * c)) / SR)) * np.interp(c, (0, .05, .7, 1), (0, 1, .5, 0)), .55)
    _add(x, 1.7, _swish(.25, 250, 1100), .5)
    _add(x, 2.2, _creak(.6, 420, 260), .26)
    return x


def rulership():
    """A wooden ship climbs a swell and comes down: timbers, a rope, spray, a small steam pipe."""
    d = 4.2
    x = _z(d)
    _add(x, .05, _creak(1.1, 78, 112), .55)
    _add(x, 1.25, _creak(.7, 120, 92), .42)
    n = int(1.6 * SR)
    _add(x, 1.7, _noise(n, 130, 1000) * np.interp(np.arange(n) / n, (0, .12, 1), (0, 1, 0)), .55)
    for k, f in enumerate((294, 370)):
        _add(x, 2.7, _tone(f, 1.0, .08, .3, .01), .20 - .04 * k)
    return x


def carpetsea():
    """The corner of a carpet as large as a sea is lifted: heavy cloth, dust, and it falls back."""
    d = 3.0
    x = _z(d)
    _add(x, .03, _swish(.9, 90, 560), .7)
    _add(x, 1.0, _swish(.6, 250, 1200), .22)
    _add(x, 2.0, _boom(64, .5, 8), .9)
    _add(x, 2.0, _hit(.35, 90, 700, 10), .55)
    return x


def hotcold():
    """Blind man's buff: ice, ice, ice; then warmer, warmer, and a small sun."""
    d = 3.6
    x = _z(d)
    for i in range(6):
        _add(x, .05 + i * .16, _ping(1046 - 60 * i, .30, 14, (1, .3)), .22)
    for i, f in enumerate((220, 262, 330, 392, 523)):
        _add(x, 1.4 + i * .28, _tone(f, .5, .05, .25, .01), .40)
    return x


def wheelspin():
    """A ship's wheel is spun like a top; everything that is loose slides across the deck and back."""
    d = 3.6
    x = _z(d)
    for i in range(15):
        _add(x, .03 + .09 * i + .003 * i * i, _hit(.04, 250, 900, 60), .42)
    n = int(1.0 * SR)
    for t, a in ((1.1, .6), (2.3, .5)):
        _add(x, t, _noise(n, 110, 620) * np.linspace(.1, 1, n) ** 1.3, a * .6)
        _add(x, t + 1.0, _boom(105, .2, 20), a)
        _add(x, t + 1.02, _ping(330, .3, 14, (1, .5, .3)), .24)
    return x


def nestingjars():
    """One jar out of the other, each smaller, each higher."""
    d = 2.8
    x = _z(d)
    for i, f in enumerate((262, 330, 415, 523, 659)):
        _add(x, .05 + i * .46, _creak(.12, 260, 330), .14)
        _add(x, .15 + i * .46, _ping(f, .8, 6, (1, .35, .1)), .46)
    return x


def harbourdark():
    """One harbour lamp after the other goes out; far away, very low, the war walks past; one lantern stays."""
    d = 4.4
    x = _z(d)
    for i in range(6):
        _add(x, .1 + i * .42, _hit(.05, 250, 1000, 60), .5)
    for t in (1.2, 1.9, 2.3, 3.1):
        _add(x, t, _boom(41, 1.1, 3.4), .42)
    _add(x, 2.7, _ping(392, 1.5, 3, (1, .2)), .24)
    return x


def commablink():
    """On a page as wide as a meadow a comma opens two eyes: pip, pip."""
    d = 2.2
    x = _z(d)
    _add(x, .05, _swish(.5, 250, 1100), .3)
    for i, t in enumerate((.85, 1.10)):
        _add(x, t, _tone(((0, 660 + 120 * i), (.07, 880 + 120 * i)), .11, .01, .05), .55)
    _add(x, 1.5, _boom(180, .1, 28), .55)
    return x


def bowlhush():
    """A magnifier as large as a cartwheel comes down on a chain; everybody holds their breath; one spark."""
    d = 3.8
    x = _z(d)
    for i in range(12):
        _add(x, .03 + i * .13, _hit(.03, 350, 1200, 90), .28)
    _add(x, 1.7, _boom(90, .2, 18), .5)
    n = int(.8 * SR)
    _add(x, 1.9, _noise(n, 200, 700) * np.linspace(0, 1, n) ** 2, .25)
    _add(x, 2.8, _ping(784, 1.0, 5, (1, .3, .1)), .5)
    _add(x, 2.8, _ping(1175, .8, 7, (1, .1)), .16)
    return x


def topcork():
    """A thermometer as high as a mast climbs and its top flies off like a cork."""
    d = 3.0
    x = _z(d)
    _add(x, .03, _tone(((0, 147), (1.5, 587)), 1.55, .1, .04, .01), .40)
    _add(x, 1.6, _boom(200, .14, 22), 1.)
    n = int(1.1 * SR)
    _add(x, 1.65, _noise(n, 300, 1500) * np.linspace(1, 0, n) ** 1.6, .34)
    return x


def parasolsinks():
    """A parasol is planted in the sea: blub; a man of tin sits down on the sea: blub, blub."""
    d = 3.0
    x = _z(d)
    for t, f in ((.1, 150), (1.2, 110)):
        _add(x, t, _tone(((0, f), (.16, f * 1.9)), .2, .02, .08), .9)
        _add(x, t + .1, _swish(.4, 200, 900), .32)
    _bub(x, 14, 1.4, 2.9, .5, (180, 480))
    return x


def slowgyre():
    """A whole sea turns like a wheel, very slowly; in the hub it hums."""
    d = 4.8
    x = _z(d)
    n = len(x)
    u = _t(d)
    x += _noise(n, 70, 420) * (.5 + .5 * sin(2 * pi * .42 * u - 1)) * np.hanning(n) * .6
    for f in (110, 165, 220):
        x += .16 * sin(2 * pi * f * u + f) * np.hanning(n) * (.8 + .2 * sin(2 * pi * .42 * u))
    return x


def emptycradle():
    """A great cradle rocks on ropes; four notes of a lullaby, and the last one does not come."""
    d = 4.2
    x = _z(d)
    for i in range(3):
        _add(x, .05 + i * 1.25, _creak(.55, 112, 140), .36)
        _add(x, .68 + i * 1.25, _creak(.5, 140, 108), .30)
    for i, f in enumerate((392, 330, 392, 330)):
        _add(x, .2 + i * .62, _ping(f, 1.0, 4.5, (1, .2)), .30)
    _add(x, 3.3, _drip(360), .8)
    return x


def silverclimb():
    """Silver climbs a long body scale by scale, up to the head."""
    d = 3.6
    x = _z(d)
    S_ = (294, 330, 392, 440, 523, 587, 659, 784, 880)
    for i in range(27):
        _add(x, .03 + i * .095, _ping(S_[min(8, i // 3)] * (1, 1.25, 1.5)[i % 3], .5, 8, (1, .15)), .20)
    _add(x, 2.6, _tone(392, .95, .1, .6, .006), .28)
    _add(x, 2.6, _tone(587, .95, .1, .6, .006), .18)
    return x


def stomachgone():
    """A round bag gets smaller and smaller behind a screen: plop. An apple rolls away."""
    d = 3.0
    x = _z(d)
    _add(x, .03, _tone(((0, 130), (1.2, 420)), 1.25, .1, .03, .02), .45)
    _add(x, 1.3, _boom(230, .10, 28), 1.)
    n = int(1.2 * SR)
    u = np.arange(n) / SR
    _add(x, 1.7, _noise(n, 120, 520) * (.5 + .5 * sin(2 * pi * 8 * u)) * np.linspace(1, 0, n), .5)
    return x


def sandwichtower():
    """Slap, slap, slap, a tower of sandwiches; it sways; somebody holds it with one wheel."""
    d = 3.4
    x = _z(d)
    for i in range(7):
        _add(x, .03 + i * .2, _hit(.09, 120, 600 + 50 * i, 34), .58)
    for i, (f0, f1) in enumerate(((150, 210), (215, 140), (145, 230))):
        _add(x, 1.55 + i * .55, _creak(.48, f0, f1), .32)
    return x


def snailtaxi():
    """A taxi brakes. It is a snail: the brakes take a whole second."""
    d = 3.2
    x = _z(d)
    n = int(1.3 * SR)
    _add(x, .02, _noise(n, 100, 480) * np.hanning(n), .5)
    _add(x, 1.0, _creak(1.2, 420, 130), .42)
    _add(x, 2.3, _boom(88, .25, 14), .6)
    _add(x, 2.5, _ping(587, .6, 8, (1, .4)), .3)
    return x


def grasscrawl():
    """Down in wet grass: she winds past; every blade gives a drop."""
    d = 3.6
    x = _z(d)
    for i in range(8):
        _add(x, .02 + i * .42, _swish(.46, 130, 620), .46)
    for i in range(18):
        _add(x, R.uniform(.1, 3.3), _drip(R.uniform(350, 800)), .24)
    return x


def cowstops():
    """A cow chews; chews; stops. The bell rings once."""
    d = 3.6
    x = _z(d)
    for i in range(5):
        _add(x, .03 + i * .36, _hit(.18, 110, 520, 15), .55)
    _add(x, 2.75, _ping(311, .8, 5, (1, .7, .35, .2)), .5)
    return x


def poresbreathe():
    """A hillside of small mouths breathes in gold, one after another."""
    d = 3.4
    x = _z(d)
    for i in range(8):
        t = .03 + i * .37
        _add(x, t, _swish(.42, 260, 900 + 30 * i), .30)
        _add(x, t + .16, _ping((392, 440, 523, 587)[i % 4], .6, 7, (1, .15)), .22)
    return x


def roadoflamps():
    """Under water a road of lamps lights up, on and on, until it is too small to hear."""
    d = 4.6
    x = _z(d)
    for i in range(15):
        a = .9 ** i
        _add(x, .05 + i * .27, _ping(392 * (1, 1.125, 1.25, 1.5)[i % 4], .8, 5.5, (1, .2)), .45 * a)
        _add(x, .05 + i * .27, _boom(98, .16, 18), .32 * a)
    return x


def deeplift():
    """A brass lift under the sea: the grille, the lever, down it goes, lower and lower; ding; cold."""
    d = 4.4
    x = _z(d)
    for i in range(9):
        _add(x, .02 + i * .05, _hit(.03, 300, 1300, 80), .32)
    _add(x, .6, _boom(110, .16, 20), .8)
    _add(x, .7, _tone(((0, 262), (2.4, 62)), 2.5, .15, .2, .01), .42)
    _add(x, 3.2, _ping(659, .9, 5, (1, .3, .1)), .5)
    for i in range(5):
        _add(x, 3.6 + i * .10, _hit(.03, 400, 1400, 90), .3)
    return x


def updownline():
    """Down by day, up by night, down by day: one line across seven rooms."""
    d = 4.8
    x = _z(d)
    P_ = [(i * .66, 392 if i % 2 == 0 else 110) for i in range(8)]
    _add(x, .05, _tone(P_, 4.65, .2, .4, .008), .42)
    for i in range(1, 7):
        _add(x, .05 + i * .66, _ping((523, 165)[i % 2], .5, 8, (1, .2)), .26)
    return x


def bigjaws():
    """Jaws as large as a door go past overhead; they open, they yawn; they shut on nothing."""
    d = 4.2
    x = _z(d)
    _add(x, .05, _tone(((0, 52), (1.6, 66), (3.0, 48)), 3.2, .8, .6, .03), .9)
    n = int(1.4 * SR)
    _add(x, 1.2, _noise(n, 80, 460) * np.hanning(n), .45)
    _add(x, 3.2, _boom(84, .3, 12), 1.)
    _add(x, 3.2, _hit(.08, 200, 900, 40), .6)
    return x


def fishchoir():
    """A choir of jellyfish says: of course."""
    d = 2.8
    x = _z(d)
    for k, f in enumerate((196, 247, 294, 392)):
        _add(x, .03 + .03 * k, _tone(((0, f), (.8, f)), .95, .2, .3, .012), .26)
        _add(x, 1.05 + .03 * k, _tone(((0, f * 1.122), (.3, f), (1.2, f)), 1.5, .2, .7, .012), .28)
    return x


def spiesrise():
    """One hat after another rises out of the sea: pop, and two eyes look left, look right."""
    d = 4.0
    x = _z(d)
    for i in range(9):
        t = .05 + i * .30
        _add(x, t, _boom(150 + 14 * i, .09, 30), .75)
        _add(x, t + .05, _drip(420 + 30 * i), .3)
    for i in range(4):
        _add(x, 2.9 + i * .25, _hit(.04, 300, 900, 60), .4)
    return x


def tagblinks():
    """A small lamp blinks under water; a ring goes up; very far above something answers."""
    d = 4.0
    x = _z(d)
    for i in range(3):
        t = .05 + i * 1.2
        _add(x, t, _tone(587, .12, .01, .05), .42)
        _add(x, t + .10, _tone(((0, 294), (.6, 587)), .65, .05, .5), .16)
        _add(x, t + .75, _tone(880, .10, .01, .05), .16)
    return x


def kitbag():
    """A bag with a dish, a kettle, an umbrella and a compass; a turn before the mirror; over he goes."""
    d = 3.4
    x = _z(d)
    for i in range(12):
        _add(x, .03 + i * .14, _ping(R.choice((262, 330, 415, 494, 622)), .18, 20, (1, .5, .2)), .24)
    _add(x, 1.9, _creak(.5, 150, 230), .34)
    _add(x, 2.5, _boom(70, .4, 9), 1.)
    for i in range(6):
        _add(x, 2.55 + i * .09, _ping(R.uniform(260, 700), .25, 14, (1, .5, .2)), .26)
    return x


def slipway26():
    """Twenty-six ladies slide off the stone into the sea, one behind the other."""
    d = 4.6
    x = _z(d)
    for i in range(13):
        t = .02 + i * .33
        _add(x, t, _swish(.22, 160, 700), .34)
        _add(x, t + .18, _plop(170 + 6 * i), .46)
    return x


def ironheart():
    """A heart of iron: boom-dum, boom-dum, faster; it jumps out on a spring and back."""
    d = 4.0
    x = _z(d)
    t, g = .03, .62
    while t < 2.7:
        _add(x, t, _boom(64, .22, 14), .95)
        _add(x, t, _ping(165, .30, 12, (1, .6, .4)), .32)
        _add(x, t + .17, _boom(54, .2, 15), .7)
        t += g
        g *= .88
    n = _t(.8)
    _add(x, 2.85, sin(2 * pi * (190 * n + 9 * sin(2 * pi * 9 * n))) * np.exp(-4 * n), .55)
    _add(x, 3.65, _boom(70, .2, 14), .8)
    return x


def fivepings():
    """Five letters fly up out of the sea and stamp five lights on the globe."""
    d = 4.0
    x = _z(d)
    for i, f in enumerate((392, 440, 523, 587, 784)):
        t = .05 + i * .68
        _add(x, t, _tone(((0, f * .5), (.4, f)), .42, .05, .1), .24)
        _add(x, t + .42, _ping(f, 1.0, 4.5, (1, .3, .1)), .5)
        _add(x, t + .42, _boom(100, .12, 24), .45)
    return x


def seacorks():
    """The sea opens its bottles: corks and aerials jump, and it fizzes."""
    d = 3.6
    x = _z(d)
    for i in range(11):
        t = .04 + i * .25 + R.uniform(0, .06)
        _add(x, t, _boom(R.uniform(170, 260), .10, 28), .8)
        _add(x, t + .02, _swish(.24, 350, 1500), .22)
    return x


def weedcurtain():
    """A curtain of weed, very high: it moves, small berries touch; behind it, far, a warm chord."""
    d = 4.4
    x = _z(d)
    n = len(x)
    x += _noise(n, 110, 560) * (.5 + .5 * sin(2 * pi * .5 * _t(d))) * np.hanning(n) * .45
    for i in range(16):
        _add(x, .1 + i * .25, _hit(.05, 250, 800, 50), .16)
    for f in (147, 220, 277):
        _add(x, .5, _tone(f, 3.4, 1.4, 1.4, .006), .15)
    return x


def cakesway():
    """A cake of five storeys leans, comes back, leans to the other side."""
    d = 3.2
    x = _z(d)
    for i in range(5):
        _add(x, .02 + i * .58, _tone(((0, (165, 247)[i % 2]), (.5, (247, 165)[i % 2])), .56, .1, .1, .02), .36)
        _add(x, .30 + i * .58, _swish(.3, 160, 600), .28)
    return x


def fullhouse():
    """A theatre in the deep: seats go down, robes, a cough, a programme; then nobody breathes."""
    d = 4.2
    x = _z(d)
    for i in range(9):
        _add(x, .03 + i * .2 + R.uniform(0, .05), _hit(.08, 110, 600, 32), .42)
    for t in (1.1, 1.8):
        _add(x, t, _swish(.4, 250, 1000), .26)
    _add(x, 2.2, _hit(.13, 140, 700, 24), .5)
    n = int(.9 * SR)
    _add(x, 2.7, _noise(n, 200, 700) * np.linspace(0, 1, n) ** 2, .22)
    return x


def emptynets():
    """Net after net is turned out: a swish and nothing; a swish and nothing; a boot."""
    d = 3.8
    x = _z(d)
    for i in range(3):
        _add(x, .05 + i * 1.0, _swish(.6, 170, 900), .5)
        for k in range(3):
            _add(x, .55 + i * 1.0 + .07 * k, _drip(R.uniform(400, 700)), .25)
    _add(x, 3.0, _boom(96, .3, 12), .9)
    _add(x, 3.0, _hit(.16, 100, 600, 20), .6)
    return x


def doorofweed():
    """A small yellow boat knocks at a door under the sea with a shell: three knocks; the deep; no one opens."""
    d = 4.4
    x = _z(d)
    n = int(1.2 * SR)
    _add(x, .02, _tone(((0, 98), (1.1, 82)), 1.2, .2, .3, .01), .4)
    for i in range(3):
        _add(x, 1.4 + i * .42, _boom(142, .3, 13), 1.)
        _add(x, 1.4 + i * .42, _ping(311, .3, 14, (1, .4)), .32)
        for k in range(1, 4):
            _add(x, 1.4 + i * .42 + .34 * k, _boom(142, .3, 15), .28 * .5 ** (k - 1))
    del n
    return x


def heartdrawn():
    """She draws a heart with her whole body: two arcs of one song that meet; small lights come on."""
    d = 4.6
    x = _z(d)
    _add(x, .05, _lady(((0, 196), (.9, 330), (1.8, 262), (2.2, 196)), 2.4), .8)
    _add(x, 1.2, _lady(((0, 196), (.9, 392), (1.8, 330), (2.3, 294)), 2.6), .7)
    for i in range(12):
        _add(x, 2.2 + i * .16, _ping((587, 659, 784, 880)[i % 4], .8, 6, (1, .15)), .15)
    return x


def curtainopens():
    """The curtain opens one hand wide: warm light; she goes in; it closes behind her."""
    d = 5.0
    x = _z(d)
    _add(x, .05, _swish(1.2, 120, 700), .42)
    for f in (196, 247, 294, 392):
        _add(x, .5, _tone(f, 3.2, .9, 1.4, .006), .18)
    _add(x, 1.6, _lady(((0, 294), (.7, 392), (1.5, 330)), 1.7), .42)
    _add(x, 3.6, _swish(1.2, 100, 560), .42)
    return x


def oiltears():
    """Tears of oil rise as pearls."""
    d = 3.4
    x = _z(d)
    for i in range(9):
        t = .03 + i * .34
        _add(x, t, _tone(((0, 240), (.14, 430 + 20 * i)), .18, .02, .08), .46)
        _add(x, t + .16, _ping(523 + 45 * (i % 4), .5, 8, (1, .1)), .16)
    return x


def leafsparks():
    """Out of the curtain slip leaves of glass: one; three; a hundred."""
    d = 4.4
    x = _z(d)
    for i in range(48):
        t = .05 + 3.6 * (i / 48) ** .45 - .0
        _add(x, t, _ping((523, 659, 784, 880, 1046)[int(R.integers(5))], .6, 7, (1, .1)), .20 * R.uniform(.5, 1.1))
    _add(x, .4, _tone(((0, 262), (3.2, 330)), 3.6, 1., 1.2, .006), .18)
    return x


def drifters():
    """Thousands ride on a river inside the sea; sun and moon wheel past over them."""
    d = 5.0
    x = _z(d)
    n = len(x)
    u = _t(d)
    x += _noise(n, 80, 480) * (.6 + .4 * sin(2 * pi * .9 * u)) * np.hanning(n) * .45
    for i in range(20):
        _add(x, .05 + i * .24, _ping((392, 494, 587, 659)[i % 4], .5, 8, (1, .12)), .17)
    for i in range(4):
        _add(x, .1 + i * 1.2, _tone(((0, 147 if i % 2 else 196), (1.0, 220 if i % 2 else 294)), 1.1, .4, .5), .22)
    return x


def sluicewheel():
    """A great red wheel turns, a gate goes up tooth by tooth; and then the river."""
    d = 5.0
    x = _z(d)
    for i in range(12):
        _add(x, .03 + i * .17, _hit(.05, 180, 900, 45), .55)
        _add(x, .03 + i * .17, _creak(.15, 90 + 5 * i, 120 + 5 * i), .30)
    n = int(2.8 * SR)
    c = np.arange(n) / n
    _add(x, 2.0, _noise(n, 80, 900) * np.interp(c, (0, .12, .6, 1), (0, 1, .6, 0)), .8)
    _add(x, 2.1, _boom(50, 1.2, 3.), .7)
    return x


def toastrun():
    """Somebody comes running over a meadow; bread between the teeth."""
    d = 2.8
    x = _z(d)
    for i in range(14):
        _add(x, .03 + i * .185, _boom(92 + 8 * (i % 2), .09, 32), .5 + .03 * i)
        _add(x, .05 + i * .185, _swish(.10, 250, 1000), .25)
    return x


def ringinbucket():
    """In the bucket a thread of glass bends itself, very carefully, into a sign; the dot is one bubble."""
    d = 3.8
    x = _z(d)
    _add(x, .05, _tone(((0, 392), (.9, 587), (1.6, 523), (2.1, 440)), 2.3, .3, .5, .012), .36)
    for i in range(6):
        _add(x, .1 + i * .33, _drip(500 + 40 * i), .28)
    _add(x, 2.6, _ping(784, 1.0, 5, (1, .3, .1)), .5)
    return x


def mapflaps():
    """A sea chart rolls open in the wind; off he goes, trunk and compass and all; a hand turns him round."""
    d = 3.6
    x = _z(d)
    for i in range(6):
        _add(x, .03 + i * .11, _flap(1. + .1 * i), .6)
    for i in range(8):
        _add(x, .9 + i * .2, _hit(.05, 150, 700, 45), .42)
        _add(x, .95 + i * .2, _ping(415 + 50 * (i % 2), .12, 24, (1, .4)), .16)
    _add(x, 2.6, _creak(.4, 200, 330), .32)
    return x


def nestwarm():
    """Red sand at night; a lantern jumps on; feathers; under them something warm knocks from inside: tk, tk, crack, peep."""
    d = 5.2
    x = _z(d)
    n = int(5.0 * SR)
    _add(x, .02, _noise(n, 80, 340) * np.hanning(n), .24)
    _add(x, .5, _hit(.05, 300, 1100, 70), .6)
    _add(x, 1.5, _tone(((0, 175), (.3, 262), (.8, 147)), .9, .08, .3, .03), .5)
    for i in range(4):
        _add(x, 2.3 + i * .16, _flap(.8), .5)
    for t in (3.3, 3.5, 3.85):
        _add(x, t, _hit(.03, 350, 1300, 90), .5)
    for i, t in enumerate((4.2, 4.5)):
        _add(x, t, _tone(((0, 880 + 90 * i), (.08, 1240), (.14, 1000)), .16, .02, .06), .42)
    return x


NEW = {f.__name__: f for f in (
    windlass, wetrope, eyesopen, ladybows, centurywell, broombath, manycandles, writes, spiralaunts, lanternsround, babyward, tubgallop, mudboil, mudjump, mudout, ladywrites, oddscale, rubrock,
    bigrater, rustheap, heavystone, fishsleeve, dreamsail, fishslide, roomfills, glassleaves, leafshrinks, moonsunroom, globespin, rulership, carpetsea, hotcold, wheelspin, nestingjars, harbourdark,
    commablink, bowlhush, topcork, parasolsinks, slowgyre, emptycradle, silverclimb, stomachgone, sandwichtower, snailtaxi, grasscrawl, cowstops, poresbreathe, roadoflamps, deeplift, updownline,
    bigjaws, fishchoir, spiesrise, tagblinks, kitbag, slipway26, ironheart, fivepings, seacorks, weedcurtain, cakesway, fullhouse, emptynets, doorofweed, heartdrawn, curtainopens, oiltears,
    leafsparks, drifters, sluicewheel, toastrun, ringinbucket, mapflaps, nestwarm)}
OLD = set(FX.FX)
assert not OLD & set(NEW), OLD & set(NEW)
FX.FX.update(NEW)


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMMLC"),
            [("windlass", .05, 0), ("wetrope", w(1) - .1, 0), ("eyesopen", w(2) - .1, 1), ("scream", w(2, -1) + .2, -14), ("ladybows", w(3) - .1, -2), ("centurywell", w(4) - .1, -1), ("cheer", w(5) - .1, -14), ("bubble", w(5, -1), -9), ("broombath", w(6) - .1, -1),
             ("manycandles", w(7) - .1, 0), ("writes", w(8) - .3, 1), ("tinybell", w(8, -1), -11)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMCML"),
            [("ladybows", .1, -4), ("spiralaunts", w(1) - .1, 0), ("lastglow", w(2) - .1, -5), ("sandglass", w(2, -3), -9), ("hollow", w(3, -2), -5), ("pop", w(3, -1) + .2, -8), ("lanternsround", w(4) - .1, 0), ("babyward", w(5) - .1, 0),
             ("nightglass", w(6) - .1, -9), ("yawn", w(6, -1), -10), ("tubgallop", w(7) - .1, 1), ("goldswell", w(8) - .1, -6)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMMLMLC"),
            [("fishsleeve", .1, -4), ("pfff", w(0, -1), -9), ("lidcreak", w(1) - .1, -7), ("hops", w(1, -2), -6), ("mudboil", w(2) - .2, 1), ("rocker", w(3) - .1, -6), ("bitecrack", w(3, -1), -9), ("knuckle", w(4, -3), -8), ("crowdroar", w(4, -1) - .3, -17),
             ("mudjump", w(5) + .1, 1), ("mudout", w(6) - .2, 1), ("coinroll", w(7, -1) - .2, -7), ("thud", w(7) + .1, -6), ("ladywrites", w(8) - .2, 1)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMLMLC"),
            [("beadchain", .05, -5), ("scrollroll", g(0, .45), -4), ("oddscale", w(1) - .1, 1), ("rubrock", w(2) - .1, 0), ("hops", w(3, -1) - .3, -7), ("straw" if False else "chew", w(3) - .1, -11), ("leafburst", w(4) - .1, -9), ("drip", w(4, -1), -6),
             ("bigrater", w(5) - .1, 1), ("rustheap", w(6) - .1, 1), ("whistle", w(7) - .1, -15), ("creep", w(7, -2), -10), ("heavystone", w(8) - .2, 1)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMMLMLC"),
            [("sniff", g(0, .5), -5), ("snore", .05, -11), ("fishsleeve", w(1) - .1, 0), ("dreamsail", w(2) - .2, 1), ("bigstamp", w(3, -1), -7), ("doorbang" if False else "lidcreak", w(3) - .1, -8), ("abacus", w(4) - .1, -5), ("wheelbarrow" if "wheelbarrow" in FX.FX else "carttip", w(4, -1), -9),
             ("fishslide", w(5, 1) - .2, 1), ("groan", w(6) - .05, -10), ("roadlampsoff", w(6, -2), -12), ("clock", w(7) - .1, -9), ("slowlids", w(7, -1), -8), ("roomfills", w(8) - .1, 1)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLCMCL"),
            [("glassleaves", .05, 1), ("boing", w(1, -2), -10), ("squeak", w(1), -11), ("drawer", w(2) - .1, -6), ("bigstamp", w(2, -1), -8), ("wind", w(3) - .1, -10), ("onedropfall", w(3, -1), -7), ("moonsunroom", w(4) - .1, 0), ("leafshrinks", w(5) + .1, 1),
             ("ladybows", w(6) - .1, -4), ("creep", w(7, -2), -9), ("pageturn", w(7) - .1, -7), ("globespin", w(8) - .1, 1)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMCMLM"),
            [("rulership", .05, 1), ("carpetsea", w(1) - .1, 1), ("glassleaves", w(2) - .1, -3), ("aircha" if False else "netdrop", w(3) - .1, -7), ("lonely", w(3, -1), -10), ("goldswell", w(4) - .1, -7), ("oars", w(4, 1), -10), ("hotcold", w(5) - .1, 1),
             ("netdrop", w(6) - .1, -5), ("tick", w(6, -1), -6), ("wheelspin", w(7) - .1, 1), ("seasonwheel", w(8) - .1, -4), ("beardgrow", w(8, -2), -7)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMC-LMC"),
            [("nestingjars", .1, 0), ("harbourdark", w(1) - .1, 0), ("sniff", w(2) - .05, -8), ("groan", w(2, -1), -10), ("rulership", w(3) - .1, -2), ("squeak", w(4) - .05, -9), ("lenscrack" if False else "eyesuck", w(4, -2), -8), ("bowlhush", w(5) - .2, 1),
             ("commablink", w(6) - .2, 1), ("quill", w(6, -1), -9), ("giantbreath", w(7) - .1, -9), ("onespark", w(7, -1), -9), ("topcork", w(8) - .1, 1)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMLM"),
            [("calmship", .05, -6), ("goldsurf", g(0, .5), -8), ("parasolsinks", w(1, 1) - .1, 1), ("slowgyre", w(2) - .1, 1), ("fanfare", w(3) - .1, -12), ("clothfall", w(3, -2), -3), ("pop", w(4, -1), -7), ("drawer", w(4, 1), -9), ("bubble", w(5) - .1, -7),
             ("lonely", w(6) - .1, -9), ("emptycradle", w(7) - .2, 1), ("spaceping", w(8) - .1, -11), ("glassleaves", w(8, 2), -4)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "MLCLMLMMC"),
            [("rocker", .05, -7), ("hush", g(0, .6), -9), ("lidcreak", w(1) + .3, -5), ("goldswell", w(1, -2), -7), ("silverclimb", w(2) - .2, 1), ("growup", w(3) - .1, -8), ("candlesout", w(3, -1), -6), ("menufall", w(4) - .1, -4), ("boing", w(4, -1), -6),
             ("stomachgone", w(5, -2) - .5, 1), ("sandwichtower", w(6) - .1, 1), ("dishslide", w(7) - .1, -5), ("ding", w(7, -2), -12), ("ladybows", w(8) - .1, -3), ("sniff", w(8, -1), -10)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "LMLCLMMLC"),
            [("rainfall", .05, -10), ("creep", g(0, .5), -8), ("whistle", w(1, -1) - .5, -13), ("snailtaxi", w(1, 1), 0), ("grasscrawl", w(2) - .1, 1), ("cowstops", w(3) - .1, 1), ("poresbreathe", w(4) - .1, 1), ("latefeet", w(5) - .1, -6), ("squeak", w(5, -1), -8),
             ("wind", w(6) - .1, -9), ("goldswell", w(6, 1), -8), ("clothfall", w(7) - .1, -7), ("oneclick", w(7, -1) - .1, -3), ("frogsolo", w(7, -1) + .4, -9), ("roadoflamps", w(8) - .2, 1)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLC"),
            [("spoonshake", .1, -8), ("pop", g(0, .7), -9), ("goldsurf", w(1) - .1, -8), ("bubblehall", w(1, -2), -9), ("boxsearch", w(2) - .1, -2), ("bigjaws", w(3) - .1, 1), ("deeplift", w(4) - .1, 1), ("updownline", w(5) - .1, 1), ("snore", w(6, -2), -8),
             ("groan", w(6) - .05, -9), ("bubble", w(7) - .1, -8), ("ladybows", w(7, -1) - .4, -6), ("boing", w(8), -9), ("fishchoir", w(8, 1), 1)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMMLCCL"),
            [("spiesrise", .05, 1), ("tiptoeoff", w(1) - .1, -6), ("whoosh", w(1, -1), -10), ("tagblinks", w(2) - .1, 1), ("kitbag", w(3) - .1, 1), ("slipway26", w(4) - .1, 1), ("lidcreak", w(5) - .1, -8), ("ironheart", w(5, 1) - .1, 1), ("fivepings", w(6) - .2, 1),
             ("seacorks", w(7) - .1, 1), ("cheer", w(7, 1), -13), ("photofall" if False else "knock", w(8) - .1, -8), ("goldswell", w(8, -2), -8)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LL-LMLLC-ML"),
            [("weedcurtain", .05, 0), ("lastglow", w(1) - .1, -8), ("cakesway", w(2) - .1, 1), ("fullhouse", w(3) - .1, 0), ("emptynets", w(4) - .1, 1), ("doorofweed", w(5, 1) - .1, 1), ("heartdrawn", w(6) - .2, 1), ("curtainopens", w(7) - .2, 1),
             ("sniff", w(8) - .05, -8), ("oiltears", w(8, 1), 0)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "CMLLCMCML"),
            [("leafsparks", .05, 1), ("tinybell", w(1), -10), ("noseping" if "noseping" in FX.FX else "ding", w(1, -1), -11), ("drifters", w(2) - .1, 1), ("lonely", w(3) - .1, -8), ("sluicewheel", w(4) - .1, 1), ("windlass", w(5) - .5, -4), ("eyesopen", w(5, -2) - .5, -5),
             ("toastrun", w(5, -1), -4), ("ringinbucket", w(6) - .2, 1), ("mapflaps", w(7) - .1, 1), ("nestwarm", w(8, 1) - .2, 2)])


SCENES = {f"p{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
