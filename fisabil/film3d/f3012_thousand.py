"""FILM 30, scene 12: a thousand years of nothing; and the best hiding place.

Lines: 0 B and where is the second box? | 1 Z we found no other. And after it... about a thousand years without anything like it! | 2 B did they forget how to make it? | 3 Z perhaps; and perhaps they melted the rest and made other things out of the bronze | 4 B they turned the computer into a pan?! | 5 Z and this one alone was saved... because it sank! | 6 B it sank... so it was saved?! | 7 Z sometimes the best hiding place is the bottom of the sea | 8 B I shall put my money there!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as OK
    import bronze as Z
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
R1, R2 = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # hands at rest
SOURCES = [(1, 1, "Scientific American"), (3, 3, "History")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(0) - .3, f=live(s_second)), dict(t0=w(1) - .3, f=live(s_only)), dict(t0=g(1, .40), f=live(s_thousand)), dict(t0=w(2) - .3, f=live(s_forget)), dict(t0=w(3) - .3, f=live(s_perhaps)),
            dict(t0=g(3, .40), f=live(s_melt)), dict(t0=w(4) - .3, f=live(s_pan)), dict(t0=w(5) - .3, f=live(s_sank)), dict(t0=w(6) - .3, f=live(s_so)), dict(t0=w(7) - .3, f=live(s_hide)), dict(t0=w(8) - .3, f=live(s_money))]


def pillars(k=1., n=12, dy=1.6, lit=True):
    """A corridor of tall ochre pillars with empty niches and plinths, far into the blue dark. Returns the plinths' places."""
    Z.air("nav30", .8 * k, (0, 4, 1.4))
    K.world((.010, .016, .034), 1.)
    O.parquet(-4, 22, 5)
    m, c = K.pbr("z_plr", (.50, .30, .11), .85, bump=.35, bscale=7, col2=(.40, .22, .07), cscale=1.2), Z.CREAM()
    pos = []
    for i in range(n):
        y = .8 + dy * i
        for s in (-1, 1):
            K.prim("cylinder", "plr", m, None, loc=(s * 1.75, y, 1.7), radius=.19, depth=3.4, vertices=16, bevel=.02)
            for z, r in ((.08, .27), (3.35, .28)):
                K.prim("cube", "plr", c, None, loc=(s * 1.75, y, z), scale=(r, r, .08), size=2, bevel=.02)
            Z.plinth((s * 1.12, y + .8, 0), .62, .19, (Z.NAVY(), Z.TERRA())[i % 2])
            pos.append((s * 1.12, y + .8, .62))
        K.prim("cube", "plr", c, None, loc=(0, y, 3.52), scale=(2.05, .16, .10), size=2, bevel=.02)
    if lit:
        K.light("AREA", (-1.0, -.6, 3.0), 190 * k, (1, .78, .44), 1., (0, 3, .9)).visible_glossy = False
        for i in range(0, n, 3):
            K.light("AREA", (0, 2.4 + dy * i, 3.3), 60 * k, (1, .74, .38), .9, (0, 2.4 + dy * i, 0)).visible_glossy = False
    return pos


def s_hall(S, T):
    """A hall without end: on the first stand shines the box, and on all the others, left and right, nothing; one hammer somewhere."""
    pos = pillars(1.)
    x = Z.Box(.62, doors=False)
    x.E.location = pos[1]
    l = K.light("SPOT", (.6, .5, 2.8), 130, (1, .82, .5), .1, (1.12, 1.6, .9), angle=30, blend=.6)

    def anim(t, lt, u):
        x.set(.4 + .2 * t, 2 + t, t)
        cam((lerp(1.35, -.25, ease(u)), lerp(.55, -.95, ease(u)), lerp(1.05, 1.60, u)), (lerp(1.05, .10, ease(u)), lerp(1.7, 4., ease(u)), lerp(.98, 1.15, u)), lerp(24, 19, u), roll=lerp(-.05, .02, u))
        return {}
    return anim


