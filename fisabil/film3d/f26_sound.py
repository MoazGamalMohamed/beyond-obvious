"""Story sounds of film 26, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A neighbour who hums one note for nine days: a glass that trembles, needles that scratch and then swing together, thirty telephones, a flat on springs, a pot out of time, an organ of ice, a very small roar, threads that whirr over a globe,
a door on one hinge, a mountain that falls, a wall of green water, a calm engine, soup from rim to rim, a wave that plays table tennis, a safe, a computer that learns to hum, a ping in space, a belly, wings, a long bill on the glass.
The rest comes from films 5 to 25."""
import numpy as np
import sfx as FX
import f25_sound                                                   # registers the sounds of films 5 to 25 as well
from f25_sound import _noise, _add, _env, _blip, _t, _wood, moves

SR = FX.SR
R = np.random.default_rng(26000)
sin, pi = np.sin, np.pi


def _hum(d, f=65.4, beat=.45, k=1.):
    """The neighbour: one warm low note with soft overtones that swells and sinks, swells and sinks."""
    t = _t(d)
    s = .55 + .45 * sin(2 * pi * beat * t - 1.2)
    x = sum(a * sin(2 * pi * f * m * t + p) for m, a, p in ((1, 1., 0), (2, .8, .4), (3, .45, 1.), (4, .22, 2.), (5, .08, .3)))
    return k * x * s


def neighbour():
    x = _hum(3.6)
    return FX._norm(x) * _env(len(x), .5, 1.1)


def glasshum():
    """The hum, and a glass that gives it away: a fine shiver of glass and little drops of tone."""
    d = 3.0
    x = .8 * _hum(d)
    t = _t(d)
    x += .16 * sin(2 * pi * 1318 * t + 1.5 * sin(2 * pi * 23 * t)) * (.5 + .5 * sin(2 * pi * .45 * t - 1.2)) ** 2
    for i in range(9):
        _add(x, .25 + .28 * i, _blip(900 + 60 * (i % 3), 1150 + 60 * (i % 3), .05), .12)
    return FX._norm(x) * _env(len(x), .35, .8)


def needles():
    """A hundred needles scratch on paper."""
    d = 3.2
    x = np.zeros(int(d * SR))
    for i in range(16):
        s = R.uniform(0, 2.4)
        n = int(R.uniform(.25, .7) * SR)
        u = np.arange(n) / SR
        c = R.uniform(700, 1500)
        _add(x, s, _noise(n, c, c + 900) * (.35 + .65 * np.abs(sin(2 * pi * R.uniform(5, 13) * u))) * np.hanning(n), R.uniform(.25, .6))
    return FX._norm(x) * _env(len(x), .15, .4)


def needlesync():
    """The scratching thins out; all of them swing to one slow beat."""
    d = 3.6
    t = _t(d)
    a = np.interp(t, (0, .9, 1.6), (.8, .5, 0))
    x = _noise(len(t), 700, 2000) * a * (.3 + .7 * np.abs(sin(2 * pi * 11 * t)))
    b = np.interp(t, (0, .9, 1.8), (0, .3, 1))
    x += .8 * _noise(len(t), 420, 1300) * b * np.abs(sin(2 * pi * .85 * t)) ** 1.5 + .35 * _hum(d) * b
    for s in (1.18, 1.77, 2.36, 2.95):
        _add(x, s, _wood(.05, 2.0), .25)
    return FX._norm(x) * _env(len(x), .05, .5)


def phones():
    """One telephone, five, thirty."""
    d = 3.0
    x = np.zeros(int(d * SR))

    def bell(f, n):
        u = _t(n)
        g = (sin(2 * pi * 19 * u) > -.2) * np.minimum(1, u / .01) * np.minimum(1, (n - u) / .06)
        return FX._lp((sin(2 * pi * f * u) + .5 * sin(2 * pi * f * 1.5 * u) + .2 * sin(2 * pi * f * 2.76 * u)) * g, 2600)
    _add(x, 0, bell(880, .55), .8)
    for i in range(4):
        _add(x, .60 + .09 * i, bell((740, 932, 1047, 830)[i], .6), .4)
    for i in range(14):
        _add(x, 1.25 + .05 * i, bell(R.uniform(620, 1250), min(1.6, d - 1.3 - .05 * i)), .17)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .4)


def _spring(f0, d=.7):
    u = _t(d)
    f = f0 * (1 + .45 * np.exp(-u * 5) * sin(2 * pi * 17 * u))
    return sin(2 * pi * np.cumsum(f) / SR) * np.exp(-u * 5.5)


