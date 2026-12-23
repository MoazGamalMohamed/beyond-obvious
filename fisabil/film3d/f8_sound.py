"""Story sounds of film 8, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

Water speaks in this film: suckers that let go, a drain that burps, a ride through a pipe, a jet in the face. Also new: cuffs, a heart, applause,
a party blower, a music box for a sleeper, popcorn, a stone that walks. The rest comes from films 5, 6 and 7."""
import numpy as np
import sfx as FX
import f7_sound                                                    # registers the sounds of films 5 to 7 as well

SR = FX.SR
R = np.random.default_rng(2016)
_env = f7_sound._env


def suck():
    """Three suckers let go of the glass, one after another."""
    x = np.zeros(int(.5 * SR))
    for k0, f in ((.0, 420), (.13, 520), (.24, 660)):
        k, n = int(k0 * SR), int(.11 * SR)
        t = np.arange(n) / SR
        x[k:k + n] += np.sin(2 * np.pi * np.cumsum(f + 1500 * (t / .11) ** 3) / SR) * np.sin(np.pi * t / .11) ** .7 + .35 * FX._bp(R.standard_normal(n), 900, 4000) * np.exp(-((t - .10) / .012) ** 2)
    return FX._norm(x)


def burp():
    """A drain has eaten two heroes."""
    n = int(1.5 * SR)
    t = np.arange(n) / SR
    f = 95 + 45 * np.sin(2 * np.pi * 1.3 * t) - 25 * t
    p = 2 * np.pi * np.cumsum(f * (1 + .18 * np.sin(2 * np.pi * 17 * t))) / SR
    x = np.tanh(2.2 * sum(np.sin(k * p) / k ** .8 for k in range(1, 9))) * (.6 + .4 * np.sin(2 * np.pi * 13 * t))
    return FX._norm(FX._bp(x, 90, 1900) + .25 * FX._bp(R.standard_normal(n), 300, 1400)) * _env(n, .04, .35)


