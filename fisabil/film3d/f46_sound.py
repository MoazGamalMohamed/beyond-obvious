"""Story sounds of film 46, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A circus with a star nobody can see: drum rolls, a tent full of people that hold their breath, eight very small steps; drops as large as cars; a clockwork that stops;
a stove, a round cannon, a rocket, then nothing at all but one slow heart; one drop, and applause. The crowd is a warm murmur, never a scream.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 45."""
import numpy as np
import sfx as FX
import f45_sound                                                   # registers the sounds of films 5 to 45 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _flap, _plop
from f41_sound import _swish as _sw
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f44_sound import _jelly, _prop, _bell, _pen, _sea, _gulp, _roll
from f45_sound import _ice, _shat, _crk, _teeth, _bee, _cric, _steam, _motor
from f32_sound import _noise, _add, _t, _z, _hit, moves, _creak, _boom
from f32_sound import _ping as _one

SR = FX.SR
R = np.random.default_rng(46000)
sin, pi = np.sin, np.pi


def _swish(d, lo=160, hi=800):
    """A soft rush of air; with lo > hi it is played backwards, towards the listener."""
    return _sw(d, lo, hi) if lo < hi else _sw(d, hi, lo)[::-1]


def _ping(f, d, q):
    """One glass note, or a small run of them."""
    fs = f if isinstance(f, list) else [f]
    x = _z(d + .09 * len(fs))
    for i, p in enumerate(fs):
        _add(x, .09 * i, _one(p, d, q), len(fs) ** -.5)
    return x


def _clap(d=1.8, k=26, a=.5):
    """Many warm hands, k a second, that swell and thin out."""
    x = _z(d + .1)
    for i in range(int(d * k)):
        u = R.random()
        _add(x, d * u * .96, _hit(.045, 420, 1700, 75), R.uniform(.25, .8) * a * min(1, 6 * u) * min(1, 3.2 * (1 - u)))
    return x


def _drum(d=1.2, k=22, a=.5):
    """A drum roll on a round, soft drum, louder to its end."""
    x = _z(d + .3)
    n = int(d * k)
    for i in range(n):
        _add(x, d * i / n, _hit(.05, 110, 620, 48), (.35 + .65 * i / n) * a * (1 if i % 2 else .8))
    _add(x, d, _hit(.16, 70, 480, 20), 1.4 * a)
    return x


def _ooh(f=196, d=1.2, a=.3, up=1.12):
    """A tent full of people says oh, all through closed lips."""
    x = _z(d)
    for i, q in enumerate((1, 1.26, 1.5, 2.)):
        _add(x, .02 * i, _tone(((0, f * q), (.35 * d, f * q * up), (d, f * q * .94)), d - .06, .18 * d, .4 * d), a * (.5, .34, .26, .12)[i])
    return x


def _paws(n=8, dt=.09, f=520, a=.5):
    """Steps of very small claws."""
    x = _z(n * dt + .15)
    for i in range(n):
        _add(x, i * dt, _click(f + 60 * (i % 3)), a * (.7 + .3 * (i % 2)))
    return x


def _tarr(k=1., a=.4):
    """A very small trumpet: ta ta taa."""
    x = _z(1.1)
    for i, (t, f, d) in enumerate(((0, 523, .12), (.15, 523, .12), (.30, 784, .5))):
        _add(x, t, _brass(f * k, d), a)
    return x


def _heart(d=2., a=.8, bpm=52):
    """One slow heart."""
    x = _z(d + .3)
    t = 0.
    while t < d:
        _add(x, t, _boom(52, .26, 3), a)
        _add(x, t + .24, _boom(46, .24, 3), .7 * a)
        t += 60 / bpm
    return x


def _spr(f=220, d=.7, a=.5):
    """A spring that bounces out."""
    n = int(d * SR)
    u = np.arange(n) / SR
    ph = 2 * pi * np.cumsum(f * (1 + .5 * u / d + .18 * sin(2 * pi * 13 * u))) / SR
    return a * sin(ph) * np.exp(-4 * u / d) * np.minimum(1, u / .01)


def tentopen():
    """A drum roll in a full tent, a cymbal of soft air, applause."""
    return _seq(3.4, [(.0, _drum(1.3), .9), (1.35, _swish(.7, 500, 2000), .5), (1.4, _clap(1.9), .9), (1.45, _tarr(), .6)])


def emptyring():
    """A round light on sand: nothing; one beetle walks through and bows."""
    return _seq(2.8, [(.1, _wood(240, 20), .5), (.9, _paws(6, .13, 640), .5), (1.9, _peep(700), .4), (2.2, _hit(.05, 200, 800, 40), .3)])


def hatcushion():
    """Rummage: a drum lifted, a hat shaken, sand rolled back like a carpet."""
    return _seq(3.0, [(.1, _wood(170, 16), .6), (.55, _sheet(.3), .5), (1.0, _swish(1.0, 250, 1300), .6), (2.2, _jelly(130, .4), .5)])


def wheelhalt():
    """A wheel stops in the air above one grain."""
    return _seq(2.4, [(.0, _creak(.35, 260, 420), .6), (.4, _spr(180, .6), .5), (1.2, _ping([784, 1175], .7, 7), .4)])


def hankyghost():
    """A boo that turns out to be a handkerchief."""
    return _seq(2.6, [(.1, _tone(((0, 220), (.5, 330), (1.1, 200)), 1.1, .2, .4), .35), (1.3, _flap(), .6), (1.7, _brass(147, .5), .6)])


def halfmill():
    """Between two strokes of a ruler: one dot, one tiny flag."""
    return _seq(2.4, [*[(.1 + .12 * i, _click(500 + 30 * i), .4) for i in range(8)], (1.3, _peep(880), .5), (1.5, _flap(), .25)])


def thousandtix():
    """A roll of tickets shoots out like water from a hose."""
    return _seq(2.8, [(.1, _prop(1.7, 14, 26), .6), *[(.15 + .09 * i, _click(560), .4) for i in range(18)], (2.0, _ooh(165, .7), .7)])


def biglens():
    """A glass as large as a door rolls in, and stands."""
    return _seq(2.8, [(.0, _roll(1.4, 60), .7), (1.4, _wood(130, 16), .7), (1.6, _ping([523, 1047], 1.1, 5), .35)])


def eightpaws():
    """Eight paws, counted one by one; the house rises."""
    return _seq(3.4, [*[(.1 + .15 * i, _tone([262, 294, 330, 349, 392, 440, 494, 523][i], .16, .01, .1), .35) for i in range(8)], (1.4, _ooh(220, 1.0), 1.), (1.9, _clap(1.4), .8)])