def flatjump():
    """The whole flat jumps: floor, furniture, cups, all at once; springs; one cup rolls, and silence."""
    d = 3.0
    x = np.zeros(int(d * SR))
    for s, g in ((0, 1), (.38, .7), (.68, .45)):
        u = _t(.4)
        _add(x, s, (sin(2 * pi * 62 * u) + .5 * sin(2 * pi * 118 * u)) * np.exp(-u * 13) + .5 * _noise(len(u), 90, 700) * np.exp(-u * 24), g)
        for i in range(5):
            _add(x, s + R.uniform(0, .10), _spring(R.uniform(150, 420), .6), .22 * g)
            _add(x, s + R.uniform(.0, .16), _blip(R.uniform(1200, 1900), R.uniform(1100, 1500), .05), .16 * g)
    u = _t(1.6)
    x2 = _noise(len(u), 500, 1500) * np.abs(sin(2 * pi * np.cumsum(np.interp(u, (0, 1.6), (7, 2.5))) / SR)) * np.interp(u, (0, .15, 1.2, 1.6), (0, .5, .25, 0))
    _add(x, 1.15, x2, .4)
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .4)


def potbeat():
    """A pot that cannot keep time: blub, blub-blub ... blub, a hiss, blub."""
    x = np.zeros(int(2.8 * SR))
    for s, f in ((.0, 150), (.35, 210), (.48, 170), (1.05, 130), (1.18, 240), (1.62, 160), (1.70, 190), (2.2, 140)):
        u = _t(.22)
        fr = f * (1 + 1.6 * (u / .22) ** 2)
        _add(x, s, sin(2 * pi * np.cumsum(fr) / SR) * np.exp(-u * 12) * np.minimum(1, u / .012), R.uniform(.6, 1))
    t = _t(2.8)
    x += .10 * _noise(len(t), 300, 1600) + .3 * _noise(len(t), 900, 2300) * np.exp(-((t - 1.4) / .09) ** 2)
    return FX._norm(x) * _env(len(x), .01, .3)


def iceorgan():
    """An organ of ice: three thin cold chords that wander and never stay."""
    d = 3.4
    x = np.zeros(int(d * SR))
    for k, ch in enumerate(((392, 494, 587), (440, 523, 698), (349, 466, 622))):
        u = _t(1.5)
        g = np.minimum(1, u / .09) * np.minimum(1, (1.5 - u) / .7)
        fl = 1 + .004 * sin(2 * pi * 5.3 * u + k)
        for f in ch:
            p = 2 * pi * np.cumsum(f * fl) / SR
            _add(x, .95 * k, (sin(p) + .30 * sin(2 * p) + .10 * sin(4 * p)) * g, .35)
        _add(x, .95 * k, _noise(len(u), 900, 2100) * g, .05)
    return FX._norm(x) * _env(len(x), .02, .7)


def smallroar():
    """The monster: a roar the size of a tea pot, and a hiccup of steam."""
    d = 1.3
    t = _t(d)
    f = np.interp(t, (0, .15, .7, d), (300, 520, 410, 250)) * (1 + .06 * sin(2 * pi * 27 * t))
    p = 2 * pi * np.cumsum(f) / SR
    x = np.tanh(1.6 * (sin(p) + .5 * sin(2 * p + .4))) * np.interp(t, (0, .06, .75, 1.0), (0, .8, .5, 0)) * (.7 + .3 * sin(2 * pi * 31 * t))
    x = FX._lp(x, 1900) + .25 * _noise(len(t), 500, 1900) * np.interp(t, (0, .1, .8, 1.1), (0, .6, .5, 0))
    _add(x, 1.05, _blip(380, 760, .10), .35)
    return FX._norm(x) * _env(len(x), .005, .2)


def threads():
    """Threads whirr across the globe, one after the other, and all pull tight."""
    d = 3.0
    x = np.zeros(int(d * SR))
    for i in range(12):
        u = _t(.34)
        f = np.interp(u, (0, .34), (320 + 40 * i, 760 + 55 * i))
        _add(x, .16 * i, (sin(2 * pi * np.cumsum(f) / SR) * .6 + .5 * _noise(len(u), 600, 1900)) * np.hanning(len(u)), .4)
    for f in (196, 293.7, 392, 587.3):
        u = _t(1.0)
        _add(x, 2.0 + .012 * (f % 5), (sin(2 * pi * f * u) + .4 * sin(4 * pi * f * u)) * np.exp(-u * 4.2) * np.minimum(1, u / .004), .55)
    return FX._norm(x) * _env(len(x), .02, .4)


