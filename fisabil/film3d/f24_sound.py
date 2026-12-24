"""Story sounds of film 24, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A knock from under an iron lid; a drill that suddenly bites on nothing; a kitchen of tiny pans; the forty-two feet of the king; acid on limestone; the rings of sound by which the blind cave sees; a giant star that goes out like a bulb.
The rest comes from films 5 to 23."""
import numpy as np
import sfx as FX
import f23_sound                                                   # registers the sounds of films 5 to 23 as well
from f23_sound import _noise, _add, _env, _blip, _t, moves

SR = FX.SR
R = np.random.default_rng(24000)


def _iron(d=1.4, k=1.):
    """One knock on the lid from below: a dull blow and the plate that answers."""
    u = _t(d)
    x = np.sin(2 * np.pi * np.cumsum(70 * k + 90 * np.exp(-u * 40)) / SR) * np.exp(-u * 13)
    return x + sum(a * np.sin(2 * np.pi * f * k * u) * np.exp(-u * q) for f, a, q in ((196, .55, 6), (311, .40, 7), (523, .20, 9), (842, .10, 14))) + .3 * _noise(len(u), 200, 1500) * np.exp(-u * 90)


def underknock():
    """Tock, tock, tock: somebody down there knows how to be polite."""
    x = np.zeros(int(2.6 * SR))
    for s, g in ((.02, 1), (.45, .9), (.88, 1)):
        _add(x, s, _iron(), g)
    return FX._norm(np.tanh(x)) * _env(len(x), .001, .5)


def tock():
    x = _iron(1.3)
    return FX._norm(x) * _env(len(x), .001, .3)


def lidslam():
    """An iron lid falls shut above a deep shaft; the shaft goes on talking."""
    x = np.zeros(int(3.0 * SR))
    _add(x, .0, _iron(2.4, .62), 1)
    for i in range(6):
        _add(x, .28 + .24 * i, FX._lp(_iron(1.0, .62), 700 - 80 * i), .42 * .62 ** i)
    return FX._norm(np.tanh(1.2 * x)) * _env(len(x), .001, .8)


def drillfree():
    """The drill works, works... the rock is gone; it howls up, spins free, and swings."""
    d = 3.2
    t = _t(d)
    f = np.interp(t, (0, 1.3, 1.45, 2.1, 3.2), (54, 50, 58, 150, 92))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(2.2 * (np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3.01 * p))) * np.interp(t, (0, .2, 2.2, 3.2), (0, .7, .55, 0))
    x += _noise(len(t), 250, 1800) * (.5 + .5 * np.sin(2 * np.pi * 17 * t)) * np.interp(t, (0, .1, 1.3, 1.4), (0, .8, .9, 0))
    _add(x, 1.4, _iron(1.5, .8), .8)
    return FX._norm(FX._lp(x, 2600)) * _env(len(t), .02, .5)


def sandrun():
    """Sand in a tall glass."""
    t = _t(2.8)
    x = _noise(len(t), 1400, 3200) * (.75 + .25 * np.sin(2 * np.pi * 7.3 * t + 2 * np.sin(5 * t))) * .8 + .3 * _noise(len(t), 500, 1300)
    return FX._norm(x) * _env(len(t), .25, .6)


def maskbreath():
    """In... and out, through a rubber hose."""
    x = np.zeros(int(3.1 * SR))
    for s, a, b, d in ((.05, 380, 1500, 1.0), (1.35, 240, 950, 1.4)):
        u = _t(d)
        _add(x, s, _noise(len(u), a, b) * np.sin(np.pi * u / d) ** 1.3, 1)
        _add(x, s + d * .9, _blip(170, 120, .05), .5)
    return FX._norm(x) * _env(len(x), .02, .3)


def tinyfeet():
    """Eight thin feet on stone, and a stop."""
    x = np.zeros(int(1.7 * SR))
    for i in range(24):
        u = _t(.03)
        _add(x, .02 + .055 * i + R.uniform(-.01, .01), np.sin(2 * np.pi * R.uniform(900, 1700) * u) * np.exp(-u * 210) + .4 * _noise(len(u), 600, 2400) * np.exp(-u * 240), R.uniform(.4, 1))
    return FX._norm(x) * _env(len(x), .001, .2)