def candlestudy():
    """A pen, a brass tube, a wig that jumps."""
    return _seq(2.8, [(.0, _pen(1.1), .5), (1.2, _creak(.2, 300, 360), .4), (1.6, _spr(300, .5), .5), (2.0, _tock(480), .4)])


def cardmonster():
    """A growl that is only cardboard on wheels."""
    return _seq(3.0, [(.0, _motor(1.4, 34, 44), .9), (.2, _sheet(.6), .6), (1.7, _creak(.3, 200, 160), .5), (2.2, _peep(820), .5)])


def slowstep():
    """One paw... another paw... a snail overtakes."""
    return _seq(3.4, [(.1, _click(520), .7), (1.2, _click(560), .7), (1.6, _swish(1.0, 150, 700), .4), (2.6, _click(520), .7), (2.8, _peep(420), .3)])


def stopbeard():
    """A stop watch; a beard grows."""
    return _seq(3.0, [*[(.1 + .3 * i, _tock(620 if i % 2 else 540), .5) for i in range(8)], (1.6, _creak(.8, 170, 260), .3)])


def nightruns():
    """A whole night runs by in a breath: crickets, a cock."""
    return _seq(3.2, [(.0, _cric(1.3), .9), (.3, _swish(1.6, 200, 1100), .4), (2.0, _brass(440, .12), .4), (2.15, _brass(587, .4), .5), (2.9, _click(520), .6)])


def glasspaws():
    """Eight paws run on glass and stay where they are; plop, a hat."""
    return _seq(3.0, [(.0, _paws(22, .05, 700), .7), (1.2, _swish(.7, 300, 1500), .5), (2.0, _plop(), .9)])


def clawclick():
    """Claws take hold, one by one; then a very small gallop."""
    return _seq(3.0, [*[(.1 + .16 * i, _click(440 + 40 * i), .6) for i in range(6)], (1.2, _paws(18, .085, 380), .9)])


def eightslip():
    """Eight slippers, minus two."""
    return _seq(2.6, [*[(.1 + .2 * i, _hit(.06, 140, 700, 40), .5) for i in range(6)], (1.6, _tone(((0, 330), (.4, 247)), .5, .03, .3), .3)])


def threeports():
    """Three round windows: evening, forest, deep water."""
    return _seq(3.2, [(.0, _wood(240, 20), .5), (.2, _cric(.8), .7), (1.0, _wood(210, 20), .5), (1.2, _tone(((0, 523), (.2, 440)), .35, .03, .2), .25), (2.0, _wood(180, 20), .5), (2.2, _bub(), .7), (2.5, _bub(), .5)])


def cardrop():
    """A drop as large as a car lets go."""
    return _seq(3.0, [(.0, _hum(((0, 110), (.9, 165)), 1.0, .4), .5), (1.0, _plop(95), 1.1), (1.1, _boom(60, .8, 3), .6), (1.5, _bub(), .7), (1.8, _bub(), .6)])


def greenroof():
    """Up and up out of the green: a village, a cat."""
    return _seq(3.0, [(.0, _swish(1.6, 180, 1100), .6), (1.4, _bell(523, 1.2), .4), (2.2, _peep(480), .4), (2.4, _tone(((0, 392), (.2, 494), (.5, 330)), .5, .04, .2), .2)])


def honeyno():
    """A pot of honey, one sniff, no thank you."""
    return _seq(2.6, [(.1, _wood(260, 24), .5), (.6, _swish(.12, 500, 1500), .5), (.8, _swish(.12, 500, 1500), .5), (1.3, _jelly(110, .7), .6)])


def twoneedles():
    """Two glass needles: click; a room of juice sinks."""
    return _seq(3.0, [(.2, _ice(880), .5), (.4, _ice(1050), .5), (.8, _pour(1.8, 200, 900), .6), (2.6, _gulp(), .7)])


def greenjuice():
    """A bite, a spurt, bubbles, cheers."""
    return _seq(2.8, [(.1, _crunch(), .6), (.4, _pour(.6), .5), (1.0, _bub(), .8), (1.3, _bub(), .7), (1.8, _ping([1047, 1319], .7, 7), .3)])


def skinsplit():
    """Breath in; a seam goes; out of the old pyjamas."""
    return _seq(2.8, [(.0, _swish(.7, 200, 900), .5), (.8, _sheet(.5), .8), (1.4, _spr(240, .5), .4), (1.8, _ping([659, 988], .8, 6), .3)])


def goldballs():
    """Knock on an empty coat; one golden ball rolls out."""
    return _seq(2.8, [(.1, _wood(210, 14), .6), (.35, _wood(210, 14), .6), (1.0, _roll(.8, 110), .4), (1.8, _ping(784, .7, 8), .4)])


def eggcradle():
    """A hammock of old skin rocks; one egg yawns."""
    return _seq(3.4, [(.0, _creak(.6, 150, 190), .3), (1.1, _creak(.6, 190, 150), .3), *[(.2 + .5 * i, _tone([392, 330, 392, 262][i], .45, .08, .25), .25) for i in range(4)], (2.5, _tone(((0, 440), (.3, 587), (.7, 330)), .7, .1, .3), .2)])


def sockhouse():
    """Socks out of a coat; a beetle moves in."""
    return _seq(2.8, [*[(.05 + .3 * i, _swish(.2, 400, 1500), .4) for i in range(4)], (1.4, _paws(6, .09, 640), .5), (2.0, _sheet(.3), .5), (2.4, _wood(300, 26), .4)])


def bathgone():
    """A bath that shrinks away; a duck."""
    return _seq(2.8, [(.0, _pour(1.4, 240, 1100), .5), (1.5, _gulp(), .6), (1.9, _hit(.08, 120, 600, 30), .6), (2.2, _brass(392, .14), .4)])


def forestdries():
    """Leaves curl, the ground cracks."""
    return _seq(3.0, [(.0, _swish(2.2, 300, 1400), .5), (.8, _crk(1.2), .6), (2.0, _crk(.6), .5), (2.4, _click(400), .4)])


def tuntok():
    """Legs folded in like drawers; tok, tok."""
    return _seq(3.0, [*[(.1 + .25 * i, _wood(300 - 20 * i, 28), .4) for i in range(4)], (1.2, _roll(.6, 90), .5), (2.0, _wood(190, 16), .7), (2.3, _wood(190, 16), .7)])


def clockstops():
    """A small clockwork: tick, tick... tick. Still."""
    return _seq(3.4, [(.1, _tock(560), .7), (.45, _tock(520), .7), (.9, _tock(540), .65), (1.6, _tock(500), .55), (2.7, _tock(460), .4), (.6, _drip(420), .4), (1.9, _drip(380), .4)])


