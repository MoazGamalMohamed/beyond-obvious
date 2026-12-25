"""Story sounds of film 52, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A fire brigade in the desert: a low, soft fire that crackles, gas that bubbles and bows, sand, sheets of rock, old engines, a hiss.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 51."""
import numpy as np
import sfx as FX
import f51_sound                                                   # registers the sounds of films 5 to 51 as well
from f41_sound import _seq, _env, _g, _tone, _drip, _flap, _plop
from f42_sound import _click, _wood, _sheet, _peep, _hum
from f43_sound import _wing, _pour, _grit, _tock, _bub, _brass, _crunch
from f44_sound import _jelly, _prop, _bell, _pen, _sea, _gulp, _roll
from f46_sound import _swish, _ping, _clap, _drum, _ooh, _paws, _tarr, _heart, _spr
from f45_sound import _ice, _shat, _crk, _teeth, _bee, _cric, _steam, _motor
from f32_sound import _noise, _add, _t, _z, _hit, moves, _creak, _boom
from f32_sound import _ping as _one

from f48_sound import _glow, _needle, _tin, _caw



from f50_sound import _pop49, _slosh, _sonar, _whale50


from f50_sound import _pop49, _slosh, _sonar, _whale50

SR = FX.SR
R = np.random.default_rng(52000)
sin, pi = np.sin, np.pi


def _fire52(d=2., k=9):
    """A big soft fire: a breathing low rumble and round crackles, k of them a second."""
    n = int(d * SR)
    t = np.arange(n) / SR
    q = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(np.fft.rfft(R.standard_normal(n)) * np.where(q > 40, 1 / (1 + (q / 260) ** 2), 0), n)
    x = x / abs(x).max() * .5 * (.75 + .25 * sin(2 * pi * .9 * t + 1))
    for _ in range(int(d * k)):
        a = R.integers(0, max(1, n - 1400))
        s = np.arange(1200) / SR
        x[a:a + 1200] += (R.uniform(.05, .22) * np.exp(-s * 160) * sin(2 * pi * R.uniform(380, 1300) * s))[:n - a]
    f = int(min(.18 * SR, n / 3))
    x[:f] *= np.linspace(0, 1, f)
    x[-f:] *= np.linspace(1, 0, f)
    return x


def hotline():
    """A telephone that hops; somebody falls out of a hammock."""
    return _seq(3.8, [*[(.0 + .8 * i, _bell(587, .5), .6) for i in range(3)], *[(.1 + .2 * i, _tin(260), .25) for i in range(9)], (2.4, _hit(.12, 80, 420, 20), .7), (2.9, _click(420), .5)])


def poleslide():
    """A slide down a pole; one boot, one helmet."""
    return _seq(3.4, [(.0, _swish(.9, 900, 200), .5), (.9, _hit(.08, 110, 460, 26), .6), (1.4, _hit(.09, 100, 420, 24), .6), (2.0, _tin(330), .5)])


def maproll():
    """A map rolls out of the door and over the dunes."""
    return _seq(3.8, [(.0, _sheet(.5), .6), (.5, _roll(2.2), .4), (.6, _swish(2.2, 160, 700), .4), (2.9, _fire52(.9), .3)])


def madwatch():
    """A pocket watch runs like mad."""
    return _seq(3.6, [(.0, _motor(3.2, 62, 80), .3), *[(.1 + .12 * i, _tock(), .4) for i in range(18)], (2.6, _spr(262, .5), .5)])


def calendarstorm():
    """A storm of calendar leaves."""
    return _seq(3.8, [(.0, _swish(2.8, 160, 900), .5), *[(.1 + .14 * i, _sheet(.18), .4) for i in range(18)], (3.0, _pop49(240), .4)])


def shoutblast():
    """A shout; cups lie down like dominoes."""
    return _seq(3.6, [(.0, _brass(196, .8), .5), (.1, _swish(.9, 200, 800), .5), *[(1.0 + .16 * i, _tin(280 + 14 * i), .35) for i in range(9)]])


def dustscarf():
    """A breath over dust; a spider leaves, offended."""
    return _seq(3.6, [(.2, _swish(.9, 300, 800), .7), (1.4, _peep(420), .25), *[(1.8 + .15 * i, _click(360), .3) for i in range(8)]])


def ladderroof():
    """A ladder shoots out through the roof; tiles rain."""
    return _seq(3.8, [(.0, _creak(.6, 140, 220), .5), (.6, _swish(.4, 180, 900), .6), (.95, _hit(.14, 80, 420, 18), .8), *[(1.4 + .2 * i, _wood(230 + 20 * (i % 3), 22), .4) for i in range(8)], (3.2, _tin(330), .5)])


def duneengine():
    """A small engine with its bell goes over a dune."""
    return _seq(4.2, [(.0, _motor(4.0, 54, 60), .4), *[(.3 + .7 * i, _bell(523, .5), .4) for i in range(5)], (2.4, _fire52(1.6), .25)])


def rimpeek():
    """Deep in the fire; two helmets look over the rim."""
    return _seq(3.8, [(.0, _fire52(3.6), .6), (1.0, _pop49(240), .3), (2.0, _pop49(280), .3)])


def yellowtape():
    """A tape runs over a gap and begins to smoke."""
    return _seq(3.6, [(.0, _motor(2.0, 70, 84), .3), (.0, _fire52(3.2), .3), (2.3, _steam(.9), .4)])


def sixbuses():
    """Six old buses on two cables."""
    return _seq(4.0, [(.0, _motor(3.8, 46, 50), .45), (.8, _creak(1.6, 130, 90), .4), (3.0, _brass(220, .4), .3), (3.4, _brass(175, .5), .3)])


def housecrane():
    """A house of ten floors goes down on a hook."""
    return _seq(4.0, [(.0, _motor(3.2, 58, 48), .4), (.4, _creak(1.4, 160, 110), .4), (3.3, _hit(.16, 60, 300, 12), .7), (3.5, _tin(300), .3)])


def hornhelmet():
    """A brass horn swallows a helmet."""
    return _seq(3.6, [(.0, _fire52(3.4), .5), (.8, _brass(131, 1.0), .5), (2.2, _hit(.08, 110, 460, 26), .5), (2.5, _brass(117, .7), .4)])


def shyjet():
    """A proud engine grows quiet."""
    return _seq(4.0, [(.0, _swish(1.6, 160, 900), .7), (.0, _motor(1.7, 90, 130), .4), (1.7, _fire52(2.0), .7), (2.2, _motor(1.0, 120, 50), .2), (3.2, _sheet(.5), .4)])


