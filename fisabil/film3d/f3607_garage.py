"""FILM 36, scene 7: it sped up in front of the police.

Lines: 0 Z and now we have something stranger | 1 B did it steal my whistle?! | 2 Z they worked out its way out... and found it a little faster than it should be | 3 B sped up before the police?! second fine! | 4 Z something pushed it! a light push that never stops | 5 B has it an engine? | 6 Z comets do have an engine! their gas comes out and pushes them | 7 B so you found its gas! | 8 Z they searched and found no gas, no dust, no tail | 9 B then who pushes Mumu?!"""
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
SOURCES = [(2, 2, "Wikipedia"), (4, 4, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lift)), dict(t0=w(1) - .3, f=live(s_whistle)), dict(t0=w(2) - .3, f=live(s_ahead)), dict(t0=w(3) - .3, f=live(s_second)),
            dict(t0=w(4) - .3, f=live(s_push)), dict(t0=w(5) - .3, f=live(s_bonnet)), dict(t0=w(6) - .3, f=live(s_comet)), dict(t0=w(7) - .3, f=live(s_sniff)),
            dict(t0=w(8) - .3, f=live(s_search)), dict(t0=w(9) - .3, f=live(s_who))]


def garage(k=1.):
    """A garage under the road at night: a rust wall with hanging tools, a concrete floor, a work lamp."""
    P.air("blk36", .7)
    box(R.asphalt(), None, (0, 3, -.03), (12, 12, .06))
    box(K.pbr("q_gaw", (.26, .080, .025), .85, bump=.35, bscale=9, col2=(.18, .055, .02), cscale=1.5), None, (0, 4.6, 2), (12, .1, 4.4))
    r = random.Random(8)
    st, br = R.IRON(), R.GOLD()
    for i in range(22):
        x, z = -3.6 + .345 * i, 1.75 + .30 * (i % 2)
        cyl(br, None, (x, 4.5, z + .02), .012, .08, (PI / 2, 0, 0))
        h = r.uniform(.25, .5)
        E = K.empty("tl", (x, 4.48, z))
        E.rotation_euler = (0, r.uniform(-.06, .06), 0)
        m = br if i % 3 == 0 else st
        box(m, E, (0, 0, -h / 2), (.028, .02, h), bevel=.005)
        ring(m, E, (0, 0, -h), .035, .012, (PI / 2, 0, 0)) if i % 2 else box(m, E, (0, 0, -h), (.10, .03, .045), bevel=.008)
    K.light("AREA", (-2.4, -1.2, 2.9), 95 * k, (1, .82, .52), 1., (0, 2.4, 1.)).visible_glossy = False
    K.light("AREA", (2.8, .8, 2.4), 50 * k, (.45, 1, .82), 1., (0, 2.8, 1.2)).visible_glossy = False
    K.light("SPOT", (0, 3.6, 3.4), 160 * k, (1, .74, .38), .1, (0, 4.5, 1.2), angle=95, blend=.6).visible_glossy = False


def s_lift(S, T):
    """Something stranger: a car lift hisses upwards, on it not a car but the long stone; Ziad under it with a lamp."""
    garage()
    m = Mumu("cigar", .85)
    jd = K.pbr("q_jl", (.03, .22, .16), .4, coat=.6)
    for x in (-.35, 1.35):
        box(jd, None, (x, 3.35, 1.05), (.10, .14, 2.1), bevel=.01)
    AR = K.empty("lft", (0, 0, 0))
    for x in (-.15, 1.15):
        box(R.IRON(), AR, (x, 3.1, 0), (.42, .10, .06), bevel=.01)
        box(jd, AR, (x + (-.2 if x < .5 else .2), 3.3, 0), (.14, .36, .16), bevel=.01)
    z = R.ziad((-1.05, 2.75, 0), .5)
    G_ = K.empty("tch", (0, 0, 0))
    cyl(R.GOLD(), G_, (0, 0, 0), .03, .18, (0, PI / 2, 0))
    ball(glow("q_tch", (1, .80, .40), 6), G_, (.10, 0, 0), (.03, .04, .04))
    lp = K.light("SPOT", (-.5, 2.3, 1.3), 170, (1, .80, .44), .04, (.5, 3, 1.6), angle=50, blend=.5)
    lp.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .02, .60))
        h = lerp(.55, 1.42, k)
        AR.location.z = h
        m.E.location, m.E.rotation_euler = (.5, 3.05, h + .14), (.05 * math.sin(t), 0, .06)
        G_.location, G_.rotation_euler = (-.49, 2.42, 1.34), (0, -.3, .45)
        lp.location = (-.40, 2.46, 1.38)
        lp.rotation_euler = (Vector((.5 + .5 * math.sin(1.4 * t), 3.05, h)) - lp.location).to_track_quat("-Z", "Y").to_euler()
        zi(T, t, z, (.55, -.30, 1.32, .4, .1), (-.38, -.22, 1.05, .9, 0), 1, yaw=.42, pitch=-.06, brows=.5, blink=lt - 1.2)
        dolly(u, (.35, -.85, .85), (-.35, -.80, 1.15), (.0, 3, 1.05), (.0, 3, 1.15), 22, (.05, -.05))
        return {}
    return anim


