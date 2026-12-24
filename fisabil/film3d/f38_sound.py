"""Story sounds of film 38, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

The smallest boxer in the sea: a gong heard through water, a house full of bubbles, a crab at a projector, a tape that runs backwards, a rope that creaks over brass wheels, a latch, an arrow that
is a robot, a castle that is knocked at four hundred times, a blow that comes twice, a pane that gives way at night, stairs of threads, a school buzzer, polite knights, a suit that is stepped out
of, a heart in a doorway, a crowd that holds its breath, a rumble no one can place, a light that turns, a lullaby on shells, a hundred tiny pops and a belt of gold.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 37."""
import numpy as np
import sfx as FX
import f37_sound                                                   # registers the sounds of films 5 to 37 as well
from f32_sound import _noise, _add, _blip, _t, _wood, _z, _hit, _ping, moves, _creak, _boom
from f36_sound import _tone

SR = FX.SR
R = np.random.default_rng(38000)
sin, pi = np.sin, np.pi


def _bub(x, n, t0, t1, a=.3, f=(170, 520)):
    """n bubbles between t0 and t1."""
    for _ in range(n):
        q = R.uniform(*f)
        _add(x, R.uniform(t0, t1), _blip(q, q * R.uniform(1.5, 2.2), R.uniform(.05, .11)), a * R.uniform(.3, 1))


def watergong():
    """A gong under water: soft edge, slow waves, a few bubbles from its rim."""
    d = 3.6
    u = _t(d)
    x = sum(a * sin(2 * pi * f * u + p) * np.exp(-u * k) for f, a, k, p in ((98, 1, 1.0, 0), (147.5, .6, 1.3, 1), (196.8, .45, 1.7, 2), (262, .25, 2.4, .5), (331, .15, 3.2, 1.7)))
    x = x * (.8 + .2 * sin(2 * pi * 2.6 * u)) * np.minimum(1, u / .012)
    _add(x, 0, _boom(62, .6, 7), .6)
    _bub(x, 9, .3, 2.6, .12)
    return FX._norm(x)


def fishcrowd():
    """A colosseum of fish: hundreds of bubbles and small round mouths that swell and fall."""
    d = 3.4
    u = _t(d)
    env = np.interp(u, (0, .5, 1.6, d), (.15, 1, .75, 0))
    x = _noise(len(u), 160, 650) * env * .35
    for _ in range(150):
        f = R.uniform(150, 480)
        s = 3.1 * R.random()
        _add(x, s, _blip(f, f * R.uniform(1.2, 1.9), R.uniform(.05, .13)), .32 * R.random() * np.interp(s, (0, .5, 1.6, 3.4), (.3, 1, .8, .1)))
    return FX._norm(x)


def crowdroar():
    """They all leap: a rising wave of bubbles over a deep drum roll of tails."""
    d = 3.8
    u = _t(d)
    x = _noise(len(u), 120, 900) * np.interp(u, (0, .25, 1.5, d), (0, 1, .7, 0)) * .5
    for i in range(24):
        _add(x, .05 + .12 * i, _boom(R.uniform(70, 110), .25, 13), .4 * (1 - i / 30))
    _bub(x, 170, 0, 3.2, .4, (180, 760))
    return FX._norm(x)


def breathheld():
    """The whole reef draws one breath... and keeps it."""
    d = 2.4
    u = _t(d)
    x = _noise(len(u), 200, 900) * np.interp(u, (0, 1.1, 1.25, d), (0, 1, 0, 0)) ** 1.5 * .8
    x += .10 * sin(2 * pi * 60 * u) * np.interp(u, (0, 1.2, 1.8, d), (0, 0, 1, 0))
    return FX._norm(x)


def shellknock():
    """A claw on a shell door: tk tk tk, hollow, the room behind answers."""
    x = _z(1.5)
    for i in range(3):
        _add(x, .03 + .26 * i, _wood(.09), 1.)
        _add(x, .03 + .26 * i, _ping(410 - 20 * i, .22, 18, (1, .5, .2)), .5)
        _add(x, .13 + .26 * i, _boom(130, .25, 14), .22)
    return FX._norm(x)


def punchpop():
    """The punch itself: no swing, only a dot, a thump and a tail of pearls."""
    x = _z(1.1)
    _add(x, .01, _hit(.05, 260, 2100, 70), .9)
    _add(x, .012, _boom(74, .4, 10), 1.)
    _bub(x, 12, .04, .7, .28)
    return FX._norm(x)


def doublehit():
    """One blow... and its echo that is a second blow: the bubble."""
    x = _z(1.7)
    _add(x, .01, _boom(78, .4, 10), 1.)
    _add(x, .01, _hit(.05, 260, 1900, 70), .7)
    _add(x, .42, _hit(.04, 300, 2400, 80), 1.)
    _add(x, .42, _ping(196, .9, 5, (1, .6, .35, .2)), .7)
    return FX._norm(x)


