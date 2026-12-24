"""FILM 36, scene 4: the box "kind of vehicle".

Lines: 0 B what do I write in the fine? is it a comet? | 1 Z so they wrote at first. then they looked for its tail | 2 B every comet has a tail! where is its tail? | 3 Z it has none. so they wrote: asteroid | 4 B another stamp! have we finished? | 5 Z no. they had understood that it is a stranger... so they opened a new page for it! | 6 B a whole page for it alone?! | 7 Z yes. its number is one: it is the first traveller from another star that we saw | 8 B and what did they call it? | 9 Z Oumuamua. in Hawaii: a messenger who came from far away, before all others | 10 B Omu... mumu... I will call it Mumu!"""
import math
import random

try:
    import bpy
    import bronze as Z
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import radar as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from radar import Mumu, Radar, Round, Siren, Ticket, Trail, key, road
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia"), (5, 5, "Wikipedia"), (7, 7, "Space.com"), (9, 9, "Space.com")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_stamp)), dict(t0=w(1) - .3, f=live(s_tail)), dict(t0=w(2) - .3, f=live(s_every)), dict(t0=w(3) - .3, f=live(s_asteroid)),
            dict(t0=w(4) - .3, f=live(s_wall)), dict(t0=w(5) - .3, f=live(s_page)), dict(t0=w(6) - .3, f=live(s_whole)), dict(t0=w(7) - .3, f=live(s_one)),
            dict(t0=w(8) - .3, f=live(s_name)), dict(t0=w(9) - .3, f=live(s_messenger)), dict(t0=w(10) - .3, f=live(s_mumu))]


def den(k=1., wall=True):
    """The policeman's office: a wall of rubber stamps on brass rails, a jade wall, a desk lamp."""
    P.air("blk36", .7)
    box(O.WOOD(0), None, (0, 3, -.03), (9, 12, .06))
    w = K.pbr("q_wal", (.045, .15, .115), .85, bump=.25, bscale=40)
    box(w, None, (0, 4.6, 2), (9, .1, 4.2))
    r = random.Random(6)
    if wall:
        hd = [O.WOOD(1), K.pbr("q_sh1", (.52, .14, .03), .4, coat=.7), K.pbr("q_sh2", (.03, .24, .18), .4, coat=.7), R.SAFF()]
        for j in range(6):
            z = .75 + .42 * j
            box(R.GOLD(), None, (0, 4.42, z), (6.4, .16, .025))
            for i in range(26):
                x = -3.1 + .248 * i + r.uniform(-.02, .02)
                q = .8 + .35 * r.random()
                V.lathe("stp", [(0, .24 * q), (.030 * q, .235 * q), (.040 * q, .205 * q), (.020 * q, .15 * q), (.017 * q, .08 * q), (.045, .055), (.045, .012), (0, .012)], hd[r.randrange(4)], None, n=26).location = (x, 4.42, z)
    K.light("AREA", (-2.4, -1.2, 2.9), 100 * k, (1, .82, .52), 1., (0, 2.4, 1.)).visible_glossy = False
    K.light("AREA", (2.8, 1.4, 2.4), 60 * k, (.45, 1, .82), 1., (0, 3.4, 1.4)).visible_glossy = False


def stamp(s=1., col=(.52, .14, .03)):
    E = K.empty("bst", (0, 0, 0))
    E.scale = (s,) * 3
    V.lathe("bst", [(0, .60), (.075, .59), (.10, .52), (.05, .38), (.042, .20), (.10, .14)], K.pbr("q_bs%d" % int(100 * col[0]), col, .35, coat=.8), E, n=50)
    box(O.WOOD(1), E, (0, 0, .10), (.62, .30, .09), bevel=.012)
    box(R.IRON(), E, (0, 0, .035), (.60, .28, .05), bevel=.004)
    return E


