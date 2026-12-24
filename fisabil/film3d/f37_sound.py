"""Story sounds of film 37, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A band that slept for seventeen years: knocks under the grass, a wall of chalk marks, sap that hums in a root, a heavy scale with a spring, a thermometer that climbs to eighteen, a hundred little
doors in the lawn, a suit that splits, wings that unfold like a wet umbrella, two drums in a belly, a chorus that swells, houses that hop, forks on plates, sleepy dogs, a flood of singers,
caterpillars who dance, wooden wheels that never meet, a dusty disco, one click, a rocking chair, a street that falls silent, children as light as rain, and a punch that breaks glass.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 36."""
import numpy as np
import sfx as FX
import f36_sound                                                   # registers the sounds of films 5 to 36 as well
from f32_sound import _noise, _add, _env, _blip, _t, _wood, _z, _hit, _ping, moves, _creak, _gust, _boom
from f36_sound import _tone

SR = FX.SR
R = np.random.default_rng(37000)
sin, pi = np.sin, np.pi


def _sing(d, f=620., k=1.):
    """One singer: a warm reed that buzzes in waves, never sharp."""
    u = _t(d)
    ph = 2 * pi * np.cumsum(np.full(len(u), f) * (1 + .012 * sin(2 * pi * 1.3 * u))) / SR
    am = .55 + .45 * sin(2 * pi * 38 * u) ** 2
    return FX._lp((sin(ph) + .35 * sin(2 * ph) + .12 * sin(3 * ph)) * am, 2300) * k


def grassknock():
    """Under the lawn: knock, knock, knock; the ground answers a little."""
    x = _z(1.9)
    for i in range(3):
        _add(x, .05 + .42 * i, _wood(.13), 1.)
        _add(x, .06 + .42 * i, _boom(86, .4, 11), .7)
    return FX._norm(x)


def chalkmark():
    """A claw makes one more mark on a wall of clay."""
    x = _z(.8)
    n = int(SR * .26)
    _add(x, .02, _noise(n, 260, 1300) * np.linspace(.5, 1, n) * (.6 + .4 * sin(2 * pi * 42 * _t(.26)[:n])), .9)
    _add(x, .30, _wood(.08), .6)
    return FX._norm(x)


def manymarks():
    """Seventeen marks run along the wall, faster and faster."""
    x = _z(3.0)
    s = .02
    for i in range(17):
        n = int(SR * .07)
        _add(x, s, _noise(n, 240 + 18 * i, 1200 + 40 * i) * np.sin(np.linspace(0, pi, n)), .6)
        _add(x, s + .06, _wood(.05), .35)
        s += .24 * .93 ** i
    return FX._norm(x)


def saphum():
    """Sap climbs in a root: a soft glassy hum with slow drops in it."""
    d = 3.2
    u = _t(d)
    x = .5 * sin(2 * pi * 164 * u + .6 * sin(2 * pi * .7 * u)) + .3 * sin(2 * pi * 246 * u) + .18 * sin(2 * pi * 329 * u)
    x = x * np.interp(u, (0, .7, 2.4, d), (0, 1, .8, 0))
    for i, s in enumerate((.3, .95, 1.5, 2.2)):
        _add(x, s, _blip(300 + 40 * i, 640, .13), .5)
    return FX._norm(x)


def straw():
    """Somebody drinks with a straw to the very last drop."""
    d = 1.9
    u = _t(d)
    x = _noise(len(u), 240, 1100) * np.interp(u, (0, .1, 1.2, 1.3), (0, .7, .8, 0)) * (.6 + .4 * sin(2 * pi * (14 + 6 * u) * u))
    for i in range(7):
        _add(x, 1.25 + .075 * i, _blip(190 + 25 * i, 420, .06), .6)
    return FX._norm(x)


def seasonwheel():
    """The drum of the seasons: a crank, wooden cogs, a small tune of four notes that goes round."""
    x = _z(3.2)
    for i in range(12):
        _add(x, .02 + .25 * i, _wood(.09), .45)
    for i, f in enumerate((294, 370, 440, 554, 294, 370)):
        _add(x, .10 + .5 * i, _ping(f, .8, 5, (1, .3, .08)), .7)
    return FX._norm(x)


def leafburst():
    """A bare tree puts on all its leaves at once."""
    x = _z(1.7)
    for i in range(60):
        n = int(SR * .05)
        _add(x, .02 + 1.3 * (i / 60) ** .8, _noise(n, 300, 1700) * np.sin(np.linspace(0, pi, n)), R.uniform(.2, .6))
    _add(x, .2, _tone(((0, 260), (.9, 520)), 1.0, .3, .4), .22)
    return FX._norm(x)


