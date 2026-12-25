"""FILM 53, scene 10: the old farmer

Lines: 0 B nobody knows! neither the scholars nor the papers! | 1 Z one man knows... an old farmer! | 2 B a farmer? and what did he tell them? | 3 Z he said: look up! this is the vultures' dinner! | 4 B and why do the vultures throw away their dinner? | 5 Z a clever doctor heard him... and he burned a piece and smelled it! | 6 B burned it and smelled it? and what did he find? | 7 Z he found the smell of a sheep... a very old one! | 8 B very old?! this kitchen is not clean!"""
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
    from lake import rowboat
    from milpa import glow
    from post import CREAM, INK, LEATHER
    import strata as S0
    import taxi as T0
    import iceship as D0
    import circus as C0
    from strata import Eyes, hb, keylight
    from taxi import MUST, CANV, PETR, SEA44, LAVA, Boom, Dusty, Earth, Isle, Needle, Puffs, Taxi, Trip, clouds, cobbles, house, stars, street
    from iceship import BRICK, ICE, PYK, STONE, TOBA, WICE, Shards, Ship, Tash, agent, alps, block, cellar, door, fir, ham, hat, lolly, parcel, plane, sci, shiver
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import Blaze, Camel, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, phone, rig, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
    import skymeat as M3
    from skymeat import BONEW, FAT, bear, bear_arms, deer, frog, sheep, Puff, cloud, plate, rtable, yard, FEA, GRASS, MEAT, VANY, Cat, Flyer, Jelly, Kettle, Scope, Shower, Star, Van, Waiter, burghi, cap, crouch, doctor, farmer, farmhouse, fence, fork, glass, grandson, joker, ladle, meadow, mjar, postman, prof, steak, taster, toque, trapper, tree, ziad
    import milky as Y0
    import roost as N0
    from atlas import Chart, Crab, Sea, coast, palm, swell, town
    from lostprop import BELL, BONE, DUNE, PAPR, PURP, SAIL, SKIN, Bones, Report, Sawfish, Spino, carton, counter, dbell, crate, dunes, guide, hammer, nizar, person, purple, rain, shelves, slab, spine, stamp, straw, stromer, table, tashman
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from roost import COPP, BARK, STONE9
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "Scientific American"), (3, 3, "Scientific American"), (5, 5, "Scientific American"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_heap)), dict(t0=w(1) - .3, f=live(s_rock)), dict(t0=w(2) - .3, f=live(s_horn)), dict(t0=w(3) - .3, f=live(s_above)),
            dict(t0=w(4) - .3, f=live(s_drop2)), dict(t0=w(5) - .3, f=live(s_candle)), dict(t0=w(6) - .3, f=live(s_smoke)), dict(t0=w(7) - .3, f=live(s_oldone)),
            dict(t0=w(8) - .3, f=live(s_glove))]


