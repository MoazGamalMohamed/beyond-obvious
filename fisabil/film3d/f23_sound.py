"""Story sounds of film 23, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

Ice that creeps and rings; a body that knocks like a stone; a sugar factory; syrup poured into houses; one great heart that slows down, stops and starts again (its beats come from the scenes, so picture and sound fall together); a tap that has waited all winter; a choir of wood frogs.
The rest comes from films 5 to 22."""
import numpy as np
import sfx as FX
import f22_sound                                                   # registers the sounds of films 5 to 22 as well
from f22_sound import _noise, _add, _env, _blip, _t, moves
from beats23 import beats7, beats11

SR = FX.SR
R = np.random.default_rng(23000)


def frogtock():
    """A claw knocks on a frozen frog: a small dry stone, with a trace of glass."""
    x = np.zeros(int(1.3 * SR))
    for s, g in ((.02, 1), (.34, .9), (.70, 1)):
        u = _t(.16)
        _add(x, s, np.sin(2 * np.pi * 620 * u) * np.exp(-u * 55) + .5 * np.sin(2 * np.pi * 1540 * u) * np.exp(-u * 80) + .4 * _noise(len(u), 300, 2500) * np.exp(-u * 160), g)
    return FX._norm(x) * _env(len(x), .001, .1)


def frostcreep():
    """Ice walks over a leaf: hundreds of tiny ticks, and one fine tone that grows with it."""
    x = np.zeros(int(2.6 * SR))
    t = _t(2.6)
    for _ in range(170):
        u = _t(.03)
        s = 2.4 * R.random() ** .7
        _add(x, s, np.sin(2 * np.pi * R.uniform(1400, 3100) * u) * np.exp(-u * 190), R.uniform(.05, .35) * (.3 + s / 2.4))
    x += sum(a * np.sin(2 * np.pi * f * t) for f, a in ((880, .10), (1318.5, .06), (1760, .03))) * np.interp(t, (0, 1.6, 2.6), (0, 1, 0))
    return FX._norm(x) * _env(len(x), .02, .5)


def onering():
    """The needle touches the skin: one glass, struck once."""
    t = _t(2.2)
    x = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((1174.7, 1, 2.2), (1180.2, .5, 2.4), (2960, .22, 6), (587.3, .3, 2.5)))
    return FX._norm(x) * _env(len(t), .002, .5)


def factory():
    """The night shift of a sugar factory: a steam whistle, belts, pistons and bottles in one happy rhythm."""
    d = 3.4
    t = _t(d)
    f = np.interp(t, (0, .12, .8, .95), (520, 700, 700, 560))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(p) + .6 * np.sin(1.26 * p) + .25 * _noise(len(t), 600, 2400)) * np.interp(t, (0, .06, .75, .95), (0, .5, .45, 0))
    for i in range(int((d - .7) / .3)):
        s = .7 + .3 * i
        u = _t(.16)
        _add(x, s, np.sin(2 * np.pi * np.cumsum(60 + 80 * np.exp(-u * 40)) / SR) * np.exp(-u * 24), .8 if i % 2 == 0 else .45)
        _add(x, s + .15, _noise(len(u), 500, 2200) * np.exp(-u * 45), .4)
        u = _t(.3)
        k = 1046.5 * 2 ** ((0, 4, 7, 4, 9, 7)[i % 6] / 12)
        _add(x, s + .15, np.sin(2 * np.pi * k * u) * np.exp(-u * 18), .30)
    return FX._norm(x) * _env(len(t), .01, .4)


def syruppour():
    """Thick syrup runs into a round house: low, slow, full; the note rises as the house fills."""
    t = _t(2.4)
    x = .35 * _noise(len(t), 90, 480) * np.interp(t, (0, .2, 2., 2.4), (0, 1, .8, 0))
    for i, s in enumerate(np.sort(R.uniform(0, 2.1, 26))):
        f = 150 + 190 * s / 2.1
        _add(x, s, _blip(f, f * 1.9, .13), R.uniform(.35, .8))
    return FX._norm(x) * _env(len(t), .03, .3)


