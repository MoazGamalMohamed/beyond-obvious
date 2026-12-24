"""Story sounds of film 45, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A spy comedy in ice: a wet street, a password, a cellar with cold breath; a cooking show; a race with a crack; a bullet that cannot stop (a small angry bee, never a real shot);
a bath, a lake with one horse, a ship that yawns, a bill that does not end, three summers of crickets, a boat of newspapers and one very hard lolly.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 44."""
import numpy as np
import sfx as FX
import f44_sound                                                   # registers the sounds of films 5 to 44 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _swish, _flap
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f44_sound import _jelly, _prop, _bell, _pen, _sea, _gulp
from f32_sound import _noise, _add, _t, _z, _hit, _ping, moves, _creak, _boom

SR = FX.SR
R = np.random.default_rng(45000)
sin, pi = np.sin, np.pi


def _ice(f=900, a=1.):
    """A small knock on ice: round, glassy, short."""
    x = _z(.3)
    _add(x, 0, _ping(f, .28, 16), .5 * a)
    _add(x, 0, _ping(f * 1.5, .14, 26), .22 * a)
    _add(x, 0, _hit(.04, 300, 1500, 70), .5 * a)
    return x


def _shat(n=14, d=.9, a=1.):
    """Ice in a hundred pieces."""
    x = _z(d + .3)
    _add(x, 0, _hit(.16, 200, 1500, 22), 1. * a)
    for i in range(n):
        _add(x, d * (i / n) ** 1.5 * .95, _ice(R.uniform(620, 1150), R.uniform(.25, .6) * (1 - .6 * i / n)), a)
    return x


def _crk(d=.5, a=1.):
    """A crack runs through ice."""
    x = _z(d)
    n = int(d * 34)
    for i in range(n):
        _add(x, d * .94 * i / n, _hit(.025, 350, 1700, 110), R.uniform(.35, .9) * a)
    return x


def _teeth(d=.6, a=.6):
    """Teeth that chatter with cold."""
    x = _z(d)
    for i in range(int(d * 13)):
        _add(x, i / 13.5, _click(620 + 40 * (i % 2)), .5 * a)
    return x


def _bee(d=1., f=210, a=.4, wob=5):
    """The bullet that cannot stop: a small angry bee, near and far."""
    n = int(d * SR)
    u = np.arange(n) / SR
    ph = 2 * pi * np.cumsum(f * (1 + .16 * sin(2 * pi * wob * u))) / SR
    return a * (sin(ph) + .4 * sin(2 * ph) + .2 * sin(3 * ph)) * (.45 + .55 * sin(2 * pi * wob * .5 * u) ** 2) * _env(d, (0, 0), (.06 * d, 1), (.85 * d, 1), (d, 0))


def _cric(d=1., f=1560, a=.12):
    """A cricket far away in the warm grass."""
    x = _z(d)
    for i in range(int(d / .42)):
        for j in range(3):
            _add(x, .42 * i + .05 * j, _tone(f, .04, .01, .02), a)
    return x


def _steam(d=.8, a=.4):
    return a * _swish(d, 380, 1500)


def _motor(d, f0=60, f1=60, a=.5):
    """A small motor of long ago."""
    n = int(d * SR)
    ph = np.cumsum(np.linspace(f0, f1, n)) / SR
    return a * (np.clip(sin(2 * pi * ph), 0, 1) ** 3 * .8 + .3 * _noise(n, 120, 700)) * _env(d, (0, 0), (.08 * d, 1), (.85 * d, 1), (d, 0))


def spysteps():
    """One wheel tiptoes over wet stones; he hides behind a lamp post much too thin."""
    return _seq(2.6, [*[(.05 + .28 * i, _hit(.04, 200, 900, 60), .5) for i in range(6)], (1.8, _creak(.3, 240, 280), .3), (2.0, _drip(480), .5)])


def tashpull():
    """A moustache is pulled, long like rubber, and snaps back."""
    return _seq(2.0, [(.1, _tone(((0, 180), (.8, 420)), .85, .1, .05), .4), (.95, _hit(.05, 300, 1500, 45), .9), (1.0, _jelly(160, .4), .5)])


def oneshoe():
    """A shoe that does not belong to him flaps along; a cat clears its throat."""
    return _seq(2.2, [*[(.05 + .24 * i, _hit(.07, 120, 600, 35), .6) for i in range(5)], (1.4, _peep(420), .5), (1.65, _peep(380), .4)])


def stairsdown():
    """Down, and down: steps; somewhere below something hums."""
    return _seq(2.8, [*[(.05 + .22 * i, _wood(230 - 12 * i, 30), .5) for i in range(9)], (.8, _motor(1.9, 40, 40), .5)])


def doorslot():
    """A small window in a big door slides open; cold breath."""
    return _seq(2.2, [(.05, _creak(.25, 300, 220), .5), (.3, _wood(150, 24), .7), (.5, _steam(1.5), .7)])


def wallwhisper():
    """Two shadows whisper with their hats together."""
    return _seq(2.2, [*[(.05 + .22 * i, _swish(.16, 500, 1500), .3) for i in range(8)], (1.7, _tone(((0, 330), (.2, 300)), .3, .02, .15), .2)])


def kebabcloud():
    """He thinks, and it sizzles."""
    return _seq(2.4, [(.0, _hum(((0, 165), (.8, 175)), 1.0, .5), .5), (.8, _swish(1.5, 700, 2000), .35), *[(.9 + .12 * i, _grit(.05, 60, 700, 2100), .5) for i in range(11)]])


def bigdoor():
    """A heavy cold door swings, fog rolls over the feet."""
    return _seq(3.0, [(.0, _wood(110, 12), .8), (.2, _creak(1.4, 75, 130), .7), (.9, _steam(2.0), .9), (1.0, _boom(55, 1.6, 2.4), .6)])


def coldlab():
    """Hooks swing, teeth chatter, tea steams."""
    return _seq(2.8, [(.0, _creak(.6, 260, 300), .3), (.3, _teeth(1.0), .8), (1.1, _creak(.6, 280, 240), .3), (1.5, _teeth(1.0), .6)])


def hooklift():
    """He is hooked himself and goes up: creak, creak."""
    return _seq(2.2, [*[(.05 + .30 * i, _creak(.24, 200 + 20 * i, 240 + 20 * i), .5) for i in range(5)], (1.7, _bell(620, .4), .3)])


def convoyline():
    """A row of toy ships, one after the other, far horns."""
    return _seq(3.2, [(.0, _sea(3.1), .6), (.3, _brass(110, .8, .5), .5), (1.3, _brass(98, .9, .5), .4), (2.2, _brass(110, .7, .5), .25)])


