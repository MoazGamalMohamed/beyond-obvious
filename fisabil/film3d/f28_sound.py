"""Story sounds of film 28, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A dripping tap and a death certificate, a heap of fish, a car window that goes down very fast, three doors that say no, an orchestra of flies, a clock that holds its breath, stone doors, empty
frames, paste and posters, a boot on a line, a telephone in a dark house, two propellers, a small drum, a hatch and a ping, golden eyes, an electric hum, a match under water, a stamp, a pot on a cold stove.
The rest comes from films 5 to 27."""
import numpy as np
import sfx as FX
import f27_sound                                                   # registers the sounds of films 5 to 27 as well
from f27_sound import _noise, _add, _env, _blip, _t, _wood, moves

SR = FX.SR
R = np.random.default_rng(28000)
sin, pi = np.sin, np.pi


def _z(d):
    return np.zeros(int(d * SR))


def _hit(d, lo, hi, q):
    u = _t(d)
    return _noise(len(u), lo, hi) * np.exp(-u * q) * np.minimum(1, u / .002)


def tapslap():
    """Drip, drip, a splash, and a wet paper on wood."""
    x = _z(3.0)
    for s in (.02, .55):
        _add(x, s, _blip(700, 1500, .05), .5)
    _add(x, 1.05, _hit(.6, 250, 1700, 6), .8)
    for i in range(8):
        _add(x, 1.15 + .06 * i, _blip(R.uniform(350, 800), R.uniform(700, 1400), .05), .25)
    _add(x, 2.0, _hit(.22, 120, 1300, 22) + .8 * _wood(.22, .8)[:len(_t(.22))], .9)
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .3)


def fishheap():
    """A heap of wet fish slides and settles."""
    x = _z(2.8)
    for i in range(26):
        s = 2.2 * R.random() ** .8
        _add(x, s, _hit(.14, 150, 1200, 26) + .4 * sin(2 * pi * R.uniform(80, 150) * _t(.14)) * np.exp(-_t(.14) * 26), R.uniform(.25, .8) * (1 - .25 * s))
    t = _t(2.8)
    x += .25 * _noise(len(t), 250, 1300) * np.interp(t, (0, .3, 1.6, 2.8), (0, 1, .5, 0))
    return FX._norm(np.tanh(x)) * _env(len(x), .02, .4)


def fastwindow():
    """The meter ticks; a car window is wound down very fast."""
    x = _z(2.6)
    for i in range(5):
        _add(x, .02 + .22 * i, _wood(.016, 2.8), .4)
    for i in range(11):
        _add(x, 1.15 + .075 * i, _wood(.03, 1.5 + .3 * (i % 2)), .5)
    u = _t(.9)
    f = np.interp(u, (0, .9), (420, 250)) * (1 + .06 * sin(2 * pi * 13 * u))
    _add(x, 1.15, FX._lp(np.tanh(1.5 * sin(2 * pi * np.cumsum(f) / SR)), 1500) * np.hanning(len(u)), .3)
    _add(x, 2.05, _wood(.10, .7), .8)
    return FX._norm(x) * _env(len(x), .002, .2)


def threedoors():
    """Knock knock, door; knock knock, door; knock knock, door. Each door is quicker than the last."""
    x = _z(3.6)
    s = .03
    for g in (.30, .24, .18):
        for j in range(2):
            _add(x, s, _wood(.07, 1.05), .8)
            s += .16
        s += g
        u = _t(.32)
        f = np.interp(u, (0, .32), (300, 390))
        _add(x, s, FX._lp(np.tanh(sin(2 * pi * np.cumsum(f) / SR)), 1400) * np.hanning(len(u)) * (.5 + .5 * (sin(2 * pi * 23 * u) > 0)), .28)
        s += .30
        _add(x, s, _wood(.16, .55), 1.)
        s += .22
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .3)


def flyband():
    """One fly arrives; then its friends; then they agree on a chord."""
    d = 3.8
    t = _t(d)
    x = _z(d)
    for i, (f, s) in enumerate(((196, 0), (247, .9), (294, 1.3), (392, 1.7))):
        w = np.interp(t, (0, s, s + .25, d - .3, d), (0, 0, 1, 1, 0))
        loose = np.interp(t, (0, 2.0, 2.5), (1, 1, 0))
        ff = f * (1 + loose * (.10 * sin(2 * pi * (1.3 + .4 * i) * t + i) + .05 * sin(2 * pi * 5.3 * t + 2 * i)) + .004 * sin(2 * pi * 5 * t))
        p = 2 * pi * np.cumsum(ff) / SR
        beat = np.where(t > 2.4, .35 + .65 * (np.sin(2 * pi * 2.6 * t) > 0), 1)
        x += FX._lp(np.tanh(2 * (sin(p) + .5 * sin(2 * p))), 1500) * w * FX._lp(beat, 40) * (.55 if i else .7)
    return FX._norm(x) * _env(len(x), .05, .3)