def nopulse():
    """A feather that does not move; a nose blown like a trumpet."""
    return _seq(2.8, [(.2, _swish(.4, 200, 700), .3), (1.4, _brass(131, .5), .7), (1.9, _brass(110, .3), .5)])


def thirddoor():
    """Not this door, not that; a third small one opens."""
    return _seq(2.8, [(.1, _wood(170, 18), .5), (.6, _wood(150, 18), .5), (1.2, _creak(.5, 240, 330), .5), (1.8, _bell(587, .9), .4)])


def pausebig():
    """A film runs; a button as large as a table; stop."""
    return _seq(2.6, [(.0, _prop(1.2, 18, 18), .6), (1.25, _wood(120, 12), .9), (1.3, _tone(((0, 330), (.5, 110)), .6, .01, .2), .35)])


def onedropplay():
    """One drop lets go; it drinks; a first claw."""
    return _seq(3.2, [(.5, _drip(560), 1.), (.7, _ping([523, 784, 1047], 1.2, 5), .35), (1.2, _gulp(), .5), (1.8, _creak(.4, 220, 330), .3), (2.5, _click(620), .6)])


def shakeoff():
    """Shakes himself like a dog; leaves applaud."""
    return _seq(2.8, [(.1, _flap(), .6), (.25, _flap(), .6), (.4, _pour(.4), .6), (1.0, _clap(1.6, 14), .7)])


def oilscream():
    """Joint by joint a robot stiffens; one drop, and he sighs."""
    return _seq(3.0, [*[(.05 + .25 * i, _creak(.2, 220 - 14 * i, 190 - 14 * i), .45) for i in range(5)], (1.7, _drip(440), .6), (2.0, _tone(((0, 294), (.6, 196)), .8, .06, .4), .35)])


def bearzip():
    """A zip as long as a wall; warm air."""
    return _seq(2.8, [(.1, _grit(1.0, 60, 500, 1800), .5), (1.2, _steam(1.0), .4), (1.8, _hum(((0, 131), (.6, 165)), .8, .4), .4), (2.4, _hit(.06, 200, 800, 40), .4)])


def celltent():
    """A hall full of water, soft bumps."""
    return _seq(3.0, [(.0, _sea(2.4), .4), (.4, _bub(), .7), (1.0, _bub(), .6), (1.6, _jelly(120, .5), .5), (2.2, _bub(), .6)])


def plugpull():
    """A plug, a whirl, everything sags."""
    return _seq(3.0, [(.1, _plop(130), .8), (.3, _pour(1.6, 200, 1100), .7), (1.7, _gulp(), .8), (2.0, _swish(.8, 120, 700), .6)])


def roofpress():
    """The roof comes down on a hat like an accordion."""
    return _seq(3.0, [(.0, _creak(1.2, 180, 110), .5), (1.2, _brass(196, .3), .4), (1.5, _brass(165, .3), .4), (1.8, _brass(131, .6), .5)])


def goldthreads():
    """Threads shoot up and look around."""
    return _seq(2.8, [*[(.05 + .13 * i, _tone(((0, 262 + 40 * (i % 5)), (.2, 523 + 60 * (i % 5))), .28, .02, .15), .25) for i in range(12)], (2.0, _jelly(200, .4), .4)])


def heaveup():
    """Heave, ho: a net lifts the sky."""
    return _seq(3.0, [(.1, _ooh(131, .6), .7), (.9, _ooh(147, .6), .8), (1.7, _creak(.6, 140, 240), .4), (2.3, _spr(260, .5), .5)])


def goldgel():
    """A spoon taps a hall of jelly."""
    return _seq(2.6, [(.1, _ice(700), .4), (.2, _jelly(90, 1.0), .9), (1.2, _jelly(110, .8), .7), (1.9, _jelly(130, .5), .5)])


def jellyblink():
    """A bear of jelly on a plate blinks."""
    return _seq(2.6, [(.1, _jelly(150, .6), .6), (.9, _peep(620), .5), (1.2, _spr(330, .5), .5), (1.7, _gulp(), .6)])


def coldact():
    """A heavy lid; cold runs up a nose."""
    return _seq(3.0, [(.0, _drum(.7), .6), (.95, _creak(.3, 200, 150), .5), (1.2, _steam(1.2), .6), (1.7, _ice(980), .4), (2.0, _ice(1150), .4), (2.3, _teeth(.6), .5)])


def icetuft():
    """Far south: wind, tweezers, a small green tuft."""
    return _seq(2.8, [(.0, _swish(2.4, 200, 1000), .5), (.9, _click(700), .5), (1.2, _crunch(), .3), (1.7, _ping(988, .6, 8), .25)])


def lunchwait():
    """A bite, a glance at the clock, a knock."""
    return _seq(2.6, [(.1, _crunch(), .5), *[(.6 + .3 * i, _tock(560), .5) for i in range(3)], (1.8, _wood(180, 16), .6), (2.05, _wood(180, 16), .6)])


def thirtyyears():
    """Thirty years in three seconds."""
    return _seq(3.2, [(.0, _swish(2.8, 200, 1300), .5), *[(.05 + 2.6 * (i / 30) ** 1.2, _tock(480 + 12 * i), .4) for i in range(30)], (2.8, _bell(392, .4), .5)])


def icebored():
    """An ice cream yawns."""
    return _seq(2.6, [(.1, _tone(((0, 330), (.5, 494), (1.2, 220)), 1.2, .15, .4), .3), (1.5, _sheet(.15), .5), (1.9, _teeth(.5), .4)])


def twowake():
    """Water; two small barrels roll and stretch."""
    return _seq(3.0, [(.1, _pour(.7), .5), (.9, _roll(.6, 100), .4), (1.7, _creak(.3, 240, 360), .3), (2.0, _creak(.3, 280, 420), .3), (2.4, _peep(640), .4)])


def newspile():
    """Good morning; thirty years of papers fall over."""
    return _seq(3.0, [(.1, _ping([523, 659, 784], .8, 6), .3), (1.0, _sheet(.4), .6), (1.4, _sheet(.5), .7), (1.8, _hit(.25, 100, 700, 14), .7)])


def frosthatch():
    """Drip, crack, a paw."""
    return _seq(2.8, [(.1, _drip(480), .5), (.7, _drip(520), .5), (1.2, _crk(.5), .8), (1.9, _crk(.4), .8), (2.3, _peep(760), .5)])


def thirtycandle():
    """Thirty candles, one breath."""
    return _seq(2.8, [*[(.05 + .04 * i, _hit(.05, 300, 1400, 45), .25) for i in range(20)], (1.2, _swish(.7, 250, 1400), .8), (2.0, _clap(.7, 16), .5)])