def onehinge():
    """Wind, and a door that swings on one hinge."""
    d = 3.2
    t = _t(d)
    x = .55 * _noise(len(t), 140, 750) * (.5 + .5 * sin(2 * pi * .5 * t + 1))
    for s, f0, f1 in ((.25, 290, 370), (1.45, 360, 270), (2.45, 300, 390)):
        u = _t(.65)
        f = np.interp(u, (0, .65), (f0, f1)) * (1 + .03 * sin(2 * pi * 22 * u))
        _add(x, s, FX._lp(np.tanh(1.4 * sin(2 * pi * np.cumsum(f) / SR)), 1900) * np.hanning(len(u)) * (.6 + .4 * (sin(2 * pi * 24 * u) > 0)), .42)
    _add(x, 1.32, _wood(.05, .6), .5)
    return FX._norm(x) * _env(len(x), .2, .5)


def oars():
    """Two strokes with the oars, and the answer of the cliffs."""
    d = 3.2
    x = np.zeros(int(d * SR))
    for s in (.05, 1.35):
        u = _t(.7)
        st = _noise(len(u), 250, 1500) * np.interp(u, (0, .08, .35, .7), (0, .8, .5, 0))
        _add(x, s + .12, st, .7)
        _add(x, s, _wood(.10, .7), .55)
        for i in range(4):
            _add(x, s + .75 + .10 * i, _blip(R.uniform(600, 900), R.uniform(900, 1300), .05), .16)
    e = np.zeros_like(x)
    for dl, g in ((.36, .30), (.71, .16)):
        n = int(dl * SR)
        e[n:] += g * x[:-n]
    return FX._norm(x + FX._lp(e, 1200)) * _env(len(x), .01, .5)


def mountainfall():
    """One pebble... tick, tick; then the whole mountain."""
    d = 4.4
    x = np.zeros(int(d * SR))
    for s, g in ((.05, .5), (.28, .4), (.44, .3), (.55, .22)):
        _add(x, s, _wood(.03, 2.4), g)
    t = _t(d - .8)
    g = np.interp(t, (0, .5, 1.4, 2.6, d - .8), (0, .5, 1, .8, 0))
    b = _noise(len(t), 28, 260) * g * 1.0 + .55 * _noise(len(t), 150, 900) * g * (.6 + .4 * sin(2 * pi * 9 * t + 3 * sin(2 * pi * 2.1 * t)))
    b += .5 * sin(2 * pi * 41 * t + 2 * sin(2 * pi * 5 * t)) * g
    _add(x, .8, b, 1.1)
    for i in range(34):
        s = .9 + 2.9 * R.random() ** .8
        u = _t(.25)
        _add(x, s, (sin(2 * pi * R.uniform(60, 170) * u) + .5 * _noise(len(u), 120, 800)) * np.exp(-u * 20), R.uniform(.2, .6))
    return FX._norm(np.tanh(1.1 * x)) * _env(len(x), .002, .8)


def greenwall():
    """The fist hits the fjord; a wall of water stands up, and up, and up."""
    d = 4.2
    t = _t(d)
    x = sin(2 * pi * np.cumsum(np.interp(t, (0, .5), (92, 34))) / SR) * np.exp(-t * 4.5) * 1.2 + _noise(len(t), 60, 500) * np.exp(-t * 7)
    up = np.interp(t, (.25, 1.2, 2.9, 3.6, d), (0, .5, 1, .5, 0))
    for c, w_, g in ((200, 300, .8), (500, 600, .5), (1000, 900, .22)):
        x += g * _noise(len(t), c, c + w_) * up * (.75 + .25 * sin(2 * pi * (2 + c / 400) * t))
    f = np.interp(t, (0, .3, 3.0, d), (60, 70, 210, 215))
    x += .28 * sin(2 * pi * np.cumsum(f) / SR) * up
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .8)


def calmship():
    """A ship's engine, very calm: tuk, tuk, tuk, and water along the hull."""
    d = 3.4
    t = _t(d)
    x = .35 * _noise(len(t), 180, 900) * (.7 + .3 * sin(2 * pi * .6 * t))
    for i in range(12):
        u = _t(.16)
        _add(x, .28 * i, (sin(2 * pi * 78 * u) + .5 * sin(2 * pi * 156 * u)) * np.exp(-u * 24), .8)
    return FX._norm(x) * _env(len(x), .3, .7)


