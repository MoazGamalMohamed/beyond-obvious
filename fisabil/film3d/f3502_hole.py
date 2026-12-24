"""FILM 35, scene 2: the hole that was never full.

Lines: 0 B where did this volcano come from? who planted it? | 1 Z in the field there was an old hole, and Dionisio threw everything into it | 2 B wood... stones... and this is a chair with three legs! | 3 Z he threw month after month... and it did not fill up! | 4 B a hole that is never full! like me before sweets! | 5 Z the children played there, because it was warm | 6 B a warm hole? and nobody asked why?! | 7 Z and they heard a strange sound, as if rocks fell under the earth | 8 B Ziad... who lives down there?"""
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
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import cam, live
    from milpa import glow
    from rogue import RL, RR, ball, box, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Atlas Obscura"), (3, 3, "Atlas Obscura"), (5, 5, "Scientific American"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_seeds)), dict(t0=w(1) - .3, f=live(s_dump)), dict(t0=w(2) - .3, f=live(s_shaft)), dict(t0=w(3) - .3, f=live(s_months)),
            dict(t0=w(4) - .3, f=live(s_cakes)), dict(t0=w(5) - .3, f=live(s_children)), dict(t0=w(6) - .3, f=live(s_socks)), dict(t0=w(7) - .3, f=live(s_listen)),
            dict(t0=w(8) - .3, f=live(s_below))]


def lights(k=1.):
    K.light("AREA", (2.8, 6.5, 3.4), 300 * k, (1, .70, .34), 1.4, (0, 2.4, .6)).visible_glossy = False
    K.light("AREA", (-1.8, -1.6, 2.4), 76 * k, (1, .84, .56), .8, (0, 2.2, .8)).visible_glossy = False


def corn(x0=-4., x1=4., y=5.0, n=22, h=1.7):
    for i in range(n):
        M.maize((lerp(x0, x1, i / (n - 1)) + .1 * math.sin(5 * i), y + .5 * math.sin(3 * i), 0), h + .2 * math.sin(i), i)


def stool3(s=1.):
    """The chair with three legs."""
    E = K.empty("st3", (0, 0, 0))
    E.scale = (s,) * 3
    w = K.pbr("w_ch3", (.55, .16, .040), .7, bump=.3, bscale=20)
    box(w, E, (0, 0, .42), (.40, .38, .04))
    for x, y in ((-.16, -.15), (.16, -.15), (-.16, .15)):
        box(w, E, (x, y, .21), (.04, .04, .42))
    for x in (-.17, .17):
        box(w, E, (x, .17, .66), (.04, .035, .48))
    for z in (.62, .80):
        box(w, E, (0, .17, z), (.36, .025, .07))
    return E


