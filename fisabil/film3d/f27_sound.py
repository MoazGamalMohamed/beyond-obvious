"""Story sounds of film 27, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

An airline with one bird: a breakfast that disappears, an airport chime, a thousand bills in the mud, a scale that rings for joy, a stamp that says no, a last call in an empty hall, winds in drawers, a run over wet mud,
an engine that goes flap, one small lamp, a wall of storm that tears, two silent skies, a long fall, a compass that turns like a fan, an engine that stutters, two feet on wet sand, a counter, a band of crabs, a burp, a bathroom door, a splash in the sink.
The rest comes from films 5 to 26."""
import numpy as np
import sfx as FX
import f26_sound                                                   # registers the sounds of films 5 to 26 as well
from f26_sound import _noise, _add, _env, _blip, _t, _wood, moves

SR = FX.SR
R = np.random.default_rng(27000)
sin, pi = np.sin, np.pi


def _flap(d=.30, k=1., low=95):
    """One beat of a big wing: air and a soft thump."""
    u = _t(d)
    return k * (_noise(len(u), 150, 950) * np.hanning(len(u)) + .45 * sin(2 * pi * np.interp(u, (0, d), (low, low * .55)) * u) * np.hanning(len(u)))


def eatall():
    """Munch, munch; a plate that spins and lies down; gulp: a spoon."""
    d = 3.2
    x = np.zeros(int(d * SR))
    for i in range(7):
        u = _t(.11)
        _add(x, .02 + .17 * i, _noise(len(u), 350, 1700) * np.exp(-u * 26) * np.minimum(1, u / .006), R.uniform(.5, .9))
    u = _t(1.2)
    f = np.interp(u, (0, 1.2), (7, 22))
    ring = (sin(2 * pi * 720 * u) + .5 * sin(2 * pi * 1130 * u)) * (.4 + .6 * np.abs(sin(2 * pi * np.cumsum(f) / SR))) * np.interp(u, (0, .05, 1., 1.2), (0, .5, .3, 0))
    _add(x, 1.15, ring, .5)
    _add(x, 2.38, _blip(260, 620, .13), .9)
    _add(x, 2.55, _blip(480, 190, .16), .9)
    _add(x, 2.74, sin(2 * pi * 1500 * _t(.3)) * np.exp(-_t(.3) * 16), .16)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .25)


def airchime():
    """The chime of a small airport: three soft bells."""
    x = np.zeros(int(2.6 * SR))
    for s, f in ((0, 523.3), (.36, 659.3), (.72, 784)):
        u = _t(1.7)
        _add(x, s, (sin(2 * pi * f * u) + .3 * sin(4 * pi * f * u) + .08 * sin(2 * pi * 3.01 * f * u)) * np.exp(-u * 2.9) * np.minimum(1, u / .008), .7)
    return FX._norm(x) * _env(len(x), .002, .5)


def millbills():
    """A thousand bills in the mud: plip, plop, pick."""
    d = 3.0
    x = np.zeros(int(d * SR))
    for i in range(60):
        s = R.uniform(0, 2.75)
        a = R.uniform(260, 700)
        _add(x, s, _blip(a, a * R.uniform(1.2, 1.9), R.uniform(.03, .07)), R.uniform(.12, .5))
        if i % 3 == 0:
            u = _t(.09)
            _add(x, s + .02, _noise(len(u), 200, 1100) * np.exp(-u * 34), R.uniform(.2, .5))
    return FX._norm(x) * _env(len(x), .1, .4)


def scalejoy():
    """The platform scale groans; the needle runs; ding, ding, ding!"""
    d = 2.9
    x = np.zeros(int(d * SR))
    u = _t(1.0)
    f = np.interp(u, (0, 1.0), (210, 110)) * (1 + .03 * sin(2 * pi * 19 * u))
    _add(x, 0, FX._lp(np.tanh(1.5 * sin(2 * pi * np.cumsum(f) / SR)), 1200) * np.hanning(len(u)), .7)
    for i in range(9):
        _add(x, .15 + .07 * i, _wood(.025, 2.2), .25)
    for i in range(8):
        v = _t(.8)
        _add(x, 1.05 + .11 * i, (sin(2 * pi * 1046 * v) + .5 * sin(2 * pi * 1568 * v)) * np.exp(-v * 5.5), .32)
    return FX._norm(np.tanh(x)) * _env(len(x), .01, .5)