def s_second(S, T):
    """And where is the second box? Burghi looks behind a stand, under a stand, in his own hat."""
    pos = pillars(1.05, 8)
    b = Z.burghi()

    def anim(t, lt, u):
        k = seg(u, .35, .55)
        bu(T, t, lt, b, lerp(.62, -.10, ease(k)), lerp(1.75, 1.45, k), lerp(-1.0, .1, k), look=(lerp(-.6, .5 * math.sin(4 * lt), k), lerp(-.8, .3, k)), wide=.7, brow=-.5, tilt=.30 * (1 - k), arms=(1.4, 1.4 + .6 * k), blink=lt - 1.)
        cam((lerp(-.55, .25, ease(u)), lerp(-1.15, -.75, u), lerp(1.45, 1.25, u)), (.08, 1.8, 1.05), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_only(S, T):
    """We found no other. Ziad stands beside the only one, one hand over it; behind him the empty stands."""
    pos = pillars(1.05, 9)
    x = Z.Box(.62, doors=False)
    x.E.location = (.48, 1.55, .62)
    Z.plinth((.48, 1.55, 0), .62, .19, Z.NAVY())
    z = Z.ziad((-.22, 1.75, 0), .35)

    def anim(t, lt, u):
        x.set(.4 + .2 * t, 2 + t, t)
        zi(T, t, z, (.66, -.18, 1.38, -.6, .8), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, tilt=.05, brows=.3, blink=lt - .8)
        cam((lerp(.45, -.25, ease(u)), lerp(-.80, -.55, u), lerp(1.55, 1.38, u)), (.12, 1.8, 1.20), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_thousand(S, T):
    """About a thousand years without anything like it! We fly backwards down the hall, faster and faster; stand after stand, all empty, some with cobwebs; the box becomes a small gold point."""
    pos = pillars(1.15, 13)
    x = Z.Box(.62, doors=False)
    x.E.location = (0, .6, .62)
    Z.plinth((0, .6, 0), .62, .19, Z.NAVY())
    l = K.light("SPOT", (0, -.6, 3.0), 170, (1, .82, .5), .1, (0, .6, .9), angle=30, blend=.6)
    x.E.rotation_euler.z = PI
    D = W.Dots(200, (1, .78, .42), 1.2, "dus")
    q = np.random.default_rng(2).random((200, 4))
    D.set(np.column_stack([3 * (q[:, 0] - .5), 20 * q[:, 1], 3 * q[:, 2]]), .006 * (.4 + q[:, 3]))

    def anim(t, lt, u):
        x.set(.4, 2 + t, t)
        k = u ** 1.7
        cam((lerp(.25, -.10, u), lerp(3.0, 17.5, k), lerp(1.15, 1.65, u)), (0, .6, lerp(.95, 1.05, u)), 21, roll=lerp(-.05, .08, u))
        return {}
    return anim


def s_forget(S, T):
    """Did they forget how to make it? Burghi knocks on his own head: hollow; a small wheel falls out of his ear; he looks at it: what is this for?"""
    pillars(1.05, 8)
    b = Z.burghi()
    g_ = K.empty("ger", (0, 0, 0))
    Z.gear(.07, 14, g_, (0, 0, 0), None, .025, 4)

    def anim(t, lt, u):
        kn = max(0, math.sin(14 * lt)) * (u < .4)
        v = max(0, lt * (1 - .42 / max(u, 1e-3)))
        z_ = max(1.02, 1.22 + .4 * v - 3.5 * v * v)
        g_.location, g_.rotation_euler = (lerp(.30, .38, seg(u, .42, .6)), 1.10, z_) if v > 0 else (0, 50, 0), (0, 6 * v, .3)
        bu(T, t, lt, b, .0, 1.5, .05, look=(.7 * seg(u, .5, .62), -.3 * seg(u, .5, .62)), wide=.5, brow=-.7, tilt=.10 * kn + .10 * seg(u, .6, .8), arms=(2.35 + .2 * kn if u < .4 else 1.3, 1.85), blink=lt - .8)
        cam((lerp(.40, -.10, u), lerp(-.70, -.50, u), lerp(1.30, 1.22, u)), (.05, 1.5, 1.10), 22, roll=lerp(-.04, .05, u))
        return {}
    return anim


def forge(k=1., loc=(.35, 2.3)):
    """A bronze foundry at night: a round stone furnace with a glowing mouth, a crucible, moulds in sand. Returns set(t, k), light."""
    Z.air("nav30", .55 * k)
    K.world((.012, .010, .014), 1.)
    K.light("AREA", (-2.2, -.4, 2.6), 70 * k, Z.SKYL, 1.2, (0, 2, 1)).visible_glossy = False
    G.sheet if False else None
    K.prim("cube", "frg", K.pbr("z_flr", (.20, .12, .06), .95, bump=.6, bscale=12), None, loc=(0, 3, -.05), scale=(6, 6, .05), size=2)
    st = K.pbr("z_stn", (.34, .20, .10), .95, bump=.9, bscale=8, col2=(.22, .13, .07), cscale=3)
    K.prim("cube", "frg", st, None, loc=(0, 4.6, 1.6), scale=(4, .15, 1.8), size=2)
    x, y = loc
    V.lathe("frg", [(.70, 0), (.72, .5), (.62, 1.1), (.40, 1.6), (.30, 2.3), (.26, 3.4)], st, None, n=70).location = (x, y + .9, 0)
    m = K.pbr("z_fir", (1, .5, .1), .5, emit=(1, .34, .05), es=4.)
    K.prim("uv_sphere", "frg", m, None, loc=(x, y + .32, .62), scale=(.26, .12, .28), segments=40, ring_count=26)
    K.prim("torus", "frg", Z.TERRA(), None, loc=(x, y + .22, .62), rot=(PI / 2, 0, 0), scale=(1, 1, 1), major_radius=.30, minor_radius=.055, major_segments=60)
    l = K.light("POINT", (x, y - .15, .75), 60, (1, .48, .14), .2)
    D = W.Dots(180, (1, .56, .12), 3., "emb")
    q = np.random.default_rng(6).random((180, 5))

    def f(t, a=1.):
        OK.ES(m, a * (3.6 + .6 * math.sin(13 * t) + .5 * math.sin(7.3 * t)))
        l.data.energy = a * (55 + 7 * math.sin(11 * t) + 5 * math.sin(17 * t))
        k_ = (q[:, 0] + .45 * t) % 1
        D.set(np.column_stack([x + (.25 + .9 * k_) * (q[:, 1] - .5) * 1.6 + .1 * np.sin(5 * k_ + 9 * q[:, 3]), y + .1 - .6 * k_ * q[:, 2], .6 + 1.9 * k_]), .010 * (1 - k_) * (.3 + q[:, 4]))
    f.l = l
    return f


def s_perhaps(S, T):
    """Perhaps. In a dark foundry Ziad picks a gear out of a heap of broken bronze by the fire: wheels, dishes, a statue's foot."""
    f = forge()
    z = Z.ziad((-.40, 1.75, 0), .30)
    q = random.Random(4)
    for i in range(26):
        a, r = q.uniform(0, 2 * PI), .34 * math.sqrt(q.random())
        c = (.62 + r * math.cos(a), 1.50 + .6 * r * math.sin(a), .05 + (.36 - r) * .75 * q.random() + .02)
        if i % 3 == 0:
            K.prim("cylinder", "hep", Z.PAT(i % 2), None, loc=c, rot=(q.uniform(-.8, .8), q.uniform(-.8, .8), 0), radius=.10, depth=.02, vertices=30, bevel=.004)
        else:
            Z.gear(q.uniform(.06, .13), 16, None, c, Z.PAT(i % 2) if i % 2 else None, .025, 4, rot=(q.uniform(-1.4, 1.4), q.uniform(-1, 1), q.uniform(0, 3)))
    g_ = Z.gear(.10, 18, None, (0, 0, 0), None, .03, 4)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .05, .5))
        g_.location = (lerp(.45, .18, k), lerp(1.35, 1.15, k), lerp(.42, 1.26, k))
        g_.rotation_euler = (0, 1.2 * t, .3)
        zi(T, t, z, (lerp(.62, .52, k), -.50, lerp(.72, 1.18, k), -.3, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, pitch=.10, brows=-.2, blink=lt - .7)
        cam((lerp(-.50, .30, ease(u)), lerp(-.75, -.55, u), lerp(1.35, 1.28, u)), (.10, 1.8, lerp(.95, 1.08, u)), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_melt(S, T):
    """Perhaps they melted the rest... A wheel sinks in the glowing crucible; liquid bronze runs in a bright thread into a mould; the mould opens: a frying pan."""
    f = forge(1., (-.55, 2.6))
    ms = O.STEEL() if hasattr(O, "STEEL") else Z.WD(2)
    cr = K.empty("crc", (0, 0, 0))
    V.lathe("crc", [(0, 0), (.13, 0), (.19, .12), (.20, .30), (.17, .30), (.16, .14), (.10, .04), (0, .04)], K.pbr("z_crc", (.10, .055, .04), .8, bump=.5, bscale=12), cr, n=60)
    hot = K.pbr("z_hot", (1, .6, .15), .4, emit=(1, .42, .06), es=4.)
    K.prim("cylinder", "crc", hot, cr, loc=(0, 0, .25), radius=.165, depth=.01, vertices=60)
    g_ = Z.gear(.11, 18, cr, (0, 0, .3), None, .03, 4, rot=(.5, .3, 0))
    n, k = 40, 14
    a, b = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 2 * PI, k))
    st = K.mesh("strm", np.zeros((n * k, 3)), OK.grid(n, k), hot, None)
    mo = K.pbr("z_mld", (.30, .17, .08), .95, bump=.6, bscale=18)
    K.prim("cube", "mld", mo, None, loc=(.52, 1.55, .16), scale=(.52, .34, .14), size=2, bevel=.02)
    pan = K.empty("pan", (.38, 1.55, .305))
    pm = K.pbr("z_pnm", (.60, .28, .07), .25, coat=1., emit=(1, .36, .05), es=0)
    pf = K.prim("cylinder", "pan", pm, pan, radius=.24, depth=.03, vertices=80, bevel=.01)
    K.prim("torus", "pan", pm, pan, loc=(0, 0, .02), major_radius=.24, minor_radius=.02, major_segments=80)
    K.prim("cube", "pan", pm, pan, loc=(.42, 0, .01), scale=(.20, .032, .014), size=2, bevel=.01)
    l = K.light("POINT", (.4, 1.3, .7), 0, (1, .46, .12), .12)

    def anim(t, lt, u):
        f(t)
        g_.location.z = .33 - .16 * ease(seg(u, .0, .25))
        k_ = ease(seg(u, .26, .36)) * (1 - ease(seg(u, .66, .74)))
        cr.location, cr.rotation_euler = (lerp(-.18, .02, seg(u, .2, .34)), 1.55, 1.02), (0, 1.15 * k_, 0)
        p0 = np.array([cr.location.x + .30 * math.sin(1.15 * k_) + .18 * math.cos(1.15 * k_), 1.55, 1.02 + .30 * math.cos(1.15 * k_) - .18 * math.sin(1.15 * k_)])
        on = seg(u, .33, .40) * (1 - seg(u, .62, .68))
        x = p0[0] + .10 * a
        z_ = p0[2] - (p0[2] - .32) * a ** 1.6
        r = .018 * on * (1 - .3 * a + .12 * np.sin(20 * a - 22 * t))
        A.put(st, np.stack([x + r * np.cos(b), 1.55 + r * np.sin(b), z_], -1).reshape(-1, 3))
        fi = ease(seg(u, .36, .66))
        pan.scale = (max(.001, fi),) * 3
        h = fi * (1 - .9 * seg(u, .70, .95))
        OK.ES(pm, 3.2 * h)
        l.data.energy = 14 * h
        pan.location.z = .305 + .32 * ease(seg(u, .76, .95))
        pan.rotation_euler.x = -.9 * ease(seg(u, .76, .95))
        cam((lerp(-.45, .35, ease(u)), lerp(-.45, -.25, u), lerp(1.35, 1.10, u)), (lerp(.05, .32, u), 1.7, lerp(.95, .55, ease(u))), 22, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_pan(S, T):
    """They turned the computer into a pan?! Burghi holds the pan to his ear: it ticks not; an egg fries in it with teeth like a gear."""
    f = forge(1., (-.9, 2.7))
    b = Z.burghi()
    pan = K.empty("pan", (0, 0, 0))
    V.lathe("pan", [(0, 0), (.17, 0), (.20, .035), (.185, .035), (.16, .012), (0, .012)], Z.BRZ(), pan, n=70)
    K.prim("cube", "pan", Z.BRZ(), pan, loc=(.33, 0, .025), scale=(.15, .022, .009), size=2, bevel=.006)
    e_ = Z.gear(.115, 14, pan, (0, 0, .016), O.IVOR(), .012, 0, rot=(PI / 2, 0, 0))
    K.prim("uv_sphere", "pan", K.pbr("z_ylk", (.95, .50, .04), .25, coat=.8, sss=.2), pan, loc=(0, 0, .022), scale=(.045, .045, .026), segments=36, ring_count=24)

    def anim(t, lt, u):
        f(t)
        k = ease(seg(u, .35, .55))
        pan.location = (lerp(.22, .28, k), lerp(1.12, 1.08, k), lerp(1.12, 1.02, k))
        pan.rotation_euler = (lerp(.15, .75, k), .05 * math.sin(3 * t), -.1)
        bu(T, t, lt, b, -.18, 1.55, .15, look=(.7, lerp(.0, -.4, k)), wide=.9, brow=-.9, tilt=.12 * math.sin(3 * lt) + .1, arms=(1.4 + .6 * (1 - k), 1.85), blink=lt - .7)
        cam((lerp(.40, .0, u), lerp(-.60, -.40, ease(u)), lerp(1.25, 1.45, u)), (.05, 1.45, 1.10), 22, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_sank(S, T):
    """And this one alone was saved... because it sank! The lump of bronze falls slowly through blue water, bubbles go up, a shaft of light with it; it lands softly in the sand."""
    Z.deep(1.1)
    x = Z.Lump(.62)
    B_ = CO.Bub(46, 1.8, .018, .26, 4)
    D = W.Dots(120, (.42, .34, .20), 0, "snd")
    q = np.random.default_rng(7).random((120, 4))
    l = K.light("SPOT", (0, 1.7, 5.), 240, (.70, .92, 1), .1, (0, 2.6, .3), angle=22, blend=.7)

    def anim(t, lt, u):
        k = seg(u, .0, .72)
        z_ = lerp(2.9, .26, 1 - (1 - k) ** 1.4)
        x.set(0)
        x.E.location, x.E.rotation_euler = (.12 * math.sin(2.2 * t) * (1 - k), 2.6, z_), (.4 * math.sin(1.4 * t) * (1 - k), .5 * math.sin(1.8 * t) * (1 - k), .5 * t * (1 - k))
        B_.set(t, (x.E.location.x, 2.6, z_ + .15), 1 - .8 * seg(u, .7, .9))
        v = max(0, lt * (1 - .72 / max(u, 1e-3)))
        r = .9 * (1 - np.exp(-2.2 * v)) * (.4 + .6 * q[:, 1])
        D.set(np.column_stack([r * np.cos(2 * PI * q[:, 0]), 2.6 + .7 * r * np.sin(2 * PI * q[:, 0]), .04 + .30 * q[:, 2] * (1 - np.exp(-3 * v)) * np.exp(-.4 * v)]), .020 * (v > 0) * math.exp(-.5 * v) * (.3 + q[:, 3]))
        cam((lerp(-.75, .40, ease(u)), lerp(.25, .55, u), lerp(2.35, .75, ease(k))), (0, 2.6, lerp(2.4, .42, ease(k))), 23, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_so(S, T):
    """It sank... so it was saved?! Under water Burghi sits next to the lump, thinks so hard that bubbles come out of his ears."""
    Z.deep(1.05)
    x = Z.Lump(.5)
    b = Z.burghi("swim")
    B_ = [CO.Bub(14, .9, .014, .06, 5 + i) for i in range(2)]

    def anim(t, lt, u):
        x.E.location = (.55, 1.65, .20)
        s = math.sin(2 * t)
        bu(T, t, lt, b, -.12, 1.65, .10, z=.02 * s, look=(.6 * math.cos(2.2 * lt), .5), wide=.6, brow=-.6, tilt=.12 * s, arms=(1.3, 2.2), blink=lt - .8)
        for i, o in enumerate(B_):
            o.set(t, (-.12 + (-.27, .27)[i], 1.62, 1.20 + .02 * s), seg(u, .15, .3))
        cam((lerp(-.45, .25, ease(u)), lerp(-.75, -.55, u), lerp(1.0, 1.25, u)), (.06, 1.7, .98), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_hide(S, T):
    """Sometimes the best hiding place is the bottom of the sea. Ziad in the glass helmet lays sand over the lump like a blanket; fish go by; the lamp gets smaller."""
    Z.deep(1.05)
    x = Z.Lump(.5)
    z = Z.ziad((-.40, 1.85, 0), .45)
    hl = K.empty("hlm", (0, 0, 0))
    K.prim("uv_sphere", "hlm", O.GLASS() if hasattr(O, "GLASS") else K.pbr("z_gls", (.8, .95, 1), .05, alpha=.14, coat=1.), hl, radius=.24, segments=60, ring_count=40)
    K.prim("torus", "hlm", O.BRASS(), hl, loc=(0, 0, -.18), major_radius=.16, minor_radius=.022, major_segments=60)
    fi = []
    fm = (Z.TERRA(), O.GOLD(), Z.NAVY())
    for i in range(9):
        e_ = K.empty("fsh", (0, 0, 0))
        K.prim("uv_sphere", "fsh", fm[i % 3], e_, scale=(.085, .022, .040), segments=30, ring_count=20)
        K.mesh("fsh", [(-.07, 0, 0), (-.13, 0, .04), (-.13, 0, -.04)], [(0, 1, 2)], fm[i % 3], e_, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .006
        K.prim("uv_sphere", "fsh", O.IVOR(), e_, loc=(.052, -.018, .010), radius=.010, segments=14, ring_count=10)
        fi.append(e_)

    def anim(t, lt, u):
        x.E.location = (.48, 1.55, .20 - .10 * ease(u))
        k = math.sin(1.6 * t)
        zi(T, t, z, (.62 + .05 * k, -.42, .92, -.3, .5), (-.40, -.24, 1.05 + .05 * k, -.3, .8), 1, yaw=.35, pitch=.12, brows=.3, blink=lt - .9)
        hl.location = (-.40, 1.83, 1.60)
        for i, e_ in enumerate(fi):
            X = ((.13 * i + .16 * lt) % 1.3) * 3.4 - 2.1
            e_.location = (X, 2.3 + .12 * (i % 4), 1.35 + .14 * math.sin(2 * i) + .03 * math.sin(3 * t + i))
            e_.rotation_euler.z = .18 * math.sin(9 * t + i)
        cam((lerp(.45, -.30, ease(u)), lerp(-.90, -1.25, u), lerp(1.25, 1.45, u)), (.02, 1.8, 1.02), 21, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_money(S, T):
    """I shall put my money there! On the quay Burghi throws a piggy bank... no: his purse on a string into the sea; the string is tied to his wheel: he is pulled in after it."""
    Z.air("hon30", 1.)
    se = Z.island(1., "hon30", 9., y0=1.85)
    K.prim("cube", "qua", K.pbr("z_quy", (.44, .32, .18), .9, bump=.7, bscale=9), None, loc=(0, .8, -.10), scale=(3., 1.15, .28), size=2, bevel=.03)
    b = Z.burghi("swim")
    pu = K.empty("prs", (0, 0, 0))
    V.lathe("prs", [(0, 0), (.10, .01), (.15, .09), (.12, .18), (.05, .22), (.09, .27), (0, .26)], Z.TERRA(), pu, n=50)
    K.prim("torus", "prs", O.GOLD(), pu, loc=(0, 0, .22), major_radius=.055, minor_radius=.010, major_segments=30)
    n = 40
    ln = K.mesh("str", np.zeros((n * 2, 3)), OK.grid(n, 2), Z.CREAM(), None, smooth=False)
    ln.modifiers.new("t", "SOLIDIFY").thickness = .008
    q = np.linspace(0, 1, n)
    D = W.Dots(120, (.75, .90, .95), .3, "spl")
    r_ = np.random.default_rng(8).random((120, 4))

    def anim(t, lt, u):
        se.set(t, 0, .6)
        k = seg(u, .22, .50)
        p = np.array([lerp(.32, 1.35, k), lerp(1.12, 3.0, k), lerp(1.05, -.4, k) + 1.5 * k * (1 - k) * 1.6])
        pu.location, pu.rotation_euler = p, (0, 5 * k, 0)
        go = seg(u, .62, .84)
        bx, by, bz = lerp(-.12, 1.15, go), lerp(1.35, 2.9, go), .18 + 1.7 * go * (1 - go) * 1.5 - .9 * go * go
        c = np.array([bx + .05, by - .15, bz + .12])
        L_ = c + (p - c) * q[:, None] + np.stack([0 * q, 0 * q, -.35 * (1 - go) * np.sin(PI * q)], -1)
        A.put(ln, np.concatenate([L_ - (0, 0, .008), L_ + (0, 0, .008)]))
        bu(T, t, lt, b, bx, by, .15 - .9 * k * (1 - go), z=bz, look=(.4 * k, .1), wide=.3 + .7 * seg(u, .56, .62), brow=.9 - 1.8 * seg(u, .56, .62), tilt=.6 * go, arms=(1.3 + .9 * go, lerp(2.4, 1.4, k) + .8 * go), blink=lt - .8)
        v = max(0, lt * (1 - .50 / max(u, 1e-3)))
        v2 = max(0, lt * (1 - .82 / max(u, 1e-3)))
        w_ = v2 if v2 > 0 else v
        a = 2 * PI * r_[:, 0]
        D.set(np.column_stack([1.3 + w_ * np.cos(a) * r_[:, 1], 3.0 + w_ * np.sin(a) * r_[:, 1], -.1 + (1.8 + 1.4 * (v2 > 0)) * w_ * r_[:, 2] - 4.5 * w_ * w_]), .022 * (w_ > 0) * (.3 + r_[:, 3]))
        cam((lerp(-.65, .10, ease(u)), lerp(-1.35, -1.05, u), lerp(1.15, 1.35, u)), (lerp(.05, .45, ease(u)), 2., .95), 20, roll=lerp(-.04, .04, u))
        return {}
    return anim
