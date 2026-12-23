"""Story sounds of film 11, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A wood that is one tree: a knock on bark, and always the same answer, the rustle of trembling leaves; paper, stamps, a cart on rails of root, a hum under the ground.
The rest comes from films 5 to 10."""
import numpy as np
import sfx as FX
import f10_sound                                                   # registers the sounds of films 5 to 10 as well

SR = FX.SR
R = np.random.default_rng(47000)
_env = f10_sound._env


def knock():
    """Knuckles on a trunk: three, round and woody."""
    n = int(.95 * SR)
    x = np.zeros(n)
    for k0, g in ((.0, .85), (.19, .9), (.40, 1.)):
        k = int(k0 * SR)
        t = np.arange(n - k) / SR
        x[k:] += g * (np.sin(2 * np.pi * 290 * t) * np.exp(-t * 38) + .6 * np.sin(2 * np.pi * 612 * t) * np.exp(-t * 60) + .25 * FX._norm(FX._bp(R.standard_normal(n - k), 900, 4200)) * np.exp(-t * 120))
    return FX._norm(x)


def rustle():
    """His voice: ten thousand leaves on flat stalks, a shiver that comes and goes."""
    n = int(1.9 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k in R.integers(0, n - 800, 900):
        m = int(R.integers(180, 700))
        a = np.exp(-((k / SR - .75) / .42) ** 2)
        x[k:k + m] += a * R.uniform(.3, 1) * R.standard_normal(m) * np.hanning(m)
    x = FX._bp(x, 1600, 9000) * (.7 + .3 * np.sin(2 * np.pi * 13 * t))
    return FX._norm(x) * _env(n, .05, .4)


def paper():
    """A sheet is pulled out of the pile and laid down."""
    n = int(.7 * SR)
    t = np.arange(n) / SR
    x = FX._bp(R.standard_normal(n), 1200, 8000) * np.interp(t, [0, .12, .30, .34, .42, .7], [0, .7, .2, 1., .25, 0]) * (.6 + .4 * np.abs(np.sin(2 * np.pi * 31 * t)))
    return FX._norm(x)


def hammer():
    """Hammer on nail and plank: four blows."""
    n = int(1.6 * SR)
    x = np.zeros(n)
    for i in range(4):
        k = int(.37 * i * SR)
        t = np.arange(n - k) / SR
        x[k:] += np.sin(2 * np.pi * 190 * t) * np.exp(-t * 30) + .35 * np.sin(2 * np.pi * (2350 + 90 * i) * t) * np.exp(-t * 26) + .5 * FX._norm(FX._bp(R.standard_normal(n - k), 800, 5000)) * np.exp(-t * 90)
    return FX._norm(x)


def deephum():
    """What the electric ear hears: a slow choir of roots, almost too low, that breathes."""
    n = int(4.2 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for f, g in ((55, .9), (82.6, 1.), (110.4, .8), (165.1, .45), (220.9, .25)):
        x += g * np.sin(2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * (.7 + f / 400) * t + f))) / SR) * (.7 + .3 * np.sin(2 * np.pi * .5 * t + f))
    x += .5 * FX._norm(FX._bp(R.standard_normal(n), 90, 420)) * (.5 + .5 * np.sin(2 * np.pi * .8 * t))
    return FX._norm(x) * _env(n, .5, .8)