def s_whistle(S, T):
    """Did it steal my whistle?! he pats his belt, his cap, looks under his wheel; the whistle is in his mouth all the time."""
    garage()
    b = R.burghi()

    def anim(t, lt, u):
        n = lt * 1.5
        s = 1 if int(n) % 2 else -1
        q = math.sin(PI * (n % 1))
        bu(T, t, lt, b, .0, 2.15, .30 * s * q, z=.02 + .04 * q, look=(.8 * s, -.7 * q), wide=1.3, brow=-.8, tilt=.14 * s * q, nod=.12 * q, arms=(.5 + 2.0 * q * (s > 0), .5 + 2.0 * q * (s < 0)), blink=9)
        dolly(u, (-.40, -.30, .95), (.35, -.40, 1.15), (0, 2.2, 1.05), (0, 2.2, 1.08), 23, (.06, -.05))
        return {}
    return anim


def s_ahead(S, T):
    """They worked out its way out: from the lamp a dotted road leads away with a ghost of light that keeps to the plan; the real one is a little further ahead, the gap grows slowly."""
    P.air("nit36", .9)
    ST = O.stars(700, 24, 60, 1.2, up=True)
    road("nit36")
    Q = Round((-1.6, 5.4, .02), .62, 420)
    n = 90
    D = W.Dots(n, (.55, 1, .66), 2.2, "way")
    m = Mumu("cigar", .34)
    gh = Mumu("cigar", .34, seed=5)
    gm = glow("q_gho", (.35, 1, .62), .9)
    for o in bpy.data.objects:
        q = o
        while q.parent:
            q = q.parent
        if q == gh.E and o.type == "MESH":
            o.data.materials.clear()
            o.data.materials.append(gm)
    key(.9, (1, 3, .8))

    def way(s):
        return Vector((-1.6 + 3.5 * s, 5.0 - 3.0 * s + .5 * math.sin(2.6 * s), .55 + .62 * s))
    PW = np.array([way(s) for s in np.linspace(.12, 1.25, n)])

    def anim(t, lt, u):
        ST(t)
        Q.set(t)
        D.set(PW, .011 * (np.linspace(0, 1, n) < 1.4 * seg(u, .0, .3)))
        s = lerp(.22, .60, u)
        a = way(s)
        c = way(s + .02 + .24 * ease(seg(u, .25, 1.)))
        d = (way(s + .05) - a).to_track_quat("X", "Z").to_euler()
        gh.E.location, gh.E.rotation_euler = a, d
        m.E.location, m.E.rotation_euler = c + Vector((0, 0, .002)), (1.3 * lt, d[1], d[2])
        dolly(u, (.15, -.65, 1.55), (.85, -.55, 1.35), (.05, 4, .85), (.50, 3.6, .90), 22, (.05, -.05))
        return {}
    return anim


def s_second(S, T):
    """Sped up in front of the police?! his cap light goes round, he writes the second fine: the ticket shoots out of the book in a long wave, past the camera."""
    road()
    key(1.05)
    b = R.burghi()
    tk = R.Ticket()
    SR = R.Siren(None, (.95, 3.2, .5), 1.2, 60)
    box(R.IRON(), None, (.95, 3.2, .25), (.10, .10, .5))
    SL = R.Siren(None, (-1.05, 3.4, .5), 1.2, 60)
    box(R.IRON(), None, (-1.05, 3.4, .25), (.10, .10, .5))

    def anim(t, lt, u):
        SR.set(t)
        SL.set(t + .3)
        k = ease(seg(u, .20, .95))
        tk.set(.25 + 2.0 * k, (.26, 1.90, .92), None, .10, .25)
        bu(T, t, lt, b, -.12, 2.3, .10, z=.02 + .06 * abs(math.sin(7 * t)), look=(.3, .1), wide=1.4, brow=-1., tilt=.08 * math.sin(7 * t), arms=(1.6 + .5 * math.sin(11 * t), 1.45 + .3 * math.sin(15 * t)), blink=9)
        dolly(u, (.45, -.75, 1.15), (-.35, -.65, 1.0), (0, 2.4, 1.05), (0, 2.4, 1.05), 22, (-.06, .06))
        return {}
    return anim


