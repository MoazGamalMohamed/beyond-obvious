"""FILM 11, scene 12: a town without children. One box of the form is left, and nobody fits into it.

Lines: 0 B everything is ready. One box remains | 1 Z which box? | 2 B the children's box. How many small trunks are there? | 3 Z that is the right question. Look for them | 4 B an old man... an old man... an old one... an old man... |
5 B Ziad... there is not one single child! | 6 Z in most of the wood nobody grows up | 7 B a whole town without children? | 8 Z they are born every spring. Then they vanish in the night | 9 B vanish?! Who takes them?!
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import sea5 as Z5
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    from sea4 import tag_plane
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(6, 8, "Rogers & McAvoy 2018, PLOS ONE")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_ready)), dict(t0=w(1) - .3, f=live(s_which)), dict(t0=w(2) - .3, f=live(s_box)), dict(t0=w(3) - .3, f=live(s_right)), dict(t0=w(4) - .3, f=live(s_old)), dict(t0=w(5) - .3, f=live(s_none)),
            dict(t0=w(6) - .3, f=live(s_marks)), dict(t0=w(7) - .3, f=live(s_town)), dict(t0=w(8) - .3, f=live(s_born)), dict(t0=w(9) - .3, f=live(s_who))]


def scroll(w=.70, y0=.25, y1=-3.2, top=.80, n=60):
    """The long form: runs over the desk, down to the ground and toward us. Returns the function s -> point for s in 0..1."""
    L = [(0, .55, top), (0, y0 - .30, top + .004), (0, y0 - .52, top - .10), (0, y0 - .58, .30), (0, y0 - .70, .06), (0, y0 - 1.0, .035), (0, y1, .03)]
    A = np.array(L)
    D = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(A, axis=0), axis=1))])
    at = lambda s: np.array([np.interp(s * D[-1], D, A[:, k]) for k in range(3)])
    v = []
    for i in range(n):
        p = (at(max(0, i / (n - 1) - .012)) + at(i / (n - 1)) + at(min(1, i / (n - 1) + .012))) / 3
        v += [(-w / 2, p[1], p[2]), (w / 2, p[1], p[2])]
    K.mesh("scr", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], G.PAPER(), None).modifiers.new("t", "SOLIDIFY").thickness = .006
    return at


def s_ready(S, T):
    """Everything is ready. One box remains. The office at evening: the form has become a carpet that runs from the desk to our feet, every box ticked green; Burghi rides down along it on his wheel, stamps the last ones left and right, brakes before the one box that is empty and blinks."""
    G.office("dusk", 5, sign=True)
    G.tint()
    at = scroll(.80, .0, -3.4)
    gr, ok = K.pbr("frb", (.10, .30, .26), .8), K.pbr("grk", (.02, .42, .16), .5, emit=(.02, .5, .14), es=.3)
    BX = []
    for i in range(9):
        y = -1.05 - .22 * i
        for s in (-1, 1):
            x = s * .20
            K.prim("cube", "bx", gr, None, loc=(x, y, .040), scale=(.075, .075, .003), size=2)
            K.prim("cube", "bx", G.PAPER(), None, loc=(x, y, .042), scale=(.062, .062, .003), size=2)
            if (i, s) != (8, 1):
                BX.append(K.tube("bk", [(x - .045, y + .005, .050), (x - .012, y - .035, .050), (x + .055, y + .05, .050)], .010, ok, None))
    LB = K.prim("cube", "lb", K.pbr("blk", (1, .56, .04), .5, emit=(1, .46, .02), es=2.), None, loc=(.20, -2.81, .046), scale=(.062, .062, .003), size=2)
    b = G.burghi()
    d = T.we(0) - T.w(0) + 1.

    def anim(t, lt, u):
        s = T.amp(t, "B")
        k = ease(seg(lt, .0, d * .62))
        y = lerp(-.85, -2.42, k)
        place(b, -.02 + .10 * math.sin(lt * 9) * (k < 1), y, .04, .25 * math.sin(lt * 9) * (1 - k))
        C.act(t, s, look=(.2 * k, lerp(0, -.7, seg(lt, d * .6, d * .7))), wide=.4 + .3 * k, brow=lerp(.8, -.2, seg(lt, d * .6, d * .7)), nod=.12 * k, arms=(1.4 + .6 * abs(math.sin(lt * 9)) * (k < 1), 1.4 + .6 * abs(math.cos(lt * 9)) * (k < 1)), blink=lt - 1.9)
        for i, o in enumerate(BX):
            o.scale = (1, 1, 1) if y - .2 < -1.05 - .22 * (i // 2) + .1 or i < 4 else (.0001,) * 3
        LB.scale = (.062, .062, .003 + .006 * (math.sin(lt * 10) > 0))
        LB.hide_render = math.sin(lt * 9) < -.2
        cam((lerp(-1.0, .75, ease(u)), lerp(-4.6, -4.3, u), lerp(1.75, 1.55, u)), (.05, lerp(-.9, -2.0, k), lerp(1.0, .72, k)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_which(S, T):
    """Which box? Out of the middle of a leaning tower of forms Ziad's head appears, a sheet sticks to his cheek."""
    G.light("dusk", 1)
    G.ground("dusk")
    G.rows(3, (-3.4, -2.4, 2.5, 3.5), 2.0)
    G.tint()
    TW = [G.tower((x, y, 0), n, .46, i + 1, l) for i, (x, y, n, l) in enumerate(((-.50, .30, 47, .0), (.48, .34, 50, .0), (-1.05, .75, 34, .0), (1.05, .8, 30, 0), (.0, -.40, 32, 0)))]
    z = G.ziad((0, .12, 0), 0)
    SH = G.sheet(.16, .22, None, lines=5)
    G.lampdesk(None, (1.05, .72, .97), 1., 16)

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .35))
        z.location = (lerp(-.35, .0, k), .12, lerp(-.35, .0, k))
        hands(z, HANG, ((.42, -.12, 1.62, .4, .3), (-.42, -.12, 1.56, .4, .3)), k)
        K.face(z, brows=.8, jaw=T.amp(t, "Z"), yaw=.12 * math.sin(lt * 3), pitch=.03, blink=lt - .7)
        S3.wear(z)
        SH.location, SH.rotation_euler = (z.location.x + .17, -.05, 1.47 + z.location.z), (0, .3 + .1 * math.sin(lt * 7), .9)
        for i, o in enumerate(TW[:2]):
            o.rotation_euler.y = (-1, 1)[i] * .05 * k
        cam((lerp(.6, -.3, ease(u)), lerp(-2.5, -2.1, u), lerp(1.7, 1.55, u)), (0, 0, lerp(1.32, 1.40, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_box(S, T):
    """The children's box. How many small trunks are there? On the desk he has prepared everything for them: tiny knitted caps, a tiny stamp, a small wooden horse of twigs, a yardstick; he holds the plate up, full of hope."""
    G.light("dusk", -1)
    G.ground("dusk")
    G.rows(9, (-3.4, -2.4, -1.5, 1.5, 2.5, 3.5), 1.9)
    G.tint()
    G.stump((0, -.10, 0), .80, .72, 3)
    b = G.burghi()
    PL = K.empty("pl", (0, 0, 0))
    K.prim("cube", "pl", G.WOOD(), PL, loc=(0, .012, 0), scale=(.36, .014, .145), size=2, bevel=.012)
    tag_plane("kd", os.path.join(G.IMG, "s11_kids.png"), .33, .126, PL).location = (0, -.008, 0)
    cs = ((.70, .12, .03), (.02, .34, .26), (.88, .46, .03), (.70, .12, .03), (.02, .34, .26))
    CP = []
    for i in range(5):
        a = lerp(-2.65, -.5, i / 4)
        E = K.empty("cp", (.60 * math.cos(a), -.10 + .60 * math.sin(a), .73))
        m = K.pbr("cap%d" % (i % 3), cs[i], .95, bump=1.2, bscale=50)
        V.lathe("cp", [(.095, 0), (.09, .04), (.06, .11), (.0, .14)], m, E, n=36)
        K.prim("torus", "cp", K.pbr("cre", G.CREAM, .6), E, loc=(0, 0, .012), major_radius=.092, minor_radius=.020, major_segments=40)
        K.prim("ico_sphere", "cp", K.pbr("cre", G.CREAM, .6), E, loc=(0, 0, .15), radius=.032, subdivisions=3)
        CP.append(E)
    HO = K.empty("ho", (.0, -.52, .73))
    w = G.WOOD()
    K.prim("cylinder", "ho", K.pbr("asb2", (.80, .74, .58), .85), HO, loc=(0, 0, .13), rot=(0, PI / 2, 0), radius=.042, depth=.17, vertices=24, bevel=.01)
    for x in (-.06, .06):
        for y in (-.02, .02):
            K.tube("ho", [(x, y, .12), (x * 1.35, y * 1.8, .03)], .010, w, HO)
    K.tube("ho", [(-.12, y0, .03) for y0 in (0,)] + [(0, 0, .005), (.12, 0, .03)], .012, w, HO)
    K.tube("ho", [(.07, 0, .14), (.11, 0, .22), (.16, 0, .21)], .026, K.pbr("asb2", (.80, .74, .58), .85), HO, [1, .9, .7])
    G.lampdesk(None, (.52, .22, .72), 1., 12)
    K.light("AREA", (-1.0, -2.8, 2.2), 45, (1, .80, .50), 1., (0, 0, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, .0, .30, .20, .10 * math.sin(lt * 2))
        C.act(t, s, look=(.2 * math.sin(lt * 1.7), lerp(-.3, .1, u)), wide=.5, brow=.9, tilt=.10 * math.sin(lt * 3), arms=(1.95, 1.95), blink=lt - 1.9)
        PL.location, PL.rotation_euler = (0, -.16, 1.10 + .02 * math.sin(lt * 5)), (-.1, .04 * math.sin(lt * 4), 0)
        HO.rotation_euler.y = .16 * math.sin(lt * 6)
        for i, E in enumerate(CP):
            E.location.z = .73 + .05 * max(0, math.sin(lt * 5 - i * .9)) ** 3
        cam((lerp(-1.1, .7, ease(u)), lerp(-2.7, -2.35, u), lerp(1.95, 1.55, u)), (0, 0, lerp(1.10, 1.16, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def lantern(watt=14):
    E = K.empty("lan", (0, 0, 0))
    V.lathe("lan", [(0, -.30), (.085, -.30), (.085, -.28), (.06, -.265), (.055, -.26)], G.GOLD(), E, n=36)
    V.lathe("lan", [(.055, -.26), (.075, -.20), (.06, -.13), (.045, -.11)], K.pbr("lgl", (1, .74, .34), .2, emit=(1, .60, .16), es=4.), E, n=36)
    V.lathe("lan", [(.055, -.11), (.07, -.10), (.045, -.06), (.02, -.04), (0, -.04)], G.GOLD(), E, n=36)
    K.tube("lan", [(-.07, 0, -.28), (-.095, 0, -.18), (-.06, 0, -.05), (0, 0, .0), (.06, 0, -.05), (.095, 0, -.18), (.07, 0, -.28)], .006, G.GOLD(), E)
    L = K.light("POINT", (0, 0, 0), watt, (1, .70, .34), .06)
    L.parent, L.location = E, (0, -.12, -.18)
    return E


def s_right(S, T):
    """That is the right question. Look for them. Ziad does not smile any more; he lights a lantern, holds it out to us; behind him the wood falls dark."""
    G.light("dusk", 1)
    G.ground("dusk")
    G.rows(15, (-3.4, -2.3, -1.2, 1.2, 2.3, 3.4), 1.5)
    G.tint((.14, .30, .05), (.30, .44, .10), .05)
    z = G.ziad((0, .05, 0), 0)
    LN = lantern(20)
    SU = [o for o in bpy.data.objects if o.type == "LIGHT" and o.data.type in ("SUN", "AREA")]
    E0 = [o.data.energy for o in SU]
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .1, d * .9))
        for o, e in zip(SU, E0):
            o.data.energy = e * lerp(1, .22, k)
        g = ease(seg(lt, .1, .7))
        p = (lerp(.30, .22, g), lerp(-.20, -.52, g), lerp(1.0, 1.42, g))
        hands(z, HANG, ((p[0], p[1], p[2], .3, .1), (-.34, -.12, 1.0, .1, .6)), 1)
        LN.location = (p[0], p[1] - .05, p[2] - .02)
        LN.rotation_euler = (.12 * math.sin(lt * 3), .16 * math.sin(lt * 2.6), 0)
        K.face(z, brows=lerp(.3, -.15, k), jaw=T.amp(t, "Z"), yaw=.10 * math.sin(lt * 1.3), pitch=.03, blink=lt - 1.5)
        S3.wear(z)
        cam((lerp(-.9, .3, ease(u)), lerp(-2.8, -2.0, u), lerp(1.5, 1.42, u)), (lerp(.0, .06, u), 0, lerp(1.32, 1.44, u)), 23, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_old(S, T):
    """An old man... an old man... an old one... an old man... He races with the lantern along a row of trunks; each has bushy white brows, a beard of lichen, glasses or an ear trumpet and squints at the light."""
    G.light("night", 1)
    G.ground("dusk")
    XS = (-2.7, -.9, .9, 2.7)
    G.wood(9, 90, 16, 3.2, 28, (5, 8), None, .8)
    G.tint((.12, .28, .06), (.26, .42, .10), .05)
    G.aspens([(x, .85, 0, h) for x, h in zip(XS, (9.5, 11, 8.5, 10.5))], False, 5, 1.3)
    li, wh = K.pbr("asb2", (.70, .64, .48), .85, bump=.6, bscale=16), K.pbr("brd", (.90, .88, .78), 1., bump=1.3, bscale=22)
    q = random.Random(3)
    EY = []
    for i, x in enumerate(XS):
        r = .055 * (9.5, 11, 8.5, 10.5)[i] ** .7
        zz = (1.62, 1.75, 1.50, 1.68)[i]
        y = .85 - r * .92
        EY.append(Z5.eyes(K.empty("te", (x, y, zz)), .075, .085, 0, 0))
        for s in (-1, 1):
            K.prim("uv_sphere", "ld", li, None, loc=(x + s * .085, y - .012, zz + .045), scale=(.080, .066, .045), segments=30, ring_count=20)
            K.tube("br", [(x + s * .02, y - .075, zz + .10), (x + s * .09, y - .085, zz + .135), (x + s * .18, y - .06, zz + .06 - .05 * (i % 2))], .030, wh, None, [1.2, 1.1, .4])
        for k in range(26):
            a, l = q.uniform(-.85, .85), q.uniform(.25, .62) * (1.2 if i % 2 else .8)
            px = x + r * .95 * math.sin(a)
            py = .85 - r * 1.0 * math.cos(a)
            K.tube("bd", [(px, py, zz - .24), (px + q.uniform(-.03, .03), py - .06, zz - .24 - l * .5), (px * .8 + x * .2, py - .04, zz - .24 - l)], .030, wh, None, [1.1, 1., .15])
        K.prim("ico_sphere", "ns", li, None, loc=(x, y - .06, zz - .09), scale=(.05, .07, .06), subdivisions=4)
        if i in (0, 3):
            for s in (-1, 1):
                K.prim("torus", "gg", G.GOLD(), None, loc=(x + s * .085, y - .085, zz), rot=(PI / 2, 0, 0), major_radius=.082, minor_radius=.008, major_segments=40)
        if i == 2:
            E = K.empty("et", (x + r, .80, zz + .02))
            E.rotation_euler = (0, .9, .4)
            V.lathe("et", [(.02, 0), (.025, .12), (.06, .24), (.13, .32)], G.GOLD(), E, n=36)
    b = G.burghi()
    LN = lantern(26)
    d = T.we(4) - T.w(4)
    H = [.3 + d * f for f in (0, .27, .54, .79)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        i = max(0, sum(lt >= h - .30 for h in H) - 1)
        a = XS[max(0, i - 1)] if i else XS[0] - .8
        x = lerp(a, XS[i], ease(seg(lt, H[i] - .30, H[i] + .02)))
        mv = 1 - abs(2 * seg(lt, H[i] - .30, H[i] + .02) - 1)
        place(b, x - .42, -.22, .04 * mv, lerp(.75, 1.5, mv))
        C.act(t, s, look=(.3, .5), wide=.6, brow=lerp(.4, -.6, i / 3), nod=-.08, tilt=.15 * mv, arms=(2.35, 1.3), blink=lt - 1.45)
        G.hold(b, LN, 1, (.02, -.03, .06), (0, .3 * mv, 0))
        for k, e in enumerate(EY):
            on = seg(lt, H[k] - .15, H[k] + .1)
            Z5.look(e, lerp(0, max(-1, min(1, (x - .3 - XS[k]) * 1.1)), on), -.2 * on, .075, 0 if on < .2 else 9, -.35 + .1 * on)
        cx = lerp(XS[0] - .1, XS[3] - .1, ease(seg(lt, H[0], H[3] + .1)))
        cam((cx + lerp(-.7, .4, u), lerp(-2.5, -2.35, u), lerp(1.55, 1.35, u)), (cx - .10, 0, 1.36), 21, roll=.06 * math.sin(lt * 1.6))
        return {}
    return anim


def s_none(S, T):
    """There is not one single child! The playground of the wood at night: a swing hangs between two trunks and swings by itself, squeaking; a seesaw, a slide of bark, all of it far too small and quite empty; in the middle Burghi, small, with his lantern."""
    G.light("night", -1)
    G.ground("dusk")
    G.rows(21, (-4.2, -3.2, 3.2, 4.2), 2.2, 130)
    G.aspens([(-1.75, .7, 0, 7), (-.75, .75, 0, 7)], False, 6, 1.)
    G.tint((.12, .28, .06), (.26, .42, .10), .05)
    K.tube("sg", [(-1.70, .60, 1.55), (-1.25, .58, 1.50), (-.80, .60, 1.55)], .028, G.WOOD(), None)
    SW = K.empty("sw", (-1.25, .58, 1.50))
    for s in (-1, 1):
        K.tube("sg", [(s * .15, 0, 0), (s * .15, 0, -1.05)], .010, K.pbr("rop", (.70, .52, .28), .95), SW)
    K.prim("cube", "sg", K.pbr("prt", G.RED, .5), SW, loc=(0, 0, -1.05), scale=(.20, .085, .015), size=2, bevel=.01)
    SE = K.empty("se", (1.15, .55, .24))
    K.prim("cube", "sg", K.pbr("ylw", (.92, .54, .04), .5), SE, scale=(.72, .085, .018), size=2, bevel=.012)
    for s in (-1, 1):
        K.tube("sg", [(s * .52, -.06, .02), (s * .52, -.06, .13), (s * .52, .06, .13), (s * .52, .06, .02)], .012, G.GOLD(), SE)
    K.prim("cone", "sg", G.WOOD(), None, loc=(1.15, .55, .11), radius1=.14, radius2=.04, depth=.24, vertices=30)
    SL = K.mesh("sl", [(1.9 + .85 * g, 1.5 + (.18 * s), 1.05 * (1 - g) ** 1.5 + .06 + (.07 if abs(s) == 1 else 0)) for g in np.linspace(0, 1, 16) for s in (-1, -.8, .8, 1)], [(4 * i + k, 4 * i + k + 1, 4 * i + k + 5, 4 * i + k + 4) for i in range(15) for k in range(3)], K.pbr("slg", (.03, .40, .30), .3, coat=.5), None)
    SL.modifiers.new("t", "SOLIDIFY").thickness = .02
    for zz in (.25, .5, .75, 1.0):
        K.tube("sl", [(1.84 - .12 * (1 - zz), 1.36, zz), (1.84 - .12 * (1 - zz), 1.64, zz)], .016, G.WOOD(), None)
    for y in (1.36, 1.64):
        K.tube("sl", [(1.70, y, 0), (1.86, y, 1.15)], .020, G.WOOD(), None)
    b = G.burghi()
    LN = lantern(30)
    K.light("AREA", (.8, -3.6, 3.6), 210, (.62, 1., .88), 2., (0, .6, .6)).visible_glossy = False
    fg = G.falling(18, 6, ((-3, 3), (-1, 3), (0, 3.5)))
    G.tint((.12, .28, .06), (.26, .42, .10), .05)

    def anim(t, lt, u):
        fg(t)
        s = T.amp(t, "B")
        SW.rotation_euler.x = .42 * math.sin(lt * 2.6)
        SE.rotation_euler.y = .20 * math.sin(lt * 1.5)
        place(b, .05, .05, 0, .9 * math.sin(lt * 1.5))
        C.act(t, s, look=(.6 * math.sin(lt * 1.5 + .4), .0), wide=.9, brow=-.9, tilt=.06, arms=(2.0, 1.1), blink=lt - 1.5)
        G.hold(b, LN, 1, (.02, -.03, .0), (0, .1 * math.sin(lt * 3), 0))
        cam((lerp(-.6, .5, ease(u)), lerp(-3.4, -5.0, u), lerp(1.25, 2.1, u)), (.05, .3, lerp(1.0, .92, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_marks(S, T):
    """In most of the wood nobody grows up. A measuring board on a trunk as in a nursery: hundred little notches crowd at the height of a hand, above them two metres of nothing; Ziad's hand runs up along the empty wood; next to it a stub with bitten tops."""
    G.light("night", 1)
    G.ground("dusk")
    G.rows(27, (-3.4, -2.4, 2.5, 3.5), 2.0, 130)
    G.aspens([(.50, .72, 0, 11)], False, 6, 1.2)
    G.tint((.12, .28, .06), (.26, .42, .10), .05)
    R = .055 * 11 ** .7
    B = K.empty("bd", (.50, .72 - R - .05, 0))
    K.prim("cube", "bd", K.pbr("bdw", (.90, .74, .44), .6, bump=.3, bscale=8), B, loc=(0, .02, 1.12), scale=(.135, .014, 1.02), size=2, bevel=.012)
    for i in range(20):
        K.prim("cube", "bd", G.INK(), B, loc=(-.135 + (.035 if i % 5 else .055), .004, .16 + .1 * i), scale=(.035 if i % 5 else .055, .004, .004), size=2)
    q = random.Random(4)
    for i in range(26):
        zz = .24 + abs(q.gauss(0, .13))
        K.prim("cube", "bd", K.pbr("prt", G.RED, .5), B, loc=(.055 + q.uniform(-.02, .02), .002, zz), rot=(0, q.uniform(-.1, .1), 0), scale=(.045, .004, .005), size=2)
    st = K.pbr("shs", (.42, .50, .10), .6, sss=.2)
    for i in range(16):
        x, y, h = q.uniform(-.35, 1.35), q.uniform(-.35, .10), q.uniform(.08, .20)
        K.prim("cylinder", "st", st, None, loc=(x, y, h / 2), rot=(q.uniform(-.1, .1), q.uniform(-.1, .1), 0), radius=.014, depth=h, vertices=14)
        K.prim("cylinder", "st", K.pbr("stt", (.72, .86, .36), .6, emit=(.4, .7, .1), es=.3), None, loc=(x, y, h), rot=(.3, .2, 0), radius=.0145, depth=.012, vertices=14)
    z = G.ziad((-.28, .10, 0), .45)
    LN = lantern(22)
    K.light("AREA", (-1.6, -3.2, 2.2), 70, (.80, 1., .86), 1.4, (0, 0, 1.2)).visible_glossy = False
    d = T.we(6) - T.w(6) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .2, d * .85))
        zz = lerp(.95, 1.72, k)
        hands(z, HANG, ((.62, -.02, zz, .5, .3), (-.30, -.34, 1.12, .3, .1)), ease(seg(lt, 0, .3)))
        LN.location = (z.location.x - .30, -.30, 1.08)
        LN.rotation_euler.y = .1 * math.sin(lt * 3)
        K.face(z, brows=lerp(.0, -.1, k), jaw=T.amp(t, "Z"), yaw=lerp(.45, -.1, ease(seg(lt, d * .6, d * .8))), pitch=lerp(.16, -.05, k), blink=lt - 1.3)
        S3.wear(z)
        cam((lerp(1.2, -.4, ease(u)), lerp(-2.6, -3.0, u), lerp(.65, 1.45, u)), (.16, .1, lerp(.80, 1.18, ease(u))), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_town(S, T):
    """A whole town without children? From high above between the crowns: straight cream trunks stand to the horizon in moonlight; down in the middle a tiny circle of lantern light and he turns in it, arms out."""
    G.light("night", 1)
    G.ground("dusk")
    G.wood(33, 190, 14, -1.5, 30, (6, 9), lambda a, b: a * a + (b - 1.0) ** 2 < 2.2 or (abs(a) < 1.5 and b < 1.2), .55)
    G.tint((.12, .28, .06), (.26, .42, .10), .05)
    b = G.burghi()
    LN = lantern(60)
    K.light("POINT", (0, .4, 2.2), 70, (1, .72, .38), .3)
    K.light("AREA", (-3, -2, 9), 700, (.62, 1., .88), 3., (0, 3, 0)).visible_glossy = False
    fl = G.fireflies(40, 8, ((-6, 6), (-1, 10), (.3, 4)))

    def anim(t, lt, u):
        fl(t)
        s = T.amp(t, "B")
        place(b, 0, 1.0, 0, lt * 1.5)
        C.act(t, s, look=(0, .6), wide=.9, brow=-.6, nod=-.25, arms=(2.0, 2.0), blink=lt - 1.)
        G.hold(b, LN, 1, (.02, -.03, .0), (0, .1 * math.sin(lt * 3), 0))
        cam((lerp(-.9, .9, ease(u)), lerp(-1.4, -2.6, u), lerp(2.4, 4.6, ease(u))), (0, lerp(1.1, 1.8, u), lerp(1.1, .9, u)), 20, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_born(S, T):
    """They are born every spring. Then they vanish in the night. In day light green spears shoot up everywhere round Ziad, tremble and laugh; then the light goes, and one after another is gone, with a small dry snap; at the end he stands alone among stumps."""
    G.light("spring", -1)
    G.ground("spring")
    G.rows(39, (-3.6, -2.6, 2.7, 3.7), 2.2, 130)
    G.tint()
    q = random.Random(12)
    S_, st = [], K.pbr("shs", (.42, .50, .10), .6, sss=.2)
    while len(S_) < 34:
        x, y = q.uniform(-2.0, 2.0), q.uniform(-1.05, 1.5)
        if abs(x + .15) < .32 and y > -.45:
            continue
        E, L = G.shoot((x, y, 0), q.uniform(.38, .62), len(S_))
        h = q.uniform(.05, .10)
        K.prim("cylinder", "st", st, None, loc=(x, y, h / 2 - .01), radius=.014, depth=h, vertices=12)
        S_.append((E, L, q.random(), q.random()))
    z = G.ziad((-.15, .15, 0), 0)
    LT = [o for o in bpy.data.objects if o.type == "LIGHT"]
    E0 = [o.data.energy for o in LT]
    MO = K.light("AREA", (2.0, -2.8, 3.0), 0, (.55, .95, .85), 1.5, (0, 0, .8))
    wd = bpy.context.scene.world.node_tree.nodes["Background"].inputs[1]
    w0 = wd.default_value
    ND = K.prim("plane", "nd", K.pbr("ndm", (.004, .018, .022), 1.), None, loc=(0, 30, 8), rot=(PI / 2, 0, 0), size=120)
    FL = W.Dots(34, (.75, 1., .35), 3., "snp")
    d = T.we(8) - T.w(8) + .4
    tn = d * .52

    def anim(t, lt, u):
        n = ease(seg(lt, tn - .15, tn + .45))
        for o, e in zip(LT, E0):
            o.data.energy = e * lerp(1, .05, n)
        MO.data.energy = 130 * n
        wd.default_value = w0 * lerp(1, .12, n)
        ND.location.z = lerp(100, 8, n)
        G.shiver([(E, L) for E, L, *_ in S_], t, 1)
        ps, rs = [], []
        for E, L, a, b_ in S_:
            g = ease(seg(lt, .05 + .8 * a, .05 + .8 * a + .5))
            tv = tn + .35 + (d - tn - .65) * b_
            on = lt < tv
            k = g * (1 + .15 * math.sin(min(1, max(0, lt - .5 - .8 * a) * 3) * PI)) * on
            E.scale = (max(k, .0001),) * 3
            ps.append(E.location + Vector((0, 0, .12)))
            rs.append(.035 * max(0, 1 - (lt - tv) * 6) * (lt >= tv) + .00001)
        FL.set(ps, rs)
        hands(z, HANG, ((.40, -.24, lerp(1.32, 1.05, n), .6, .6), (-.40, -.24, lerp(1.32, 1.05, n), .6, .6)), ease(seg(lt, .1, .5)))
        K.face(z, brows=lerp(.8, -.2, n), jaw=T.amp(t, "Z"), yaw=.25 * math.sin(lt * 1.6), pitch=lerp(.05, .18, n), blink=lt - tn)
        S3.wear(z)
        cam((lerp(1.2, -.7, ease(u)), lerp(-3.0, -3.5, u), lerp(1.0, 1.5, u)), (0, .1, lerp(.80, .92, u)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_who(S, T):
    """Vanish?! Who takes them?! His face quite close above the lantern; behind him, first left, then right, then above, pairs of glowing eyes open in the black and close as soon as he turns."""
    G.light("night", -1)
    G.ground("dusk")
    G.rows(45, (-3.4, -2.4, -1.3, 1.3, 2.4, 3.4), 1.7, 130)
    G.tint((.10, .24, .05), (.22, .36, .08), .04)
    b = G.burghi()
    LN = lantern(16)
    EY = []
    m = K.pbr("gey", (.8, 1., .35), .4, emit=(.75, 1., .22), es=4.)
    for x, y, z_ in ((-1.05, 1.5, 1.05), (.98, 1.6, 1.30), (-.62, 2.0, 1.72), (.62, 2.2, 1.0), (1.7, 2.0, 1.75), (-1.8, 1.9, 1.5)):
        E = K.empty("ge", (x, y, z_))
        for s in (-1, 1):
            K.prim("ico_sphere", "ge", m, E, loc=(s * .075, 0, 0), scale=(.042, .02, .036), subdivisions=4)
        EY.append(E)
    d = T.we(9) - T.w(9) + .9

    def anim(t, lt, u):
        s = T.amp(t, "B")
        c = math.sin(lt * 2.9 + .4)
        place(b, 0, -.12, 0, .55 * c)
        C.act(t, s, look=(.7 * c, .1), wide=1., brow=-.9, yaw=.2 * c, tilt=.05 * math.sin(lt * 23), arms=(2.25, 2.6), blink=9, shake=.8)
        G.hold(b, LN, 1, (.0, -.10, .02), (0, .1 * math.sin(lt * 20), 0))
        for i, E in enumerate(EY):
            sd = -1 if E.location.x < 0 else 1
            o = ease(seg(-c * sd, .15, .5)) if lt < d * .72 else ease(seg(lt, d * .72 + .04 * i, d * .80 + .04 * i))
            E.scale = (1, 1, max(.001, o * (0 if (lt * 1.3 + i * .37) % 1 > .93 else 1)))
        cam((lerp(-.6, .25, ease(u)), lerp(-2.3, -1.9, u), lerp(1.05, 1.35, u)), (0, 0, lerp(1.34, 1.40, u)), 23, roll=lerp(-.09, .07, u))
        return {}
    return anim