def s_heap(S, T):
    """A mountain of newspapers and books in the evening yard; it stirs; Burghi's hat, eyes, both arms come out of the top; he throws the papers up in armfuls; the postman comes and empties one more sack over him."""
    P.air("porc53", 1.7)
    yard(101, (4.6, 13.5), -.3, ((-5.4, 13.0, 1.5, 1),), ((-9, 1, 11.6),))
    r = random.Random(6)
    pp = K.pbr("g_npp", (.80, .72, .50), .9, bump=.2, bscale=30)
    for i in range(150):
        a, q = r.uniform(0, 2 * PI), r.random()
        d = 1.25 * math.sqrt(q)
        h = .95 * (1 - (d / 1.35) ** 1.3)
        x, y, z_ = -.15 + d * math.cos(a), 5.4 + .75 * d * math.sin(a), max(.03, h * r.uniform(.75, 1.0))
        if i % 5 == 0:
            c = (RED(), PETR(), MUST(), OLIV(), LEATHER())[i // 5 % 5]
            e = K.empty("bk", (x, y, z_))
            e.rotation_euler = (r.uniform(-.5, .5), r.uniform(-.5, .5), r.uniform(0, 3))
            hb(c, e, (0, 0, 0), (.20, .15, .040), bevel=.008)
            hb(IVOR(), e, (.012, 0, 0), (.195, .152, .030), bevel=0)
        else:
            hb(pp, None, (x, y, z_), (.24, .18, .006), (r.uniform(-.6, .6), r.uniform(-.6, .6), r.uniform(0, 3)), bevel=0)
    PG = [(K.empty("pg", (0, 0, 0)), r.uniform(-1, 1), r.uniform(-1, .4), r.random(), r.uniform(-4, 4)) for _ in range(24)]
    for e, *_ in PG:
        hb(pp, e, (0, 0, 0), (.21, .004, .15), bevel=0)
        for k in range(3):
            hb(INK(), e, (0, -.0055, .07 - .06 * k), (.15, .001, .008), bevel=0)
    b = burghi()
    f = postman(1.0)
    SA = K.empty("sak", (0, 0, 0))
    V.lathe("sak", [(0, -.42), (.24, -.38), (.30, -.10), (.22, .22), (.16, .30), (.20, .38), (.17, .37), (.12, .30), (0, .2)], K.pbr("g_sck", (.46, .32, .14), .95, bump=1., bscale=30), SA, n=50)
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        up = ease(seg(u, .04, .18))
        dn = ease(seg(u, .80, .92))
        th = .5 + .5 * math.sin(8 * t)
        bu(T, t, lt, b, -.15, 5.4, 0, z=-1.15 + 1.10 * up - .62 * dn, look=(.3 * math.sin(3 * t), .2) if u < .66 else (.8, .3), wide=1.2, brow=.8, tilt=.08 * math.sin(4 * t), arms=(1.9 + .9 * th, 1.9 + .9 * th) if u < .66 else (1.5, 1.5), blink=lt - 1.9)
        for i, (e, x, y, p, w) in enumerate(PG):
            q = (.8 * t + p) % 1
            on = .14 < u < .70
            if on:
                e.location = (-.15 + 1.7 * x * q, 5.2 + 1.0 * y * q, .75 + 3.6 * q - 3.6 * q * q)
            elif u >= .74:
                q = min(1, max(0, (u - .74 - .008 * i) / .10))
                e.location = Vector((.42, 5.15, 2.0)).lerp(Vector((-.15 + .55 * x, 5.1 + .4 * y, .75 + .25 * abs(x))), q) + Vector((0, 0, .15 * math.sin(PI * q))) if q > 0 else (0, 0, -30)
            else:
                e.location = (0, 0, -30)
            e.rotation_euler = (w * q, 1.3 * w * q, w)
        k = seg(u, .44, .70)
        wx = lerp(3.4, 1.05, k)
        f.R.location, f.R.rotation_euler = (wx, 5.35, .02 + .035 * abs(math.sin(10 * t)) * (0 < k < 1)), (0, .05 * math.sin(10 * t) * (0 < k < 1), -.75)
        tp = ease(seg(u, .68, .76))
        a_, b_ = (.26, -.34, .96 + .46 * tp), (-.26, -.34, .96 + .46 * tp)
        f.pose(t, look=(-.3, .0), wide=.9, brow=.3, talk=.5 * (u > .7) * abs(math.sin(8 * t)), blink=lt - 3.1, a=a_, b=b_)
        c = Vector(f.R.location) + Matrix.Rotation(-.75, 3, "Z") @ Vector((0, -.50, 1.02 + .52 * tp))
        SA.location, SA.rotation_euler = c, (0, -2.1 * tp, 0)
        dolly(ease(u), (-.65, .75, .95), (.35, .85, 1.45), (-.15, 6, 1.08), (.10, 6, 1.12), lerp(24, 23, u), (.04, -.04))
        return {}
    return anim


def _porch(seed=1):
    """The farmer's porch: boards, posts, a wall of planks with a door and a window, a lamp; the open evening on the right."""
    P.air("porc53", 1.7)
    meadow(-.05, seed)
    hb(O.WOOD(1), None, (-1.2, 6.6, .10), (3.4, 1.55, .10), bevel=.02)
    for i in range(16):
        hb(INK(), None, (-4.4 + .43 * i, 6.6, .2025), (.006, 1.55, .002), bevel=0)
    wl = K.pbr("g_wlp", (.40, .29, .13), .9, bump=.4, bscale=9)
    for i in range(13):
        hb(wl, None, (-1.8, 8.12 + .012 * (i % 2), .30 + .235 * i), (3.2, .05, .112), bevel=.01)
    hb(O.WOOD(2), None, (-2.9, 8.02, 1.22), (.52, .05, 1.02), bevel=.02)
    ball(BRAS(), None, (-2.50, 7.94, 1.18), .045)
    hb(O.WOOD(2), None, (-.55, 8.02, 1.65), (.62, .05, .52), bevel=.02)
    hb(glow("g_win", (1, .66, .26), .85), None, (-.55, 7.965, 1.65), (.54, .01, .44), bevel=0)
    for k in (0, 1):
        hb(O.WOOD(2), None, (-.55, 7.945, 1.65), ((.54, .012, .018), (.018, .012, .44))[k], bevel=0)
    for x in (-4.1, 1.95):
        cyl(O.WOOD(1), None, (x, 5.25, 1.65), .075, 3.0)
    hb(O.WOOD(1), None, (-1.1, 5.25, 3.08), (3.3, .09, .10), bevel=.02)
    hb(PETR(), None, (-1.1, 6.6, 3.40), (3.5, 1.75, .06), (.16, 0, 0), bevel=.02)
    for x, y, s, k in ((5.2, 13, 1.7, 1), (3.4, 17, 1.8, 2)):
        tree((x, y, .0), s, k)


def _rocker():
    """A rocking chair on runners; its empty turns round x at the floor."""
    E = K.empty("rkc", (0, 0, 0))
    w = O.WOOD(2)
    for q in (-1, 1):
        K.tube("rkc", [(q * .34, -.62, .16), (q * .34, -.30, .045), (q * .34, 0, .02), (q * .34, .35, .05), (q * .34, .68, .18)], .028, w, E)
        K.tube("rkc", [(q * .34, -.32, .05), (q * .34, -.32, .82)], .026, w, E)
        K.tube("rkc", [(q * .34, .28, .05), (q * .33, .32, .60), (q * .31, .50, 1.52)], .028, w, E)
        K.tube("rkc", [(q * .34, -.38, .82), (q * .34, .0, .84), (q * .33, .38, .84)], .032, w, E)
    hb(w, E, (0, -.02, .47), (.34, .34, .025), bevel=.01)
    for i in range(5):
        K.tube("rkc", [(-.22 + .11 * i, .30, .50), (-.22 + .11 * i, .48, 1.44)], .015, w, E)
    hb(w, E, (0, .50, 1.50), (.36, .025, .09), (-.12, 0, 0), bevel=.02)
    return E


def _sit(f, t, E, lt, **kw):
    """Put a person into the rocking chair."""
    f.R.parent = E
    f.R.location, f.R.rotation_euler = (0, .02, .10), (-.05, 0, 0)
    f.pose(t, **kw)


def s_rock(S, T):
    """On the porch the old farmer rocks to and fro, the hat over his eyes, a straw in his mouth, the cat asleep on his lap; the boards squeak; Ziad and Burghi creep up on tiptoe; the straw goes from the left corner of the mouth to the right; nothing else."""
    _porch(102)
    f = farmer(.98)
    E = _rocker()
    E.location = (-.35, 6.4, .20)
    CT = Cat(E)
    SW = K.tube("stw", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .008, K.pbr("g_str", (.76, .56, .20), .85, bump=1.2, bscale=50), f.H, [1, 1, .6])
    z, b = ziad(), burghi()
    FY = [ball(glow("g_ffl", (1, .84, .34), 2.2), None, (0, 0, -30), .016) for _ in range(14)]
    keylight(1.3, (0, 1.5, 1.8))

    def anim(t, lt, u):
        E.rotation_euler = (.13 * math.sin(2.2 * t), 0, .22)
        _sit(f, t, E, lt, look=(0, -.2), wide=.35 + .55 * (u > .84), brow=-.2 + .7 * (u > .84), nod=.12 - .10 * (u > .84), blink=.05 if u < .84 else 9, a=(.36, -.34, .82), b=(-.36, -.34, .82))
        CT.put(t, (.0, -.20, .52), -.3, .72, (0, -.8), .15, .05, 0, .3, 0, .6, .2)
        sx = lerp(-.07, .07, ease(seg(u, .52, .66)))
        A.pts(SW, [(sx, -.235, .085), (sx * 1.6, -.33, .07), (sx * 2.4, -.42, .09 + .02 * math.sin(6 * t))])
        k = seg(u, .02, .72)
        st = abs(math.sin(5 * t)) * (0 < k < 1)
        z.location = (lerp(3.4, 1.45, k), 5.0, .02 + .05 * st)
        zi(T, t, z, (.34, -.32, 1.10 + .05 * st, -.4, .1), (-.34, -.34, 1.16 - .05 * st, -.4, .1), 1, yaw=-.45, pitch=.06, lean=.10, brows=.7, blink=lt - 2.4)
        bu(T, t, lt, b, lerp(4.4, 2.35, k), 5.1, -.45, z=.02 + .03 * st, look=(-.8, .1), wide=1.2, brow=.9, nod=.05, tilt=.06 * math.sin(5 * t), arms=(1.9, 1.9), blink=lt - 3.0)
        for i, o in enumerate(FY):
            o.location = (-.5 + 3.4 * math.sin(.3 * t + 1.7 * i), 4.6 + 1.2 * math.cos(1.1 * i), .8 + .9 * math.sin(.5 * t + 2.3 * i) + .4)
            o.scale = (.018 * max(0, math.sin(2.4 * t + 1.9 * i)) + 1e-4,) * 3
        dolly(ease(u), (-1.35, .95, 1.25), (.45, .75, 1.45), (-.75, 6, 1.18), (.55, 6, 1.18), lerp(25, 22, u), (-.03, .03))
        return {}
    return anim


def s_horn(S, T):
    """Close: Burghi holds a brass ear trumpet to the farmer's ear and shouts into it; the beard blows to the side like a flag; with one finger the farmer lifts the brim, one eye; then he turns the trumpet round and whispers: Burghi's hat lifts off."""
    _porch(103)
    f = farmer(1.05)
    E = _rocker()
    E.location, E.scale = (.45, 6.0, .20), (1.05,) * 3
    HO = K.empty("hrn", (0, 0, 0))
    n, m = 50, 14
    a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
    rr = .022 + .19 * v ** 2.6
    K.mesh("hrn", np.stack([rr * np.cos(a), rr * np.sin(a), .62 * v], -1).reshape(-1, 3), OK.grid(n, m), BRAS(), HO).modifiers.new("s", "SOLIDIFY").thickness = .010
    b = burghi()
    WV = [ring(K.pbr("g_wav", (.90, .74, .36), .3, alpha=.6), None, (0, 0, -30), 1., .06) for _ in range(5)]
    z = ziad()
    keylight(1.3, (0, 1.5, 1.8))

    def anim(t, lt, u):
        sh = seg(u, .04, .10) * (1 - seg(u, .42, .46))
        E.rotation_euler = (.03 * math.sin(2 * t), -.05 * sh, 0)
        op = ease(seg(u, .46, .54))
        tn = ease(seg(u, .60, .70))
        wh = seg(u, .72, .76)
        fg = (.30, -.38, 1.36) if op > .05 else (.36, -.34, .82)
        _sit(f, t, E, lt, look=(-.8, .1) if op > .5 else (0, 0), wide=.3 + .6 * op, brow=-.3 + .7 * op, yaw=.10 * sh - .55 * tn, tilt=.10 * sh, nod=.08 * (1 - op), talk=.6 * wh * abs(math.sin(10 * t)), blink=.05 if op < .1 else 9, a=fg, b=(-.36, -.34, .82) if tn < .3 else (-.40, -.36, 1.10))
        for o in f.H.children:
            if o.name.startswith("fbd"):
                o.rotation_euler = (0, -.75 * sh - .18 * sh * math.sin(30 * t), 0)
        ear = Vector((.45 - .30, 5.92, 1.55))
        mo = Vector((-.62, 5.52, 1.42))
        if tn < .5:
            HO.location = ear + Vector((-.02, -.02, .0))
            d = mo - ear
        else:
            HO.location = Vector((-.55, 5.45, 1.62))
            d = Vector((.10, 5.62, 1.45)) - Vector(HO.location)
        HO.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        HO.location = Vector(HO.location) + Vector((0, .0, .35 * math.sin(PI * tn)))
        for i, o in enumerate(WV):
            q = (2.0 * t + i / 5) % 1
            on = sh > .5 or wh > .5
            if sh > .5:
                o.location, s = ear + d * (1 - q) * .9 + Vector((0, 0, 0)), .16 * (1 - q) + .03
            else:
                o.location, s = Vector((-.75 - .7 * q, 5.35, 1.72 + .3 * q)), .05 + .14 * q
            if not on:
                o.location = (0, 0, -30)
            o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
            o.scale = (s, s, s)
        jm = math.sin(PI * seg(u, .78, .92))
        bu(T, t, lt, b, -.98 - .05 * wh, 5.75, .75, z=.20 + .06 * jm, look=(.8, 0), wide=1.0 + .6 * wh, brow=-.4 * sh + 1.0 * op, tilt=.05 * math.sin(18 * t) * sh, nod=.10 * sh, arms=(1.9, 1.9), blink=lt - 2.0)
        z.location = (1.75, 5.9, .20)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.22, -.30, 1.50, -1.3, .2), 1, yaw=-.35, pitch=.02, brows=.8, blink=lt - 2.6)
        dolly(ease(u), (.45, 1.75, 1.55), (-.35, 1.55, 1.65), (.15, 6, 1.45), (.05, 6, 1.42), lerp(29, 27, u), (.04, -.04))
        return {}
    return anim


