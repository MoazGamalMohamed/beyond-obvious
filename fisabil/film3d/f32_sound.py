"""Story sounds of film 32, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

Three knocks from below, a Moon that answers in small lights, planets that meet, posters on stones, runners under the ground, mountains that pile up, a pot that drills, crystals, old gas, a gold sea,
a breath as big as a hall, sugar, a biscuit of stone, a ride with diamonds, a dawn. The rest comes from films 5 to 31."""
import numpy as np
import sfx as FX
import f31_sound                                                   # registers the sounds of films 5 to 31 as well
from f31_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, _pot, moves, _tone, _creak, _swell, _bellm, _gust

SR = FX.SR
R = np.random.default_rng(32000)
sin, pi = np.sin, np.pi


def _boom(f=54, d=1.1, q=5):
    """A knock from very deep down."""
    u = _t(d)
    return sin(2 * pi * np.cumsum(f * (1 + .9 * np.exp(-u * 22))) / SR) * np.exp(-u * q) * np.minimum(1, u / .003)


def _lamp(f=1180):
    """One small light of the Moon."""
    return _ping(f, .32, 11, (1, .18, .04)) * .8


def threebelow():
    """Three knocks under the floor; cups jump; warm light hums out of the gaps."""
    x = _z(3.6)
    for i, s in enumerate((.10, .72, 1.34)):
        _add(x, s, _boom(62, .8, 6), .9)
        _add(x, s + .02, _wood(.06, .8), .55)
        for j in range(4):
            _add(x, s + .08 + .05 * j, _ping(1350 + 170 * (j * 3 % 5), .18, 22), .14)
    _add(x, 1.8, _tone((98, 110, 131), 1.7) * np.hanning(int(1.7 * SR)), .32)
    return FX._norm(x) * _env(len(x), .002, .35)


def moonblink(n=1):
    """The Moon says yes: one small light."""
    x = _z(.7)
    _add(x, .01, _lamp(), .8)
    return FX._norm(x) * _env(len(x), .002, .2)


def moonblink3():
    """Three small lights: I want soup."""
    x = _z(1.6)
    for i in range(3):
        _add(x, .02 + .42 * i, _lamp(1180 if i < 2 else 1400), .8)
    return FX._norm(x) * _env(len(x), .002, .25)


def planetstreet():
    """A music box in a street of planets; big round things hum past."""
    x = _z(4.0)
    for i, f in enumerate((523, 659, 784, 659, 587, 698, 880, 784, 659)):
        _add(x, .05 + .36 * i, _ping(f, .8, 6, (1, .22, .05)), .42)
    for s, f in ((.2, 92), (1.6, 78), (2.7, 104)):
        d = 1.5
        _add(x, s, _tone((f, f * 1.16, f * .94), d) * np.hanning(int(d * SR)), .40)
    return FX._norm(x) * _env(len(x), .003, .4)


def worldcrash():
    """Two planets meet: silence for a blink, a gong from below, stone rain that glows, a long glimmer."""
    x = _z(5.0)
    _add(x, .02, _tone((420, 150, 46), .5) * np.interp(_t(.5), (0, .4, .5), (.2, 1, 0)), .35)
    _add(x, .55, _boom(40, 3.0, 1.5), 1.)
    _add(x, .55, _hit(1.6, 60, 900, 3), .75)
    _add(x, .60, _ping(110, 3.2, 1.3, (1, .5, .3)), .40)
    for i in range(34):
        _add(x, .9 + .09 * i + .04 * R.random(), _hit(.12, 200, 1500, 34), .30 * (1 - i / 40))
    return FX._norm(FX._lp(x, 4200)) * _env(len(x), .004, .7)


def moonborn():
    """Crumbs gather, click, click, faster; a round thing closes; a small bell opens its eyes."""
    x = _z(3.4)
    s, g = .05, .24
    while s < 1.9:
        _add(x, s, _hit(.07, 250, 1500, 55), .5)
        _add(x, s, _blip(300, 420, .06), .25)
        s += g
        g = max(.035, g * .88)
    _add(x, 1.95, _blip(150, 360, .32), .75)
    _add(x, 2.45, _bellm(1047, .9, 4), .55)
    _add(x, 2.62, _bellm(1319, .8, 5), .35)
    return FX._norm(x) * _env(len(x), .003, .35)


