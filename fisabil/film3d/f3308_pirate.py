"""FILM 33, scene 8: the pirate, a shadow theatre.

Lines: 0 B once upon a time, a dangerous pirate named Drake! | 1 B he came in the night, to steal the town, quietly | 2 Z then lightning flashed, everybody saw him! | 3 B what a scandal! | 4 Z a nice story. but it did not happen here! | 5 B what?! I sewed these clothes myself! | 6 Z the light in the story was burning ships, near another island | 7 B so my lighthouse is not famous? | 8 Z it is very famous! it is drawn on the flag of the state! | 9 B I am the keeper of a thing drawn on a flag!"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from m001_knock import cam, live
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, glow, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(4, 4, "Mental Floss"), (6, 6, "Wikipedia"), (8, 8, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_once)), dict(t0=w(1) - .3, f=live(s_creep)), dict(t0=w(2) - .3, f=live(s_flash)), dict(t0=w(3) - .3, f=live(s_scandal)),
            dict(t0=w(4) - .3, f=live(s_nothere)), dict(t0=w(5) - .3, f=live(s_sewed)), dict(t0=w(6) - .3, f=live(s_ships)), dict(t0=w(7) - .3, f=live(s_unknown)),
            dict(t0=w(8) - .3, f=live(s_flag)), dict(t0=g(8, .55), f=live(s_drawn)), dict(t0=w(9) - .3, f=live(s_proud))]


from club import curtain


def cut(name, pts, m, par=None, loc=(0, 0, 0)):
    """A flat figure cut out of card (points in x, z)."""
    o = K.mesh(name, [(x, 0, z) for x, z in pts], [tuple(range(len(pts)))], m, par)
    o.location = loc
    return o


def disc(name, r, m, par=None, loc=(0, 0, 0), sx=1., n=40, a0=0., a1=2 * PI):
    return cut(name, [(sx * r * math.cos(a0 + (a1 - a0) * i / n), r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n)], m, par, loc)


def stage(col=(1, .50, .12), e=1.5):
    """The theatre: a cloth lit from behind in a frame of driftwood, green curtains, oil lamps along the edge. Cloth: x -1.7..1.7, z .75..2.65, y 3.6."""
    e = .5 * e
    P.air("nit33", .9)
    U.planks(.2, 3.4, 5.4, z=0)
    m = glow("l_clo", col, e)
    box(m, None, (0, 3.64, 1.70), (3.4, .02, 1.9), bevel=0)
    for x in (-1.80, 1.80):
        box(O.WOOD(0), None, (x, 3.55, 1.45), (.20, .22, 2.9))
    box(O.WOOD(1), None, (0, 3.55, 2.78), (4.1, .24, .26))
    box(O.WOOD(1), None, (0, 3.55, .56), (4.1, .30, .40))
    g = K.pbr("l_cur", (.018, .11, .050), .75, col2=(.035, .17, .070), cscale=5)
    cl, cr = curtain(-1.72, 0, 3.42, 2.70, g, 2.2, 1, .10, .72), curtain(0, 1.72, 3.42, 2.70, g, 2.2, 2, .10, .72)
    for i in range(7):
        x = -1.35 + .45 * i
        V.lathe("oll", [(.055, 0), (.050, .03), (.030, .05), (0, .055)], U.GOLD(), None, n=30).location = (x, 3.30, .02)
        ball(glow("l_oll", (1, .55, .12), 7.), None, (x, 3.30, .105), (.016, .016, .034))
    a = K.light("AREA", (0, 2.7, .25), 26, (1, .62, .26), 1.6, (0, 3.6, 1.4))
    a.visible_glossy = False
    f = K.light("AREA", (0, 3.45, 1.7), 60, col, 1.6, (0, 0, 1.2))
    f.visible_glossy = False
    ink = mat("l_ink", (.012, .008, .004), .9)
    return dict(cl=cl, cr=cr, m=m, f=f, ink=ink)


def open_(d, k):
    """0 = shut, 1 = the curtains hang gathered at the sides."""
    for o, s in ((d["cl"], -1), (d["cr"], 1)):
        o.scale.x = lerp(1, .13, k)
        o.location.x = s * 1.72 * (1 - lerp(1, .13, k))


def sea_(d, y=3.56):
    """Three saw-tooth strips of card as waves, one behind the other."""
    R = []
    for j in range(3):
        p = [(-1.55, -.42)] + [(-1.55 + 3.1 * i / 90, .055 * math.sin(i * .9 + j) + .02 * math.sin(i * 2.1)) for i in range(91)] + [(1.55, -.42)]
        c = mat("l_wv%d" % j, ((.012, .008, .004), (.035, .018, .006), (.075, .035, .010))[j], .9)
        R.append(cut("wav", p, c, None, (0, y + .016 * j, .98 + .09 * j)))
    return R


def pirate(d, s=1., loc=(0, 0, 0)):
    """The shadow pirate: big hat with a feather, hooked nose, beard, coat, sword arm (returned) and two legs (returned)."""
    E = K.empty("pir", loc)
    E.scale = (s,) * 3
    m = d["ink"]
    cut("pco", [(-.10, .62), (-.17, .40), (-.24, .14), (-.05, .18), (.0, .12), (.06, .18), (.20, .14), (.14, .42), (.09, .62)], m, E)
    disc("phe", .085, m, E, (0, -.002, .70))
    cut("pno", [(.06, .74), (.165, .685), (.07, .67)], m, E, (0, -.004, 0))
    cut("pbe", [(-.05, .66), (.09, .665), (.10, .59), (.045, .53), (.02, .57), (-.02, .53)], m, E, (0, -.006, 0))
    cut("pha", [(-.22, .775), (-.13, .755), (.12, .755), (.23, .785), (.15, .86), (.05, .90), (-.06, .895), (-.15, .85)], m, E, (0, -.008, 0))
    cut("pfe", [(-.10, .86), (-.21, .98), (-.33, 1.0), (-.38, .94), (-.28, .90), (-.16, .83)], m, E, (0, -.010, 0))
    ar = K.empty("par", (.07, -.012, .54), E)
    cut("pam", [(-.03, .03), (.18, .06), (.20, .01), (-.02, -.05)], m, ar)
    cut("psw", [(.17, .02), (.21, .10), (.26, .09), (.50, .30), (.55, .31), (.29, .05), (.23, -.01)], m, ar, (0, -.002, 0))
    LG = []
    for x in (-.06, .07):
        g = K.empty("plg", (x, .004, .20), E)
        cut("plg", [(-.035, .05), (.035, .05), (.030, -.15), (.10, -.18), (.10, -.21), (-.04, -.21)], m, g)
        LG.append(g)
    return E, ar, LG


def stilts(d, xs=(.55, 1.0, 1.42), y=3.60):
    H_ = []
    for i, x in enumerate(xs):
        e = K.empty("sth", (x, y, 1.12))
        s = (.9, 1.1, .85)[i % 3]
        e.scale = (s,) * 3
        for a in (-.12, .12):
            cut("sth", [(a - .012, -.25), (a + .012, -.25), (a + .012, .16), (a - .012, .16)], d["ink"], e)
        cut("sth", [(-.17, .15), (.17, .15), (.16, .38), (.21, .37), (.0, .56), (-.21, .37), (-.16, .38)], d["ink"], e)
        w = disc("sthw", .045, glow("l_shw", (1, .80, .36), 0.), e, (0, -.004, .27))
        k = K.empty("shp", (0, .003, .56), e)
        disc("shp", .055, d["ink"], k, (0, 0, .02))
        for q in (-1, 1):
            cut("shp", [(q * .02, -.03), (q * .10, .10), (q * .125, .09), (q * .05, -.05)], d["ink"], k)
        H_.append((e, k, w))
    return H_


def tricorn(par, s=1.):
    """Burghi's pirate hat of folded felt, with a parrot feather; and an eye patch pushed up."""
    e = K.empty("trc", (0, .03, .33), par)
    e.scale, e.rotation_euler = (s,) * 3, (-.16, .10, 0)
    f = K.pbr("l_trc", (.055, .022, .008), .85, bump=.3, bscale=20)
    ball(f, e, (0, .02, .06), (.22, .21, .15))
    n = 72
    v, F = [], []
    for j, (r, z) in enumerate(((.20, .0), (.30, .0), (.38, .07), (.40, .17))):
        for i in range(n):
            a = 2 * PI * i / n
            k = 1 + .16 * math.cos(3 * a + PI / 2) * (j / 3)
            v.append((r * k * math.cos(a), r * k * math.sin(a), z * (1 - .55 * math.cos(3 * a + PI / 2))))
    for j in range(3):
        F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    o = K.mesh("trc", v, F, f, e)
    o.modifiers.new("s", "SOLIDIFY").thickness = .014
    K.tube("trg", [tuple(np.array(v[3 * n + i % n]) + (0, 0, .004)) for i in range(n + 1)], .011, U.GOLD(), e)
    K.tube("trf", [(.20, .10, .10), (.34, .14, .30), (.44, .16, .38), (.56, .16, .36)], .030, mat("l_trf", (.62, .22, .02), .6), e, [.4, 1.3, 1.2, .2])
    return e