def _slosh(k=1., d=.75):
    u = _t(d)
    f = np.interp(u, (0, d * .5, d), (170, 330, 200)) * k
    x = _noise(len(u), 200, 1100) * np.hanning(len(u)) * .8 + .45 * sin(2 * pi * np.cumsum(f) / SR) * np.hanning(len(u)) ** 2
    for i in range(3):
        _add(x, d * (.45 + .1 * i), _blip(R.uniform(420, 560) * k, R.uniform(700, 900) * k, .05), .22)
    return x


def slipslop():
    """Slip... slop... slip... slop: the soup goes from rim to rim."""
    x = np.zeros(int(3.3 * SR))
    for i in range(4):
        _add(x, .78 * i, _slosh((1.12, .86)[i % 2]), (1, .9, .8, .65)[i])
    return FX._norm(x) * _env(len(x), .01, .3)


def soupstop():
    """The soup is at rest: slip... slop.. ti, ti, and quiet."""
    x = np.zeros(int(2.4 * SR))
    for i, (s, g) in enumerate(((0, .8), (.72, .45), (1.35, .20))):
        _add(x, s, _slosh((1.1, .9, 1.0)[i], .62), g)
    _add(x, 1.95, _blip(1500, 1480, .07), .14)
    return FX._norm(x) * _env(len(x), .01, .3)


def pong():
    """Two mountains play table tennis with a wave: tock, tick, tock, tick, always faster."""
    x = np.zeros(int(3.6 * SR))
    s, i = .02, 0
    while s < 3.3:
        v = _t(.14)
        f = (330, 470)[i % 2]
        _add(x, s, (sin(2 * pi * f * v) + .5 * sin(2 * pi * f * 2.3 * v)) * np.exp(-v * 42) + .25 * _noise(len(v), 300, 1500) * np.exp(-v * 70), 1)
        _add(x, s + .02, _slosh(1.3 if i % 2 else 1.1, .22), .25)
        s += max(.12, .52 * .86 ** i)
        i += 1
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .15)


def safeopen():
    """Click, click, clack, and the heavy door swings."""
    d = 3.0
    x = np.zeros(int(d * SR))
    for a, b, n in ((.05, .42, 9), (.60, 1.05, 12), (1.22, 1.42, 6)):
        for s in np.linspace(a, b, n):
            _add(x, s, _wood(.012, 3.0), .22)
        u = _t(.12)
        _add(x, b + .04, (sin(2 * pi * 620 * u) + .6 * sin(2 * pi * 1130 * u)) * np.exp(-u * 45), .55)
    u = _t(.35)
    _add(x, 1.55, (sin(2 * pi * 105 * u) + .7 * sin(2 * pi * 248 * u) + .3 * sin(2 * pi * 610 * u)) * np.exp(-u * 14), 1.)
    u = _t(1.05)
    f = np.interp(u, (0, 1.05), (120, 185)) * (1 + .03 * sin(2 * pi * 19 * u))
    _add(x, 1.80, FX._lp(np.tanh(1.5 * sin(2 * pi * np.cumsum(f) / SR)), 1300) * np.hanning(len(u)), .55)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .3)


def machinehum():
    """The old computer thinks... thinks... and begins to hum the neighbour's tune in its own small voice."""
    d = 4.0
    x = np.zeros(int(d * SR))
    for i in range(13):
        _add(x, .02 + .115 * i, _blip((523, 659, 587, 784, 440)[(3 * i) % 5], (523, 659, 587, 784, 440)[(3 * i) % 5], .06), .28)
    t = _t(2.4)
    f = 130.8 * (1 + .012 * sin(2 * pi * 5.2 * t))
    p = 2 * pi * np.cumsum(f) / SR
    g = np.interp(t, (0, .5, 1.8, 2.4), (0, 1, .9, 0)) * (.6 + .4 * sin(2 * pi * .9 * t - 1))
    _add(x, 1.55, FX._lp(np.tanh(1.2 * (sin(p) + .5 * sin(3 * p) + .25 * sin(5 * p))), 1500) * g + .5 * _hum(2.4) * g, .8)
    return FX._norm(x) * _env(len(x), .003, .5)


def spaceping():
    """A slow ping in space, twice, with a long tail."""
    x = np.zeros(int(3.6 * SR))
    for s, g in ((.0, 1), (1.3, .7)):
        u = _t(2.2)
        _add(x, s, (sin(2 * pi * 784 * u) + .35 * sin(2 * pi * 1176 * u)) * np.exp(-u * 2.6) * np.minimum(1, u / .012), g)
    n = int(.21 * SR)
    e = np.zeros_like(x)
    e[n:] = .35 * x[:-n]
    return FX._norm(FX._lp(x + e, 2300)) * _env(len(x), .002, .8)