def reels():
    """The recorder: motor, tape, a small squeak at each turn."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    x = .5 * FX._norm(FX._bp(R.standard_normal(n), 400, 2400)) * (.8 + .2 * np.sin(2 * np.pi * 7 * t)) + .3 * np.sin(2 * np.pi * 118 * t)
    x += .12 * np.sin(2 * np.pi * 1900 * t) * np.clip(np.sin(2 * np.pi * 1.4 * t), 0, 1) ** 12
    return FX._norm(x) * _env(n, .15, .3)


def swing():
    """An empty swing: two notes of rust."""
    n = int(2.8 * SR)
    x = np.zeros(n)
    for k0, f0, f1 in ((.1, 940, 1180), (1.2, 1120, 860)):
        k, m = int(k0 * SR), int(.75 * SR)
        t = np.arange(m) / SR
        f = np.linspace(f0, f1, m) * (1 + .02 * np.sin(2 * np.pi * 27 * t))
        x[k:k + m] += (np.sin(2 * np.pi * np.cumsum(f) / SR) + .4 * np.sin(2 * np.pi * np.cumsum(2.01 * f) / SR)) * np.hanning(m)
    return FX._norm(x)


def snip():
    """Small teeth on a green stalk, one after another."""
    n = int(1.1 * SR)
    x = np.zeros(n)
    for i in range(8):
        k = int((.11 * i + .01 * R.random()) * SR)
        t = np.arange(n - k) / SR
        x[k:] += (.7 + .3 * R.random()) * (np.sin(2 * np.pi * (1250 + 260 * R.random()) * t) * np.exp(-t * 130) + .7 * FX._norm(FX._bp(R.standard_normal(n - k), 1500, 7000)) * np.exp(-t * 170))
    return FX._norm(x)


def glassrain():
    """A storm of splinters from the side."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    x = .35 * FX._norm(FX._bp(R.standard_normal(n), 300, 1800)) * _env(n, .1, .5)
    for k in R.integers(0, n - 4000, 170):
        m, f = 4000, R.uniform(2200, 8800)
        u = np.arange(m) / SR
        x[k:k + m] += R.uniform(.2, .8) * np.sin(2 * np.pi * f * u) * np.exp(-u * R.uniform(40, 110))
    return FX._norm(x) * _env(n, .05, .4)


FX.FX.update(knock=knock, rustle=rustle, paper=paper, hammer=hammer, deephum=deephum, reels=reels, swing=swing, snip=snip, glassrain=glassrain)


def r01(T):
    w, e = T.w, T.we
    a, b = e(0) + .2, e(1) + .2
    return ([("lift", 0, w(0)), ("cut", a - .1, w(1)), ("cut", b - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(8, -2)), ("lift", w(8, -2), T.dur)],
            [("knock", .1, 2), ("rustle", a, 1), ("stamp", w(1), -3), ("knock", w(1, 1) + .2, 0), ("rustle", b, 1), ("boing", w(2), -5), ("sting", w(2, -1), -6), ("whoosh", w(3), -2), ("ding", w(4), -4), ("paper", w(4, -1), -2), ("tick", w(5), -4), ("till", w(6), -6), ("riser", w(6), -7), ("thud", w(6, -1), 0), ("clock", w(7, -1), -5), ("rustle", w(8), -5), ("sting", w(8, -2), -4), ("boom", w(8, -1), -5)])


def r02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), T.dur)],
            [("paper", .05, 0), ("paper", w(0, 2), 0), ("paper", w(0, 4), 0), ("ding", w(1, -1), -6), ("boing", w(2), -5), ("baa", w(2, -1), -10), ("paper", w(3), 0), ("tick", w(3, -1), -4), ("creep", w(4), -4), ("snap", w(4, -1), -3), ("harp", w(5), -6), ("ding", w(5, -1), -4), ("alarm", w(6), -9), ("drums", w(6, 3), -8), ("bong", w(7), -7), ("aurora", w(7, -1), -5), ("stamp", w(8, -2), 1), ("stamp", w(8, -1), 2), ("rustle", w(8, -1) + .3, -5)])


def r03(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("lift", w(9), T.dur)],
            [("blower", 0, -3), ("wind", w(0, 3), -4), ("tick", w(1), -4), ("snap", w(1, -2), -4), ("harp", w(2), -2), ("aurora", w(2, 2), -4), ("boing", w(3), -6), ("whistle", w(3, -1), -10), ("bong", w(4), -3), ("tick", w(4, -1), -4), ("birdsong", w(5), -7), ("drag", w(5, -1), -5), ("morse", w(6), -9), ("ding", w(6, -1), -2), ("wind", w(7), -3), ("aurora", w(7, -1), -5), ("snap", w(8), -4), ("quill", w(8, -1), -3), ("suck", w(9), -4), ("slide", w(9, 2), -1), ("boing", w(10), -4), ("twist", w(10, -1), -3), ("smash", e(10) - .1, -7)])


