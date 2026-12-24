"""Story sounds of film 35, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A field that snores, branches that burn, a hole that never answers, plates that walk, bells that ring alone, a whistle like water on hot coals, a horse, marbles of fire that land in the maize, a tape measure
that gives up, a shaken bottle, an old propeller plane, a lava that walks on broken glass, a far bell over a sea of stone, a crackle in a cloud, a dog that sleeps through everything, a last breath,
hundreds of small volcanoes. The rest comes from films 5 to 34."""
import numpy as np
import sfx as FX
import f34_sound                                                   # registers the sounds of films 5 to 34 as well
from f32_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, moves, _creak, _gust, _boom

SR = FX.SR
R = np.random.default_rng(35000)
sin, pi = np.sin, np.pi


def _roll(d, n, lo=140, hi=900, fade=1.):
    """Stones that roll: n dull knocks, closer at the start, quieter at the end."""
    x = _z(d)
    for i in range(n):
        s = (i / n) ** 1.3 * (d - .15)
        _add(x, s + R.uniform(0, .04), _hit(.07, lo, hi, 48), (1 - fade * .8 * i / n) * R.uniform(.5, 1.))
    return x


def fieldsnore():
    """The field snores: a slow deep breath in, a rattle, a long breath out."""
    d = 3.0
    u = _t(d)
    a = np.interp(u, (0, .9, 1.25, 1.35), (0, 1, .7, 0))
    b = np.interp(u, (1.45, 1.9, d), (0, .8, 0))
    x = _noise(len(u), 60, 320) * (a + b) * (.55 + .45 * np.sign(np.sin(2 * pi * 21 * u)) * (a > 0)) * 1.3
    x = x + sin(2 * pi * 58 * u + 2.5 * sin(2 * pi * .6 * u)) * (a + .6 * b) * .8
    return FX._norm(np.tanh(1.3 * x))


def twigfire():
    """A small heap of branches burns: soft crackle over a low breath."""
    d = 3.0
    x = _noise(int(SR * d), 120, 620) * _env(int(SR * d), .3, .8) * .28
    for s in R.uniform(.05, 2.8, 34):
        _add(x, s, _hit(R.uniform(.01, .04), 500, 2300, 150), R.uniform(.12, .6))
    return FX._norm(x)


def earthseam():
    """The line runs through the earth: a quick row of small cracks, away from us."""
    x = _z(1.7)
    for i in range(20):
        _add(x, .03 + .058 * i, _hit(.05, 170, 1200, 50), .9 - .035 * i)
    _add(x, .1, _boom(47, 1.2, 2.4), .5)
    return FX._norm(x)


def carttip():
    """A cart tips: wood, a slide, things that fall... and no thud."""
    x = _z(3.2)
    _add(x, .0, _creak(.5, 170, 250), .5)
    _add(x, .45, _wood(.22), .8)
    for i in range(12):
        _add(x, .5 + .055 * i, _hit(.08, 160, 1000, 40), .7 - .05 * i)
    _add(x, 1.1, _blip(520, 130, 1.7), .28)
    return FX._norm(x)


def farstones():
    """Far below, under everything: stones roll, with the echo of a big room."""
    a = _roll(2.2, 16, 80, 380, .6)
    x = _z(3.4)
    for i, g in enumerate((1, .45, .22, .1)):
        _add(x, .26 * i, a, g)
    return FX._norm(x) * _env(len(x), .05, .8)


def spoonshake():
    """A spoon trembles in a plate of soup."""
    x = _z(1.9)
    s = .03
    while s < 1.7:
        _add(x, s, _ping(R.uniform(980, 1120), .10, 30, (1, .45, .2)), .3 + .5 * sin(pi * s / 1.75))
        s += R.uniform(.045, .075)
    return FX._norm(x)


def platewalk():
    """Plates walk over the table, one falls into a hand."""
    x = _z(2.2)
    for i in range(18):
        _add(x, .03 + .098 * i, _ping(640 + 70 * (i % 3), .12, 22, (1, .5, .25)), .5 if i % 3 else .8)
        _add(x, .03 + .098 * i, _hit(.03, 300, 1500, 70), .25)
    return FX._norm(x)


