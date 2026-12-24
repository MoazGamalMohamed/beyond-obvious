"""Story sounds of film 31, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A wave of soup, a paper sea, a waterfall on a stair, chalk that adds up, a gale with a laser in it, a silence before the wall, a radar in the dark, an engine that gives up, a lamp that swings over suspects,
waves that hop on each other, paddles round a tank, a sea that swallows, buoys that sing in class, a morning in the harbour. The rest comes from films 5 to 30."""
import numpy as np
import sfx as FX
import f30_sound                                                   # registers the sounds of films 5 to 30 as well
from f30_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, _pot, moves, _tone, _creak

SR = FX.SR
R = np.random.default_rng(31000)
sin, pi = np.sin, np.pi


def _swell(d, lo, hi, p=.6):
    """Water that rises, breaks at p and runs out."""
    u = _t(d)
    return _noise(len(u), lo, hi) * np.interp(u, (0, d * p * .6, d * p, d * (p + .12), d), (0, .22, 1, .55, 0))


def _bellm(f, d=1.6, q=2.6):
    return _ping(f, d, q, (1, .5, .22))


def _gust(d, a=150, b=700, r=.35):
    u = _t(d)
    return _noise(len(u), a, b) * (.55 + .45 * sin(2 * pi * r * u + .8) * sin(2 * pi * r * .37 * u + 2))


def soupwave():
    """A thick wave of soup rolls over; the copper pot creaks; far off a harbour bell."""
    x = _z(3.8)
    _add(x, 0, _swell(3.0, 70, 900, .5), .8)
    _add(x, .3, _creak(.9, 170, 120), .28)
    _add(x, 1.7, _pot(.9), .6)
    for s in (2.2, 3.0):
        _add(x, s, _bellm(660, .8, 4), .35)
    return FX._norm(x) * _env(len(x), .03, .3)


def papersea():
    """Wind in sailcloth, rows of paper waves slide past each other."""
    x = _z(3.8)
    _add(x, 0, _gust(3.8, 140, 620, .5), .40)
    for i in range(7):
        d = .36
        _add(x, .2 + .48 * i, _noise(int(d * SR), 700, 2600) * np.hanning(int(d * SR)), .34 if i % 2 else .24)
    for s in (.9, 2.4):
        _add(x, s, _hit(.25, 120, 600, 18), .55)
    _add(x, 3.0, _creak(.6, 130, 170), .22)
    return FX._norm(x) * _env(len(x), .05, .3)


def towerfall():
    """Wind on a high rock, a bird, then glass and a stream that comes down the stairs, step by step."""
    x = _z(4.0)
    _add(x, 0, _gust(4.0, 130, 560, .4), .34)
    for s, f in ((.3, 1500), (.75, 1350)):
        _add(x, s, _tone((f * .8, f, f * .7), .30) * np.hanning(int(.30 * SR)), .22)
    for i in range(9):
        _add(x, 1.55 + .035 * i, _ping(1500 + 190 * (i * 5 % 9), .3, 14), .16)
    for i in range(8):
        _add(x, 1.9 + .23 * i, _hit(.34, 180, 1700, 10), .46 - .02 * i)
        _add(x, 1.96 + .23 * i, _blip(260 + 30 * (i % 3), 480, .10), .22)
    return FX._norm(FX._lp(x, 5200)) * _env(len(x), .04, .4)


def chalksum():
    """Chalk writes, writes, underlines; the calculator turns and rings."""
    x = _z(3.6)
    for s, d in ((.05, .16), (.27, .12), (.45, .2), (.78, .1), (.95, .42)):
        _add(x, s, _noise(int(d * SR), 900, 3000) * np.hanning(int(d * SR)), .42)
        _add(x, s, _wood(.03, 2.4), .35)
    for i in range(9):
        _add(x, 1.7 + .12 * i, _ping(900 + 60 * (i % 3), .07, 45), .42)
        _add(x, 1.7 + .12 * i, _hit(.05, 200, 900, 60), .30)
    _add(x, 2.88, _bellm(1240, .7, 6), .5)
    return FX._norm(x) * _env(len(x), .003, .3)


