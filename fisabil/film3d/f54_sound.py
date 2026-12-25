"""Story sounds of film 54, one entry per scene code: moves(T) shapes the one music track, sfx(T) lists the effects (name, time, gain in dB).

A tailor's shop: scissors, a sewing machine, cloth that unrolls, buttons, a duck, a hen, a river.
Everything stays round and warm (nothing above about 2.6 kHz). The rest comes from films 5 to 53."""
import numpy as np
import sfx as FX
import f53_sound                                                   # registers the sounds of films 5 to 53 as well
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


from f53_sound import _voice53, _croak53, _moo53, _quack53

SR = FX.SR
R = np.random.default_rng(54000)
sin, pi = np.sin, np.pi


def _snip54(f=230):
    """A pair of scissors closes once: two soft blades and a click."""
    n = int(.24 * SR)
    x = np.zeros(n)
    for a, y, g in ((0, _swish(.16, 300, 900), .5), (int(.13 * SR), _click(f), .8)):
        k = min(len(y), n - a)
        x[a:a + k] += g * y[:k]
    return x


def _sew54(d=2.):
    """A sewing machine: a round quick knock and a small wheel."""
    n = int(d * SR)
    t = np.arange(n) / SR
    p = (t * 13) % 1
    x = sin(2 * pi * 165 * t) * np.exp(-p / 13 * 60) * .5 + sin(2 * pi * 420 * t) * np.exp(-((p + .5) % 1) / 13 * 110) * .2 + .10 * sin(2 * pi * 82 * t)
    return x * np.clip(np.minimum(t / .15, (d - t) / .25), 0, 1)


def _buzz54(d=.6):
    """A lamp that suddenly burns: a round hum with a little edge."""
    n = int(d * SR)
    t = np.arange(n) / SR
    x = sum(sin(2 * pi * 100 * k * t) / k ** 1.4 for k in range(1, 8))
    return .4 * x * np.clip(np.minimum(t / .02, (d - t) / .3), 0, 1)


def _cluck54(f=210):
    """One soft cluck of a hen."""
    return _voice53(((0, f), (.05, f * 1.5), (.18, f * .8)), .18, (700, 1250), 0, .45)


def _pshh54(d=.5):
    """A snake that is only sad: a low breath, no sharp hiss."""
    return _swish(d, 900, 600)


def _rip54(d=.5):
    """Paper or felt tears."""
    n = int(d * SR)
    t = np.arange(n) / SR
    return _swish(d, 260, 620)[:n] * (.6 + .4 * np.sign(sin(2 * pi * 38 * t[:len(_swish(d, 260, 620)[:n])])))


def _whis54():
    """The whistle of a referee, round and not too high."""
    n = int(.4 * SR)
    t = np.arange(n) / SR
    return .35 * sin(2 * pi * 880 * t + 3 * sin(2 * pi * 24 * t)) * np.clip(np.minimum(t / .02, (.4 - t) / .1), 0, 1)


def talens():
    """Somebody whirls round with a tape and a lens."""
    return _seq(3.8, [(.0, _swish(1.4, 200, 760), .4), *[(.1 + .3 * i, _creak(.25, 180, 240), .3) for i in range(4)], (2.0, _pop49(300), .5), (2.8, _ooh(196, .4), .3)])


def tarolls():
    """A tower of cloth rolls falls and unrolls."""
    return _seq(4.0, [(.1, _paws(4), .4), *[(1.0 + .35 * i, _hit(.10, 80 + 8 * i, 340, 18), .7) for i in range(5)], *[(1.2 + .35 * i, _swish(.6, 240, 620), .4) for i in range(5)]])


def tahonk():
    """A bill squeaks, a tail slaps, a thimble spins."""
    return _seq(3.8, [(.3, _quack53(180), .5), (1.2, _pop49(240), .4), (1.7, _hit(.08, 110, 440, 24), .8), (1.8, _tin(440), .5), *[(2.0 + .22 * i, _tin(440 - 12 * i), .3) for i in range(6)]])


def tarow():
    """Rowing in a hat box over a shiny floor."""
    return _seq(3.8, [*[(.1 + .6 * i, _swish(.45, 260, 700), .4) for i in range(6)], *[(.4 + .6 * i, _paws(1), .4) for i in range(6)]])


def tamachine():
    """A giant sewing machine."""
    return _seq(4.0, [(.0, _sew54(3.0), .5), *[(.3 + .4 * i, _pop49(220 + 30 * i), .4) for i in range(4)], (3.1, _bell(660, .7), .4)])


def tastreet():
    """A sign of scissors opens and shuts over hills."""
    return _seq(3.8, [*[(.3 + .9 * i, _snip54(), .5) for i in range(4)], (.0, _swish(3.2, 160, 380), .2), (2.6, _bell(523, .6), .3)])


def tabig():
    """Scissors twice his size swing him round."""
    return _seq(4.0, [(.1, _creak(.5, 130, 190), .4), *[(.7 + .6 * i, _snip54(180), .7) for i in range(4)], *[(.5 + .6 * i, _swish(.5, 180, 700), .4) for i in range(4)], (3.2, _steam(.4), .2)])


def tabow():
    """Three turns of ribbon and a knot."""
    return _seq(3.6, [*[(.3 + .5 * i, _swish(.4, 240, 780), .5) for i in range(3)], (2.0, _creak(.3, 220, 300), .4), (2.4, _pop49(330), .5), (2.7, _tin(230), .3)])


def tahug():
    """A soft hug; a tape runs out of its case."""
    return _seq(3.8, [(.3, _jelly(), .5), (.9, _ooh(165, .5), .3), (1.4, _motor(2.0, 120, 90), .25), (3.4, _click(420), .4)])


def talondon():
    """A town of cloth, hoofs and a far clock."""
    return _seq(4.0, [*[(.1 + .28 * i, _wood(210 + 20 * (i % 2), 26), .3) for i in range(13)], (1.0, _bell(262, 1.4), .4), (2.4, _bell(220, 1.4), .4)])


def tasail():
    """A ship climbs waves of ribbon."""
    return _seq(4.0, [(.0, _swish(3.8, 140, 520), .5), (.5, _creak(.8, 100, 140), .5), (1.9, _creak(.8, 140, 100), .5), (2.8, _wood(200, 20), .4)])


def taskin():
    """Straw flies, a stiff skin rises, a paper unrolls."""
    return _seq(3.8, [(.2, _creak(.4, 160, 230), .4), (.7, _swish(.5, 240, 760), .5), (1.4, _sheet(.6), .5), (2.4, _sheet(.4), .4), (3.0, _bub(), .4)])


def taopen():
    """A scholar bursts with laughter."""
    return _seq(4.0, [(.2, _creak(.3, 170, 230), .4), *[(.9 + .22 * i, _voice53(((0, 230 - 6 * i), (.16, 180)), .16, (600, 1100), 0, .5), .4) for i in range(10)], *[(1.0 + .5 * i, _hit(.09, 90, 380, 20), .6) for i in range(5)]])


