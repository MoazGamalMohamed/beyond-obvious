"""Story sounds of film 29, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A lid that dances on a cold stove, a hall of centrifuges, a lamp on a chain, a truck in the forest, two sheets of glass, a clock that runs back two billion years, a choir of bubbles, a book of stone,
one spark, a chain of sparks, water that flees, a spring that spouts, a shop bell and a sign, sixteen lids, an orchestra of toasters, a floor board, a spinning plate, a rail of falling stars, a mine that
drips, a flooded gallery, twelve metres of tape, and a thing that ticks in the soup. The rest comes from films 5 to 28."""
import numpy as np
import sfx as FX
import f28_sound                                                   # registers the sounds of films 5 to 28 as well
from f28_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, moves

SR = FX.SR
R = np.random.default_rng(29000)
sin, pi = np.sin, np.pi


def _ping(f, d, q=6., h=(1, .4, .15)):
    """A small metal tone."""
    u = _t(d)
    return sum(a * sin(2 * pi * f * r * u) for a, r in zip(h, (1, 2.76, 5.4))) * np.exp(-u * q) * np.minimum(1, u / .003)


def _pot(k=1.):
    """A copper lid on its pot: short, warm."""
    u = _t(.16)
    return (sin(2 * pi * 640 * k * u) + .5 * sin(2 * pi * 1010 * k * u) + .25 * sin(2 * pi * 1580 * k * u)) * np.exp(-u * 26) * np.minimum(1, u / .002)


def lidstove():
    """A lid dances; the knob clicks: off, off, off."""
    x = _z(3.4)
    t = _t(3.4)
    x += .20 * _noise(len(t), 200, 1100) * (.7 + .3 * sin(2 * pi * 7 * t))
    for i in range(24):
        _add(x, .02 + .135 * i + R.uniform(0, .03), _pot(R.uniform(.94, 1.06)), R.uniform(.18, .38))
    for s in (.62, 1.43, 2.25):
        _add(x, s, _wood(.03, 1.9), .9)
        _add(x, s + .07, _wood(.03, 1.5), .5)
    return FX._norm(x) * _env(len(x), .01, .4)


def spinhall():
    """A hall full of machines that spin, all a little different; scales tick."""
    d = 3.4
    t = _t(d)
    x = sum(a * sin(2 * pi * f * t + p) for f, a, p in ((98, 1, 0), (98.7, .8, 1), (147, .5, 2), (196.6, .35, .4), (293, .12, 1.4))) * .22
    x += .10 * _noise(len(t), 200, 900)
    x *= np.interp(t, (0, .8, d), (.2, 1, .8))
    for i in range(5):
        _add(x, .7 + .5 * i, _ping(1240, .4, 9), .16)
    return FX._norm(x) * _env(len(x), .05, .5)


def lampchain():
    """A lamp swings on a chain, a chair creaks, a notebook opens."""
    x = _z(3.0)
    for i in range(4):
        u = _t(.34)
        f = np.interp(u, (0, .17, .34), (330, 410, 350)) * (1 + .03 * (i % 2))
        _add(x, .05 + .52 * i, FX._lp(np.tanh(1.4 * sin(2 * pi * np.cumsum(f) / SR)), 1200) * np.hanning(len(u)), .22)
    u = _t(.5)
    f = np.interp(u, (0, .5), (150, 210))
    _add(x, 1.5, FX._lp(np.tanh(2 * sin(2 * pi * np.cumsum(f) / SR)), 900) * np.hanning(len(u)) * (.6 + .4 * (sin(2 * pi * 19 * u) > 0)), .35)
    _add(x, 2.3, _hit(.28, 400, 1700, 13), .6)
    return FX._norm(x) * _env(len(x), .003, .3)


def junglelorry():
    """A forest at noon, small far voices; a truck comes, stops, and pours a load."""
    d = 3.8
    t = _t(d)
    x = _z(d)
    for i in range(9):
        _add(x, R.uniform(0, 2.2), _blip(R.uniform(900, 1300), R.uniform(1100, 1700), .10), .09)
    f = np.interp(t, (0, 1.9, 2.5, d), (62, 78, 44, 40))
    eng = np.tanh(2 * sin(2 * pi * np.cumsum(f) / SR)) * (.7 + .3 * sin(2 * pi * np.cumsum(f / 4) / SR))
    x += .42 * FX._lp(eng, 600) * np.interp(t, (0, 1.8, 2.5, 3.1, d), (.15, 1, .8, .2, 0))
    x += .55 * _noise(len(t), 150, 1300) * np.interp(t, (0, 2.3, 2.6, 3.3, d), (0, 0, 1, .4, 0))
    return FX._norm(np.tanh(x)) * _env(len(x), .05, .3)