def stampno():
    """The belt purrs; stamp! stamp! stamp!"""
    d = 2.8
    t = _t(d)
    x = .16 * _noise(len(t), 120, 600) * (.6 + .4 * sin(2 * pi * 13 * t)) + .10 * sin(2 * pi * 82 * t)
    for s in (.55, 1.25, 1.95):
        u = _t(.28)
        _add(x, s, sin(2 * pi * np.interp(u, (0, .28), (130, 62)) * u) * np.exp(-u * 15) + .5 * _noise(len(u), 200, 1500) * np.exp(-u * 60), 1.)
    return FX._norm(np.tanh(x)) * _env(len(x), .15, .4)


def lastcall():
    """The chime again, far off, in a hall without people; one small suitcase rolls."""
    a = airchime()
    x = np.zeros(int(3.6 * SR))
    _add(x, 0, FX._lp(a, 1500), .5)
    for dl, g in ((.27, .28), (.56, .17), (.93, .09)):
        _add(x, dl, FX._lp(a, 1000), g)
    u = _t(2.4)
    r = _noise(len(u), 180, 800) * (.5 + .5 * np.abs(sin(2 * pi * 8.5 * u))) * np.interp(u, (0, .4, 1.9, 2.4), (0, .5, .5, 0))
    _add(x, 1.1, r, .5)
    return FX._norm(x) * _env(len(x), .003, .6)


def windoffice():
    """Three drawers, three winds: a low one, a merry one, a thin one."""
    d = 3.5
    x = np.zeros(int(d * SR))
    for i, (a, b, f) in enumerate(((110, 420, 150), (320, 1000, 410), (800, 1900, 930))):
        _add(x, 1.05 * i, _wood(.10, 1. + .2 * i), .6)
        u = _t(1.25)
        g = np.hanning(len(u))
        w = _noise(len(u), a, b) * g * (.6 + .4 * sin(2 * pi * (1.2 + i) * u))
        w += .25 * sin(2 * pi * np.cumsum(f * (1 + .10 * sin(2 * pi * (1.1 + .6 * i) * u))) / SR) * g
        _add(x, 1.05 * i + .10, w, .8)
    return FX._norm(x) * _env(len(x), .01, .4)


def runup():
    """Feet on wet mud, faster and faster; and nothing under the feet, only air."""
    d = 3.4
    x = np.zeros(int(d * SR))
    s, g = .05, .24
    while s < 1.75:
        u = _t(.10)
        _add(x, s, _noise(len(u), 250, 1500) * np.exp(-u * 36) + .6 * sin(2 * pi * 110 * u) * np.exp(-u * 40), .8)
        s += g
        g = max(.075, g * .86)
    for i in range(5):
        _add(x, 1.0 + .38 * i, _flap(.32), .35 + .12 * i)
    t = _t(1.7)
    _add(x, 1.7, _noise(len(t), 220, 1200) * np.interp(t, (0, .4, 1.1, 1.7), (0, .7, .4, 0)), .6)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .5)


def enginebird():
    """The engine room: two pistons, a stove, flap, flap, flap."""
    d = 3.4
    t = _t(d)
    x = .30 * _noise(len(t), 60, 420) * (.7 + .3 * sin(2 * pi * 3.1 * t))
    s = .05
    i = 0
    while s < d - .35:
        _add(x, s, _flap(.30, 1., 105 if i % 2 else 88), .8)
        _add(x, s + .02, _wood(.05, .7 + .15 * (i % 2)), .30)
        s += .38
        i += 1
    return FX._norm(np.tanh(x)) * _env(len(x), .08, .5)


