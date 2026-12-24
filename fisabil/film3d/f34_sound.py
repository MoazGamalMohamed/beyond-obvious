"""Story sounds of film 34, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A dune that hums before it falls, a wall of sand, grains that run after everything is over, the hiss and the squawk of Velo, the deep cow voice of Proto, a claw that taps, a claw that slides, a beak that shuts, a green swamp that is
pulled away like a cloth, a net, an egg that is tapped from inside, fifteen small voices, an iris of bone, a brass calculator, a tug at a bone, a lantern that wakes, a tent in the wind, maize, a field that tears, a cone that breathes.
The rest comes from films 5 to 33."""
import numpy as np
import sfx as FX
import f33_sound                                                   # registers the sounds of films 5 to 33 as well
from f32_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, _pot, moves, _tone, _creak, _swell, _bellm, _gust, _boom

SR = FX.SR
R = np.random.default_rng(34000)
sin, pi = np.sin, np.pi


def _voice(d, f0, f1, wob=0., rough=.3, form=(500, 1500)):
    """A throat: a gliding tone with overtones and breath."""
    u = _t(d)
    f = f0 + (f1 - f0) * (u / d) + wob * f0 * np.sin(2 * pi * 5.5 * u)
    ph = 2 * pi * np.cumsum(f) / SR
    x = sin(ph) + .55 * sin(2 * ph + .4) + .30 * sin(3 * ph) + .16 * sin(5 * ph)
    x = x * (1 + rough * np.sin(2 * pi * (f0 * .13 + 23) * u)) + .5 * rough * _noise(len(u), *form)
    return x


def _grains(d, lo=900, hi=3200, a=.02, b=.4):
    """Running sand: soft filtered noise with tiny ticks."""
    x = _noise(int(SR * d), lo, hi) * _env(int(SR * d), a, b) * .5
    for s in R.uniform(0, d - .05, int(60 * d)):
        _add(x, s, _hit(.012, 1500, 4200, 260), R.uniform(.03, .12))
    return x


def dunehum():
    """The dune before the fall: a very deep hum that grows, two notes that rub."""
    u = _t(4.2)
    x = (sin(2 * pi * 73 * u) + .8 * sin(2 * pi * 76.5 * u) + .35 * sin(2 * pi * 146 * u)) * np.interp(u, (0, 3.3, 4.2), (0, 1, 0))
    return FX._norm(x + .12 * _noise(len(u), 120, 600) * np.interp(u, (0, 3.3, 4.2), (0, 1, 0)))


def sandwall():
    """The whole slope comes down: a roll without an end, no crack in it, only weight."""
    d = 4.6
    u = _t(d)
    e = np.interp(u, (0, .9, 2.6, d), (0, .8, 1, 0))
    x = _noise(len(u), 40, 240) * e * 1.2 + _noise(len(u), 300, 1500) * e ** 2 * .45
    for s in (.5, 1.1, 1.6, 2.2, 2.7):
        _add(x, s, _boom(46 + 5 * R.random(), .9, 3.), .5)
    return FX._norm(np.tanh(x))


def grainsend():
    """After it: the last grains find their place, slower and slower."""
    x = _z(3.4)
    _add(x, 0, _grains(1.6, 900, 2600, .1, 1.2), .6)
    s = .4
    while s < 3.2:
        _add(x, s, _hit(.014, 1300, 3400, 240), .28)
        s += .03 + .10 * s * R.random()
    return FX._norm(x) * _env(len(x), .02, .6)


def handfulsand():
    return FX._norm(_grains(2.2, 1000, 3000, .15, .7))


def velohiss():
    """Velo speaks: a hiss with a click before it."""
    x = _z(.95)
    _add(x, .0, _hit(.03, 700, 2200, 110), .7)
    n = _noise(int(SR * .8), 1100, 3400)
    _add(x, .06, n * np.interp(_t(.8), (0, .12, .5, .8), (0, 1, .7, 0)), .55)
    return FX._norm(x)


def velosquawk():
    """Velo is surprised: a bird's squawk with a crack in it."""
    x = _z(.75)
    a = _voice(.32, 620, 880, .05, .8, (700, 2400)) * _env(int(SR * .32), .01, .12)
    b = _voice(.30, 760, 410, .08, .9, (700, 2400)) * _env(int(SR * .30), .01, .18)
    _add(x, .0, a, .8)
    _add(x, .30, b, .9)
    return FX._norm(x)


def velochirr():
    """Velo is content: a purr of small clicks."""
    x = _z(1.1)
    for i in range(22):
        _add(x, .02 + .045 * i, _hit(.03, 260, 900, 90), .4 + .4 * sin(pi * i / 21))
    return FX._norm(x)


def protomoo():
    """Proto: half a cow, half a trombone."""
    d = 1.5
    x = _voice(d, 118, 92, .02, .35, (200, 700)) * np.interp(_t(d), (0, .18, .9, d), (0, 1, .8, 0))
    return FX._norm(np.tanh(1.2 * x))