def twoglasses():
    """A drum roll; two sheets of glass slide over each other; click."""
    x = _z(2.9)
    for i in range(46):
        s = .02 + .034 * i
        _add(x, s, _hit(.07, 100, 900, 45), .20 + .012 * i)
    u = _t(.9)
    _add(x, 1.55, _noise(len(u), 900, 2300) * np.hanning(len(u)) * .5 + .16 * sin(2 * pi * np.cumsum(np.interp(u, (0, .9), (620, 760))) / SR) * np.hanning(len(u)), .6)
    _add(x, 2.45, _ping(980, .42, 10), .8)
    return FX._norm(x) * _env(len(x), .003, .2)


def longback():
    """A clock runs backwards, faster, turns to wind; silence; three small bubbles."""
    d = 4.2
    x = _z(d)
    s, g = .02, .22
    while s < 2.3:
        _add(x, s, _wood(.03, 1.2 if int(s * 20) % 2 else 1.6)[::-1], .6 * (1 - .22 * s))
        s += g
        g = max(.028, g * .86)
    t = _t(d)
    x += .40 * _noise(len(t), 140, 900) * np.interp(t, (0, 1.0, 2.3, 2.9, d), (0, .3, 1, 0, 0))
    for i, q in enumerate((3.35, 3.62, 3.80)):
        _add(x, q, _blip(420 + 90 * i, 900 + 160 * i, .07), .5)
    return FX._norm(x) * _env(len(x), .003, .2)


def bubblechoir():
    """A tiny choir of bubbles: three voices, blub, in a round."""
    x = _z(3.4)
    for v, (f, o) in enumerate(((262, 0), (330, .22), (392, .44))):
        for i, r in enumerate((1, 1.125, 1.25, 1.125, 1.5, 1.25)):
            u = _t(.30)
            _add(x, .03 + o + .44 * i, sin(2 * pi * np.cumsum(f * r * (1 + .10 * np.exp(-u * 18))) / SR) * np.hanning(len(u)) * (1 + .3 * sin(2 * pi * 15 * u)), .30)
            _add(x, .03 + o + .44 * i, _blip(500 + 80 * v, 1100, .05), .14)
    return FX._norm(x) * _env(len(x), .003, .3)


def stonebook():
    """A heavy book falls on a stone table; pages run; three bells."""
    x = _z(3.4)
    u = _t(.5)
    _add(x, .55, _hit(.4, 60, 700, 13) + sin(2 * pi * 74 * u)[:len(_t(.4))] * np.exp(-_t(.4) * 12), 1.)
    for i in range(14):
        _add(x, 1.0 + .065 * i, _hit(.07, 500, 1900, 40), .30)
    for i, f in enumerate((784, 988, 1175)):
        _add(x, 2.05 + .26 * i, _ping(f, .9, 5), .40)
    return FX._norm(x) * _env(len(x), .003, .3)


def onespark():
    """One drop falls for a long time, plip; then a very small tick."""
    x = _z(3.2)
    u = _t(1.6)
    _add(x, .02, sin(2 * pi * np.cumsum(np.interp(u, (0, 1.6), (1100, 420))) / SR) * np.hanning(len(u)), .10)
    _add(x, 1.62, _blip(520, 1350, .08), .7)
    _add(x, 1.80, _blip(480, 1100, .06), .3)
    _add(x, 2.70, _ping(1500, .2, 24), .8)
    return FX._norm(x) * _env(len(x), .003, .2)


def sparkchain():
    """Tick; tick tick; four; eight; a whole field of ticks that turns to a warm hum."""
    d = 3.2
    x = _z(d)
    s = .02
    for g in range(8):
        n = min(2 ** g, 60)
        for i in range(n):
            _add(x, s + R.uniform(0, .30), _ping(R.uniform(900, 1700), .10, 34), .55 / n ** .42)
        s += .33
    t = _t(d)
    x += .30 * (sin(2 * pi * 110 * t) + .5 * sin(2 * pi * 165 * t) + .3 * sin(2 * pi * 220.6 * t)) * np.interp(t, (0, 1.3, 2.7, d), (0, .1, 1, .6))
    return FX._norm(np.tanh(x)) * _env(len(x), .002, .4)


