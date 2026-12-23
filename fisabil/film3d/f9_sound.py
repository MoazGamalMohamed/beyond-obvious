"""Story sounds of film 9, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A sports night on a lake without a sound: the public, a referee's whistle, a stadium horn; and against them the quiet things that solve the case:
ice that pops, ice that sings, a stone that creeps. Also new: an aeroplane engine, a camera, a spoon in a tea glass. The rest comes from films 5 to 8."""
import numpy as np
import sfx as FX
import f8_sound                                                    # registers the sounds of films 5 to 8 as well

SR = FX.SR
R = np.random.default_rng(2013)
_env = f8_sound._env


def cheer():
    """The public: many small throats, a swell, whistles on top."""
    n = int(3.0 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, g in ((420, 1.), (640, .9), (980, .7), (1500, .45), (2300, .25)):
        m = np.interp(t, np.arange(0, 3.1, .05), 1 + .35 * R.standard_normal(62))
        x += g * FX._bp(R.standard_normal(n), f * .82, f * 1.2) * m
    for _ in range(5):
        k, d = R.uniform(.2, 2.2), R.uniform(.25, .5)
        u = np.clip((t - k) / d, 0, 1)
        x += .10 * np.sin(2 * np.pi * np.cumsum(1500 + 900 * np.sin(np.pi * u)) / SR) * np.sin(np.pi * u) * x.std() * 3
    return FX._norm(x) * _env(n, .35, 1.1)


def whistle():
    """The referee: a pea in a whistle, short and long."""
    x = np.zeros(int(1.0 * SR))
    for k0, d in ((.0, .16), (.24, .62)):
        k, n = int(k0 * SR), int(d * SR)
        t = np.arange(n) / SR
        a = np.sin(2 * np.pi * 2650 * t + 1.2 * np.sin(2 * np.pi * 34 * t)) + .5 * np.sin(2 * np.pi * 2890 * t)
        x[k:k + n] += (a * (.72 + .28 * np.sin(2 * np.pi * 34 * t)) + .12 * FX._bp(R.standard_normal(n), 2000, 6000)) * _env(n, .012, .05)
    return FX._norm(x)


def horn():
    """The stadium horn: two notes of brass with too much air."""
    n = int(1.5 * SR)
    t = np.arange(n) / SR
    x = sum(g * np.tanh(1.6 * sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, 9))) for f, g in ((233, 1.), (294, .8), (349, .5)))
    return FX._norm(x + .1 * FX._bp(R.standard_normal(n), 800, 3000)) * _env(n, .03, .30)


def icepop():
    """One crack: a click, a chirp that falls (sound in a thin plate runs away from itself), a tail over the lake."""
    n = int(.9 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * np.cumsum(240 + 3600 * np.exp(-t * 34)) / SR) * np.exp(-t * 13)
    x[:int(.004 * SR)] += R.standard_normal(int(.004 * SR)) * 1.2
    for k0, g in ((.13, .30), (.27, .16), (.44, .08)):
        k = int(k0 * SR)
        x[k:] += g * x[:n - k]
    return FX._norm(x)


def icesing():
    """A whole lake under tension: long falling whines, very soft."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k0, f, g in ((.0, 900, 1.), (.7, 1350, .6), (1.3, 700, .9), (1.9, 1800, .4)):
        k = int(k0 * SR)
        u = t[:n - k]
        x[k:] += g * np.sin(2 * np.pi * np.cumsum(f * (.35 + .65 * np.exp(-u * 2.6))) / SR + .6 * np.sin(2 * np.pi * 5 * u)) * np.exp(-u * 2.0) * np.clip(u / .02, 0, 1)
    return FX._norm(x) * _env(n, .01, .5)


def creep():
    """A stone on wet mud, very slow, and proud of it."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    a = FX._bp(R.standard_normal(n), 120, 700) * (.55 + .45 * np.sin(2 * np.pi * 2.1 * t) ** 2)
    b = FX._bp(R.standard_normal(n), 900, 2600) * (R.random(n) > .9985).astype(float)
    b = np.convolve(b, np.exp(-np.arange(900) / 160), "same")
    return FX._norm(a / a.std() + .7 * b / (b.std() + 1e-9)) * _env(n, .3, .6)


