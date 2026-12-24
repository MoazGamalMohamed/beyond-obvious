"""Story sounds of film 47, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A ball of the stars whose guest left one shoe of six pipes: her six notes (_song) come back in every scene, loud, far, wrong, on a clock, inside a cloud.
Bells, brass, wood, paper and springs; a gate knock at the very end.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 46."""
import numpy as np
import sfx as FX
import f46_sound                                                   # registers the sounds of films 5 to 46 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _flap, _plop
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f44_sound import _jelly, _prop, _bell, _pen, _sea, _gulp, _roll
from f46_sound import _swish, _ping, _clap, _drum, _ooh, _paws, _tarr, _heart, _spr
from f45_sound import _ice, _shat, _crk, _teeth, _bee, _cric, _steam, _motor
from f32_sound import _noise, _add, _t, _z, _hit, moves, _creak, _boom
from f32_sound import _ping as _one

SR = FX.SR
R = np.random.default_rng(47000)
sin, pi = np.sin, np.pi


def _song(dt=.3, k=1.):
    """Her six notes: 6 E Q U J 5, small, larger, largest, small again; loudness as it was written on the paper."""
    x = _z(6 * dt + 1.3)
    for i, (f, a) in enumerate(((392, 6), (494, 14), (587, 26), (784, 30), (587, 19), (440, 5))):
        _add(x, i * dt, _bell(f * k, 1.2), (a / 30) ** .5 * .75)
        _add(x, i * dt, _tone(((0, f * k), (1, f * k)), dt * 1.6, .25 * dt, .8 * dt), (a / 30) ** .5 * .22)
    return x


def ballopens():
    """A curtain, a slide down a banister, stars bow."""
    return _seq(3.2, [(.0, _swish(.6, 250, 1100), .6), (.5, _tone(((0, 523), (.9, 262)), 1.0, .04, .2), .3), (1.5, _brass(392, .25), .5), (1.75, _brass(523, .5), .5), (2.4, _clap(.8), .5)])


def gownstep():
    """A light on the stairs; every step rings."""
    return _seq(3.4, [*[(.3 + .5 * i, _bell([392, 440, 523, 587, 659][i], 1.1), .4) for i in range(5)], (2.6, _ooh(196, .8), .5)])


def songclimbs():
    """She sings higher and higher; the lamps jump."""
    return _seq(3.8, [(.0, _song(.36), .9), (2.2, _song(.2, 1.5), .5)])


def clock72():
    """A dance, a clock, a thread of light goes out."""
    return _seq(4.2, [*[(.0 + .25 * i, _tock(520 if i % 2 else 460), .45) for i in range(13)], (.2, _tone(((0, 392), (1.5, 587), (3., 440)), 3.2, .5, .8), .22), (3.4, _ping([1047, 1568], .7, 6), .3)])


def trodcape():
    """Up empty stairs; a trip; six small lights."""
    return _seq(3.6, [*[(.0 + .15 * i, _wood(210 + 10 * (i % 2), 20), .45) for i in range(6)], (1.0, _hit(.18, 90, 520, 18), .8), (1.8, _song(.22, 1.5), .5)])


def skywave():
    """A wave of gold runs in from the stars, into a shoe."""
    return _seq(3.6, [(.0, _swish(1.8, 120, 800), .5), (.5, _song(.34), .8), (2.9, _plop(170), .6)])


def shoephone():
    """A shoe held like a telephone; an eye looks back."""
    return _seq(3.0, [(.1, _grit(.4, 40, 400, 1400), .4), (.7, _song(.12, 1.5), .4), (1.7, _tone(((0, 294), (.3, 494)), .4, .02, .15), .3), (2.3, _sheet(.3), .4)])


def fiftyyears():
    """Fifty years pass over a hall."""
    return _seq(3.6, [(.0, _swish(1.2, 180, 900), .4), (1.2, _swish(1.2, 900, 180), .4), *[(.3 + .5 * i, _tock(440 - 14 * i), .5) for i in range(6)], (2.8, _wood(300, 24), .4)])


def pumpkinvow():
    """A coach of a pumpkin, a vow, a crown that slips."""
    return _seq(3.4, [(.0, _roll(1.2, 60), .5), (.8, _brass(262, .3), .5), (1.1, _brass(330, .3), .5), (1.4, _brass(392, .7), .6), (2.5, _tone(((0, 440), (.3, 330)), .4, .03, .2), .25)])


def mapdrive():
    """Wheels over a big paper map."""
    return _seq(3.0, [(.0, _roll(1.8, 74), .5), *[(.2 + .45 * i, _sheet(.3), .5) for i in range(5)], (2.5, _wood(320, 26), .5)])


def bigears():
    """Two giants behind a hill; no, metal; a sheep."""
    return _seq(3.4, [(.0, _tone(((0, 98), (1.4, 131)), 1.6, .5, .5), .4), (1.7, _bell(196, 1.4), .5), (2.5, _brass(208, .4), .4)])


def threepitch():
    """Three matches at once; a ball hits the horn."""
    return _seq(3.2, [*[(.1 + .28 * i, _hit(.05, 150, 800, 44), .4) for i in range(7)], (.3, _clap(1.3, 16), .4), (2.2, _bell(165, 1.3), .7)])


def pushear():
    """Pushing a wall of metal; a handle comes off."""
    return _seq(3.0, [(.0, _creak(.9, 110, 140), .5), (.9, _grit(.6, 40, 300, 1100), .4), (1.7, _creak(.3, 240, 300), .4), (2.1, _spr(260, .5), .5)])


def broomstars():
    """The Earth turns; its hearing sweeps the stars."""
    return _seq(3.6, [(.0, _swish(2.6, 140, 600), .4), *[(.3 + .4 * i, _ping([523, 659, 587, 784, 659, 880, 784][i], .9, 6), .25) for i in range(7)]])


def startrain():
    """A train of stars goes by a window."""
    return _seq(3.4, [*[(.0 + .4 * i + .12 * j, _hit(.06, 100, 520, 36), .5) for i in range(8) for j in (0, 1)], (1.5, _tone(((0, 392), (.1, 440)), .7, .08, .3), .3), (2.6, _peep(620), .3)])


def starsand():
    """Star sand runs; loud in the middle; lamps go off."""
    return _seq(3.6, [(.0, _pour(2.4, 500, 1700), .3), (.5, _tone(((0, 330), (1.1, 330)), 2.2, 1.0, 1.0), .35), *[(2.6 + .12 * i, _click(560 - 30 * i), .4) for i in range(6)]])


def sameblink():
    """A glass and a shoe stop in the same blink."""
    return _seq(3.0, [(.0, _pour(1.2, 500, 1600), .25), (.1, _song(.19), .6), (1.7, _clap(.25, 8), .8), (2.1, _wood(280, 20), .5), (2.4, _plop(200), .5)])


def songhill():
    """A hill of golden columns; she walks over the tops."""
    return _seq(3.8, [*[(.05 + .16 * i, _bell(262 * 2 ** (min(i, 14 - i) / 7), .8), .28) for i in range(15)], (2.7, _swish(.8, 700, 160), .3)])


