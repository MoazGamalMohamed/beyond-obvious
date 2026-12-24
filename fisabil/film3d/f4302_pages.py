"""FILM 43, scene 2: a book of rock.

Lines: 0 Z this is the book! a wall that stands... more than a kilometre high! | 1 B and where are the letters? I see rock on top of rock! | 2 Z every layer is a page! and in this one is a sea! | 3 B a sea in the desert?! and on my head a fish! | 4 Z and under it a whole desert! and on its sand there are footprints! | 5 B and where is their owner? has he jumped to another page?! | 6 Z and with every page down... we go back millions of years! | 7 B I go back and I shrink! soon I shall be a nail! | 8 Z stop here, Burghi! and put your hand on this line!"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import bronze as Z
    import cola as CO
    import frost
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import marac as L
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import strata as S0
    from strata import ROCK, SCHIST, Bill, Book, Cliff, Eyes, Heat, Ice, Paper, River, crumbs, dirham, hb, keylight, strata
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(0, 0, "Earth.com"), (2, 2, "National Park Service"), (4, 4, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_glide)), dict(t0=w(1) - .3, f=live(s_letters)), dict(t0=w(2) - .3, f=live(s_seapage)), dict(t0=w(3) - .3, f=live(s_fishhat)),
            dict(t0=w(4) - .3, f=live(s_dunes)), dict(t0=w(5) - .3, f=live(s_leap)), dict(t0=w(6) - .3, f=live(s_down)), dict(t0=w(7) - .3, f=live(s_nail)),
            dict(t0=w(8) - .3, f=live(s_line))]


def _canyon(k=1., y0=-8, w=7., h=15., seed=3, river=True, look="day43"):
    """A deep canyon that runs away from us, walls of bands on both sides."""
    P.air(look, k)
    r = np.random.default_rng(seed)
    for q in (-1, 1):
        path = [(q * (w + 1.2 * math.sin(.35 * y + q) + .8 * r.uniform(-1, 1)), y) for y in range(int(y0), 64, 4)]
        strata(path, -9, h - 9, 26, seed + q, .45, 3.4, rough=.8, step=.8, side=-q)
    strata([(-30, 60), (-12, 66), (0, 70), (14, 66), (32, 60)], -9, h - 7, 20, seed + 9, .5, 3., rough=.8, step=1.)
    if river:
        a, c = np.meshgrid(np.linspace(-1, 1, 16), np.linspace(-8, 66, 160))
        K.mesh("rvr", np.stack([1.8 * a + 1.4 * np.sin(.25 * c), c, -8.75 + .03 * np.sin(5 * a + 3 * c)], -1).reshape(-1, 3), OK.grid(16, 160), K.pbr("s_wtr", (.030, .16, .19), .05, coat=1., bump=.30, bscale=6, col2=(.09, .30, .27), cscale=2.), None)
        hb(ROCK(3), None, (0, 28, -9.3), (9, 40, .4), bevel=0)


def s_glide(S, T):
    """Over the edge! Mr. Paper sails into the canyon with wings as wide as a house; on his back, deep in the feathers, sit Ziad with one arm out and Burghi with both arms round the condor's neck."""
    _canyon(1.1)
    p = Paper(3.4)
    z, b = S0.ziad(), S0.burghi()
    keylight(2.0, (0, 3.0, 1.1))

    def anim(t, lt, u):
        y = lerp(7.5, 3.6, ease(u))
        bz = .10 * math.sin(1.6 * t)
        dr = lerp(1.4, 0, ease(seg(u, 0, .6)))
        p.put(t, (0, y + .9, -3.05 + bz + dr), 0, look=(.1, -.2), wide=.4, blink=lt - 1.8, brow=-.6, wing=1.05, lift=.18 + .10 * math.sin(1.6 * t), lean=.42, nod=-.25, head=(0, -.05, .0), tilt=.05 * math.sin(t))
        z.location = (-.62, y + 1.25, -.10 + bz + dr)
        zi(T, t, z, (.50, -.30, 1.30, .5, .1), (-.72, -.26, 1.62, -.4, .5), 1, yaw=.10, pitch=.10, lean=-.05, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, .62, y + 1.05, -.10, z=.18 + bz + dr, look=(-.2, -.6), wide=1.35, brow=1.2, tilt=.10 * math.sin(3 * t), arms=(1.9, 2.4), blink=lt - 1.)
        dolly(u, (-3.4, -3.4, 2.3), (1.6, -3.0, .9), (0, 5.5, .55), (0, 4.2, .55), 22, (.16, -.10))
        return {}
    return anim