def lonebell():
    """A bell rings and nobody holds the rope: uneven, in a hurry, then slower."""
    x = _z(4.2)
    for s, g in ((.03, .7), (.42, 1.), (.75, .8), (1.22, .9), (1.8, .6), (2.5, .4)):
        _add(x, s, _ping(466, 1.6, 2.6, (1, .55, .35, .15)), g * .6)
        _add(x, s, _hit(.03, 400, 1700, 80), g * .25)
    return FX._norm(x) * _env(len(x), .004, .7)


def coalwhistle():
    """Water on hot coals, but it does not stop: a hiss with a thin tone in it that climbs."""
    d = 3.2
    u = _t(d)
    e = np.interp(u, (0, .5, 2.4, d), (0, .8, 1, 0))
    f = 640 + 190 * u / d + 9 * np.sin(2 * pi * 7 * u)
    x = _noise(len(u), 900, 2700) * e * .55 + .30 * sin(2 * pi * np.cumsum(f) / SR) * e
    return FX._norm(x + .3 * _noise(len(u), 90, 400) * e)


def cakerise():
    """The earth swells like a cake: a soft stretch, small crumbs, a pop that does not come."""
    d = 2.1
    u = _t(d)
    x = sin(2 * pi * np.cumsum(np.interp(u, (0, d), (70, 150))) / SR) * np.interp(u, (0, 1.4, d), (0, 1, 0)) * .8
    for s in np.linspace(.2, 1.9, 22):
        _add(x, s, _hit(.04, 260, 1400, 70), R.uniform(.1, .4))
    return FX._norm(x)


def horserun():
    """A horse that has understood everything: a neigh is not needed, only hooves that go away."""
    x = _z(2.4)
    for i in range(7):
        for k, o in enumerate((0, .09, .19)):
            _add(x, .02 + .32 * i + o, _hit(.08, 120, 760, 42), (.95, .7, .85)[k] * (1 - .11 * i))
    return FX._norm(x)


def pinecatch():
    """Dry pines catch fire one after the other."""
    x = _z(2.4)
    for s in (.03, .62, 1.2):
        n = int(SR * .8)
        _add(x, s, _noise(n, 130, 1100) * _env(n, .06, .6), .8)
        for j in range(8):
            _add(x, s + .1 + .07 * j, _hit(.02, 600, 2400, 130), R.uniform(.15, .45))
    return FX._norm(x)


def marblefire():
    """Marbles and oranges of fire: pop, pop... and something sizzles in the maize."""
    x = _z(3.0)
    for i in range(11):
        s = .04 + .21 * i + R.uniform(0, .06)
        _add(x, s, _blip(R.uniform(150, 230), R.uniform(330, 520), .09), R.uniform(.4, .8))
        _add(x, s + .02, _boom(66, .4, 6.), .35)
    for s in (1.2, 2.1):
        n = int(SR * .7)
        _add(x, s, _noise(n, 1100, 2900) * _env(n, .01, .6), .22)
    return FX._norm(x)


def hothands():
    """A hot stone goes from hand to hand: tss, tss, tss, tsss."""
    x = _z(1.7)
    for i in range(6):
        n = int(SR * .13)
        _add(x, .02 + .25 * i, _noise(n, 1000, 2900) * _env(n, .005, .11), .5)
        _add(x, .02 + .25 * i, _hit(.05, 220, 900, 60), .5)
    return FX._norm(x)


def rooster():
    """The first morning has a rooster too, a very sleepy one."""
    x = _z(1.9)
    s = .03
    for f0, f1, d in ((430, 470, .16), (480, 520, .16), (520, 660, .34), (660, 400, .75)):
        u = _t(d)
        f = f0 + (f1 - f0) * u / d + 10 * np.sin(2 * pi * 9 * u)
        ph = 2 * pi * np.cumsum(f) / SR
        v = np.tanh(1.5 * (sin(ph) + .6 * sin(2 * ph) + .35 * sin(3 * ph))) * _env(len(u), .02, .07)
        _add(x, s, v, .7)
        s += d + .03
    return FX._norm(x)