def stonehush():
    """Rocks drift and touch softly; nobody answers."""
    x = _z(3.8)
    _add(x, 0, _tone((66, 62, 70, 64), 3.8), .16)
    for s, k in ((.15, .8), (.85, 1.2), (1.30, .9), (2.2, 1.4), (2.9, .7)):
        _add(x, s, _hit(.32, 90 * k, 700 * k, 14), .8)
        _add(x, s + .01, _wood(.05, k), .4)
    return FX._norm(x) * _env(len(x), .03, .4)


def waverunners():
    """A jolt under the ground, then many small quick feet with lamps that tinkle."""
    x = _z(3.4)
    _add(x, .02, _boom(48, .9, 5), 1.)
    _add(x, .02, _hit(.5, 60, 700, 8), .6)
    for i in range(44):
        s = .55 + .062 * i
        _add(x, s, _hit(.045, 180, 1000, 70), .30 + .16 * (i % 4 == 0))
        if i % 7 == 3:
            _add(x, s, _ping(1250 + 90 * (i % 5), .16, 24), .16)
    return FX._norm(x) * _env(len(x), .002, .4)


def latefeet():
    """Two runners arrive late: flap... flap... flap, out of breath."""
    x = _z(3.0)
    for i in range(6):
        _add(x, .05 + .46 * i, _hit(.20, 90, 650, 18), .8)
        d = .26
        _add(x, .24 + .46 * i, _noise(int(d * SR), 500, 1500) * np.hanning(int(d * SR)), .26 if i % 2 else .16)
    return FX._norm(x) * _env(len(x), .004, .35)


def mountainpile():
    """Mountains fall on each other: thud, thud, thud, always higher, always quicker."""
    x = _z(3.6)
    s, g = .05, .46
    i = 0
    while s < 3.2:
        _add(x, s, _hit(.34, 60 + 9 * i, 520 + 70 * i, 12), .9)
        _add(x, s, _blip(110 * 1.09 ** i, 80 * 1.09 ** i, .14), .5)
        s += g
        g = max(.11, g * .86)
        i += 1
    return FX._norm(x) * _env(len(x), .002, .3)


def potdrill():
    """A machine out of a kitchen: spoons turn, a lid claps, the drill bites into the ground and finds its tone."""
    d = 3.8
    u = _t(d)
    sp = np.interp(u, (0, .6, 1.5, d), (4, 9, 17, 19))
    ph = np.cumsum(sp) / SR
    x = .42 * np.tanh(2 * sin(2 * pi * np.cumsum(sp * 6) / SR)) * np.interp(u, (0, .3, d), (.2, 1, 1))
    x = FX._lp(x, 900) + .40 * _noise(len(u), 120, 900) * (.5 + .5 * sin(2 * pi * ph)) * np.interp(u, (0, 1.2, 1.6, d), (0, .1, 1, .8))
    for i in range(13):
        _add(x, .1 + .28 * i, _pot(.9 + .12 * (i % 3)), .24)
    return FX._norm(x) * _env(len(x), .05, .35)


def deepcoin():
    """A coin falls into a hole: ting... ting... ting.... and one does not hear the ground."""
    x = _z(4.0)
    s, g, a = .05, .40, .8
    while s < 3.6:
        _add(x, s, _ping(1500 - 160 * s, .5, 9, (1, .3, .08)), a)
        _add(x, s + .11, _ping(1500 - 160 * s, .4, 11, (1, .2, .05)), a * .3)
        s += g
        a *= .74
        g *= 1.08
    return FX._norm(x) * _env(len(x), .002, .4)


