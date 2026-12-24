"""Story sounds of film 43, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A reading room at the bottom of a canyon: pages of stone that groan when they are turned, a condor's wings, a stamp, an endless paper bill; a river that talks and pours through a net; telephones that hop;
a barber for mountains, a sea with three gentlemen, a planet of ice, seven snoring continents, a wall that eats, a lift into the hot dark; a stone full of clocks; a dance round one candle; the first shells
under water; one tooth; a torn bill; and an island that takes a breath. Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 42."""
import numpy as np
import sfx as FX
import f42_sound                                                   # registers the sounds of films 5 to 42 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _swish, _flap
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f32_sound import _noise, _add, _t, _z, _hit, _ping, moves, _creak, _boom

SR = FX.SR
R = np.random.default_rng(43000)
sin, pi = np.sin, np.pi


def _slab(a=1.):
    """A page of stone comes to rest on another."""
    x = _z(.9)
    _add(x, 0, _boom(64, .6, 9), .9 * a)
    _add(x, .01, _hit(.12, 140, 900, 28), .7 * a)
    _add(x, .05, _swish(.5, 180, 700), .3 * a)
    return x


def _wing(a=1.):
    """One beat of wings as wide as a house."""
    x = _z(.8)
    _add(x, 0, _swish(.55, 60, 420), 1. * a)
    _add(x, .12, _swish(.4, 300, 1100), .30 * a)
    return x


def _pour(d, lo=240, hi=1500, a=1.):
    """Water runs: noise that breathes, with small drops in it."""
    n = int(d * SR)
    x = a * .6 * _noise(n, lo, hi) * (.65 + .35 * sin(2 * pi * 5.3 * np.arange(n) / SR + 2 * sin(2 * pi * 1.1 * np.arange(n) / SR))) * _env(d, (0, 0), (.12 * d, 1), (.7 * d, 1), (d, 0))
    for _ in range(int(9 * d)):
        _add(x, R.uniform(0, max(.01, d - .2)), _drip(R.uniform(380, 900), .3), a * R.uniform(.2, .6))
    return x


def _grit(d, k=40, lo=500, hi=2000, a=1.):
    """Sand and small stones trickle."""
    x = _z(d)
    for _ in range(int(k * d)):
        _add(x, R.uniform(0, max(.01, d - .06)), _hit(.03, lo, hi, 130), a * R.uniform(.08, .4))
    return x


def _tock(f=520, a=1.):
    """One beat of a clock."""
    x = _z(.12)
    _add(x, 0, _hit(.025, 500, 1900, 150), .6 * a)
    _add(x, .002, _boom(f, .09, 45), .5 * a)
    return x


def _bub(a=1.):
    """One bubble under water."""
    return _tone(((0, 210 * R.uniform(.8, 1.4)), (.05, 420), (.09, 610)), .10, .006, .05) * .6 * a


def _brass(f, d=.5, a=.4):
    """A small round horn far away."""
    return a * _tone(((0, f * .97), (.06, f), (d, f * .995)), d, .05, min(.2, d / 2), .006)


def _crunch(a=1.):
    x = _z(.4)
    for i in range(9):
        _add(x, .02 + .035 * i, _hit(.05, 180, 1200, 60), a * R.uniform(.35, .9))
    return x


def bookhaul():
    """A book as heavy as a wardrobe is rolled in and heaved on to a desk of walnut."""
    return _seq(2.6, [(.0, _swish(1.2, 70, 300), .7), (.35, _creak(.3, 180, 140), .4), (.9, _creak(.3, 200, 150), .4), (1.5, _slab(), 1.), (1.6, _wood(88, 9), .7), (1.9, _grit(.6, 30), .4)])


def stonepages():
    """A wing riffles pages of stone from one side to the other."""
    return _seq(2.4, [*[(.05 + .15 * i, _hit(.07, 200, 1100 + 60 * i, 45), .75) for i in range(13)], (.0, _wing(), .5), (1.2, _wing(), .4)])


def jamsteps():
    """Something small and sticky walks over paper, and wipes, and walks."""
    return _seq(2.2, [*[(.05 + .22 * i, _hit(.05, 200, 800, 60), .6) for i in range(5)], *[(.09 + .22 * i, _tone(((0, 260), (.06, 420)), .08, .01, .03), .25) for i in range(5)], (1.25, _swish(.25, 500, 1600), .4), (1.55, _swish(.25, 500, 1600), .4)])


def gaplight():
    """The wing stops; a lamp shines through a hole in the oldest book of the world."""
    return _seq(2.6, [(.0, _hit(.08, 200, 900, 30), .8), (.15, _swish(1.6, 80, 300), .4), (.5, _tone(147, 1.9, .5, 1.1), .22), (.55, _tone(174.6, 1.8, .6, 1.0), .16)])


def bigface():
    """A nose comes through torn stone paper; two clicks: one, two."""
    return _seq(1.5, [(.0, _creak(.35, 210, 330), .4), (.45, _click(620), 1.), (.95, _click(780), 1.)])


def dirhamrain():
    """One coin falls and rings, then two, then a warm golden rain."""
    return _seq(3.2, [(.0, _ping(880, .8, 5), .5), (.6, _ping(988, .7, 6), .45), *[(.9 + 2.0 * (i / 46) ** .7, _ping(R.uniform(620, 1250), .3, 14), R.uniform(.10, .3)) for i in range(46)]])


def fivecoins():
    """Five little coins and a pearl button are laid in a row, very neatly."""
    return _seq(2.4, [*[(.08 + .28 * i, _ping(760 + 45 * i, .25, 16), .4) for i in range(5)], *[(.07 + .28 * i, _wood(260, 34), .4) for i in range(5)], (1.75, _wood(420, 40), .6), (1.76, _hit(.03, 600, 1800, 120), .4)])


def sandturn():
    """An hour glass as high as a man is turned; the first grains fall."""
    return _seq(2.8, [(.0, _creak(.7, 120, 170), .5), (.72, _wood(82, 12), .9), (.9, _grit(1.8, 90, 700, 2200), .5)])


def stampface():
    """The stamp comes: a squeak of rubber, a kiss of ink, a breath on the rubber."""
    return _seq(1.7, [(.0, _swish(.22, 120, 700), .6), (.22, _boom(110, .3, 16), 1.), (.24, _tone(((0, 420), (.1, 620)), .14, .01, .06), .35), (.9, _swish(.6, 350, 1300), .3)])


def condorsail():
    """Over the edge: one wing beat, then nothing but wide air."""
    return _seq(3.6, [(.0, _wing(), 1.), (.55, _wing(), .8), (.9, _swish(2.6, 90, 520), .55), (1.6, _tone(((0, 196), (1., 247), (2., 220)), 2., .5, 1.), .12)])


def lampread():
    """A lamp is drawn along a wall; a nose reads it line by line; ding, next line."""
    return _seq(2.4, [(.0, _swish(.8, 400, 1400), .3), (.8, _ping(1046, .4, 9), .35), (.95, _swish(.8, 400, 1400), .3), (1.75, _ping(1046, .4, 9), .35), (1.9, _wood(180), .5)])


def seaopens():
    """A band of stone opens like a page and there stands a sea."""
    return _seq(2.8, [(.0, _creak(.6, 90, 130), .5), (.4, _pour(2.3, 160, 900), .8), (.7, _tone(((0, 262), (.8, 330), (1.6, 392)), 1.9, .4, .8), .15)])


def fishclap():
    """A wave slaps, falls back; on a head a fish claps with its tail."""
    return _seq(2.0, [(.0, _swish(.5, 120, 1200), 1.), (.25, _boom(90, .4, 10), .5), *[(.85 + .16 * i, _hit(.05, 300, 1500, 70), .7) for i in range(5)], (1.7, _drip(620), .6)])