def tadoubt():
    """A lamp on a cord, slow steps, a long hm."""
    return _seq(4.0, [(.0, _creak(.6, 150, 130), .25), *[(.4 + .7 * i, _paws(1), .4) for i in range(4)], (2.4, _hum(((0, 110), (.5, 131), (.9, 104)), 1.0, .5), .5)])


def tasnip():
    """Four times snip, like a mirror."""
    return _seq(3.6, [(.3, _swish(.3, 240, 700), .4), *[(.9 + .4 * i, _snip54(200 + 20 * (i % 2)), .6) for i in range(4)], (2.9, _pop49(300), .4)])


def taround():
    """Two towers of steel come down and lift an edge."""
    return _seq(4.0, [(.2, _swish(1.2, 700, 160), .6), (1.3, _hit(.14, 60, 300, 14), .8), (1.4, _tin(170), .6), (2.0, _creak(1.0, 80, 120), .5), (3.2, _ooh(196, .4), .3)])


def tadrawer():
    """A drawer without an end."""
    return _seq(4.0, [(.1, _creak(2.6, 130, 180), .4), *[(.3 + .3 * i, _paws(1), .4) for i in range(9)], (3.1, _hit(.10, 90, 380, 18), .6), (3.3, _tin(330), .3)])


def tamarks():
    """Small golden threads rise one by one."""
    return _seq(4.0, [*[(.2 + .32 * i, _bell((392, 440, 523, 587, 659)[i % 5], .5), .25) for i in range(11)]])


def tabelieve():
    """A fair where everything is a lie."""
    return _seq(3.8, [*[(.1 + .3 * i, _bell((392, 494, 587)[i % 3], .25), .25) for i in range(9)], (1.0, _pop49(260), .5), (1.8, _pop49(320), .5), (2.9, _tin(480), .5)])


def taparade():
    """A carousel; heads fall off, one after the other."""
    return _seq(4.0, [(.0, _motor(3.6, 46, 46), .25), *[(.2 + .3 * i, _bell((523, 659, 587, 698)[i % 4], .25), .2) for i in range(11)], *[(1.8 + .28 * i, _hit(.06, 130 + 12 * i, 460, 28), .5) for i in range(6)]])


def tacrank():
    """A crank; doors spring open."""
    return _seq(3.8, [*[(.1 + .16 * i, _click(360 + 14 * (i % 3)), .35) for i in range(8)], (1.4, _spr(220, .5), .6), (2.2, _spr(262, .5), .6), (3.1, _creak(.6, 130, 100), .4)])


def tawash():
    """One drop; the colour runs down."""
    return _seq(3.8, [(.4, _drip(560), .6), (.9, _pour(1.4, 260, 800), .4), (2.5, _pop49(300), .4), (2.9, _voice53(((0, 260), (.12, 200)), .12, (700, 1200), 0, .4), .4)])


def tapainter():
    """A brush, three blots, wings."""
    return _seq(3.8, [*[(.2 + .9 * i, _swish(.35, 300, 640), .4) for i in range(3)], *[(.5 + .9 * i, _plop(), .5) for i in range(3)], *[(.8 + .9 * i, _flap(), .4) for i in range(3)]])


def tatank():
    """A curtain, a tank, a crowd."""
    return _seq(4.0, [(.1, _swish(.9, 200, 680), .5), *[(.9 + .3 * i, _bub(), .4) for i in range(8)], (1.6, _ooh(147, .9), .4), (1.7, _ooh(196, .8), .3)])


def taunzip():
    """A zip, a line, coins."""
    return _seq(3.8, [(.3, _creak(.7, 240, 420), .4), (1.2, _swish(.4, 260, 640), .4), *[(1.9 + .22 * i, _tin(500 + 14 * (i % 3)), .3) for i in range(5)], (3.1, _gulp(), .5)])


def tatesters():
    """Lenses, combs, tongs, a cat."""
    return _seq(4.0, [*[(.1 + .28 * i, (_click(380), _wood(260, 28), _tin(420))[i % 3], .4) for i in range(12)], (1.4, _peep(420), .3), (2.8, _creak(.4, 220, 300), .3)])


def taknock():
    """Knocks at a door by night; buttons roll."""
    return _seq(4.0, [(.3, _hit(.12, 80, 340, 18), .9), (.7, _hit(.12, 80, 340, 18), .9), (1.1, _hit(.12, 84, 340, 18), 1.), *[(1.3 + .16 * i, _click(330 + 12 * (i % 4)), .25) for i in range(9)], (3.0, _heart(), .4)])


def taenter():
    """A door flies open; flat angry feet."""
    return _seq(4.0, [(.1, _hit(.14, 80, 360, 16), .9), *[(.6 + .28 * i, _hit(.05, 150 + 10 * (i % 2), 480, 28), .6) for i in range(6)], (2.4, _sheet(.3), .5), (2.8, _quack53(230), .6), (3.1, _quack53(200), .6)])


def tatap():
    """Knock on wood, on a pumpkin, on a bill."""
    return _seq(3.8, [(.4, _wood(300, 26), .6), (1.2, _hit(.10, 120, 420, 20), .6), (2.0, _wood(420, 30), .7), (2.1, _tin(520), .3), (2.9, _quack53(190), .4)])


def tadrum():
    """A roll with the bill on a thimble."""
    return _seq(3.8, [*[(.2 + .07 * i, _tin(430 + 10 * (i % 3)), .30) for i in range(24)], *[(.3 + .28 * i, _wood(250, 30), .3) for i in range(7)], *[(2.4 + .3 * i, _peep(440 + 30 * i), .25) for i in range(4)]])


def tabend():
    """A bill is rolled up; it springs back."""
    return _seq(3.6, [(.3, _creak(.7, 150, 200), .4), (1.2, _spr(165, .6), .6), (1.5, _jelly(), .5), (2.3, _spr(196, .5), .4), (2.6, _jelly(), .4)])


def tatickle():
    """A feather, and a whole house laughs."""
    return _seq(4.0, [(.2, _swish(.4, 320, 700), .3), *[(.8 + .2 * i, _voice53(((0, 300 - 8 * i), (.12, 240)), .12, (700, 1200), 0, .4), .35) for i in range(9)], *[(1.0 + .3 * i, _wood(230 + 18 * (i % 4), 26), .4) for i in range(9)]])


def tapoints():
    """Thousands of small lights wake up in waves."""
    return _seq(4.2, [*[(.1 + .18 * i, _bell(330 + 28 * (i % 9), .35), .16) for i in range(20)], *[(.6 + .7 * i, _paws(1), .3) for i in range(5)]])


def taplug():
    """A bulb that will not burn, then does."""
    return _seq(3.8, [*[(.2 + .45 * i, _click(360 + 20 * i), .4) for i in range(4)], (2.2, _buzz54(.7), .5), (2.3, _bell(587, .7), .4), (3.2, _swish(.3, 500, 240), .4)])


def tascale():
    """A tailor's court: scales, cloth, a stamp."""
    return _seq(3.8, [(.2, _creak(.5, 180, 230), .3), (.9, _swish(.5, 240, 720), .5), (1.7, _tin(300), .3), (2.6, _hit(.09, 95, 400, 22), .9)])