def firedoor():
    """A door of iron and red breath."""
    return _seq(2.8, [(.1, _creak(.4, 170, 230), .6), (.5, _motor(1.6, 38, 46), .8), (.6, _steam(1.3), .7), (2.2, _wood(110, 12), .7)])


def hairdry():
    """A dryer hums; he shrinks: plip."""
    return _seq(2.8, [(.0, _motor(1.9, 74, 78), .6), (.1, _swish(1.8, 300, 1300), .4), (2.1, _plop(260), .6)])


def ovenmop():
    """A sponge, a mop, an umbrella."""
    return _seq(2.6, [(.1, _pour(.4), .5), (.6, _swish(.3, 300, 1300), .4), (1.0, _swish(.3, 300, 1300), .4), (1.7, _flap(), .7)])


def twopots():
    """One pot rattles and bangs; the other sleeps."""
    return _seq(3.0, [*[(.05 + .1 * i, _wood(330 + 20 * (i % 3), 26), .4) for i in range(11)], (1.2, _bub(), .8), (1.5, _hit(.2, 90, 700, 16), 1.), (1.6, _steam(.7), .5), (2.5, _peep(400), .25)])


def dialclimb():
    """A needle climbs: hundred, twenty, fifty."""
    return _seq(3.2, [(.0, _creak(2.3, 140, 300), .4), (.6, _bell(392, .6), .5), (1.4, _bell(494, .6), .5), (2.2, _bell(587, .9), .6)])


def sandminutes():
    """Sand runs; somebody hums in an oven."""
    return _seq(2.8, [(.0, _grit(2.2, 70, 600, 1900), .3), (.3, _hum(((0, 262), (.5, 330)), .7, .4), .3), (1.2, _hum(((0, 294), (.5, 262)), .7, .4), .3)])


def cakein():
    """A kiss for a cake."""
    return _seq(2.4, [(.1, _roll(.6, 80), .4), (.8, _wood(150, 14), .6), (1.2, _peep(900), .5), (1.7, _click(700), .4), (1.85, _click(760), .4)])


def burntcake():
    """Smoke; tap: fine; one flake falls: tick."""
    return _seq(2.8, [(.0, _steam(.9), .4), (.6, _crunch(), .5), (1.3, _wood(240, 20), .5), (2.1, _click(600), .6)])


def cakewake():
    """Flowers for one, three sad notes for a cake."""
    return _seq(3.2, [(.0, _clap(1.3), .6), (1.5, _brass(196, .4), .4), (2.0, _brass(185, .4), .4), (2.5, _brass(165, .6), .4)])


def gunroll():
    """Drum roll; a big round mouth; quack, confetti."""
    return _seq(3.0, [(.0, _drum(1.1), .9), (1.5, _hit(.18, 60, 420, 18), .7), (1.7, _brass(349, .14), .5), (1.9, _swish(.5, 400, 1500), .4)])


def labtea():
    """Rain at a window, a spoon in tea, a visor."""
    return _seq(2.8, [(.0, _swish(2.4, 300, 1200), .3), (.5, _ice(820), .3), (.75, _ice(860), .3), (1.6, _wood(260, 22), .5)])


def tubewave():
    """Far down in a tube a very small hello."""
    return _seq(2.4, [(.1, _hum(((0, 98), (.8, 104)), 1.2, .4), .5), (.9, _peep(780), .4), (1.15, _peep(780), .25), (1.4, _peep(780), .14)])


def nylonbullet():
    """A lid opens; gun, dash, sand, drawn in the air."""
    return _seq(2.8, [(.1, _creak(.25, 280, 340), .4), (.7, _tone(((0, 262), (.7, 660)), .75, .04, .1), .35), (1.45, _hit(.12, 200, 1300, 26), .6), (2.0, _click(620), .4)])


def whyecho():
    """An empty tent asks why; one cricket answers."""
    return _seq(2.8, [(.0, _ooh(147, .8, .2), .5), (.5, _boom(70, .7, 3), .3), (1.3, _cric(1.3), 1.)])


def rockworld():
    """A rock comes down on a red world; a barrel rolls out."""
    return _seq(3.2, [(.0, _tone(((0, 523), (1.0, 131)), 1.05, .2, .05), .3), (1.05, _boom(48, 1.3, 2.5), 1.1), (1.3, _grit(.9, 50, 300, 1300), .5), (2.2, _roll(.7, 120), .4)])


def sanddig():
    """Digs like a dog; stops."""
    return _seq(2.8, [*[(.05 + .16 * i, _swish(.15, 350, 1500), .5) for i in range(9)], (1.6, _brass(330, .12), .4), (2.2, _tock(600), .5)])


def threelamps():
    """Three hundred, six hundred, nine hundred; a wall of sand."""
    return _seq(3.2, [(.0, _bee(1.8, 170, .3, 3), .6), (.5, _bell(392, .5), .5), (1.0, _bell(494, .5), .5), (1.5, _bell(659, .6), .5), (2.1, _hit(.3, 90, 800, 12), .8), (2.3, _grit(.7, 40, 300, 1300), .4)])


def bearplane():
    """A sleepy propeller is overtaken."""
    return _seq(3.0, [(.0, _prop(2.7, 20, 22), .6), (.9, _swish(1.0, 250, 1400), .7), (1.9, _peep(700), .5)])


def topopens():
    """The tent opens to the stars; he falls over."""
    return _seq(3.0, [(.0, _creak(.9, 150, 230), .5), (.8, _ping([392, 587, 784, 1175], 1.6, 4), .4), (2.3, _hit(.1, 110, 600, 26), .7)])


def rulerup():
    """A folding ruler clicks out of sight, and comes back."""
    return _seq(3.0, [*[(.05 + .11 * i, _wood(260 + 22 * i, 30), .4) for i in range(12)], (1.8, _swish(.6, 1200, 300), .4), (2.4, _wood(150, 14), .6)])


def laddersky():
    """Rungs, wind, a goose, still more rungs."""
    return _seq(3.2, [*[(.05 + .2 * i, _wood(200 + 10 * (i % 4), 24), .4) for i in range(12)], (.0, _swish(2.8, 200, 1000), .4), (1.3, _brass(294, .16), .4)])


def airends():
    """Tap: here the air ends."""
    return _seq(2.8, [(.3, _ice(760), .6), (.6, _ice(760), .4), (.9, _tone(((0, 330), (1.6, 311)), 1.7, .3, 1.0), .2)])


