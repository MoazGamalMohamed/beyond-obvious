"""Story sounds of film 53, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A kitchen case out of doors: pots, lids, chewing, wings, frogs, a cow or two, a cat that purrs, soap bubbles.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 52."""
import numpy as np
import sfx as FX
import f52_sound                                                   # registers the sounds of films 5 to 52 as well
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

from f52_sound import _fire52

SR = FX.SR
R = np.random.default_rng(53000)
sin, pi = np.sin, np.pi

def _voice53(f0, d, form, wob=0., a=.5):
    """A small animal voice: a buzzing tone through two soft mouth filters. f0 = pitch in points (time, Hz)."""
    n = int(d * SR)
    t = np.arange(n) / SR
    f = np.interp(t, *zip(*f0)) * (1 + wob * sin(2 * pi * 11 * t))
    ph = 2 * pi * np.cumsum(f) / SR
    x = sum(sin(k * ph) / k for k in range(1, 9))
    q = np.fft.rfftfreq(n, 1 / SR)
    H_ = sum(1 / (1 + ((q - c) / 140) ** 2) for c in form) + .12 * (q < 400)
    x = np.fft.irfft(np.fft.rfft(x) * H_ * (1 / (1 + (q / 2200) ** 4)), n)
    e = np.minimum(1, np.minimum(t / .05, (d - t) / .12))
    return a * x / (abs(x).max() + 1e-9) * np.clip(e, 0, 1)

def _croak53(f=110):
    """A round frog's croak."""
    n = int(.34 * SR)
    t = np.arange(n) / SR
    return _voice53(((0, f), (.34, f * 1.12)), .34, (420, 900), 0, .6) * (.55 + .45 * sin(2 * pi * 28 * t))

def _moo53(f=98):
    return _voice53(((0, f), (.35, f * 1.25), (1.1, f)), 1.1, (320, 700), .004, .6)

def _baa53(f=196):
    return _voice53(((0, f), (.7, f * .92)), .7, (600, 1200), .05, .5)

def _purr53(d=1.):
    """A cat that is content."""
    n = int(d * SR)
    t = np.arange(n) / SR
    return _voice53(((0, 52), (d, 56)), d, (180, 420), 0, .5) * (.6 + .4 * sin(2 * pi * 1.3 * t))

def _quack53(f=220):
    return _voice53(((0, f * 1.15), (.16, f * .85)), .16, (800, 1300), 0, .45)

def shadowplate():
    """A shadow grows over a plate; something lands."""
    return _seq(3.8, [(.2, _swish(1.6, 700, 160), .6), (1.8, _hit(.1, 90, 420, 22), .8), (1.9, _tin(330), .5), (2.8, _pop49(240), .4)])

def forkhalt():
    """A fork is stopped; a loupe slides in."""
    return _seq(3.6, [(.2, _hum(((0, 98), (1.0, 123)), 1.2, .4), .4), (1.3, _swish(.4, 200, 900), .5), (1.7, _tin(300), .5), (2.4, _ooh(175, .4), .3)])

def choprider():
    """A small motor brakes."""
    return _seq(3.8, [(.0, _motor(2.0, 56, 72), .45), (2.0, _creak(.4, 240, 160), .4), (2.6, _bell(587, .4), .4), (3.1, _paws(1), .4)])

def fatfile():
    """A file as big as a door; dust."""
    return _seq(3.6, [(.3, _creak(.7, 130, 180), .4), (1.1, _hit(.16, 60, 300, 12), .9), (1.3, _swish(1.2, 240, 700), .4), (2.7, _peep(420), .2)])

def potcatch():
    """Pieces fall into a pot, one after another."""
    return _seq(4.0, [*[(.2 + .42 * i, _tin(230 + 24 * (i % 4)), .5) for i in range(8)], *[(.1 + .42 * i, _swish(.3, 700, 220), .3) for i in range(8)]])

def hatswap():
    """Two hats come down and change places."""
    return _seq(3.6, [(.1, _swish(.9, 600, 200), .4), (1.0, _pop49(260), .5), (1.15, _pop49(310), .5), (2.0, _swish(.3, 200, 900), .5), (2.4, _pop49(330), .5)])

def cloudstove():
    """Three pots boil on a cloud."""
    return _seq(3.8, [(.0, _steam(3.4), .3), *[(.2 + .2 * i, _bub(), .4) for i in range(15)], (2.6, _bell(523, .6), .4)])

def vantoss():
    """Things fly out of a van and are caught."""
    return _seq(3.8, [(.0, _creak(.3, 160, 240), .4), *[(.4 + .5 * i, _swish(.35, 220, 800), .4) for i in range(6)], *[(.7 + .5 * i, _tin(280 + 20 * i), .4) for i in range(6)]])

def longfork():
    """A van comes back in reverse; a very long fork."""
    return _seq(4.0, [(.0, _motor(1.4, 70, 50), .4), (1.6, _motor(1.3, 50, 64), .4), (1.7, _bell(494, .2), .3), (2.2, _bell(494, .2), .3), (3.1, _tin(200), .6)])

def yearboards():
    """Number boards spin like a slot machine."""
    return _seq(3.8, [*[(.1 + .10 * i, _wood(260 + 12 * (i % 5), 30), .4) for i in range(20)], (2.3, _bell(660, .7), .5), (2.6, _swish(.9, 180, 800), .4)])

def soapsip():
    """A polite sip; a pause; a bubble."""
    return _seq(4.0, [(.3, _slosh(.6), .5), (1.2, _gulp(), .5), (2.4, _bub(), .6), (2.8, _pop49(380), .5), (3.2, _pop49(440), .4)])

def soapslices():
    """Slices of soap; the last one hits."""
    return _seq(3.6, [*[(.1 + .45 * i, _wood(200 + 16 * i, 22), .5) for i in range(5)], *[(.3 + .45 * i, _swish(.3, 500, 260), .3) for i in range(5)], (2.6, _hit(.08, 110, 460, 26), .7)])

def firstflake():
    """Very quiet grass; then: plop."""
    return _seq(3.6, [(.2, _cric(), .15), (1.9, _swish(.4, 800, 240), .4), (2.3, _hit(.07, 120, 420, 28), .7), (3.0, _peep(440), .25)])