def lampson():
    """Lamp after lamp lights up: warm notes that climb."""
    x = np.zeros(int(3.2 * SR))
    for i, n in enumerate((0, 4, 7, 9, 12, 16, 19, 21, 24)):
        f = 261.63 * 2 ** (n / 12)
        u = _t(1.3)
        _add(x, .05 + .20 * i, sum(a * np.sin(2 * np.pi * k * f * u) for k, a in ((1, 1), (2, .3), (3, .1))) * np.exp(-u * 3.2) * np.minimum(1, u / .012), .55)
    return FX._norm(x) * _env(len(x), .005, .6)


def gianthit():
    """One beat of the great heart, heard from inside: two deep blows and the hall answers."""
    x = np.zeros(int(1.25 * SR))
    for d, g, f in ((0, 1, 44), (.17, .7, 54)):
        u = _t(.8)
        _add(x, d, np.sin(2 * np.pi * np.cumsum(f + 62 * np.exp(-u * 26)) / SR) * np.exp(-u * 7.5) + .28 * np.sin(2 * np.pi * np.cumsum(2 * f + 50 * np.exp(-u * 26)) / SR) * np.exp(-u * 9) + .16 * _noise(len(u), 60, 420) * np.exp(-u * 12), g)
    return FX._norm(np.tanh(1.3 * x)) * _env(len(x), .002, .4)


def thawcreak():
    """Ice lets go: two long creaks, small cracks, and the first water that runs."""
    t = _t(2.6)
    x = np.zeros(len(t))
    for s, f, d in ((.05, 210, .6), (.85, 160, .7)):
        u = _t(d)
        p = 2 * np.pi * np.cumsum(f * 2 ** (.5 * u / d)) / SR
        _add(x, s, np.tanh(3 * np.sin(p)) * (np.sin(2 * np.pi * np.cumsum(np.interp(u, (0, d), (16, 42))) / SR) > .3) * np.sin(np.pi * u / d), .35)
    for s in R.uniform(.4, 2.0, 12):
        u = _t(.06)
        _add(x, s, _noise(len(u), 500, 3000) * np.exp(-u * 90), R.uniform(.2, .6))
    for s in np.sort(1.2 + 1.3 * R.random(26)):
        _add(x, s, _blip(R.uniform(350, 700), R.uniform(700, 1300), .05), R.uniform(.12, .4) * (s - .8))
    return FX._norm(FX._lp(x, 3000)) * _env(len(t), .01, .4)


def longtrickle():
    """He waited since the autumn. It takes a while; it stops; it does not stop; a sigh."""
    x = np.zeros(int(4.2 * SR))
    t = _t(4.2)
    g = np.interp(t, (0, .15, 1.9, 2.05, 2.3, 2.4, 2.9, 3.0), (0, 1, .8, 0, 0, .7, .5, 0))
    x += .30 * _noise(len(t), 700, 2300) * g
    for s in np.arange(.05, 2.95, .021):
        k = np.interp(s, (0, .15, 1.9, 2.05, 2.3, 2.4, 2.9, 3.0), (0, 1, .8, 0, 0, .7, .5, 0))
        _add(x, s, _blip(R.uniform(500, 1000), R.uniform(900, 1700), .03), .45 * k * R.random())
    u = _t(.9)
    f = np.interp(u, (0, .2, .9), (300, 380, 190))
    _add(x, 3.2, (np.sin(2 * np.pi * np.cumsum(f) / SR) * .5 + .5 * _noise(len(u), 300, 1300)) * np.sin(np.pi * u / .9) ** 1.4, .7)
    return FX._norm(x) * _env(len(x), .01, .1)


def hops():
    """Wet little landings from everywhere."""
    x = np.zeros(int(2.8 * SR))
    for s in np.sort(R.uniform(0, 2.5, 17)):
        g = R.uniform(.3, 1)
        u = _t(.12)
        _add(x, s, np.sin(2 * np.pi * np.cumsum(95 + 90 * np.exp(-u * 40)) / SR) * np.exp(-u * 34) + .5 * _noise(len(u), 300, 1900) * np.exp(-u * 50), g)
        _add(x, max(0, s - .16), _blip(240, 520, .06), .25 * g)
    return FX._norm(x) * _env(len(x), .003, .2)