def tahatoff():
    """Flat feet into the evening; a wheel after them."""
    return _seq(4.0, [*[(.1 + .3 * i, _hit(.05, 150 + 10 * (i % 2), 460, 28), .4) for i in range(8)], (.6, _motor(1.6, 66, 88), .3), (2.4, _hit(.10, 90, 380, 18), .7), (2.6, _tin(400), .4), (3.2, _quack53(180), .4)])


def tadive():
    """Three splashes, and then we are below."""
    return _seq(4.2, [(.2, _slosh(.8), .7), (.8, _slosh(.8), .7), (1.4, _hit(.14, 60, 300, 12), .7), (1.5, _slosh(1.2), .8), *[(1.8 + .2 * i, _bub(), .45) for i in range(10)]])


def tashut():
    """Two lids like shutters, underwater knocking."""
    return _seq(3.8, [(.4, _click(300), .6), (.7, _click(280), .6), *[(1.4 + .3 * i, _hit(.06, 160, 420, 28), .4) for i in range(3)], *[(.2 + .45 * i, _bub(), .3) for i in range(8)]])


def tadoors():
    """Shutters, bolts, a tap: closed for diving."""
    return _seq(4.0, [(.3, _creak(.4, 230, 160), .4), (.8, _hit(.08, 120, 420, 24), .7), (1.3, _creak(.4, 230, 160), .4), (1.8, _hit(.08, 120, 420, 24), .7), (2.4, _creak(.4, 300, 260), .3), (3.0, _click(360), .5)])


def tastones():
    """Stones are thrown out of the way at the last moment."""
    return _seq(4.0, [*[(.3 + .45 * i, _hit(.09, 80 + 10 * (i % 3), 320, 18), .7) for i in range(6)], *[(.1 + .3 * i, _bub(), .3) for i in range(11)], (3.1, _swish(.6, 200, 600), .4)])


def tasparks():
    """Every creature writes in gold."""
    return _seq(4.2, [*[(.2 + .5 * i, _one((330, 392, 440, 523)[i % 4], .5), .3) for i in range(8)], *[(.4 + .6 * i, _bub(), .3) for i in range(6)]])


def taradio():
    """A wooden radio looks for a station."""
    return _seq(4.0, [(.1, _click(340), .5), (.3, _swish(.5, 240, 520), .3), (.8, _croak53(120), .5), (1.4, _plop(), .5), *[(1.9 + .22 * i, _tock(), .5) for i in range(7)], (3.4, _bell(523, .5), .4)])


def tasweep():
    """A bill swings over the mud like a scythe."""
    return _seq(4.0, [*[(.1 + .6 * i, _swish(.55, 180, 480), .5) for i in range(5)], (2.6, _one(440, .5), .4), (3.0, _crunch(), .4), (3.3, _bub(), .4)])


def tasocks():
    """Clothes fly out of a chest."""
    return _seq(3.8, [*[(.1 + .35 * i, _swish(.35, 240, 760), .45) for i in range(8)], (1.6, _tin(330), .5), *[(.35 + .7 * i, _hit(.06, 120, 420, 26), .4) for i in range(5)]])


def tafound():
    """A cloud of wool, cheeks like balloons."""
    return _seq(3.8, [(.3, _swish(.6, 200, 700), .5), (.6, _pop49(230), .6), *[(1.0 + .2 * i, _bub(), .4) for i in range(11)], (3.2, _hum(((0, 147), (.4, 196)), .5, .4), .4)])


def taboat():
    """A knock on a closed bill."""
    return _seq(3.8, [(.0, _slosh(2.4), .3), (.7, _wood(330, 28), .5), (1.0, _wood(330, 28), .5), (1.9, _spr(196, .4), .4), (2.7, _hum(((0, 131), (.5, 110)), .7, .4), .5)])


def tabags():
    """A small store behind the cheek."""
    return _seq(4.0, [(.3, _bell(784, .4), .3), (.9, _pen(.5), .4), (1.7, _bub(), .4), (2.4, _swish(.6, 260, 620), .3), (3.0, _bell(784, .4), .3)])


def tadenture():
    """A clockwork set of teeth runs off."""
    return _seq(4.0, [*[(.1 + .12 * i, _click(320), .3) for i in range(6)], *[(1.0 + .13 * i, _wood(330 + 20 * (i % 2), 34), .4) for i in range(17)], (3.4, _pop49(260), .5)])


def tapick():
    """Pebbles are chosen like jewels."""
    return _seq(3.8, [*[(.2 + .45 * i, _wood(360 + 24 * (i % 3), 34), .4) for i in range(5)], (2.6, _grit(.7), .6), (3.3, _gulp(), .4)])


def tamenu():
    """A silver lid, one small stone."""
    return _seq(3.8, [(.3, _tin(520), .4), (.4, _bell(659, 1.0), .4), (1.7, _wood(400, 34), .5), (2.4, _click(420), .4), (3.0, _crunch(), .5)])


def tamill():
    """A mill as big as a house."""
    return _seq(4.2, [(.0, _grit(3.6), .5), *[(.1 + .5 * i, _hit(.13, 60, 280, 14), .6) for i in range(7)], (1.0, _bub(), .3), (2.2, _bub(), .3), (3.0, _slosh(.8), .4)])


def talift():
    """A lift that finds a brick wall."""
    return _seq(3.8, [(.0, _motor(1.6, 70, 60), .3), (1.7, _bell(784, .7), .5), (2.0, _creak(.4, 160, 220), .3), (2.7, _hit(.07, 110, 420, 26), .6), (3.1, _bell(784, .5), .4)])


def taslide():
    """Down a red slide without a stop."""
    return _seq(4.0, [(.1, _swish(1.6, 220, 760), .6), (1.4, _swish(1.4, 260, 820), .6), (2.4, _ooh(262, .6), .3), (3.1, _slosh(.6), .5)])


def taparts():
    """A box of spare parts; a bagpipe of a stomach."""
    return _seq(3.8, [(.2, _grit(.4), .4), *[(.4 + .12 * i, _click(360 + 14 * (i % 4)), .3) for i in range(9)], (1.8, _voice53(((0, 110), (.8, 140)), .9, (360, 760), .02, .5), .4), (3.0, _pop49(280), .4)])


def tagnaw():
    """Teeth come through a door."""
    return _seq(4.0, [*[(.1 + .15 * i, _grit(.12), .5) for i in range(16)], (2.7, _crk(), .6), (2.9, _hit(.12, 80, 360, 16), .8), (3.4, _tin(380), .4)])


def tamister():
    """A flat tail claps on wood."""
    return _seq(3.8, [(.3, _paws(2), .4), (1.1, _hit(.10, 90, 420, 20), 1.), *[(1.2 + .08 * i, _wood(230 + 12 * (i % 4), 26), .3) for i in range(8)], (2.5, _hit(.10, 90, 420, 20), .9)])


def taslate():
    """A small roller over tiles."""
    return _seq(3.8, [*[(.1 + .10 * i, _wood(300 + 10 * (i % 3), 32), .3) for i in range(22)], (2.8, _swish(.5, 260, 520), .4)])