def s_seeds(S, T):
    """Who planted it? A row of flower beds; Burghi in the straw hat with a watering can and a bag of seeds: he takes out a black little stone, plants it, pours water, puts an ear to it."""
    M.ground("mrn35", 1., furrow=.05)
    lights()
    corn()
    b = M.burghi()
    bg = K.empty("bag", (.62, 1.75, 0))
    ball(CREAM_(), bg, (0, 0, .15), (.13, .10, .16))
    ring(U.TERRA(), bg, (0, 0, .29), .06, .012)
    cn = K.empty("can", (0, 0, 0))
    V.lathe("can", [(0, 0), (.13, 0), (.13, .24), (.10, .27), (.09, .27), (0, .25)], H.COPPER(), cn, n=50)
    K.tube("can", [(-.12, 0, .06), (-.26, 0, .16), (-.36, 0, .32)], .020, H.COPPER(), cn, [1.3, 1, .9])
    ball(H.COPPER(), cn, (-.37, 0, .335), (.045, .045, .022), (0, -.6, 0))
    K.tube("can", [(.12, 0, .05), (.24, 0, .14), (.09, 0, .28)], .013, H.COPPER(), cn)
    V.lathe("mnd", [(.24, 0), (.17, .07), (.07, .11), (0, .10)], M.ERDE(), None, n=50).location = (-.42, 1.65, .02)
    st = ball(K.pbr("w_blk", (.022, .017, .014), .7, bump=.8, bscale=12), None, (0, 0, 0), .045)
    D = W.Dots(120, (.40, .72, .62), .5, "wat")
    r = np.random.default_rng(3).random((120, 3))

    def anim(t, lt, u):
        k = seg(u, .12, .30)
        p = ease(seg(u, .34, .42)) * (1 - ease(seg(u, .72, .80)))
        st.location = (lerp(-.05, -.42, k), 1.62, lerp(1.05, .12, k * k) + .15 * math.sin(PI * k))
        a = seg(u, .74, .86)
        bu(T, t, lt, b, .25 - .22 * a, 1.95, -.35, z=.03, look=(-.45, -.5), wide=1.1 + .2 * a, brow=.6, nod=.12 + .15 * a, tilt=-.05 - .30 * a, arms=(1.6, 1.3 + .5 * p), blink=lt - 1.)
        cn.location, cn.rotation_euler = (.12, 1.60, .74 + .12 * p), (0, -.75 * p, .05)
        q = (r[:, 0] + 2.2 * t) % 1
        D.set(np.stack([-.20 - .18 * q + .05 * (r[:, 1] - .5), 1.60 + .06 * (r[:, 2] - .5), .98 - .85 * q * q - .05 * q], -1), .011 * r[:, 1] * (p > .9))
        dolly(u, (-.95, -.85, .95), (-.25, -.55, .80), (-.05, 1.9, .72), (-.05, 1.9, .62), 22, (-.05, .05))
        return {}
    return anim


def CREAM_():
    return K.pbr("w_sck", (.56, .42, .22), .95, bump=.6, bscale=60)


def s_dump(S, T):
    """The old hole: a wide dark mouth in the field; the farmer comes with a cart, tips it: an old wheel, a jar, boards, a boot slide over the edge and are gone; no sound of a landing; he looks at the hole, at us."""
    M.ground("mrn35", 1., furrow=.05, pits=((-.55, 2.3, .72, 2.6),))
    lights()
    corn(y=6.)
    f = M.farmer((1.15, 2.5, 0), -.9)
    ct, wh = M.cart((1.7, 2.75, 0), .55, .1, load=False)
    TH = []
    w = K.empty("owl", (0, 0, 0))
    K.prim("torus", "owl", O.WOOD(1), w, rot=(PI / 2, 0, 0), major_radius=.26, minor_radius=.03, major_segments=50)
    for i in range(4):
        box(O.WOOD(0), w, (0, 0, 0), (.5, .03, .03), (0, PI * i / 4, 0))
    j = V.lathe("jar", [(0, 0), (.09, 0), (.15, .12), (.13, .26), (.07, .32), (.09, .36), (.07, .36), (0, .30)], U.TERRA(), None, n=50)
    bd = box(M.Y_G(), None, (0, 0, 0), (.6, .14, .03))
    bt = K.empty("bot", (0, 0, 0))
    ball(O.INK(), bt, (0, -.05, .03), (.05, .11, .04))
    cyl(O.INK(), bt, (0, .02, .12), .045, .18)
    TH = [w, j, bd, bt]

    def anim(t, lt, u):
        for i, o in enumerate(TH):
            k = seg(u, .14 + .11 * i, .36 + .11 * i)
            o.location = (lerp(1.05, -.55, min(1, 1.35 * k)) + .1 * math.sin(3 * i), 2.35 - .1 * i, .62 + .55 * math.sin(PI * min(1, k * 1.1)) - 3.2 * max(0, k - .55) ** 1.4 - .2 * k)
            o.rotation_euler = (3 * k + i, 5 * k, 2 * k * i)
        c = ease(seg(u, .72, .82))
        ct.rotation_euler.y = -.35 * math.sin(PI * seg(u, .08, .62))
        f.pose(t, look=(lerp(-.5, -.1, c), lerp(-.35, .1, c)), yaw=.9 * c, wide=.5 * c, brow=.6 * c, nod=.10 * (1 - c), a=(.40, -.30, 1.0 + .3 * c), b=(-.40, -.36, 1.05 + .15 * math.sin(7 * t) * (u < .6)), blink=lt - 1.4)
        dolly(u, (-1.45, -1.0, 1.75), (-.70, -.55, 1.55), (.15, 2.4, .35), (.20, 2.4, .45), 23, (-.05, .05))
        return {}
    return anim


