"""Story sounds of film 10, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A hotel without a sea: the desk bell, the till, shutters, a very big straw; and behind a closed door an ocean that knocks.
The rest comes from films 5 to 9."""
import numpy as np
import sfx as FX
import f9_sound                                                    # registers the sounds of films 5 to 9 as well

SR = FX.SR
R = np.random.default_rng(1970)
_env = f9_sound._env


def deskbell():
    """The bell of the desk: one press, a bright small cup of brass."""
    n = int(1.5 * SR)
    t = np.arange(n) / SR
    x = sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, g, d in ((2093, 1., 3.2), (2101, .6, 3.0), (4390, .45, 6), (6870, .25, 10)))
    x[:int(.004 * SR)] += .8 * R.standard_normal(int(.004 * SR))
    return FX._norm(x)


def till():
    """The old till: a key, the drawer, its bell."""
    n = int(1.3 * SR)
    x = np.zeros(n)
    for k0, d, lo, hi, g in ((.0, .05, 900, 5000, .8), (.09, .07, 300, 2600, 1.), (.16, .10, 150, 900, .9)):
        k, m = int(k0 * SR), int(d * SR)
        x[k:k + m] += g * FX._norm(FX._bp(R.standard_normal(m), lo, hi)) * np.exp(-np.arange(m) / SR * 55)
    k = int(.17 * SR)
    t = np.arange(n - k) / SR
    x[k:] += .7 * (np.sin(2 * np.pi * 2637 * t) + .5 * np.sin(2 * np.pi * 5290 * t)) * np.exp(-t * 4.5)
    return FX._norm(x)