def cleanshower():
    """A shower that is not water."""
    return _seq(4.2, [(.0, _swish(3.6, 180, 600), .3), *[(.1 + .16 * i, _hit(.05, 120 + 14 * (i % 5), 480, 28), .4) for i in range(23)]])

def bigwatch():
    """A big watch ticks under an umbrella."""
    return _seq(3.8, [*[(.1 + .45 * i, _tock(), .5) for i in range(8)], *[(.3 + .37 * i, _hit(.05, 140, 480, 28), .3) for i in range(9)]])

def palmweigh():
    """Small pieces on a wooden palm; then a big one."""
    return _seq(3.8, [(.3, _wood(330, 30), .5), (.8, _wood(350, 30), .5), (1.3, _wood(370, 30), .5), (2.3, _hit(.14, 70, 340, 14), .8), (2.7, _creak(.6, 160, 110), .4)])

def foamtub():
    """Scrubbing in a tub of foam."""
    return _seq(4.0, [*[(.1 + .4 * i, _swish(.32, 300, 800), .4) for i in range(7)], (.0, _slosh(1.6), .4), (2.4, _slosh(1.0), .3), (3.0, _hum(((0, 98), (.6, 123)), .8, .4), .4)])

def taperunkc():
    """Somebody runs with a tape as long as the yard."""
    return _seq(3.8, [(.0, _motor(3.0, 66, 90), .25), (.0, _paws(20), .5), (3.1, _spr(262, .5), .5)])

def sheeparrest():
    """A sheep is compared with a cloud."""
    return _seq(3.8, [(.3, _sheet(.4), .5), (1.2, _baa53(), .5), (2.4, _tin(420), .4), (2.6, _tin(440), .4), (3.0, _baa53(150), .4)])

def skywipe():
    """The sky is wiped like a window."""
    return _seq(3.8, [*[(.2 + .7 * i, _creak(.5, 320, 420 - 60 * (i % 2)), .3) for i in range(4)], (2.9, _bell(784, .7), .3)])

def redcardsky():
    """A whistle against the sky."""
    return _seq(3.4, [(.3, _brass(294, .5), .4), (.9, _swish(.3, 200, 800), .4), (1.8, _hit(.07, 120, 440, 28), .6), (2.4, _brass(147, .5), .4)])

def grasssledge():
    """A sledge on summer grass."""
    return _seq(3.8, [(.0, _grit(2.8), .4), *[(.2 + .5 * i, _paws(1), .5) for i in range(6)], (3.1, _ooh(262, .5), .3)])

def nosnow():
    """A snow fight without snow."""
    return _seq(4.0, [*[(.1 + .5 * i, _swish(.35, 260, 800), .5) for i in range(7)], *[(.4 + .5 * i, _hit(.07, 100, 420, 26), .5) for i in range(7)]])

def fencesocks():
    """Somebody walks along a fence, stick on the wood."""
    return _seq(3.8, [*[(.1 + .28 * i, _wood(240 + 10 * (i % 3), 28), .4) for i in range(12)], (.0, _swish(3.0, 160, 360), .2)])

def balloonlunch():
    """A gust empties a lunch box in a balloon."""
    return _seq(4.0, [(.0, _steam(.8), .3), (.9, _click(420), .4), (1.3, _swish(1.6, 180, 900), .6), *[(1.6 + .2 * i, _pop49(260 + 18 * i), .3) for i in range(8)]])

def antlunch():
    """Ants carry a lunch away."""
    return _seq(3.8, [*[(.1 + .15 * i, _click(360 + 20 * (i % 4)), .25) for i in range(22)], (3.3, _pop49(330), .4)])

def endlesscloth():
    """A table cloth runs over the hills."""
    return _seq(4.0, [(.1, _click(420), .5), (.3, _swish(2.8, 180, 760), .5), *[(.6 + .3 * i, _tin(290 + 16 * i), .35) for i in range(9)], (3.3, _bell(523, .6), .4)])

def silverdomekc():
    """A silver dome is lifted."""
    return _seq(3.6, [(.3, _tin(520), .4), (.4, _bell(659, 1.2), .4), (1.4, _ooh(196, .6), .3), (2.6, _click(340), .3)])

def wormguest():
    """A worm with a napkin tastes."""
    return _seq(3.8, [(.4, _pop49(200), .5), (1.2, _crunch(), .3), (2.0, _hum(((0, 131), (.6, 165)), .8, .4), .4), (3.0, _swish(.4, 600, 240), .3)])

def twochew():
    """Two gentlemen chew in time."""
    return _seq(3.8, [*[(.2 + .5 * i, _crunch(), .25) for i in range(6)], (1.4, _baa53(), .35), (2.4, _pop49(280), .5)])

def saltrace():
    """A race round a table with salt."""
    return _seq(3.8, [(.0, _paws(24), .5), *[(.3 + .5 * i, _grit(.3), .4) for i in range(6)], (2.6, _bell(587, .3), .4), (3.1, _spr(262, .4), .4)])

def bearshoulder():
    """Something big breathes behind a shoulder."""
    return _seq(4.0, [(.3, _hum(((0, 58), (1.4, 52)), 2.0, .5), .7), (2.3, _hum(((0, 65), (.7, 49)), 1.0, .5), .7), (3.2, _pop49(330), .4)])

def meatcarousel():
    """A merry-go-round plays."""
    return _seq(4.0, [*[(.0 + .3 * i, _bell((523, 659, 784, 659)[i % 4], .3), .3) for i in range(12)], (.0, _motor(3.6, 48, 48), .25)])

def plankbelt():
    """A plank squeaks; a cat eats piece after piece."""
    return _seq(3.8, [(.0, _creak(3.0, 150, 170), .25), *[(.4 + .6 * i, _crunch(), .4) for i in range(5)], (3.3, _purr53(.6), .5)])

def catyears():
    """Sun and moon run over a waiting cat."""
    return _seq(3.8, [*[(.1 + .45 * i, _swish(.42, 260, 760), .35) for i in range(7)], (.0, _purr53(3.2), .3), (3.3, _tock(), .4)])

def neverdo():
    """A sign, a bin, a lid."""
    return _seq(3.8, [(.3, _wood(220, 20), .5), *[(1.0 + .4 * i, _hit(.07, 110, 440, 26), .5) for i in range(4)], (2.9, _tin(230), .7)])