def s_shaft(S, T):
    """From below, in the hole: a round bit of sky, Burghi's head and arms in it; boards, stones, and at last a chair with three legs turn slowly as they come down past us."""
    P.air("mrn35", .8)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0, 1, 90))
    n = CO.noise(4 * np.cos(a), 4 * np.sin(a) + 9 * q, 3)
    rr = .62 * (1 + .16 * n) * (1 + .1 * q)
    K.mesh("sft", np.stack([rr * np.cos(a), 2.3 + rr * np.sin(a), 0 - 4.2 * q], -1).reshape(-1, 3), OK.grid(90, 90), M.ERDE())
    b = M.burghi()
    s3 = stool3(.55)
    TH = [box(O.WOOD(i % 2), None, (0, 0, 0), (.46, .09, .03)) for i in range(5)]
    ST = [ball(K.pbr("w_dst", (.10, .060, .034), .95, bump=.8, bscale=9), None, (0, 0, 0), .05 + .012 * i) for i in range(5)]
    K.light("AREA", (.2, 2.2, 2.6), 150, (1, .86, .6), .8, (0, 2.3, -3)).visible_glossy = False
    K.light("AREA", (0, 2.0, -3.6), 9, (1, .42, .12), .5, (0, 2.3, 0)).visible_glossy = False

    def anim(t, lt, u):
        for i, o in enumerate(TH + ST):
            k = (u * 1.5 - (.02 + .09 * i if i < 5 else .42 + .09 * (i - 5)))
            o.location = (.30 * math.cos(2.4 * i), 2.3 + .28 * math.sin(2.4 * i), .5 - 5.2 * max(0, k) * .85)
            o.rotation_euler = (4 * k + i, 3 * k, i)
        k = seg(u, .66, 1.12)
        s3.location, s3.rotation_euler = (.04, 2.25, .75 - 3.6 * k), (1.2 + 1.7 * k, .6 * k, 2 * k)
        b.location = (0, 2.62, .30)
        bu(T, t, lt, b, 0, 2.70, .0, z=.10, look=(0, -.9), wide=1.25, brow=.6, nod=.62, tilt=.10 * math.sin(3 * t), arms=(2.0 + .4 * math.sin(6 * t), 2.0 - .4 * math.sin(6 * t)), blink=lt - 2.)
        cam((.10 * math.sin(t), 2.1, -3.9 + .5 * u), (0, 2.32, .3), 20, roll=.4 * u)
        return {}
    return anim