def suitrack():
    """Clothes fly; a fish in a helmet."""
    return _seq(2.8, [*[(.05 + .25 * i, _swish(.22, 300, 1400), .4) for i in range(5)], (1.4, _bub(), .7), (1.9, _wood(230, 22), .5), (2.3, _sheet(.2), .4)])


def nosuit():
    """Crossed, crossed; a balloon goes; he salutes."""
    return _seq(3.0, [(.1, _pen(.3), .7), (.7, _pen(.3), .7), (1.5, _hit(.07, 180, 1300, 42), .8), (2.1, _tarr(1.2), .4)])


def stoprocket():
    """Stop, stop; the fuse is faster."""
    return _seq(3.0, [(.0, _creak(.4, 220, 330), .5), (.4, _grit(2.2, 80, 600, 1900), .4), (1.0, _swish(.3, 300, 1200), .5), (1.8, _peep(620), .5), (2.1, _peep(680), .5)])


def goldlaunch():
    """A tower of golden smoke; a long, low, warm roar."""
    return _seq(3.8, [(.0, _boom(42, 1.8, 2.2), 1.2), (.1, _motor(3.2, 30, 48), 1.), (.1, _swish(3.4, 120, 900), .9), (2.5, _ping([262, 392], 1.2, 4), .3)])


def cardwait():
    """A small stamp on nothing; stars turn."""
    return _seq(2.8, [(.3, _hit(.06, 140, 700, 36), .6), (1.0, _tone(((0, 392), (.5, 349), (1.2, 294)), 1.4, .08, .7), .3), (2.2, _cric(.5), .5)])


def lidopens():
    """A lid opens; then nothing, only a slow heart."""
    return _seq(3.6, [(.1, _creak(.5, 180, 130), .4), (.8, _swish(.4, 900, 200), .3), (1.4, _heart(1.9), .9)])


def nosound():
    """He bangs two lids, he blows; not one sound."""
    return _seq(2.4, [(.6, _tone(((0, 110), (1.2, 108)), 1.4, .4, .7), .15)])


def bellfades():
    """A ringing clock under glass, thinner, gone."""
    return _seq(3.4, [*[(.05 + .1 * i, _bell(784, .16), .55 * .87 ** i) for i in range(26)], *[(.3 + .55 * i, _swish(.4, 250, 800), .3) for i in range(5)]])


def fishbowl():
    """A bowl on a head: blup."""
    return _seq(2.4, [(.2, _plop(180), .7), (.4, _bub(), .6), (1.0, _hum(((0, 147), (.4, 131)), .5, .4), .4), (1.8, _plop(240), .5)])


def tenbulbs():
    """Ten lamps, and over he goes."""
    return _seq(3.2, [*[(.05 + .19 * i, _tock(420 + 22 * i), .5) for i in range(10)], (2.2, _creak(.3, 220, 150), .4), (2.55, _hit(.18, 80, 500, 18), .8)])


def capsnore():
    """Under the stars somebody snores in a cap."""
    return _seq(3.0, [(.0, _tone(((0, 98), (.6, 131)), .7, .2, .1), .5), (.8, _tone(((0, 392), (.5, 262)), .6, .08, .3), .2), (1.6, _tone(((0, 98), (.6, 131)), .7, .2, .1), .5), (2.3, _tone(((0, 392), (.5, 262)), .6, .08, .3), .2)])


def tensuns():
    """Ten days on a string of lanterns."""
    return _seq(3.4, [*[(.05 + .28 * i, _ping([262, 294, 330, 392, 440, 523, 587, 659, 784, 1047][i], .8, 6), .35) for i in range(10)]])


def capholiday():
    """A suitcase without weight; a sip in round balls."""
    return _seq(2.8, [(.1, _wood(200, 20), .5), (.5, _swish(1.2, 200, 900), .4), (1.0, _bub(), .6), (1.4, _bub(), .5), (2.0, _tone(((0, 330), (.3, 392), (.6, 523)), .7, .05, .3), .25)])


def baresun():
    """The Sun comes over the edge; low, hot, no friend."""
    return _seq(3.6, [(.0, _motor(3.3, 32, 44), .9), (.3, _tone(((0, 98), (2.8, 139)), 3.0, 1.2, .8), .5), (.6, _swish(2.6, 200, 1200), .5)])


def chuteland():
    """A bump in the grass; cloth over a robot."""
    return _seq(3.0, [(.0, _flap(), .6), (.4, _hit(.2, 70, 500, 15), .9), (.9, _swish(.8, 250, 1300), .6), (1.8, _paws(8, .11, 300), .5)])


def dropwait():
    """One drop. A clock. Nothing. Nothing."""
    return _seq(3.6, [(.2, _drip(500), .8), *[(1.0 + .8 * i, _tock(500), .4) for i in range(4)]])


def brimpeek():
    """A hat pulled down; a wheel trembles."""
    return _seq(2.6, [(.1, _hit(.07, 150, 700, 34), .5), (.5, _teeth(1.0), .3), (1.8, _creak(.2, 260, 320), .4)])


def beadcount():
    """One bead, two beads, eight beads; a yawn."""
    return _seq(3.4, [(.1, _click(620), .7), (.8, _click(660), .7), *[(1.4 + .13 * i, _click(700 + 20 * i), .6) for i in range(6)], (2.4, _tone(((0, 392), (.3, 587), (.8, 294)), .85, .1, .3), .3)])


def hatsfly():
    """Hats fly, brass, applause."""
    return _seq(3.4, [(.0, _tarr(), .9), (.2, _ooh(262, .9), .9), (.6, _clap(2.5, 30), 1.), (1.2, _tarr(1.5), .5)])


def sevenheads():
    """Heads pop up in time."""
    return _seq(2.8, [*[(.1 + .22 * i, _plop(200 + 28 * i), .5) for i in range(7)], (1.9, _ice(760), .4), (2.2, _ice(820), .4)])


def quietbeds():
    """A hat comes off; claws count slower."""
    return _seq(3.2, [(.1, _swish(.3, 200, 800), .4), (.8, _click(420), .5), (1.4, _click(400), .45), (2.3, _click(380), .4), (.5, _tone(((0, 165), (2.2, 147)), 2.5, .5, 1.), .25)])


def dawnpaw():
    """Dawn; in the last bed a paw moves."""
    return _seq(3.4, [(.0, _tone(196, 2.8, .7, 1.2), .2), (1.4, _click(560), .4), (2.0, _ping([392, 494, 587], 1.2, 5), .3)])


def parasolwalk():
    """Small steps under a paper parasol."""
    return _seq(3.0, [(.0, _flap(), .3), *[(.3 + .28 * i, _click(460 + 30 * (i % 2)), .4) for i in range(8)], (1.2, _tone(((0, 330), (.4, 392), (.8, 330)), 1.0, .1, .4), .22)])


