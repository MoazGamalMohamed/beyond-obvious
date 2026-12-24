"""Story sounds of film 25, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

An office of drawers that stop all at once; a scale that sings before it breaks; ten thousand candles that go out like a wave; a star that is meant to explode and says pff; a core that falls and stops like a bell of stone;
a wave that climbs, pants and sits down; the low hum in the bottom drawer; a sock pulled as long as a noodle; a planet that rings like a bell.
The rest comes from films 5 to 24."""
import numpy as np
import sfx as FX
import f24_sound                                                   # registers the sounds of films 5 to 24 as well
from f24_sound import _noise, _add, _env, _blip, _t, _iron, moves

SR = FX.SR
R = np.random.default_rng(25000)


def _wood(d=.22, k=1.):
    """One walnut drawer runs home: a short rub and a soft knock."""
    u = _t(d)
    x = _noise(len(u), 250, 1300) * np.interp(u, (0, .02, d * .55, d * .6), (0, .35, .5, 0))
    v = _t(.16)
    y = (np.sin(2 * np.pi * 150 * k * v) + .5 * np.sin(2 * np.pi * 388 * k * v)) * np.exp(-v * 34) + .4 * _noise(len(v), 200, 1600) * np.exp(-v * 80)
    z = np.zeros(int((d + .2) * SR))
    _add(z, 0, x, .7)
    _add(z, d * .6, y, 1)
    return z


def drawer():
    x = _wood(.42, .8)
    return FX._norm(x) * _env(len(x), .003, .1)


def drawerall():
    """A hundred drawers clatter, and stop on the same beat."""
    x = np.zeros(int(2.3 * SR))
    s = .02
    while s < 1.25:
        _add(x, s, _wood(R.uniform(.12, .22), R.uniform(.8, 1.7)), R.uniform(.25, .6))
        s += R.uniform(.03, .07)
    for i in range(7):
        _add(x, 1.34 + .004 * i, _wood(.10, R.uniform(.5, 1.0)), .8)
    return FX._norm(np.tanh(x)) * _env(len(x), .02, .6)


def drawerrun():
    """An index drawer that will not come to an end: rollers, faster, faster, a stop."""
    d = 2.6
    t = _t(d)
    f = np.interp(t, (0, .4, 2.0, 2.2), (9, 16, 34, 30))
    x = _noise(len(t), 300, 1500) * (.35 + .65 * (np.sin(2 * np.pi * np.cumsum(f) / SR) > .3)) * np.interp(t, (0, .1, 2.1, 2.15, d), (0, .6, .9, 0, 0))
    _add(x, 2.12, _wood(.12, .55), 1)
    return FX._norm(x) * _env(len(t), .01, .2)


def scalebreak():
    """One sun, two suns... the spring sings higher and higher, then lets go."""
    x = np.zeros(int(2.5 * SR))
    u = _t(1.15)
    f = 260 * 2 ** (np.interp(u, (0, 1.15), (0, 1.5)) + .06 * np.sin(2 * np.pi * 9 * u))
    p = 2 * np.pi * np.cumsum(f) / SR
    _add(x, 0, (np.sin(p) + .35 * np.sin(2.76 * p)) * np.interp(u, (0, .1, 1.1, 1.15), (0, .4, .8, 0)), .7)
    _add(x, 1.15, _iron(1.2, .9), 1)
    v = _t(1.2)
    g = 420 * (1 + .35 * np.exp(-v * 3) * np.sin(2 * np.pi * 13 * v))
    _add(x, 1.18, np.sin(2 * np.pi * np.cumsum(g) / SR) * np.exp(-v * 3.6), .6)
    for s in (1.42, 1.60, 1.72, 1.80):
        _add(x, s, _iron(.3, R.uniform(1.6, 2.4)), .35)
    return FX._norm(np.tanh(x)) * _env(len(x), .004, .4)


def photofall():
    """Thousands of photographs come down like leaves."""
    d = 2.6
    x = np.zeros(int(d * SR))
    for i in range(80):
        u = _t(R.uniform(.05, .13))
        _add(x, R.uniform(0, d - .5) ** 1.0, _noise(len(u), 700, 2700) * np.sin(np.pi * u / u[-1]) ** 2, R.uniform(.2, .8))
    return FX._norm(FX._lp(x, 3000)) * _env(len(x), .08, .7)