def bigglasses():
    """Enormous binoculars are turned: and there is an eye."""
    return _seq(2.4, [(.0, _creak(.5, 340, 400), .4), (.7, _creak(.4, 400, 340), .4), (1.4, _jelly(180, .3), .5), (1.5, _wing(), .5)])


def stringplanes():
    """Two aeroplanes on strings hum over a table... and hang short."""
    return _seq(3.0, [(.0, _motor(1.8, 70, 74), .6), (1.7, _motor(.7, 60, 18), .5), (2.3, _tone(((0, 220), (.4, 110)), .5, .02, .2), .4)])


def carpetport():
    """A small runway is rolled out over the water."""
    return _seq(2.6, [(.0, _swish(1.1, 120, 800), .8), (1.1, _hit(.12, 90, 700, 20), .8), (1.3, _pour(1.0, 240, 1300), .5), *[(1.4 + .15 * i, _bell(700 + 40 * i, .3), .2) for i in range(5)]])


def waterstep():
    """A foot on the water: it is not a floor."""
    return _seq(2.2, [(.2, _pour(.8, 200, 1400), 1.), (.9, _bub(), .8), (1.05, _bub(), .8), (1.2, _bub(), .8), (1.5, _wing(), .6)])


def chalkship():
    """Chalk draws a ship, long and longer."""
    return _seq(2.6, [(.0, _pen(1.0, 6), .9), (1.05, _pen(1.3, 4), .9), (2.35, _tock(520), .6)])


def magnetfight():
    """Magnets pull at one spoon; clack."""
    return _seq(2.4, [(.0, _hum(((0, 120), (1.0, 180)), 1.2, .5), .5), (1.1, _hit(.05, 300, 1500, 60), 1.), (1.15, _ping(740, .6, 9), .4), (1.6, _ping(740, .4, 9), .2)])


def floatlist():
    """A pen crosses out; books, a mattress go glug."""
    return _seq(2.8, [(.0, _pen(.3, 14), .7), (.45, _pen(.3, 14), .7), *[(.9 + .14 * i, _bub(), .8) for i in range(10)], (2.4, _sheet(.3), .6)])


def ideafountain():
    """Ideas come out of a head like toys out of a cannon: pop, pop, pop."""
    return _seq(3.0, [*[(.05 + .30 * i, _tone(((0, 200 + 25 * i), (.07, 480 + 30 * i)), .12, .006, .05), .6) for i in range(9)], *[(.25 + .31 * i, _wood(220 + 30 * (i % 3), 28), .3) for i in range(8)]])


def fatletter():
    """An envelope too thick for the slot: push... flop."""
    return _seq(2.6, [*[(.05 + .30 * i, _sheet(.25), .7) for i in range(4)], (1.4, _creak(.4, 180, 240), .5), (1.9, _hit(.14, 90, 600, 18), 1.)])


def casechain():
    """A suitcase on a chain walks on water."""
    return _seq(2.8, [*[(.05 + .22 * i, _ping(960 + 60 * (i % 3), .12, 24), .3) for i in range(10)], *[(.1 + .44 * i, _drip(440), .6) for i in range(5)], (.0, _sea(2.7), .4)])


def longscroll():
    """A scroll unrolls, over his hat, over the floor."""
    return _seq(2.6, [(.0, _sheet(.5), .8), (.3, _swish(1.6, 300, 1400), .5), (1.7, _sheet(.4), .6), (2.2, _wood(280, 34), .5)])


def icecart():
    """A shopping trolley on ice; a walrus at the till: ding, for nothing."""
    return _seq(2.8, [(.0, _creak(.9, 320, 380), .3), *[(.1 + .2 * i, _ice(700 + 60 * (i % 3)), .3) for i in range(6)], (1.5, _brass(92, .5, .6), .7), (2.1, _bell(784, .7), .7)])


def coalfurnace():
    """A furnace with a big appetite: coal, roar, one spoonful of iron."""
    return _seq(3.0, [(.0, _grit(.6, 60, 200, 1100), 1.), (.5, _swish(1.6, 60, 480), 1.2), (.5, _boom(48, 1.5, 2.4), .8), (2.3, _ping(520, .6, 8), .5)])


def hundredone():
    """A mountain of coal rattles up: a hundred; and on the other side just one."""
    return _seq(3.2, [*[(.04 + .055 * i, _wood(150 + 20 * (i % 5), 26), .3 + .008 * i) for i in range(32)], (2.4, _tone(660, .6, .01, .4), .5), (2.4, _ice(880), .5)])


def shipjuice():
    """The ship melts in a glass; a straw: slurp."""
    return _seq(2.6, [(.0, _ice(900), .6), (.25, _ice(760), .5), (.5, _pour(.8, 260, 1300), .4), *[(1.3 + .055 * i, _bub(), .4 + .03 * i) for i in range(14)], (2.2, _gulp(), .6)])


def questionice():
    """An ice question mark drips onto its own dot."""
    return _seq(2.6, [(.0, _tone(((0, 247), (.5, 370)), .8, .05, .4), .3), (.9, _drip(520), .8), (1.5, _drip(560), .8), (2.1, _drip(610), .8)])


def portwave():
    """A white mountain with an airport swims past; a seal in the tower waves two paddles."""
    return _seq(2.8, [(.0, _sea(2.7), .5), (.4, _bell(660, .4), .4), (1.1, _tone(((0, 247), (.12, 370), (.3, 294)), .4, .02, .15), .6), (1.7, _tone(((0, 247), (.12, 370), (.3, 294)), .4, .02, .15), .5)])


def propready():
    """A pilot's scarf, a small propeller: ready."""
    return _seq(2.8, [(.0, _prop(2.6, 5, 32), .9), (.3, _peep(560), .4), (1.7, _wood(300, 36), .4)])


def skidland():
    """One hop, two hops, a long slide over ice."""
    return _seq(2.8, [(.05, _hit(.1, 110, 700, 24), .9), (.45, _hit(.1, 110, 700, 24), .7), (.8, _swish(1.5, 300, 1700), .7), (.8, _creak(1.3, 420, 160), .25), (2.4, _peep(500), .4)])


def undermount():
    """Under the water: green, deep, and there is still more of it."""
    return _seq(3.2, [(.0, _boom(40, 3.0, 1.2), .9), (.0, _hum(((0, 82), (2.4, 62)), 2.9, .5), .5), *[(.3 + .30 * i, _bub(), .4) for i in range(8)]])


def trayfish():
    """A mountain on one claw like a tray; he lets go: it stays; a fish shrugs."""
    return _seq(2.8, [(.0, _creak(.6, 90, 110), .4), *[(.4 + .22 * i, _bub(), .5) for i in range(5)], (1.7, _tone(((0, 294), (.15, 392)), .35, .02, .2), .4), (2.3, _bub(), .8)])