def s_push(S, T):
    """A light push that never stops: Ziad blows on a feather... no: one finger behind a big iron ball on ice: at first it hardly moves, then it runs away from him."""
    P.air("nit36", 1.)
    ST = O.stars(500, 25, 60, 1.1, up=True)
    box(K.pbr("q_icf", (.030, .13, .13), .07, bump=.12, bscale=2, coat=1.), None, (0, 8, -.05), (40, 30, .1))
    key(1.15, (0, 2.8, .9))
    z = R.ziad((-.9, 2.9, 0), 1.0)
    bl = ball(R.IRON(), None, (0, 0, 0), (.52,) * 3)
    for i in range(3):
        ring(R.GOLD(), bl, (0, 0, 0), 1.01, .03, (PI / 2 * (i == 1), PI / 2 * (i == 2), 0))
    lp = K.light("AREA", (2.5, 1., 2.6), 90, (1, .66, .30), .8, (0, 2.9, .6))
    lp.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        k = u ** 2.6
        x = -.02 + 2.9 * k
        bl.location = (x, 2.72, .53)
        bl.rotation_euler = (0, x / .52, 0)
        w = lerp(-.98, .10, min(1, ease(seg(u, .0, 1.)) * .9))
        z.location.x = w - .02
        zi(T, t, z, (.42, -.42, .98, .1, .2), (-.34, -.22, 1.02, .9, 0), 1, yaw=.25, pitch=.12, lean=.05, brows=.7, blink=lt - 1.2)
        dolly(u, (-.25, -1.0, .75), (.45, -1.0, .95), (-.2, 2.8, .92), (.5, 2.8, .92), 22, (.04, -.05))
        return {}
    return anim


def s_bonnet(S, T):
    """Has it an engine? Burghi lies half inside a hatch he has unscrewed in the side of the stone; only the wheel is out, spanners fly; there is nothing inside but dark."""
    garage()
    m = Mumu("cigar", 1.25)
    m.E.location, m.E.rotation_euler = (.15, 3.0, 1.05), (.2, 0, .04)
    ring(R.GOLD(), None, (.45, 2.64, 1.05), .25, .035, (PI / 2, 0, 0))
    cyl(K.pbr("q_hol", (.004, .006, .006), 1.), None, (.45, 2.66, 1.05), .24, .06, (PI / 2, 0, 0))
    for x in (-.8, 1.1):
        box(O.WOOD(1), None, (x, 3.0, .32), (.16, .5, .64), bevel=.02)
    b = R.burghi()
    r = random.Random(5)
    SP = []
    for i in range(7):
        E = K.empty("spn", (0, 0, -60))
        box(R.GOLD() if i % 2 else R.IRON(), E, (0, 0, 0), (.20, .03, .022), bevel=.005)
        ring(R.IRON(), E, (.11, 0, 0), .035, .012)
        SP.append((E, r.uniform(-1.4, .1), r.uniform(.9, 1.7), r.random()))

    def anim(t, lt, u):
        for i, (E, vx, h, ph) in enumerate(SP):
            q = (lt * .75 + ph) % 1
            E.location = (.10 + vx * q, 2.3 - .5 * q, 1.1 + 4 * h * q * (1 - q) * .75 - .95 * q)
            E.rotation_euler = (3 * lt + i, 9 * lt, i)
        bu(T, t, lt, b, .10, 2.25, .55, z=.03 + .04 * abs(math.sin(6 * t)), look=(.9, .0), wide=.9, brow=.8 * math.sin(4 * t), tilt=.12 * math.sin(6 * t), nod=.05, yaw=.35, arms=(.9 + .6 * math.sin(9 * t), 1.6 + .5 * math.sin(12 * t)), blink=lt - .9)
        dolly(u, (-.85, -.75, 1.25), (-.10, -.75, 1.15), (.0, 2.7, .95), (.15, 2.7, .97), 22, (.05, -.05))
        return {}
    return anim


