"""Story sounds of film 22, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A giant shovel that bites; a pan that falls on a head; a knight's horn out of tune; chains and a stone that breaks; years that run past a window; a breath that swallows a room; steps of something huge; a tournament; a sniffing hunter; a flood;
a balloon that squeaks and bangs; crystals; an old alarm clock; a pan that turns on its edge. The rest comes from films 5 to 21."""
import numpy as np
import sfx as FX
import f21_sound                                                   # registers the sounds of films 5 to 21 as well
from f21_sound import _noise, _add, _env, _blip, moves

SR = FX.SR
R = np.random.default_rng(22000)


def _t(d):
    return np.arange(int(d * SR)) / SR


def _pan(f=430, d=9., dur=.8):
    """One struck kitchen pan."""
    u = _t(dur)
    x = sum(a * np.sin(2 * np.pi * f * k * u + i) * np.exp(-u * d * q) for i, (k, a, q) in enumerate(((1, .8, 1), (1.52, .6, 1.2), (2.31, .7, 1.5), (3.17, .45, 2.1), (4.4, .3, 3))))
    x[:int(.02 * SR)] += .6 * _noise(int(.02 * SR), 500, 5000)
    return x


def shovelbite():
    """A mining shovel: a deep engine under load, teeth that bite, a wall that gives way, stones."""
    d = 3.0
    t = _t(d)
    f = np.interp(t, (0, .9, 1.4, 3.), (46, 58, 38, 44))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = .55 * np.tanh(1.6 * sum(np.sin(k * p) / k for k in range(1, 7))) * np.interp(t, (0, .2, 2.4, 3.), (0, 1, .7, 0)) + .8 * _noise(len(t), 60, 700) * np.interp(t, (0, .8, 1.0, 1.9, 3.), (0, 0, 1, .4, 0))
    for _ in range(80):
        q = _t(.09)
        _add(x, 1.0 + 1.7 * R.random() ** 1.4, np.sin(2 * np.pi * R.uniform(90, 600) * q) * np.exp(-q * R.uniform(35, 90)), R.uniform(.1, .7))
    return FX._norm(np.tanh(x)) * _env(len(t), .03, .5)


def hardhit():
    """The shovel meets something stronger than rock: a dull clang that hums on."""
    t = _t(1.8)
    x = sum(a * np.sin(2 * np.pi * f * t + i) * np.exp(-t * d) for i, (f, a, d) in enumerate(((92, 1, 3), (171, .8, 4), (263, .55, 5), (418, .35, 7), (702, .2, 10)))) + .5 * _noise(len(t), 150, 1800) * np.exp(-t * 30)
    return FX._norm(x) * _env(len(t), .001, .6)


def panhat():
    """A pan falls on a head, wobbles, and stays."""
    x = np.zeros(int(1.5 * SR))
    for s, f, g in ((.02, 390, 1), (.30, 420, .45), (.46, 405, .3), (.58, 412, .2), (.67, 409, .13)):
        _add(x, s, _pan(f, 10, .7), g)
    return FX._norm(x) * _env(len(x), .001, .4)


def pansfall():
    """The whole armour comes off: pan, lid, colander, one after the other; the last lid turns and turns."""
    x = np.zeros(int(2.9 * SR))
    for s, f, g in ((.02, 360, 1), (.26, 610, .7), (.43, 480, .8), (.62, 880, .5), (.80, 700, .5)):
        _add(x, s, _pan(f, 11, .6), g)
    s, d = 1.0, .16
    while d > .022:
        _add(x, s, _pan(760, 26, .16), .42 * (d / .16) ** .35)
        s += d
        d *= .88
    return FX._norm(x) * _env(len(x), .001, .2)


def panspin():
    """A pan on its edge: it circles lower and faster, and lies."""
    x = np.zeros(int(2.1 * SR))
    _add(x, .02, _pan(395, 8, .8), 1.)
    s, d = .28, .17
    while d > .016:
        _add(x, s, _pan(395, 24, .15), .60 * (d / .17) ** .3)
        s += d
        d *= .90
    return FX._norm(x) * _env(len(x), .001, .12)