def bottlepop():
    """Water grows in the cold; one cap after the other lifts its hat."""
    return _seq(2.8, [(.0, _creak(.9, 210, 330), .4), *[(1.0 + .38 * i, _tone(((0, 240 + 60 * i), (.06, 620)), .1, .005, .05), .7) for i in range(3)], *[(1.3 + .38 * i, _ice(980), .4) for i in range(3)]])


def tiltport():
    """The runway leans; everything begins to slide: a cup, a hat."""
    return _seq(2.8, [(.0, _creak(1.6, 70, 50), .9), (.6, _swish(1.4, 200, 1100), .4), *[(.9 + .23 * i, _wood(220 + 30 * (i % 3), 28), .4) for i in range(6)]])


def bergroll():
    """A mountain turns over: slowly, and then all at once."""
    return _seq(4.2, [(.0, _creak(1.2, 62, 44), .9), (.9, _boom(34, 3.0, 1.1), 1.3), (1.2, _pour(2.4, 110, 900), 1.2), (3.3, _sea(.85), .6)])


def fishinhat():
    """He comes up again with a bucket for a hat, and a fish."""
    return _seq(2.6, [(.0, _pour(.6, 260, 1500), .9), *[(.7 + .13 * i, _hit(.06, 150, 800, 45), .5) for i in range(9)], (2.1, _drip(420), .7)])


def pressdown():
    """A press goes down on a block, a dial climbs."""
    return _seq(2.8, [(.0, _creak(1.7, 90, 150), .7), *[(.1 + .17 * i, _click(430 + 22 * i), .4) for i in range(10)], (2.1, _teeth(.6), .5)])


def hammersoft():
    """A very small hammer, a very soft tap."""
    return _seq(2.0, [(.4, _swish(.2, 300, 1100), .3), (.7, _ice(820), .9), (1.2, _ice(980), .4)])


def crackgrow():
    """A white line grows, branches, looks for the way."""
    return _seq(2.6, [(.0, _crk(.5), .5), (.7, _crk(.6), .7), (1.5, _crk(1.0), 1.)])


def crashheap():
    """One second of silence; then the whole block is a heap."""
    return _seq(2.8, [(.4, _shat(18, 1.5), 1.2), (.42, _boom(70, .6, 6), .7), (2.4, _ice(1050), .3)])


def springjump():
    """A steel block bounces a heavy scientist."""
    return _seq(2.4, [*[(.05 + .55 * i, _tone(((0, 130), (.12, 330), (.24, 170), (.36, 280)), .45, .006, .2), .6) for i in range(4)], *[(.05 + .55 * i, _boom(82, .25, 14), .5) for i in range(4)]])


def liftandpea():
    """Applause: he lifts the weight; one pea; crack."""
    return _seq(3.2, [*[(.02 + .045 * i, _hit(.03, 300, 1500, 95), .3) for i in range(24)], (.2, _creak(.9, 120, 160), .4), (1.7, _tone(((0, 900), (.1, 700)), .14, .01, .08), .3), (1.9, _crk(.3), .8), (2.15, _shat(10, .7), .8)])


def skatecrack():
    """A wheel skates away; the crack comes along behind."""
    return _seq(2.8, [(.0, _swish(1.0, 400, 1700), .4), (.9, _swish(1.0, 400, 1700), .4), (.3, _crk(2.3), .8)])


def shelfburst():
    """A shelf of glasses, one after the other."""
    return _seq(2.4, [*[(.10 + .36 * i, _shat(6, .3, .6), .8) for i in range(5)]])


def glasslook():
    """A ship made of glass; a gull lands: tink; nobody breathes."""
    return _seq(3.2, [(.0, _sea(3.1), .4), (.9, _wing(), .5), (1.4, _ice(1120), .8), (2.1, _crk(.7), .4)])


def showjingle():
    """Curtain up for the cook of secrets: a small jingle."""
    return _seq(3.0, [(.0, _swish(.7, 160, 900), .6), *[(.6 + .16 * i, _tone([392, 494, 587, 784, 587, 784][i], .25, .01, .15), .45) for i in range(6)], (1.7, _brass(392, .6, .5), .5), (2.4, _bell(784, .5), .5)])


def pourwater():
    """Water into a copper bowl."""
    return _seq(2.4, [(.1, _pour(1.9, 240, 1400), 1.1), (.15, _ping(330, 1.0, 4), .3), (2.1, _drip(600), .6)])


def onionstop():
    """An onion hops in with big eyes, and is thrown out."""
    return _seq(2.2, [(.1, _tone(((0, 220), (.08, 480)), .15, .006, .06), .6), (.5, _drip(380), .8), (1.1, _peep(640), .5), (1.4, _swish(.5, 300, 1500), .7), (1.9, _wood(180), .5)])


def sawdust():
    """Crumbs of wood snow into the bowl."""
    return _seq(2.4, [(.0, _grit(2.0, 60, 600, 2200, .7), .8), *[(.2 + .28 * i, _wood(380 + 30 * (i % 3), 44), .25) for i in range(7)]])


def candynose():
    """A taste; a splinter; a grimace."""
    return _seq(2.0, [(.1, _gulp(), .7), (.5, _crunch(), .8), (.8, _crunch(), .7), (1.3, _tone(((0, 330), (.3, 220)), .4, .02, .2), .4)])


def whiskround():
    """A whisk goes round and round."""
    return _seq(2.6, [*[(.05 + .15 * i, _ping(700 + 70 * (i % 2), .10, 26), .3) for i in range(15)], (.0, _pour(2.4, 200, 1000), .5)])


def fridgeding():
    """The refrigerator shuts; a clock runs; ding."""
    return _seq(2.6, [(.0, _hit(.14, 80, 500, 18), 1.), (.1, _motor(1.9, 46, 46), .4), *[(.3 + .17 * i, _click(520), .35) for i in range(10)], (2.1, _bell(880, .5), .7)])


def helmeton():
    """A colander for a helmet; everybody goes behind something."""
    return _seq(2.0, [(.1, _ping(480, .8, 6), .5), *[(.5 + .13 * i, _hit(.05, 160, 800, 50), .5) for i in range(8)]])


def hammerbreak():
    """A great swing: doing; the head of the hammer flies off and rings."""
    return _seq(3.0, [(.0, _swish(.5, 160, 1200), .8), (.5, _boom(70, .7, 6), 1.), (.5, _ice(620), .9), (.55, _tone(((0, 196), (.6, 185)), 1.3, .005, 1.), .4), (1.3, _ping(880, .5, 9), .5), (1.6, _ping(880, .4, 9), .35), (1.8, _ping(880, .3, 9), .25)])


def lookclose():
    """A glass goes nearer to a grain; a hum."""
    return _seq(2.2, [(.0, _hum(((0, 147), (1.6, 294)), 1.9, .5), .5), (1.6, _tone(587, .5, .02, .3), .25)])