def s_letters(S, T):
    """Hovering at the wall: his lamp makes a round spot on the rock, Burghi reads with his nose on the stone, left to right, line by line, and turns with a very stern face."""
    P.air("day43", 1.)
    mv = K.empty("mvw", (0, 0, 0))
    strata([(-9, 5.3), (-3, 4.1), (0, 3.9), (3, 4.1), (9, 5.3)], -4, 7, 40, 12, .10, .5, par=mv, rough=.12)
    p = Paper(3.4)
    z, b = S0.ziad(), S0.burghi()
    L_ = K.light("SPOT", (.5, 2.2, 1.2), 170, (1, .75, .40), .05, (.5, 4, 1.2), angle=34, blend=.3)
    L_.visible_glossy = False
    keylight(1.3, (0, 3.0, 1.1))

    def anim(t, lt, u):
        mv.location.z = .55 * lt * .5
        bz = .07 * math.sin(1.8 * t)
        rd = seg(u, 0, .55)
        x = .10 + .75 * (((rd * 3) % 1) if rd < 1 else .5)
        p.put(t, (0, 2.6, -3.15 + bz), PI, wing=1.0, lift=.10 + .22 * math.sin(3.4 * t), lean=.40)
        z.location = (-.72, 2.0, -.22 + bz)
        zi(T, t, z, (.30, -.36, 1.10, .3, .3), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.75, brows=.3, blink=lt - .8)
        tr = ease(seg(u, .55, .68))
        L_.location.x, L_.location.z = x - .1, 1.25 + bz - .10 * int(rd * 3)
        L_.data.energy = 170 * (1 - .8 * tr)
        bu(T, t, lt, b, x, lerp(3.02, 2.55, tr), lerp(PI - .75, .05, tr), z=.10 + bz, look=(.6 * math.sin(5 * t) * (1 - tr), .05), wide=lerp(.6, 1., tr), brow=lerp(.1, -.9, tr), tilt=.05, arms=(1.6, 1.6 + .3 * tr), blink=lt - 1.)
        dolly(u, (-1.75, .10, 1.75), (.30, -.55, 1.35), (.35, 3.6, 1.2), (.15, 3.2, 1.05), 24, (-.05, .05))
        return {}
    return anim


def _page(par, w=2.6, h=1.5, n=3):
    """A layer of the wall as a page that opens like a door: hinge at x = 0. Returns the empty."""
    E = K.empty("pgd", (0, 0, 0), par)
    r = random.Random(n)
    z = 0
    while z < h - .02:
        q = min(h - z, r.uniform(.12, .28))
        hb(ROCK(r.randrange(8)), E, (w / 2, -.02 * r.random(), z + q / 2), (w / 2, .11, q / 2 - .004), bevel=.014)
        z += q
    return E


