"""Story sounds of film 7, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

Wood speaks in this film: a drill that creaks, a tree that falls, an axe, a violin with one note too many. Also new: glass, a gull, waves,
a drip, a mouth full of map, and the wet step of something without feet. The rest comes from films 5 and 6."""
import numpy as np
import sfx as FX
import f6_sound                                                    # registers the sounds of films 5 and 6 as well

SR = FX.SR
R = np.random.default_rng(1964)
_env = f6_sound._env


def drill():
    """A hand drill in old wood: it turns, it squeaks, it stops to think."""
    n = int(1.7 * SR)
    t = np.arange(n) / SR
    turn = .5 + .5 * np.sin(2 * np.pi * 2.4 * t)
    sq = np.sin(2 * np.pi * np.cumsum(620 + 240 * turn + 25 * np.sin(2 * np.pi * 31 * t)) / SR) * turn ** 3
    return FX._norm(.55 * sq + 1.1 * FX._bp(R.standard_normal(n), 250, 1900) * (.3 + turn) + .3 * FX._bp(R.standard_normal(n), 2500, 6000) * turn) * _env(n, .05, .15)


def _bow(f, d, vib=5.6, amp=1.):
    """One bowed note."""
    n = int(d * SR)
    t = np.arange(n) / SR
    fr = f * (1 + .007 * np.sin(2 * np.pi * vib * t) * np.clip(t / .25, 0, 1))
    p = 2 * np.pi * np.cumsum(fr) / SR
    x = sum(np.sin(k * p + k * k) / k ** 1.05 * (1.6 if k in (2, 3, 5) else 1) for k in range(1, 15))
    return amp * (x + .35 * FX._bp(R.standard_normal(n), 1500, 6000)) * _env(n, .07, .12)


def fiddle():
    """The accused clears its throat: four notes, in a minor key."""
    return FX._norm(np.concatenate([_bow(440, .34), _bow(523.25, .30), _bow(493.88, .30), _bow(659.25, 1.1)]))


def shriek():
    """The one note that Burghi knows."""
    n = int(1.6 * SR)
    t = np.arange(n) / SR
    f = 900 + 1500 * (t / 1.6) ** 1.5 + 60 * np.sin(2 * np.pi * 9 * t)
    p = 2 * np.pi * np.cumsum(f) / SR
    return FX._norm(FX._bp(np.tanh(1.8 * sum(np.sin(k * p) / k ** .7 for k in range(1, 8))), 600, 7500) + .25 * FX._bp(R.standard_normal(n), 2000, 7000)) * _env(n, .05, .05)


def smash():
    """Every glass in the house."""
    n = int(1.9 * SR)
    t = np.arange(n) / SR
    x = 1.3 * FX._bp(R.standard_normal(n), 2500, 11000) * np.exp(-t * 14)
    for _ in range(70):
        k = int(min(1.6, R.exponential(.35)) * SR)
        m = min(n - k, int(.22 * SR))
        s = np.arange(m) / SR
        x[k:k + m] += R.uniform(.1, .5) * np.sin(2 * np.pi * R.uniform(2200, 8200) * s) * np.exp(-s * R.uniform(18, 60))
    return FX._norm(x)


def chop():
    """Metal, then wood, then a few chips."""
    n = int(.7 * SR)
    t = np.arange(n) / SR
    x = np.sin(2 * np.pi * (150 * t - 90 * t * t)) * np.exp(-t * 20) * 1.4 + FX._bp(R.standard_normal(n), 500, 4200) * np.exp(-t * 38) * 1.5 + .25 * np.sin(2 * np.pi * 2350 * t) * np.exp(-t * 16)
    for k0 in (.20, .27, .36, .45):
        k, m = int((k0 + R.uniform(-.02, .02)) * SR), int(.05 * SR)
        s = np.arange(m) / SR
        x[k:k + m] += .22 * np.sin(2 * np.pi * R.uniform(700, 1500) * s) * np.exp(-s * 90)
    return FX._norm(x)