def tapeout():
    """A tape measure runs out... and out... and has no more."""
    d = 1.6
    u = _t(d)
    x = _noise(len(u), 600, 2200) * (.5 + .5 * np.sign(np.sin(2 * pi * (24 + 16 * u) * u))) * np.interp(u, (0, .1, 1.4, d), (0, .6, .8, 0))
    y = _z(2.2)
    _add(y, 0, x, .6)
    _add(y, 1.58, _ping(520, .4, 9, (1, .5, .3)), .7)
    _add(y, 1.60, _hit(.08, 260, 1500, 40), .7)
    return FX._norm(y)


def bottlerun():
    """Shake, shake, shake... cork... and the whole kitchen is wet."""
    x = _z(3.4)
    for i in range(6):
        n = int(SR * .12)
        _add(x, .02 + .17 * i, _noise(n, 350, 1500) * np.sin(pi * np.arange(n) / n), .5)
    _add(x, 1.22, _blip(210, 700, .09), 1.)
    _add(x, 1.25, _hit(.12, 200, 1400, 30), .8)
    n = int(SR * 2.0)
    _add(x, 1.32, _noise(n, 700, 2700) * _env(n, .03, 1.6), .5)
    for s in R.uniform(1.5, 3.1, 26):
        _add(x, s, _blip(R.uniform(300, 500), R.uniform(600, 900), .05), .12)
    return FX._norm(x)


def gritheap():
    """A stone and a stone and a stone: grit runs down the sides of its own heap."""
    x = _roll(2.6, 34, 260, 1500, .3)
    _add(x, 0, _noise(int(SR * 2.6), 600, 1900) * _env(int(SR * 2.6), .4, .9), .16)
    return FX._norm(x)


def propbank():
    """An old airliner leans into a curve to look out of the window."""
    d = 4.0
    u = _t(d)
    f = np.interp(u, (0, 1.6, d), (92, 104, 80))
    ph = 2 * pi * np.cumsum(f) / SR
    x = sin(ph) + .6 * sin(2 * ph + .3) + .35 * sin(3.02 * ph) + .2 * sin(5 * ph)
    x = x * (.75 + .25 * np.sin(2 * pi * 13 * u)) + .25 * _noise(len(u), 200, 1100)
    return FX._norm(x * np.interp(u, (0, 1.5, d), (.1, 1, .05)))


def brushes():
    x = _z(1.8)
    for i in range(8):
        n = int(SR * .17)
        _add(x, .02 + .215 * i, _noise(n, 700, 2300) * np.sin(pi * np.arange(n) / n) ** 1.5, .6 if i % 2 else .4)
    return FX._norm(x)


def lavawalk():
    """The lava walks: broken glass under a very slow foot."""
    d = 4.2
    x = _noise(int(SR * d), 50, 260) * _env(int(SR * d), .6, 1.2) * .7
    for s in R.uniform(.1, 3.9, 58):
        _add(x, s, _ping(R.uniform(620, 1500), .07, 45, (1, .5, .3)), R.uniform(.06, .3))
        _add(x, s, _hit(.05, 200, 1300, 55), R.uniform(.1, .5))
    return FX._norm(x)


def doorsaway():
    """A village on carts: wheels, a hen that does not agree, one more door."""
    x = _z(3.2)
    for i in range(14):
        _add(x, .03 + .21 * i, _wood(.12), .45 if i % 2 else .3)
    for s in (.3, 1.4, 2.4):
        _add(x, s, _creak(.35, 150, 230), .4)
    for s in (.8, .95, 1.1, 1.3):
        _add(x, s, _blip(420, 560, .08), .4)
    return FX._norm(x)


def stonesea():
    """Wind over a sea of stone: it whistles in ten thousand little holes."""
    d = 4.4
    u = _t(d)
    x = _noise(len(u), 180, 900) * (.6 + .4 * np.sin(2 * pi * .4 * u)) * .7
    for i, f in enumerate((311, 370, 466)):
        x = x + .12 * sin(2 * pi * f * u + 1.5 * np.sin(2 * pi * (.5 + .2 * i) * u)) * (.5 + .5 * np.sin(2 * pi * (.33 + .1 * i) * u + i))
    return FX._norm(x) * _env(len(x), .8, 1.3)


def farbell():
    """One far bell, once, and its long way over the stone."""
    x = _z(4.0)
    for i, g in enumerate((1, .3, .14)):
        _add(x, .02 + .42 * i, _ping(294, 3.0, 1.3, (1, .5, .3, .12)), g)
    return FX._norm(x) * _env(len(x), .006, 1.)