def eggpop():
    """Five golden eggs go pop like corn."""
    return _seq(2.8, [*[(.1 + .32 * i, _plop(260 + 40 * i), .6) for i in range(5)], *[(.14 + .32 * i, _crk(.15), .5) for i in range(5)], (2.0, _peep(840), .5), (2.2, _peep(940), .4)])


def cubclass():
    """A pointer taps a picture; five small salutes."""
    return _seq(2.6, [(.1, _wood(280, 24), .5), (.4, _wood(280, 24), .5), *[(1.0 + .13 * i, _click(560 + 30 * i), .5) for i in range(5)], (1.9, _tone(((0, 330), (.4, 262)), .6, .06, .3), .25)])


def bearbook():
    """How to be a bear: one empty page."""
    return _seq(2.6, [(.1, _creak(.3, 230, 270), .4), (.7, _sheet(.5), .7), (1.4, _swish(.3, 600, 1600), .3), (1.9, _tone(((0, 262), (.25, 330)), .4, .03, .2), .25)])


def colander():
    """Spoons as antennae; a saucer lands: no."""
    return _seq(3.2, [(.0, _tone(((0, 392), (.4, 523), (.8, 392), (1.2, 523)), 1.4, .1, .3), .25), (1.4, _hit(.2, 90, 600, 16), .7), (1.8, _creak(.25, 260, 340), .4), (2.4, _peep(420), .4), (2.6, _peep(380), .4)])


def dropsofa():
    """A house of water draws in; click, light off."""
    return _seq(3.0, [(.0, _bub(), .5), (.4, _sheet(.25), .5), (1.2, _gulp(), .5), (1.7, _creak(.3, 240, 180), .3), (2.4, _click(560), .7)])


def rainstop():
    """A bus stop waits for rain: plip... all of it."""
    return _seq(3.4, [(.3, _drip(520), .7), (1.0, _drip(480), .6), (1.3, _swish(1.9, 300, 1300), .6), *[(1.4 + .14 * i, _drip(440 + 30 * (i % 5)), .4) for i in range(12)]])


def oneshield():
    """Frost, flame, a star: one shield turns them all."""
    return _seq(3.0, [(.2, _ice(880), .6), (.8, _steam(.4), .5), (1.0, _ice(700), .6), (1.6, _ping([1047, 1568], .6, 7), .4), (2.1, _tone(262, .8, .01, .6), .35)])


def roofgym():
    """A whistle; a very small run round a roof."""
    return _seq(2.8, [(.1, _tone(((0, 988), (.12, 1047), (.3, 988)), .35, .02, .08), .3), (.6, _paws(16, .09, 420), .7), (2.2, _wood(300, 24), .5)])


def portraits():
    """A long hall of grandfathers; each one winks."""
    return _seq(3.2, [(.0, _tone(((0, 131), (2.6, 98)), 2.8, .5, .9), .35), *[(.4 + .5 * i, _click(640 - 50 * i), .5) for i in range(5)]])


def sevenlamps():
    """Switch after switch; seven lamps hum; cheers."""
    return _seq(3.2, [*[(.05 + .2 * i, _wood(200 + 14 * i, 22), .5) for i in range(7)], (.6, _motor(2.3, 50, 58), .5), (1.6, _clap(1.4), .7)])


def plugsout():
    """Plug after plug; dark."""
    return _seq(2.6, [*[(.1 + .3 * i, _plop(220 - 16 * i), .6) for i in range(5)], (1.7, _tone(((0, 247), (.6, 123)), .7, .02, .3), .35)])


def stovecase():
    """A stove as evidence; two thermometers fly."""
    return _seq(2.8, [(.0, _roll(.9, 56), .7), (1.0, _wood(130, 14), .6), (1.6, _swish(.25, 300, 1400), .5), (2.0, _swish(.25, 300, 1400), .5), (2.4, _ice(700), .4)])


def dryandwet():
    """One sleeps over a flame; one runs in a wheel."""
    return _seq(3.0, [(.0, _hum(((0, 131), (.6, 123)), .8, .4), .4), (.9, _creak(.25, 260, 300), .3), (1.3, _creak(.25, 260, 300), .3), (.8, _paws(18, .1, 440), .6), (2.6, _tone(((0, 294), (.3, 220)), .4, .03, .2), .3)])


def hatfan():
    """A hat fans a warm bear."""
    return _seq(2.6, [*[(.05 + .38 * i, _swish(.32, 200, 900), .5) for i in range(6)], (1.7, _drip(460), .4)])


def body37():
    """A glass tube rises: thirty seven."""
    return _seq(2.6, [(.0, _tone(((0, 220), (1.2, 440)), 1.3, .1, .1), .3), (1.35, _bell(440, .9), .5), (2.1, _click(520), .4)])


def warmbout():
    """A bell; a sunny day only waves; he falls."""
    return _seq(3.0, [(.1, _bell(523, .7), .6), (.4, _bell(523, .7), .5), (1.3, _peep(620), .4), (1.9, _tone(((0, 392), (.4, 131)), .45, .02, .06), .35), (2.3, _hit(.2, 80, 500, 16), .8)])


def halfday():
    """A day goes over the field; they fold down."""
    return _seq(3.4, [(.0, _tone(((0, 165), (1.5, 196), (3., 131)), 3.2, .6, .9), .3), *[(.6 + .42 * i, _hit(.08, 110, 520, 30), .4) for i in range(5)]])


def leafshade():
    """Alarm, buckets; then a leaf, and quiet."""
    return _seq(3.2, [(.0, _paws(10, .08, 300), .6), (.5, _pour(.5), .5), (1.0, _pour(.4), .5), (1.5, _swish(.8, 1100, 250), .6), (2.4, _drip(420), .5), (2.8, _click(560), .4)])


def pawtwitch():
    """A paw twitches, twice; a robot lets go of his breath."""
    return _seq(3.0, [(.2, _click(560), .5), (.6, _click(600), .5), (1.2, _swish(.4, 250, 1000), .3), (1.7, _tone(((0, 294), (.7, 196)), .9, .06, .4), .35), (2.6, _drip(400), .4)])


def earthscarf():
    """A scarf unwound from the Earth."""
    return _seq(3.0, [(.0, _swish(1.6, 200, 900), .5), (1.7, _tone(((0, 131), (.8, 147)), 1.0, .2, .4), .35), (2.3, _drip(440), .5)])


def spylens():
    """Behind a curtain; pens write."""
    return _seq(2.8, [(.0, _swish(.5, 300, 1300), .4), (.6, _pen(1.6), .5), (1.6, _creak(.2, 280, 300), .3), (2.4, _peep(500), .3)])