def s_seapage(S, T):
    """One band of the wall opens like a page, and behind it stands a green sea, upright, with sun in it, coral, a shoal; the light of the water runs over Ziad's face."""
    P.air("day43", .95)
    strata([(-9, 4.6), (-3, 4.0), (0, 4.0), (3, 4.0), (9, 4.6)], -3, .32, 13, 14, .08, .3, rough=.05)
    strata([(-9, 4.6), (-3, 4.0), (0, 4.0), (3, 4.0), (9, 4.6)], 2.36, 6, 14, 15, .08, .3, rough=.05)
    strata([(-9, 4.6), (-3, 4.02), (-1.70, 4.0)], .32, 2.36, 8, 16, .06, 0, rough=.04)
    strata([(1.70, 4.0), (3, 4.02), (9, 4.6)], .32, 2.36, 8, 17, .06, 0, rough=.04)
    hb(K.pbr("s_sea", (.006, .085, .060), .9, emit=(.012, .20, .12), es=.30, col2=(.012, .13, .085), cscale=.8), None, (0, 7.2, 1.4), (3.4, .02, 1.9), bevel=0)
    a, c = np.meshgrid(np.linspace(-3.2, 3.2, 40), np.linspace(3.9, 7.2, 26))
    K.mesh("sfl", np.stack([a, c, .42 + .06 * np.sin(2 * a + c)], -1).reshape(-1, 3), OK.grid(40, 26), mat("s_sfl", (.50, .42, .22), .9, bump=.5), None)
    for i, (x, y, k, co) in enumerate(((-1.2, 5.2, "branch", (.75, .20, .05)), (1.15, 5.4, "fan", (.80, .46, .08)), (-.3, 6.2, "branch", (.70, .32, .06)), (.7, 6.0, "tubes", (.55, .12, .05)))):
        AQ.coral(k, (x, y - .3, .42), .85, co, i)
    FI = [(AQ.fish(None, *((((.85, .36, .05), (.10, .22, .12)), ((.62, .55, .20), (.30, .10, .04)))[i % 2]), s=1.25 + .35 * (i % 3), seed=i), i) for i in range(9)]
    PG_ = K.empty("hng", (-1.70, 3.92, .33))
    _page(PG_, 3.38, 2.02)
    GL = hb(K.pbr("s_gls", (.55, .80, .62), .02, coat=1., alpha=.10), None, (0, 4.02, 1.35), (1.7, .01, 1.02), bevel=0)
    del GL
    L_ = K.light("AREA", (.3, 4.6, 1.5), 0, (.55, 1, .66), 1.6, (0, 1.5, 1.2))
    L_.visible_glossy = False
    p, z, b = Paper(3.4), S0.ziad(), S0.burghi()
    keylight(1.1, (0, 3.0, 1.1))

    def anim(t, lt, u):
        op = ease(seg(u, .08, .42))
        PG_.rotation_euler.z = -1.95 * op
        L_.data.energy = 120 * op * (1 + .15 * math.sin(5 * t))
        for f, i in FI:
            fo = f[0]
            f[1](t)
            q = (i / 9 + .06 * t * (1 + .3 * (i % 3))) % 1
            fo.location = (2.9 - 5.8 * q, 4.5 + .26 * (i % 5), .85 + .16 * i + .06 * math.sin(3 * t + i))
            fo.rotation_euler = (0, 0, .1 * math.sin(4 * t + i))
        bz = .06 * math.sin(1.8 * t)
        p.put(t, (.1, 2.2, -3.25 + bz), PI, wing=1.0, lift=.10 + .2 * math.sin(3.4 * t), lean=.40)
        z.location = (1.02, 2.25, -.25 + bz)
        zi(T, t, z, (.24, -.26, 1.0, .1, .1), (-.52, -.36, 1.36, -.4, .5), 1, yaw=-.45, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, .28, 2.05, PI + .35, z=.02 + bz, look=(0, .1), wide=1.1, brow=.9, tilt=.05 * math.sin(3 * t), arms=(1.2, 1.2), blink=lt - 1.)
        dolly(u, (-1.3, -1.15, 1.75), (.35, -.85, 1.45), (.1, 3.6, 1.30), (.05, 4.2, 1.35), 23, (.05, -.05))
        return {}
    return anim