def _quack(f, d=.13):
    """One note of a wood frog: short, hoarse, very like a duck."""
    u = _t(d)
    p = 2 * np.pi * np.cumsum(f * (1 + .22 * np.sin(np.pi * u / d))) / SR
    x = sum(np.sin(k * p) * a for k, a in ((1, .7), (2, 1), (3, .8), (4, .35))) * np.abs(np.sin(2 * np.pi * 46 * u)) ** .8
    return FX._lp(x, 2100) * np.sin(np.pi * u / d) ** .6


def frogchoir():
    """The band of the bridegrooms: every one of them quacks, nobody listens to the others."""
    x = np.zeros(int(3.6 * SR))
    for k in range(9):
        f, s, g = R.uniform(190, 330), R.uniform(0, .9) + .12 * k, R.uniform(.35, 1)
        while s < 3.2:
            for i in range(R.integers(2, 5)):
                if s < 3.3:
                    _add(x, s, _quack(f), g)
                s += R.uniform(.16, .21)
            s += R.uniform(.25, .8)
    return FX._norm(np.tanh(.8 * x)) * _env(len(x), .05, .4)


def frogsolo():
    """One bridegroom, close: krak-krak, krak."""
    x = np.zeros(int(1.0 * SR))
    for s in (.02, .22, .56):
        _add(x, s, _quack(255, .15))
    return FX._norm(x) * _env(len(x), .003, .1)


def polarwind():
    """The long night: a wind that has no house to stop it, with a low whistle in it."""
    t = _t(4.4)
    a = np.sin(np.pi * t / 4.4) ** .7
    f = 330 + 70 * np.sin(2 * np.pi * .31 * t) + 40 * np.sin(2 * np.pi * .83 * t)
    x = _noise(len(t), 80, 620) * a * (.7 + .3 * np.sin(2 * np.pi * .4 * t)) + .10 * np.sin(2 * np.pi * np.cumsum(f) / SR) * a ** 2
    return FX._norm(x) * _env(len(t), .3, .8)


def skeleton():
    """A house of ice falls in on itself, glass after glass."""
    x = np.zeros(int(1.9 * SR))
    for i in range(34):
        u = _t(.22)
        f = R.uniform(700, 2300)
        _add(x, 1.5 * R.random() ** 1.6, (np.sin(2 * np.pi * f * u) + .5 * np.sin(2 * np.pi * 1.62 * f * u)) * np.exp(-u * 26), R.uniform(.15, .6))
    u = _t(.7)
    _add(x, .05, np.sin(2 * np.pi * np.cumsum(48 + 80 * np.exp(-u * 16)) / SR) * np.exp(-u * 7), .9)
    return FX._norm(x) * _env(len(x), .001, .3)