def crystalhall():
    """Stones fall through a roof into a green hall; crystals chime one after the other."""
    x = _z(4.0)
    for i in range(12):
        _add(x, .05 + .10 * i, _hit(.16, 150, 1200, 26), .55 * (1 - i / 16))
    for i, f in enumerate((587, 880, 740, 1109, 988, 1319, 1175, 880)):
        _add(x, .75 + .33 * i, _ping(f, 1.3, 3.4, (1, .16, .03)), .34)
    return FX._norm(x) * _env(len(x), .003, .6)


def walkrock():
    """A rock that walks: a slow, low creak that never quite stops."""
    x = _z(4.0)
    _add(x, 0, _creak(3.9, 62, 74, 3, 5), .9)
    _add(x, 0, _noise(int(3.9 * SR), 60, 300) * np.hanning(int(3.9 * SR)), .35)
    _add(x, 1.5, _wood(.08, .5), .3)
    return FX._norm(x) * _env(len(x), .2, .5)


def gashiss():
    """A thin whistle from a seam, a second one, a third one: pfeee."""
    x = _z(3.2)
    for s, f, d in ((.05, 880, 1.0), (1.05, 1050, .9), (1.95, 1240, 1.1)):
        u = _t(d)
        e = np.interp(u, (0, .05, d - .1, d), (0, 1, .9, 0))
        _add(x, s, (.55 * sin(2 * pi * np.cumsum(f * (1 + .04 * u + .012 * sin(2 * pi * 7 * u))) / SR) + .40 * _noise(len(u), 900, 2600)) * e, .55)
    return FX._norm(x) * _env(len(x), .01, .2)


def bubblehall():
    """A big round hall of old gas: glass tones float, bubbles go up."""
    x = _z(4.0)
    for i, f in enumerate((392, 494, 587, 740, 659)):
        d = 2.0
        _add(x, .1 + .45 * i, _tone((f, f * 1.004), d) * np.hanning(int(d * SR)), .20)
    for i in range(9):
        _add(x, .2 + .40 * i, _blip(320 + 60 * (i * 3 % 5), 620 + 70 * (i * 3 % 5), .16), .34)
    return FX._norm(x) * _env(len(x), .05, .5)


def moonlaugh():
    """The Moon laughs: small glass balls hop down and up again."""
    x = _z(2.8)
    for k, s in enumerate((.02, .95, 1.80)):
        for i in range(6):
            _add(x, s + .115 * i, _ping((1175, 1047, 988, 1047, 1175, 1319)[i] * (1 + .06 * k), .34, 11, (1, .14, .03)), .62)
    return FX._norm(x) * _env(len(x), .002, .4)


def goldswell():
    """A sea of liquid metal: slow, thick, a golden hum; coins turn over in it."""
    x = _z(4.2)
    d = 4.2
    _add(x, 0, _tone((73, 82, 73, 65), d) + .5 * _tone((147, 164, 147, 131), d) + .22 * _tone((220, 247, 220, 196), d), .42)
    _add(x, 0, _swell(4.0, 60, 420, .5), .45)
    for s in (1.0, 1.35, 2.5, 3.1):
        _add(x, s, _ping(1050 + 130 * (s * 7 % 3), .5, 8), .15)
    return FX._norm(x) * _env(len(x), .15, .6)


def giantbreath():
    """One breath as big as a hall: in... and out."""
    d = 5.0
    u = _t(d)
    e = np.interp(u, (0, 1.9, 2.4, 2.8, 4.4, d), (0, 1, .15, .9, .35, 0))
    x = _noise(len(u), 60, 420) * e + .55 * _tone((52, 66, 60, 46), d) * e
    return FX._norm(x) * _env(len(x), .2, .5)


def ourknock():
    """We knock: knock, knock, knock; the hall gives it back, smaller and smaller; then nothing."""
    x = _z(4.6)
    for i, s in enumerate((.36, .86, 1.36)):
        _add(x, s, _wood(.09, .7), .9)
        _add(x, s, _hit(.5, 70, 700, 9), .7)
        for j, a in ((1, .34), (2, .15), (3, .06)):
            _add(x, s + .62 * j + .55, _hit(.5, 70, 420, 9), a)
    return FX._norm(x) * _env(len(x), .003, .8)