def s_fishhat(S, T):
    """A wave leans out of the page and falls back; Burghi stands dripping; on his head, in his lamp band, a fish claps its tail and looks at us with the same surprised eyes."""
    P.air("day43", 1.)
    strata([(-9, 5.6), (-3, 5.0), (0, 5.0), (3, 5.0), (9, 5.6)], -3, 7, 30, 18, .09, .3, rough=.06)
    b = S0.burghi()
    H_ = bpy.data.objects["b_head"]
    F_ = K.empty("fht", (.02, .02, .40), H_)
    m, m2 = K.pbr("s_fi1", (.62, .20, .030), .35, coat=.7, bump=.4, bscale=26), K.pbr("s_fi2", (.74, .48, .10), .4, coat=.5)
    ball(m, F_, (0, 0, .09), (.23, .085, .125))
    ball(m2, F_, (-.02, -.045, .055), (.18, .055, .070))
    TL = K.empty("ftl", (.21, 0, .10), F_)
    for q in (-1, 1):
        ball(m2, TL, (.09, 0, q * .060), (.10, .012, .042), (0, -q * .60, 0))
    ball(m2, F_, (0, 0, .215), (.11, .010, .050), (0, .12, 0))
    ey = S0.Eyes(F_, (-.135, -.078, .115), .42, gap=.095, brow=S0.INK())
    WV = K.mesh("wav", np.zeros((60 * 24, 3)), OK.grid(60, 24), K.pbr("s_wvv", (.045, .24, .155), .05, coat=1., bump=.2, col2=(.10, .32, .20)), None)
    SP = [(ball(K.pbr("s_drp", (.55, .75, .60), .05, coat=1.), None, (0, 0, -9), .02), random.Random(i).random(), random.Random(i + 50).uniform(-1, 1), random.Random(i + 90).uniform(.5, 1.)) for i in range(44)]
    p = Paper(3.4)
    keylight(1.35, (0, 3.0, 1.2))
    a, c = np.meshgrid(np.linspace(-3.4, 3.4, 60), np.linspace(0, 1, 24))

    def anim(t, lt, u):
        k = seg(u, 0, .30)
        h = 2.9 * math.sin(PI * min(1, .30 + .75 * k)) * (1 - seg(k, .75, 1)) + .001
        y = 4.75 - 1.6 * np.sin(PI * .60 * c) * min(1, .5 + k)
        A.put(WV, np.stack([a, y + .10 * np.sin(3 * a + 6 * t), -.35 + h * c ** .8 * (1 + .10 * np.sin(2 * a + 5 * t))], -1).reshape(-1, 3) if k < 1 else np.full((60 * 24, 3), -9.))
        for o, f, x, v in SP:
            g = (f + 1.1 * v * lt) % 1
            o.location = (x * (1.5 - .9 * seg(u, .3, .5)), 2.6 + .4 * f, 2.3 - 2.3 * g * g + .4 * g) if u > .14 else (0, 0, -9)
            o.scale = (.018 * (1 - .5 * seg(u, .4, 1)),) * 3
        on = u > .22
        F_.scale = ((1.0 if on else .0001),) * 3
        TL.rotation_euler.z = .7 * math.sin(13 * t)
        F_.rotation_euler = (0, .10 * math.sin(6.5 * t), .3 * math.sin(3 * t))
        F_.location.z = .47 + .07 * abs(math.sin(6.5 * t)) * on
        ey.put((.2 * math.sin(2 * t), 0), 1.2, lt - 1.3, 1.)
        bz = .06 * math.sin(1.8 * t)
        p.put(t, (0, 2.6, -3.25 + bz), 0, wing=1.0, lift=.10 + .2 * math.sin(3.4 * t), lean=.40, look=(0, .9), wide=.7, brow=.5, nod=-.3, head=(0, 0, -.30))
        bu(T, t, lt, b, 0, 2.55, .06 * math.sin(2 * t), z=.02 + bz, look=(.05, .85 if .35 < u < .8 else .0), wide=1.15, brow=1.1, tilt=.07 * math.sin(3 * t), arms=(1.0, 1.0), blink=lt - 1.)
        dolly(u, (1.2, -1.2, 1.45), (-.25, -.10, 1.25), (0, 3., 1.25), (0, 3., 1.22), 25, (.06, -.04))
        return {}
    return anim