def s_above(S, T):
    """The farmer lifts his stick towards the sky: the camera falls to the ground, we look up with them: over three hats, high above, in golden light, dark birds draw slow circles, one over the other; the stick makes the circle with them."""
    P.air("porc53", 1.8)
    meadow(-.05, 104, y=(.8, 34))
    for x, y, s, k in ((-6.4, 13, 1.7, 1), (6.4, 14, 1.8, 2)):
        tree((x, y, .0), s, k)
    fence(-8, 8, 11.5, 13)
    f = farmer(1.0)
    z, b = ziad(), burghi()
    CT = Cat()
    FY = [(Flyer(None, "vlt%d" % i), r_, h, w, p) for i, (r_, h, w, p) in enumerate(((1.7, 3.7, .55, 0), (2.4, 4.5, .45, 1.6), (2.0, 5.3, .50, 3.1), (2.7, 6.1, .40, 4.4), (1.5, 4.9, .6, 5.4), (3.1, 5.7, .36, 2.3)))]
    CN = K.tube("cne", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3)], .024, O.WOOD(2), None, [.8, 1, 1, 1.2])
    CL = [cloud(None, s, k) for s, k in ((1.5, 1), (1.1, 2))]
    keylight(1.3, (0, 1.4, 1.4))

    def anim(t, lt, u):
        up = ease(seg(u, .22, .38))
        f.R.location, f.R.rotation_euler = (.05, 5.4, .0), (0, 0, 0)
        a = .55 * t
        tip = Vector((.62 + .16 * math.cos(2 * a), 4.95, lerp(.10, 2.35, up) + .12 * math.sin(2 * a) * up))
        h = Vector((.40, 5.15, lerp(.80, 1.48, up)))
        f.pose(t, look=(.1, .95 * up), wide=.9, brow=.6, nod=-.34 * up, talk=.5 * abs(math.sin(8 * t)) * (u < .5), blink=lt - 1.4, a=tuple(h - Vector(f.R.location)), b=(-.34, -.14, .62))
        d = (tip - h).normalized()
        A.pts(CN, [h - d * .30, h, h.lerp(tip, .5), tip])
        z.location = (1.35, 5.55, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.26, 1.80, -1.2, .1) if up > .4 else (-.30, -.19, .98, 1.05, .35), 1, yaw=-.15, pitch=-.32 * up, brows=1.0, blink=lt - 2.3)
        bu(T, t, lt, b, -1.25, 5.4, .1, z=.0, look=(.1, .95 * up), wide=1.1 + .4 * up, brow=1.0, nod=-.30 * up, tilt=.05 * math.sin(3 * t), arms=(1.4 + .3 * up, 1.4 + .3 * up), blink=lt - 1.9)
        CT.put(t, (-.55, 4.75, 0), .1, .95, (0, .95), 1.2, lt - 2.6, .7, -.25 * up, 0, 0, .1)
        for i, (F, r_, hh, w, p) in enumerate(FY):
            q = w * t + p
            F.put(t, (r_ * math.cos(q) + .2, 9.2 + .8 * r_ * math.sin(q), hh), (.15, -.32, q + PI), .95, .20, .05 * math.sin(3 * t + i), (0, -.3), .7, 9)
        CL[0].location, CL[1].location = (-3.8 + .1 * t, 17, 6.4), (4.2 + .08 * t, 19, 5.0)
        dolly(ease(u), (-.35, .85, 1.25), (.25, 1.55, .28), (.05, 6, 1.12), (.0, 6, 2.05), lerp(23, 21, ease(seg(u, .2, .7))), (.03, -.04))
        return {}
    return anim


