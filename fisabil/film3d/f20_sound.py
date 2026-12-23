"""Story sounds of film 20, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A lift made of wind: its bell, its motor that groans and dies; silk that opens with a bang, hail on metal, a needle on a dial, a cloud that bumps its head, a crash through pine boughs, brakes on a wet road, slime.
The rest comes from films 5 to 19."""
import numpy as np
import sfx as FX
import f19_sound                                                   # registers the sounds of films 5 to 19 as well

SR = FX.SR
R = np.random.default_rng(20000)
_env = f19_sound._env
moves = f19_sound.moves


def _noise(n, a, b):
    return FX._norm(FX._bp(R.standard_normal(n), a, b))


def _add(x, s, y, a=1.):
    k = int(s * SR)
    m = min(len(y), len(x) - k)
    if m > 0:
        x[k:k + m] += a * y[:m]


def _ding(f=1320., d=5., dur=1.2):
    u = np.arange(int(dur * SR)) / SR
    return sum(a * np.sin(2 * np.pi * f * k * u) * np.exp(-u * d * g) for k, a, g in ((1, 1, 1), (2.76, .45, 1.7), (5.4, .22, 2.8), (.5, .15, .7)))


def liftbell():
    """The bell of the lift: ding... dong."""
    n = int(1.8 * SR)
    x = np.zeros(n)
    _add(x, .01, _ding(1320), 1.)
    _add(x, .34, _ding(1047), .8)
    return FX._norm(x) * _env(n, .002, .3)


def fardting():
    """The same bell, very small and far away, with the air of a meadow round it."""
    n = int(2.0 * SR)
    x = np.zeros(n)
    for s, a in ((.05, 1), (.17, .35), (.31, .18), (.47, .09)):
        _add(x, s, _ding(2640, 4., 1.4), a)
    return FX._norm(x) * _env(n, .002, .5)


def liftrise():
    """The lift shoots up: a gust, bars that sing higher and higher, and small rattles of brass."""
    n = int(2.6 * SR)
    t = np.arange(n) / SR
    f = 90 * 2 ** (1.7 * t / 2.6)
    p = 2 * np.pi * np.cumsum(f) / SR
    x = .55 * (np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3.01 * p)) * np.interp(t, (0, .2, 2., 2.6), (0, .8, 1, 0)) + .7 * _noise(n, 300, 2600) * np.interp(t, (0, .5, 1.9, 2.6), (0, .5, 1, 0))
    for i in range(34):
        q = np.arange(int(.03 * SR)) / SR
        _add(x, 2.3 * R.random(), np.sin(2 * np.pi * R.uniform(1500, 4200) * q) * np.exp(-q * 130), R.uniform(.1, .4))
    return FX._norm(x) * _env(n, .02, .3)


def liftdie():
    """The motor groans, slower, slower; a last clank; then nothing."""
    n = int(3.2 * SR)
    t = np.arange(n) / SR
    f = 74 * np.interp(t, (0, .4, 2.3, 2.5), (1, .95, .22, .10))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = np.tanh(1.8 * sum(np.sin(k * p) / k for k in range(1, 9))) * np.interp(t, (0, .1, 2.2, 2.5), (0, 1, .7, 0)) * (.7 + .3 * np.sin(p / 2))
    x += .25 * _noise(n, 500, 1800) * np.maximum(0, np.sin(p / 4)) ** 6 * np.interp(t, (0, 2.4, 2.5), (1, .6, 0))
    v = np.arange(int(.7 * SR)) / SR
    _add(x, 2.46, sum(a * np.sin(2 * np.pi * g * v) * np.exp(-v * d) for g, a, d in ((122, 1, 10), (377, .6, 14), (1210, .3, 25))), .9)
    return FX._norm(x) * _env(n, .01, .1)