def galelaser():
    """A gale round steel legs; a thin steady hum of light; tick, it has measured one."""
    x = _z(4.0)
    _add(x, 0, _gust(4.0, 90, 640, .45), .75)
    u = _t(3.2)
    _add(x, .7, (sin(2 * pi * 392 * u) + .4 * sin(2 * pi * 784 * u + .3 * sin(2 * pi * 5 * u))) * np.interp(u, (0, .3, 2.8, 3.2), (0, 1, 1, 0)), .11)
    for s in (1.2, 2.1, 3.0):
        _add(x, s, _ping(1180, .16, 24), .42)
        _add(x, s - .5, _swell(1.0, 80, 500, .5), .35)
    return FX._norm(x) * _env(len(x), .06, .35)


def stormstop():
    """The storm roars, drops drum on steel... and stops, as if somebody had shut a door."""
    x = _z(4.0)
    u = _t(2.7)
    s = _gust(2.7, 80, 900, .5) + .25 * _noise(len(u), 1400, 3800)
    _add(x, 0, s * np.interp(u, (0, .1, 2.2, 2.62, 2.7), (0, .8, 1, .05, 0)), .8)
    for i in range(16):
        _add(x, .1 + .15 * i, _ping(520 + 80 * (i * 3 % 5), .07, 48), .16)
    _add(x, 3.0, _ping(700, .3, 14), .28)
    _add(x, 3.55, _ping(620, .35, 12), .20)
    return FX._norm(x) * _env(len(x), .04, .3)


def wallrise():
    """The wall: no roar, only a deep breath that gets bigger and bigger, steel that sighs."""
    d = 3.4
    u = _t(d)
    x = _tone((38, 44, 58, 84), d) * (u / d) ** 1.4 + .30 * _noise(len(u), 50, 260) * (u / d) ** 2 + .5 * _tone((76, 88, 116, 168), d) * (u / d) ** 2
    _add(x, 1.0, _creak(1.1, 92, 66), .20)
    return FX._norm(x) * _env(len(x), .2, .10)


def chairfall():
    """Nobody says anything. A chair falls over."""
    x = _z(2.4)
    _add(x, .55, _creak(.35, 210, 260), .30)
    _add(x, .98, _wood(.10, .8), 1.)
    _add(x, 1.14, _wood(.07, 1.1), .6)
    _add(x, 1.26, _wood(.05, 1.3), .32)
    _add(x, 1.9, _ping(860, .3, 16), .16)
    return FX._norm(x) * _env(len(x), .003, .3)


def radarnight():
    """Quiet of space; a round ping goes down and comes back smaller."""
    d = 4.0
    u = _t(d)
    x = .16 * (sin(2 * pi * 110 * u) + .6 * sin(2 * pi * 165 * u + sin(2 * pi * .2 * u))) * np.interp(u, (0, .6, 3.4, d), (0, 1, 1, 0))
    for s in (.35, 1.9):
        _add(x, s, _ping(880, 1.0, 5), .60)
        _add(x, s + .62, _ping(880, .8, 6), .22)
        _add(x, s + 1.0, _ping(660, .6, 7), .10)
    return FX._norm(x) * _env(len(x), .05, .4)


def enginedie():
    """Tock, tock, tock... tock...... tock; a last puff of steam."""
    x = _z(4.0)
    s, g = .05, .22
    while s < 3.0:
        _add(x, s, _hit(.16, 60, 420, 26), .9)
        _add(x, s + g * .45, _ping(330, .12, 30), .32)
        s += g
        g *= 1.28
    k = _t(.8)
    _add(x, 3.05, _noise(len(k), 500, 2300) * np.exp(-k * 5) * np.minimum(1, k / .05), .34)
    return FX._norm(x) * _env(len(x), .004, .2)


def lampswing():
    """A lamp swings on a dry hook; a thick file lands on the barrel."""
    x = _z(3.2)
    for i in range(4):
        _add(x, .05 + .55 * i, _creak(.32, 300 if i % 2 else 250, 270), .22)
    _add(x, 2.3, _hit(.3, 90, 900, 16), 1.)
    _add(x, 2.3, _wood(.08, .7), .7)
    return FX._norm(x) * _env(len(x), .01, .3)