def timber():
    """A creak, a long wind through needles, and the ground."""
    n = int(2.4 * SR)
    t = np.arange(n) / SR
    cr = np.sin(2 * np.pi * np.cumsum(120 + 90 * t + 30 * np.sin(2 * np.pi * 13 * t)) / SR) * np.clip(np.sin(2 * np.pi * (11 * t + 5 * t * t)), 0, 1) ** 3 * np.clip(1 - t / 1.0, 0, 1)
    wd = FX._bp(R.standard_normal(n), 500, 5000) * np.clip(t / .95, 0, 1) ** 2 * (t < .98)
    s = np.maximum(0, t - .95)
    hit = (t > .95) * (2.4 * np.sin(2 * np.pi * (62 * s - 14 * s * s)) * np.exp(-s * 5) + 1.2 * FX._bp(R.standard_normal(n), 300, 5000) * np.exp(-s * 6))
    return FX._norm(1.2 * cr + 1.1 * wd + hit) * _env(n, .01, .3)


def gull():
    out = []
    for d, f0, f1 in ((.30, 1150, 1500), (.24, 1500, 1050), (.22, 1450, 1000), (.20, 1400, 950)):
        n = int(d * SR)
        t = np.arange(n) / SR
        p = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * (t / d) + 25 * np.sin(2 * np.pi * 38 * t)) / SR
        out += [(np.sin(p) + .5 * np.sin(2 * p) + .25 * np.sin(3 * p)) * np.sin(np.pi * t / d) ** .7, np.zeros(int(.06 * SR))]
    return FX._norm(np.concatenate(out))


def waves():
    """The sea, breathing out."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    e = np.sin(np.pi * np.clip(t / 3.2, 0, 1)) ** 1.6
    return FX._norm((FX._bp(R.standard_normal(n), 200, 1400) + .5 * FX._bp(R.standard_normal(n), 1400, 6000) * e) * e)


def drip():
    """Plip."""
    n = int(.42 * SR)
    t = np.arange(n) / SR
    f = 620 + 900 * np.clip(t / .05, 0, 1) ** 2
    return FX._norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) + .3 * np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 50))


def squish():
    """A step, taken by something with no bones."""
    n = int(.34 * SR)
    t = np.arange(n) / SR
    x = FX._bp(R.standard_normal(n), 250, 1500) * np.sin(np.pi * t / .34) ** 2 + .7 * np.sin(2 * np.pi * np.cumsum(260 + 340 * t / .34) / SR) * np.exp(-((t - .22) / .05) ** 2)
    return FX._norm(x)


def chew():
    """A whole map, on the way down."""
    x = np.zeros(int(1.5 * SR))
    for k0 in (.0, .24, .47, .72, .95, 1.2):
        k, n = int(k0 * SR), int(.17 * SR)
        g = (R.random(n) < 420 / SR) * R.uniform(.3, 1, n)
        x[k:k + n] += (np.convolve(g, np.exp(-np.arange(160) / 28), "same") * R.standard_normal(n) + .25 * FX._bp(R.standard_normal(n), 600, 3500)) * np.sin(np.pi * np.arange(n) / n)
    return FX._norm(x)


def teeth():
    """Four witnesses, cold."""
    x = np.zeros(int(1.3 * SR))
    k = 0.
    while k < 1.22:
        a, n = int(k * SR), int(.03 * SR)
        s = np.arange(n) / SR
        x[a:a + n] += R.uniform(.5, 1) * np.sin(2 * np.pi * R.uniform(1300, 2100) * s) * np.exp(-s * 190)
        k += R.uniform(.045, .075)
    return FX._norm(x)


def flood():
    """A river with stones in its mouth."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    x = FX._lp(R.standard_normal(n), 420) * 2.4 + FX._bp(R.standard_normal(n), 420, 3500) * .8
    for _ in range(22):
        k, m = int(R.uniform(.2, 2.3) * SR), int(.12 * SR)
        s = np.arange(m) / SR
        x[k:k + m] += 2.0 * R.uniform(.3, 1) * np.sin(2 * np.pi * R.uniform(120, 380) * s) * np.exp(-s * 45)
    return FX._norm(x) * _env(n, .25, .7)


FX.FX.update(drill=drill, fiddle=fiddle, shriek=shriek, smash=smash, chop=chop, timber=timber, gull=gull, waves=waves, drip=drip, squish=squish, chew=chew, teeth=teeth, flood=flood)