def silkbang():
    """A parachute opens: flutter, a bang of cloth, ropes that creak."""
    n = int(1.9 * SR)
    t = np.arange(n) / SR
    x = .5 * _noise(n, 500, 5200) * np.interp(t, (0, .06, .40, .44, 1.2), (0, .5, 1, .3, 0)) * (.6 + .4 * np.sin(2 * np.pi * 31 * t))
    u = np.arange(int(.5 * SR)) / SR
    _add(x, .42, np.sin(2 * np.pi * np.cumsum(48 + 150 * np.exp(-u * 34)) / SR) * np.exp(-u * 9) + .7 * _noise(len(u), 180, 2400) * np.exp(-u * 16), 1.4)
    c = np.arange(int(.7 * SR)) / SR
    _add(x, .85, np.maximum(0, np.sin(2 * np.pi * (24 + 10 * c) * c)) ** 5 * _noise(len(c), 400, 1500) * np.sin(np.pi * c / .7), .55)
    return FX._norm(np.tanh(1.2 * x)) * _env(n, .005, .2)


def hailtock():
    """Hail on a metal head: tock, tock, tock, and small ones after them."""
    n = int(1.5 * SR)
    x = np.zeros(n)
    for s, f, a in ((.04, 620, 1), (.36, 700, .9), (.70, 540, 1)):
        u = np.arange(int(.30 * SR)) / SR
        _add(x, s, sum(b * np.sin(2 * np.pi * f * k * u) * np.exp(-u * d) for k, b, d in ((1, 1, 16), (2.4, .6, 24), (4.1, .3, 40))) + .5 * _noise(len(u), 1500, 7000) * np.exp(-u * 120), a)
    for _ in range(18):
        q = np.arange(int(.05 * SR)) / SR
        _add(x, .8 + .55 * R.random(), np.sin(2 * np.pi * R.uniform(900, 2600) * q) * np.exp(-q * 90), R.uniform(.08, .3))
    return FX._norm(x) * _env(n, .002, .15)


def hailrain():
    """A whole shelf of hail comes down: thousands of small knocks, big ones among them."""
    n = int(3.0 * SR)
    t = np.arange(n) / SR
    x = .35 * _noise(n, 60, 400) * np.interp(t, (0, .4, 2., 3.), (0, 1, .7, 0))
    for _ in range(420):
        s = 2.7 * R.random() ** .8
        f, q = R.uniform(350, 3800), np.arange(int(.04 * SR)) / SR
        _add(x, s, np.sin(2 * np.pi * f * q) * np.exp(-q * R.uniform(70, 260)), R.uniform(.08, .7) ** 1.5)
    return FX._norm(np.tanh(1.2 * x)) * _env(n, .05, .5)


def bigcrack():
    """Lightning right here: a dry rip, a bang, and thunder that rolls away between walls."""
    n = int(3.6 * SR)
    t = np.arange(n) / SR
    x = np.zeros(n)
    for _ in range(26):
        q = np.arange(int(.02 * SR)) / SR
        _add(x, .16 * R.random(), _noise(len(q) + 60, 1200, 11000)[:len(q)] * np.exp(-q * 220), R.uniform(.4, 1))
    u = np.arange(int(3.3 * SR)) / SR
    _add(x, .17, 1.3 * _noise(len(u), 60, 5200) * np.exp(-u * 13) + 1.5 * np.sin(2 * np.pi * np.cumsum(34 + 80 * np.exp(-u * 14)) / SR) * np.exp(-u * 4.5) + 1.0 * _noise(len(u), 26, 150) * np.exp(-u * 1.2) * (.7 + .3 * np.sin(2 * np.pi * 1.7 * u)))
    return FX._norm(np.tanh(1.5 * x)) * _env(n, .001, 1.)


def cloudbonk():
    """A cloud bumps its head: a soft fat thump, a wobble of the lid, small stars."""
    n = int(1.9 * SR)
    x = np.zeros(n)
    u = np.arange(int(1.2 * SR)) / SR
    _add(x, .02, np.sin(2 * np.pi * np.cumsum(70 + 130 * np.exp(-u * 22)) / SR) * np.exp(-u * 8), 1.2)
    _add(x, .03, np.sin(2 * np.pi * 212 * u + 5 * np.sin(2 * np.pi * 9 * u) * np.exp(-u * 2.4)) * np.exp(-u * 4), .55)
    for i in range(7):
        _add(x, .45 + .16 * i, _ding(R.choice((1976, 2349, 2637, 3136)), 11, .4), .16)
    return FX._norm(x) * _env(n, .002, .3)