def scalespring():
    """Something heavy sits down on an old scale: the spring sings, the hand swings to and fro."""
    x = _z(2.0)
    _add(x, .02, _boom(74, .5, 8), 1.)
    d = 1.7
    u = _t(d)
    _add(x, .10, sin(2 * pi * np.cumsum(230 + 60 * np.exp(-2.2 * u) * sin(2 * pi * 5 * u)) / SR) * np.exp(-2.1 * u), .6)
    _add(x, .10, _noise(len(u), 300, 900) * np.exp(-7 * u), .3)
    return FX._norm(x)


def redbell():
    """Full! an electric bell with a woollen cap: a quick round trill, twice."""
    x = _z(1.5)
    for s in (.02, .72):
        for i in range(11):
            _add(x, s + .045 * i, _ping(784 if i % 2 else 740, .22, 13, (1, .3, .05)), .5)
    return FX._norm(x)


def mercury():
    """The red column climbs, mark after mark, and stops at eighteen: ding."""
    d = 1.9
    x = _z(d + .8)
    _add(x, 0, _tone(((0, 180), (d, 640)), d, .1, .1), .45)
    for i in range(9):
        _add(x, .1 + .2 * i, _wood(.04), .3)
    _add(x, d, _ping(880, .8, 5, (1, .35, .1)), .8)
    return FX._norm(x)


def lawndoors():
    """A hundred small doors open in the lawn, plop, plop, plop, all over."""
    x = _z(3.0)
    for i in range(70):
        s = 2.7 * R.random() ** .7
        _add(x, s, _blip(R.uniform(140, 240), R.uniform(320, 560), .08), R.uniform(.2, .7))
        n = int(SR * .05)
        _add(x, s + .02, _noise(n, 200, 900) * np.sin(np.linspace(0, pi, n)), .2)
    return FX._norm(x)


def smallmarch():
    """Thousands of tiny feet on their way through the grass."""
    x = _z(3.2)
    for i in range(230):
        n = int(SR * .022)
        _add(x, 3.1 * R.random(), _noise(n, 300, 1500) * np.sin(np.linspace(0, pi, n)), R.uniform(.10, .5))
    u = _t(3.2)
    return FX._norm(x * np.interp(u, (0, .5, 2.6, 3.2), (.3, 1, 1, 0)))


def suitsplit():
    """The old suit opens down the back: a dry seam, stitch after stitch."""
    x = _z(1.8)
    for i in range(22):
        _add(x, .05 + 1.4 * (i / 22) ** 1.2, _hit(.05, 260, 1500, 60), .3 + .5 * (i % 3 == 0))
    _add(x, .1, _creak(1.4, 150, 260), .35)
    return FX._norm(x)


def milkslide():
    """Something soft slips out of a sleeping bag."""
    d = 1.6
    u = _t(d)
    x = _noise(len(u), 160, 620) * np.interp(u, (0, .5, 1.2, d), (0, .8, .5, 0)) * .6
    _add(x, .25, _tone(((0, 190), (.8, 330)), .9, .2, .3), .4)
    _add(x, 1.2, _blip(260, 480, .16), .5)
    return FX._norm(x)


def wetumbrella():
    """Wings unfold like a wet umbrella: folds let go one by one, then a wide soft pull."""
    d = 3.4
    x = _z(d)
    for i in range(12):
        n = int(SR * .13)
        _add(x, .05 + .19 * i, _noise(n, 200, 850 + 40 * i) * np.sin(np.linspace(0, pi, n)), .35 + .02 * i)
    for f, s in ((220, .6), (277, 1.2), (330, 1.8)):
        _add(x, s, _tone(f, d - s - .1, .7, .8), .20)
    return FX._norm(x)


def knuckle():
    """A chest as hard as a walnut: tock, tock."""
    x = _z(.8)
    for s, k in ((.02, 1.), (.26, .8)):
        _add(x, s, _wood(.10), k)
        _add(x, s, _ping(430, .2, 22, (1, .4, .1)), .4 * k)
    return FX._norm(x)


def drumbelly():
    """The two drums in the sides: click, click, click-click, slowly, so that one can hear each."""
    x = _z(2.2)
    for i, s in enumerate((.05, .45, .85, 1.15, 1.40, 1.60, 1.76, 1.90)):
        _add(x, s, _hit(.03, 500, 2300, 140), .7)
        _add(x, s, _ping(610, .14, 24, (1, .5, .2)), .6)
    return FX._norm(x)