def pcoat(b):
    """The coat: rust red cloth round the body with big gold buttons."""
    B = bpy.data.objects["b_body"]
    c = K.pbr("l_pcc", (.24, .040, .014), .8, bump=.2, bscale=30)
    n, k = 60, 7
    v = []
    for j in range(k):
        z = lerp(.24, -.36, j / (k - 1))
        for i in range(n):
            a = lerp(-PI / 2 + .38, 1.5 * PI - .38, i / (n - 1))
            r = .285 * math.sqrt(max(.05, 1 - (z / .40) ** 2)) + .02 + .03 * (j / (k - 1)) * (1 + math.sin(7 * a)) + .11 * max(0, j - 3) / 3
            v.append((r * math.cos(a), r * math.sin(a), z))
    o = K.mesh("pcc", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(k - 1) for i in range(n - 1)], c, B)
    o.modifiers.new("s", "SOLIDIFY").thickness = .012
    for s in (-1, 1):
        for z in (.12, .0, -.12):
            ball(U.GOLD(), B, (s * .145, -.265 + .02 * abs(z), z), (.026, .012, .026))
    return o


def pir_b():
    b = L.burghi(cap=False, badge=False)
    tricorn(bpy.data.objects["b_head"])
    pcoat(b)
    return b


def s_once(S, T):
    """Once upon a time: the green curtains draw back: on the lit cloth paper waves run and a big shadow ship rides in with the pirate on its bow, sword up."""
    d = stage()
    sea = sea_(d)
    sh = K.empty("shi", (0, 3.60, 1.12))
    cut("shi", [(-.62, .20), (-.52, -.12), (.42, -.12), (.66, .22), (.40, .13), (-.38, .13)], d["ink"], sh)
    for x, h in ((-.30, .85), (.12, 1.0)):
        cut("shm", [(x - .012, .1), (x + .012, .1), (x + .008, h + .1), (x - .008, h + .1)], d["ink"], sh)
        for z0, z1, w in ((.28, .62, .22), (.66, h, .16)):
            cut("shs", [(x - w, z0), (x + w * .8, z0), (x + w * 1.05, (z0 + z1) / 2), (x + w * .7, z1), (x - w * .8, z1), (x - w * .75, (z0 + z1) / 2)], mat("l_sai", (.10, .040, .010), .9), sh, (0, -.004, 0))
    E, ar, LG = pirate(d, .55, (0, 0, 0))
    E.parent, E.location = sh, (.47, -.008, .12)

    def anim(t, lt, u):
        open_(d, ease(seg(lt, .25, 1.6)))
        for j, o in enumerate(sea):
            o.location.x = .16 * math.sin(1.3 * t + 2 * j)
        sh.location.x, sh.location.z = lerp(-1.7, .25, ease(seg(u, .12, .95))), 1.13 + .035 * math.sin(2.1 * t)
        sh.rotation_euler.y = .07 * math.sin(1.9 * t)
        ar.rotation_euler.y = -.45 + .35 * math.sin(4 * t)
        dolly(u, (.5, -1.6, 1.25), (-.1, -.3, 1.55), (0, 3.5, 1.45), (.0, 3.5, 1.60), 22, (.05, -.03))
        return {}
    return anim