def countbeads():
    """Beads run and fly from the wire."""
    return _seq(3.6, [*[(.2 + .32 * i, _wood(300 + 16 * i, 26), .5) for i in range(7)], (2.5, _spr(294, .4), .4), *[(2.7 + .1 * i, _wood(360, 30), .3) for i in range(7)]])


def fieldofire():
    """A flight low over a field of flames."""
    return _seq(3.8, [(.0, _fire52(3.6), .7), (.2, _swish(3.0, 120, 600), .4)])


def browsrise():
    """Somebody very big wakes up."""
    return _seq(4.2, [(.0, _fire52(4.0), .4), (.6, _hum(((0, 65), (2.0, 78)), 2.2, .4), .6), (2.8, _hit(.07, 120, 460, 28), .4), (3.3, _tin(290), .4)])


def buckethammer():
    """Round and round; a tongue of water flies."""
    return _seq(3.8, [*[(.0 + .5 * i, _swish(.45, 200, 800), .5) for i in range(4)], (2.1, _swish(1.3, 700, 180), .5), (2.4, _slosh(1.2), .5)])


def steamhill():
    """A hill of steam; one drop."""
    return _seq(3.8, [(.0, _steam(1.8), .7), (.2, _swish(1.8, 160, 800), .5), (2.8, _drip(520), .6), (3.1, _steam(.25), .4)])


def sixholes():
    """Little fires duck and look out."""
    return _seq(4.0, [*[(.1 + .42 * i, _steam(.25), .4) for i in range(7)], *[(.3 + .42 * i, _pop49(260 + 24 * i), .4) for i in range(7)], (3.4, _peep(480), .3)])


def pocketsout():
    """Pockets are turned out: a boiled egg."""
    return _seq(3.6, [(.2, _sheet(.4), .5), (.8, _sheet(.4), .5), (1.6, _ooh(147, .5), .3), (2.5, _tin(300), .4), (3.0, _wood(280, 26), .4)])


def pipestraw():
    """A log is refused; a sip through a pipe."""
    return _seq(4.0, [(.0, _tin(340), .4), (.5, _wood(180, 16), .6), (1.3, _creak(.5, 150, 210), .4), (1.9, _slosh(1.5), .4), *[(1.9 + .2 * i, _bub(), .4) for i in range(8)], (3.5, _hum(((0, 98), (.5, 82)), .7, .4), .5)])


def crackrivers():
    """Cracks like rivers, bubbles in a hurry."""
    return _seq(3.8, [(.0, _hum(((0, 73), (3.0, 65)), 3.4, .4), .4), *[(.2 + .22 * i, _bub(), .4) for i in range(15)]])


def stairqueue():
    """A queue on a stair without an end."""
    return _seq(3.8, [*[(.1 + .42 * i, _pop49(200 + 12 * (i % 4)), .35) for i in range(9)], *[(.3 + .84 * i, _sheet(.15), .3) for i in range(4)], (3.0, _creak(.5, 140, 180), .3)])


def juggledmoon():
    """Sun and moon like balls of a juggler."""
    return _seq(3.8, [*[(.0 + .45 * i, _swish(.42, 260, 800), .4) for i in range(8)], *[(.2 + .9 * i, _tin(320), .3) for i in range(4)], (.0, _fire52(3.6), .25)])


def showercap():
    """A shower that nobody minds; a hum."""
    return _seq(4.0, [(.0, _pour(3.6, 240, 1000), .5), (.6, _hum(((0, 98), (.8, 123), (1.6, 110), (2.6, 98)), 3.0, .4), .6), (3.3, _peep(330), .3)])


def nothingsign():
    """A glass as big as a wheel; nothing."""
    return _seq(3.4, [(.2, _swish(.5, 220, 800), .4), (1.0, _creak(.4, 200, 260), .3), (2.0, _ooh(220, .4), .3), (2.8, _click(400), .4)])


def twojars():
    """Two empty jars; a windmill turns."""
    return _seq(3.6, [(.2, _bell(660, .3), .4), (.9, _bell(554, .3), .4), (1.6, _swish(1.6, 240, 700), .4), (1.7, _prop(1.5), .25)])


def eggthrone():
    """A green egg waves; a plant faints."""
    return _seq(3.8, [(.0, _hum(((0, 110), (1.4, 92)), 1.6, .4), .5), (1.4, _slosh(.7), .3), (2.0, _creak(.5, 240, 120), .4), (2.9, _hit(.09, 100, 420, 24), .5)])


def perfumedrop():
    """A drop on every head."""
    return _seq(4.0, [(.0, _motor(3.8, 50, 52), .3), *[(.4 + .72 * i, _drip(480 + 20 * i), .5) for i in range(5)], *[(.6 + .72 * i, _pop49(210), .3) for i in range(5)]])


def clothespeg():
    """A peg as big as a crocodile."""
    return _seq(3.4, [(.2, _creak(.5, 150, 260), .5), (.8, _hit(.08, 130, 520, 28), .7), (1.6, _brass(294, .3), .2), (2.4, _creak(.4, 200, 160), .3)])


def bellnose():
    """Tiptoe; a nose sniffs; the bell rings."""
    return _seq(3.8, [*[(.1 + .32 * i, _pop49(180 + 6 * i), .25) for i in range(6)], (2.0, _swish(.25, 300, 700), .5), (2.35, _swish(.25, 300, 700), .5), *[(2.8 + .16 * i, _bell(587, .3), .4) for i in range(5)]])


def stiffsocks():
    """Forty socks go stiff."""
    return _seq(3.8, [(.0, _swish(1.6, 220, 700), .3), *[(.4 + .24 * i, _click(300 + 10 * i), .4) for i in range(11)], (3.0, _bee(.6), .2)])


def onewheel():
    """Feet: none. Wheel: one."""
    return _seq(3.4, [(.2, _sheet(.4), .4), (.9, _pen(.4), .5), (1.6, _pen(.3), .5), (2.3, _motor(.8, 80, 96), .3)])


def stiffsock():
    """A sock that stands on its own."""
    return _seq(3.8, [(.0, _swish(.5, 240, 800), .5), (.8, _wood(220, 22), .6), (1.6, _creak(.8, 220, 120), .4), (2.6, _hit(.18, 60, 320, 12), .7), (3.3, _click(380), .3)])


def desertcarpet():
    """The desert is lifted by its hem."""
    return _seq(3.8, [(.0, _sheet(.6), .5), (.2, _swish(1.0, 140, 700), .5), (1.2, _sea(1.4), .5), (2.6, _hit(.16, 60, 320, 14), .6)])