def motherknock():
    """She knocks: three times, slow, so deep that dust falls."""
    x = _z(4.4)
    for s in (.12, 1.30, 2.48):
        _add(x, s, _boom(44, 1.6, 3), 1.)
        _add(x, s, _hit(.7, 50, 420, 6), .6)
        for j in range(5):
            _add(x, s + .30 + .09 * j, _hit(.06, 500, 1700, 50), .10)
    return FX._norm(x) * _env(len(x), .003, .7)


def teasugar():
    """A lump of sugar: plop; a spoon goes round in the glass."""
    x = _z(3.0)
    _add(x, .30, _blip(520, 260, .14), .7)
    _add(x, .32, _hit(.18, 300, 1500, 22), .35)
    for i in range(10):
        _add(x, .85 + .19 * i, _ping(1240 + 90 * (i % 2), .13, 26), .30)
    return FX._norm(x) * _env(len(x), .003, .3)


def stonebiscuit():
    """A stone breaks like a biscuit; the two halves come near, nearer; not yet."""
    x = _z(3.4)
    _add(x, .05, _hit(.16, 250, 2200, 24), .9)
    for i in range(7):
        _add(x, .12 + .05 * i, _hit(.05, 400, 2000, 60), .30)
    _add(x, .7, _tone((196, 262, 330), 2.2) * np.interp(_t(2.2), (0, 1.9, 2.15, 2.2), (0, 1, 1, 0)), .30)
    return FX._norm(x) * _env(len(x), .003, .1)


def plumeride():
    """The ground pushes: a roar that grows, wind, stones that ping on the pot."""
    d = 4.2
    u = _t(d)
    x = _noise(len(u), 60, 620) * np.interp(u, (0, 1.4, 3.6, d), (.05, .8, 1, .6)) + .45 * _tone((44, 58, 82, 104), d) * np.interp(u, (0, 1.5, d), (.1, 1, .8))
    for i in range(12):
        _add(x, 1.1 + .24 * i, _ping(1300 + 150 * (i * 5 % 7), .22, 18), .20)
    return FX._norm(x) * _env(len(x), .05, .4)


def roofburst():
    """The roof bulges once, twice... and bursts: tiles, planks, a chair, diamonds."""
    x = _z(4.0)
    for s in (.30, .66):
        _add(x, s, _creak(.30, 120, 170), .5)
        _add(x, s + .10, _hit(.22, 70, 500, 16), .6)
    _add(x, 1.05, _hit(1.0, 60, 1500, 5), 1.)
    _add(x, 1.05, _boom(58, 1.0, 4), .8)
    for i in range(16):
        _add(x, 1.35 + .13 * i, _wood(.05, .7 + .09 * (i * 3 % 7)), .46 * (1 - i / 20))
        if i % 3 == 0:
            _add(x, 1.5 + .13 * i, _ping(1500 + 110 * (i % 5), .3, 14), .16)
    return FX._norm(x) * _env(len(x), .003, .5)


def moonsteps():
    """The Moon goes home on a stair of light: ding, ding, ding, each step a little higher, a little quieter."""
    x = _z(4.0)
    for i, f in enumerate((392, 440, 523, 587, 659, 784)):
        _add(x, .05 + .56 * i, _ping(f, 1.4, 3.6, (1, .20, .04)), .62 * .86 ** i)
    return FX._norm(x) * _env(len(x), .003, .6)


def lakebolt():
    """A bolt that has no thunder, only light; and then, late, a long low answer over the water."""
    x = _z(4.4)
    for s in (.05, .16, .24):
        _add(x, s, _hit(.07, 500, 2400, 45), .42)
    u = _t(3.2)
    _add(x, 1.0, _noise(len(u), 45, 240) * np.interp(u, (0, .3, 1.2, 1.7, 3.2), (0, 1, .5, .75, 0)), .9)
    return FX._norm(x) * _env(len(x), .002, .6)