def propel():
    """An aeroplane of 1952: coughs twice, then takes everybody's hat."""
    n = int(3.4 * SR)
    t = np.arange(n) / SR
    f = np.interp(t, [0, .5, .9, 1.6, 3.4], [9, 14, 11, 46, 62])
    p = np.cumsum(f) / SR
    pulse = np.exp(-((p % 1) * 7)) * np.interp(t, [0, .06, .35, .5, .62, .95, 1.1, 1.6, 3.4], [0, 1, .8, .1, 1, .3, .8, 1, 1])
    x = pulse * (FX._bp(R.standard_normal(n), 80, 1400) * 1.6 + np.sin(2 * np.pi * 2 * p))
    x = np.tanh(1.8 * x) + .55 * FX._bp(R.standard_normal(n), 200, 2600) * np.clip((t - 1.1) / .9, 0, 1)
    return FX._norm(x) * _env(n, .02, .5)


def camera():
    """Click."""
    x = np.zeros(int(.32 * SR))
    for k0, g in ((.0, 1.), (.085, .7)):
        k, n = int(k0 * SR), int(.05 * SR)
        x[k:k + n] += g * FX._bp(R.standard_normal(n), 1400, 8000) * np.exp(-np.arange(n) / SR * 120)
    return FX._norm(x)


def spoon():
    """A stone drinks tea."""
    x = np.zeros(int(1.1 * SR))
    for i in range(5):
        k = int(.15 * i * SR)
        u = np.arange(len(x) - k) / SR
        x[k:] += (.7 + .3 * (i % 2)) * sum(g * np.sin(2 * np.pi * f * (1 + .01 * (i % 2)) * u) for f, g in ((2480, 1.), (4120, .5), (6650, .25))) * np.exp(-u * 16)
    return FX._norm(x)


FX.FX.update(cheer=cheer, whistle=whistle, horn=horn, icepop=icepop, icesing=icesing, creep=creep, propel=propel, camera=camera, spoon=spoon)


def p01(T):
    w, e = T.w, T.we
    k = e(9) + .2
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(6) - .1, w(7)), ("muffle", w(8), e(8)), ("cut", k - .1, w(10)), ("lift", w(10), T.dur)],
            [("horn", 0, -3), ("cheer", .2, -3), ("cheer", w(1), -7), ("ding", w(1, -1), -4), ("boing", w(2), -5), ("tick", w(2, -1), -3), ("cheer", w(3, -1), -2), ("drip", w(4), -4), ("trumpet", w(5, -1), -9), ("whoosh", w(5), -2), ("wind", w(6), -4), ("tick", w(6, -1), -4), ("sting", w(7), -5), ("clock", w(8), -4), ("ding", w(8, -1), -5), ("snap", w(9), -3),
             ("buzz", k, -1), ("squish", k + 1.3, -6), ("creep", k + 1.4, 2), ("tick", k + 2.6, -4), ("scream", w(10), -8), ("whistle", w(10, -1), -3)])


def p02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(1, 1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(8), e(8)), ("lift", w(9), T.dur)],
            [("sizzle", 0, -2), ("wind", .1, -4), ("boing", w(1), -5), ("neigh", w(1, -1), -12), ("ding", w(2), -5), ("sizzle", w(3), -1), ("riser", w(4) - .2, -8), ("ding", w(4, -1), -3), ("spark", w(4, -1) + .1, -4), ("sizzle", w(5), 1), ("pop", w(5, -1), 0), ("sizzle", w(5, -1) + .1, 0), ("whoosh", w(6), 1), ("dig", w(7), 0), ("thud", w(7, -1), 1),
             ("cheer", w(8), -4), ("whistle", w(8, -1), -6), ("harp", w(9), -5), ("horn", w(10), -5), ("cheer", w(10, -1), -5)])


def p03(T):
    w, e = T.w, T.we
    k = e(9) + .2
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, e(1)), ("lift", w(2), e(2)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("squish", .3, -1), ("tick", w(0, -1), -4), ("tick", w(1), -3), ("tick", w(1, 1), -3), ("boing", w(1, -1), -5), ("creep", w(2), 0), ("twist", w(2, -1), -3), ("snap", w(3, 1), -2), ("whoosh", w(3, -1), 0), ("harp", w(4), -6), ("creep", w(4), -2), ("ding", w(5, -1), -5), ("creep", w(6), -1), ("bong", w(6, -1), -5), ("aurora", w(7) - .2, -1), ("scream", w(7, -1) + .2, -10),
             ("sting", w(8, -1), -4), ("sneeze", w(9), -7), ("coins", k + .1, -5), ("tick", k + .6, -2), ("tick", k + .85, -2), ("groan", k + 1.2, -3)])