def shipcinema():
    """A projector in a wreck: a claw turns, film ticks through, the hull hums."""
    d = 3.4
    u = _t(d)
    x = .12 * sin(2 * pi * 55 * u) * np.interp(u, (0, .4, d - .5, d), (0, 1, 1, 0))
    for i in range(int(d * 13)):
        _add(x, i / 13 + .01 * R.random(), _wood(.03), .35 if i % 4 else .7)
    x += _noise(len(u), 200, 700) * .06 * np.interp(u, (0, .4, d - .5, d), (0, 1, 1, 0))
    return FX._norm(x)


def tapeback():
    """The tape runs back, faster, faster: a squeezed voice in reverse, then clack."""
    d = 1.6
    u = _t(d)
    f = np.interp(u, (0, 1.2, d), (240, 760, 760))
    x = sin(2 * pi * np.cumsum(f) / SR) * (.5 + .5 * sin(2 * pi * np.cumsum(np.interp(u, (0, 1.2), (9, 26))) / SR)) * np.interp(u, (0, .1, 1.2, 1.26, d), (0, .6, .8, 0, 0))
    _add(x, 1.28, _wood(.12), 1.)
    return FX._norm(x)


def slowtime():
    """Time is braked: a tone and its ticks sink until almost nothing moves."""
    d = 3.2
    u = _t(d)
    f = np.interp(u, (0, d), (330, 62))
    x = .5 * sin(2 * pi * np.cumsum(f) / SR) * np.interp(u, (0, .1, 2.6, d), (0, 1, .7, 0))
    s, g = .02, .09
    while s < d - .3:
        _add(x, s, _wood(.08), .8)
        g *= 1.28
        s += g
    return FX._norm(x)


def snailyawn():
    """An old camera yawns: a big slow mouth, a lid that sinks."""
    d = 2.0
    u = _t(d)
    f = np.interp(u, (0, .6, 1.4, d), (150, 260, 170, 110))
    x = (sin(2 * pi * np.cumsum(f) / SR) + .4 * sin(4 * pi * np.cumsum(f) / SR)) * np.interp(u, (0, .4, 1.3, d), (0, .8, .6, 0))
    _add(x, 1.62, _wood(.12), .6)
    return FX._norm(x)


def fistmiss():
    """Something small and very fast goes by; sand lifts after it."""
    d = 1.5
    u = _t(d)
    x = _noise(len(u), 160, 1700) * np.exp(-((u - .32) / .075) ** 2) * 1.2
    x += _noise(len(u), 200, 900) * np.interp(u, (0, .34, .5, d), (0, 0, .4, 0))
    _bub(x, 14, .35, 1.2, .2)
    return FX._norm(x)


def ropewind():
    """A thick rope is wound over a brass wheel: creak by creak, tighter."""
    d = 3.0
    x = _creak(d, 88, 190, 5, 13) * .7
    for i in range(9):
        _add(x, .1 + .31 * i, _ping(300 + 22 * i, .12, 30, (1, .3)), .35)
        _add(x, .1 + .31 * i, _wood(.05), .5)
    return FX._norm(x)


def latchclack():
    """The latch falls into its place: as big as a door."""
    x = _z(1.1)
    _add(x, .02, _wood(.16), 1.)
    _add(x, .02, _boom(96, .4, 10), .9)
    _add(x, .15, _wood(.07), .55)
    _add(x, .02, _ping(247, .7, 7, (1, .4, .2)), .35)
    return FX._norm(x)


def ropehum():
    """A rope under full load: one low string that trembles and climbs a little."""
    d = 3.0
    u = _t(d)
    f = 82 * (1 + .10 * u / d) * (1 + .01 * sin(2 * pi * 7 * u))
    p = 2 * pi * np.cumsum(f) / SR
    x = (sin(p) + .45 * sin(2 * p) + .25 * sin(3 * p) + .12 * sin(5 * p)) * (.7 + .3 * sin(2 * pi * 9 * u)) * np.interp(u, (0, .3, d - .1, d), (0, .5, 1, 0))
    return FX._norm(x)


def letfly():
    """Click. The rope lets go: a deep twang, a whoosh, somebody small gets smaller."""
    d = 2.6
    u = _t(d)
    x = _z(d)
    _add(x, .02, _wood(.05), .7)
    v = _t(1.2)
    _add(x, .10, sin(2 * pi * np.cumsum(92 * (1 + .25 * np.exp(-9 * v))) / SR) * np.exp(-3.5 * v) * (.7 + .3 * sin(2 * pi * 23 * v)), 1.)
    x += _noise(len(u), 200, 1600) * np.exp(-((u - .30) / .13) ** 2) * .8
    f = np.interp(u, (.35, 2.4), (900, 240))
    x += .22 * sin(2 * pi * np.cumsum(f) / SR) * np.interp(u, (0, .35, .6, 2.4, d), (0, 0, 1, .15, 0))
    return FX._norm(x)


