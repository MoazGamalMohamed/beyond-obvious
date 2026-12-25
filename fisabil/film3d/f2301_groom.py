"""FILM 23, scene 1: a groom that does not breathe.

Lines: 0 Z this frog does not breathe, and its heart does not beat | 1 B but its wedding is in spring! | 2 Z what wedding? | 3 B I am the wedding planner! I booked the pond, I brought the cake. And the groom... froze! (tock, tock) |
4 Z he is hard as a stone | 5 B what do I tell the bride?! | 6 Z tell her the truth: he will come on time | 7 B and how will he come? His heart does not work!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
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
SOURCES = [(0, 0, "National Park Service"), (4, 4, "National Park Service")]


def shots(T):
    w, e = T.w, T.we
    m0 = w(0) + (e(0) - w(0)) * .52
    m3 = w(3) + (e(3) - w(3)) * .40
    f3 = w(3) + (e(3) - w(3)) * .74
    return [dict(t0=0, f=live(s_leaf)), dict(t0=w(0) - .2, f=live(s_breath)), dict(t0=m0, f=live(s_listen)), dict(t0=w(1) - .3, f=live(s_wedding)), dict(t0=w(2) - .3, f=live(s_which)), dict(t0=w(3) - .3, f=live(s_planner)), dict(t0=m3, f=live(s_things)), dict(t0=f3, f=live(s_frozen)),
            dict(t0=e(3) + .1, f=live(s_tock)), dict(t0=w(4) - .3, f=live(s_stone)), dict(t0=w(5) - .3, f=live(s_bride)), dict(t0=w(6) - .3, f=live(s_truth)), dict(t0=w(7) - .3, f=live(s_how))]


def night(seed=1, k=1., fall=.7, clear=1.5, near=2.6, trees=13):
    """The snow wood at night. Returns (height, falling snow)."""
    h = X.wood("snow", "wnight", k, seed, trees=trees, clear=clear, near=near)
    S_ = X.Fall(460, ((-4, 4), (-1.2, 6), 4.), seed=seed)
    return h, S_


def claw(s):
    return bpy.data.objects["b_hand.%d" % s].matrix_world.translation


def s_leaf(S, T):
    """Night, snow. A lantern swings over white hummocks; one of them is a leaf; a hand of light stops; wind takes the leaf away: under it sits a small frog in a bow tie, white with frost, eyes like milk glass."""
    h, SN = night(2, .9)
    F = X.Frog((0, .30, h(0, .3) + .01), .35, .62)
    L_ = X.leaf(None, (0, .3, .3), .24, 1)
    CL, LL, fl = X.candlelamp(watt=30)

    def anim(t, lt, u):
        SN(t, .8, .4)
        F.set(ice=1)
        k = ease(seg(u, .48, .74))
        L_.location = (lerp(.0, 1.5, k), lerp(.27, .9, k), lerp(.24, 1.2, k) + .30 * math.sin(PI * k))
        L_.rotation_euler = (.10 + 2.5 * k, .12 + 3.2 * k, .5 + 2 * k)
        a = lerp(-1.25, -.42, ease(seg(u, 0, .45)))
        CL.location = (a + .05 * math.sin(lt * 3), -.05, .52 + .03 * math.sin(lt * 2.2))
        CL.rotation_euler = (.10 * math.sin(lt * 3), .18 * math.sin(lt * 2.6), 0)
        LL.data.energy = 30 * (1 + .10 * math.sin(lt * 17))
        cam((lerp(-1.0, .22, ease(u)), lerp(-1.75, -.80, ease(u)), lerp(.75, .38, ease(u))), (lerp(-.35, .0, ease(u)), .3, lerp(.20, .16, u)), 27, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_breath(S, T):
    """It does not breathe. Ziad kneels behind it, his breath a small cloud in the lamplight; before the frog's nostrils a feather hangs on a thread: it does not stir."""
    h, SN = night(3, .9)
    F = X.Frog((.05, -.05, h(0, 0) + .01), .25, .62)
    z = X.ziad((0, 0, 0), 0, cap=True)
    CL, LL, fl = X.candlelamp((-.50, -.05, h(-.5, 0)), watt=34)
    fe = mat("x_fea", (.70, .60, .36), .8)
    E = K.empty("fe", (0, 0, 0))
    K.tube("fe", [(0, 0, 0), (0, 0, -.40)], .0016, X.INK(), E)
    for i in range(16):
        f = i / 15
        for q in (-1, 1):
            K.tube("fe", [(0, 0, -.40 - .13 * f), (q * .030 * math.sin(PI * min(1, .15 + f)), 0, -.43 - .13 * f)], .0022, fe, E, [1, .4])
    n = 120
    D_ = W.Dots(n, (.70, .80, .66), .25, "br")
    r_ = np.random.default_rng(2).random((n, 4))
    A.key(.45, (0, .2, .7), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .7)
        F.set(ice=1)
        g = math.sin(lt * 1.7)
        z.location, z.rotation_euler = (.42, .62, -.62), (.26, 0, -.15)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.24, -.52, 1.16 + .004 * g, .1, .7), 1, yaw=-.12, pitch=.28, brows=.7, blink=lt - 1.2)
        bpy.context.view_layer.update()
        p = z.matrix_world @ Vector((-.24, -.54, 1.14))
        E.location = (F.E.location.x + .035, -.225, p.z)
        E.rotation_euler = (0, .006 * g, 0)
        f = (lt * .45 + .2 * r_[:, 0]) % 1
        q_ = z.matrix_world @ Vector((0, -.22, 1.46))
        D_.set(np.column_stack([q_.x - .20 * f + .10 * f * (r_[:, 1] - .5), q_.y - .25 * f, q_.z - .02 + .13 * f + .10 * f * (r_[:, 2] - .5)]), .009 * (1 - f) * f * 4 * r_[:, 3] + 1e-5)
        cam((lerp(-.65, .10, ease(u)), lerp(-2.0, -1.65, u), lerp(.55, .60, u)), (lerp(.10, .12, u), .1, lerp(.50, .44, u)), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_listen(S, T):
    """And its heart does not beat. A brass heart gauge: a cable with a small suction cup on the frosty side, a round dial; the needle lies still; Ziad taps the glass; it lies still."""
    h, SN = night(4, .9)
    F = X.Frog((-.25, .05, h(0, 0) + .01), .55, .62)
    G = K.empty("ga", (.27, .02, .235))
    G.rotation_euler = (-.12, 0, -.10)
    K.prim("cylinder", "ga", X.BRASS(), G, rot=(PI / 2, 0, 0), radius=.205, depth=.08, vertices=90, bevel=.012)
    K.prim("cylinder", "ga", X.CREAM(), G, loc=(0, -.043, 0), rot=(PI / 2, 0, 0), radius=.180, depth=.006, vertices=90)
    for i in range(21):
        a = -2.1 + 4.2 * i / 20
        K.prim("cube", "ga", X.INK(), G, loc=(.155 * math.sin(a), -.048, .155 * math.cos(a)), rot=(0, a, 0), scale=(.0022, .001, .016 if i % 5 == 0 else .008), size=2)
    K.tube("ga", [(.155 * math.sin(a) * .84, -.048, .155 * math.cos(a) * .84) for a in np.linspace(.9, 2.1, 20)], .005, mat("x_red", (.46, .06, .012), .5), G)
    ND = K.empty("nd", (0, -.053, 0), G)
    K.prim("cube", "ga", mat("x_red", (.46, .06, .012), .5), ND, loc=(0, 0, .055), scale=(.004, .0015, .070), size=2)
    K.prim("cylinder", "ga", X.BRASS(), ND, rot=(PI / 2, 0, 0), radius=.016, depth=.012, vertices=24)
    for q in (-1, 1):
        K.prim("uv_sphere", "ga", X.BRASS(), G, loc=(q * .12, .0, -.20), radius=.028, segments=20, ring_count=12)
    K.tube("ga", [(.10, .02, .12), (.0, -.12, .03), (-.12, -.17, .05), (-.20, -.12, .11), (-.235, -.085, .125)], .010, mat("x_cab", (.10, .20, .12), .5, coat=.5), None)
    K.prim("cone", "ga", X.RUST(), None, loc=(-.238, -.075, .128), rot=(PI / 2 + .1, 0, 0), radius1=.034, radius2=.012, depth=.03, vertices=30)
    CL, LL, fl = X.candlelamp((-.62, .30, h(-.6, .3)), watt=30)
    A.key(.45, (0, .1, .3), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .6)
        F.set(ice=1)
        ND.rotation_euler.y = -2.1 + .05 * math.exp(-5 * max(0, lt - .9)) * math.sin(lt * 40) * (lt > .9)
        cam((lerp(-.45, .30, ease(u)), lerp(-.95, -.74, u), lerp(.52, .34, u)), (lerp(-.10, .10, u), .0, lerp(.17, .20, u)), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_wedding(S, T):
    """But its wedding is in spring! With a hop Burghi jumps into the light, top hat, bow tie, the cake on one claw, behind him between two birches a string of paper lanterns goes on, one after the other."""
    h, SN = night(5, .9, clear=1.8)
    b = X.burghi()
    LN = X.Lanterns((-2.3, 1.6, 2.35), (2.3, 1.7, 2.45), 7, .45, .13, 1, 12)
    CK = X.cake(s=1.0)
    A.key(.75, (0, .1, 1.1), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .7)
        LN.set(t, seg(u, .02, .5))
        j = abs(math.sin(PI * seg(u, 0, .22))) * .35
        s = math.sin(lt * 5)
        bu(T, t, lt, b, lerp(-.9, .0, ease(seg(u, 0, .22))), .25, .08, z=h(0, .25) + j, look=(0, .05), wide=.8, brow=1, tilt=.06 * s, arms=(2.35 + .12 * s, 1.62), blink=lt - 1.1)
        bpy.context.view_layer.update()
        CK.location = claw(1) + Vector((.04, -.05, .05))
        CK.rotation_euler = (.03 * s, .05 * s, .3)
        cam((lerp(.7, -.25, ease(u)), lerp(-2.6, -2.15, u), lerp(.9, 1.15, u)), (lerp(-.05, .08, u), .2, lerp(1.05, 1.12, u)), 24, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_which(S, T):
    """What wedding? Ziad turns slowly, a snow heap on his cap, holds the lantern up to Burghi's face."""
    h, SN = night(6, .9)
    z = X.ziad((0, 0, 0), 0, cap=True)
    b = X.burghi()
    K.prim("uv_sphere", "hp", X.SNOWM(), S3.HATS[z.name][0], loc=(0, 0, .43), scale=(.105, .11, .05), segments=30, ring_count=18)
    CL, LL, fl = X.candlelamp(watt=26)
    A.key(.55, (0, .1, 1.2), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .7)
        k = ease(seg(u, .10, .45))
        g = math.sin(lt * 1.9)
        z.location, z.rotation_euler = (-.42, .25, h(-.4, .25)), (0, 0, .35)
        zi(T, t, z, (lerp(.26, .36, k), lerp(-.24, -.38, k), lerp(1.02, 1.42 + .01 * g, k), .0, .5), (-.25, -.24, 1.02, .2, .3), 1, yaw=lerp(-.2, .45, k), pitch=.02, brows=.9, blink=lt - .8)
        bu(T, t, lt, b, .62, .25, -.55, z=h(.6, .25), look=(-.6, .0), wide=.7, brow=.9, tilt=.05 * g, arms=(1.2, 1.2), blink=lt - 1.4)
        bpy.context.view_layer.update()
        CL.location = z.matrix_world @ Vector((lerp(.26, .36, k), lerp(-.27, -.41, k), lerp(.62, 1.02, k)))
        CL.rotation_euler = (.05 * g, .08 * g, 0)
        cam((lerp(-.8, .30, ease(u)), lerp(-1.9, -1.7, u), lerp(1.5, 1.35, u)), (lerp(-.15, .05, u), .2, lerp(1.30, 1.24, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_planner(S, T):
    """I am the wedding planner! He bows, throws his list: it rolls out over the snow, down the slope, past the camera, longer and longer, line after line."""
    h, SN = night(7, .9)
    b = X.burghi()
    n, m = 160, 2
    pp = K.pbr("x_pap", (.76, .66, .42), .85, bump=.2, bscale=20, sss=.15)
    PA = K.mesh("pa", np.zeros((n * 2, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], pp, None)
    RO = K.empty("ro", (0, 0, 0))
    K.prim("cylinder", "ro", pp, RO, rot=(0, PI / 2, 0), radius=.07, depth=.40, vertices=40)
    K.prim("cylinder", "ro", X.WALN(), RO, rot=(0, PI / 2, 0), radius=.018, depth=.52, vertices=20)
    ink = X.INK()
    TX = []
    for i in range(26):
        o = K.mesh("tx", [(-.13, 0, -.004), (-.13 + .10 + .13 * ((i * 5) % 7) / 6, 0, -.004), (-.13 + .10 + .13 * ((i * 5) % 7) / 6, 0, .004), (-.13, 0, .004)], [(0, 1, 2, 3)], ink, None, smooth=False)
        bx = K.tube("tx", [(.13, 0, -.012), (.13, 0, .012), (.155, 0, .012), (.155, 0, -.012), (.13, 0, -.012)], .002, ink, None)
        TX.append((o, bx))
    LN = X.Lanterns((-2.3, 2.0, 2.35), (2.3, 2.1, 2.45), 7, .45, .13, 1, 10)
    A.key(.8, (0, .1, 1.), cool=(.4, 1, .8))

    def path(s):
        """Point of the paper at arc length s from the claw: falls, then runs over the snow to -y."""
        if s < 1.05:
            f = s / 1.05
            return Vector((.22 + .05 * f, .02 - .16 * f * f, lerp(1.10, .03, f ** .85)))
        q = s - 1.05
        y = -.14 - q
        return Vector((.27 - .30 * math.sin(q * 1.3), y, h(0, y) + .025))

    def anim(t, lt, u):
        SN(t, .7)
        LN.set(t, 1)
        k = seg(u, .22, .95)
        L_ = lerp(.35, 3.1, k)
        for i in range(n):
            p, q = path(L_ * i / (n - 1)), path(L_ * i / (n - 1) + .01)
            d = (q - p).normalized()
            sd = Vector((0, 1, 0)).cross(d) if False else Vector((1, 0, 0))
            PA.data.vertices[2 * i].co, PA.data.vertices[2 * i + 1].co = p - .18 * sd, p + .18 * sd
        PA.data.update()
        e = path(L_)
        RO.location, RO.rotation_euler = e + Vector((0, -.05, .05)), (-L_ * 9, 0, 0)
        for i, (o, bx) in enumerate(TX):
            s = .12 + .115 * i
            p, q = path(s), path(s + .01)
            d = (q - p).normalized()
            nn = Vector((1, 0, 0)).cross(d)
            for ob in (o, bx):
                ob.hide_render = s > L_ - .05
                ob.location = p - nn * (-.004 if nn.z < 0 or nn.y > 0 else .004) * -1 + Vector((0, -.004, .004))
                ob.rotation_euler = (math.atan2(-d.y, -d.z) * -1, 0, 0)
        g = math.sin(lt * 4)
        bow = math.sin(PI * seg(u, 0, .22))
        bu(T, t, lt, b, 0, .35, .0, z=h(0, .35), look=(0, -.1), wide=.6, brow=.9, tilt=.05 * g, nod=.25 * bow, arms=(lerp(1.2, 2.3, seg(u, .1, .3)) + .05 * g, 1.55), blink=lt - 1.3)
        cam((lerp(-.9, .55, ease(u)), lerp(-2.7, -3.1, u), lerp(1.3, .80, u)), (lerp(.0, .08, u), -.2, lerp(.85, .62, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_things(S, T):
    """I booked the pond, I brought the cake. He points with a spoon: at a frozen pond with a "reserved" ribbon round it, then at the cake on a stump: it wears a hood of snow."""
    h, SN = night(8, .9, clear=2.4)
    b = X.burghi()
    PO = K.prim("cylinder", "po", K.pbr("x_poi", (.10, .26, .20), .05, coat=1., bump=.12, bscale=3, col2=(.22, .40, .32), cscale=1.2), None, loc=(-1.35, 2.0, .035), scale=(1., .72, 1), radius=1.05, depth=.06, vertices=90)
    q = random.Random(3)
    PT = []
    for i in range(9):
        a = i * 6.283 / 9
        x, y = -1.35 + 1.22 * math.cos(a), 2.0 + .90 * math.sin(a)
        K.tube("ps", [(x, y, -.1), (x, y, .42)], .022, X.WALN(), None)
        PT.append((x, y, .36))
    PT.append(PT[0])
    rb = []
    for a, c in zip(PT, PT[1:]):
        rb += [Vector(a).lerp(Vector(c), f) - Vector((0, 0, .32 * f * (1 - f))) for f in np.linspace(0, 1, 8)[:-1]]
    K.tube("ps", rb, .012, X.RUST(), None)
    X.tie(None, (-1.35, 1.05, .33), 1.6)
    bk = mat("x_stu", (.17, .10, .05), .9, bump=1.6, bscale=9, col2=(.09, .055, .03), cscale=3)
    K.prim("cylinder", "st", bk, None, loc=(1.15, .7, .22), radius=.34, depth=.55, vertices=26)
    CK = X.cake((1.15, .7, .50), 1.1, frost=1)
    K.prim("uv_sphere", "st", X.SNOWM(), None, loc=(1.15, .7, .87), scale=(.13, .13, .05), segments=30, ring_count=18)
    CL, LL, fl = X.candlelamp((.70, .35, h(.7, .35)), watt=30)
    A.key(.75, (0, .4, 1.), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .7)
        k = ease(seg(u, .42, .60))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, .05, .55, lerp(-.45, .55, k), z=h(0, .55), look=(lerp(-.6, .6, k), -.2), wide=.4, brow=.9, tilt=.04 * s, arms=(lerp(1.75 + .1 * s, 1.0, k), lerp(1.0, 1.75 + .1 * s, k)), blink=lt - .9)
        cam((lerp(-.6, .6, ease(u)), lerp(-2.9, -2.4, u), lerp(1.4, 1.2, u)), (lerp(-.55, .55, ease(u)), .8, lerp(.70, .74, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_frozen(S, T):
    """And the groom... froze! He lifts him up in both claws like a statue: not one leg gives, icicles hang from the chin; he turns him upside down: the bow tie stands out stiff."""
    h, SN = night(9, .9)
    b = X.burghi()
    F = X.Frog((0, 0, 0), 0, .72)
    for i in range(7):
        K.prim("cone", "ic", X.ICE(), F.I, loc=(.20 - .03 * abs(i - 3), -.075 + .025 * i, .118 - .012 * (i % 3)), rot=(PI, 0, 0), radius1=.009, radius2=.001, depth=.05 + .02 * (i % 3), vertices=8)
    LN = X.Lanterns((-2.3, 1.9, 2.35), (2.3, 2.0, 2.45), 7, .45, .13, 1, 10)
    A.key(.85, (0, .1, 1.1), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .7)
        LN.set(t, 1)
        F.set(ice=1)
        k = ease(seg(u, .0, .30))
        r = ease(seg(u, .50, .68))
        s = math.sin(lt * 16) * .02
        bu(T, t, lt, b, 0, .15, .0, z=h(0, .15), look=(0, lerp(-.5, .0, k)), wide=1, brow=1, tilt=s, arms=(lerp(1.0, 1.55, k), lerp(1.0, 1.55, k)), shake=.6 * (u > .7), blink=9)
        bpy.context.view_layer.update()
        a, c = claw(-1), claw(1)
        F.E.location = (a + c) / 2 + Vector((0, -.26, lerp(-.06, .12, r)))
        F.E.rotation_euler = (0, PI * r, s * 2)
        cam((lerp(.6, -.2, ease(u)), lerp(-1.9, -1.45, u), lerp(1.0, 1.05, u)), (0, .0, lerp(.92, 1.0, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_tock(S, T):
    """Tock, tock. He knocks with one claw on the frosty head: a sound like stone; from the branch above falls a cushion of snow, right on the top hat."""
    h, SN = night(10, .9)
    b = X.burghi()
    F = X.Frog((.06, -.42, 0), .1, .72)
    bk = mat("x_stu", (.17, .10, .05), .9, bump=1.6, bscale=9, col2=(.09, .055, .03), cscale=3)
    K.prim("cylinder", "st", bk, None, loc=(.06, -.42, .20), radius=.30, depth=.60, vertices=26)
    F.E.location.z = .50
    SH = K.prim("uv_sphere", "sh", X.SNOWM(), None, scale=(.26, .24, .12), segments=50, ring_count=30)
    n = 300
    D_ = W.Dots(n, (.86, .92, .78), .28, "x_fs")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(.9, (0, .0, 1.), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .6)
        F.set(ice=1)
        kn = max(0, math.sin(2 * PI * seg(u, .05, .45) * 2)) if u < .45 else 0
        F.E.location.z = .50 - .004 * (kn > .9)
        f = seg(u, .52, .68)
        hit = max(0, lt - .68 * lt / max(u, .01)) if u > .68 else 0
        bu(T, t, lt, b, .05, .22, .0, z=h(0, .22) - .03 * math.exp(-8 * hit) * (hit > 0), look=(0, lerp(-.6, .6, seg(u, .48, .56)) * (u < .68)), wide=lerp(.3, 1, seg(u, .4, .5)), brow=.8, tilt=.0, arms=(.9, 1.18 - .22 * kn), blink=.09 if .68 < u < .8 else 9)
        bpy.context.view_layer.update()
        T_ = bpy.data.objects["bhat"].matrix_world @ Vector((0, 0, .37))
        SH.location = T_ + Vector((0, 0, 1.5 * (1 - f * f)))
        SH.scale = (.26 * (1 + .25 * (f == 1)), .24 * (1 + .25 * (f == 1)), .12 * (1 - .25 * (f == 1)))
        v = r_[:, 1] * 1.2
        a = 6.283 * r_[:, 0]
        D_.set(np.column_stack([T_.x + (.15 + v * hit) * np.cos(a), T_.y + (.15 + v * hit) * np.sin(a) * .8, np.maximum(.05, T_.z + (.6 + r_[:, 2]) * hit - 4 * hit * hit)]), (.006 + .012 * r_[:, 3]) * (hit > 0) + 1e-6)
        cam((lerp(-.6, .25, ease(u)), lerp(-1.75, -2.0, u), lerp(.85, 1.0, u)), (.05, .0, lerp(.80, 1.02, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_stone(S, T):
    """Hard as a stone. Ziad's open hand near: on it the frog, small beside the thumb; he turns it in the lamplight, the frost glitters; he sets it between two round stones, and one has to look twice."""
    h, SN = night(11, .9)
    z = X.ziad((0, 0, 0), 0, cap=True)
    F = X.Frog((0, 0, 0), 0, .46)
    q = random.Random(5)
    for i in range(5):
        Y.stone((-.62 + .31 * i, .10 + .05 * (i % 2), h(0, .1) + .05), .10 + .02 * (i % 3), i + 3, mat("x_st", (.24, .23, .18), .85, bump=1., bscale=9, col2=(.34, .34, .27), cscale=3))
    CL, LL, fl = X.candlelamp((-.75, -.25, h(-.75, -.25)), watt=36)
    A.key(.6, (0, .1, .9), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .6)
        F.set(ice=1)
        g = math.sin(lt * 1.5)
        z.location, z.rotation_euler = (.10, .55, h(.1, .55) - .42), (.10, 0, .05)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.08, -.42, 1.20 + .006 * g, 1.4, .1), 1, yaw=-.05, pitch=.22, brows=.6, blink=lt - 1.)
        bpy.context.view_layer.update()
        F.E.location = z.matrix_world @ Vector((-.08, -.50, 1.235))
        F.E.rotation_euler = (0, 0, lerp(-.8, .9, ease(u)))
        cam((lerp(.5, -.2, ease(u)), lerp(-1.25, -.95, u), lerp(1.10, 1.02, u)), (lerp(.05, .02, u), .15, lerp(.90, .86, u)), 27, roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_bride(S, T):
    """What do I tell the bride?! Burghi rehearses before a pine cone with a veil of leaves: kneels, wrings his claws, shakes his head, starts again."""
    h, SN = night(12, .9)
    b = X.burghi()
    E = K.empty("pc", (.62, -.05, .42))
    bk = mat("x_stu", (.17, .10, .05), .9, bump=1.6, bscale=9, col2=(.09, .055, .03), cscale=3)
    K.prim("cylinder", "st", bk, None, loc=(.62, -.05, .18), radius=.22, depth=.5, vertices=26)
    co = mat("x_con", (.27, .14, .055), .8, bump=.5, bscale=20)
    for j in range(11):
        r = .125 * math.sin(PI * (.12 + .80 * j / 10)) ** .8
        for i in range(9):
            a = 6.283 * i / 9 + .35 * j
            K.prim("uv_sphere", "pc", co, E, loc=(r * math.cos(a), r * math.sin(a), .03 + .033 * j), rot=(0, .5, a), scale=(.050, .036, .010), segments=14, ring_count=8)
    for i, a in enumerate((-.5, .4, 1.3)):
        X.leaf(E, (.05 * math.cos(a), .04, .41 - .01 * i), .085, 2, rot=(.5, -.3, a))
    for i in range(9):
        a = -2.6 + .45 * i
        K.prim("uv_sphere", "pc", K.pbr("x_prl", (.86, .80, .58), .2, coat=1.), E, loc=(.085 * math.cos(a), .085 * math.sin(a), .345), radius=.014, segments=14, ring_count=10)
    A.key(.9, (.1, .0, 1.), cool=(.4, 1, .8))
    CL, LL, fl = X.candlelamp((1.05, -.25, h(1., -.25)), watt=22)

    def anim(t, lt, u):
        SN(t, .7)
        s = math.sin(lt * 7)
        k = seg(u, .55, .7)
        bu(T, t, lt, b, -.30, .10, lerp(.75, -.05, k), z=h(-.3, .1), look=(lerp(.4, .0, k), lerp(-.3, .15, k)), wide=.8, brow=1, tilt=.10 * s * (1 - k), nod=.10 * (1 - k), arms=(1.45 + .12 * s, 1.45 - .12 * s) if k < .5 else (2.4, 2.4), shake=.4 * k, blink=lt - .7)
        cam((lerp(.55, -.25, ease(u)), lerp(-2.1, -1.8, u), lerp(1.2, 1.05, u)), (lerp(.18, .05, u), .0, lerp(.92, .98, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_truth(S, T):
    """Tell her the truth: he will come on time. Ziad lays the frog back under its leaf like under a blanket, tucks it in, and smiles at the snow."""
    h, SN = night(13, .9)
    z = X.ziad((0, 0, 0), 0, cap=True)
    F = X.Frog((-.15, -.30, h(-.15, -.3) + .01), .3, .56)
    L_ = X.leaf(None, (0, 0, 0), .21, 1)
    CL, LL, fl = X.candlelamp((.55, -.20, h(.55, -.2)), watt=30)
    A.key(.55, (0, .1, .7), cool=(.4, 1, .8))

    def anim(t, lt, u):
        SN(t, .7)
        F.set(ice=1)
        k = ease(seg(u, .05, .55))
        q = ease(seg(u, .60, .80))
        z.location, z.rotation_euler = (.12, .42, -.62), (.22, 0, .0)
        zi(T, t, z, (lerp(.24, .28, k), lerp(-.42, -.24, q), lerp(1.10, 1.02, q), -.2, .3), (lerp(-.30, -.27, q), lerp(-.52, -.26, q), lerp(lerp(1.30, 1.02, k), 1.02, q), .1, .6), 1, yaw=lerp(-.15, .10, q), pitch=lerp(.30, .02, q), brows=.4, blink=lt - 1.6)
        L_.location = (lerp(-.05, -.15, k), lerp(-.05, -.33, k), lerp(.72, .255, k))
        L_.rotation_euler = (lerp(.8, .08, k), .10, lerp(-.3, .5, k))
        cam((lerp(-.7, .12, ease(u)), lerp(-1.65, -1.45, u), lerp(.55, .72, u)), (lerp(-.02, .05, u), .0, lerp(.34, .42, u)), 24, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_how(S, T):
    """And how will he come? His heart does not work! Burghi lies flat with his ear at the leaf, one eye big at the lens; he blows a corner of the leaf up: a white eye looks out; the camera dives into it."""
    h, SN = night(14, .9)
    b = X.burghi()
    F = X.Frog((-.42, -.52, h(-.4, -.5) + .01), .35, .62)
    L_ = X.leaf(None, (0, 0, 0), .23, 1)
    A.key(.8, (-.1, -.1, .7), cool=(.4, 1, .8))
    CL, LL, fl = X.candlelamp((-.98, -.45, h(-1., -.45)), watt=30)

    def anim(t, lt, u):
        SN(t, .5)
        F.set(ice=1)
        k = ease(seg(u, .45, .62))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .25, -.05, -.62, z=h(.25, 0) - .42, look=(-.55, lerp(-.35, -.2, k)), wide=1, brow=1, tilt=.42, nod=.12, arms=(1.55 + .1 * s, 1.2), shake=.4, blink=9)
        L_.location = (-.42 - .06 * k, -.55 + .06 * k, .27 + .10 * k)
        L_.rotation_euler = (.08 - 1.0 * k, .10, .5)
        e = ease(seg(u, .62, 1.))
        cam((lerp(-.95, -.52, e) + .15 * ease(u), lerp(-1.75, -.86, e), lerp(.62, .20, e)), (lerp(-.10, -.44, e), lerp(-.2, -.5, e), lerp(.52, .165, e)), lerp(25, 32, e), roll=lerp(.05, -.08, u))
        return {}
    return anim