def p04(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("drums", 0, -3), ("ding", w(1), -4), ("aurora", w(1, 1), 0), ("whoosh", w(2), 1), ("thud", w(2, -1), 0), ("drag", w(3), -2), ("fizz", w(3, -1), -4), ("ding", w(4), -4), ("buzz", w(4, 1), 0), ("tick", w(5), -4), ("clang", w(5, 1), -6), ("buzz", w(6), 1), ("boing", w(6, 1), -3), ("clang", w(6, -1), 0), ("scream", w(6, -1), -9), ("quill", w(7), -4),
             ("whistle", w(8) - .15, 0), ("snap", w(8, -1), 0), ("cheer", w(8, -1), -5), ("tick", w(9), -4), ("whoosh", w(9, -1) - .3, 3), ("wind", w(9, -1), 0)])


def p05(T):
    w, e = T.w, T.we
    k = e(5) + .2
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, k + .3), ("lift", k + .3, w(6) - .3), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), T.dur)],
            [("quill", .3, -3), ("camera", w(0, -1), -2), ("whoosh", w(1), 4), ("wind", w(1) + .1, 1), ("wind", w(2), 0), ("twist", w(2, -1), -4), ("whoosh", w(3), 1), ("pop", w(3, -1), 0), ("wind", w(4), -3), ("tick", w(4, -1), -4), ("drums", w(5) - .1, -4), ("wind", k, 2), ("groan", k + .8, 1), ("timber", k + 1.3, -4), ("whoosh", k + 2.2, 4), ("pop", k + 2.3, 0), ("scream", k + 2.5, -7),
             ("wind", w(6), 0), ("scream", w(6, -1), -10), ("creep", w(7), -2), ("harp", w(7, 1), -8), ("wind", w(7, -1), -4), ("harp", w(8), -5), ("clap", w(8, -1), -6)])


def p06(T):
    w, e = T.w, T.we
    k = e(5) + .1
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(7)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("wind", 0, 0), ("boing", w(1), -5), ("horn", w(2), -8), ("clang", w(2, -1), -4), ("whoosh", w(2, -1) + .1, 2), ("stamp", w(3), -2), ("snap", w(3, -1), -1), ("pour", w(4), 0), ("propel", w(4, -1) - .5, -6), ("tick", w(5), 0), ("tick", w(5, 1), 0), ("tick", w(5, 2), 0), ("propel", k - .3, 3), ("wind", k + .5, 3), ("pop", k + 1.0, 1), ("pop", k + 1.4, 1), ("twist", k + 1.8, 0), ("propel", w(6) - .4, -5),
             ("wind", w(6), 1), ("spoon", w(7), 2), ("chew", w(7, -1), -5), ("quill", w(8), -4), ("boing", w(8, -1), -6), ("tick", w(9), -4), ("riser", w(9), -8), ("thunder", w(9, -1), -1), ("sting", w(10, -1), -5)])


def p07(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("lift", w(5), e(5)), ("cut", w(5, 1) - .1, w(6)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(8, 1)), ("lift", w(9), e(9)), ("muffle", w(10), T.dur)],
            [("quill", .3, -3), ("ding", w(0, -1), -4), ("clap", w(1), -4), ("harp", w(1, 1), -5), ("clock", w(2), -3), ("ding", w(3), -2), ("harp", w(3, -1), -5), ("creep", w(4), -1), ("whoosh", w(4, -1), 1), ("cheer", w(5), -3), ("drums", w(5, 1), -4), ("thud", w(6), 3), ("rumble", w(6), 0), ("tick", w(7), -4), ("tick", w(7, -1), -4), ("clock", w(8), -5), ("boing", w(8, -1), -5),
             ("snore", w(9), -2), ("laugh", w(9, -1), -7), ("tick", w(10), -4), ("snap", w(10, -1), -5)])


def p08(T):
    w, e = T.w, T.we
    k = e(4) + .15
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("horn", 0, -5), ("quill", .5, -3), ("sting", w(0, -1), -4), ("camera", w(1), -2), ("camera", w(1, -1), -2), ("neigh", w(2, -1), -4), ("groan", w(3), -3), ("bong", w(4), -8), ("bong", w(4, 2), -8), ("air", k, -4), ("drip", k + .8, -3), ("drip", k + 1.7, -3), ("tick", k + 2.3, -4), ("ding", w(5), -4), ("harp", w(5, -1), -6), ("boing", w(6), -5), ("creep", w(7), -1), ("tick", w(7, -1), -4),
             ("whoosh", w(8), 1), ("boing", w(8, -1), -4), ("wind", w(9), -4), ("tick", w(10), -4), ("wind", w(11), 0), ("icesing", w(11), -4), ("bong", w(11, -1), -8)])