def helmet():
    """A pebble on a soup bowl worn as a helmet."""
    u = _t(1.0)
    x = sum(a * sin(2 * pi * f * u) * np.exp(-u * q) for f, a, q in ((640, 1, 6), (1010, .6, 8), (1590, .3, 12), (2240, .1, 18)))
    _add(x, .30, _wood(.03, 2.2), .25)
    _add(x, .44, _wood(.03, 2.4), .18)
    return FX._norm(x) * _env(len(x), .001, .3)


def fourdrawers():
    """One drawer springs open and hums; a second, a third, a fourth: the same tune."""
    d = 4.0
    x = np.zeros(int(d * SR))
    for i in range(4):
        _add(x, .55 * i, _wood(.12, 1.0 + .15 * i), .8)
        n = d - .55 * i - .12
        h = _hum(n, 65.4 * (1, 2, 1.5, 2)[i], .7) * _env(int(n * SR), .15, .8)[:len(_t(n))]
        _add(x, .55 * i + .1, h, (.42, .22, .22, .16)[i])
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .6)


def bellyhum():
    """The neighbour... no, a belly: a hum that goes up at the end and gurgles."""
    d = 2.6
    t = _t(d)
    f = np.interp(t, (0, 1.2, 1.7, 2.1, d), (74, 80, 130, 95, 70)) * (1 + .05 * sin(2 * pi * 6 * t))
    p = 2 * pi * np.cumsum(f) / SR
    x = (sin(p) + .7 * sin(2 * p) + .4 * sin(3 * p) + .15 * sin(4 * p)) * (.7 + .3 * sin(2 * pi * 13 * t)) * np.interp(t, (0, .3, 2.2, d), (0, 1, .7, 0))
    for i in range(7):
        _add(x, 1.35 + .13 * i, _blip(R.uniform(160, 300), R.uniform(300, 560), .09), .4)
    return FX._norm(x) * _env(len(x), .05, .3)


def wingbeat():
    """Long wings over a long sea."""
    d = 4.2
    t = _t(d)
    x = .35 * _noise(len(t), 160, 800) * (.7 + .3 * sin(2 * pi * .35 * t))
    s = .05
    while s < d - .3:
        u = _t(.26)
        _add(x, s, _noise(len(u), 180, 1000) * np.hanning(len(u)) + .4 * sin(2 * pi * np.interp(u, (0, .26), (120, 70)) * u) * np.hanning(len(u)), .95)
        s += .70
    return FX._norm(x) * _env(len(x), .25, .8)


def billtap():
    """Tap, tap, tap on the window."""
    x = np.zeros(int(1.7 * SR))
    for s in (.0, .34, .68):
        u = _t(.22)
        _add(x, s, (sin(2 * pi * 910 * u) + .6 * sin(2 * pi * 1490 * u) + .25 * sin(2 * pi * 330 * u)) * np.exp(-u * 32) + .2 * _noise(len(u), 500, 2000) * np.exp(-u * 100), 1)
    return FX._norm(x) * _env(len(x), .001, .3)


NEW = dict(neighbour=neighbour, glasshum=glasshum, needles=needles, needlesync=needlesync, phones=phones, flatjump=flatjump, potbeat=potbeat, iceorgan=iceorgan, smallroar=smallroar, threads=threads, onehinge=onehinge, oars=oars, mountainfall=mountainfall,
           greenwall=greenwall, calmship=calmship, slipslop=slipslop, soupstop=soupstop, pong=pong, safeopen=safeopen, machinehum=machinehum, spaceping=spaceping, helmet=helmet, fourdrawers=fourdrawers, bellyhum=bellyhum, wingbeat=wingbeat, billtap=billtap)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    return (moves(T, "C-MLMLMLMLM"),
            [("crickets", .0, -10), ("glasshum", .15, -2), ("flump", max(1.0, w(0) - .85), -4), ("boing", w(0) - .5, -8), ("lidcreak", w(1) - .3, -9), ("tick", w(1, -1), -8), ("neighbour", w(2, 1), -9), ("squeak", w(2, -1), -8), ("clang", w(3) - .2, -11), ("thud", w(4, 2), -6), ("hush", w(4, -1), -9), ("glasshum", w(5) - .1, -7), ("onedrop", w(5, -1), -8), ("squeak", w(6), -7), ("screws", w(7) - .1, 0), ("quill", w(8), -5), ("unroll", w(8, -1), -6), ("neighbour", w(9, 1), -8), ("harp", w(9, -1), -7)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "C-LMLM-MLMLL"),
            [("needles", .05, 0), ("needles", w(0), -11), ("tinybell", w(0, 2), -9), ("quill", w(1), -6), ("fiddle", w(1, -1) - .2, -9), ("tick", w(2), -8), ("needles", w(2, 3), -9), ("paper", w(3), -6), ("sting", w(3, -1), -9), ("needlesync", e(3) + .1, 1), ("needlesync", w(4), -8), ("boing", w(4, -1), -7), ("clock", w(5), -6), ("clock", w(5, 3), -7), ("squeak", w(6), -8), ("yearsrun", w(7) - .1, -9), ("ding", w(7, -1), -7), ("tuning", w(8), -9), ("groan", w(8, -1), -8), ("quill", w(9), -6), ("sting", w(9, -1), -8)])