def n01(T):
    w, e = T.w, T.we
    k = e(5)
    return ([("cut", 0, w(1) - .1), ("muffle", w(1), e(1)), ("lift", w(3), e(3)), ("cut", w(4) - .1, w(6)), ("lift", w(7), e(7)), ("cut", w(9) - .1, w(10)), ("cut", w(11) - .1, w(11, 2))],
            [("sting", .05, -3), ("wind", .3, -7), ("tick", w(1), -4), ("ding", w(2, 1), -5), ("rumble", w(3, -2), -4), ("clang", w(3, -1), -8), ("whoosh", w(4), 0), ("tick", w(5), -4), ("groan", k + .2, -1), ("tick", k + .75, -2), ("riser", k + .5, -8), ("boing", k + 1.25, 2), ("whoosh", k + 1.3, 3), ("thud", k + 1.9, 1),
             ("ding", w(6, -1), -8), ("wind", w(7), -4), ("harp", w(7, -1), -6), ("splash", w(8, 2), -9), ("sting", w(9), -2), ("drill", w(10), -8), ("quill", w(10, -2), -7), ("groan", w(11, -2), -5)])


def n02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("cut", w(4, -3) - .1, w(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("cut", w(10) - .1, w(10, 1)), ("lift", w(10, 1), e(10))],
            [("birdsong", .1, -4), ("whoosh", w(0, 1), 0), ("tick", w(1), -5), ("wind", w(2), -6), ("quill", w(2, -1), -5), ("ding", w(3), -6), ("drill", w(4, 1) - .1, 1), ("groan", w(4, -2), -1), ("snap", w(4, -1), -4), ("boing", w(5), -4), ("quill", w(6), -6), ("stamp", w(6, -1), 2), ("sting", w(7), -6), ("clock", w(8), -3),
             ("clock", w(8, -2), -3), ("snore", w(9), -7), ("tick", w(10), -2), ("tick", w(10, 1), -2), ("tick", w(10, 2), -2), ("boom", w(10, -1), 1), ("boing", w(11), -7)])


def n03(T):
    """They go in: the music goes under the wood with them."""
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(1), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("muffle", w(5), e(6)), ("lift", w(7), e(7)), ("muffle", w(9), e(10)), ("cut", w(11) - .1, w(12)), ("lift", w(12), T.dur)],
            [("groan", .1, 0), ("harp", w(0, -1), -7), ("whoosh", w(1), 5), ("scream", w(1, -1), -10), ("thud", w(2) - .15, 0), ("harp", w(2, -1), -6), ("tick", w(3), -4), ("pop", w(4), -2), ("pop", w(4, 2), -3), ("pop", w(4, 3), -4), ("groan", w(4, -2), -6), ("wind", w(5), -2), ("snore", w(6), -1), ("ding", w(7), -5),
             ("thunder", w(8), -5), ("pour", w(8, 2), -3), ("wind", w(8, -2), -5), ("tick", w(9), -5), ("groan", w(10), -5), ("quill", w(11), -2), ("harp", w(12), -5)])


def n04(T):
    w, e = T.w, T.we
    k = e(8)
    return ([("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("cut", w(4) - .1, w(5)), ("lift", w(6), e(6)), ("cut", w(8) - .1, w(9, 1)), ("cut", w(9, -1) - .15, w(10)), ("lift", w(10), T.dur)],
            [("birdsong", .1, -6), ("sting", w(0, 1), -6), ("whoosh", w(1), 1), ("ding", w(1, -1), -4), ("drill", w(2) - .1, 0), ("pop", w(2, 2), 0), ("harp", w(2, -2), -7), ("boing", w(3), -4), ("tick", w(4), -5), ("laugh", w(5), -6), ("pop", w(6), 0), ("birdsong", w(6, -2), -4), ("boing", w(7), -6), ("clang", w(8, -1), -2),
             ("drill", k + .3, 3), ("drill", k + 1.55, 5), ("spark", k + 1.6, -2), ("clang", k + 2.7, -1), ("pop", k + 2.95, 1), ("tick", w(9), -4), ("groan", w(9, 1), -6), ("pop", w(9, -1), 1), ("pop", w(9, -1) + .12, 0), ("pop", w(9, -1) + .3, -1), ("fizz", w(10), -7)])


def n05(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0, 1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4, -1), e(4)), ("lift", w(5), e(6)), ("cut", w(7) - .1, w(8)), ("lift", w(9), e(9)), ("cut", w(10) - .1, w(10, 1))],
            [("groan", .1, -1), ("tick", .8, -4), ("tick", w(1), -5), ("thunder", w(2, -2), -5), ("pour", w(2, -1) - .3, -3), ("quill", w(3), -4), ("groan", w(4), -5), ("snap", w(4, -1) - .05, -2), ("ding", w(4, -1) + .05, -2), ("thud", w(5), -1), ("thud", w(5, 1), 0), ("thud", w(5, -1), 1), ("rails", w(6), -4), ("rails", w(6, -2), -4),
             ("tick", w(7), -3), ("clock", w(8), -4), ("ding", w(8, -1), -4), ("groan", w(9, 1), -2), ("ding", w(9, 2), -6), ("groan", w(9, -2), -3), ("thud", w(10), 1), ("fiddle", w(10, -1), -7)])