def shrinkin():
    """They become small, smaller, and fall into ice: it chimes."""
    return _seq(3.0, [(.0, _tone(((0, 880), (1.2, 196)), 1.35, .04, .3), .4), *[(1.2 + .20 * i, _ping([523, 659, 784, 988, 1175, 988, 784][i], .8, 5), .25) for i in range(7)]])


def crackrun():
    """A white worm of a crack runs between the pillars, they behind it."""
    return _seq(2.8, [(.0, _crk(2.5), .9), *[(.05 + .14 * i, _hit(.04, 140, 700, 60), .4) for i in range(18)]])


def ropestand():
    """Across the way: a rope of wood, tight and broad; the worm stops short."""
    return _seq(2.6, [(.0, _crk(.7), .8), (.75, _tone(((0, 98), (.5, 92)), 1.4, .01, 1.1), .9), (.8, _creak(.8, 110, 130), .5)])


def wormstuck():
    """It pushes, pushes; it is held."""
    return _seq(2.4, [*[(.05 + .42 * i, _creak(.3, 140 + 15 * i, 190 + 15 * i), .55) for i in range(4)], (1.8, _peep(360), .5)])


def tugsides():
    """Both walls pulled together: hey, hup."""
    return _seq(2.6, [*[(.05 + .62 * i, _hum(((0, 147), (.25, 175)), .4, .6), .6) for i in range(4)], *[(.25 + .62 * i, _creak(.35, 90, 80), .6) for i in range(4)]])


def twinwalls():
    """Iron bars in stone, threads in ice: the same trick."""
    return _seq(2.4, [*[(.05 + .16 * i, _ping(392, .5, 9), .4) for i in range(5)], *[(1.1 + .16 * i, _wood(262, 26), .6) for i in range(5)], (2.0, _tone(523, .35, .02, .2), .3)])


def crumbcoat():
    """The sun nibbles, and a coat of crumbs grows."""
    return _seq(2.6, [(.0, _steam(.9), .5), *[(.7 + .09 * i, _grit(.1, 80, 500, 1800), .5) for i in range(16)], (2.2, _hum(((0, 196), (.3, 165)), .4, .5), .5)])


def twoagents():
    """Two agents in coats nod under a lamp."""
    return _seq(2.4, [(.0, _swish(.3, 200, 900), .5), (.5, _wood(200, 30), .5), (.9, _wood(230, 30), .5), *[(1.3 + .15 * i, _tone([196, 208, 220, 208, 196, 185][i], .18, .01, .1), .4) for i in range(6)]])


def bootsrow():
    """Important shoes in a row, a silver tray."""
    return _seq(2.6, [*[(.05 + .20 * i, _hit(.06, 110, 700, 40), .6) for i in range(8)], (1.8, _ping(660, .7, 6), .4)])


def coverlift():
    """A silver cover is lifted: two cubes with eyes."""
    return _seq(2.2, [(.1, _ping(587, 1.4, 3), .5), (.5, _peep(480), .4), (.8, _peep(560), .4), (1.3, _drip(700), .4)])


def slowbee():
    """Very slowly a small angry thing leaves on its way to the first."""
    return _seq(3.0, [(.0, _hit(.10, 120, 800, 26), .8), (.1, _bee(2.6, 120, .5, 2), .8)])


def icerain():
    """The first is a rain of ice; an umbrella opens."""
    return _seq(2.8, [(.1, _swish(.25, 160, 900), .6), (.4, _shat(22, 2.0), 1.1), *[(.6 + .10 * i, _hit(.04, 200, 900, 70), .3) for i in range(16)]])


def headsdown():
    """Heads down behind the table."""
    return _seq(1.8, [(.0, _swish(.3, 160, 900), .7), *[(.25 + .10 * i, _hit(.06, 110, 600, 40), .6) for i in range(6)]])


def pingloop():
    """Ping: the second gives it back; round it goes, a chandelier rings."""
    return _seq(3.4, [(.1, _ice(620), 1.), (.12, _tone(((0, 660), (.3, 640)), .9, .004, .7), .35), (.3, _bee(2.8, 230, .5, 4), .8), *[(1.2 + .22 * i, _ping(880 + 90 * (i % 3), .5, 8), .18) for i in range(7)]])


def beelegs():
    """Between trouser legs, left, right, left."""
    return _seq(2.8, [(.0, _bee(2.6, 250, .5, 7), .9), *[(.3 + .33 * i, _swish(.18, 250, 1200), .35) for i in range(7)]])


def tablebottom():
    """Everybody looks under the table at once; the bee falls asleep in a cake."""
    return _seq(2.6, [(.0, _bee(.9, 200, .4, 5), .6), (.95, _hit(.12, 110, 500, 24), .8), (1.3, _tone(((0, 220), (.5, 110)), .6, .02, .2), .3), (1.9, _swish(.4, 200, 800), .4)])


def trouserhole():
    """A small whistle through a hole in a very important trouser leg."""
    return _seq(2.4, [(.3, _tone(((0, 880), (.35, 1050), (.8, 930)), .95, .08, .3), .22), (.3, _swish(1.0, 400, 1400), .25), (1.6, _sheet(.3), .5)])


def papereyes():
    """Two newspapers with holes slide nearer to each other."""
    return _seq(2.4, [(.0, _sheet(.35), .6), (.7, _creak(.35, 170, 190), .4), (1.2, _sheet(.35), .6), (1.9, _wing(), .4)])


def fishgrows():
    """One man tells of a fish, and it grows with every word."""
    return _seq(3.0, [*[(.05 + .62 * i, _tone(((0, 196 - 24 * i), (.3, 294 - 36 * i)), .45, .02, .2), .6) for i in range(4)], *[(.2 + .62 * i, _jelly(130 - 18 * i, .35), .3 + .1 * i) for i in range(4)]])


def bathknock():
    """A tenor in the foam; knock, knock."""
    return _seq(3.0, [(.0, _hum(((0, 196), (.3, 247), (.7, 294), (1.2, 262)), 1.6, .5), .8), (1.8, _wood(150, 20), .9), (2.1, _wood(150, 20), .9), (.0, _pour(1.6, 200, 900), .2)])


def cubesplash():
    """A cube flies in a high arc: plop."""
    return _seq(2.6, [(.0, _swish(1.0, 250, 1300), .5), (1.0, _hit(.08, 120, 700, 30), .9), (1.02, _pour(.8, 220, 1500), 1.), (1.9, _peep(620), .5)])


def curtainshut():
    """He draws the curtain at once."""
    return _seq(1.8, [(.05, _swish(.5, 300, 1500), .8), *[(.05 + .07 * i, _ping(900, .10, 30), .2) for i in range(8)], (1.0, _peep(440), .4)])