def tacarpet():
    """A carpet is beaten, somebody rolls in it."""
    return _seq(4.0, [*[(.2 + .45 * i, _hit(.11, 75, 320, 16), .7) for i in range(4)], (2.1, _swish(1.4, 180, 520), .5), (3.4, _ooh(165, .4), .3)])


def talarder():
    """Snow outside, a slice of butter inside."""
    return _seq(4.0, [(.0, _swish(3.6, 160, 380), .25), (.8, _creak(.4, 180, 220), .3), (1.6, _slosh(.4), .4), (2.4, _crunch(), .3), (3.0, _hum(((0, 131), (.5, 165)), .7, .4), .5)])


def taicebox():
    """A small fridge on wheels takes the bend too fast."""
    return _seq(3.8, [(.0, _motor(1.6, 74, 96), .3), (1.6, _creak(.4, 220, 330), .4), (2.0, _tin(240), .7), *[(2.1 + .16 * i, _pop49(220 + 24 * i), .4) for i in range(6)]])


def tarudder():
    """A tail steers through the threads of a river."""
    return _seq(4.0, [(.0, _slosh(1.8), .5), (1.4, _swish(.8, 200, 620), .4), (1.9, _slosh(1.8), .5), (3.0, _bell(494, .6), .3)])


def tasorry():
    """A certificate is eaten."""
    return _seq(3.8, [(.3, _sheet(.4), .5), (1.2, _crunch(), .4), (1.6, _crunch(), .4), (2.3, _crunch(), .4), (2.9, _grit(.3), .4), (3.3, _ooh(147, .4), .3)])


def taneigh():
    """The whole quarter comes in."""
    return _seq(4.2, [*[(.1 + .22 * i, _paws(1), .5) for i in range(12)], (.6, _quack53(210), .4), (1.3, _croak53(131), .4), (2.0, _cluck54(), .4), (2.8, _bell(587, .5), .3)])


def tafitting():
    """A prince before a mirror."""
    return _seq(3.8, [(.2, _creak(.8, 220, 240), .2), (.9, _swish(.4, 260, 680), .4), (1.6, _wood(360, 30), .4), (2.2, _swish(.6, 220, 720), .4), (3.0, _hum(((0, 165), (.4, 196)), .5, .4), .4)])


def taforest():
    """A wood of hair; a giant hand from above."""
    return _seq(4.0, [(.0, _swish(3.4, 180, 420), .3), (1.0, _hit(.16, 55, 260, 10), .7), *[(.4 + .5 * i, _grit(.3), .3) for i in range(6)], (2.9, _ooh(131, .5), .3)])


def talayers():
    """A lid of straw, golden wool under it."""
    return _seq(3.8, [(.3, _creak(.5, 140, 180), .3), (1.0, _swish(.8, 240, 560), .5), (2.1, _hit(.12, 70, 260, 12), .5), (2.5, _steam(.6), .2), (3.0, _ooh(147, .5), .3)])


def taice():
    """Teeth chatter; somebody drinks cocoa in the ice."""
    return _seq(4.0, [*[(.1 + .09 * i, _wood(420, 40), .25) for i in range(20)], (.0, _swish(3.4, 160, 360), .25), (2.3, _slosh(.5), .4), (3.0, _gulp(), .5)])


def tatwins():
    """Two pull one blanket."""
    return _seq(3.6, [*[(.2 + .6 * i, _swish(.5, 220, 520), .5) for i in range(5)], *[(.4 + 1.2 * i, _creak(.3, 150, 190), .3) for i in range(3)]])


def talamp():
    """A brass owl; the light is turned down."""
    return _seq(4.0, [(.3, _tin(300), .5), (.9, _click(340), .5), (1.4, _swish(.4, 300, 200), .4), (1.8, _swish(.4, 280, 190), .4), (2.2, _swish(.4, 260, 180), .4), (3.0, _click(280), .6)])


def taglow():
    """Green light, wave after wave."""
    return _seq(4.2, [(.0, _hum(((0, 98), (2.0, 147), (3.8, 131)), 4.0, .4), .5), *[(.4 + .45 * i, _bell((294, 392, 440, 587)[i % 4], .9), .2) for i in range(8)]])


def taturn():
    """Dark marbles go in, green ones come out."""
    return _seq(4.0, [*[(.1 + .24 * i, _click(300 + 12 * (i % 3)), .3) for i in range(12)], *[(.9 + .32 * i, _plop(), .4) for i in range(8)], *[(1.2 + .32 * i, _bell(440 + 40 * (i % 4), .3), .2) for i in range(7)]])


def tawish():
    """A fashion show at night, and a stumble."""
    return _seq(3.8, [*[(.1 + .4 * i, _paws(1), .5) for i in range(6)], *[(.5 + .6 * i, _click(420), .4) for i in range(4)], (2.8, _swish(.4, 240, 700), .5), (3.1, _hit(.12, 80, 340, 16), .7)])


def tastop():
    """A finger, a spur, a goalkeeper."""
    return _seq(3.8, [(.0, _hum(((0, 73), (1.4, 92)), 1.6, .5), .5), (1.6, _swish(.4, 220, 860), .7), (2.0, _hit(.10, 90, 380, 18), .8), *[(2.2 + .10 * i, _click(330 + 16 * (i % 4)), .3) for i in range(10)]])


def tacompare():
    """A duel with a pin cushion."""
    return _seq(3.8, [(.3, _tin(560), .3), (1.3, _swish(.4, 200, 500), .3), (2.0, _swish(.2, 300, 900), .5), (2.2, _peep(380), .4), *[(2.4 + .16 * i, _paws(1), .3) for i in range(7)]])


def taswell():
    """A glove swells and lifts off; days fly by."""
    return _seq(4.0, [(.4, _click(420), .4), (.7, _creak(.9, 90, 190), .5), (1.6, _pop49(200), .4), *[(1.8 + .2 * i, _sheet(.18), .4) for i in range(10)]])


def taweeper():
    """A viper weeps in bows; bucket after bucket."""
    return _seq(4.0, [(.3, _voice53(((0, 260), (.7, 180)), .8, (500, 1000), .03, .4), .4), *[(1.2 + .13 * i, _drip(420 + 30 * (i % 4)), .4) for i in range(18)], (1.7, _tin(250), .6), (2.4, _tin(270), .6), (3.1, _tin(290), .6)])


def talawyer():
    """A little bottle is held up to the light."""
    return _seq(3.8, [(.3, _pshh54(.7), .3), (1.2, _bell(698, .7), .4), (2.0, _pen(.8), .4), (3.0, _pshh54(.5), .3)])


def tashoes():
    """Boots, slippers, flippers: nothing fits."""
    return _seq(3.8, [(.3, _hit(.05, 140, 460, 28), .5), (.8, _hit(.09, 100, 380, 20), .6), (1.2, _hit(.05, 140, 460, 28), .5), (1.7, _hit(.09, 110, 380, 20), .6), (2.2, _jelly(), .4), (2.7, _hit(.08, 120, 420, 24), .6), (3.2, _pshh54(.3), .25)])