def s_creep(S, T):
    """He came at night, quietly: the shadow pirate on tiptoes along a plank, knees high, towards three sleeping houses on stilts; the Moon is a cut-out too."""
    d = stage((1, .50, .13), 1.0)
    open_(d, 1)
    sea = sea_(d)
    E, ar, LG = pirate(d, 1.12, (0, 3.58, 1.24))
    cut("plk", [(-1.7, 0), (.5, 0), (.5, .035), (-1.7, .035)], d["ink"], None, (0, 3.575, 1.20))
    H_ = stilts(d, (.75, 1.12, 1.50))
    disc("mon", .16, glow("l_smn", (1, .86, .50), 2.6), None, (-1.15, 3.61, 2.35))

    def anim(t, lt, u):
        for j, o in enumerate(sea):
            o.location.x = .10 * math.sin(1.1 * t + 2 * j)
        f = 2.6 * lt
        E.location.x = lerp(-1.25, .15, u) + .03 * math.sin(2 * f)
        E.location.z = 1.235 + .03 * abs(math.sin(f))
        E.rotation_euler.y = .10 + .05 * math.sin(f)
        LG[0].rotation_euler.y, LG[1].rotation_euler.y = -.75 * max(0, math.sin(f)), -.75 * max(0, -math.sin(f))
        ar.rotation_euler.y = -1.25 + .1 * math.sin(f)
        for i, (e, k, w) in enumerate(H_):
            k.location.z = .30
        dolly(u, (-.75, .9, 1.65), (.25, .8, 1.68), (-.55, 3.6, 1.68), (.35, 3.6, 1.70), 23, (-.04, .03))
        return {}
    return anim