def quietstreet():
    """1977: a street, a knock, a dog."""
    return _seq(3.0, [(.0, _roll(.5, 60), .4), (.7, _wood(220, 18), .6), (.9, _wood(220, 18), .6), (1.1, _wood(220, 18), .6), (1.9, _brass(165, .12), .5), (2.1, _brass(156, .14), .5)])


def frameman():
    """Out of a frame steps a man; a jar: empty."""
    return _seq(3.0, [(.1, _creak(.4, 190, 240), .4), (.8, _hit(.08, 120, 600, 30), .6), (1.3, _sheet(.4), .5), (2.1, _ping(587, .7, 8), .4)])


def paperbike():
    """A bicycle, a bell, sheets like gulls."""
    return _seq(3.2, [(.0, _prop(2., 9, 14), .4), (.4, _bell(784, .5), .5), (.6, _bell(784, .5), .5), *[(.9 + .3 * i, _sheet(.25), .5) for i in range(6)]])


def papertable():
    """Folded paper runs from the table to the door."""
    return _seq(3.2, [*[(.0 + .16 * i, _sheet(.2), .45) for i in range(12)], (2.2, _pour(.5), .4), (2.8, _wood(260, 24), .4)])


def onesandtwos():
    """Counting numbers like sheep; asleep."""
    return _seq(3.8, [*[(.1 + .42 * i - .01 * i * i, _hit(.06, 140, 700, 36), .5) for i in range(4)], (1.9, _creak(.4, 200, 150), .3), (2.3, _tone(((0, 147), (.6, 165), (1.2, 131)), 1.3, .4, .5), .4)])


def sixlights():
    """Six marks light up, one under the other."""
    return _seq(3.8, [(.1, _swish(.6, 200, 700), .3), (.6, _song(.36), 1.)])


def chairtips():
    """A chair tips over, three ways; a mug pours."""
    return _seq(3.2, [(.2, _creak(.3, 220, 160), .4), (.6, _hit(.2, 80, 520, 16), .8), (1.3, _hit(.2, 90, 560, 16), .7), (1.9, _spr(200, .5), .5), (2.5, _pour(.5), .5)])


def redcircle():
    """A red pen squeaks round six marks and writes one word."""
    return _seq(3.8, [(.0, _pen(1.3), .9), (1.3, _creak(.25, 380, 440), .3), (1.7, _pen(1.1), .9), (3.0, _wood(330, 26), .6), (3.2, _ping([784, 1175], .6, 7), .3)])


def roofcall():
    """A name called from a roof; windows light up; a cat."""
    return _seq(3.4, [(.0, _tone(((0, 294), (.4, 440), (1.0, 330)), 1.2, .08, .5), .4), *[(1.2 + .22 * i, _click(520 + 40 * i), .5) for i in range(6)], (2.6, _tone(((0, 392), (.2, 494), (.5, 330)), .55, .04, .2), .22)])


def safecrack():
    """Six wheels of a vault; behind the door: bricks."""
    return _seq(3.4, [*[(.05 + .25 * i, _click(420 + 30 * i), .7) for i in range(6)], (1.8, _creak(.7, 120, 90), .6), (2.7, _wood(110, 12), .8)])


def sixblocks():
    """Six blocks shoot up, every one a tone."""
    return _seq(3.4, [*[(.05 + .2 * i, _hit(.1, 90, 560, 26), .5) for i in range(6)], (1.5, _song(.28), .8)])


def loudknob():
    """A knob: whisper, talk, storm."""
    return _seq(3.4, [(.0, _swish(.7, 160, 500), .2), (.8, _creak(.2, 300, 360), .4), (1.0, _swish(.8, 180, 800), .5), (1.7, _creak(.2, 300, 360), .4), (1.9, _swish(1.3, 200, 1500), 1.), (2.0, _brass(98, 1.0), .6)])


def numberrow():
    """Nine dancers, a wall, letters in hats."""
    return _seq(3.6, [*[(.05 + .16 * i, _hit(.07, 110 + 14 * i, 620, 34), .3 + .04 * i) for i in range(9)], (1.7, _creak(.3, 240, 320), .4), *[(2.1 + .2 * i, _hit(.1, 90, 600, 24), .75) for i in range(6)]])


def trumpetshelf():
    """A shelf of trumpets, small to very large."""
    return _seq(3.6, [*[(.05 + .2 * i, _brass(784 / 1.19 ** i, .18), .3 + .03 * i) for i in range(10)], (2.4, _swish(.4, 200, 900), .5), (2.8, _brass(98, .6), .8)])


def thirtybells():
    """One small bell; then thirty at once."""
    return _seq(3.8, [(.2, _bell(587, .9), .25), (.9, _bell(587, .9), .25), *[(1.7 + .025 * i, _bell(262 * 2 ** ((i % 10) * 2 / 12), 1.5), .22) for i in range(30)]])


def shoesings():
    """A tap of a baton, a breath; the shoe sings."""
    return _seq(4.2, [(.1, _wood(340, 28), .5), (.3, _wood(340, 28), .5), (.7, _swish(.5, 200, 800), .3), (1.2, _song(.34), 1.), (3.5, _creak(.5, 260, 150), .3)])


def hillhop():
    """A golden ball hops over six hills."""
    return _seq(3.8, [(.0, _song(.42), .7), *[(.0 + .42 * i, _hit(.08, 120, 560, 30), .5) for i in range(6)], (2.9, _swish(.7, 900, 200), .4)])


def thickbook():
    """Pages back and forth; a question of sparks."""
    return _seq(3.2, [*[(.05 + .2 * i, _sheet(.22), .5) for i in range(8)], (2.0, _ping([392, 523, 494, 659], 1., 5), .35), (2.8, _tone(((0, 262), (.3, 349)), .35, .03, .2), .25)])


def longdial():
    """A needle pushed past many small bands; then nothing."""
    return _seq(3.8, [*[(.05 + .45 * i, _brass([392, 330, 523, 294][i], .16), .35) for i in range(4)], *[(.2 + .45 * i, _hit(.06, 160, 900, 40), .4) for i in range(4)], (2.0, _swish(1.0, 700, 160), .25), (3.0, _bell(523, .8), .5)])


def canary():
    """A canary looks for the best room."""
    return _seq(3.4, [*[(.1 + .14 * i, _peep([700, 780, 740, 820][i % 4]), .35) for i in range(6)], (1.1, _creak(.3, 220, 280), .35), (1.6, _drip(420), .5), *[(2.0 + .16 * i, _bell([523, 659, 587, 784][i], 1.0), .35) for i in range(4)]])


def onebead():
    """One bead round one ball; then ten; then all the sky."""
    return _seq(3.8, [*[(.1 + .3 * i, _ping(659, .5, 8), .3) for i in range(4)], *[(1.4 + .08 * i, _ping([523, 659, 784, 880, 1047][i % 5], .7, 7), .2) for i in range(24)]])


def oilwine():
    """Oil poured like a fine wine."""
    return _seq(3.2, [(.0, _creak(.2, 320, 360), .3), (.3, _pour(.8, 240, 900), .5), (1.3, _ping(880, .8, 7), .4), (1.8, _swish(.15, 500, 1500), .4), (2.2, _gulp(), .7), (2.6, _gulp(), .5)])