def s03(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "C-MLMLMC"),
            [("phones", .05, 0), ("squeak", w(0), -8), ("polarwind", g(0, .46), -9), ("tinybell", w(0, -1), -8), ("wind", w(1), -9), ("whirl" if "whirl" in FX.FX else "swing", g(1, .48), -6), ("needlesync", g(1, .55), -8), ("oldalarm", w(2), -11), ("boing", w(2, -1), -8), ("snore", w(3), -7), ("sleepbreath", w(3, -2), -9), ("neighbour", w(4), -6), ("tinybell", w(4, -1), -8), ("tinyfeet", w(5), -6), ("skip", w(5, 3), -8), ("doorknock", w(6) - .1, -5), ("squeak", w(6, -1), -7)])


def s04(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "M-C-MLMLML"),
            [("doorknock", .15, -1), ("lidcreak", w(0) - .5, -6), ("boing", w(0, -1), -8), ("flatjump", e(0) + .1, 1), ("flatjump", w(1) - .1, -8), ("squeak", w(1, -1), -6), ("sleepbreath", w(2, -1) - .1, -8), ("onedrop", w(2, -1) + .3, -8), ("screws", w(3), -5), ("clang", w(3, -1), -8), ("swarm", w(4), -8), ("needles", w(4, 2), -10), ("neighbour", g(4, .58), -4), ("fiddle", w(5), -8), ("plugpop", w(5, -1), -7), ("quill", w(6), -5), ("swing", w(6, -1) - .1, -7), ("lidslam", w(7) - .2, -4), ("flatjump", w(7, 1), -9), ("boing", w(7, -1), -8)])


def s05(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "MLMLMC-MLM"),
            [("potbeat", .1, 0), ("sizzle", w(0), -7), ("furnace", w(1), -10), ("potbeat", w(1, 2), -9), ("whoosh", w(2) - .2, -7), ("splash", w(2, -1), -6), ("potbeat", w(3), -7), ("sneeze", w(3, 1) - .1, -5), ("pansfall", w(3, -1), -9), ("frostcreep", w(4), -7), ("squeak", w(4, -1), -8), ("bells", w(5, 2), -8), ("wind", g(5, .52), -8), ("whistle", w(5, -2), -11), ("iceorgan", e(5) + .1, 0), ("icepop", e(5) + 1.25, -3), ("iceorgan", w(6), -10), ("riser", w(7, -4) - .5, -10), ("smallroar", w(7, -1) - .5, 0), ("smallroar", w(8), -7), ("heart", w(8, -2), -7), ("harp", w(8, -1), -8)])


def s06(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "MLMLMLC-LC"),
            [("deskbell", .1, -2), ("manyfeet", .7, -4), ("lonely", w(0), -10), ("squeak", w(0, -1), -8), ("lidcreak", w(1) - .2, -7), ("cheer", w(1, 1), -9), ("fanfare", w(1, -1), -10), ("coins", w(2), -8), ("snap", w(2, -1), -6), ("pop", w(3), -6), ("pop", w(3, 2), -7), ("bloop", w(3, 4), -7), ("purr" if "purr" in FX.FX else "tinybell", w(4, -1), -5), ("boing", w(4), -8), ("tick", w(5), -7), ("threads", g(5, .55), -5), ("threads", e(5) + .1, 0), ("ding", w(6, -1), -6), ("wind", w(7), -7), ("frostcreep", w(7, 1), -9), ("neighbour", w(8), -5), ("sting", w(8, -1), -7)])