def slide():
    """The ride: water, a pipe, bends."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    a = FX._bp(R.standard_normal(n), 300, 1500) * (.6 + .4 * np.sin(2 * np.pi * .9 * t))
    b = FX._bp(R.standard_normal(n), 1800, 6500) * (.5 + .5 * np.sin(2 * np.pi * .9 * t + 2)) ** 2
    return FX._norm(a + .8 * b + .25 * np.sin(2 * np.pi * np.cumsum(150 + 40 * np.sin(2 * np.pi * .9 * t)) / SR)) * _env(n, .25, .6)


def jet():
    """A litre of sea water, well aimed."""
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    x = FX._bp(R.standard_normal(n), 700, 7000) * np.exp(-t * 2.2) + .9 * FX._bp(R.standard_normal(n), 250, 2200) * np.exp(-((t - .28) / .10) ** 2) * 1.4
    return FX._norm(x) * _env(n, .02, .3)


def heart():
    """Lub, dub; lub, dub."""
    x = np.zeros(int(1.7 * SR))
    for k0, f, g in ((.0, 62, 1.), (.24, 80, .7), (.86, 62, 1.), (1.10, 80, .7)):
        k, n = int(k0 * SR), int(.30 * SR)
        t = np.arange(n) / SR
        x[k:k + n] += g * np.sin(2 * np.pi * np.cumsum(f * (1 + 1.6 * np.exp(-t * 40))) / SR) * np.exp(-t * 14) * np.clip(t / .004, 0, 1)
        x[k:k + n] += .12 * g * np.sin(2 * np.pi * 3 * f * t) * np.exp(-t * 20)
    return FX._norm(np.tanh(1.5 * x))


def drums():
    """A roll, and a crash."""
    n = int(1.9 * SR)
    x = np.zeros(n)
    k = 0.
    while k < 1.05:
        i, m = int(k * SR), int(.16 * SR)
        t = np.arange(m) / SR
        g = .35 + .65 * k
        x[i:i + m] += g * (np.sin(2 * np.pi * np.cumsum(170 + 70 * np.exp(-t * 50)) / SR) * np.exp(-t * 26) + .6 * FX._bp(R.standard_normal(m), 1200, 6500) * np.exp(-t * 40))
        k += .062
    i = int(1.12 * SR)
    t = np.arange(n - i) / SR
    x[i:] += 1.3 * FX._bp(R.standard_normal(n - i), 3000, 13000) * np.exp(-t * 4.5) + 1.2 * np.sin(2 * np.pi * np.cumsum(55 + 60 * np.exp(-t * 30)) / SR) * np.exp(-t * 9)
    return FX._norm(x)


def clap():
    """Two hundred fins."""
    n = int(2.6 * SR)
    x = np.zeros(n)
    for _ in range(420):
        i, m = int(R.uniform(0, 2.45) * SR), int(.05 * SR)
        t = np.arange(min(m, n - i)) / SR
        c = R.uniform(900, 2400)
        x[i:i + m] += R.uniform(.2, 1) * FX._bp(R.standard_normal(m), c * .7, c * 1.6)[:len(t)] * np.exp(-t * R.uniform(70, 140))
    return FX._norm(x) * _env(n, .25, .8)


def blower():
    """A party blower: it unrolls, and thinks better of it."""
    n = int(.75 * SR)
    t = np.arange(n) / SR
    f = 330 + 260 * np.sin(np.pi * np.clip(t / .7, 0, 1))
    p = 2 * np.pi * np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * 38 * t))) / SR
    return FX._norm(FX._bp(np.tanh(2 * sum(np.sin(k * p) / k ** .6 for k in range(1, 9))), 350, 4200)) * _env(n, .03, .12)


def lullaby():
    """A music box, somewhere in a dream."""
    x = np.zeros(int(4.0 * SR))
    for i, f in enumerate((783.99, 659.25, 783.99, 1046.5, 987.77, 783.99, 880., 659.25)):
        k, n = int(i * .38 * SR), int(1.1 * SR)
        t = np.arange(n) / SR
        x[k:k + n] += (np.sin(2 * np.pi * f * t) + .35 * np.sin(2 * np.pi * 3.01 * f * t) * np.exp(-t * 9) + .15 * np.sin(2 * np.pi * 5.4 * f * t) * np.exp(-t * 20)) * np.exp(-t * 4.2) * np.clip(t / .003, 0, 1)
    return FX._norm(x) * _env(len(x), .005, .4)


def cuffs():
    """One pair of cuffs, dropped."""
    n = int(.8 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for k0 in (0., .07, .13, .22, .34):
        i = int(k0 * SR)
        s = t[:n - i]
        for f in R.uniform(2300, 7600, 4):
            x[i:] += np.sin(2 * np.pi * f * s) * np.exp(-s * R.uniform(16, 34)) * (1 - k0)
    return FX._norm(x)


def corn():
    """Popcorn, eaten by a machine."""
    x = np.zeros(int(.9 * SR))
    for k0 in (.0, .19, .37, .58):
        k, n = int(k0 * SR), int(.13 * SR)
        g = (R.random(n) < 900 / SR) * R.uniform(.3, 1, n)
        x[k:k + n] += FX._bp(np.convolve(g, np.exp(-np.arange(90) / 14), "same") * R.standard_normal(n), 700, 8000) * np.sin(np.pi * np.arange(n) / n)
    return FX._norm(x)


def drag():
    """A stone goes for a walk on dry mud."""
    n = int(3.0 * SR)
    t = np.arange(n) / SR
    g = (R.random(n) < 160 / SR) * R.uniform(.2, 1, n)
    x = FX._bp(R.standard_normal(n), 120, 700) * (.6 + .4 * np.sin(2 * np.pi * 1.7 * t + np.sin(2 * np.pi * .6 * t))) + .5 * FX._bp(np.convolve(g, np.exp(-np.arange(200) / 40), "same") * R.standard_normal(n), 500, 4200)
    return FX._norm(x) * _env(n, .4, .7)


def alarm():
    """The night alarm of a small aquarium."""
    n = int(1.8 * SR)
    t = np.arange(n) / SR
    f = np.where((t * 2.8) % 1 < .5, 740., 587.)
    p = 2 * np.pi * np.cumsum(f) / SR
    return FX._norm(FX._bp(np.tanh(1.6 * (np.sin(p) + .5 * np.sin(2 * p) + .4 * np.sin(3 * p))), 400, 3600)) * _env(n, .02, .3)


FX.FX.update(suck=suck, burp=burp, slide=slide, jet=jet, heart=heart, drums=drums, clap=clap, blower=blower, lullaby=lullaby, cuffs=cuffs, corn=corn, drag=drag, alarm=alarm)


def o01(T):
    """The alarm first; the jazz comes in with the name of the prisoner."""
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("muffle", w(1), e(1)), ("cut", w(4) - .1, w(4, -1)), ("lift", w(6), e(6)), ("lift", w(7, -1), e(7)), ("cut", w(8, 1) - .1, w(9)), ("cut", w(10) - .1, w(11)), ("lift", w(11), T.dur)],
            [("alarm", .05, -5), ("sting", w(0, -1), -4), ("thud", w(1), -3), ("tick", w(2), -5), ("suck", w(2, -1), -4), ("boing", w(3, -1), -6), ("squish", w(4, -1), -3), ("riser", w(5), -8), ("ding", w(6), -3), ("boing", w(6, -1), -4), ("whoosh", w(7), 0), ("harp", w(7, -1), -7), ("pop", w(8), -4), ("bubble", w(8, -1), -3),
             ("squish", e(8) + .3, 1), ("squish", e(8) + .7, 1), ("tick", e(8) + 1.2, -3), ("bubble", w(9, -1), -4), ("tick", w(10), -4), ("pop", w(10, -1), -4), ("cuffs", w(11, 1), -4), ("sting", w(11, -1), -8)])


def o02(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("cut", w(5, -1) - .1, w(6)), ("muffle", w(6), e(6)), ("lift", w(8), e(8)), ("lift", w(10), e(10)), ("cut", w(11) - .1, T.dur)],
            [("drip", .15, -1), ("squish", .5, -1), ("squish", .9, -2), ("boing", w(1), -5), ("twist", w(2), -6), ("ding", w(2, -1), -5), ("tick", w(3, -1), -5), ("bubble", w(4), -4), ("clock", w(4, -1), -4), ("bong", w(5, -1), -7), ("tick", w(6), -5), ("suck", w(6, -1) - .1, 0), ("drip", w(7), -1), ("whoosh", w(8), 1), ("wind", w(8, -1), -6),
             ("tick", w(9), -5), ("waves", w(10) - .2, -3), ("gull", w(10, -1), -6), ("tick", w(11), -4), ("whoosh", e(11) + .45, 4), ("scream", e(11) + .55, -8), ("burp", e(11) + 1.0, 1)])


def o03(T):
    """The pipe has the sound for itself; the cork has the last word."""
    w, e = T.w, T.we
    b, c = e(4) + .25, e(9) + .15
    return ([("lift", 0, e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(3)), ("cut", b - .05, w(5)), ("muffle", w(5), e(7)), ("cut", w(8, -1), c), ("lift", c + .4, T.dur)],
            [("slide", 0, 2), ("scream", .1, -9), ("trumpet", w(1), -8), ("whoosh", w(1, -1), 1), ("drip", w(2, 1), 0), ("groan", w(2, -1), -6), ("whoosh", w(3, -1), 2), ("slide", w(4), 0), ("bong", b + .10, 3), ("groan", b + .7, -1), ("groan", w(5, -1), -4), ("clang", w(6, -1), -2), ("bong", w(7, -1), -9), ("pour", w(8), -1), ("flood", w(9), -5),
             ("riser", c, -3), ("groan", c + .5, 0), ("pop", c + 1.0, 5), ("splash", c + 1.15, 1), ("smash", c + 1.4, -4)])


def o04(T):
    w, e = T.w, T.we
    k = e(9) + .15
    return ([("cut", 0, w(0, 1)), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("lift", w(3), e(4)), ("cut", w(4, -1) - .1, w(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(7, 1)), ("cut", k - .1, w(10)), ("cut", w(11) - .1, T.dur)],
            [("ding", .1, -4), ("coins", w(1, -1), -4), ("suck", w(2, 1), -1), ("squish", w(2, -1), -1), ("suck", w(3), -1), ("suck", w(3, -1), 0), ("squish", w(4), 0), ("riser", w(4, 1), -7), ("pop", w(4, -1) + .3, 3), ("squish", w(5, -1), 0), ("tick", w(6), -5), ("snap", w(6, -1), -1), ("trumpet", w(7, -1), -9), ("gull", w(7, -1) + .3, -4),
             ("ding", w(8, -1), -3), ("twist", w(9), -4), ("groan", k + .1, 0), ("twist", k + .7, 0), ("pop", k + 1.2, 2), ("pop", k + 1.5, 2), ("clang", k + 1.8, 0), ("bong", k + 2.2, -1), ("boing", k + 2.5, -3), ("ding", w(10), -3), ("tick", w(11), -4), ("spark", w(11, -1), -5)])


def o05(T):
    w, e = T.w, T.we
    k = e(6) + .15
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(3), e(4)), ("muffle", w(5), e(5)), ("cut", w(6, -1), k), ("lift", k + .2, w(7)), ("cut", w(8, 1) - .1, w(8, -1)), ("cut", w(9) - .1, w(10)), ("lift", w(11), e(11)), ("cut", w(12, -1) - .1, T.dur)],
            [("pour", .1, -3), ("spark", w(1), -5), ("harp", w(1, -1), -6), ("tick", w(2), -4), ("spark", w(3, 1), -4), ("whoosh", w(3, -1), 0), ("ding", w(4), -5), ("squish", w(5), -1), ("chew", w(5, -1), -6), ("riser", w(6), -7), ("blower", k + .05, -3), ("blower", k + .45, -2), ("blower", k + .8, -1), ("boing", k + 1.3, -4),
             ("snap", w(7), -5), ("snore", w(7, -1), -4), ("clap", w(8, 1), -5), ("suck", w(9), -3), ("sting", w(9, -1), -6), ("tick", w(10), -4), ("harp", w(11), -7), ("ding", w(11, -1), -4), ("bong", w(12, -1), -3), ("wind", w(12, -1) + .2, -6)])


def o06(T):
    """The hearts are the band: the music leaves them the floor."""
    w, e = T.w, T.we
    return ([("cut", 0, w(3)), ("lift", w(4), e(4)), ("muffle", w(5), e(5)), ("lift", w(6), e(6)), ("cut", w(7, -1) - .1, w(9)), ("muffle", w(9), e(9)), ("lift", w(10), e(10)), ("cut", w(10, -1), T.dur)],
            [("heart", .05, 4), ("heart", w(1), 4), ("heart", w(2), 2), ("thud", w(2, -1), -2), ("thud", w(3), 1), ("thud", w(3, 1), 0), ("thud", w(3, -1), -1), ("drums", w(4) - .2, 0), ("clap", w(4, -1), -6), ("bubble", w(5), -3), ("coins", w(5, -1) - .2, -3), ("fizz", w(5, -1) + .2, -3), ("trumpet", w(6, -1), -6), ("whoosh", w(7), 0),
             ("heart", w(7, 1), 2), ("tick", w(8), -2), ("sting", w(8), -7), ("squish", w(9), 0), ("squish", w(9, 1), 0), ("snore", w(9, -1), -7), ("waves", w(10), -6), ("boing", w(10, 1), -6), ("thud", w(11), 0), ("tick", w(12), -4)])


def o07(T):
    w, e = T.w, T.we
    k = e(5) + .15
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(2, -1), w(4)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("lift", w(7, -1), e(7)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(11), T.dur)],
            [("gun", .15, -10), ("tick", .4, -3), ("ding", w(0, -1), -4), ("tick", w(1), -5), ("buzz", w(2), -5), ("snap", w(2, 1), 0), ("scream", w(3), -9), ("boing", w(3) + .3, -4), ("snore", w(4), -2), ("snore", w(4, -1), -4), ("drip", w(5), 0), ("drip", w(5, -1), 0),
             ("squish", k + .2, 1), ("squish", k + .7, 1), ("tick", k + 1.2, -2), ("riser", k + 1.0, -8), ("jet", k + 1.75, 3), ("spark", k + 2.0, 1), ("smash", k + 2.05, 0), ("sting", w(6), -5), ("splash", w(6, 1), -4), ("gun", w(7, -1), -7), ("ding", w(8), -4), ("tick", w(8, -1), -2), ("tick", w(9), -3),
             ("tick", w(10), -1), ("whoosh", w(10, 1), 3), ("splash", w(10, -1), 0), ("pop", w(11, 1), -2), ("laugh", w(11, -1), -7)])


def o08(T):
    w, e = T.w, T.we
    k = e(7) + .15
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("lift", w(4), e(4, 1)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(7), e(7)), ("cut", k - .1, w(9)), ("lift", w(9), T.dur)],
            [("tick", .2, -4), ("snap", w(0, -1), -4), ("ding", w(1, -1), -6), ("waves", w(2), -4), ("gull", w(2, 1), -5), ("stamp", w(2, -1), -2), ("tick", w(3), -4), ("chew", w(4, 1), -4), ("twist", w(4, -1), -4), ("buzz", w(5), -1), ("ding", w(5, -1), -4), ("clock", w(6), -4), ("splash", w(6, -1), -3), ("boing", w(7), -5), ("stamp", w(7, -1), -1),
             ("bubble", k + .2, 0), ("tick", k + .9, -4), ("riser", k + .5, -8), ("jet", k + 1.3, 4), ("splash", k + 1.6, 1), ("drip", k + 2.0, 0), ("drip", w(8), 0), ("drip", w(8, -1), 0), ("ding", w(9), -4), ("whoosh", w(9, -1), 2), ("flood", w(9, -1) + .2, -7), ("harp", w(10), -7), ("trumpet", w(10, 1), -11)])


def o09(T):
    w, e = T.w, T.we
    k = e(3) + .15
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8), e(8)), ("muffle", w(9), e(10)), ("cut", w(11) - .1, T.dur)],
            [("bubble", .1, -2), ("harp", .3, -8), ("tick", w(1), -5), ("tick", w(2), -4), ("ding", w(3), -4), ("ding", w(3, 1), -4), ("ding", w(3, 2), -4), ("ding", w(3, 3), -4), ("sting", w(3, 4), -6), ("suck", k + .35, 1), ("tick", k + .9, -3), ("fizz", w(4), -4), ("spark", w(4, -1), -5), ("snap", w(5, -1), -1), ("twist", w(6), -3), ("thud", w(6, -1), -2),
             ("riser", w(7), -8), ("boing", w(7, -1), -5), ("quill", w(8), -4), ("pop", w(8, -1), -3), ("suck", w(9), -3), ("harp", w(10), -7), ("ding", w(10, -1), -5), ("groan", w(11), -4), ("squish", w(11, -1), 2), ("scream", w(11, -1) + .3, -9)])


def o10(T):
    w, e = T.w, T.we
    return ([("cut", 0, .3), ("lift", .4, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("lift", w(8), e(8)), ("cut", w(10) - .1, T.dur)],
            [("drums", 0, -1), ("whoosh", .7, 0), ("clap", w(0, -1), -8), ("corn", w(1), 0), ("tick", w(1, -1), -5), ("bubble", w(2), -4), ("whoosh", w(2, 1), 2), ("corn", w(3), 0), ("coins", w(3), -3), ("dig", w(4), 0), ("dig", w(4, 1), 0), ("twist", w(4, -1), -2), ("teeth", w(5), -2), ("scream", w(5), -9), ("pop", w(5, -1), 1),
             ("sting", w(6), -5), ("whoosh", w(6, -1), 4), ("twist", w(7), -5), ("ding", w(7, -1), -5), ("drums", w(8) - .3, -3), ("whoosh", w(8, -1) - .2, 3), ("pop", w(8, -1), 1), ("clap", w(9) - .1, 0), ("trumpet", w(9, -1), -8), ("tick", w(10), -3), ("suck", w(10) + .3, -1), ("whoosh", w(10, -1), 0), ("tick", w(11), -4), ("squish", w(11) + .6, -1)])


def o11(T):
    w, e = T.w, T.we
    k, g = e(5) + .2, w(8)
    d = w(6) - .3 - k
    return ([("lift", .3, e(1)), ("lift", w(2), e(2)), ("muffle", w(3), w(3, -1)), ("cut", w(3, -1) - .1, w(4)), ("muffle", w(4, 1), e(4)), ("lift", w(5), e(5)), ("lift", k, k + d * .5), ("cut", k + d * .5, w(6)), ("cut", w(7) - .1, T.dur)],
            [("waves", 0, -4)] + [("tick", .5 + .31 * i, -4) for i in range(5)] + [("boing", w(0, -1), -5), ("harp", w(1), -6), ("tick", w(1, -1), -4), ("lullaby", w(2) - .2, -4), ("ding", w(2, -1), -5), ("rumble", w(3), -4), ("thud", w(3, -1), 2), ("laugh", w(4, 1), -5), ("bubble", w(4, 2), 0), ("pour", w(4, -1) - .2, 0), ("ding", w(5), -4),
             ("twist", k + .1, -3), ("twist", k + d * .3, -3), ("boing", k + d * .48, -2), ("scream", k + d * .5, -10), ("thud", k + d * .6, 3), ("bubble", w(6), -4), ("lullaby", w(6), -9), ("tick", w(7), -5), ("groan", w(7, -1), -1), ("rumble", w(7, -1) + .2, -2), ("rumble", g - .3, 2), ("bong", g + .2, -2), ("thud", g + .6, 0), ("bong", g + 1.0, -3), ("whoosh", e(8), 2)])


def o12(T):
    """Almost no music: the sea has to be bigger than the joke. It comes in with the handshake."""
    w, e = T.w, T.we
    k = e(4)
    return ([("cut", 0, w(2)), ("muffle", w(2), e(2)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(8, -1), e(8)), ("muffle", w(9), T.dur)],
            [("whoosh", 0, 3), ("boom", .60, 3), ("fizz", .85, 0), ("aurora", w(0, 1), -3), ("rumble", w(1), -2), ("squish", w(1, 1), 1), ("aurora", w(1, -1), -4), ("heart", w(2), 0), ("ding", w(2, 3), -5), ("sting", w(2, -1), -5), ("aurora", w(3), -3), ("harp", w(3, -1), -6), ("heart", w(4), 1), ("aurora", k + .2, -1), ("heart", k + .9, 2), ("ding", w(5) - .35, -2),
             ("harp", w(5), -4), ("suck", w(6), 1), ("suck", w(6) + .6, 1), ("tick", w(7), -4), ("chew", w(7) + .5, -6), ("drip", w(8), 0), ("pop", w(8, -1), 2), ("corn", w(8, -1) + .4, 0), ("cuffs", w(9, -1), -8), ("aurora", w(9), -5), ("harp", w(10), -7)])


def o13(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1)), ("muffle", w(1), e(4)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("lift", w(7), e(8)), ("cut", w(9) - .1, w(10)), ("muffle", w(10), T.dur)],
            [("aurora", 0, -2), ("snore", .8, -5), ("lullaby", w(1) + .3, -5), ("snore", w(2) - .2, -1), ("pop", w(3) - .75, 1), ("clock", w(3), -3), ("ding", w(3, -1), -3), ("snore", w(4), -6), ("aurora", w(4, 1), -3), ("clock", w(5), -8), ("harp", w(5), -4), ("aurora", w(5, -1), -4), ("ding", w(6), -5), ("ding", w(6) + .31, -5), ("ding", w(6) + .62, -6),
             ("twist", w(6, -1), -6), ("whoosh", w(7), 1), ("snap", w(7, -1), -3), ("chew", w(7, -1) + .1, -6), ("trumpet", w(8), -8), ("ding", w(8, -1), -1), ("tick", w(9), -4), ("boing", w(9, -1), -5), ("snore", w(10), -4), ("lullaby", w(10, 1), -6), ("suck", w(10, -1), -4)])


def o14(T):
    """The quiet scene: water, one bell, and at the end four hundred small bells."""
    w, e = T.w, T.we
    k = e(8) + .2
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, k + .3), ("muffle", k + .4, w(9)), ("lift", w(9), w(9, 1)), ("cut", w(9, -1), w(10)), ("muffle", w(10), T.dur)],
            [("waves", 0, -6), ("bubble", .3, -1), ("bong", w(0, -1), -10), ("rumble", w(0, 1), -5), ("whoosh", w(1), -5), ("aurora", w(2), -5), ("bubble", w(3), -5), ("hum", w(4), -8), ("hum", w(4, 2), -9), ("tick", w(5), -5), ("quill", w(5) + .3, -5), ("quill", w(5, -1), -5), ("ding", w(6), -4), ("ding", w(6) + .26, -4), ("ding", w(6) + .52, -4), ("ding", w(6) + .78, -4),
             ("harp", w(6, -1), -8), ("coins", w(7), -9), ("twist", w(8), -7), ("suck", w(8, -1), -5), ("pop", k + .3, -4), ("harp", k + .4, -3), ("lullaby", k + .7, -1), ("aurora", k + .5, -2), ("harp", w(9), -7), ("wind", w(9, -1), -6), ("ding", w(10), -7), ("harp", w(11), -6), ("bong", w(11, -1), -10), ("aurora", w(12), -5), ("waves", w(12, -1), -5)])


def o15(T):
    """Everything comes back, the tune too. Then a dry wind, and a stone."""
    w, e = T.w, T.we
    k, v = e(1) + .2, e(8) + .2
    d = w(2) - .3 - k
    c = [("cuffs", k + d * .56 + .11 * i + .42, -2 - i * .5) for i in range(8)]
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, k + d * .56), ("muffle", k + d * .9, e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(5)), ("lift", w(6), e(8)), ("lift", v, w(9) - .4), ("cut", w(9) - .35, w(11)), ("lift", w(11), T.dur)],
            [("waves", 0, -4), ("harp", .1, -4), ("tick", w(1), -5), ("cuffs", w(1, -1), -3), ("squish", k + .2, 0), ("tick", k + d * .4, -4)] + c + [("dig", w(2) + .3, -1), ("dig", w(2, -1), -2), ("ding", w(3), -4), ("drip", w(3, -1), -2), ("bong", w(4), -6), ("groan", w(4, 1), -5), ("tick", w(4, -1), -4), ("twist", w(5), -4), ("boing", w(5, -1), -5),
             ("tick", w(6), -4), ("ding", w(6, 1), -2), ("ding", w(6, 2), -2), ("trumpet", w(6, -1), -7), ("harp", w(7), -5), ("suck", w(8), 0), ("suck", w(8) + .5, 0), ("suck", w(8) + 1.0, 0), ("pop", w(8, -1), -3), ("squish", v + .1, 0), ("whoosh", v + 1.3, 3), ("bubble", v + 1.4, 0), ("wind", w(9) - .3, 0), ("drag", w(9), 1), ("drip", w(9, 1), -4),
             ("tick", w(10), -4), ("thud", w(10, 1), -4), ("drag", w(10, -1), 1), ("wind", w(11), -3), ("drag", w(11, 1), 0), ("sting", w(11, -1), -6)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "o" and k[1:].isdigit()}