def bubbleclock():
    """They wait: tick, tock; a bubble grows as big as the room."""
    return _seq(3.2, [*[(.05 + .5 * i, _tock(520 if i % 2 else 430), .7) for i in range(6)], (.3, _tone(((0, 110), (2.4, 262)), 2.5, .3, .05), .25), (2.9, _hit(.03, 300, 1500, 110), .7)])


def duckswim():
    """A cube, a duck, a small sail round the toes."""
    return _seq(2.8, [(.0, _pour(2.6, 200, 900), .3), (.3, _peep(560), .5), (.6, _peep(600), .5), (1.5, _peep(560), .5), (2.2, _drip(640), .6)])


def bathbravo():
    """Joy: foam up to the ceiling."""
    return _seq(2.8, [(.0, _pour(1.0, 240, 1500), .9), *[(.2 + .13 * i, _bub(), .7) for i in range(14)], (.9, _brass(392, .3, .5), .4), (1.25, _brass(523, .7, .5), .5)])


def towelshake():
    """A towel lands on his head; he shakes himself like a dog."""
    return _seq(2.6, [(.0, _swish(.5, 160, 900), .7), (.7, _flap(), .8), *[(1.1 + .07 * i, _swish(.09, 250, 1300), .5) for i in range(16)]])


def lakeaxes():
    """Saws in the cold, small echoes among the mountains."""
    return _seq(3.0, [*[(.05 + .30 * i, _swish(.24, 400 if i % 2 else 250, 1400), .45) for i in range(6)], (2.0, _wood(180, 16), .8), (2.45, _wood(180, 16), .3), (2.75, _wood(180, 16), .12)])


def mapturn():
    """A plan is turned, and turned again; it stays a potato."""
    return _seq(2.4, [(.0, _sheet(.3), .7), (.6, _sheet(.3), .7), (1.2, _sheet(.3), .7), (1.8, _tone(((0, 247), (.2, 330)), .35, .02, .15), .4)])


def threeshrugs():
    """Three men shrug, one after the other."""
    return _seq(2.6, [*[(.05 + .55 * i, _hum(((0, 165 + 22 * i), (.22, 140 + 18 * i)), .35, .6), .7) for i in range(3)], (1.9, _teeth(.5), .4)])


def letterinletter():
    """A letter in a letter in a letter; a squirrel."""
    return _seq(2.8, [*[(.05 + .45 * i, _sheet(.3), .8 - .15 * i) for i in range(4)], (2.0, _peep(720), .4), (2.2, _peep(780), .4), (2.5, _wood(520, 44), .4)])


def scalehouse():
    """A house on scales: the pointer runs round."""
    return _seq(2.8, [(.0, _boom(56, .6, 6), .8), *[(.2 + .05 * i, _click(430), .35) for i in range(30)], (1.9, _creak(.6, 80, 70), .5), (2.4, _bell(560, .4), .5)])


def motorstack():
    """Motors pile up, each a little higher: putt, putt."""
    return _seq(3.0, [*[(.05 + .22 * i, _wood(150 + 9 * i, 24), .55) for i in range(11)], (.4, _motor(2.4, 34, 60), .6)])


def onemotor():
    """One small motor, and frost runs along a pipe."""
    return _seq(2.8, [(.0, _motor(2.6, 48, 48), .7), *[(.6 + .16 * i, _ice(700 + 45 * i), .22) for i in range(11)]])


def horseproud():
    """Hooves; a horse takes the praise."""
    return _seq(2.6, [*[(.05 + .17 * i, _wood(200 if i % 2 else 240, 26), .7) for i in range(7)], (1.5, _swish(.5, 140, 620), .8), (2.1, _bell(560, .4), .3)])


def coatbuttons():
    """Button after button on a coat of wood."""
    return _seq(2.2, [*[(.10 + .42 * i, _wood(300 + 30 * i, 36), .7) for i in range(4)], (1.8, _hum(((0, 196), (.25, 175)), .35, .5), .6)])


def filegiant():
    """A file opens, and what comes out needs the whole valley."""
    return _seq(3.6, [(.0, _sheet(.5), .8), (.5, _boom(40, 2.8, 1.2), 1.1), (.7, _brass(73, 2.0, .7), 1.), (1.0, _sea(2.4), .5)])


def pitchesrow():
    """Six football pitches roll out in a row, a whistle each."""
    return _seq(3.0, [*[(.05 + .42 * i, _swish(.3, 200, 1000), .5) for i in range(6)], *[(.25 + .42 * i, _tone(((0, 980 + 20 * i), (.06, 1060)), .12, .01, .05), .16) for i in range(6)], (2.6, _hit(.08, 130, 600, 30), .7)])


def deckcity():
    """A whole city wakes on a deck: a tram, a baker, a cock."""
    return _seq(3.2, [(.1, _bell(700, .4), .5), (.5, _bell(700, .4), .4), *[(.9 + .16 * i, _wood(200 + 30 * (i % 4), 28), .4) for i in range(8)], (2.2, _tone(((0, 440), (.15, 660), (.5, 590), (.8, 390)), .9, .03, .2), .3)])


def icewallsteps():
    """Along the wall he paces: and it is still wall."""
    return _seq(3.0, [*[(.05 + .23 * i, _hit(.05, 140, 700, 45), .5) for i in range(12)], (2.5, _ice(560), .7)])


def holeplug():
    """A hole: water shoots in; he puts a claw in it."""
    return _seq(2.6, [(.0, _hit(.12, 110, 900, 22), 1.), (.1, _pour(1.8, 300, 1700), .9), (1.9, _tone(((0, 420), (.12, 180)), .2, .01, .08), .5)])


def pouricefix():
    """A bucket of water; it creaks, and is ice."""
    return _seq(2.8, [(.0, _pour(.9, 220, 1300), .9), (.9, _crk(.5, .6), .5), *[(1.0 + .14 * i, _ice(660 + 50 * i), .3) for i in range(8)], (2.3, _tone(784, .4, .02, .3), .25)])


def plaster():
    """A sticking plaster on a very big ship; she purrs."""
    return _seq(2.6, [(.1, _swish(.25, 300, 1300), .5), (.4, _hit(.1, 100, 500, 24), .8), (.8, _hum(((0, 73), (1.3, 82)), 1.6, .7), .9)])


def planesrow():
    """Aeroplanes roll into her side like buns into an oven."""
    return _seq(3.0, [*[(.05 + .30 * i, _motor(.3, 60 + 5 * i, 50), .5) for i in range(8)], *[(.28 + .30 * i, _wood(170, 22), .35) for i in range(8)], (2.6, _bell(660, .4), .5)])