NEW = dict(frogtock=frogtock, frostcreep=frostcreep, onering=onering, factory=factory, syruppour=syruppour, lampson=lampson, gianthit=gianthit, thawcreak=thawcreak, longtrickle=longtrickle, hops=hops, frogchoir=frogchoir, frogsolo=frogsolo, polarwind=polarwind, skeleton=skeleton)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .6)] + moves(T, "LLMC-LMLM")[1:],
            [("wind", .05, -6), ("tinybell", .6, -6), ("lonely", w(0), -9), ("sting", w(0, -1), -6), ("tinybell", w(1), -6), ("fanfare", w(1, -1), -11), ("boing", w(2, -1), -7), ("trumpet", w(3), -9), ("splash", w(3, 3), -9), ("clang", w(3, 5), -9), ("creep", w(3, -1), -7), ("frogtock", e(3) + .1, 2),
             ("onering", w(4), -8), ("shriek", w(5), -13), ("heart", w(6), -9), ("harp", w(6, -1), -6), ("creep", w(7), -7)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLML-C-"),
            [("rewind", .1, -2), ("unroll", 1.1, -5), ("deskbell", w(0, 2), -3), ("croak", w(0, -1), -6), ("rustle", w(1), -5), ("tinybell", w(1, 2), -7), ("sting", w(1, -1), -7), ("lowkey", w(2), -7), ("boing", w(2, 2), -6), ("quill", w(3), -5), ("splash", w(4, 1), -6), ("clock", w(4, -1), -6),
             ("matchrun", w(5), -6), ("splash", w(5, -1), -5), ("quill", w(6), -4), ("ding", w(6, 4), -6), ("fiddle", w(6, -1), -9), ("creep", w(7, -1), -6), ("snore", w(8), -8), ("fireball", w(8, 4), -10), ("lonely", w(9), -8), ("wind", w(9, -1), -6)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-LMMLL"),
            [("splash", .1, -2), ("bloop", .55, -3), ("splash", .95, -3), ("trumpet", w(0), -9), ("splash", w(0, -1), -4), ("bubble", w(1), -5), ("snore", w(1, 2), -8), ("icegrow", w(1, 5), -7), ("deskbell", w(2), -3), ("bubble", w(2, -1), -5), ("sting", w(3), -7), ("creep", w(4, -1), -6), ("rustle", e(4) + .1, 0),
             ("rustle", w(5, -1), -5), ("boing", w(6), -6), ("wind", w(6, -1), -7), ("wind", w(7), -5), ("frostcreep", w(7, -1), -7), ("squish", w(8, -1), -4), ("slide", w(8, -1) + .3, -7), ("harp", w(9), -7), ("croak", w(9, -1) + .4, -6)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "C-LCC-LMMC-MLL"),
            [("frostcreep", .1, 0), ("frostcreep", w(0), -6), ("onering", w(0, -1), 0), ("whoosh", w(1), -6), ("boing", w(1, -1), -7), ("sting", w(2), -5), ("onering", w(2, -1), -4), ("creep", w(3), -6), ("alarm", e(3) + .1, -3), ("alarm", w(4), -11), ("horn", w(4, 5), -8), ("engines", w(4, -1), -9), ("knock", w(5), -7), ("trumpet", w(6), -9),
             ("icegrow", w(6, 3), -5), ("frostcreep", w(6, -1), -3), ("shriek", w(7), -13), ("icegrow", w(7, -1), -6), ("frogtock", w(8, -1), -2), ("shrink", w(9), -4), ("harp", w(9, -1), -7), ("boing", w(10), -6), ("unroll", w(10, -1), -5)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMLMC-L"),
            [("factory", .05, 1), ("sniff", w(0, 3), -4), ("deephum", w(1), -8), ("factory", w(1, 4), -8), ("boing", w(2, -1), -7), ("chew", w(3, 1), -6), ("coins", w(3, -1), -6), ("spoon", w(4), -4), ("syruppour", w(5), -5), ("gems", w(5, -1), -6), ("slurp", w(6), -5), ("harp", w(6, -1), -7), ("siren", w(7, 3), -13), ("tinybell", w(7, -1), -7),
             ("factory", w(8), -9), ("alarm", w(9), -8), ("sting", w(9, -1), -6), ("creep", w(10), -7), ("horn", w(11), -8), ("rails", w(11, -1), -4), ("whoosh", e(11) + .05, -2)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "LMLC-L-MLC-LLL"),
            [("rails", .05, -5), ("bigcrack", .9, -6), ("harp", w(0), -7), ("icegrow", w(0, -1), -5), ("tinybell", w(1), -7), ("frostcreep", w(1, 4), -5), ("ding", w(1, -1), -5), ("boing", w(2), -7), ("sting", w(3), -6), ("bigcrack", w(3, 4), -3), ("glassrain", w(3, -1), -7), ("lidcreak", w(4), -7), ("squish", w(4, -1), -1), ("squish", e(4) + .2, 2),
             ("slurp", w(5), -3), ("gurgle", w(5, -1), -5), ("whistle", w(6), -9), ("siren", w(6, -1), -11), ("slurp", w(7), -4), ("skeleton", w(7, -1), -2), ("trumpet", w(8), -8), ("lampson", w(8, -1), -8), ("march", w(9), -7), ("syruppour", w(9, 2), -5), ("doorknock", w(9, -1), -6), ("syruppour", e(9) + .05, -1), ("lampson", e(9) + .3, 0), ("icegrow", w(10), -7), ("lampson", w(10, 3), -7), ("cheer", w(10, -1), -9)])


def s07(T):
    w, e = T.w, T.we
    b = beats7(T)
    L = [("gianthit", t, g) for t, g in zip(b, list(np.linspace(1, 3, len(b) - 3)) + [5, 4, 5])]
    return ([("cut", 0, T.dur)],
            L + [("deephum", .1, -10), ("creep", w(1, -1), -9), ("icegrow", w(3, -1), -8), ("lonely", w(5), -11), ("wind", w(7), -10), ("onering", w(8, -1), -8), ("lonely", w(9), -8), ("onering", w(10, 2), -7), ("harp", w(10, -1), -8)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "MLML-MLMC-LMLML"),
            [("birdsong", .05, -4), ("flump", .8, -2), ("scream", w(0) - .1, -11), ("sting", w(0, -1), -7), ("lowkey", w(1), -8), ("till", w(2, -1), -6), ("boing", w(3), -6), ("pebbles", w(3, -1), -5), ("knock", e(3) + .1, -1), ("frogtock", e(3) + .75, -1), ("knock", w(4), -5), ("knock", w(4, 2), -5), ("ding", w(4, 5), -5), ("tinybell", w(4, -1), -6),
             ("bigcrack", w(5), -9), ("icegrow", w(5, -1), -6), ("icepop", w(6, -1), -5), ("sniff", e(6) + .1, 1), ("lowkey", w(7), -6), ("hunter", w(7, -1), -9), ("trumpet", w(8), -9), ("fanfare", w(8, -1), -12), ("rustle", w(9), -3), ("flump", w(9, -1), -4), ("lullaby", w(10, -1), -9), ("groan", w(11, -1), -6), ("boing", w(12, -1), -5)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "C-LLMLMC-LC-LMLL"),
            [("polarwind", .05, 1), ("quill", 1.2, -1), ("creep", w(0), -9), ("wind", w(1), -8), ("aurora", w(1, -1), -5), ("teeth", w(2), -4), ("onering", w(3), -5), ("wind", w(3, -1), -5), ("frogtock", w(4, 1), -3), ("lidcreak", w(4, -1), -5), ("shriek", w(5), -14), ("squish", w(6), -4), ("boing", w(6, -1), -7), ("snore", w(7, 1), -9), ("polarwind", w(7, -1), -7),
             ("quill", w(8), -4), ("clock", w(8, -1), -6), ("quill", w(9), -5), ("yearsrun", w(9, 4), -7), ("sting", w(9, -1), -7), ("lonely", w(10), -9), ("trumpet", w(11), -6), ("boing", w(12), -7), ("harp", w(12, -1), -6), ("matchrun", e(12) + .1, -5), ("aurora", e(12) + .5, -3)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMC-LMLC-LML"),
            [("propel", .05, -2), ("matchrun", .5, -4), ("matchrun", w(0), -6), ("clock", w(0, -1), -5), ("heart", w(1, 1), -5), ("monitor", w(1, -1), -6), ("matchrun", w(2, -1), -5), ("clock", w(3), -4), ("tick", w(3, -1), -4), ("sting", w(3, -1) + .2, -8), ("frostcreep", w(4), -4), ("bigcrack", w(5, -2), -5), ("squish", w(5, -1), -1), ("trumpet", w(6), -6), ("croak", w(6, -1), -5),
             ("quill", w(7), -6), ("knock", w(7, -1), -6), ("coo", w(8), -8), ("cricket", w(9), -4), ("croak", w(9, -1), -7), ("harp", w(10), -7), ("heart", w(10, -1), -5), ("aurora", w(11), -6), ("tinybell", w(12), -6), ("boing", w(12, -1), -5)])


def s11(T):
    w, e = T.w, T.we
    b = beats11(T)
    L = [("gianthit", t, 6 if i < 4 else max(-4, 2 - i)) for i, t in enumerate(b) if t < T.dur - .4]
    return ([("cut", 0, w(5) - .2)] + moves(T, "CCCCCMLC-LCM")[-7:],
            L + [("drip", .15, 0), ("drip", .95, 0), ("drip", 1.7, 1), ("drip", w(0, 2), -3), ("boing", w(0, -1), -8), ("birdsong", w(1), -8), ("shrink", w(1, -1), -5), ("deephum", w(2), -7), ("onering", w(2, -1), -10), ("frostcreep", w(3, 2), -9), ("thawcreak", e(3) + .1, 1), ("sting", w(6), -6), ("creep", w(7), -7), ("quill", w(8, -1), -7), ("riser", w(9), -10),
                 ("lampson", e(9) + .1, 1), ("lampson", w(10), -7), ("cheer", w(10, -1), -10)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "LMLML-LML-L"),
            [("drip", .1, -2), ("birdsong", .5, -6), ("drip", .9, -3), ("sleepbreath", 1.0, -9), ("tinybell", w(0, 1), -4), ("boing", w(0, -1), -7), ("clock", w(1, 3), -7), ("drip", w(1, -1), -5), ("yawn", w(2), -6), ("snore", w(2, -1), -7), ("twist", w(3, -1), -5), ("sizzle", w(4, 2), -6), ("flop", w(4, -1), -3), ("hops", e(4) + .1, -1),
             ("whoosh", e(4) + .2, -5), ("trumpet", w(5), -9), ("boing", w(5, -1), -7), ("lowkey", w(6), -8), ("rustle", w(6, -1), -5), ("sting", w(7), -7), ("fanfare", w(7, -1), -10), ("longtrickle", e(7) + .05, 0), ("coo", w(8), -8), ("gems", w(8, -1), -8), ("harp", w(8), -7), ("birdsong", w(8, -1), -6)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMCLLC-L"),
            [("rainfall", .02, -5), ("hops", .1, 0), ("hops", 1.0, -3), ("hops", w(0, 1), -4), ("croak", w(0, -1), -6), ("rainfall", w(1), -9), ("thunder", w(1, 2), -10), ("hops", w(1, -1), -4), ("splash", w(1, -1) + .4, -5), ("slime", w(2), -5), ("boing", w(2, -1), -7), ("rainfall", w(3), -10), ("drywind", w(3, -2), -6), ("lidcreak", w(4, -1), -6),
             ("knock", w(5), -7), ("icegrow", w(5, 3), -7), ("snore", w(6), -7), ("bubble", w(6, -1), -5), ("trumpet", w(7), -6), ("splash", w(7, 2), -4), ("cheer", w(7, -1), -8), ("sting", w(8, -1), -6), ("horn", e(8) + .2, -5), ("riser", e(8) + .1, -7), ("whistle", w(9), -5), ("brakes", w(9) + .4, -3), ("march", w(9, 1), -5), ("hops", w(9, -1), -4)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLLL-MLMMLC-C"),
            [("frogsolo", .05, -1), ("frogchoir", .7, 0), ("frogchoir", w(0), -9), ("till", w(0, -1), -5), ("frogsolo", w(1), -5), ("harp", w(1, -1), -7), ("frogsolo", w(2, 2), -4), ("boing", w(2, -1), -6), ("lowkey", w(3), -8), ("frogsolo", w(3, -1), -5), ("tinybell", w(4, -1), -6), ("harp", w(5), -6), ("onering", w(5, 2), -7), ("wind", w(5, 3), -9),
             ("boing", w(6), -7), ("coo", w(6, -1), -8), ("bells", e(6) + .1, -3), ("harp", e(6) + .7, -5), ("bubble", w(7), -6), ("gems", w(7, 2), -5), ("coins", w(8), -7), ("clang", w(8, -1), -8), ("yearsrun", w(9), -8), ("icegrow", w(10, -1), -6), ("hops", w(10, 3), -7), ("cheer", w(11), -7), ("quill", w(11, 1), -4), ("sting", w(12), -7), ("creep", w(12, -1), -6), ("gianthit", w(13, -1) - .1, 0)])


def s15(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLC-MC-L"),
            [("birdsong", .05, -4), ("drip", 1.1, -2), ("heart", 1.4, -4), ("lonely", w(0), -9), ("gianthit", w(0, -1), -5), ("birdsong", w(1), -7), ("harp", w(1, -1), -6), ("gianthit", w(2, 1), -2), ("yawn", w(2, -1), -7), ("tinybell", w(3), -7), ("coo", w(3, -1), -8), ("trumpet", w(4), -7), ("quill", w(4, 3), -5), ("gianthit", w(4, -1), -3),
             ("deephum", w(5, 3), -5), ("sting", w(5, -1), -5), ("knock", w(6), -7), ("boing", w(6, -1), -7), ("creep", w(7), -6), ("riser", w(7, -1) - .6, -9), ("feelers", e(7) + .1, 2), ("swarm", e(7) + .4, -8), ("scream", w(8), -12)])


SCENES = {f"E{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