def duneprints():
    """Dry wind over an old desert; one row of small steps in sand."""
    return _seq(2.8, [(.0, _swish(2.7, 160, 700), .45), *[(.4 + .3 * i, _hit(.06, 300, 1100, 55), .5) for i in range(6)]])


def wallsteps():
    """The footprints reach the edge of the world, and go on up the wall: higher and higher."""
    return _seq(2.0, [*[(.05 + .20 * i, _hit(.04, 300, 1300, 70), .6) for i in range(8)], *[(.05 + .20 * i, _tone(294 * 2 ** (i * 2 / 12), .12, .01, .06), .28) for i in range(8)]])


def pageshaft():
    """Page after page of the Earth flies up past us, each with its own tone."""
    return _seq(3.0, [(.0, _swish(2.9, 80, 500), .6), *[(.1 + .24 * i, _boom(330 / 1.10 ** i, .3, 12), .5) for i in range(11)]])


def nailman():
    """Somebody as small as a nail shakes his fists: a tiny rattle."""
    return _seq(1.4, [*[(.05 + .07 * i, _hit(.02, 700, 2200, 170), .5) for i in range(14)], (.05, _tone(((0, 700), (.2, 820), (.5, 640)), .6, .02, .2), .15)])


def linehum():
    """One thin line between two rocks, and behind it something hums."""
    return _seq(3.0, [(.0, _tone(98, 2.9, .8, 1.4), .3), (.0, _tone(98.7, 2.9, .8, 1.4), .3), (.6, _tone(196.5, 2.2, .8, 1.2), .10)])


def coldtouch():
    """A claw on a very cold line: tss, a jump back, a shiver."""
    return _seq(1.7, [(.0, _hit(.3, 700, 2300, 16), .5), (.2, _boom(220, .1, 30), .6), *[(.5 + .055 * i, _hit(.02, 700, 2100, 160), .4) for i in range(16)]])


def sandwakes():
    """Grain by grain an old beach wakes up under a finger."""
    return _seq(2.8, [(.0, _grit(1.2, 60, 600, 2000), .5), (.7, _pour(2., 200, 1000), .6), (1.4, _tone(((0, 440), (.3, 494)), .7, .1, .4), .10)])


def micashiver():
    """A finger as big as a house shivers; glitter falls out of black rock."""
    return _seq(2.0, [*[(.0 + .06 * i, _hit(.05, 90, 500, 60), .5) for i in range(26)], *[(.3 + .13 * i, _ping(R.uniform(900, 1500), .2, 20), .16) for i in range(12)]])


def doughforge():
    """The hall where the black rock was made: folds as soft as dough, slow, glowing."""
    return _seq(3.2, [(.0, _swish(3., 50, 260), 1.), (.2, _boom(48, 1.4, 3), .6), (1.2, _boom(42, 1.6, 3), .6), (.8, _creak(1.1, 70, 100), .4), (2.1, _creak(.8, 90, 65), .4)])


def shrugbolts():
    """A shrug, with two small springs in the shoulders."""
    return _seq(1.1, [(.0, _tone(((0, 280), (.1, 430)), .18, .01, .1), .4), (.45, _tone(((0, 430), (.12, 250)), .22, .01, .12), .4), (.47, _wood(240), .4)])


def nothinggate():
    """The line opens a finger wide, an arm wide, a gate; and behind it: nothing."""
    return _seq(3.4, [(.0, _creak(1.4, 60, 45), .8), (.1, _grit(1.2, 40, 200, 900), .5), (1.4, _swish(1.9, 60, 240), .8), (1.6, _tone(65.4, 1.7, .5, 1.1), .4)])


def dinoparade():
    """A whole parade of dinosaurs marches over a palm, no bigger than biscuits."""
    return _seq(2.8, [*[(.05 + .22 * i, _boom(150 - 30 * (i % 2), .15, 24), .6) for i in range(12)], *[(.16 + .22 * i, _hit(.03, 400, 1300, 100), .25) for i in range(12)], (.3, _brass(392, .3), .4), (.75, _brass(523, .3), .4), (1.2, _brass(440, .3), .4), (1.65, _brass(587, .6), .4)])


def fivecarpets():
    """Five carpets of time roll out through a gap, one after the other."""
    return _seq(3.0, [*[(.05 + .52 * i, _swish(.6, 150 + 30 * i, 900), .7) for i in range(5)], *[(.5 + .52 * i, _boom(82 + 12 * i, .3, 13), .6) for i in range(5)]])


def mothdrawer():
    """Empty rails, a drawer: one moth."""
    return _seq(2.2, [(.0, _creak(.35, 260, 200), .4), (.35, _wood(120, 16), .7), *[(.7 + .055 * i, _swish(.05, 300, 900), .5) for i in range(20)], (1.9, _ping(700, .3, 12), .2)])


def canyonrun():
    """Brown water throws itself between walls, boats jump over it."""
    return _seq(3.4, [(.0, _pour(3.3, 90, 1100), 1.2), (.5, _boom(74, .5, 9), .7), (1.3, _boom(66, .6, 8), .7), (2.2, _boom(78, .5, 9), .6), (1.32, _creak(.25, 210, 160), .4)])


def washtub():
    """A tub, one oar, one claw: round and round, faster."""
    return _seq(2.6, [*[(.05 + .42 * i, _swish(.36, 200 + 30 * i, 1100), .7) for i in range(6)], *[(.3 + .42 * i, _drip(420 + 60 * i), .5) for i in range(5)], (2.2, _wood(160, 14), .5)])


def tenhats():
    """Ten hats are lifted, one after the other."""
    return _seq(2.2, [*[(.05 + .17 * i, _tone(330 * 2 ** ([0, 2, 4, 5, 7, 9, 11, 12, 14, 16][i] / 12), .13, .008, .07), .32) for i in range(10)], *[(.04 + .17 * i, _swish(.1, 500, 1500), .3) for i in range(10)]])


def spyglass():
    """A spyglass is pulled out: clack, clack, clack; and turned round."""
    return _seq(1.8, [*[(.05 + .22 * i, _hit(.04, 400, 1700, 80), .7) for i in range(3)], *[(.0 + .22 * i, _swish(.15, 300, 900), .3) for i in range(3)], (1.0, _swish(.4, 200, 800), .4), (1.45, _wood(230), .5)])


def nutboat():
    """A boat meets a rock and opens like a nut; tins and barrels."""
    return _seq(3.0, [(.0, _boom(58, .8, 7), 1.1), (.0, _hit(.25, 150, 1500, 16), 1.), (.12, _creak(.4, 160, 90), .7), *[(.45 + .17 * i, _ping(R.uniform(340, 700), .2, 22), .35) for i in range(8)], (.5, _pour(2.4, 160, 1200), .7)])


def blankboard():
    """A board is wiped, turned, wiped: empty on both sides."""
    return _seq(2.0, [(.0, _swish(.3, 400, 1500), .5), (.35, _swish(.3, 400, 1500), .5), (.8, _wood(200, 16), .6), (1.05, _swish(.3, 400, 1500), .5), (1.5, _wood(170, 16), .5)])


def hatback():
    """The water grows calm; a hat slides back; a wide chord of rock."""
    return _seq(3.2, [(.0, _pour(1.6, 160, 700), .5), (.8, _swish(.3, 300, 1000), .3), (1.2, _tone(131, 1.9, .4, 1.1), .22), (1.25, _tone(196, 1.8, .5, 1.1), .18), (1.3, _tone(294, 1.8, .6, 1.1), .10)])