def webstring():
    """A thread as thin as a hair, plucked."""
    t = _t(1.8)
    x = sum(a * np.sin(2 * np.pi * f * t * (1 + .004 * np.exp(-t * 8))) * np.exp(-t * q) for f, a, q in ((659.3, 1, 2.8), (1318.8, .5, 4), (1979, .22, 6), (2640, .10, 8)))
    return FX._norm(x * (1 + .25 * np.sin(2 * np.pi * 9 * t))) * _env(len(t), .002, .4)


def sunplug():
    """The great plug is pulled: a field, a hen, a cake go dark one after the other."""
    x = np.zeros(int(2.8 * SR))
    _add(x, 0, _iron(.8, 1.4), .8)
    for i in range(5):
        u = _t(.5)
        f = 420 * 2 ** (-i * 3 / 12)
        _add(x, .35 + .36 * i, np.sin(2 * np.pi * np.cumsum(np.interp(u, (0, .5), (f, f * .62))) / SR) * np.exp(-u * 7) * np.minimum(1, u / .01), .6)
        _add(x, .35 + .36 * i, _noise(len(u), 300, 1400) * np.exp(-u * 80), .3)
    return FX._norm(x) * _env(len(x), .001, .5)


def minikitchen():
    """A kitchen for people as long as a rice grain: pans, spoons, sizzling, little shouts without words, all in one swing."""
    d = 3.6
    x = np.zeros(int(d * SR))
    t = _t(d)
    x += .10 * _noise(len(t), 1200, 2900) * (.6 + .4 * np.sin(2 * np.pi * .8 * t))
    for i in range(int(d / .15)):
        s, u = .15 * i, _t(.25)
        if i % 2 == 0:
            f = (880, 1174.7, 987.8, 1318.5)[(i // 2) % 4]
            _add(x, s, (np.sin(2 * np.pi * f * u) + .4 * np.sin(2 * np.pi * 2.4 * f * u)) * np.exp(-u * 26), .40)
        elif i % 4 == 1:
            _add(x, s, _noise(len(u), 500, 1900) * np.exp(-u * 60), .35)
        if i % 5 == 3:
            f = R.uniform(480, 760)
            _add(x, s, _blip(f, f * R.uniform(1.1, 1.5), .09), .45)
    return FX._norm(np.tanh(x)) * _env(len(t), .03, .5)


def bigong():
    """The gong for dinner."""
    t = _t(3.0)
    x = sum(a * np.sin(2 * np.pi * f * t + p) * np.exp(-t * q) * (1 - .5 * np.exp(-t * 9)) for f, a, q, p in ((98, 1, 1.1, 0), (163, .7, 1.4, 1), (241, .5, 1.8, 2), (356, .35, 2.4, 3), (489, .2, 3, 1), (720, .1, 4, 2)))
    return FX._norm(x + .2 * _noise(len(t), 150, 900) * np.exp(-t * 20)) * _env(len(t), .003, .8)


def manyfeet():
    """Forty-two feet that run like one wave over the stone."""
    d = 2.8
    x = np.zeros(int(d * SR))
    s = .02
    while s < d - .1:
        u = _t(.05)
        g = np.sin(np.pi * s / d) ** .6 * (.6 + .4 * np.sin(2 * np.pi * 2.6 * s))
        _add(x, s, np.sin(2 * np.pi * R.uniform(260, 620) * u) * np.exp(-u * 120) + .6 * _noise(len(u), 300, 1700) * np.exp(-u * 150), g)
        s += R.uniform(.016, .030)
    t = _t(d)
    x += .22 * _noise(len(t), 60, 260) * np.sin(np.pi * t / d)
    return FX._norm(x) * _env(len(x), .02, .4)


def sawtry():
    """Two saws are tried against each other."""
    x = np.zeros(int(1.3 * SR))
    for s, d in ((.02, .42), (.56, .55)):
        u = _t(d)
        f = np.interp(u, (0, d), (34, 58))
        _add(x, s, _noise(len(u), 700, 2700) * (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0) * np.sin(np.pi * u / d) ** .6, .9)
    return FX._norm(FX._lp(x, 2800)) * _env(len(x), .003, .2)


def growup():
    """From the size of a crumb to the size of a man in one second."""
    t = _t(1.7)
    f = 130 * 2 ** (np.interp(t, (0, 1.1, 1.7), (0, 2.2, 2.1)))
    p = 2 * np.pi * np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * 11 * t))) / SR
    x = (np.sin(p) + .4 * np.sin(1.5 * p) + .2 * np.sin(2 * p)) * np.interp(t, (0, .1, 1.1, 1.7), (0, .8, 1, 0))
    _add(x, 1.1, FX.FX["boing"](), .5) if len(FX.FX["boing"]()) / SR < .6 else None
    return FX._norm(x) * _env(len(t), .01, .3)