def s_comet(S, T):
    """Comets do have an engine: a comet of ice with vents: jets of gas hiss out on the sunny side, each push drives it round and forward; from the jets grows the tail."""
    P.air("blk36", .9)
    ST = O.stars(900, 26, 60, 1.3)
    E = K.empty("cmt", (0, 0, 0))
    ico = K.prim("ico_sphere", "cmt", K.pbr("q_cmi", (.20, .23, .17), .8, bump=1.1, bscale=7, col2=(.38, .42, .30), cscale=2.5, coat=.3), E, subdivisions=5)
    V_ = np.array([v.co[:] for v in ico.data.vertices])
    V_ *= (.55 * (1 + .30 * CO.noise(V_[:, 0] * 1.6 + V_[:, 2], V_[:, 1] * 1.6 - V_[:, 2], 5)))[:, None]
    A.put(ico, V_ * np.array([1.25, .95, .9]))
    n = 2600
    r = np.random.default_rng(5).random((n, 5))
    D = W.Dots(n, (.72, 1, .70), 1.5, "jet")
    DR = np.array([(-.75, -.55, .40), (-.85, -.25, -.40), (-.55, -.70, -.15), (-.70, .10, .70), (-.9, -.35, .10)])
    DR /= np.linalg.norm(DR, axis=1)[:, None]
    w = (r[:, 0] * 5).astype(int)
    K.light("AREA", (-3.4, .2, 2.2), 420, (1, .76, .42), .8, (.2, 3.4, 1.2)).visible_glossy = False
    gl = K.light("POINT", (-.7, 2.6, 1.3), 24, (.70, 1, .72), .3)
    gl.visible_glossy = False

    def anim(t, lt, u):
        ST(t)
        c = np.array((lerp(-.25, .55, u), 3.5, 1.22 + .05 * math.sin(2 * t)))
        E.location, E.rotation_euler = c, (.35 * lt, .2 * lt, 0)
        q = (r[:, 1] + .55 * lt) % 1
        d = DR[w]
        sp = r[:, 2:5] - .5
        p = c + d * (.52 + .62 * np.sqrt(q))[:, None] + sp * (.08 + .55 * q)[:, None]
        p[:, 0] += 2.9 * q ** 2.6
        p[:, 1] += .5 * q ** 2
        D.set(p, (.004 + .009 * r[:, 4]) * (1 - q) ** .5)
        gl.location = (c[0] - .75, 2.7, 1.35)
        dolly(u, (-.55, -.45, 1.05), (.45, -.65, 1.35), (.05, 3.4, 1.18), (.45, 3.4, 1.20), 22, (.05, -.06))
        return {}
    return anim


def s_sniff(S, T):
    """So you found its gas! Burghi with a butterfly net and three jars runs after a smell; jars are full of nothing, he labels them all the same."""
    garage()
    b = R.burghi()
    R.desk((.0, 3.6, 0), 2.6, .5, .55)
    for i in range(6):
        V.lathe("jr", [(0, 0), (.09, 0), (.095, .02), (.095, .20), (.07, .24), (.075, .26)], K.pbr("q_jar", (.10, .30, .22), .06, alpha=.28, coat=1.), None, n=44).location = (-1.0 + .4 * i, 3.5, .56)
        cyl(R.GOLD(), None, (-1.0 + .4 * i, 3.5, .83), .08, .03)
    N_ = K.empty("net", (0, 0, 0))
    K.tube("net", [(0, 0, -.55), (0, 0, .35)], .014, O.WOOD(1), N_)
    ring(R.GOLD(), N_, (0, 0, .55), .20, .012, (PI / 2, 0, 0))
    nt = V.lathe("net", [(.20, 0), (.17, .16), (.09, .30), (0, .34)], K.pbr("q_net", (.62, .52, .26), .9, alpha=.35), N_, n=40)
    nt.location, nt.rotation_euler = (0, 0, .55), (-PI / 2, 0, 0)

    def anim(t, lt, u):
        x = lerp(-1.1, .9, ease(u))
        sw = math.sin(5.2 * t)
        N_.location = (x + .30, 2.05, 1.05)
        N_.rotation_euler = (.2, .55 * sw + .25, .3)
        bu(T, t, lt, b, x, 2.35, .45, z=.02 + .07 * abs(math.sin(6 * t)), look=(.8, .6 * sw), wide=1.1, brow=.9, tilt=.10 * sw, arms=(.9, 1.7 + .4 * sw), blink=lt - 1.4)
        dolly(u, (-.65, -.85, 1.05), (.45, -.80, 1.20), (-.45, 2.6, 1.10), (.45, 2.6, 1.12), 22, (.05, -.05))
        return {}
    return anim