def _step(par, x, y, r=0., s=1.):
    """A small footprint: a pad and four toes, pressed into the sand."""
    m = mat("s_ftp", (.27, .125, .045), .95)
    E = K.empty("ftp", (x, y, 0), par)
    E.rotation_euler, E.scale = (0, 0, r), (s,) * 3
    ball(m, E, (0, 0, .004), (.075, .065, .012))
    for i in range(4):
        an = (i - 1.5) * .38
        ball(m, E, (.115 * math.sin(an), .110 * math.cos(an), .004), (.022, .030, .010), (0, 0, -an))
    return E


def _dunes(k=1., look="riv43", clear=5.):
    P.air(look, k)
    a, c = np.meshgrid(np.linspace(-26, 26, 200), np.linspace(-4, 44, 200))
    z = _dz(a, c)
    K.mesh("dun", np.stack([a, c, z], -1).reshape(-1, 3), OK.grid(200, 200), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)


def _dz(a, c):
    d = np.clip((c - 5) / 7, 0, 1)
    s = (.28 * a + .22 * c + .5 * np.sin(.2 * a)) % 2 / 2
    return d * 2.6 * np.where(s < .72, (s / .72) ** 1.5, ((1 - s) / .28).clip(0, 1) ** .8) * (1 + .06 * c * d) + .014 * np.sin(9 * c + 2 * np.sin(1.1 * a)) * np.clip((13 - c) / 6, 0, 1)


def s_dunes(S, T):
    """The next page down is a yellow desert: dunes like frozen waves, no water anywhere; over the ripples goes a line of small footprints, up and away; Ziad kneels at the first one."""
    _dunes(1.05)
    ST = []
    for i in range(24):
        f = i / 23
        x, y = -.35 + 1.6 * f + .5 * math.sin(4 * f), 2.4 + 6.2 * f
        o = _step(None, x + .11 * (1 if i % 2 else -1), y, -.35, 1.15)
        o.location.z = float(_dz(np.array(x), np.array(y))) + .004
        ST.append(o)
    for q in (-1, 1):                                                                     # we look out of the open page
        strata([(q * 2.3, -.2), (q * 2.5, 1.2), (q * 6, 1.8)], -1, 5, 20, 21 + q, .08, 0, side=q, rough=.05)
    strata([(-6, 1.2), (0, 1.1), (6, 1.2)], 2.75, 4.5, 7, 25, .06, 0, rough=.05)
    z, b = S0.ziad(), S0.burghi()
    keylight(1.6, (0, 3.0, 1.1))
    K.light("AREA", (0, -2.6, 2.6), 90, (1, .84, .60), 2., (0, 1., 1.6)).visible_glossy = False
    ds = crumbs(80, 6, ((-4, 4), (1.5, 8), (0, 1.2)), (.004, .010))

    def anim(t, lt, u):
        ds(t, (.7, 0, .03))
        for i, o in enumerate(ST):
            o.scale = ((1.15 if u > .30 + .022 * i else .0001),) * 3
        z.location = (-1.05, 2.75, 0)
        k = ease(seg(u, .25, .45))
        zi(T, t, z, l3((.30, -.36, 1.1), (.52, -.44, .98), k) + (.4, .4), (-.24, -.26, 1.0, -.1, .1), 1, yaw=lerp(.05, .55, k), pitch=.20 * k, lean=.10 * k, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, 1.12, 2.75, -.55, look=(-.5, lerp(.2, -.8, k)), wide=lerp(.7, 1.2, k), brow=.8, tilt=.05, arms=(1., 1.), blink=lt - 1.)
        dolly(u, (.1, -2.3, 1.55), (.25, -.75, 1.75), (0, 3.6, .95), (.1, 3.9, .75), 24, (-.04, .04))
        return {}
    return anim