def oldseadance():
    """The small ones dance."""
    return _seq(4.0, [*[(.0 + .5 * i, _hit(.1, 70, 300, 18), .3) for i in range(8)], *[(.25 + .5 * i, _pop49((262, 330, 392, 330)[i % 4]), .3) for i in range(8)], (.0, _slosh(3.0), .3)])


def ghostsea():
    """A sea that is no longer there."""
    return _seq(4.0, [(.0, _sea(3.8), .6), (1.0, _whale50(1.6, .8), .3), (3.0, _drip(420), .4)])


def shellsnow():
    """Small shells fall like snow."""
    return _seq(4.0, [(.0, _hum(((0, 98), (3.4, 73)), 3.6, .4), .4), *[(.4 + .4 * i, _bell(440 - 18 * i, .3), .2) for i in range(8)]])


def sleeperblanket():
    """A blanket over the sleepers."""
    return _seq(3.8, [(.0, _swish(1.4, 120, 480), .5), (1.6, _sheet(.4), .4), (2.4, _hit(.1, 80, 340, 18), .4), (3.0, _hum(((0, 82), (.6, 73)), .7, .4), .4)])


def slabfall():
    """Slab upon slab."""
    return _seq(4.0, [*[(.1 + .62 * i, _hit(.2, 50, 280, 10), .8) for i in range(6)], *[(.2 + .62 * i, _boom(50, .6, 2.), .4) for i in range(6)]])


def bighourglass():
    """An hourglass as big as a house turns over."""
    return _seq(4.0, [(.0, _creak(.9, 110, 160), .5), (1.0, _boom(48, .8, 2.), .5), (1.4, _swish(2.4, 260, 700), .5)])


def rockkettle():
    """The earth as a kettle."""
    return _seq(4.0, [(.0, _hum(((0, 65), (3.0, 82)), 3.4, .4), .5), *[(.4 + .3 * i, _bub(), .4) for i in range(10)], (2.8, _steam(.9), .4)])


def snailwaiter():
    """A very slow waiter."""
    return _seq(4.2, [*[(.0 + .6 * i, _tin(300), .2) for i in range(6)], (.0, _slosh(1.0), .2), (3.5, _bell(523, .5), .4)])


def suspectwall():
    """Suspects before a lamp."""
    return _seq(3.8, [(.0, _click(420), .5), *[(.4 + .3 * i, _wood(240, 22), .35) for i in range(6)], (2.6, _swish(.3, 300, 700), .4), (3.0, _steam(.3), .3)])


def oldprojector():
    """An old projector rattles."""
    return _seq(3.8, [*[(.0 + .11 * i, _click(300), .28) for i in range(32)], (.0, _motor(3.6, 66, 66), .2), (2.4, _crunch(), .3)])


def teapotflies():
    """Things fly out of a ditch; a cross mole."""
    return _seq(4.0, [*[(.2 + .42 * i, _grit(.2), .5) for i in range(7)], (.8, _tin(280), .4), (1.7, _brass(175, .3), .3), (2.4, _wood(220, 18), .4), (3.3, _ooh(131, .4), .3)])


def politegenie():
    """A hiss; a green giant bows."""
    return _seq(4.0, [(.0, _steam(1.0), .6), (.6, _hum(((0, 73), (1.4, 98)), 1.8, .4), .6), (2.6, _hit(.1, 70, 300, 18), .4), (2.9, _hit(.1, 70, 300, 18), .4), (3.2, _hit(.1, 70, 300, 18), .4)])


def candlebowl():
    """A dive with a glass bowl over a candle."""
    return _seq(3.8, [(.0, _ooh(262, .6), .3), (1.0, _swish(.6, 200, 900), .5), (1.65, _bell(494, .4), .5), (2.4, _drip(400), .3), (3.0, _hum(((0, 131), (.5, 98)), .6, .4), .3)])


def biscuitground():
    """The ground cracks like a biscuit and sinks."""
    return _seq(4.2, [(.0, _crunch(), .6), (.4, _creak(.8, 130, 90), .5), (1.0, _boom(46, 1.4, 2.), .7), (1.2, _motor(2.2, 60, 40), .3), (3.5, _boom(42, .8, 2.), .5)])


def phonesand():
    """A telephone without an end."""
    return _seq(3.6, [*[(.2 + .22 * i, _click(360), .4) for i in range(6)], (1.8, _pop49(260), .5), (2.4, _swish(.5, 240, 700), .3), (3.0, _click(300), .4)])


def matchfeather():
    """A match turns over and over; the ring lights up."""
    return _seq(4.4, [*[(.0 + .5 * i, _swish(.45, 150, 500), .4) for i in range(4)], (2.2, _boom(48, 1.2, 2.), .7), (2.3, _fire52(2.0), .8)])


def longbeards():
    """Waiting until the beards touch the ground."""
    return _seq(3.8, [*[(.0 + .45 * i, _tock(), .4) for i in range(8)], (.0, _fire52(3.6), .3), (2.6, _creak(.4, 180, 140), .3)])


def springfile():
    """A file that will not shut."""
    return _seq(3.8, [(.1, _hit(.12, 80, 380, 18), .6), (.7, _spr(220, .5), .5), (1.4, _hit(.12, 80, 380, 18), .6), (2.0, _spr(247, .5), .5), (2.8, _hit(.16, 60, 340, 14), .7), (3.3, _sheet(.3), .4)])


def headshakers():
    """Heads shake in time behind a dune."""
    return _seq(3.6, [*[(.2 + .5 * i, _pop49(180 + 40 * i), .4) for i in range(4)], *[(2.2 + .3 * i, _ooh(147, .25), .25) for i in range(4)]])


def worldbackwards():
    """The world runs backwards."""
    return _seq(3.8, [(.0, _swish(1.6, 900, 160), .6), (1.2, _motor(1.8, 40, 90), .4), (2.6, _swish(1.0, 160, 900), .5), (3.4, _pop49(300), .3)])


def mudmoon():
    """A dark hole; mud goes blop; a frog."""
    return _seq(4.0, [*[(.3 + .7 * i, _bub(), .6) for i in range(5)], (1.4, _creak(.3, 110, 130), .4), (2.8, _creak(.3, 110, 130), .4), (.0, _cric(2.0), .15)])


def coldecho():
    """A call; the echo comes back."""
    return _seq(3.8, [(.2, _ooh(220, .5), .5), (1.0, _ooh(220, .5), .25), (1.7, _ooh(220, .5), .12), (2.6, _drip(560), .5)])