def waterflees():
    """Water warms, boils, and runs away upwards; the last drop; the fire sighs."""
    d = 4.0
    t = _t(d)
    x = _z(d)
    for i in range(80):
        s = 2.4 * R.random() ** .6
        _add(x, s, _blip(R.uniform(220, 420), R.uniform(500, 950), R.uniform(.04, .09)), .35)
    x += .50 * _noise(len(t), 300, 1500) * np.interp(t, (0, .8, 2.3, 3.0, d), (0, .25, 1, .15, 0))
    u = _t(.8)
    _add(x, 2.3, sin(2 * pi * np.cumsum(np.interp(u, (0, .8), (300, 900))) / SR) * np.hanning(len(u)), .20)
    _add(x, 3.2, sin(2 * pi * np.cumsum(np.interp(_t(.6), (0, .6), (240, 120))) / SR) * np.hanning(len(_t(.6))), .28)
    return FX._norm(np.tanh(x)) * _env(len(x), .02, .4)


def springjets():
    """Three springs spout one after the other, like clockwork."""
    d = 3.8
    t = _t(d)
    x = _z(d)
    for i, s in enumerate((.15, 1.10, 2.05)):
        _add(x, s - .12, _blip(180, 420, .10), .6)
        u = _t(1.5)
        _add(x, s, _noise(len(u), 250, 1600) * np.interp(u, (0, .12, .8, 1.5), (0, 1, .5, 0)) + .2 * sin(2 * pi * np.cumsum(np.interp(u, (0, .5, 1.5), (190, 330, 200))) / SR) * np.hanning(len(u)), .6 + .1 * i)
    return FX._norm(np.tanh(x)) * _env(len(x), .02, .3)


def shopdoor():
    """A heavy small door, a shop bell; the sign turns round on its hook."""
    x = _z(1.9)
    u = _t(.45)
    _add(x, .02, FX._lp(np.tanh(1.6 * sin(2 * pi * np.cumsum(np.interp(u, (0, .45), (170, 240))) / SR)), 900) * np.hanning(len(u)), .35)
    for i in range(5):
        _add(x, .22 + .11 * i, _ping(1050 + 60 * (i % 2), .6, 6), .42 * .8 ** i)
    for s in (1.05, 1.22, 1.36):
        _add(x, s, _wood(.05, 1.3), .5)
    return FX._norm(x) * _env(len(x), .003, .3)


def sixteenlids():
    """Sixteen lids, one after the other, like a drum roll round the room."""
    x = _z(3.6)
    for i in range(16):
        s = .05 + .185 * i
        _add(x, s, _pot(.72 * 2 ** ((0, 2, 4, 7, 9, 12, 9, 7)[i % 8] / 12)), .55)
        _add(x, s + .11, _pot(.80), .16)
        _add(x, s, _hit(.05, 100, 700, 40), .3)
    _add(x, 3.02, _hit(.4, 60, 900, 10), .8)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .3)


def toastwaves():
    """An orchestra of toasters: springs go off in waves, ta ta ta, ting."""
    x = _z(3.2)
    for w in range(4):
        for i in range(9):
            s = .05 + .72 * w + .045 * i
            u = _t(.10)
            _add(x, s, sin(2 * pi * np.cumsum(np.interp(u, (0, .03, .10), (240, 480, 380))) / SR) * np.exp(-u * 26) + .5 * _wood(.10, 1.2)[:len(u)], .45)
        _add(x, .05 + .72 * w + .42, _ping((784, 880, 988, 1175)[w], .5, 8), .40)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .3)


def boardlift():
    """At night a floor board lifts by itself: creak, creak; a nervous little clang."""
    x = _z(3.6)
    for s, d, f0, f1 in ((.05, .8, 95, 150), (1.0, 1.1, 110, 215)):
        u = _t(d)
        f = np.interp(u, (0, d), (f0, f1))
        _add(x, s, FX._lp(np.tanh(2 * sin(2 * pi * np.cumsum(f) / SR)), 1100) * np.hanning(len(u)) * (.35 + .65 * (sin(2 * pi * np.cumsum(np.interp(u, (0, d), (9, 26))) / SR) > 0)), .5)
    _add(x, 2.25, _wood(.12, .7), .7)
    for i in range(4):
        _add(x, 2.75 + .11 * i, _pot(1.1 + .05 * i), .5 * .7 ** i)
    return FX._norm(x) * _env(len(x), .003, .3)