def smalllamp():
    """Click. A small warm light, and a whole engine wakes in it."""
    d = 2.8
    x = np.zeros(int(d * SR))
    _add(x, .0, _wood(.02, 3.), .8)
    for i, f in enumerate((196, 293.7, 392, 493.9, 587.3)):
        u = _t(2.4 - .16 * i)
        _add(x, .12 + .16 * i, (sin(2 * pi * f * u) + .25 * sin(4 * pi * f * u)) * np.minimum(1, u / .25) * np.exp(-u * 1.3), .32)
    return FX._norm(x) * _env(len(x), .001, .7)


def stormface():
    """The wind changes its voice: deep, wide, with a far thunder in it."""
    d = 4.0
    t = _t(d)
    g = np.interp(t, (0, .9, 2.2, d), (0, .55, 1, 0))
    x = _noise(len(t), 45, 330) * g + .55 * _noise(len(t), 260, 1100) * g * (.55 + .45 * sin(2 * pi * .8 * t + 2 * sin(2 * pi * .31 * t)))
    f = 190 * (1 + .28 * sin(2 * pi * .42 * t) + .08 * sin(2 * pi * 1.3 * t))
    x += .22 * sin(2 * pi * np.cumsum(f) / SR) * g
    u = _t(1.9)
    _add(x, 1.5, _noise(len(u), 30, 170) * np.interp(u, (0, .05, .5, 1.9), (0, 1, .6, 0)), .9)
    return FX._norm(np.tanh(x)) * _env(len(x), .2, .8)


def walltear():
    """The wall tears; gold air; wings."""
    d = 3.4
    t = _t(d)
    x = _noise(len(t), 60, 700) * np.interp(t, (0, .15, .7, 1.6, d), (0, 1, .8, .15, 0))
    for i, f in enumerate((261.6, 329.6, 392, 523.3, 659.3)):
        u = _t(2.2)
        _add(x, .75 + .07 * i, (sin(2 * pi * f * u) + .3 * sin(4 * pi * f * u)) * np.minimum(1, u / .12) * np.exp(-u * 1.5), .26)
    for i in range(5):
        _add(x, 1.3 + .40 * i, _flap(.32), .45)
    return FX._norm(np.tanh(x)) * _env(len(x), .02, .7)


def nightglass():
    """Two skies: hardly a sound; three far glass tones; one drop."""
    d = 4.0
    x = np.zeros(int(d * SR))
    for s, f in ((.2, 987.8), (1.3, 1174.7), (2.2, 880)):
        u = _t(1.8)
        _add(x, s, sin(2 * pi * f * u + .5 * sin(2 * pi * f * 2 * u)) * np.exp(-u * 2.1) * np.minimum(1, u / .03), .35)
    _add(x, 2.9, _blip(620, 1250, .06), .4)
    t = _t(d)
    x += .10 * _noise(len(t), 120, 500) * np.hanning(len(t))
    return FX._norm(x) * _env(len(x), .3, .9)


def snorefall():
    """A snore; a slide on feathers; a long whistle down."""
    d = 3.6
    x = np.zeros(int(d * SR))
    u = _t(.95)
    x0 = _noise(len(u), 90, 700) * (.5 + .5 * np.sign(sin(2 * pi * 24 * u))) * np.hanning(len(u))
    _add(x, 0, FX._lp(x0, 1100), 1.)
    u = _t(.5)
    _add(x, .95, _noise(len(u), 400, 1700) * np.hanning(len(u)), .5)
    u = _t(2.1)
    f = np.interp(u, (0, 2.1), (1500, 330)) * (1 + .012 * sin(2 * pi * 6 * u))
    _add(x, 1.4, sin(2 * pi * np.cumsum(f) / SR) * np.interp(u, (0, .15, 1.6, 2.1), (0, .6, .35, 0)), .6)
    return FX._norm(x) * _env(len(x), .02, .1)


def compassfan():
    """A needle that turns, thinks, turns back, and then whirls."""
    d = 3.2
    x = np.zeros(int(d * SR))
    s, g = .0, .16
    for i in range(5):
        _add(x, s, _wood(.018, 3.), .4)
        s += g
    s += .35
    g = .16
    while s < d - .1:
        _add(x, s, _wood(.014, 2.8 + .3 * (g < .08)), .35)
        s += g
        g = max(.035, g * .90)
    t = _t(d)
    x += .5 * _noise(len(t), 300, 1300) * np.interp(t, (0, 1.4, 2.6, d), (0, 0, .5, 0)) * (.6 + .4 * sin(2 * pi * 17 * t))
    return FX._norm(x) * _env(len(x), .002, .3)