def candlesout():
    """Ten thousand candles go out in one long breath; one stays."""
    d = 3.0
    t = _t(d)
    x = _noise(len(t), 220, 1500) * np.interp(t, (0, .7, 1.7, 2.3, d), (0, .5, 1, .15, 0))
    for i in range(60):
        _add(x, .5 + 1.4 * i / 60 + R.uniform(-.05, .05), _blip(R.uniform(260, 420), R.uniform(120, 180), .05), .22)
    v = _t(.6)
    _add(x, 2.3, np.sin(2 * np.pi * 1046.5 * v) * np.exp(-v * 6), .22)
    return FX._norm(x) * _env(len(t), .05, .3)


def pfff():
    """All that is left of the greatest explosion in the world."""
    x = np.zeros(int(1.5 * SR))
    u = _t(.55)
    _add(x, .0, _noise(len(u), 600, 2600) * np.exp(-u * 6) * np.minimum(1, u / .02) * (.7 + .3 * np.sin(2 * np.pi * 21 * u)), .9)
    _add(x, .62, _blip(520, 210, .22), .45)
    return FX._norm(FX._lp(x, 2800)) * _env(len(x), .004, .3)


def cough():
    """One cough at the back of a silent hall."""
    x = np.zeros(int(1.6 * SR))
    for s, g in ((.03, 1), (.33, .7)):
        u = _t(.22)
        y = (_noise(len(u), 350, 1500) + .7 * np.sin(2 * np.pi * np.cumsum(np.interp(u, (0, .22), (210, 130))) / SR)) * np.exp(-u * 16) * np.minimum(1, u / .008)
        for i in range(4):
            _add(x, s + .06 * i, FX._lp(y, 1500 - 250 * i), g * .45 ** i)
    return FX._norm(x) * _env(len(x), .003, .5)


def furnace():
    """The heart of a star breathes: a deep roar that swells and sinks."""
    d = 3.6
    t = _t(d)
    b = .55 + .45 * np.sin(2 * np.pi * .55 * t - 1.2)
    x = _noise(len(t), 45, 420) * b + .35 * _noise(len(t), 400, 1300) * b ** 2 + .3 * np.sin(2 * np.pi * 55 * t + 2 * np.sin(2 * np.pi * .4 * t)) * b
    return FX._norm(np.tanh(1.2 * x)) * _env(len(t), .4, .9)


def pushgroan():
    """Two giants push a door from both sides."""
    d = 2.4
    t = _t(d)
    f = 74 * (1 + .10 * np.sin(2 * np.pi * 1.3 * t) + .04 * np.sin(2 * np.pi * 6 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * p) / k ** .8 for k in (1, 2, 3, 4, 5)) * .4 * np.interp(t, (0, .3, 1.8, d), (0, 1, .9, 0))
    x += .8 * _noise(len(t), 160, 700) * np.maximum(0, np.sin(2 * np.pi * 3.1 * t)) ** 3
    return FX._norm(FX._lp(np.tanh(x), 1800)) * _env(len(t), .05, .4)


def firedies():
    """The fire coughs, once, twice, and stops."""
    x = np.zeros(int(2.4 * SR))
    for s, d, g in ((.0, .55, 1), (.70, .40, .7), (1.25, .22, .4)):
        u = _t(d)
        _add(x, s, _noise(len(u), 80, 1100) * np.sin(np.pi * u / d) ** .7 * (.6 + .4 * np.sin(2 * np.pi * 17 * u)), g)
    v = _t(.8)
    _add(x, 1.52, _noise(len(v), 700, 2400) * np.exp(-v * 5), .16)
    return FX._norm(x) * _env(len(x), .01, .4)