def platespin():
    """One plate turns, turns faster and lower, and lies down."""
    d = 3.2
    x = _z(d)
    s, g = .1, .24
    while g > .022:
        _add(x, s, _ping(1180, .16, 22, (1, .5, .1)) + .5 * _hit(.16, 300, 1400, 40), .28 + .5 * g)
        s += g
        g *= .915
    _add(x, s, _ping(760, .5, 9), .5)
    return FX._norm(x) * _env(len(x), .003, .3)


def starsdrop():
    """Four of five stars fall off their rail: ting... clatter, one after the other."""
    x = _z(2.6)
    for i in range(4):
        s = .05 + .42 * i
        _add(x, s, _ping(1480 - 180 * i, .35, 9), .40)
        _add(x, s + .34, _hit(.10, 200, 1500, 30) + .6 * _ping(620, .10, 26), .6)
        _add(x, s + .45, _ping(700, .10, 30), .25)
    return FX._norm(x) * _env(len(x), .003, .3)


def sockcrawl():
    """A sock crawls over the floor: hff, hff, hff, squee."""
    x = _z(2.8)
    for i in range(6):
        u = _t(.30)
        _add(x, .03 + .42 * i, _noise(len(u), 200, 1000) * np.hanning(len(u)) * .6 + .22 * sin(2 * pi * np.cumsum(np.interp(u, (0, .15, .3), (260, 430, 300))) / SR) * np.hanning(len(u)), .6)
    return FX._norm(x) * _env(len(x), .003, .3)


def minedrip():
    """An old mine: a pick axe rings once more, stops; drops in a long gallery."""
    d = 4.0
    x = _z(d)
    _add(x, .03, _ping(690, .8, 6) + .5 * np.pad(_hit(.2, 200, 1500, 24), (0, len(_t(.8)) - len(_t(.2)))), .6)
    for i, s in enumerate((1.0, 1.75, 2.15, 3.0, 3.35)):
        for j in range(4):
            _add(x, s + .17 * j, _blip(620 + 60 * i, 1250 + 80 * i, .06), .55 * .45 ** j)
    x += .05 * _noise(len(x), 80, 300)
    return FX._norm(x) * _env(len(x), .003, .5)


def galleryflood():
    """Water fills a gallery: a low rush that closes over, then gurgles."""
    d = 3.6
    t = _t(d)
    x = _noise(len(t), 90, 1200) * np.interp(t, (0, .7, 2.2, d), (.1, 1, .5, .1))
    x = FX._lp(x, 1500) * .7
    for i in range(16):
        _add(x, 1.5 + 1.8 * R.random(), _blip(R.uniform(160, 300), R.uniform(380, 700), .10), .5)
    return FX._norm(np.tanh(x)) * _env(len(x), .05, .5)


def tapefall():
    """Twelve metres of tape run down through the ground: zzzip with twelve small clicks; far below, a warm note."""
    d = 3.0
    t = _t(d)
    x = .16 * _noise(len(t), 500, 1800) * np.interp(t, (0, .1, 1.7, 1.9, d), (0, 1, .7, 0, 0))
    for i in range(12):
        _add(x, .05 + .145 * i, _wood(.04, 1.9 - .10 * i), .5)
    u = _t(1.0)
    _add(x, 1.9, (sin(2 * pi * 147 * u) + .5 * sin(2 * pi * 220 * u) + .25 * sin(2 * pi * 294 * u)) * np.exp(-u * 3) * np.minimum(1, u / .03), .5)
    return FX._norm(x) * _env(len(x), .003, .3)


def souptick():
    """Something with teeth ticks inside a full soup pot: tick... tock... tick, blub."""
    d = 3.6
    x = _z(d)
    for i in range(7):
        s = .05 + .5 * i
        _add(x, s, _wood(.07, 1.35 if i % 2 else 1.75), .9)
        _add(x, s + .02, _ping(520 if i % 2 else 640, .22, 16), .32)
        _add(x, s + .16, _pot(1.05), .16)
    for s in (.8, 1.9, 2.6):
        _add(x, s, _blip(300, 620, .09), .35)
    return FX._norm(FX._lp(x, 2600)) * _env(len(x), .003, .3)