def r04(T):
    w, e = T.w, T.we
    k = e(3) + .2
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", k - .1, w(4)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("muffle", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), T.dur)],
            [("creep", 0, -3), ("tick", w(0, -1), -4), ("ding", w(1), -5), ("rails", w(1), -6), ("paper", w(2), -2), ("boing", w(2, -1), -5), ("sneeze", w(3, -1), -7), ("rails", k, 1), ("scream", k + .4, -10), ("scream", w(4), -11), ("rails", w(4), -2), ("whoosh", w(5), 0), ("rails", w(5, -1), -3), ("aurora", w(6), -4), ("bubble", w(6, -1), -5), ("harp", w(7), -5), ("squish", w(8), -4), ("ding", w(8, -1), -4), ("aurora", w(9), -5), ("rails", w(9, -1), -8)])


def r05(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(3)), ("lift", w(5), e(5)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("lift", w(9), e(9)), ("lift", w(10), e(10)), ("cut", w(11) - .1, w(11, 3)), ("muffle", w(11, 3), T.dur)],
            [("harp", 0, -1), ("aurora", .3, -3), ("pour", w(1), -4), ("coins", w(1, -1), -8), ("paper", w(2), 0), ("till", w(2, -1), -3), ("drip", w(3), -3), ("bubble", w(3, -1), -4), ("twist", w(4), -5), ("whoosh", w(5), -2), ("cheer", w(5, -1), -9), ("tick", w(6), -4), ("groan", w(7), -4), ("thud", w(7, -1), 1), ("trumpet", w(8, -1), -4), ("whoosh", w(9), 0), ("horn", w(9, -1), -13), ("boing", w(10), -5), ("ding", w(10, -1), -5), ("clock", w(11), -4), ("sting", w(11, -1), -6)])


def r06(T):
    w, e = T.w, T.we
    k = e(2) + .2
    return ([("cut", 0, w(1)), ("cut", w(1), w(2)), ("cut", w(2), k), ("cut", k, w(3)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("lift", w(8), T.dur)],
            [("till", .1, -2), ("clang", w(0, -1), -5), ("wind", w(1), -4), ("clock", w(1, -1), -4), ("sting", w(2, -1), -3), ("rails", k, -8), ("tick", k + .3, -2), ("till", k + .8, -4), ("tick", k + 1.2, -2), ("ding", w(3) - .35, 0), ("harp", w(3, 1), -2), ("aurora", w(3, -1), -3), ("knock", w(4), 0), ("knock", w(4, 3), 0), ("knock", w(4, -2), 0), ("rustle", w(5), -2), ("quill", w(6), -3), ("tick", w(6, -1), -5), ("harp", w(7), -4), ("whoosh", w(7, -1), 0), ("rustle", w(7, -1), -3), ("deskbell", w(8), -5), ("rustle", w(8, -1), -1)])


def r07(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(5)), ("lift", w(5), e(5)), ("cut", w(6) - .1, e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), e(10)), ("lift", w(11), T.dur)],
            [("whoosh", 0, 1), ("wind", .5, -1), ("trumpet", w(1), -3), ("thud", w(1, -1), 0), ("trumpet", w(2, 1), -8), ("ding", w(2, -1), -7), ("tick", w(3), -4), ("boing", w(4), -6), ("ding", w(4, -1), -5), ("suck", w(5), -5), ("whoosh", w(5, -1), -4), ("drip", w(6), -3), ("pop", w(6, -1), -1), ("thud", w(7), 2), ("thud", w(7, -1), 3), ("wind", w(8), -3), ("aurora", w(8, -1), -4), ("clock", w(9), -3), ("riser", w(10), -6), ("rustle", w(10, -1), -2), ("paper", w(11), 0), ("snap", w(11, -1), -3)])


def r08(T):
    w, e = T.w, T.we
    k = e(5) + .2
    return ([("cut", 0, w(1)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(3)), ("lift", w(4), e(4)), ("cut", w(5) - .1, k), ("lift", k, e(6)), ("lift", w(7), e(7)), ("lift", w(8), T.dur)],
            [("timber", 0, 0), ("thud", .7, 2), ("clock", w(1), -5), ("bong", w(1, -1), -7), ("rustle", w(2), -5), ("drip", w(2, -1), -3), ("whoosh", w(3), -3), ("snap", w(3, -1), -5), ("alarm", w(4), -7), ("sizzle", w(4), 0), ("boom", w(4, 1), -4), ("splash", w(4, -1), -6), ("wind", w(5), -3), ("pop", k, 0), ("pop", k + .22, 0), ("pop", k + .4, -1), ("pop", k + .7, -1), ("harp", k + .5, -3), ("rustle", w(6, -1), -3), ("sizzle", w(7), -2), ("laugh", w(7, -2), -6), ("boing", w(8), -5), ("sizzle", w(8, -1), -4), ("scream", w(8, -1) + .2, -12)])