def s_drop2(S, T):
    """On the fence sits the vulture as a waiter, bow tie, napkin, a silver tray with a full dinner; Burghi beside him with a notebook asks; the bird looks him in the eye, and very slowly tips the tray: everything slides down; he polishes the empty tray."""
    P.air("dusk53", 1.7)
    yard(105, (-4.9, 14), .3, ((5.6, 13.0, 1.5, 2),), ())
    fence(-6, 6, 6.2, 11, .95)
    W_ = Waiter()
    TR = V.lathe("try", [(0, 0), (.30, 0), (.36, .035), (.35, .045), (.29, .014), (0, .014)], STEEL(), None, n=80)
    IT = [steak((0, 1, 2, 3, 3)[i], None, (.42, .42, .42, .42, .5)[i]) for i in range(5)]
    SO = K.empty("sco", (0, 0, 0))
    V.lathe("sco", [(0, 0), (.07, 0), (.12, .09), (.11, .09), (.06, .015), (0, .015)], IVOR(), SO, n=40)
    b = burghi()
    NB = K.empty("ntb", (0, 0, 0))
    hb(MUST(), NB, (0, 0, 0), (.10, .012, .13), bevel=.004)
    hb(IVOR(), NB, (0, .013, 0), (.09, .004, .12), bevel=0)
    keylight(1.3, (0, 1.5, 1.9))

    def anim(t, lt, u):
        tp = ease(seg(u, .50, .66))
        pol = seg(u, .80, .86)
        c = Vector((.10, 5.62, 1.92))
        c2 = c.lerp(Vector((.42, 5.45, 1.62)), pol)
        W_.put(t, (.72, 6.12, .93), -.35, .95, (-.7, .0) if u < .78 else (-.2, -.7), .55 - .1 * (tp > 0), lt - 1.2 if u < .45 else lt - 5.2, -.3 if u < .78 else .4, .15 * (u > .8), 0, -.35, 0, .06 * math.sin(2 * t), None, wa=(.30, -.10, .30) if pol < .5 else (.02 + .10 * math.sin(11 * t), -.42, .55 + .05 * math.cos(11 * t)), wb=(-.52, -.32, .55) if pol < .5 else (-.34, -.42, .42))
        TR.location, TR.rotation_euler = c2 + Vector((0, 0, .02 * math.sin(3 * t))), (0, -1.05 * tp * (1 - pol) + .0, 0) if pol < .5 else (-1.1, 0, .3)
        rt = Matrix.Rotation(-1.05 * tp, 3, "Y")
        for i, o in enumerate(IT + [SO]):
            a = 1.1 * i
            p0 = Vector((.17 * math.cos(a) * (i > 0), .15 * math.sin(a) * (i > 0), .06))
            q = seg(u, .55 + .018 * i, .74 + .018 * i)
            if q <= 0:
                o.location = c + rt @ p0 + Vector((0, 0, .02 * math.sin(3 * t)))
                o.rotation_euler = (-PI / 2 if o is not SO else 0, -1.05 * tp, i)
            else:
                s = min(1, q / .35)
                v = c + rt @ (p0 + Vector((-.50 * s, 0, 0)))
                f_ = max(0, (q - .35) / .65)
                v = v + Vector((-.35 * f_ - .06 * i * f_, -.2 * f_, -1.95 * f_ * f_))
                v.z = max(.07, v.z)
                o.location, o.rotation_euler = v, (-PI / 2 + 4 * f_, -1.05 * tp + 3 * f_, i)
        lk = seg(u, .55, .72)
        bu(T, t, lt, b, -1.05, 5.35, .4, z=.02, look=(.7, .5) if u < .55 else (.4, .4 - 1.2 * lk) if u < .78 else (.8, .5), wide=1.0 + .6 * (u > .56), brow=.5 + .6 * (u > .56), nod=-.08 + .15 * lk * (u < .78), tilt=.05 * math.sin(3 * t), arms=(1.9, 1.6), blink=lt - 2.2)
        NB.location, NB.rotation_euler = (-.52, 4.98, 1.10 + .02 * math.sin(4 * t)), (-.5, 0, .3)
        dolly(ease(u), (-.45, .95, 1.25), (.25, 1.25, 1.55), (-.10, 6, 1.42), (-.10, 6, 1.28), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_candle(S, T):
    """The doctor at a small table on the porch; tongs, a piece, a candle: it hisses; he takes the cork out of his nose, waves the smoke towards him with two fingers, closes his eyes like at an opera; his hat goes up and down on the hissing."""
    _porch(106)
    hb(O.WOOD(1), None, (.05, 5.9, .82), (.85, .36, .03), bevel=.01)
    for x in (-.70, .80):
        hb(O.WOOD(1), None, (x, 5.9, .50), (.04, .30, .30), bevel=.01)
    f = doctor(1.05)
    CN = K.empty("cnd", (.22, 5.68, .85))
    cyl(IVOR(), CN, (0, 0, .13), .036, .22)
    V.lathe("cnh", [(0, 0), (.12, 0), (.13, .02), (.05, .03), (.045, .06), (0, .06)], BRAS(), CN, n=50)
    FL_ = Flames([(0, 0, .25, .13)], 3, CN)
    LI = K.light("POINT", (.22, 5.55, 1.30), 14, (1, .62, .24), .1)
    TO = [K.tube("tng", [(0, 0, 0), (.0, 0, .1), (0, 0, .2)], .010, STEEL(), None) for _ in range(2)]
    SK = steak(3, None, .55)
    CR = V.lathe("crk", [(0, 0), (.026, 0), (.032, .06), (0, .06)], K.pbr("g_crk", (.52, .34, .15), .9, bump=1.2, bscale=40), None, n=24)
    r = random.Random(3)
    sm = K.pbr("g_smk", (.46, .40, .28), .9, alpha=.42)
    SM = [(ball(sm, None, (0, 0, -30), .05), i / 26, r.uniform(-1, 1)) for i in range(26)]
    z = ziad()
    for i in range(4):
        J_, p = mjar(i, None, .75)
        J_.location = (-.62 + .20 * i, 6.05, .85) if i < 3 else (.78, 6.0, .85)
    keylight(1.2, (0, 1.5, 1.7))

    def anim(t, lt, u):
        hl = ease(seg(u, .05, .16))
        burn = seg(u, .20, .26)
        FL_.put(t)
        LI.data.energy = 14 + 4 * math.sin(17 * t) + 10 * burn
        sn = ease(seg(u, .44, .54))
        f.R.location = (-.05, 6.55, .20)
        c = Vector((.22, 5.66, 1.36 - .02 * math.sin(3 * t))).lerp(Vector((.45, 5.6, 1.75)), 1 - hl)
        hd = Vector((.36, -.42, 1.02))
        wv = .5 + .5 * math.sin(6 * t)
        f.pose(t, look=(.4, -.5) if sn < .5 else (0, .3), wide=.95 - .55 * sn, brow=.4 + .5 * sn, nod=.10 * (1 - sn) - .16 * sn, tilt=.10 * sn * math.sin(1.8 * t), blink=.05 if sn > .8 else lt - 1.5, a=tuple(hd), b=(-.34, -.14, .62) if u < .34 else (-.10, -.36, 1.36) if u < .44 else (-.22 + .10 * wv, -.44, 1.12 + .10 * wv))
        w = Vector(f.R.location) + 1.05 * hd
        for q, o in zip((-1, 1), TO):
            A.pts(o, [w, w.lerp(c, .55) + Vector((0, 0, q * .035)), c + Vector((.06, 0, q * .012))])
        SK.location, SK.rotation_euler = c + Vector((-.02, 0, 0)), (0, .15 * math.sin(16 * t) * burn, 0)
        co = seg(u, .36, .44)
        CR.location = Vector((-.08, 6.18, 1.68)).lerp(Vector((-.45, 5.75, .86)), ease(co)) + Vector((0, 0, .15 * math.sin(PI * co)))
        CR.rotation_euler = (PI / 2 + PI / 2 * co, 0, 0)
        for i, (o, p, x) in enumerate(SM):
            q = (.55 * t + p) % 1
            top = c + Vector((.04, 0, .10))
            e = Vector((-.05 + .02 * x, 6.16, 1.70)) if sn > .3 else top + Vector((.25 * x, .1, 1.3))
            v = top.lerp(e, q) + Vector((.08 * math.sin(5 * q * 2 + 3 * t), -.12 * math.sin(PI * q), .30 * math.sin(PI * q) * (sn > .3)))
            o.location = v if i < 26 * burn else (0, 0, -30)
            k = .03 + .07 * math.sin(PI * min(1, q * 1.05))
            o.scale = (k, k, k)
        z.location = (1.62, 6.1, .20)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.12, -.27, 1.60 - .0, -1.1, .3), 1, yaw=-.40, pitch=.03, lean=-.03, brows=.9, blink=lt - 2.4)
        dolly(ease(u), (.55, 1.75, 1.45), (-.25, 1.45, 1.65), (.25, 6, 1.38), (.05, 6, 1.42), lerp(28, 26, u), (.04, -.04))
        return {}
    return anim