def s_leap(S, T):
    """Burghi rolls along the footprints with his lamp to the end of the page: there the sand stops like a table edge; and the footprints go on, up the wall, over the next pages, out of the picture."""
    P.air("riv43", 1.)
    a, c = np.meshgrid(np.linspace(-9, 9, 120), np.linspace(-3, 4.0, 60))
    K.mesh("edg", np.stack([a, c, .014 * np.sin(9 * c + 2 * np.sin(1.1 * a))], -1).reshape(-1, 3), OK.grid(120, 60), K.pbr("s_dun", (.62, .39, .145), .95, bump=.5, bscale=20, col2=(.72, .50, .21), cscale=.7), None)
    strata([(-10, 5.2), (-3, 4.2), (0, 4.1), (3, 4.2), (10, 5.2)], -1, 9, 34, 31, .07, .3, rough=.05)
    ST = []
    for i in range(22):
        if i < 9:
            o = _step(None, -1.7 + .30 * i + 0, 1.75 + .25 * i + .11 * (1 if i % 2 else -1), -.85, 1.1)
        else:
            o = _step(None, 1.0 + .10 * (i - 9) + .12 * (1 if i % 2 else -1), 3.62, 0, 1.2)
            o.location = (1.0 + .10 * (i - 9) + .13 * (1 if i % 2 else -1), 3.90 - .02 * (i - 9) * 0, .25 + .24 * (i - 9))
            o.rotation_euler = (PI / 2, 0, 0)
        ST.append(o)
    b, z = S0.burghi(), S0.ziad()
    keylight(1.45, (0, 3.0, 1.1))

    def anim(t, lt, u):
        for i, o in enumerate(ST):
            o.scale = (((1.15 if i < 9 else 1.7) if i < 9 or u > .42 + .034 * (i - 9) else .0001),) * 3
        k = ease(seg(u, 0, .40))
        x, y = lerp(-1.6, .05, k), lerp(1.45, 2.85, k)
        up = ease(seg(u, .46, .75))
        z.location = (-1.75, 3.1, 0)
        zi(T, t, z, (.24, -.30, 1.05, .1, .1), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.55, pitch=-.12 * up, brows=.7, blink=lt - .8)
        bu(T, t, lt, b, x, y, lerp(.75, .30, k), look=(.5, lerp(-.8, .95, up)), wide=lerp(.8, 1.3, up), brow=lerp(.2, 1.1, up), tilt=.12 * up, arms=(1.1, 1.1 + 1.5 * up), blink=lt - 1.)
        dolly(u, (-.9, -1.25, 1.25), (-.15, -1.75, 1.45), (-.4, 3., .75), (.35, 3.6, 1.45), 23, (.05, -.04))
        return {}
    return anim