def soundring():
    """What the spider hears: one soft drop of sound, and the room that answers from near, from far."""
    x = np.zeros(int(2.4 * SR))
    for i in range(6):
        u = _t(.9)
        f = 523.25 * (1 - .012 * i)
        _add(x, .02 + .19 * i ** 1.15, sum(a * np.sin(2 * np.pi * k * f * u) for k, a in ((1, 1), (2.01, .2))) * np.exp(-u * 7) * np.minimum(1, u / .006), .8 * .55 ** i)
    return FX._norm(x) * _env(len(x), .002, .6)


def screws():
    """Eleven loose screws in a frightened robot."""
    x = np.zeros(int(1.6 * SR))
    for i in range(44):
        u = _t(.05)
        f = (1480, 1760, 2093, 1245)[i % 4] * R.uniform(.98, 1.02)
        _add(x, .01 + .034 * i + R.uniform(0, .006), np.sin(2 * np.pi * f * u) * np.exp(-u * 110), R.uniform(.3, 1) * np.sin(np.pi * (i + 1) / 46))
    return FX._norm(FX._lp(x, 3200)) * _env(len(x), .005, .2)


def acidhiss():
    """A drop, and the white stone says psssh."""
    x = np.zeros(int(1.9 * SR))
    _add(x, 0, _blip(620, 1250, .06), .7)
    u = _t(1.7)
    g = np.interp(u, (0, .06, .5, 1.7), (0, 1, .5, 0))
    y = _noise(len(u), 900, 3000) * g * .7
    for s in np.sort(R.uniform(.03, 1.4, 46)):
        _add(y, s, _blip(R.uniform(500, 1100), R.uniform(1100, 1900), .02), .35 * (1.5 - s) / 1.5)
    _add(x, .06, y, 1)
    return FX._norm(FX._lp(x, 3000)) * _env(len(x), .002, .4)


def tapezip():
    """The measuring tape comes home: zzzip, clack."""
    t = _t(.75)
    f = np.interp(t, (0, .42), (55, 190))
    x = _noise(len(t), 700, 2600) * (np.sin(2 * np.pi * np.cumsum(f) / SR) > .1) * np.interp(t, (0, .02, .42, .44), (0, .6, 1, 0))
    _add(x, .43, _iron(.3, 2.2), .8)
    return FX._norm(x) * _env(len(t), .003, .1)


def crickets():
    """A warm night: three crickets, far apart."""
    d = 4.2
    x = np.zeros(int(d * SR))
    for f, p, g, o in ((2350, .92, .5, .1), (2610, 1.24, .35, .55), (2180, 1.55, .28, .9)):
        s = o
        while s < d - .4:
            for k in range(4):
                u = _t(.045)
                _add(x, s + .062 * k, np.sin(2 * np.pi * f * u) * np.sin(np.pi * u / .045), g)
            s += p
    t = _t(d)
    x += .05 * _noise(len(t), 100, 500)
    return FX._norm(x) * _env(len(x), .3, .8)


def giantstar():
    """A star as wide as an orbit: it boils, slowly, very low."""
    t = _t(3.6)
    x = sum(a * np.sin(2 * np.pi * f * t + 1.5 * np.sin(2 * np.pi * m * t)) for f, a, m in ((49, 1, .31), (73.4, .7, .43), (98, .45, .57), (146.8, .22, .7)))
    x += .5 * _noise(len(t), 50, 330) * (.6 + .4 * np.sin(2 * np.pi * .9 * t))
    return FX._norm(np.tanh(x)) * _env(len(t), .5, 1.)