def s_smoke(S, T):
    """Burghi follows the thread of smoke with his nose through the dark; the smoke makes a bow, a ball, four legs, a head: a sheep of smoke, as high as he, opens its eyes and says baa: he falls on his back; it dissolves into a sigh."""
    P.air("dusk53", 1.6)
    yard(107, (4.8, 14.5), -.3, ((-5.6, 13.0, 1.5, 1),), ((-9, 1, 12),))
    r = random.Random(8)
    sm = K.pbr("g_smk2", (.62, .54, .37), .9, alpha=.62)
    tg = []
    for i in range(44):
        a, bb = r.uniform(0, 2 * PI), r.uniform(-.9, 1.3)
        tg.append(((.46 * math.cos(a) * math.cos(bb), .34 * math.sin(a) * math.cos(bb), .80 + .34 * math.sin(bb)), r.uniform(.12, .18)))
    for q in (-.26, .26):
        for y in (-.12, .14):
            for k in range(3):
                tg.append(((q, y, .10 + .16 * k), .070))
    for i in range(12):
        a = 2 * PI * i / 12
        tg.append(((-.56 + .13 * math.cos(a), -.16 + .05 * (i % 3), 1.02 + .15 * math.sin(a)), .095))
    for q in (-1, 1):
        tg.append(((-.56 + q * .22, -.05, 1.10), .070))
    BL = [(ball(sm, None, (0, 0, -30), .1), Vector(p), k, r.uniform(-1, 1), i / len(tg)) for i, (p, k) in enumerate(tg)]
    ey = Eyes(None, (0, 0, 0), .78, .11)
    b = burghi()
    LI = K.light("POINT", (.9, 4.6, 1.8), 30, (1, .74, .40), .4)
    keylight(1.2, (0, 1.5, 1.8))

    def anim(t, lt, u):
        fo = ease(seg(u, .34, .56))
        go = ease(seg(u, .86, 1.0))
        C = Vector((1.05, 5.4, .02 + .03 * math.sin(2 * t)))
        for i, (o, p, k, x, s) in enumerate(BL):
            q = (s + .22 * t) % 1
            th = Vector((lerp(3.2, -.72 + 1.15 * seg(u, .1, .4), q), 5.0, 1.25 + .22 * math.sin(7 * q + 2 * t) - .1 * q))
            sh = C + p + Vector((.02 * math.sin(3 * t + i), 0, .02 * math.sin(4 * t + 2 * i))) + Vector((x * .8 * go, 0, 1.6 * go * (1 + .5 * x)))
            f_ = ease(min(1, max(0, fo * 1.5 - .5 * s)))
            o.location = th.lerp(sh, f_)
            kk = lerp(.045 + .03 * math.sin(9 * q), k, f_) * (1 - .95 * go)
            o.scale = (kk, kk, kk)
        op = seg(u, .58, .64)
        ey.E.location = C + Vector((-.56, -.30, 1.06)) if op > 0 and go < .3 else (0, 0, -30)
        ey.put((-.5, .0), .2 + 1.0 * op, lt - 3.6, .5)
        fa = ease(seg(u, .66, .74))
        bx = -1.05
        bu(T, t, lt, b, bx - .25 * fa, 5.2, .55, z=.02, look=(.8, .1), wide=.5 + 1.2 * seg(u, .54, .62), brow=.2 + .9 * seg(u, .54, .62), nod=-.10, tilt=.08 * math.sin(2.4 * t) * (1 - fa), arms=(1.4 + 1.0 * fa, 1.4 + 1.0 * fa), blink=.05 if u < .3 else lt - 3.9)
        b.rotation_euler.y = -1.25 * fa + .06 * math.sin(20 * t) * math.exp(-8 * max(0, u - .74)) * (u > .74)
        b.location.z = .02 + .25 * fa
        dolly(ease(u), (.35, .85, 1.35), (-.25, 1.05, 1.45), (-.05, 6, 1.22), (.0, 6, 1.12), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_oldone(S, T):
    """A very old sheep walks over the porch on a stick, spectacles, a long beard, a cobweb with a spider between the ears; every step squeaks; a small clock on a chain; it stands, sleeps standing, whistles, wakes, asks where it was going, and goes back."""
    _porch(108)
    E, ey = sheep(None, 1.35)
    be = K.pbr("g_fbd", (.66, .60, .47), .95, bump=1.4, bscale=30)
    BD = V.lathe("fbd", [(0, -.46), (.04, -.40), (.085, -.18), (.095, .0), (0, .05)], be, E, n=40, sy=.55)
    BD.location = (0, -.56, .68)
    for q in (-1, 1):
        ring(BRAS(), E, (q * .062, -.605, .80), .054, .007, (PI / 2, 0, 0))
    K.tube("spc", [(-.012, -.61, .805), (0, -.615, .815), (.012, -.61, .805)], .006, BRAS(), E)
    wb = K.pbr("g_web", (.84, .80, .64), .5, alpha=.8)
    for i in range(5):
        a = PI * i / 4
        K.tube("web", [(0, -.36, 1.02), (.15 * math.cos(a), -.36, 1.02 + .15 * math.sin(a))], .003, wb, E)
        if i < 4:
            for r_ in (.06, .10, .14):
                a2 = PI * (i + 1) / 4
                K.tube("web", [(r_ * math.cos(a), -.36, 1.02 + r_ * math.sin(a)), (r_ * math.cos(a2), -.36, 1.02 + r_ * math.sin(a2))], .0025, wb, E)
    SP = K.empty("spd", (0, 0, 0), E)
    ball(INK(), SP, (0, 0, 0), .020)
    SL = K.tube("spl", [(0, 0, 0), (0, 0, .1)], .002, wb, E)
    CN = K.empty("cne", (0, 0, 0))
    K.tube("cne", [(0, 0, 0), (0, 0, .72), (.02, 0, .82), (.10, 0, .84), (.13, 0, .76)], .022, O.WOOD(2), CN)
    ZZ = [ball(K.pbr("g_bub", (.86, .88, .62), .03, coat=1., alpha=.22), None, (0, 0, -30), .1)]
    z = ziad()
    f = doctor(.98)
    keylight(1.3, (0, 1.5, 1.8))

    def anim(t, lt, u):
        g = seg(u, .0, .44)
        bk = seg(u, .80, 1.0)
        mv = 0 < g < 1 or bk > 0
        st = math.sin(5 * t) * mv
        x = lerp(-2.5, -.15, g) - .55 * bk
        tr = ease(seg(u, .76, .84))
        sl = seg(u, .50, .56) * (1 - seg(u, .72, .75))
        E.location = (x, 6.05, .20 + .02 * abs(st))
        E.rotation_euler = (.10 * sl, .04 * st, lerp(.85, -.85, tr) * (1 - .55 * (sl > 0) * 0))
        ey.put((.2, .1), .75 - .7 * sl, .05 if sl > .8 else lt - 1.4, .1 - .3 * sl)
        BD.rotation_euler = (0, .08 * st, 0)
        zl = 1.06 - .16 - .22 * (.5 + .5 * math.sin(1.7 * t))
        SP.location = (.04, -.38, zl + .10)
        A.pts(SL, [(.04, -.38, 1.10), (.04, -.38, zl + .12)])
        fw = Matrix.Rotation(E.rotation_euler.z, 3, "Z") @ Vector((.30, -.95, 0))
        ph = (5 * t / PI) % 1
        CN.location = (x + fw.x, 6.05 + fw.y * .75, .20 + .10 * math.sin(PI * ph) * mv)
        CN.rotation_euler = (0, .12 * st, E.rotation_euler.z)
        k = (.5 + .5 * math.sin(3.2 * t)) * sl
        ns = Vector((x, 6.05, .2)) + Matrix.Rotation(E.rotation_euler.z, 3, "Z") @ Vector((.05, -.86, 1.02))
        ZZ[0].location = ns if sl > .5 else (0, 0, -30)
        ZZ[0].scale = (.03 + .11 * k,) * 3
        z.location = (1.55, 6.25, .20)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.34, -.32, 1.12 + .02 * math.sin(5 * t), -.5, .3), 1, yaw=-.45, pitch=.12, brows=.8, blink=lt - 2.1)
        f.R.location, f.R.rotation_euler = (.85, 6.95, .20), (0, 0, -.35)
        f.pose(t, look=(-.5, -.3), wide=.9, brow=.7, talk=.0, nod=.06 * math.sin(4 * t), blink=lt - 2.9, a=(.34, -.14, .62), b=(-.22, -.34, 1.10))
        dolly(ease(u), (-.95, 1.55, 1.25), (.35, 1.75, 1.45), (-.55, 6, 1.12), (.15, 6, 1.12), lerp(25, 26, u), (-.03, .03))
        return {}
    return anim