def stutter():
    """The engine stutters: flap, flap ... fl... a cough; a heart."""
    d = 3.8
    x = np.zeros(int(d * SR))
    for s, k in ((.05, .8), (.50, .7), (1.15, .55), (1.32, .35), (2.0, .5), (2.9, .4)):
        _add(x, s, _flap(.30, k, 80), .9)
    for s in (.85, 2.45):
        u = _t(.16)
        _add(x, s, _noise(len(u), 200, 1100) * np.exp(-u * 24) * (.4 + .6 * np.abs(sin(2 * pi * 40 * u))), .7)
    for s in (1.65, 2.6, 3.45):
        for q, k in ((0, 1), (.17, .6)):
            u = _t(.18)
            _add(x, s + q, sin(2 * pi * np.interp(u, (0, .18), (72, 48)) * u) * np.exp(-u * 17), .8 * k)
    return FX._norm(np.tanh(x)) * _env(len(x), .005, .3)


def landing():
    """Wings, slower, slower; surf; two feet on wet sand."""
    d = 4.0
    t = _t(d)
    x = .40 * _noise(len(t), 150, 900) * (.5 + .5 * sin(2 * pi * .33 * t - .8)) * np.interp(t, (0, .5, 3.4, d), (0, .6, .6, 0))
    for s, k in ((.05, 1), (.42, 1), (.84, .95), (1.32, .85), (1.88, .7), (2.50, .55)):
        _add(x, s, _flap(.36, k), .8)
    for s in (2.95, 3.08):
        u = _t(.13)
        _add(x, s, _noise(len(u), 300, 1500) * np.exp(-u * 30) + .5 * sin(2 * pi * 120 * u) * np.exp(-u * 30), .9)
    return FX._norm(np.tanh(x)) * _env(len(x), .02, .6)


def counterrun():
    """A brass counter runs and stops: clack. Ding."""
    d = 3.2
    x = np.zeros(int(d * SR))
    s, g = .02, .10
    while s < 2.1:
        _add(x, s, _wood(.016, 2.4 + .5 * R.random()), .35)
        g = .10 if s < .15 else (.030 if s < 1.5 else g * 1.25)
        s += g
    _add(x, 2.22, _wood(.06, .9), .9)
    u = _t(.9)
    _add(x, 2.32, (sin(2 * pi * 1174 * u) + .4 * sin(2 * pi * 1760 * u)) * np.exp(-u * 4.5), .5)
    return FX._norm(x) * _env(len(x), .001, .3)


def crabband():
    """A very small brass band: oom, pa, oom, pa, and a trumpet that means it."""
    d = 3.6
    x = np.zeros(int(d * SR))

    def brass(f, n, v=.0):
        u = _t(n)
        p = 2 * pi * np.cumsum(f * (1 + .008 * sin(2 * pi * 5.5 * u))) / SR
        return FX._lp(np.tanh(1.7 * (sin(p) + .5 * sin(2 * p) + .3 * sin(3 * p))), 1900) * np.minimum(1, u / .02) * np.minimum(1, (n - u) / .05)
    for i in range(8):
        _add(x, .42 * i, brass((98, 73.4)[i % 2], .20), .55)
        _add(x, .42 * i + .21, brass((246.9, 293.7)[i % 2], .11), .22)
        u = _t(.12)
        _add(x, .42 * i, sin(2 * pi * 70 * u) * np.exp(-u * 26), .7)
        _add(x, .42 * i + .21, _noise(len(u), 700, 2000) * np.exp(-u * 50), .22)
    for s, f, n in ((0, 392, .19), (.21, 392, .19), (.42, 493.9, .38), (.84, 587.3, .38), (1.26, 493.9, .19), (1.47, 440, .19), (1.68, 392, .40), (2.10, 440, .19), (2.31, 493.9, .19), (2.52, 440, .38), (2.94, 392, .5)):
        _add(x, s, brass(f * 1.004, n), .42)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .3)