def taspurs():
    """A lamp goes along a row of feet."""
    return _seq(3.8, [*[(.1 + .5 * i, _paws(1), .4) for i in range(6)], (.8, _one(587, .5), .4), (2.2, _one(587, .5), .4), (1.0, _pop49(300), .4), (2.4, _pop49(300), .4), (3.2, _pshh54(.4), .2)])


def tatarget():
    """Four needles like darts, then a mirror."""
    return _seq(3.8, [*[(.2 + .45 * i, _swish(.12, 400, 900), .4) for i in range(4)], *[(.32 + .45 * i, _wood(240 + 10 * i, 26), .6) for i in range(4)], (2.8, _tin(330), .5), (3.1, _bell(494, .6), .4)])


def taduel():
    """A duel of feet; somebody yawns."""
    return _seq(4.0, [*[(.2 + .3 * i, _paws(1), .4) for i in range(4)], *[(1.6 + .37 * i, _tin(480 + 24 * (i % 2)), .5) for i in range(6)], (1.9, _ooh(147, .8), .3), (3.3, _bell(523, .6), .3)])


def tachair():
    """Cloth in the air, a dive, something is caught."""
    return _seq(4.0, [(.2, _paws(5), .3), (1.0, _roll(.8), .3), (1.9, _swish(.5, 220, 820), .5), *[(2.1 + .14 * i, _hit(.08, 90, 300, 18), .4) for i in range(5)], (2.6, _tin(400), .5)])


def tagrape():
    """A grape weighs as much as the egg."""
    return _seq(3.6, [(.2, _creak(.9, 240, 260), .2), (.9, _tin(520), .3), (2.0, _tin(440), .5), (2.1, _swish(.4, 240, 800), .5), (2.6, _pop49(330), .5)])


def taladder():
    """Down he slides, left and right; the chart tears."""
    return _seq(3.8, [(.3, _click(380), .4), (.7, _creak(.5, 300, 160), .4), (1.5, _click(380), .4), (1.9, _creak(.5, 300, 160), .4), (2.7, _rip54(.6), .6), (3.4, _pop49(262), .5)])


def tabook():
    """A book whose pages stand up."""
    return _seq(4.0, [(.2, _sheet(.5), .5), (.8, _crk(), .4), (1.5, _sheet(.6), .6), (2.0, _pop49(320), .5), (2.8, _sheet(.6), .6), (3.4, _bub(), .3)])


def taclaim():
    """A hen makes a claim."""
    return _seq(3.8, [*[(.1 + .14 * i, _paws(1), .4) for i in range(5)], (1.0, _flap(), .5), (1.4, _cluck54(), .5), *[(1.8 + .11 * i, _wood(330, 32), .4) for i in range(4)], (2.4, _sheet(.3), .4), (3.0, _cluck54(180), .5)])


def tashells():
    """A hard one and a soft one."""
    return _seq(4.0, [(.3, _wood(380, 30), .6), (.8, _wood(380, 30), .6), (.9, _spr(294, .4), .4), *[(1.6 + .28 * i, _jelly(), .4) for i in range(5)], (2.9, _swish(.4, 240, 800), .4), (3.4, _tin(420), .6)])


def tasocks2():
    """A mountain of scarves and caps."""
    return _seq(3.8, [*[(.1 + .3 * i, _hit(.10, 80 + 8 * i, 280, 18), .5) for i in range(9)], (.0, _swish(2.8, 180, 420), .2), (3.0, _steam(.7), .4)])


def taburrow():
    """Ten days run over a warm bed."""
    return _seq(4.2, [*[(.4 + .32 * i, _bell(330 + 22 * i, .4), .22) for i in range(10)], (.0, _hum(((0, 98), (1.8, 110), (3.6, 98)), 4.0, .4), .4)])


def tanap():
    """A hen snores; nobody may move."""
    return _seq(4.0, [*[(.2 + 1.3 * i, _voice53(((0, 92), (.7, 118)), .8, (300, 640), .03, .4), .4) for i in range(3)], *[(1.0 + 1.3 * i, _bub(), .3) for i in range(2)], (1.6, _paws(3), .2)])


def tabean():
    """A soft egg opens; something rolls."""
    return _seq(3.8, [(.3, _jelly(), .4), (1.0, _pop49(280), .5), (1.3, _rip54(.3), .3), (1.6, _roll(.9), .4), (2.7, _pop49(360), .4), (3.1, _peep(400), .2)])


def tabottles():
    """Bottles, bigger and bigger."""
    return _seq(4.0, [(.0, _motor(1.4, 70, 60), .25), *[(.1 + .16 * i, _bell(523 + 40 * (i % 4), .2), .2) for i in range(9)], *[(1.6 + .13 * i, _slosh(.12), .5) for i in range(7)], (2.8, _roll(1.0), .5)])


def tasun():
    """A quiet meadow, a fan, small pearls."""
    return _seq(4.0, [(.0, _cric(), .15), *[(.3 + .5 * i, _swish(.4, 260, 480), .3) for i in range(6)], *[(1.4 + .4 * i, _one(440 + 40 * i, .5), .25) for i in range(5)]])


def taoil():
    """Somebody runs on a spool and sweats oil."""
    return _seq(4.0, [(.0, _motor(2.6, 74, 92), .3), *[(.1 + .19 * i, _drip(340 + 20 * (i % 4)), .4) for i in range(13)], (1.7, _swish(.9, 260, 820), .5), (1.8, _quack53(260), .5), (3.0, _slosh(.6), .5)])


def tadew():
    """Pearls climb the hairs like dew."""
    return _seq(4.2, [*[(.2 + .36 * i, _one((330, 392, 440, 494)[i % 4], .5), .25) for i in range(9)], *[(1.0 + .5 * i, _slosh(.18), .3) for i in range(6)]])


def tacow():
    """A cow in a door that is too small."""
    return _seq(4.0, [*[(.2 + .45 * i, _hit(.13, 70, 300, 14), .6) for i in range(5)], (.9, _creak(.7, 110, 80), .5), (1.2, _bell(440, .5), .4), (2.3, _moo53(), .5), (3.4, _tin(250), .7)])


def tareferee():
    """A tug of war for a jug; a whistle."""
    return _seq(3.8, [*[(.1 + .5 * i, _creak(.45, 120 + 16 * (i % 2), 160), .5) for i in range(5)], (.8, _moo53(110), .3), (2.6, _whis54(), .4), (3.1, _click(360), .4)])


def taschool():
    """A cow at evening school."""
    return _seq(4.0, [(.3, _wood(380, 32), .4), (.7, _wood(380, 32), .4), (1.5, _voice53(((0, 90), (1.0, 130)), 1.1, (300, 640), .05, .5), .5), (2.8, _drip(520), .7), *[(3.1 + .16 * i, _clap(), .3) for i in range(4)]])


def tacake():
    """Whisk, puff, a cake jumps up."""
    return _seq(4.2, [*[(.1 + .13 * i, _wood(300 + 16 * (i % 2), 30), .3) for i in range(14)], (2.2, _hit(.14, 70, 300, 12), .6), (2.3, _swish(.6, 200, 700), .5), (2.6, _bell(523, .8), .4), *[(3.0 + .16 * i, _clap(), .3) for i in range(5)]])