def rollerwhoomp():
    """Roller skates; a spark; whoomp."""
    return _seq(4.0, [(.0, _roll(1.8), .4), *[(.0 + .35 * i, _hit(.1, 70, 300, 18), .35) for i in range(6)], (2.2, _boom(50, 1., 2.), .7), (2.25, _fire52(1.7), .8)])


def filmtug():
    """A tug of war with a strip of film."""
    return _seq(3.8, [(.0, _creak(.9, 150, 220), .5), (1.0, _creak(.9, 220, 150), .5), (2.0, _creak(.9, 150, 230), .5), (3.0, _peep(480), .4)])


def hundreddrawers():
    """A hundred empty drawers."""
    return _seq(3.8, [*[(.1 + .2 * i, _wood(200 + 14 * (i % 6), 20), .45) for i in range(9)], *[(2.1 + .1 * i, _wood(240 + 8 * i, 22), .35) for i in range(14)]])


def burntpage():
    """A pen as long as a lance dries up."""
    return _seq(3.8, [(.0, _pen(.9), .5), (1.1, _pen(.5), .5), (1.9, _steam(.4), .4), (2.0, _fire52(1.8), .4)])


def threestraws():
    """Three straws; one is as short as a tooth."""
    return _seq(3.6, [(.3, _click(420), .4), (1.0, _click(460), .4), (1.7, _pop49(330), .5), (2.4, _peep(330), .3), (.0, _fire52(3.4), .25)])


def silversteps():
    """Heavy silver boots over the crest."""
    return _seq(3.8, [*[(.1 + .5 * i, _hit(.12, 60, 300, 14), .6) for i in range(5)], (.0, _fire52(3.6), .5), (2.6, _hit(.1, 90, 360, 20), .5), (3.0, _click(440), .5)])


def knockding():
    """A fork knocks on a suit: ding."""
    return _seq(3.6, [(.0, _fire52(3.4), .25), (1.7, _bell(587, .5), .6), (2.05, _bell(587, .5), .6), (2.8, _creak(.4, 180, 220), .3)])


def bouncingdarts():
    """Darts of heat spring off like peas."""
    return _seq(4.0, [(.0, _fire52(3.8), .5), *[(.2 + .22 * i, _tin(300 + 20 * (i % 5)), .35) for i in range(14)], *[(1.6 + .14 * i, _pop49(300 + 20 * (i % 4)), .3) for i in range(9)]])


def cheeserope():
    """A rope gets long and longer."""
    return _seq(3.8, [(.0, _fire52(3.6), .4), (.4, _creak(1.8, 240, 100), .5), (2.6, _hit(.1, 90, 380, 22), .5), (2.9, _spr(196, .5), .3)])


def engineyoyo():
    """A fire engine goes up and down like a yo-yo."""
    return _seq(3.8, [*[(.0 + .85 * i, _swish(.7, 160, 560), .4) for i in range(4)], *[(.2 + .85 * i, _creak(.4, 130, 170), .4) for i in range(4)], (.0, _fire52(3.6), .3)])


def ropeoffire():
    """Somebody skips with a rope of fire."""
    return _seq(3.8, [*[(.1 + .74 * i, _swish(.5, 160, 640), .5) for i in range(5)], *[(.4 + .74 * i, _hit(.08, 90, 380, 24), .5) for i in range(5)]])


def teaonfire():
    """A page is turned; a blanket goes puff."""
    return _seq(4.0, [(.3, _fire52(.9), .6), (1.1, _hit(.14, 70, 320, 16), .6), (1.2, _steam(.5), .4), (1.9, _sheet(.4), .4), (2.2, _fire52(.7), .6), (2.9, _hit(.14, 70, 320, 16), .6), (3.4, _pen(.4), .4)])


def wallshape():
    """Gone, straight through the wall."""
    return _seq(3.6, [(.2, _peep(520), .3), (1.3, _swish(.4, 200, 900), .6), (1.7, _hit(.22, 60, 380, 12), .9), *[(2.0 + .16 * i, _wood(200 + 20 * (i % 3), 20), .35) for i in range(6)]])


def firearena():
    """A wave runs through ranks of flames."""
    return _seq(4.2, [(.0, _fire52(4.0), .6), *[(.2 + 1.2 * i, _ooh(147, 1.0), .3) for i in range(3)], (.0, _creak(1.0, 130, 100), .3)])


def embergoal():
    """A ball of embers: goal."""
    return _seq(4.0, [(.2, _hit(.09, 80, 360, 22), .6), (1.1, _hit(.09, 80, 360, 22), .6), (2.2, _hit(.09, 80, 360, 22), .7), (2.7, _peep(480), .4), (2.9, _ooh(196, .9), .5), (.0, _fire52(3.8), .3)])


def ringdance():
    """Seven rings dance."""
    return _seq(4.0, [(.0, _fire52(3.8), .5), *[(.0 + .5 * i, _hit(.1, 70, 300, 18), .4) for i in range(8)], *[(.25 + 1.0 * i, _tarr(.3), .2) for i in range(4)]])


def porridgefog():
    """A cooking pot in the fog: dong."""
    return _seq(3.8, [(.0, _swish(1.8, 120, 420), .3), *[(.2 + .4 * i, _wood(260, 24), .3) for i in range(5)], (2.1, _bell(220, .9), .7), (2.2, _hit(.1, 90, 380, 20), .6)])


def twopans():
    """One pan black, one pan bright."""
    return _seq(3.8, [(.0, _fire52(3.6), .4), (1.2, _creak(.3, 170, 130), .3), (2.5, _bell(660, .4), .4), (2.9, _click(420), .3)])


def platteye():
    """An eye as big as a plate blinks."""
    return _seq(3.8, [(.2, _creak(.8, 140, 220), .4), (2.0, _click(420), .5), (3.1, _click(440), .5), (.0, _fire52(3.6), .3)])


def antrope():
    """Ants in helmets pull a rope."""
    return _seq(3.8, [*[(.0 + .87 * i, _ooh(262, .3), .35) for i in range(4)], *[(.1 + .87 * i, _creak(.35, 160, 200), .35) for i in range(4)], (2.2, _hit(.2, 50, 260, 10), .6)])


def foameater():
    """The microphone is eaten."""
    return _seq(3.6, [(.6, _steam(.7), .4), (1.2, _click(400), .4), (2.3, _crunch(), .5), (2.7, _crunch(), .4), (3.1, _gulp(), .5)])


def smallworld():
    """High slow steps on a small world."""
    return _seq(4.2, [*[(.1 + .9 * i, _swish(.8, 140, 480), .35) for i in range(4)], *[(.9 + .9 * i, _hit(.12, 60, 280, 14), .4) for i in range(4)], (.0, _glow(3.6), .3)])