def badhorn():
    """The knight's fanfare through a kitchen funnel: three notes, none of them where it should be, the last one breaks."""
    t = _t(1.7)
    f = np.interp(t, (0, .28, .30, .55, .57, 1.15, 1.3, 1.6), (233, 236, 288, 282, 361, 352, 420, 250)) * (1 + .012 * np.sin(2 * np.pi * 6 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    g = np.interp(t, (0, .03, .26, .29, .32, .53, .56, .60, 1.2, 1.6), (0, 1, .8, .05, 1, .8, .05, 1, .9, 0))
    x = np.tanh(1.3 * sum(np.sin(k * p) / k ** 1.1 for k in range(1, 9))) * g
    return FX._norm(FX._lp(x, 2600)) * _env(len(t), .01, .1)


def fanfare():
    """Trumpets of a tournament, clean this time, with a drum."""
    N_ = ((0, 392, .13), (.15, 392, .13), (.30, 392, .13), (.45, 523, .42), (.90, 440, .13), (1.05, 523, .75))
    x = np.zeros(int(2.4 * SR))
    for s, f, d in N_:
        u = _t(d + .12)
        g = np.interp(u, (0, .02, d, d + .12), (0, 1, .75, 0))
        for k in (1, 1.26, 1.498):
            p = 2 * np.pi * f * k * u
            _add(x, s, sum(np.sin(q * p) / q ** 1.2 for q in range(1, 7)) * g, .5)
        u = _t(.3)
        _add(x, s, np.sin(2 * np.pi * np.cumsum(70 + 60 * np.exp(-u * 30)) / SR) * np.exp(-u * 14), .8)
    return FX._norm(FX._lp(x, 4200)) * _env(len(x), .005, .3)


def chains():
    """Chains take a load: links tighten, a crane groans."""
    t = _t(2.8)
    f = np.interp(t, (0, 2.8), (120, 74)) * (1 + .03 * np.sin(2 * np.pi * 3 * t))
    x = .30 * np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.interp(t, (0, .8, 2.4, 2.8), (0, 1, .8, 0)) + .25 * _noise(len(t), 60, 300)
    for s in np.sort(R.uniform(0, 2.4, 26)):
        q = _t(.14)
        k = R.uniform(900, 2300)
        _add(x, s, (np.sin(2 * np.pi * k * q) + .6 * np.sin(2 * np.pi * 1.47 * k * q)) * np.exp(-q * 45), R.uniform(.15, .5))
    return FX._norm(x) * _env(len(t), .05, .4)


def stonebreak():
    """Crack... crack... and seven tons fall."""
    x = np.zeros(int(3.4 * SR))
    for s, g in ((.05, .45), (.55, .6), (1.0, .8)):
        for _ in range(5):
            u = _t(.09)
            _add(x, s + .05 * R.random(), _noise(len(u), 500, 4200) * np.exp(-u * 85) + .5 * np.sin(2 * np.pi * 230 * u) * np.exp(-u * 40), g)
    u = _t(1.8)
    _add(x, 1.35, np.sin(2 * np.pi * np.cumsum(34 + 90 * np.exp(-u * 14)) / SR) * np.exp(-u * 3.4) + .8 * _noise(len(u), 70, 1500) * np.exp(-u * 4), 1.5)
    for _ in range(70):
        q = _t(.08)
        _add(x, 1.5 + 1.6 * R.random() ** 1.5, np.sin(2 * np.pi * R.uniform(120, 800) * q) * np.exp(-q * 60), R.uniform(.1, .5))
    return FX._norm(np.tanh(1.1 * x)) * _env(len(x), .001, .5)


def yearsrun():
    """Seasons run past a window: wind, birds, thunder, wind, birds; a clock that hurries."""
    d = 3.0
    t = _t(d)
    c = (np.sin(2 * np.pi * t / .75) + 1) / 2
    x = .55 * _noise(len(t), 250, 1100) * c
    for y in range(4):
        s = .38 + .75 * y
        for k in range(5):
            if s + .06 * k < d - .1:
                _add(x, s + .06 * k, _blip(R.uniform(1500, 1900), R.uniform(2100, 2600), .055), .28)
    for s in np.cumsum(np.linspace(.16, .05, 30)):
        if s < d - .1:
            u = _t(.03)
            _add(x, s, np.sin(2 * np.pi * 1300 * u) * np.exp(-u * 160), .4)
    return FX._norm(x) * _env(len(t), .06, .4)


def clothfall():
    """Heavy velvet slides from a stage."""
    t = _t(1.9)
    g = np.interp(t, (0, .3, 1.2, 1.45, 1.9), (0, .5, 1, .5, 0))
    x = _noise(len(t), 180, 1500) * g * (.75 + .25 * np.sin(2 * np.pi * 5 * t))
    u = _t(.5)
    _add(x, 1.25, _noise(len(u), 50, 280) * np.exp(-u * 9), 1.3)
    return FX._norm(x) * _env(len(t), .05, .4)


def eyesuck():
    """One deep breath in, and the room goes with it: a wind that turns faster, up, up, and a plop."""
    t = _t(2.4)
    f = 60 * 2 ** (np.interp(t, (0, 2.1, 2.4), (0, 3.4, 3.6)))
    g = np.interp(t, (0, 1.9, 2.1, 2.16), (0, 1, .9, 0))
    x = .4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * g ** 2 + _noise(len(t), 120, 1300) * g * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(np.interp(t, (0, 2.1), (2, 16))) / SR))
    _add(x, 2.14, _blip(900, 180, .16), .9)
    return FX._norm(x) * _env(len(t), .05, .05)