def luggagestack():
    """A tower of suitcases sways, hoots, waits."""
    return _seq(2.8, [*[(.05 + .20 * i, _hit(.08, 110, 700, 34), .5) for i in range(6)], (1.3, _creak(.6, 160, 200), .4), (2.0, _brass(147, .6, .5), .6)])


def ruleralarm():
    """A ruler; a frown; somewhere a deep groan."""
    return _seq(3.0, [(.0, _click(600), .5), (.4, _click(600), .5), (.9, _creak(1.6, 58, 48), .9), (2.4, _tone(((0, 196), (.35, 175)), .45, .03, .2), .4)])


def spysearch():
    """A torch; behind every icicle nobody."""
    return _seq(2.4, [*[(.05 + .45 * i, _swish(.2, 300, 1200), .4) for i in range(4)], *[(.25 + .45 * i, _ice(900 - 60 * i), .3) for i in range(4)], (2.0, _peep(420), .4)])


def beamwait():
    """A bar of ice between two chairs; a clock."""
    return _seq(2.6, [(.0, _wood(160, 20), .6), (.1, _ice(640), .5), *[(.5 + .5 * i, _tock(440 if i % 2 else 520), .6) for i in range(4)]])


def beamsag():
    """It bends, slowly, like cheese."""
    return _seq(2.8, [(.0, _creak(2.4, 130, 60), .7), (.4, _tone(((0, 262), (2.0, 131)), 2.2, .1, .3), .3)])


def snailrace():
    """A race: a snail, and ice. The snail wins easily."""
    return _seq(3.0, [*[(.05 + .22 * i, _peep(500 + 20 * (i % 2), .4), .25) for i in range(9)], (.0, _creak(2.4, 70, 60), .4), (2.4, _bell(784, .5), .6)])


def glacierwalk():
    """A river of ice walks down its valley in slippers."""
    return _seq(3.2, [(.0, _boom(42, 3.0, 1.2), .7), *[(.2 + .55 * i, _swish(.4, 90, 600), .8) for i in range(5)], (1.0, _creak(1.2, 64, 74), .5)])


def shipyawn():
    """The ship lets her belly hang, and yawns."""
    return _seq(3.6, [(.0, _creak(1.6, 74, 48), .9), (1.2, _brass(82, 1.9, .6), 1.), (1.25, _tone(((0, 131), (.8, 175), (1.7, 98)), 1.9, .3, .6), .4)])


def corsetpull():
    """Ropes round her middle: pull!"""
    return _seq(2.6, [*[(.05 + .55 * i, _creak(.42, 100 + 14 * i, 150 + 14 * i), .7) for i in range(4)], (2.2, _tone(((0, 220), (.15, 330)), .3, .02, .15), .4)])


def minusdrop():
    """A thermometer falls and falls; everything turns stiff."""
    return _seq(3.0, [(.0, _tone(((0, 659), (2.0, 165)), 2.2, .05, .3), .35), *[(.3 + .19 * i, _ice(1000 - 45 * i), .35) for i in range(11)], (2.4, _teeth(.5), .6)])


def fridgecity():
    """A refrigerator as large as a city opens its door."""
    return _seq(3.2, [(.0, _wood(90, 10), .9), (.2, _creak(1.0, 58, 74), .7), (.6, _boom(44, 2.4, 1.6), .7), (.8, _motor(2.2, 30, 30), .6)])


def pipesgrow():
    """Pipes, and pipes, and pipes: out of the floor, round the corner."""
    return _seq(3.2, [*[(.05 + .18 * i, _ping([262, 294, 330, 349, 392][i % 5], .4, 9), .4) for i in range(16)], *[(.12 + .36 * i, _creak(.2, 180, 230), .3) for i in range(8)]])


def pipeknock():
    """He knocks on one: made of what?"""
    return _seq(2.0, [(.2, _ping(392, .9, 5), .8), (.65, _ping(392, .9, 5), .7), (1.3, _tone(((0, 262), (.25, 370)), .4, .02, .2), .35)])


def ironweights():
    """Iron comes down on the scales: doom."""
    return _seq(2.6, [(.1, _boom(48, 1.6, 2.6), 1.2), (.1, _ping(196, 1.4, 3), .6), (1.0, _creak(.9, 90, 60), .5)])


def runcircle():
    """Running in a circle, back to where they began."""
    return _seq(2.6, [*[(.03 + .13 * i, _hit(.05, 140, 800, 55), .5) for i in range(16)], (2.15, _creak(.3, 380, 220), .5)])


def irontower():
    """The heap grows higher than the ship; she looks up."""
    return _seq(3.4, [*[(.05 + .20 * i, _ping(165 + 12 * i, .5, 7), .45) for i in range(13)], (2.5, _gulp(), .8), (2.8, _creak(.5, 70, 60), .5)])


def jokedrum():
    """A bad cold joke, a small drum: ba dum, tss."""
    return _seq(2.2, [(.3, _hit(.1, 120, 600, 28), .9), (.5, _hit(.1, 90, 480, 28), .9), (.78, _swish(.7, 900, 2300), .5), (1.6, _ice(900), .3)])


def planesfar():
    """Aeroplanes fly further now, over her; a file closes: stamp."""
    return _seq(3.2, [(.0, _motor(1.8, 66, 78), .7), (1.9, _sheet(.3), .7), (2.3, _boom(98, .35, 14), 1.), (2.65, _tone(((0, 262), (.4, 196)), .5, .03, .3), .3)])


def tashmirror():
    """A moustache in front of a mirror tries other jobs."""
    return _seq(2.4, [*[(.05 + .42 * i, _tone(((0, 247 + 40 * i), (.07, 370 + 40 * i)), .14, .01, .07), .5) for i in range(5)], *[(.25 + .42 * i, _swish(.12, 400, 1400), .3) for i in range(5)]])


def motorstill():
    """A motor coughs, once more, and is still. A door. Steps go away."""
    return _seq(3.4, [(.0, _motor(1.3, 50, 14), .8), (1.4, _hit(.08, 100, 500, 28), .5), (1.7, _wood(140, 18), .7), *[(2.0 + .28 * i, _hit(.05, 150, 700, 50), .4 - .07 * i) for i in range(5)]])


def watchlunch():
    """A watch, a table for lunch, a guess."""
    return _seq(2.4, [*[(.05 + .25 * i, _tock(620), .4) for i in range(6)], (1.6, _ping(988, .6, 8), .4), (1.95, _ping(784, .5, 8), .3)])


def firstsummer():
    """Crickets; the sun leans on the roof; one drop."""
    return _seq(3.2, [(.0, _cric(3.0), 1.), (1.4, _drip(560), .8), (2.5, _drip(600), .6)])


def stillhere():
    """He opens one eye: still here. Hat off."""
    return _seq(2.2, [(.2, _peep(440), .5), (.8, _swish(.3, 200, 900), .5), (1.2, _tone(((0, 330), (.15, 494)), .35, .02, .2), .45)])