def r09(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("muffle", w(9), T.dur)],
            [("wind", 0, 0), ("teeth", .2, -2), ("teeth", w(0, 1), -3), ("squish", w(0, -1), -3), ("snore", w(1), -4), ("lullaby", w(1, 1), -8), ("knock", w(2), -6), ("aurora", w(2, -1), -6), ("slide", w(3, 3), -7), ("harp", w(4), -3), ("snap", w(4, 2), -5), ("aurora", w(5), -2), ("chew", w(5, 1), -6), ("clang", w(6), -9), ("tick", w(6, -1), -4), ("creep", w(7), -4), ("chop", w(7, -1), -4), ("wind", w(8), -3), ("squish", w(8, -1), -5), ("tick", w(9), -5), ("creep", w(9, -1), -5)])


def r10(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(3, 1)), ("lift", w(3, 1), e(3)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6, -2) - .05, w(7)), ("cut", w(7), w(8)), ("lift", w(8), T.dur)],
            [("rustle", 0, 2), ("birdsong", .3, -8), ("teeth", w(0, 2), -6), ("twist", w(1), -4), ("snap", w(1, -1), -4), ("whoosh", w(2), -2), ("harp", w(2, -1), -4), ("sneeze", w(3) + .35, -5), ("rustle", w(3, 1) + .2, 3), ("rustle", w(4), 0), ("harp", w(4, -1), -4), ("rumble", w(5), -3), ("rustle", w(5, 1), 3), ("boing", w(5, -1), -6), ("paper", w(6), 0), ("sting", w(6, -1), -6), ("quill", w(7), -2), ("stamp", w(8), 0), ("stamp", w(8, 1), 1), ("stamp", w(8, -1), 2), ("rustle", w(8, -1), -1)])


def r11(T):
    w, e = T.w, T.we
    k = e(2) + .5
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("cut", w(2) - .1, k), ("cut", k, w(3)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(8, 4)), ("lift", w(8, 4), e(8)), ("cut", w(9) - .1, T.dur)],
            [("reels", .1, -2), ("creep", w(0, 4), -4), ("clang", w(0, -1), -10), ("suck", w(1), -7), ("reels", w(2), -5), ("snap", w(2, -1), -4), ("deephum", k, 4), ("rustle", k + 2.2, -9), ("deephum", w(3), 3), ("thunder", w(4), 0), ("wind", w(4), 1), ("rustle", w(4, -1), 2), ("wind", w(5), 2), ("rustle", w(5, -2), 3), ("harp", w(6), -5), ("deephum", w(6, -2), -4), ("bong", w(6, -1), -8), ("tick", w(7), -4), ("whoosh", w(7, -1), -4), ("knock", w(8) + .5, 3), ("rails", w(8) + 1.0, -9),
             ("deephum", w(8, 4), -2), ("ding", w(8, -1), -2), ("knock", w(9), -5), ("knock", w(9, 2), -4), ("groan", w(9, -1), -5)])


def r12(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("cut", w(6) - .1, e(6)), ("cut", w(7) - .1, e(7)), ("lift", w(8), w(8, 3)), ("cut", w(8, 3), T.dur)],
            [("stamp", .15, -2), ("stamp", .55, -2), ("stamp", .95, -2), ("ding", w(0, -1), -4), ("paper", w(1), 0), ("harp", w(2), -5), ("quill", w(2, -1), -4), ("clock", w(3), -5), ("aurora", w(3, -1), -6), ("groan", w(4), -5), ("snore", w(4, 1), -6), ("groan", w(4, 2), -6), ("tick", w(4, -1), -3), ("swing", w(5), 0), ("swing", w(5, -1), -2), ("wind", w(5, -1), -3), ("drag", w(6), -7), ("snap", w(6, -1), -6), ("wind", w(7), -1), ("bong", w(7, -1), -8),
             ("pop", w(8, 1), -2), ("pop", w(8, 1) + .2, -2), ("pop", w(8, 2), -2), ("rustle", w(8, 2), -4), ("snip", w(8, 4), 0), ("sting", w(9), -5), ("creep", w(9, 1), -2), ("snap", w(9, -1), -4)])