def s_down(S, T):
    """Down the shaft of time: page after page flies up past them, bands of every colour with one thing in each: a shell, a fern, a tooth, a fish; the condor turns in a spiral with folded wings."""
    P.air("day43", .8)
    m_ = K.empty("shf", (0, 3.4, 0))
    R_ = 3.3
    path = [(R_ * math.cos(a), R_ * math.sin(a)) for a in np.linspace(-.10 * PI, 1.10 * PI, 40)]
    strata(path, -34, 6, 120, 33, .16, 0, par=m_, rough=.10, side=-1, step=.3)
    r = random.Random(12)
    for i in range(30):
        a, zz = r.uniform(.05, .95) * PI, -33 + 1.2 * i
        E = K.empty("fos", (2.98 * math.cos(a), 2.98 * math.sin(a), zz), m_)
        E.rotation_euler = (0, 0, a + PI / 2 + PI)
        k = i % 4
        m = mat("s_fsl", (.70, .60, .38), .7, bump=.6)
        if k == 0:                                                                          # a snail of stone
            pts = [(.035 * q ** .9 * math.cos(.62 * q), 0, .035 * q ** .9 * math.sin(.62 * q)) for q in range(1, 26)]
            K.tube("fos", pts, .07, m, E, [.25 + .9 * q / 25 for q in range(25)])
        elif k == 1:                                                                        # a fern
            K.tube("fos", [(0, 0, -.5), (.05, 0, 0), (.0, 0, .5)], .02, m, E)
            for j in range(9):
                for q in (-1, 1):
                    ball(m, E, (q * .13, 0, -.4 + .1 * j), (.13 - .008 * j, .02, .028), (0, -q * .5, 0))
        elif k == 2:                                                                        # a tooth
            K.prim("cone", "fos", m, E, loc=(0, 0, 0), rot=(PI, 0, 0), radius1=.20, radius2=.01, depth=.6, vertices=24)
        else:                                                                               # a fish
            ball(m, E, (0, 0, 0), (.38, .04, .15))
            ball(m, E, (.40, 0, .09), (.15, .03, .06), (0, -.7, 0))
            ball(m, E, (.40, 0, -.09), (.15, .03, .06), (0, .7, 0))
    p, z, b = Paper(2.6), S0.ziad(), S0.burghi()
    keylight(1.7, (0, 3.0, 1.1))

    def anim(t, lt, u):
        v = 1.9 * lt + .55 * lt * lt
        m_.location.z = min(27, v)
        m_.rotation_euler.z = -.16 * math.sin(1.1 * lt)
        bz = .06 * math.sin(2.8 * t)
        p.put(t, (0, 3.6, -2.35 + bz), .25 * math.sin(.9 * t), look=(0, -.9), wide=.6, blink=lt - 1.8, brow=-.5, wing=.62, lift=.55 + .1 * math.sin(6 * t), lean=.42, nod=.1, head=(0, 0, -.12))
        z.location = (-.50, 3.75, -.20 + bz)
        zi(T, t, z, (.42, -.34, 1.25, .4, .2), (-.52, -.34, 1.35, -.4, .3), 1, yaw=.10, pitch=.10, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, .55, 3.55, -.10, z=.05 + bz, look=(.4 * math.sin(4 * t), .3 * math.cos(4 * t)), wide=1.3, brow=1.1, tilt=.12 * math.sin(3 * t), arms=(2.6, 2.6), blink=lt - 1.)
        dolly(u, (-.6, -1.35, 2.35), (.6, -1.15, 1.20), (0, 3.6, .85), (0, 3.6, .95), 22, (.14, -.14))
        return {}
    return anim


def s_nail(S, T):
    """Ziad's face, as big as a cliff, bends over his open hand; in it stands Burghi, no longer than a nail, with a nail's flat head for a hat, and shakes both fists."""
    P.air("day43", .95)
    strata([(-9, 6.6), (-3, 6.0), (0, 6.0), (3, 6.0), (9, 6.6)], -3, 8, 30, 41, .10, .3, rough=.08)
    z = S0.ziad((0, 3.0, 0))
    b = S0.burghi()
    H_ = bpy.data.objects["b_head"]
    N_ = K.empty("nal", (0, .02, .40), H_)
    cyl(IRON(), N_, (0, 0, 0), .24, .055)
    cyl(IRON(), N_, (0, 0, -.06), .075, .10)
    keylight(1.5, (0, 2.8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .45))
        s = lerp(.55, .155, k)
        N_.scale = (max(.0001, seg(u, .60, .68)),) * 3
        z.location = (0, 3.0, 0)
        zi(T, t, z, (.13, -.50, 1.30, .1, .55), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.05, pitch=.34, lean=.05, brows=lerp(.2, 1., k), blink=lt - .8)
        b.scale = (s,) * 3
        bu(T, t, lt, b, .17, 2.40, -.15, z=lerp(1.0, 1.15, k), look=(-.1, .5 if .45 < u < .62 else 0), wide=1.3, brow=1.1 if u < .7 else -1., tilt=.08 * math.sin(4 * t), arms=(2.0 + .4 * math.sin(11 * t), 2.0 - .4 * math.sin(11 * t)), blink=lt - 1.)
        dolly(u, (.75, .55, 1.62), (.22, 1.36, 1.50), (.06, 3., 1.48), (.10, 2.8, 1.52), 28, (.05, -.05))
        return {}
    return anim