def form(w=1.3, h=.95):
    """The fine on the desk, lying flat, readable from -y. Returns its empty."""
    E = K.empty("frm", (0, 0, 0))
    box(R.CREAM(), E, (0, 0, 0), (w, h, .006), bevel=.001)
    k = K.pbr("q_tk0", (.035, .055, .045), .8)
    for i in range(4):
        for j in range(2):
            box(k, E, (.30 - .5 * j, .36 - .055 * i, .004), (.36 - .05 * (i % 2), .014, .002), bevel=0)
    for (x, y), (a, b) in (((0, .10), (1.06, .008)), ((0, -.38), (1.06, .008)), ((-.53, -.14), (.008, .488)), ((.53, -.14), (.008, .488))):
        box(k, E, (x, y, .004), (a, b, .002), bevel=0)
    return E


def lay(png, w, h, par, z=.006, y=-.14):
    """An ink print that lies on the form."""
    import radio as D
    o, b_ = D.picture("ink_" + png, png, w, h, par, loc=(0, y, z), rough=.8)
    nt = o.data.materials[0].node_tree
    nt.links.new(next(n for n in nt.nodes if n.type == "TEX_IMAGE").outputs[1], b_.inputs["Alpha"])
    o.rotation_euler = (-PI / 2, 0, 0)
    return o


def s_stamp(S, T):
    """What do I write in the fine? a large form on the green desk, one box still empty; a stamp as tall as a bottle swings over it, falls: comet."""
    den(1.)
    R.desk((0, 2.5, 0), 2.3, 1.15, .74)
    F_ = form()
    F_.location = (.12, 2.35, .757)
    b = R.burghi()
    q = lay("s36_comet.png", .84, .40, F_)
    s = stamp(.95)

    def anim(t, lt, u):
        k = seg(u, .56, .62)
        z = lerp(.95 + .05 * math.sin(3 * t), .76, k ** 2) + .42 * ease(seg(u, .70, .82))
        s.location = (.12 + .20 * math.sin(2.2 * t) * (1 - seg(u, .42, .52)) + .75 * ease(seg(u, .72, .88)), 2.21, z)
        s.rotation_euler = (0, .14 * math.sin(2.2 * t) * (1 - k), 0)
        q.location.z = .006 if u > .62 else -.06
        F_.location.z = .757 - .0 * k
        bu(T, t, lt, b, -.15, 3.35, .0, z=.10, look=(.2, -.7), wide=.6 + .6 * k, brow=.8 * math.sin(2 * t) * (1 - k), nod=.16, arms=(1.3, 1.6 + .5 * (1 - k)), blink=lt - 1.0)
        sx, sz = M.shock(t, .02 * k * (1 - seg(u, .62, .72)))
        dolly(u, (.55, .10 + sz, 1.95), (.12, .55 + sz, 1.90), (.05, 2.7, .95), (.10, 2.6, .92), 23, (.05, -.03))
        return {}
    return anim