def pebbleknock():
    """Knock on every stone: nobody."""
    return _seq(3.8, [*[(.5 + .13 * i, _wood(220, 20), .6) for i in range(3)], *[(1.6 + .13 * i, _wood(200, 20), .6) for i in range(3)], *[(2.7 + .13 * i, _wood(240, 20), .6) for i in range(3)], (.0, _fire52(3.6), .25)])


def hotjar():
    """A jar hops from hand to hand."""
    return _seq(3.8, [(.0, _creak(1.0, 150, 200), .4), *[(1.7 + .25 * i, _pop49(260 + 20 * (i % 2)), .5) for i in range(6)], (3.3, _swish(.4, 280, 700), .4)])


def sootsneeze():
    """Sieve, stone, spoon, sock, sneeze."""
    return _seq(3.8, [*[(.0 + .18 * i, _grit(.2), .35) for i in range(11)], (.7, _wood(220, 20), .4), (1.1, _bell(587, .2), .3), (2.6, _swish(.4, 260, 700), .5), (3.05, _hit(.16, 90, 520, 14), .9)])


def graindive():
    """Through a glass into a grain."""
    return _seq(3.8, [(.0, _swish(1.1, 160, 800), .5), *[(1.0 + .37 * i, _pop49((262, 330)[i % 2]), .35) for i in range(7)], *[(1.0 + .74 * i, _hit(.1, 70, 300, 18), .3) for i in range(4)]])


def ovenroom():
    """An oven door; a cold wind; shut it."""
    return _seq(3.8, [(.3, _creak(.6, 140, 200), .5), (1.7, _sheet(.3), .4), (2.2, _ooh(247, .3), .3), (3.3, _hit(.14, 80, 380, 18), .7)])


def coldfoot():
    """One foot over the border: brr."""
    return _seq(3.8, [(.4, _creak(.4, 160, 220), .4), (1.5, _ice(.4), .4), *[(1.6 + .07 * i, _click(380), .25) for i in range(9)], *[(2.6 + .13 * i, _pop49(260), .3) for i in range(6)]])


def wheelparks():
    """A wheel as big as a house has parked."""
    return _seq(4.0, [(.0, _hit(.1, 70, 300, 18), .3), (.5, _hit(.1, 70, 300, 18), .3), (1.0, _swish(.6, 600, 120), .5), (1.55, _hit(.3, 40, 240, 8), 1.), (1.6, _boom(44, 1., 2.), .7), (2.6, _creak(.5, 150, 200), .3), (3.2, _sheet(.3), .3)])


def worldfruit():
    """Worlds like fruit; a tin rocket."""
    return _seq(4.0, [(.0, _prop(3.4), .3), (.6, _pop49(330), .4), (1.2, _glow(1.8), .4), (3.4, _pop49(294), .4)])


def fridgesnow():
    """A fridge from the sky; a small snowstorm."""
    return _seq(4.2, [(.0, _swish(1.3, 160, 560), .4), (1.4, _hit(.2, 60, 320, 12), .7), (1.9, _creak(.4, 160, 220), .4), (2.1, _swish(1.4, 260, 900), .5), (3.6, _hit(.12, 80, 380, 18), .6), (3.9, _click(360), .4)])


def wetphone():
    """A telephone full of water."""
    return _seq(3.8, [*[(.0 + .12 * i, _bub(), .4) for i in range(7)], (.9, _slosh(.8), .6), (1.5, _pour(1.0, 260, 900), .4), (2.0, _plop(300), .4), (2.6, _steam(.8), .4)])


def appleroad():
    """A big apple crosses the road."""
    return _seq(4.0, [(.0, _motor(1.6, 60, 50), .4), (1.5, _roll(1.8), .6), (.4, _steam(1.2), .3), (3.3, _brass(262, .3), .3)])


def wetcurtain():
    """A head through the waterfall; tea is spilt."""
    return _seq(4.0, [(.0, _pour(3.8, 200, 900), .5), (2.0, _ooh(294, .3), .4), (2.1, _tin(360), .4), (2.3, _tin(380), .3)])


def frogclap():
    """A curtain of water; frogs clap."""
    return _seq(4.0, [(.0, _pour(3.8, 200, 900), .35), (.4, _swish(.8, 200, 700), .5), *[(1.4 + .12 * i, _clap(.2, 3), .3) for i in range(14)], (3.4, _slosh(.6), .6)])


def gasnoodles():
    """Dinner is sucked in like spaghetti."""
    return _seq(3.8, [*[(.0 + .28 * i, _wood(300, 26), .4) for i in range(5)], (1.6, _bell(523, .4), .4), (2.1, _slosh(1.2), .5), (3.3, _gulp(), .5)])


def bubblejam():
    """A narrow place; the others push."""
    return _seq(4.0, [*[(.0 + .25 * i, _bub(), .4) for i in range(6)], (1.4, _creak(.9, 180, 280), .4), (2.4, _pop49(360, .8), .7), *[(2.7 + .25 * i, _gulp(), .35) for i in range(4)]])


def cheekstorm():
    """A deep breath, a storm, a red dot."""
    return _seq(4.0, [(.0, _swish(1.2, 700, 180), .4), (1.5, _swish(1.1, 200, 900), .8), (2.6, _steam(.4), .3), (3.4, _pop49(300), .3)])


def matchqueue():
    """Next one, please."""
    return _seq(4.0, [(.4, _steam(.2), .5), (.7, _fire52(.9), .5), *[(1.1 + .13 * i, _clap(.2, 3), .3) for i in range(6)], (1.9, _swish(.3, 600, 200), .4), (2.6, _steam(.2), .5), (2.9, _fire52(.9), .5)])


def fingersnap():
    """A snap of the fingers; a cocktail."""
    return _seq(3.8, [(.6, _click(480), .6), (.9, _click(480), .6), (.0, _pour(3.6, 200, 900), .3), (2.0, _bell(660, .3), .4), (3.0, _creak(.3, 180, 150), .3)])


def craterCake():
    """Fifty candles."""
    return _seq(3.8, [(.0, _fire52(3.6), .3), *[(.2 + .3 * i, _pop49(260 + 16 * (i % 5)), .3) for i in range(8)], (3.1, _ooh(330, .3), .4)])


def sleepyhill():
    """A kangaroo; a hill opens one eye."""
    return _seq(4.4, [*[(.0 + .37 * i, _hit(.1, 70, 300, 18), .5) for i in range(5)], (2.0, _creak(.6, 90, 130), .5), (2.6, _hum(((0, 49), (1.4, 65)), 1.6, .4), .8), (3.3, _bell(587, .3), .3)])