def guestburp():
    """A cup on a saucer; quiet; a small burp."""
    x = np.zeros(int(2.2 * SR))
    u = _t(.6)
    _add(x, .25, sum(a * sin(2 * pi * f * u) * np.exp(-u * q) for f, a, q in ((980, 1, 13), (1510, .6, 17), (2200, .25, 26))), .6)
    u = _t(.42)
    f = np.interp(u, (0, .1, .42), (120, 165, 90)) * (1 + .09 * sin(2 * pi * 27 * u))
    p = 2 * pi * np.cumsum(f) / SR
    _add(x, 1.25, FX._lp(np.tanh(2 * (sin(p) + .6 * sin(2 * p) + .5 * sin(3 * p))), 1300) * np.hanning(len(u)), .8)
    return FX._norm(x) * _env(len(x), .003, .2)


def bathdoor():
    """Dignified feet; a door; click."""
    x = np.zeros(int(3.0 * SR))
    for i in range(6):
        _add(x, .05 + .23 * i, _wood(.035, 2.1 - .1 * i), .45 - .04 * i)
    u = _t(.7)
    f = np.interp(u, (0, .7), (310, 390))
    _add(x, 1.45, FX._lp(np.tanh(sin(2 * pi * np.cumsum(f) / SR)), 1500) * np.hanning(len(u)) * (.5 + .5 * (sin(2 * pi * 21 * u) > 0)), .28)
    _add(x, 2.12, _wood(.12, .65), .9)
    _add(x, 2.42, _wood(.02, 3.2), .55)
    return FX._norm(x) * _env(len(x), .002, .3)


def sinksplash():
    """Plip ... plip ... and something that is not a drop."""
    d = 3.4
    x = np.zeros(int(d * SR))
    for s in (.5, 1.35):
        _add(x, s, _blip(720, 1500, .05), .5)
        _add(x, s + .06, _blip(1100, 1900, .04), .2)
    u = _t(.8)
    _add(x, 2.2, _noise(len(u), 250, 1700) * np.interp(u, (0, .03, .25, .8), (0, 1, .45, 0)), .9)
    for i in range(10):
        _add(x, 2.32 + .075 * i, _blip(R.uniform(350, 800), R.uniform(700, 1500), .05), .28)
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .4)