def paperbird():
    """A letter becomes a bird; it lands on the gold step."""
    return _seq(3.4, [(.0, _pen(.5), .5), (.6, _sheet(.3), .5), (1.0, _wing(), .5), (1.3, _wing(), .5), (1.6, _wing(), .4), (2.2, _bell(659, 1.1), .5)])


def townsquare():
    """A fountain that is a note; a snail with a suitcase."""
    return _seq(3.4, [(.0, _pour(3.0, 300, 1100), .25), (.3, _bell(523, 1.6), .4), (1.1, _wood(240, 20), .4), (1.6, _peep(420), .35), (2.2, _bell(523, 1.), .3), (2.6, _click(480), .5)])


def woolcaps():
    """Horns, bells, a van; caps on; quiet."""
    return _seq(3.6, [(.0, _brass(220, .5), .5), (.2, _bell(440, .8), .5), (.5, _motor(1.0, 50, 44), .4), *[(1.0 + .4 * i, _hit(.1, 100, 420, 26), .6) for i in range(4)], (2.8, _cric(.7), .4)])


def keyholeeye():
    """Felt shoes; six notes under a door; an eye."""
    return _seq(3.6, [*[(.05 + .3 * i, _hit(.05, 90, 380, 40), .35) for i in range(4)], (1.3, _song(.16), .4), (2.5, _hit(.05, 200, 900, 40), .5), (2.8, _tone(((0, 330), (.2, 494)), .4, .02, .2), .3)])


def fivehearts():
    """Five hearts on springs; papers snow."""
    return _seq(3.4, [*[(.1 + .16 * i, _spr(200 + 24 * i, .5), .4) for i in range(5)], (.9, _clap(1.0), .5), *[(1.3 + .25 * i, _sheet(.3), .4) for i in range(5)], (2.6, _roll(.6, 60), .3)])


def noendscroll():
    """A drum; a proclamation without end."""
    return _seq(3.8, [(.0, _drum(.8), .7), (1.0, _tarr(.75), .6), (1.6, _sheet(.5), .5), (2.0, _roll(1.5, 90), .5), (3.4, _click(500), .4)])


def ovendoor():
    """A gate in fog, a giant shadow... one sock."""
    return _seq(3.8, [(.0, _creak(1.4, 90, 130), .6), (1.2, _boom(50, .7, 3), .6), (2.0, _boom(50, .7, 3), .4), (2.7, _bell(784, .7), .5), (3.0, _hit(.07, 160, 800, 34), .5), (3.2, _hit(.07, 160, 800, 34), .5)])


def bragalbum():
    """An album; a judge's hammer."""
    return _seq(3.0, [*[(.1 + .5 * i, _sheet(.35), .6) for i in range(3)], (1.6, _tone(((0, 262), (.5, 330)), .6, .05, .2), .25), (2.4, _wood(150, 14), .9)])


def noondish():
    """Noon; little waves hop to a dish; it turns, puzzled."""
    return _seq(3.4, [(.0, _cric(1.0), .5), (.3, _bell(523, .8), .3), *[(1.0 + .14 * i, _ping(700 + 40 * i, .4, 9), .25) for i in range(6)], (1.8, _creak(.9, 110, 150), .5), (2.8, _brass(208, .3), .3)])


def snackstall():
    """A saucer parks at a snack stall; forks bang."""
    return _seq(3.4, [(.0, _hum(((0, 165), (1., 131)), 1.2, .4), .4), (1.1, _hit(.12, 100, 560, 24), .5), *[(1.4 + .15 * i, _wood(300 + 20 * (i % 3), 26), .5) for i in range(8)], (2.7, _swish(.3, 300, 1100), .4), (3.0, _hit(.1, 110, 600, 26), .5)])


def tooearly():
    """The door is torn open: rings through the roof; pling."""
    return _seq(3.6, [(.0, _motor(.9, 56, 56), .35), (.9, _creak(.15, 260, 360), .5), (1.0, _swish(1.0, 200, 1400), .8), (1.1, _ping([523, 659, 784, 988], 1.0, 5), .35), (2.7, _bell(880, .7), .6)])


def ovensock():
    """Push, pull, squeak, pop."""
    return _seq(3.2, [(.0, _creak(.5, 240, 300), .5), (.6, _creak(.5, 300, 250), .5), (1.2, _creak(.5, 280, 380), .5), (1.8, _plop(240), .9), (2.1, _tone(((0, 330), (.4, 587)), .5, .02, .1), .25), (2.7, _ping(784, .5, 8), .5)])


def cableend():
    """Running after the stars; twang; back in the wall."""
    return _seq(3.2, [(.0, _paws(16, .08, 360), .7), (1.4, _spr(150, .8), .9), (1.6, _swish(.4, 900, 250), .5), (2.0, _hit(.2, 80, 520, 16), .9)])


def ovenhome():
    """A bow, a lunch box, a waddle home."""
    return _seq(3.4, [(.0, _swish(.3, 300, 900), .4), (.4, _wood(250, 20), .5), *[(.9 + .26 * i, _hit(.06, 120 + 16 * (i % 2), 520, 36), .5) for i in range(7)], (2.8, _tone(((0, 330), (.4, 262)), .5, .05, .3), .3)])


def beamducks():
    """A ray sweeps the hall; all duck."""
    return _seq(3.6, [*[(.0 + 1.33 * i, _swish(.7, 160, 800), .5) for i in range(3)], *[(.0 + 1.33 * i, _tock(500), .8) for i in range(3)], (1.9, _hit(.1, 100, 500, 26), .4)])


def alarmstar():
    """A star on the night table: tick, tick."""
    return _seq(3.6, [*[(.05 + .45 * i, _tock(540 if i % 2 else 480), .8 - .08 * i) for i in range(7)], (1.2, _hit(.15, 90, 360, 20), .4), (2.4, _wood(210, 18), .5), (3.2, _creak(.3, 170, 210), .35)])


def wirefield():
    """Wires in the frost; a paper strip; a beat."""
    return _seq(3.6, [(.0, _swish(1.6, 160, 600), .35), (.4, _sheet(.5), .4), *[(1.0 + .66 * i, _hit(.09, 85, 420, 26), .8) for i in range(4)]])


def starfactory():
    """A crew inside a star; hit, whistle, flash."""
    return _seq(3.6, [(.0, _motor(3.0, 40, 40), .35), *[(.3 + .8 * i, _hit(.2, 65, 420, 16), .9) for i in range(4)], *[(.7 + .8 * i, _steam(.25), .3) for i in range(3)]])


def greenjoke():
    """Paper dolls with antennae; a laboratory laughs."""
    return _seq(3.0, [*[(.05 + .3 * i, _sheet(.2), .5) for i in range(3)], *[(1.0 + .13 * i, _tone(((0, 294 + 20 * (i % 3)), (.08, 247)), .12, .02, .05), .3) for i in range(10)], (2.5, _peep(700), .3)])