def twosummers():
    """Leaves, snow, sun; leaves, snow, sun: a quick turn of years."""
    return _seq(3.4, [*[(.05 + .52 * i, _swish(.45, 200 + 60 * (i % 3), 1000 + 160 * (i % 3)), .55) for i in range(6)], *[(.15 + .52 * i, _ping([523, 784, 659][i % 3], .5, 6), .3) for i in range(6)]])


def stubborn():
    """He folds his arms of ice; the sun wipes its forehead."""
    return _seq(2.6, [(.1, _ice(560), .7), (.4, _ice(620), .5), (.9, _hum(((0, 147), (.3, 131)), .5, .6), .7), (1.7, _steam(.7), .5)])


def lakesleep():
    """He sinks, slowly, and tucks himself in; bubbles."""
    return _seq(4.0, [(.0, _pour(1.4, 120, 700), .6), (.4, _hum(((0, 131), (2.6, 82)), 3.0, .5), .6), *[(.6 + .27 * i, _bub(), .6 - .04 * i) for i in range(11)]])


def plaquefound():
    """Fins; a small sign under the weeds is wiped clean."""
    return _seq(2.8, [*[(.05 + .45 * i, _swish(.35, 120, 700), .5) for i in range(4)], *[(.3 + .38 * i, _bub(), .4) for i in range(6)], (2.2, _ping(587, .6, 5), .4)])


def diversleep():
    """A diver salutes; the lake breathes."""
    return _seq(3.8, [(.0, _hum(((0, 98), (1.6, 131), (3.2, 98)), 3.6, .4), .5), (.8, _bub(), .5), (1.0, _bub(), .5), *[(1.4 + .5 * i, _ping([784, 659, 523, 392][i], 1.0, 4), .2) for i in range(4)]])


def paperlayers():
    """Newspapers dive into the water, one, two, a whole week."""
    return _seq(3.0, [*[(.05 + .17 * i, _sheet(.22), .55) for i in range(12)], (1.0, _pour(1.2, 200, 1000), .4), (2.4, _crk(.4, .5), .6)])


def newsboat():
    """Full speed, the pages flutter."""
    return _seq(3.2, [(.0, _motor(3.0, 78, 96), .9), (.2, _pour(2.8, 240, 1500), .6), *[(.3 + .22 * i, _sheet(.2), .3) for i in range(12)]])


def bailout():
    """A fountain through the headline; a cup; hop, hop, home."""
    return _seq(3.2, [(.0, _pour(1.6, 300, 1700), .8), *[(.4 + .26 * i, _swish(.18, 260, 1300), .5) for i in range(5)], *[(1.9 + .38 * i, _tone(((0, 165), (.12, 330)), .2, .01, .08), .5) for i in range(3)], *[(2.1 + .38 * i, _hit(.1, 110, 700, 26), .6) for i in range(3)]])


def snowtap():
    """One tap with a spoon: a cube is snow."""
    return _seq(2.4, [(.9, _ping(880, .3, 14), .5), (.92, _shat(12, 1.0), .8)])


def friendping():
    """Together: ping; the bee bows and goes home."""
    return _seq(3.0, [(.0, _grit(.5, 70, 500, 1800), .6), (.7, _crunch(), .6), (1.2, _bee(.35, 230, .4, 5), .7), (1.55, _ice(620), 1.), (1.6, _tone(660, .8, .01, .6), .3), (2.1, _bee(.8, 180, .3, 4), .5)])


def stringstick():
    """A very long stick, a hook, a string: careful..."""
    return _seq(3.0, [*[(.05 + .5 * i, _tock(420), .5) for i in range(4)], (1.2, _creak(.8, 200, 260), .3), (2.3, _swish(.3, 300, 1200), .5), (2.4, _hum(((0, 165), (.3, 220)), .4, .4), .4)])


def lollyshine():
    """Paper opens like a flower: a lolly in its own cold light."""
    return _seq(3.0, [(.0, _sheet(.6), .6), (.5, _steam(1.0), .4), *[(.7 + .16 * i, _ping([523, 659, 784, 1047, 1175, 1047][i], .9, 5), .28) for i in range(6)]])


def teethbite():
    """A hearty bite: krr; he rings; a spring jumps out."""
    return _seq(3.0, [(.1, _crunch(), 1.), (.15, _ice(520), .9), (.2, _tone(((0, 196), (1.4, 185)), 1.6, .005, 1.2), .4), *[(.25 + .055 * i, _click(560), .5 * .93 ** i) for i in range(26)], (1.1, _tone(((0, 220), (.1, 560), (.25, 330), (.4, 500), (.6, 400)), .75, .005, .3), .5)])


def bearsout():
    """A lid springs open under the stars: one little bear floats out, ten, a thousand."""
    return _seq(3.8, [(.0, _creak(.4, 200, 320), .5), (.5, _tone(((0, 330), (.12, 150)), .16, .01, .06), .9), (.7, _tone(((0, 196), (2.6, 262)), 2.8, .6, 1.2), .3), *[(1.0 + .10 * i, _tone(((0, 420 + 30 * (i % 7)), (.08, 260 + 30 * (i % 7))), .12, .01, .05), .35) for i in range(24)], (3.1, _peep(620), .4)])


NEW = {f.__name__: f for f in (
    spysteps, tashpull, oneshoe, stairsdown, doorslot, wallwhisper, kebabcloud, bigdoor, coldlab, hooklift, convoyline, bigglasses, stringplanes, carpetport, waterstep, chalkship, magnetfight,
    floatlist, ideafountain, fatletter, casechain, longscroll, icecart, coalfurnace, hundredone, shipjuice, questionice, portwave, propready, skidland, undermount, trayfish, bottlepop, tiltport,
    bergroll, fishinhat, pressdown, hammersoft, crackgrow, crashheap, springjump, liftandpea, skatecrack, shelfburst, glasslook, showjingle, pourwater, onionstop, sawdust, candynose, whiskround,
    fridgeding, helmeton, hammerbreak, lookclose, shrinkin, crackrun, ropestand, wormstuck, tugsides, twinwalls, crumbcoat, twoagents, bootsrow, coverlift, slowbee, icerain, headsdown, pingloop,
    beelegs, tablebottom, trouserhole, papereyes, fishgrows, bathknock, cubesplash, curtainshut, bubbleclock, duckswim, bathbravo, towelshake, lakeaxes, mapturn, threeshrugs, letterinletter,
    scalehouse, motorstack, onemotor, horseproud, coatbuttons, filegiant, pitchesrow, deckcity, icewallsteps, holeplug, pouricefix, plaster, planesrow, luggagestack, ruleralarm, spysearch,
    beamwait, beamsag, snailrace, glacierwalk, shipyawn, corsetpull, minusdrop, fridgecity, pipesgrow, pipeknock, ironweights, runcircle, irontower, jokedrum, planesfar, tashmirror, motorstill,
    watchlunch, firstsummer, stillhere, twosummers, stubborn, lakesleep, plaquefound, diversleep, paperlayers, newsboat, bailout, snowtap, friendping, stringstick, lollyshine, teethbite, bearsout)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def t01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("spysteps", .05, 0), ("tashpull", w(1) - .15, 0), ("oneshoe", w(2) - .15, 0), ("stairsdown", w(3) - .15, 0), ("doorslot", w(4) - .15, 0),
             ("wallwhisper", w(5) - .15, 0), ("kebabcloud", w(6) - .15, 0), ("bigdoor", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("coldlab", w(8) - .15, 0)])