def tapanel():
    """Three scholars shake their heads."""
    return _seq(3.8, [(.2, _creak(.4, 150, 180), .3), (.9, _hum(((0, 110), (.5, 98)), .7, .4), .4), (2.0, _hum(((0, 131), (.4, 110)), .6, .4), .4), (2.7, _hum(((0, 98), (.4, 82)), .6, .4), .4), (3.2, _roll(.4), .3)])


def tayears():
    """Years run by behind a quarrel."""
    return _seq(4.2, [*[(.1 + .55 * i, _swish(.5, 240, 760), .4) for i in range(7)], *[(.1 + .28 * i, _brass(131 + 20 * (i % 4), .16), .22) for i in range(13)]])


def tadust():
    """A cloud of dust, a heap of paper."""
    return _seq(4.0, [(.6, _pop49(240), .5), (.7, _swish(.7, 200, 560), .5), *[(1.3 + .14 * i, _sheet(.16), .4) for i in range(14)], (3.4, _pop49(330), .4)])


def taseesaw():
    """Yes and no on a ruler."""
    return _seq(4.0, [*[(.2 + .5 * i, _creak(.35, 170, 230), .4) for i in range(6)], *[(.4 + .5 * i, _hit(.10, 85, 340, 18), .6) for i in range(6)], (3.4, _voice53(((0, 92), (.4, 112)), .5, (300, 640), .02, .4), .4)])


def taphone():
    """A telephone as big as a cupboard."""
    return _seq(4.0, [(.0, _grit(1.0), .4), *[(1.0 + .12 * i, _bell(523 + 60 * (i % 2), .12), .3) for i in range(7)], (2.0, _click(320), .6), (2.6, _hit(.06, 130, 420, 26), .5), (3.2, _click(340), .5)])


def taears():
    """Letters fly; nobody hears."""
    return _seq(4.0, [*[(.3 + .45 * i, _flap(), .4) for i in range(7)], *[(.9 + .45 * i, _hit(.05, 130, 440, 30), .3) for i in range(6)], (.0, _fire52(), .25)])


def talibrary():
    """A corridor of books, all empty."""
    return _seq(3.8, [(.0, _motor(1.0, 64, 60), .25), (1.0, _swish(.3, 240, 560), .4), (1.4, _hit(.11, 80, 340, 16), .6), (2.0, _swish(.3, 240, 560), .4), (2.4, _hit(.11, 80, 340, 16), .6), (3.1, _bell(587, .7), .4)])


def taboat2():
    """A paper ship lands; somebody dances."""
    return _seq(4.2, [(.0, _slosh(1.6), .5), (1.4, _hit(.09, 100, 380, 20), .5), (1.7, _paws(5), .4), (3.0, _bell(659, .7), .4), *[(3.1 + .2 * i, _paws(1), .5) for i in range(5)]])


def tasampler():
    """A sign is sewn, hung up, and falls."""
    return _seq(4.0, [*[(.1 + .2 * i, _swish(.16, 320, 700), .3) for i in range(10)], (2.3, _tin(330), .4), (3.0, _hit(.13, 75, 380, 14), 1.), (3.2, _tin(400), .5)])


def talantern():
    """A glowing knot behind a cloth."""
    return _seq(4.0, [(.0, _paws(4), .25), (1.2, _hum(((0, 98), (1.0, 165)), 1.4, .4), .5), *[(2.0 + .25 * i, _bell(330 + 30 * i, .4), .22) for i in range(8)]])


def tapatterns():
    """Paper in at the front, a duck out at the back."""
    return _seq(4.0, [(.0, _sew54(3.6), .4), (.8, _pop49(262), .5), (1.9, _pop49(294), .5), (2.1, _quack53(230), .5), (3.0, _pop49(330), .5), (3.2, _cluck54(), .5)])


def tatwo():
    """Two small doors open."""
    return _seq(3.8, [(.3, _swish(.5, 240, 620), .4), (1.5, _creak(.4, 200, 280), .4), (1.9, _bell(523, .5), .4), (2.3, _creak(.4, 220, 300), .4), (2.7, _bell(659, .5), .4)])


def taeasy():
    """He juggles on a rope and whistles."""
    return _seq(4.0, [(.0, _creak(1.6, 130, 150), .25), *[(.2 + .6 * i, _swish(.3, 260, 700), .35) for i in range(6)], *[(.3 + .45 * i, _voice53(((0, 523 + 60 * (i % 3)), (.3, 560)), .32, (560, 700), .01, .3), .25) for i in range(7)]])


def taten():
    """Ten pieces on a washing line."""
    return _seq(4.2, [*[(.2 + .28 * i, _click(320 + 14 * i), .5) for i in range(10)], (.3, _creak(2.6, 110, 80), .3), (3.4, _bell(523, .6), .4)])


def tatent():
    """A tent rises, sighs and falls."""
    return _seq(4.2, [(.1, _swish(1.0, 180, 760), .6), (1.2, _pop49(300), .4), (2.3, _swish(1.1, 640, 140), .6), (3.1, _hit(.16, 60, 280, 10), .6), (3.5, _tin(400), .4)])


def tamatch():
    """Two pieces that fit; a slow look."""
    return _seq(4.0, [(.3, _cluck54(), .4), (1.4, _click(400), .6), (1.5, _bell(587, .9), .4), (2.6, _hum(((0, 131), (.6, 147)), .8, .3), .4), (3.3, _swish(.5, 240, 480), .3)])


def tabird():
    """One flap, two flaps, then the pillows."""
    return _seq(4.0, [*[(.7 + .15 * i, _flap(), .4) for i in range(10)], (2.4, _swish(.5, 760, 160), .5), (2.8, _hit(.16, 60, 260, 10), .8), *[(3.0 + .2 * i, _swish(.2, 280, 420), .2) for i in range(5)]])


def taunroll():
    """A roll of cloth runs far away into another time."""
    return _seq(4.4, [(.3, _hit(.10, 80, 320, 16), .6), (1.1, _roll(2.6), .5), (1.2, _swish(2.8, 200, 560), .4), (3.0, _hit(.2, 46, 220, 8), .6), (3.7, _hit(.2, 46, 220, 8), .7)])


def talineup():
    """A lamp goes along five suspects."""
    return _seq(4.0, [(.0, _motor(3.2, 58, 60), .2), (.4, _quack53(200), .35), (1.1, _peep(360), .3), (1.8, _peep(420), .3), (2.5, _pshh54(.3), .25), (3.1, _cluck54(), .4)])


def talabels():
    """Small labels turn on their threads."""
    return _seq(3.8, [(.0, _creak(3.0, 180, 200), .18), *[(.4 + .6 * i, _click(400 + 16 * i), .4) for i in range(5)], (3.2, _bell(587, .5), .35)])


def tareturn():
    """All still there: four ticks."""
    return _seq(4.0, [(.3, _quack53(210), .4), (.9, _pen(.25), .5), (1.2, _hit(.09, 90, 400, 20), .7), (1.8, _pen(.25), .5), (2.4, _swish(.4, 260, 520), .3), (2.7, _pen(.25), .5), (3.2, _bell(698, .3), .3), (3.6, _pen(.25), .5)])