def oneclick():
    """One small click in a great silence, and a soft halo behind it."""
    x = _z(1.8)
    _add(x, .02, _hit(.028, 500, 2300, 150), .7)
    _add(x, .02, _ping(660, .20, 18, (1, .4, .1)), .9)
    _add(x, .05, _tone(330, 1.5, .1, 1.2), .16)
    return FX._norm(x)


def chorusrise():
    """The first song: one singer, ten, a hundred: a chorus that swells like a wave."""
    d = 4.2
    u = _t(d)
    x = _sing(d, 560) * np.interp(u, (0, .3, d), (0, .5, .5))
    for i in range(12):
        s = .25 + .16 * i
        n = d - s - .02
        y = _sing(n, 470 + 23 * i + R.uniform(-6, 6))
        _add(x, s, y * np.interp(_t(n), (0, .7, n), (0, 1, 1)), .30)
    return FX._norm(x * np.interp(u, (0, 3.0, 3.7, d), (.4, 1, .8, 0)))


def solosong():
    """Zuzu alone: three verses, each ends with a little fall."""
    x = _z(3.8)
    for s, d in ((.02, 1.0), (1.2, 1.0), (2.4, 1.2)):
        u = _t(d)
        ph = 2 * pi * np.cumsum(np.interp(u, (0, .15, d * .75, d), (500, 610, 610, 430))) / SR
        y = (sin(ph) + .3 * sin(2 * ph)) * (.6 + .4 * sin(2 * pi * 34 * u) ** 2) * np.interp(u, (0, .12, d * .8, d), (0, 1, .8, 0))
        _add(x, s, FX._lp(y, 2200), .8)
    return FX._norm(x)


def chorusfade():
    """The chorus grows thinner, a few, two, one, nothing."""
    d = 4.4
    x = _z(d)
    for i in range(10):
        n = .7 + 3.4 * (1 - i / 10) ** 1.3
        _add(x, .01, _sing(n, 470 + 24 * i) * np.interp(_t(n), (0, .1, n * .7, n), (0, 1, .7, 0)), .34)
    return FX._norm(x)


def decibels():
    """A needle runs to a hundred, everything on the table rattles."""
    d = 2.2
    u = _t(d)
    x = _tone(((0, 160), (.6, 520), (d, 540)), d, .1, .3, .01) * .35
    x = x + _sing(d, 520) * np.interp(u, (0, .5, 1.8, d), (0, .8, .7, 0))
    for i in range(26):
        _add(x, .5 + .058 * i, _ping(R.uniform(380, 720), .10, 26, (1, .4, .1)), .22)
    return FX._norm(x)


def househop():
    """A wooden house hops on its porch to the beat."""
    x = _z(2.6)
    for i in range(6):
        s = .04 + .42 * i
        _add(x, s, _boom(68, .35, 10), .9)
        _add(x, s + .02, _wood(.14), .6)
        _add(x, s + .21, _creak(.17, 210, 300), .25)
    return FX._norm(x)


def curtainleaves():
    """A curtain of ivy goes up over a stage; a soft drum roll."""
    d = 2.4
    u = _t(d)
    x = _noise(len(u), 280, 1500) * np.interp(u, (0, .4, 1.6, d), (0, .7, .5, 0)) * (.7 + .3 * sin(2 * pi * 7 * u))
    for i in range(34):
        _add(x, .05 + .05 * i, _boom(118, .12, 26), .16 + .008 * i)
    _add(x, 1.85, _boom(64, .5, 8), .9)
    return FX._norm(x)


def saprain():
    """Warm fine drops on an umbrella."""
    x = _z(3.2)
    for i in range(120):
        _add(x, 3.0 * R.random(), _blip(R.uniform(240, 380), R.uniform(420, 700), .035), R.uniform(.08, .5))
    u = _t(3.2)
    return FX._norm(x * np.interp(u, (0, .3, 2.7, 3.2), (.4, 1, 1, 0)))


def sprinkler():
    """Four singers as garden sprinklers: tss, tss, tss, each with its own bow; warm, not sharp."""
    x = _z(2.6)
    for i in range(10):
        n = int(SR * .22)
        _add(x, .03 + .24 * i, _noise(n, 420, 1900) * np.sin(np.linspace(0, pi, n)) ** .7, .4 + .15 * (i % 2))
    return FX._norm(x)


def guestsfeet():
    """The guests arrive: paws, hops, a slow heavy one, all in step for a moment."""
    x = _z(3.2)
    for i in range(13):
        _add(x, .04 + .24 * i, _boom(96, .16, 18), .5)
        _add(x, .16 + .24 * i, _hit(.05, 200, 900, 60), .35)
    for i in range(5):
        _add(x, .3 + .6 * i, _boom(58, .3, 10), .5)
    return FX._norm(x)