def n06(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("muffle", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("cut", w(4) - .1, w(4) + .1), ("lift", w(4) + .15, e(4) + .3), ("muffle", w(5), e(5)), ("cut", w(6, -2) - .1, w(7)), ("cut", w(7) - .1, w(9)), ("muffle", w(9), e(10)), ("lift", w(11), T.dur)],
            [("fiddle", .05, -2), ("boing", w(0) + .5, -6), ("ding", w(1, 2), -5), ("harp", w(1, -2), -6), ("tick", w(2), -5), ("sting", w(3, -1) - .1, -3), ("boom", w(4), 0), ("whoosh", w(4) + .1, 1), ("ding", w(5, 1), -4), ("groan", w(5, -1), -6), ("tick", w(6), -4), ("tick", w(6, 1), -4), ("tick", w(6, -1), -2),
             ("clock", w(7), -4), ("clock", w(7, -1), -5), ("trumpet", w(8), -9), ("ding", w(9), -7), ("whoosh", w(10), 0), ("harp", w(11), -5), ("ding", w(11, 1), -3)])


def n07(T):
    w, e = T.w, T.we
    k = e(10)
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(7)), ("muffle", w(8), e(8)), ("cut", w(10) - .1, T.dur)],
            [("harp", .1, -5), ("tick", w(0, 2), -4), ("tick", w(1), -5), ("wind", w(2), -3), ("birdsong", w(2, -1), -6), ("tick", w(3), -4), ("thud", w(4, 1), 0), ("thud", w(4, 2), 0), ("thud", w(4, -1), 1), ("sting", w(5), -7), ("fiddle", w(6), -5), ("ding", w(7, -1), -1), ("laugh", w(7, -1) + .2, -7), ("tick", w(8), -5), ("ding", w(9), -5),
             ("harp", w(10), -7), ("shriek", k + .3, -3), ("smash", k + 1.5, 4), ("ding", k + 2.3, -7), ("tick", w(11), -5)])


def n08(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(1), e(1)), ("muffle", w(2), e(3)), ("cut", w(4, -2) - .1, w(5)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), e(10)), ("lift", w(11, -1), T.dur)],
            [("aurora", .3, -3), ("sting", .4, -6), ("wind", w(1), -7), ("ding", w(1, 1), -4), ("ding", w(1, 2), -4), ("ding", w(1, 3), -4), ("tick", w(2), -3), ("tick", w(2) + .5, -3), ("chop", w(2, -2), -3), ("groan", w(2, -1), -4), ("aurora", w(3), -5), ("thud", w(4, -2) - .05, 2), ("boing", w(4, -2) + .1, -1), ("tick", w(5), -4),
             ("pop", w(6), -1), ("pop", w(6) + .25, -1), ("pop", w(6) + .5, -1), ("pop", w(6) + .75, -1), ("pop", w(6) + 1., 0), ("riser", w(6), -7), ("bubble", w(7), -3), ("ding", w(8), -3), ("ding", w(8, 1), -3), ("ding", w(8, -1), -3), ("boing", w(9), -5), ("aurora", w(10), 1), ("harp", w(10, 1), -5), ("coins", w(11, -2), -8), ("laugh", w(11, -1), -8)])


def n09(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(2, 1)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(8)), ("muffle", w(8), e(8)), ("cut", w(9) - .1, T.dur - .2)],
            [("bubble", .1, 0), ("sizzle", w(1), -3), ("rumble", w(1, 1), 0), ("whoosh", w(2), 4), ("thud", w(2, 2), 1), ("spark", w(2, 2) + .1, -3), ("pop", w(2, -2), 1), ("coins", w(3), -7), ("harp", w(4), -4), ("pop", w(4, 1), -2), ("pop", w(4, 2), -2), ("pop", w(4, -1), -2), ("dig", w(5), -4), ("boing", w(5, -1), -5), ("whoosh", w(6), 3),
             ("splash", w(6, -1), -5), ("rumble", w(7), -5), ("aurora", w(7, -1), -4), ("wind", w(8), -3), ("birdsong", w(8, 2), -7), ("clock", w(8, -2), -5), ("tick", w(9), -4), ("groan", w(9, -1), -4)])