def s_months(S, T):
    """Month after month: the farmer throws, sun and moon run over the field in a bow, the maize behind grows, turns gold, is cut, grows again; the hole is as black as on the first day."""
    M.ground("mrn35", .75, furrow=.05, pits=((0, 2.3, .72, 2.6),))
    K.light("AREA", (-1.8, -1.6, 2.4), 60, (1, .84, .56), .8, (0, 2.2, .8)).visible_glossy = False
    G_ = [M.maize((lerp(-4, 4, i / 23) + .1 * math.sin(5 * i), 4.6 + .5 * math.sin(3 * i), 0), 1.8, i) for i in range(24)]
    f = M.farmer((1.05, 2.4, 0), -.9)
    TH = [ball((M.CREAM(), U.TERRA(), O.WOOD(0), M.Y_G())[i % 4], None, (0, 0, 0), (.09, .07, .06)) for i in range(4)]
    su = ball(glow("w_su3", (1, .62, .13), 2.2), None, (0, 0, -9), .60)
    mo = ball(glow("w_mo3", (.95, .90, .66), 1.0), None, (0, 0, -9), .48)
    sl = K.light("AREA", (0, 9, 5), 400, (1, .75, .40), 1.5, (0, 2, .5))
    sl.visible_glossy = False
    MZ = [m for m in bpy.data.materials if m.name.startswith("w_mz")]
    BC = []
    for m in MZ:
        i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
        BC.append((i, tuple(i.default_value)))

    def anim(t, lt, u):
        d = u * 3.0
        c = PI * (d * 2 % 1)
        dy = int(d * 2) % 2 == 0
        for o, on in ((su, dy), (mo, not dy)):
            o.location = (-6.5 * math.cos(c), 15, 1.2 + 4.6 * math.sin(c)) if on else (0, 0, -9)
        sl.location = (-6.5 * math.cos(c), 9, 1.5 + 4 * math.sin(c))
        sl.data.energy, sl.data.color = (420 if dy else 90) * (.25 + math.sin(c)), (1, .75, .40) if dy else (.55, 1, .80)
        g = (u * 1.5) % 1
        for i, e in enumerate(G_):
            q = ease(min(1, g * 1.7)) * (1 - ease(seg(g, .90, .99)))
            e.scale = (.2 + .8 * q, .2 + .8 * q, .06 + .94 * q)
        au = seg(g, .55, .80)
        for i, bc in BC:
            i.default_value = (lerp(bc[0], .52, au), lerp(bc[1], .30, au), lerp(bc[2], .055, au), 1)
        for i, o in enumerate(TH):
            k = (u * 6 + .25 * i) % 1
            o.location = (lerp(.7, 0, min(1, 1.4 * k)), 2.25, 1.1 + .5 * math.sin(PI * min(1, k * 1.2)) - 3.2 * max(0, k - .5))
            o.rotation_euler = (6 * k, 4 * k, 0)
        s = math.sin(2 * PI * 6 * u * 2)
        f.pose(t, look=(-.5, -.35), nod=.10, a=(.30 + .1 * s, -.42, 1.15 + .2 * s), b=(-.30 - .1 * s, -.42, 1.15 - .2 * s), blink=9)
        dolly(u, (-1.1, -1.7, 1.35), (.35, -1.9, 1.55), (.1, 3, .75), (.0, 3, .95), 23, (-.05, .05))
        return {}
    return anim