def forksup():
    """Five forks and five knives are lifted at the same time."""
    x = _z(1.4)
    for i in range(10):
        _add(x, .02 + .035 * i, _ping(R.uniform(620, 1150), .5, 9, (1, .4, .12)), .45)
    return FX._norm(x)


def platecrunch():
    """One bite, crunchy as a biscuit, and a fork is put down."""
    x = _z(1.2)
    for i in range(9):
        _add(x, .03 + .04 * i, _hit(.05, 240, 1600, 50), .8 - .06 * i)
    _add(x, .62, _ping(760, .4, 10, (1, .4, .1)), .5)
    return FX._norm(x)


def fulldog():
    """A dog that can't any more: a long breath out through the nose, a small belly note."""
    d = 2.6
    u = _t(d)
    x = _noise(len(u), 110, 480) * np.interp(u, (0, .9, 1.0, 2.2, d), (0, .6, .1, .8, 0)) * (.7 + .3 * sin(2 * pi * 19 * u))
    _add(x, 1.7, _tone(((0, 120), (.5, 84)), .6, .05, .3), .6)
    return FX._norm(x)


def singerflood():
    """A river of singers pours in between the trees."""
    d = 3.4
    u = _t(d)
    x = _noise(len(u), 130, 700) * np.interp(u, (0, 1.2, 2.6, d), (0, 1, .7, 0)) * .7
    for i in range(130):
        _add(x, d * .95 * R.random(), _hit(.03, 260, 1500, 90), R.uniform(.05, .3))
    return FX._norm(x)


def grubdance():
    """Caterpillars dance: a tiny round bass and twenty soft soles."""
    x = _z(3.2)
    for i in range(8):
        s = .04 + .39 * i
        _add(x, s, _blip((150, 200, 150, 225)[i % 4], (150, 200, 150, 225)[i % 4] * 1.02, .22), .9)
        for j in range(5):
            _add(x, s + .195 + .016 * j, _hit(.03, 260, 1200, 80), .16)
        _add(x, s + .195, _ping((392, 494, 440, 587)[i % 4], .3, 12, (1, .2, .05)), .35)
    return FX._norm(x)


def birdchoir():
    """Forty beaks at once, then all of them silent."""
    x = _z(2.6)
    for i in range(46):
        a = R.uniform(700, 1500)
        _add(x, 1.7 * R.random(), _tone(((0, a), (.06, a * 1.25), (.13, a * .9)), .14, .02, .05), R.uniform(.12, .4))
    return FX._norm(x)


def bigwheels():
    """Wooden wheels as tall as a house: slow teeth, a deep axle."""
    d = 3.4
    u = _t(d)
    x = _creak(d, 62, 74, 3, 4) * .35 + .16 * sin(2 * pi * 55 * u) * np.interp(u, (0, .5, d - .5, d), (0, 1, 1, 0))
    for i in range(8):
        _add(x, .05 + .42 * i, _wood(.16), .85)
        _add(x, .07 + .42 * i, _boom(92, .25, 13), .5)
    return FX._norm(x)


def mawsnap():
    """The beast of three years: a growl like a purr, snap, and nothing between the teeth."""
    d = 1.9
    u = _t(d)
    x = _tone(78, d, .2, .5) * (.5 + .5 * sin(2 * pi * 21 * u)) * np.interp(u, (0, .2, .9, 1.0, d), (0, 1, 1, 0, 0)) * .9
    _add(x, 1.02, _wood(.16), 1.)
    _add(x, 1.02, _hit(.05, 300, 1500, 60), .8)
    _add(x, 1.40, _blip(240, 150, .22), .5)
    return FX._norm(x)


def threesnaps():
    """Snap. snap. snap. every time he is there."""
    x = _z(1.7)
    for i in range(3):
        _add(x, .03 + .5 * i, _wood(.15), 1.)
        _add(x, .03 + .5 * i, _hit(.05, 300, 1500, 60), .7)
    return FX._norm(x)


def discolow():
    """A cellar disco: a round low beat behind a clay wall, a lazy organ."""
    d = 3.6
    x = _z(d)
    for i in range(7):
        s = .02 + .5 * i
        _add(x, s, _boom(60, .3, 11), 1.)
        _add(x, s + .25, _hit(.05, 260, 1300, 60), .25)
    for i, f in enumerate((220, 261.6, 196, 247)):
        _add(x, .25 + .85 * i, _tone(f, .5, .03, .2, .01), .22)
        _add(x, .25 + .85 * i, _tone(f * 1.5, .5, .03, .2, .01), .14)
    return FX._norm(x)