def corefall():
    """Everything falls, and the floor that stops it is a bell of stone."""
    x = np.zeros(int(3.4 * SR))
    u = _t(1.0)
    f = 520 * 2 ** (-3.2 * (u / 1.0) ** 1.4)
    _add(x, 0, (np.sin(2 * np.pi * np.cumsum(f) / SR) * .6 + .6 * _noise(len(u), 90, 900)) * np.interp(u, (0, .1, 1.0), (0, .4, 1)), .7)
    v = _t(2.3)
    y = sum(a * np.sin(2 * np.pi * h * v + q) * np.exp(-v * k) for h, a, k, q in ((52, 1.2, 1.6, 0), (131, .7, 1.9, 1), (209, .45, 2.4, 2), (334, .25, 3.2, 0), (517, .12, 4.5, 1)))
    _add(x, 1.0, y + .8 * _noise(len(v), 60, 1200) * np.exp(-v * 22), 1)
    return FX._norm(np.tanh(1.2 * x)) * _env(len(x), .02, .7)


def waverise():
    """The wave from below: it roars, it climbs."""
    d = 2.6
    t = _t(d)
    k = t / d
    x = _noise(len(t), 60, 500) * (.3 + .7 * k) + _noise(len(t), 400, 1900) * k ** 2 * .8 + .5 * np.sin(2 * np.pi * np.cumsum(48 + 70 * k ** 1.5) / SR) * (.4 + .6 * k)
    return FX._norm(np.tanh(1.3 * x)) * _env(len(t), .2, .35)


def wavetired():
    """It slows, it pants, it sits down: flump."""
    x = np.zeros(int(3.0 * SR))
    u = _t(1.0)
    _add(x, 0, _noise(len(u), 80, 1200) * np.exp(-u * 2.8), .8)
    for i, s in enumerate((.75, 1.20, 1.68)):
        v = _t(.36)
        _add(x, s, _noise(len(v), 300 - 30 * i, 1300 - 150 * i) * np.sin(np.pi * v / .36) ** 1.4, .55)
    if "flump" in FX.FX:
        _add(x, 2.15, FX.FX["flump"]()[:int(.8 * SR)], .8)
    return FX._norm(x) * _env(len(x), .02, .3)


def holehum():
    """The thing in the bottom drawer: two very low notes that lean on each other."""
    d = 3.8
    t = _t(d)
    x = np.sin(2 * np.pi * 58.3 * t) + .8 * np.sin(2 * np.pi * 61.1 * t) + .45 * np.sin(2 * np.pi * 116.6 * t + 1.6 * np.sin(2 * np.pi * .7 * t)) + .18 * np.sin(2 * np.pi * 233.1 * t + 2 * np.sin(2 * np.pi * .5 * t))
    x += .25 * _noise(len(t), 70, 300) * (.5 + .5 * np.sin(2 * np.pi * 2.8 * t))
    return FX._norm(np.tanh(.9 * x)) * _env(len(t), .5, 1.)


def sockpull():
    """A sock is pulled long, longer... gone: tiiiiu, plop."""
    x = np.zeros(int(1.9 * SR))
    u = _t(1.05)
    f = 180 * 2 ** (2.1 * (u / 1.05) ** 1.6) * (1 + .03 * np.sin(2 * np.pi * 15 * u))
    p = 2 * np.pi * np.cumsum(f) / SR
    _add(x, 0, (np.sin(p) + .3 * np.sin(2 * p)) * np.interp(u, (0, .06, .95, 1.05), (0, .6, .9, 0)), .8)
    _add(x, 1.07, _blip(700, 160, .10), 1)
    _add(x, 1.15, _blip(300, 90, .20), .5)
    return FX._norm(x) * _env(len(x), .004, .4)


def plugpop():
    """The plug comes out of a bath tub as large as a sky."""
    x = np.zeros(int(3.2 * SR))
    _add(x, 0, _blip(240, 620, .09), 1)
    u = _t(3.0)
    f = np.interp(u, (0, .5, 3.0), (3.0, 4.5, 9.0))
    y = _noise(len(u), 200, 1300) * (.45 + .55 * np.sin(2 * np.pi * np.cumsum(f) / SR) ** 2) * np.interp(u, (0, .3, 2.4, 3.0), (0, .6, .8, 0))
    for i in range(26):
        _add(y, R.uniform(.2, 2.6), _blip(R.uniform(180, 340), R.uniform(360, 640), .05), .35)
    _add(x, .10, y, .9)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .5)