def cloudcrackle():
    """Dry crackle inside the ash cloud, small, everywhere."""
    x = _noise(int(SR * 2.6), 60, 300) * _env(int(SR * 2.6), .4, .8) * .4
    for s in R.uniform(.05, 2.4, 40):
        _add(x, s, _hit(R.uniform(.008, .03), 700, 2700, 160), R.uniform(.15, .7))
    return FX._norm(x)


def ashstrike():
    """One strike: a flat crack, the mountain answers, then nothing."""
    x = _z(3.6)
    for s, g in ((.02, 1.), (.07, .7), (.13, .5)):
        _add(x, s, _hit(.16, 300, 2700, 20), g)
    _add(x, .12, _boom(42, 2.6, 1.3), 1.)
    _add(x, .3, _noise(int(SR * 2.6), 50, 420) * _env(int(SR * 2.6), .05, 2.2), .7)
    return FX._norm(np.tanh(1.2 * x))


def dogsleep():
    """Snore... boom... snore. The dog has not noticed anything."""
    x = _z(4.0)
    for s in (.0, 2.35):
        n = int(SR * 1.2)
        u = np.arange(n) / SR
        _add(x, s, _noise(n, 110, 620) * (.5 + .5 * np.sign(np.sin(2 * pi * 27 * u))) * np.sin(pi * u / 1.2) ** 1.4, .9)
        n = int(SR * .4)
        _add(x, s + 1.25, _noise(n, 500, 1700) * _env(n, .05, .3), .2)
    _add(x, 1.45, _boom(50, 1.2, 2.6), .9)
    return FX._norm(x)


def pencilrace():
    """Three pencils and one mountain: the pencils are faster."""
    x = _z(2.0)
    for i in range(24):
        n = int(SR * .055)
        _add(x, .02 + .078 * i, _noise(n, 1000, 2900) * np.sin(pi * np.arange(n) / n), .7 if i % 3 else 1.)
    return FX._norm(x)


def lastbreath():
    """Nine years end: one big breath, stones that roll slower and slower, and the wind that was always there."""
    x = _z(6.4)
    _add(x, .02, _boom(45, 1.8, 1.7), 1.)
    n = int(SR * 2.0)
    _add(x, .05, _noise(n, 120, 850) * _env(n, .08, 1.7), .7)
    s, g = .8, .6
    while s < 4.6:
        _add(x, s, _hit(.07, 200, 1100, 48), g)
        s += .07 + .11 * (s - .8)
        g *= .93
    n = int(SR * 3.6)
    _add(x, 2.7, _noise(n, 160, 700) * _env(n, 1.4, 1.2), .22)
    return FX._norm(x)


def familypuffs():
    """More than one thousand four hundred of them, not all at once."""
    x = _z(3.8)
    for i in range(46):
        s = 3.3 * (i / 46) ** .75
        _add(x, s, _blip(R.uniform(160, 300), R.uniform(380, 720), .07), R.uniform(.25, .7))
        n = int(SR * .16)
        _add(x, s + .04, _noise(n, 500, 1800) * _env(n, .01, .13), .12)
    return FX._norm(x)


def teakettle():
    """Only a kettle: it bubbles, it gathers its courage, it sings."""
    d = 2.6
    u = _t(d)
    e = np.interp(u, (0, .7, 1.3, 2.3, d), (0, .15, 1, 1, 0))
    f = np.interp(u, (0, 1.3, d), (520, 1240, 1290)) + 12 * np.sin(2 * pi * 8 * u)
    ph = 2 * pi * np.cumsum(f) / SR
    x = (.5 * sin(ph) + .16 * sin(2 * ph)) * e + .3 * _noise(len(u), 900, 2600) * e
    for s in R.uniform(0, 1.2, 14):
        _add(x, s, _blip(200, 360, .06), .25)
    return FX._norm(x)


def warmground():
    """A hand on warm earth: a low friendly tone that spreads."""
    d = 2.6
    u = _t(d)
    x = 0 * u
    for i, f in enumerate((131, 196, 262, 330)):
        x = x + (.5 - .09 * i) * sin(2 * pi * f * u) * np.interp(u, (0, .3 + .2 * i, d), (0, 1, 0))
    return FX._norm(x + .1 * _noise(len(u), 200, 900) * _env(len(u), .5, 1.2))