def catlamp():
    """A lamp swings over a cat."""
    return _seq(3.8, [*[(.2 + .8 * i, _creak(.5, 190, 150 + 40 * (i % 2)), .3) for i in range(4)], (1.4, _purr53(1.2), .5), (3.2, _tin(330), .3)])

def jartrain():
    """A small train with jars."""
    return _seq(4.0, [*[(.0 + .25 * i, _steam(.12), .4) for i in range(15)], *[(.1 + .5 * i, _tin(420), .2) for i in range(7)], (.4, _brass(392, .4), .3), (.9, _brass(392, .6), .3)])

def catparade():
    """Five cats in step."""
    return _seq(3.6, [*[(.1 + .3 * i, _paws(1), .5) for i in range(11)], (3.2, _purr53(.4), .4)])

def pressrun():
    """A printing press."""
    return _seq(3.8, [(.0, _motor(3.6, 50, 56), .4), *[(.1 + .3 * i, _hit(.07, 90, 420, 22), .5) for i in range(12)], *[(.2 + .3 * i, _sheet(.2), .4) for i in range(11)]])

def doorquarrel():
    """A quarrel behind a door."""
    return _seq(3.8, [*[(.2 + .37 * i, _hit(.09, 80 + 12 * (i % 3), 360, 20), .5) for i in range(8)], *[(.3 + .5 * i, _brass(131 + 22 * (i % 3), .2), .25) for i in range(6)], (3.3, _tin(250), .5)])

def ropetug():
    """Three ropes creak."""
    return _seq(3.8, [*[(.1 + .9 * i, _creak(.8, 110 + 20 * i, 160 + 20 * i), .5) for i in range(4)], (3.2, _spr(196, .5), .5)])

def menufallkc():
    """A menu unfolds down to the floor."""
    return _seq(3.6, [*[(.1 + .2 * i, _sheet(.18), .5) for i in range(14)], (3.1, _pop49(300), .4)])

def lidhop():
    """Three lids jump."""
    return _seq(3.6, [(.3, _tin(330), .6), (.5, _jelly(), .4), (1.3, _tin(370), .6), (1.5, _croak53(), .5), (2.3, _tin(290), .6), (2.6, _bell(880, .5), .3)])

def starlunch():
    """A quiet lunch at a round window."""
    return _seq(4.0, [(.0, _hum(((0, 98), (2.0, 131)), 3.4, .3), .4), (1.0, _tin(520), .3), (2.4, _bell(659, 1.0), .3)])

def mosstheatre():
    """A curtain in the moss."""
    return _seq(3.8, [(.1, _swish(.9, 200, 700), .5), (1.2, _bell(523, .8), .4), (1.9, _jelly(), .5), (2.8, _hum(((0, 123), (.6, 98)), .8, .4), .4)])

def cherrypoke():
    """A jelly with a cherry swings."""
    return _seq(3.8, [(.4, _jelly(), .7), (1.1, _jelly(), .5), (1.7, _jelly(), .35), (2.6, _pop49(330), .5)])

def leafdrink():
    """A dry leaf drinks and swells."""
    return _seq(4.0, [(.2, _drip(520), .5), (.6, _pour(1.6, 260, 900), .4), *[(1.0 + .25 * i, _gulp(), .4) for i in range(6)], (3.0, _jelly(), .6)])

def elevenpop():
    """A jelly pops up at every step."""
    return _seq(3.8, [*[(.1 + .33 * i, _pop49(200 + 22 * i), .5) for i in range(10)], (.0, _pour(3.4, 240, 700), .2)])

def paperwings():
    """A jelly tries to fly."""
    return _seq(3.8, [(.2, _swish(.6, 200, 700), .4), *[(.9 + .16 * i, _flap(), .4) for i in range(7)], (2.3, _swish(.4, 700, 160), .4), (2.7, _jelly(), .8)])

def bargescape():
    """A cage bangs; a jelly flows out."""
    return _seq(3.8, [(.1, _hit(.12, 90, 420, 18), .8), (.2, _tin(260), .5), (.8, _click(420), .5), (1.6, _slosh(1.0), .4), (2.9, _pop49(262), .5)])

def dryglass():
    """An empty glass sings."""
    return _seq(3.8, [(.3, _bell(494, 1.2), .4), (1.6, _creak(.4, 200, 260), .3), (2.3, _bell(440, 1.0), .3), (3.2, _click(360), .3)])

def sunshrink():
    """A jelly dries with a sigh."""
    return _seq(4.0, [(.0, _cric(), .15), (.4, _hum(((0, 131), (2.4, 73)), 2.8, .5), .5), (2.9, _sheet(.5), .5), (3.4, _click(320), .3)])

def leafgate():
    """A stamp, a gate, a straw."""
    return _seq(4.0, [(.2, _hit(.08, 100, 420, 24), .7), (.8, _creak(.5, 160, 230), .4), *[(1.6 + .14 * i, _bub(), .4) for i in range(10)], (3.2, _jelly(), .7)])

def frogchoirkc():
    """Three voices on lily pads."""
    return _seq(4.2, [*[(.1 + .42 * i, _croak53((98, 131, 165)[i % 3]), .6) for i in range(9)], (.0, _cric(), .12)])

def eggpegs():
    """Pegs on a line over the water."""
    return _seq(3.8, [(.0, _slosh(2.0), .3), *[(.3 + .5 * i, _click(420 + 20 * i), .4) for i in range(5)], (2.9, _pop49(262), .5)])

def cloudladder():
    """Frogs climb with suitcases."""
    return _seq(3.8, [*[(.1 + .3 * i, _wood(230 + 14 * i, 26), .4) for i in range(11)], (1.0, _croak53(131), .3), (2.6, _croak53(165), .3)])

def frogfunnel():
    """A whirl takes the pond with it."""
    return _seq(4.0, [(.0, _swish(3.6, 140, 720), .7), (.2, _slosh(2.4), .5), (1.4, _croak53(147), .3), (2.4, _croak53(175), .3)])

def fantest():
    """A fan is turned to three."""
    return _seq(4.0, [(.1, _click(360), .5), (.2, _prop(3.2), .5), (1.0, _click(380), .5), (1.2, _swish(1.8, 180, 860), .6), (3.2, _croak53(165), .5)])