def bookstack():
    """A thick old book is put down aslant, a flat one on top: it does not wobble."""
    return _seq(2.0, [(.0, _slab(), .8), (.55, _creak(.25, 200, 170), .3), (1.0, _slab(), .9), (1.35, _tock(300), .4)])


def nicheeyes():
    """The lamps go out one by one; in the dark, eyes open: wet, cold, stony, hot."""
    return _seq(3.0, [*[(.05 + .22 * i, _hit(.05, 200, 1000, 50), .7) for i in range(5)], (1.35, _drip(400), .6), (1.7, _ping(1180, .5, 9), .25), (2.05, _hit(.1, 120, 600, 30), .7), (2.4, _swish(.5, 200, 700), .5)])


def riverchair():
    """A river sits down on a chair and drips with a bad conscience."""
    return _seq(2.4, [(.0, _pour(1.1, 200, 1200), .9), (1.0, _creak(.25, 190, 150), .4), (1.3, _drip(520), .7), (1.65, _drip(470), .6), (2.05, _drip(430), .6)])


def riversaw():
    """Water lies down on a striped cake and saws a canyon."""
    return _seq(3.0, [*[(.05 + .36 * i, _swish(.32, 220 + 70 * (i % 2), 1200), .8) for i in range(8)], (.0, _grit(2.9, 40, 400, 1500), .5), (2.4, _slab(), .5)])


def netchase():
    """A wheel, a butterfly net, a river that is faster."""
    return _seq(2.8, [(.0, _pour(2.7, 260, 1300), .6), *[(.2 + .5 * i, _swish(.22, 300, 1500), .8) for i in range(5)], *[(.0 + .11 * i, _hit(.03, 150, 700, 90), .4) for i in range(24)]])


def throughnet():
    """Caught! And twenty thin streams pour out below."""
    return _seq(2.4, [(.0, _swish(.25, 250, 1300), .9), (.25, _brass(523, .25), .4), (.7, _pour(1.6, 400, 1700), .9), (2.0, _tone(((0, 520), (.12, 300)), .22, .01, .1), .35)])


def tickled():
    """A river tickles and laughs till the foam flies."""
    return _seq(2.6, [*[(.05 + .11 * i, _tone(((0, 480 + 50 * (i % 3)), (.05, 640)), .09, .01, .04), .4) for i in range(18)], (.0, _pour(2.5, 350, 1500), .5)])


def sixcandles():
    """Six matches, six small flames; one very wet breath."""
    return _seq(3.0, [*[(.05 + .22 * i, _hit(.07, 600, 2200, 40), .4) for i in range(6)], *[(.09 + .22 * i, _tone(262 * 2 ** ([0, 4, 7, 12, 16, 19][i] / 12), .3, .01, .2), .2) for i in range(6)], (1.6, _swish(.5, 200, 700), .6), (2.0, _pour(1., 200, 1300), 1.)])


def candleavenue():
    """Five hundred candles in a row light up to the horizon."""
    return _seq(3.2, [*[(.05 + 2.8 * (i / 60) ** .8, _tone(330 * 2 ** (i * .4 / 12), .12, .01, .07), .16) for i in range(60)], (.0, _swish(3.1, 160, 700), .4)])


def rivercradle():
    """A cradle rocks; one drop falls in."""
    return _seq(2.8, [(.0, _creak(.45, 170, 210), .4), (.65, _creak(.45, 210, 170), .4), (1.3, _creak(.45, 170, 210), .35), (2.0, _drip(660, .8), .9), (2.15, _tone(((0, 523), (.2, 659)), .5, .03, .3), .2)])


def bookcover():
    """A river lifts the cover of the greatest book there is."""
    return _seq(3.0, [(.0, _creak(1.1, 55, 80), .9), (.5, _pour(2.3, 200, 1000), .6), (1.2, _tone(((0, 196), (.5, 294), (1., 392)), 1.7, .3, .8), .2)])


def fivephones():
    """Five telephones hop on their shelves."""
    return _seq(2.8, [*[(.02 + .045 * i, _ping(700 + 110 * (i % 2), .10, 26), .28) for i in range(24)], *[(1.4 + .045 * i, _ping(560 + 90 * (i % 2), .10, 26), .28) for i in range(24)], *[(.1 + .3 * i, _wood(210), .5) for i in range(8)]])


def cranecall():
    """A bow, a line that crackles, a far tower in the haze."""
    return _seq(2.6, [(.0, _click(560), .8), (.1, _grit(.8, 60, 700, 1900), .25), (.7, _tone(((0, 392), (.3, 440), (.8, 330)), 1., .1, .4), .3), (.9, _ping(587, 1.5, 2.5), .25)])


def puffintears():
    """A small fat puffin weeps into a hand set; his books float."""
    return _seq(2.6, [*[(.05 + .42 * i, _tone(((0, 430), (.10, 520), (.28, 360)), .32, .03, .12, .02), .35) for i in range(4)], *[(.3 + .27 * i, _drip(560 + 40 * (i % 3)), .5) for i in range(8)]])


def owlskates():
    """Roller skates along a shelf without end, faster and faster."""
    return _seq(3.0, [*[(3. * (i / 34) ** .75, _hit(.05, 180, 1100, 50), .5) for i in range(33)], (.0, _swish(2.9, 200, 900), .6), (2.2, _tone(((0, 340), (.2, 300)), .4, .05, .2), .3)])


def pinthread():
    """A thread runs from pin to pin over a globe: plick, plick, plick."""
    return _seq(2.0, [*[(.1 + .5 * i, _ping(880 + 120 * i, .25, 15), .4) for i in range(3)], *[(.2 + .5 * i, _tone(((0, 300), (.3, 460)), .3, .05, .1), .2) for i in range(3)], (1.55, _wood(100, 10), .8)])


def towerstack():
    """A column of pages is pulled out of the ground, up and up and up."""
    return _seq(3.2, [(.0, _creak(2.6, 60, 130), .7), *[(.3 + .3 * i, _boom(80 * 2 ** (i * 2 / 12), .25, 14), .5) for i in range(9)], (.0, _swish(3., 80, 400), .5)])


def earthpeel():
    """The Earth is peeled in one long spiral."""
    return _seq(2.8, [(.0, _creak(2.2, 190, 120), .4), (.0, _swish(2.5, 250, 1100), .6), (2.3, _wood(130, 12), .5), *[(.3 + .35 * i, _hit(.05, 300, 1400, 60), .35) for i in range(6)]])


def slabdesk():
    """A page of rock is laid on a desk; the desk is sorry for itself."""
    return _seq(2.2, [(.0, _slab(), 1.1), (.4, _creak(.7, 150, 95), .6), (1.3, _hum(((0, 300), (.3, 240)), .5), .5)])


def barberdoor():
    """A barber's pole turns; a door springs open; a warm wind full of sand."""
    return _seq(2.6, [(.0, _ping(784, .6, 6), .3), (.12, _ping(659, .7, 5), .3), (.5, _creak(.35, 230, 330), .4), (.9, _swish(1.6, 180, 1000), .9), (1.0, _grit(1.5, 50), .5)])


def icescissors():
    """Snip, snip: scissors of ice, a fan, a watering can."""
    return _seq(2.4, [*[(.05 + .17 * i, _click(860 + 60 * (i % 2)), .7) for i in range(6)], (1.0, _swish(1.2, 200, 900), .5), (1.2, _pour(1.1, 500, 1900), .4)])


def capeswish():
    """A cape round the neck of a mountain; the chair turns."""
    return _seq(1.9, [(.0, _swish(.4, 200, 1000), .9), (.45, _creak(.8, 210, 260), .4), (1.35, _click(640), .6), (1.5, _click(700), .5)])


