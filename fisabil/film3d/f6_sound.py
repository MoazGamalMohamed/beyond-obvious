"""Story sounds of film 6, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A telegraph that writes by itself keeps tapping under the whole film. New here: electric sparks, a singing wire, a pigeon, an elephant,
the ropes of the Sun, its sneeze, and the bell that the whole Earth is. The storm, the aurora and the telegraph come from film 5."""
import numpy as np
import sfx as FX
import f5_sound                                                    # registers thunder, wind, clock, quill, harp, morse, birdsong, aurora, gun

SR = FX.SR
R = np.random.default_rng(1859)
_env = f5_sound._env


def spark():
    """A fat spark: a snap, then a frying argument."""
    n = int(.8 * SR)
    t = np.arange(n) / SR
    g = (R.random(n) < 90 / SR) * R.uniform(.3, 1, n)
    x = np.convolve(g, np.exp(-np.arange(400) / 45), "same") * R.standard_normal(n)
    b = np.tanh(3 * np.sin(2 * np.pi * 120 * t)) * FX._bp(R.standard_normal(n), 1500, 8000)
    return FX._norm(FX._norm(x) + .5 * FX._norm(b) + .8 * FX._bp(R.standard_normal(n), 900, 9000) / 2 * np.exp(-t * 40)) * _env(n, .001, .25)