def tafork():
    """A road that forks; small bundles."""
    return _seq(4.2, [(.0, _swish(3.8, 150, 340), .25), *[(.1 + .17 * i, _paws(1), .3) for i in range(20)], (2.8, _moo53(120), .2), (3.4, _bell(392, .8), .3)])


def tafeet():
    """The ground jumps, twice."""
    return _seq(4.4, [(.3, _hit(.26, 42, 240, 7), 1.), (.4, _tin(300), .3), (1.5, _hit(.26, 40, 240, 7), 1.), (1.6, _tin(280), .3), (2.6, _voice53(((0, 62), (1.4, 50)), 1.5, (180, 420), .02, .6), .6)])


def takept():
    """Eggs on a shelf; one goes on in two arms."""
    return _seq(4.2, [*[(.4 + .5 * i, _wood(330 + 14 * i, 30), .4) for i in range(4)], *[(.6 + .5 * i, _paws(2), .3) for i in range(5)], (3.0, _creak(.4, 140, 100), .4), (3.4, _roll(.8), .5)])


def taoriginal():
    """A golden frame; the copies fall."""
    return _seq(4.0, [(.3, _bell(523, 1.2), .4), (.5, _bell(784, 1.0), .3), *[(1.9 + .45 * i, _hit(.12, 80 + 10 * i, 380, 15), .8) for i in range(3)], *[(1.6 + .45 * i, _creak(.25, 240, 180), .3) for i in range(3)]])


def tafive():
    """Five walk side by side in the low sun."""
    return _seq(4.4, [(.0, _swish(4.0, 140, 330), .25), *[(.1 + .4 * i, _paws(2), .45) for i in range(9)], (3.8, _click(300), .5)])


def tasorry2():
    """Scissors are laid down, a hat is given."""
    return _seq(4.2, [(.5, _tin(260), .4), (1.4, _tin(400), .3), (2.2, _hum(((0, 131), (.7, 147)), .9, .4), .4), (3.1, _tin(430), .4), (3.4, _bell(523, .8), .35)])


def tasew():
    """The machine races."""
    return _seq(4.0, [(.0, _sew54(3.6), .6), *[(.2 + .3 * i, _swish(.25, 260, 700), .3) for i in range(11)], (3.2, _steam(.5), .3)])


def tahat():
    """A small hat like a crown."""
    return _seq(4.0, [(.0, _paws(4), .3), *[(.2 + .16 * i, _drum(), .25) for i in range(7)], (1.6, _pop49(330), .5), (1.7, _bell(659, 1.0), .4), *[(2.3 + .2 * i, _clap(), .3) for i in range(8)]])


def tachoose():
    """A stage that turns: wings, a tail, ears."""
    return _seq(4.2, [*[(.9 + .9 * i, _swish(.45, 240, 820), .5) for i in range(3)], *[(1.3 + .9 * i, _pop49(262 + 34 * i), .5) for i in range(3)], (3.6, _bell(587, .6), .4)])


def tafridge():
    """A fridge in a tail."""
    return _seq(4.0, [(.2, _jelly(), .4), (1.0, _click(300), .5), (1.1, _steam(1.2), .3), (1.2, _hum(((0, 98), (1.6, 98)), 1.8, .3), .3), (2.4, _crunch(), .5), (3.3, _hit(.13, 80, 380, 14), .9)])


def tafollow():
    """Letters rain into a basket."""
    return _seq(4.0, [*[(.1 + .2 * i, _hit(.05, 140 + 10 * (i % 3), 440, 30), .3) for i in range(17)], *[(.3 + .6 * i, _swish(.4, 260, 560), .3) for i in range(5)], (2.6, _bell(659, .6), .3)])


def taseller():
    """A coat full of small bottles."""
    return _seq(4.2, [(.1, _wood(200, 18), .7), (.4, _wood(200, 18), .7), (.7, _creak(.8, 110, 150), .5), *[(2.1 + .13 * i, _bell(587 + 50 * (i % 5), .16), .2) for i in range(13)]])


def tapill():
    """A tin springs open, one pill rolls."""
    return _seq(3.8, [(.2, _tin(480), .5), (.3, _spr(330, .3), .4), (.8, _click(420), .4), (1.0, _roll(1.0), .4), (2.0, _grit(.3), .3), (2.6, _bell(494, 1.0), .35)])


def tastar():
    """A star with a tail over the hills."""
    return _seq(4.6, [(.0, _hum(((0, 73), (2.0, 110), (4.2, 98)), 4.4, .5), .6), (.0, _swish(4.2, 200, 700), .3), *[(.5 + .6 * i, _bell((294, 440, 587, 392)[i % 4], 1.0), .2) for i in range(6)]])


def tashutall():
    """Shutter after shutter; the last one is stuck."""
    return _seq(4.4, [*[(.4 + .7 * i, _hit(.11, 90, 420, 16), .9) for i in range(3)], *[(.2 + .7 * i, _creak(.2, 200, 280), .3) for i in range(3)], (2.6, _creak(.8, 130, 200), .5), (3.6, _hit(.13, 80, 400, 14), 1.), (4.0, _click(260), .5)])


NEW = {f.__name__: f for f in (
    talens, tarolls, tahonk, tarow, tamachine, tastreet, tabig, tabow, tahug, talondon, tasail, taskin, taopen, tadoubt, tasnip, taround, tadrawer, tamarks, tabelieve, taparade, tacrank, tawash,
    tapainter, tatank, taunzip, tatesters, taknock, taenter, tatap, tadrum, tabend, tatickle, tapoints, taplug, tascale, tahatoff, tadive, tashut, tadoors, tastones, tasparks, taradio, tasweep,
    tasocks, tafound, taboat, tabags, tadenture, tapick, tamenu, tamill, talift, taslide, taparts, tagnaw, tamister, taslate, tacarpet, talarder, taicebox, tarudder, tasorry, taneigh, tafitting,
    taforest, talayers, taice, tatwins, talamp, taglow, taturn, tawish, tastop, tacompare, taswell, taweeper, talawyer, tashoes, taspurs, tatarget, taduel, tachair, tagrape, taladder, tabook,
    taclaim, tashells, tasocks2, taburrow, tanap, tabean, tabottles, tasun, taoil, tadew, tacow, tareferee, taschool, tacake, tapanel, tayears, tadust, taseesaw, taphone, taears, talibrary,
    taboat2, tasampler, talantern, tapatterns, tatwo, taeasy, taten, tatent, tamatch, tabird, taunroll, talineup, talabels, tareturn, tafork, tafeet, takept, taoriginal, tafive, tasorry2, tasew,
    tahat, tachoose, tafridge, tafollow, taseller, tapill, tastar, tashutall)}
assert not set(NEW) & set(FX.FX), set(NEW) & set(FX.FX)
FX.FX.update(NEW)