def yearsfall():
    """The years fall like hair, and a mountain sinks."""
    return _seq(3.2, [(.0, _swish(3.1, 250, 1100), .5), (.0, _tone(((0, 392), (3., 131)), 3.1, .2, .6), .22), (.0, _grit(3., 45), .4)])


def baldmirror():
    """A flat, shining head; a mirror; one pine bends."""
    return _seq(1.9, [(.0, _swish(.3, 300, 1200), .7), (.4, _ping(1046, 1., 4), .4), (1.1, _creak(.3, 300, 220), .3), (1.5, _tone(((0, 330), (.15, 196)), .25, .01, .12), .4)])


def rainedpages():
    """Rain washes the writing off a book on a needle of rock."""
    return _seq(3.0, [(.0, _pour(2.9, 500, 1900), .8), (.7, _sheet(.4), .6), (1.4, _sheet(.4), .6), (2.1, _sheet(.4), .6), (.2, _swish(2.4, 90, 400), .5)])


def pencilsnap():
    """A pencil as long as a mast squeaks on wet stone, and snaps."""
    return _seq(1.8, [(.0, _swish(.35, 500, 1700), .6), (.4, _swish(.35, 500, 1700), .6), (.85, _hit(.08, 300, 1900, 40), 1.), (.86, _wood(330, 30), .8), (1.3, _wood(260, 30), .4)])


def newpages():
    """A land sinks; it snows sand; golden, green, red: new pages."""
    return _seq(3.0, [(.0, _pour(1.5, 160, 700), .5), *[(.7 + .45 * i, _boom(98 * 2 ** ([0, 4, 7, 12, 16][i] / 12), .5, 7), .6) for i in range(5)], (.3, _grit(2.5, 50), .3)])


def landlever():
    """A lever, and a whole country goes up; a lever, and a wave closes over it."""
    return _seq(2.8, [(.0, _hit(.1, 120, 900, 30), .9), (.1, _creak(.9, 80, 140), .6), (1.35, _hit(.1, 120, 900, 30), .9), (1.45, _creak(.5, 140, 70), .5), (1.8, _pour(1., 160, 1100), .9)])


def paintedwave():
    """In a gold frame the painted sea swells, and jumps out."""
    return _seq(2.8, [(.0, _wood(260), .5), (.25, _wood(260), .5), (.6, _swish(1.1, 90, 500), .7), (1.4, _swish(1.2, 130, 1300), 1.2), (1.5, _boom(62, 1., 5), .7)])


def coldrowing():
    """Three gentlemen in silk row along a cold coast; a gull has an opinion."""
    return _seq(3.2, [*[(.1 + 1.0 * i, _creak(.3, 180, 230), .35) for i in range(3)], *[(.4 + 1.0 * i, _swish(.45, 200, 900), .7) for i in range(3)], (1.5, _tone(((0, 620), (.1, 800), (.3, 590)), .36, .02, .1), .22), (1.95, _tone(((0, 620), (.1, 780), (.3, 570)), .36, .02, .1), .16)])


def wigthief():
    """A gull takes off with a wig; the head beneath rings like an egg."""
    return _seq(1.9, [*[(.0 + .13 * i, _swish(.12, 250, 900), .6) for i in range(5)], (.7, _ping(784, .6, 7), .4), (1.35, _swish(.3, 300, 900), .4), (1.55, _boom(200, .12, 28), .5)])


def planetpram():
    """A pram with squeaking wheels; in it a very old baby."""
    return _seq(2.4, [*[(.05 + .36 * i, _tone(((0, 700), (.08, 860)), .12, .02, .05), .16) for i in range(6)], (.6, _ping(880, .4, 9), .25), (1.4, _hum(((0, 170), (.3, 210), (.7, 150)), .9), .6)])


def seesawboom():
    """A seesaw; the Earth remembers what it weighs."""
    return _seq(2.2, [(.0, _creak(.4, 220, 280), .4), (.6, _creak(.3, 280, 160), .4), (.95, _boom(46, 1., 5), 1.2), (1.0, _tone(((0, 300), (.9, 980)), 1., .02, .3), .28)])


def siccarwave():
    """Behind the last rock it stands; waves; three wigs rise for joy."""
    return _seq(3.2, [(.0, _swish(1.6, 90, 900), .8), (1.1, _boom(60, 1., 6), .6), (1.6, _swish(1.5, 90, 900), .7), (.7, _brass(294, .5), .4), (1.2, _brass(370, .5), .4), (1.7, _brass(440, 1.), .4)])


def rockdorm():
    """A dormitory of rocks: some snore, some may not."""
    return _seq(3.0, [*[(.05 + 1.0 * i, _swish(.65, 80, 320), .9) for i in range(3)], *[(.65 + 1.0 * i, _tone(((0, 260), (.3, 190)), .33, .05, .15), .16) for i in range(3)], *[(.2 + .5 * i, _tock(480), .4) for i in range(6)]])


def cranktheatre():
    """Four turns of a crank: a sea lies down, stands up, is cut off, is covered."""
    return _seq(3.0, [*[(.05 + .10 * i, _hit(.025, 400, 1500, 130), .4) for i in range(28)], *[(.7 + .7 * i, _ping((523, 659, 587, 784)[i], .5, 7), .32) for i in range(4)]])


def springhead():
    """A head turns on its spring: once, twice, five times."""
    return _seq(2.2, [*[(1.9 * (i / 12) ** .7, _tone(((0, 240 + 30 * i), (.09, 360 + 40 * i)), .13, .01, .06), .32) for i in range(12)], (.0, _swish(2.1, 200, 1100), .5)])


def timeshaft():
    """A hole in the sea; pendulums, one below the other, slower and slower."""
    return _seq(3.6, [(.0, _tone(73.4, 3.5, .8, 1.8), .3), *[(t, _tock(560 / 1.13 ** i, 1.), .9 / 1.08 ** i) for i, t in enumerate((.1, .35, .65, 1.0, 1.45, 2.0, 2.7))], *[(t + .15, _tock(560 / 1.13 ** i, 1.), .3) for i, t in enumerate((.1, .35, .65, 1.0, 1.45, 2.0, 2.7))]])


def wavefreezes():
    """A wave freezes in mid-air with foam and all."""
    return _seq(2.4, [(.0, _swish(.6, 120, 1100), 1.), *[(.5 + .9 * (i / 20) ** 1.3, _hit(.04, 500, 2200, 100), .55) for i in range(20)], (1.6, _tone(((0, 784), (.7, 740)), .7, .1, .4), .10)])


def wholeice():
    """The whole Earth is one skating rink: one long line round it."""
    return _seq(3.2, [(.0, _swish(1.4, 500, 1800), .4), (1.5, _swish(1.5, 500, 1800), .4), (.0, _tone(((0, 330), (1.5, 392), (3., 294)), 3.1, .6, 1.4), .15), (.0, _swish(3.1, 90, 300), .5)])


def snowearth():
    """A snowball grows and grows until it is the Earth; and sits down."""
    return _seq(2.6, [*[(.05 + .20 * i, _hit(.12, 160, 900 - 40 * i, 30), .5 + .04 * i) for i in range(9)], (2.0, _boom(50, .6, 7), 1.), (2.0, _swish(.5, 200, 800), .6)])


def iceplane():
    """A plane as long as a lorry with stones in its sole."""
    return _seq(3.0, [(.0, _swish(1.3, 130, 1000), 1.1), (.0, _creak(1.2, 70, 95), .6), (1.5, _swish(1.3, 130, 1000), 1.1), (1.5, _creak(1.2, 75, 100), .6)])