def p09(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("icesing", 0, -2), ("ding", w(0, -1), -5), ("sizzle", w(1, 1), -2), ("boing", w(1), -5)] + [("clang", w(2) + .24 * i, -4 - (i % 2)) for i in range(7)] + [("icepop", w(3, -1), -3), ("cuffs", w(3, 1), -4), ("wind", w(4), -2), ("birdsong", w(4, -1), -3), ("alarm", w(5), -8), ("cuffs", w(5, -1), -2), ("creep", w(6), 1), ("whistle", w(6, -1), -6),
             ("bong", w(7), -7), ("icepop", w(7, -1), -4), ("rumble", w(8, -1), -2), ("tick", w(9), -4), ("chew", w(10), -5), ("clang", w(10, -1), -5)])


def p10(T):
    w, e = T.w, T.we
    k = e(6) + .15
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", k - .1, w(7)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("clang", .2, -5), ("harp", w(0, -1), -6), ("sizzle", w(1), -4), ("clang", w(1, -1), -6), ("thud", w(2, 1), 0), ("pour", w(2, -1) - .2, 0), ("chop", w(3), -2), ("chop", w(3, 1), -2), ("thud", w(4), 1), ("icesing", w(4, -1), -4), ("whoosh", w(4, 2), 0), ("ding", w(5), -4), ("horn", w(5, -1), -10), ("tick", w(6), -4), ("air", k, 0), ("wind", k + .2, -5), ("creep", k + .9, 0), ("harp", k + 1.6, -4),
             ("stamp", w(7), 0), ("thunder", w(7, -1), -3), ("bubble", w(8), -2), ("pop", w(8, -1), -3), ("trumpet", w(9), -8), ("clap", w(9, -1), -5), ("tick", w(10), -4), ("clang", w(10, -1), -8)])


def p11(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, T.dur)],
            [("thud", .8, -1), ("wind", .2, -3), ("drill", w(1), -3), ("ding", w(1, -1), -2), ("morse", w(2), -4), ("ding", w(2, 1), -4), ("groan", w(2, -1), -3), ("whistle", w(3), -6), ("drag", w(3, -1), -1), ("cheer", w(4), -3), ("clock", w(5), 0), ("snore", w(5, -1), -2), ("horn", w(6), -7), ("wind", w(6, -1), -3), ("whoosh", w(7), 1), ("birdsong", w(7) + .3, -5), ("drip", w(7, -1), -3),
             ("clock", w(8), -3), ("ding", w(8, -1), -3), ("squish", w(9), -2), ("squish", w(9, -1), -2), ("thunder", w(10, -1), 0), ("wind", w(10), -3)])


def p12(T):
    """The night of glass: the tune leaves with the light. Only the lake is left, and it sings."""
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .2, w(7)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("harp", 0, -4), ("boing", w(0, -1), -5), ("drip", w(1), -1), ("wind", w(1), -2), ("harp", w(1, -1), -5), ("splash", w(2), 1), ("waves", w(2), -3), ("splash", w(3), -1), ("ding", w(3, -1), -4), ("waves", w(4), -2), ("squish", w(4, -1), -5), ("icesing", w(5) - .1, 0), ("aurora", w(5), -6), ("icepop", w(5, -1) + .3, -3), ("icepop", w(6, -1) - .5, -1), ("icepop", w(6, -1), 0), ("icepop", e(6) + .1, -2),
             ("splash", w(7), -4), ("drip", w(7, 1), -2), ("drip", w(7, -1), -2), ("tick", w(8), -2), ("ding", w(9), -3), ("ding", w(9, -1), -3), ("ding", w(10, -1) + .1, 0), ("smash", w(10, -1) + .22, 0), ("icesing", w(11), -4), ("bong", w(11, -1), -9)])