def letterstop():
    """A letter opener through paper; a clock: tick, tock, tick... nothing."""
    x = _z(3.2)
    u = _t(.55)
    _add(x, .02, _noise(len(u), 700, 2600) * np.interp(u, (0, .1, .5, .55), (0, .6, 1, 0)) * (.6 + .4 * sin(2 * pi * 31 * u)), .5)
    for i, s in enumerate((.85, 1.35, 1.85)):
        _add(x, s, _wood(.03, (2.2, 1.7)[i % 2]), .7)
    u = _t(.9)
    _add(x, 2.3, sin(2 * pi * np.interp(u, (0, .9), (62, 40)) * u) * np.exp(-u * 4), .9)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .4)


def stonedoors():
    """A torch clicks; two doors of stone; one drop falls."""
    x = _z(3.8)
    _add(x, .04, _wood(.02, 3.), .6)
    u = _t(2.0)
    _add(x, .5, FX._lp(_noise(len(u), 40, 420), 420) * np.hanning(len(u)) * (.6 + .4 * np.abs(sin(2 * pi * 6.5 * u + 2 * sin(5 * u)))), 1.)
    _add(x, 2.35, sin(2 * pi * np.interp(_t(.5), (0, .5), (75, 38)) * _t(.5)) * np.exp(-_t(.5) * 7), 1.)
    for j in range(4):
        _add(x, 2.95 + .16 * j, _blip(820, 1500, .06), .5 * .45 ** j)
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .4)


def emptyframes():
    """Empty frames, one after the other: tap ... tap ... tap, each lower and further away."""
    x = _z(2.8)
    for i in range(6):
        _add(x, .03 + .40 * i, _wood(.06, 1.5 - .14 * i), .8 * .80 ** i)
        u = _t(.7)
        _add(x, .03 + .40 * i, sin(2 * pi * (330 * .89 ** i) * u) * np.exp(-u * 5), .16 * .85 ** i)
    return FX._norm(x) * _env(len(x), .002, .5)


def pasteup():
    """Brush, brush, slap: a poster. Brush, slap. Brush, slap."""
    x = _z(3.2)
    s = .02
    for n in (2, 1, 1):
        for j in range(n):
            u = _t(.26)
            _add(x, s, _noise(len(u), 300, 1500) * np.hanning(len(u)), .6)
            s += .27
        _add(x, s, _hit(.16, 150, 1500, 28) + .5 * _wood(.16, .9)[:len(_t(.16))], .9)
        s += .38
    return FX._norm(np.tanh(x)) * _env(len(x), .005, .3)


def bootline():
    """A reel; a splash; something heavy comes up, drips, squeaks."""
    x = _z(3.4)
    s, g = .02, .055
    while s < 1.1:
        _add(x, s, _wood(.012, 3.1), .35)
        s += g
        g *= .985
    _add(x, 1.2, _hit(.7, 220, 1700, 6), .9)
    for i in range(12):
        _add(x, 1.5 + .11 * i, _blip(R.uniform(500, 900), R.uniform(900, 1500), .05), .22)
    u = _t(.32)
    f = 620 + 260 * sin(2 * pi * 3.1 * u)
    _add(x, 2.75, FX._lp(sin(2 * pi * np.cumsum(f) / SR), 1800) * np.hanning(len(u)), .5)
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .3)


def darkphone():
    """A dial runs back; far away, in a dark house, a telephone rings."""
    x = _z(4.0)
    for i in range(9):
        _add(x, .02 + .075 * i, _wood(.014, 2.6), .4)
    for s in (1.1, 1.5, 2.6, 3.0):
        u = _t(.38)
        y = (sin(2 * pi * 620 * u) + .7 * sin(2 * pi * 790 * u)) * (.5 + .5 * np.sign(sin(2 * pi * 21 * u))) * np.interp(u, (0, .02, .3, .38), (0, 1, .8, 0))
        y = FX._lp(y, 1500)
        _add(x, s, y, .5)
        _add(x, s + .09, y, .18)
        _add(x, s + .21, y, .09)
    return FX._norm(x) * _env(len(x), .002, .5)