def s07(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "C-LMLMLMLM"),
            [("onehinge", .05, 0), ("squeak", w(0), -7), ("onehinge", w(0, -1), -10), ("tick", w(1), -8), ("wind", w(1, -1), -8), ("twang", w(2), -6), ("sealbark", g(2, .55), -4), ("waves", w(3), -8), ("tape", w(3, -2) - .2, -6), ("drip", w(4), -4), ("drip", w(4, -1), -6), ("waverise", w(5) - .1, -4), ("splash", w(5, -1), -5), ("wind", w(6), -9), ("gulls" if "gulls" in FX.FX else "gull", w(6, -1), -11), ("waves", w(7), -9), ("yearsrun", w(7, 2), -9), ("squeak", w(8), -7), ("toytrain", w(8, 1), -10), ("boing", w(8, -1), -7)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "C-LMC-LMLML"),
            [("oars", .05, 0), ("echo", w(0, -1), -9), ("oars", w(0), -10), ("paper", w(1), -6), ("tick", w(1, 3), -7), ("tick", w(1, -1), -7), ("sting", w(2, -1) - .1, -5), ("squeak", w(2), -7), ("bigong" if False else "deephum", w(3), -7), ("harp", w(3, -1), -10), ("boing", w(4), -8), ("thud", w(4, 3), -7), ("tinyfeet", w(4, -1), -8), ("clothfall", w(5, 2), -7), ("creep", w(5, -1), -9), ("frostcreep", e(5) + .1, -4), ("drip", e(5) + .6, -5), ("groan", e(5) + 1.0, -8), ("drip", w(6), -5), ("onedrop", w(6, -1), -5), ("yearsrun", w(7), -8), ("fizz", w(7, -1), -9), ("crickets" if False else "wind", w(8), -7), ("wood" if False else "stonebreak", w(8, -1) + .2, -8)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "C-MLC-MLMLML"),
            [("mountainfall", .05, 2), ("coins", w(0), -9), ("splash", w(0, -1), -7), ("squeak", w(1), -7), ("duck", w(1, -1), -6), ("riser", w(2) - .2, -8), ("gianthit", w(2, -1) - .1, -3), ("greenwall", e(2) + .05, 2), ("waverise", w(3), -7), ("scream", w(3, -1), -11), ("greenwall", w(4) - .1, -7), ("liftrise", w(4, 2), -9), ("ding", w(4, -1), -6), ("drip", w(5), -4), ("squish", w(5, -1), -5), ("flood", w(6), -8), ("onehinge", w(6, -1) - .5, -10), ("lonely", w(7), -8), ("wind", w(7, 1), -9), ("calmship", w(8, 1), -6), ("horn", w(8, 5), -11), ("clock", w(9), -5), ("heart", w(9, -1), -7)])


def s10(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "MLMLMLC-LM"),
            [("stamp", .15, 0), ("calmship", .7, -8), ("fanfare", w(0), -10), ("sting", w(0, -1), -9), ("pebbles", w(1), -7), ("tick", w(1, 2), -7), ("neighbour", g(1, .5), -5), ("squeak", w(2), -7), ("tuning", w(2, -1), -9), ("calmship", w(3), -4), ("horn", w(3, 2), -10), ("squeak", w(4), -8), ("tick", w(4, -1), -8), ("waves", w(5), -9), ("cricket", w(5, -1), -8), ("gull", e(5) + .15, -3), ("bubble", e(5) + 1.0, 0), ("neighbour", w(6), -5), ("earthbell", w(6, -1), -7), ("creep", w(7), -8), ("neighbour", w(7, 1), -7), ("hush", w(8), -7), ("boing", w(8, -1), -8)])