def froghail():
    """Frogs fall on the roofs."""
    return _seq(4.0, [*[(.1 + .3 * i, _hit(.06, 130 + 16 * (i % 4), 480, 26), .5) for i in range(11)], *[(.3 + .7 * i, _croak53(110 + 22 * i), .35) for i in range(5)]])

def onenoodle():
    """One single noodle comes down."""
    return _seq(3.8, [(.0, _tin(230), .4), (.6, _swish(1.6, 700, 240), .4), (2.3, _slosh(.4), .6), (3.0, _ooh(147, .5), .3)])

def eggbalance():
    """A great balance goes up and down."""
    return _seq(3.8, [*[(.1 + .8 * i, _creak(.6, 150 + 30 * (i % 2), 190 - 30 * (i % 2)), .3) for i in range(4)], *[(.4 + .5 * i, _tin(300 + 12 * i), .3) for i in range(5)], (3.2, _croak53(98), .5)])

def frogpeace():
    """A peace offering is accepted."""
    return _seq(4.0, [(.0, _slosh(1.2), .4), (1.2, _bee(), .2), (2.2, _croak53(98), .5), (3.0, _pop49(330), .6), (3.3, _hum(((0, 131), (.4, 165)), .6, .4), .4)])

def keyjumper():
    """Somebody jumps over the keys of a typewriter."""
    return _seq(3.8, [*[(.1 + .24 * i, _wood(260 + 24 * (i % 4), 34), .5) for i in range(12)], (3.0, _bell(784, .6), .5), (3.3, _creak(.3, 200, 140), .4)])

def paperstars():
    """A book opens; paper stars fly."""
    return _seq(3.8, [(.2, _creak(.4, 140, 190), .3), (.6, _sheet(.6), .5), *[(1.0 + .2 * i, _bell(523 + 44 * (i % 5), .4), .2) for i in range(12)], *[(.4 + .6 * i, _crunch(), .2) for i in range(5)]])

def cowplanet():
    """A planet with five cows; then a crack."""
    return _seq(4.2, [(.3, _moo53(), .5), (1.4, _moo53(110), .4), (2.4, _crk(), .5), (2.9, _hit(.3, 50, 260, 8), .8), (3.0, _swish(1.0, 160, 800), .5)])

def spacemilk():
    """Milk in round balls."""
    return _seq(4.0, [*[(.2 + .4 * i, _pop49(230 + 20 * (i % 5)), .45) for i in range(9)], (1.4, _moo53(123), .4), (.0, _hum(((0, 82), (3.0, 98)), 3.6, .3), .3)])

def sausagering():
    """Hundreds of chops go round a sun."""
    return _seq(4.0, [(.0, _hum(((0, 65), (3.4, 73)), 3.8, .4), .6), *[(.3 + .5 * i, _swish(.45, 220, 700), .3) for i in range(7)]])

def earthbite():
    """The Earth has lunch."""
    return _seq(4.0, [(.2, _swish(1.2, 160, 700), .5), *[(1.4 + .3 * i, _crunch(), .5) for i in range(5)], (3.1, _hum(((0, 82), (.6, 62)), .8, .5), .6)])

def prickplanet():
    """A laugh; a needle; a planet is a balloon."""
    return _seq(3.8, [*[(.1 + .22 * i, _brass(196 + 22 * (i % 2), .15), .3) for i in range(6)], (1.8, _pop49(330), .8), (1.9, _swish(1.2, 900, 240), .5), (3.2, _click(320), .3)])

def emptypockets():
    """Pockets are turned out: a button, a moth."""
    return _seq(3.8, [(.2, _sheet(.4), .4), (.8, _sheet(.4), .4), (1.4, _click(420), .5), (2.0, _peep(480), .2), *[(2.2 + .12 * i, _flap(), .2) for i in range(8)]])

def rocketcart():
    """A cart squeaks away; a cloth is pulled."""
    return _seq(4.0, [*[(.1 + .4 * i, _creak(.3, 240, 200), .3) for i in range(5)], (2.2, _swish(.6, 200, 800), .6), (2.9, _bell(659, .9), .5)])

def platechain():
    """Glass plates go from hand to hand."""
    return _seq(3.8, [*[(.1 + .3 * i, _bell(587 + 22 * (i % 7), .25), .3) for i in range(11)], (3.3, _click(380), .4)])

def bigeyes():
    """Two huge eyes at the end of a tube."""
    return _seq(3.8, [(.0, _hum(((0, 73), (2.4, 98)), 3.2, .4), .5), *[(1.2 + .16 * i, _grit(.12), .3) for i in range(8)], (3.0, _pop49(262), .4)])

def dumbbell():
    """Three strong pieces on a stage."""
    return _seq(3.8, [(.2, _drum(1.0), .4), (1.2, _hum(((0, 98), (.5, 123)), .7, .5), .5), (2.0, _tin(180), .6), (2.6, _spr(220, .5), .5), (3.2, _pop49(300), .4)])

def redgrill():
    """A grill hisses; one piece turns in the air."""
    return _seq(3.8, [(.0, _steam(3.4), .4), (.9, _swish(.7, 240, 860), .5), (1.8, _hit(.07, 110, 420, 26), .6), (1.9, _steam(.6), .5)])

def lungbounce():
    """Rubber jumps; sponges breathe."""
    return _seq(3.8, [*[(.1 + .5 * i, _spr(196 + 30 * (i % 3), .4), .5) for i in range(6)], (1.0, _swish(1.0, 200, 500), .4), (2.3, _swish(1.0, 500, 200), .4)])

def pushaway():
    """One paw pushes a dish away, very slowly."""
    return _seq(3.8, [(.3, _tin(420), .3), (1.2, _creak(1.6, 130, 150), .4), (2.9, _hit(.1, 100, 420, 22), .6), (3.0, _tin(260), .6)])

def trapdoors():
    """A lever, a trapdoor, a splash."""
    return _seq(3.8, [(.2, _creak(.3, 180, 130), .4), (.5, _wood(150, 14), .6), (.9, _slosh(.6), .6), (1.7, _wood(150, 14), .6), (2.0, _croak53(147), .5), (2.9, _drum(.8), .4)])