def s_glove(S, T):
    """A dead branch with a huge untidy nest; Burghi on a ladder with one snow-clean ivory glove wipes the edge, looks at the finger: dust, a bone, a boot fall out; behind him the vulture hides the pan behind its back and looks at the sky; a card with a big red cross on it is hung on the branch."""
    P.air("dusk53", 1.7)
    meadow(-.03, 109)
    tree((-6.2, 14, 0), 1.7, 1)
    tree((6.4, 15, 0), 1.6, 2)
    bk = K.pbr("g_tnk", (.24, .13, .055), .95, bump=1., bscale=14)
    K.tube("dbr", [(2.6, 6.6, -.1), (2.3, 6.6, 1.0), (1.9, 6.5, 1.35), (.8, 6.3, 1.30), (-.3, 6.2, 1.42)], .13, bk, None, [1.6, 1.3, 1, .8, .4])
    K.tube("dbr", [(2.3, 6.6, 1.0), (2.7, 6.7, 2.0), (2.5, 6.7, 3.2)], .11, bk, None, [1, .9, .3])
    r = random.Random(5)
    N = Vector((.75, 6.25, 1.52))
    for i in range(90):
        a = r.uniform(0, 2 * PI)
        d = r.uniform(.46, .66)
        z_ = r.uniform(-.10, .22)
        p = N + Vector((d * math.cos(a), .8 * d * math.sin(a), z_))
        q = Vector((-math.sin(a), .8 * math.cos(a), r.uniform(-.35, .35))) * r.uniform(.20, .36)
        K.tube("nst", [p - q, p + Vector((0, 0, .02)), p + q], r.uniform(.012, .022), O.WOOD(r.randrange(3)), None, [.6, 1, .4])
    ball(O.WOOD(1), None, tuple(N + Vector((0, 0, -.05))), (.52, .42, .14))
    W_ = Waiter()
    b = burghi()
    GV = K.empty("glv", (0, 0, 0))
    ball(IVOR(), GV, (0, 0, 0), (.075, .05, .080))
    for i in range(4):
        K.tube("glv", [(-.05 + .034 * i, 0, .05), (-.055 + .036 * i, -.01, .13 + .02 * (i in (1, 2)))], .018, IVOR(), GV)
    K.tube("glv", [(.06, 0, .0), (.11, 0, .05)], .018, IVOR(), GV)
    ring(IVOR(), GV, (0, 0, -.075), .055, .018)
    DU = ball(K.pbr("g_dir", (.12, .080, .035), .95), GV, (-.02, -.012, .14), (.022, .022, .03))
    PF = Puff(16, (.50, .40, .22), .55, 77)
    IT = [K.empty("jnk", (0, 0, 0)) for _ in range(4)]
    K.tube("jnk", [(-.16, 0, 0), (0, 0, .02), (.16, 0, 0)], .028, BONEW(), IT[0], [1.6, .8, 1.6])
    K.tube("jnk", [(0, 0, .22), (0, 0, .03), (.06, 0, -.04), (.20, 0, -.05)], .07, LEATHER(), IT[1], [1.1, 1, 1, .8])
    cyl(STEEL(), IT[2], (0, 0, 0), .07, .16, n=30)
    fork(IT[3], .5)
    LA = []
    for q in (-1, 1):
        cyl(O.WOOD(2), None, (-.95 + q * .20, 5.75, .55), .025, 1.12)
    for i in range(4):
        cyl(O.WOOD(1), None, (-.95, 5.75, .14 + .26 * i), .020, .42, (0, PI / 2, 0))
    keylight(1.3, (0, 1.6, 2.2))

    def anim(t, lt, u):
        wp = seg(u, .12, .34)
        lk = seg(u, .36, .44)
        bu(T, t, lt, b, -.95, 5.55, .45, z=.62 + .02, look=(.8, .0) if lk < .5 else (.55, .2) if u < .7 else (.85, .5), wide=.9 + .5 * (lk > .5), brow=-.3 + 1.2 * (lk > .5) - 1.4 * (u > .72), tilt=.04 * math.sin(3 * t), nod=0, arms=(1.9 + .5 * lk, 1.4), blink=lt - 1.5)
        h = Vector((lerp(.0, .42, wp) if lk <= 0 else lerp(.42, -.34, ease(lk)), 5.32, 1.74 + .02 * math.sin(20 * wp) + .30 * ease(lk)))
        GV.location, GV.rotation_euler = h, (.1, .9 * (1 - lk) + .1, 0)
        DU.scale = (.024 * wp + 1e-4, .024 * wp + 1e-4, .032 * wp + 1e-4)
        PF.put(seg(u, .20, .50), (.35, 5.5, 1.75), .9, .8)
        for i, o in enumerate(IT):
            q = seg(u, .26 + .06 * i, .46 + .06 * i)
            p0 = N + Vector((-.45 + .20 * i, -.40, .20))
            o.location = p0 + Vector((-.25 * q + .12 * i * q, -.45 * q, .5 * q - 2.35 * q * q)) if q > 0 else (0, 0, -30)
            o.location.z = max(.06, o.location.z) if q > 0 else -30
            o.rotation_euler = (3 * q * i, 5 * q, i)
        sm = seg(u, .50, .58)
        W_.put(t, (1.05, 6.35, 1.50), -.35, .92, (.6, .8) if sm > .5 else (-.6, .2), .9, lt - 2.0, .7, .0, 0, -.2 + .5 * sm, -.12 * sm, .08 * math.sin(2 * t), None, None, None)
        dolly(ease(u), (-.75, .65, 1.75), (.25, .95, 1.75), (-.25, 6, 1.62), (.10, 6, 1.60), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim
