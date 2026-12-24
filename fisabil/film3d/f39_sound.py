"""Story sounds of film 39, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A lake with a plug in it: a chain of beads that comes up out of the water, the gulp of a drain as wide as a field, oars, frogs and a kettle of a morning, a mine that rings like a cave, a drill that sticks,
an iron tower that goes down floor by floor, cups that fall one after the other, a measuring tape that runs out, drums that dance on mud, a switch thrown three times, a cage on a rope, a small car,
sugar in tea, a salt roof that gives way, a guest who swallows eleven barges, a tug that puffs its last, a canal that runs backwards, a fall fifty metres high, the sneeze of the Earth, barges like
corks, a salt cellar, a line that never ends, a till, a line that pulls the angler, and the bell of a postman who has been on the road for fifty years.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 38."""
import numpy as np
import sfx as FX
import f38_sound                                                   # registers the sounds of films 5 to 38 as well
from f32_sound import _noise, _add, _blip, _t, _wood, _z, _hit, _ping, moves, _creak, _boom
from f36_sound import _tone

SR = FX.SR
R = np.random.default_rng(39000)
sin, pi = np.sin, np.pi


def _bub(x, n, t0, t1, a=.3, f=(170, 520)):
    """n bubbles between t0 and t1."""
    for _ in range(n):
        q = R.uniform(*f)
        _add(x, R.uniform(t0, t1), _blip(q, q * R.uniform(1.5, 2.2), R.uniform(.05, .11)), a * R.uniform(.3, 1))


def _env(d, *p):
    return np.interp(_t(d), [q[0] for q in p], [q[1] for q in p])


def _roar(d, a, b, wob=.25, f=2.1):
    """Falling water: a wide band that breathes."""
    u = _t(d)
    return _noise(len(u), a, b) * (1 - wob + wob * sin(2 * pi * f * u) * sin(2 * pi * f * .37 * u + 1))


def stillwater():
    """Small waves lap at a boat; a rope talks to a post; far off two frogs."""
    d = 4.2
    x = _z(d)
    for i in range(9):
        t = .15 + i * .42 + R.uniform(-.06, .06)
        _add(x, t, _noise(int(.30 * SR), 180, 900) * np.hanning(int(.30 * SR)), .30 * R.uniform(.5, 1))
        _add(x, t + .08, _blip(R.uniform(240, 330), R.uniform(420, 560), .09), .30)
    for t, f in ((.9, 128), (1.15, 128), (2.6, 156), (2.85, 156)):
        u = _t(.17)
        _add(x, t, np.tanh(2.5 * sin(2 * pi * f * u)) * (sin(2 * pi * 34 * u) > -.2) * np.hanning(len(u)), .14)
    _add(x, 1.7, _creak(.5, 120, 160), .16)
    return x


def rodbend():
    """A rod bends and its line begins to sing."""
    d = 2.0
    x = _z(d)
    _add(x, 0, _creak(1.5, 150, 290, 8, 30), .5)
    _add(x, .25, _tone(((0, 330), (1.5, 620)), 1.55, .5, .3, .006), .13)
    _bub(x, 8, .2, 1.7, .25)
    return x


def beadchain():
    """A wet chain of brass beads runs over the edge of a boat."""
    d = 2.2
    x = _z(d)
    for i in range(46):
        t = 2.0 * (i / 46) ** .9
        _add(x, t, _ping(R.uniform(820, 1180), .10, 34, (1, .25, 0)), .16 * R.uniform(.5, 1))
        if i % 3 == 0:
            _add(x, t, _wood(.05, 1.4), .14)
    _bub(x, 10, 0, 2, .2, (300, 700))
    return x


def heavehree():
    """Three heaves at a stuck thing: a creak, a splash of the hull, each one deeper."""
    x = _z(3.1)
    for i in range(3):
        _add(x, .95 * i, _creak(.5, 130 + 25 * i, 210 + 50 * i, 10, 26), .5)
        _add(x, .95 * i + .38, _hit(.5, 120, 900, 8), .35 + .15 * i)
        _add(x, .95 * i + .40, _boom(70, .5, 9), .3)
    return x


def lakeplop():
    """The plug of a lake jumps out: a cork the size of a table, then a gulp, then the throat of the drain."""
    d = 3.4
    x = _z(d)
    _add(x, .0, _creak(.35, 90, 180, 14, 40), .35)
    _add(x, .36, _blip(120, 520, .16), 1.0)
    _add(x, .36, _boom(66, 1.0, 5), .8)
    for i in range(7):
        t = .75 + .36 * i
        _add(x, t, _blip(330 - 22 * i, 120, .24), .55)
        _add(x, t + .05, _noise(int(.26 * SR), 130, 700) * np.hanning(int(.26 * SR)), .35)
    _add(x, .7, _roar(2.6, 90, 620) * _env(2.6, (0, 0), (.6, .4), (2.6, 0)), .5)
    return x


def drainturn():
    """A whirl from near: a deep wheel of water that goes round and round, a little faster every time."""
    d = 4.6
    u = _t(d)
    ph = 2 * pi * np.cumsum(np.interp(u, (0, d), (.9, 2.4))) / SR
    x = _roar(d, 80, 700, .1) * (.55 + .45 * sin(ph)) + .5 * _noise(len(u), 300, 1500) * np.maximum(0, sin(ph + .7)) ** 3
    x = x + .35 * sin(2 * pi * np.cumsum(62 + 16 * sin(ph)) / SR)
    x *= _env(d, (0, 0), (.6, 1), (d - .7, 1), (d, 0))
    _bub(x, 26, .2, 4.2, .22)
    return x


def oarstrokes():
    """Oars in a hurry: rowlock, dip, spray, four times."""
    x = _z(2.6)
    for i in range(4):
        t = .60 * i
        _add(x, t, _wood(.16, .8), .45)
        _add(x, t + .10, _noise(int(.34 * SR), 200, 1500) * np.hanning(int(.34 * SR)), .5)
        _bub(x, 4, t + .15, t + .45, .3)
    return x


def leadline():
    """A sounding line goes down bead by bead, and a soft dab at the bottom."""
    x = _z(2.0)
    for i in range(7):
        _add(x, .18 * i, _ping(620 - 24 * i, .16, 18, (1, .2, 0)), .3)
        _add(x, .18 * i + .04, _blip(280, 430, .07), .25)
    _add(x, 1.42, _boom(80, .4, 10), .6)
    return x