def sevendarts():
    """Seven darts in cork."""
    return _seq(3.6, [*[(.2 + .4 * i, _swish(.2, 300, 900), .4) for i in range(7)], *[(.35 + .4 * i, _hit(.05, 160, 520, 30), .6) for i in range(7)]])

def onefeatherkc():
    """A feather comes down in silence."""
    return _seq(4.0, [(.0, _cric(), .15), (.6, _swish(1.8, 500, 240), .25), (2.8, _bell(440, 1.0), .3)])

def newsheap():
    """A mountain of paper stirs."""
    return _seq(3.6, [(.1, _sheet(.8), .6), (.8, _sheet(.6), .6), (1.5, _pop49(280), .5), (1.7, _swish(1.2, 260, 800), .5)])

def porchrock():
    """A rocking chair on boards."""
    return _seq(4.0, [*[(.1 + .9 * i, _creak(.7, 120 + 20 * (i % 2), 150 - 20 * (i % 2)), .45) for i in range(4)], (.0, _purr53(3.4), .3)])

def beardflag():
    """A shout into an ear trumpet."""
    return _seq(3.6, [(.4, _brass(220, .8), .5), (.5, _swish(1.2, 180, 760), .5), (2.4, _click(340), .4), (3.0, _pop49(220), .4)])

def threehats():
    """A stick points at the sky; birds go round."""
    return _seq(4.2, [(.2, _swish(.5, 180, 700), .4), (.8, _hum(((0, 82), (2.0, 110)), 2.8, .4), .5), (1.6, _swish(1.8, 160, 420), .3), (3.2, _bell(523, .9), .4)])

def dinnerlight():
    """A dinner goes over the fence; a bird is light."""
    return _seq(4.0, [(.6, _ooh(147, .4), .3), (1.2, _swish(.6, 700, 200), .4), (1.8, _slosh(.4), .4), (2.2, _flap(), .5), (2.5, _flap(), .5), (3.0, _spr(262, .5), .4)])

def candletest():
    """A piece over a candle."""
    return _seq(3.8, [(.4, _steam(1.4), .4), (1.9, _pop49(330), .5), (2.4, _swish(.8, 240, 600), .3), (3.2, _ooh(165, .4), .3)])

def smokesheepkc():
    """Smoke makes a sheep."""
    return _seq(3.8, [(.0, _swish(2.2, 180, 460), .4), (2.4, _baa53(150), .4), (3.2, _swish(.5, 460, 180), .3)])

def oldsheep():
    """A very old sheep on a stick."""
    return _seq(4.0, [*[(.1 + .7 * i, _wood(170, 18), .5) for i in range(5)], *[(.4 + .7 * i, _creak(.3, 210, 180), .3) for i in range(5)], (3.3, _baa53(98), .4)])

def cleanfinger():
    """One finger over a dusty nest."""
    return _seq(3.8, [(.3, _creak(.5, 150, 190), .3), (1.0, _swish(.5, 300, 700), .4), (2.0, _swish(.4, 240, 600), .4), (2.9, _tin(280), .4)])

def lineuplamp():
    """A lamp goes on: four in a row; three step back."""
    return _seq(3.8, [(.2, _click(360), .7), (.6, _croak53(131), .4), (1.8, _paws(3), .5), (2.4, _paws(3), .5), (3.0, _hum(((0, 98), (.4, 82)), .6, .4), .5)])

def wingspan():
    """Two wings open and open."""
    return _seq(3.8, [(.2, _swish(1.2, 160, 560), .5), (1.4, _swish(1.2, 180, 620), .5), (2.8, _spr(196, .6), .4)])

def sixhours():
    """A bird reads in the air."""
    return _seq(4.0, [(.0, _swish(3.6, 130, 340), .4), *[(.2 + .5 * i, _tock(), .3) for i in range(7)], (2.4, _sheet(.3), .5)])

def wingsearch():
    """Somebody looks for the engine of a bird."""
    return _seq(3.8, [(.3, _flap(), .4), (.9, _wood(180, 18), .5), (1.2, _wood(180, 18), .5), (2.1, _click(380), .4), (2.9, _peep(420), .25)])

def airlift():
    """A lift of warm air."""
    return _seq(3.8, [(.1, _creak(.4, 180, 240), .4), (.6, _click(340), .5), (.8, _swish(2.6, 150, 820), .6), (3.2, _bell(660, .6), .4)])

def longscope():
    """A telescope is drawn out, and out."""
    return _seq(3.8, [*[(.3 + .5 * i, _creak(.35, 150 + 22 * i, 190 + 22 * i), .4) for i in range(5)], (3.0, _pop49(280), .5)])

def smellribbon():
    """A ribbon of smell winds through the sky."""
    return _seq(4.0, [(.0, _hum(((0, 98), (1.2, 131), (2.6, 110)), 3.4, .5), .4), (.4, _swish(3.0, 160, 420), .3)])

def oldmenu():
    """A boot, a bone, a cheese with legs."""
    return _seq(3.8, [(.2, _tin(420), .5), (.9, _tin(450), .5), (1.6, _tin(480), .5), (2.0, _bee(), .2), *[(2.6 + .12 * i, _click(400), .3) for i in range(7)]])

def bellydrum():
    """A belly like a washing machine."""
    return _seq(4.0, [(.1, _creak(.3, 180, 230), .4), *[(.5 + .3 * i, _hit(.09, 80, 360, 18), .5) for i in range(9)], (.5, _slosh(2.6), .4), (3.4, _bell(659, .6), .5)])

def fullbelly():
    """Eleven empty plates and a sigh."""
    return _seq(3.8, [(.3, _tin(380), .4), (1.0, _hum(((0, 82), (1.2, 62)), 1.6, .6), .7), (2.8, _creak(.6, 130, 110), .4)])

def paperbag():
    """A paper bag goes bang; dinner flies."""
    return _seq(3.8, [(.0, _hum(((0, 98), (.6, 110)), .9, .4), .4), (1.3, _hit(.12, 90, 460, 16), .9), (1.4, _flap(), .5), (1.6, _swish(.9, 300, 860), .5), (2.7, _slosh(.4), .5)])