def s_tail(S, T):
    """They looked for its tail: a great telescope tube in the dark, the stone before it, plain and dark; the beam looks behind it, left, right: nothing hangs there."""
    P.air("blk36", .8)
    ST = O.stars(800, 13, 60, 1.4)
    m = Mumu("stone", .55)
    z = R.ziad((-1.35, 2.7, -.25), .5)
    lp = K.light("SPOT", (-1.0, 1.4, 1.6), 900, (1, .82, .46), .05, (.7, 3.6, 1.2), angle=22, blend=.4)
    lp.visible_glossy = False
    key(.55, (-1.2, 2.6, 1.))
    G_ = K.empty("tch", (0, 0, 0))
    cyl(R.IRON(), G_, (0, 0, 0), .035, .22, (0, PI / 2, 0))
    cyl(glow("q_tch", (1, .80, .40), 6), G_, (.13, 0, 0), .045, .05, (0, PI / 2, 0))

    def anim(t, lt, u):
        ST(t)
        m.set((.75, 3.6, 1.15 + .05 * math.sin(t)), .55 * t, 1.)
        a = .30 * math.sin(2.4 * t)
        lp.location = (-.75, 2.42, 1.32)
        d = Vector((.75 + 1.3 * a, 3.6, 1.15 + .4 * a)) - lp.location
        lp.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        G_.location, G_.rotation_euler = (-.83, 2.38, 1.31), (0, -.05, .65 + a * .5)
        zi(T, t, z, (.52, -.30, 1.56, .3, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.45, brows=.5, blink=lt - 1.)
        dolly(u, (-.35, -.9, 1.05), (.45, -.85, 1.35), (-.05, 3, 1.1), (.25, 3, 1.15), 23, (.05, -.05))
        return {}
    return anim


def s_every(S, T):
    """Every comet has a tail! Burghi stands with a comet on a string: a small ice ball with a long tail of light like the train of a dress; it wags."""
    P.air("nit36", 1.1)
    road("nit36")
    key(1.1)
    b = R.burghi()
    c = ball(K.pbr("q_ice", (.42, .62, .55), .25, bump=.8, bscale=12, coat=1.), None, (0, 0, 0), (.13, .12, .12))
    n = 900
    r = np.random.default_rng(6).random((n, 4))
    D = W.Dots(n, (.70, 1, .72), 1.5, "ctl")
    st = K.tube("cst", [(0, 0, 0)] * 5, .006, R.SAFF(), None)
    lp = K.light("POINT", (0, 0, 0), 18, (.75, 1, .80), .15)
    lp.visible_glossy = False

    def anim(t, lt, u):
        p = Vector((-.10 + .05 * math.sin(2 * t), 2.05, 1.62 + .05 * math.sin(3 * t)))
        c.location, c.rotation_euler = p, (t, .5 * t, 0)
        lp.location = p + Vector((0, -.3, 0))
        q = r[:, 0] ** 1.4
        w = .04 + .30 * q
        an = 2 * PI * r[:, 1]
        D.set(np.stack([p.x - 1.7 * q, p.y + .35 * q + w * r[:, 2] * np.cos(an), p.z + .10 * q + w * r[:, 2] * np.sin(an) + .30 * q * np.sin(6 * t - 4 * q)], -1), (.004 + .011 * r[:, 3]) * (1.05 - q))
        h = Vector((.33, 1.88, .92))
        A.pts(st, [h.lerp(p, s) - Vector((0, 0, .10 * math.sin(PI * s))) for s in np.linspace(0, 1, 5)])
        bu(T, t, lt, b, .50, 2.25, .22, z=.02, look=(-.7, .6), wide=1.0, brow=.9, tilt=.06 * math.sin(4 * t), arms=(1.75, .8 + .4 * math.sin(8 * t)), blink=lt - 1.2)
        dolly(u, (.35, -.55, 1.05), (-.20, -.65, 1.25), (-.10, 2.3, 1.10), (-.10, 2.3, 1.18), 22, (-.05, .04))
        return {}
    return anim


def s_asteroid(S, T):
    """It has none: so they wrote: asteroid. Close over the form: a brush of eraser takes the green word away in crumbs, a second stamp comes down like a hammer."""
    den(1.1, False)
    R.desk((0, 2.5, 0), 2.6, 1.5, .74)
    F_ = form(1.5, 1.05)
    F_.location = (0, 2.4, .757)
    a, q = lay("s36_comet.png", .84, .40, F_), lay("s36_aster.png", .84, .40, F_, .007)
    ru = box(K.pbr("q_rub", (.62, .22, .07), .8, bump=.3, bscale=40), None, (0, 0, 0), (.22, .13, .10), bevel=.03)
    s = stamp(1.1, (.03, .24, .18))
    r = np.random.default_rng(7).random((90, 4))
    CR = [ball(K.pbr("q_rub", (.62, .22, .07), .8), None, (0, 0, -60), (.008 + .010 * r[i, 0], .005, .004)) for i in range(90)]
    cv = box(R.CREAM(), F_, (0, -.14, .0052), (.90, .44, .001), bevel=0)

    def anim(t, lt, u):
        k = seg(u, .06, .46)
        x = lerp(-.52, .52, k)
        ru.location = (x if k < 1 else 2.2, 2.26 + .15 * math.sin(26 * t), .835)
        ru.rotation_euler = (0, .1, .5)
        cv.scale.x = .45 * k
        cv.location.x = -.45 + .45 * k
        cv.location.z = .0064 if k > .01 else -.05
        for i, o in enumerate(CR):
            w = seg(k, r[i, 1], r[i, 1] + .05)
            o.location = (lerp(-.5, .5, r[i, 1]) + .10 * (r[i, 2] - .5), 2.02 + .10 * r[i, 3] + .1 * (1 - w), .772) if w > 0 else (0, 0, -60)
        d = seg(u, .66, .70)
        s.location = (0, 2.26, lerp(1.75, .77, d ** 2) + 1.0 * ease(seg(u, .80, .95)))
        q.location.z = .0078 if u > .70 else -.05
        sx, sz = M.shock(t, .03 * d * (1 - seg(u, .70, .82)))
        dolly(u, (-.35, .75 + sx, 1.70), (.20, 1.02 + sx, 1.92), (-.05, 2.35, .78 + sz), (.02, 2.28, .78 + sz), 25, (.08, -.05))
        a.location.z = .006
        return {}
    return anim


def s_wall(S, T):
    """Another stamp! have we finished? Burghi carries a tower of stamps in his arms, higher than his cap; the tower leans left, right."""
    den(1.1)
    b = R.burghi()
    SS = [stamp(.36, ((.52, .14, .03), (.03, .24, .18), (.55, .33, .06))[i % 3]) for i in range(8)]

    def anim(t, lt, u):
        l_ = .16 * math.sin(2.6 * t) * (1 + .6 * u)
        for i, e in enumerate(SS):
            e.location = (.40 + l_ * (.10 * i + .035 * i * i * .35), 1.80, .72 + .215 * i)
            e.rotation_euler = (0, l_ * (.35 + .10 * i), .5 * i)
        bu(T, t, lt, b, .0, 2.2, .10, z=.02 + .02 * abs(math.sin(5 * t)), look=(.8, .6), wide=1.1, brow=-.7, tilt=-.8 * l_, arms=(.9, 1.5), blink=lt - 1.)
        dolly(u, (-.65, -.45, 1.15), (.30, -.65, 1.30), (0, 2.4, 1.18), (0, 2.4, 1.28), 22, (.04, -.04))
        return {}
    return anim


def s_page(S, T):
    """They opened a new page: a book as large as a door on the floor; Ziad lifts one great cream leaf by its corner, it goes over in a high bow: under it an empty page that shines."""
    den(1., False)
    z = R.ziad((-1.05, 2.9, 0), .55)
    box(K.pbr("q_cov", (.33, .10, .025), .5, coat=.5, bump=.3, bscale=30), None, (.35, 3.0, .03), (3.1, 1.9, .06), bevel=.02)
    for s in (-1, 1):
        box(R.CREAM(), None, (.35 + s * .74, 3.0, .10), (1.44, 1.72, .09), bevel=.01)
    n = 40
    lf = K.mesh("lef", np.zeros((n * 2, 3)), OK.grid(2, n), K.pbr("q_lef", (.80, .70, .50), .8, sss=.25), None)
    lf.modifiers.new("t", "SOLIDIFY").thickness = .006
    gl = box(glow("q_pgl", (1, .84, .50), .55), None, (.35 + .74, 3.0, .148), (1.30, 1.56, .002), bevel=0)
    lp = K.light("AREA", (1.1, 3.0, .35), 0, (1, .82, .50), 1.1, (1.1, 3.0, 5))
    lp.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .18, .78))
        a0 = PI * k
        s = np.linspace(0, 1, n)
        bend = 1.1 * math.sin(PI * k)
        an = a0 + bend * (s - .5) * (1 if k < 1 else 0)
        x = np.cumsum(np.cos(an)) / n * 1.40
        zz = np.cumsum(np.sin(an)) / n * 1.40
        A.put(lf, np.stack([np.stack([.36 + x, np.full(n, 3.0 + d), .155 + np.maximum(0, zz)], -1) for d in (-.84, .84)], 1).reshape(-1, 3))
        gl.location.z = .148 if k > .03 else -.1
        lp.data.energy = 60 * k
        zi(T, t, z, (.60, -.25, 1.05 + .5 * math.sin(PI * k), .3, .1), (-.40, -.22, 1.05, .9, 0), 1, yaw=.45, pitch=.16 - .15 * k, brows=.7, blink=lt - 1.1)
        dolly(u, (-.75, -.35, 1.45), (.35, -.85, 1.95), (.15, 3, .75), (.25, 3, .75), 22, (-.05, .04))
        return {}
    return anim