NEW = dict(eatall=eatall, airchime=airchime, millbills=millbills, scalejoy=scalejoy, stampno=stampno, lastcall=lastcall, windoffice=windoffice, runup=runup, enginebird=enginebird, smalllamp=smalllamp, stormface=stormface, walltear=walltear,
           nightglass=nightglass, snorefall=snorefall, compassfan=compassfan, stutter=stutter, landing=landing, counterrun=counterrun, crabband=crabband, guestburp=guestburp, bathdoor=bathdoor, sinksplash=sinksplash)
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLM"),
            [("eatall", .05, 1), ("squeak", w(0), -7), ("spoon", w(0, -1) - .1, -6), ("munch", w(1), -9), ("wingbeat", g(1, .42), -8), ("boing", w(2), -7), ("slurp", w(2, -1), -7), ("onedrop", w(3, 1), -4), ("tinyfeet", g(3, .5), -7), ("creep", w(4), -9), ("tinybell", w(4, 2), -7), ("ding", w(4, -1), -7), ("harp", w(5), -10), ("pop", w(5, -1), -7), ("screws", w(6, -1) - .1, -2), ("lidcreak", w(7), -10), ("wind", w(8), -9), ("airchime", w(8, -1), -10)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLM-LML"),
            [("airchime", .05, 0), ("millbills", 1.0, -3), ("wind", w(0), -10), ("horn", w(0, -1), -11), ("millbills", w(1), -7), ("munch", w(1, -1), -7), ("squish", w(2, 1), -5), ("crickets", g(2, .60), -9), ("deskbell", w(3, -1), -7), ("lampson", w(4, 1), -8), ("sizzle", g(4, .5), -8), ("groan", w(4, -1), -8), ("scalejoy", e(4) + .1, 2), ("boing", w(5, -1), -5), ("tick", w(5), -8), ("wind", w(6), -8), ("sting", w(6, -1), -8), ("squish", w(7, 2), -5), ("squish", w(7, -1), -6), ("squish", w(7, -1) + .3, -7)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "MLC-MLMLML"),
            [("stampno", .05, 0), ("lidslam", w(0, -1), -8), ("coins", w(1), -8), ("lidcreak", w(1, -2), -6), ("lidcreak", w(2) - .2, -5), ("bellyhum", w(2, -1) - .2, -5), ("shrink", g(3, .45), -5), ("boing", w(3, -1), -8), ("drawer", w(4) - .2, -6), ("squeak", w(4, -1), -8), ("pop", w(5), -6), ("pop", w(5, 1), -6), ("shrink", g(5, .55), -6), ("gurgle", w(6, -1) - .1, -5), ("snore", w(7), -8), ("lidslam", w(7, -1), -8), ("clang", w(8, 3) - .1, -7), ("duck", w(8, -1), -3), ("stamp", e(8) + .15, -6)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLM"),
            [("lastcall", .05, 1), ("echo", w(0, 1), -9), ("lonely", w(0, -1), -10), ("wingbeat", w(1), -6), ("yearsrun", w(1, -1) - .2, -8), ("unroll", w(2, -1) - .2, -6), ("wind", w(3), -9), ("paper", w(3, -1), -7), ("hum", w(4), -9), ("lidcreak", w(4, -1), -6), ("threads", w(5), -7), ("tick", w(5, 4), -7), ("tick", w(5, -1), -7), ("echo", w(6, -1), -9), ("wingbeat", w(7, 3), -5), ("tinybell", w(7, -1), -8), ("fanfare", w(8), -11), ("tinyfeet", w(8, 2), -7), ("boing", w(8, -1), -9)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLC-MLML"),
            [("windoffice", .05, 1), ("tick", w(0), -9), ("drawer", w(1) - .2, -6), ("harp", w(1, 1), -10), ("bubble", w(1, -1), -6), ("stormface", w(2), -7), ("whoosh", w(2, -2), -6), ("squeak", w(3), -7), ("blower", w(3, -2), -7), ("stamp", w(4, 1), -6), ("tock", w(4, 3), -5), ("tock", w(4, -1), -5), ("runup", e(4) + .1, 2), ("airchime", w(5), -8), ("squeak", w(5, -2), -7), ("wingbeat", w(6), -4), ("harp", w(6, -1), -8), ("tick", w(7), -8), ("wind", w(8), -7), ("sting", w(8, -1), -8)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "MLLMLMLMLM"),
            [("wind", .0, -5), ("wingbeat", .05, 1), ("airchime", w(0), -10), ("tock", w(1, 2), -6), ("tick", w(2), -8), ("counterrun", w(3), -5), ("sting", w(3, -1), -8), ("ring", w(4), -9), ("boing", w(4, -1), -7), ("tinybell", w(5, 5), -6), ("morse", g(5, .55), -8), ("slurp", w(6), -7), ("lampson", w(6, -1), -7), ("wingbeat", w(7), -8), ("tick", w(7, 4), -7), ("whoosh", g(7, .55), -6), ("hush", w(8), -8), ("waves", w(9), -5), ("deephum", w(9, 2), -8), ("harp", w(9, -1), -10)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMC-MLM"),
            [("lidcreak", .02, -4), ("enginebird", .25, 1), ("boing", w(0), -8), ("squish", w(0, -1), -4), ("furnace", w(1), -7), ("sizzle", w(1, 1), -5), ("yawn", w(2, -1), -8), ("wind", w(3, 2), -7), ("enginebird", g(3, .62), -4), ("buzz", w(4, 3), -8), ("lampson", w(4, -1), -7), ("tick", w(5, 1), -6), ("smalllamp", e(5) + .1, 2), ("squeak", w(6), -8), ("waves", w(6, -1), -8), ("groan", w(7), -7), ("shrink", w(7, -1), -7), ("bigchew", w(8) - .1, -5), ("enginebird", w(8, -2), -8)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLML"),
            [("waves", .0, -2), ("duck", 1.1, -4), ("yawn", w(0) - .2, -8), ("waves", w(0, 1), -10), ("tock", w(0, -2), -7), ("onedrop", w(1, 1), -6), ("rainfall", g(1, .55), -11), ("squish", w(2, -1), -5), ("drip", w(3), -5), ("groan", w(3, 1), -6), ("bubble", w(3, -1), -5), ("duck", w(4), -4), ("splash", w(4, 1), -8), ("bubble", w(5, 1), -7), ("squeak", w(5, -1), -7), ("duck", e(5) + .30, 0), ("sting", e(5) + 1.0, -10), ("rustle", w(6), -7), ("duck", w(6, -1), -7), ("waves", w(7), -7), ("wind", w(7, 1), -9), ("onedrop", w(7, -1), -7), ("airchime", w(8), -9)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLM"),
            [("stormface", .05, 2), ("squeak", w(0, 1), -8), ("thunder", w(0, -1) + .1, -6), ("stormface", w(1), -7), ("rainfall", w(1, 1), -10), ("rewind", w(2, 1), -7), ("splash", w(2, -1), -6), ("creep", w(3), -9), ("wingbeat", g(3, .45), -5), ("whoosh", w(3, -3), -7), ("echo", w(4), -8), ("boing", w(4, -1), -8), ("clock", w(5), -6), ("yearsrun", w(5, 1), -9), ("squish", w(5, -2), -4), ("harp", w(6), -10), ("flump", w(6, -1), -5), ("munch", w(7), -6), ("clap", w(7, 1), -8), ("runup", g(7, .45), -6), ("trumpet", w(8) - .1, -8), ("drums", w(8, 3), -8), ("walltear", e(8) + .05, 2)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLLMC-C"),
            [("nightglass", .05, 0), ("hush", w(0), -9), ("tinybell", w(0, -1), -10), ("chains", w(1), -10), ("goldkey", w(1, 3), -7), ("snore", w(2, 2), -7), ("squeak", w(2, -1), -8), ("tick", w(3), -8), ("sleepbreath", w(3, 4), -6), ("snore", g(3, .5), -6), ("groan", g(3, .60), -9), ("clothfall", w(4, 1), -6), ("yawn", w(4, -1), -8), ("wind", w(5), -10), ("sleepbreath", w(5, 3), -6), ("boing", w(5, -1), -8), ("onedrop", w(6, 1), -2), ("snore", w(6, -1) + .1, -7), ("tick", w(7), -7), ("needles", w(7, 3), -6), ("morse", w(7, -1), -9), ("yawn", w(8), -6), ("sleepbreath", w(8, -1), -5), ("snorefall", e(8) + .1, 2), ("whoosh", w(9), -5), ("twang", w(9, -1), -5)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLM"),
            [("compassfan", .05, 1), ("boing", w(0), -8), ("compassfan", w(0, 1), -7), ("wind", w(0, -1), -8), ("threads", w(1), -9), ("ding", w(1, 3), -7), ("compassfan", w(1, -1), -9), ("knock", w(2), -6), ("squeak", w(2, -1), -8), ("harp", w(3), -9), ("nightglass", g(3, .34), -5), ("rewind", w(3, -1) - .3, -9), ("slide", w(4), -7), ("sting", w(4, -1), -8), ("crystals", w(5), -7), ("boing", w(6), -7), ("sizzle", g(6, .52), -3), ("sniff", w(6, -2), -5), ("waves", w(7), -7), ("wingbeat", g(7, .5), -6), ("lonely", w(7, -1), -10), ("quill", w(8, 2), -4), ("paper", e(8) - .5, -4), ("flump", e(8) - .3, -7)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "MMLMLLMLC"),
            [("wingbeat", .05, 0), ("waves", .0, -7), ("ding", .9, -9), ("ding", 1.5, -9), ("tinybell", w(0, 1), -8), ("millbills", g(0, .36), -6), ("fanfare", w(1), -9), ("crabband", w(1, -2), -11), ("boing", w(1, 1), -8), ("groan", w(2), -7), ("whoosh", w(2, -1) - .2, -5), ("tick", w(3), -8), ("sting", w(3, -1), -6), ("squeak", w(4), -6), ("twang", w(4, -1), -6), ("harp", w(5), -11), ("onehinge", g(5, .50), -5), ("deephum", w(6), -7), ("waves", w(6, 1), -8), ("tick", g(6, .60), -5), ("onedrop", w(6, -1) + .1, -4), ("wind", w(7), -7), ("lonely", w(7, 3), -9), ("wingbeat", w(8), -5), ("rustle", w(8, 1), -8)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "C-LLLMLLMC-L"),
            [("stutter", .05, 2), ("wingbeat", w(0), -7), ("quill", w(0, -4) - .3, -8), ("groan", g(0, .52), -6), ("shrink", w(0, -1), -7), ("echo", w(1, 1), -8), ("tinybell", w(1, -1), -6), ("buzz", w(2), -9), ("glassrod", w(2, -1), -7), ("heart", w(3), -3), ("buzz", w(3, 1), -11), ("wind", w(4), -10), ("squeak", w(5), -8), ("harp", w(5, -1), -9), ("walltear", w(6, -1) - .1, -6), ("gulls", w(6, -1) + .3, -10), ("fanfare", w(7), -7), ("boing", w(7, 1), -7), ("boing", w(7, -1), -7), ("landing", e(7) + .05, 2), ("waves", w(8), -8), ("squish", w(8, -4), -4), ("onedrop", w(8, -1), -8), ("flump", w(9) - .4, -4), ("waves", w(9), -7), ("gull", w(9, -1) + .3, -9)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLM"),
            [("counterrun", .05, 1), ("crabband", w(0) - .1, -6), ("threads", g(0, .55), -6), ("ding", w(0, -1), -7), ("waves", w(1), -9), ("bubble", w(1, 2), -7), ("duck", w(1, -1), -6), ("cheer", w(2), -9), ("clang", w(2, -2), -5), ("creep", w(3), -9), ("paper", w(3, 1), -5), ("paper", w(3, -1), -6), ("sting", w(4), -8), ("clang", w(4, -1) - .1, -2), ("thud", w(4, -1) + .3, -5), ("groan", w(5), -8), ("tinyfeet", g(5, .52), -6), ("wind", w(5, -1), -10), ("fiddle", w(6), -9), ("thud", w(6, -1) + .1, -6), ("squeak", w(6, -1), -7), ("slurp", w(7), -4), ("bloop", g(7, .52), -5), ("bloop", g(7, .72), -5), ("growup", w(7, -1), -7), ("splash", w(8) - .2, -7), ("lidcreak", w(8, 1), -5), ("clap", w(8, -1), -6), ("harp", w(8, -1), -8)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "C-MLC-MLMC-L"),
            [("guestburp", .05, 2), ("spoon", w(0, -1), -4), ("squeak", w(0), -8), ("harp", w(1), -10), ("wingbeat", g(1, .42), -6), ("ding", w(1, -1), -7), ("creep", w(2), -8), ("tinyfeet", w(2, 3), -5), ("sting", w(2, -1), -7), ("bathdoor", e(2) + .1, 2), ("tinybell", w(3), -8), ("wingbeat", w(3, 3), -8), ("doorknock", w(4) - .1, -3), ("doorknock", w(4, 3), -5), ("duck", w(4, -1), -6), ("clothfall", w(5, 1), -5), ("riser", g(5, .36), -9), ("fireball", w(5, -2), -10), ("knock", w(6, -1), -5), ("crystals", w(7), -7), ("quill", w(7, 1), -7), ("sinksplash", e(7) + .1, 2), ("bubble", w(8, 1), -6), ("boing", w(8, 2), -7), ("gavel", w(8, -1) + .1, -4), ("bubble", T.dur - .9, -6)])


SCENES = {f"b{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