def bottlebeds():
    """Small bottles breathe asleep."""
    return _seq(3.4, [*[(.1 + .8 * i, _swish(.6, 200, 700), .35) for i in range(4)], *[(.3 + .55 * i, _tone([523, 440, 392, 330, 262][i], .6, .1, .35), .2) for i in range(5)]])


def ropebridge():
    """One wheel on a hanging bridge."""
    return _seq(3.0, [*[(.05 + .22 * i, _wood(230 + 18 * (i % 3), 24), .4) for i in range(11)], (.4, _creak(.5, 170, 210), .3), (1.6, _creak(.5, 200, 160), .3), (.0, _swish(2.8, 180, 800), .3)])


def bottlewake():
    """One drop; a light unfolds in a bottle."""
    return _seq(3.2, [(.3, _drip(520), .8), (.6, _ping([392, 523, 659, 784], 1.8, 4), .4), (2.0, _tone(((0, 330), (.5, 523)), .8, .12, .4), .22)])


def skiprope():
    """A rope, two feet, a laugh far off."""
    return _seq(3.0, [*[(.1 + .4 * i, _swish(.25, 300, 1200), .4) for i in range(6)], *[(.3 + .4 * i, _hit(.05, 130, 600, 40), .5) for i in range(6)], (2.6, _bell(440, .4), .3)])


def smallstatue():
    """A huge plinth, a very small hero; a pigeon salutes."""
    return _seq(3.2, [(.0, _tarr(.75), .5), (1.2, _ping([523, 784], .9, 6), .3), (1.9, _wing(), .5), (2.3, _wing(), .4), (2.7, _peep(420), .3)])


def hatwalks():
    """A face in a hat; then the hat walks away."""
    return _seq(3.0, [(.1, _tone(((0, 262), (.6, 196)), .8, .05, .4), .35), (1.2, _hit(.08, 130, 600, 34), .6), (1.6, _paws(12, .1, 360), .7)])


def barswing():
    """A bar with two wheels of iron; it bends; he makes a swing of it."""
    return _seq(3.4, [(.0, _drum(.9), .7), (1.0, _creak(.7, 130, 210), .6), (2.0, _hit(.16, 80, 500, 18), .7), (2.3, _creak(.4, 240, 300), .35), (2.8, _creak(.4, 300, 240), .35)])


def yearchair():
    """Years go over a chair; one blink."""
    return _seq(3.2, [(.0, _swish(1.2, 200, 1100), .4), (.9, _tone(((0, 392), (.4, 523)), .6, .06, .3), .22), (1.5, _swish(1.3, 1000, 250), .4), (2.7, _click(640), .6)])


def paperstorm():
    """A paper sun, a crank, paper rain."""
    return _seq(3.2, [*[(.05 + .2 * i, _creak(.12, 260 + 20 * (i % 2), 280), .35) for i in range(7)], (.8, _wood(170, 16), .6), (1.6, _grit(1.4, 34, 500, 1700), .5), (2.6, _ping([523, 784], .5, 7), .3)])


def oldwall():
    """Evening at an old wall; closer, and closer."""
    return _seq(3.2, [(.0, _cric(1.2), .7), (.8, _swish(1.6, 180, 900), .5), (2.5, _peep(820), .5)])


def thousandlens():
    """A thousand small lenses; one wave back."""
    return _seq(3.4, [*[(.05 + .07 * i, _ice(R.uniform(620, 1100), .4), .3) for i in range(18)], (1.5, _peep(860), .5), (1.9, _creak(.3, 240, 180), .4), (2.4, _hit(.2, 90, 600, 16), .8)])


def wheredab():
    """Under the drum, behind an ear, in a collar; silence."""
    return _seq(3.0, [(.1, _wood(200, 18), .5), (.7, _swish(.25, 300, 1200), .4), (1.2, _sheet(.2), .5), (2.0, _tone(((0, 220), (.8, 208)), .9, .1, .4), .25)])


def nobodymove():
    """All stand still: one fly goes by."""
    return _seq(3.0, [(.0, _hit(.1, 120, 700, 30), .7), (.4, _bee(2.4, 185, .3, 3), .5)])


def bearband():
    """A march for very small instruments."""
    return _seq(4.2, [*[(.0 + .3 * i, _hit(.1, 80, 420, 24) if i % 2 == 0 else _hit(.05, 260, 1300, 55), .7) for i in range(13)], *[(.0 + .3 * i, _brass([392, 392, 523, 392, 659, 523, 784, 659, 587, 523, 494, 523][i], .22), .4) for i in range(12)], (2.6, _clap(1.5, 26), .7)])


def tallmark():
    """A strip of paper ticks out; one mark taller than all; a circle."""
    return _seq(4.0, [(.0, _hum(((0, 98), (3., 104)), 3.4, .4), .3), *[(.1 + .13 * i, _click(460), .4) for i in range(16)], (1.5, _tone(((0, 392), (1.4, 415)), 1.7, .4, .5), .35), (3.0, _pen(.6), .8), (3.5, _boom(46, .5, 2.5), .6)])


NEW = {f.__name__: f for f in (
    tentopen, emptyring, hatcushion, wheelhalt, hankyghost, halfmill, thousandtix, biglens, eightpaws, candlestudy, cardmonster, slowstep, stopbeard, nightruns, glasspaws, clawclick, eightslip,
    threeports, cardrop, greenroof, honeyno, twoneedles, greenjuice, skinsplit, goldballs, eggcradle, sockhouse, bathgone, forestdries, tuntok, clockstops, nopulse, thirddoor, pausebig,
    onedropplay, shakeoff, oilscream, bearzip, celltent, plugpull, roofpress, goldthreads, heaveup, goldgel, jellyblink, coldact, icetuft, lunchwait, thirtyyears, icebored, twowake, newspile,
    frosthatch, thirtycandle, firedoor, hairdry, ovenmop, twopots, dialclimb, sandminutes, cakein, burntcake, cakewake, gunroll, labtea, tubewave, nylonbullet, whyecho, rockworld, sanddig,
    threelamps, bearplane, topopens, rulerup, laddersky, airends, suitrack, nosuit, stoprocket, goldlaunch, cardwait, lidopens, nosound, bellfades, fishbowl, tenbulbs, capsnore, tensuns,
    capholiday, baresun, chuteland, dropwait, brimpeek, beadcount, hatsfly, sevenheads, quietbeds, dawnpaw, parasolwalk, eggpop, cubclass, bearbook, colander, dropsofa, rainstop, oneshield,
    roofgym, portraits, sevenlamps, plugsout, stovecase, dryandwet, hatfan, body37, warmbout, halfday, leafshade, pawtwitch, earthscarf, spylens, bottlebeds, ropebridge, bottlewake, skiprope,
    smallstatue, hatwalks, barswing, yearchair, paperstorm, oldwall, thousandlens, wheredab, nobodymove, bearband, tallmark)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def u01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("tentopen", .05, 0), ("emptyring", w(1) - .15, 0), ("hatcushion", w(2) - .15, 0), ("wheelhalt", w(3) - .15, 0), ("hankyghost", w(4) - .15, 0),
             ("halfmill", w(5) - .15, 0), ("thousandtix", w(6) - .15, 0), ("biglens", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("eightpaws", w(8) - .15, 0)])