def s_whole(S, T):
    """A whole page for it alone?! Burghi, tiny, stands in the middle of the enormous white page and calls: hello? he measures it with steps."""
    P.air("blk36", .9)
    box(R.CREAM(), None, (0, 6, -.05), (16, 18, .1))
    k = K.pbr("q_ruld", (.42, .13, .03), .8)
    box(k, None, (-4.6, 6, .002), (.05, 18, .004), bevel=0)
    K.light("AREA", (-3, 0, 5), 380, (1, .86, .58), 1.6, (0, 4, 0)).visible_glossy = False
    K.light("AREA", (4, 6, 4), 160, (.5, 1, .85), 1.6, (0, 4, 0)).visible_glossy = False
    b = R.burghi()

    def anim(t, lt, u):
        x = lerp(-1.6, 1.3, u)
        bu(T, t, lt, b, x, 4.6, .55 + .35 * math.sin(2 * t), z=.02 + .10 * abs(math.sin(6 * t)), look=(.6 * math.sin(2 * t), .5), wide=.9, brow=.8, arms=(1.2 + .8 * math.sin(6 * t), 1.2 - .8 * math.sin(6 * t)), blink=lt - .8)
        dolly(u, (-.8, -.9, 2.5), (.5, -2.0, 4.2), (-.5, 4.6, .55), (.1, 5.2, .35), 23, (.05, -.05))
        return {}
    return anim