def protocall():
    """The call to the empty sky: long, falls at the end."""
    d = 2.8
    u = _t(d)
    x = _voice(d, 164, 104, .025, .18, (200, 700)) * np.interp(u, (0, .5, 1.8, d), (0, 1, .7, 0))
    y = _z(3.8)
    for i, g in enumerate((1, .32, .14, .06)):
        _add(y, .28 * i, x[:len(y) - int(SR * .28 * i)], g)
    return FX._norm(y) * _env(len(y), .01, .6)


def protochew():
    x = _z(1.6)
    for i in range(4):
        _add(x, .08 + .36 * i, _hit(.10, 180, 900, 22), .8)
        _add(x, .16 + .36 * i, _noise(int(SR * .14), 500, 1900) * _env(int(SR * .14), .02, .08), .28)
    return FX._norm(x)


def bigfeet():
    """Four short feet with a heavy body on them."""
    x = _z(1.7)
    for i in range(6):
        _add(x, .05 + .26 * i, _hit(.16, 60, 420, 24), .9 if i % 2 else .7)
        _add(x, .06 + .26 * i, _grains(.12, 900, 2200, .01, .08), .2)
    return FX._norm(x)


def velofeet():
    x = _z(1.3)
    for i in range(9):
        _add(x, .03 + .13 * i, _hit(.05, 220, 1300, 60), .8 if i % 2 else .6)
    return FX._norm(x)


def clawtap():
    """The claw taps on stone: tik, tik, tik."""
    x = _z(.85)
    for s in (.03, .27, .51):
        _add(x, s, _ping(1320, .16, 26, (1, .4, .2)), .5)
        _add(x, s, _hit(.02, 900, 3000, 160), .5)
    return FX._norm(x)


def clawslide():
    """The claw goes along an edge: a dry scrape that ends in a point."""
    d = .9
    u = _t(d)
    x = _noise(len(u), 700, 2600) * (.55 + .45 * np.sign(np.sin(2 * pi * (60 + 50 * u) * u))) * np.interp(u, (0, .1, .75, d), (0, .7, 1, 0))
    y = _z(1.1)
    _add(y, 0, x, .7)
    _add(y, .84, _ping(1180, .2, 18, (1, .4)), .4)
    return FX._norm(y)


def beaksnap():
    """The beak shuts: two hard halves meet; a short hollow room behind them."""
    x = _z(.55)
    _add(x, .01, _hit(.05, 500, 2800, 70), 1.)
    _add(x, .015, _hit(.22, 150, 620, 18), .9)
    return FX._norm(x)


def bitecrack():
    """A breath, the beak, and something gives way."""
    x = _z(1.1)
    _add(x, .0, beaksnap(), 1.)
    for i, s in enumerate((.10, .13, .17, .24)):
        _add(x, s, _hit(.045, 420, 2300, 70), .8 - .13 * i)
    return FX._norm(x)


def breadcrack():
    x = _z(.6)
    for i, s in enumerate((.02, .04, .07, .12, .2)):
        _add(x, s, _hit(.04, 900, 3000, 90), .9 - .15 * i)
    return FX._norm(x)


def leaprise():
    """The slow jump: wind under feathers goes up, all else holds its breath."""
    d = 2.2
    u = _t(d)
    x = _noise(len(u), 200, 900) * np.interp(u, (0, 1.2, d), (0, 1, 0)) * .7
    for i, f in enumerate((147, 220, 294)):
        x = x + .22 * sin(2 * pi * f * (1 + .08 * u) * u + i) * np.interp(u, (0, 1.4, d), (0, 1, 0))
    return FX._norm(x)


def fightdust():
    """Two in a ball of dust: thuds, a squawk, a moo, feathers."""
    x = _z(2.6)
    for s in (.05, .32, .55, .9, 1.25, 1.5, 1.9, 2.2):
        _add(x, s, _hit(.14, 70, 600, 26), R.uniform(.5, .9))
    _add(x, .4, velosquawk(), .45)
    _add(x, 1.1, protomoo(), .5)
    _add(x, 1.7, velosquawk(), .35)
    _add(x, 0, _grains(2.5, 800, 2400, .1, .5), .4)
    return FX._norm(x)


def swampcome():
    """A green carpet of water rolls out over the dry sand."""
    d = 2.6
    x = _noise(int(SR * d), 160, 900) * np.interp(_t(d), (0, .4, 2., d), (0, 1, .7, 0)) * .7
    for i in range(15):
        _add(x, R.uniform(.1, 2.3), _blip(R.uniform(220, 420), R.uniform(480, 760), .09), .30)
    return FX._norm(x)