def giantstep():
    """A step that the ferns feel."""
    t = _t(1.1)
    x = np.sin(2 * np.pi * np.cumsum(30 + 52 * np.exp(-t * 16)) / SR) * np.exp(-t * 5) + .30 * _noise(len(t), 60, 500) * np.exp(-t * 9)
    for _ in range(12):
        u = _t(.05)
        _add(x, .1 + .6 * R.random(), _noise(len(u), 1200, 3800) * np.exp(-u * 70), R.uniform(.05, .16))
    return FX._norm(x) * _env(len(t), .002, .4)


def bigchew():
    """A ton of animal eats a fern with great calm."""
    x = np.zeros(int(2.6 * SR))
    for s in (.05, .52, .98, 1.45, 1.92):
        for k in range(9):
            u = _t(.05)
            _add(x, s + .20 * R.random(), _noise(len(u), 500, 2600) * np.exp(-u * 60), R.uniform(.3, .9))
        u = _t(.16)
        _add(x, s + .22, _noise(len(u), 90, 420) * np.sin(np.pi * u / .16), .7)
    return FX._norm(x) * _env(len(x), .01, .3)


def hunter():
    """Something with teeth breathes out in the dark: a growl from the chest."""
    t = _t(2.6)
    f = np.interp(t, (0, .7, 1.8, 2.6), (52, 74, 66, 40)) * (1 + .05 * np.sin(2 * np.pi * 23 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    am = .55 + .45 * np.sign(np.sin(2 * np.pi * 27 * t)) * np.abs(np.sin(2 * np.pi * 27 * t)) ** .5
    x = np.tanh(1.8 * sum(np.sin(k * p + k) / k ** .8 for k in range(1, 12))) * am + .3 * _noise(len(t), 100, 900) * am
    return FX._norm(FX._lp(x, 1400)) * np.interp(t, (0, .25, 1.7, 2.6), (0, 1, .8, 0))


def chase():
    """They run, it runs: little fast steps, big ones behind, pans on the way."""
    x = np.zeros(int(2.8 * SR))
    for s in np.arange(.0, 2.4, .13):
        u = _t(.07)
        _add(x, s, _noise(len(u), 200, 1600) * np.exp(-u * 60), .5)
    for s in np.arange(.3, 2.5, .46):
        u = _t(.5)
        _add(x, s, np.sin(2 * np.pi * np.cumsum(32 + 55 * np.exp(-u * 18)) / SR) * np.exp(-u * 8), 1.1)
    for s, f in ((.62, 520), (1.34, 690), (2.02, 430)):
        _add(x, s, _pan(f, 14, .4), .45)
    return FX._norm(x) * _env(len(x), .005, .3)


def floodwall():
    """Round the bend comes the river itself."""
    t = _t(3.6)
    g = np.interp(t, (0, 2.6, 3.0, 3.6), (.05, 1, .9, 0)) ** 1.4
    x = _noise(len(t), 40, 420) * g * 1.2 + .55 * _noise(len(t), 400, 1900) * g ** 1.3 * (.8 + .2 * np.sin(2 * np.pi * 1.7 * t))
    for _ in range(14):
        u = _t(.2)
        _add(x, 1.2 + 2.1 * R.random(), np.sin(2 * np.pi * R.uniform(85, 210) * u) * np.exp(-u * 20), R.uniform(.3, .9))
    return FX._norm(np.tanh(1.2 * x)) * _env(len(t), .1, .5)


def hush():
    """The noise goes away: one last drop, wide water."""
    t = _t(2.8)
    x = _noise(len(t), 90, 600) * np.interp(t, (0, 1.2, 2.8), (1, .12, 0)) * .8
    for s in (1.15, 1.9):
        _add(x, s, _blip(620, 1250, .09), .30)
    return FX._norm(x) * _env(len(t), .02, .6)


def gasbelly():
    """A belly fills up: slow round bubbles and a skin that stretches."""
    t = _t(2.4)
    x = .15 * _noise(len(t), 80, 400)
    for _ in range(22):
        _add(x, 2.1 * R.random(), _blip(R.uniform(70, 160), R.uniform(180, 380), R.uniform(.09, .22)), R.uniform(.3, .9))
    f = np.interp(t, (0, 2.4), (150, 290))
    x += .13 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.maximum(0, np.sin(2 * np.pi * 9 * t)) ** 3
    return FX._norm(x) * _env(len(t), .02, .3)


def squeak():
    """A balloon that should not grow any more: one very long squeak."""
    t = _t(2.4)
    f = 520 * 2 ** np.interp(t, (0, .8, 1.3, 2.4), (0, .35, .2, 1.0)) * (1 + .02 * np.sin(2 * np.pi * 11 * t))
    p = 2 * np.pi * np.cumsum(f) / SR
    x = (np.sin(p) + .35 * np.sin(2 * p) + .15 * np.sin(3 * p)) * (.35 + .65 * np.abs(np.sin(2 * np.pi * np.cumsum(np.interp(t, (0, 2.4), (7, 19))) / SR)))
    return FX._norm(FX._lp(x, 2600)) * _env(len(t), .03, .1)


def bigbang():
    """The balloon: a bang that empties the sky, rain of drops, and at once the silence of the deep."""
    t = _t(3.2)
    x = 1.3 * _noise(len(t), 60, 2600) * np.exp(-t * 11) + 1.3 * np.sin(2 * np.pi * np.cumsum(30 + 110 * np.exp(-t * 12)) / SR) * np.exp(-t * 3.2)
    f = np.interp(t, (0, .7), (300, 90))
    x += .5 * np.tanh(2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 6) * (np.sin(2 * np.pi * 31 * t) > 0)
    for _ in range(26):
        _add(x, .5 + 1.5 * R.random(), _blip(R.uniform(400, 800), R.uniform(900, 1500), .05), R.uniform(.05, .2))
    x += .16 * _noise(len(t), 50, 240) * np.interp(t, (.6, 1.4, 3.2), (0, 1, 0))
    return FX._norm(np.tanh(1.1 * x)) * _env(len(t), .001, .8)


def crystals():
    """Minerals grow: fine glass notes, each one sits on the last."""
    x = np.zeros(int(3.0 * SR))
    for i in range(24):
        f = 523.25 * 2 ** ((0, 2, 4, 7, 9, 12, 14, 16, 19, 21)[R.integers(10)] / 12)
        u = _t(.9)
        _add(x, .05 + 2.0 * i / 24 + .05 * R.random(), (np.sin(2 * np.pi * f * u) + .25 * np.sin(2 * np.pi * 2.76 * f * u) * np.exp(-u * 14)) * np.exp(-u * 6), .25 + .5 * i / 24)
    return FX._norm(x) * _env(len(x), .005, .6)


def oldalarm():
    """An alarm clock that waited a hundred and ten million years: rusty, then full of joy."""
    t = _t(2.2)
    k = np.interp(t, (0, .35, 2.2), (.3, 1, 1))
    g = np.abs(np.sin(2 * np.pi * np.cumsum(np.interp(t, (0, .4, 2.2), (6, 13, 13))) / SR)) ** .6
    x = sum(a * np.sin(2 * np.pi * f * t + i) for i, (f, a) in enumerate(((1040, 1), (1310, .8), (1985, .35)))) * g * k + .10 * _noise(len(t), 800, 3000) * g
    return FX._norm(FX._lp(x, 3000)) * _env(len(t), .01, .25)


def poploud():
    """Out of an eye and onto a floor: plop, two landings."""
    x = np.zeros(int(1.2 * SR))
    _add(x, .02, _blip(170, 900, .18), 1.)
    for s, f in ((.50, 60), (.66, 85)):
        u = _t(.35)
        _add(x, s, np.sin(2 * np.pi * np.cumsum(f + 60 * np.exp(-u * 30)) / SR) * np.exp(-u * 14), .9)
    _add(x, .66, _pan(460, 14, .4), .35)
    return FX._norm(x) * _env(len(x), .002, .2)


def slowheart():
    """A small heart: boom-boom, boom-boom... slower... and nothing."""
    x = np.zeros(int(3.2 * SR))
    for s, a in ((.05, 1), (.62, .95), (1.40, .85), (2.45, .7)):
        for d, g in ((0, 1), (.15, .65)):
            u = _t(.3)
            _add(x, s + d, np.sin(2 * np.pi * np.cumsum(48 + 40 * np.exp(-u * 24)) / SR) * np.exp(-u * 15), a * g)
    return FX._norm(x) * _env(len(x), .003, .3)


def croak():
    """A small wood frog says what it has to say, twice."""
    x = np.zeros(int(.9 * SR))
    for s in (.02, .42):
        u = _t(.30)
        g = np.abs(np.sin(2 * np.pi * 21 * u)) ** 2.5 * np.sin(np.pi * u / .30) ** .5
        p = 2 * np.pi * np.cumsum(np.interp(u, (0, .3), (330, 420))) / SR
        _add(x, s, sum(np.sin(k * p) / k for k in (1, 2, 3, 4)) * g, 1.)
    return FX._norm(x) * _env(len(x), .003, .1)


NEW = dict(croak=croak, shovelbite=shovelbite, hardhit=hardhit, panhat=panhat, pansfall=pansfall, panspin=panspin, badhorn=badhorn, fanfare=fanfare, chains=chains, stonebreak=stonebreak, yearsrun=yearsrun, clothfall=clothfall, eyesuck=eyesuck, giantstep=giantstep, bigchew=bigchew,
           hunter=hunter, chase=chase, floodwall=floodwall, hush=hush, gasbelly=gasbelly, squeak=squeak, bigbang=bigbang, crystals=crystals, oldalarm=oldalarm, poploud=poploud, slowheart=slowheart)
FX.FX.update(NEW)


def s01(T):
    w, e = T.w, T.we
    m = [("cut", 0, w(0) - .5)] + moves(T, "LMLMC-LC-L")
    m[1] = ("lift", w(0) - .4, e(0))
    return (m, [("shovelbite", .05, 0), ("hardhit", w(0, 3), -4), ("pebbles", w(0, -1), -8), ("coins", w(1, -1), -7), ("stonebreak", w(2) - .2, -8), ("sting", w(2, -1), -6), ("creep", w(3), -8), ("deephum", w(4), -7), ("sleepbreath", e(4) + .05, 2), ("trumpet", w(5), -9), ("boing", w(5, -1), -6),
                ("lowkey", w(6), -8), ("panhat", e(6) + .1, 0), ("trumpet", w(7), -6), ("clang", w(7, -1), -7)])


def s02(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLC-LC-LML"),
            [("badhorn", .1, 0), ("panhat", w(0) - .1, -9), ("whoosh", w(0, -1), -5), ("spoon", w(1), -4), ("slurp", w(1, -1), -7), ("clang", w(2), -5), ("boing", w(3), -6), ("panhat", w(3, -1), -7), ("creep", w(4, -1), -8), ("lidcreak", w(5), -7), ("snap", e(5) + .1, -4), ("harp", e(5) + .3, -3), ("gems", w(6), -7), ("bells", w(6, -1), -8),
             ("lowkey", w(7), -7), ("snore", w(7, -1), -9), ("fireball", w(8), -8), ("tinybell", w(9), -7), ("sting", w(9, -1), -7), ("creep", w(10), -5), ("panhat", w(10, -1) + .3, -12)])


def s03(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMLMLML"),
            [("chains", .05, 0), ("deephum", w(0), -8), ("groan", w(1), -7), ("tick", w(2), -5), ("stonebreak", e(2) + .1, 2), ("shriek", w(3), -13), ("panhat", w(3, -1), -8), ("sting", w(4), -7), ("chew", w(4, -1), -5), ("tape", w(5, -1), -3), ("unroll", w(6), -5), ("squish", w(6, 2), -6), ("laugh", w(7), -13), ("rails", w(8), -8), ("horn", w(9), -7), ("boing", w(9, -1), -4)])


def s04(T):
    w, e = T.w, T.we
    return (moves(T, "LMLC-LC-LMLML"),
            [("drill", .1, -6), ("drill", w(0, -1), -9), ("tinybell", w(1), -8), ("pebbles", w(1, -1), -7), ("motoroff", w(2), -8), ("timber", w(2, -1), -7), ("tick", w(3), -5), ("yearsrun", e(3) + .05, 1), ("yawn", w(4), -6), ("drill", w(5), -8), ("yearsrun", e(5) + .05, 0), ("yawn", w(6), -7), ("gems", w(7), -6), ("clock", w(7, -1), -6),
             ("lidcreak", w(8), -3), ("groan", w(8, -1), -8), ("harp", w(9), -4), ("stamp", w(9, -1), -5), ("coo", w(10), -8), ("boing", w(10, -1), -5)])


def s05(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMC-C-L"),
            [("clothfall", .05, 0), ("harp", 1.2, -5), ("corn", w(0, -1), -5), ("gems", w(1), -6), ("tinybell", w(1, -1), -7), ("snore", w(2), -8), ("lowkey", w(3), -7), ("waves", w(3, 4), -7), ("sting", w(3, -1), -6), ("bubble", w(4), -5), ("splash", w(5), -5), ("bloop", w(5, -1), -4), ("creep", w(6), -7), ("deephum", w(7), -7), ("tick", w(8), -5), ("tick", w(8, -1), -5),
             ("sting", w(9), -5), ("eyesuck", e(9) + .05, 3), ("scream", w(10), -14)])


def s06(T):
    w, e = T.w, T.we
    return (moves(T, "LMLC-LMLMLMC-L"),
            [("whoosh", .05, -2), ("rewind", .4, -5), ("flump", 1.6, -2), ("birdsong", w(0), -7), ("cricket", w(0, -1), -8), ("harp", w(1), -4), ("gull", w(1, -1), -9), ("wind", w(2, -1), -8), ("rustle", w(3), -5), ("waves", w(3, -1), -7), ("giantstep", e(3) + .1, 2), ("giantstep", e(3) + .95, 4), ("timber", w(4, -1), -7), ("giantstep", w(5, -1), -2), ("trumpet", w(6), -7), ("boing", w(6, -1), -6),
             ("giantstep", w(7), -4), ("sting", w(8, -1), -7), ("chew", w(9, -1), -4), ("badhorn", w(10), -9), ("bigchew", e(10) + .1, 2), ("cloudbonk", w(11, -1), -4)])


def s07(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMLC-LL"),
            [("fanfare", .05, 0), ("clang", w(0, -1), -6), ("panhat", w(1), -7), ("spoon", w(2, -1), -4), ("stamp", w(3), -6), ("stamp", w(3, 2), -6), ("corn", w(3, -1), -6), ("shriek", w(4), -14), ("buzz", w(4, -1), -6), ("twist", w(5), -6), ("tinybell", w(5, -1), -7), ("boing", w(6, -1), -6), ("whoosh", w(7), -4), ("twang", w(7, -1), -5), ("coo", w(8), -8), ("hunter", w(9), -10), ("harp", w(9, -1), -6),
             ("ding", e(9) + .1, -4), ("pansfall", e(9) + .35, 1), ("drip", w(10), -5), ("cheer", w(10, 1), -11), ("till", w(11), -4), ("laugh", w(11, -1), -12)])


def s08(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLC-LC-L"),
            [("cricket", .1, -6), ("squish", .7, -5), ("coo", w(0), -8), ("gems", w(1), -6), ("tinybell", w(1, -1), -7), ("sting", w(2), -7), ("shriek", w(2, -1), -14), ("shutter", w(3, 2), -5), ("shutter", w(3, -1), -5), ("squish", w(4), -4), ("boing", w(4, -1), -6), ("harp", w(5), -5), ("snap", w(5, 3), -4), ("snap", w(5, 5), -5), ("whoosh", e(5) + .1, 1), ("silkbang", e(5) + .4, -8), ("bloop", w(6), -5), ("cricket", w(6, -1), -5),
             ("lowkey", w(7), -5), ("riser", w(7, -1), -9), ("giantstep", e(7) + .15, 3), ("creep", w(8), -5), ("corn", w(8, -1), -5)])


def s09(T):
    w, e = T.w, T.we
    return (moves(T, "MLML-MLMLC-LMLL"),
            [("giantstep", .05, 1), ("giantstep", .85, 3), ("lowkey", w(0), -6), ("hunter", w(0, -1), -7), ("creep", w(1), -6), ("teeth", w(1, -1), -5), ("knock", w(2), -7), ("snip", w(2, -1), -3), ("drip", w(3), -4), ("sniff", e(3) + .05, 1), ("hunter", e(3) + .6, -1), ("panhat", w(4, 1), -9), ("harp", w(4, -1), -7), ("sniff", w(5), -3), ("sniff", w(5, -1), -4), ("coo", w(6), -8), ("pop", w(7), -4), ("sizzle", w(7, -1), -5),
             ("trumpet", w(8), -8), ("chase", e(8) + .05, 2), ("bigcrack", w(9), -6), ("chew", w(9, -1), -3), ("tinybell", w(10), -7), ("whoosh", w(10, -1), -4), ("coo", w(11), -8), ("spoon", w(12), -3), ("gems", w(12, -1), -5)])


def s10(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMLMLMLMC"),
            [("pebbles", .05, -4), ("drywind", .4, -6), ("coo", w(0), -8), ("eruption", w(1), -13), ("sizzle", w(1, 1), -7), ("pop", w(1, -1), -4), ("birdsong", w(1, -1) + .2, -8), ("deskbell", w(2), -2), ("sniff", e(2) + .1, 0), ("buzz", e(2) + .7, -7), ("bigchew", e(2) + 1.0, -2), ("quill", w(3), -6), ("ding", w(3, -1), -4), ("till", w(4, -1), -4), ("squish", w(5), -5), ("bong", w(5, -1), -7),
             ("sting", w(6), -7), ("burp", w(6, -1), -4), ("rustle", w(7), -5), ("pebbles", w(7, 4), -4), ("gurgle", w(8), -5), ("laugh", w(8, -1), -12), ("cricket", w(9), -6), ("harp", w(9, -1), -4), ("lonely", w(10, 2), -9), ("heart", w(11), -5)])


def s11(T):
    w, e = T.w, T.we
    return (moves(T, "MLC-C-LMC-MLC"),
            [("thunder", .05, -5), ("rainfall", .5, -9), ("gurgle", w(0, -1), -6), ("thunder", w(1), -5), ("rainfall", w(1, 1), -6), ("badhorn", w(2), -8), ("wind", w(3), -6), ("rainfall", w(3, -1), -5), ("floodwall", e(3) + .02, 3), ("splash", w(4), -4), ("flood", w(4, -1), -6), ("lowkey", w(5), -7), ("flood", w(5, -1), -7), ("splash", w(6), -4), ("flood", w(6, -1), -5), ("hush", e(6) + .4, 0), ("drip", w(7), -5), ("drip", w(7, -1), -5),
             ("harp", w(8, -1), -4), ("sleepbreath", e(8) + .05, 2), ("lullaby", w(9), -6)])


def s12(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMLMLMLMC-C-L"),
            [("waves", .05, -2), ("gull", .7, -6), ("coo", w(0), -8), ("sting", w(1), -7), ("waves", w(1, -1), -6), ("boing", w(2, -1), -5), ("gasbelly", w(3), -2), ("squeak", w(3, -1), -9), ("fardting", w(4), -7), ("boing", w(4, -1), -6), ("wind", w(5, 1), -6), ("flop", w(5, -1), -5), ("tick", w(6), -4), ("tick", w(6, 1), -4), ("gurgle", w(6, -1), -5), ("lidcreak", w(7, -1), -4),
             ("yawn", w(8), -7), ("gasbelly", w(9), -5), ("lidcreak", w(9, -1), -5), ("creep", w(10), -5), ("squeak", e(10) + .05, 0), ("tick", w(11), -4), ("spoon", e(11) + .3, -2), ("ding", e(11) + .8, -2), ("scream", w(12), -14), ("riser", w(12, -1), -4)])


def s13(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-LMLMLL"),
            [("bigbang", .02, 5), ("bubble", w(0), -6), ("ring", w(0, -1), -10), ("flump", w(1), -1), ("squish", w(1, -1), -4), ("slide", w(2), -7), ("lullaby", w(2, -1), -9), ("tinybell", w(3), -7), ("bubble", w(3, -1), -6), ("coo", w(4), -8), ("crystals", e(4) + .05, 2), ("crystals", w(5), -7), ("stamp", w(5, -1), -4), ("doorknock", w(6, 3), -5), ("thud", w(6, -1), -5), ("till", w(7), -6), ("drip", w(7, 1), -4), ("pop", w(7, 3), -4), ("waves", w(7, 5), -8), ("squish", w(7, -1), -4),
             ("snore", w(8), -7), ("boing", w(9, -1), -5), ("reels", w(10), -5), ("oldalarm", w(10, -1), -13)])


def s14(T):
    w, e = T.w, T.we
    return (moves(T, "LMC-LMLMLC-L"),
            [("clock", .05, -4), ("wind", .5, -6), ("waves", w(0, 2), -4), ("groan", w(0, -1), -7), ("tinybell", w(1), -7), ("whistle", w(1, -1), -10), ("lowkey", w(2), -6), ("whoosh", w(2, 1), -4), ("fireball", w(2, 5), -9), ("snore", w(2, -1), -6), ("boom", e(2) + .15, 2), ("pebbles", e(2) + 1.0, -5), ("corn", w(3), -6), ("snore", w(3, -1), -5), ("icegrow", w(4), -4), ("drip", w(4, 3), -4), ("shovelbite", w(4, -1), -1),
             ("shriek", w(5), -12), ("brakes", w(5, -1), -6), ("creep", w(6), -7), ("gems", w(6, -1), -8), ("sting", w(7), -5), ("lonely", w(8), -9), ("pebbles", w(8, -1), -6), ("oldalarm", e(8) + .1, -1), ("birdsong", w(9), -7), ("harp", w(9, -1), -5)])


def s15(T):
    w, e = T.w, T.we
    return (moves(T, "LMLMC-MLMLMLL"),
            [("poploud", .05, 0), ("clock", 1.1, -6), ("sleepbreath", w(0, 1), -6), ("aurora", w(1), -4), ("stamp", w(1, 2), -6), ("birdsong", w(1, -1), -6), ("spoon", w(2), -5), ("coo", w(3), -8), ("march", w(4), -6), ("panhat", w(4, -1), -7), ("panspin", e(4) + .25, 3), ("creep", w(5), -6), ("lidcreak", w(5, -1), -9), ("boing", w(6), -7), ("tick", w(6, -1), -5), ("harp", w(7), -6), ("coins", w(7, -1), -5), ("cheer", w(8), -9), ("snore", w(8, -1), -6),
             ("wind", w(9), -5), ("croak", w(9, 3), -4), ("slowheart", w(9, 4), 1), ("lonely", w(10), -9), ("dig", w(10, -1), -4), ("birdsong", w(11, 1), -4), ("riser", w(11, -1) - .6, -9), ("boing", w(11, -1), -1), ("cloudbonk", w(11, -1) + .65, -2)])


SCENES = {f"D{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