def s_one(S, T):
    """Its number is one: a figure one of brass as tall as a man is let down on the page by two ropes; when it stands, the stone rolls slowly past behind it, and all the little stars nod."""
    P.air("blk36", 1.)
    ST = O.stars(700, 15, 60, 1.4, up=True)
    box(R.CREAM(), None, (0, 5, -.05), (14, 16, .1))
    key(1.2, (0, 2.6, 1.))
    z = R.ziad((-1.05, 2.8, 0), .45)
    N_ = K.empty("one", (0, 0, 0))
    box(R.GOLD(), N_, (0, 0, 0), (.24, .22, 1.48), bevel=.02)
    box(R.GOLD(), N_, (-.17, 0, .53), (.22, .22, .52), bevel=.02).rotation_euler = (0, .72, 0)
    box(R.GOLD(), N_, (0, 0, -.68), (.72, .24, .13), bevel=.02)
    RP = [K.tube("rp1", [(x, 3.2, 1.5), (x, 3.2, 8)], .012, R.TERRA(), None) for x in (.42, .60)]
    m = Mumu("stone", .42)

    def anim(t, lt, u):
        ST(t)
        k = seg(u, .04, .34)
        q = max(0, lt - 0)
        z0 = lerp(2.6, .74, ease(k)) + (.05 * abs(math.sin(9 * t)) * math.exp(-5 * max(0, u - .34) * 6) if k >= 1 else 0)
        N_.location = (.52, 3.2, z0)
        N_.rotation_euler.z = .25 * math.sin(2.2 * q) * (1 - k)
        for o in RP:
            o.location.z = (z0 - .74) if u < .5 else 6 * seg(u, .5, .7)
        m.set((lerp(3.4, .9, ease(seg(u, .2, 1.))), 6.0, 1.9), .6 * t, 1.)
        zi(T, t, z, (.55, -.26, 1.42, .3, .1), (-.40, -.24, 1.1, .7, .1), ease(seg(u, .1, .3)), yaw=.38, pitch=-.04, brows=.8, blink=lt - 1.)
        dolly(u, (.55, -.75, .75), (-.25, -.95, 1.15), (.05, 3, 1.05), (.10, 3.2, 1.15), 22, (.05, -.05))
        return {}
    return anim