def icecuffs():
    """A brush for fingerprints as big as hills; then cuffs of ice."""
    return _seq(2.2, [*[(.0 + .22 * i, _swish(.18, 500, 1700), .4) for i in range(5)], (1.3, _ping(1046, .3, 14), .4), (1.45, _hit(.04, 500, 2100, 90), .8), (1.75, _ping(1175, .3, 14), .35), (1.88, _hit(.04, 500, 2100, 90), .8)])


def curtainleaf():
    """A curtain of stone is drawn aside: pages with ice in them."""
    return _seq(2.4, [(.0, _creak(.8, 100, 140), .5), (.2, _grit(1., 40), .4), (1.1, _ping(880, 1.1, 3.5), .25), (1.25, _ping(1109, 1., 4), .18)])


def iciclefingers():
    """Fingers of ice cannot pick up a page: clink, clink, one breaks."""
    return _seq(2.2, [*[(.05 + .15 * i, _ping((988, 1175, 1046, 1319, 1109)[i % 5], .2, 18), .3) for i in range(8)], (1.35, _hit(.06, 500, 2300, 60), .8), (1.55, _sheet(.5), .7)])


def stoneslice():
    """A slice of stone cake is cut and pushed across a plate of ice."""
    return _seq(2.0, [(.0, _swish(.4, 300, 1200), .5), (.4, _slab(), .7), (1.0, _swish(.7, 400, 1500), .5), (1.7, _ping(700, .3, 12), .25)])


def furcoat():
    """A coat three sizes too big; and under the wheels something cracks along one line."""
    return _seq(2.6, [(.0, _swish(.5, 120, 600), .9), (.5, _boom(120, .2, 20), .5), *[(1.1 + .09 * i, _hit(.05, 300, 1900, 60), .4 + .04 * i) for i in range(14)]])


def sevensnores():
    """Seven continents under one blanket snore in turns."""
    return _seq(3.6, [*[(.05 + .48 * i, _tone(((0, 78 + 9 * (i % 4)), (.25, 96 + 9 * (i % 4)), (.42, 70)), .45, .1, .15, .06), .8) for i in range(7)], *[(.3 + .48 * i, _swish(.3, 150, 500), .35) for i in range(7)]])


def blankettug():
    """One pulls to the left, one pulls to the right."""
    return _seq(2.2, [(.0, _swish(.4, 200, 900), .9), (.5, _swish(.4, 250, 1000), .9), (1.0, _swish(.4, 200, 900), .9), (1.5, _boom(80, .4, 11), .8), (.2, _creak(.3, 150, 190), .4)])


def landtears():
    """The land tears like bread, and the other half goes up."""
    return _seq(3.4, [*[(.0 + .11 * i, _hit(.09, 110, 900, 34), .6) for i in range(12)], (.9, _creak(2.2, 45, 75), .9), (1.0, _swish(2.3, 60, 300), .9), (1.1, _grit(2.1, 50, 200, 1200), .5)])


def doorbellrock():
    """He rings at a wall: a bell he has brought along himself."""
    return _seq(1.8, [(.0, _wood(150, 20), .7), (.2, _wood(150, 20), .7), (.7, _ping(988, .7, 5), .35), (.95, _ping(784, .8, 4), .35)])


def wallwalks():
    """A wall gets up on small feet and walks backwards."""
    return _seq(3.0, [*[(.1 + .48 * i, _boom(64 - 6 * (i % 2), .5, 9), .9) for i in range(6)], *[(.16 + .48 * i, _grit(.35, 60, 300, 1300), .6) for i in range(6)]])


def stonesupper():
    """A wall eats pages of stone: crunch, crunch; a burp of sand."""
    return _seq(2.8, [(.0, _crunch(), .9), (.5, _crunch(), .9), (1.0, _crunch(), .9), (1.75, _tone(((0, 92), (.2, 130), (.45, 74)), .5, .03, .2, .08), .9), (1.9, _swish(.6, 300, 1000), .4)])


def mountainscale():
    """The highest mountain in one pan, the lost pages in the other: down!"""
    return _seq(2.4, [(.0, _creak(.6, 130, 170), .5), (.7, _creak(.3, 170, 90), .5), (1.05, _boom(48, 1., 5), 1.2), (1.05, _ping(294, 1.2, 3.5), .5)])


def filebang():
    """The file is shut, stamped, the key thrown away; good night."""
    return _seq(2.2, [(.0, _hit(.12, 120, 1100, 26), 1.), (.45, _boom(110, .3, 15), .9), (.95, _swish(.35, 400, 1300), .4), (1.45, _ping(880, .3, 13), .3), (1.6, _ping(740, .3, 13), .25)])


def bedrises():
    """Under the bed something soft and hot lifts seven continents."""
    return _seq(3.4, [(.0, _boom(44, 3.2, 1.2), .7), (.0, _swish(3.2, 50, 240), .9), (.9, _creak(1.8, 85, 130), .5)])


def liftfalls():
    """A brass lift rattles down through the Earth; the pointer drops off."""
    return _seq(3.2, [*[(.0 + .09 * i, _hit(.04, 200, 1100, 70), .45) for i in range(32)], (.0, _tone(((0, 330), (3., 110)), 3., .1, .5), .18), (2.5, _ping(620, .4, 10), .4), *[(.2 + .45 * i, _ping(1046, .15, 22), .2) for i in range(6)]])


def slowdrops():
    """Glowing drops as slow as honey rise and sink."""
    return _seq(3.4, [*[(.1 + .7 * i, _tone(((0, 70), (.3, 120), (.55, 82)), .6, .12, .2), .8) for i in range(4)], (.0, _swish(3.3, 50, 260), .9)])


def magmasoup():
    """A pot as wide as a square turns over its thick soup."""
    return _seq(2.8, [*[(.1 + .4 * i, _tone(((0, 95), (.1, 170), (.16, 210)), .18, .02, .06), .8) for i in range(6)], (.0, _swish(2.7, 60, 340), .8), (2.3, _hit(.2, 600, 1800, 20), .4)])


def liftland():
    """A shoulder under a continent; up it goes; clouds bump into it."""
    return _seq(3.0, [(.0, _creak(1.5, 50, 85), .9), (.2, _hum(((0, 98), (.8, 147)), 1.3), .7), (1.7, _boom(90, .3, 12), .5), (1.9, _pour(1.1, 500, 1800), .6)])


def dustbook():
    """Page after page of dust; then somebody hums behind a back."""
    return _seq(2.4, [*[(.05 + .30 * i, _sheet(.28), .6) for i in range(4)], (1.3, _swish(.5, 300, 1100), .4), (1.75, _hum(((0, 147), (.2, 196), (.4, 165)), .6), .6)])


def hotpress():
    """A printing press deep under the Earth throws newspapers like birds."""
    return _seq(3.0, [*[(.0 + .2 * i, _boom(84, .18, 20), .7) for i in range(14)], *[(.1 + .2 * i, _hit(.05, 300, 1400, 60), .5) for i in range(14)], (1.3, _wing(), .5), (1.9, _wing(), .5), (2.4, _sheet(.4), .7)])


def flatice():
    """Ice pushes on a plain as flat as a table: feet slip, nothing moves."""
    return _seq(2.2, [*[(.05 + .16 * i, _swish(.13, 500, 1700), .5) for i in range(9)], (1.7, _tone(((0, 300), (.2, 210)), .3, .02, .15), .35)])


def slopeslide():
    """The plain is lifted on one side: whee!"""
    return _seq(2.8, [(.0, _creak(.7, 80, 130), .7), (.8, _swish(1.7, 180, 1200), 1.1), (.85, _tone(((0, 520), (.4, 760), (1.5, 390)), 1.6, .08, .4, .01), .28), (2.4, _slab(), .7)])