def duck():
    """A rubber duck: squeeze, let go."""
    x = np.zeros(int(.8 * SR))
    for s, a, b, d in ((.0, 520, 760, .20), (.26, 640, 430, .24)):
        u = _t(d)
        p = 2 * np.pi * np.cumsum(np.interp(u, (0, d), (a, b))) / SR
        _add(x, s, np.tanh(1.6 * (np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p))) * np.sin(np.pi * u / d) ** .5, .8)
    return FX._norm(FX._lp(x, 2400)) * _env(len(x), .003, .1)


def curtainring():
    """Rings run along a brass rail and the cloth follows."""
    x = np.zeros(int(1.5 * SR))
    for i in range(12):
        _add(x, .03 + .06 * i + .002 * i * i, _iron(.22, 2.6 + .05 * (i % 3)), .30)
    u = _t(1.1)
    _add(x, 0, _noise(len(u), 300, 1500) * np.sin(np.pi * u / 1.1), .55)
    return FX._norm(FX._lp(x, 2800)) * _env(len(x), .01, .3)


def ember():
    """One ember breathes behind a curtain."""
    d = 3.0
    t = _t(d)
    b = np.maximum(0, np.sin(2 * np.pi * .5 * t)) ** 2
    x = _noise(len(t), 120, 800) * b * .7 + .35 * np.sin(2 * np.pi * 196 * t) * b
    for i in range(14):
        _add(x, R.uniform(.1, 2.7), _noise(int(.012 * SR), 600, 2400) * np.linspace(1, 0, int(.012 * SR)), .5)
    return FX._norm(x) * _env(len(t), .2, .7)