def happygulp():
    """From far below: gulp... and a small satisfied hiccup."""
    x = _z(1.9)
    _add(x, .05, _blip(170, 80, .26), .9)
    _add(x, .42, _blip(120, 210, .12), .5)
    _add(x, 1.10, _blip(190, 420, .11), .9)
    _add(x, 1.16, _ping(1150, .3, 14), .16)
    return FX._norm(x) * _env(len(x), .003, .3)


NEW = {f.__name__: f for f in (threebelow, moonblink, moonblink3, planetstreet, worldcrash, moonborn, stonehush, waverunners, latefeet, mountainpile, potdrill, deepcoin, crystalhall, walkrock, gashiss, bubblehall,
                               moonlaugh, goldswell, giantbreath, ourknock, motherknock, teasugar, stonebiscuit, plumeride, roofburst, moonsteps, lakebolt, happygulp)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "C-MC-LMLMLL"),
            [("threebelow", .02, 1), ("boing", w(0) - .1, -8), ("spoon", w(1), -8), ("lidcreak", e(1) + .1, -5), ("whoosh", w(2) + .1, -9), ("onebelow", e(2) + .2, -9), ("curtainring", w(3) - .1, -8), ("squeak", w(4), -8), ("sting", w(4, -1), -9), ("drip", w(5), -6),
             ("moonblink", g(6, .3), -8), ("glasshum", w(7) - .2, -10), ("deephum", w(7, -1), -8), ("clang", w(8), -9), ("tinyfeet", w(8, -1), -9)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLLMC-ML"),
            [("glasshum", .02, -5), ("moonblink", .9, -3), ("moonblink", g(1, .24), -4), ("moonblink", g(1, .52), -5), ("moonblink3", e(1) + .02, -3), ("bellyhum", w(1, -1), -9), ("spinhall", w(2), -10), ("moonblink3", w(2, -1), -8), ("candlesout", g(3, .5), -7),
             ("squeak", w(3), -9), ("compassfan", w(4), -10), ("worldcrash", w(5, 3), -13), ("hush", g(5, .6), -9), ("quill", w(6), -9), ("moonblink", w(7), -6), ("bigong", w(8) + .1, -8), ("deephum", w(8, -1), -9), ("boing", w(9, -1), -8)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-MLLC-"),
            [("planetstreet", .02, 1), ("shopdoor", w(1), -9), ("squeak", w(1, -1), -9), ("lidstove", w(2, -1), -9), ("whoosh", w(3, 2), -9), ("whoosh", w(3, -2), -7), ("whoosh", w(3, -1), -5), ("suck", w(4), -9), ("tinybell", w(5, -1), -9), ("worldcrash", e(5) + .15, 1),
             ("lavacreep", g(6, .55), -7), ("moonblink", w(7, -1), -7), ("stonehush", w(8), -8), ("moonborn", g(8, .35), -3), ("clock", w(9), -9), ("souptick", w(9, -1), -7)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LC-LC-"),
            [("stonehush", .02, 1), ("pasteup", w(1) - .1, -6), ("hammer", w(1, -1) - .1, -9), ("paper", g(1, .6), -8), ("pebbles", w(2), -8), ("sandrun", g(2, .5), -10), ("quill", w(3), -8), ("tock", w(3, -1), -8), ("glasshum", w(4), -9),
             ("emptyframes", w(4, -1), -8), ("whoosh", w(5), -9), ("whistle", w(5, -1), -11), ("hush", w(6), -9), ("squeak", w(7, -1), -8), ("dive", w(8) - .2, -5), ("onebelow", e(8) + .35, -4)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLML"),
            [("waverunners", .02, 1), ("starsdrop", g(0, .5), -9), ("letterstop", w(1), -7), ("paper", w(1, -1), -7), ("clock", w(2), -8), ("tinybell", w(2, -1), -7), ("tinybell", e(2) + .15, -8), ("latefeet", w(3) - .2, -3), ("walkrock", w(4) - .1, -5), ("latefeet", g(4, .5), -9),
             ("syruppour", w(5), -9), ("squeak", w(5, -1), -7), ("spinhall", w(6), -9), ("bigong", w(6, 2), -9), ("bigong", w(6, -2), -8), ("boing", w(7), -7), ("glasshum", w(8), -9), ("slimerun", g(8, .45), -9)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMLLMLMC-M"),
            [("tapezip", .05, -4), ("tapezip", .9, -5), ("spinhall", w(0), -10), ("chains", w(1), -10), ("clang", g(1, .55), -9), ("moonblink", w(1, -1), -9), ("deephum", w(2), -8), ("moonblink", w(2, -1), -7), ("panhat", w(3), -10), ("bigong", w(3, -1), -9), ("spoon", w(4), -8),
             ("mountainpile", w(5) - .1, -4), ("wind", g(5, .5), -8), ("alarm", w(6) + .1, -11), ("tinyfeet", g(6, .5), -7), ("hush", w(7), -9), ("drip", w(7, -1), -6), ("swing", w(8), -9), ("moonlaugh", w(8, -1), -10)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMLMLML"),
            [("wind", .02, -2), ("onedrop", w(0, -1), -8), ("clang", w(1), -8), ("squeak", w(1, -1), -7), ("deepcoin", w(2) - .1, -3), ("threads", w(3), -9), ("whistle", w(3, -1), -11), ("bigong", w(4), -8), ("riser", g(4, .4), -11), ("tape", w(5), -8),
             ("bigchew", w(5, -1), -9), ("drill", w(6), -10), ("yearsrun", g(6, .2), -9), ("squish", w(6, -2), -7), ("enginedie", w(6, -1) - .3, -7), ("curtainring", w(7), -8), ("potdrill", w(7, -1) - .2, -4), ("cloudbonk", w(8), -9), ("tinybell", w(8, -1), -9), ("potdrill", w(9) - .1, -2),
             ("moonblink", w(9, -1), -7)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMMLMLC-LM"),
            [("crystalhall", .02, 1), ("glasshum", w(1), -9), ("crystals", w(1, -1), -8), ("gems", w(2), -6), ("coldpot", w(2, -1), -9), ("walkrock", w(3) - .1, -1), ("tick", w(3, -1), -7), ("tinyfeet", w(4), -9), ("laugh", w(4, -1), -9), ("walkrock", w(5), -5), ("goldriver", g(5, .3), -10),
             ("deephum", w(6), -7), ("whalesong", w(6, -1), -11), ("bigong", w(7), -9), ("bubble", g(7, .5), -7), ("sockpull", w(8), -5), ("splash", w(8, -1), -8), ("fanfare", e(8) + .1, -10)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMLLC-MMC-L"),
            [("gashiss", .02, -4), ("squeak", w(0, -1), -9), ("bubblehall", w(1) - .1, -1), ("bubble", w(1, -1), -7), ("creep", w(2), -9), ("bigbang", w(3), -11), ("stonebreak", g(3, .58), -7), ("slurp", e(3) + .05, -7), ("boing", w(4), -8), ("tinybell", w(5), -9), ("pour", g(5, .4), -10),
             ("tinybell", w(5, -1), -8), ("wingbeat", w(6), -7), ("birdsong", w(6, -1), -8), ("hush", w(7), -9), ("moonlaugh", w(7, -1) - .1, -5), ("moonlaugh", w(8, -1) - .3, -2), ("bubblechoir", e(8) + .1, -7)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LC-MLMLMLC-"),
            [("whoosh", .02, -5), ("glasshum", w(0), -8), ("goldswell", w(1) - .2, 0), ("bubble", w(1, -1), -7), ("machinehum", w(2), -10), ("clang", w(2, -1), -9), ("goldswell", w(3), -5), ("coins", w(3, -1), -6), ("reels", w(4), -8), ("splash", g(4, .5), -7),
             ("goldriver", w(5), -7), ("waves", g(5, .56), -8), ("slurp", w(6, -1), -8), ("twang", e(6) + .05, -9), ("hush", w(7), -9), ("giantbreath", w(8) - .1, -3)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMMLC-C-C-C-"),
            [("giantbreath", .02, 1), ("giantbreath", w(1) + .1, -4), ("boing", w(1, -1), -11), ("clang", w(2), -9), ("walkrock", w(2, 2), -8), ("clang", w(2, -1), -8), ("clang", w(3), -6), ("moonblink", w(3, -1), -7), ("paper", w(4), -8), ("deephum", w(4, -1), -7), ("tinyfeet", w(5), -8),
             ("ourknock", e(5) + .10, 1), ("glasshum", w(6), -10), ("clothfall", w(7) - .1, -9), ("snore", w(7, 2), -10), ("giantbreath", w(8) - .1, -8), ("firedies", w(8, -1), -9)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLC-LMLM"),
            [("sting", .02, -6), ("squeak", w(0), -8), ("syruppour", w(1), -9), ("swing", g(1, .5), -10), ("teasugar", w(2) - .2, -2), ("tinybell", w(3), -10), ("burp", g(3, .55), -7), ("gavel", w(4), -4), ("gavel", w(4) + .32, -5), ("spoon", w(4, -1), -8), ("machinehum", w(5), -8),
             ("counterrun", w(5, 3), -10), ("slimerun", g(5, .55), -8), ("splash", w(6) - .2, -7), ("souptick", w(6, -1), -7), ("lavacreep", w(7), -9), ("snore", g(7, .6), -10), ("fanfare", w(8), -7), ("cheer", w(8, -1), -10)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "LMLLMLC-C-C-"),
            [("rustle", .05, -5), ("chalksum", w(0), -11), ("bubble", w(1), -7), ("glassrod", w(1, -1), -9), ("stonebiscuit", w(2) - .1, -1), ("tinybell", w(3), -8), ("moonblink", w(3, -1), -7), ("holehum", w(4), -8), ("minedrip", w(4, -1), -8), ("clock", w(5), -7),
             ("sandrun", w(5, -1), -9), ("radarnight", w(6), -9), ("tick", w(6, -1), -7), ("minedrip", e(6) + .4, -8), ("onebelow", e(6) + .25 + .62 * max(.2, w(7) - .55 - e(6)), -5), ("hush", w(7), -9), ("motherknock", e(7) + .12, 2), ("giantbreath", w(8), -5), ("moonlaugh", w(8, -1), -11)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLLC-MMC-"),
            [("plumeride", .02, 1), ("scream", w(0, -1), -11), ("riser", w(1), -10), ("deephum", w(1, -1), -8), ("plumeride", w(2) - .1, -7), ("gems", w(2, -1), -7), ("crystals", w(3), -6), ("eruption", g(3, .5), -10), ("sparkchain", g(3, .7), -9), ("plumeride", w(4) - .1, -10), ("harp", w(4), -8),
             ("quill", w(5), -8), ("tinybell", w(5, -1), -8), ("moonlaugh", w(6), -7), ("plumeride", w(7) - .1, -2), ("whoosh", w(7, -1), -6), ("sting", w(8), -8), ("roofburst", w(8) + .35 * (T.dur - w(8)) - .85, 0)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMLLC-LMMLMC-"),
            [("harbourdawn", .02, 0), ("moonblink", w(0, -1), -7), ("moonsteps", w(1) - .1, -3), ("sniff", w(1, -1), -9), ("tick", w(2), -8), ("tick", g(2, .35), -8), ("spinhall", g(2, .5), -10), ("tapslap", w(3), -9), ("deephum", w(3, -1), -8), ("waves", w(4), -8), ("spoon", w(5), -8),
             ("souptick", w(5, -1), -9), ("doorknock", w(6, 2), -6), ("quill", w(7), -7), ("paper", w(7, -1), -8), ("lakebolt", w(8, 3), -2), ("lakebolt", g(8, .72), -5), ("candlesout", w(9), -7), ("lakebolt", w(9, -1), -9), ("clang", w(10), -9), ("sting", w(10, -1), -9),
             ("happygulp", max(e(10) - .2, w(10) + .72 * (T.dur - w(10))), 0)])


SCENES = {f"g{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