def bigbutton():
    """A back, a button, clack; the floor comes up."""
    return _seq(2.2, [(.0, _hit(.06, 200, 1300, 60), 1.), (.3, _boom(62, .5, 8), 1.), (.5, _swish(1.6, 90, 700), .8), (.5, _tone(((0, 110), (1.5, 392)), 1.6, .1, .4), .2)])


def cratecrane():
    """A crate, a claw hammer, a crane that bows."""
    return _seq(2.4, [(.0, _creak(.3, 260, 330), .5), (.35, _hit(.09, 200, 1500, 36), 1.), (.8, _creak(.3, 240, 300), .5), (1.1, _hit(.09, 200, 1500, 36), 1.), (1.5, _wood(140, 14), .6), (1.8, _click(560), .5)])


def stoneblinks():
    """A stone is asked. It blinks, slowly, once."""
    return _seq(2.2, [(.0, _wood(420, 30), .6), (.25, _wood(420, 30), .6), (1.1, _creak(.35, 120, 95), .4), (1.55, _boom(140, .2, 22), .4)])


def clockheart():
    """The stone opens; one clock starts, then two, then all."""
    return _seq(3.4, [(.0, _creak(.6, 180, 240), .4), *[(.8 + .30 * i, _tock(600), .7) for i in range(8)], *[(1.4 + .22 * i, _tock(480), .5) for i in range(9)], *[(1.9 + .13 * i, _tock(720), .4) for i in range(11)]])


def fridgewait():
    """A fridge hums, a candle burns down, a snail overtakes him."""
    return _seq(2.8, [(.0, _tone(98, 2.7, .3, .8), .3), (.0, _tone(147.3, 2.7, .3, .8), .12), *[(.2 + .6 * i, _tock(520), .4) for i in range(5)], (2.2, _drip(300, .3), .4)])


def layersoff():
    """Wind, water, ice: one layer after the other comes off a sleeping stone."""
    return _seq(3.2, [*[(.1 + .55 * i, _slab(.8), .55) for i in range(5)], *[(.2 + .55 * i, _swish(.5, 200 + 60 * i, 900), .4) for i in range(5)], (2.8, _tone(((0, 392), (.2, 523)), .4, .03, .2), .25)])


def sevenblankets():
    """Seven blankets are pulled off; the last one was the warm one."""
    return _seq(2.8, [*[(.05 + .27 * i, _swish(.22, 200 + 40 * i, 900 + 80 * i), .7) for i in range(7)], *[(2.05 + .05 * i, _click(700), .4) for i in range(13)]])


def dialsback():
    """Clocks like full moons run backwards, faster; and all stop at once."""
    return _seq(3.4, [*[(.05 + 2.3 * (1 - (1 - i / 26) ** 2) * .99, _tock(420 + 14 * i), .55) for i in range(26)], (2.5, _boom(82, .8, 6), .9), (2.5, _ping(587, .9, 4), .4)])


def washline():
    """A washing line of time; somebody runs along it, out of the room, over the hill."""
    return _seq(2.8, [*[(.05 + .16 * i, _hit(.04, 200, 900, 70), .5 * .93 ** i) for i in range(16)], (.0, _creak(.4, 280, 340), .3), (1.7, _sheet(.5), .5), (2.1, _sheet(.5), .4)])


def tubepost():
    """A brass tube swallows letters: flop, flop, flop, flop."""
    return _seq(2.6, [*[(.05 + .42 * i, _tone(((0, 180), (.09, 420)), .13, .01, .05), .6) for i in range(5)], *[(.12 + .42 * i, _swish(.35, 250, 1200), .5) for i in range(5)], (2.3, _hit(.2, 600, 1700, 22), .35)])


def candlecircle():
    """One candle, one table, thunder outside, and everybody is here."""
    return _seq(3.6, [(.0, _boom(40, 2.4, 1.9), .9), (.05, _swish(2.2, 50, 320), 1.), *[(1.3 + .6 * i, _wood(170, 22), .4) for i in range(4)]])


def boltdoors():
    """Bolt, bolt, bolt; and one very small bolt."""
    return _seq(2.6, [*[(.05 + .6 * i, _creak(.18, 170, 240), .45) for i in range(3)], *[(.25 + .6 * i, _hit(.09, 150, 1300, 36), 1.) for i in range(3)], (1.95, _creak(.12, 500, 620), .25), (2.15, _hit(.03, 700, 2100, 120), .5)])


def ramcontinents():
    """Two continents run at each other like rams."""
    return _seq(3.2, [*[(.05 + .15 * i, _boom(72, .2, 16), .5) for i in range(5)], (.85, _boom(38, 1.8, 2.6), 1.4), (.85, _hit(.3, 90, 1100, 12), 1.), (1.1, _creak(1.6, 50, 90), .8), (1.3, _grit(1.8, 60, 300, 1500), .6)])


def pocketshake():
    """Two suspects are held by the feet and shaken: clack, clack."""
    return _seq(2.4, [*[(.05 + .16 * i, _hit(.06, 250, 1500, 55), .65) for i in range(14)], *[(.0 + .32 * i, _swish(.2, 150, 700), .4) for i in range(7)]])


def teamwork():
    """One carries, one holds, one scrapes, one drinks: a well rehearsed team."""
    return _seq(2.8, [*[(.05 + .62 * i, _boom(98, .25, 14), .7) for i in range(4)], *[(.2 + .62 * i, _swish(.22, 400, 1500), .5) for i in range(4)], *[(.38 + .62 * i, _wood(260), .5) for i in range(4)], (1.9, _pour(.9, 250, 1300), .6)])


def allofthem():
    """You? and you? and you? and... all of them?"""
    return _seq(2.6, [*[(.05 + .42 * i, _brass(262 * 2 ** ([0, 1, 3, 4][i] / 12), .28), .5) for i in range(4)], (1.8, _brass(220, .7), .5), (1.8, _brass(311, .7), .4), (1.82, _boom(58, .7, 6), .6)])


def cakequarrel():
    """Knives, rulers, and one piece of cake that flies to and fro."""
    return _seq(2.4, [*[(.05 + .2 * i, _hit(.04, 400, 1900, 90), .45) for i in range(10)], *[(.1 + .55 * i, _swish(.4, 250, 1100), .5) for i in range(4)], *[(.15 + .3 * i, _hum(((0, 190 + 40 * (i % 3)), (.12, 240 + 30 * (i % 2))), .2), .35) for i in range(7)]])


def billsnake():
    """The endless bill comes back and winds itself round him."""
    return _seq(2.6, [(.0, _swish(2.4, 450, 1700), .5), *[(.1 + .11 * i, _hit(.03, 500, 1900, 120), .3) for i in range(20)], (2.2, _boom(130, .2, 20), .5)])


def onegrain():
    """One single grain of sand is picked up; it is somebody."""
    return _seq(2.2, [(.0, _click(900), .5), (.35, _ping(1318, .5, 8), .25), (.9, _peep(700), .7), (1.2, _peep(820), .7), (1.8, _drip(560), .8)])


def deltaslide():
    """Down the river as on a slide, out into the sea."""
    return _seq(3.4, [(.0, _pour(3.3, 180, 1300), 1.), (.2, _tone(((0, 440), (.8, 660), (1.8, 520), (2.8, 780)), 2.9, .1, .5, .01), .18), (2.5, _swish(.8, 100, 700), .8)])


def grainmelts():
    """Like a lump of sugar: it gets smaller, and sings."""
    return _seq(3.0, [*[(.1 + .28 * i, _bub(), .5) for i in range(10)], (.2, _tone(((0, 523), (1.2, 494), (2.6, 392)), 2.7, .2, 1.2), .16), (.0, _swish(2.9, 90, 340), .5)])