def minecity():
    """A street under the ground: lamps hum, a lorry far off, one drop that echoes."""
    d = 4.4
    u = _t(d)
    x = .30 * (sin(2 * pi * 100 * u) + .5 * sin(2 * pi * 150.4 * u)) * (.8 + .2 * sin(2 * pi * .8 * u))
    x = x + .5 * _noise(len(u), 60, 260) * _env(d, (0, .1), (2.2, 1), (4.4, .1)) * (.7 + .3 * sin(2 * pi * 13 * u))
    for i in range(4):
        _add(x, 1.0 + .27 * i, _blip(620, 900, .07), .30 * .55 ** i)
        _add(x, 3.0 + .27 * i, _blip(540, 800, .07), .26 * .55 ** i)
    return x * _env(d, (0, 0), (.3, 1), (d - .5, 1), (d, 0))


def floorhop():
    """Seven floors jump on each other, each one a step higher, a little flag at the end."""
    x = _z(2.6)
    for i, f in enumerate((131, 147, 165, 175, 196, 220, 247)):
        _add(x, .28 * i, _wood(.10, 1 + .1 * i), .6)
        _add(x, .28 * i + .05, _tone(f * 2, .30, .01, .25), .30)
    _add(x, 2.05, _noise(int(.4 * SR), 500, 1800) * np.hanning(int(.4 * SR)) * (.5 + .5 * sin(2 * pi * 12 * _t(.4))[:int(.4 * SR)]), .3)
    return x


def onedropfall():
    """A drop lets go, whistles down, and hits a tin nose."""
    x = _z(1.9)
    _add(x, .0, _blip(260, 380, .10), .4)
    _add(x, .25, _tone(((0, 900), (.85, 380)), .85, .1, .1), .18)
    _add(x, 1.12, _ping(410, .6, 7), .7)
    _add(x, 1.12, _blip(500, 900, .09), .6)
    return x


def lakebreath():
    """A lake asleep on a thin roof: two long breaths, and under each one the roof creaks."""
    d = 4.4
    x = _z(d)
    for t in (0, 2.1):
        _add(x, t, _noise(int(1.1 * SR), 120, 620) * np.hanning(int(1.1 * SR)), .6)
        _add(x, t + 1.05, _noise(int(.9 * SR), 90, 420) * np.hanning(int(.9 * SR)), .5)
        _add(x, t + .75, _creak(.55, 80, 118, 7, 15), .40)
    return x


def deckhum():
    """A drill deck at dawn: a slow engine, a turning rod, a chain that taps."""
    d = 4.2
    u = _t(d)
    x = .45 * np.tanh(2 * sin(2 * pi * 46 * u) * (1 + .5 * sin(2 * pi * 5.75 * u))) + .22 * _noise(len(u), 200, 900) * (.5 + .5 * sin(2 * pi * 5.75 * u))
    for t in (.5, 1.35, 2.3, 3.2):
        _add(x, t, _ping(R.uniform(420, 560), .4, 10), .20)
    return FX._lp(x, 1500) * _env(d, (0, 0), (.4, 1), (d - .6, 1), (d, 0))


def drillstuck():
    """The bit goes faster and faster down, bites... and sits fast."""
    d = 2.9
    u = _t(2.1)
    f = np.interp(u, (0, 1.9, 2.1), (34, 96, 20))
    y = np.tanh(3 * sin(2 * pi * np.cumsum(f) / SR)) * .5 + .5 * _noise(len(u), 160, 1100) * (.5 + .5 * sin(2 * pi * np.cumsum(f / 3) / SR))
    x = _z(d)
    _add(x, 0, FX._lp(y, 1600) * np.interp(u, (0, .2, 2.0, 2.1), (0, .8, 1, .2)), .7)
    _add(x, 2.08, _hit(.5, 100, 800, 9), .9)
    _add(x, 2.08, _ping(196, .8, 5), .5)
    return x


def deepcrack():
    """A shot from far below, and the deck jumps after it."""
    x = _z(2.2)
    _add(x, 0, _hit(.25, 200, 2200, 18), .9)
    _add(x, .02, _boom(48, 1.5, 3), 1.0)
    for i in range(5):
        _add(x, .35 + .13 * i, _ping(R.uniform(300, 760), .35, 12), .32)
    return x


def ironlean():
    """A tower leans: one endless groan of iron, bolts that let go."""
    d = 3.6
    x = _z(d)
    _add(x, 0, _creak(3.3, 74, 46, 9, 4), 1.0)
    _add(x, .3, _tone(((0, 210), (2.6, 128)), 2.7, .6, .8, .012), .22)
    for t in (.9, 1.7, 2.2, 2.6, 2.85):
        _add(x, t, _ping(R.uniform(260, 420), .5, 8), .30)
    return x


def towergulp():
    """A tower goes down floor by floor: a groan, a gulp, a gulp, a gulp."""
    d = 3.8
    x = _z(d)
    _add(x, 0, _creak(3.0, 88, 52, 8, 12), .6)
    for i in range(5):
        t = .25 + .62 * i
        _add(x, t, _hit(.5, 90, 700, 7), .6)
        _add(x, t + .12, _blip(280 - 26 * i, 96, .30), .7)
    _add(x, .2, _roar(3.4, 100, 900) * _env(3.4, (0, 0), (.5, .6), (2.8, .5), (3.4, 0)), .5)
    _bub(x, 30, .3, 3.5, .28)
    return x


def lastblip():
    """The very last bit of something large: a squeak of a wheel and one small bubble."""
    x = _z(1.6)
    _add(x, 0, _creak(.7, 380, 300, 10, 16), .35)
    _add(x, 1.0, _blip(300, 760, .13), .8)
    return x


def cupsdrop():
    """Cup after cup falls out of a hand into soft mud: plop, plop, plop, plop."""
    x = _z(2.2)
    for i in range(5):
        _add(x, .36 * i, _blip(330 - 30 * i, 150, .13), .6)
        _add(x, .36 * i, _hit(.2, 120, 700, 18), .4)
        _add(x, .36 * i + .02, _ping(700 - 45 * i, .14, 24, (1, .2, 0)), .15)
    return x


def ringsnap():
    """A rubber ring is lifted a little... and snaps shut."""
    x = _z(1.3)
    _add(x, 0, _creak(.6, 260, 420, 20, 44), .4)
    _add(x, .85, _blip(520, 130, .12), .8)
    _add(x, .85, _hit(.15, 200, 1200, 26), .5)
    return x