def twinprops():
    """Two propellers that are nearly, not quite, in step."""
    d = 4.0
    t = _t(d)
    k = np.interp(t, (0, 1.1, d), (.45, 1, 1))
    x = np.zeros(len(t))
    for f in (47, 49.3):
        p = 2 * pi * np.cumsum(f * k) / SR
        x += np.tanh(2 * (sin(p) + .7 * sin(2 * p) + .4 * sin(3 * p + .5)))
    x = FX._lp(x, 700) + .35 * _noise(len(t), 150, 800) * (.6 + .4 * sin(2 * pi * np.cumsum(48 * k) / SR))
    return FX._norm(x * np.interp(t, (0, .5, 3.2, d), (.1, 1, .8, 0))) * _env(len(x), .05, .5)


def threebrakes():
    """Wheels touch; brakes; brakes; brakes; a very small bump."""
    x = _z(3.6)
    _add(x, .03, _hit(.3, 80, 700, 14), .9)
    for i, (s, n) in enumerate(((.35, .55), (1.05, .55), (1.75, .95))):
        u = _t(n)
        f = np.interp(u, (0, n), (880 - 90 * i, 640 - 90 * i)) * (1 + .02 * sin(2 * pi * 29 * u))
        _add(x, s, FX._lp(np.tanh(1.4 * sin(2 * pi * np.cumsum(f) / SR)), 1800) * np.hanning(len(u)), .35)
        _add(x, s, _noise(len(u), 150, 900) * np.hanning(len(u)), .5)
    _add(x, 2.85, _wood(.14, .6), .9)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .4)


def beachdrum():
    """A small drum on a beach; a net is shaken out."""
    x = _z(3.4)
    for i, (s, k, f) in enumerate(((0, 1, 105), (.30, .5, 160), (.45, .5, 160), (.60, .9, 105), (.90, .5, 160), (1.2, 1, 105), (1.5, .5, 160), (1.65, .5, 160), (1.8, .9, 105))):
        u = _t(.28)
        _add(x, s + .02, sin(2 * pi * np.interp(u, (0, .28), (f * 1.25, f)) * u) * np.exp(-u * 15) + .15 * _hit(.28, 300, 1500, 45), k)
    for s in (2.25, 2.6):
        u = _t(.4)
        _add(x, s, _noise(len(u), 300, 1700) * np.hanning(len(u)), .4)
        for j in range(5):
            _add(x, s + .06 * j, _wood(.012, 2.5), .15)
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .4)


def hatchping():
    """A hatch closes; the water takes over; ping ... ping."""
    d = 4.2
    t = _t(d)
    x = .35 * FX._lp(_noise(len(t), 40, 500), 420) * np.interp(t, (0, .5, 1.5, 3.4, d), (0, .3, 1, .8, 0))
    _add(x, .03, _wood(.22, .5), 1.)
    _add(x, .25, _wood(.03, 2.4), .4)
    for s, k in ((1.6, .6), (2.9, .4)):
        u = _t(1.25)
        _add(x, s, sin(2 * pi * 740 * u) * np.exp(-u * 3.2) * np.minimum(1, u / .006), k)
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .6)


def goldeyes():
    """Two, four, eight, sixteen: soft bells that open in the dark."""
    x = _z(3.6)
    scale = (293.7, 370, 440, 554.4, 587.3, 740, 880)
    s = .02
    for n in (2, 4, 8, 16):
        for j in range(n):
            f = scale[int(R.integers(0, 7))]
            u = _t(1.0)
            _add(x, s + R.uniform(0, .45), (sin(2 * pi * f * u) + .25 * sin(4 * pi * f * u)) * np.exp(-u * 5) * np.minimum(1, u / .01), .7 / n ** .5)
        s += .62
    return FX._norm(x) * _env(len(x), .002, .6)


def fishhum():
    """A slow turn in dark water; a small electric hum that asks a question."""
    d = 3.4
    t = _t(d)
    x = .5 * FX._lp(_noise(len(t), 60, 700), 600) * (np.interp(t, (0, .7, 1.7, d), (0, 1, .3, 0)))
    f = np.interp(t, (0, 1.4, 2.6, d), (110, 110, 118, 165))
    p = 2 * pi * np.cumsum(f) / SR
    x += FX._lp(np.tanh(1.8 * (sin(p) + .4 * sin(3 * p))), 1000) * (.6 + .4 * sin(2 * pi * 9 * t)) * np.interp(t, (0, 1.1, 1.6, 3.1, d), (0, 0, .6, .7, 0))
    return FX._norm(x) * _env(len(x), .02, .3)