def p13(T):
    """The race. Silence for the ice; then the whole band."""
    w, e = T.w, T.we
    k = e(0) + .15
    pops = [("icepop", k + .25 + a, g) for a, g in ((0, 2), (.62, 0), (.95, 3), (1.35, 1), (1.52, 2), (1.80, 0), (1.95, 3), (2.15, 1), (2.32, 2), (2.5, 3))]
    return ([("muffle", 0, e(0)), ("cut", e(0), w(1)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("cut", w(10) - .1, w(11)), ("lift", w(11), T.dur)],
            [("clock", 0, -3), ("bong", w(0, -1), -9)] + pops + [("icesing", k + .5, 0), ("icepop", w(1, 1), -2), ("harp", w(1, -1), -4), ("wind", w(2), -1), ("twist", w(2, -1), -5), ("creep", w(3) + .2, 2), ("tick", w(3, -1), -3), ("horn", w(4) - .05, -4), ("creep", w(4), 0), ("cheer", w(4, -1), -5), ("splash", w(5, -1), -2), ("camera", w(5), -1), ("ding", w(6), -3), ("whistle", w(6, 1), -7), ("boing", w(6, -1), -4),
             ("whoosh", w(7), 2), ("creep", w(7, 1), 0), ("drums", w(8) - .2, -1), ("cheer", w(8), 1), ("cheer", w(9), -4), ("creep", w(9), -2), ("horn", w(9, 1), -9), ("snap", w(9, -1), -3), ("tick", w(10), -4), ("jet", w(11, -1), -4), ("drip", w(11, -1) + .5, 0), ("splash", w(11, -1) + .2, -3)])


def p14(T):
    w, e = T.w, T.we
    d = e(8) - w(8) + .3
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(8, -1)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("muffle", w(11), T.dur)],
            [("clang", .3, -5), ("boing", w(0, -1), -4), ("splash", w(1), 0), ("bubble", w(1, 1), 0), ("icesing", w(1, 1), -4), ("bubble", w(1, -1), -2), ("wind", w(2), 0), ("waves", w(2, 1), -3), ("creep", w(3, 1), 0), ("ding", w(3, -1), -4), ("squish", w(4), 1), ("chop", w(4, -1), -4), ("air", w(5), -2), ("ding", w(5, 2), -5), ("squish", w(5, 4), 1), ("groan", w(5, -1), -3), ("drums", w(6) - .1, -2), ("trumpet", w(6, -1), -6), ("cheer", w(6, -1), -3),
             ("bubble", w(7), -2), ("creep", w(7, 1), 0), ("aurora", w(8), -4), ("whoosh", w(8) + d - 1.05, 3), ("icepop", w(8, -1), 0), ("boing", w(8, -1) + .3, -5), ("camera", w(9), 0), ("camera", w(9, 1), 0), ("camera", w(9, -1), 0), ("horn", w(10), -5), ("whistle", w(10, -1), -5), ("creep", w(11), 0), ("tick", w(11, -1), -4)])


def p15(T):
    """The podium; a pebble; a sea."""
    w, e = T.w, T.we
    k = e(4) + .2
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("cut", w(10) - .1, w(11)), ("cut", w(12) - .2, T.dur)],
            [("trumpet", 0, -5), ("cheer", .1, -4), ("ding", w(0, -1), -2), ("clap", w(0, -1) + .2, -5), ("tick", w(1) + .8, 2), ("tick", w(1) + 1.1, 2), ("coins", w(1) + 1.4, -6), ("squish", w(2), -5), ("harp", w(2, -1), -4), ("drip", w(3), -3), ("wind", w(3), -4), ("drip", w(3, -1), -3), ("splash", w(4, -1), -4), ("icesing", k, -2), ("icepop", k + 1.25, -3), ("creep", k + 1.5, 1), ("harp", k + 1.8, -5), ("cheer", w(5), -1), ("snap", w(5, 1), -2), ("horn", w(5, -1), -5),
             ("wind", w(6), -4), ("bong", w(6, 1), -8), ("thud", w(6, 2), -1), ("tick", w(7), -4), ("tick", w(7, -1), -2), ("snap", w(8), -2), ("snap", w(8, 1), -3), ("ding", w(8, -1), -4), ("pop", w(9, 1), 2), ("flood", w(9, 1) + .1, -5), ("burp", w(9, -1), -2), ("rumble", w(10), 0), ("groan", w(10, -1), -3), ("boing", w(11), -4), ("bubble", w(11, -1), -2),
             ("waves", w(12), -1), ("sting", w(12, 1), -7), ("wind", w(12, -1), 0), ("rumble", w(12, -1), -1)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "p" and k[1:].isdigit()}
