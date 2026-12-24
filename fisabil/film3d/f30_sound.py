"""Story sounds of film 30, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A tick inside a soup pot, a creaking sponge boat, a stone hand on a helmet, a stone that cracks open, a truck that backs up, wheels that breathe, a heavy front door, a limping wheel, steps on a street of
months, a stadium with a horn, a house full of little doors, a hammer in an empty hall, wheels that jam, a year that runs up to the dark, a soup that swells like a sea. The rest comes from films 5 to 29."""
import numpy as np
import sfx as FX
import f29_sound                                                   # registers the sounds of films 5 to 29 as well
from f29_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, _pot, moves

SR = FX.SR
R = np.random.default_rng(30000)
sin, pi = np.sin, np.pi


def _tone(f, d):
    """A tone whose pitch follows the points f over d seconds."""
    u = _t(d)
    return sin(2 * pi * np.cumsum(np.interp(u, np.linspace(0, d, len(f)), f)) / SR)


def _creak(d, f0, f1, r0=9, r1=24):
    u = _t(d)
    return FX._lp(np.tanh(2 * _tone((f0, f1), d)), 1000) * np.hanning(len(u)) * (.35 + .65 * (_tone((r0, r1), d) > 0))


def pottick():
    """Tick, tick inside a full pot; a wooden spoon touches the rim."""
    x = _z(3.6)
    for i in range(4):
        _add(x, .05 + i, _wood(.06, 1.7), .8)
        _add(x, .06 + i, _ping(600, .25, 15), .35)
        _add(x, .22 + i, _blip(280, 520, .09), .30)
    _add(x, 2.45, _pot(1.0), .7)
    return FX._norm(FX._lp(x, 2600)) * _env(len(x), .003, .3)


def spongeboat():
    """Ropes hum, a wooden boat creaks on the swell, a brass helmet is screwed on."""
    d = 3.8
    t = _t(d)
    x = .22 * _noise(len(t), 150, 700) * (.6 + .4 * sin(2 * pi * .5 * t))
    _add(x, .2, _creak(1.0, 120, 180), .40)
    _add(x, 1.5, _creak(.8, 150, 110), .32)
    for i in range(3):
        _add(x, 2.5 + .34 * i, _tone((300, 420), .26) * np.hanning(len(_t(.26))), .16)
        _add(x, 2.74 + .34 * i, _ping(740, .2, 18), .45)
    return FX._norm(x) * _env(len(x), .05, .3)


def stoneknock():
    """Deep water, slow bubbles; a stone hand knocks on a brass helmet: tok, tok, tok."""
    d = 3.6
    x = .22 * _noise(int(d * SR), 60, 260)
    for s in (.2, .9, 1.3, 2.9):
        for j in range(3):
            _add(x, s + .09 * j, _blip(240 + 50 * j, 520 + 60 * j, .10), .35)
    for i in range(3):
        _add(x, 1.9 + .24 * i, _ping(430, .35, 11) + .6 * np.pad(_wood(.05, 1.0), (0, len(_t(.35)) - len(_wood(.05, 1.0)))), .75)
    return FX._norm(x) * _env(len(x), .05, .4)


def drystone():
    """A quiet hall; a dry stone ticks, ticks, and breaks open."""
    x = .03 * _noise(int(3.0 * SR), 120, 500)
    for s in (.35, .95, 1.30, 1.52, 1.66):
        _add(x, s, _hit(.05, 400, 1700, 60), .5)
    _add(x, 1.80, _hit(.45, 120, 1500, 11), 1.)
    for i in range(12):
        _add(x, 1.95 + .8 * R.random(), _hit(.05, 400, 1600, 60), .30)
    return FX._norm(x) * _env(len(x), .02, .3)


def truckback():
    """A very heavy truck backs up: beep, beep, beep; it sinks on its springs."""
    d = 3.8
    t = _t(d)
    x = .45 * FX._lp(np.tanh(2 * sin(2 * pi * 46 * t)) * (.7 + .3 * sin(2 * pi * 11.5 * t)), 500) * np.interp(t, (0, 2.6, 3.1, d), (1, 1, .3, 0))
    for i in range(4):
        u = _t(.28)
        _add(x, .1 + .62 * i, (sin(2 * pi * 880 * u) + .25 * sin(2 * pi * 1760 * u)) * np.minimum(1, np.minimum(u, .28 - u) / .02), .20)
    _add(x, 2.75, _noise(int(.7 * SR), 300, 1500) * np.exp(-_t(.7) * 5), .4)
    _add(x, 2.70, _creak(.6, 170, 80), .4)
    return FX._norm(x) * _env(len(x), .05, .2)