def s_line(S, T):
    """The last page: over their heads bright sandstone, under their feet rock that is almost black, with glitter in it; between the two runs one thin line, and it glows like the crack under a door."""
    P.air("lib43", 1.2)
    S0.flags((16, 9), 1.5, col=((.075, .060, .048), (.11, .085, .055)))
    n, k = 110, 40
    a, c = np.meshgrid(np.linspace(-9, 9, n), np.linspace(0, 1, k))
    ln = lambda x: 1.22 + .05 * np.sin(1.1 * x) + .03 * np.sin(3.1 * x + 1)                     # noqa: E731
    y = 4.2 + .016 * a ** 2 - .16 * (1 - c) + .14 * np.sin(1.7 * a + 6 * c) * np.sin(5 * c + a) + .05 * np.sin(6 * a + 9 * c)
    K.mesh("blk", np.stack([a, y, ln(a) * c - .02], -1).reshape(-1, 3), OK.grid(n, k), SCHIST(0), None)
    for i in range(9):                                                                    # veins of light granite
        x = -6 + 1.5 * i
        K.tube("vei", [(x + .35 * j + .1 * math.sin(j * i), 4.02 + .016 * x * x, .05 + .22 * j) for j in range(5)], .035, K.pbr("s_grn", (.44, .20, .095), .6, bump=.6), None, [1, .7, 1.1, .6, .8])
    for i in range(14):
        z0 = .30 * i
        v = [np.stack([a[0], 4.02 + .016 * a[0] ** 2 + q + .03 * np.sin(3 * a[0] + i), ln(a[0]) * (1 if i < 3 else 1) + z0 + h], -1) for q, h in ((.7, .015), (.03, .015), (0, .04), (0, .27), (.03, .295), (.7, .295))]
        K.mesh("tap", np.concatenate(v), OK.grid(n, 6), ROCK((1, 2, 5, 1, 7, 2)[i % 6]), None)
    LN = K.tube("lin", [(x, 4.0 + .016 * x * x, float(ln(x)) + .004) for x in np.linspace(-9, 9, 80)], .020, glow("s_lin", (1, .50, .11), 3.4), None)
    L_ = K.light("AREA", (0, 3.75, 1.24), 0, (1, .62, .24), 1.2, (0, 2, 1.2))
    L_.data.shape = "RECTANGLE"
    L_.data.size, L_.data.size_y = 4., .05
    L_.visible_glossy = False
    z, b = S0.ziad(), S0.burghi()
    p = Paper()
    keylight(1.15, (0, 3.0, 1.1))
    cr = crumbs(60, 9, ((-3, 3), (1.5, 4), (0, 2.6)), (.004, .009))

    def anim(t, lt, u):
        cr(t, (.03, 0, -.05))
        g = seg(u, .10, .5)
        LN.data.bevel_factor_start, LN.data.bevel_factor_end = .5 - .5 * g, .5 + .5 * g
        L_.data.energy = 60 * g * (1 + .10 * math.sin(4 * t))
        z.location = (-.95, 3.15, 0)
        zi(T, t, z, (.52, -.30, 1.24, .5, .4), (-.24, -.26, 1.0, -.1, .1), 1, yaw=.50, brows=.6, blink=lt - .8)
        p.put(t, (1.95, 3.2, 0), -.75, look=(-.8, .1), wide=.4, blink=lt - 1.5, brow=-.4, step=None)
        k = ease(seg(u, .5, .9))
        bu(T, t, lt, b, .62, 3.05, lerp(-.25, 2.35, seg(u, .30, .52)), look=(-.6, .1), wide=1., brow=.5, tilt=.05, arms=(1.0 + .7 * k, 1.0 + .3 * k), blink=lt - 1.)
        dolly(u, (-.35, -1.5, 1.55), (.15, -.55, 1.30), (0, 3.6, 1.2), (.1, 3.8, 1.22), 24, (-.03, .04))
        return {}
    return anim