def springrace():
    """The small wave hops, the middle one trots, the long one glides."""
    x = _z(3.6)
    for i in range(11):
        _add(x, .05 + .19 * i, _blip(430, 700, .10), .34)
    for i in range(5):
        _add(x, .10 + .42 * i, _blip(250, 400, .18), .42)
    _add(x, 1.2, _tone((95, 160, 120), 2.2) * np.hanning(int(2.2 * SR)), .55)
    _add(x, 1.2, _swell(2.2, 90, 700, .5), .35)
    return FX._norm(x) * _env(len(x), .004, .3)


def wavestack():
    """Hop on hop: seven blobs climb on each other, each one higher; the lowest groans."""
    x = _z(2.6)
    for i in range(7):
        _add(x, .04 + .24 * i, _blip(180 * 1.17 ** i, 340 * 1.17 ** i, .17), .62)
        _add(x, .16 + .24 * i, _hit(.12, 120, 700, 30), .34)
    _add(x, 1.75, _tone((150, 128, 138, 110), .7) * np.hanning(int(.7 * SR)), .5)
    return FX._norm(x) * _env(len(x), .003, .2)


def tankpaddles():
    """A ring of paddles: clap, clap, clap round the tank, water that answers."""
    x = _z(3.6)
    for i in range(18):
        _add(x, .05 + .17 * i, _wood(.04, 1.0 + .5 * sin(i * 2 * pi / 18)), .40)
        _add(x, .13 + .17 * i, _hit(.22, 200, 1300, 16), .26)
    _add(x, .6, _swell(2.8, 100, 800, .7), .45)
    return FX._norm(x) * _env(len(x), .004, .3)


def seaswallow():
    """The sea opens: a wide low suck, a hollow, then the mouth shuts."""
    x = _z(3.6)
    d = 2.6
    u = _t(d)
    _add(x, .1, _tone((210, 150, 90, 58), d) * np.interp(u, (0, .5, 2.3, d), (0, .6, 1, 0)), .60)
    _add(x, .1, _noise(len(u), 120, 800) * np.interp(u, (0, 1.2, 2.4, d), (0, .5, .9, 0)) * (.6 + .4 * sin(2 * pi * np.cumsum(np.interp(u, (0, d), (5, 14))) / SR)), .42)
    _add(x, 2.72, _hit(.8, 70, 900, 7), .9)
    return FX._norm(x) * _env(len(x), .02, .3)


def buoybell():
    """One buoy rings on an empty sea: ding... dong."""
    x = _z(3.4)
    _add(x, 0, _swell(3.4, 90, 520, .5), .30)
    for s, f in ((.3, 520), (1.05, 440), (2.1, 520)):
        _add(x, s, _bellm(f, 1.3, 3), .55)
    return FX._norm(x) * _env(len(x), .05, .3)


def buoyclass():
    """The class sings the scale, each with its own bell; the box answers with a chirp."""
    x = _z(3.6)
    for i, f in enumerate((392, 440, 494, 523, 587, 659, 698, 784)):
        _add(x, .05 + .22 * i, _bellm(f, .9, 5), .42)
    for j in range(3):
        _add(x, 2.3 + .13 * j, _blip(600 + 120 * j, 900 + 120 * j, .10), .30)
    _add(x, 2.85, _bellm(784, .75, 5), .4)
    return FX._norm(x) * _env(len(x), .004, .3)


def fivestrokes():
    """The harbour clock: five."""
    x = _z(3.4)
    for i in range(5):
        _add(x, .04 + .56 * i, _bellm(330, 1.1, 3.4), .6)
        _add(x, .04 + .56 * i, _hit(.08, 200, 1200, 40), .18)
    return FX._norm(x) * _env(len(x), .003, .4)


def hatches():
    """Three steel doors shut one after the other, each one nearer; the wheel turns."""
    x = _z(2.8)
    for i, s in enumerate((.05, .60, 1.12)):
        _add(x, s, _hit(.42, 60, 700, 10), .45 + .22 * i)
        _add(x, s, _ping(210, .5, 9), .20 + .10 * i)
    for i in range(6):
        _add(x, 1.65 + .13 * i, _ping(760, .06, 50), .26)
    return FX._norm(x) * _env(len(x), .003, .3)