def s_flash(S, T):
    """Then lightning: a jagged tin bolt drops on a string, the cloth goes white hot; all windows light up, a head with raised arms pops out of every roof; the pirate's hat jumps."""
    d = stage((1, .50, .13), .55)
    open_(d, 1)
    sea = sea_(d)
    E, ar, LG = pirate(d, 1.15, (-.55, 3.58, 1.235))
    cut("plk", [(-1.6, 0), (.1, 0), (.1, .035), (-1.6, .035)], d["ink"], None, (0, 3.575, 1.20))
    H_ = stilts(d, (.45, .92, 1.38))
    bo = cut("tin", [(.0, 0), (.16, -.02), (.05, -.34), (.17, -.33), (-.10, -.92), (-.02, -.50), (-.13, -.50)], K.pbr("l_tin", (.72, .58, .26), .25, metal=1., emit=(1, .78, .30), es=.5), None, (0, 0, 5))
    K.tube("tis", [(.08, 0, 0), (.08, 0, 2)], .006, U.CREAM(), bo)
    ha = [o for o in bpy.data.objects if o.name.startswith(("pha", "pfe"))]
    Z0 = [o.location.z for o in ha]

    def anim(t, lt, u):
        h = .55
        a = lt - h
        k = seg(a, 0, .10)
        bo.location = (-.02, 3.50, lerp(4.2, 2.72, ease(seg(lt, .15, h))) + .04 * math.exp(-3 * max(0, a)) * math.sin(20 * a))
        bo.rotation_euler.y = .10 * math.sin(5 * t)
        fl = .30 + (2.6 * math.exp(-2.2 * a) + 1.0 + .7 * (math.sin(31 * t) > .4) * (a < 1)) * k
        H.power(d["m"], fl)
        d["f"].data.energy = 70 * fl
        for j, o in enumerate(sea):
            o.location.x = .10 * math.sin(1.1 * t + 2 * j)
        for o, z in zip(ha, Z0):
            o.location.z = z + (.20 * math.exp(-2.5 * a) * abs(math.sin(7 * a)) if a > 0 else 0)
        E.rotation_euler.y = -.22 * k
        E.location.x = -.55 - .10 * k + .012 * math.sin(40 * t) * k
        ar.rotation_euler.y = lerp(-1.2, -1.9, k)
        LG[0].rotation_euler.y = -.6 * k
        for i, (e, kk, w) in enumerate(H_):
            p = ease(seg(a, .10 + .12 * i, .32 + .12 * i))
            kk.location.z = lerp(.30, .54 + .05 * abs(math.sin(8 * t + i)), p)
            w.active_material = bpy.data.materials["l_shw"]
        H.power(bpy.data.materials["l_shw"], 3.5 * k)
        dolly(u, (.25, .55, 1.75), (.0, 1.0, 1.72), (.05, 3.6, 1.76), (.05, 3.6, 1.74), 22, (.03, -.03))
        return {}
    return anim