def slurp():
    """The Sun at the straw: long, then the last drops in the glass."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    f = np.interp(t, [0, 1.3, 1.5, 2.2], [420, 1050, 700, 900])
    x = FX._bp(R.standard_normal(n), 300, 2600) * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(np.interp(t, [0, 1.3, 2.2], [24, 46, 17])) / SR))
    x = x / x.std() + 1.1 * np.sin(2 * np.pi * np.cumsum(f * (1 + .06 * np.sin(2 * np.pi * 21 * t))) / SR)
    late = np.interp(t, [0, 1.35, 1.45, 2.2], [0, 0, 1, 1])
    x = x * (1 - late) + late * x * (np.sin(2 * np.pi * 13 * t) > .1) * 1.2
    return FX._norm(x) * _env(n, .08, .15)


def doorknock():
    """The ocean at the door: three blows of water on rock."""
    n = int(1.9 * SR)
    x = np.zeros(n)
    for k0, g in ((.0, .9), (.42, 1.), (.84, .95)):
        k = int(k0 * SR)
        t = np.arange(n - k) / SR
        x[k:] += g * (np.sin(2 * np.pi * np.cumsum(46 + 60 * np.exp(-t * 26)) / SR) * np.exp(-t * 7) + .35 * FX._norm(FX._bp(R.standard_normal(n - k), 300, 3200)) * np.exp(-t * 9) * np.clip(t / .02, 0, 1))
    return FX._norm(x) * _env(n, .002, .2)


def shutter():
    """Wooden shutters fly open, one after another."""
    n = int(1.4 * SR)
    x = np.zeros(n)
    for i in range(6):
        k = int((.18 * i + .02 * R.random()) * SR)
        t = np.arange(n - k) / SR
        f = 380 + 60 * R.random()
        x[k:] += (.7 + .3 * R.random()) * (np.sin(2 * np.pi * f * t) * np.exp(-t * 42) + .6 * FX._norm(FX._bp(R.standard_normal(n - k), 700, 3600)) * np.exp(-t * 70))
    return FX._norm(x)


def wash():
    """A small wave comes up the doorstep and goes home on tiptoe."""
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    a = np.interp(t, [0, 1.2, 1.7, 2.3, 3.6], [0, 1, .45, .6, 0])
    x = FX._norm(FX._bp(R.standard_normal(n), 250, 1700)) + .7 * FX._norm(FX._bp(R.standard_normal(n), 2200, 8000)) * np.interp(t, [0, 1.0, 1.6, 3.6], [.1, .7, 1, .4])
    return FX._norm(x * a ** 1.4)


def shears():
    """Garden shears against a continent: they bite, bend, sing."""
    n = int(1.7 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    m = int(.10 * SR)
    x[:m] += FX._norm(FX._bp(R.standard_normal(m), 2000, 9000)) * np.exp(-np.arange(m) / SR * 30)
    k = int(.55 * SR)
    u = t[:n - k]
    x[k:] += np.sin(2 * np.pi * np.cumsum(520 + 190 * np.sin(2 * np.pi * 9 * u) * np.exp(-u * 1.6)) / SR) * np.exp(-u * 3.2)
    return FX._norm(x)


FX.FX.update(deskbell=deskbell, till=till, slurp=slurp, doorknock=doorknock, shutter=shutter, wash=wash, shears=shears)


def q01(T):
    w, e = T.w, T.we
    r = e(2) + .3
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("cut", r - .1, w(3)), ("cut", w(3), w(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), T.dur)],
            [("shutter", 0, -1), ("deskbell", w(0, -1), -4), ("thud", w(1), -3), ("ding", w(1, -1), -5), ("gull", w(1, -1) + .3, -8), ("riser", w(2), -6), ("whoosh", w(2, -1), 0), ("wind", r, 1), ("gull", r + 2.0, -3), ("tick", r + 2.7, -5), ("wind", w(3), -4), ("boing", w(4), -5), ("snap", w(4, -1), -4), ("clock", w(5), -3), ("aurora", w(5, 1), -4), ("whoosh", w(5, -1), 0),
             ("coins", w(6), -5), ("clang", w(6, -1), -4), ("wind", w(7), -1), ("clang", w(7, -1), -7), ("sting", w(8), -4), ("boom", w(8, -1), -5)])


def q02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), T.dur)],
            [("deskbell", 0, -4), ("deskbell", .22, -5), ("deskbell", .5, -4), ("deskbell", .7, -6), ("bubble", w(1), -2), ("bubble", w(1, -1), -4), ("squish", w(2), -3), ("squish", w(2, -1), -4), ("camel", w(3), -4), ("pop", w(3, 1), -3), ("harp", w(3, -1), -7), ("ding", w(4), -3), ("chew", w(4, -1), -4), ("waves", w(5), -4), ("drip", w(5, -1), -1), ("clang", w(6), -5), ("drip", w(6, -1), -4),
             ("whistle", w(7), -12), ("wind", w(7, -1), -1), ("quill", w(8), -1), ("ding", w(8, -1), -5), ("drag", w(9), -6), ("stamp", w(10), 0), ("stamp", w(10, -1), 1), ("till", w(10, -1) + .25, -3)])


def q03(T):
    w, e = T.w, T.we
    s = e(9) + .25
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("cut", w(8), s), ("lift", s, T.dur)],
            [("wind", 0, -1), ("boing", w(1), -6), ("tick", w(1, 1), -5), ("tick", w(1, -1), -5), ("drag", w(2), -5), ("ding", w(2, -1), -4), ("tick", w(3), -2), ("deskbell", w(3, -1), -3), ("snap", w(3, -1) + .4, -4), ("pour", w(4), -3), ("drip", w(4, -1), -3), ("clap", w(5), -5), ("camel", w(5, 1), -5), ("rumble", w(5, -1), -4), ("sizzle", w(6), -3), ("whistle", w(6, -1), -8), ("squish", w(7), 0),
             ("twist", w(7, -1), -2), ("boing", w(7, -1) + .3, -3), ("wind", w(8), 1), ("sting", w(9, -1), -3), ("scream", s, -6), ("slide", s, 0), ("clang", s + .7, -5), ("gull", s + 1.4, -4), ("thud", s + 2.2, 1)])


def q04(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), e(10)), ("muffle", w(11), e(11)), ("lift", w(12), T.dur)],
            [("thud", .1, -3), ("harp", w(0, -1), -5), ("creep", w(1), -5), ("boing", w(2), -2), ("scream", w(2, -1), -8), ("sizzle", w(2, -1) + .1, -5), ("whoosh", w(3), 2), ("boom", w(3, -1), 0), ("rumble", w(4), 0), ("tick", w(4, -1), -4), ("drill", w(5), -10), ("bong", w(5, -1), -6), ("harp", w(6), -5), ("drip", w(7), -3), ("spark", w(7, -1), -5), ("pop", w(8), -1), ("pop", w(8, 1), -1), ("snap", w(8, -1), -3), ("cheer", w(8, -1), -10),
             ("fizz", w(9), -3), ("boing", w(9, -1), -5), ("bubble", w(10), -4), ("quill", w(10, -1), -5), ("sizzle", w(11), -2), ("wind", w(11, -1), -6), ("smash", w(12), -3), ("sizzle", w(12, -1), 2)])


def q05(T):
    w, e = T.w, T.we
    k = e(3) + .15
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", k - .1, w(5)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), T.dur)],
            [("quill", .1, -4), ("waves", .4, -6), ("bubble", w(0, -1), -4), ("horn", w(1), -9), ("waves", w(1), -3), ("sting", w(2), -6), ("tick", w(2, -1), -4), ("drill", w(3), -8), ("bubble", w(3, 1), -4), ("drill", k, 1), ("spark", k + .5, -3), ("groan", k + 1.6, -2), ("clang", k + 2.2, -3), ("tick", w(4), -1), ("bong", w(4, -1), -6), ("drill", w(5), -6), ("clang", w(5, -1), 0), ("snore", w(6), -2), ("boing", w(6, -1), -5),
             ("bubble", w(7), -6), ("cheer", w(7, -1), -6), ("harp", w(8), -4), ("trumpet", w(8, -1), -9), ("sizzle", w(9), -5), ("icesing", w(9, 1), -6), ("spark", w(9, -1), -4), ("waves", w(10), -4), ("wind", w(10, -1), 0)])


def q06(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(11), T.dur)],
            [("harp", 0, -3), ("icesing", .4, -6), ("aurora", w(1), -5), ("tick", w(2), -4), ("pop", w(2, -1), 0), ("clang", w(3), -7), ("ding", w(3, 1), -6), ("ding", w(3, 2), -5), ("ding", w(3, -1), -4), ("whoosh", w(4), 0), ("slide", w(4, -1), -3), ("boing", w(5), -7), ("ding", w(6), -3), ("bubble", w(6, 1), -4), ("ding", w(6, 2), -3), ("creep", w(6, -1), 0), ("gull", w(7), -5), ("camel", w(7, -1), -5), ("deskbell", w(8), -3), ("boing", w(8, -1), -4),
             ("wind", w(9), -3), ("waves", w(9, -1), -4), ("coins", w(10), -3), ("clang", w(10, -1), -8), ("deskbell", w(11), -5), ("drag", w(11), -5), ("deskbell", w(11, -1), -5)])


def q07(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("cut", w(6), w(7)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("cut", w(10, -2), T.dur)],
            [("wind", 0, 0), ("waves", .2, -3), ("twist", w(1), -3), ("boing", w(1, -1), -5), ("pour", w(2), -5), ("rumble", w(2, 1), -2), ("snap", w(2, -1), -3), ("coins", w(3), -3), ("twist", w(3, -1), -2), ("groan", w(4), -2), ("groan", w(4, -1), -3), ("rumble", w(5), -2), ("whistle", w(5), -8), ("wind", w(5, -1), 1), ("doorknock", w(6), 2), ("doorknock", w(6, -1) - .3, 1), ("deskbell", w(7), -4), ("deskbell", w(7, 1), -5), ("splash", w(7, -1), -4),
             ("drip", w(8), -3), ("harp", w(8, -1), -6), ("sizzle", w(9), -5), ("laugh", w(9, -1), -6), ("sting", w(10), -6), ("slurp", w(10, -1), 1)])


def q08(T):
    w, e = T.w, T.we
    k = e(9) + .2
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("cut", k - .1, T.dur)],
            [("twist", 0, -5), ("squish", .4, -5), ("splash", w(1), -1), ("splash", w(1, 1), -2), ("slurp", w(1, -1), -2), ("pour", w(2), -2), ("ding", w(2, -1), -6), ("clang", w(3), -3), ("whoosh", w(3, -1), 1), ("groan", w(4), -4), ("drip", w(4, -1), 1), ("bubble", w(5), -3), ("slurp", w(5, -1), -4), ("clock", w(6), -3), ("suck", w(6, 1), -5), ("groan", w(6, -1), -4), ("clock", w(7), -3), ("cricket" if "cricket" in FX.FX else "tick", w(7, -1), -5),
             ("spoon", w(8), -2), ("harp", w(8, -1), -7), ("deskbell", w(9), -3), ("whoosh", w(9, -1), 1), ("burp", k + .35, -1), ("drip", k + 1.4, -2)])


def q09(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("lift", w(9), T.dur)],
            [("splash", 0, 0), ("flood", .2, -5), ("scream", w(0, -1) + .1, -12), ("squish", w(1), -1), ("boing", w(1, -1), -3), ("tick", w(2), -4), ("tick", w(2, 1), -4), ("whoosh", w(2, -1), 0), ("twist", w(3), -4), ("boing", w(3, -1), -4), ("drill", w(4), -6), ("flood", w(4, 1), -5), ("rumble", w(4, -1), -2), ("tick", w(5), -4), ("squish", w(5, -1), -4), ("horn", w(6), -14), ("bubble", w(6, -1), -5), ("boing", w(7), -4), ("tick", w(7, -1), -4),
             ("waves", w(8), -7), ("rumble", w(8, 1), -3), ("snore", w(8, -1), -2), ("clang", w(9), -4), ("thud", w(9, 1), 0), ("splash", w(9, -1), -3)])


def q10(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("lift", w(10), e(10)), ("cut", w(11) - .1, T.dur)],
            [("deskbell", 0, -3), ("deskbell", .45, -3), ("trumpet", w(0, -1), -5), ("drums", w(1), -6), ("camel", w(1, -1), -5), ("thud", w(2), 1), ("thud", w(2, -1), 1), ("wind", w(3), -2), ("harp", w(3, -1), -5), ("tick", w(4), -3), ("baa", w(4, -1), -4), ("chew", w(5), -2), ("ding", w(5, -1), -5), ("snap", w(6), -4), ("chew", w(6, -1), -3), ("flood", w(7), -3), ("baa", w(7, 1), -5), ("baa", w(7, -1), -7), ("clock", w(7, -1), -5), ("riser", w(8), -5),
             ("quill", w(8, -1), -3), ("baa", w(9), -5), ("baa", w(9, -1), -9), ("pop", w(10), -2), ("baa", w(10, -1), -7), ("wind", w(11), -3), ("splash", w(11, -1), -8)])


def q11(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, T.dur)],
            [("wind", 0, -3), ("aurora", .5, -6), ("drip", w(1), -3), ("drip", w(1, -1), -3), ("ding", w(2), -8), ("ding", w(2, 1), -9), ("ding", w(2, -1), -10), ("bubble", w(3), -4), ("bubble", w(3, -1), -4), ("drag", w(4), -4), ("twist", w(4, -1), -5), ("splash", w(5), -1), ("splash", w(5, -1), 1), ("bubble", w(6), -3), ("pop", w(6, -1), -5), ("quill", w(7), -4), ("tick", w(7, -1), -5), ("waves", w(8), -9),
             ("flood", w(9), -9), ("rumble", w(9, 2), -2), ("rumble", w(9, -1), 1)])


def q12(T):
    w, e = T.w, T.we
    L = len(T.lines)
    M = [("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), T.dur)]
    return (M, [("snap", 0, 0), ("leak", .2, 0), ("splash", w(0, -1), 0), ("deskbell", w(1), -3), ("deskbell", w(1, 1), -3), ("camel", w(1, -1), -5), ("trumpet", w(1, -1) + .2, -6), ("flood", w(2), 0), ("boom", w(2, -1), -2), ("tick", w(3), -2), ("flood", w(3, -1), -2), ("whoosh", w(4), 3), ("horn", w(4, -1), -9), ("scream", w(5), -5), ("flood", w(5), 1), ("splash", e(5) + .1, 3), ("flood", e(5) + .3, 2), ("trumpet", e(5) + 1.2, -4),
                ("scream", e(5) + 1.7, -10), ("splash", w(6), 0), ("waves", w(6, -1), -3), ("deskbell", w(7), -3), ("waves", w(7), -4), ("splash", w(8), -2), ("ding", w(8, -1), -4), ("pour", w(9), -3), ("harp", w(9, -1), -4)])


def q13(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("lift", w(10), T.dur)],
            [("clang", .05, -4), ("clang", .47, -5), ("clang", .9, -4), ("clang", 1.3, -5), ("clang", w(0, -1), -5), ("pour", w(1), -2), ("splash", w(1, -1), 0), ("tick", w(2), 0), ("drip", w(2, -1), -3), ("bubble", w(3), -5), ("bong", w(3, -1), -8), ("twist", w(4), -4), ("drip", w(4, -1), -3), ("lullaby", w(5), -5), ("snore", w(5, -1), -5), ("whoosh", w(6), -2), ("boing", w(6, -1), -3), ("suck", w(7, 1), -5), ("bubble", w(7, -1), -4),
             ("sting", w(8), -5), ("quill", w(8, -1), -3), ("harp", w(9), -3), ("spark", w(9, 1), -5), ("aurora", w(9, -1), -4), ("stamp", w(10), -1), ("stamp", w(10, 1), -1), ("stamp", w(10, 2), -1), ("till", w(10, -1), -3)])


def q14(T):
    w, e = T.w, T.we
    d = e(4) - w(4)
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), T.dur)],
            [("pour", 0, -4), ("gull", .8, -8), ("drip", 1.1, -3), ("pop", w(1, 1), -5), ("pop", w(1, 2), -5), ("pop", w(1, 3), -5), ("ding", w(1, -1), -5), ("stamp", w(2), 0), ("stamp", w(2, 1), 0), ("stamp", w(2, 2), 0), ("gull", w(2, -1), -4), ("waves", w(3), -5), ("creep", w(3, 1), -4), ("shears", w(4) + .35 * d, 2), ("boing", w(4, -1) + .2, -2), ("clock", w(5), -4), ("tick", w(5, -1), -4), ("pop", w(6), 0), ("suck", w(6, 1), -2),
             ("thud", w(6, -1), -3), ("aurora", w(7), -5), ("bong", w(7, -1), -7), ("whoosh", w(8), -1), ("camel", w(8, -1), -4), ("waves", w(9), -3), ("gull", w(9, 1), -6)])


def q15(T):
    w, e = T.w, T.we
    k = e(2) + .35
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", k - .1, w(3)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("lift", w(10), T.dur)],
            [("waves", 0, -4), ("trumpet", w(0, -1), -7), ("bubble", w(1), -5), ("doorknock", w(1, -1), -9), ("ding", w(2), -4), ("splash", w(2, -1), 0), ("wash", k, 3), ("thud", k + 1.35, -4), ("harp", k + 1.6, -5), ("coins", w(3), -7), ("clang", w(3, -1) - .2, -5), ("twist", w(3, -1), -4), ("bubble", w(4), -3), ("bubble", w(5), -3), ("till", w(5, -1), 0), ("pop", w(5, -1) + .4, -3), ("aurora", w(6), -6), ("gull", w(6, 1), -9),
             ("coins", w(7), -5), ("whoosh", w(7, 1), -1), ("deskbell", w(7, -1), -3), ("birdsong", w(8), -5), ("whoosh", w(8, -1) - .3, 0), ("aurora", w(8, -1), -3), ("tick", w(9), -2), ("tick", w(9, 1), -2), ("tick", w(9, -1), -2), ("riser", w(10), -7), ("harp", w(10, -1), -3), ("wind", w(10, -1), -4)])


SCENES = {f"Q{i:02d}": globals()[f"q{i:02d}"] for i in range(1, 16)}