def icegrow():
    """Ice grows over cloth and glass: fine cracking that comes nearer and gets thicker."""
    n = int(2.8 * SR)
    t = np.arange(n) / SR
    x = .10 * _noise(n, 5000, 14000) * t / 2.8
    for _ in range(260):
        s = 2.6 * R.random() ** .6
        q = np.arange(int(.022 * SR)) / SR
        _add(x, s, np.sin(2 * np.pi * R.uniform(2800, 9500) * q) * np.exp(-q * R.uniform(160, 480)), R.uniform(.05, .6) * (.3 + s / 2.8))
    for f in (3520, 4186, 5274):
        x += .05 * np.sin(2 * np.pi * f * t) * (t / 2.8) ** 2
    return FX._norm(x) * _env(n, .1, .5)


def boughs():
    """Through the pine: crack, crack, crack; thud; needles rain."""
    n = int(2.9 * SR)
    t = np.arange(n) / SR
    x = .30 * _noise(n, 1800, 9000) * np.interp(t, (0, .1, 1.2, 2.9), (0, 1, .6, 0))
    for s, a in ((.05, .7), (.30, .8), (.50, .7), (.72, .9), (.90, 1.), (1.08, 1.)):
        for _ in range(7):
            q = np.arange(int(.05 * SR)) / SR
            _add(x, s + .035 * R.random(), _noise(len(q) + 60, 500, 6500)[:len(q)] * np.exp(-q * 130) + np.sin(2 * np.pi * R.uniform(260, 900) * q) * np.exp(-q * 90), a * R.uniform(.3, .9))
    u = np.arange(int(.5 * SR)) / SR
    _add(x, 1.30, np.sin(2 * np.pi * np.cumsum(52 + 110 * np.exp(-u * 26)) / SR) * np.exp(-u * 10), 1.6)
    return FX._norm(np.tanh(1.2 * x)) * _env(n, .005, .8)


def carpast():
    """A car passes on a wet road: hiss that comes, drops in pitch, goes."""
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    d = np.exp(-((t - 1.) / .30) ** 2) + .25 * np.exp(-((t - 1.05) / .7) ** 2)
    p = 2 * np.pi * np.cumsum(np.where(t < 1., 118, 92) + 0. * t) / SR
    x = _noise(n, 700, 6500) * d + .5 * (np.sin(p) + .6 * np.sin(2 * p) + .4 * np.sin(3 * p)) * d + .4 * _noise(n, 2500, 9000) * np.interp(t, (0, 1., 1.12, 1.6), (0, 0, 1, 0))
    return FX._norm(x) * _env(n, .1, .4)