def r13(T):
    w, e = T.w, T.we
    k = e(3) + .3
    return ([("cut", 0, w(1)), ("cut", w(1), w(3)), ("cut", w(3), k), ("cut", k, w(5)), ("lift", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(7, 2)), ("lift", w(7, 2), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(11)), ("lift", w(11), T.dur)],
            [("wind", 0, -5), ("rustle", .15, -2), ("creep", w(0, -2), -5), ("tick", w(1), -5), ("rustle", w(2), 1), ("squish", w(2, -1), -5), ("sting", w(3), -6), ("riser", w(3, -3), -4), ("snap", w(3, -1), -3), ("drums", w(3, -1), -7), ("clang", k + .5, -6), ("sting", k + .55, -2), ("chew", k + 1.0, -1), ("chew", w(4, -1), -3), ("harp", w(5), -3), ("squish", w(5, -1), -2), ("ding", w(6), -4), ("snip", w(6, 2), 1), ("coo", w(7), -6), ("boing", w(7, 2), -5), ("chew", w(7, -1), -2),
             ("snore", w(8), -6), ("lullaby", w(8, 2), -9), ("timber", w(9), -3), ("thud", w(9, 1), 1), ("snip", w(9, 2), -1), ("thud", w(9, -2), 0), ("wind", w(9, -1), -2), ("bong", w(10, -1), -6), ("stamp", w(11), 2), ("rustle", w(11), 2), ("whoosh", w(11, 1), 0)])


def r14(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("lift", w(1), e(1)), ("lift", w(2), e(2)), ("muffle", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("lift", w(8), e(8)), ("muffle", w(9), e(9)), ("lift", w(10), T.dur)],
            [("hammer", .1, 1), ("hammer", w(0, -1) - .3, 0), ("birdsong", w(1), -8), ("harp", w(1, -1), -2), ("cheer", w(2), -6), ("pop", w(2, 1), -2), ("pop", w(2, 2), -2), ("rustle", w(2, -1), 0), ("pop", w(3, 2), -1), ("pop", w(3, 3), -1), ("pop", w(3, 4), -1), ("pop", w(3, -1), 0), ("ding", w(3, -1) + .25, -4), ("chew", w(4), -4), ("groan", w(4, -1), -7), ("wind", w(5), -3), ("aurora", w(5, 1), -4), ("bong", w(5, -1), -8), ("twist", w(6), -3), ("snap", w(6, -1), -3),
             ("whoosh", w(7), -1), ("thud", w(7) + .5, -2), ("whoosh", w(7, 2), -1), ("thud", w(7, -1), -2), ("riser", w(8), -7), ("pop", w(8, -1), 3), ("boing", w(8, -1) + .1, -2), ("blower", w(9), -5), ("harp", w(9, -2), -4), ("squish", w(10), -2), ("chew", w(10, -1), -3)])


def r15(T):
    w, e = T.w, T.we
    k = e(2) + .2
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", k - .1, w(3)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(7)), ("muffle", w(8), e(8)), ("lift", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("quill", .1, -2), ("ding", w(0, 2), -4), ("quill", w(0, 3), -2), ("stamp", w(0, -1), 1), ("tick", w(1), -5), ("harp", w(2), -7), ("rustle", k + .1, 3), ("cheer", w(3), -5), ("pop", w(3, -1), -1), ("rustle", w(4), 0), ("aurora", w(4, -1), -3), ("stamp", w(5, 1), 1), ("stamp", w(5, 2), 2), ("stamp", w(5, -1), 4), ("cheer", w(5, -1) + .2, -5), ("rustle", w(5, -1) + .3, 0), ("clock", w(6), -5), ("rustle", w(6, -1), -5), ("twist", w(7), -5), ("riser", w(7, -4), -5), ("scream", w(7, -1), -13),
             ("aurora", w(8), -3), ("harp", w(8, -1), -4), ("splash", w(9), -7), ("deskbell", w(9, -1), -4), ("glassrain", w(10), 1), ("smash", w(10, -1), -4), ("scream", w(10, -1) + .2, -12), ("glassrain", w(10, -1) + .4, -2)])


SCENES = {f"R{i:02d}": globals()[f"r{i:02d}"] for i in range(1, 16)}