def spiralin():
    """Slow, slower than walking... then a race round the hole, and in."""
    d = 3.8
    u = _t(d)
    ph = 2 * pi * np.cumsum(.5 * np.exp(u * .72)) / SR
    x = _noise(len(u), 160, 1200) * (.25 + .75 * np.maximum(0, sin(ph)) ** 2) * np.interp(u, (0, 3.3, 3.5, d), (.15, 1, .6, 0))
    x = x + .30 * sin(2 * pi * np.cumsum(90 * np.exp(u * .33)) / SR) * np.interp(u, (0, 3.2, 3.5, d), (0, .8, .2, 0))
    _add(x, 3.35, _blip(420, 110, .30), .8)
    return x


def taperun():
    """A measuring tape runs out by itself, faster and faster, the case jumps."""
    d = 2.4
    x = _z(d)
    t = 0
    while t < 2.1:
        _add(x, t, _hit(.03, 400, 2200, 90), .55)
        t += np.interp(t, (0, 2.1), (.055, .014))
    _add(x, 0, _noise(int(2.1 * SR), 400, 1700) * np.linspace(.1, .55, int(2.1 * SR)), .45)
    _add(x, 2.12, _hit(.2, 160, 1000, 16), .7)
    return x


def boxsearch():
    """Everything flies out of a tin box."""
    x = _z(2.4)
    for i in range(13):
        t = .17 * i + R.uniform(0, .05)
        k = i % 3
        _add(x, t, _wood(.07, R.uniform(.9, 1.5)) if k == 0 else _ping(R.uniform(420, 900), .22, 16) if k == 1 else _hit(.12, 180, 1100, 26), .42)
    return x


def farknocks():
    """From the dark end of a street: tok... tok-tok... with an echo as long as the street."""
    d = 3.0
    x = _z(d)
    for t in (.1, 1.05, 1.27, 2.1, 2.3):
        for i in range(4):
            _add(x, t + .19 * i, _boom(118, .3, 14), .55 * .5 ** i)
            _add(x, t + .19 * i, _ping(236, .3, 13, (1, .3, 0)), .22 * .5 ** i)
    return x