def swamppull():
    """And away with it: one long wet slurp, a cloth that cracks at its end."""
    d = 1.9
    u = _t(d)
    x = _noise(int(SR * d), 240, 1500) * np.interp(u, (0, .3, 1.5, d), (0, .7, 1, 0)) * (.7 + .3 * np.sin(2 * pi * (6 + 9 * u) * u))
    y = _z(2.5)
    _add(y, 0, x, .7)
    _add(y, .2, _blip(180, 620, 1.4), .25)
    _add(y, 1.82, _hit(.16, 300, 1900, 24), .9)
    return FX._norm(y)


def mudbubble():
    x = _z(1.7)
    for i in range(9):
        _add(x, .05 + .17 * i + R.uniform(0, .05), _blip(R.uniform(120, 200), R.uniform(300, 460), .12), .6)
    return FX._norm(x)


def netdrop():
    """A net on a handle: a round whoosh and a soft flop."""
    x = _z(.8)
    u = _t(.4)
    _add(x, 0, _noise(len(u), 400, 1900) * np.sin(pi * u / .4) ** 2, .7)
    _add(x, .38, _hit(.16, 160, 900, 26), .8)
    return FX._norm(x)


def bellstring():
    """Eight little bells on a string, all at once and one after the other."""
    x = _z(1.7)
    for i in range(16):
        _add(x, .02 + .07 * i + R.uniform(0, .03), _ping(R.choice((1047, 1175, 1319, 1568)), .5, 7, (1, .3, .1)), .4 * (1 - i / 22))
    return FX._norm(x)


def egginside():
    """Somebody taps from inside: tok, tok... tok; the shell lets go."""
    x = _z(1.5)
    for s in (.04, .26, .62):
        _add(x, s, _hit(.07, 300, 1300, 50), .7)
    for i, s in enumerate((.86, .90, .96, 1.05)):
        _add(x, s, _hit(.035, 800, 2800, 90), .75 - .12 * i)
    return FX._norm(x)


def babyheart():
    """A heart as small as a grape."""
    x = _z(2.0)
    for i in range(6):
        _add(x, .04 + .31 * i, _hit(.08, 70, 300, 34), .9)
        _add(x, .13 + .31 * i, _hit(.07, 80, 360, 38), .55)
    return FX._norm(x)


def _chirp(f, d=.13):
    u = _t(d)
    return sin(2 * pi * np.cumsum(f * (1 + .35 * np.sin(pi * u / d))) / SR) * np.sin(pi * u / d) ** 1.3


def chicks():
    """Fifteen small voices."""
    x = _z(2.4)
    for i in range(24):
        _add(x, R.uniform(0, 2.2), _chirp(R.uniform(620, 1100), R.uniform(.08, .16)), R.uniform(.25, .6))
    return FX._norm(x)


def onechick():
    x = _z(.6)
    _add(x, .02, _chirp(820, .15), .8)
    _add(x, .26, _chirp(960, .18), .8)
    return FX._norm(x)


def irisbone():
    """Plates of bone slide over each other: a ring opens."""
    x = _z(1.1)
    for i in range(13):
        _add(x, .03 + .062 * i, _ping(420 + 26 * i, .10, 30, (1, .4)), .45)
    _add(x, .1, _noise(int(SR * .8), 500, 1500) * _env(int(SR * .8), .2, .4), .22)
    return FX._norm(x)


def sundial():
    """The sun runs round and round."""
    d = 3.2
    u = _t(d)
    x = _noise(len(u), 200, 1100) * (.5 + .5 * np.sin(2 * pi * (.6 + .25 * u) * u)) * _env(len(u), .3, .7) * .6
    for i in range(20):
        _add(x, .1 + .15 * i, _ping(500 + 40 * (i % 12), .08, 40, (1, .4)), .28)
    return FX._norm(x)


def scalesdown():
    """A brass pan goes down and meets the foot."""
    x = _z(1.5)
    _add(x, 0, _creak(.6, 240, 330), .35)
    _add(x, .55, _ping(392, .9, 5, (1, .5, .25)), .6)
    _add(x, .56, _hit(.06, 300, 1800, 60), .5)
    return FX._norm(x)


def adding():
    """The brass calculator: crank, wheels, bell."""
    x = _z(2.5)
    for i in range(20):
        _add(x, .03 + .085 * i, _hit(.035, 500, 2200, 80), .5 + .2 * (i % 3 == 0))
    for i in range(4):
        _add(x, .1 + .43 * i, _creak(.2, 180, 260), .28)
    _add(x, 1.85, _ping(1047, .6, 6, (1, .3)), .6)
    return FX._norm(x)


def medalset():
    x = _z(1.1)
    for i, s in enumerate((.02, .16, .27, .35, .41)):
        _add(x, s, _ping(784 + 40 * i, .5, 7, (1, .45, .2)), .6 - .09 * i)
    return FX._norm(x)