def starout():
    """It does not explode. It flickers, falls in, and goes out: plop."""
    x = np.zeros(int(2.7 * SR))
    u = _t(1.35)
    f = 330 * 2 ** (-np.interp(u, (0, .5, 1.35), (0, .2, 3.2)))
    g = np.interp(u, (0, .05, 1.2, 1.35), (0, .8, 1, 0)) * np.where(u < .55, .35 + .65 * (np.sin(2 * np.pi * 13 * u) > -.2), 1)
    _add(x, 0, (np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * g, .8)
    _add(x, 1.40, _blip(420, 900, .07), 1)
    v = _t(1.1)
    _add(x, 1.5, sum(a * np.sin(2 * np.pi * h * v) for h, a in ((880, .12), (1318.5, .08))) * np.exp(-v * 3), 1)
    return FX._norm(x) * _env(len(x), .005, .4)


NEW = dict(underknock=underknock, tock=tock, lidslam=lidslam, drillfree=drillfree, sandrun=sandrun, maskbreath=maskbreath, tinyfeet=tinyfeet, webstring=webstring, sunplug=sunplug, minikitchen=minikitchen, bigong=bigong, manyfeet=manyfeet, sawtry=sawtry,
           growup=growup, soundring=soundring, screws=screws, acidhiss=acidhiss, tapezip=tapezip, crickets=crickets, giantstar=giantstar, starout=starout)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    d = e(3) - w(3)
    return (moves(T, "C-MLMLC-ML"),
            [("wind", .0, -12), ("tock", .54, 0), ("tock", .97, 0), ("tock", 1.40, 1), ("cricket", .2, -14), ("rustle", w(0) - .2, -8), ("whoosh", w(0, -1) - .4, -7), ("drywind", w(0, -1), -10), ("boing", w(1) - .2, -5), ("jingle", w(1) + .3, -6), ("cricket", w(1, -1) - .5, -8), ("clothfall", w(3), -4), ("unroll", w(3) + d * .30, -5), ("squeak", w(3) + d * .56, -7), ("whistle", w(3) + d * .70, -13), ("harp", w(3) + d * .84, -9),
             ("tock", e(3) + .45, 0), ("tock", e(3) + 1.05, 1), ("sting", w(4, 1), -8), ("tock", w(5) + .1, -7), ("tock", w(5) + .62, -7), ("boing", w(5, -1), -8), ("paper", w(6) - .1, -5), ("quill", w(7), -5), ("tinybell", w(7, -1), -7)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMLMLMLMM"),
            [("rewind", .0, -4), ("engines", w(0) - .2, -11), ("drill", w(0, 2), -10), ("drill", w(1), -10), ("drillfree", e(1) - .6, 0), ("sting", w(2, -1), -7), ("deephum", w(3), -7), ("echo", w(3, 2), -8), ("onedrop", w(3, -2), -5), ("coins", w(4), -6), ("boing", w(4, -1), -8), ("tinyfeet", w(5, -1) - .3, -3), ("lowkey", w(6), -8), ("clock", w(7), -8), ("horn", w(7, -1), -11), ("paper", w(7, 3), -7),
             ("boing", w(8), -8), ("squeak", w(9), -8), ("quill", w(10), -5), ("jingle", w(11), -6), ("whoosh", w(11, -1), -5)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMLMLC-"),
            [("lidslam", .05, -1), ("rails", .5, -11), ("creep", w(0), -10), ("wind", w(0, -2), -13), ("pebbles", w(1), -8), ("tinybell", w(1, 1), -9), ("thunder", w(1, -2), -12), ("drip", w(1, -1), -6), ("lidslam", e(1) + .15, -2), ("squeak", w(2), -9), ("wind", w(3), -11), ("boing", w(3, -1), -9), ("tinyfeet", w(4, -1), -5), ("lowkey", w(5), -8), ("twist", w(6), -7), ("camera", w(7), -9), ("tick", w(7, -1), -4), ("coins", w(8), -7), ("lidslam", e(8) + .35, 0), ("onedrop", e(8) + 2.1, 1)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLC-ML"),
            [("maskbreath", .05, -4), ("leak", .3, -9), ("sniff", w(0), -5), ("pop", w(0, -1), -5), ("boing", w(1), -8), ("fizz", w(1, 2), -8), ("sniff", w(2), -7), ("sting", w(2, -1), -10), ("maskbreath", w(3), -8), ("flump", w(3, -2), -6), ("whoosh", w(3, -1), -8), ("pop", w(4, 1), -6), ("bubble", w(5), -7), ("cloudbonk", w(5, -1), -7), ("clock", w(6), -7), ("sandrun", w(7), -8), ("till", w(7, -1), -8), ("teeth", w(8), -9), ("lidcreak", e(8) + .1, -7), ("sandrun", e(8) + .5, -3), ("riser", w(9), -11)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "C-LC-MLMLML"),
            [("tinyfeet", .05, -1), ("tinyfeet", 1.0, -5), ("webstring", w(0) - .1, -6), ("webstring", w(0, -1), -8), ("creep", w(1), -9), ("boing", e(1) + .02, -9), ("webstring", e(1) + .1, 1), ("webstring", e(1) + .4, -3), ("tinyfeet", e(1) + .6, -2), ("sting", w(2), -8), ("taptap", w(2, -1), -7), ("tinybell", w(3), -8), ("squeak", w(3, -1), -8), ("ghostcloud", w(4), -8), ("onering", w(5), -9), ("swarm", w(5, -1), -11), ("till", w(6), -6), ("domeopen", w(7), -8), ("rustle", w(7, -1), -6), ("lowkey", w(8), -8), ("alarm", w(8, -1), -15), ("handcuffs" if "handcuffs" in FX.FX else "cuffs", w(8, -1) + .3, -6)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMC-LMLL"),
            [("clothfall", .02, -8), ("doorknock", .1, -9), ("shutter", .5, -7), ("spoon", 1.0, -3), ("echo", w(0), -9), ("boing", w(0, -1), -7), ("rustle", w(1), -6), ("deskbell", w(2), -5), ("motoroff", w(2, -1), -10), ("jingle", w(3), -9), ("harp", w(3, -2), -9), ("coo", w(4), -7), ("pop", w(4, -1), -6), ("rustle", w(5), -7), ("riser", w(5, -2) - .8, -10), ("sunplug", e(5) + .05, 1), ("wail", w(6), -10), ("lonely", w(7), -11), ("tinyfeet", w(7, -1), -6), ("knock", w(8), -8), ("onedrop", w(9), -3), ("onedrop", w(9, -1), -4)])


def s07(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLC-MLC-L"),
            [("onedrop", .05, 1), ("sleepbreath", .6, -8), ("onedrop", 1.6, -2), ("splash", w(0), -9), ("camel" if False else "boing", w(0, -1), -8), ("drip", w(1), -7), ("carpast", w(1, -1), -12), ("bubble", w(2, -1), -6), ("deephum", w(3), -9), ("birdsong", w(3, 2), -11), ("wind", w(3, -1), -12), ("coins", w(4), -6), ("drip", w(5, 1), -5), ("squeak", w(6), -7), ("creep", w(7), -10), ("splash", e(7) + .05, 1), ("bubble", e(7) + .5, -2), ("sawtry", w(8, -1), -5), ("sting", w(9), -8), ("shears", w(9, 2), -7), ("propel", w(9, -1), -9), ("suck", w(10), -7), ("bubble", w(10, -1), -5), ("boing", w(11), -7), ("bubble", w(11, -1), -4)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "MLMC-LMLM"),
            [("flop", .05, 0), ("bubble", .3, -5), ("maskbreath", .8, -7), ("slime", w(0), -5), ("domeopen", w(1), -8), ("lampson", w(1, -1), -9), ("spoon", w(2), -5), ("sting", w(2, -1), -10), ("swarm", w(3), -10), ("yearsrun", w(3, 2), -9), ("clothfall", w(3, -1), -6), ("till", w(4), -7), ("onering", w(5), -8), ("sneeze", w(6), -6), ("slime", w(6, -1), -6), ("shrink", w(7), -5), ("shrink", w(7, -1), -7), ("slide", e(7) + .1, -4), ("pop", e(7) + .9, -3)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "MLC-LMLMLMLL"),
            [("minikitchen", .0, 0), ("minikitchen", w(0) - .2, -11), ("deskbell", w(0, -1), -6), ("lidcreak", w(0, -2), -8), ("lowkey", w(1), -8), ("sizzle", w(1, 1), -6), ("squeak", w(2), -5), ("bubble", w(3), -6), ("whoosh", w(3, 2), -9), ("sunplug", w(3, -1) - .2, -10), ("sniff", w(4), -6), ("sting", w(4, -1), -9), ("sleepbreath", w(5), -9), ("tinybell", w(5, -1), -6), ("spoon", w(6), -6), ("minikitchen", w(6, 2), -9), ("gems", w(6, -1), -7), ("ding", e(6) + .2, -1), ("cheer", e(6) + .4, -9), ("boing", w(7), -8), ("fanfare", w(8), -9), ("cheer", w(8, 2), -10), ("deephum", w(8, -1), -8), ("till", w(9), -5), ("lowkey", w(10), -8), ("clock", w(10, -1), -8)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "MLMC-LMLMC-C-MC-"),
            [("bigong", .25, 0), ("tinyfeet", .9, -4), ("manyfeet", .8, -8), ("deskbell", w(0), -6), ("domeopen", w(0, -2), -8), ("pop", w(0, -1), -6), ("slurp", w(1, 1), -5), ("slime", w(1, -1), -7), ("creep", w(2, -1) - .3, -10), ("sting", w(3), -9), ("slide", w(3, -1) - .4, -6), ("slurp", e(3) + .25, 2), ("suck", e(3) + .1, -3), ("squeak", e(3) + .7, -6), ("domeopen", w(4, -1), -8), ("deskbell", w(5), -5), ("burp", w(5, -1), -5), ("spoon", w(6), -6),
             ("cheer", w(7), -11), ("clothfall", w(7, -2), -4), ("flump", w(7, -1), -2), ("teeth", w(8), -8), ("creep", w(8, -1) - .3, -7), ("tock", e(8) + .2, -7), ("manyfeet", e(8) + .4, -6), ("tock", e(8) + 1.1, -5), ("hush", w(9), -7), ("manyfeet", w(10) - .2, -3), ("pansfall", w(10), -8), ("manyfeet", w(11), -7), ("deephum", w(11, -1), -4)])


def s11(T):
    w, e = T.w, T.we
    return (moves(T, "C-MLMLC-MC-LM"),
            [("manyfeet", .0, 2), ("sawtry", 1.6, -4), ("manyfeet", w(0) - .1, -6), ("pebbles", w(0, -1), -4), ("deephum", w(1), -8), ("fanfare", w(1, -1) - .4, -7), ("sawtry", w(2, -1) - .3, -1), ("twang", w(3), -5), ("onedrop", w(3, -1), -4), ("acidhiss", w(3, -1) + .4, -5), ("boing", w(4), -8), ("sting", w(4, -1), -10), ("tapezip", e(4) + .3, 1), ("shriek", e(4) + 1.3, -13), ("manyfeet", w(5) - .2, 0), ("march", w(5, 1), -8), ("growup", w(6) - .2, -2), ("onedrop", e(6) + .3, -1), ("tinyfeet", e(6) + .9, -7), ("squeak", w(7, -1), -6), ("tick", w(8, 1), -4), ("camera", w(8, -1), -5), ("tinybell", w(9), -7), ("hush", w(9, -1), -8)])


def s12(T):
    w, e = T.w, T.we
    k = w(7) - e(6)
    return (moves(T, "C-LMLMLMC-LC-"),
            [("blower", .7, -5), ("hush", 1.2, -9), ("tinybell", w(0), -9), ("squeak", w(0, -1), -8), ("soundring", w(1), -4), ("soundring", w(1, 1) + .4, -7), ("whoosh", w(1, 2), -7), ("starout", w(1, -1) - .9, -10), ("creep", w(2), -10), ("spoon", w(3), -6), ("chew", w(3, 2), -5), ("till", w(3, 3), -8), ("march", w(3, -3), -9), ("paper", w(4), -7), ("sneeze", w(4, -1), -8), ("drips" if "drips" in FX.FX else "drip", w(5), -5), ("squish", w(5, 2), -7), ("unroll", w(5, -1), -7), ("clap", w(6), -6), ("tinyfeet", w(6, 3), -7),
             ("screws", e(6) + .05, -6), ("soundring", e(6) + .1, -4), ("taptap", e(6) + k * .40, 0), ("scream", e(6) + k * .62, -4), ("boing", w(7), -6), ("clothfall", w(7, -1), -8), ("screws", w(8), -3), ("soundring", w(8, -1), -4), ("soundring", w(9), -5), ("cloudbonk", w(9, -1), -6)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "MLMC-MLMLMLC-C-"),
            [("tapezip", .0, -6), ("groan", .5, -7), ("pebbles", .9, -4), ("squeak", w(0, 2), -7), ("chalk" if "chalk" in FX.FX else "quill", w(0, -2), -6), ("hammer", w(1) - .1, -8), ("minikitchen", w(1, 1), -10), ("acidhiss", w(1, -1) - .2, -3), ("acidhiss", w(2), -4), ("acidhiss", w(2, -1), -6), ("gun", w(3), -14), ("cheer", w(3, 1), -11), ("onedrop", w(3, 2), -5), ("domeopen", w(3, -1) - .3, -6), ("chew", w(4), -4), ("chew", w(4, -1), -5), ("harp", w(5), -9), ("munch", w(5, -1) - .5, -5), ("poploud", w(6), -8), ("pop", w(6) + .4, -5), ("pop", w(6) + .7, -5), ("coins", w(6, -1) - .3, -3),
             ("coins", w(7), -10), ("boing", w(8), -8), ("lampson", w(9), -5), ("blower", w(9, -1), -6), ("yearsrun", w(10), -6), ("snore", w(10, -1), -6), ("sandrun", e(10) + .1, -3), ("ding", e(10) + 1.4, -4), ("alarm", w(11) - .1, -11), ("whoosh", w(11, -1), -3)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "C-LMC-LLLC-MLM"),
            [("alarm", .0, -10), ("maskbreath", .3, -2), ("alarm", 1.3, -11), ("brakes", w(0, 1), -7), ("creep", w(0, -1), -8), ("lowkey", w(1), -8), ("camera", w(1, -2), -6), ("camera", w(1, -1) + .3, -6), ("squeak", w(2), -9), ("sting", w(2, -1), -7), ("slime", w(3), -5), ("deephum", w(3, 2), -7), ("lidslam", w(3, 6) if len(T.lines[3]["words"]) > 8 else w(3, -3), -7), ("chains", w(3, 7) if len(T.lines[3]["words"]) > 8 else w(3, -2), -6), ("till", w(3, -1), -9), ("wash", e(3) + .1, -6), ("alarm", e(3) + .6, -15), ("lonely", w(4), -10), ("tinybell", w(5), -8), ("harp", w(6, -1), -7),
             ("paper", e(6) + .3, 0), ("paper", e(6) + .8, -2), ("lidslam", w(7) - 1.3, 0), ("wind", w(7) - .8, -7), ("slime", w(7), -9), ("fanfare", w(8), -10), ("hammer", w(8, -1), -6), ("wind", w(9), -5), ("birdsong", w(9, 1), -8), ("wind", w(10), -7), ("harp", w(10, -1), -7)])


def s15(T):
    w, e = T.w, T.we
    d = w(8) - e(7)
    return (moves(T, "LMLMC-LMC-C-C-"),
            [("crickets", .0, -3), ("crickets", w(0), -11), ("harp", w(0, -1), -9), ("creep", w(1), -8), ("tinyfeet", w(1, -1), -6), ("whoosh", w(2) + .2, -7), ("deephum", w(2, 3), -8), ("drill", w(2, -3), -15), ("lampson", w(2, -1), -9), ("coins", w(3), -7), ("boing", w(3, -1), -9), ("whistle", w(4, -1), -14), ("jingle", w(5), -8), ("groan", w(5, 5), -7), ("creep", w(5, -1), -7), ("quill", w(6, 1), -6), ("giantstar", w(6, 4), -2), ("starout", w(6, -2) - .5, -1), ("echo", w(7, 1), -9), ("rustle", w(7, -1), -7),
             ("tock", e(7) + .1 + d * .13, 1), ("tock", e(7) + .1 + d * .35, 1), ("tock", e(7) + .1 + d * .57, 2), ("tock", w(8, -1), -5), ("lowkey", w(9), -8), ("tock", w(9, -1), -7), ("lidcreak", e(9) + .2, -3), ("feelers", e(9) + .8, -2), ("crickets", e(9) + .3, -10), ("tock", T.dur - .5, -4)])


SCENES = {f"Z{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