def u02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("candlestudy", .05, 0), ("cardmonster", w(1) - .15, 0), ("slowstep", w(2) - .15, 0), ("stopbeard", w(3) - .15, 0), ("nightruns", w(4) - .15, 0),
             ("glasspaws", w(5) - .15, 0), ("clawclick", w(6) - .15, 0), ("eightslip", w(7) - .15, 0), ("threeports", w(8) - .15, 0)])


def u03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("cardrop", .05, 0), ("greenroof", w(1) - .15, 0), ("honeyno", w(2) - .15, 0), ("twoneedles", w(3) - .15, 0), ("greenjuice", w(4) - .15, 0),
             ("skinsplit", w(5) - .15, 0), ("goldballs", w(6) - .15, 0), ("eggcradle", w(7) - .15, 0), ("sockhouse", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def u04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("bathgone", .05, 0), ("forestdries", w(1) - .15, 0), ("tuntok", w(2) - .15, 0), ("clockstops", w(3) - .15, 0), ("nopulse", w(4) - .15, 0),
             ("thirddoor", w(5) - .15, 0), ("pausebig", w(6) - .15, 0), ("onedropplay", w(7) - .15, 0), ("shakeoff", w(8) - .15, 0)])


def u05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("oilscream", .05, 0), ("bearzip", w(1) - .15, 0), ("celltent", w(2) - .15, 0), ("plugpull", w(3) - .15, 0), ("roofpress", w(4) - .15, 0),
             ("goldthreads", w(5) - .15, 0), ("heaveup", w(6) - .15, 0), ("goldgel", w(7) - .15, 0), ("jellyblink", w(8) - .15, 0)])


def u06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("coldact", .05, 0), ("icetuft", w(1) - .15, 0), ("lunchwait", w(2) - .15, 0), ("thirtyyears", w(3) - .15, 0), ("icebored", w(4) - .15, 0),
             ("twowake", w(5) - .15, 0), ("newspile", w(6) - .15, 0), ("frosthatch", w(7) - .15, 0), ("thirtycandle", w(8) - .15, 0)])


def u07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("firedoor", .05, 0), ("hairdry", w(1) - .15, 0), ("ovenmop", w(2) - .15, 0), ("twopots", w(3) - .15, 0), ("dialclimb", w(4) - .15, 0),
             ("sandminutes", w(5) - .15, 0), ("cakein", w(6) - .15, 0), ("burntcake", w(7) - .15, 0), ("cakewake", w(8) - .15, 0)])


def u08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("gunroll", .05, 0), ("labtea", w(1) - .15, 0), ("tubewave", w(2) - .15, 0), ("nylonbullet", w(3) - .15, 0), ("whyecho", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("rockworld", w(5) - .15, 0), ("sanddig", w(6) - .15, 0), ("threelamps", w(7) - .15, 0), ("bearplane", w(8) - .15, 0)])


def u09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("topopens", .05, 0), ("rulerup", w(1) - .15, 0), ("laddersky", w(2) - .15, 0), ("airends", w(3) - .15, 0), ("suitrack", w(4) - .15, 0),
             ("nosuit", w(5) - .15, 0), ("stoprocket", w(6) - .15, 0), ("goldlaunch", w(7) - .15, 0), ("cardwait", w(8) - .15, 0)])


def u10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("lidopens", .05, 0), ("nosound", w(1) - .15, 0), ("bellfades", w(2) - .15, 0), ("fishbowl", w(3) - .15, 0), ("tenbulbs", w(4) - .15, 0),
             ("capsnore", w(5) - .15, 0), ("tensuns", w(6) - .15, 0), ("capholiday", w(7) - .15, 0), ("baresun", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def u11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("chuteland", .05, 0), ("dropwait", w(1) - .15, 0), ("brimpeek", w(2) - .15, 0), ("beadcount", w(3) - .15, 0), ("hatsfly", w(4) - .15, 0),
             ("sevenheads", w(5) - .15, 0), ("quietbeds", w(6) - .15, 0), ("sting", w(6, -1), -10), ("dawnpaw", w(7) - .15, 0), ("parasolwalk", w(8) - .15, 0)])


def u12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("eggpop", .05, 0), ("cubclass", w(1) - .15, 0), ("bearbook", w(2) - .15, 0), ("colander", w(3) - .15, 0), ("dropsofa", w(4) - .15, 0),
             ("rainstop", w(5) - .15, 0), ("oneshield", w(6) - .15, 0), ("roofgym", w(7) - .15, 0), ("portraits", w(8) - .15, 0)])


def u13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("sevenlamps", .05, 0), ("plugsout", w(1) - .15, 0), ("stovecase", w(2) - .15, 0), ("dryandwet", w(3) - .15, 0), ("hatfan", w(4) - .15, 0),
             ("body37", w(5) - .15, 0), ("warmbout", w(6) - .15, 0), ("halfday", w(7) - .15, 0), ("leafshade", w(8) - .15, 0)])


def u14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("pawtwitch", .05, 0), ("earthscarf", w(1) - .15, 0), ("spylens", w(2) - .15, 0), ("sting", w(2, -1), -10), ("bottlebeds", w(3) - .15, 0),
             ("ropebridge", w(4) - .15, 0), ("bottlewake", w(5) - .15, 0), ("skiprope", w(6) - .15, 0), ("smallstatue", w(7) - .15, 0), ("hatwalks", w(8) - .15, 0)])


def u15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("barswing", .05, 0), ("yearchair", w(1) - .15, 0), ("paperstorm", w(2) - .15, 0), ("oldwall", w(3) - .15, 0), ("thousandlens", w(4) - .15, 0),
             ("wheredab", w(5) - .15, 0), ("nobodymove", w(6) - .15, 0), ("bearband", w(7) - .15, 0), ("tallmark", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"u{i:02d}": globals()[f"u{i:02d}"] for i in range(1, 16)}