def paintpots():
    """Apple? olive? moss? plop."""
    return _seq(3.2, [(.1, _wood(270, 22), .5), (.6, _wood(300, 22), .5), (1.1, _wood(330, 22), .5), (1.7, _tone(((0, 440), (.3, 196)), .35, .02, .05), .3), (2.0, _plop(120), 1.), (2.3, _pour(.4), .5), (2.8, _bub(), .6)])


def lighthouse():
    """A lamp that turns over the sea: tick, tick."""
    return _seq(3.8, [(.0, _sea(3.4), .5), *[(.2 + 1.1 * i, _tock(470), .6) for i in range(3)], *[(.2 + 1.1 * i, _swish(.8, 180, 700), .3) for i in range(3)]])


def winnerstand():
    """Cheers, a cup; the shoe flies off."""
    return _seq(3.4, [(.0, _clap(1.6), .9), (.1, _tarr(), .6), (1.8, _creak(.3, 260, 340), .4), (2.2, _swish(.4, 250, 1200), .6), (2.8, _hit(.12, 110, 600, 24), .6)])


def doorcalendar():
    """Lamps behind every door; above, only one."""
    return _seq(3.8, [*[(.1 + .3 * i, _tock(480), .5) for i in range(11)], (.4, _song(.16), .5), (2.6, _tone(((0, 262), (.9, 220)), 1., .2, .5), .25)])


def sockqueue():
    """A queue of one sock each."""
    return _seq(3.4, [*[(.05 + .22 * i, _hit(.05, 120 + 18 * (i % 4), 640, 40), .5) for i in range(12)], (1.0, _peep(560), .35), (2.0, _brass(262, .15), .35), (2.8, _creak(.25, 240, 280), .3)])


def divacomet():
    """An icy diva; a photo; a sneeze."""
    return _seq(3.4, [(.0, _swish(.9, 300, 1400), .6), *[(.3 + .15 * i, _ice(R.uniform(600, 1050), .4), .35) for i in range(6)], (1.7, _swish(.4, 300, 900), .4), (2.2, _hit(.12, 160, 1500, 26), .8), (2.3, _swish(.6, 1500, 300), .5)])


def meltlamp():
    """A hot lamp, a melting comet, a duck."""
    return _seq(3.4, [(.0, _creak(.5, 190, 230), .4), *[(.5 + .22 * i, _drip(420 + 30 * (i % 4)), .6) for i in range(9)], (2.6, _brass(392, .12), .4), (2.85, _brass(370, .14), .4)])


def voicetower():
    """The comet: ankle high. The shoe: through the bell."""
    return _seq(4.0, [(.0, _brass(131, .4), .4), (.5, _tone(((0, 262), (.3, 330), (.6, 220)), .7, .02, .1), .3), (1.3, _brass(131, .4), .4), (1.9, _song(.16), .7), (2.9, _bell(784, 1.0), .9)])


def nextstamp():
    """A stamp: next! A pirouette with wings."""
    return _seq(3.0, [(.1, _hit(.14, 80, 560, 20), .9), (.7, _swish(.8, 220, 900), .4), (1.5, _wood(240, 20), .5), (1.8, _ice(720, .5), .5), (2.3, _hit(.1, 110, 600, 28), .5)])


def twothreads():
    """Two paths across the sky run apart."""
    return _seq(3.4, [(.0, _tone(((0, 262), (2.5, 392)), 2.8, .3, .6), .3), (.0, _tone(((0, 262), (2.5, 196)), 2.8, .3, .6), .3), (2.6, _swish(.5, 400, 1300), .4)])


def shyscrap():
    """A rattle; a cookie of iron; screws fall."""
    return _seq(3.4, [*[(.05 + .12 * i, _click(380 + 50 * (i % 3)), .5) for i in range(6)], (1.0, _creak(.3, 200, 240), .4), *[(1.6 + .35 * i, _ping(700 - 50 * i, .4, 10), .35) for i in range(4)], (3.0, _tone(((0, 330), (.2, 262)), .3, .03, .15), .25)])


def scatter():
    """Rings fly up to junk and go everywhere but back."""
    return _seq(3.6, [(.0, _hum(((0, 165), (.5, 220)), .7, .4), .5), (.8, _swish(.6, 200, 1000), .4), *[(1.5 + .13 * i, _ping(520 + 70 * (i % 5), .4, 9), .28) for i in range(8)], (2.7, _bell(330, .7), .3), (3.1, _brass(156, .3), .35)])


def wheelshoe():
    """Alone with a shoe on a wheel; round and flat."""
    return _seq(3.6, [(.2, _creak(.3, 220, 280), .4), (.8, _prop(1.0, 8, 20), .5), (1.9, _hit(.22, 70, 480, 14), .9), (2.5, _ping([523, 784], .7, 6), .35), (2.9, _tone(((0, 262), (.5, 175)), .6, .05, .3), .3)])


def twobongs():
    """Two brass doors in the sky: bong, bong."""
    return _seq(3.4, [(.1, _wood(170, 14), .5), (.2, _bell(131, 1.6), .8), (1.5, _wood(170, 14), .5), (1.6, _bell(147, 1.6), .8)])


def earsprings():
    """Pling, pling; springs; an ant snores."""
    return _seq(3.4, [(.1, _ping(880, .5, 8), .5), (.5, _ping(740, .5, 8), .5), (1.0, _spr(260, .5), .5), (1.4, _spr(300, .5), .5), (2.1, _creak(.5, 90, 120), .3), (2.7, _creak(.5, 120, 90), .3)])


def twolamps():
    """Past one horn: ding. Three strokes. The second: ding."""
    return _seq(3.8, [(.0, _roll(3.2, 80), .3), (.4, _bell(659, .9), .6), *[(1.2 + .5 * i, _tock(470), .7) for i in range(3)], (2.9, _bell(784, .9), .6)])


def twoshoes():
    """Two silver domes; one shoe is cheese."""
    return _seq(3.0, [(.1, _ice(620, .8), .5), (.7, _ice(700, .8), .5), (1.3, _song(.1, 1.5), .4), (2.1, _crunch(), .7), (2.5, _gulp(), .5)])


def blackhorn():
    """One cave glows; the other: nothing but cobwebs."""
    return _seq(3.8, [(.0, _song(.2), .7), (1.7, _hum(((0, 65), (1.5, 62)), 1.8, .5), .5), (2.5, _drip(320), .5), (3.2, _drip(300), .4)])


def songruns():
    """A song that burns down like a candle, one step short."""
    return _seq(3.6, [(.0, _tone(((0, 523), (2.0, 262)), 2.3, .1, .6), .35), *[(.1 + .3 * i, _click(480), .4) for i in range(7)], (2.5, _swish(.3, 700, 200), .4), (2.9, _wood(140, 14), .6)])


def latematch():
    """Backstage: ropes; dark; a match, too late."""
    return _seq(3.6, [(.0, _creak(.7, 150, 190), .5), (.8, _roll(.7, 70), .4), (1.8, _grit(.2, 60, 600, 1700), .5), (2.0, _swish(.5, 250, 900), .4), (2.4, _song(.14), .5)])


def twodoors():
    """Left? right? the footprints meet in a flower pot."""
    return _seq(3.4, [(.0, _roll(.5, 80), .4), (.6, _creak(.3, 220, 280), .5), (1.2, _roll(.5, 80), .4), (1.8, _creak(.3, 250, 310), .5), (2.6, _hit(.12, 100, 600, 24), .6), (2.9, _tone(((0, 294), (.3, 392)), .4, .03, .15), .25)])