def tugbone():
    """Tug... tug... tug... pop: and it is out."""
    x = _z(2.4)
    for i, s in enumerate((.05, .52, 1.0)):
        _add(x, s, _grains(.30, 700, 2000, .06, .15), .6)
        _add(x, s + .02, _blip(130, 210 + 30 * i, .22), .4)
    _add(x, 1.55, _blip(170, 640, .16), .9)
    _add(x, 1.60, _hit(.10, 250, 1600, 30), .7)
    _add(x, 1.68, _grains(.6, 800, 2600, .02, .4), .5)
    return FX._norm(x)


def sniffsand():
    """A long nose near the ground: sniff, sniff, sniiiff."""
    x = _z(1.9)
    for s, d in ((.02, .16), (.27, .16), (.50, .16), (.82, .75)):
        n = int(SR * d)
        _add(x, s, _noise(n, 500, 2100) * np.sin(pi * np.arange(n) / n) ** 1.4, .7)
    return FX._norm(x)


def digsand():
    x = _z(1.9)
    for i in range(9):
        _add(x, .02 + .19 * i, _grains(.16, 700, 2400, .02, .1), .8)
        _add(x, .02 + .19 * i, _hit(.06, 160, 700, 50), .35)
    return FX._norm(x)


def noseblow():
    """Burghi cries like a trumpet that has a cold."""
    x = _z(1.3)
    a = np.tanh(1.6 * _voice(.75, 208, 262, .03, .5, (300, 1200))) * _env(int(SR * .75), .02, .12)
    _add(x, .02, a, .7)
    _add(x, .86, np.tanh(1.6 * _voice(.30, 262, 208, .02, .5, (300, 1200))) * _env(int(SR * .30), .02, .12), .6)
    return FX._norm(x)


def lanternon():
    """A small light wakes: a match, a warm breath, a tone."""
    x = _z(1.3)
    _add(x, .0, _noise(int(SR * .14), 700, 2500) * _env(int(SR * .14), .01, .09), .4)
    _add(x, .12, _hit(.20, 120, 600, 16), .5)
    _add(x, .16, _ping(587, 1.0, 4, (1, .3, .08)), .5)
    return FX._norm(x)


def fifteenlights():
    """Fifteen lanterns, one after the other, a little tune of three notes that goes round."""
    x = _z(4.4)
    for i in range(15):
        f = (392, 440, 523, 587, 659)[(i * 2) % 5]
        _add(x, .05 + .21 * i, _ping(f, 1.2, 3.5, (1, .3, .08)), .42)
        _add(x, .02 + .21 * i, _hit(.05, 300, 1300, 50), .12)
    return FX._norm(x) * _env(len(x), .005, .9)


def tentflap():
    """Felt and ropes in the desert wind."""
    x = _gust(2.6)
    x = np.asarray(x, float).copy()
    for s in (.3, .75, 1.3, 1.9):
        if s < len(x) / SR - .3:
            _add(x, s, _hit(.14, 90, 620, 22), .55)
    return FX._norm(x)


def drawersrun():
    """Drawer after drawer comes out by itself."""
    x = _z(2.6)
    for i in range(12):
        s = .04 + .18 * i
        _add(x, s, _noise(int(SR * .16), 260, 1200) * _env(int(SR * .16), .03, .06), .45)
        _add(x, s + .15, _wood(.20), .5)
    return FX._norm(x)


def honeyglass():
    """Sand turns to clear honey: a wide glass chord that grows out of a hiss."""
    d = 3.4
    u = _t(d)
    x = _noise(len(u), 900, 2600) * np.interp(u, (0, .5, 1.2, d), (0, .4, 0, 0))
    for i, f in enumerate((220, 330, 440, 554, 660)):
        x = x + (.30 - .04 * i) * sin(2 * pi * f * u + .3 * np.sin(2 * pi * 4 * u)) * np.interp(u, (0, .3 + .12 * i, 1.6, d), (0, 0, 1, 0))
    return FX._norm(x)


def fleshwave():
    """Bones put on their flesh: a warm wave runs over them, two short breaths at the end."""
    d = 1.6
    u = _t(d)
    x = _noise(len(u), 150, 800) * np.sin(pi * u / d) ** 2
    y = _z(2.4)
    _add(y, 0, x, .7)
    _add(y, 1.2, velohiss(), .35)
    _add(y, 1.4, protomoo()[:int(SR * .9)] * _env(int(SR * .9), .01, .3), .5)
    return FX._norm(y)


def dishslide():
    x = _z(1.2)
    n = int(SR * .5)
    _add(x, 0, _noise(n, 300, 1500) * _env(n, .05, .1), .4)
    for i, s in enumerate((.56, .68, .76, .82)):
        _add(x, s, _ping(620 + 60 * i, .35, 9, (1, .5, .2)), .6 - .12 * i)
    return FX._norm(x)


def flashpan():
    """The old flash: powder, light, smoke."""
    x = _z(1.4)
    _add(x, .0, _hit(.05, 800, 2800, 70), .6)
    _add(x, .03, _hit(.5, 110, 1300, 9), 1.)
    _add(x, .2, _noise(int(SR * 1.0), 500, 1700) * _env(int(SR * 1.0), .02, .8), .16)
    return FX._norm(x)