def sandstick():
    """Head first into the sand: fup. A wheel goes on turning in the water."""
    x = _z(2.0)
    _add(x, .02, _boom(84, .3, 12), 1.)
    _add(x, .02, _noise(int(SR * .3), 180, 900) * np.linspace(1, 0, int(SR * .3)), .7)
    for i in range(12):
        _add(x, .35 + .10 * i + .004 * i * i, _wood(.03), .4 * .9 ** i)
    return FX._norm(x)


def castleknock():
    """Seven knocks at a gate of stone, the last one gives."""
    x = _z(2.4)
    for i in range(7):
        _add(x, .02 + .25 * i, _wood(.11), .8)
        _add(x, .02 + .25 * i, _boom(118 - 5 * i, .22, 15), .7)
    _add(x, 1.72, _hit(.12, 180, 1400, 26), .7)
    return FX._norm(x)


def knockstorm():
    """Hundreds of knocks in one breath: a woodpecker in a cathedral."""
    x = _z(3.2)
    s, g = 0., .16
    while s < 2.9:
        _add(x, s, _wood(.06), .55 + .35 * R.random())
        if R.random() < .3:
            _add(x, s, _boom(110, .16, 18), .4)
        g = max(.036, g * .955)
        s += g
    return FX._norm(x)


def countwheel():
    """Wooden number plates fall over one another; ding at the full hundred."""
    x = _z(2.0)
    for i in range(20):
        _add(x, .02 + .075 * i, _wood(.04), .5 + .2 * (i % 4 == 0))
    _add(x, 1.55, _ping(523, .4, 9, (1, .3, .1)), .55)
    return FX._norm(x)


def gatefall():
    """The castle gate comes down like a drawbridge; stones roll after it."""
    x = _z(3.0)
    _add(x, .0, _creak(.9, 70, 120, 4, 11), .6)
    _add(x, .92, _boom(52, 1.0, 5), 1.)
    _add(x, .92, _wood(.2), .9)
    for i in range(16):
        _add(x, 1.0 + 1.7 * R.random() ** 1.4, _hit(.05, 180, 1100, 60), R.uniform(.1, .45))
    return FX._norm(x)


def bubbleborn():
    """A bubble opens like a held chord... stops... falls in on itself: tock, and a small sun rings."""
    d = 3.2
    u = _t(d)
    f = np.interp(u, (0, 1.5, 2.0, 2.2), (90, 210, 210, 480))
    p = 2 * pi * np.cumsum(f) / SR
    x = (sin(p) + .5 * sin(1.5 * p) + .3 * sin(2 * p)) * np.interp(u, (0, 1.2, 1.9, 2.19, 2.2, d), (0, .55, .5, .8, 0, 0))
    _add(x, 2.2, _hit(.05, 300, 2500, 70), 1.)
    _add(x, 2.2, _boom(70, .7, 7), .9)
    for i, q in enumerate((392, 523, 659, 784)):
        _add(x, 2.24 + .03 * i, _ping(q, .85, 5, (1, .3, .1)), .28)
    return FX._norm(x)


def panebreak():
    """Night in a parlour: tick, tock... a crack; it runs; the whole tank walks out into the room."""
    d = 3.8
    u = _t(d)
    x = _z(d)
    for i in range(2):
        _add(x, .02 + .4 * i, _wood(.05), .35)
    _add(x, .82, _hit(.05, 300, 2200, 70), .9)
    for i in range(10):
        _add(x, .95 + .06 * i, _ping(R.uniform(500, 1300), .25, 16, (1, .4, .15)), .3)
    x += _noise(len(u), 110, 900) * np.interp(u, (0, 1.5, 1.75, 2.6, d), (0, 0, 1, .6, 0)) * .8
    _add(x, 1.6, _boom(50, 1.1, 4), 1.)
    for i in range(14):
        _add(x, 1.6 + 1.2 * R.random(), _ping(R.uniform(450, 1400), .3, 13, (1, .4, .15)), .22)
    return FX._norm(x)


def lakehouse():
    """Morning in a flooded house: small waves at the wallpaper, a slipper knocks at a chair."""
    d = 3.4
    u = _t(d)
    x = _noise(len(u), 150, 700) * (.35 + .35 * sin(2 * pi * .7 * u) ** 2) * np.interp(u, (0, .3, d - .5, d), (0, .6, .6, 0))
    for s in (.5, 1.35, 2.3):
        _add(x, s, _wood(.12), .5)
    _bub(x, 14, .1, 3.1, .25)
    return FX._norm(x)


def glovepeel():
    """A glove is opened like a tin: a slow brass key, then a lid that turns by itself."""
    x = _z(2.4)
    _add(x, .0, _creak(1.3, 150, 230, 8, 16), .5)
    for i, f in enumerate((262, 330, 392)):
        _add(x, 1.4 + .14 * i, _ping(f, .6, 7, (1, .3, .1)), .6)
    _add(x, 1.35, _noise(int(SR * .6), 200, 800) * np.sin(np.linspace(0, pi, int(SR * .6))), .3)
    return FX._norm(x)