def hum():
    """A copper wire with something on its mind; the pitch climbs a little."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    f = 220 * (1 + .05 * t + .006 * np.sin(2 * np.pi * 5 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * p + k) / k ** 1.3 * (.7 + .3 * np.sin(2 * np.pi * (.7 + .3 * k) * t)) for k in (1, 2, 3, 5, 8))
    return FX._norm(x * np.sin(np.pi * t / 2.6) ** .8)


def coo():
    """A lost pigeon, asking for the way."""
    out = []
    for d, f0, f1 in ((.18, 430, 520), (.34, 540, 430), (.22, 430, 470)):
        n = int(d * SR)
        t = np.arange(n) / SR
        p = 2 * np.pi * np.cumsum(f0 + (f1 - f0) * t / d) / SR
        out += [(np.sin(p) + .25 * np.sin(2 * p)) * (1 + .5 * np.sin(2 * np.pi * 26 * t)) * np.sin(np.pi * t / d), np.zeros(int(.05 * SR))]
    return FX._norm(np.concatenate(out))


def trumpet():
    """The elephant is on his way."""
    n = int(1.2 * SR)
    t = np.arange(n) / SR
    u = t / 1.2
    f = (330 + 420 * np.minimum(1, u * 4) - 160 * np.clip((u - .6) / .4, 0, 1)) * (1 + .03 * np.sin(2 * np.pi * 17 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(2.2 * sum(np.sin(k * p) / k ** .6 for k in range(1, 9)))
    return FX._norm(FX._bp(x, 350, 4200) * _env(n, .05, .3))


def twist():
    """A rope that is turned once too often."""
    n = int(1.1 * SR)
    t = np.arange(n) / SR
    g = np.clip(np.sin(2 * np.pi * (9 * t + 7 * t * t)), 0, 1) ** 4
    x = np.sin(2 * np.pi * np.cumsum(170 + 260 * t) / SR) + .6 * FX._bp(R.standard_normal(n), 300, 1800)
    return FX._norm(x * (.2 + g) * _env(n, .05, .1))


def snap():
    n = int(.9 * SR)
    t = np.arange(n) / SR
    w = np.sin(2 * np.pi * np.cumsum(90 + 700 * np.exp(-t * 9)) / SR) * np.exp(-t * 6)
    return FX._norm(w + 1.3 * FX._bp(R.standard_normal(n), 600, 9000) * np.exp(-t * 45))


def sneeze():
    """Ah... ah... and then a star."""
    n = int(2.3 * SR)
    t = np.arange(n) / SR
    noise = R.standard_normal(n)
    x = np.zeros(n)
    for a, b, g in ((0, .35, .25), (.5, .95, .4)):
        q = (t > a) & (t < b)
        x += g * q * np.sin(np.pi * np.clip((t - a) / (b - a), 0, 1)) * (FX._bp(noise, 700, 2600) + .5 * np.sin(2 * np.pi * (240 + 160 * (t - a)) * t))
    s = t - 1.12
    on = s > 0
    e = np.where(on, np.minimum(1, s / .015) * np.exp(-np.maximum(s, 0) * 3.2), 0)
    return FX._norm(x + 1.6 * FX._bp(noise, 300, 7000) * e + 2.2 * np.sin(2 * np.pi * (75 * s - 16 * s * s)) * e)


def bong():
    """The whole Earth is one bell."""
    n = int(4.2 * SR)
    t = np.arange(n) / SR
    x = sum(a * np.sin(2 * np.pi * 82 * r * t + i) * np.exp(-t * d) for i, (r, a, d) in enumerate(((.5, .8, .5), (1, 1, .7), (1.19, .7, .9), (1.5, .5, 1.1), (2, .7, 1.3), (2.51, .35, 1.8), (3.01, .3, 2.4), (4.1, .2, 3.4))))
    return FX._norm(x * (1 + .15 * np.sin(2 * np.pi * 2.3 * t)) + 1.2 * FX._lp(R.standard_normal(n), 900) * np.exp(-t * 28)) * np.clip((4.2 - t) / .6, 0, 1)


def breaker():
    """A whole district goes out with one click."""
    n = int(.7 * SR)
    t = np.arange(n) / SR
    k = np.sin(2 * np.pi * (70 * t - 25 * t * t)) * np.exp(-t * 11)
    d = np.sin(2 * np.pi * np.cumsum(260 * np.exp(-t * 4)) / SR) * np.exp(-t * 5) * .4
    return FX._norm(k + d + .9 * FX._bp(R.standard_normal(n), 1200, 7000) * np.exp(-t * 70))


def rails():
    """Four wheels and two very different drivers."""
    x = np.zeros(int(1.7 * SR))
    for k0 in (0, .13, .46, .59, .92, 1.05, 1.38, 1.51):
        k, n = int(k0 * SR), int(.12 * SR)
        t = np.arange(n) / SR
        x[k:k + n] += (np.sin(2 * np.pi * 310 * t) + .6 * np.sin(2 * np.pi * 1240 * t)) * np.exp(-t * 45) + .6 * R.standard_normal(n) * np.exp(-t * 90)
    return FX._norm(x)


def sizzle():
    """Eggs, at one in the morning."""
    n = int(1.8 * SR)
    g = (R.random(n) < 60 / SR) * R.uniform(.2, 1, n)
    return FX._norm((.25 * FX._bp(R.standard_normal(n), 3000, 9000) + np.convolve(g, np.exp(-np.arange(500) / 60), "same") * R.standard_normal(n)) * _env(n, .1, .5))


FX.FX.update(spark=spark, hum=hum, coo=coo, trumpet=trumpet, twist=twist, snap=snap, sneeze=sneeze, bong=bong, breaker=breaker, rails=rails, sizzle=sizzle)


def l01(T):
    w, e = T.w, T.we
    return ([("cut", 0, w(1) - .1), ("lift", w(1), e(1)), ("muffle", w(2), e(2)), ("cut", w(4) - .1, w(5) - .1), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(8)), ("lift", w(8), e(8)), ("cut", w(10) - .1, w(10, 1))],
            [("morse", .05, 3), ("spark", w(1, 1), -3), ("wind", w(2), -6), ("thud", w(3), -3), ("pop", w(4), -1), ("morse", w(4, 1), -5), ("whoosh", w(5), 2), ("aurora", w(5, 1), -4), ("tick", w(6), -3), ("spark", e(6) + .2, 3), ("spark", e(6) + .75, 2), ("whoosh", e(6) + 1.0, 3), ("fizz", w(7), 0), ("fizz", w(8), -4), ("boing", w(9), -5),
             ("sting", w(10), -5), ("hum", w(10, 1), -6), ("morse", w(10, -1) - .2, -7)])


def l02(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(1, 2)), ("lift", w(3), e(3)), ("muffle", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(7, 6) - .1, w(8)), ("muffle", w(9), e(9)), ("cut", w(11) - .1, w(11, 2)), ("lift", w(11, 2), T.dur)],
            [("aurora", .05, -5), ("ding", w(0), -5), ("clock", w(1), -2), ("sizzle", w(2) - .2, -4), ("sizzle", w(3), -5), ("clang", w(3, -1), -8), ("birdsong", w(4), -6), ("birdsong", w(5), -3), ("birdsong", w(5, 1), -5), ("thud", w(6), 0), ("thud", w(6) + .5, 0), ("thud", w(6) + 1.0, 0), ("stamp", w(7, 2), -3), ("clock", w(7, 4), -3),
             ("whoosh", w(7, -2), 3), ("boing", w(8), -5), ("quill", w(9, 2), -7), ("tick", w(10), -4), ("ding", w(11), -6), ("laugh", w(11, 2), -8)])


def l03(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("muffle", w(2), e(3)), ("lift", w(4), e(4)), ("cut", w(6) - .1, w(7)), ("muffle", w(7), e(7)), ("cut", w(8) - .1, T.dur)],
            [("whoosh", .1, 3), ("groan", .3, -6), ("tick", w(1), -4), ("thud", w(2), 1), ("wind", w(2, 1), -5), ("boing", w(3), -6), ("thud", w(4), 1), ("dig", w(4, 1), -5), ("whoosh", w(5), 1), ("thud", w(6), 1), ("coo", w(6, 2), -2), ("coo", w(6, -1) + .2, -4), ("coo", w(7), -5), ("ding", w(7, -1), -8), ("sting", w(8), -5), ("riser", w(9), -7),
             ("tick", e(9) + .2, -1), ("tick", e(9) + .55, -1), ("tick", e(9) + .9, -1), ("tick", e(9) + 1.25, -1), ("aurora", e(9) + 1.0, 4)])


def l04(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(3) - .1), ("cut", w(4) - .1, w(5)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7) - .1), ("lift", w(8), e(8)), ("cut", w(10) - .1, w(10, 2))],
            [("spark", .1, -4), ("ding", .5, -8), ("spark", w(0, 3), -6), ("tick", w(1), -3), ("riser", e(1) + .1, -4), ("spark", e(1) + 1.2, 5), ("boing", e(1) + 1.4, -2), ("pop", e(1) + 1.6, -1), ("pop", e(1) + 1.75, -1), ("pop", e(1) + 1.9, -2), ("fizz", w(2), -5), ("morse", w(3), -9), ("spark", w(3, -1), 0), ("tick", w(4), -3), ("snap", w(5), -1),
             ("spark", w(5, 1), 2), ("sting", w(6), -6), ("ding", w(7, 1), -5), ("spark", w(8), -5), ("ding", w(8, 1), -2), ("whoosh", w(9, 2), 4), ("spark", w(9, 2), -1), ("sizzle", w(10), -2), ("morse", w(10, 2), -5)])


def l05(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(3, 2) - .1, w(5)), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7) - .1), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(8, 1)), ("lift", w(9), e(9)), ("cut", w(11) - .1, T.dur)],
            [("morse", .1, -4), ("tick", w(1), -4), ("pop", w(1, 2), 0), ("whoosh", w(2), 3), ("pop", w(3), 0), ("thud", w(3) + .4, -2), ("wind", w(3, 2), -7), ("groan", w(4, 1), -5), ("morse", w(5) - .1, -2), ("hum", w(5, 1), -6), ("tick", w(6), -4), ("ding", w(7, 1), -3), ("morse", w(7, -1), -5), ("boing", w(8), -4), ("clock", w(9), -4), ("aurora", w(9, 2), -5),
             ("ding", w(9, -1), -2), ("pop", w(10), -2), ("hum", w(11), -4), ("spark", w(11, -1), -4)])


def l06(T):
    w, e = T.w, T.we
    g = e(2)
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("lift", g, w(3)), ("cut", w(3) - .1, w(4)), ("lift", w(4), e(4)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, T.dur)],
            [("hum", .1, -6), ("whoosh", w(1), 2), ("groan", w(2, 2), -4), ("groan", w(2, -1), -4), ("rails", g + .1, 1), ("rails", g + 1.75, 2), ("whoosh", g + .4, 5), ("hum", g + .6, -2), ("whoosh", g + 2.0, 5), ("tick", w(3, 1), -2), ("tick", w(3, 1) + .15, -2), ("tick", w(3, 1) + .3, -2), ("boing", w(4, 1), -4), ("boing", w(4, 3), -4), ("boing", w(4, -1), -4),
             ("ding", w(5), -7), ("harp", w(5, 1), -9), ("wind", w(6), -6), ("groan", w(7) + .1, 1), ("thud", w(7) + .7, 3), ("dig", w(8), -5), ("wind", w(8, -1), -5), ("hum", w(9), -7), ("rumble", w(9, -2), 0), ("rumble", w(10), 2), ("tick", w(11), -5), ("riser", w(11, 2), -3), ("aurora", w(11, 2), 2)])


def l07(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2, 1)), ("lift", w(4), e(4)), ("lift", w(5), e(5)), ("cut", w(6, -2) - .1, w(7)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(9)), ("lift", w(10), e(10)), ("cut", w(11, -1) - .3, w(12))],
            [("birdsong", .2, -8), ("quill", w(0, -2), -3), ("sting", w(1), -4), ("whoosh", w(2), 1), ("ding", w(2, -1), -6), ("tick", w(3), -4), ("pop", w(4), -3), ("clang", w(4, -1), -11), ("harp", w(5), -9), ("quill", w(6), -3), ("quill", w(6, 2), -3), ("riser", w(6, -1), -3), ("snap", e(6) + .35, 0), ("ding", e(6) + .4, 0), ("ding", e(6) + 1.0, 1), ("spark", e(6) + 1.0, -5),
             ("whoosh", w(7), 4), ("boing", w(8), -4), ("stamp", w(9, -3), -2), ("stamp", w(9, -2), -2), ("stamp", w(9, -1), -2), ("stamp", w(10), 0), ("stamp", w(10) + .3, 0), ("stamp", w(10) + .6, 0), ("clock", w(11), -3), ("fizz", w(11, -1), -4), ("groan", w(12), -5), ("pop", w(12, 1), 0), ("pop", w(12, 1) + .15, -1), ("pop", w(12, 1) + .33, -2)])


def l08(T):
    w, e = T.w, T.we
    return ([("lift", 0, e(0)), ("cut", w(1) - .1, w(1, -1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(4, 1)), ("cut", w(5) - .1, w(6)), ("lift", w(6), e(6)), ("muffle", w(8), e(8)), ("cut", w(10) - .1, T.dur)],
            [("ding", .1, -3), ("whoosh", w(0, 1), 3), ("tick", w(1), -3), ("boing", w(1, -1), -3), ("whoosh", w(2) - .1, 7), ("ding", w(2, -1), -2), ("tick", w(3), -4), ("rumble", w(4), 0), ("stamp", w(4, 1), 0), ("rumble", w(4, 3), 0), ("trumpet", w(5) - .1, -4), ("stamp", w(6), 3), ("stamp", w(6) + .55, 3), ("stamp", w(6) + 1.1, 3), ("rumble", w(6, 2), -1), ("clock", w(6, -2), -4),
             ("whoosh", w(7), 2), ("harp", w(8, 1), -8), ("splash", w(9, -1), -8), ("ding", w(9, -1), -7), ("rumble", w(10), 0), ("riser", w(10, 2), -4), ("trumpet", e(10) - .4, -12)])


def l09(T):
    w, e = T.w, T.we
    s = e(4)
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("cut", w(3) - .1, w(4)), ("cut", w(4, 3) - .1, w(5) - .1), ("lift", w(5), e(5)), ("cut", w(7) - .1, w(8)), ("cut", w(8, -2) - .1, w(9)), ("lift", w(9), T.dur)],
            [("rumble", .1, -4), ("boing", w(0, -1), -7), ("harp", w(1), -9), ("rumble", w(2), -4), ("twist", w(2, 2), -5), ("boing", w(3), -5), ("sting", w(4), -6), ("twist", w(4, 3), -1), ("twist", w(4, 4), 2), ("snap", w(4, -1), 5), ("sneeze", s - .55, 7), ("rumble", s + .8, 5), ("laugh", w(5), -9), ("boom", w(6), 2), ("rumble", w(6, 2), 0), ("ding", w(7), -4),
             ("tick", w(8), -5), ("wind", w(8, -1), -3), ("whoosh", w(9), 3), ("air", w(9, 1), 2), ("whoosh", w(9, -2), 4)])


def l10(T):
    w, e = T.w, T.we
    b = e(4)
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2)), ("lift", w(2), e(2)), ("cut", w(4) - .1, w(5) - .1), ("lift", w(5), e(5)), ("cut", w(6) - .1, w(7)), ("lift", w(7), e(7)), ("cut", w(8) - .1, w(8, 1)), ("lift", w(9), T.dur)],
            [("aurora", .1, -5), ("boing", w(1), -5), ("harp", w(2), -7), ("aurora", w(2, 2), -4), ("tick", w(3), -5), ("rumble", w(4), -3), ("bubble", w(4, -2), -3), ("trumpet", b + .05, 0), ("stamp", b + .5, 4), ("stamp", b + .8, 5), ("bong", b + 1.15, 8), ("rumble", b + 1.2, 4), ("bong", w(6), -8), ("hum", w(6, -1), -4), ("hum", w(7), -5), ("spark", w(7, -1), 0),
             ("morse", w(7, -1) + .3, -5), ("sting", w(8, 1), -4), ("ding", w(8, -1), -1), ("bong", w(9, 1), -3), ("morse", w(9, -1), -4), ("coo", w(10, 2), -2), ("pop", w(10, -1), 0), ("birdsong", e(10) - .4, -6)])


def l11(T):
    """The quiet scene: the music thinks, the sky sings."""
    w, e = T.w, T.we
    return ([("muffle", 0, w(6)), ("lift", w(6), e(6)), ("cut", w(7) - .1, w(9) - .1), ("lift", w(9), e(9)), ("muffle", w(10), e(11)), ("lift", w(12), T.dur)],
            [("aurora", .05, 0), ("groan", .6, -13), ("ding", w(1), -9), ("ding", w(1, 5), -8), ("harp", w(1, -1), -7), ("aurora", w(2), -4), ("pop", w(3), -5), ("aurora", w(4), -4), ("pop", w(5), -5), ("whoosh", w(5, -1), 0), ("air", w(6), 1), ("tick", w(7), -4), ("sting", w(8), -9), ("splash", w(9, -3), -10), ("aurora", w(9, -2), -2), ("wind", w(10), -8), ("fizz", w(11, 2), -4),
             ("aurora", w(12), -2), ("harp", w(12, 3), -10)])


def l12(T):
    w, e = T.w, T.we
    return ([("muffle", 0, e(0)), ("cut", w(1) - .1, w(2) - .1), ("cut", w(3) - .1, w(3, -1)), ("lift", w(3, -1), e(3)), ("muffle", w(4), e(4)), ("cut", w(5, 1) - .1, w(6)), ("lift", w(6), e(6)), ("lift", w(8), e(8)), ("cut", w(9) - .1, w(10)), ("lift", w(10), T.dur)],
            [("clock", .1, -4), ("quill", w(0, 1), -5), ("ding", w(0, 3), -7), ("thunder", w(0, -1) - .1, -6), ("tick", w(1), -4), ("clock", w(1, -1) + .2, -3), ("birdsong", w(2, 6), -5), ("birdsong", w(2, -1), -7), ("boing", w(3), -4), ("birdsong", w(3, -1), -4), ("tick", w(4, 2), -4), ("ding", w(5, 1), -4), ("groan", w(5, -1), -8), ("harp", w(6), -9), ("tick", w(7), -5), ("ding", w(8), -5),
             ("thunder", w(8, -2), -6), ("harp", w(8, -1), -6), ("stamp", w(9), -4), ("pour", w(10), -4), ("ding", w(10, -1), -4), ("ding", w(10, -1) + .2, -5), ("ding", w(10, -1) + .45, -6)])


def l13(T):
    w, e = T.w, T.we
    k = e(3)
    return ([("lift", 0, e(0)), ("muffle", w(1), e(1)), ("lift", w(2), e(2)), ("cut", w(3) - .1, w(5)), ("muffle", w(5), e(5)), ("cut", w(6) - .1, w(8)), ("cut", w(9) - .1, w(10)), ("cut", w(11) - .1, w(12))],
            [("quill", w(0, 1), -7), ("hum", w(1), -6), ("ding", w(1, -1), -8), ("wind", w(2), -5), ("ding", w(2, -1), -7), ("aurora", w(3), -3), ("breaker", k + .45, 4), ("breaker", k + 1.1, 5), ("breaker", k + 1.75, 6), ("breaker", k + 2.4, 7), ("wind", k + 2.7, -5), ("tick", w(4), -5), ("sting", w(5), -3), ("clock", w(5, 1), -3), ("wind", w(6), -8), ("breaker", w(7), -2),
             ("groan", w(8), -3), ("thud", w(9), 2), ("groan", w(9, 1), -5), ("boing", w(10), -4), ("splash", w(11), -4), ("bubble", w(11) + .4, -5), ("sting", w(12), -5), ("thud", w(12, -1), 1)])


def l14(T):
    w, e = T.w, T.we
    return ([("lift", w(0, 3), e(0)), ("cut", w(1) - .1, w(2)), ("muffle", w(2), e(2)), ("cut", w(3) - .1, w(3, 1)), ("lift", w(4), e(4)), ("lift", w(6), e(6)), ("cut", w(8) - .1, T.dur - .3)],
            [("ding", .1, -6), ("sneeze", w(0, 3) - .9, 2), ("rumble", w(0, -2), 0), ("sting", w(1), -4), ("whoosh", w(2), 1), ("tick", w(2, -2), -3), ("ding", w(2, -1), -4), ("boing", w(3), -4), ("clock", w(3, 2), -4), ("whoosh", w(4), 5), ("spark", w(4, -1), 1), ("rumble", w(4, 1), 1), ("groan", w(5), -6), ("quill", w(6), -2), ("morse", w(6, 2), -5), ("wind", w(7), -3),
             ("quill", w(7, -1), -2), ("wind", w(8), -7), ("breaker", w(8, 4), -1), ("clang", w(8, -1), -6), ("clang", w(8, -1) + .4, -8), ("tick", w(9), -3), ("tick", w(9, 3), -4), ("harp", w(9, -1), -8)])


def l15(T):
    """Dawn. The wire is quiet, the reply goes out, and a dead post says that it was alive."""
    w, e = T.w, T.we
    g = e(7)
    return ([("muffle", 0, e(0)), ("lift", w(1), e(1)), ("cut", w(2) - .1, w(3)), ("lift", w(5), e(5)), ("muffle", w(6), e(6)), ("cut", w(7) - .1, w(9) - .1), ("muffle", w(9), e(9)), ("cut", w(10) - .1, w(12)), ("lift", w(12), T.dur)],
            [("birdsong", .1, -5), ("tick", w(0, 1), -5), ("ding", w(1), -5), ("whoosh", w(1, -2), 1), ("morse", w(2), -7), ("ding", w(3), -3), ("ding", w(3, 3), -5), ("ding", w(3, 4), -5), ("ding", w(3, -1), -5), ("whoosh", w(4), 5), ("trumpet", w(4, -1), -7), ("harp", w(5), -7), ("morse", w(6), -4), ("quill", w(6, 4), -8), ("ding", w(6, -1), -3), ("breaker", w(7, 2), -4), ("clock", w(7, -2), -4),
             ("groan", g + .3, 3), ("groan", g + 1.1, 4), ("pop", g + 2.2, 2), ("harp", g + 2.3, -5), ("tick", w(8), -5), ("wind", w(9), -8), ("birdsong", w(9, 2), -8), ("groan", w(9, -1), -4), ("tick", w(10), -4), ("riser", w(11), -5), ("aurora", w(11, 1), 2), ("boom", w(11, -2), 2), ("ding", w(12), -4), ("groan", w(12, -1), -1), ("rumble", w(12, -1) + .2, 0)])


SCENES = {k.upper(): v for k, v in list(globals().items()) if k[0] == "l" and k[1:].isdigit()}