def goldspiral():
    """Two processions of small lights dance up through the water."""
    return _seq(3.2, [*[(.05 + .11 * i, _tone(262 * 2 ** ([0, 4, 7, 11, 12, 16, 19, 23][i % 8] / 12), .3, .02, .2), .13) for i in range(26)], (.0, _swish(3.1, 90, 380), .4)])


def ironstraw():
    """A long straw, a long pull; then hic, and two spoons stick."""
    return _seq(3.0, [(.0, _pour(1.6, 250, 900), .6), (.0, _tone(((0, 160), (1.5, 330)), 1.6, .1, .2, .03), .3), (1.9, _tone(((0, 330), (.06, 640)), .1, .008, .04), .5), (2.3, _ping(740, .3, 14), .4), (2.5, _ping(830, .3, 14), .4)])


def jellygarden():
    """One soft finger, and the whole garden wobbles."""
    return _seq(2.8, [*[(.3 + .16 * i, _tone(((0, 220 + 18 * i), (.07, 300 + 18 * i), (.14, 210 + 18 * i)), .18, .02, .08), .35) for i in range(13)], (.0, _swish(2.7, 80, 340), .5)])


def firsthat():
    """Something white from the sand; click; tock, tock: hard!"""
    return _seq(2.4, [(.0, _swish(.5, 300, 1200), .4), (.8, _click(780), 1.), (1.4, _wood(430, 30), .8), (1.65, _wood(430, 30), .8), (2.0, _tone(((0, 392), (.12, 523)), .3, .02, .15), .3)])


def shellspindle():
    """A spindle whirrs, golden threads run in, a shell comes out: ping."""
    return _seq(3.0, [(.0, _tone(((0, 130), (.8, 262), (2., 262)), 2.2, .2, .3, .03), .22), *[(.1 + .10 * i, _hit(.02, 500, 1600, 150), .3) for i in range(21)], (2.35, _ping(988, .6, 7), .4)])


def catwalk():
    """A fashion show under water; the last model has teeth."""
    return _seq(3.2, [*[(.05 + .30 * i, _boom(112 - 20 * (i % 2), .2, 18), .7) for i in range(8)], *[(.2 + .30 * i, _hit(.03, 500, 1500, 110), .3) for i in range(8)], (2.5, _hit(.08, 200, 1300, 40), 1.), (2.5, _boom(52, .7, 6), .8)])


def toothlamps():
    """One tooth after the other lights up; one lets go and sinks."""
    return _seq(3.4, [*[(.1 + .15 * i, _tone(294 * 2 ** ([0, 2, 3, 7, 8, 12, 14, 15, 19][i] / 12), .5, .02, .35), .16) for i in range(9)], (1.7, _tone(((0, 660), (1.5, 392)), 1.5, .1, .5, .01), .18), (.0, _swish(3.3, 60, 260), .5)])


def glassbell():
    """A bell of glass over one tooth; a bill is held against it."""
    return _seq(2.0, [(.0, _ping(1175, 1.2, 3.5), .3), (.05, _wood(200), .4), (.9, _swish(.5, 500, 1700), .4), (1.5, _wood(330), .4)])


def bonewave():
    """Bones wave back: a small wooden tune."""
    return _seq(2.4, [*[(.05 + .15 * i, _wood(262 * 2 ** ([0, 4, 7, 4, 9, 7, 12, 11, 12, 16, 14, 12][i] / 12), 24), .7) for i in range(12)], (.0, _swish(2.3, 200, 700), .2)])


def exactfit():
    """He is pushed into the gap: it fits."""
    return _seq(2.2, [(.0, _swish(.7, 150, 700), .6), (.85, _slab(), .8), (.95, _click(560), .9), (1.2, _tone(((0, 294), (.2, 440)), .8, .05, .5), .25)])


def manysmiles():
    """A hall full of people grins, one light after the other."""
    return _seq(2.8, [*[(.1 + .19 * i, _tone(330 * 2 ** ([0, 4, 7, 9, 12, 16, 14, 19, 16, 21, 24][i] / 12), .25, .01, .17), .16) for i in range(11)], (.0, _hum(((0, 165), (1., 196), (2.4, 220)), 2.6), .3), (.0, _hum(((0, 247), (1., 262), (2.4, 294)), 2.6), .2)])


def smileflash():
    """A smile, a flash: the page is found; feathers."""
    return _seq(2.0, [(.0, _creak(.35, 230, 320), .3), (.6, _ping(1175, 1.2, 3), .4), (.62, _ping(1480, 1., 4), .22), (.8, _wing(), .6), (1.3, _wing(), .4)])


def goldwriting():
    """One line of golden writing runs over everything there is."""
    return _seq(3.6, [*[(.05 + .06 * i, _swish(.07, 600, 1900), .22) for i in range(50)], (.0, _tone(((0, 262), (.9, 330), (1.8, 392), (2.7, 523)), 3.5, .5, 1.2), .2), (.0, _tone(((0, 131), (1.8, 196), (2.7, 262)), 3.5, .6, 1.2), .2)])


def billtorn():
    """Ratsch, ratsch: he who hates tearing dances in the snow of paper."""
    return _seq(2.8, [(.0, _noise(int(.35 * SR), 400, 2200) * np.hanning(int(.35 * SR)) ** .5, .8), (.55, _noise(int(.35 * SR), 400, 2200) * np.hanning(int(.35 * SR)) ** .5, .8), *[(1.1 + .2 * i, _boom(131 * (1.5 if i % 2 else 1), .2, 16), .6) for i in range(8)], *[(1.2 + .4 * i, _sheet(.3), .4) for i in range(4)]])


def tinybook():
    """A book as big as a stamp, and he sinks to the ground under it."""
    return _seq(2.4, [(.0, _slab(), .6), (.8, _peep(800, .4), .7), (1.2, _tone(((0, 392), (.8, 98)), .9, .02, .3), .3), (2.0, _boom(56, .4, 9), 1.)])


def islandbreath():
    """A small island far out draws breath..."""
    return _seq(2.9, [(.0, _swish(2.8, 70, 420) * np.linspace(.2, 1.6, int(2.8 * SR)), 1.), (.0, _tone(((0, 49), (2.7, 82)), 2.8, .6, .1), .5)])


def islandscream():
    """...and the sky rolls away over the sea like a carpet of iron."""
    return _seq(4.6, [(.0, _boom(34, 4.4, .9), 1.6), (.0, _hit(.6, 60, 700, 7), 1.2), (.1, _swish(3.6, 50, 420), 1.4), (.9, _boom(30, 3.4, 1.1), .9), (1.8, _boom(28, 2.7, 1.3), .7)])