def s_name(S, T):
    """What did they call it? Burghi with a pen as long as himself over the first line, tongue... whistle in the mouth, ready."""
    den(1.1)
    R.desk((0, 2.1, 0), 2.0, .8, .60)
    b = R.burghi()
    pn = K.empty("pen", (0, 0, 0))
    cyl(K.pbr("q_pn", (.03, .24, .18), .3, coat=.8), pn, (0, 0, .50), .035, .80)
    V.lathe("pnb", [(0, 0), (.010, .03), (.034, .12), (.035, .14)], R.GOLD(), pn, n=30)
    box(R.CREAM(), None, (.05, 2.0, .612), (.9, .55, .006), bevel=.001)

    def anim(t, lt, u):
        pn.location = (.33 + .015 * math.sin(9 * t), 1.95, .62 + .02 * abs(math.sin(5 * t)))
        pn.rotation_euler = (-.15, .32 + .05 * math.sin(5 * t), 0)
        bu(T, t, lt, b, -.05, 2.75, .05, z=.22, look=(.7 * math.sin(1.7 * t), .3), wide=.9, brow=.9, tilt=.10, arms=(1.3, 1.65), blink=lt - .7)
        dolly(u, (-.45, .05, 1.35), (.35, .25, 1.35), (.05, 2.5, 1.02), (.05, 2.5, 1.05), 24, (-.05, .05))
        return {}
    return anim


