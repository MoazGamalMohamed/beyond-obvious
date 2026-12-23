"""Story sounds of film 19, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A border post on an island one day old: a barrier that comes down on anybody, ash that shoots out of the sea in fingers, a sea that bites, a river of rock that creeps and cracks, a sky full of gulls, seals.
The rest comes from films 5 to 18."""
import numpy as np
import sfx as FX
import f18_sound                                                   # registers the sounds of films 5 to 18 as well

SR = FX.SR
R = np.random.default_rng(19000)
_env = f18_sound._env
moves = f18_sound.moves


def _noise(n, a, b):
    return FX._norm(FX._bp(R.standard_normal(n), a, b))


def _add(x, s, y, a=1.):
    k = int(s * SR)
    m = min(len(y), len(x) - k)
    if m > 0:
        x[k:k + m] += a * y[:m]


def barrier():
    """A border pole comes down: chain, whoosh, clank, and the pole trembles."""
    n = int(1.7 * SR)
    t = np.arange(n) / SR
    x = .30 * _noise(n, 300, 1800) * np.interp(t, (0, .10, .42, .46), (0, .3, 1, 0))
    for i in range(9):
        u = np.arange(int(.03 * SR)) / SR
        _add(x, .02 + .046 * i, np.sin(2 * np.pi * R.uniform(2300, 3900) * u) * np.exp(-u * 150), .32)
    v = np.arange(int(1.2 * SR)) / SR
    hit = sum(a * np.sin(2 * np.pi * f * v) * np.exp(-v * d) for f, a, d in ((168, 1, 9), (431, .7, 11), (913, .45, 15), (1720, .3, 24)))
    _add(x, .45, hit * (1 + .5 * np.sin(2 * np.pi * 17 * v)), 1.)
    return FX._norm(x) * _env(n, .005, .3)


def ashjets():
    """Water meets fire under the sea: dull knocks, and after each a jet of ash that tears up and rains back."""
    n = int(3.4 * SR)
    t = np.arange(n) / SR
    x = .25 * _noise(n, 30, 160)
    for s, a in ((.05, 1.), (.62, .7), (1.05, .9), (1.75, .75)):
        u = np.arange(int(1.5 * SR)) / SR
        j = 1.2 * np.sin(2 * np.pi * np.cumsum(38 + 90 * np.exp(-u * 30)) / SR) * np.exp(-u * 7) + .8 * _noise(len(u), 200, 3200) * np.interp(u, (0, .03, .35, 1.5), (0, 1, .45, 0))
        _add(x, s, j, a)
    return FX._norm(np.tanh(1.3 * x)) * _env(n, .01, .8)


def seabite():
    """The sea opens its mouth, and bites: a rush of water inwards, teeth, wood that breaks, a gulp."""
    n = int(2.0 * SR)
    t = np.arange(n) / SR
    x = .7 * _noise(n, 250, 4200) * np.interp(t, (0, .10, .62, .68, 2.), (0, .2, 1, .15, 0))
    u = np.arange(int(.14 * SR)) / SR
    _add(x, .66, _noise(len(u), 900, 7000) * np.exp(-u * 40) + np.sin(2 * np.pi * 130 * u) * np.exp(-u * 25), 1.3)
    for _ in range(9):
        q = np.arange(int(.02 * SR)) / SR
        _add(x, .67 + .12 * R.random(), np.sin(2 * np.pi * R.uniform(700, 1900) * q) * np.exp(-q * 190), .7)
    g = np.arange(int(.28 * SR)) / SR
    _add(x, 1.25, np.sin(2 * np.pi * np.cumsum(240 - 520 * g) / SR) * np.sin(np.pi * g / .28), .8)
    return FX._norm(x) * _env(n, .02, .3)


def lavacreep():
    """A slow river of rock: deep flow, and a skin of glass that cracks all the time."""
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    x = .55 * _noise(n, 35, 210) * (.8 + .2 * np.sin(2 * np.pi * .7 * t)) + .10 * _noise(n, 3000, 9000)
    for _ in range(120):
        q = np.arange(int(.018 * SR)) / SR
        _add(x, 3.4 * R.random(), np.sin(2 * np.pi * R.uniform(2600, 7200) * q) * np.exp(-q * R.uniform(180, 420)), R.uniform(.1, .5))
    return FX._norm(x) * _env(n, .3, .9)