def s01(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLMLC"),
            [("talens", .05, 0), ("tarolls", w(1) - .15, 0), ("tahonk", w(2) - .15, 0), ("tarow", w(3) - .15, 0), ("tamachine", w(4) - .15, 0),
             ("tastreet", w(5) - .15, 0), ("tabig", w(6) - .15, 0), ("tabow", w(7) - .15, 0), ("goldswell", w(7, -1), -10), ("tahug", w(8) - .15, 0)])


def s02(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("talondon", .05, 0), ("tasail", w(1) - .15, 0), ("taskin", w(2) - .15, 0), ("taopen", w(3) - .15, 0), ("tadoubt", w(4) - .15, 0),
             ("tasnip", w(5) - .15, 0), ("taround", w(6) - .15, 0), ("tadrawer", w(7) - .15, 0), ("tamarks", w(8) - .15, 0)])


def s03(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMCML"),
            [("tabelieve", .05, 0), ("taparade", w(1) - .15, 0), ("tacrank", w(2) - .15, 0), ("tawash", w(3) - .15, 0), ("tapainter", w(4) - .15, 0),
             ("tatank", w(5) - .15, 0), ("taunzip", w(6) - .15, 0), ("tatesters", w(7) - .15, 0), ("taknock", w(8) - .15, 0), ("sting", w(8, -1), -10)])


def s04(T):
    w, e, g = _g(T)
    return (moves(T, "LMLMCLMLC"),
            [("taenter", .05, 0), ("tatap", w(1) - .15, 0), ("tadrum", w(2) - .15, 0), ("tabend", w(3) - .15, 0), ("tatickle", w(4) - .15, 0),
             ("tapoints", w(5) - .15, 0), ("taplug", w(6) - .15, 0), ("tascale", w(7) - .15, 0), ("tahatoff", w(8) - .15, 0)])


def s05(T):
    w, e, g = _g(T)
    return (moves(T, "CCCCCCCCC"),
            [("tadive", .05, 0), ("tashut", w(1) - .15, 0), ("tadoors", w(2) - .15, 0), ("tastones", w(3) - .15, 0), ("tasparks", w(4) - .15, 0),
             ("taradio", w(5) - .15, 0), ("tasweep", w(6) - .15, 0), ("tasocks", w(7) - .15, 0), ("tafound", w(8) - .15, 0)])


def s06(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMLMCLM"),
            [("taboat", .05, 0), ("tabags", w(1) - .15, 0), ("tadenture", w(2) - .15, 0), ("tapick", w(3) - .15, 0), ("tamenu", w(4) - .15, 0),
             ("tamill", w(5) - .15, 0), ("talift", w(6) - .15, 0), ("taslide", w(7) - .15, 0), ("taparts", w(8) - .15, 0)])


def s07(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCLMLML"),
            [("tagnaw", .05, 0), ("tamister", w(1) - .15, 0), ("taslate", w(2) - .15, 0), ("tacarpet", w(3) - .15, 0), ("talarder", w(4) - .15, 0),
             ("taicebox", w(5) - .15, 0), ("tarudder", w(6) - .15, 0), ("tasorry", w(7) - .15, 0), ("taneigh", w(8) - .15, 0)])


def s08(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCML"),
            [("tafitting", .05, 0), ("taforest", w(1) - .15, 0), ("talayers", w(2) - .15, 0), ("taice", w(3) - .15, 0), ("tatwins", w(4) - .15, 0),
             ("goldswell", w(4, -1), -10), ("talamp", w(5) - .15, 0), ("taglow", w(6) - .15, 0), ("taturn", w(7) - .15, 0), ("tawish", w(8) - .15, 0)])


def s09(T):
    w, e, g = _g(T)
    return (moves(T, "MLMCMCLCM"),
            [("tastop", .05, 0), ("tacompare", w(1) - .15, 0), ("taswell", w(2) - .15, 0), ("taweeper", w(3) - .15, 0), ("talawyer", w(4) - .15, 0),
             ("tashoes", w(5) - .15, 0), ("taspurs", w(6) - .15, 0), ("tatarget", w(7) - .15, 0), ("taduel", w(8) - .15, 0)])


def s10(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMCCL"),
            [("tachair", .05, 0), ("tagrape", w(1) - .15, 0), ("taladder", w(2) - .15, 0), ("tabook", w(3) - .15, 0), ("taclaim", w(4) - .15, 0),
             ("tashells", w(5) - .15, 0), ("tasocks2", w(6) - .15, 0), ("taburrow", w(7) - .15, 0), ("tanap", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


def s11(T):
    w, e, g = _g(T)
    return (moves(T, "MCMLMLMCL"),
            [("tabean", .05, 0), ("tabottles", w(1) - .15, 0), ("tasun", w(2) - .15, 0), ("taoil", w(3) - .15, 0), ("tadew", w(4) - .15, 0),
             ("tacow", w(5) - .15, 0), ("tareferee", w(6) - .15, 0), ("sting", w(6, -1), -10), ("taschool", w(7) - .15, 0), ("tacake", w(8) - .15, 0)])


def s12(T):
    w, e, g = _g(T)
    return (moves(T, "LMCLMLCML"),
            [("tapanel", .05, 0), ("tayears", w(1) - .15, 0), ("tadust", w(2) - .15, 0), ("taseesaw", w(3) - .15, 0), ("taphone", w(4) - .15, 0),
             ("taears", w(5) - .15, 0), ("talibrary", w(6) - .15, 0), ("taboat2", w(7) - .15, 0), ("tasampler", w(8) - .15, 0)])


def s13(T):
    w, e, g = _g(T)
    return (moves(T, "MLCMCLMCL"),
            [("talantern", .05, 0), ("tapatterns", w(1) - .15, 0), ("tatwo", w(2) - .15, 0), ("taeasy", w(3) - .15, 0), ("taten", w(4) - .15, 0),
             ("tatent", w(5) - .15, 0), ("tamatch", w(6) - .15, 0), ("tabird", w(7) - .15, 0), ("taunroll", w(8) - .15, 0)])


def s14(T):
    w, e, g = _g(T)
    return (moves(T, "MLLCMLCML"),
            [("talineup", .05, 0), ("talabels", w(1) - .15, 0), ("tareturn", w(2) - .15, 0), ("sting", w(2, -1), -10), ("tafork", w(3) - .15, 0),
             ("tafeet", w(4) - .15, 0), ("takept", w(5) - .15, 0), ("taoriginal", w(6) - .15, 0), ("tafive", w(7) - .15, 0), ("tasorry2", w(8) - .15, 0)])


def s15(T):
    w, e, g = _g(T)
    return (moves(T, "LMCMLMLCL"),
            [("tasew", .05, 0), ("tahat", w(1) - .15, 0), ("tachoose", w(2) - .15, 0), ("tafridge", w(3) - .15, 0), ("tafollow", w(4) - .15, 0),
             ("taseller", w(5) - .15, 0), ("tapill", w(6) - .15, 0), ("tastar", w(7) - .15, 0), ("tashutall", w(8) - .15, 0), ("goldswell", w(8, -1), -10)])


SCENES = {f"4{i:02d}": globals()[f"s{i:02d}"] for i in range(1, 16)}