def wheeltown():
    """A small door, an echo; then a whole town of wheels turns: soft ticks in four speeds over a warm hum."""
    d = 4.2
    t = _t(d)
    x = _z(d)
    _add(x, .03, _creak(.5, 190, 260), .4)
    _add(x, .60, _wood(.08, .9), .8)
    _add(x, .85, _wood(.08, .9), .3)
    for p, k, g in ((.50, 1.0, .5), (.25, 1.5, .28), (.1667, 2.0, .16), (.75, .7, .55)):
        s = 1.1
        while s < d - .1:
            _add(x, s, _wood(.04, k), g)
            s += p
    x += .16 * (sin(2 * pi * 82 * t) + .5 * sin(2 * pi * 123 * t)) * np.interp(t, (0, 1, 2, d), (0, 0, 1, 1)) * (.8 + .2 * sin(2 * pi * .8 * t))
    return FX._norm(x) * _env(len(x), .003, .5)


def skydoor():
    """A heavy double door opens; small stars ring one after the other."""
    x = _z(4.0)
    _add(x, .03, _hit(.3, 60, 500, 12), .8)
    _add(x, .25, _creak(1.5, 85, 130, 7, 16), .55)
    for i, f in enumerate((784, 988, 1175, 1319, 1568, 1319, 1760)):
        _add(x, 1.5 + .24 * i, _ping(f, 1.0, 4.5, (1, .15, .04)), .30)
    return FX._norm(x) * _env(len(x), .003, .4)


def limpwheel():
    """A wheel that limps: tick, tock-tock, tick."""
    x = _z(3.6)
    for i in range(4):
        s = .05 + .88 * i
        _add(x, s, _wood(.06, 1.6), .9)
        _add(x, s + .42, _wood(.06, 1.1), .8)
        _add(x, s + .56, _wood(.05, 1.0), .6)
        _add(x, s + .42, _creak(.24, 260, 200, 20, 20), .16)
    return FX._norm(x) * _env(len(x), .003, .3)


def monthstreet():
    """Steps on a stone street, round and round; at every sixth door a low bell."""
    x = _z(4.0)
    for i in range(12):
        s = .05 + .31 * i
        _add(x, s, _hit(.07, 180, 1300, 34), .5 if i % 2 else .65)
        if i % 6 == 2:
            _add(x, s, _ping(220, 1.6, 2.6, (1, .5, .2)), .55)
    return FX._norm(x) * _env(len(x), .003, .5)


def stadium():
    """A far crowd like the sea; a horn calls three notes."""
    d = 4.0
    t = _t(d)
    x = .45 * _noise(len(t), 300, 1400) * np.interp(t, (0, 1.0, 2.6, 3.2, d), (.3, .6, .5, 1, .5)) * (.8 + .2 * sin(2 * pi * 3.1 * t) * sin(2 * pi * .7 * t))
    s = .5
    for f, l in ((196, .34), (262, .34), (392, 1.0)):
        u = _t(l)
        h = sum(a * sin(2 * pi * f * k * u) for k, a in ((1, 1), (2, .6), (3, .4), (4, .15)))
        _add(x, s, h * np.minimum(1, np.minimum(u / .04, (l - u) / .10)), .26)
        s += l + .06
    return FX._norm(np.tanh(x)) * _env(len(x), .1, .4)


def manydoors():
    """Fifteen little doors open and shut like in an old farce."""
    x = _z(3.6)
    for i in range(13):
        s = .03 + .26 * i + R.uniform(-.03, .03)
        _add(x, max(0, s), _creak(.16, R.uniform(220, 380), R.uniform(260, 460), 18, 26), .28)
        _add(x, max(0, s) + .15, _wood(.06, R.uniform(.8, 1.5)), .8)
    return FX._norm(x) * _env(len(x), .003, .2)


def emptyhall():
    """One hammer in an endless hall: tang... and its echo, four times, smaller."""
    x = _z(4.4)
    for s in (.05, 2.2):
        for j in range(5):
            _add(x, s + .37 * j, FX._lp(_ping(520, 1.0, 5 + j), 2400 - 350 * j), .8 * .52 ** j)
    x += .03 * _noise(len(x), 80, 300)
    return FX._norm(x) * _env(len(x), .003, .6)