def scrollroll():
    """A paper as long as a carpet."""
    d = 1.3
    u = _t(d)
    x = _noise(len(u), 500, 2300) * (.6 + .4 * np.sign(np.sin(2 * pi * (14 + 12 * u) * u))) * np.interp(u, (0, .1, 1., d), (0, .8, .6, 0))
    y = _z(1.6)
    _add(y, 0, x, .6)
    _add(y, 1.22, _hit(.10, 180, 1100, 34), .7)
    return FX._norm(y)


def maizewind():
    """Long dry leaves talk to each other."""
    d = 3.2
    u = _t(d)
    x = _noise(len(u), 700, 2400) * (.45 + .4 * np.sin(2 * pi * .7 * u) + .15 * np.sin(2 * pi * 2.3 * u)) * _env(len(u), .3, .8)
    for s in R.uniform(0, 3., 36):
        _add(x, s, _hit(.03, 900, 2600, 90), R.uniform(.05, .2))
    return FX._norm(x)


def fieldtears():
    """The earth opens like a seam: a run of small tears, a deep breath from below."""
    x = _z(2.6)
    for i in range(18):
        _add(x, .04 + .06 * i, _hit(.06, 200, 1300, 44), .7)
    _add(x, .3, _boom(44, 1.8, 1.8), .8)
    _add(x, 1.1, _noise(int(SR * 1.3), 400, 1800) * _env(int(SR * 1.3), .1, .8), .32)
    return FX._norm(x)


def conebreath():
    """A newborn volcano breathes: three puffs, stones that rattle down its side."""
    x = _z(4.2)
    for s in (.05, 1.25, 2.45):
        _add(x, s, _boom(52, 1.0, 2.6), 1.)
        _add(x, s, _noise(int(SR * .9), 160, 1000) * _env(int(SR * .9), .02, .7), .6)
        for j in range(9):
            _add(x, s + .45 + .07 * j + R.uniform(0, .04), _hit(.03, 700, 2300, 80), .25)
    return FX._norm(np.tanh(x))


def potpuff():
    """A volcano in a flower pot: pop, paff, fizz."""
    x = _z(1.3)
    _add(x, .02, _blip(210, 520, .08), .7)
    _add(x, .10, _hit(.20, 130, 900, 18), .9)
    _add(x, .22, _noise(int(SR * .8), 700, 2300) * _env(int(SR * .8), .02, .6), .22)
    return FX._norm(x)


def starturn():
    """The sky turns: high quiet tones that change places."""
    d = 4.0
    u = _t(d)
    x = 0 * u
    for i, f in enumerate((523, 587, 784, 880)):
        x = x + sin(2 * pi * f * u) * (.5 + .5 * np.sin(2 * pi * (.18 + .05 * i) * u + 1.6 * i)) * (.30 - .05 * i)
    return FX._norm(x) * _env(len(x), .8, 1.4)