def brakes():
    """Tyres scream on wet asphalt, water flies, the car rocks to a stand."""
    n = int(2.3 * SR)
    t = np.arange(n) / SR
    f = np.interp(t, (0, .2, 1.35), (1180, 1320, 760)) * (1 + .012 * np.sin(2 * np.pi * 27 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = .6 * np.tanh(2 * (np.sin(p) + .5 * np.sin(2.02 * p))) * np.interp(t, (0, .06, 1.25, 1.36), (0, 1, .8, 0)) * (.7 + .3 * _noise(n, 20, 90)) + .55 * _noise(n, 900, 7500) * np.interp(t, (0, .1, 1.3, 1.7), (0, 1, .8, 0))
    u = np.arange(int(.6 * SR)) / SR
    _add(x, 1.38, np.sin(2 * np.pi * 88 * u) * np.exp(-u * 11) + .4 * np.sin(2 * np.pi * 214 * u) * np.exp(-u * 15), 1.)
    return FX._norm(x) * _env(n, .01, .2)


def slime():
    """Something without a brain creeps: slow wet pulls and small smacks, contented."""
    n = int(3.0 * SR)
    t = np.arange(n) / SR
    x = .25 * _noise(n, 120, 700) * (.5 + .5 * np.sin(2 * np.pi * 1.3 * t)) ** 2
    for s in np.arange(.1, 2.7, .21):
        d = R.uniform(.10, .20)
        u = np.arange(int(d * SR)) / SR
        f0 = R.uniform(180, 420)
        _add(x, s + .06 * R.random(), np.sin(2 * np.pi * np.cumsum(f0 * (1 + 1.6 * (u / d) ** 2)) / SR) * np.sin(np.pi * u / d) + .35 * _noise(len(u), 800, 4200) * np.sin(np.pi * u / d) ** 3, R.uniform(.35, .9))
    return FX._norm(x) * _env(n, .05, .4)


NEW = dict(liftbell=liftbell, fardting=fardting, liftrise=liftrise, liftdie=liftdie, silkbang=silkbang, hailtock=hailtock, hailrain=hailrain, bigcrack=bigcrack, cloudbonk=cloudbonk, icegrow=icegrow, boughs=boughs, carpast=carpast, brakes=brakes, slime=slime)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    m = [("cut", 0, w(0) - .5)] + moves(T, "LMLMLMLMC-L")
    m[1] = ("lift", w(0) - .4, e(0))
    return (m, [("jet", .1, -4), ("wind", 1.2, -7), ("sting", w(0) - .9, -6), ("wind", w(1), -9), ("whoosh", w(1, 1), -8), ("breaker", w(2) - .1, -5), ("groan", w(2, -1), -7), ("wind", w(3), -6), ("coo", w(3, -1), -9), ("icegrow", w(4), -4), ("rustle", w(5), -6), ("boing", w(5, -1), -7), ("shriek", w(6), -14), ("wind", w(6, 1), -5), ("deephum", w(7), -5), ("creep", w(7, 1), -6), ("rumble", w(8), -4), ("heart", w(8, 1), -5), ("clang", e(8) + .2, -2), ("boom", e(8) + .5, -2), ("wind", e(8) + .9, -3), ("whistle", w(9), -7), ("scream", w(9, 1), -14)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMLL"),
            [("wind", .1, -8), ("creep", .3, -6), ("liftbell", w(0) - .7, -2), ("harp", w(0), -8), ("tinybell", w(0, -1), -7), ("boing", w(1), -6), ("coo", w(1, -1), -9), ("stamp", w(2), -5), ("trumpet", w(2, -1), -8), ("tick", w(3), -7), ("taptap", w(3, 1), -5), ("rustle", w(4), -5), ("clang", w(4, 2), -7), ("sting", w(4, -1), -7), ("wind", w(5), -4), ("liftrise", w(5, 3), -4), ("unroll", w(6), -7), ("coo", w(6, -1), -8), ("rumble", w(7), -7), ("liftbell", w(7, -1), -8), ("whistle", w(8), -6), ("whoosh", w(8, -1), -4), ("wind", w(9), -6), ("lidcreak", w(9, -1), -7)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-LMC-L"),
            [("wind", .1, -3), ("whoosh", .7, -6), ("silkbang", w(0, 1), -12), ("boing", w(0, -1), -7), ("wind", w(1), -9), ("icegrow", w(1, 2), -4), ("tinybell", w(1, -1), -8), ("tick", w(2), -6), ("tick", w(3), -6), ("clang", w(3, 1), -8), ("clock", w(3, 4), -7), ("deskbell", w(4), -7), ("tick", e(4) + .1, -3), ("tick", e(4) + .6, -3), ("silkbang", e(4) + 1.0, 0), ("sting", w(5), -7), ("laugh", w(5, -1), -13), ("silkbang", w(6, 1), -8), ("flump", w(6, -1), -6), ("wind", w(7), -5), ("heart", w(7, -1), -7), ("liftbell", e(7) + .1, -3), ("liftrise", e(7) + .4, 0), ("liftbell", e(7) + 1.0, -5), ("scream", w(8), -13), ("whoosh", w(8, 1), -4)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMC-MLML"),
            [("lidcreak", .1, -5), ("engines", w(0), -8), ("hiss", w(0, 2), -7), ("plugin", w(1), -4), ("spark", w(1, -1), -5), ("birdsong", w(2), -9), ("sizzle", w(2, 3), -6), ("bubble", w(2, -2), -6), ("samovar", w(3), -5), ("whistle", w(3, -1), -8), ("wind", w(4), -8), ("drip", w(4, -1), -3), ("yawn", w(5), -4), ("snore", w(5, -1), -5), ("pop", w(6, 2), -4), ("tinybell", w(6, -1), -6), ("pop", e(6) + .15, -1), ("pop", e(6) + .5, 0), ("pop", e(6) + .8, 0), ("harp", e(6) + 1.0, -5), ("sizzle", w(7), -4), ("boing", w(7, -1), -6), ("liftrise", w(8), -3), ("ring", w(9), -6), ("paper", w(9, -1), -4), ("coins", w(10), -5), ("harp", w(10, -1), -5)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMLMMLML"),
            [("coo", .2, -7), ("flump", w(0), -5), ("squish", w(0, -1), -8), ("whistle", w(1), -8), ("tinybell", w(1, 2), -7), ("rustle", w(2), -6), ("squish", w(2, -1), -6), ("groan", e(2) + .1, -3), ("smash", e(2) + .7, 0), ("rumble", e(2) + .9, -3), ("boom", w(3), -5), ("pour", w(3, -1), -5), ("tick", w(4), -7), ("stamp", w(5), -4), ("trumpet", w(5, 1), -3), ("stamp", w(5, -1), -3), ("trumpet", w(6), -6), ("creep", w(6, 2), -6), ("bloop", w(6, -1), -5), ("rainfall", w(7), -8), ("drip", w(7, 2), -4), ("wind", w(7, -1), -9), ("drill", w(8), -12), ("munch", w(8, -1), -5), ("deephum", w(9), -4), ("rumble", w(9, -1), -4), ("shutter", w(10), -5), ("boing", w(10, -1), -7)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "LMLC-LMLMLML"),
            [("liftbell", .1, -4), ("rainfall", w(0) - .2, -6), ("splash", w(0, 1), -5), ("coins", w(0, -1), -7), ("splash", w(1), -4), ("gurgle", w(1, 2), -4), ("thunder", w(1, -1), -8), ("waves", w(2), -5), ("gull", w(2, -1), -6), ("rainfall", w(3), -4), ("splash", w(3, 3), -4), ("bubble", w(3, -1), -4), ("flood", e(3) + .1, 0), ("bubble", e(3) + 1.3, -1), ("bloop", w(4), -4), ("bubble", w(4, -1), -3), ("liftrise", w(5), -4), ("whoosh", w(5, -2), -4), ("unroll", w(6), -5), ("coo", w(6, -1), -8), ("liftrise", w(7), -7), ("clang", w(7, 2), -6), ("harp", w(7, -1), -8), ("boing", w(8), -4), ("gurgle", w(8, -1), -3), ("gurgle", w(9), -3), ("flump", w(9, -1), -5), ("stamp", w(10), -4), ("whistle", w(10, -1), -9)])


def s07(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLMLMLML"),
            [("rails", .1, -8), ("tinybell", w(0), -7), ("chew", w(0, -1), -4), ("hailrain", w(1), -7), ("clang", w(1, -1), -5), ("hailtock", e(1) + .1, 1), ("boing", e(1) + 1.4, -6), ("coo", w(2), -8), ("icesing", w(2, -1), -7), ("icepop", w(3), -3), ("drip", w(3, 2), -4), ("icegrow", w(3, 4), -4), ("sniff", w(4), -6), ("onedrop", w(4, -1), -3), ("jawsaw", w(5), -5), ("glassrod", w(5, 1), -7), ("glassrod", w(5, -2), -6), ("boing", w(6, 1), -4), ("boing", w(6, 3), -4), ("boing", w(6, -1), -4), ("wind", w(7), -6), ("whoosh", w(7, 3), -5), ("whoosh", w(7, -1), -6), ("paper", w(8), -4), ("snap", w(8, -1), -6), ("lidcreak", w(9), -6), ("sting", w(9, 3), -8), ("harp", w(9, -1), -7), ("groan", w(10), -5), ("twang", w(10, -1), -4)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "MLMLMC-LLMLL"),
            [("buzz", .1, -9), ("sniff", w(0), -4), ("sizzle", w(0, -1), -7), ("stamp", w(1), -4), ("spark", w(1, -1), -4), ("rails", w(2), -9), ("clang", w(2, -1), -7), ("hailtock", w(3, 2), -5), ("icepop", w(3, -2), -4), ("rustle", w(4), -4), ("spark", w(4, -1), -3), ("riser", w(5), -7), ("tinybell", w(5, 4), -6), ("bloop", w(5, -1), -6), ("bigcrack", e(5) + .15, 3), ("jingle", w(6), -5), ("shriek", w(6, -1), -12), ("spark", w(7), -3), ("sizzle", w(7, 2), -5), ("scream", w(8), -11), ("thunder", w(8, -1), -3), ("riser", w(9), -9), ("boom", w(9, 3), -2), ("thunder", w(9, -1), -2), ("doorknock", w(10), -3), ("lidcreak", w(10, -1), -5)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-LMLMLC"),
            [("ghostcloud", .1, -3), ("thunder", w(0, 2), -5), ("munch", w(1), -5), ("coo", w(1, -1), -8), ("bigcrack", w(2, 3), -6), ("clang", w(2, -2), -4), ("spark", w(2, -1), -5), ("drums", w(3), -8), ("flump", w(3, -1), -6), ("riser", w(4, 2), -8), ("boom", w(4, -2), -1), ("twang", w(4, -1), -4), ("bigcrack", e(4) + .25, 1), ("harp", w(5), -6), ("paper", w(5, -1), -5), ("lonely", w(6), -5), ("heart", w(6, 3), -4), ("lullaby", w(6, -1), -9), ("liftbell", w(7) - .2, -4), ("trumpet", w(7, 1), -6), ("boing", w(7, -1), -6), ("tick", w(8), -5), ("tick", w(8, 2), -5), ("clock", w(8, -1), -7), ("rails", w(9), -7), ("tick", w(9, -1), -5), ("tick", w(10), -3), ("liftrise", w(10, 1), -5), ("wind", w(10, -1), -6)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLC-LMLM"),
            [("icesing", .1, -6), ("squish", w(0, 1), -5), ("snore", w(0, -1), -6), ("wind", w(1), -9), ("birdsong", w(1, 2), -9), ("boing", w(1, -1), -8), ("boing", w(2), -4), ("whistle", w(2, -1), -7), ("wind", w(3), -7), ("suck", w(3, 4), -2), ("liftrise", w(3, -1), -4), ("tick", w(4), -6), ("whoosh", w(4, -1), -5), ("liftrise", w(5), -5), ("harp", w(5, -1), -8), ("lidcreak", w(6), -6), ("pop", w(6, -2), -4), ("heart", w(7), -4), ("lonely", w(7, 2), -6), ("wind", w(7, -1), -8), ("icegrow", e(7) + .05, 1), ("icegrow", w(8), -6), ("creep", w(8, -1), -5), ("wind", w(9), -8), ("icepop", w(9, 1), -3), ("glassrain", w(9, 2), -6), ("baa", w(9, -1), -5), ("trumpet", w(10), -6), ("flump", w(10, 2), -3), ("flump", w(10, -1), -3), ("lonely", w(11), -5), ("thunder", w(11, 3), -7), ("wind", w(11, -1), -8)])


def s11(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLMLLMM"),
            [("liftrise", .0, -4), ("liftbell", .9, -4), ("clang", w(0, 2), -5), ("snap", w(0, -1), -4), ("wind", w(1), -9), ("bong", w(1, 2), -7), ("glassrod", w(1, -1), -7), ("cloudbonk", e(1) + .85, 2), ("knock", w(2), -4), ("squish", w(2, -1), -4), ("wind", w(3), -8), ("unroll", w(3, 1), -4), ("tinybell", w(3, -1), -5), ("harp", w(4), -8), ("sizzle", w(4, 2), -6), ("squish", w(4, -1), -4), ("coo", w(5), -8), ("clang", w(5, -1), -5), ("tick", w(6), -4), ("tick", w(6, -1), -4), ("riser", w(7), -7), ("fizz", w(7, 1), -5), ("harp", w(7, -1), -6), ("liftbell", w(8), -5), ("liftbell", w(8, 1), -6), ("liftbell", w(8, -1), -6), ("lonely", w(9), -7), ("wind", w(9, -1), -9)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLC-CMLL"),
            [("deskbell", .1, -5), ("deskbell", w(0), -6), ("deskbell", w(0, 1), -6), ("deskbell", w(0, -1), -6), ("groan", w(1), -5), ("hailtock", w(1, 2), -6), ("groan", w(1, -1), -4), ("snap", w(2) - .15, -2), ("hailrain", w(2), -1), ("wind", w(3), -5), ("shriek", w(3, 2), -15), ("whoosh", w(3, -1), -4), ("icesing", w(4), -5), ("coo", w(4, 1), -6), ("liftbell", w(4, -1), -9), ("wind", w(5), -7), ("pour", w(5, 2), -6), ("flop", w(5, -1), -5), ("liftdie", e(5) + .1, 1), ("matchrun", w(6) - .1, -4), ("heart", w(6, -1), -7), ("drip", w(7, 1), -2), ("hiss", w(7, -1), -4), ("knock", w(8), -5), ("sneeze", w(8, -1), -4), ("clang", w(9), -5), ("slide", w(9, 1), -5), ("whoosh", w(9, -1), -2)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "LC-LMLMLMLL"),
            [("wind", .1, -3), ("whoosh", w(0, 1), -4), ("scream", w(0, -1), -14), ("rainfall", w(1), -9), ("birdsong", w(1, -1), -8), ("whistle", e(1) + .15, -6), ("boughs", e(1) + .45, 2), ("trumpet", w(2), -6), ("knock", w(2, -1), -4), ("rainfall", w(3), -10), ("swing", w(3, 2), -6), ("boing", w(3, -1), -6), ("knock", w(4), -4), ("coo", w(4, -1), -5), ("rainfall", w(5), -10), ("tick", w(5, 2), -4), ("clock", w(5, -1), -7), ("tick", w(6), -4), ("boing", w(6, -1), -7), ("tick", w(7), -3), ("riser", w(7), -9), ("deskbell", w(7, -1), -4), ("thunder", w(7, -1) + .3, -8), ("pour", w(8), -4), ("splash", w(8, -1), -5), ("harp", w(9), -5), ("birdsong", w(9, 1), -6)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLC-LMLML"),
            [("rainfall", .1, -8), ("horn", w(0), -5), ("lidcreak", w(0, -1), -6), ("rainfall", w(1), -9), ("carpast", w(1, 3), -1), ("splash", w(1, -1), -4), ("rustle", w(2), -5), ("carpast", w(2) + .1, -5), ("carpast", w(3), -4), ("carpast", w(3, 2), -4), ("carpast", w(3, -1), -4), ("thunder", w(4), -6), ("clang", w(4, 3), -7), ("shriek", w(4, -1), -13), ("engines", w(5), -8), ("whistle", w(5, 2), -7), ("brakes", e(5) + .1, 0), ("cheer", w(6), -8), ("flump", w(6, -1), -5), ("clock", w(7), -8), ("slurp", w(7, -1), -5), ("thud", w(8), -5), ("knock", w(8, -1), -5), ("boing", w(9), -5), ("wind", w(9, 2), -7), ("trumpet", w(9, -1), -6), ("heart", w(10), -4), ("jet", w(10, -1), -9)])


def s15(T):
    w, e = T.w, T.we
    return (moves(T, "LLMLC-CLLLLMLL"),
            [("birdsong", .1, -6), ("knock", w(0), -5), ("knock", w(0, 1), -5), ("clang", w(1), -6), ("bloop", w(1, -1), -4), ("pour", w(2), -4), ("harp", w(2, 1), -7), ("birdsong", w(2, -1), -7), ("birdsong", w(3), -8), ("yawn", w(3, -1), -9), ("coo", w(4, 1), -6), ("sneeze", w(4, -1), -9), ("fardting", e(4) + .75, 1), ("heart", w(5), -3), ("creep", w(5, -1), -5), ("rumble", w(6), -5), ("riser", w(6, 1), -8), ("bigcrack", w(6, -1), -7), ("whoosh", w(7), -4), ("jingle", w(7, 2), -7), ("flump", w(7, -1), -5), ("tinybell", w(8), -6), ("fizz", w(8, 2), -7), ("harp", w(8, -1), -7), ("lidcreak", w(9), -5), ("paper", w(9, 1), -5), ("shutter", w(9, -1), -4), ("slime", w(10), -2), ("harp", w(10, 3), -6), ("rails", w(10, -1), -8), ("boing", w(11), -4), ("squish", w(11, -1), -3), ("slime", w(12, 1), -2), ("munch", w(12, -1), -3), ("burp", min(w(12, -1) + .5, T.dur - .5), -5)])


SCENES = {f"B{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