def s_messenger(S, T):
    """A messenger who came from far away, before all others: a calm night sea; on the horizon under a honey star a small boat with a sail and one lamp comes towards the beach, palm trees bow, the stone hangs where the star was."""
    P.air("nit36", 1.25)
    ST = O.stars(900, 16, 70, 1.5, up=True)
    n = 160
    xs, ys = np.meshgrid(np.linspace(-30, 30, n), np.linspace(4.2, 60, n))
    se = K.mesh("sea", np.stack([xs, ys, 0 * xs], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("q_sea", (.006, .10, .11), .10, bump=.3, bscale=8, coat=1.))
    a, b_ = np.meshgrid(np.linspace(-14, 14, 120), np.linspace(-3, 6.5, 80))
    K.mesh("bch", np.stack([a, b_, .16 - .055 * np.maximum(0, b_ - 1.5) + .03 * CO.noise(a, b_, 3)], -1).reshape(-1, 3), OK.grid(120, 80), K.pbr("q_bch", (.42, .30, .14), .95, bump=.5, bscale=60))
    pt, pl = K.pbr("q_plt", (.20, .11, .05), .9, bump=.9, bscale=30), K.pbr("q_pll", (.035, .16, .055), .6, sss=.1)
    PM = []
    for x, y, h, l_ in ((-1.75, 3.6, 2.5, .5), (-2.4, 4.4, 2.1, .3), (1.95, 4.2, 2.3, -.45)):
        E = K.empty("plm", (x, y, 0))
        K.tube("plm", [(0, 0, 0), (l_ * .2, 0, h * .4), (l_ * .55, 0, h * .75), (l_, 0, h)], .055, pt, E, [1.4, 1, .9, .8])
        for i in range(11):
            an = 2 * PI * i / 11
            c, s = math.cos(an), math.sin(an)
            lf = K.tube("plf", [(l_, 0, h), (l_ + .45 * c, .45 * s, h + .22), (l_ + .85 * c, .85 * s, h + .02), (l_ + 1.08 * c, 1.08 * s, h - .38)], .075, pl, E, [.4, 1.2, 1, .1])
            lf.data.bevel_depth, lf.scale = .06, (1, 1, 1)
        PM.append(E)
    B_ = K.empty("cno", (0, 0, 0))
    K.tube("cno", [(-.75, 0, .22), (-.4, 0, .04), (0, 0, 0), (.4, 0, .04), (.75, 0, .24)], .10, O.WOOD(1), B_, [.3, 1, 1.15, 1, .3])
    K.tube("cno", [(-.55, .55, .02), (0, .55, -.02), (.55, .55, .04)], .045, O.WOOD(1), B_, [.4, 1, .4])
    for x in (-.25, .25):
        K.tube("cno", [(x, 0, .10), (x, .28, .16), (x, .55, .03)], .014, O.WOOD(0), B_)
    K.mesh("csl", [(0, .02, .15), (.02, .02, 1.65), (-.62, .02, 1.45), (-.42, .02, .75)], [(0, 1, 2, 3)], K.pbr("q_csl", (.66, .36, .10), .9, sss=.3), B_).modifiers.new("t", "SOLIDIFY").thickness = .01
    B_.scale = (1.5,) * 3
    ball(glow("q_lmp", (1, .60, .16), 7), B_, (.45, 0, .30), (.05,) * 3)
    lp = K.light("POINT", (.45, -.15, .45), 60, (1, .62, .24), .1, parent=B_)
    lp.visible_glossy = False
    s = ball(glow("q_far", (1, .80, .40), 5), None, (.9, 40, 9.5), (.30,) * 3)
    K.light("AREA", (-3, -2, 4), 200, (.75, 1, .85), 1.5, (0, 4, .5)).visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        A.put(se, np.stack([xs, ys, -.10 + .05 * np.sin(1.1 * xs + .5 * ys + 1.3 * t) + .04 * np.sin(1.9 * ys - 1.7 * t)], -1).reshape(-1, 3))
        k = ease(u * .5 + .5 * u)
        B_.location = (lerp(1.3, .15, k), lerp(17, 8.4, k), .03 + .05 * math.sin(1.8 * t))
        B_.rotation_euler = (.04 * math.sin(1.3 * t), .05 * math.sin(1.8 * t), .35)
        for i, e in enumerate(PM):
            e.rotation_euler = (0, .035 * math.sin(1.1 * t + i), 0)
        s.scale = (.30 * (1 + .12 * math.sin(5 * t)),) * 3
        dolly(u, (-.5, -1.5, 1.05), (.25, -.6, 1.15), (.1, 8, 1.9), (.1, 8, 1.75), 22, (.04, -.03))
        return {}
    return anim


def s_mumu(S, T):
    """Omu... mumu... I will call it Mumu! Burghi holds the finished sheet up beside his cheek: one word in brick letters, big and crooked; he is proud."""
    den(1.2)
    b = R.burghi()
    E = OK.sign("s36_mumu.png", .92, .56, None, (0, 0, 0), O.WOOD(1))

    def anim(t, lt, u):
        k = ease(seg(u, .42, .58))
        E.location = (.42, 1.72, lerp(.10, .90, k) + .02 * math.sin(4 * t))
        E.rotation_euler = (0, .10 * math.sin(2.6 * t) + .08, 0)
        bu(T, t, lt, b, -.38, 2.1, .10, z=.02 + .04 * abs(math.sin(5 * t)) * k, look=(.5 * k, .1), wide=.8 + .4 * k, brow=1., tilt=.12 * math.sin(3 * t), arms=(1.2 + .5 * k, 1.25 + .4 * k), blink=lt - 1.2)
        dolly(u, (-.35, -.35, 1.05), (.15, -.15, 1.15), (.02, 2, .98), (.08, 2, 1.0), 23, (.05, -.05))
        return {}
    return anim