NEW = {f.__name__: f for f in (
    bookhaul, stonepages, jamsteps, gaplight, bigface, dirhamrain, fivecoins, sandturn, stampface, condorsail, lampread, seaopens, fishclap, duneprints, wallsteps, pageshaft, nailman, linehum,
    coldtouch, sandwakes, micashiver, doughforge, shrugbolts, nothinggate, dinoparade, fivecarpets, mothdrawer, canyonrun, washtub, tenhats, spyglass, nutboat, blankboard, hatback, bookstack,
    nicheeyes, riverchair, riversaw, netchase, throughnet, tickled, sixcandles, candleavenue, rivercradle, bookcover, fivephones, cranecall, puffintears, owlskates, pinthread, towerstack,
    earthpeel, slabdesk, barberdoor, icescissors, capeswish, yearsfall, baldmirror, rainedpages, pencilsnap, newpages, landlever, paintedwave, coldrowing, wigthief, planetpram, seesawboom,
    siccarwave, rockdorm, cranktheatre, springhead, timeshaft, wavefreezes, wholeice, snowearth, iceplane, icecuffs, curtainleaf, iciclefingers, stoneslice, furcoat, sevensnores, blankettug,
    landtears, doorbellrock, wallwalks, stonesupper, mountainscale, filebang, bedrises, liftfalls, slowdrops, magmasoup, liftland, dustbook, hotpress, flatice, slopeslide, bigbutton, cratecrane,
    stoneblinks, clockheart, fridgewait, layersoff, sevenblankets, dialsback, washline, tubepost, candlecircle, boltdoors, ramcontinents, pocketshake, teamwork, allofthem, cakequarrel, billsnake,
    onegrain, deltaslide, grainmelts, goldspiral, ironstraw, jellygarden, firsthat, shellspindle, catwalk, toothlamps, glassbell, bonewave, exactfit, manysmiles, smileflash, goldwriting, billtorn,
    tinybook, islandbreath, islandscream)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "CLMLCMLMC"),
            [("bookhaul", .05, 0), ("stonepages", w(1) - .15, 0), ("jamsteps", w(2) - .15, 0), ("gaplight", w(3) - .15, 0), ("sting", w(3, -1), -10),
             ("bigface", w(4) - .15, 0), ("dirhamrain", w(5) - .15, 0), ("fivecoins", w(6) - .15, 0), ("sandturn", w(7) - .15, 0), ("stampface", w(8) - .15, 0)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCMLLC"),
            [("condorsail", .05, 0), ("lampread", w(1) - .15, 0), ("seaopens", w(2) - .15, 0), ("fishclap", w(3) - .15, 0), ("duneprints", w(4) - .15, 0),
             ("wallsteps", w(5) - .15, 0), ("pageshaft", w(6) - .15, 0), ("nailman", w(7) - .15, 0), ("linehum", w(8) - .15, 0)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("coldtouch", .05, 0), ("sandwakes", w(1) - .15, 0), ("micashiver", w(2) - .15, 0), ("doughforge", w(3) - .15, 0), ("shrugbolts", w(4) - .15, 0),
             ("nothinggate", w(5) - .15, 0), ("sting", w(5, -1), -10), ("dinoparade", w(6) - .15, 0), ("fivecarpets", w(7) - .15, 0), ("mothdrawer", w(8) - .15, 0)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "CLMLMCLMC"),
            [("canyonrun", .05, 0), ("washtub", w(1) - .15, 0), ("tenhats", w(2) - .15, 0), ("spyglass", w(3) - .15, 0), ("nutboat", w(4) - .15, 0),
             ("blankboard", w(5) - .15, 0), ("hatback", w(6) - .15, 0), ("bookstack", w(7) - .15, 0), ("nicheeyes", w(8) - .15, 0)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLL"),
            [("riverchair", .05, 0), ("riversaw", w(1) - .15, 0), ("netchase", w(2) - .15, 0), ("throughnet", w(3) - .15, 0), ("tickled", w(4) - .15, 0),
             ("sixcandles", w(5) - .15, 0), ("candleavenue", w(6) - .15, 0), ("rivercradle", w(7) - .15, 0), ("bookcover", w(8) - .15, 0)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "MCLMLCMLC"),
            [("fivephones", .05, 0), ("cranecall", w(1) - .15, 0), ("puffintears", w(2) - .15, 0), ("owlskates", w(3) - .15, 0), ("pinthread", w(4) - .15, 0),
             ("towerstack", w(5) - .15, 0), ("earthpeel", w(6) - .15, 0), ("slabdesk", w(7) - .15, 0), ("barberdoor", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCLM"),
            [("icescissors", .05, 0), ("capeswish", w(1) - .15, 0), ("yearsfall", w(2) - .15, 0), ("baldmirror", w(3) - .15, 0), ("rainedpages", w(4) - .15, 0),
             ("pencilsnap", w(5) - .15, 0), ("newpages", w(6) - .15, 0), ("landlever", w(7) - .15, 0), ("paintedwave", w(8) - .15, 0)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "CLMLMCLMC"),
            [("coldrowing", .05, 0), ("wigthief", w(1) - .15, 0), ("planetpram", w(2) - .15, 0), ("seesawboom", w(3) - .15, 0), ("siccarwave", w(4) - .15, 0),
             ("rockdorm", w(5) - .15, 0), ("cranktheatre", w(6) - .15, 0), ("springhead", w(7) - .15, 0), ("timeshaft", w(8) - .15, 0)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLCM"),
            [("wavefreezes", .05, 0), ("wholeice", w(1) - .15, 0), ("snowearth", w(2) - .15, 0), ("iceplane", w(3) - .15, 0), ("icecuffs", w(4) - .15, 0),
             ("curtainleaf", w(5) - .15, 0), ("iciclefingers", w(6) - .15, 0), ("stoneslice", w(7) - .15, 0), ("furcoat", w(8) - .15, 0)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "CLMLMCLMC"),
            [("sevensnores", .05, 0), ("blankettug", w(1) - .15, 0), ("landtears", w(2) - .15, 0), ("sting", w(2, -1), -10), ("doorbellrock", w(3) - .15, 0),
             ("wallwalks", w(4) - .15, 0), ("stonesupper", w(5) - .15, 0), ("mountainscale", w(6) - .15, 0), ("filebang", w(7) - .15, 0), ("bedrises", w(8) - .15, 0)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLC"),
            [("liftfalls", .05, 0), ("slowdrops", w(1) - .15, 0), ("magmasoup", w(2) - .15, 0), ("liftland", w(3) - .15, 0), ("dustbook", w(4) - .15, 0),
             ("hotpress", w(5) - .15, 0), ("flatice", w(6) - .15, 0), ("slopeslide", w(7) - .15, 0), ("bigbutton", w(8) - .15, 0)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCMC"),
            [("cratecrane", .05, 0), ("stoneblinks", w(1) - .15, 0), ("clockheart", w(2) - .15, 0), ("fridgewait", w(3) - .15, 0), ("layersoff", w(4) - .15, 0),
             ("sevenblankets", w(5) - .15, 0), ("dialsback", w(6) - .15, 0), ("washline", w(7) - .15, 0), ("tubepost", w(8) - .15, 0)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "CMLMCLMCL"),
            [("candlecircle", .05, 0), ("boltdoors", w(1) - .15, 0), ("ramcontinents", w(2) - .15, 0), ("pocketshake", w(3) - .15, 0), ("teamwork", w(4) - .15, 0),
             ("allofthem", w(5) - .15, 0), ("sting", w(5, -1), -10), ("cakequarrel", w(6) - .15, 0), ("billsnake", w(7) - .15, 0), ("onegrain", w(8) - .15, 0)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("deltaslide", .05, 0), ("grainmelts", w(1) - .15, 0), ("goldspiral", w(2) - .15, 0), ("ironstraw", w(3) - .15, 0), ("jellygarden", w(4) - .15, 0),
             ("firsthat", w(5) - .15, 0), ("shellspindle", w(6) - .15, 0), ("catwalk", w(7) - .15, 0), ("toothlamps", w(8) - .15, 0)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "CLMLMCLMC"),
            [("glassbell", .05, 0), ("bonewave", w(1) - .15, 0), ("exactfit", w(2) - .15, 0), ("goldswell", w(2, -1), -10), ("manysmiles", w(3) - .15, 0),
             ("smileflash", w(4) - .15, 0), ("goldwriting", w(5) - .15, 0), ("billtorn", w(6) - .15, 0), ("tinybook", w(7) - .15, 0), ("islandbreath", w(8) - .15, 0), ("islandscream", w(8, -1) - .2, 0)])


SCENES = {f"r{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