def twoflags():
    """Two flags in the sky; two threads."""
    return _seq(3.4, [(.1, _wood(300, 24), .6), (.6, _wood(330, 24), .6), (1.0, _swish(1.6, 180, 800), .35), (2.4, _ping([523, 659], 1., 5), .3)])


def coachback():
    """The coach runs backwards; the clock too."""
    return _seq(3.0, [(.0, _roll(1.8, 90)[::-1], .6), *[(.1 + .2 * i, _tock(420 + 20 * i), .5) for i in range(8)], (2.2, _wood(170, 14), .7)])


def hundrednights():
    """Sun, moon, sun, moon; a beard; chalk strokes."""
    return _seq(3.6, [*[(.0 + .4 * i, _swish(.35, 200, 900), .35) for i in range(7)], *[(.2 + .25 * i, _pen(.12), .5) for i in range(11)], (3.1, _tone(((0, 196), (.3, 165)), .4, .06, .2), .3)])


def shakemoneybox():
    """Shaking it, lighting into it, crawling into it."""
    return _seq(3.2, [(.0, _grit(.7, 50, 500, 1500), .6), (.9, _click(560), .6), (1.3, _creak(.4, 200, 260), .4), (1.8, _prop(1.0, 12, 22), .4), (2.8, _plop(150), .6)])


def threeboxes():
    """Silence in three sizes."""
    return _seq(3.8, [(.1, _creak(.25, 300, 340), .4), (1.2, _creak(.35, 230, 260), .45), (2.4, _creak(.5, 160, 180), .5), (3.4, _ping(1047, .3, 9), .18)])


def earshop():
    """A shop for ears; flap; a ladder goes."""
    return _seq(3.2, [(.0, _bell(784, .5), .5), (.5, _flap(), .7), (.8, _flap(), .7), (1.4, _roll(.6, 80), .4), (2.1, _tone(((0, 440), (.4, 175)), .5, .02, .08), .3), (2.6, _hit(.2, 80, 520, 16), .8)])


def dishballet():
    """Twenty seven dishes on rails turn together and bow."""
    return _seq(4.0, [(.0, _roll(1.8, 48), .6), (1.7, _creak(1.0, 100, 150), .5), (2.0, _tone(((0, 196), (1.0, 294)), 1.4, .3, .6), .35), (3.1, _hit(.14, 70, 460, 20), .7)])


def dishcrown():
    """A crown of dishes; a butterfly; all look."""
    return _seq(3.2, [(.0, _prop(1.0, 10, 24), .5), (1.1, _spr(180, .6), .7), (2.0, _wing(), .35), (2.3, _creak(.2, 340, 380), .4), (2.6, _click(620), .4)])


def finesilence():
    """Silence, served like in a fine house."""
    return _seq(3.4, [(.1, _ice(660, .9), .5), (.9, _ping([784, 988, 1175], 1.2, 5), .3), (2.0, _ping(1319, 1., 6), .3), (2.9, _wood(320, 26), .4)])


def sleepingplain():
    """Dew on sleeping dishes; one shoe sings, very small."""
    return _seq(4.2, [(.0, _cric(1.6), .6), (1.0, _drip(520), .35), (1.8, _song(.3), .35), (3.6, _swish(.5, 200, 600), .2)])


def hundredquills():
    """Hundreds of pens; feathers; a biscuit."""
    return _seq(3.4, [(.0, _pen(1.4), .5), (.3, _pen(1.6), .4), (1.0, _pen(1.6), .4), (2.4, _crunch(), .5), (2.9, _wood(280, 24), .4)])


def throneofbooks():
    """Organ light; a curtain; it is himself."""
    return _seq(3.6, [(.0, _brass(98, 1.2), .5), (.1, _brass(147, 1.1), .4), (1.4, _swish(.8, 250, 1000), .5), (2.4, _tarr(1.), .5), (3.0, _click(500), .4)])


def birdswarm():
    """Ten thousand small birds with letters."""
    return _seq(3.6, [*[(.0 + .11 * i, _wing(), .35) for i in range(24)], *[(.2 + .3 * i, _peep(620 + 60 * (i % 4)), .25) for i in range(9)], (2.9, _hit(.12, 120, 700, 26), .6)])


def catscreen():
    """Three green ones watch cats, and take notes."""
    return _seq(3.4, [(.0, _tone(((0, 392), (.2, 494), (.5, 330)), .55, .04, .2), .22), (.8, _pen(.7), .5), (1.6, _tone(((0, 440), (.2, 523), (.5, 370)), .55, .04, .2), .22), (2.3, _pen(.5), .5), (2.9, _hit(.08, 120, 560, 32), .5)])


def hotsender():
    """A machine too hot; an egg; bang, a small one."""
    return _seq(3.8, [(.0, _motor(1.9, 40, 84), .6), (.6, _steam(1.3), .4), (1.2, _grit(.7, 50, 500, 1500), .35), (2.0, _hit(.25, 60, 800, 14), 1.), (2.4, _steam(.6), .4), (3.0, _tone(((0, 196), (.5, 82)), .7, .02, .3), .4)])


def owlbox():
    """A letter box; an owl; another owl."""
    return _seq(3.0, [(.1, _creak(.25, 260, 320), .5), (.5, _tone(((0, 294), (.25, 294)), .35, .05, .1), .4), (1.3, _creak(.25, 260, 320), .5), (1.7, _tone(((0, 262), (.25, 262)), .35, .05, .1), .4), (2.4, _wood(260, 22), .5)])


def wrongstreet():
    """Left turn at the stars; not her door."""
    return _seq(3.4, [*[(.0 + .12 * i, _wing(), .3) for i in range(8)], (1.0, _creak(.3, 180, 220), .4), (1.6, _wood(240, 18), .6), (1.8, _wood(240, 18), .6), (2.6, _brass(165, .3), .4)])


def letterheap():
    """A door opens; ten thousand letters fall in."""
    return _seq(3.4, [(.0, _creak(.3, 230, 290), .5), (.5, _pour(1.4, 200, 1300), .7), *[(.6 + .1 * i, _sheet(.2), .4) for i in range(12)], (2.4, _peep(500), .4), (2.8, _tone(((0, 330), (.3, 262)), .4, .04, .2), .25)])


def lastbird():
    """A flock in the dark; the last one coughs."""
    return _seq(3.6, [(.0, _swish(3.0, 140, 500), .3), *[(.2 + .35 * i, _wing(), .3) for i in range(8)], (2.0, _hit(.06, 200, 1100, 40), .5), (2.2, _hit(.06, 200, 1100, 40), .4), (2.8, _bell(587, .8), .25)])


def gallopstop():
    """A gallop; the wheels dig in; only grass."""
    return _seq(3.4, [*[(.0 + .32 * i + .1 * j, _hit(.06, 100, 560, 34), .6) for i in range(5) for j in (0, 1)], (1.7, _creak(.6, 260, 140), .7), (2.4, _hit(.2, 80, 480, 16), .7), (2.8, _cric(.4), .5)])