def twiststairs():
    """Round and round, up a staircase of threads: every step a tone, every turn a little higher."""
    x = _z(3.0)
    sc = (196, 220, 247, 294, 330)
    for i in range(20):
        f = sc[i % 5] * 2 ** (i // 5 / 2)
        _add(x, .02 + .14 * i, _ping(f, .3, 14, (1, .35, .1)), .5)
        _add(x, .02 + .14 * i, _wood(.04), .3)
    return FX._norm(x)


def wavemaze():
    """A wild wave runs into a labyrinth: big, less, a sigh, asleep."""
    d = 3.0
    u = _t(d)
    x = _z(d)
    for i in range(7):
        s = .02 + .38 * i
        v = _t(.6)
        _add(x, s, sin(2 * pi * np.cumsum(np.interp(v, (0, .6), (190 - 16 * i, 110 - 6 * i))) / SR) * np.sin(np.linspace(0, pi, len(v))), .62 ** i)
        _add(x, s, _noise(len(v), 180, 900) * np.sin(np.linspace(0, pi, len(v))), .5 * .5 ** i)
    return FX._norm(x)


def schoolbuzz():
    """The buzzer of an old exam hall: wrong... and the pencil rolls away."""
    d = 1.8
    u = _t(d)
    p = 2 * pi * 116 * u
    x = FX._lp(np.tanh(2 * sin(p)) * np.interp(u, (0, .02, .62, .66, d), (0, .6, .6, 0, 0)), 900)
    for i in range(9):
        _add(x, .8 + .07 * i + .004 * i * i, _wood(.03), .4 * .88 ** i)
    return FX._norm(x)


def lampgates():
    """Twelve little gates light one after the other: a scale of round glass."""
    x = _z(2.4)
    for i, n in enumerate((0, 2, 4, 5, 7, 9, 11, 12, 14, 16, 17, 19)):
        _add(x, .02 + .13 * i, _ping(262 * 2 ** (n / 12), .55, 8, (1, .25, .08)), .5)
    return FX._norm(x)


def knighthorn():
    """Two small horns of shell call to a very polite tournament."""
    x = _z(2.4)
    for s, f, d in ((.02, 196, .28), (.32, 262, .28), (.62, 330, .28), (.92, 392, .8)):
        for k in (1, 1.5):
            y = _tone(f * k, d, .03, .12, .006)
            _add(x, s, y, .5 / k)
            _add(x, s, _tone(2 * f * k, d, .03, .12, .006), .16 / k)
    return FX._norm(x)


def tailclack():
    """A glove on a tail of armour: tock... your turn, please... tock."""
    x = _z(1.7)
    for s, f in ((.03, 168), (.95, 140)):
        _add(x, s, _wood(.13), 1.)
        _add(x, s, _boom(f, .2, 16), .7)
        _add(x, s + .02, _ping(f * 2.2, .18, 20, (1, .4)), .3)
    return FX._norm(x)


def suitstep():
    """He steps backwards out of his suit: a seam, a squeeze, a soft plop."""
    x = _z(2.2)
    _add(x, .0, _creak(1.1, 130, 260, 10, 24), .4)
    n = int(SR * .7)
    _add(x, .55, _noise(n, 160, 700) * np.sin(np.linspace(0, pi, n)), .5)
    _add(x, 1.35, _blip(130, 420, .13), 1.)
    _bub(x, 8, 1.4, 2.0, .25)
    return FX._norm(x)


def doughpress():
    """A finger goes into dough: mff... and the dough stays as it is."""
    x = _z(1.1)
    _add(x, .02, _blip(210, 95, .28), .9)
    n = int(SR * .35)
    _add(x, .02, _noise(n, 110, 500) * np.sin(np.linspace(0, pi, n)), .5)
    return FX._norm(x)


def pillowpunch():
    """The hardest fist of the reef, tonight: pfff."""
    d = .9
    u = _t(d)
    x = _noise(len(u), 160, 1100) * np.exp(-7 * u) * np.minimum(1, u / .03) * .8
    _add(x, .02, _blip(170, 110, .18), .7)
    return FX._norm(x)


def giantsteps():
    """Three steps of someone twice your size; the sand jumps."""
    x = _z(3.0)
    for i in range(3):
        _add(x, .02 + .9 * i, _boom(44, .75, 6), 1.)
        _add(x, .04 + .9 * i, _noise(int(SR * .35), 170, 800) * np.linspace(1, 0, int(SR * .35)) ** 2, .35)
    return FX._norm(x)


def doorheart():
    """A small heart in a doorway: fast, it tries to be quiet."""
    x = _z(3.0)
    for i in range(7):
        _add(x, .02 + .41 * i, _boom(66, .18, 20), 1.)
        _add(x, .15 + .41 * i, _boom(58, .16, 22), .6)
    return FX._norm(x)


def tiptoeoff():
    """The giant tiptoes home: plucked low steps, going away."""
    x = _z(3.0)
    for i, f in enumerate((131, 123, 117, 110, 104, 98, 92, 87)):
        _add(x, .02 + .34 * i, _ping(f * 2, .26, 14, (1, .5, .25, .1)), .9 * .84 ** i)
    return FX._norm(x)


def burrowhum():
    """A relative in his hole: a hum so deep that one feels it: three times."""
    d = 3.4
    u = _t(d)
    f = 48 * (1 + .03 * sin(2 * pi * 5 * u))
    p = 2 * pi * np.cumsum(f) / SR
    e = np.clip(sin(2 * pi * u / 1.13 - .3), 0, 1) ** .6
    x = (sin(p) + .7 * sin(2 * p) + .5 * sin(3 * p) + .25 * sin(4 * p)) * (.65 + .35 * sin(2 * pi * 21 * u)) * e
    for i in range(24):
        _add(x, 3 * R.random(), _hit(.02, 300, 1200, 120), R.uniform(.03, .12))
    return FX._norm(x)


def screwlight():
    """A light that turns while it goes: a glass tone that circles round your head."""
    d = 3.6
    u = _t(d)
    x = _z(d)
    for i, (f, a) in enumerate(((294, .5), (440, .35), (587, .25))):
        x += a * sin(2 * pi * f * u + 1.2 * sin(2 * pi * .9 * u + i)) * (.55 + .45 * sin(2 * pi * (1.8 + .2 * i) * u + 2 * i))
    x *= np.interp(u, (0, .6, 2.6, d), (0, .8, .7, 0))
    return FX._norm(x)


def shelllullaby():
    """A lullaby on small shells in a warm round room."""
    x = _z(4.4)
    for i, (s, f) in enumerate(((0, 392), (.5, 330), (1.0, 294), (1.5, 330), (2.0, 262), (2.75, 294), (3.25, 262), (3.6, 196))):
        _add(x, .02 + s, _ping(f, .8, 5, (1, .3, .12, .05)), .65)
        if i % 2 == 0:
            _add(x, .02 + s, _tone(f / 2, .6, .06, .3, .004), .25)
    return FX._norm(x)


def hatchpops():
    """A hundred of them are born: pip, pip, pippippip, like corn in water."""
    x = _z(3.0)
    for i in range(100):
        f = R.uniform(420, 980)
        _add(x, 2.8 * R.beta(2.2, 2.), _blip(f, f * 1.5, .035), R.uniform(.2, .8))
    return FX._norm(x)


def tinygym():
    """A gym for beginners of nine days: a rope that skips, a peppercorn that swings, a gong like a pin."""
    x = _z(3.2)
    _add(x, .02, _ping(988, .8, 6, (1, .4, .2)), .5)
    for i in range(12):
        _add(x, .35 + .23 * i, _hit(.02, 500, 2000, 130), .45)
        if i % 2:
            _add(x, .45 + .23 * i, _wood(.035), .55)
    return FX._norm(x)


def noseping():
    """One of the babies hits: a very small, very exact ping; then the spring in a neck."""
    x = _z(1.7)
    _add(x, .01, _hit(.03, 400, 2400, 110), .8)
    _add(x, .01, _ping(880, .3, 14, (1, .4)), .5)
    v = _t(1.4)
    _add(x, .08, sin(2 * pi * np.cumsum(190 + 70 * sin(2 * pi * 8.5 * v) * np.exp(-2 * v)) / SR) * np.exp(-2.6 * v), .7)
    return FX._norm(x)


def stonealbum():
    """Pages of stone: four hundred million years are turned over."""
    d = 3.2
    x = _z(d)
    for i in range(4):
        n = int(SR * .5)
        _add(x, .02 + .78 * i, _noise(n, 90, 480) * np.sin(np.linspace(0, pi, n)), .7)
        _add(x, .48 + .78 * i, _boom(74 - 6 * i, .4, 10), .8)
    return FX._norm(x)


def longneck():
    """A neck comes down from very high: a slow low horn, that asks... and thinks better of it."""
    d = 3.0
    u = _t(d)
    f = np.interp(u, (0, 1.2, 1.7, d), (150, 92, 104, 175))
    p = 2 * pi * np.cumsum(f * (1 + .008 * sin(2 * pi * 5 * u))) / SR
    x = (sin(p) + .5 * sin(2 * p) + .3 * sin(3 * p)) * np.interp(u, (0, .3, 1.3, 1.5, 1.7, d), (0, .8, .8, .2, .7, 0))
    return FX._norm(x)


def hardening():
    """Colour runs through his suit and it sets: from soft to hard, plate by plate."""
    x = _z(2.8)
    for i in range(13):
        _add(x, .02 + .19 * i, _ping(196 * 2 ** (i / 9), .22, 12 + i, (1, .35, .15)), .5)
        _add(x, .02 + .19 * i, _wood(.10 - .005 * i), .2 + .05 * i)
    return FX._norm(x)


def melonbang():
    """A melon in the ring: tock, and then it is everywhere."""
    x = _z(1.8)
    _add(x, .01, _boom(82, .4, 10), 1.)
    _add(x, .01, _hit(.07, 200, 1500, 40), .8)
    n = int(SR * .5)
    _add(x, .06, _noise(n, 200, 1100) * np.exp(-8 * np.linspace(0, 1, n)), .7)
    for i in range(16):
        _add(x, .25 + 1.1 * R.random(), _blip(R.uniform(240, 520), 180, .05), R.uniform(.1, .35))
    return FX._norm(x)


def goldbelt():
    """The belt is lifted: brass plates, a warm chord that opens."""
    x = _z(3.2)
    for i in range(5):
        _add(x, .02 + .13 * i, _ping(R.uniform(520, 760), .3, 14, (1, .5, .2)), .3)
    for i, f in enumerate((196, 247, 294, 392)):
        _add(x, .55 + .10 * i, _tone(f, 2.2 - .1 * i, .25, .9, .004), .4)
    return FX._norm(x)


def lenscrack():
    """A stare too long: a very small crick in the glass between us and them; it runs on a little."""
    x = _z(1.9)
    for s, a in ((.02, 1.), (.55, .6), (.85, .7), (1.0, .5), (1.12, .6), (1.3, .35)):
        _add(x, s, _hit(.025, 500, 2500, 120), a)
        _add(x, s, _ping(R.uniform(900, 1700), .2, 18, (1, .4)), .35 * a)
    return FX._norm(x)


def seadrain():
    """The sea runs out of the picture like a bath; what remains is wind over still water."""
    d = 3.8
    u = _t(d)
    x = _noise(len(u), 130, 800) * np.interp(u, (0, .3, 1.4, 1.9, d), (0, .8, .6, .1, 0))
    f = np.interp(u, (0, 1.7, d), (220, 95, 95))
    x += .4 * sin(2 * pi * np.cumsum(f) / SR) * (.5 + .5 * sin(2 * pi * np.interp(u, (0, 1.7), (6, 15)) * u)) * np.interp(u, (0, .3, 1.7, 1.9, d), (0, .6, .8, 0, 0))
    x += _noise(len(u), 180, 520) * np.interp(u, (0, 1.8, 2.8, d), (0, 0, .5, 0))
    return FX._norm(x)


def lakeswirl():
    """A lake runs down a hole: round and round, deeper every turn, a gulp at the end of each."""
    d = 3.6
    u = _t(d)
    ph = 2 * pi * (.9 * u + .16 * u ** 2)
    x = _noise(len(u), 120, 760) * (.55 + .45 * sin(ph)) * np.interp(u, (0, .5, d - .5, d), (0, 1, 1, 0)) * .7
    x += .35 * sin(2 * pi * np.cumsum(105 + 26 * sin(ph) - 8 * u) / SR) * np.interp(u, (0, .6, d - .4, d), (0, .8, 1, 0))
    for s in (.95, 1.85, 2.6, 3.15):
        _add(x, s, _blip(105, 190, .16), .8)
    return FX._norm(x)


NEW = {f.__name__: f for f in (watergong, fishcrowd, crowdroar, breathheld, shellknock, punchpop, doublehit, shipcinema, tapeback, slowtime, snailyawn, fistmiss, ropewind, latchclack, ropehum, letfly,
                               sandstick, castleknock, knockstorm, countwheel, gatefall, bubbleborn, panebreak, lakehouse, glovepeel, twiststairs, wavemaze, schoolbuzz, lampgates, knighthorn, tailclack,
                               suitstep, doughpress, pillowpunch, giantsteps, doorheart, tiptoeoff, burrowhum, screwlight, shelllullaby, hatchpops, tinygym, noseping, stonealbum, longneck, hardening,
                               melonbang, goldbelt, lenscrack, seadrain, lakeswirl)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMC-MLLML"),
            [("fishcrowd", .05, -5), ("watergong", w(0, -1) - .2, -3), ("shadowsteps", w(1), -9), ("shellknock", w(2) + .1, 0), ("shellknock", w(2, -1) + .1, -3), ("punchglass", w(3, -1) - 1.0, -2), ("giantsteps", w(4) - .1, -3),
             ("tapslap", w(5, -1), -6), ("boing", w(6), -8), ("tinybell", w(6, -1), -8), ("goldswell", w(7) - .1, -8), ("squeak", w(7, -1), -8), ("creep", w(8), -8)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LMLMLML"),
            [("bubblehall", .03, -8), ("shipcinema", g(0, .5), -4), ("shipcinema", w(1) - .1, -8), ("punchpop", w(2), 0), ("squeak", w(2, -1), -9), ("punchpop", g(3, .75), -1), ("shipcinema", w(4), -8), ("tapeback", g(4, .45), -4),
             ("tape", w(4, -1), -7), ("snailyawn", w(5, 1), -3), ("slowtime", w(6) + .1, -2), ("fanfare", w(7, 2), -10), ("wetumbrella", w(8), -9), ("punchpop", w(8, -1), -4), ("fistmiss", w(9) - .1, 0), ("fistmiss", w(9, -1) - .3, -4)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-MC-LL"),
            [("tapslap", .1, -8), ("squeak", w(0, -1), -9), ("groan", w(1), -8), ("punchpop", w(1, -1) - .2, -4), ("refwhistle", w(2) - .1, -8), ("ropewind", w(3) - .1, -5), ("lidcreak", w(4), -5), ("chairfall", w(4, -1), -6),
             ("ropewind", w(5) - .1, 0), ("latchclack", w(5, -1) - .1, 1), ("ropehum", w(6) - .1, -4), ("letfly", w(7, 1) - .1, 2), ("sandstick", w(8) - .15, 0), ("boing", w(8, -1), -8), ("goldswell", w(9, -1) - .3, -8)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLC-LMMLC-"),
            [("creep", .05, -8), ("goldswell", w(1) - .1, -7), ("tentflap", w(2) - .1, -7), ("castleknock", g(2, .4), -4), ("castleknock", w(3) - .1, 0), ("tick", w(4), -9), ("flop", w(4, -1), -8), ("knockstorm", w(5) - .1, -1),
             ("countwheel", w(5, -1) - .6, -4), ("slowtime", w(6) - .1, -9), ("croak", w(6, -1), -8), ("taptap", w(7), -7), ("tinybell", w(7, -1), -7), ("unroll", w(8) - .1, -6), ("stamp", w(8, -1), -5), ("gatefall", w(9) - .1, 1)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-LMLM"),
            [("doublehit", .05, 1), ("squeak", w(0, -1), -9), ("honeyglass", w(1), -9), ("doublehit", w(1, -1) - .2, -3), ("shadowsteps", w(2), -8), ("sniff", w(2, -1), -9), ("bubbleborn", w(3) + .3, -5), ("teakettle", w(4, 1), -10),
             ("bubbleborn", w(5) + .1, 1), ("goldswell", w(6, 1) - .1, -8), ("sizzle", w(7), -9), ("ringbell", w(7, 1), -9), ("lampson", w(7, 2), -8), ("fistmiss", w(8), -4), ("doublehit", w(9) + .1, -2), ("flop", w(9, -1), -6)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-LLML"),
            [("paper", .05, -5), ("wetumbrella", g(0, .6), -10), ("bubblehall", w(1) - .1, -8), ("honeyglass", w(2), -8), ("taptap", w(2, -1), -7), ("chew", w(3, -1), -7), ("tapezip", w(4, -1) - .1, -6), ("tock", w(5) - .1, -7),
             ("panebreak", w(5, 2) - .9, 2), ("squeak", w(6), -8), ("flop", w(6, -1), -8), ("lakehouse", w(7) - .1, 0), ("oars", w(8) - .1, -8), ("signwheels", w(8, -1), -8), ("heart", w(9, 1), -7), ("hush", w(9, -1), -9)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLC-LL"),
            [("limpwheel", .05, -5), ("gearjam", g(0, .6), -8), ("knockstorm", w(1) - .1, -4), ("glovepeel", w(2) - .1, 0), ("hammer", w(3, 1), -7), ("hardhit", w(3, -1) - .2, -9), ("twiststairs", w(4, 1) - .1, 0), ("silkbang", w(5) - .1, -9),
             ("twiststairs", w(5, 2), -7), ("syruppour", w(6) - .1, -8), ("clang", w(6, -1), -11), ("wavemaze", w(7) - .1, 1), ("pop", w(8), -6), ("pop", w(8, 2), -6), ("thud", w(8, -1), -6), ("rubout", w(9) - .1, -9), ("goldswell", w(9, -1) - .3, -9)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLC-LMLM"),
            [("squeak", .1, -7), ("starturn", g(0, .5), -9), ("lampgates", w(1, -1) - 1.2, -2), ("brushes", w(2) - .1, -7), ("tinybell", w(2, -1), -8), ("deskbell", w(3, 1), -9), ("boing", w(4), -8), ("paper", w(4, -1), -9),
             ("schoolbuzz", w(5) - .1, -4), ("badhorn", w(5, -1), -10), ("drawersrun", w(6) - .1, -8), ("lampgates", w(7) - .1, -6), ("ding", w(7, 3), -10), ("knock", w(8, -1), -7), ("starturn", w(9) - .1, -8),
             ("goldswell", w(9, -1) - .3, -9)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLMLLLC-"),
            [("panhat", .1, -8), ("creep", g(0, .5), -9), ("knighthorn", w(1) - .2, -2), ("flop", w(2), -6), ("squeak", w(2, -1), -9), ("tailclack", w(3) - .1, 0), ("tailclack", w(4) - .1, -3), ("teakettle", w(4, -1), -12),
             ("tailclack", w(5) - .1, -5), ("paper", w(5, -1), -8), ("riser", w(6), -11), ("thud", w(6, -1), -5), ("tailclack", w(7, 1), -3), ("slowtime", w(7, -1) - .4, -9), ("twang", w(8), -9), ("lidcreak", w(9) - .1, -6)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "C-LMLMLLC-L"),
            [("hollow", .03, -8), ("squeak", g(0, .5), -8), ("sniff", w(0, -1), -9), ("honeyglass", w(1) - .1, -8), ("clock", w(2), -8), ("deskbell", w(2, -1), -10), ("suitstep", w(3) - .1, 1), ("creep", w(4), -9),
             ("doughpress", w(5, 1), 0), ("doughpress", w(5, -1), -3), ("pillowpunch", w(6), 0), ("shelllullaby", w(7) - .1, -9), ("giantsteps", w(8) - .15, 0)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "LLC-MC-C-LC-LC-"),
            [("doorheart", .05, -4), ("hush", w(1), -9), ("doorheart", w(2) - .1, -3), ("goldswell", w(2, -1), -9), ("squeak", w(3), -7), ("drystone", w(3, -1), -6), ("lidcreak", w(4) - .1, -5),
             ("goldswell", w(4, 1), -5), ("breathheld", w(4, -1), -2), ("doorheart", w(5) - .1, 0), ("bubblechoir", w(6) - .1, -9), ("punchpop", w(6, -1), -7), ("giantsteps", w(7) - .1, 2), ("breathheld", w(7, -1) - .2, -1),
             ("tiptoeoff", w(8) - .1, 1), ("crowdroar", w(9) - .1, 2), ("watergong", w(9, -1), -4)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-LMC-L"),
            [("burrowhum", .05, -2), ("boing", w(0, -1), -9), ("burrowhum", w(1) - .1, 1), ("trumpet", w(2, -1) - .2, -12), ("burrowhum", w(3) - .1, -4), ("slipslop", w(3, -1), -9), ("spark", w(4), -9),
             ("screwlight", w(5) - .1, 0), ("screws", w(6), -9), ("tinybell", w(6, -1), -8), ("screwlight", w(7) - .1, -2), ("fanfare", w(8) + .2, -10), ("clap", w(8, -1), -9)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLLMLL"),
            [("lidcreak", .05, -6), ("shelllullaby", g(0, .3), -5), ("tinybell", w(1, 1), -9), ("goldswell", w(1, -1) - .3, -8), ("platecrunch", w(2, -1) - .2, -10), ("brushes", w(3) - .1, -9), ("ding", w(3, -1), -10),
             ("honeyglass", w(4) - .1, -7), ("shelllullaby", w(5) - .1, -4), ("creep", w(6), -10), ("goldswell", w(6, -1) - .1, -8), ("doorheart", w(7) - .1, -7), ("shelllullaby", w(7, 1), -8), ("sniff", w(8) - .05, -4), ("trumpet", w(8, -1), -12)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMLMC-"),
            [("hatchpops", .03, 0), ("squeak", w(0, -1), -9), ("babyrain", w(1) - .1, -5), ("tinybell", w(1, -1), -8), ("paper", w(2) - .1, -6), ("silkbang", w(2, -1) - .3, -9), ("tinygym", w(3) - .15, 1), ("noseping", w(4) - .25, 2),
             ("ropewind", w(5) - .1, -7), ("latchclack", w(5, -2), -6), ("letfly", w(5, -1), -9), ("rustle", w(6) - .1, -8), ("tinygym", w(6, 1), -8), ("stonealbum", w(7) - .1, 0), ("longneck", w(8) - .1, 0), ("fanfare", w(8, -1), -11)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLC-C-LLC-L"),
            [("hardening", g(0, .15), 1), ("squeak", w(1), -8), ("tapslap", w(1, -1), -7), ("melonbang", w(2) + .2, 1), ("flop", w(3), -6), ("limpwheel", w(3, -1), -9), ("fishcrowd", w(4) - .2, -8), ("goldbelt", w(4, 1), 0),
             ("drumroll", w(5) - .1, -8), ("crowdroar", w(5, -1) - .05, 2), ("watergong", w(5, -1), -4), ("bubblechoir", w(6) - .1, -10), ("lenscrack", e(7, 3) + .1, 1), ("lenscrack", w(7, -1) - .1, -4),
             ("seadrain", w(8, 2) - .1, -1), ("lakeswirl", w(8, -4), 0), ("groan", w(9), -7), ("lakeswirl", w(9, -1) - .6, 0), ("flop", w(9, -1), -7)])


SCENES = {f"m{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