def harbourdawn():
    """Small water under planks, two gulls, the morning bell."""
    x = _z(4.0)
    for i in range(6):
        _add(x, .1 + .62 * i, _swell(.7, 180, 1100, .4), .20)
    for s, f in ((.4, 1400), (.72, 1250), (2.3, 1500)):
        _add(x, s, _tone((f * .75, f, f * .7), .28) * np.hanning(int(.28 * SR)), .20)
    for s in (1.3, 2.9):
        _add(x, s, _bellm(587, 1.1, 3), .42)
    return FX._norm(x) * _env(len(x), .06, .4)


def fishrun():
    """Two small tail feet of gold run for their life: tink tink tink tink."""
    x = _z(1.6)
    for i in range(13):
        _add(x, .03 + .105 * i, _ping(1050 if i % 2 else 940, .09, 34), .5)
        _add(x, .03 + .105 * i, _wood(.02, 2.2), .25)
    return FX._norm(x) * _env(len(x), .003, .15)


def onebelow():
    """One knock from far below: the planks jump, the glasses answer."""
    x = _z(1.5)
    _add(x, .01, _hit(.7, 45, 320, 8), 1.)
    _add(x, .01, _tone((86, 58), .5) * np.exp(-_t(.5) * 6), .9)
    _add(x, .07, _wood(.05, .9), .35)
    for i in range(3):
        _add(x, .12 + .09 * i, _ping(1100 + 140 * i, .25, 16), .10)
    return FX._norm(x) * _env(len(x), .002, .2)


def dive():
    """Through planks, sand and stone, faster and faster, down to something that glows."""
    d = 3.0
    u = _t(d)
    x = .5 * _noise(len(u), 90, 700) * np.interp(u, (0, .4, 2.6, d), (0, .5, 1, 0)) + .6 * _tone((160, 120, 80, 46), d) * np.interp(u, (0, 2.4, d), (.2, 1, 0))
    for i, s in enumerate((.12, .75, 1.25, 1.65, 1.98, 2.25, 2.48)):
        _add(x, s, _hit(.2, 100, 1100, 20), .7)
    return FX._norm(x) * _env(len(x), .01, .15)