def gulls():
    """A sky full of gulls, near and far, each with its own cry."""
    n = int(4.2 * SR)
    x = np.zeros(n)
    for _ in range(26):
        s, d, f, a = 3.4 * R.random(), R.uniform(.16, .40), R.uniform(900, 1700), R.uniform(.15, 1) ** 1.6
        for k in range(R.integers(1, 5)):
            u = np.arange(int(d * SR)) / SR
            ff = f * (1 + .35 * np.sin(np.pi * u / d) - .25 * u / d)
            p = 2 * np.pi * np.cumsum(ff) / SR
            _add(x, s + k * d * 1.15, (np.sin(p) + .55 * np.sin(2 * p) + .35 * np.sin(3 * p) + .2 * np.sin(4 * p)) * np.sin(np.pi * u / d) ** .7, a * .8 ** k)
    return FX._norm(x) * _env(n, .1, .8)


def sealbark():
    """Two seals: ouh, ouh... and a small one answers."""
    n = int(2.2 * SR)
    x = np.zeros(n)
    for s, d, f, a in ((.05, .34, 210, 1), (.48, .30, 225, .9), (1.10, .26, 420, .6), (1.44, .30, 445, .55)):
        u = np.arange(int(d * SR)) / SR
        p = 2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(np.pi * u / d))) / SR
        y = sum(np.sin(k * p) / k ** .8 for k in range(1, 9)) * (.75 + .25 * np.sin(2 * np.pi * 34 * u))
        _add(x, s, FX._bp(y, 180, 2200) * np.sin(np.pi * u / d) ** .6, a)
    return FX._norm(x) * _env(n, .01, .2)


def capsplat():
    """Something small falls a long way, whistles, and hits a cap."""
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    x = .35 * np.sin(2 * np.pi * np.cumsum(np.interp(t, (0, .95, 1.6), (2100, 700, 700))) / SR) * np.interp(t, (0, .1, .90, .95), (0, .6, 1, 0))
    u = np.arange(int(.35 * SR)) / SR
    _add(x, .96, _noise(len(u), 250, 3600) * np.exp(-u * 28) + .8 * np.sin(2 * np.pi * np.cumsum(330 - 420 * u) / SR) * np.exp(-u * 18), 1.1)
    return FX._norm(x) * _env(n, .02, .2)


def ghostcloud():
    """Inside a thunder cloud: a wind that turns, far thunder, hail on silk."""
    n = int(3.8 * SR)
    t = np.arange(n) / SR
    x = .55 * _noise(n, 160, 900) * (.55 + .45 * np.sin(2 * np.pi * .8 * t)) + .8 * _noise(n, 28, 120) * np.interp(t, (0, .3, .7, 1.8, 2.1, 3.8), (0, 1, .3, .2, .9, 0))
    for _ in range(150):
        q = np.arange(int(.012 * SR)) / SR
        _add(x, 3.6 * R.random(), _noise(len(q) + 40, 1500, 8000)[:len(q)] * np.exp(-q * 380), R.uniform(.1, .55))
    return FX._norm(x) * _env(n, .1, .6)