def waltz():
    """Two old stars dance: one two three, one two three, one two, crash is on the next page."""
    d = 3.6
    x = np.zeros(int(d * SR))
    B = .30
    for i in range(12):
        u = _t(.5)
        if i % 3 == 0:
            f = (130.8, 98.0)[(i // 3) % 2]
            _add(x, B * i, np.sin(2 * np.pi * f * u) * np.exp(-u * 6), .9)
        else:
            for f in ((329.6, 392.0), (293.7, 349.2))[(i // 3) % 2]:
                _add(x, B * i, np.sin(2 * np.pi * f * u) * np.exp(-u * 11), .35)
    for i, (n, f) in enumerate(((0, 659.3), (2, 784.0), (3, 880.0), (5, 784.0), (6, 698.5), (8, 587.3), (9, 659.3))):
        u = _t(.7)
        _add(x, B * n, (np.sin(2 * np.pi * f * u) + .25 * np.sin(4 * np.pi * f * u)) * np.exp(-u * 4.5) * np.minimum(1, u / .01), .45)
    return FX._norm(x) * _env(len(x), .005, .5)


def gavel():
    """Silence in the office!"""
    x = np.zeros(int(1.0 * SR))
    for s in (.0, .26, .52):
        v = _t(.3)
        _add(x, s, (np.sin(2 * np.pi * 230 * v) + .6 * np.sin(2 * np.pi * 540 * v) + .25 * np.sin(2 * np.pi * 905 * v)) * np.exp(-v * 28) + .5 * _noise(len(v), 300, 1800) * np.exp(-v * 90), 1)
    return FX._norm(np.tanh(x)) * _env(len(x), .001, .2)


def rustopen():
    """The oldest cabinet of the office does not want to."""
    d = 1.9
    t = _t(d)
    f = np.interp(t, (0, .6, 1.2, d), (210, 330, 260, 410)) * (1 + .02 * np.sin(2 * np.pi * 31 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    g = np.interp(t, (0, .1, .55, .65, .8, 1.6, d), (0, .7, .6, .1, .8, .6, 0)) * (.6 + .4 * (np.sin(2 * np.pi * 27 * t) > 0))
    x = np.tanh(1.5 * (np.sin(p) + .4 * np.sin(2.02 * p))) * g * .7 + .3 * _noise(len(t), 400, 1700) * g
    return FX._norm(FX._lp(x, 2300)) * _env(len(t), .01, .2)


def earthbell():
    """The Earth as a bell: one blow, and it swings between two shores for a very long time."""
    d = 4.2
    t = _t(d)
    x = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t * q) for f, a, q, p in ((65.4, 1.0, .45, 0), (130.8, .75, .55, 1), (155.6, .50, .7, 2), (196.0, .40, .8, 0), (261.6, .32, 1.0, 1), (392.4, .15, 1.5, 2), (525, .08, 2.2, 0)))
    x *= 1 + .35 * np.sin(2 * np.pi * 1.1 * t)
    x += .3 * _noise(len(t), 80, 900) * np.exp(-t * 26)
    return FX._norm(x) * _env(len(t), .003, 1.2)


def tilesoff():
    """The floor leaves, one tile after the other, tock, tock-tock, and flies."""
    d = 3.0
    x = np.zeros(int(d * SR))
    s = .02
    while s < d - .4:
        _add(x, s, _wood(.10, R.uniform(1.0, 2.0)), R.uniform(.3, .7))
        s += R.uniform(.05, .13)
    t = _t(d)
    x += .5 * _noise(len(t), 90, 800) * np.interp(t, (0, d * .8, d), (.2, 1, .3))
    return FX._norm(np.tanh(x)) * _env(len(x), .05, .5)


def hiccup():
    """The thing that never gives anything back... hic! gives back a sock."""
    x = np.zeros(int(1.5 * SR))
    _add(x, 0, _blip(150, 520, .11), 1)
    u = _t(.65)
    f = 900 * 2 ** (-1.7 * (u / .65) ** .8) * (1 + .03 * np.sin(2 * np.pi * 17 * u))
    _add(x, .16, np.sin(2 * np.pi * np.cumsum(f) / SR) * np.interp(u, (0, .03, .6, .65), (0, .7, .4, 0)), .7)
    _add(x, .84, _noise(int(.12 * SR), 200, 1300) * np.exp(-_t(.12)[:int(.12 * SR)] * 40), .9)
    return FX._norm(x) * _env(len(x), .002, .3)


NEW = dict(drawer=drawer, drawerall=drawerall, drawerrun=drawerrun, scalebreak=scalebreak, photofall=photofall, candlesout=candlesout, pfff=pfff, cough=cough, furnace=furnace, pushgroan=pushgroan, firedies=firedies, corefall=corefall, waverise=waverise,
           wavetired=wavetired, holehum=holehum, sockpull=sockpull, plugpop=plugpop, duck=duck, curtainring=curtainring, ember=ember, waltz=waltz, gavel=gavel, rustopen=rustopen, earthbell=earthbell, tilesoff=tilesoff, hiccup=hiccup)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-LMLC"),
            [("drawer", .1, -7), ("drawer", .75, -10), ("deskbell", max(1.3, w(0) - .75), 0), ("paper", w(0), -8), ("pop", w(1) - .2, -5), ("jingle", w(1, 4), -6), ("rustle", w(1, -2), -6), ("squeak", w(1, -1), -7), ("boing", w(2, -1), -9), ("camel", w(3) - .1, -5), ("harp", w(4, -1), -7), ("drawerall", e(4) + .1, 0), ("squeak", w(5), -7), ("boing", w(5, -1), -8), ("shutter", w(6, 2), -8), ("onedrop", w(6, -1), -5), ("rustle", w(7, 2), -5), ("tick", w(8), -8), ("starout", w(8, -1) - .5, -11)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-LMLMLMC"),
            [("stamp", .05, -2), ("unroll", .4, -3), ("unroll", 1.2, -8), ("quill", w(0), -6), ("harp", w(1), -9), ("drawer", w(2), -5), ("tinybell", w(2, 2), -8), ("boing", w(2, -1), -7), ("tick", w(3), -8), ("pop", w(4), -6), ("coins", w(4, 2), -10), ("scalebreak", e(4) + .1, 0), ("quill", w(5), -5), ("flump", w(5, -1), -5), ("wind", w(6), -8), ("shrink", w(6, -2), -9), ("slurp", w(7), -8), ("tape", w(8, 2), -8), ("tick", w(9), -8), ("squeak", w(9, -1), -6), ("sting", w(10), -10), ("drawer", w(11, 2), -6), ("jingle", w(11, -2), -6)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "MLMC-LMLC"),
            [("drawerrun", .0, 0), ("quill", w(0), -8), ("domeopen", w(1), -7), ("crystals", w(1, -1) - .3, -8), ("crickets", w(1, -1), -14), ("boing", w(2), -7), ("ding", w(2, -1), -5), ("skip", w(2, -1) + .3, -9), ("whoosh", w(3, 1), -7), ("deephum", w(3, -3), -9), ("brakes", e(3) + .1, -4), ("ding", e(3) + .9, -6), ("rustle", w(4), -8), ("munch", w(4, -1), -6), ("tick", w(5, -2), -8), ("clock", w(5, -1), -8), ("lonely", w(6), -9), ("sleepbreath", w(6, 4), -12), ("ding", w(6, -1), -7), ("slide", w(7), -8), ("stamp", w(7, -1), -5)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "MLMC-LMLMLL"),
            [("camera", .0, 0), ("photofall", .2, -1), ("deskbell", w(0), -7), ("propel", w(1, 1), -9), ("camera", w(1, 4), -6), ("camera", w(1, 6), -7), ("camera", w(1, -1), -6), ("boing", w(2, -1), -7), ("tick", w(3), -9), ("lampson", w(3, -1) - .3, -7), ("sizzle", e(3) + .1, -8), ("neigh" if False else "coo", e(3) + .8, -7), ("sizzle", w(4), -7), ("clock", w(4, 2), -8), ("spit", w(5, -1), -8), ("drawer", w(6, 2), -5), ("snore", w(6, -1), -9), ("onedrop", w(7, 2), -6), ("lonely", w(7, 3), -11), ("drawer", w(8, 1), -3), ("paper", w(8, -1) - .3, -5), ("sting", w(9, -1), -8)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-C-MLM"),
            [("record", .05, -10), ("paper", .1, -3), ("paper", .5, -5), ("paper", .9, -6), ("furnace", w(0, 3), -9), ("sizzle", w(0, -1), -8), ("boing", w(1), -8), ("creep", w(2), -10), ("shrink", w(2, -2), -9), ("shrink", w(2, -1), -11), ("squeak", w(3, 2), -7), ("sniff", w(4), -9), ("tinybell", w(4, -1), -6), ("spark", e(4) + .4, -8), ("crystals", w(5), -9), ("candlesout", w(5, -4) - .9, -3), ("tinybell", w(5, -1), -7), ("sting", w(6), -9), ("munch", w(6, -1), -5), ("drums", w(7, 2), -13), ("doorknock", w(7, -4), -9), ("cheer", w(7, -1) - .4, -10), ("lonely", w(8), -8), ("onedrop", w(8, -1), -5)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "LMLC-C-ML"),
            [("tuning", .0, -3), ("bigong", 1.1, -6), ("sting", w(0), -8), ("rustle", w(0, 3), -8), ("boom", w(0, -1), -7), ("rumble", w(1), -9), ("bigbang", w(1, 2), -10), ("harp", w(1, -2), -9), ("pop", w(2, 2), -5), ("hardhit" if False else "clang", w(2, -2), -8), ("rustle", w(2, -1), -5), ("drums", e(2) + .1, -5), ("riser", e(2) + .3, -6), ("drums", w(3), -9), ("silkbang", w(3, 2), -8), ("cough", e(3) + .3, -2), ("pfff", e(3) + .95, 0), ("boing", w(4), -6), ("coins", w(4, -1), -6), ("pebbles", w(5, 2), -10), ("squeak", w(5, -1), -9), ("cricket", w(6), -6), ("tinybell", w(6, -1), -7)])


def s07(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMC-C-C"),
            [("lidcreak", .1, -4), ("furnace", .5, -3), ("doorknock", w(1, -1) - .2, -4), ("furnace", w(2) - .3, -9), ("sizzle", w(2, 2), -5), ("drip", w(2, -1), -5), ("pushgroan", w(3), -7), ("flump", w(3, -2), -6), ("fireball", w(4), -9), ("pushgroan", w(4, -1), -6), ("yearsrun", w(5), -9), ("hush", w(5, -1), -7), ("tick", w(6), -7), ("firedies", e(6) + .05, 1), ("lowkey", w(7), -8), ("squeak", w(8), -7), ("groan", w(8, -1), -8), ("creep", w(8, 1), -8)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "C-MC-LMC-MLMLMC"),
            [("corefall", .15, 1), ("whoosh", w(0), -8), ("suck", w(0, 4), -6), ("poploud", w(0, -1), -6), ("clock", w(1), -8), ("tick", w(2, -1), -1), ("waverise", e(2) + .05, 0), ("rumble", w(3), -8), ("boing", w(3, 1), -8), ("waverise", w(3, -2), -8), ("harp", w(4), -9), ("splash", w(4, -1), -5), ("wavetired", e(4) + .0, 0), ("squeak", w(5), -7), ("groan", w(6), -8), ("pebbles", w(6, 3), -6), ("thud", w(6, -1), -5), ("lonely", w(7), -9), ("onedrop", w(7, -1), -3), ("pfff", w(8, -1), -4), ("creep", w(9), -9), ("suck", w(10), -6), ("deephum", w(10, -1), -5), ("sting", w(11, -1), -7)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "C-LC-MC-LMLML"),
            [("drawer", .2, 1), ("holehum", .6, -1), ("holehum", w(0), -8), ("chains", w(0, 4), -11), ("boing", w(1), -7), ("pop", w(1, -1), -5), ("deephum", w(2), -9), ("tape", w(2, 3), -8), ("sockpull", e(2) + .15, 2), ("scream", w(3), -9), ("squeak", w(3, -1), -7), ("holehum", w(4), -6), ("suck", w(4, -1), -6), ("fanfare", w(5), -9), ("drawer", w(5, -2), -5), ("creep", w(6), -9), ("lidslam", w(6, -2), -6), ("sockpull", w(7) - .2, -8), ("groan", w(7, -2), -7), ("slide", w(8), -6), ("sting", w(9), -9), ("stamp", w(9, -1), -4)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMLMLMLM"),
            [("plugpop", .3, 2), ("burp", w(0), -6), ("chew", w(0, -1) - .4, -6), ("hush", w(1), -8), ("bubble", w(2), -5), ("plugpop", w(2, -2), -7), ("twist", w(3), -5), ("gurgle", w(3, 2), -5), ("scream", w(3, -2), -12), ("fizz", w(4), -7), ("whirl" if "whirl" in FX.FX else "swing", w(4, -3), -8), ("tick", w(5), -8), ("yearsrun", w(6), -9), ("coins", w(6, 3), -8), ("onedrop", w(6, -1), -2), ("duck", e(6) + .4, 0), ("gurgle", e(6) + .1, -7), ("duck", e(6) + 1.15, -4), ("squeak", w(7), -8), ("wind", w(8), -7), ("frostcreep", w(8, 2), -9), ("sandrun", w(8, -1), -8), ("spoon", w(9), -6), ("burp", w(9, -1), -7), ("furnace", w(10), -11), ("heart", w(10, -1), -9)])


def s11(T):
    w, e = T.w, T.we
    return (moves(T, "LC-MLMC-LC"),
            [("fanfare", .1, -8), ("whoosh", .9, -7), ("fanfare", w(0), -10), ("stamp", w(0, -1) - .1, -8), ("sting", w(1) - .1, -4), ("creep", w(1, 3), -9), ("curtainring", w(1, -2), -7), ("squeak", w(2), -7), ("tiptoe" if "tiptoe" in FX.FX else "tinyfeet", w(3), -6), ("lampson", w(3, -2), -6), ("clothfall", w(3, -1), -6), ("boing", w(4), -7), ("tick", w(4, 2), -7), ("domeopen", w(5), -6), ("crystals", w(5, 2), -8), ("curtainring", w(5, 3) - .1, 0), ("ember", w(5, -2), -2), ("cheer", w(6), -10), ("tinybell", w(6, 1), -6), ("ember", w(7), -5), ("lonely", w(7, -2), -9)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "C-LMLMLC-MC"),
            [("waltz", .0, 0), ("waltz", w(0) + .4, -9), ("pansfall", w(0, -3), -5), ("poploud", w(0, -1), -7), ("bells", w(1), -9), ("slide", w(1, 3), -7), ("doorknock", w(1, -1), -7), ("swarm", w(2) - .3, -9), ("gavel", w(2) + .1, 1), ("factory" if False else "swarm", w(2, 3), -13), ("gavel", w(2, -1), -5), ("bells", w(3), -11), ("crystals", w(3, -2), -7), ("holehum", w(4), -5), ("shrink", w(5), -6), ("shrink", w(5, -1), -9), ("stamp", w(6, 2), -5), ("clock", w(6, -1), -7), ("clock", e(6) + .1, -3), ("webstring", e(6) + .7, -4), ("webstring", e(6) + 1.2, -7), ("groan", w(7), -9), ("yawn", w(7, -1), -9), ("tick", w(8), -5), ("ding", w(8, -1), -4)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "MLMC-C-LMLL"),
            [("rustopen", .2, 1), ("sneeze", 1.5, -7), ("paper", w(0), -5), ("sting", w(0, -1), -8), ("flump", w(1, 1), -7), ("riser", w(1, -3) - .4, -10), ("starout", w(1, -1) - .8, -5), ("squeak", w(2), -7), ("propel", w(3), -9), ("domeopen", w(3, 2), -7), ("deephum", w(3, -1), -5), ("drawer", e(3) + .15, 0), ("drawer", e(3) + .55, -2), ("drawerall", e(3) + .7, 0), ("lonely", w(4), -8), ("sleepbreath", w(4, -1), -8), ("tinyfeet", w(5, 1), -7), ("wind", w(5, 4), -8), ("hush", w(5, -1), -7), ("chew", w(6), -6), ("cricket", w(6, -1), -7), ("domeopen", w(7), -7), ("tick", w(7, 3), -8), ("deskbell", w(8), -5), ("chalk" if "chalk" in FX.FX else "quill", w(8, 1), -6)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "C-MLMC-LC-MLC"),
            [("heart", .1, -2), ("oldalarm", .9, -10), ("squeak", w(0), -7), ("sting", w(0, -1), -9), ("harp", w(1), -8), ("paper", w(1, 2), -5), ("yearsrun", w(1, -2), -10), ("hopping" if "hopping" in FX.FX else "hops", w(2), -7), ("cheer", w(2, -2), -9), ("growup", w(3) - .1, -6), ("furnace", w(3, 1), -10), ("snore", w(3, -3), -7), ("lowkey", w(4), -8), ("lampson", w(4, 2), -9), ("pop", w(4, 4), -6), ("sunplug", w(4, -3) - .4, -6), ("boing", w(5), -7), ("screws", w(5, -1), -7), ("bigbang", w(6) - .1, -9), ("seedroll", w(6, 3), -5), ("ironrain", w(6, -2) - .3, -4), ("clang", e(6) + .25, -3), ("tinybell", e(6) + .75, 0), ("tinybell", w(7), -6), ("heart", w(8), -4), ("gurgle", w(8, 1), -11), ("harp", w(9), -7), ("drawer", w(9, -1), -4), ("deskbell", e(9) + .3, -4)])


def s15(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "LMC-LMLLC-C-C-L"),
            [("breaker", .3, -6), ("breaker", .75, -7), ("breaker", 1.2, -8), ("rainfall", .0, -10), ("rainfall", w(0), -15), ("lampson", w(0, -1), -10), ("tick", w(1), -7), ("tick", w(1, 2), -7), ("stamp", g(1, .52) + .14 * (w(2) - .3 - g(1, .52)), 3), ("sandrun", w(2), -9), ("harp", w(2, -2), -8), ("drawer", w(3), -5), ("matchrun", w(3, 4), -7), ("tinybell", w(3, -1), -6), ("squeak", w(4), -9), ("harp", w(4, -1), -9), ("holehum", w(5, 2), -8), ("tinybell", w(5, -2), -7), ("photofall", w(6) - .2, -6), ("pop", w(6, 1), -6),
             ("earthbell", g(6, .37), 0), ("earthbell", g(6, .66), -6), ("onedrop", g(6, .78), -5), ("clock", g(6, .80), -9), ("clang", w(7) - .15, -6), ("boing", w(7, -2), -8), ("deskbell", e(7) + .4, 1), ("drawer", e(7) + 1.0, -4), ("holehum", w(8) - .5, -5), ("tilesoff", w(8), -6), ("tilesoff", w(9) - .3, 0), ("tinyfeet", w(9), -5), ("tinyfeet", w(9, -1), -6), ("hiccup", w(10) - .1, 0), ("fanfare", w(10, -1), -8), ("tinybell", T.dur - .8, -5)])


SCENES = {f"z{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