def halfdrop():
    """His back half comes off with a cork's pop, falls, rolls away."""
    x = _z(1.9)
    _add(x, .02, _blip(180, 620, .09), .9)
    _add(x, .30, _boom(120, .25, 14), .8)
    for i in range(7):
        _add(x, .5 + .15 * i, _wood(.07), .5 - .06 * i)
    return FX._norm(x)


def powderfall():
    """Dry powder sinks on everybody's heads."""
    d = 2.6
    u = _t(d)
    x = _noise(len(u), 500, 2300) * np.interp(u, (0, .4, 1.8, d), (0, .5, .4, 0)) * (.55 + .45 * sin(2 * pi * 9 * u) ** 2) * .5
    for i in range(40):
        _add(x, 2.4 * R.random(), _hit(.02, 600, 2300, 150), R.uniform(.05, .25))
    return FX._norm(x)


def rocker():
    """An old rocking chair on a porch: to... and fro."""
    x = _z(3.6)
    for i in range(4):
        _add(x, .05 + .88 * i, _creak(.5, 120 if i % 2 else 145, 160), .5)
        _add(x, .52 + .88 * i, _wood(.10), .35)
    return FX._norm(x)


def babyrain():
    """The lightest rain there is: children as small as rice fall on the leaves."""
    d = 3.6
    x = _z(d)
    for i in range(90):
        f = R.choice((523, 587, 659, 784, 880, 988))
        _add(x, .02 + 3.3 * R.random(), _ping(f, .16, 24, (1, .15, .03)), R.uniform(.06, .32))
    return FX._norm(x)


def soillid():
    """A grain of soil is pulled over a tiny door."""
    x = _z(1.)
    n = int(SR * .4)
    _add(x, .02, _noise(n, 180, 900) * np.sin(np.linspace(0, pi, n)), .6)
    _add(x, .42, _boom(150, .18, 20), .8)
    return FX._norm(x)


def songghost():
    """His song again, made of sparks: far, soft, it breaks up and sinks."""
    d = 3.4
    u = _t(d)
    f = np.interp(u, (0, .3, 2.0, d), (420, 560, 560, 380))
    x = sin(2 * pi * np.cumsum(f) / SR) * (.6 + .4 * sin(2 * pi * 30 * u) ** 2) * np.interp(u, (0, .5, 2.1, 3.0, d), (0, .6, .5, .1, 0))
    for i in range(26):
        _add(x, 1.9 + 1.3 * R.random(), _ping(R.choice((440, 554, 659, 831)), .3, 11, (1, .2, .05)), R.uniform(.05, .25))
    return FX._norm(x)


def punchglass():
    """Under water: a held breath, a punch as fast as a bullet, and a pane cracks into a star."""
    x = _z(2.6)
    _add(x, .0, _noise(int(SR * .5), 90, 420) * np.linspace(0, 1, int(SR * .5)), .35)
    _add(x, .52, _boom(52, .9, 5), 1.)
    _add(x, .52, _hit(.09, 220, 1800, 32), .9)
    for i in range(18):
        _add(x, .60 + .055 * i + .02 * R.random(), _ping(R.uniform(520, 1500), .35, 13, (1, .4, .15)), .42 * .92 ** i)
    for i in range(12):
        _add(x, .8 + 1.5 * R.random(), _blip(R.uniform(160, 260), R.uniform(360, 620), .09), .3)
    return FX._norm(x)


NEW = {f.__name__: f for f in (grassknock, chalkmark, manymarks, saphum, straw, seasonwheel, leafburst, scalespring, redbell, mercury, lawndoors, smallmarch, suitsplit, milkslide, wetumbrella, knuckle, drumbelly,
                               oneclick, chorusrise, solosong, chorusfade, decibels, househop, curtainleaves, saprain, sprinkler, guestsfeet, forksup, platecrunch, fulldog, singerflood, grubdance, birdchoir,
                               bigwheels, mawsnap, threesnaps, discolow, halfdrop, powderfall, rocker, babyrain, soillid, songghost, punchglass)}
FX.FX.update(NEW)