def nutsrain():
    """Nuts and springs rain out of a robot."""
    return _seq(3.8, [(.1, _peep(480), .3), *[(.4 + .15 * i, _tin(260 + 30 * (i % 5)), .35) for i in range(17)], (3.2, _spr(262, .5), .5)])

def bellyrunway():
    """A heavy bird takes off at last."""
    return _seq(4.0, [(.0, _paws(14), .5), *[(.2 + .3 * i, _flap(), .5) for i in range(12)], (2.1, _slosh(.4), .5), (2.6, _swish(1.2, 180, 860), .6)])

def ballastdrop():
    """A kettle, an anvil, an iron."""
    return _seq(3.8, [(.3, _swish(.6, 700, 200), .4), (.9, _tin(280), .6), (1.5, _swish(.6, 700, 180), .4), (2.1, _hit(.18, 55, 300, 10), .9), (3.0, _spr(330, .5), .4)])

def threeflags():
    """Dinner flies exactly three metres."""
    return _seq(3.8, [(.2, _grit(.6), .3), (1.1, _slosh(.3), .5), (1.2, _swish(.8, 300, 800), .5), (2.1, _hit(.08, 110, 440, 24), .7), (2.7, _hum(((0, 82), (.5, 62)), .7, .5), .6)])

def oddweapon():
    """A glass bell in a museum."""
    return _seq(3.8, [(.2, _paws(4), .4), (1.0, _tin(210), .5), (1.7, _bell(494, .9), .4), (2.7, _ooh(147, .5), .3)])

def hiccuprow():
    """Seven birds, one after the other."""
    return _seq(4.2, [*[(.2 + .5 * i, _pop49(200 + 20 * i), .5) for i in range(7)], *[(.4 + .5 * i, _slosh(.3), .4) for i in range(7)]])

def roofdance():
    """A dance on the roof of a van."""
    return _seq(4.0, [*[(.1 + .3 * i, _hit(.07, 100 + 20 * (i % 2), 420, 24), .4) for i in range(12)], *[(.2 + .6 * i, _bell(523 + 66 * (i % 3), .4), .35) for i in range(6)], (3.3, _brass(262, .5), .4)])

def skypeer():
    """Three look up; only a drumstick answers."""
    return _seq(4.0, [(.0, _cric(), .15), (.4, _bub(), .4), (.9, _bub(), .4), (2.6, _swish(.4, 800, 240), .5), (3.0, _hit(.08, 100, 420, 24), .7)])

def skystoreys():
    """Up, storey after storey."""
    return _seq(4.4, [(.0, _swish(3.6, 140, 760), .5), *[(.4 + .6 * i, _bell(392 * 1.122 ** i, .5), .35) for i in range(6)], (3.8, _sheet(.2), .5)])

def dotflight():
    """Dots get wings."""
    return _seq(4.0, [*[(.3 + .3 * i, _click(360 + 14 * i), .4) for i in range(7)], *[(2.6 + .12 * i, _flap(), .3) for i in range(9)]])

def fatcheeks():
    """A cloud breathes in and blows."""
    return _seq(4.2, [(.2, _swish(1.0, 600, 180), .4), (1.3, _swish(2.2, 160, 900), .7), *[(1.8 + .2 * i, _hit(.05, 130, 460, 28), .3) for i in range(11)]])

def birdbeads():
    """Beads click; then smoke from the ears."""
    return _seq(4.0, [*[(.2 + .19 * i, _wood(290 + 14 * (i % 6), 30), .45) for i in range(15)], (3.1, _steam(.7), .5)])

def vulturespiral():
    """Tens of birds in a slow spiral."""
    return _seq(4.4, [(.0, _hum(((0, 82), (2.0, 123), (3.6, 98)), 4.0, .4), .6), *[(.3 + .5 * i, _flap(), .35) for i in range(7)], (.6, _swish(3.0, 150, 420), .3)])

def onefinger():
    """A stamp stops in the air on one finger."""
    return _seq(4.0, [(.0, _paws(8), .5), (1.0, _swish(.6, 200, 900), .5), (1.6, _pop49(196), .7), *[(1.9 + .4 * i, _creak(.3, 180, 150), .3) for i in range(3)], (3.1, _spr(247, .5), .5)])

def lastpiece():
    """A box is shaken; one piece is missing."""
    return _seq(3.8, [*[(.2 + .2 * i, _grit(.12), .3) for i in range(6)], (1.7, _sheet(.3), .4), (2.4, _purr53(1.0), .5), (3.2, _pop49(294), .4)])

def bubbleparade():
    """A parade of soap bubbles."""
    return _seq(4.4, [(.0, _swish(1.2, 260, 640), .3), *[(.4 + .4 * i, _pop49(262 * 1.122 ** (i % 6)), .4) for i in range(9)], (3.6, _bell(659, .7), .3)])

def cupboardfall():
    """An old cupboard empties itself."""
    return _seq(4.2, [(.2, _creak(.5, 130, 210), .5), *[(.8 + .15 * i, _hit(.08, 80 + 14 * (i % 5), 400, 20), .5) for i in range(12)], (1.0, _tin(260), .4), (1.9, _tin(320), .4), (3.4, _bell(784, .7), .4)])

def loafsnap():
    """Jaws close on empty bread."""
    return _seq(3.8, [(.4, _hit(.07, 110, 380, 24), .5), (1.6, _swish(.4, 240, 800), .5), (2.3, _crunch(), .8), (2.8, _ooh(175, .5), .3), (3.3, _purr53(.4), .4)])

def honeyglasskc():
    """Inside a jar as thick as honey."""
    return _seq(4.0, [(.0, _hum(((0, 73), (3.0, 82)), 3.6, .4), .5), *[(.2 + .35 * i, _bub(), .35) for i in range(10)], (2.4, _tin(420), .3), (2.7, _tin(420), .3)])

def yearswalk():
    """The years walk past a jar."""
    return _seq(4.2, [*[(.1 + .2 * i, _paws(1), .4) for i in range(18)], (.6, _brass(262, .4), .25), (1.9, _bell(587, .3), .3), (2.2, _bell(587, .3), .3), (3.3, _click(380), .6)])

def silentwitness():
    """A needle draws a line without a bump."""
    return _seq(4.0, [(.0, _grit(3.4), .25), (.3, _creak(.9, 130, 150), .3), (1.8, _ooh(165, .5), .25), (3.1, _slosh(.4), .4)])