def t02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("hooklift", .05, 0), ("convoyline", w(1) - .15, 0), ("bigglasses", w(2) - .15, 0), ("stringplanes", w(3) - .15, 0), ("carpetport", w(4) - .15, 0),
             ("waterstep", w(5) - .15, 0), ("chalkship", w(6) - .15, 0), ("magnetfight", w(7) - .15, 0), ("floatlist", w(8) - .15, 0)])


def t03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("ideafountain", .05, 0), ("fatletter", w(1) - .15, 0), ("casechain", w(2) - .15, 0), ("longscroll", w(3) - .15, 0), ("icecart", w(4) - .15, 0),
             ("coalfurnace", w(5) - .15, 0), ("hundredone", w(6) - .15, 0), ("shipjuice", w(7) - .15, 0), ("questionice", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def t04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("portwave", .05, 0), ("propready", w(1) - .15, 0), ("skidland", w(2) - .15, 0), ("undermount", w(3) - .15, 0), ("trayfish", w(4) - .15, 0),
             ("bottlepop", w(5) - .15, 0), ("tiltport", w(6) - .15, 0), ("bergroll", w(7) - .15, 0), ("fishinhat", w(8) - .15, 0)])


def t05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("pressdown", .05, 0), ("hammersoft", w(1) - .15, 0), ("crackgrow", w(2) - .15, 0), ("crashheap", w(3) - .15, 0), ("springjump", w(4) - .15, 0),
             ("liftandpea", w(5) - .15, 0), ("skatecrack", w(6) - .15, 0), ("shelfburst", w(7) - .15, 0), ("glasslook", w(8) - .15, 0)])


def t06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("showjingle", .05, 0), ("pourwater", w(1) - .15, 0), ("onionstop", w(2) - .15, 0), ("sawdust", w(3) - .15, 0), ("candynose", w(4) - .15, 0),
             ("whiskround", w(5) - .15, 0), ("fridgeding", w(6) - .15, 0), ("helmeton", w(7) - .15, 0), ("hammerbreak", w(8) - .15, 0)])


def t07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("lookclose", .05, 0), ("shrinkin", w(1) - .15, 0), ("crackrun", w(2) - .15, 0), ("ropestand", w(3) - .15, 0), ("wormstuck", w(4) - .15, 0),
             ("tugsides", w(5) - .15, 0), ("twinwalls", w(6) - .15, 0), ("crumbcoat", w(7) - .15, 0), ("twoagents", w(8) - .15, 0)])


def t08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("bootsrow", .05, 0), ("coverlift", w(1) - .15, 0), ("slowbee", w(2) - .15, 0), ("icerain", w(3) - .15, 0), ("headsdown", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("pingloop", w(5) - .15, 0), ("beelegs", w(6) - .15, 0), ("tablebottom", w(7) - .15, 0), ("trouserhole", w(8) - .15, 0)])


def t09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("papereyes", .05, 0), ("fishgrows", w(1) - .15, 0), ("bathknock", w(2) - .15, 0), ("cubesplash", w(3) - .15, 0), ("curtainshut", w(4) - .15, 0),
             ("bubbleclock", w(5) - .15, 0), ("duckswim", w(6) - .15, 0), ("bathbravo", w(7) - .15, 0), ("towelshake", w(8) - .15, 0)])


def t10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("lakeaxes", .05, 0), ("mapturn", w(1) - .15, 0), ("threeshrugs", w(2) - .15, 0), ("letterinletter", w(3) - .15, 0), ("scalehouse", w(4) - .15, 0),
             ("motorstack", w(5) - .15, 0), ("onemotor", w(6) - .15, 0), ("horseproud", w(7) - .15, 0), ("coatbuttons", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def t11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("filegiant", .05, 0), ("pitchesrow", w(1) - .15, 0), ("deckcity", w(2) - .15, 0), ("icewallsteps", w(3) - .15, 0), ("holeplug", w(4) - .15, 0),
             ("pouricefix", w(5) - .15, 0), ("plaster", w(6) - .15, 0), ("sting", w(6, -1), -10), ("planesrow", w(7) - .15, 0), ("luggagestack", w(8) - .15, 0)])


def t12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("ruleralarm", .05, 0), ("spysearch", w(1) - .15, 0), ("beamwait", w(2) - .15, 0), ("beamsag", w(3) - .15, 0), ("snailrace", w(4) - .15, 0),
             ("glacierwalk", w(5) - .15, 0), ("shipyawn", w(6) - .15, 0), ("corsetpull", w(7) - .15, 0), ("minusdrop", w(8) - .15, 0)])


def t13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("fridgecity", .05, 0), ("pipesgrow", w(1) - .15, 0), ("pipeknock", w(2) - .15, 0), ("ironweights", w(3) - .15, 0), ("runcircle", w(4) - .15, 0),
             ("irontower", w(5) - .15, 0), ("jokedrum", w(6) - .15, 0), ("planesfar", w(7) - .15, 0), ("tashmirror", w(8) - .15, 0)])


def t14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("motorstill", .05, 0), ("watchlunch", w(1) - .15, 0), ("firstsummer", w(2) - .15, 0), ("sting", w(2, -1), -10), ("stillhere", w(3) - .15, 0),
             ("twosummers", w(4) - .15, 0), ("stubborn", w(5) - .15, 0), ("lakesleep", w(6) - .15, 0), ("plaquefound", w(7) - .15, 0), ("diversleep", w(8) - .15, 0)])


def t15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("paperlayers", .05, 0), ("newsboat", w(1) - .15, 0), ("bailout", w(2) - .15, 0), ("snowtap", w(3) - .15, 0), ("friendping", w(4) - .15, 0),
             ("stringstick", w(5) - .15, 0), ("lollyshine", w(6) - .15, 0), ("teethbite", w(7) - .15, 0), ("bearsout", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"t{i:02d}": globals()[f"t{i:02d}"] for i in range(1, 16)}