def n10(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("cut", w(8) - .1, w(9)), ("lift", w(9), e(9)), ("cut", w(10) - .1, T.dur)],
            [("baa", .15, -3), ("baa", w(0, -1), -6), ("aurora", .5, -7), ("tick", w(1), -3), ("whoosh", w(1, 1), 2), ("quill", w(1, -1), -4), ("boing", w(2), -2), ("quill", w(3), -4), ("groan", w(3, 2), -5), ("ding", w(3, -1), -2), ("quill", w(4), -3), ("whoosh", w(5) - .1, 2), ("aurora", w(5, 1), 3), ("pop", w(5), -3), ("boom", w(6), 0),
             ("groan", w(7), -5), ("tick", w(7, -1), -5), ("quill", w(8), -4), ("fizz", w(9), 0), ("harp", w(9, 1), -5), ("snore", w(10), -3), ("snore", w(10, -1), -5)])


def n11(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("lift", w(2), e(2)), ("lift", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("cut", w(5, -1) - .1, w(6)), ("lift", w(6), w(6, -1) - .1), ("cut", w(6, -1) - .1, w(7) + .3), ("muffle", w(8), e(8)), ("cut", w(9) - .1, w(9, 1))],
            [("waves", .05, -1), ("groan", 1.2, -5), ("gull", w(0, -1), -8), ("ding", w(1), -6), ("waves", w(2) - .2, -1), ("trumpet", w(2, 1), -9), ("whoosh", w(3), 1), ("trumpet", w(3, -1), -7), ("clang", w(4), -4), ("clang", w(4, -1), -4), ("pop", w(5), 0), ("clang", w(5) + .3, -4), ("clang", w(5) + .6, -4), ("clang", w(5) + .95, -5), ("thud", w(5, -1), 0),
             ("gull", w(6), -6), ("waves", w(6), -4), ("birdsong", w(6, 2), -8), ("groan", w(7), -1), ("dig", w(7, 1), -5), ("sizzle", w(8), -2), ("harp", w(8, 1), -6), ("sting", w(8, -2), -6), ("gull", w(9), -7), ("tick", w(9, -1), -2)])


def n12(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(0, 1)), ("muffle", w(0, 1), e(1)), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(4)), ("cut", w(5) - .1, w(5, 1)), ("lift", w(8), e(8)), ("muffle", w(9), e(10)), ("lift", w(11), e(11)), ("cut", w(12) - .1, w(13)), ("lift", w(13), T.dur)],
            [("clang", .05, -1), ("groan", .5, -1), ("wind", .9, -2), ("snore", w(0, -2), -6), ("teeth", w(1), -2), ("pop", w(2) - .1, 1), ("pop", w(2) + .05, 1), ("pop", w(2) + .2, 1), ("pop", w(2) + .35, 1), ("teeth", w(3, 1), 0), ("teeth", w(3, -1), -1), ("sizzle", w(3), -6), ("tick", w(4), -4), ("chop", w(5) + .35, 5), ("ding", w(5, -1), -4),
             ("tick", w(6), -5), ("boing", w(7), -6), ("clang", w(7, -1), -4), ("chop", w(8), 0), ("chop", w(8) + .8, 0), ("clock", w(8, -1), -2), ("whoosh", w(9), 1), ("wind", w(9, -1), -4), ("aurora", w(10), -3), ("boing", w(10) + .3, -5), ("wind", w(11), -2), ("ding", w(11, 2), -4), ("ding", w(11, 3), -4), ("ding", w(11, 4), -3),
             ("stamp", w(12, 1) + .1, 5), ("boom", w(12, 1) + .12, -1), ("aurora", w(12, -1), -4), ("harp", w(13), -6), ("ding", w(13, -1), -4)])