def grannyjar():
    """A rocking chair by a warm stove."""
    return _seq(4.0, [*[(.1 + .95 * i, _creak(.7, 110 + 18 * (i % 2), 130 - 18 * (i % 2)), .4) for i in range(4)], (.0, _fire52(3.8), .3), (2.4, _click(420), .4)])

def beanmachine():
    """A machine makes sweets."""
    return _seq(4.2, [(.0, _motor(4.0, 52, 58), .4), *[(.2 + .6 * i, _steam(.2), .35) for i in range(6)], *[(1.0 + .19 * i, _click(420 + 24 * (i % 5)), .35) for i in range(16)]])

def foldedface():
    """A whistle; a cat regrets it."""
    return _seq(4.0, [(1.5, _brass(330, .5), .4), (2.1, _brass(330, .3), .35), (2.6, _click(360), .4), (3.0, _ooh(123, .8), .4)])

def politebow():
    """One after the other leaves by the window."""
    return _seq(4.2, [(.1, _bell(660, .5), .4), *[(.7 + .5 * i, _swish(.35, 220, 860), .45) for i in range(5)], (3.2, _paws(4), .4), (3.8, _pop49(247), .4)])

def oarpenkc():
    """A pen as long as an oar writes."""
    return _seq(4.2, [*[(.1 + .3 * i, _sheet(.24), .4) for i in range(11)], (.0, _motor(3.0, 60, 66), .2), (3.5, _paws(1), .6)])

def wordcrane():
    """A word hangs on a hook and is set down."""
    return _seq(4.0, [(.0, _motor(1.5, 54, 48), .35), (.3, _creak(1.0, 150, 120), .3), (1.7, _hit(.16, 60, 320, 12), .8), (2.3, _creak(.5, 190, 160), .3), (2.9, _bell(523, .8), .4)])

def starline():
    """Stars on a line; the line shoots."""
    return _seq(4.2, [*[(.2 + .36 * i, _bell(440 * 1.0595 ** (2 * i), .4), .4) for i in range(7)], (2.8, _creak(.4, 130, 90), .5), (3.2, _spr(165, .7), .8), (3.3, _swish(.8, 200, 900), .6)])

def singlestar():
    """Fast feet, a brake, one star."""
    return _seq(4.2, [(.0, _paws(12), .5), (1.1, _creak(.4, 260, 170), .4), (1.5, _tin(420), .4), (2.4, _bell(784, 1.0), .5), (3.4, _hit(.1, 90, 380, 20), .6)])

def wishrain():
    """Wishes fall into a hat."""
    return _seq(4.4, [*[(.1 + .28 * i, _pop49(220 + 26 * (i % 6)), .45) for i in range(14)], (.0, _swish(3.8, 180, 560), .3)])

def everybodyvan():
    """Everybody rides on one van."""
    return _seq(4.4, [(.0, _motor(4.2, 56, 60), .35), *[(.2 + .6 * i, _brass((262, 330, 392)[i % 3], .3), .3) for i in range(6)], (1.0, _croak53(147), .3), (2.6, _moo53(), .25)])

def hopbox():
    """A parcel gallops through the archive."""
    return _seq(4.4, [*[(.3 + .38 * i, _hit(.1, 80 + 12 * (i % 3), 400, 20), .6) for i in range(8)], (2.4, _spr(220, .5), .5), (3.4, _creak(.5, 140, 200), .5)])

def billandtail():
    """A bill on the left, a tail on the right."""
    return _seq(4.2, [(.3, _quack53(), .5), (.7, _quack53(), .5), *[(1.3 + .22 * i, _hit(.06, 120, 420, 26), .5) for i in range(5)], (2.6, _swish(.3, 220, 800), .5), (3.0, _quack53(196), .5), (3.4, _hit(.06, 120, 420, 26), .5)])

def looksatme():
    """It turns its head and looks."""
    return _seq(4.6, [(.2, _tin(520), .2), (1.0, _hum(((0, 65), (1.6, 82)), 2.4, .4), .6), (2.6, _click(300), .4), (3.0, _hit(.09, 90, 380, 20), .6), (3.8, _quack53(165), .5)])

NEW = {f.__name__: f for f in (
    shadowplate, forkhalt, choprider, fatfile, potcatch, hatswap, cloudstove, vantoss, longfork, yearboards, soapsip, soapslices, firstflake, cleanshower, bigwatch, palmweigh, foamtub, taperunkc,
    sheeparrest, skywipe, redcardsky, grasssledge, nosnow, fencesocks, balloonlunch, antlunch, endlesscloth, silverdomekc, wormguest, twochew, saltrace, bearshoulder, meatcarousel, plankbelt,
    catyears, neverdo, catlamp, jartrain, catparade, pressrun, doorquarrel, ropetug, menufallkc, lidhop, starlunch, mosstheatre, cherrypoke, leafdrink, elevenpop, paperwings, bargescape, dryglass,
    sunshrink, leafgate, frogchoirkc, eggpegs, cloudladder, frogfunnel, fantest, froghail, onenoodle, eggbalance, frogpeace, keyjumper, paperstars, cowplanet, spacemilk, sausagering, earthbite,
    prickplanet, emptypockets, rocketcart, platechain, bigeyes, dumbbell, redgrill, lungbounce, pushaway, trapdoors, sevendarts, onefeatherkc, newsheap, porchrock, beardflag, threehats,
    dinnerlight, candletest, smokesheepkc, oldsheep, cleanfinger, lineuplamp, wingspan, sixhours, wingsearch, airlift, longscope, smellribbon, oldmenu, bellydrum, fullbelly, paperbag, nutsrain,
    bellyrunway, ballastdrop, threeflags, oddweapon, hiccuprow, roofdance, skypeer, skystoreys, dotflight, fatcheeks, birdbeads, vulturespiral, onefinger, lastpiece, bubbleparade, cupboardfall,
    loafsnap, honeyglasskc, yearswalk, silentwitness, grannyjar, beanmachine, foldedface, politebow, oarpenkc, wordcrane, starline, singlestar, wishrain, everybodyvan, hopbox, billandtail,
    looksatme)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)