def bronzepour():
    """Fire breathes; liquid metal runs into a mould and sings as it cools."""
    d = 3.6
    t = _t(d)
    x = .30 * _noise(len(t), 60, 420) * (.8 + .2 * sin(2 * pi * 5 * t))
    x += .55 * _noise(len(t), 350, 1500) * np.interp(t, (0, .4, .7, 2.0, 2.4, d), (0, 0, 1, .8, .1, 0))
    for i in range(18):
        _add(x, .6 + 1.5 * R.random(), _blip(R.uniform(160, 260), R.uniform(300, 480), .10), .30)
    _add(x, 2.4, _tone((900, 640), 1.0) * np.hanning(len(_t(1.0))), .10)
    return FX._norm(np.tanh(x)) * _env(len(x), .05, .3)


def gearjam():
    """Big wheels run... krrk. A jerk, one more; dust; a tooth jumps away: ping, ping, ping."""
    x = _z(3.8)
    for i in range(6):
        _add(x, .02 + .16 * i, _wood(.05, 1.0 + .4 * (i % 2)), .6)
    _add(x, .92, _creak(.30, 140, 70, 40, 14), 1.0)
    _add(x, 1.00, _hit(.35, 60, 900, 12), 1.0)
    _add(x, 1.34, _creak(.22, 110, 60, 30, 12), .6)
    _add(x, 1.40, _hit(.25, 60, 700, 16), .6)
    s, g = 1.85, .42
    for j in range(6):
        _add(x, s, _ping(1250, .30, 11), .45 * .75 ** j)
        s += g
        g *= .68
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .3)


def oildrop():
    """One drop of oil grows, falls, blub; a wheel sighs."""
    x = _z(2.6)
    _add(x, .05, _tone((500, 300), .9) * np.hanning(len(_t(.9))), .08)
    _add(x, .98, _blip(360, 820, .10), .8)
    _add(x, 1.12, _blip(300, 600, .08), .3)
    _add(x, 1.5, _creak(.8, 120, 230, 12, 40), .35)
    return FX._norm(x) * _env(len(x), .003, .3)


def allturns():
    """The wheels start again: slow, faster, all of them; small bells on top."""
    d = 3.4
    x = _z(d)
    s, g = .02, .34
    i = 0
    while s < d - .1:
        _add(x, s, _wood(.045, (1.0, 1.5, 1.2, 1.9)[i % 4]), .6)
        s += g
        g = max(.075, g * .88)
        i += 1
    for i, f in enumerate((523, 659, 784, 1047, 1319)):
        _add(x, 1.3 + .22 * i, _ping(f, .9, 5, (1, .2, .05)), .34)
    return FX._norm(x) * _env(len(x), .003, .4)


def yeartick():
    """Tick, tick, faster and faster, then birds that fall silent, and one deep note: dark."""
    d = 4.2
    x = _z(d)
    s, g = .02, .30
    while s < 2.5:
        _add(x, s, _wood(.035, 1.6), .55)
        s += g
        g = max(.035, g * .90)
    for i in range(9):
        q = .5 + 1.9 * R.random()
        _add(x, q, _blip(R.uniform(1300, 1700), R.uniform(1500, 2100), .08), .10 * (1 - q / 3))
    u = _t(1.6)
    _add(x, 2.6, (sin(2 * pi * 73.4 * u) + .6 * sin(2 * pi * 110 * u) + .3 * sin(2 * pi * 146.8 * u)) * np.minimum(1, u / .06) * np.exp(-1.6 * u), .9)
    return FX._norm(np.tanh(x)) * _env(len(x), .003, .3)


def soupsea():
    """The soup swells, slowly, like a sea: gurgle, a long rising wave, no break."""
    d = 4.4
    t = _t(d)
    x = .75 * _noise(len(t), 90, 900) * np.interp(t, (0, 1.2, 3.8, d), (.05, .25, 1, .9)) * (.75 + .25 * sin(2 * pi * .55 * t))
    x += .30 * sin(2 * pi * np.cumsum(np.interp(t, (0, d), (48, 96))) / SR) * np.interp(t, (0, 1, d), (0, .4, 1))
    for i in range(22):
        _add(x, 3.4 * R.random(), _blip(R.uniform(140, 260), R.uniform(300, 560), .12), .35)
    return FX._norm(np.tanh(x)) * _env(len(x), .1, .15)