NEW = dict(barrier=barrier, ashjets=ashjets, seabite=seabite, lavacreep=lavacreep, gulls=gulls, sealbark=sealbark, capsplat=capsplat, ghostcloud=ghostcloud)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    m = [("cut", 0, w(0) - .5)] + moves(T, "LMLMLMLMLM")
    m[1] = ("lift", w(0) - .4, e(0))
    return (m, [("wind", .1, -4), ("lonely", .5, -8), ("siren", 1.2, -7), ("barrier", w(0) - 1.1, -1), ("stamp", w(0, -1), -5), ("squish", w(1, 1), -7), ("laugh", w(1, -1), -13), ("boing", w(2), -5), ("whoosh", w(3), -7), ("wind", w(3, 3), -6), ("spoon", w(4), -5), ("flump", w(4, -1), -6), ("march", w(5), -8), ("stamp", w(5, 4), -6), ("sting", w(6), -7), ("whistle", w(6, 4), -8), ("rewind", w(7), -5), ("coo", w(8), -6), ("lidcreak", w(8, 1), -9), ("tinybell", w(9), -7), ("burp", w(9, -1), -7)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMLMLM-C"),
            [("waves", .1, -4), ("engines", .6, -9), ("gull", w(0, 4), -8), ("sizzle", w(1), -5), ("lidcreak", w(1, 2), -8), ("clang", w(1, -1), -9), ("sting", w(2, 4), -7), ("fizz", w(3), -5), ("camel", w(3, -1), -12), ("engines", w(4), -7), ("splash", w(4, 3), -4), ("trumpet", w(5), -9), ("wash", w(5, -1), -4), ("bubble", w(6), -5), ("rumble", w(6, 2), -5), ("groan", w(6, -1), -7), ("harp", w(7), -8), ("squish", w(7, -1), -6), ("tick", w(8), -7), ("whoosh", w(8, 2), -7), ("ashjets", e(8) + .5, -2), ("ashjets", w(9), 0), ("splash", w(9, -1), -4)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLC-LMLML"),
            [("waves", .1, -7), ("quill", w(0, 1), -6), ("paper", w(0, -1), -6), ("splash", w(1), -4), ("bubble", w(1, 2), -4), ("deephum", w(1, -1), -7), ("lidcreak", w(2), -5), ("rumble", w(2, 2), -5), ("lavacreep", w(3), -3), ("sizzle", w(4), -4), ("glassrain", w(4, -1), -8), ("tinybell", w(5), -7), ("boom", w(5, -1), -2), ("jet", e(5) + .15, -2), ("ashjets", e(5) + .5, -2), ("wind", w(6), -6), ("whistle", w(6, 1), -8), ("whoosh", w(7), -5), ("propel", w(7, 3), -8), ("pebbles", w(8), -4), ("dig", w(8, 2), -5), ("bubble", w(9), -4), ("yawn", w(9, 3), -7), ("bells", w(10), -6), ("cheer", w(10, -1), -9)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMLM-LMLMLM"),
            [("rumble", .1, -4), ("deephum", w(0), -7), ("tinybell", w(0, -1), -7), ("stamp", w(1, 2), -3), ("stamp", w(1, 3), -2), ("barrier", w(1, 2) - .3, -5), ("pebbles", w(2), -4), ("ashjets", w(2, 1), -7), ("boing", w(3), -6), ("camera", w(3, -1), -6), ("splash", w(4), -5), ("camera", w(4, 3), -5), ("flashes", w(4, -1), -7), ("tape", w(5), -9), ("whistle", w(5, 2), -7), ("sniff", w(6, 1), -5), ("groan", w(6, -2), -6), ("sneeze", e(6) + .4, 0), ("smash", e(6) + 1.3, -3), ("clang", e(6) + 1.7, -5), ("taptap", w(7), -5), ("scream", w(7, 1), -13), ("clock", w(8), -5), ("ding", w(8, -1), -4), ("harp", w(9), -8), ("fizz", w(9, -1), -7), ("march", w(10), -5), ("knock", w(10, -1), -6), ("lidcreak", w(11), -8), ("sting", w(11, -1), -8), ("pebbles", w(12), -2), ("knock", w(12, 1), -4), ("taptap", w(12, -1), -5)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLMLMLMLM"),
            [("thunder", .1, -9), ("coo", w(0), -7), ("waves", w(1), -8), ("creep", w(1, 3), -5), ("riser", e(1) - .6, -8), ("seabite", e(1) + .25, 0), ("splash", w(2), -4), ("drip", w(2, -1), -5), ("bubble", w(3), -5), ("lonely", w(3, -1), -8), ("wail", w(4), -10), ("leak", w(4, 1), -5), ("pop", w(5, 0), -4), ("splash", w(5, 1), -5), ("pop", w(5, 3), -4), ("splash", w(5, -1), -4), ("wind", w(6), -4), ("clang", w(6, -1), -7), ("groan", w(7), -7), ("slurp", w(7, -2), -3), ("lidcreak", w(8), -7), ("snap", w(8, 1), -6), ("spoon", w(9), -5), ("fizz", w(9, 3), -5), ("knock", w(10), -4), ("pebbles", w(10, 1), -4), ("thunder", w(11), -5), ("wind", w(11, 2), -6), ("clang", w(11, -2), -6)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "LMCMLM-LMLL"),
            [("tape", .2, -6), ("clang", w(0, -1), -6), ("squish", w(1), -7), ("sizzle", w(1, 2), -4), ("waves", w(1, -1), -7), ("cricket", w(2, 1), -9), ("pop", w(2, -1), -6), ("lavacreep", w(3), -1), ("fireball", w(4), -7), ("chew", w(4, 1), -4), ("snap", w(4, -1), -4), ("lavacreep", w(5), -5), ("clang", w(5, 3), -6), ("wash", e(5) + .1, -2), ("teeth", e(5) + .8, 0), ("glassrain", e(5) + 1.0, -6), ("laugh", w(6), -8), ("tinybell", w(6, -1), -6), ("groan", w(7), -5), ("swing", w(7, 2), -7), ("waves", w(7, -1), -6), ("cheer", w(8), -9), ("tick", w(8, 2), -6), ("drums", w(9), -6), ("trumpet", w(9, -1), -7), ("cheer", w(9, -1) + .3, -7)])


def s07(T):
    w, e = T.w, T.we
    return (moves(T, "CMLMLMMLMLML"),
            [("sting", .1, -5), ("tape", w(0, 1), -7), ("coo", w(1), -9), ("knock", w(2), -3), ("spark", w(2, 1), -6), ("boing", w(2, -1), -6), ("groan", w(3), -7), ("pop", w(3, -1), -5), ("stamp", w(4), -3), ("stamp", w(4, 1), -3), ("stamp", w(4, 2), -3), ("mudsong", w(5), -7), ("squish", w(5, 2), -4), ("pebbles", w(5, -2), -8), ("sizzle", w(6), -5), ("hiss", w(6, 2), -6), ("icesing", w(6, -1), -8), ("ding", w(7), -5), ("sniff", w(7, 1), -6), ("tinybell", w(8), -6), ("whoosh", w(8, -1), -8), ("tick", w(9), -6), ("squish", w(9, 1), -6), ("harp", w(10, 2), -7), ("cheer", w(10, -1), -9), ("clang", w(11), -5), ("paper", w(11, 1), -5), ("stamp", w(11, -1), -4)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMMLMLML"),
            [("trumpet", .1, -6), ("barrier", w(0), -4), ("wind", w(0, -1), -6), ("wind", w(1), -5), ("drag", w(1, 2), -7), ("stamp", w(2), -5), ("paper", w(2, 1), -4), ("knock", w(2, -1), -4), ("waves", e(2) + .1, -5), ("snore", e(2) + .5, -3), ("drip", e(2) + 2.0, -1), ("boing", w(3), -4), ("paper", w(3, 1), -4), ("deskbell", w(3, -1), -6), ("whoosh", w(4), -6), ("boing", w(4, -1), -7), ("tinybell", w(5), -7), ("seedroll", w(5, 1), -5), ("harp", w(5, 3), -7), ("stamp", w(6), -4), ("quill", w(6, 2), -6), ("stamp", w(6, -1), -4), ("birdsong", w(7), -11), ("harp", w(7, 2), -7), ("cheer", w(8), -9), ("bells", w(8, -1), -7), ("ashjets", w(9), -2), ("boom", w(9, 2), -3), ("clang", w(9, -1), -6), ("pebbles", w(10), -5), ("creep", w(10, 1), -8)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "LMLM-LMMLMLM"),
            [("waves", .1, -5), ("horn", w(0), -6), ("whoosh", w(0, 1), -7), ("seabite", w(1, 3), -4), ("splash", w(1, -1), -5), ("paper", w(2), -4), ("unroll", w(2, 1), -5), ("tick", w(3), -7), ("swarm", w(3, 2), -7), ("taptap", e(3) + .1, -3), ("swarm", e(3) + .4, -3), ("jingle", e(3) + 1.0, -8), ("lidcreak", w(4), -6), ("boing", w(4, -1), -6), ("deskbell", w(5), -4), ("feelers", w(5, 1), -5), ("whistle", w(5, -1), -9), ("tape", w(6), -6), ("tinybell", w(6, -1), -6), ("quill", w(7), -7), ("cricket", w(7, -1), -9), ("dig", w(8), -5), ("march", w(8, 2), -8), ("pop", w(9), -5), ("cheer", w(9, 2), -10), ("waves", w(10), -6), ("paper", w(10, -1), -4)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "LM-LMLMMMLML"),
            [("birdsong", .1, -9), ("sniff", w(0), -6), ("wind", w(1), -8), ("clang", w(1, -1), -7), ("dig", e(1) + .1, 0), ("pop", e(1) + .8, -4), ("dig", e(1) + 1.2, -2), ("pop", w(2), -3), ("knock", w(2, -1), -4), ("bubble", w(3), -4), ("whistle", w(3, 2), -7), ("stamp", w(3, 5), -5), ("stamp", w(4), -5), ("camera", w(4, 1), -5), ("sting", w(4, -1), -6), ("cricket", w(5), -9), ("splash", w(5, 1), -6), ("groan", w(5, 3), -8), ("stamp", w(6), -4), ("creep", w(6, 1), -7), ("bubble", w(6, -1), -7), ("pop", w(7), -4), ("pop", w(7, 1), -4), ("pop", w(7, 2), -4), ("coo", w(8), -6), ("lullaby", w(8, 1), -9), ("paper", w(9), -3), ("lidcreak", w(9, 1), -7), ("harp", w(9, 2), -7), ("quill", w(10), -6), ("chew", w(10, -1), -4)])


def s11(T):
    w, e = T.w, T.we
    return (moves(T, "LMLM-LMLMCM"),
            [("rails", .1, -7), ("deskbell", w(0), -5), ("buzz", w(0, 3), -10), ("taptap", w(1), -5), ("snip", w(1, 2), -7), ("sniff", w(1, -1), -6), ("snap", w(2), -5), ("snap", w(2, 1), -5), ("drill", w(2, -1), -13), ("coo", w(3), -8), ("pop", w(3, -1), -5), ("rustle", e(3) + .05, 0), ("clang", e(3) + .6, -5), ("pop", e(3) + 1.0, -4), ("tinybell", e(3) + 1.5, -5), ("spoon", w(4, 1), -5), ("birdsong", w(4, -1), -2), ("propel", w(5), -10), ("birdsong", w(5, -1), -7), ("smash", w(6), -5), ("squish", w(6, -1), -5), ("clang", w(7), -4), ("clang", w(7, 1), -4), ("shutter", w(7, 3), -6), ("creep", w(7, 5), -5), ("lidcreak", w(8), -6), ("sting", w(8, -1), -7), ("cricket", w(9), -8), ("wind", w(9, 1), -7)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "MLC-LMLMLMLM"),
            [("cricket", .1, -7), ("sting", w(0, 3), -7), ("lowkey", w(1), -6), ("boing", w(1, -1), -7), ("drag", w(2, 4), -4), ("drag", w(2, -1), -3), ("lonely", e(2) + .2, -4), ("drip", e(2) + 1.6, 0), ("coins", w(3, 3), -4), ("harp", w(3, -1), -6), ("lidcreak", w(4, 1), -5), ("bubble", w(4, -1), -6), ("squish", w(5), -4), ("boing", w(5, -1), -7), ("gurgle", w(6, 2), -3), ("taptap", w(6, 4), -4), ("taptap", w(6, -2), -4), ("scream", w(7), -10), ("twang", w(7, 1), -5), ("splash", w(8), -5), ("slide", w(8, 2), -5), ("flood", w(8, 4), -8), ("pop", w(8, -1), -4), ("heart", w(9), -6), ("gurgle", w(9, -1), -2), ("whistle", e(9) - .3, -9), ("clang", w(10), -5), ("goldkey", w(10, 2), -6), ("clock", w(10, -2), -6)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLMLM-MLML"),
            [("stamp", .4, -3), ("paper", w(0), -4), ("stamp", w(0, -1), -4), ("creep", w(1), -7), ("wind", w(1, 2), -8), ("gulls", e(1) - .2, 0), ("riser", e(1) + .6, -10), ("gulls", w(2), -3), ("jet", w(2, 1), -10), ("horn", w(3), -7), ("wind", w(3, 2), -7), ("splash", w(3, -1), -5), ("splash", w(4), -5), ("cheer", w(4, -1), -10), ("tick", w(5, 1), -7), ("stamp", w(5, -3), -3), ("whistle", w(5, -2), -8), ("boing", w(5, -1), -7), ("jingle", w(6), -7), ("march", w(6, 1), -8), ("wind", w(7), -7), ("gull", w(7, 1), -4), ("laugh", w(7, -1), -11), ("capsplat", e(7) + .35, 0), ("drip", w(8), -4), ("gull", w(8, -1), -5), ("harp", w(9), -6), ("birdsong", w(9, 3), -8), ("coo", w(10), -6), ("wail", w(10, -1), -12), ("march", w(11), -5), ("paper", w(11, -2), -4), ("cheer", w(11, -1), -8)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "LMLC-LMMMLML"),
            [("swing", .1, -5), ("birdsong", w(0), -9), ("slurp", w(0, -1), -5), ("bubble", w(1), -6), ("chew", w(1, -2), -4), ("boing", w(2), -5), ("pebbles", w(2, 1), -4), ("splash", w(2, -1), -5), ("waves", w(3), -6), ("chew", e(3) + .3, 0), ("burp", e(3) + 1.7, -2), ("whistle", w(4), -6), ("clang", w(4, 1), -6), ("splash", w(4, -1), -4), ("gulls", w(5), -8), ("unroll", w(5, 2), -3), ("slurp", w(5, -1), -4), ("lonely", w(6), -7), ("heart", w(7), -2), ("wash", w(7, 2), -4), ("heart", w(7, -2), -3), ("swing", w(8), -7), ("harp", w(8, -1), -6), ("sealbark", w(9), -3), ("yawn", w(9, 2), -8), ("snap", w(10), -8), ("coo", w(10, 1), -8), ("trumpet", w(10, -1), -6), ("gulls", w(10, -1) + .3, -8)])


def s15(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-LMLMLMLL"),
            [("birdsong", .1, -7), ("tick", w(0, 1), -8), ("gull", w(1), -5), ("rustle", w(1, 2), -5), ("tinybell", w(2), -7), ("sealbark", w(2, 3), -7), ("harp", w(3), -7), ("flump", w(3, 2), -6), ("coo", w(3, -1), -6), ("cricket", w(4), -8), ("siren", e(4) + .4, -4), ("barrier", e(4) + 1.5, -2), ("whistle", w(5), -8), ("taptap", w(5, 1), -4), ("rustle", w(5, 3), -4), ("boing", w(6), -6), ("tinybell", w(6, -1), -6), ("squish", w(7), -6), ("sting", w(7, -1), -4), ("bubble", w(8), -8), ("harp", w(8, 2), -7), ("waves", w(9), -6), ("glassrain", w(9, 3), -7), ("taptap", w(9, -2), -5), ("jet", w(10), -4), ("scream", w(10, 4), -14), ("thunder", w(10, -1), -3), ("doorknock", w(11), -4), ("ring", w(11, 2), -5), ("spark", w(11, -1), -5), ("ghostcloud", w(12), -1), ("thunder", w(12, 2), -3), ("ghostcloud", min(w(12, -1) + .4, T.dur - .5), -3)])


SCENES = {f"A{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