def nibble():
    """A sad excavator nibbles at a palace."""
    return _seq(3.4, [(.0, _motor(2.6, 38, 44), .5), (.5, _crunch(), .7), (1.2, _crunch(), .7), (1.9, _crunch(), .6), (2.7, _tone(((0, 175), (.5, 147)), .6, .1, .3), .35)])


def molehill():
    """Digging like a dog; a bolt; a mole."""
    return _seq(3.2, [*[(.0 + .12 * i, _grit(.1, 40, 300, 1200), .5) for i in range(8)], (1.2, _ping(620, .5, 9), .5), (1.8, _plop(150), .7), (2.2, _peep(460), .4), (2.7, _hit(.08, 120, 520, 30), .4)])


def velvetlawn():
    """A swing, a small ball, far away."""
    return _seq(3.0, [(.2, _swish(.4, 250, 1300), .6), (.6, _wood(360, 30), .8), (.7, _tone(((0, 440), (.8, 784), (1.4, 392)), 1.5, .1, .3), .18), (2.4, _plop(220), .4)])


def tockball():
    """Tock. Tock. A star for the hole."""
    return _seq(3.4, [(.3, _wood(330, 26), .8), (1.0, _wood(350, 26), .8), (1.6, _wood(310, 26), .8), (2.3, _ping([784, 1047], .8, 6), .35), (2.7, _plop(240), .6)])


def pageflash():
    """Page, flash, page, flash."""
    return _seq(3.6, [*[(.0 + .6 * i, _sheet(.25), .5) for i in range(6)], *[(.35 + .6 * i, _hit(.08, 200, 1300, 34), .6) for i in range(5)], *[(.4 + .6 * i, _tone(((0, 440), (.25, 700)), .3, .1, .1), .1) for i in range(5)]])


def pageflood():
    """A flood of pages; folded into a hat."""
    return _seq(3.6, [(.0, _swish(1.6, 200, 1300), .6), *[(.1 + .11 * i, _sheet(.2), .45) for i in range(18)], (2.5, _plop(170), .6), (2.9, _sheet(.35), .6)])


def tencakes():
    """Snow, blossoms, leaves; one more candle."""
    return _seq(3.8, [*[(.0 + .7 * i, _swish(.5, 250, 900), .35) for i in range(5)], *[(.3 + .7 * i, _ping(523 * 2 ** (i * 2 / 12), .8, 6), .35) for i in range(5)], (3.3, _clap(.4, 14), .4)])


def realknight():
    """Left shoulder, right shoulder; a crown too large."""
    return _seq(3.8, [(.0, _drum(.8), .6), (1.1, _ping(587, .8, 6), .5), (1.7, _ping(740, .8, 6), .5), (2.3, _tarr(), .7), (2.4, _clap(1.3), .8)])


def beadcurtain():
    """Old pages turn into beads of light."""
    return _seq(3.6, [*[(.0 + .2 * i, _sheet(.22), .4) for i in range(8)], *[(.8 + .09 * i, _ping([523, 587, 659, 784, 880][i % 5], .5, 8), .22) for i in range(24)]])


def thousanddrawers():
    """A moth, a spring, a snoring mouse."""
    return _seq(3.4, [(.0, _roll(.4, 90), .4), (.4, _wood(230, 18), .5), (.6, _wing(), .3), (1.1, _wood(250, 18), .5), (1.3, _spr(280, .4), .5), (1.9, _wood(210, 18), .5), (2.1, _creak(.5, 100, 130), .3), (2.8, _wood(150, 14), .7)])


def scaletips():
    """A scale tips; up he goes, onto a star."""
    return _seq(3.4, [(.0, _creak(.8, 140, 110), .5), (.9, _hit(.2, 70, 480, 16), .9), (1.0, _tone(((0, 220), (.8, 784)), .9, .03, .1), .3), (2.0, _bell(784, 1.0), .5), (2.4, _creak(.4, 260, 300), .3)])


def fanwave():
    """A wave round the stand; hats fly; a happy faint."""
    return _seq(3.8, [(.0, _ooh(196, 1.0), .7), (.9, _clap(1.5), .8), (1.2, _song(.12), .5), (2.1, _swish(.6, 250, 1200), .5), (2.9, _tone(((0, 392), (.4, 262)), .5, .05, .2), .3), (3.3, _hit(.1, 90, 420, 26), .5)])


def coldclouds():
    """Sleeping clouds; three notes, very shy; three more."""
    return _seq(4.0, [(.0, _hum(((0, 73), (3.4, 78)), 3.6, .5), .4), *[(.9 + .28 * i, _bell([392, 494, 440][i], 1.), .3) for i in range(3)], *[(2.3 + .28 * i, _bell([330, 415, 370][i], 1.), .25) for i in range(3)]])


def ticklecloud():
    """An umbrella tickles a cloud: plink."""
    return _seq(3.6, [(.0, _flap(), .5), (.7, _creak(.3, 260, 300), .3), *[(1.3 + .13 * i, _tone(((0, 330 + 30 * (i % 3)), (.08, 294)), .12, .02, .05), .3) for i in range(7)], (2.7, _ping([1047, 1319], 1., 5), .6)])


def flarewhip():
    """An angry star; a whip of light; a cloud rings, and is dark."""
    return _seq(4.0, [*[(.05 + .3 * i, _boom(60, .35, 3), .5 + .1 * i) for i in range(4)], (1.3, _swish(.5, 200, 1400), .8), (1.8, _song(.12), 1.), (1.8, _hit(.25, 60, 700, 12), .6), (3.0, _tone(((0, 196), (.7, 98)), .9, .02, .5), .3)])


def cloudlamp():
    """Click: a cloud is a lamp. Click: off. Click."""
    return _seq(3.4, [(.0, _swish(.5, 200, 700), .4), (.7, _click(560), .8), (.75, _ping([523, 784], 1., 5), .3), (1.5, _click(500), .8), (2.2, _click(560), .8), (2.25, _ping([523, 784, 988], 1.1, 5), .35)])


def cloudrolls():
    """A cloud rolls down the stairs and sings."""
    return _seq(4.0, [*[(.05 + .22 * i, _hit(.09, 85, 380, 26), .5) for i in range(6)], (1.5, _song(.28), .8), (3.4, _ooh(175, .5), .4)])


def veilshop():
    """A cloud in a crown; the shoe goes in, and out behind."""
    return _seq(3.4, [(.0, _swish(.5, 300, 1200), .4), *[(.5 + .09 * i, _click(560 + 20 * i), .35) for i in range(8)], (1.6, _jelly(140, .5), .5), (2.2, _plop(190), .8), (2.6, _wood(280, 22), .5)])


def barrierdown():
    """A barrier, a red lamp, a brake."""
    return _seq(3.2, [(.0, _roll(.9, 60), .6), (.7, _bell(523, .4), .5), (.95, _bell(523, .4), .5), (1.2, _creak(.7, 280, 140), .8), (2.0, _wood(130, 12), .8), (2.5, _swish(.4, 200, 700), .4)])