NEW = {f.__name__: f for f in (pottick, spongeboat, stoneknock, drystone, truckback, wheeltown, skydoor, limpwheel, monthstreet, stadium, manydoors, emptyhall, bronzepour, gearjam, oildrop, allturns, yeartick, soupsea)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLMLML"),
            [("pottick", .02, 1), ("whoosh", w(1), -9), ("spoon", w(1, -1), -6), ("squeak", w(2), -8), ("riser", w(3), -10), ("coins", w(3, -1), -9), ("clock", w(4, -1), -7), ("candlesout", g(5, .3), -8), ("bigong", w(5, -1), -9), ("tinyfeet", w(6, -1), -7), ("boing", w(7), -8), ("stamp", w(8, -1), -6), ("lidcreak", w(9, -1), -7)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLC-"),
            [("spongeboat", .02, 1), ("gulls", w(0), -9), ("squeak", w(1), -8), ("splash", w(2), -9), ("wind", g(2, .5), -10), ("squish", w(3), -6), ("fishheap", w(3, -1), -9), ("bubble", w(4), -7), ("scream", w(4, -1), -9), ("hush", w(5), -9), ("deephum", w(6), -8), ("tinyfeet", w(7), -7), ("boom", w(8), -11), ("splash", g(8, .5), -7), ("sting", w(8, -1), -4), ("creep", w(9), -8)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLM"),
            [("stoneknock", .02, 1), ("ping", w(0), -9) if "ping" in FX.FX else ("tinybell", w(0), -8), ("pebbles", w(1), -8), ("lidcreak", w(2), -8), ("wavetired", g(2, .4), -9), ("coins", w(3, -1), -7), ("glasshum", w(4), -9), ("neigh", g(4, .5), -10), ("flump", w(4, -1), -6), ("boing", w(5), -8), ("stonebreak", w(6, -1), -10), ("shrink", w(7), -8), ("scalejoy", w(8), -9), ("sting", w(8, -1), -7), ("burp", w(9), -7)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMLMLM"),
            [("drystone", .02, 1), ("paper", w(0), -8), ("stonebreak", w(0, -1), -5), ("squeak", w(1), -8), ("creep", w(2), -8), ("teeth", w(2, -1), -5), ("bigchew", w(3, -1), -7), ("clock", w(4, -1), -7), ("jingle", w(5), -6), ("gavel", w(6), -6), ("laugh", w(6, -1), -9), ("tinyfeet", w(7), -8), ("munch", w(7, -1), -8), ("wind", w(8), -9), ("lonely", w(8, -1), -8)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMC-LML"),
            [("truckback", .02, 1), ("hum", w(0), -10), ("tick", w(1), -6), ("lampson", w(1, -1), -7), ("thud", w(2, -1), -4), ("paper", w(3, -1), -7), ("whistle", w(4), -11), ("carpast", g(4, .5), -9), ("horn", w(5), -10), ("cymbals" if "cymbals" in FX.FX else "clang", w(5, -1), -8), ("machinehum", w(6) - .3, -8), ("harp", w(6, 1), -7), ("tinyfeet", w(7), -8), ("candlesout", w(8), -9), ("drums", w(9), -8), ("riser", w(9, -1), -9)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLML"),
            [("wheeltown", .02, 1), ("echo", w(0), -7), ("hush", w(1), -8), ("squeak", w(2), -7), ("yearsrun", g(3, .4), -8), ("twang", w(4), -8), ("fanfare", w(4, -1), -9), ("earthbell", w(5), -8), ("panspin", w(6, -1), -7), ("tinybell", w(7, -1), -6), ("sneeze", w(8), -8), ("bubble", w(8, -1), -7)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMLM"),
            [("skydoor", .02, 1), ("harp", w(0, -1), -8), ("tinybell", w(1, -1), -7), ("scalejoy", w(2), -9), ("squeak", w(3), -8), ("glasshum", w(4), -9), ("bells", w(4, -1), -7), ("boing", w(5), -7), ("orbit" if "orbit" in FX.FX else "soundring", w(6), -9), ("pfff", w(7), -7), ("pebbles", w(8), -6), ("wind", w(8, -1), -8), ("coins", w(9, -1), -6)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLMLMLC-"),
            [("limpwheel", .02, 1), ("squeak", w(0), -8), ("runup", w(1), -9), ("clang", w(2) - .1, -3), ("fanfare", w(2, -1), -8), ("lonely", w(3), -8), ("hiccup", w(4), -8), ("tinyfeet", w(4, -1), -7), ("limpwheel", w(5), -9), ("whoosh", w(5, -1), -8), ("yawn", w(6), -7), ("starout", w(7), -7), ("slurp", w(7, -1), -8), ("creep", w(8), -9), ("tick", w(9), -5), ("tinybell", w(9, -1), -6), ("boing", w(10, -1), -6)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLC-LMLM"),
            [("monthstreet", .02, 1), ("curtainring", w(0), -7), ("twist", w(0, -1), -8), ("squeak", w(1), -8), ("countdown", w(2), -9), ("coins", w(3), -9), ("clatter" if "clatter" in FX.FX else "pebbles", w(3, -1), -6), ("yearsrun", w(4), -8), ("bigong", w(4, -1), -5), ("reels", w(5), -8), ("quill", w(6), -7), ("bells", g(6, .5), -10), ("candlesout", w(7, -1), -7), ("oldalarm", w(8, -1), -9), ("plugpop", e(8) + .1, -6)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLMC-"),
            [("stadium", .02, 1), ("cheer", w(0, -1), -8), ("boing", w(1), -8), ("horn", w(2), -11), ("runup", w(2, -1) - .2, -7), ("whistle", w(3, -1), -11), ("growup", w(4), -8), ("bells", w(4, -1), -8), ("rewind", w(5, -1) - .2, -7), ("tick", w(6), -6), ("clap", w(7), -8), ("tinyfeet", w(8), -8), ("flump", w(8, -1), -6)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MLMC-LLMLM"),
            [("manydoors", .02, 1), ("doorknock", w(0), -8), ("lidcreak", w(1), -8), ("ember", w(1, -1), -8), ("creep", w(2), -8), ("hush", w(3), -9), ("quill", w(4, -1), -6), ("tinybell", w(5), -7), ("harp", w(5, -1), -7), ("unroll", w(6), -6), ("paper", w(6, -1), -6), ("machinehum", w(7), -9), ("scalejoy", w(7, -1), -9), ("deskbell", w(8), -6), ("slime", w(8, -1), -9)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLC-LM"),
            [("emptyhall", .02, 1), ("squeak", w(0), -9), ("wind", w(1, -1), -7), ("knock", w(2), -7), ("tinybell", g(2, .5), -8), ("pebbles", w(3), -8), ("bronzepour", g(3, .4), -2), ("sizzle", w(4), -7), ("boing", w(4, -1), -7), ("deephum", w(5), -8), ("bubble", g(5, .5), -7), ("thud", w(5, -1), -7), ("bubblechoir", w(6), -10), ("whalesong", w(7), -11), ("coins", w(8), -7), ("splash", w(8, -1), -5)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "C-MLMLMLC-L"),
            [("gearjam", .02, 2), ("clang", w(0, -1), -8), ("creep", w(1), -9), ("spark", w(1, -1), -7), ("machinehum", w(2), -11), ("cricket", w(2, -1), -9), ("countdown", w(3), -10), ("till", w(4), -6), ("shutter", w(4, -1), -6), ("crystals", w(5), -8), ("harp", w(5, -1), -9), ("lonely", w(6), -8), ("tinybell", w(6, -1), -8), ("oildrop", w(7), -1), ("allturns", w(8) - .2, -1), ("cheer", w(8, -1), -10)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMLMLML"),
            [("yeartick", .02, 1), ("clock", w(0), -9), ("crickets", w(0, -1), -10), ("yearsrun", w(1), -6), ("fanfare", w(2, -1), -7), ("harp", w(2, 1), -9), ("waves", w(3), -9), ("flatjump", w(3, -1), -7), ("drywind", w(4), -9), ("flump", w(5, -1), -7), ("sting", w(6), -8), ("bigong", w(6, -1), -6), ("snore", w(7, -1), -7), ("ding", w(8), -7), ("bong", e(9) + .05, -5)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLLMLMC-"),
            [("pottick", .02, 0), ("bubble", w(0, -1), -7), ("jingle", w(1), -7), ("bubblechoir", w(2), -10), ("wash", w(2, -1), -8), ("machinehum", w(3), -10), ("coo", w(4), -7), ("starout", w(5), -7), ("tinybell", w(5, -1), -7), ("lidcreak", w(6), -7), ("spoon", w(7), -6), ("paper", w(7, -1), -6), ("thunder", w(8), -9), ("floodwall", g(8, .4), -7), ("laugh", w(9), -8), ("bloop", w(9, -1), -6), ("soupsea", w(10) + .3, 1)])


SCENES = {f"e{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