def n13(T):
    w, e = T.w, T.we
    k = e(1)
    d = max(2.5, w(2) - k)
    steps = [("pop", k + .25 + (d - .7) * (i / 13) ** .85, -1 + .15 * i) for i in range(14)]
    return ([("cut", 0, w(1) - .1), ("lift", w(1), w(2) - .1), ("cut", w(2) - .1, w(3)), ("muffle", w(3), e(3)), ("cut", w(4) - .1, w(5)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(9), T.dur)],
            [("pop", w(0) + .1, 2), ("pop", w(0, 1) + .1, 2), ("pop", w(0, 2) + .1, 3), ("boing", w(1), -3), ("boing", w(1, -1), -3), ("riser", k + .2, -3), ("wind", k + .3, -3)] + steps
            + [("whoosh", w(2) - .35, 3), ("boom", w(2, 1), -2), ("thud", w(2, -1) + .2, 4), ("chop", w(3), -1), ("timber", max(w(3) + .2, w(3, -1) - .55), 2), ("tick", w(4), -2), ("tick", w(4) + .3, -2), ("tick", w(4) + .6, -2), ("fizz", w(4, -2), 0), ("ding", w(4, -1), -4), ("thud", w(5), 3), ("thud", w(5, 1), 3), ("boom", w(5, -1), 2),
               ("coins", w(5, -1) + .3, -5), ("boing", w(6), -5), ("chop", w(7, 1) + .05, 4), ("ding", w(7, -1), -3), ("wind", w(8), -2), ("quill", w(8, 1), -4), ("ding", w(9), -4), ("laugh", w(9, -1), -7), ("rails", w(10), -4), ("ding", w(10, -1), 0)])


def n14(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("cut", w(5) - .1, w(6)), ("lift", w(8), e(8)), ("lift", w(9), e(9)), ("muffle", w(10), e(10)), ("cut", w(11, 2) - .1, w(13) - .1), ("lift", w(13), T.dur)],
            [("groan", .25, 2), ("rumble", .5, -2), ("thud", 1.6, 0), ("dig", w(1), 0), ("flood", w(2) - .15, 5), ("splash", w(2, 1), -3), ("tick", w(3) - .1, 1), ("tick", w(3) + .25, 1), ("tick", w(3) + .6, 1), ("rumble", e(3), -5), ("aurora", w(4, 1), 2), ("boom", w(4, 1), 0), ("trumpet", w(4, -1), -9), ("teeth", w(5), -4), ("sting", w(5, -1), -7),
             ("thud", w(6), 1), ("clang", w(6) + .5, -5), ("tick", w(7), -5), ("boing", w(7, -1), -7)] + [("pop", w(8) + .15 + i * max(.12, (e(8) - w(8) - .4) * .75 / 8), -2) for i in range(9)]
            + [("waves", w(9), -5), ("bubble", w(9, -1), -4), ("clock", w(10), -5), ("sting", w(10, -1), -6), ("fizz", w(11), -1), ("breaker", w(11, 2) + .1, 2), ("breaker", w(11, 2) + .45, 3), ("breaker", w(11, 2) + .8, 4), ("fizz", w(11, -1), -6), ("wind", w(12), -4), ("groan", w(12, -1), -4), ("aurora", w(13), -2), ("quill", w(13, 1), 0), ("harp", w(13, -1), -5)])


def n15(T):
    """The file is closed. Then something drips."""
    w, e = T.w, T.we
    g = e(8)
    d = max(2.2, w(9) - g)
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(2, 1)), ("muffle", w(2, 1), e(2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(8)), ("muffle", w(8), e(8)), ("cut", g + .1, w(12)), ("lift", w(12), T.dur)],
            [("groan", .3, -7), ("quill", w(0, -2), -5), ("birdsong", w(1), -5), ("ding", w(1, -1), -5), ("quill", w(2), -2), ("harp", w(2, -1), -5), ("wind", w(3), -6), ("tick", w(3, -1), -5), ("wind", w(4), -7), ("pop", w(4, -1) - .2, -4), ("tick", w(4, -1) + .2, -6), ("whoosh", w(5), 1), ("riser", w(5, 1), -5), ("whoosh", w(6) - .1, 5), ("thud", w(6), 1),
             ("chew", w(7), 0), ("harp", w(8), -7), ("ding", w(8, -3), -5), ("ding", w(8, -1), -6)] + [("drip", g + .20 + i * (d - .5) / 7, 2) for i in range(7)] + [("squish", g + d * .35, 1), ("squish", g + d * .55, 1), ("squish", g + d * .75, 0),
             ("drip", w(9), -1), ("drip", w(9, -1), -1), ("bubble", w(10), -4), ("tick", w(11), -4), ("squish", w(11) + .5, 1), ("pop", w(11) + .95, 2), ("squish", w(11) + 1.2, -1), ("boing", w(12) + 1.0, -6), ("squish", w(12) + 1.5, 0), ("splash", w(12) + 2.1, -5)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "n" and k[1:].isdigit()}