def drumdance():
    """Oil drums dance on a river of mud: a hollow band that knows only one song."""
    d = 4.2
    x = _z(d)
    for i in range(22):
        t = .19 * i + (0 if i % 4 else .02)
        f = (98, 131, 110, 147)[(i * 5 + i // 4) % 4]
        _add(x, t, _boom(f, .45, 9), .55 if i % 2 else .8)
        _add(x, t, _ping(f * 2.02, .45, 8, (1, .5, .1)), .30)
    _add(x, 0, _roar(d, 70, 480) * _env(d, (0, .2), (1, 1), (d - .5, 1), (d, 0)), .45)
    _bub(x, 18, .2, 3.8, .25, (110, 260))
    return x


def longcall():
    """A call into an endless street: the voice itself is gone, only its echoes run away."""
    x = _z(2.8)
    for i in range(6):
        _add(x, .34 * i, _tone(((0, 300), (.16, 350), (.30, 262)), .32, .03, .12) + .3 * _noise(int(.32 * SR), 300, 1200) * np.hanning(int(.32 * SR)), .6 * .66 ** i)
    return x


def switchthrice():
    """A brass knife switch: down... up, three times, and the whole street clicks after it."""
    x = _z(3.3)
    for i in range(3):
        for j, f in enumerate((210, 262)):
            t = i * 1.02 + j * .46
            _add(x, t, _hit(.10, 200, 1500, 34), .8)
            _add(x, t, _ping(f, .4, 10), .5)
            for q in range(5):
                _add(x, t + .07 + .05 * q, _hit(.04, 300, 1300, 70), .22 * .75 ** q)
    return x


def slowcage():
    """A cage on a rope that is in no hurry at all."""
    d = 4.4
    x = _z(d)
    for i in range(6):
        _add(x, .7 * i, _creak(.55, 116 + 8 * (i % 2), 138, 6, 12), .55)
        _add(x, .7 * i + .5, _ping(262, .3, 12, (1, .3, 0)), .22)
    u = _t(d)
    return x + .12 * sin(2 * pi * 58 * u) * _env(d, (0, 0), (.4, 1), (d - .5, 1), (d, 0))


def smallcar():
    """A small open car starts, coughs, and goes."""
    d = 3.2
    x = _z(d)
    for i in range(3):
        _add(x, .16 * i, _hit(.10, 120, 700, 22), .5)
    u = _t(2.6)
    f = np.interp(u, (0, .3, 1.2, 1.35, 2.6), (22, 34, 62, 44, 74))
    y = np.tanh(3 * sin(2 * pi * np.cumsum(f) / SR)) * (.8 + .2 * sin(2 * pi * np.cumsum(f / 2) / SR))
    _add(x, .52, FX._lp(y, 900) * np.interp(u, (0, .1, 1.9, 2.6), (0, 1, .8, 0)), .6)
    return x


def mudchase():
    """A wall of brown water comes along a street."""
    d = 3.8
    x = _roar(d, 60, 520, .3, 3.1) * _env(d, (0, .15), (2.6, 1), (d, .3))
    _add(x, 0, sin(2 * pi * np.cumsum(np.linspace(40, 58, int(d * SR))) / SR) * _env(d, (0, .1), (2.6, .8), (d, 0)), .5)
    _bub(x, 24, .2, 3.6, .3, (100, 300))
    return x


def lampcount():
    """A finger goes from lamp to lamp, each gives a small tone; the last hook gives none."""
    x = _z(2.6)
    for i in range(10):
        _add(x, .20 * i, _ping((523, 587, 659, 698, 784)[i % 5] * .75, .35, 9, (1, .15, 0)), .34)
    _add(x, 2.15, _wood(.08, .7), .4)
    return x


def hugheap():
    """Nine men and a robot in one hug: cloth, squeaks, a little wheel in the air."""
    x = _z(2.4)
    for i in range(7):
        _add(x, .16 * i, _noise(int(.3 * SR), 180, 900) * np.hanning(int(.3 * SR)), .4)
        _add(x, .16 * i + .06, _creak(.18, 300 + 40 * i, 460, 24, 50), .22)
    for i in range(12):
        _add(x, 1.2 + .085 * i, _hit(.03, 400, 1400, 80), .25 * (1 - i / 14))
    return x


def sugarplop():
    """A lump of sugar on a crane goes into a glass of tea as high as a house."""
    x = _z(2.2)
    _add(x, 0, _creak(.7, 210, 260, 10, 14), .30)
    _add(x, .9, _blip(520, 190, .20), .9)
    _add(x, .92, _ping(880, .9, 5, (1, .2, .05)), .22)
    _bub(x, 14, 1.0, 1.9, .3, (400, 900))
    return x


def sugarmelt():
    """Sugar goes: a thousand grains that get fewer."""
    d = 2.6
    x = _z(d)
    for _ in range(170):
        t = d * .92 * R.random() ** 1.7
        _add(x, t, _blip(R.uniform(700, 1300), R.uniform(900, 1700), .03), .16 * (1 - t / d))
    return x


def pillarsnap():
    """Pillars get thin and break, one, two; the roof bends, holds... and comes."""
    d = 3.8
    x = _z(d)
    for t, a in ((0, .6), (.75, .8), (1.3, .9)):
        _add(x, t, _hit(.25, 180, 1900, 16), a)
        _add(x, t, _boom(70, .7, 6), a)
    _add(x, .4, _creak(1.6, 96, 60, 7, 18), .5)
    _add(x, 1.9, _boom(40, 1.8, 2.4), 1.0)
    _add(x, 1.9, _noise(int(1.8 * SR), 70, 800) * np.exp(-_t(1.8) * 1.8), .8)
    for i in range(12):
        _add(x, 2.0 + 1.3 * R.random(), _boom(R.uniform(80, 150), .3, 12), .35)
    return x


def menufall():
    """A menu folds down to the floor and goes on and on."""
    x = _z(2.0)
    for i in range(14):
        _add(x, .02 + 1.7 * (i / 14) ** .8, _noise(int(.09 * SR), 350, 1700) * np.hanning(int(.09 * SR)), .5)
    return x


def bargetrain():
    """Eleven barges stand on their heads, one after the other: clonk-gulp, clonk-gulp."""
    d = 4.0
    x = _z(d)
    for i in range(11):
        t = .33 * i
        _add(x, t, _ping(147 - 4 * i, .5, 7), .45)
        _add(x, t + .11, _blip(260 - 12 * i, 100, .18), .6)
    _add(x, 0, _roar(d, 90, 700) * _env(d, (0, 0), (.5, .5), (3.4, .5), (d, 0)), .4)
    return x


def biggulp():
    """A guest as large as a lake swallows, tray and all."""
    x = _z(2.0)
    _add(x, 0, _noise(int(.4 * SR), 150, 1100) * np.linspace(0, 1, int(.4 * SR)) ** 2, .6)
    _add(x, .42, _blip(300, 80, .34), 1.0)
    _add(x, .60, _boom(58, .8, 6), .7)
    _add(x, 1.25, _blip(140, 210, .22), .5)
    return x


def bankslide():
    """A piece of land breaks off and slides, with cars and trees and all."""
    d = 3.4
    x = _z(d)
    _add(x, 0, _hit(.4, 120, 1300, 9), .8)
    _add(x, .1, _noise(int(3.1 * SR), 60, 560) * _env(3.1, (0, .3), (1.6, 1), (3.1, 0)), .8)
    for i in range(9):
        _add(x, .5 + .26 * i, _boom(R.uniform(80, 140), .3, 12), .35)
    _add(x, 1.4, _tone(330, .35, .02, .08) + _tone(392, .35, .02, .08), .18)
    return x


def tugfight():
    """The small tug: puff, puff, puff, slower... a last whistle."""
    d = 4.2
    x = _z(d)
    t, g = 0, .16
    while t < 3.1:
        _add(x, t, _noise(int(.13 * SR), 90, 700) * np.exp(-_t(.13)[:int(.13 * SR)] * 16), .9)
        _add(x, t, _boom(76, .2, 16), .4)
        t += g
        g *= 1.055
    _add(x, 3.0, _tone(((0, 466), (.6, 440), (1.1, 330)), 1.15, .05, .5, .01) + .6 * _tone(((0, 587), (.6, 554), (1.1, 415)), 1.15, .05, .5, .01), .22)
    return x


def backflow():
    """A canal runs, slows down, stands... and comes back."""
    d = 4.2
    x = _roar(d, 160, 1100, .3, 1.6) * _env(d, (0, .8), (1.5, .15), (2.0, .02), (2.4, .1), (d - .4, 1), (d, 0))
    _bub(x, 14, 0, 1.4, .3)
    _bub(x, 20, 2.5, 4.0, .35)
    _add(x, 1.75, _creak(.45, 150, 190), .3)
    return x


def highfall():
    """A waterfall fifty metres high: a broad low thunder with a bright skin."""
    d = 4.6
    x = _roar(d, 55, 420, .18, 1.1) + .42 * _roar(d, 500, 2000, .25, 2.3)
    return x * _env(d, (0, 0), (.45, 1), (d - .8, 1), (d, 0))


def housegrow():
    """A house of sixteen floors rises out of the mist on a lift of its own."""
    d = 2.8
    x = _z(d)
    for i in range(16):
        _add(x, 1.9 * (i / 16) ** .85, _wood(.05, 1 + .04 * i), .35)
    _add(x, 0, _tone(((0, 98), (2.0, 294)), 2.1, .2, .1), .28)
    _add(x, 2.1, _ping(587, .7, 6), .4)
    return x


def bathtub():
    """A camera pops; in the same moment comes a bathtub of water."""
    x = _z(2.2)
    _add(x, 0, _hit(.12, 300, 2200, 30), .8)
    _add(x, .06, _boom(110, .3, 14), .4)
    _add(x, .24, _noise(int(1.1 * SR), 130, 1600) * np.exp(-_t(1.1) * 4), .9)
    _add(x, .26, _boom(64, .7, 7), .6)
    for i in range(7):
        _add(x, 1.0 + .16 * i, _blip(420 + 40 * (i % 3), 700, .06), .32)
    return x


def wringout():
    """A hat is wrung out: cloth that groans, a jug of water, and a fish."""
    d = 3.0
    x = _z(d)
    _add(x, 0, _creak(1.0, 170, 260, 14, 34), .4)
    _add(x, .3, _noise(int(1.6 * SR), 300, 1500) * _env(1.6, (0, 0), (.2, .8), (1.2, .5), (1.6, 0)), .45)
    _bub(x, 26, .4, 1.9, .35, (350, 800))
    for i in range(6):
        _add(x, 2.05 + .14 * i, _hit(.06, 200, 1300, 40), .6)
    return x


def earthahah():
    """The ground draws breath: ah... aah... aaah..., each one higher."""
    x = _z(3.2)
    for i, (t, d) in enumerate(((0, .6), (.85, .75), (1.85, 1.2))):
        f = 82 * 1.22 ** i
        _add(x, t, _tone(((0, f), (d, f * 1.35)), d, d * .6, .06, .01) + .8 * _noise(int(d * SR), 150, 800) * np.linspace(0, 1, int(d * SR)) ** 1.5, .5)
    return x


def earthsneeze():
    """The largest sneeze there ever was."""
    d = 3.6
    x = _z(d)
    _add(x, 0, _noise(int(.30 * SR), 200, 1500) * np.linspace(0, 1, int(.30 * SR)) ** 2, .5)
    _add(x, .30, _boom(44, 2.0, 2), 1.0)
    _add(x, .30, _noise(int(2.6 * SR), 110, 1700) * np.exp(-_t(2.6) * 1.5), 1.0)
    _add(x, .33, _tone(((0, 330), (.3, 170)), .5, .01, .2), .35)
    return x


def geyserhold():
    """A jet of air and water that stands a hundred metres high: it hisses, flutters and rains."""
    d = 4.4
    u = _t(d)
    x = _roar(d, 140, 1500, .2, 6.3) + .4 * _roar(d, 50, 260, .3, 2.2) + .18 * _noise(len(u), 900, 2300) * (.5 + .5 * sin(2 * pi * 9 * u))
    return x * _env(d, (0, 0), (.25, 1), (d - .8, .9), (d, 0))


def jetdies():
    """The jet gets lower, a park fountain, a tap, one drop."""
    d = 4.0
    x = _roar(d, 180, 1300, .2, 5) * _env(d, (0, .9), (1.0, .4), (2.0, .08), (2.4, 0), (d, 0))
    for t in (2.5, 2.8, 3.25):
        _add(x, t, _blip(560, 860, .07), .45)
    return x


def mudsit():
    """Hulls sit down in mud, each with a sigh."""
    x = _z(2.6)
    for i, t in enumerate((0, .55, 1.0, 1.6)):
        _add(x, t, _noise(int(.45 * SR), 90, 500) * np.hanning(int(.45 * SR)), .6)
        _add(x, t + .12, _blip(200 - 15 * i, 90, .22), .55)
        _add(x, t + .1, _creak(.3, 130, 100, 8, 12), .25)
    return x


def corkbarge():
    """A whole iron barge shoots out of a lake like a cork: rise, pop, water, and the belly flop."""
    x = _z(3.0)
    _add(x, 0, _noise(int(.45 * SR), 80, 500) * np.linspace(0, 1, int(.45 * SR)) ** 2, .7)
    _add(x, .45, _blip(110, 480, .18), 1.0)
    _add(x, .46, _noise(int(.9 * SR), 180, 1500) * np.exp(-_t(.9) * 4), .6)
    _add(x, 1.9, _hit(.9, 80, 1100, 5), .9)
    _add(x, 1.9, _ping(123, 1.0, 4), .55)
    return x


def twocorks():
    """And another one, and another one."""
    x = _z(3.4)
    for t, k in ((0, 1.), (.85, 1.25)):
        _add(x, t, _blip(110 * k, 480 * k, .18), 1.0)
        _add(x, t, _noise(int(.8 * SR), 180, 1500) * np.exp(-_t(.8) * 4), .5)
        _add(x, t + 1.5, _hit(.7, 80, 1100, 6), .7)
        _add(x, t + 1.5, _ping(123 * k, .9, 4), .5)
    return x


def lakehiccup():
    """The lake hiccups, spits, and is ashamed."""
    x = _z(2.4)
    _add(x, 0, _blip(170, 420, .14), .9)
    _add(x, .30, _blip(420, 120, .10), .4)
    _add(x, .62, _noise(int(.5 * SR), 160, 1400) * np.exp(-_t(.5) * 7), .8)
    _add(x, .62, _blip(130, 560, .14), .9)
    _add(x, 1.55, _tone(((0, 196), (.45, 156)), .5, .08, .25), .35)
    return x


def classphoto():
    """Nine ships in a row: each says its number with a small horn."""
    x = _z(3.4)
    for i, f in enumerate((147, 165, 175, 196, 220, 233, 262, 294, 330)):
        _add(x, .30 * i, np.tanh(1.8 * _tone(f, .22, .02, .08)), .36)
    return FX._lp(x, 1500)


def deepcards():
    """Far down two old barges play cards: a card, a card, a bubble."""
    d = 3.6
    x = _z(d)
    for i in range(8):
        _add(x, .33 * i, FX._lp(_hit(.08, 200, 1400, 34), 900), .7)
        if i % 2:
            _bub(x, 3, .33 * i, .33 * i + .3, .35, (120, 260))
    u = _t(d)
    return x + .18 * sin(2 * pi * 55 * u) * _env(d, (0, 0), (.5, 1), (d - .6, 1), (d, 0))


def saltface():
    """A straw, a sip... and a face that folds together."""
    x = _z(2.2)
    _add(x, 0, _noise(int(.7 * SR), 300, 1500) * (.5 + .5 * sin(2 * pi * 19 * _t(.7))) * np.hanning(int(.7 * SR)), .5)
    _add(x, .85, _creak(.6, 420, 240, 40, 20), .5)
    _add(x, 1.0, _tone(((0, 294), (.3, 233), (.8, 220)), .9, .02, .4, .03), .25)
    return x


def saltpour():
    """A salt cellar as big as a church is shaken over a lake."""
    d = 3.2
    x = _z(d)
    for i in range(6):
        _add(x, .15 + .42 * i, _noise(int(.34 * SR), 500, 2200) * np.hanning(int(.34 * SR)), .6)
        _add(x, .15 + .42 * i, _ping(330, .3, 11), .16)
    _bub(x, 20, .4, 3, .15, (500, 900))
    return x


def movingday():
    """The new neighbours: small legs, a sofa, a drum that is a fish."""
    d = 4.0
    x = _z(d)
    for i in range(26):
        _add(x, .145 * i, _hit(.04, 260, 1400, 60), .28)
    for i in range(10):
        _add(x, .1 + .38 * i, _boom(92 if i % 2 else 110, .3, 13), .7)
    _bub(x, 18, .1, 3.8, .28)
    return x


def linerun():
    """A line goes down, the reel sings, metre after metre after metre."""
    d = 3.4
    u = _t(3.0)
    x = _z(d)
    _add(x, 0, FX._lp(np.tanh(2 * sin(2 * pi * np.cumsum(np.interp(u, (0, 2.8), (120, 330))) / SR)), 1100) * np.interp(u, (0, .2, 2.8, 3.0), (0, .5, 1, 0)), .30)
    t = 0
    while t < 2.9:
        _add(x, t, _hit(.03, 300, 1500, 80), .4)
        t += np.interp(t, (0, 2.9), (.075, .024))
    _add(x, 3.0, _wood(.08, 1.1), .6)
    return x


def shaftopen():
    """Three metres... the floor drops away... and it goes on falling."""
    d = 3.8
    x = _z(d)
    for i in range(3):
        _add(x, .2 * i, _ping(440, .25, 14, (1, .2, 0)), .3)
    _add(x, .85, _boom(60, 1.0, 5), .8)
    _add(x, .9, _tone(((0, 520), (2.2, 92)), 2.3, .05, .3, .004), .34)
    _add(x, .9, _noise(int(2.2 * SR), 90, 700) * _env(2.2, (0, .6), (2.2, 0)), .5)
    return x


def mistbell():
    """Something tall in the mist: a soft low bell over still water, a gull."""
    d = 3.8
    x = _z(d)
    _add(x, 0, _ping(174.6, 3.6, 1.1, (1, .3, .06)), .6)
    _add(x, 1.4, _ping(130.8, 2.3, 1.4, (1, .3, .05)), .5)
    for t in (2.2, 2.5):
        _add(x, t, _tone(((0, 760), (.12, 940), (.26, 700)), .28, .03, .1), .14)
    return x


def sunkenhome():
    """A house below the water: a music box heard through a lake."""
    d = 4.2
    x = _z(d)
    for i, f in enumerate((392, 330, 294, 330, 262, 294, 330, 196)):
        _add(x, .45 * i, _ping(f, 1.2, 3.4, (1, .12, 0)), .4)
    _bub(x, 16, .2, 4, .25, (120, 300))
    return FX._lp(x, 1000)


def bricktalk():
    """Knock, knock on a chimney; from inside a polite bubble answers."""
    x = _z(2.6)
    for t in (0, .20, .40):
        _add(x, t, _hit(.12, 160, 1000, 26), .8)
        _add(x, t, _boom(140, .2, 18), .4)
    for i in range(3):
        _add(x, 1.15 + .36 * i, _blip(150 + 30 * i, 330 + 60 * i, .22), .7)
    return x


def lampinterro():
    """A lamp swings on its wire over a guilty head."""
    d = 3.6
    x = _z(d)
    for i in range(5):
        _add(x, .70 * i, _creak(.45, 190 + 30 * (i % 2), 230, 9, 13), .42)
    u = _t(d)
    return x + .10 * sin(2 * pi * 100 * u) * _env(d, (0, 0), (.3, 1), (d - .4, 1), (d, 0))


def plugfits():
    """The plug fits a washbasin: plop; the basin fills."""
    x = _z(2.8)
    _add(x, 0, _blip(430, 130, .14), .9)
    _add(x, .02, _hit(.15, 150, 900, 22), .5)
    u = _t(2.2)
    _add(x, .3, _noise(len(u), 300, 1500) * np.interp(u, (0, .15, 1.9, 2.2), (0, .5, .4, 0)), .5)
    _add(x, .3, sin(2 * pi * np.cumsum(np.interp(u, (0, 2.2), (190, 430))) / SR) * np.interp(u, (0, .3, 1.9, 2.2), (0, .3, .3, 0)), .3)
    return x


def innocent():
    """The bars fall down, the cuffs fly, and somebody dances."""
    x = _z(3.2)
    _add(x, 0, _creak(.45, 120, 90, 10, 6), .4)
    _add(x, .5, _hit(.5, 100, 1100, 9), .9)
    _add(x, .5, _ping(165, .9, 5), .5)
    for i, f in enumerate((262, 330, 392, 330, 392, 523, 392, 523)):
        _add(x, 1.05 + .22 * i, _tone(f, .20, .01, .12), .32)
        _add(x, 1.05 + .22 * i, _boom(96, .16, 18), .3)
    return x


def monthsgo():
    """Steps round and round a table, leaves of a calendar, a clock."""
    d = 4.0
    x = _z(d)
    for i in range(18):
        _add(x, .22 * i, _boom(120 + 12 * (i % 3), .12, 26), .4)
        if i % 4 == 1:
            _add(x, .22 * i, _noise(int(.35 * SR), 350, 1600) * np.hanning(int(.35 * SR)), .42)
        if i % 2 == 0:
            _add(x, .22 * i + .1, _hit(.03, 500, 1500, 90), .35)
    return x


def tillstorm():
    """A till the size of a wardrobe: bell, drawer, and a river of coins."""
    d = 4.0
    x = _z(d)
    _add(x, 0, _ping(740, 1.0, 5, (1, .25, .05)), .5)
    _add(x, .16, _wood(.24, .7), .8)
    for _ in range(150):
        t = .45 + 3.2 * R.random()
        _add(x, t, _ping(R.uniform(620, 1150), .13, 26, (1, .3, 0)), .14)
    return x


def coinroll():
    """One coin falls into a palm... and rolls away."""
    x = _z(2.6)
    _add(x, 0, _ping(784, .6, 7, (1, .3, 0)), .5)
    t, g = .55, .20
    while t < 2.3:
        _add(x, t, _ping(700, .08, 40, (1, .3, 0)), .26)
        t += g
        g = max(.03, g * .86)
    return x


def lineyank():
    """The line pulls the angler: a twang, a bow wave, a boat that runs over the water."""
    d = 4.2
    x = _z(d)
    _add(x, 0, _ping(147, .8, 5), .6)
    _add(x, .05, _tone(((0, 180), (1.2, 340), (3.8, 420)), 3.9, .3, .5, .02), .13)
    u = _t(3.9)
    _add(x, .15, _noise(len(u), 160, 1500) * (.55 + .45 * np.maximum(0, sin(2 * pi * 4 * u))) * np.interp(u, (0, .5, 3.3, 3.9), (0, 1, .9, 0)), .7)
    for i in range(12):
        _add(x, .4 + .27 * i, _boom(82, .2, 16), .45)
    return x


def postbell():
    """A bicycle bell among the stars: ring-ring, very small in a very large night."""
    d = 3.8
    x = _z(d)
    for t in (.1, .55, 1.9):
        for i in range(7):
            _add(x, t + .045 * i, _ping(988, .7, 7, (1, .22, .05)), .22)
            _add(x, t + .045 * i + .4, _ping(988, .7, 7, (1, .1, 0)), .06)
    for i, f in enumerate((131, 196, 294)):
        _add(x, 0, _tone(f, 3.6, 1.2, 1.4, .003), .13)
    return x


def spacepedal():
    """Pedals, a chain and a loose spoke, fifty years on the road."""
    x = _z(3.2)
    for i in range(9):
        _add(x, .33 * i, _creak(.16, 300 + 30 * (i % 2), 340, 18, 24), .26)
        _add(x, .33 * i + .16, _hit(.03, 400, 1300, 70), .36)
    return x


def oldmailbox():
    """A letter box as old as its owner: hinge, hollow knock, a moth."""
    x = _z(3.4)
    _add(x, 0, _creak(.7, 260, 180, 12, 22), .5)
    for t in (1.0, 1.18, 1.36):
        _add(x, t, _boom(150, .25, 14), .5)
        _add(x, t, _ping(300, .3, 12), .2)
    u = _t(1.5)
    _add(x, 1.7, _noise(len(u), 300, 1200) * (sin(2 * pi * 24 * u) > 0) * np.interp(u, (0, .2, 1.1, 1.5), (0, .6, .4, 0)), .35)
    return x


NEW = {f.__name__: f for f in (stillwater, rodbend, beadchain, heavehree, lakeplop, drainturn, oarstrokes, leadline, minecity, floorhop, onedropfall, lakebreath, deckhum, drillstuck, deepcrack, ironlean,
                               towergulp, lastblip, cupsdrop, ringsnap, spiralin, taperun, boxsearch, farknocks, drumdance, longcall, switchthrice, slowcage, smallcar, mudchase, lampcount, hugheap,
                               sugarplop, sugarmelt, pillarsnap, menufall, bargetrain, biggulp, bankslide, tugfight, backflow, highfall, housegrow, bathtub, wringout, earthahah, earthsneeze, geyserhold,
                               jetdies, mudsit, corkbarge, twocorks, lakehiccup, classphoto, deepcards, saltface, saltpour, movingday, linerun, shaftopen, mistbell, sunkenhome, bricktalk, lampinterro,
                               plugfits, innocent, monthsgo, tillstorm, coinroll, lineyank, postbell, spacepedal, oldmailbox)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMMC"),
            [("stillwater", .05, 0), ("sinksplash", w(0, -1) + .2, -9), ("birdsong", w(1) - .2, -12), ("rodbend", w(2) - .2, -1), ("beadchain", w(3, -2) - .3, -1), ("heavehree", w(4, 1) - .4, 0), ("lakeplop", w(5) - .25, 1),
             ("drainturn", w(6) - .1, -3), ("fishrun", w(7, -1), -9), ("drainturn", w(8) - .2, -7), ("drip", w(8, 1), -8)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLC-L"),
            [("drainturn", .05, -2), ("squeak", w(1), -8), ("metalhum", w(1, -1) - .2, -11), ("oarstrokes", w(2) - .1, 0), ("leadline", w(3, 1) - .1, -1), ("ding", w(4, 1), -10), ("ding", w(4, -1), -9), ("suck", w(5) - .1, -7),
             ("hush", w(6, 1), -9), ("goldswell", w(6, -1), -8), ("eyesuck", w(7) - .1, -9), ("squeak", w(7, -1), -8), ("rayrain", w(8), -10), ("minecity", w(8, -2) - .2, 0)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-LL"),
            [("minecity", .05, -2), ("junglelorry", g(0, .3), -9), ("crystals", w(1) - .1, -8), ("pickaxe", w(1, -1), -8), ("flop", w(2, -1) - .1, -7), ("floorhop", w(3) - .1, 0), ("groan", w(4) - .1, -9), ("drip", w(4, -1), -9),
             ("goldswell", w(5) - .1, -8), ("onedropfall", w(6, 1) - .2, 0), ("lakebreath", w(7) - .1, 0), ("chalksum", w(8) - .1, -8), ("twang", w(8, -1) - .3, -8), ("flop", w(8, -1), -7)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LLMLC-LC-LM"),
            [("rewind", .05, -6), ("clock", g(0, .5), -9), ("deckhum", w(1) - .1, -3), ("deckhum", w(2) - .1, -5), ("ding", w(2, -1) - .1, -9), ("dishturn", w(3) - .1, -7), ("tinybell", w(3, -1), -9), ("drillstuck", w(4) + .1, 1),
             ("boing", w(5), -8), ("groan", w(5, 1), -7), ("heavehree", w(6) - .8, -5), ("deepcrack", w(6, -3), 1), ("ironlean", w(7) - .1, 0), ("dishslide", w(7, -2), -6), ("tinyfeet", w(8, 1), -7), ("oarstrokes", w(8, -3), -3)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-MLLMC-"),
            [("towergulp", .05, 1), ("ironlean", g(0, .4), -7), ("lastblip", w(1, 2), 1), ("wetumbrella", w(2, -3), -10), ("gurgle", w(2, -1) - .1, -7), ("cupsdrop", w(3, -2) - .4, 1), ("hush", w(4), -10), ("ringsnap", w(4, -1) - .5, 0),
             ("spiralin", w(5) + .1, 1), ("taperun", w(6) - .05, 0), ("drainturn", w(7) - .1, -5), ("refwhistle", w(7, -1), -13), ("boxsearch", w(8) - .05, 0), ("beadchain", w(8, -2), -8)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "C-LLMLMC-MC"),
            [("farknocks", g(0, .3), 1), ("spark", w(1) - .15, -9), ("drums", w(1, -1), -8), ("drumdance", w(2) - .1, 1), ("mudchase", w(3) - .1, -5), ("squeak", w(3, -1), -8), ("minecity", w(4) - .1, -4), ("smalllamp", w(4, 3), -9),
             ("longcall", w(5) + .1, 0), ("switchthrice", w(6) + .1, 2), ("lampson", w(7) - .1, -8), ("munch", w(7, -1), -8), ("alarm", w(8, -3), -12), ("manyfeet", w(8, -2), -4), ("mudchase", w(8, -2), -4)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLC-LMLC-LL"),
            [("slowcage", .05, 1), ("snailyawn", g(0, .7), -6), ("slowcage", w(1) - .1, -5), ("mudchase", w(1, -2), -6), ("lampcount", w(2) - .1, -7), ("smallcar", w(3) + .1, 1), ("mudchase", w(4) - .1, 0), ("smallcar", w(5) - .1, -4),
             ("carttip", w(5, -1), -7), ("lampcount", w(6) - .05, 0), ("liftbell", w(7) - .2, -6), ("crowdroar", w(7, 1) - .1, 1), ("fanfare", w(7, -1), -10), ("hugheap", w(8, -3), 1)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMMLMC-MLC-"),
            [("suck", .05, -6), ("ding", g(0, .4), -10), ("sugarplop", w(1) + .1, 1), ("sugarmelt", w(2) - .1, 1), ("squeak", w(2, -1), -9), ("highfall", w(3) - .1, -6), ("sugarmelt", w(3, 2), -6), ("slurp", w(4) - .05, -5),
             ("biggulp", w(4, -2), -3), ("groan", w(5), -6), ("pillarsnap", w(5, -2) - .7, 2), ("lampswing", w(6) - .1, -7), ("drip", w(6, -1), -9), ("bigcrack", w(7) - .05, -3), ("bitecrack", w(8, 1), -6),
             ("breathheld", w(8, -2), -4)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LLMLMLMLC-"),
            [("deskbell", .05, -7), ("menufall", g(0, .35), 1), ("bargetrain", w(1) - .1, 1), ("biggulp", w(2) + .1, 0), ("bankslide", w(3) - .1, 1), ("badhorn", w(4) - .05, -9), ("squeak", w(4, -1), -8),
             ("harp", w(5) - .1, -9), ("slide", w(5, -1), -8), ("chew", w(6) - .1, -5), ("brushes", w(6, -1) - .1, -9), ("tugfight", w(7) + .1, 1), ("sinksplash", w(7, -1), -7), ("tiptoeoff", w(8) - .3, 0), ("paper", w(8, -1), -8)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMMC-LLMLL"),
            [("backflow", .05, 1), ("ding", w(1, 1), -10), ("rewind", w(1, -2), -11), ("waves", w(2) - .1, -6), ("squeak", w(2, -1), -8), ("highfall", w(3) - .1, 3), ("housegrow", w(4) - .1, 0), ("highfall", w(4, -1), -6),
             ("fanfare", w(5) + .1, -8), ("medalset", w(5, 2), -8), ("highfall", w(6) - .1, -7), ("tinyfeet", w(6, 1), -9), ("bathtub", w(7) - .1, 1), ("wringout", w(8) - .05, 1), ("fishrun", w(8, -1), -8)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MMC-LMC-C-LM"),
            [("earthahah", .1, 1), ("rumble", g(0, .4), -8), ("mudchase", w(1) - .1, -6), ("bubblejail", w(1, -2), -7), ("earthahah", w(2) - .2, 2), ("earthsneeze", w(2, -1) - .15, 4), ("geyserhold", w(3) - .1, 2),
             ("geyserhold", w(4) - .1, -4), ("boing", w(4, 1), -8), ("squeak", w(4, -1), -8), ("jetdies", w(5) - .1, 0), ("clock", w(5, 2), -10), ("panhat", w(6) - .1, -10), ("drywind", w(6, -1) - .3, -9), ("mudsit", w(7) + .1, 0),
             ("duck", w(7, -1), -9), ("ringsnap", w(8) - .05, -3), ("whistle", w(8, -2), -12)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-MLMLMC"),
            [("backflow", .05, -4), ("duck", g(0, .6), -9), ("stamp", w(1) - .1, -7), ("drawer", w(1, 1), -7), ("lidcreak", w(1, -1) - .1, -7), ("hush", w(2) - .1, -9), ("tinybell", w(2, -1), -10), ("bubble", w(3) - .1, -5),
             ("bubblechoir", w(3, 1), -8), ("corkbarge", w(4) - .45, 3), ("twocorks", w(4, 1) + .3, 2), ("lakehiccup", w(5) - .05, 2), ("classphoto", w(6) - .05, 0), ("shutter", w(6, -1) + .1, -7), ("bubbleborn", w(7) - .1, -6),
             ("deepcards", w(8) - .1, 1), ("groan", w(8, -1), -9)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMC-MLL"),
            [("saltface", .1, 1), ("saltpour", w(1, 1), 1), ("pageturn", w(2, 1) - .2, -5), ("fishrun", w(2, -1), -9), ("movingday", w(3) - .1, 1), ("linerun", w(4) - .1, 0), ("splash", w(4, -1), -8), ("shaftopen", w(5) + .2, 2),
             ("mistbell", w(6) - .1, 0), ("gull", w(6, -1), -12), ("sunkenhome", w(7) - .1, 1), ("bricktalk", w(8) - .05, 1)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "C-LLMMMC-LL"),
            [("lampinterro", .05, 1), ("cuffs", g(0, .4), -7), ("plugfits", w(1, 2) - .1, 1), ("duck", w(1, -1), -10), ("innocent", w(2) - .1, 1), ("monthsgo", w(3) - .1, 1), ("squeak", w(4) - .1, -8), ("tinybell", w(4, -1), -9),
             ("paper", w(5) - .1, -6), ("clap", w(5, 4), -9), ("ding", w(5, -1), -9), ("paper", w(6) - .1, -5), ("flop", w(6, -1), -7), ("tillstorm", w(7) - .1, 1), ("menufall", w(8) - .1, -2), ("coinroll", w(8, -2), 0)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-C-LMC"),
            [("highfall", .05, -7), ("goldswell", g(0, .6), -9), ("chalkmark", w(1) - .1, -6), ("beadchain", w(1, 3), -4), ("clap", w(1, -1), -8), ("paper", w(2) - .1, -7), ("tinybell", w(2, -1), -9), ("rodbend", w(3) - .05, 1),
             ("slowtime", w(4) - .3, -3), ("whoosh", w(4), -6), ("lineyank", w(5) - .05, 2), ("postbell", w(6) + .1, 1), ("spacepedal", w(6, 5), 0), ("postbell", w(6, -2), -4), ("oldmailbox", w(7) - .1, 1), ("wingbeat", w(7, -1), -11)])


SCENES = {f"n{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