def s_scandal(S, T):
    """What a scandal! Burghi himself jumps in front of the cloth in the pirate's coat and hat, his own great shadow behind him, claw on the forehead; hats of the audience jump up in the foreground."""
    d = stage((1, .62, .22), 1.35)
    open_(d, 1)
    b = pir_b()
    K.light("AREA", (-1.0, .3, 1.9), 95, (1, .82, .54), .8, (0, 2.5, 1.2)).visible_glossy = False
    pp = [folk(k, (x, 1.15, -.62), PI, .85) for k, x in (("sailor", -.95), ("mason", .02), ("captain", .98))]

    def anim(t, lt, u):
        j = abs(math.sin(PI * min(1, lt / .5))) * .22
        bu(T, t, lt, b, 0, 2.55, 0, z=.02 + j, look=(.4 * math.sin(2 * t), .3), wide=1.3, brow=.9, tilt=.16 * math.sin(3 * t), arms=(2.5, 1.9 + .3 * math.sin(7 * t)), blink=9)
        for i, F in enumerate(pp):
            F.R.location.z = -.62 + .07 * abs(math.sin(6 * t + 1.3 * i))
        dolly(u, (.5, -.75, 1.30), (.12, -.45, 1.35), (0, 2.8, 1.35), (0, 2.8, 1.35), 21, (.05, -.05))
        return {}
    return anim