def _g(T):
    w, e = T.w, T.we
    return w, e, lambda i, f: w(i) + (e(i) - w(i)) * f


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "C-CMC-LMLMLL"),
            [("crickets", .02, -9), ("grassknock", .15, 0), ("deephum", w(0, 2), -6), ("grassknock", w(1, -1) - .3, -2), ("chalkmark", w(2), -2), ("chalkmark", w(2, -1), -1), ("goldswell", w(3) - .1, -7), ("squeak", w(4), -8),
             ("lawndoors", w(5, -1) - .8, -5), ("boing", w(6), -8), ("manymarks", w(7) - .1, 0), ("unroll", w(8) - .1, -4), ("paper", w(8, -1), -7), ("chorusrise", w(9, 2), -8)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-MLMLMLL"),
            [("lidcreak", .05, -4), ("squeak", w(0, -1), -8), ("rustle", w(1) - .1, -6), ("shadowsteps", w(2), -8), ("straw", w(2, -1) - .3, 1), ("lanternon", w(3) - .1, -6), ("saphum", w(3, 2), -6), ("creep", w(4), -9),
             ("saphum", w(5), -7), ("manymarks", w(5, -1) - .5, -8), ("squeezebox", w(6, -1), -9), ("drip", w(7), -5), ("saphum", w(7, -1) - .4, -8), ("fanfare", w(8, -1) - .3, -9), ("tinybell", w(9), -7), ("goldswell", w(9, -1) - .2, -8)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "LMLC-LMLLLM"),
            [("matchlit", .05, -3), ("squeak", w(0, -1), -8), ("shadowsteps", w(1), -8), ("hush", w(1, -1), -9), ("drawer", w(2) - .1, -5), ("knuckle", w(2, -1) - .4, -4), ("paper", w(3), -7), ("saphum", w(3, -1) - .4, -5),
             ("creep", w(4), -9), ("leafburst", w(5, 2) - .1, 0), ("tinybell", w(5, -1), -7), ("straw", w(6) - .1, -4), ("sneeze", w(6, -1), -6), ("yeartick", w(7, -1) - .5, -5), ("slurp", w(8), -7), ("tinybell", w(8, -1), -9),
             ("drumroll", w(9), -9), ("curtainring", w(9, -1), -7)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLMLLLC-L"),
            [("glasshum", .05, -8), ("pottick", g(0, .6), -6), ("lidslam", w(1), -8), ("squeak", w(1, -1), -8), ("seasonwheel", w(2) - .1, 0), ("leafburst", w(2, -1) - .7, -5), ("seasonwheel", w(3), -2), ("leafburst", w(4) + .2, -2),
             ("leafburst", w(4, 2), -2), ("lawndoors", w(5) - .1, -4), ("alarm", w(5, -1), -13), ("yeartick", w(6), -6), ("yeartick", w(6, -1), -6), ("creep", w(7), -8), ("longquiet", w(8) - .1, 0), ("wind", w(8, -1), -11),
             ("pop", w(9), -6), ("limpwheel", w(9, -1), -7)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "LLMLMLC-LMC-"),
            [("clothfall", g(0, .3), -4), ("scalespring", w(0, -1) - .1, -5), ("squeak", w(1), -7), ("creep", w(1, -1), -9), ("scalespring", w(2, 2), -2), ("yearsrun", w(2, -1) - .5, -8), ("boing", w(3, -1) - .1, -8), ("saphum", w(4) - .1, -4),
             ("yearsrun", w(4, -1) - .7, -7), ("scalespring", w(5) - .1, 0), ("clang", w(5, -1), -9), ("deephum", w(6) - .1, -6), ("redbell", w(6, 2), 0), ("doorknock", w(6, -1), -7), ("fanfare", w(7, -1) - .3, -8), ("lawndoors", w(8), -9),
             ("wind", w(8, -1), -9), ("solosong", w(9), -5), ("lonely", w(9, -1), -9)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-MLLMLL"),
            [("crickets", .02, -9), ("paper", w(0), -8), ("squeak", w(0, -1), -8), ("mercury", w(1) - .1, -3), ("mercury", w(2) - .1, 0), ("gust", w(2, -1), -9) if "gust" in FX.FX else ("wind", w(2, -1), -9), ("lawndoors", w(3, -1) - .8, 1), ("deephum", w(3), -8),
             ("lawndoors", w(4), -3), ("smallmarch", w(4, 2), -3), ("smallmarch", w(5), 0), ("tapezip", w(5, -1) - .4, -8), ("mudbubble", w(6), -7), ("swamppull", w(6, -1) - .3, -7), ("mudbubble", w(7, 2), -7), ("creep", w(7, -1), -9),
             ("ringbell", w(8), -9), ("coins", w(8, -1), -6)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMC-MLMLL"),
            [("smallmarch", .02, -7), ("squeak", w(0), -8), ("lampchain", w(1) - .1, -5), ("tinybell", w(1, -1), -7), ("suitsplit", w(2) - .2, 1), ("shriek", w(2, -1), -14), ("curtainring", w(3), -7), ("rustle", w(3, -1) - .2, -7),
             ("milkslide", w(4) - .1, 1), ("goldswell", w(4, -1), -9), ("wetumbrella", w(5) - .1, 1), ("glasshum", w(5, -1) - .4, -8), ("squeak", w(6), -8), ("tinybell", w(6, -1) + .1, -6), ("warmlight", w(7) - .2, -4),
             ("knuckle", w(7, -1) + .1, 0), ("tapslap", w(8), -7), ("coins", w(8, -1), -6), ("glasshum", w(9), -7), ("yearsrun", w(9, 1), -8)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LC-LC-LMC-LLL"),
            [("curtainleaves", .02, 0), ("clap", w(0, -1) + .2, -6), ("squeak", w(1), -8), ("hush", w(1, -1), -9), ("shadowsteps", w(2), -7), ("creep", w(2, -1), -8), ("drumbelly", w(3, 3) - .1, 2), ("tinybell", w(3), -9),
             ("quill", w(4), -6), ("coins", w(4, -1), -6), ("fiddle", w(5), -12), ("chorusrise", w(5, -1) - .8, -9), ("drumbelly", w(6, 2) - .2, -6), ("chorusrise", w(6, -1) + .1, 2), ("decibels", w(7) - .1, 1), ("fastwindow", w(7, -1), -9),
             ("househop", w(8) - .1, 1), ("chorusrise", w(8, 1), -8), ("househop", w(8, -1), -3), ("chorusrise", w(9), -5), ("clap", w(9, -1), -6)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "LMC-LLC-LMLM"),
            [("saprain", .02, -1), ("squeak", w(0, -1), -8), ("sprinkler", w(1, 2) - .1, 0), ("saprain", w(1), -7), ("shriek", w(2), -14), ("sprinkler", w(2, 1), -4), ("flop", w(2, -1), -7), ("guestsfeet", w(3) - .1, 0),
             ("birdsong", w(4), -9), ("bigfeet", w(4, 2), -8), ("forksup", w(4, -1) - .2, 1), ("squeak", w(5), -9), ("hush", w(5, 2), -8), ("forksup", w(5, -1) + .1, 0), ("platecrunch", w(6) - .1, 1), ("platecrunch", w(6, 1) + .3, -2),
             ("lidslam", w(6, -1), -8), ("tinybell", w(7), -8), ("creep", w(7, -1), -9), ("boing", w(8), -7), ("boing", w(8, 1), -8), ("limpwheel", w(8, -1), -8), ("sandglass", w(9) - .1, -4), ("smallmarch", w(9, 2), -4)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "C-LLMLMLLLL"),
            [("fulldog", .05, 1), ("squeak", w(0, -1), -8), ("fulldog", w(1), -4), ("burp", w(1, -1) + .2, -9), ("singerflood", w(2), -7), ("platespin", w(2, -1) - .3, -6), ("singerflood", w(3, 1), -3), ("scalepans", w(3, -1) - .8, -3),
             ("singerflood", w(4) - .1, 1), ("oars", w(4, -1) - .4, -6), ("mawsnap", w(5), -8), ("platecrunch", w(5, 3), -3), ("platecrunch", w(5, -1) - .3, -3), ("hush", w(5, -1) + .2, -8), ("grubdance", w(6) - .1, 0), ("rustle", w(6), -7),
             ("grubdance", w(7), 0), ("pop", w(7, -1), -6), ("grubdance", w(8), -2), ("rustle", w(8, -1), -6), ("birdchoir", w(9) - .1, 0), ("solosong", w(9, -1) - .8, -7)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMLLLMLC-"),
            [("bigwheels", .02, 0), ("squeak", w(0, -1), -8), ("lidcreak", w(1) - .1, -5), ("bong", w(1, 3), -9), ("mawsnap", w(1, -1) - 1.0, 1), ("boing", w(2), -7), ("mawsnap", w(2, -1) - .4, -4), ("bigwheels", w(3), -4),
             ("threesnaps", w(3, -1) - 1.1, 1), ("creep", w(4), -8), ("bigwheels", w(4, -1) - .5, -5), ("bigwheels", w(5), -4), ("yeartick", w(5, 2), -6), ("mawsnap", w(5, -1) - 1.0, -1), ("ding", w(5, -1) + .1, -8), ("chop", w(6), -6),
             ("chop", w(6, 2), -6), ("clang", w(6, -1), -9), ("bigwheels", w(7), -3), ("tinybell", w(7, -1), -8), ("stonebook", w(8) + .1, -4), ("bigstamp", w(8, -1) - .1, -2), ("bigwheels", w(9), -6), ("tinybell", w(9, 2), -8), ("longquiet", w(9, -1) - .3, -3)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "C-MC-MLLLMC-"),
            [("discolow", .02, 0), ("halfdrop", w(0, -1) - .1, 2), ("cough", w(1), -10), ("discolow", w(1, 2), -5), ("saphum", w(1, -1) - .7, -7), ("discolow", w(2), -3), ("drumbelly", w(2, -1) - .4, -7), ("discolow", w(3), -5),
             ("clock", w(3, 2), -9), ("yawn", w(3, -1) - .2, -10), ("creep", w(4), -8), ("powderfall", w(4, -1) - .3, -4), ("wingbeat", w(5) - .1, -8), ("powderfall", w(5, 1), 1), ("discolow", w(6), -4), ("lidslam", w(6, -1), -8),
             ("tapslap", w(6, 2), -7), ("tinybell", w(7), -8), ("goldswell", w(7, -1) - .5, -8), ("crickets", w(8) - .1, -8), ("bong", w(8), -11), ("rustle", w(8, -1), -6)])


def s13(T):
    w, e, g = _g(T)
    c = w(2) + (w(3) - w(2)) * .52
    return (moves(T, "MC-C-MLMC-ML"),
            [("solosong", .02, 1), ("wind", w(0, -1), -10), ("solosong", w(1) - .1, -5), ("longquiet", w(1, -1), 0), ("oneclick", c, 5), ("squeak", c + .5, -9), ("oneclick", w(3) + .1, 2), ("warmlight", w(3) - .2, -7), ("oneclick", w(3, -1) - .3, 2),
             ("cheer", w(4) + .1, -11), ("paper", w(4), -6), ("boing", w(4, -1), -8), ("solosong", w(5) - .1, -7), ("lampchain", w(5, 1), -7), ("oneclick", w(5, -1) + .1, 1), ("deephum", w(6), -5), ("chalkmark", w(6, 3), -5),
             ("longquiet", w(6, -1) - .4, -2), ("sniff", w(7), -7), ("rustle", w(7, -1), -8), ("oildrop", w(8), -4), ("squeak", w(8, -1), -7), ("oildrop", w(8, -1) + .2, -6)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MLMLC-C-C-C-L"),
            [("rocker", .02, 0), ("solosong", .4, -9), ("squeak", w(1), -8), ("stonebook", w(1, -1), -6), ("pageturn", w(2) - .1, -3), ("tinybell", g(2, .3), -8), ("tinybell", g(2, .5), -8), ("tinybell", g(2, .75), -8), ("pageturn", w(2, -1) - .4, -5),
             ("goldswell", w(3), -8), ("laugh", w(3, -1), -13), ("chorusfade", w(4) - .1, 1), ("candlesout", w(4, 2), -9), ("longquiet", w(4, -1), 0), ("shadowsteps", w(5), -8), ("lidcreak", w(5, -1), -8), ("lullaby", w(6), -12), ("rustle", w(6, -1) - .2, -8),
             ("sleepbreath", w(6, -1), -9), ("rocker", w(7) - .1, -5), ("lonely", w(7, -1), -9), ("warmlight", w(8) - .2, -3), ("birdsong", w(8, 1), -9), ("glasshum", w(8, -1) - .3, -7)])


def s15(T):
    w, e, g = _g(T)
    p = w(8) + (w(9) - w(8)) * .74
    return (moves(T, "LLMC-LC-LLMC-"),
            [("birdsong", .02, -9), ("babyrain", g(0, .4), -5), ("babyrain", w(1) - .1, 0), ("tinybell", w(1, -1), -8), ("smallmarch", w(2), -6), ("soillid", w(2, 1), -3), ("soillid", w(2, -1) - .5, -4), ("wind", w(3), -10), ("flop", w(3, -1), -9),
             ("songghost", w(4, 1) - .2, 2), ("goldswell", w(4, -1), -9), ("hush", w(5), -7), ("deephum", w(5, 2), -6), ("grassknock", w(5, -1) - .5, -5), ("chalkmark", w(6) - .3 - (w(6) - w(5)) * .20 - .05, 2), ("leafburst", w(6) - .1, -3),
             ("lampchain", w(6, -1) - .8, -5), ("fanfare", w(6, -1) + .1, -11), ("rocker", w(7) + .2, -3), ("crickets", w(7, -1), -9), ("bubblechoir", w(8), -9), ("deephum", w(8, 3), -7), ("punchglass", p - .52, 2),
             ("boing", w(9), -8), ("ringbell", w(9, 1), -8), ("limpwheel", w(9, -1), -5)])


SCENES = {f"l{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