NEW = {f.__name__: f for f in (soupwave, papersea, towerfall, chalksum, galelaser, stormstop, wallrise, chairfall, radarnight, enginedie, lampswing, springrace, wavestack, tankpaddles, seaswallow, buoybell,
                               buoyclass, fivestrokes, hatches, harbourdawn, fishrun, dive, onebelow)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLMC-"),
            [("soupwave", .02, 1), ("whoosh", w(1), -9), ("spoon", w(1, -1), -7), ("splash", w(2) - .1, -6), ("boing", w(2, -1), -8), ("creep", w(3), -9), ("bigong", w(3, -1), -9), ("curtainring", w(4), -8), ("coins", g(4, .35), -8), ("fanfare", w(4, 6), -10), ("tinyfeet", w(5), -9), ("growup", w(6, -1) - .2, -8), ("laugh", w(7), -8), ("tinybell", w(8, -1), -7), ("hush", w(9), -8), ("wavetired", w(9, -1), -9)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMLMLML"),
            [("papersea", .02, 1), ("whalesong", w(1, -1), -11), ("wallrise", w(2), -8), ("sting", w(2, -1), -6), ("stamp", w(3), -7), ("runup", g(3, .3), -8), ("oars", w(4), -9), ("coins", w(5, -1), -7), ("laugh", w(6), -7), ("paper", g(6, .5), -8), ("squeak", w(7), -8), ("thud", w(8), -7), ("stonedoors", w(8, -1), -8) if "stonedoors" in FX.FX else ("thud", w(8, -1), -8), ("bubble", w(9), -7), ("pfff", w(9, -1), -7)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMLMLM"),
            [("towerfall", .02, 1), ("creep", w(1), -9), ("runup", w(2), -9), ("gulls", w(3), -8), ("squeak", w(3, -1), -8), ("glasshum", w(4), -9), ("glassrain", g(4, .52), -4), ("boom", g(4, .52), -8), ("boing", w(5), -7), ("galleryflood", w(6), -8), ("drip", w(7), -6), ("squeak", w(7, -1), -8), ("doorknock", w(8), -7), ("drillfree", g(8, .58), -9), ("flood", w(8, -1), -9), ("harp", w(9, -1), -8), ("glasshum", w(10), -8), ("tinybell", w(10, -1), -7)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLC-"),
            [("chalksum", .02, 1), ("glasshum", w(1), -10), ("pansfall", w(2, -1), -10), ("tapezip", w(2), -8), ("bigong", w(3), -7), ("yearsrun", g(3, .4), -9), ("cloudbonk", w(4, -1), -8), ("wood" if "wood" in FX.FX else "thud", w(5, -1), -7), ("cuffs", w(6), -8), ("squeak", w(6, -1), -8), ("laugh", w(7), -7), ("fanfare", w(8), -9), ("coins", w(8, -1), -8), ("lampchain", w(9), -7), ("deephum", w(9, -1), -9)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLL"),
            [("galelaser", .02, 1), ("waves", w(1), -8), ("deephum", g(1, .6), -9), ("ping" if "ping" in FX.FX else "tinybell", w(2, -1), -8), ("wavetired", w(3), -9), ("tick", w(3, -1), -6), ("growup", w(4), -8), ("fishheap", w(4, -1), -9), ("clock", w(5), -8), ("ding", w(5, -1), -7), ("paper", w(6), -7), ("whistle", w(7) + .2, -13), ("firedies", w(7, -1), -8), ("horn", w(8), -11), ("snore", w(8, -1), -9), ("stormface", w(9), -9), ("lonely", w(9, -1), -8)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "MLC-LC-MMLM"),
            [("stormstop", .02, 1), ("wind", w(1), -9), ("scream", w(1, -1), -10), ("tick", w(2), -5), ("suck", g(2, .55), -9), ("hush", w(3), -8), ("drip", w(4), -5), ("wallrise", e(4) + .2, -1), ("scream", w(5), -8), ("tinyfeet", g(5, .4), -7), ("boom", e(5) + .30, -4), ("floodwall", e(5) + .35, -5), ("glasshum", w(6), -9), ("bigong", w(6, -1), -8), ("cheer", w(7), -9), ("squirt" if "squirt" in FX.FX else "splash", w(7, -1), -8), ("lonely", w(8), -8), ("bubble", w(8, -1), -8)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLM"),
            [("chairfall", .02, 1), ("glasshum", w(0), -10), ("screws", w(1), -8), ("answer", w(1, -1), -8), ("creep", w(2), -8), ("scalebreak", w(2, -1), -9), ("harp", w(3), -9), ("cheer", w(3, -1), -10), ("twang", w(4), -7), ("squeak", w(5), -8), ("gavel", w(6), -6), ("lonely", w(7), -9), ("thud", w(7, -1), -7), ("quill", w(8), -7), ("paper", g(8, .5), -7), ("gulls", g(8, .7), -11), ("stamp", w(9), -6), ("tapezip", g(9, .4), -8)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMLM"),
            [("radarnight", .02, 1), ("splash", w(0, -1), -9), ("spinhall", w(1), -9), ("deephum", w(2), -9), ("radarnight", g(2, .55), -6), ("paper", w(3), -7), ("flump", w(3, -1), -6), ("runup", w(4), -8), ("bigong", w(4, -1), -8), ("photofall", w(5), -8), ("squeak", w(5, -1), -8), ("countdown", w(6), -10), ("coins", w(6, -1), -8), ("wash", w(7), -8), ("boing", w(7, -1), -7), ("starout", w(8), -8), ("shrink", w(8, -1), -7)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMC-ML"),
            [("wind", .02, -2), ("tinybell", w(0), -9), ("horn", g(0, .6), -11), ("squeak", w(1), -7), ("wallrise", w(2) - .2, -5), ("glassrain", g(2, .56), -4), ("flood", g(2, .60), -7), ("tinybell", w(3), -7), ("glassrain", w(3, -1), -9), ("enginedie", w(4) - .1, -3), ("sandrun", g(4, .56), -8), ("stormface", w(5), -8), ("oars", w(5, -1), -11), ("sneeze", w(6), -7), ("engines", g(6, .2), -9), ("cheer", g(6, .6), -9), ("whistle", w(7, -1), -11)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-LC-"),
            [("lampswing", .02, 1), ("doorknock", w(1) - .3, -6), ("whalesong", w(1, -1), -7), ("snore", w(2), -8), ("bubble", w(2, -1), -7), ("rumble", w(3), -6), ("yawn", g(3, .6), -8), ("squeak", w(4), -8), ("creep", w(4, -1), -9), ("wind", w(5) - .2, -5), ("paper", g(5, .2), -7), ("polarwind", g(5, .5), -9), ("tick", w(6), -6), ("shrink", w(6, -1), -8), ("candlesout", w(7), -8), ("riser", g(7, .6), -7)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MLC-MLMLML"),
            [("springrace", .02, 1), ("whistle", w(1), -12), ("glasshum", w(2), -9), ("wavestack", g(2, .52), -2), ("liftbell", w(3), -6), ("squish", w(3, -1), -6), ("slurp", w(4), -7), ("growup", w(4, -1), -8), ("munch", w(5), -7), ("neighbour", w(5, -1), -9), ("machinehum", w(6), -9), ("waves", w(6, -1), -8), ("creep", w(7), -8), ("boing", w(7, -1), -8), ("mudsong" if "mumble" not in FX.FX else "mumble", w(8), -9), ("thud", w(8, -1), -6)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-MLML"),
            [("tankpaddles", .02, 1), ("splash", g(0, .6), -8), ("duck", w(1), -6), ("squeak", w(1, -1), -7), ("swing", w(2), -9), ("whoosh", w(3), -9), ("springrace", g(3, .4), -7), ("twist", w(4), -8), ("floodwall", g(4, .55), -5), ("duck", w(5), -5), ("squeak", w(5, -1), -5), ("curtainring", w(6), -8), ("papersea", g(6, .3), -8), ("growl" if "growl" in FX.FX else "groan", w(7, -1), -9), ("wash", w(8), -9), ("harp", w(8, -1), -8)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "LC-MLMLMC-L"),
            [("lidcreak", .02, -1), ("tinybell", w(0), -8), ("seaswallow", w(1) - .1, 0), ("fanfare", w(2), -9), ("coins", w(2, -1), -7), ("hush", w(3), -9), ("scream", g(3, .4), -10), ("yawn", g(3, .56), -7), ("tapslap", w(4), -8), ("squeak", w(4, -1), -8), ("buoybell", w(5) - .2, -1), ("lonely", g(5, .5), -10), ("oars", w(6), -8), ("glasshum", w(7), -9), ("wallrise", g(7, .5), -6), ("bells", w(7, -1), -7), ("camera", w(8), -6), ("shutter", w(8, -1), -7)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMLML"),
            [("glasshum", .02, -3), ("bubble", w(0), -7), ("buoyclass", w(1) - .1, 0), ("lampson", g(1, .6), -7), ("monitor", w(2), -8), ("oldalarm", w(3) - .1, -8), ("fivestrokes", g(3, .3), -4), ("pansfall", w(4), -9), ("lobster" if "lobster" in FX.FX else "boing", w(4, -1), -8), ("hatches", w(5) - .1, 0), ("squish", w(5, -1), -7), ("typewriter" if "typewriter" in FX.FX else "tapezip", w(6), -8), ("flump", w(6, -1), -7), ("ding", w(7), -7), ("billtap", w(7, -1), -8), ("snore", g(7, .7), -10), ("letterstop", w(8), -8), ("gulp" if "gulp" in FX.FX else "hiccup", w(8, -1), -8)])


def s15(T):
    w, e, g = _g(T)
    k = T.dur - (e(9) + .15)
    k = min(k, w(10) - .3 - e(9) - .15) if len(T.lines) > 10 else k
    return (moves(T, "LMLMLMLMC-C-L"),
            [("harbourdawn", .02, 1), ("tinyfeet", w(1), -9), ("sawtry", w(2), -8), ("fishrun", w(2, -1), -5), ("lampson", w(3), -7), ("squeak", w(3, -1), -8), ("splash", w(4), -7), ("whalesong", w(4, -1), -9), ("wavetired", w(5), -9), ("splash", w(5, -1), -9), ("harp", w(6), -9), ("tinybell", w(6, -1), -8), ("paper", w(7), -7), ("stamp", w(7, -1), -7), ("dive", w(8) - .2, -1), ("earthbell", g(8, .56), -8), ("creep", w(9), -8)]
            + [("onebelow", e(9) + .15 + k * f, g_) for f, g_ in ((.08, -4), (.38, -2), (.68, 0))] + [("clang", e(9) + .15 + k * .78, -9), ("scream", w(10), -9), ("deephum", w(10, -1), -7)])


SCENES = {f"f{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