def s01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("shadowplate", .05, 0), ("forkhalt", w(1) - .15, 0), ("choprider", w(2) - .15, 0), ("fatfile", w(3) - .15, 0), ("potcatch", w(4) - .15, 0),
             ("hatswap", w(5) - .15, 0), ("cloudstove", w(6) - .15, 0), ("vantoss", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("longfork", w(8) - .15, 0)])

def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("yearboards", .05, 0), ("soapsip", w(1) - .15, 0), ("soapslices", w(2) - .15, 0), ("firstflake", w(3) - .15, 0), ("cleanshower", w(4) - .15, 0),
             ("bigwatch", w(5) - .15, 0), ("palmweigh", w(6) - .15, 0), ("foamtub", w(7) - .15, 0), ("taperunkc", w(8) - .15, 0)])

def s03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("sheeparrest", .05, 0), ("skywipe", w(1) - .15, 0), ("redcardsky", w(2) - .15, 0), ("grasssledge", w(3) - .15, 0), ("nosnow", w(4) - .15, 0),
             ("fencesocks", w(5) - .15, 0), ("balloonlunch", w(6) - .15, 0), ("antlunch", w(7) - .15, 0), ("endlesscloth", w(8) - .15, 0), ("sting", w(8, -1), -10)])

def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("silverdomekc", .05, 0), ("wormguest", w(1) - .15, 0), ("twochew", w(2) - .15, 0), ("saltrace", w(3) - .15, 0), ("bearshoulder", w(4) - .15, 0),
             ("meatcarousel", w(5) - .15, 0), ("plankbelt", w(6) - .15, 0), ("catyears", w(7) - .15, 0), ("neverdo", w(8) - .15, 0)])

def s05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("catlamp", .05, 0), ("jartrain", w(1) - .15, 0), ("catparade", w(2) - .15, 0), ("pressrun", w(3) - .15, 0), ("doorquarrel", w(4) - .15, 0),
             ("ropetug", w(5) - .15, 0), ("menufallkc", w(6) - .15, 0), ("lidhop", w(7) - .15, 0), ("starlunch", w(8) - .15, 0)])

def s06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("mosstheatre", .05, 0), ("cherrypoke", w(1) - .15, 0), ("leafdrink", w(2) - .15, 0), ("elevenpop", w(3) - .15, 0), ("paperwings", w(4) - .15, 0),
             ("bargescape", w(5) - .15, 0), ("dryglass", w(6) - .15, 0), ("sunshrink", w(7) - .15, 0), ("leafgate", w(8) - .15, 0)])

def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("frogchoirkc", .05, 0), ("eggpegs", w(1) - .15, 0), ("cloudladder", w(2) - .15, 0), ("frogfunnel", w(3) - .15, 0), ("fantest", w(4) - .15, 0),
             ("froghail", w(5) - .15, 0), ("onenoodle", w(6) - .15, 0), ("eggbalance", w(7) - .15, 0), ("frogpeace", w(8) - .15, 0)])

def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("keyjumper", .05, 0), ("paperstars", w(1) - .15, 0), ("cowplanet", w(2) - .15, 0), ("spacemilk", w(3) - .15, 0), ("sausagering", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("earthbite", w(5) - .15, 0), ("prickplanet", w(6) - .15, 0), ("emptypockets", w(7) - .15, 0), ("rocketcart", w(8) - .15, 0)])

def s09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("platechain", .05, 0), ("bigeyes", w(1) - .15, 0), ("dumbbell", w(2) - .15, 0), ("redgrill", w(3) - .15, 0), ("lungbounce", w(4) - .15, 0),
             ("pushaway", w(5) - .15, 0), ("trapdoors", w(6) - .15, 0), ("sevendarts", w(7) - .15, 0), ("onefeatherkc", w(8) - .15, 0)])

def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("newsheap", .05, 0), ("porchrock", w(1) - .15, 0), ("beardflag", w(2) - .15, 0), ("threehats", w(3) - .15, 0), ("dinnerlight", w(4) - .15, 0),
             ("candletest", w(5) - .15, 0), ("smokesheepkc", w(6) - .15, 0), ("oldsheep", w(7) - .15, 0), ("cleanfinger", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])

def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("lineuplamp", .05, 0), ("wingspan", w(1) - .15, 0), ("sixhours", w(2) - .15, 0), ("wingsearch", w(3) - .15, 0), ("airlift", w(4) - .15, 0),
             ("longscope", w(5) - .15, 0), ("smellribbon", w(6) - .15, 0), ("sting", w(6, -1), -10), ("oldmenu", w(7) - .15, 0), ("bellydrum", w(8) - .15, 0)])

def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("fullbelly", .05, 0), ("paperbag", w(1) - .15, 0), ("nutsrain", w(2) - .15, 0), ("bellyrunway", w(3) - .15, 0), ("ballastdrop", w(4) - .15, 0),
             ("threeflags", w(5) - .15, 0), ("oddweapon", w(6) - .15, 0), ("hiccuprow", w(7) - .15, 0), ("roofdance", w(8) - .15, 0)])

def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("skypeer", .05, 0), ("skystoreys", w(1) - .15, 0), ("dotflight", w(2) - .15, 0), ("fatcheeks", w(3) - .15, 0), ("birdbeads", w(4) - .15, 0),
             ("vulturespiral", w(5) - .15, 0), ("onefinger", w(6) - .15, 0), ("lastpiece", w(7) - .15, 0), ("bubbleparade", w(8) - .15, 0)])

def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("cupboardfall", .05, 0), ("loafsnap", w(1) - .15, 0), ("honeyglasskc", w(2) - .15, 0), ("sting", w(2, -1), -10), ("yearswalk", w(3) - .15, 0),
             ("silentwitness", w(4) - .15, 0), ("grannyjar", w(5) - .15, 0), ("beanmachine", w(6) - .15, 0), ("foldedface", w(7) - .15, 0), ("politebow", w(8) - .15, 0)])

def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("oarpenkc", .05, 0), ("wordcrane", w(1) - .15, 0), ("starline", w(2) - .15, 0), ("singlestar", w(3) - .15, 0), ("wishrain", w(4) - .15, 0),
             ("everybodyvan", w(5) - .15, 0), ("hopbox", w(6) - .15, 0), ("billandtail", w(7) - .15, 0), ("looksatme", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])

SCENES = {f"3{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