def s11(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "MLC-MLMLMC"),
            [("tinyfeet", .05, -6), ("spoon", .15, -5), ("slipslop", .5, -5), ("gurgle", w(0), -6), ("spoon", w(0, -1), -7), ("brakes", w(1) - .1, -7), ("slipslop", w(1, 2), -7), ("slipslop", e(1) + .1, 2), ("slipslop", w(2), -7), ("splat" if "splat" in FX.FX else "squish", w(2, -1), -3), ("tick", w(3), -8), ("slipslop", w(3, -2), -5), ("slurp", w(4), -6), ("splash", w(4, -1), -6), ("harp", w(5), -8), ("tape", w(5, 3), -8), ("slipslop", w(6), -4), ("squeak", w(6, -1), -8), ("clock", w(7), -5), ("needlesync", g(7, .62), -3), ("sting", w(8), -7), ("plugpop", w(8, -2) - .1, -5), ("fanfare", w(8, -1), -8)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLC-C"),
            [("soupstop", .1, 1), ("tick", w(0), -8), ("onedrop", w(0, -1), -7), ("waverise", w(1), -7), ("boing", w(1, -1), -7), ("waves", w(2), -9), ("thud", w(2, 2), -5), ("thud", w(2, -1), -5), ("squeak", w(2, 3), -7), ("pong", w(3) - .1, 0), ("machinehum" if False else "tick", w(4), -7), ("eyesuck", w(4, -1), -8), ("boing", w(5), -8), ("squeak", w(5, -1), -7), ("creep", w(6), -8), ("buzz", w(6, 2), -10), ("stamp", w(6, -1), -7), ("creep", w(7), -6), ("tinyfeet", w(7, 2), -7), ("sting", w(7, -1), -8), ("safeopen", e(7) + .1, 2), ("paper", w(8), -5), ("machinehum", w(8, 1), 0), ("tinybell", w(8, -1), -6)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "C-MLC-MLMLM"),
            [("spaceping", .1, 0), ("rustle", w(0), -6), ("paper", w(0, 2), -6), ("squeak", w(0, -1), -8), ("mountainfall", w(1) - .1, -5), ("splash", w(1, -1), -5), ("doorknock", w(2), -5), ("groan", w(2, -1), -9), ("spaceping", w(3), -6), ("whoosh", w(3, 2), -9), ("squeak", w(4), -7), ("boing", w(4, -1), -8), ("slide", w(5, 1), -6), ("ding", w(5, -1), -6), ("skip", w(6), -8), ("squish", w(6, 2), -6), ("slide", w(6, -2), -6), ("squish", w(6, -1), -5), ("paper", w(7), -6), ("slipslop", w(7, -2), -6), ("camera", w(8) + .1, 1), ("cheer", w(8, -1), -10)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "MC-LMLMLML"),
            [("lidslam", .22, 0), ("paper", 1.1, -6), ("lidcreak", 1.2, -7), ("gavel", w(0) - .1, -1), ("chains", w(0, 1), -10), ("slurp", w(0, 3), -7), ("yawn", w(0, -1), -8), ("tick", w(1), -8), ("fourdrawers", w(1, 4), 0), ("whistle", w(2), -9), ("yearsrun", w(2, 2), -8), ("tiptoe" if "tiptoe" in FX.FX else "tinyfeet", w(2, 3), -7), ("snore", w(3), -5), ("sleepbreath", w(3, 3), -6), ("drip", w(3, -2), -3), ("drip", w(3, -1) + .1, -5), ("helmet", w(4) + .42 * (w(5) - w(4)) - .3, 0), ("groan", w(4, -1), -8), ("lonely", w(5), -9), ("neighbour", w(5, 2), -7), ("tinybell", w(5, -1), -8), ("tap" if "tap" in FX.FX else "tick", w(6) - .1, -5), ("needlesync", w(6), -4), ("spaceping", w(7), -7), ("lampson", w(7, 2), -8), ("lampson", w(7, -2), -9), ("unroll", w(8) - .1, -4), ("squeak", w(8), -7), ("stamp", w(8, -1), -6)])


def s15(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return (moves(T, "C-MLMLMLC-ML"),
            [("crickets", .0, -7), ("breaker", .55 * max(.8, w(0) - .3), -8), ("yawn", w(0), -9), ("glasshum", e(0) + .2, 2), ("flump", w(1) - .1, -6), ("deskbell", w(1, 1), -7), ("boing", w(1, -1), -7), ("bellyhum", w(2) - .1, -4), ("slipslop", g(2, .50), -3), ("gurgle", w(2, -1), -4), ("bellyhum", w(3), -8), ("ring", w(3, 3), -7), ("squeak", w(3, -1), -7), ("wind", w(4), -11), ("harp", w(4, -1), -9), ("tinybell", w(5), -7), ("wingbeat", w(5, 2), -2), ("wingbeat", w(5, -4), -4), ("squeak", w(6), -6), ("duck", w(6, -1), -3), ("billtap", e(6) + .55, 2), ("creep", w(7), -7), ("billtap", w(7, -1), -9), ("swing", w(8), -9), ("harp", w(8, -1), -7), ("ding", w(9), -5), ("spoon", w(9, 2), -6), ("fanfare", w(9, -1), -7), ("tinybell", T.dur - .8, -5)])


SCENES = {f"a{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