def s_cakes(S, T):
    """Like me before sweets: Burghi at the edge of the hole with a tower of honey cakes; one for the hole, one for the mouth, one for the hole, three for the mouth; both mouths are open."""
    M.ground("mrn35", 1., furrow=.05, pits=((-.75, 1.9, .50, 2.),))
    lights()
    corn()
    b = M.burghi()
    PL = K.empty("ckp", (0, 0, 0))
    V.lathe("ckp", [(0, 0), (.20, .012), (.21, .026), (0, .02)], M.Y_G(), PL, n=60)
    CK = []
    hn, ck = K.pbr("w_hon", (.86, .40, .04), .15, coat=1.), K.pbr("w_cke", (.66, .33, .09), .85, bump=.5, bscale=40)
    for i in range(9):
        e = K.empty("cke", (0, 0, 0))
        V.lathe("cke", [(0, 0), (.085, 0), (.10, .02), (.09, .05), (0, .055)], ck, e, n=40)
        V.lathe("cke", [(.0, .060), (.070, .056), (.088, .044), (.080, .040)], hn, e, n=40)
        CK.append((e, (.09 * math.cos(2.1 * i) * (i < 5), .09 * math.sin(2.1 * i) * (i < 5), .025 + .055 * (i // 5 * 1.0 + (i > 7)))))

    def anim(t, lt, u):
        PL.location = (.42, 1.62, .78)
        ch = 0
        for i, (e, h) in enumerate(CK):
            k = seg(u, .08 + .10 * (8 - i), .19 + .10 * (8 - i))
            hole = (8 - i) in (0, 2)
            a = Vector((.42 + h[0], 1.62 + h[1], .78 + h[2]))
            z = Vector((-.75, 1.9, -1.5)) if hole else Vector((.05, 1.62, 1.12))
            p = a.lerp(z, k)
            e.location = (p.x, p.y, p.z + (.7 if hole else .30) * math.sin(PI * k * (.8 if hole else 1)))
            s = 1 if hole else 1 - seg(k, .85, 1)
            e.scale, e.rotation_euler = (s + 1e-4,) * 3, (5 * k, 0, 0)
            ch += (not hole) * math.sin(PI * seg(k, .6, 1.))
        bu(T, t, lt, b, .06, 2.0, .05, z=.03 + .02 * ch, look=(.35, -.15 + .3 * ch), wide=1.1, brow=.8, nod=.04 * math.sin(16 * t), tilt=.06, arms=(1.8 + .5 * math.sin(13 * t), 1.2), blink=lt - 1.5)
        dolly(u, (-.85, -.75, 1.15), (-.20, -.55, 1.20), (-.10, 1.9, .82), (-.05, 1.9, .88), 22, (-.05, .05))
        return {}
    return anim


def s_children(S, T):
    """The children played there, because it was warm: a blue green evening; two children, a hen and a kid of a dog sit round the hole as round a stove, hands to the warm air that trembles; the hen shuts its eyes."""
    M.ground("nit35", 1.1, furrow=.04, pits=((0, 2.5, .62, 2.),))
    K.light("AREA", (-2.2, -.8, 2.4), 46, (.62, 1, .80), .9, (0, 2.4, .5)).visible_glossy = False
    K.light("AREA", (0, 2.5, -.4), 46, (1, .50, .16), .7, (0, 2.5, 3)).visible_glossy = False
    K.light("POINT", (0, 2.3, .25), 14, (1, .52, .18), .3).visible_glossy = False
    corn(y=5.6)
    c1, c2 = M.boy((-.95, 2.65, 0), .95, .66), M.boy((.90, 2.85, 0), -.95, .60)
    c3 = M.boy((.0, 3.45, 0), 0, .63)
    hn = L.hen((.75, 1.95, .0), -1.0, .7)
    dg, act = W.dog(None, .62)
    dg.location, dg.rotation_euler = (-.72, 1.85, 0), (0, 0, 1.2)
    D = W.Dots(140, (1, .55, .18), 1.2, "wrm")
    r = np.random.default_rng(3).random((140, 4))

    def anim(t, lt, u):
        for i, c in enumerate((c1, c2, c3)):
            s = .04 * math.sin(4 * t + i)
            c.pose(t, look=(0, -.4), nod=.12, tilt=.06 * math.sin(1.4 * t + i), a=(.24, -.50, .98 + s), b=(-.24, -.50, .98 - s), blink=lt - .7 - .5 * i)
        act(t, look=(0, -.4), nod=.1)
        q = (r[:, 0] + .25 * t) % 1
        D.set(np.stack([.5 * (r[:, 1] - .5) * (1 + q) + .06 * np.sin(5 * t + 9 * r[:, 3]), 2.5 + .5 * (r[:, 2] - .5), 1.5 * q - .1], -1), .006 * r[:, 3] * np.sin(PI * q))
        dolly(u, (1.05, -.65, 1.45), (-.45, -.55, 1.20), (.0, 2.6, .42), (.0, 2.6, .45), 23, (.05, -.05))
        return {}
    return anim


def s_socks(S, T):
    """A warm hole, and nobody asked why? Burghi reads a thermometer as long as an arm that he pulls out of the hole: the red climbs and climbs, out at the top: pling; behind, socks dry on a line over the hole."""
    M.ground("mrn35", 1., furrow=.05, pits=((-.45, 2.6, .55, 2.),))
    lights()
    corn()
    b = M.burghi()
    for x in (-1.45, .55):
        cyl(O.WOOD(0), None, (x, 2.75, .75), .028, 1.5)
    K.tube("lin", [(-1.45, 2.75, 1.42), (-.45, 2.75, 1.34), (.55, 2.75, 1.42)], .006, CREAM_())
    SK = []
    for i, m in enumerate((U.TERRA(), M.Y_G(), U.SAFF())):
        e = K.empty("sck", (-1.05 + .55 * i, 2.75, 1.36))
        K.tube("sck", [(0, 0, 0), (0, 0, -.22), (.03, 0, -.30), (.14, 0, -.32)], .050, m, e, [1, .95, 1, .9])
        SK.append(e)
    th = K.empty("thm", (0, 0, 0))
    cyl(K.pbr("w_ogl", (1, .92, .72), .06, coat=1., alpha=.3), th, (0, 0, .48), .040, .95)
    ball(glow("w_mer", (.95, .07, .010), .6), th, (0, 0, 0), .062)
    mc = cyl(glow("w_mer", (.95, .07, .010), .6), th, (0, -.0, 0), .018, 1.)
    for i in range(8):
        box(O.INK(), th, (.030, -.034, .16 + .10 * i), (.03, .004, .008), bevel=0)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25))
        h = .12 + .82 * seg(u, .22, .68)
        mc.scale.z, mc.location.z = h, h / 2
        for i, e in enumerate(SK):
            e.rotation_euler = (.22 * math.sin(5 * t + i), .15 * math.sin(4 * t + i), 0)
        q = seg(u, .66, .72)
        bu(T, t, lt, b, .55 - .2 * q, 2.0, -.25, z=.03, look=(-.30, lerp(-.2, .15, seg(u, .3, .7))), wide=1.1 + .45 * q, brow=.2 + .75 * q, tilt=-.05, arms=(2.2 * q + 1.2, 1.9), blink=lt - 1.)
        th.location, th.rotation_euler = (-.10, 1.72, lerp(-.5, .55, k) + .02 * q * math.sin(50 * t)), (0, -.12, 0)
        dolly(u, (-.75, -.95, 1.05), (-.05, -.55, 1.15), (.05, 2.1, .90), (.10, 2.1, .98), 22, (-.05, .05))
        return {}
    return anim


def s_listen(S, T):
    """They heard rocks fall under the earth: the ground cut open: above, a child with an ear on the grass; below, dark rock: a big stone comes loose, falls from ledge to ledge, down into a red dusk; a second one."""
    P.air("nit35", .7)
    d = M.Deep(5., 3.2, 3, .3, es=.6)
    box(M.ERDE(), None, (0, 6.2, -.05), (14, 6.2, .12), bevel=.02)
    for i in range(18):
        M.maize((-4 + .47 * i, 4.6 + .4 * math.sin(3 * i), 0), 1.6, i)
    c = M.boy((-.95, 3.55, .16), 0, .72)
    c.R.rotation_euler = (0, PI / 2 - .12, .15)
    K.light("AREA", (-2.4, -.6, .8), 90, (.62, 1, .80), 1.2, (0, 3.2, -1.2)).visible_glossy = False
    K.light("AREA", (1.6, 1.0, -4.4), 70, (1, .34, .07), 1.2, (0, 3.2, -2.5)).visible_glossy = False
    bk = K.pbr("w_dsr", (.19, .11, .055), .95, bump=.8, bscale=9)
    RK = []
    for i in range(3):
        o = K.prim("ico_sphere", "flr", bk, None, loc=(0, 0, -30), scale=(.24 - .04 * i,) * 3, subdivisions=2)
        for p in o.data.polygons:
            p.use_smooth = False
        RK.append(o)
    LG = [(-.8, -.9), (.5, -1.7), (-.4, -2.6), (.7, -3.5), (0, -5.4)]
    for x, z in LG[:-1]:
        ball(K.pbr("w_dst", (.10, .060, .034), .95, bump=.8, bscale=9), None, (x, 3.05, z - .30), (.42, .30, .13), (0, .2 if x < 0 else -.2, 0))

    def anim(t, lt, u):
        d.set(t, .10 + .06 * u)
        c.pose(t, look=(0, .1), wide=.9, brow=.7, a=(.30, -.2, .80), b=(-.22, -.34, 1.10), blink=lt - 1.)
        for i, o in enumerate(RK):
            q = (u * 1.25 - .10 - .24 * i) / .62
            if 0 <= q < 1:
                s = q * 4
                j = int(s)
                f = s - j
                (x0, z0), (x1, z1) = LG[j], LG[j + 1]
                o.location = (lerp(x0, x1, f), 2.78, lerp(z0, z1, f * f) + .35 * f * (1 - f))
                o.rotation_euler = (3 * s, 5 * s, 0)
            else:
                o.location = (LG[0][0], 2.78, LG[0][1]) if q < 0 and i == 0 else (0, 0, -30)
        k = ease(seg(u, .12, .85))
        cam((lerp(-.75, .15, k), lerp(-.6, -1.2, k), lerp(.45, -2.0, k)), (lerp(-.75, .1, k), 3.2, lerp(.10, -2.5, k)), lerp(24, 20, k), roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_below(S, T):
    """Who lives down there? Burghi lets a lamp down on a cord: smaller, smaller, a star in the dark; then it stops... and far, far below another light, orange, slowly opens, and shuts: like an eye."""
    P.air("nit35", .5)
    a, q = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0, 1, 130))
    n = CO.noise(4 * np.cos(a), 4 * np.sin(a) + 14 * q, 3)
    rr = (.62 + 1.1 * q) * (1 + .17 * n)
    K.mesh("sft", np.stack([rr * np.cos(a), 2.3 + rr * np.sin(a), .02 - 9 * q], -1).reshape(-1, 3), OK.grid(90, 130), M.ERDE())
    s, w = np.meshgrid(np.linspace(.60, 6, 40), np.linspace(0, 2 * PI, 80))
    K.mesh("rim", np.stack([s * np.cos(w), 2.3 + s * np.sin(w), .02 + .10 * np.exp(-((s - .85) / .22) ** 2) + .03 * CO.noise(s * np.cos(w), s * np.sin(w), 2)], -1).reshape(-1, 3), OK.grid(40, 80), M.ERDE())
    b = M.burghi()
    lm, lf = M.lamp((0, 0, 0), .9, 22)
    cd = K.tube("crd", [(0, 2.3, 1.), (0, 2.3, -1)], .008, CREAM_())
    ey = ball(glow("w_eye", (1, .20, .012), 2.2), None, (.0, 2.3, -8.6), (.62, .62, .1))
    el = K.light("POINT", (0, 2.3, -7.6), 0, (1, .32, .05), .4)
    el.visible_glossy = False
    ball(mat("w_btm", (.012, .008, .005), 1), None, (0, 2.3, -9.3), (3, 3, .1))
    K.light("AREA", (-1.6, .2, 2.2), 70, (.8, 1, .72), .9, (0, 2.6, .4)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .05, .62))
        z = lerp(.55, -6.2, k)
        lm.location, lm.rotation_euler = (.06 * math.sin(2 * t), 2.3, z), (0, .1 * math.sin(2.3 * t), 0)
        lf(1, t)
        A.pts(cd, [(.02, 2.28, 1.02), (.06 * math.sin(2 * t), 2.3, z + .28)])
        e = seg(u, .66, .78) * (1 - .97 * math.sin(PI * seg(u, .84, .92)))
        ey.scale = (.62, .62 * e + .001, .1)
        el.data.energy = 260 * e
        bu(T, t, lt, b, .0, 2.98, 0, z=.12, look=(0, -.95), wide=1.2 + .3 * e, brow=.6 + .35 * e, nod=.42, arms=(1.75, 1.75), blink=lt - 1.2)
        cam((lerp(.35, .02, k), lerp(1.2, 2.05, k), lerp(1.9, 2.75, k)), (0, lerp(2.6, 2.34, k), lerp(.5, -4, k)), lerp(22, 25, k), roll=.06 - .12 * u)
        return {}
    return anim