def reedpress():
    """A reed draws in clay."""
    return _seq(4.0, [(.2, _pen(1.4), .5), (1.9, _pen(.6), .5), (2.9, _bell(660, .4), .4), (3.3, _clap(.2, 3), .3), (3.5, _clap(.2, 3), .3)])


def coalsnail():
    """A snail overtakes the glow."""
    return _seq(3.8, [(.0, _fire52(3.6), .25), (.4, _slosh(1.6), .25), (2.8, _creak(.3, 220, 160), .3), (3.1, _creak(.3, 220, 160), .3)])


def carpetlump():
    """A lump runs under the carpet."""
    return _seq(4.0, [*[(.2 + .55 * i, _hit(.12, 70, 320, 18), .6) for i in range(4)], *[(.4 + .55 * i, _pop49(280 + 20 * i), .4) for i in range(4)], (2.6, _swish(.6, 160, 500), .4), (3.4, _pop49(400), .3)])


def yearmetre():
    """One metre, a whole year."""
    return _seq(4.4, [*[(.3 + .9 * i, _wood(240, 24), .5) for i in range(4)], (.8, _swish(1.0, 200, 700), .3), (1.9, _swish(1.0, 160, 500), .3), (3.6, _ooh(147, .5), .3)])


def bedcaterpillar():
    """An alarm clock; a very slow start."""
    return _seq(3.8, [*[(.0 + .14 * i, _bell(587, .15), .3) for i in range(12)], *[(.3 + .7 * i, _creak(.4, 130, 160), .3) for i in range(5)], *[(.2 + .4 * i, _wood(260, 26), .3) for i in range(8)]])


def mountainstove():
    """A knock on a mountain: a stove."""
    return _seq(4.2, [*[(.0 + .15 * i, _paws(1), .3) for i in range(8)], *[(1.6 + .16 * i, _tin(220), .6) for i in range(3)], (2.2, _creak(.6, 120, 170), .5), (2.6, _fire52(1.4), .6)])


def kettlehill():
    """Tea on top of a mountain."""
    return _seq(4.0, [(.0, _fire52(3.6), .25), (1.3, _tone(((0, 392), (.6, 523), (1.4, 523)), 1.5), .25), (2.3, _hum(((0, 55), (.9, 65)), 1.1, .4), .7)])


def houselid():
    """A pan lid as big as a house."""
    return _seq(3.8, [(.0, _motor(3.6, 50, 54), .4), (.4, _creak(1.4, 120, 90), .4), (.0, _fire52(3.6), .3), (2.4, _peep(440), .4)])


def lidhops():
    """The lid hops; somebody thin slips out."""
    return _seq(4.0, [*[(.5 + .22 * i, _tin(200 + 10 * (i % 3)), .5) for i in range(8)], (1.6, _slosh(.9), .4), (2.2, _pop49(200, .8), .6), (3.1, _peep(360), .3)])


def gasleash():
    """A walk; a snowman melts."""
    return _seq(4.0, [*[(.0 + .5 * i, _pop49(200 + 10 * (i % 2)), .3) for i in range(8)], *[(.4 + .6 * i, _drip(460), .4) for i in range(6)], (2.6, _swish(.6, 200, 700), .4)])


def armbang():
    """Arm against arm: bang."""
    return _seq(4.0, [(.0, _creak(1.8, 120, 170), .4), (.6, _ooh(110, .6), .4), (2.75, _hit(.2, 70, 360, 12), .9), (2.9, _swish(.7, 700, 160), .6), (3.6, _plop(180), .5)])


def skatebeads():
    """Beads as big as pumpkins."""
    return _seq(3.8, [*[(.1 + .17 * i, _wood(200 + 12 * (i % 7), 18), .5) for i in range(16)], (3.0, _spr(247, .5), .5), (3.3, _swish(.4, 300, 800), .4)])


def twentysacks():
    """Sack upon sack, and the jar stays down."""
    return _seq(4.0, [*[(.2 + .16 * i, _hit(.07, 80, 340, 24), .4) for i in range(18)], (3.2, _creak(.4, 160, 110), .4), *[(3.5 + .1 * i, _hit(.07, 80, 340, 24), .4) for i in range(4)]])


def hastydoors():
    """Two doors, faster and faster."""
    return _seq(4.0, [(.2, _creak(.3, 160, 220), .4), (.7, _hit(.12, 90, 420, 18), .7), (1.1, _fire52(.5), .8), (1.6, _hit(.12, 90, 420, 18), .7), (1.95, _slosh(.4), .5), (2.25, _hit(.12, 90, 420, 18), .7), (2.4, _fire52(.35), .8), (2.75, _hit(.12, 90, 420, 18), .7), (3.4, _tin(240), .5)])


def bubblenet():
    """A net under the ground."""
    return _seq(4.0, [*[(.1 + 1.05 * i, _swish(.5, 200, 700), .5) for i in range(4)], *[(.6 + 1.05 * i, _pop49(300), .5) for i in range(4)], (.0, _motor(3.8, 48, 48), .2), (3.5, _tin(320), .3)])


def lastguest():
    """The shutter comes down; a yawn."""
    return _seq(4.4, [(.5, _roll(1.0), .6), (1.5, _hit(.12, 90, 400, 18), .5), (1.7, _hum(((0, 98), (.5, 131), (1.2, 82)), 1.4, .4), .7), (3.2, _hum(((0, 73), (.7, 65)), .8, .4), .5)])


def threewells():
    """Three wells drink with long straws."""
    return _seq(4.0, [(.0, _motor(3.8, 44, 46), .35), *[(.1 + .26 * i, _bub(), .35) for i in range(14)], (1.0, _creak(.6, 140, 180), .3)])


def warmslippers():
    """A lantern; two warm slippers."""
    return _seq(3.8, [(.0, _creak(.4, 200, 240), .3), (.9, _creak(.4, 200, 240), .3), (1.6, _pop49(220), .4), *[(2.0 + .13 * i, _pop49(300 + 8 * i), .25) for i in range(8)], (3.3, _fire52(.5), .3)])


def heightmarks():
    """Three marks, each lower."""
    return _seq(3.8, [(.1, _pen(.3), .5), (.8, _swish(.4, 500, 200), .4), (1.0, _pen(.3), .5), (1.6, _swish(.4, 420, 160), .4), (2.4, _hit(.09, 90, 380, 24), .5), (2.8, _pen(.3), .5)])


def towerfire():
    """A fire as high as a tower; a cock is confused."""
    return _seq(4.0, [(.0, _fire52(3.8), .8), (2.2, _tone(((0, 262), (.2, 392), (.7, 330)), .9), .4)])