NEW = {f.__name__: f for f in (lidstove, spinhall, lampchain, junglelorry, twoglasses, longback, bubblechoir, stonebook, onespark, sparkchain, waterflees, springjets, shopdoor, sixteenlids, toastwaves,
                               boardlift, platespin, starsdrop, sockcrawl, minedrip, galleryflood, tapefall, souptick)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMC-LML"),
            [("lidstove", .05, 0), ("pansfall", w(0, -1), -10), ("fourdrawers", w(1), -10), ("frostcreep", w(2), -8), ("lidstove", g(2, .5), -9), ("yearsrun", w(3, -1) - .6, -7), ("growup", w(4), -9), ("lonely", w(5), -9), ("bubble", w(5, -1), -7), ("boing", w(6), -8), ("sting", w(7, -1), -6), ("squeak", w(8), -8), ("rustle", w(8, -1), -7)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-LML"),
            [("spinhall", .02, 0), ("bells", w(0), -10), ("squeak", w(1), -9), ("billtap", w(2), -9), ("scalejoy", w(3), -8), ("tinybell", w(4, -1), -7), ("machinehum", w(5), -10), ("sting", w(6), -5), ("sockpull", w(7), -7), ("boing", w(7, -1), -8), ("riser", g(8, .3), -9), ("mountainfall", w(8, -1), -6), ("fishheap", w(9), -9), ("stamp", e(9), -7)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "C-MLMLMLMLL"),
            [("lampchain", .02, 1), ("sting", w(0), -8), ("coo", w(1), -8), ("quill", w(2), -7), ("countdown", w(3), -9), ("matchrun", w(3, -1) - .3, -7), ("duck", w(4), -6), ("reels", w(4, -1), -9), ("photofall", w(5), -8), ("spaceping", w(6), -5), ("pour", w(6, -1), -8), ("laugh", w(7, -1) - .2, -4), ("bellyhum", w(8), -9), ("ring", w(8, -1), -9), ("tinyfeet", w(9), -7), ("drums", w(9, -1), -8)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMLC"),
            [("junglelorry", .02, 1), ("birdsong", w(0), -8), ("cough", w(1, -1), -6), ("drill", w(2), -11), ("deephum", g(2, .5), -8), ("squeak", w(3), -8), ("sting", w(4), -6), ("burp", w(5), -7), ("tinyfeet", w(5, -1), -7), ("hush", w(6), -8), ("mudsong", w(6, -1), -9), ("sizzle", w(7, -1), -7), ("furnace", w(8), -8), ("bigong", w(8, -1), -5)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-MLMLML"),
            [("twoglasses", .02, 1), ("boing", w(0), -8), ("slide", w(1), -8), ("glasshum", w(2), -8), ("twoglasses", w(3) - 1.6, -7), ("gasbelly", w(4), -9), ("ember", w(5), -6), ("firedies", w(5, -1), -10), ("bubble", w(6, -1), -7), ("paper", w(6), -7), ("quill", w(7), -7), ("fanfare", w(8, -1), -8), ("rewind", w(9), -7), ("clock", w(9, -1), -7)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLM"),
            [("longback", .02, 1), ("drywind", w(0), -8), ("waves", w(1), -9), ("bloop", w(1, -1), -5), ("harp", w(2), -8), ("lidcreak", w(3), -8), ("coins", w(3, -1), -8), ("squeak", w(4), -7), ("plugpop", w(5), -7), ("shrink", g(5, .5), -8), ("squeak", w(6), -9), ("tinybell", w(7), -7), ("starout", w(7, -1), -7), ("spoon", w(8, -1), -5)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLL"),
            [("bubblechoir", .02, 1), ("pebbles", w(0), -8), ("squeak", w(1), -8), ("bubble", w(2), -8), ("bubblechoir", g(2, .4), -10), ("bloop", w(3, -1), -6), ("fizz", w(4), -8), ("goldriver", w(4, -1), -7), ("toytrain", w(5), -8), ("slime", w(6), -9), ("panhat", w(7, -1), -7), ("pebbles", w(8), -6), ("fishheap", w(8, -1) - .4, -10)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-LML"),
            [("stonebook", .02, 1), ("cloudbonk", w(0, 1), -9), ("snap", w(1, -1), -6), ("skip", w(2), -8), ("whoosh", w(2, -1), -10), ("quill", w(3), -7), ("snap", w(4), -7), ("bigchew", w(4, -1) - .2, -8), ("gurgle", w(5, -1), -6), ("sting", w(6), -7), ("splash", w(6, -1), -6), ("watermatch", w(7), -4), ("jet", w(8), -12), ("bubble", w(8, -1), -7), ("floodwall", w(9), -8)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLC-ML"),
            [("onespark", .02, 1), ("sleepbreath", w(0), -9), ("tick", w(0, -1), -5), ("pop", w(1), -5), ("spark", w(1, -1), -7), ("skip", w(2), -8), ("sparkchain", w(3) - .1, -2), ("hum", w(4), -11), ("alarm", w(5), -12), ("boing", w(5, -1), -7), ("hush", w(6), -8), ("bubble", w(6, -1), -7), ("waterflees", w(7) - .2, -1), ("firedies", w(8), -7), ("candlesout", w(8, -1), -8)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMC-L"),
            [("springjets", .02, 1), ("thawcreak", w(0), -9), ("longtrickle", w(0, 1), -9), ("ember", w(0, -1), -5), ("shopdoor", w(1), -2), ("shopdoor", e(1) - .2, -7), ("clock", w(2), -7), ("oldalarm", e(2) - .3, -11), ("snore", w(3, -1), -8), ("glassrod", w(4), -8), ("bubble", w(4, -1), -7), ("candlesout", w(5, -1), -7), ("rustle", w(6), -7), ("scalejoy", w(7), -8), ("liftrise", w(7, -1), -10), ("yearsrun", w(8), -5), ("bigong", w(8, -1), -8), ("yawn", w(9), -7)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMLLM"),
            [("sixteenlids", .02, 1), ("flashes", w(0), -8), ("bells", w(1), -9), ("furnace", w(1, -1), -9), ("toastwaves", w(2), -2), ("flump", w(3), -5), ("munch", w(3, -1), -6), ("shovelbite", w(4), -6), ("burp", w(4, -1), -6), ("mountainfall", w(5), -7), ("factory", w(6), -9), ("photofall", w(6, -1), -7), ("cuffs", w(7), -4), ("fanfare", w(7, -1), -7), ("stamp", w(8), -3)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "C-MLMC-LMLL"),
            [("boardlift", .02, 1), ("underknock", w(0), -8), ("crickets", w(0, -1), -9), ("squeak", w(1), -8), ("tinyfeet", w(2), -9), ("glasshum", w(2, -1), -9), ("candlesout", w(3, -1), -6), ("pfff", w(4), -6), ("lonely", w(4, -1), -9), ("factory", w(5), -8), ("pebbles", w(5, -1), -7), ("earthbell", w(6), -6), ("boing", w(6, -1), -8), ("flump", w(7), -8), ("sting", w(7, -2), -6), ("lampson", w(7, -1), -7), ("unroll", w(8), -5), ("stamp", w(8, -1), -5)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLML"),
            [("platespin", .02, 1), ("oars", w(0), -10), ("harp", w(1, -1), -7), ("starsdrop", w(2), -2), ("wind", w(3), -10), ("squeak", w(3, -1), -8), ("drawer", w(4), -4), ("hush", w(5), -9), ("mountainfall", g(5, .4), -11), ("sockcrawl", w(6, -1) - .8, -1), ("tinyfeet", w(7), -7), ("stonebreak", w(7, -1), -9), ("coins", w(8), -8), ("hardhit", w(8, -1), -8), ("quill", w(9), -7), ("bells", w(9, -1), -8)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMC-MLMC-"),
            [("minedrip", .02, 1), ("answer", w(0), -9), ("toytrain", w(1), -7), ("galleryflood", g(1, .55), -4), ("spoon", w(2), -6), ("burp", w(2, -1), -6), ("calmship", w(3), -9), ("ember", w(3, -1), -8), ("rustle", w(4), -6), ("tapefall", w(5), -1), ("tinybell", w(6), -7), ("creep", w(6, -1), -7), ("bells", w(7), -9), ("glasshum", w(7, -1), -9), ("spoon", w(8, -1), -6), ("squeak", w(9), -6), ("skeleton", w(9, -1), -9)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLLMLC-"),
            [("lidstove", .02, -1), ("boing", w(0, -1), -7), ("longtrickle", w(1), -8), ("sting", w(1, -1), -7), ("fizz", w(2), -8), ("coo", w(2, -1), -7), ("stamp", w(3), -5), ("flump", w(4, -1) - .3, -6), ("harp", w(5), -8), ("slide", w(5, -1), -8), ("mountainfall", w(6, -1), -8), ("fanfare", w(6), -9), ("lidcreak", w(7), -7), ("whalesong", g(7, .4), -9), ("bubble", w(7, -2), -7), ("starout", w(7, -1), -7), ("squeak", w(8), -9), ("tick", w(9), -5), ("yearsrun", w(9, -1), -8), ("souptick", e(10) + .15, 1)])


SCENES = {f"d{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