def sixarms():
    """A princess with six arms; a rose; one foot bare."""
    return _seq(3.4, [(.0, _tone(((0, 330), (1.0, 494), (2., 392)), 2.2, .3, .6), .3), *[(.4 + .14 * i, _swish(.15, 350, 1100), .35) for i in range(6)], (2.2, _wing(), .3), (2.6, _ping([659, 988], .8, 6), .3)])


def onedart():
    """One dart; chalk: a line, a cat, a tree, a fish."""
    return _seq(3.6, [(.1, _wood(260, 20), .9), *[(.7 + .6 * i, _pen(.45), .7) for i in range(4)], (3.1, _tone(((0, 294), (.25, 262)), .4, .03, .2), .3)])


def relicpen():
    """A glass bell lifted; a red pen; do not touch."""
    return _seq(3.2, [(.0, _hit(.05, 100, 420, 40), .3), (.4, _hit(.05, 100, 420, 40), .3), (.9, _ice(760, .8), .5), (1.6, _creak(.3, 330, 400), .3), (2.3, _swish(.2, 300, 1100), .4), (2.7, _ice(640, .6), .6)])


def weatherhouse():
    """Out of the left door; in; out of the right."""
    return _seq(3.6, [*[(.0 + .14 * i, _click(420 + 40 * (i % 2)), .45) for i in range(8)], (1.1, _bell(587, .7), .5), *[(1.8 + .14 * i, _click(420 + 40 * (i % 2)), .45) for i in range(8)], (3.0, _bell(698, .7), .5)])


def changebulb():
    """A lid, a lamp out, another in."""
    return _seq(3.4, [(.0, _creak(.25, 280, 340), .5), (.4, _creak(.3, 380, 420), .35), (.8, _plop(260), .6), (1.2, _creak(.3, 420, 380), .35), (1.6, _click(620), .7), (1.7, _tone(((0, 262), (.2, 392), (.5, 294)), .7, .03, .2), .3), (2.7, _click(500), .7)])


def divestars():
    """A board, a breath, a jump: no splash; he floats."""
    return _seq(4.0, [(.0, _creak(.4, 160, 200), .4), (.6, _swish(.4, 200, 700), .3), (1.1, _spr(120, .8), .7), (1.8, _tone(((0, 587), (.9, 262)), 1., .05, .3), .25), (2.8, _ping([523, 659, 784, 1047], 1.1, 4), .35)])


def stillalive():
    """Feels his bolts; jumps on his own words."""
    return _seq(3.6, [(.1, _wood(260, 24), .5), (.4, _wood(300, 24), .5), (.9, _spr(170, .5), .6), (1.5, _spr(200, .5), .6), (2.1, _spr(230, .5), .6), (2.6, _tarr(), .6)])


def morningbroom():
    """A broom, one sock, a sigh."""
    return _seq(3.4, [*[(.0 + .7 * i, _grit(.45, 44, 400, 1500), .45) for i in range(4)], (2.7, _tone(((0, 262), (.6, 165)), .7, .06, .3), .35)])


def threedots():
    """A full stop rolls aside; two more; they fly."""
    return _seq(3.6, [(.0, _roll(.7, 100), .5), (.9, _hit(.09, 130, 600, 30), .6), (1.3, _hit(.09, 150, 600, 30), .6), *[(1.8 + .16 * i, _ping([523, 659, 784][i % 3], .5, 8), .35) for i in range(6)], (2.7, _wing(), .4), (2.9, _wing(), .4), (3.1, _wing(), .3)])


def lampstairs():
    """The shoe set down; a lantern lit; six small lights."""
    return _seq(4.2, [*[(.0 + .3 * i, _wood(200 + 10 * i, 20), .4) for i in range(3)], (1.0, _ice(700, .6), .4), (1.6, _grit(.2, 60, 600, 1600), .4), (1.8, _swish(.4, 250, 800), .3), (2.4, _song(.22, 1.5), .4)])


def dishflowers():
    """Dishes open like flowers and listen."""
    return _seq(4.0, [*[(.0 + .17 * i, _creak(.3, 170 + 24 * (i % 5), 220 + 24 * (i % 5)), .22) for i in range(12)], (.5, _swish(2.8, 160, 600), .3), (2.6, _ping([392, 587], 1.3, 4), .25)])


def dreambubble():
    """A ball in a bubble; pop."""
    return _seq(3.8, [(.0, _bub(), .5), (.4, _bell(784, .8), .25), (.7, _bell(659, .8), .25), (1.0, _bell(880, .8), .25), (1.3, _bell(784, .8), .25), (1.6, _bell(988, .8), .25), (3.0, _plop(320), .6), (3.1, _ping([1047, 1319], .6, 7), .3)])


def pensup():
    """Pens of every size: up!"""
    return _seq(3.0, [*[(.1 + .28 * i, _hit(.08, 130 + 20 * i, 600, 30), .5) for i in range(5)], (1.7, _swish(.3, 300, 1300), .6), (1.9, _tarr(), .5)])


def wowslide():
    """Down the W, round the o, off the w; fountains."""
    return _seq(4.2, [(.0, _tone(((0, 523), (.35, 262), (.6, 440), (.9, 262), (1.2, 523)), 1.3, .03, .1), .3), (1.3, _tone(((0, 392), (.3, 659), (.6, 392)), .7, .05, .1), .3), (2.0, _swish(.5, 250, 1100), .5), (2.6, _pour(1.3), .5), (3.4, _ice(620, .4), .4)])


def gateknock():
    """Three knocks; water under the gate; the handle turns."""
    return _seq(4.4, [(.1, _wood(110, 9), 1.1), (.55, _wood(110, 9), 1.1), (1.0, _wood(110, 9), 1.2), (1.7, _pour(1.8, 200, 800), .4), (2.4, _bub(), .5), (3.5, _creak(.6, 240, 190), .6)])


def oldtonew():
    """A glass bell curls up... and is a baby."""
    return _seq(4.4, [(.0, _sea(3.8), .4), (.8, _creak(.5, 180, 150), .3), (1.8, _tone(((0, 440), (.8, 165)), .9, .06, .2), .3), (2.8, _plop(280), .7), (2.9, _ping([659, 784, 1047, 1319], 1.1, 5), .4), (3.6, _peep(780), .4)])