NEW = {f.__name__: f for f in (dunehum, sandwall, grainsend, handfulsand, velohiss, velosquawk, velochirr, protomoo, protocall, protochew, bigfeet, velofeet, clawtap, clawslide, beaksnap, bitecrack, breadcrack,
                               leaprise, fightdust, swampcome, swamppull, mudbubble, netdrop, bellstring, egginside, babyheart, chicks, onechick, irisbone, sundial, scalesdown, adding, medalset, tugbone,
                               sniffsand, digsand, noseblow, lanternon, fifteenlights, tentflap, drawersrun, honeyglass, fleshwave, dishslide, flashpan, scrollroll, maizewind, fieldtears, conebreath, potpuff, starturn)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMLMC-L"),
            [("refwhistle", .02, 0), ("limpwheel", .1, -8), ("refwhistle", w(0, -1), -6), ("handfulsand", e(0) + .05, -7), ("crickets", w(1), -9), ("hush", w(1, -1), -9), ("whoosh", w(2) - .1, -9), ("skeleton", w(2, 2), -6), ("sting", w(2, -1), -9), ("starturn", w(3) - .1, -5), ("yearsrun", w(3, -1) - .3, -9),
             ("teeth", w(4), -9), ("squeak", w(4, -1), -8), ("fleshwave", g(5, .02), -3), ("beaksnap", g(5, .55), -6), ("clawslide", g(5, .78), -6), ("clock", w(6), -8), ("hush", w(6, -1), -8), ("wind", w(7), -7), ("deephum", w(7, -1), -8), ("refwhistle", w(8), -9), ("fanfare", w(8, -1), -10)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-LMLC-"),
            [("tentflap", .02, -3), ("hammer", .35, -5), ("hammer", .75, -5), ("lidcreak", g(0, .5), -8), ("stamp", g(0, .8), -8), ("thud", w(1) + .15, -4), ("handfulsand", w(1) + .3, -7), ("spoon", w(2), -9), ("pour", w(2, 2), -5), ("tinybell", w(2, -1), -9), ("motoroff", w(3), -8), ("moonsteps", g(3, .4), -9), ("sting", w(3, -1), -10),
             ("rustle", w(4), -7), ("digsand", g(4, .3), -7), ("skeleton", w(4, -1), -7), ("squeak", w(5), -9), ("velohiss", w(5, -1), -6), ("protochew", w(6), -9), ("clawslide", w(6, 1), -5), ("beaksnap", w(6, -1), -9), ("quill", w(7), -5), ("quill", w(7, -1) - .2, -5), ("bigong", w(8), -10), ("glasshum", w(8, -1), -9),
             ("stamp", w(9), -4), ("rumble", w(9, -1), -8)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMCMLMC-L"),
            [("giantstep", .05, -2), ("smallroar", .55, -4), ("giantstep", w(0, 1), -6), ("clang", g(0, .5), -8), ("skeleton", g(0, .75), -10), ("balloonup", w(1) - .1, -9), ("squeak", w(1) + .3, -7), ("tick", w(1, -1), -8), ("pfff", e(1) - .05, 0), ("balloonup", e(1) + .1, -5), ("flop", w(2), -7), ("velosquawk", w(2, -1) - .2, -4),
             ("velochirr", w(3), -7), ("tick", w(3, -1), -8), ("rustle", w(4), -7), ("velohiss", w(4, -1), -6), ("tinybell", w(5, 1), -10), ("tinybell", w(5, 3), -10), ("harp", w(5, -1), -10), ("wingbeat", w(6), -5), ("velosquawk", e(6) - .1, -6), ("flop", e(6) + .2, -6), ("velofeet", w(7) - .1, -4), ("motoroff", g(7, .4), -9), ("whoosh", w(7, -1), -8),
             ("spoon", w(8), -9), ("clawslide", w(8, -1) - .3, -3), ("creep", w(8, -1), -10)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLC-L"),
            [("lidcreak", .02, -6), ("bigfeet", .15, -3), ("protomoo", w(0, -1) - .2, -4), ("squeak", w(1), -8), ("beaksnap", w(1, -1), -4), ("bigfeet", w(2), -8), ("protomoo", w(2, 3), -8), ("protocall", w(2, -1), -10), ("fanfare", w(3), -11), ("boardlift", w(3, -1), -7), ("bigfeet", w(4), -8), ("velofeet", w(4, -1) - .2, -7),
             ("springjets", e(4) - .05, -3), ("velosquawk", e(4) + .1, -4), ("whistle", w(5), -9), ("flop", e(5) + .05, -6), ("scalesdown", w(6), -5), ("velochirr", w(6, -1), -8), ("clawslide", w(7), -8), ("velochirr", w(7, -1), -7), ("wind", w(8), -9), ("paper", w(8, -1), -8), ("protochew", w(9), -6), ("squish", w(9, -1), -8), ("slide", w(10), -7), ("boing", w(10, -1), -8)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMMLC-MLM"),
            [("clang", .05, -6), ("tinybell", w(0, 2), -9), ("clawtap", w(1), -3), ("sting", w(1, -1), -9), ("bigong", w(2), -9), ("clawslide", w(2, 1), -6), ("velofeet", g(2, .55), -5), ("clawtap", w(2, -1), -8), ("rustle", w(3), -8), ("boing", w(3, -1), -10), ("deephum", w(4), -9), ("clawslide", g(4, .55), -4), ("walltear", w(4, -1), -6),
             ("clang", w(5), -7), ("clang", w(5, -1), -7), ("engines", w(6), -10), ("springjets", w(6, 2), -9), ("clock", w(6, -1), -9), ("squeak", w(7), -7), ("drip", w(7, -1), -9), ("riser", e(7) + .02, -9), ("thud", w(8) - .15, -5), ("pop", w(8, 1), -8), ("slurp", w(8, -1), -6), ("wingbeat", w(9), -6), ("velosquawk", g(9, .5), -9), ("whoosh", w(9, -1), -8),
             ("velochirr", w(10), -7), ("clawtap", w(10, -1), -8), ("hush", w(11), -8), ("limpwheel", w(11, -1), -9)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMMLC-L"),
            [("frogtock", .05, -4), ("splash", w(0, -1), -8), ("swampcome", w(1) - .1, -2), ("mudbubble", g(1, .5), -3), ("frogsolo", e(1), -9), ("refwhistle", w(2), -8), ("duck", w(2, -1), -6), ("frogchoir", w(3), -11), ("stoneknock", w(3, -1), -6), ("squeak", w(4), -8), ("hush", w(4, -1), -8), ("handfulsand", w(5), -5), ("drywind", w(5, 3), -8),
             ("swamppull", g(5, .57), 0), ("flop", w(6), -5), ("flop", w(6) + .5, -6), ("drip", w(6, -1), -7), ("wind", w(7), -9), ("grainsend", w(7, -1) - .4, -6), ("frogtock", w(8), -6), ("chalksum", w(8, 1), -7), ("deskbell", w(8, -1), -8)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMMLC-LC-MLMLC-"),
            [("creep", .02, -5), ("bellstring", g(0, .72), -2), ("velosquawk", w(0, -1), -7), ("wind", w(1), -9), ("lidcreak", w(1, -1), -8), ("boing", w(2), -9), ("spinhall", w(2, -1) - .3, -11), ("motoroff", w(3), -7), ("rustle", w(3, 2), -7), ("skeleton", w(3, -1), -7), ("refwhistle", w(4) - .1, -8), ("netdrop", w(4) + .25, -1), ("onechick", e(4), -8),
             ("camera", w(5), -8), ("camera", w(5, 2), -8), ("thud", g(5, .55), -5), ("yearsrun", w(6), -9), ("harp", g(6, .3), -10), ("babyheart", g(6, .45), -1), ("squeak", w(7), -8), ("onechick", e(7), -5), ("egginside", w(8) - .25, 0), ("chicks", w(8, -1), -8), ("velochirr", w(9), -5), ("boing", w(9, -1), -8), ("stormface", w(10), -9), ("wind", w(10, 2), -5), ("velochirr", w(10, -1), -7),
             ("breadcrack", w(11), -4), ("sting", w(11, 2), -10), ("munch", w(11, -1), -6)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMLMLC-"),
            [("sundial", .02, -1), ("squeak", w(0, -1), -9), ("stoneknock", w(1), -7), ("irisbone", g(1, .5), -1), ("camera", w(2), -5), ("irisbone", w(2, -1) - .3, -5), ("harp", w(3), -10), ("glasshum", g(3, .5), -7), ("crickets", w(4) - .3, -7), ("velohiss", w(4, -1) - .1, -3), ("clang", w(5), -7), ("quill", w(5, 2), -8), ("velofeet", g(5, .42), -5), ("starturn", g(5, .45), -10),
             ("protochew", g(5, .72), -4), ("goldswell", w(6), -9), ("deephum", w(6, -1), -9), ("squeezebox", w(7) - .1, -5), ("tinybell", w(7, -1), -8), ("clang", w(8), -7), ("onechick", w(8, 2), -9), ("protomoo", w(8, -1), -7), ("candlesout", w(9) + .2, -4), ("drip", e(9), -9)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "L-LMC-C-LC-MMLC"),
            [("protochew", .02, -4), ("drywind", w(0, 2), -8), ("creep", w(1) - .1, -4), ("velofeet", w(1), -11), ("velohiss", w(1, -1), -7), ("horn", w(2), -8), ("protochew", w(2, -1), -5), ("leaprise", w(3) - .2, 0), ("velosquawk", w(3, 1), -5), ("clawslide", w(4), -2), ("protomoo", w(4, -1), -5), ("fightdust", w(5) - .1, -4), ("squeak", w(5, -1), -9),
             ("deephum", w(6), -8), ("protocall", w(6, 1), -10), ("bitecrack", w(6) + .755 * (w(7) - w(6)), 2), ("breadcrack", w(7) + .1, -2), ("boing", w(7, -1), -10), ("spaceping", w(8), -8), ("skeleton", w(8, -1), -7), ("bigbell" if "bigbell" in FX.FX else "bigong", w(9), -6), ("paper", w(9) + .3, -6), ("grainsend", w(10), -4), ("dunehum", w(10, 1), -5)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "MLMC-ML-MLMLC-"),
            [("cheer", .05, -7), ("bigong", .35, -7), ("clang", w(0, -1), -10), ("glasshum", w(1), -8), ("moonsteps", w(1, 1), -10), ("clawslide", w(1, -1) - .4, -6), ("medalset", w(2) + .3, -2), ("cheer", w(2, -1), -9), ("skeleton", w(3) + .30 * (e(3) - w(3)), -1), ("thud", w(3) + .33 * (e(3) - w(3)), -4), ("beaksnap", w(3, -1), -7),
             ("medalset", w(4) + .4, -3), ("fanfare", w(4, -1), -9), ("wind", w(5) - .1, -5), ("grainsend", w(5, -1), -6), ("adding", w(6) - .1, -1), ("bigfeet", w(7), -10), ("velosquawk", w(7, -1) - .4, -5), ("velochirr", e(7), -8), ("clang", w(8, 2), -5), ("bigong", g(8, .60), -7), ("paper", w(9), -5), ("paper", g(9, .5), -5), ("wind", w(9, -1), -9),
             ("grainsend", w(10), -5), ("dunehum", w(10, -1) - .3, -2)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLC-LC-C-L"),
            [("dunehum", .02, 0), ("wind", w(0, 1), -7), ("squeak", w(1), -9), ("wind", w(1, 1), -8), ("dunehum", w(2) - .2, -3), ("sting", w(2, -1), -9), ("handfulsand", w(3), -6), ("boing", w(3, -1) - .2, -8), ("rainfall", w(4) - .2, -3), ("dunehum", g(4, .35), -5), ("sandwall", g(4, .66), 2), ("limpwheel", w(5), -8), ("sandwall", w(5) + .4, -4),
             ("refwhistle", w(5, -1), -8), ("sandwall", w(6), -8), ("slowheart", w(6, 1), -5), ("grainsend", w(7) - .8, 0), ("hush", w(7, 1), -10), ("medalset", w(8) - .1, -6), ("wind", w(8, -1), -10)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLLL-LC-LL"),
            [("handfulsand", .1, -3), ("harp", w(0, -1), -11), ("squeak", w(1), -7), ("digsand", w(1, 1), -7), ("chicks", w(2) - .1, -2), ("onechick", w(2, -1), -6), ("chicks", w(3) - .2, -3), ("boing", w(3, -1), -8), ("tick", w(4), -8), ("onechick", w(4, -1), -6), ("bigfeet", w(5) - .1, -5), ("chicks", g(5, .5), -5), ("protomoo", w(5, -1), -9),
             ("onechick", e(6), -8), ("wind", w(7) - .3, -4), ("handfulsand", g(7, .3), -6), ("grainsend", w(7, -1), -4), ("starturn", w(8) - .4, -2), ("protocall", w(8, -1), -11), ("crickets", w(9), -9), ("fifteenlights", w(10) - .3, 0)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "LC-C-LMLLC-ML"),
            [("skeleton", .1, -5), ("tick", w(0, 2), -8), ("stool" if "stool" in FX.FX else "thud", w(0, -1), -7), ("tugbone", w(1) - .1, 1), ("wind", w(1, -1), -9), ("creep", w(2) - .1, -5), ("sniffsand", w(3) - .1, -1), ("digsand", g(3, .55), -2), ("firedies", w(4), -11), ("squeak", w(4, -1), -9), ("spark", w(5), -10), ("deephum", w(5, -1), -9), ("bigfeet", w(6), -7),
             ("wind", w(6, 2), -8), ("digsand", g(6, .5), -6), ("protocall", g(6, .80), -1), ("drip", w(7), -8), ("noseblow", w(7, -1) - .1, -2), ("scalesdown", w(8) - .1, -2), ("wind", w(8, -1), -10), ("lullaby", w(9) - .1, -6)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMLML-LC-MLL"),
            [("cuffs", .05, -4), ("handfulsand", w(0, -1), -5), ("handfulsand", w(1), -3), ("harp", w(1, -1), -11), ("stampno", w(2), -7), ("paper", w(2, -1), -6), ("sandwall", w(3) - .2, -9), ("honeyglass", w(3, 1), -1), ("drawersrun", w(4) - .1, -3), ("tinybell", w(4, 3), -9), ("fleshwave", g(4, .55), 0), ("quill", w(5), -6), ("spoon", w(5, -1), -9),
             ("dishslide", g(6, .28), -3), ("velohiss", w(6), -7), ("clawtap", g(6, .62), -4), ("rustle", g(6, .55), -8), ("beaksnap", g(7, .30), 0), ("velosquawk", g(7, .34), 0), ("protochew", w(7, -1), -7), ("squeak", w(8), -8), ("camera", w(8, -1), -8), ("deephum", w(9), -9), ("flashpan", w(9) - .6 + .52 * (e(9) - w(9) + .8), 1), ("starturn", w(9, -1), -8)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "MLMC-MLLMC-L"),
            [("scrollroll", .15, 0), ("quill", w(0, 5), -5), ("quill", w(0, -1), -5), ("beaksnap", w(1), -9), ("stoneknock", w(1, -1), -8), ("cheer", w(2, 2), -8), ("whoosh", w(2, -1), -8), ("beaksnap", w(3), -3), ("bitecrack", w(3, -1), -8), ("tinybell", w(4), -7), ("fanfare", w(4, -1), -7), ("starturn", w(5) - .1, -3), ("wind", w(5, -1), -9),
             ("lampson", g(6, .36), -4), ("velohiss", g(6, .40), -7), ("lampson", g(6, .52), -4), ("protomoo", g(6, .55), -7), ("lampson", g(6, .70), -4), ("grainsend", g(6, .72), -7), ("pour", w(7), -5), ("slurp", w(7, 3), -8), ("spoon", w(7, -1), -8), ("maizewind", w(8) - .2, -2), ("fieldtears", g(8, .30), -1), ("conebreath", g(8, .56), 0), ("fireball", g(8, .75), -10),
             ("potpuff", w(9) + .1, -4), ("potpuff", w(9) - .3 + .52 * (e(9) - w(9) + .8), 0), ("sting", w(9, -1), -9)])


SCENES = {f"i{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