def s_search(S, T):
    """No gas, no dust, no tail: a sheet of light goes over the stone from end to end like the light of a scanner; three brass scales beside it with pointers: none of them moves."""
    garage(.55)
    m = Mumu("cigar", 1.0)
    ln = box(glow("q_scn", (.45, 1, .62), 5), None, (0, 0, 0), (.012, .9, .012), bevel=0)
    lp = K.light("AREA", (0, 2.8, 2.1), 120, (.50, 1, .66), .15, (0, 2.8, 1.))
    lp.visible_glossy = False
    z = R.ziad((-1.15, 3.35, 0), .6)
    GG = []
    for i, x in enumerate((-.25, .40, 1.05)):
        box(R.IRON(), None, (x, 2.2, .20), (.05, .05, .40))
        E = K.empty("gg", (x, 2.12, .52))
        cyl(R.GOLD(), E, (0, .02, 0), .20, .06, (PI / 2, 0, 0))
        cyl(R.CREAM(), E, (0, -.012, 0), .175, .02, (PI / 2, 0, 0))
        k_ = K.pbr("q_chr", (.018, .022, .020), .95)
        for a in np.linspace(-2.1, 2.1, 9):
            box(k_, E, (.145 * math.sin(a), -.024, .145 * math.cos(a)), (.008, .004, .026), bevel=0).rotation_euler = (0, a, 0)
        nd = K.empty("nd", (0, -.028, 0))
        nd.parent = E
        box(K.pbr("q_ndl", (.52, .12, .025), .5), nd, (0, 0, .055), (.012, .005, .14), bevel=0)
        GG.append(nd)

    def anim(t, lt, u):
        s = -math.cos(2 * PI * lt / 3.2)
        x = .42 + 1.05 * s
        ln.location = (x, 2.62, 1.86)
        lp.location = (x, 2.8, 1.95)
        m.E.location, m.E.rotation_euler = (.42, 3.0, 1.32), (.35 * t, 0, .03)
        for i, nd in enumerate(GG):
            nd.rotation_euler = (0, -2.1 + .03 * math.sin(7 * t + i), 0)
        zi(T, t, z, (.50, -.24, 1.42, .3, .1), (-.40, -.22, 1.05, .9, 0), 1, yaw=.45 - .15 * s, brows=-.1, blink=lt - 1.2)
        dolly(u, (-.35, -.65, 1.05), (.55, -.60, 1.25), (.0, 2.9, 1.02), (.15, 2.9, 1.0), 22, (.05, -.05))
        return {}
    return anim


def s_who(S, T):
    """Who pushes Mumu?! he goes round the hanging stone on his wheel, looks behind it, below it; behind the stone something seems to slip away each time: only his own shadow, huge on the wall."""
    garage(.45)
    m = Mumu("cigar", .8)
    b = R.burghi()
    lp = K.light("SPOT", (0, .55, .30), 420, (1, .78, .42), .03, (0, 4, 1.3), angle=95, blend=.4)
    lp.visible_glossy = False

    def anim(t, lt, u):
        m.E.location, m.E.rotation_euler = (.15, 3.1, 1.55), (.5 * t, .05 * math.sin(t), .15 * math.sin(.7 * t))
        a = 2.6 * math.sin(1.25 * lt)
        x = .85 * math.sin(a * .7)
        bu(T, t, lt, b, x, 2.35, .7 * math.cos(1.25 * lt), z=.02 + .04 * abs(math.sin(7 * t)), look=(.8 * math.cos(1.25 * lt), .7), wide=1.3, brow=-.4, tilt=.10 * math.sin(3 * t), arms=(1.4, 1.4), blink=lt - 1.1)
        dolly(u, (.55, -.75, .80), (-.45, -.85, 1.05), (.05, 2.8, 1.15), (.0, 2.8, 1.18), 22, (-.07, .06))
        return {}
    return anim