NEW = {f.__name__: f for f in (
    ballopens, gownstep, songclimbs, clock72, trodcape, skywave, shoephone, fiftyyears, pumpkinvow, mapdrive, bigears, threepitch, pushear, broomstars, startrain, starsand, sameblink, songhill,
    quietstreet, frameman, paperbike, papertable, onesandtwos, sixlights, chairtips, redcircle, roofcall, safecrack, sixblocks, loudknob, numberrow, trumpetshelf, thirtybells, shoesings, hillhop,
    thickbook, longdial, canary, onebead, oilwine, paperbird, townsquare, woolcaps, keyholeeye, fivehearts, noendscroll, ovendoor, bragalbum, noondish, snackstall, tooearly, ovensock, cableend,
    ovenhome, beamducks, alarmstar, wirefield, starfactory, greenjoke, paintpots, lighthouse, winnerstand, doorcalendar, sockqueue, divacomet, meltlamp, voicetower, nextstamp, twothreads,
    shyscrap, scatter, wheelshoe, twobongs, earsprings, twolamps, twoshoes, blackhorn, songruns, latematch, twodoors, twoflags, coachback, hundrednights, shakemoneybox, threeboxes, earshop,
    dishballet, dishcrown, finesilence, sleepingplain, hundredquills, throneofbooks, birdswarm, catscreen, hotsender, owlbox, wrongstreet, letterheap, lastbird, gallopstop, nibble, molehill,
    velvetlawn, tockball, pageflash, pageflood, tencakes, realknight, beadcurtain, thousanddrawers, scaletips, fanwave, coldclouds, ticklecloud, flarewhip, cloudlamp, cloudrolls, veilshop,
    barrierdown, sixarms, onedart, relicpen, weatherhouse, changebulb, divestars, stillalive, morningbroom, threedots, lampstairs, dishflowers, dreambubble, pensup, wowslide, gateknock, oldtonew)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def v01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("ballopens", .05, 0), ("gownstep", w(1) - .15, 0), ("songclimbs", w(2) - .15, 0), ("clock72", w(3) - .15, 0), ("trodcape", w(4) - .15, 0),
             ("skywave", w(5) - .15, 0), ("shoephone", w(6) - .15, 0), ("fiftyyears", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("pumpkinvow", w(8) - .15, 0)])


def v02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("mapdrive", .05, 0), ("bigears", w(1) - .15, 0), ("threepitch", w(2) - .15, 0), ("pushear", w(3) - .15, 0), ("broomstars", w(4) - .15, 0),
             ("startrain", w(5) - .15, 0), ("starsand", w(6) - .15, 0), ("sameblink", w(7) - .15, 0), ("songhill", w(8) - .15, 0)])


def v03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("quietstreet", .05, 0), ("frameman", w(1) - .15, 0), ("paperbike", w(2) - .15, 0), ("papertable", w(3) - .15, 0), ("onesandtwos", w(4) - .15, 0),
             ("sixlights", w(5) - .15, 0), ("chairtips", w(6) - .15, 0), ("redcircle", w(7) - .15, 0), ("roofcall", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def v04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("safecrack", .05, 0), ("sixblocks", w(1) - .15, 0), ("loudknob", w(2) - .15, 0), ("numberrow", w(3) - .15, 0), ("trumpetshelf", w(4) - .15, 0),
             ("thirtybells", w(5) - .15, 0), ("shoesings", w(6) - .15, 0), ("hillhop", w(7) - .15, 0), ("thickbook", w(8) - .15, 0)])


def v05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("longdial", .05, 0), ("canary", w(1) - .15, 0), ("onebead", w(2) - .15, 0), ("oilwine", w(3) - .15, 0), ("paperbird", w(4) - .15, 0),
             ("townsquare", w(5) - .15, 0), ("woolcaps", w(6) - .15, 0), ("keyholeeye", w(7) - .15, 0), ("fivehearts", w(8) - .15, 0)])


def v06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("noendscroll", .05, 0), ("ovendoor", w(1) - .15, 0), ("bragalbum", w(2) - .15, 0), ("noondish", w(3) - .15, 0), ("snackstall", w(4) - .15, 0),
             ("tooearly", w(5) - .15, 0), ("ovensock", w(6) - .15, 0), ("cableend", w(7) - .15, 0), ("ovenhome", w(8) - .15, 0)])


def v07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("beamducks", .05, 0), ("alarmstar", w(1) - .15, 0), ("wirefield", w(2) - .15, 0), ("starfactory", w(3) - .15, 0), ("greenjoke", w(4) - .15, 0),
             ("paintpots", w(5) - .15, 0), ("lighthouse", w(6) - .15, 0), ("winnerstand", w(7) - .15, 0), ("doorcalendar", w(8) - .15, 0)])


def v08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("sockqueue", .05, 0), ("divacomet", w(1) - .15, 0), ("meltlamp", w(2) - .15, 0), ("voicetower", w(3) - .15, 0), ("nextstamp", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("twothreads", w(5) - .15, 0), ("shyscrap", w(6) - .15, 0), ("scatter", w(7) - .15, 0), ("wheelshoe", w(8) - .15, 0)])


def v09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("twobongs", .05, 0), ("earsprings", w(1) - .15, 0), ("twolamps", w(2) - .15, 0), ("twoshoes", w(3) - .15, 0), ("blackhorn", w(4) - .15, 0),
             ("songruns", w(5) - .15, 0), ("latematch", w(6) - .15, 0), ("twodoors", w(7) - .15, 0), ("twoflags", w(8) - .15, 0)])


def v10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("coachback", .05, 0), ("hundrednights", w(1) - .15, 0), ("shakemoneybox", w(2) - .15, 0), ("threeboxes", w(3) - .15, 0), ("earshop", w(4) - .15, 0),
             ("dishballet", w(5) - .15, 0), ("dishcrown", w(6) - .15, 0), ("finesilence", w(7) - .15, 0), ("sleepingplain", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def v11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("hundredquills", .05, 0), ("throneofbooks", w(1) - .15, 0), ("birdswarm", w(2) - .15, 0), ("catscreen", w(3) - .15, 0), ("hotsender", w(4) - .15, 0),
             ("owlbox", w(5) - .15, 0), ("wrongstreet", w(6) - .15, 0), ("sting", w(6, -1), -10), ("letterheap", w(7) - .15, 0), ("lastbird", w(8) - .15, 0)])


def v12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("gallopstop", .05, 0), ("nibble", w(1) - .15, 0), ("molehill", w(2) - .15, 0), ("velvetlawn", w(3) - .15, 0), ("tockball", w(4) - .15, 0),
             ("pageflash", w(5) - .15, 0), ("pageflood", w(6) - .15, 0), ("tencakes", w(7) - .15, 0), ("realknight", w(8) - .15, 0)])


def v13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("beadcurtain", .05, 0), ("thousanddrawers", w(1) - .15, 0), ("scaletips", w(2) - .15, 0), ("fanwave", w(3) - .15, 0), ("coldclouds", w(4) - .15, 0),
             ("ticklecloud", w(5) - .15, 0), ("flarewhip", w(6) - .15, 0), ("cloudlamp", w(7) - .15, 0), ("cloudrolls", w(8) - .15, 0)])


def v14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("veilshop", .05, 0), ("barrierdown", w(1) - .15, 0), ("sixarms", w(2) - .15, 0), ("sting", w(2, -1), -10), ("onedart", w(3) - .15, 0),
             ("relicpen", w(4) - .15, 0), ("weatherhouse", w(5) - .15, 0), ("changebulb", w(6) - .15, 0), ("divestars", w(7) - .15, 0), ("stillalive", w(8) - .15, 0)])


def v15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("morningbroom", .05, 0), ("threedots", w(1) - .15, 0), ("lampstairs", w(2) - .15, 0), ("dishflowers", w(3) - .15, 0), ("dreambubble", w(4) - .15, 0),
             ("pensup", w(5) - .15, 0), ("wowslide", w(6) - .15, 0), ("gateknock", w(7) - .15, 0), ("oldtonew", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"v{i:02d}": globals()[f"v{i:02d}"] for i in range(1, 16)}