def chickflame():
    """A flame as small as a chick says good evening."""
    return _seq(3.8, [*[(.7 + .16 * i, _hit(.05, 90, 340, 30), .3) for i in range(8)], (2.9, _pop49(360), .4), (3.1, _fire52(.6), .25)])


def redlineup():
    """The red line climbs: bang."""
    return _seq(4.0, [(.3, _tone(((0, 196), (1.4, 392)), 1.5), .3), (1.85, _hit(.12, 120, 620, 16), .9), *[(2.0 + .09 * i, _bell(523 + 40 * (i % 4), .2), .2) for i in range(8)], (3.2, _gulp(), .5)])


def smokesheep():
    """Sheep over the end of the bed."""
    return _seq(4.2, [*[(.4 + .7 * i, _swish(.5, 180, 560), .4) for i in range(4)], *[(.75 + .7 * i, _tone(((0, 233), (.12, 220), (.24, 233), (.36, 215)), .45), .25) for i in range(4)], (3.4, _hum(((0, 82), (.6, 65)), .8, .4), .6)])


def wetbreadsong():
    """A song like wet bread."""
    return _seq(4.0, [*[(.0 + .28 * i, _wood((196, 220, 247, 208)[i % 4], 14), .4) for i in range(13)], (.2, _ooh(247, .8), .35), (1.3, _ooh(208, .8), .35), (2.4, _ooh(277, .9), .35)])


def sliperding():
    """Neighbours bang on pots; a slipper: ding."""
    return _seq(3.8, [*[(.9 + .2 * i, _tin(260 + 30 * (i % 3)), .35) for i in range(8)], (2.3, _swish(.4, 300, 800), .4), (2.75, _bell(587, .5), .6)])


def nightreport():
    """A typewriter at night; the bell of the line."""
    return _seq(4.0, [*[(.0 + .13 * i, _click(300 + 24 * (i % 5)), .45) for i in range(15)], *[(2.8 + .13 * i, _click(320), .45) for i in range(6)], (3.7, _bell(659, .4), .5)])


def clueboard():
    """A red thread; a question mark."""
    return _seq(3.8, [(.2, _swish(2.6, 260, 560), .25), *[(.4 + .45 * i, _click(400), .4) for i in range(5)], (2.1, _wood(240, 24), .5)])


def paperfaint():
    """Ribbons of paper; a fall: puff."""
    return _seq(4.0, [*[(.5 + .16 * i, _sheet(.2), .6) for i in range(5)], (1.7, _creak(.3, 160, 90), .3), (2.2, _hit(.22, 50, 280, 10), .7), (2.3, _sheet(.8), .6), (3.3, _brass(220, .25), .3)])


def frostchest():
    """A chest that does not burn."""
    return _seq(4.0, [(.0, _fire52(3.8), .5), (1.7, _hit(.12, 80, 360, 18), .6), (2.2, _creak(.4, 120, 170), .5), (2.6, _bell(494, .4), .3), (3.4, _hit(.1, 90, 380, 20), .6)])


def friedcrater():
    """Two eggs as big as houses."""
    return _seq(4.0, [(.0, _swish(3.6, 240, 640), .45), *[(.1 + .2 * i, _bub(), .35) for i in range(18)], (2.6, _swish(.5, 300, 900), .5), (3.2, _plop(200), .6)])


def suspectsall():
    """Me? Never!"""
    return _seq(4.4, [(1.1, _pop49(262), .4), (1.6, _pop49(196), .4), (2.0, _pop49(330), .4), (2.5, _peep(392), .3), (3.3, _pen(.6), .4), (.0, _fire52(4.0), .2)])


def chopplop():
    """Something falls on a helmet: plop."""
    return _seq(3.8, [(.3, _swish(.4, 700, 200), .4), (.72, _hit(.12, 80, 420, 16), .9), (.8, _tin(260), .4), (1.0, _spr(175, .5), .4), (2.3, _slosh(.4), .3)])


def meatshower():
    """It rains, but not water."""
    return _seq(4.2, [*[(.1 + .23 * i, _hit(.1, 60 + 8 * (i % 4), 320, 18), .55) for i in range(17)], (1.3, _swish(.4, 700, 200), .4), (2.6, _ooh(131, .5), .3)])


def cloudhatch():
    """Knock on a cloud: a hatch opens."""
    return _seq(4.4, [(.0, _motor(1.1, 60, 78), .4), (1.3, _hit(.09, 90, 340, 22), .6), (1.55, _hit(.09, 90, 340, 22), .6), (1.8, _hit(.09, 90, 340, 22), .6), (2.2, _creak(.4, 150, 210), .5), (2.6, _steam(1.0), .3), (3.3, _tin(330), .5)])


NEW = {f.__name__: f for f in (
    hotline, poleslide, maproll, madwatch, calendarstorm, shoutblast, dustscarf, ladderroof, duneengine, rimpeek, yellowtape, sixbuses, housecrane, hornhelmet, shyjet, countbeads, fieldofire,
    browsrise, buckethammer, steamhill, sixholes, pocketsout, pipestraw, crackrivers, stairqueue, juggledmoon, showercap, nothingsign, twojars, eggthrone, perfumedrop, clothespeg, bellnose,
    stiffsocks, onewheel, stiffsock, desertcarpet, oldseadance, ghostsea, shellsnow, sleeperblanket, slabfall, bighourglass, rockkettle, snailwaiter, suspectwall, oldprojector, teapotflies,
    politegenie, candlebowl, biscuitground, phonesand, matchfeather, longbeards, springfile, headshakers, worldbackwards, mudmoon, coldecho, rollerwhoomp, filmtug, hundreddrawers, burntpage,
    threestraws, silversteps, knockding, bouncingdarts, cheeserope, engineyoyo, ropeoffire, teaonfire, wallshape, firearena, embergoal, ringdance, porridgefog, twopans, platteye, antrope,
    foameater, smallworld, pebbleknock, hotjar, sootsneeze, graindive, ovenroom, coldfoot, wheelparks, worldfruit, fridgesnow, wetphone, appleroad, wetcurtain, frogclap, gasnoodles, bubblejam,
    cheekstorm, matchqueue, fingersnap, craterCake, sleepyhill, reedpress, coalsnail, carpetlump, yearmetre, bedcaterpillar, mountainstove, kettlehill, houselid, lidhops, gasleash, armbang,
    skatebeads, twentysacks, hastydoors, bubblenet, lastguest, threewells, warmslippers, heightmarks, towerfire, chickflame, redlineup, smokesheep, wetbreadsong, sliperding, nightreport,
    clueboard, paperfaint, frostchest, friedcrater, suspectsall, chopplop, meatshower, cloudhatch)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def M01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("hotline", .05, 0), ("poleslide", w(1) - .15, 0), ("maproll", w(2) - .15, 0), ("madwatch", w(3) - .15, 0), ("calendarstorm", w(4) - .15, 0),
             ("shoutblast", w(5) - .15, 0), ("dustscarf", w(6) - .15, 0), ("ladderroof", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("duneengine", w(8) - .15, 0)])