def visitor():
    """Something from another star goes through: a tone that comes from far away and does not stop for us."""
    d = 3.4
    u = _t(d)
    f = np.interp(u, (0, 1.6, 2.0, d), (392, 370, 262, 247))
    ph = 2 * pi * np.cumsum(f) / SR
    x = (sin(ph) + .4 * sin(1.5 * ph) + .2 * sin(2.01 * ph)) * (.8 + .2 * np.sin(2 * pi * 2.7 * u)) * np.interp(u, (0, 1.7, d), (0, 1, 0))
    return FX._norm(x + .25 * _noise(len(u), 200, 1100) * np.interp(u, (0, 1.8, d), (0, 1, 0)))


NEW = {f.__name__: f for f in (fieldsnore, twigfire, earthseam, carttip, farstones, spoonshake, platewalk, lonebell, coalwhistle, cakerise, horserun, pinecatch, marblefire, hothands, rooster, tapeout,
                               bottlerun, gritheap, propbank, brushes, lavawalk, doorsaway, stonesea, farbell, cloudcrackle, ashstrike, dogsleep, pencilrace, lastbreath, familypuffs, teakettle,
                               warmground, visitor)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "L-MLMLMLMLC-"),
            [("fieldsnore", .02, 0), ("maizewind", w(0), -9), ("squeak", w(0, -1), -8), ("twigfire", w(1), -8), ("fieldsnore", w(2) - .2, -5), ("boing", w(2, -1), -9), ("creep", w(3), -7),
             ("twigfire", w(5) - .1, -4), ("rustle", w(5, -1), -8), ("limpwheel", w(6), -8), ("twigfire", w(7), -8), ("squeak", w(8), -8), ("flop", w(8, -1), -7), ("earthseam", w(9), -3),
             ("fieldtears", g(9, .55), 0)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LC-LMLMC-LC-"),
            [("rewind", .02, -8), ("maizewind", w(1), -8), ("deephum", w(1, -1), -8), ("carttip", w(2) - .1, -1), ("chairfall", w(2, -1) - .1, -9), ("carttip", w(3) - .2, -5), ("gritheap", g(3, .5), -8),
             ("hush", w(3, -1), -9), ("gurgle", w(4), -8), ("munch", w(4, -1), -6), ("chicks", w(5) - .1, -9), ("warmground", w(5, -1) - .2, -4), ("squeak", w(6), -7), ("creep", w(7) - .1, -5),
             ("farstones", g(7, .35), 0), ("farstones", w(8), -5), ("slowheart", w(8, -1), -5)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLC-LCL"),
            [("spoonshake", .02, -2), ("platewalk", w(0, -1), -5), ("rumble", w(1), -8), ("paper", w(1, -1) - .3, -7), ("squeak", w(2), -8), ("spoonshake", w(3), -5),
             ("dishslide", g(3, .6), -6), ("whistle", w(4), -9), ("lonebell", w(5) - .1, -1), ("platewalk", w(5, -1), -5), ("rumble", g(5, .5), -5), ("teeth", w(6), -6), ("thunder", w(7), -7),
             ("wind", w(7, -1), -10), ("creep", w(8), -6), ("deephum", w(9) - .1, -4), ("earthseam", w(9, -1) - .4, -2), ("clang", w(10), -8), ("flop", w(10, -1), -5)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLMC-LC-"),
            [("maizewind", .02, -6), ("creep", w(0, -1), -7), ("cakerise", w(1) - .1, 0), ("squeak", w(1, -1), -8), ("earthseam", w(2) - .1, -6), ("coalwhistle", g(2, .5), 0), ("sniff", w(3), -6),
             ("fizz", w(4), -6), ("deephum", w(4, -1), -8), ("pinecatch", w(5) - .1, -1), ("horserun", w(6) + .1, -2), ("rustle", g(6, .6), -7), ("limpwheel", w(7), -6), ("panhat", w(7, -1), -8),
             ("lonebell", w(8), -9), ("cheer", w(8, -1), -9), ("harp", w(9), -9), ("conebreath", w(10), -7), ("hush", w(10, -1), -9), ("boing", w(11), -8), ("potpuff", w(11, -1), -4)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMMLC-LC-LLL"),
            [("crickets", .02, -5), ("creep", w(0), -7), ("lanternon", w(0, 2), -8), ("clang", w(1), -8), ("squeak", w(1, -1), -8), ("marblefire", w(2) - .1, 0), ("hothands", w(3) + .5, -1),
             ("marblefire", w(3) + .1, -7), ("fieldtears", w(4) - .1, -1), ("manyfeet", w(5), -4), ("fireball", w(5, -1), -7), ("lonebell", w(6), -9), ("stonebook", w(6, -1) - .3, -6), ("paper", g(6, .5), -5),
             ("clock", w(7), -9), ("sting", w(8, -1), -6), ("conebreath", w(8, -1) + .2, -5), ("stampno", w(9), -7), ("stamp", w(10, -1), -3), ("potpuff", w(10, -1) + .3, -5)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LC-LMLMMC-LL"),
            [("rooster", .02, -2), ("conebreath", w(0), -7), ("lidcreak", w(1), -8), ("tapeout", w(2) - .1, -2), ("squeak", w(2, -1), -7), ("bigong", w(3), -6), ("gritheap", w(3, -1), -6),
             ("munch", w(4), -7), ("yearsrun", w(5) - .1, -7), ("rumble", w(5, -1), -7), ("stamp", w(6), -7), ("snap", w(6, -1), -4), ("bigong", w(7, -1) - .1, -6), ("medalset", g(7, .5), -8),
             ("tapeout", w(8), -8), ("squeak", w(8, -1), -7), ("trumpet", w(9), -12), ("harp", w(9, -1), -9)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMMC-LL"),
            [("spoon", .1, -7), ("squeak", w(0, -1), -8), ("clang", w(1), -8), ("bottlerun", w(2) - .1, 2), ("splash", w(2, -1), -6), ("bubblechoir", w(3), -6), ("eruption", w(3, -1) - .2, -5),
             ("plugpop", w(4), -6), ("fizz", w(4, -1), -7), ("conebreath", w(5) - .1, -4), ("gritheap", w(6) - .1, 0), ("goldswell", w(6, -1) - .2, -7), ("coins", w(7), -9), ("gritheap", w(7, -1), -7),
             ("floodwall", w(8) - .1, -8), ("gritheap", g(8, .5), -3), ("happygulp", w(9, -1), -3)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLLC-L"),
            [("hammer", .05, -5), ("hammer", .42, -5), ("squeak", w(0, -1), -7), ("quill", w(1), -4), ("stamp", w(1, -1), -5), ("coins", w(2), -6), ("propbank", w(3) - .2, 0), ("camera", w(3, -1), -5),
             ("cheer", w(4), -7), ("camera", w(4, -1) - .2, -5), ("camera", w(4, -1) + .2, -6), ("coins", w(5) + .3, -3), ("paper", w(5, -1), -7), ("boing", w(6), -7), ("brushes", w(7) - .1, 0), ("sundial", g(7, .45), -8),
             ("squeak", w(8), -8), ("harp", w(9), -9), ("gritheap", w(9, 1), -5), ("sneeze", w(9, -1) - .2, -9)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LC-LC-LC-MLC-L"),
            [("lavawalk", .02, 0), ("cheer", w(0, -1), -11), ("lavawalk", w(1), -5), ("sizzle", w(1, -1), -6), ("creep", w(2), -8), ("lonely", w(3), -10), ("rooster", w(3, -1), -11), ("refwhistle", w(4), -7),
             ("limpwheel", w(4, 1), -7), ("lavawalk", w(4, -1), -6), ("doorsaway", w(5) - .1, 0), ("moo", g(5, .7), -11), ("squeak", w(6), -8), ("drawer", w(6, -1), -7), ("doorsaway", w(7), -5),
             ("lavawalk", g(7, .5), -2), ("hush", w(7, -1), -9), ("wind", w(8), -7), ("deephum", w(9), -7)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LC-C-LMC-LC-L"),
            [("lonebell", .05, -8), ("lavawalk", w(0), -3), ("lonebell", w(0, -1), -7), ("stonesea", w(1) - .3, 0), ("oars", w(1, -1), -8), ("lavawalk", w(2), -8), ("candlesout", w(2, -1), -7), ("stonesea", w(3), -6),
             ("farbell", w(3, -1) - .1, -3), ("lavawalk", w(4), -4), ("goldswell", w(4, -1) - .2, -7), ("farbell", w(5), -4), ("birdsong", w(6), -8), ("shadowsteps", w(6, -1), -7), ("stonesea", w(7), -5), ("harp", w(8), -11),
             ("farbell", w(8, -1), -2)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-C-C-L-L"),
            [("cloudcrackle", .02, -1), ("sparkchain", w(0, -1) - .2, -9), ("flop", w(1), -4), ("cloudcrackle", w(1, 2), -3), ("spark", g(1, .8), -7), ("squeak", w(2), -9), ("maizewind", w(3), -9),
             ("ashstrike", w(3) + .62 * (e(3) - w(3)), 1), ("stonesea", w(4), -7), ("cloudcrackle", w(5), -8), ("wind", w(5, -1), -8), ("paper", w(6), -7), ("quill", w(7), -5), ("candlesout", w(7, -1), -9)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMC-L"),
            [("tentflap", .02, -6), ("cheer", w(0, -1), -8), ("pencilrace", w(1) - .1, 0), ("conebreath", w(1, -1), -8), ("pencilrace", w(2), -4), ("yearsrun", w(2, -1) - .2, -8), ("spinhall", w(3), -9), ("familypuffs", g(3, .5), -7),
             ("paper", w(4), -5), ("paper", g(4, .35), -5), ("conebreath", w(4, -1) - .2, -7), ("squeak", w(5), -8), ("dogsleep", w(6) - .1, 1), ("dogsleep", w(7) + .2, -3), ("bigfeet", w(8) - .1, -9),
             ("dogsleep", w(8, -1) - .3, -2), ("squeak", w(9), -9), ("dogsleep", w(9, -1), -7)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "C-LC-LC-C-LLC-"),
            [("lastbreath", w(0) + .35 * (e(0) - w(0)), 1), ("lullaby", w(1), -8), ("clothfall", w(1, -1) - .3, -6), ("wind", w(2), -8), ("matchrun", g(2, .55), -9), ("pfff", w(2, -1) + .2, -6),
             ("squeak", w(3), -8), ("deephum", w(4), -7), ("stonedoors", w(4, -1) - .2, -4), ("lonely", w(5), -9), ("tinybell", w(5, -1), -8), ("bigong", w(6), -8), ("wind", w(6, -1), -8), ("drip", w(7), -8),
             ("limpwheel", w(7, -1), -9), ("stonebook", w(8) - .1, -7), ("goldswell", w(8, -1) - .3, -7)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "C-LC-LMLMC-ML"),
            [("wind", .02, -7), ("limpwheel", w(0, -1), -9), ("liftrise", w(1) - .1, -5), ("birdsong", w(1, -1), -9), ("squeak", w(2), -8), ("familypuffs", w(3) - .1, 1), ("goldswell", w(3, -1) - .3, -7), ("familypuffs", w(4), -5),
             ("paper", w(4, -1), -6), ("radarnight", w(5), -9), ("sting", w(5, -1) - .2, -9), ("clang", w(6), -7), ("limpwheel", w(6, -1), -7), ("hush", w(7), -9), ("monitor", w(7, 3), -9), ("teakettle", w(8) - .3, -1),
             ("manyfeet", w(8, -1), -4), ("pour", w(9), -4), ("pop", w(9, -1), -5)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMC-L"),
            [("stonesea", .02, -5), ("warmground", w(0, -1) - .2, -3), ("warmground", w(1), -4), ("sizzle", w(1, -1), -9), ("squeak", w(2), -8), ("boing", w(2, -1), -8), ("birdsong", w(3), -7), ("potpuff", g(3, .4), 0),
             ("sting", w(3, -1), -8), ("quill", w(4), -5), ("plugpop", w(4, -1) - .1, -7), ("crickets", w(5), -7), ("visitor", w(5) + .4 * (e(5) - w(5)), 0), ("starturn", w(5, -1) - .4, -7), ("squeak", w(6), -8), ("glasshum", w(6, -1), -9),
             ("fieldsnore", e(6) + .15, -2)])


SCENES = {f"j{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