def s_nothere(S, T):
    """A nice story, but it did not happen here! Ziad comes from behind the cloth: first his shadow, then he himself steps out at the side, clapping politely, then a finger: no."""
    d = stage((1, .62, .22), 1.3)
    open_(d, 1)
    z = L.ziad((.2, 2.7, 0), 0)
    K.light("AREA", (-1.1, .2, 2.2), 105, (1, .82, .54), .8, (0, 2.6, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        c = .5 + .5 * math.sin(11 * t)
        k = ease(seg(u, .40, .52))
        z.location.x = lerp(.75, .05, ease(seg(u, .0, .3)))
        a, b_ = np.array((lerp(.03, .16, c), -.40, 1.22, .3, .2)), np.array((.44, -.34, 1.44 + .0, .1, .9))
        a2, b2 = np.array((-lerp(.03, .16, c), -.40, 1.22, .3, .2)), np.array(RR)
        w = .09 * math.sin(9 * t) * k
        fh = a * (1 - k) + b_ * k
        fh[0] += w
        zi(T, t, z, tuple(fh), tuple(a2 * (1 - k) + b2 * k), 1, yaw=.05 + .1 * math.sin(2 * t) * k, brows=lerp(.8, -.1, k), blink=lt - .7)
        dolly(u, (-.45, -.2, 1.55), (-.05, .20, 1.55), (.15, 3, 1.40), (.08, 3, 1.44), 21, (-.05, .04))
        return {}
    return anim


def s_sewed(S, T):
    """I sewed these clothes myself! He turns round to show the coat; needle and thread still hang from it; rrrip: the seam goes; the hat slides over the eyes."""
    d = stage((1, .55, .17), 1.1)
    open_(d, 1)
    b = pir_b()
    K.light("AREA", (-1.0, .3, 1.9), 100, (1, .82, .54), .8, (0, 2.5, 1.2)).visible_glossy = False
    th = K.tube("thd", [(0, 0, 0)] * 9, .006, U.SAFF(), None)
    ne = K.empty("ned", (0, 0, 0))
    K.tube("ned", [(0, 0, .07), (0, 0, -.07)], .007, U.IRON(), ne, [1, .3])
    hat = bpy.data.objects["trc"]

    def anim(t, lt, u):
        r = 2 * PI * ease(seg(u, .08, .55))
        bu(T, t, lt, b, 0, 2.45, r, z=.02, look=(0, .1), wide=1.25, brow=-.6, tilt=.05 * math.sin(5 * t), arms=(2.2, 2.0), blink=9)
        k = ease(seg(u, .66, .80))
        hat.location.z, hat.rotation_euler.x = .33 - .10 * k, -.16 + .22 * k
        a = -.6 + r
        p = np.array((.42 * math.cos(a), 2.45 + .42 * math.sin(a), .72))
        q = p + np.array((.06 * math.sin(4 * t), 0, -.34))
        A.pts(th, [tuple(p + (q - p) * i / 8 + np.array((.05 * math.sin(PI * i / 8), 0, 0))) for i in range(9)])
        ne.location, ne.rotation_euler = tuple(q), (0, .3 * math.sin(4 * t), 0)
        dolly(u, (-.45, .1, 1.15), (.1, .35, 1.25), (0, 2.6, 1.05), (0, 2.6, 1.18), 21, (-.05, .05))
        return {}
    return anim


def s_ships(S, T):
    """Burning ships near another island: on the cloth, ember red: an island with palms, three cut-out ships; real small flames climb their masts, sparks fly out over the frame into the hall."""
    d = stage((.95, .22, .035), .85)
    open_(d, 1)
    sea = sea_(d)
    cut("isl", [(.75, 0), (.95, .22), (1.2, .34), (1.45, .30), (1.8, .42), (1.8, 0)], d["ink"], None, (0, 3.61, 1.10))
    for x, h in ((1.15, .55), (1.42, .70)):
        cut("pal", [(x - .015, .25), (x + .015, .25), (x + .05, h + .1), (x + .03, h + .1)], d["ink"], None, (0, 3.605, 1.10))
        for a in (-2.6, -2.0, -1.2, -.4, .2, .7):
            cut("pal", [(x + .04, h + .1), (x + .04 + .12 * math.cos(a), h + .16 + .06 * math.sin(a)), (x + .04 + .25 * math.cos(a), h + .08 + .14 * math.sin(a)), (x + .04 + .11 * math.cos(a), h + .11 + .05 * math.sin(a))], d["ink"], None, (0, 3.60, 1.10))
    SH = []
    for x, s in ((-1.05, .85), (-.35, 1.05), (.30, .75)):
        e = K.empty("shb", (x, 3.585, 1.10))
        e.scale = (s,) * 3
        cut("shb", [(-.30, .13), (-.25, -.05), (.22, -.05), (.32, .14), (.18, .08), (-.18, .08)], d["ink"], e)
        for a, h in ((-.12, .50), (.08, .62)):
            cut("shb", [(a - .010, .05), (a + .010, .05), (a + .006, h), (a - .006, h)], d["ink"], e)
            cut("shb", [(a - .11, h - .12), (a + .10, h - .12), (a + .08, h - .34), (a + .02, h - .26), (a - .05, h - .36), (a - .09, h - .28)], d["ink"], e, (0, -.004, 0))
        SH.append((e, s))
    n = 210
    F_ = W.Dots(n, (1, .46, .06), 7., "brs")
    G_ = W.Dots(70, (1, .62, .15), 8., "spk")
    q = np.random.default_rng(3).random((n, 4))

    def anim(t, lt, u):
        for j, o in enumerate(sea):
            o.location.x = .10 * math.sin(1.1 * t + 2 * j)
        X, R = np.zeros((n, 3)), np.zeros(n)
        for i, (e, s) in enumerate(SH):
            e.location.z = 1.12 + .02 * math.sin(1.7 * t + i) - .07 * seg(u, .3, 1) * i
            e.rotation_euler.y = (.05 * math.sin(1.4 * t + i)) + .12 * seg(u, .3, 1) * (i - 1)
            I = np.arange(i, n, 3)
            v = (q[I, 0] + (.7 + .5 * q[I, 1]) * t) % 1
            X[I] = np.stack([e.location.x + s * (-.25 + .5 * q[I, 2]) + .04 * np.sin(9 * t + 20 * q[I, 3]), np.full(len(I), 3.555), e.location.z + s * (.02 + .60 * v * (1 - abs(q[I, 2] - .5)))], -1)
            R[I] = .034 * s * (1 - v) ** .8 * np.minimum(1, 8 * v)
        F_.set(X, R)
        k = q[:70]
        v = (k[:, 0] + .30 * t) % 1
        G_.set(np.stack([-1.2 + 1.9 * k[:, 1] + .3 * v + .08 * np.sin(5 * t + 9 * k[:, 2]), 3.5 - 1.9 * v, 1.5 + 1.2 * v + .3 * k[:, 3]], -1), .010 * (1 - v) * np.minimum(1, 6 * v))
        H.power(d["m"], .50 + .10 * math.sin(13 * t) + .08 * math.sin(29 * t))
        dolly(u, (-.75, 1.0, 1.55), (.35, .75, 1.62), (-.45, 3.6, 1.58), (.20, 3.6, 1.62), 23, (.04, -.03))
        return {}
    return anim


def s_unknown(S, T):
    """So my lighthouse is not famous? The hall is empty now; Burghi sits alone at the edge of the stage; the hat sinks; a single oil lamp goes out."""
    d = stage((1, .55, .17), .50)
    b = pir_b()
    K.light("AREA", (-1.0, .4, 2.0), 62, (1, .80, .50), .6, (0, 2.6, 1.0)).visible_glossy = False
    hat = bpy.data.objects["trc"]

    def anim(t, lt, u):
        open_(d, lerp(1, .55, ease(u)))
        k = ease(seg(u, .2, .7))
        hat.rotation_euler.x = -.16 + .16 * k
        bu(T, t, lt, b, .0, 2.55, -.12, z=.02 - .05 * k, look=(-.1, -.6), wide=1.0, brow=1.0, tilt=-.14 * k, nod=.18 * k, arms=(.45, .35), blink=lt - 1.1)
        dolly(u, (.75, -.6, 1.05), (.25, .15, 1.10), (0, 2.8, 1.05), (0, 2.8, 1.02), 21, (.05, -.04))
        return {}
    return anim


def flagpole(loc, h=3.4, s=1.):
    """The flag of the lake's state, as cloth: deep teal field, a gold sun, a bright bolt in front of it (a simple drawing of it, not a copy)."""
    E = K.empty("flg", loc)
    K.tube("flg", [(0, 0, 0), (0, 0, h)], .030, O.WOOD(0), E, [1.2, .9])
    ball(U.GOLD(), E, (0, 0, h + .03), .055)
    nx, nz = 60, 34
    w, z0, z1 = 1.75 * s, h - 1.17 * s, h - .06
    f = K.pbr("l_flc", (.012, .13, .12), .7, bump=.12, bscale=60)
    v = [(w * i / (nx - 1), 0, lerp(z0, z1, j / (nz - 1))) for j in range(nz) for i in range(nx)]
    o = K.mesh("flc", v, OK.grid(nx, nz), f, E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .008
    zc = (z0 + z1) / 2
    G_ = []
    def patch(name, pts, m, off, n=0):
        # fine triangles so that the figure bends with the cloth
        import bmesh
        me = bpy.data.meshes.new(name)
        bm = bmesh.new()
        bm.faces.new([bm.verts.new((x, off, z)) for x, z in pts])
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
        for _ in range(4):
            bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .05 * s], cuts=1, use_grid_fill=True)
            bmesh.ops.triangulate(bm, faces=bm.faces[:])
        bm.to_mesh(me)
        bm.free()
        ob = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(ob)
        me.materials.append(m)
        ob.parent = E
        G_.append((ob, np.array([tuple(p.co) for p in me.vertices])))
    cx = .55 * w
    su = K.pbr("l_fsu", (.86, .46, .04), .6)
    patch("fsu", [(cx + .27 * s * math.cos(a) * (1 if i % 2 else 1.38), zc + .27 * s * math.sin(a) * (1 if i % 2 else 1.38)) for i, a in enumerate(np.linspace(0, 2 * PI, 33)[:-1])], su, -.012)
    bo = [(.05, .52), (.20, .52), (.07, .13), (.19, .14), (-.13, -.52), (-.02, -.05), (-.15, -.06)]
    patch("fbo", [(cx + 1.0 * s * x, zc + 1.0 * s * z) for x, z in bo], K.pbr("l_fbo", (.92, .82, .50), .5, emit=(1, .82, .36), es=.35), -.022)
    base = np.array(v)

    def wave(t, k=1.):
        def dy(P_):
            x = P_[:, 0] / w
            return k * (.17 * x * np.sin(6.5 * x - 5.2 * t + .8 * P_[:, 2]) + .05 * x * np.sin(13 * x - 8 * t))
        def dz(P_):
            x = P_[:, 0] / w
            return -.10 * x * x + .03 * x * np.sin(5 * x - 4 * t)
        for ob, P_ in [(o, base)] + G_:
            Q = P_.copy()
            Q[:, 1] += dy(P_)
            Q[:, 2] += dz(P_)
            ob.data.vertices.foreach_set("co", Q.astype("f").ravel())
            ob.data.update()
    return E, wave


def s_flag(S, T):
    """It is very famous! The curtain falls away: outside, a high pole on a jetty: a big cloth beats in the wind, the storm lights it from behind; Ziad beside it, arm up to it."""
    oc = L.lake(1.)
    st = L.Storm(c=(5, 40), watt=1.2)
    U.planks(2.0, 4.4, 4.2, z=.0)
    E, wv = flagpole((-.05, 3.6, 0), 3.0, 1.0)
    z = L.ziad((-.62, 3.2, 0), .1)
    L.key(1.35, (.3, 3.2, 1.7))

    def anim(t, lt, u):
        oc.set(t, .045)
        st.set(t, 1.1, [(.8, 0), (1.9, 3), (3., 1)], lt, rate=1.4)
        wv(t)
        k = ease(seg(u, .08, .35))
        zi(T, t, z, (.50, -.20, lerp(1.0, 1.72, k), .1, .8), RR, 1, yaw=lerp(.0, .45, k), pitch=-.12 * k, brows=.8, blink=lt - .9)
        dolly(u, (-.35, -1.4, .95), (.25, -.75, 1.25), (.2, 3.4, 1.35), (.35, 3.4, 1.80), 21, (.05, -.04))
        return {}
    return anim


def s_drawn(S, T):
    """It is drawn on the flag of the state: along the cloth, near: the gold sun, the pale bolt, the weave; behind it, in the same place, the real bolt."""
    oc = L.lake(1.)
    st = L.Storm(c=(6, 38), watt=1.3)
    E, wv = flagpole((-.9, 3.0, -.8), 3.0, 1.15)
    L.key(1.5, (.2, 3, 1.5))

    def anim(t, lt, u):
        oc.set(t, .045)
        st.set(t, 1.3, [(.5, 0), (1.3, 3), (2.1, 1)], lt, rate=1.6)
        wv(t, .8)
        dolly(u, (-.9, .75, 1.45), (.65, .45, 1.70), (-.2, 3, 1.48), (.45, 3.2, 1.62), 24, (.06, -.05))
        return {}
    return anim


def s_proud(S, T):
    """I am the keeper of a thing on a flag! Burghi, back in his green cap, stands to attention, chest out; the flag end slaps him over the face; he salutes on."""
    oc = L.lake(1.)
    st = L.Storm(c=(4, 40), watt=1.1)
    U.planks(1.6, 4.4, 4.2, z=.0)
    E, wv = flagpole((-.75, 3.1, 0), 2.35, .80)
    b = L.burghi()
    L.key(1.35, (0, 3, 1.3))

    def anim(t, lt, u):
        oc.set(t, .045)
        st.set(t, 1., [(.6, 0), (1.7, 3), (2.6, 1)], lt, rate=1.4)
        wv(t)
        k = ease(seg(u, .10, .22))
        bu(T, t, lt, b, .32, 2.6, .05, z=.02 + .03 * k, look=(0, .3), wide=1.15, brow=-.4, tilt=-.05, nod=-.10 * k, arms=(.45, lerp(1., 2.55, k)), blink=lt - 1.)
        dolly(u, (.75, -.5, .95), (.15, -.1, 1.15), (.0, 2.9, 1.25), (.05, 2.9, 1.42), 21, (-.05, .05))
        return {}
    return anim