def M02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("rimpeek", .05, 0), ("yellowtape", w(1) - .15, 0), ("sixbuses", w(2) - .15, 0), ("housecrane", w(3) - .15, 0), ("hornhelmet", w(4) - .15, 0),
             ("shyjet", w(5) - .15, 0), ("countbeads", w(6) - .15, 0), ("fieldofire", w(7) - .15, 0), ("browsrise", w(8) - .15, 0)])


def M03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("buckethammer", .05, 0), ("steamhill", w(1) - .15, 0), ("sixholes", w(2) - .15, 0), ("pocketsout", w(3) - .15, 0), ("pipestraw", w(4) - .15, 0),
             ("crackrivers", w(5) - .15, 0), ("stairqueue", w(6) - .15, 0), ("juggledmoon", w(7) - .15, 0), ("showercap", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def M04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("nothingsign", .05, 0), ("twojars", w(1) - .15, 0), ("eggthrone", w(2) - .15, 0), ("perfumedrop", w(3) - .15, 0), ("clothespeg", w(4) - .15, 0),
             ("bellnose", w(5) - .15, 0), ("stiffsocks", w(6) - .15, 0), ("onewheel", w(7) - .15, 0), ("stiffsock", w(8) - .15, 0)])


def M05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("desertcarpet", .05, 0), ("oldseadance", w(1) - .15, 0), ("ghostsea", w(2) - .15, 0), ("shellsnow", w(3) - .15, 0), ("sleeperblanket", w(4) - .15, 0),
             ("slabfall", w(5) - .15, 0), ("bighourglass", w(6) - .15, 0), ("rockkettle", w(7) - .15, 0), ("snailwaiter", w(8) - .15, 0)])


def M06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("suspectwall", .05, 0), ("oldprojector", w(1) - .15, 0), ("teapotflies", w(2) - .15, 0), ("politegenie", w(3) - .15, 0), ("candlebowl", w(4) - .15, 0),
             ("biscuitground", w(5) - .15, 0), ("phonesand", w(6) - .15, 0), ("matchfeather", w(7) - .15, 0), ("longbeards", w(8) - .15, 0)])


def M07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("springfile", .05, 0), ("headshakers", w(1) - .15, 0), ("worldbackwards", w(2) - .15, 0), ("mudmoon", w(3) - .15, 0), ("coldecho", w(4) - .15, 0),
             ("rollerwhoomp", w(5) - .15, 0), ("filmtug", w(6) - .15, 0), ("hundreddrawers", w(7) - .15, 0), ("burntpage", w(8) - .15, 0)])


def M08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("threestraws", .05, 0), ("silversteps", w(1) - .15, 0), ("knockding", w(2) - .15, 0), ("bouncingdarts", w(3) - .15, 0), ("cheeserope", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("engineyoyo", w(5) - .15, 0), ("ropeoffire", w(6) - .15, 0), ("teaonfire", w(7) - .15, 0), ("wallshape", w(8) - .15, 0)])


def M09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("firearena", .05, 0), ("embergoal", w(1) - .15, 0), ("ringdance", w(2) - .15, 0), ("porridgefog", w(3) - .15, 0), ("twopans", w(4) - .15, 0),
             ("platteye", w(5) - .15, 0), ("antrope", w(6) - .15, 0), ("foameater", w(7) - .15, 0), ("smallworld", w(8) - .15, 0)])


def M10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("pebbleknock", .05, 0), ("hotjar", w(1) - .15, 0), ("sootsneeze", w(2) - .15, 0), ("graindive", w(3) - .15, 0), ("ovenroom", w(4) - .15, 0),
             ("coldfoot", w(5) - .15, 0), ("wheelparks", w(6) - .15, 0), ("worldfruit", w(7) - .15, 0), ("fridgesnow", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def M11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("wetphone", .05, 0), ("appleroad", w(1) - .15, 0), ("wetcurtain", w(2) - .15, 0), ("frogclap", w(3) - .15, 0), ("gasnoodles", w(4) - .15, 0),
             ("bubblejam", w(5) - .15, 0), ("cheekstorm", w(6) - .15, 0), ("sting", w(6, -1), -10), ("matchqueue", w(7) - .15, 0), ("fingersnap", w(8) - .15, 0)])


def M12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("craterCake", .05, 0), ("sleepyhill", w(1) - .15, 0), ("reedpress", w(2) - .15, 0), ("coalsnail", w(3) - .15, 0), ("carpetlump", w(4) - .15, 0),
             ("yearmetre", w(5) - .15, 0), ("bedcaterpillar", w(6) - .15, 0), ("mountainstove", w(7) - .15, 0), ("kettlehill", w(8) - .15, 0)])


def M13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("houselid", .05, 0), ("lidhops", w(1) - .15, 0), ("gasleash", w(2) - .15, 0), ("armbang", w(3) - .15, 0), ("skatebeads", w(4) - .15, 0),
             ("twentysacks", w(5) - .15, 0), ("hastydoors", w(6) - .15, 0), ("bubblenet", w(7) - .15, 0), ("lastguest", w(8) - .15, 0)])


def M14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("threewells", .05, 0), ("warmslippers", w(1) - .15, 0), ("heightmarks", w(2) - .15, 0), ("sting", w(2, -1), -10), ("towerfire", w(3) - .15, 0),
             ("chickflame", w(4) - .15, 0), ("redlineup", w(5) - .15, 0), ("smokesheep", w(6) - .15, 0), ("wetbreadsong", w(7) - .15, 0), ("sliperding", w(8) - .15, 0)])


def M15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("nightreport", .05, 0), ("clueboard", w(1) - .15, 0), ("paperfaint", w(2) - .15, 0), ("frostchest", w(3) - .15, 0), ("friedcrater", w(4) - .15, 0),
             ("suspectsall", w(5) - .15, 0), ("chopplop", w(6) - .15, 0), ("meatshower", w(7) - .15, 0), ("cloudhatch", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"M{i:02d}": globals()[f"M{i:02d}"] for i in range(1, 16)}