def watermatch():
    """A match, under water, somehow: scratch, fsss, a bubble; many small flames, one after the other."""
    x = _z(3.6)
    u = _t(.3)
    _add(x, .03, _noise(len(u), 500, 2200) * np.interp(u, (0, .25, .3), (.3, 1, 0)), .5)
    u = _t(.8)
    _add(x, .33, _noise(len(u), 300, 1900) * np.exp(-u * 4), .6)
    for i in range(3):
        _add(x, .75 + .12 * i, _blip(300 + 80 * i, 700 + 90 * i, .07), .45)
    for i in range(12):
        u = _t(.12)
        _add(x, 1.4 + .15 * i, _noise(len(u), 250, 1300) * np.hanning(len(u)), .35)
        v = _t(.35)
        _add(x, 1.4 + .15 * i, sin(2 * pi * 392 * 2 ** ((0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 24)[i] / 12 * .6) * v) * np.exp(-v * 9), .20)
    return FX._norm(x) * _env(len(x), .003, .4)


def tearstamp():
    """An old certificate tears in two; a stamp: bang."""
    x = _z(2.6)
    u = _t(1.1)
    _add(x, .03, _noise(len(u), 500, 2400) * np.interp(u, (0, .2, .9, 1.1), (.2, .6, 1, 0)) * (.45 + .55 * (R.random(len(u) // 400 + 1).repeat(400)[:len(u)])), .7)
    _add(x, 1.75, _wood(.25, .55), 1.)
    v = _t(.35)
    _add(x, 1.75, sin(2 * pi * np.interp(v, (0, .35), (110, 55)) * v) * np.exp(-v * 11), 1.)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .3)


def coldpot():
    """A pot begins to bubble; the lid starts to dance. The gas is off."""
    d = 4.0
    t = _t(d)
    x = .18 * FX._lp(_noise(len(t), 60, 500), 450) * np.interp(t, (0, 3.2, d), (0, 1, .5))
    s = .15
    while s < d - .2:
        k = s / d
        _add(x, s, _blip(R.uniform(140, 260), R.uniform(300, 520), .07), .3 + .4 * k)
        if k > .42 and R.random() < .6:
            _add(x, s + .03, sum(a * sin(2 * pi * f * _t(.16)) * np.exp(-_t(.16) * 26) for f, a in ((610, 1), (985, .5), (1490, .2))), .35)
        s += .30 - .22 * k + .05 * R.random()
    return FX._norm(np.tanh(x)) * _env(len(x), .05, .4)


NEW = dict(tapslap=tapslap, fishheap=fishheap, fastwindow=fastwindow, threedoors=threedoors, flyband=flyband, letterstop=letterstop, stonedoors=stonedoors, emptyframes=emptyframes, pasteup=pasteup, bootline=bootline,
           darkphone=darkphone, twinprops=twinprops, threebrakes=threebrakes, beachdrum=beachdrum, hatchping=hatchping, goldeyes=goldeyes, fishhum=fishhum, watermatch=watermatch, tearstamp=tearstamp, coldpot=coldpot)
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLM"),
            [("tapslap", .05, 0), ("bubble", g(0, .5), -7), ("clock", w(1), -9), ("splash", w(2, 1), -8), ("unroll", w(3), -6), ("yearsrun", g(3, .5), -8), ("boing", w(4), -7), ("rewind", w(5), -8), ("stonebreak", g(5, .6), -8), ("splash", w(6), -8), ("boing", w(6, -1), -7), ("waves", w(7), -8), ("squeak", w(8), -8), ("whoosh", e(8) - .3, -8)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLC-"),
            [("gulls", .0, -3), ("fishheap", .8, 0), ("waves", w(0), -10), ("yearsrun", g(0, .6), -10), ("sizzle", w(1, 1), -7), ("doorknock", w(2), -10), ("tinyfeet", g(2, .55), -8), ("squish", w(3), -6), ("ring", w(4), -9), ("gulls", g(4, .6), -11), ("squeak", w(5), -8), ("fishheap", e(5) - .1, -6), ("aurora", w(6), -9), ("pop", w(7), -7), ("boing", w(7, -1), -7), ("tapezip", w(8), -7), ("crickets", g(8, .6), -9)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLM"),
            [("badhorn", .02, -4), ("fastwindow", .7, 1), ("brakes", w(0), -8), ("engines", w(1), -12), ("squish", w(1, -1), -6), ("boing", w(2), -7), ("munch", w(2, -1), -7), ("bong", w(3), -8), ("coins", g(3, .7), -8), ("sniff", w(4), -7), ("ding", w(4, -1), -7), ("whoosh", w(5) - .3, -5), ("badhorn", e(5) - .1, -5), ("squeak", w(6), -8), ("sting", w(7, -1) - .2, -8), ("scream", w(8), -9), ("brakes", w(8, 1), -8), ("coins", w(8, -1), -7)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLML"),
            [("threedoors", .02, 2), ("lidslam", w(0, -1), -7), ("boing", w(1), -7), ("tinyfeet", g(1, .5), -8), ("icepop", w(2), -8), ("clock", w(2, -1) - .2, -9), ("shrink", w(3, -1), -7), ("doorknock", w(4), -7), ("lidslam", e(4) - .1, -4), ("sting", w(5), -9), ("frostcreep", w(6), -9), ("doorknock", g(6, .5), -7), ("squeak", w(7), -8), ("stampno", w(8, 1), -6), ("stampno", g(8, .55), -4), ("stampno", w(8, -1), -2), ("lonely", w(9), -9), ("tapslap", g(9, .5), -9)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMC-L"),
            [("flyband", .05, 0), ("tapezip", w(0, 1), -7), ("rustle", g(0, .5), -6), ("lidcreak", w(1) - .2, -7), ("boing", w(1, -1), -8), ("quill", w(2), -6), ("paper", g(2, .7), -7), ("fanfare", w(3, -1), -9), ("duck", w(4, 1), -5), ("duck", w(5), -5), ("duck", w(5, -1), -3), ("rewind", w(6), -8), ("wind", g(6, .6), -8), ("creep", w(7), -7), ("flyband", w(7, -1) - .1, -3), ("lidcreak", w(8), -8), ("bong", w(8, -1), -8)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLMC"),
            [("letterstop", .02, 1), ("tock", w(0, 1), -8), ("sting", w(1), -8), ("stonedoors", w(2), -9), ("aurora", g(2, .6), -10), ("groan", w(3), -8), ("boing", w(3, -1), -7), ("morse", w(4), -5), ("morse", g(4, .5), -7), ("squeak", w(5), -8), ("crickets", w(6), -5), ("lidslam", w(7), -6), ("pansfall", w(7, -1), -8), ("gulls", w(8), -8), ("splash", w(8, -1), -5), ("waves", w(9), -8), ("bubble", w(9, -1), -7)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLC-"),
            [("stonedoors", .02, 1), ("onedrop", w(0), -5), ("echo", w(0, -1), -9), ("stonebreak", w(1), -9), ("boing", w(1, -1), -8), ("waves", w(2), -9), ("smallroar", g(2, .65), -5), ("squeak", w(3), -8), ("growup", w(4), -6), ("brakes", w(5), -8), ("badhorn", w(5, -1), -7), ("yearsrun", w(6), -7), ("hush", w(6, -1), -5), ("emptyframes", w(7), -4), ("lidslam", w(7, -1), -6), ("lidcreak", w(8) - .2, -6), ("harp", w(8, -1), -7)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLC-"),
            [("pasteup", .02, 0), ("coo", w(0), -8), ("squeak", w(0, -1), -8), ("lonely", w(1), -9), ("aurora", g(1, .5), -10), ("pasteup", w(2), -6), ("fanfare", w(3), -9), ("coins", w(3, -1) - .1, -5), ("swing", w(4, -1), -5), ("bootline", w(5) - 1.2, -1), ("duck", w(5, 2), -4), ("rewind", w(6), -8), ("yearsrun", w(6, -1) - .2, -8), ("growup", w(7), -8), ("boing", w(7, -1), -8), ("rainfall", w(8), -11), ("ring", w(8, -1) - .1, -4)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLC-ML"),
            [("ring", .02, -6), ("morse", .5, -5), ("gulls", w(0), -10), ("tinyfeet", w(1), -7), ("engines", w(1, -1), -11), ("lidslam", w(2), -7), ("flyband", w(2, -1) - .3, -9), ("squeak", w(3), -8), ("bells", w(4), -9), ("sting", w(5), -8), ("boing", w(5, -1), -5), ("bells", w(6), -8), ("darkphone", w(6, 2), -2), ("yawn", w(7), -8), ("sleepbreath", g(7, .4), -8), ("aurora", w(8), -9), ("twinprops", w(8, -1) - .1, -4)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLC-LMLM"),
            [("twinprops", .02, 1), ("ding", w(0), -8), ("boing", w(0, -1), -7), ("twinprops", w(1), -11), ("crickets", w(1, -1), -6), ("laugh", w(2), -7), ("threebrakes", w(3) - 2.2, -1), ("tinyfeet", w(3, 1), -7), ("squeak", w(4), -8), ("lidcreak", w(5) - .1, -5), ("onedrop", w(5, -2), -5), ("lonely", g(5, .7), -9), ("sniff", w(6), -7), ("waves", w(7), -8), ("onedrop", w(8), -5), ("slurp", w(8, -1), -7), ("bong", w(9), -9), ("bubble", w(9, -1), -5), ("splash", w(10), -6)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMC-LML"),
            [("waves", .0, -5), ("beachdrum", .05, 0), ("fanfare", w(0), -9), ("laugh", w(1, -1) - .2, -5), ("coo", w(2), -8), ("sting", w(3), -8), ("harp", w(3, -1), -7), ("boing", w(4), -7), ("squeak", w(4, -1), -8), ("splash", w(5), -5), ("swing", w(5, -1), -7), ("compassfan", w(6), -7), ("paper", w(6, -1), -7), ("lonely", w(7), -9), ("aurora", g(7, .5), -9), ("bubble", w(8), -6), ("ding", w(8, -1), -6)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLC"),
            [("hatchping", .02, 1), ("bubble", w(0), -8), ("soundring", w(0, -1), -8), ("tock", w(1), -8), ("groan", g(1, .5), -8), ("lampson", w(1, -1), -6), ("deephum", w(2), -8), ("sting", w(2, -1), -7), ("goldeyes", e(2) - .1, 0), ("boing", w(3), -8), ("goldeyes", w(4), -9), ("hush", w(4, -1), -7), ("cloudbonk", w(5), -7), ("clothfall", w(5, -1), -7), ("stamp", w(6), -7), ("pop", w(6, -1), -7), ("yawn", w(7), -8), ("wind", w(8), -8), ("whoosh", w(8, -1), -6)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMC-LMLM"),
            [("fishhum", .02, 1), ("boing", w(0), -7), ("squeak", w(0, -1), -8), ("sandrun", w(1), -7), ("coins", w(2, -1), -5), ("fishhum", w(3), -6), ("buzz", g(3, .5), -10), ("sting", w(4), -8), ("spark", w(4, -1), -6), ("lidcreak", w(5), -7), ("tinybell", w(5, 2), -3), ("tinybell", g(5, .7), -6), ("echo", w(6), -8), ("ding", w(6, -1), -8), ("slipslop", w(7), -7), ("tinyfeet", w(7, -1), -8), ("tinyfeet", w(8), -7), ("splash", w(8, -1), -8), ("harp", w(9), -8), ("hammer", w(9, -1), -12)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMC-LC"),
            [("watermatch", .02, 1), ("tick", w(0), -9), ("yearsrun", w(1), -8), ("goldeyes", w(1, -1), -8), ("fanfare", w(2, -1), -8), ("candlesout", e(2), -8), ("hush", w(3), -7), ("bubble", w(3, -1), -7), ("tinyfeet", w(4), -8), ("bubble", w(4, -1), -8), ("groan", w(5), -8), ("clothfall", w(5, -1), -7), ("lonely", w(6), -9), ("swing", g(6, .6), -8), ("paper", w(7), -7), ("wail", w(7, -1), -12), ("boom", w(8), -8), ("waves", w(8, -1), -8), ("pfff", e(8) + .05, -4), ("watermatch", w(9) - .2, -5)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLC-LC-"),
            [("tearstamp", .02, 1), ("stamp", g(0, .66), -2), ("stamp", g(0, .80), -1), ("stamp", g(0, .94), 0), ("pansfall", e(0) + .05, -9), ("splash", w(1, -1) - .1, -6), ("stamp", e(1), -6), ("bubble", w(2), -7), ("slurp", w(2, -1), -6), ("creep", w(3), -9), ("harp", w(3, -1), -8), ("tinyfeet", w(4), -8), ("duck", w(4, -1), -3), ("ding", w(5), -8), ("ember", g(5, .42), -4), ("deephum", g(5, .6), -7), ("boing", w(6), -7), ("echo", w(6, -1), -7), ("hush", w(7), -5), ("coldpot", e(7) + .15, 1), ("squeak", w(8), -9), ("coldpot", w(8, 1), -8), ("lidslam", e(8) - .1, -4)])


SCENES = {f"c{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
