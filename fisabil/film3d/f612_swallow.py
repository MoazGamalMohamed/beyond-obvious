"""FILM 6, scene 12: the club of learned gentlemen, one swallow, and a careful man.

Lines: 0 Z Carrington showed two drawings. a light, in the day. and a storm, in the night | 1 B and did they applaud him? | 2 Z no, he was the most careful of them. he said: a single swallow does not make a summer | 3 B the summer, again?! we have found it! |
4 Z he means that one time is not enough to prove a thing | 5 B he solved the puzzle... and did not believe himself! | 6 Z this is not weakness. this is how scientists think | 7 B and was he right? | 8 Z yes. and today we call that storm... by his name | 9 B I want something with my name! | 10 Z you have billions of screws
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f607_carrington import carr, day, easel, flares, meadow
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_flock",)
SOURCES = [(0, 2, "National Academies"), (8, 8, "NOAA NESDIS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_club)), dict(t0=w(1) - .3, f=live(s_clap)), dict(t0=w(2) - .3, f=live(s_careful)), dict(t0=w(2, 5) - .3, f=live(s_swallow)), dict(t0=w(3) - .3, f=live(s_summer)), dict(t0=w(4) - .3, f=live(s_flock)), dict(t0=w(5) - .3, f=live(s_mirror)),
            dict(t0=w(6) - .3, f=live(s_scales)), dict(t0=w(7) - .3, f=live(s_right)), dict(t0=w(8) - .3, f=live(s_statue)), dict(t0=w(9) - .3, f=live(s_plinth)), dict(t0=w(10) - .3, f=live(s_screws))]


class Swallow:
    """Night-blue back, rust throat, two long wires for a tail. Looks to -y."""

    def __init__(self, s=1., seed=0, eyes=True):
        E = self.E = K.empty("sw")
        E.scale = (s,) * 3
        bl, ru, wh = K.pbr("swb", (.015, .035, .20), .25, .3, coat=.8), K.pbr("swr", (.62, .13, .04), .7, sss=.1), K.pbr("sww", (.95, .90, .82), .8, sss=.2)
        K.prim("ico_sphere", "s", bl, E, loc=(0, .02, .012), scale=(.052, .125, .046), subdivisions=5)
        K.prim("ico_sphere", "s", wh, E, loc=(0, .02, -.012), scale=(.046, .110, .040), subdivisions=5)
        H = self.H = K.empty("sh", (0, -.105, .022), E)
        K.prim("ico_sphere", "s", bl, H, scale=(.046, .050, .044), subdivisions=5)
        K.prim("ico_sphere", "s", ru, H, loc=(0, -.012, -.012), scale=(.040, .045, .036), subdivisions=5)
        K.prim("cone", "s", K.pbr("5k", (.01, .01, .02), .04, coat=1.), H, loc=(0, -.056, -.004), rot=(PI / 2, 0, 0), scale=(1.3, .5, 1), radius1=.012, radius2=.001, depth=.026, vertices=16)
        self.ey = Z5.eyes(H, .020, .025, -.034, .014) if eyes else None
        self.W = []
        for q in (-1, 1):
            a = K.empty("w1", (q * .035, -.02, .03), E)
            b = K.empty("w2", (q * .13, -.02, 0), a)
            for par, P in ((a, [(0, -.045, 0), (.13, -.050, 0), (.13, .055, 0), (0, .07, 0)]), (b, [(0, -.030, 0), (.10, .0, 0), (.20, .075, 0), (.265, .160, 0), (.13, .10, 0), (0, .075, 0)])):
                o = K.mesh("w", [(q * x, y, z) for x, y, z in P], [tuple(range(len(P)))[::q]], bl, par, smooth=False)
                o.modifiers.new("t", "SOLIDIFY").thickness = .006
            self.W.append((q, a, b))
            K.tube("t", [(q * .012, .12, .01), (q * .035, .20, .01), (q * .080, .33, .012)], .010, bl, E, taper=(1.6, 1, .15))

    def pose(self, t, flap=1., fold=0., look=(0, 0), blink=9., p=0.):
        """flap 0..1, fold 1 = sitting with the wings along the body."""
        f = math.sin(t * 24 + p)
        for q, a, b in self.W:
            a.rotation_euler = (0, -q * (.20 + .75 * f * flap) * (1 - fold), -q * 1.25 * fold)
            b.rotation_euler = (0, -q * (.5 * math.sin(t * 24 + p - .9) * flap) * (1 - fold), -q * .35 * fold)
        if self.ey:
            Z5.look(self.ey, look[0], look[1], .020, blink, .3)


def club(rows=2, seed=1, n=6, kinds=("dad", "aide", "dad", "carr")):
    """A panelled hall with green lamps, a gallery of learned men. Returns [(Folk, base)]."""
    K.world((.010, .010, .016), 1)
    wd, dk, go = K.pbr("clb", (.24, .085, .035), .4, coat=.5, bump=.4, bscale=6), K.pbr("cld", (.10, .035, .018), .45, coat=.4), K.pbr("gol", (1, .66, .22), .22, 1.)
    fl = K.pbr("clf", (.30, .02, .035), .95, bump=.6, bscale=30, sss=.1)
    K.prim("cube", "f", fl, None, loc=(0, 0, -.05), scale=(6, 5, .05), size=2)
    K.prim("cube", "f", K.pbr("clg", (.025, .16, .13), .8, bump=.2, bscale=12), None, loc=(0, 4.2, 2.6), scale=(6, .05, 3), size=2)
    for i in range(13):
        K.prim("cube", "p", wd, None, loc=(-4.8 + .8 * i, 4.1, .75), scale=(.34, .04, .70), bevel=.02, size=2)
        K.prim("cube", "p", dk, None, loc=(-4.4 + .8 * i, 4.08, .8), scale=(.045, .06, .82), bevel=.01, size=2)
    K.prim("cube", "p", dk, None, loc=(0, 4.06, 1.62), scale=(6, .10, .05), bevel=.02, size=2)
    r = random.Random(seed)
    for i, x in enumerate((-3.3, -1.6, 1.6, 3.3)):                                        # portraits of earlier learned men
        K.prim("cube", "q", go, None, loc=(x, 4.10, 2.75), scale=(.50, .05, .64), bevel=.05, size=2)
        K.prim("cube", "q", K.pbr("ppt", (.06, .04, .03), .5, coat=.5), None, loc=(x, 4.04, 2.75), scale=(.41, .02, .55), size=2)
        K.prim("ico_sphere", "q", K.pbr("5s", (.72, .44, .32), .6), None, loc=(x, 4.03, 2.87), scale=(.15, .02, .19), subdivisions=4)
        K.prim("ico_sphere", "q", K.pbr("fhdad", (.50, .49, .48), .6), None, loc=(x, 4.02, 2.70 - .03 * i), scale=(.13, .02, .13 + .03 * i), subdivisions=4)
        K.prim("ico_sphere", "q", dk, None, loc=(x, 4.03, 2.40), scale=(.30, .02, .24), subdivisions=4)
    for x in (-2.4, 0, 2.4):
        K.prim("cylinder", "l", go, None, loc=(x, 2.2, 3.6), radius=.012, depth=1.4, vertices=10)
        V.lathe("l", [(.05, .12), (.26, 0), (.25, 0), (.04, .11)], K.pbr("lgr", (.02, .30, .12), .2, coat=1., emit=(.02, .4, .14), es=.25), None, n=50).location = (x, 2.2, 2.85)
        K.light("POINT", (x, 2.2, 2.78), 34, (1, .70, .36), .12)
    K.light("AREA", (-2.6, -3.2, 3.2), 150, (1, .76, .50), 1.2, (0, .8, 1))
    K.light("AREA", (3.2, -1.6, 2.6), 90, (.35, .55, 1), 1.2, (0, .8, 1))
    G = []
    for j in range(rows):
        z = .42 * j
        y = 1.7 + .95 * j
        if j:
            K.prim("cube", "st", wd, None, loc=(0, y + .1, z / 2), scale=(4.6, .52, z / 2), bevel=.02, size=2)
        for i in range(n):
            x = (i - (n - 1) / 2) * 1.05 + .3 * (j % 2)
            F = carr(kinds[(i + 2 * j) % len(kinds)], (x, y, z), r.uniform(-.12, .12), .93, hat=(i + j) % 2 == 0)
            G.append((F, Vector((x, y, z)), r.random()))
    return G


def board(par, w=.52, h=.42):
    """A drawing in a wooden frame, facing -y."""
    E = K.empty("bd", (0, 0, 0), par)
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for q in (-1, 1):
        K.prim("cube", "b", wd, E, loc=(0, 0, q * h), scale=(w + .03, .025, .03), bevel=.01, size=2)
        K.prim("cube", "b", wd, E, loc=(q * w, 0, 0), scale=(.03, .025, h + .03), bevel=.01, size=2)
    return E


def nightdraw(par, w=.52, h=.42):
    """The second drawing: a red-and-green sky over a tiny ship, in chalk."""
    E = board(par, w, h)
    K.prim("cube", "b", K.pbr("ndk", (.012, .02, .07), .9, bump=.4, bscale=50), E, loc=(0, .01, 0), scale=(w, .008, h), size=2)
    r = random.Random(2)
    for i in range(40):
        x = -w * .9 + 1.8 * w * i / 39
        z0 = -.04 + .07 * math.sin(i * .35)
        for c, a, b in ((W.GREEN, 0, .16), (W.RED, .15, .33 + .05 * math.sin(i * .8))):
            K.prim("cube", "c", K.pbr("ck%.1f" % c[0], c, .9, emit=c, es=.55), E, loc=(x, -.006, z0 + (a + b) / 2 - .02), rot=(0, r.uniform(-.06, .06), 0), scale=(.010, .001, (b - a) / 2), size=2)
    ck = K.pbr("chk", (.9, .88, .8), .9)
    K.tube("s", [(-.12, -.008, -.26), (-.08, -.008, -.31), (.08, -.008, -.31), (.12, -.008, -.26), (-.12, -.008, -.26)], .005, ck, E)
    K.tube("s", [(0, -.008, -.26), (0, -.008, -.12), (.07, -.008, -.23), (0, -.008, -.23)], .005, ck, E)
    K.tube("s", [(-w * .9 + .05 * i, -.008, -.33 + .008 * (i % 2)) for i in range(19)], .004, ck, E)
    return E


def stand(x, y, rot=0.):
    E = K.empty("sd", (x, y, 0))
    E.rotation_euler.z = rot
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for q in (-1, 1):
        K.tube("l", [(q * .30, .05, 1.75), (q * .42, 0, 0)], .026, wd, E)
    K.tube("l", [(0, .06, 1.75), (0, .55, 0)], .026, wd, E)
    K.prim("cube", "l", wd, E, loc=(0, -.02, .86), scale=(.50, .05, .02), bevel=.008, size=2)
    return E


def s_club(S, T):
    """Two drawings under two cloths. Whip: a day. Whip: a night. All monocles lean forward."""
    G = club(1, 3, 6)
    P1, P2 = stand(-1.35, .15, .10), stand(1.35, .15, -.10)
    E1, D, S_, M = easel((0, 0, -9), .34)
    B1 = board(P1, .47, .42)
    K.prim("cube", "b", K.pbr("lin", (.92, .90, .86), .8, sss=.2), B1, loc=(0, .012, 0), scale=(.47, .008, .42), size=2)
    from f607_carrington import paperdisc
    pd, _, _ = paperdisc(B1, .34, .8)
    pd.location.y = -.004
    ff = flares(pd, .34)
    B2 = nightdraw(P2, .47, .42)
    B1.location = B2.location = (0, -.03, 1.30)
    cl = K.pbr("dra", (.30, .02, .16), .9, sss=.2)
    n = 22
    CL = [K.mesh("cl", [(0, 0, 0)] * ((n + 1) ** 2), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], cl, p) for p in (P1, P2)]
    c = carr("carr", (0, -.35, 0), 0, 1.0)
    a1, a2 = T.w(0, 3) - .1, T.w(0, min(5, len(T.lines[0]["words"]) - 1)) - .1

    def anim(t, lt, u):
        for o, a, q in zip(CL, (a1, a2), (-1, 1)):
            k = seg(t, a, a + .45)
            co = []
            for j in range(n + 1):
                for i in range(n + 1):
                    x, z = (i / n - .5) * 1.12, 1.80 - .98 * j / n
                    w = .02 * math.sin(i * 1.3 + j * .2)
                    d = k * (1 + .8 * j / n)
                    co += (x + q * 1.9 * d * d, -.09 + w - .5 * math.sin(PI * min(1, k)), z + .55 * math.sin(PI * min(1, d * .7)) - 1.2 * k * k + .06 * math.sin(i + t * 20) * min(1, 3 * k))
            o.data.vertices.foreach_set("co", co)
            o.data.update()
            o.hide_render = k >= 1
        ff(t, ease(seg(t, a1 + .3, a1 + .6)))
        z = ease(seg(t, a2 - .3, a2 + .2))
        c.pose(t, look=(lerp(-.6, .6, z), .1), wide=.4, brow=.5, yaw=lerp(-.35, .35, z), a=(.44, -.34, lerp(.70, 1.25, z)), b=(-.44, -.34, lerp(1.25, .70, z)), blink=lt - 1.2, bob=.3)
        for i, (F, p, r) in enumerate(G):
            F.pose(t, look=(lerp(-.4, .4, z), 0), wide=.3 + .5 * seg(t, a1, a1 + .3), brow=.4, lean=.10 + .05 * math.sin(t * 1.4 + 6 * r), nod=.05 * math.sin(t * 2 + 6 * r), blink=(lt - 1 - 2 * r) % 3)
        q = ease(u)
        cam((lerp(-2.3, 1.3, q), lerp(-3.7, -4.3, math.sin(PI * u)), lerp(1.2, 1.7, u)), (lerp(-.75, .55, q), .3, 1.12), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_clap(S, T):
    """In the back row one pair of iron hands claps. Then it notices that it is alone."""
    G = club(2, 5, 6)
    b = W.burghi()
    for F, p, r in G:
        if p.y < 2 and abs(p.x) < .7:                                                     # his seat
            F.R.location.z = -20
            F.gone = True
    SP = [K.prim("ico_sphere", "sp", K.pbr("spk", (1, .8, .3), .4, emit=(1, .6, .15), es=5.), None, subdivisions=2, radius=.012) for _ in range(12)]
    r_ = random.Random(3)
    SV = [(r_.uniform(-1, 1), r_.uniform(-1, .2), r_.uniform(0, 1), r_.random()) for _ in SP]

    def anim(t, lt, u):
        st = seg(lt, 1.15, 1.35)
        ph = abs(math.sin(lt * 11)) * (1 - st)
        place(b, 0, 1.45, .16 + .04 * ph, .05)
        C.act(t, T.amp(t, "B"), look=(.7 * math.sin(lt * 4) * st, .1), wide=.4 + .5 * st, brow=lerp(.7, -.6, st), tilt=.08 * math.sin(lt * 9), nod=.05, arms=(1.35 + .35 * ph, 1.35 + .35 * ph), blink=lt - 1.5)
        bpy.context.view_layer.update()
        h = [bpy.data.objects[q].matrix_world.translation for q in ("b_hand.1", "b_hand.-1")]
        for o, (x, y, z, p) in zip(SP, SV):
            g = (lt * 3.5 + p) % 1
            m = h[int(p * 9) % 2]
            o.location = m + Vector((x * .3 * g, y * .3 * g, .35 * z * g - .2 * g * g))
            o.scale = (1 - g,) * 3
            o.hide_render = st > .2
        for F, p, r in G:
            if getattr(F, "gone", 0):
                continue
            q = 1 if p.x < 0 else -1
            k = ease(seg(lt, .25 + .5 * r, .55 + .5 * r))
            F.pose(t, look=(q * .9 * k, -.1), yaw=q * .75 * k, wide=.1, brow=-.8 * k, nod=.06, blink=(lt - 1 - r) % 4)
        cam((lerp(1.6, -.5, ease(u)), lerp(-1.4, -2.3, u), lerp(1.95, 1.45, u)), (0, 1.7, lerp(1.15, 1.25, u)), 28, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_careful(S, T):
    """He walks on a floor of eggs, and not one breaks. That careful."""
    club(1, 7, 5)
    r = random.Random(12)
    eg = K.pbr("egg", (.95, .86, .72), .35, coat=.4, sss=.3)
    for i in range(170):
        x, y = -2.6 + 5.2 * ((i * .618) % 1), -1.5 + 2.0 * (i / 170)
        if abs(y + .42) < .17 and (int((x + 5) / .34) % 2 == 0):
            continue
        o = K.prim("ico_sphere", "e", eg, None, loc=(x, y, .072), rot=(r.uniform(-.3, .3), r.uniform(-.3, .3), 0), scale=(.062, .062, .080), subdivisions=4)
    c = carr("carr", (0, -.42, 0), -.9, 1.0)
    z = W.ziad((1.55, .45, 0), -.35)

    def anim(t, lt, u):
        s = lt * 5.0
        q = math.sin(s)
        c.R.location = (lerp(-.95, .15, u), -.42, .05 + .05 * abs(q))
        c.R.rotation_euler = (0, .10 * q, 1.15 + .1 * q)
        c.pose(t, look=(.1, -.9), wide=.6, brow=.6, nod=.28, tilt=.12 * q, a=(.62, -.10, .92 + .18 * q), b=(-.62, -.10, .92 - .18 * q), blink=lt - .9)
        hands(z, HANG, ((.38, -.32, 1.20, .1, .7), (-.42, -.36, 1.32, -.1, .4)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=-.40, pitch=.10, blink=lt - .8)
        S3.wear(z)
        cam((lerp(-2.2, -.2, ease(u)), lerp(-3.1, -4.0, u), lerp(.40, 1.35, ease(u))), (lerp(-.4, .35, u), 0, lerp(.75, .92, u)), 28, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_swallow(S, T):
    """It comes in through the window, one lap round the lamps, and sits down on his hand."""
    G = club(1, 9, 6)
    c = carr("carr", (0, -.15, 0), 0, 1.0)
    w = Swallow(1.35)

    def anim(t, lt, u):
        k = ease(min(1, lt / 1.15))
        a = 2 * PI * (1 - k) * 1.05
        end = Vector((.50, -.45, 1.30))
        p = end + Vector((1.9 * math.sin(a), 1.5 * (1 - math.cos(a)) * .6, 1.1 * math.sin(a / 2) ** 2 + .8 * (1 - k)))
        w.E.location = p
        w.E.rotation_euler = (-.25 * k, -.6 * math.sin(a), lerp(a - PI / 2, -.35, seg(lt, .85, 1.15)))
        w.pose(t, 1 - seg(lt, 1.1, 1.3), ease(seg(lt, 1.1, 1.35)), look=(.2 * math.sin(lt * 5), .2), blink=lt - 1.8)
        d = p - Vector((0, -.4, 1.5))
        c.pose(t, look=(max(-1, min(1, d.x)), max(-1, min(1, d.z))), wide=.5, brow=.6, yaw=.45 * max(-1, min(1, d.x)), nod=-.05, a=(.48, -.36, 1.16), b=None, talk=T.amp(t, "Z") * .7, blink=lt - 1.5)
        for F, q, r in G:
            d = p - q
            F.pose(t, look=(max(-1, min(1, d.x * .6)), max(-1, min(1, d.z - 1.2))), yaw=max(-.7, min(.7, d.x * .35)), wide=.7, brow=.6, blink=(lt - 1.4 - r) % 4)
        cam((lerp(1.7, .25, ease(u)), lerp(-3.4, -2.3, ease(u)), lerp(.95, 1.45, u)), (lerp(0, .28, u), lerp(.3, -.2, u), lerp(1.35, 1.22, u)), 28, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_summer(S, T):
    """A trunk springs open: a parasol, a ball, a ring, a wave of sand. He keeps the summer here since the last case."""
    f = day((0, 0, .9))
    meadow(4., 9.)
    b = W.burghi()
    TR = K.empty("tr", (.55, .10, 0))
    br, go = K.pbr("trn", (.35, .12, .05), .5, coat=.4, bump=.5, bscale=12), K.pbr("gol", (1, .66, .22), .22, 1.)
    for x, y, a, c in ((0, -.36, .62, .02), (0, .36, .62, .02), (-.60, 0, .02, .36), (.60, 0, .02, .36)):
        K.prim("cube", "t", br, TR, loc=(x, y, .28), scale=(a, c, .28), bevel=.012, size=2)
    for x in (-.45, .45):
        K.prim("cube", "t", go, TR, loc=(x, -.385, .28), scale=(.04, .012, .285), bevel=.006, size=2)
    K.prim("cube", "t", K.pbr("snd", (.95, .72, .36), .9, bump=.4, bscale=30), TR, loc=(0, 0, .40), scale=(.59, .35, .06), size=2)
    LD = K.empty("ld", (0, .36, .56), TR)
    K.prim("cube", "t", br, LD, loc=(0, -.36, .05), scale=(.63, .385, .05), bevel=.03, size=2)
    U = K.empty("um", (-.18, .05, .30), TR)
    K.prim("cylinder", "u", K.pbr("whs", (.95, .92, .85), .4), U, loc=(0, 0, .75), radius=.018, depth=1.6, vertices=14)
    SG = []
    for i in range(10):
        g = K.empty("ug", (0, 0, 1.52), U)
        g.rotation_euler.z = 2 * PI * i / 10
        n = 8
        v, fc = [], []
        for k in range(n + 1):
            q = k / n
            for s in (-1, 1):
                aa = s * PI / 10
                v.append((.85 * q * math.cos(aa), .85 * q * math.sin(aa), .02 - .26 * q * q))
        for k in range(n):
            fc.append((2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2))
        o = K.mesh("u", v, fc, K.pbr("um%d" % (i % 2), ((.95, .10, .08), (1, .93, .80))[i % 2], .7, sss=.3), g)
        o.modifiers.new("t", "SOLIDIFY").thickness = .008
        SG.append(g)
    BL = K.empty("bl")
    for i, c in enumerate(((.95, .10, .08), (1, .93, .80), (.02, .35, .85), (1, .72, .05), (.05, .65, .35), (1, .93, .80))):
        n = 14
        v = [(.21 * math.sin(PI * j / n) * math.cos(PI / 3 * (i + k / 8)), .21 * math.sin(PI * j / n) * math.sin(PI / 3 * (i + k / 8)), .21 * math.cos(PI * j / n)) for j in range(n + 1) for k in range(9)]
        K.mesh("b", v, [(j * 9 + k, j * 9 + k + 1, (j + 1) * 9 + k + 1, (j + 1) * 9 + k) for j in range(n) for k in range(8)], K.pbr("bb%d" % i, c, .25, coat=.8), BL)
    RN = K.empty("rn")
    for i in range(8):
        K.tube("r", [(.24 * math.cos(PI / 4 * (i + k / 8)), .24 * math.sin(PI / 4 * (i + k / 8)), 0) for k in range(9)], .085, K.pbr("rn%d" % (i % 2), ((1, .45, .03), (1, .95, .88))[i % 2], .25, coat=.8), RN)
    SD = [K.prim("ico_sphere", "sd", K.pbr("snd", (.95, .72, .36), .9), None, subdivisions=2, radius=.018) for _ in range(60)]
    r = random.Random(5)
    SV = [(r.uniform(-.9, .9), r.uniform(-1.2, .3), r.uniform(2., 4.2)) for _ in SD]
    GL = K.empty("gl", (0, -.02, .02), bpy.data.objects["b_head"])
    for s in (-1, 1):
        K.prim("cylinder", "g", K.pbr("5k", (.01, .01, .02), .04, coat=1.), GL, loc=(s * .155, -.40, .10), rot=(PI / 2, 0, 0), scale=(1, .8, 1), radius=.135, depth=.03, vertices=50, bevel=.01)
    K.prim("cube", "g", K.pbr("um0", (.95, .10, .08), .7), GL, loc=(0, -.40, .15), scale=(.30, .014, .020), bevel=.006, size=2)

    def anim(t, lt, u):
        f(t)
        k = seg(lt, .25, .5)
        LD.rotation_euler.x = -1.9 * (1 - (1 - k) ** 2) - .12 * math.sin(lt * 20) * math.exp(-5 * max(0, lt - .5)) * (k > 0)
        g = lt - .35
        q = ease(seg(g, 0, .35))
        U.location.z, U.rotation_euler = lerp(-1.5, .30, q), (.05 * math.sin(lt * 3), -.16 + .04 * math.sin(lt * 5), 0)
        U.scale = (max(.02, q),) * 3
        op = ease(seg(g, .25, .55))
        for i, s in enumerate(SG):
            s.rotation_euler = (0, 1.25 * (1 - op), 2 * PI * i / 10)
        p = Vector((.55, .1, .5))
        h = max(0, g)
        BL.location = p + Vector((.45 * h, -.55 * h, abs(2.9 * h - 3.4 * h * h) if h < .85 else .15 + .18 * abs(math.sin(h * 7))))
        BL.rotation_euler = (h * 5, h * 3, 0)
        BL.hide_render = g < 0
        RN.location = p + Vector((-1.25 * min(1, h * 1.3), -.2 * h, max(-.38, 3.3 * h - 3.0 * h * h)))
        RN.rotation_euler = (lerp(h * 9, 0, seg(h, .8, 1.2)), .3 * (1 - seg(h, .8, 1.2)), 0)
        for o in list(BL.children) + list(RN.children):
            o.hide_render = g < 0
        for o, (x, y, z) in zip(SD, SV):
            o.location = p + Vector((x * h, y * h, z * h - 4.9 * h * h))
            o.hide_render = g < 0 or o.location.z < -.02
        place(b, -.55, -.05, .20 * math.sin(PI * seg(lt, .4, .8)), .25)
        C.act(t, T.amp(t, "B"), look=(.5, .2), wide=.5, brow=.8, tilt=.08 * math.sin(lt * 5), arms=(2.0 + .3 * math.sin(lt * 7), 1.3), blink=9)
        GL.location.z = .02 + .30 * (1 - ease(seg(lt, .7, .9)))
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.4, -4.0, u), lerp(.8, 1.4, u)), (.12, 0, lerp(.85, 1.05, u)), 27, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_flock(S, T):
    """One swallow over a white meadow: nothing. Then a hundred of them, and the green runs out under their wings."""
    f = day((0, 2, 1))
    n, m = 150, 120
    V_, F_ = [], []
    g = K.terrain("sn", K.pbr("grs", (.13, .36, .05), .9, bump=.7, bscale=10, col2=(.26, .46, .08), cscale=.5, sss=.05), (60, 56), 150, lambda x, y: K.ease(K.seg(math.hypot(x, y), 5, 16)) * (1 + 2 * K.fbm(x * .07 + 3, y * .07, 0, 4)))
    h0 = lambda x, y: K.ease(K.seg(math.hypot(x, y), 5, 16)) * (1 + 2 * K.fbm(x * .07 + 3, y * .07, 0, 4))
    xs, ys = [-15 + 30 * i / n for i in range(n + 1)], [-6 + 30 * j / m for j in range(m + 1)]
    SN = K.mesh("sno", [(x, y, 0) for y in ys for x in xs], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("snw", (.82, .90, 1), .7, sss=.3, bump=.3, bscale=20))
    HZ = [h0(x, y) + .10 + .04 * math.sin(x * 2 + y) for y in ys for x in xs]
    XY = [(x, y) for y in ys for x in xs]
    r = random.Random(8)
    FL = []
    cs = ((1, .72, .02), (.95, .12, .10), (.95, .95, .92), (.55, .2, .9), (1, .35, .6))
    for i in range(130):
        x, y = r.uniform(-5, 5), r.uniform(-2.6, 8)
        E = K.empty("fw", (x, y, h0(x, y)))
        c = r.uniform(.18, .38)
        K.prim("cylinder", "s", K.pbr("stk", (.10, .30, .05), .8), E, loc=(0, 0, c / 2), radius=.008, depth=c, vertices=6)
        mm = K.pbr("fq%d" % (i % 5), cs[i % 5], .5, sss=.2)
        for k in range(5):
            K.prim("ico_sphere", "s", mm, E, loc=(.045 * math.cos(k * 1.257), .045 * math.sin(k * 1.257), c), scale=(1, 1, .5), subdivisions=2, radius=.035)
        K.prim("ico_sphere", "s", K.pbr("bcp", (1, .72, .02), .5), E, loc=(0, 0, c + .015), subdivisions=2, radius=.022)
        FL.append((E, x, y, r.uniform(0, .2)))
    one = Swallow(1.6)
    BB = [(Swallow(r.uniform(1.0, 1.5), eyes=False), r.uniform(-3.6, 3.6), r.uniform(-1.0, 5), r.uniform(.8, 3.2), r.uniform(0, 6), r.uniform(0, 3)) for _ in range(46)]
    d = T.w(5) - T.w(4) if len(T.lines) > 5 else 4.
    a = d * .42

    def anim(t, lt, u):
        f(t)
        k = lt - a
        e = 7.5 * max(0, k)                                                              # the front of the green, from the left
        co = []
        for (x, y), z in zip(XY, HZ):
            q = min(1, max(0, (e - (x + 9)) * .6))
            co += (x, y, z - .45 * q)
        SN.data.vertices.foreach_set("co", co)
        SN.data.update()
        for E, x, y, p in FL:
            q = min(1, max(0, (e - (x + 9)) * .5 - p))
            E.scale = (max(1e-3, q * (1 + .25 * math.sin(PI * q))),) * 3
        x = lerp(-2.0, 2.2, min(1.2, lt / a))
        one.E.location = (x, .1, 1.55 + .16 * math.sin(lt * 4))
        one.E.rotation_euler = (0, .15 * math.sin(lt * 4), PI / 2)
        one.pose(t, .8, 0, look=(-.8 * (lt > a * .5), 0), blink=lt - .8)
        for w, y0, y, z, p, sp in BB:
            w.E.location = (-9 + 7.5 * max(0, k) + y0, y + .3 * math.sin(t * 2 + p), z + .2 * math.sin(t * 3 + p))
            w.E.rotation_euler = (0, .3 * math.sin(t * 2 + p), PI / 2 + .15 * math.sin(t * 2 + p))
            w.pose(t, 1, 0, p=p)
        cam((lerp(-.5, .5, u), lerp(-5.0, -6.0, u), lerp(1.1, 1.8, u)), (lerp(-.3, .2, u), 1, lerp(1.25, 1.15, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mirror(S, T):
    """He nods to the mirror: solved! The mirror shakes its head."""
    K.world((.012, .011, .02), 1)
    wl = K.pbr("wpm", (.20, .035, .06), .8, bump=.3, bscale=14)
    K.prim("cube", "w", wl, None, loc=(0, 3.2, 1.5), scale=(5, .05, 3), size=2)
    K.prim("cube", "w", K.pbr("flw", (.20, .08, .04), .5, coat=.3, bump=.5, bscale=6), None, loc=(0, 0, -.05), scale=(5, 4, .05), size=2)
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    c = carr("carr", (-.55, -.30, 0), PI / 2 - .5, 1.0)
    MR = K.empty("mr", (.75, .55, 0))
    MR.rotation_euler.z = -.42
    n = 70
    P = [(.60 * math.cos(2 * PI * i / n), 0, 1.10 + .92 * math.sin(2 * PI * i / n)) for i in range(n + 1)]
    K.tube("m", P, .055, go, MR)
    for i in range(24):
        q = 2 * PI * i / 24
        K.prim("ico_sphere", "m", go, MR, loc=(.655 * math.cos(q), -.01, 1.10 + .975 * math.sin(q)), subdivisions=3, radius=.036)
    K.mesh("m", [(x, .30, z) for x, _, z in P[:-1]], [tuple(range(n))], K.pbr("mir", (.05, .09, .16), .25, .3), MR, smooth=False)
    for q in (-1, 1):
        K.tube("m", [(q * .62, 0, 1.1), (q * .70, .05, .5), (q * .62, .20, 0)], .035, go, MR)
    c2 = carr("carr", (0, 0, 0), 0, .92)
    c2.R.parent = MR
    c2.R.location = (0, .18, .16)
    for o in c2.R.children_recursive:                                                   # nothing of him outside the oval
        pass
    b = W.burghi()
    K.light("AREA", (-2.0, -2.8, 2.6), 90, (1, .74, .46), 1., (0, 0, 1.1))
    K.light("AREA", (2.6, -1.4, 2.4), 60, (.35, .55, 1), 1., (0, 0, 1.1))
    K.light("AREA", (.4, -.6, 2.6), 16, (.6, .8, 1), .4, (.8, .6, 1.2))

    def anim(t, lt, u):
        y = seg(lt, .1, .4)
        c.pose(t, look=(.5, .1), wide=.4, brow=.7, yaw=.35, nod=.16 * math.sin(lt * 9) * y, a=(.40, -.30, 1.15), blink=lt - 1.1)
        s = ease(seg(lt, .9, 1.1))
        c2.pose(t, look=(-.2, 0), wide=.1, brow=-.7 * s, yaw=.42 * math.sin(lt * 7) * s, tilt=.06 * s, a=(.24, -.24, .95), b=(-.24, -.22, .90), blink=lt - .8)
        place(b, -1.55, .55, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.8, .1), wide=.8, brow=.3, tilt=.12 * math.sin(lt * 3), arms=(1.0, 1.5), blink=lt - 1.4)
        cam((lerp(-1.6, -.3, ease(u)), lerp(-2.9, -3.5, u), lerp(1.65, 1.25, u)), (lerp(.0, -.12, u), .2, 1.02), 27, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_scales(S, T):
    """On the left pan one bright idea. On the right he puts one piece of evidence after another, and waits."""
    K.world((.012, .02, .03), 1)
    K.Fog(6, 22, (.02, .07, .09), .8)
    K.prim("cube", "f", K.pbr("flt", (.03, .10, .12), .35, coat=.6), None, loc=(0, 0, -.05), scale=(12, 9, .05), size=2)
    go, st = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("rls", (.55, .56, .60), .25, 1.)
    A_ = K.empty("ax", (0, .5, 0))
    V.lathe("a", [(0, 0), (.42, 0), (.40, .07), (.16, .14), (.06, .28), (.05, 1.9), (.09, 1.95), (.03, 2.05), (0, 2.08)], go, A_, n=60)
    BM = K.empty("bm", (0, 0, 1.95), A_)
    K.tube("a", [(-1.15, 0, -.02), (-.6, 0, .09), (0, 0, .03), (.6, 0, .09), (1.15, 0, -.02)], .035, go, BM, taper=(.5, 1, 1.2, 1, .5))
    PN = []
    for q in (-1, 1):
        p = K.empty("pn", (q * 1.15, 0, -.02), None)
        V.lathe("p", [(0, -1.12), (.30, -1.08), (.40, -1.0), (.39, -1.0), (.29, -1.06), (0, -1.10)], go, p, n=60)
        for k in range(3):
            a = 2 * PI * k / 3 + .5
            K.tube("p", [(0, 0, 0), (.39 * math.cos(a), .39 * math.sin(a), -1.0)], .006, st, p)
        PN.append((q, p))
    BU = K.empty("bu", (0, 0, -.72), PN[0][1])                                            # the idea: a glass bulb
    K.prim("ico_sphere", "b", K.pbr("blb", (1, .85, .4), .1, coat=1., emit=(1, .62, .12), es=1.7), BU, loc=(0, 0, .08), scale=(1, 1, 1.08), subdivisions=5, radius=.24)
    V.lathe("b", [(.10, -.30), (.12, -.17), (.115, -.12), (0, -.12)], st, BU, n=40)
    K.light("POINT", (0, -.35, .08), 9, (1, .65, .25), .2).parent = BU
    EV = []
    for i in range(6):                                                                   # the evidence: rolled charts with a ribbon
        E = K.empty("ev")
        K.prim("cylinder", "e", K.pbr("ev%d" % (i % 3), ((.93, .88, .74), (.70, .85, .92), (.95, .72, .60))[i % 3], .8, sss=.2), E, rot=(0, PI / 2, 0), radius=.062, depth=.46, vertices=30, bevel=.006)
        K.prim("torus", "e", K.pbr("crv", (.55, .04, .06), .5), E, rot=(0, PI / 2, 0), scale=(1, 1, 2.5), major_radius=.064, minor_radius=.008, major_segments=30)
        EV.append((E, (0, .13, -.13, .065, -.065, 0)[i], (0, 0, 0, .11, .11, .22)[i]))
    c = carr("carr", (1.85, .1, 0), -.75, 1.0)
    z = W.ziad((-2.05, -.25, 0), .5)
    K.light("AREA", (-2.4, -3, 3), 130, (1, .78, .55), 1.1, (0, .3, 1.1))
    K.light("AREA", (3, -1.4, 2.8), 100, (.20, .65, 1), 1.1, (0, .3, 1.1))
    d = (T.w(7) - T.w(6)) if len(T.lines) > 7 else 3.5

    def anim(t, lt, u):
        at = [.25 + (d - 1.1) * i / 6 for i in range(6)]
        n = sum(ease(seg(lt, a + .22, a + .42)) for a in at)
        ti = lerp(-.24, .20, n / 6) + .02 * math.sin(lt * 9)
        BM.rotation_euler.y = ti
        for q, p in PN:
            p.location = Vector((0, .5, 1.95)) + Vector((q * 1.15 * math.cos(ti), 0, -q * 1.15 * math.sin(ti) - .02))
            p.rotation_euler = (0, .05 * math.sin(lt * 4 + q), 0)
        b_ = PN[1][1].location
        cur = 0
        for i, ((E, y, h), a) in enumerate(zip(EV, at)):
            k = ease(seg(lt, a, a + .28))
            cur = max(cur, math.sin(PI * seg(lt, a - .15, a + .45)))
            E.location = Vector((1.55, -.35, 1.25)).lerp(b_ + Vector((0, y, -1.02 + h)), k) + Vector((0, 0, .25 * math.sin(PI * k)))
            E.rotation_euler = (0, .6 * (1 - k), .25 * math.sin(i * 2))
            for o in E.children:
                o.hide_render = lt < a - .12
        c.pose(t, look=(-.5, .1), yaw=-.25, wide=.2, brow=.3, nod=.08, a=None, b=(-.42, -.38, .95 + .25 * cur), blink=lt - 1.1)
        BU.children[0].scale = (1, 1, 1.08)
        hands(z, HANG, ((.44, -.40, 1.24, .1, .6), (-.32, -.36, 1.10, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.4, lids=.05, jaw=T.amp(t, "Z"), yaw=.28, pitch=0, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-2.2, 1.1, ease(u)), lerp(-4.3, -5.0, u), lerp(.9, 1.6, u)), (lerp(-.35, 0, u), .2, 1.12), 26, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_right(S, T):
    """Burghi and the swallow, nose to nose; both tilt their heads the same way."""
    f = day((0, 0, 1.3))
    meadow(6., 9.)
    b = W.burghi()
    w = Swallow(1.9)
    br = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    K.tube("t", [(1.9, .3, 2.1), (1.1, .05, 1.42), (.62, -.12, 1.30), (.36, -.16, 1.33)], .035, br, taper=(1.6, 1.2, .9, .4))
    lf = K.pbr("lfv", (.10, .42, .06), .6, coat=.3, sss=.2)
    LV = [K.prim("ico_sphere", "l", lf, None, loc=(1.0 + .16 * i, -.02 + .05 * (i % 3), 1.47 + .13 * i + .09 * (i % 2)), rot=(.4 * i, .7, .8 * i), scale=(.10, .05, .012), subdivisions=3) for i in range(7)]

    def anim(t, lt, u):
        f(t)
        k = .24 * math.sin(lt * 3.2)
        place(b, -.42, 0, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, -.05), wide=.6, brow=.5 * math.sin(lt * 3), tilt=k, nod=.05, arms=(.9, 1.2), blink=lt - .8)
        w.E.location = (.62, -.14, 1.42)
        w.E.rotation_euler = (-.5, -k * 1.3, -1.05)
        w.pose(t, 0, 1, look=(-.2, .1), blink=lt - 1.1)
        cam((lerp(1.1, .0, ease(u)), lerp(-1.9, -2.6, u), lerp(1.7, 1.4, u)), (.12, 0, 1.33), 29, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_statue(S, T):
    """A square at sunset, a yellow cloth, one pull: a man of bronze, a drawing board in his hand and a swallow on his hat."""
    K.world((.55, .22, .30), .6)
    K.light("SUN", (-7, -5, 4), 3.4, (1, .55, .30), .05, (0, 0, 1))
    K.light("AREA", (4, -4, 4), 120, (.40, .50, 1), 2.4, (0, 0, 1.6))
    pv = K.pbr("pav", (.34, .26, .28), .75, bump=.4, bscale=6, col2=(.26, .19, .23), cscale=3)
    K.prim("cylinder", "g", pv, None, loc=(0, 3, -.10), radius=16, depth=.2, vertices=90)
    r = random.Random(4)
    for i in range(13):                                                                  # rooftops round the square
        a = PI * (i + .5) / 13
        W.house((9.5 * math.cos(a), 3 + 7.5 * math.sin(a), 0), 2.0, r.uniform(2.2, 3.4), ((.62, .22, .16), (.75, .52, .30), (.30, .36, .50))[i % 3], a - PI / 2, porch=False, seed=i)
    st = K.pbr("mar", (.80, .70, .66), .5, bump=.2, bscale=8)
    for z, s in ((.10, .85), (.27, .70), (.85, .52), (1.42, .60)):
        K.prim("cube", "pl", st, None, loc=(0, .9, z), scale=(s, s, (.10, .07, .52, .05)[(.85, .70, .52, .60).index(s)]), bevel=.02, size=2)
    F = carr("carr", (0, .9, 1.47), 0, 1.15, hat=True)
    F.pose(0, look=(0, .3), wide=.2, brow=.4, nod=-.08, a=(.46, -.30, 1.32), b=(-.28, -.30, .80))
    bz = K.pbr("brz", (.42, .20, .075), .32, 1., bump=.15, bscale=10)
    for o in F.R.children_recursive:
        if o.type in ("MESH", "CURVE"):
            o.data.materials.clear()
            o.data.materials.append(bz)
    n, m = 60, 26
    CL = K.mesh("cl", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("dra2", (.72, .36, .03), .7, sss=.2))
    z = W.ziad((-1.55, -.35, 0), .35)
    b = W.burghi()
    w = Swallow(1.5)
    a = max(.8, T.w(8, 2) - T.w(8) + .1)
    CF = [(K.prim("cube", "cf", K.pbr("cf%d" % (i % 4), ((1, .7, .05), (.1, .6, .9), (.95, .2, .4), (.3, .85, .3))[i % 4], .5), None, scale=(.03, .02, .002), size=2), r.uniform(-1.8, 1.8), r.uniform(-1.3, 1.6), r.random()) for i in range(70)]

    def anim(t, lt, u):
        k = seg(lt, a, a + .55)
        co = []
        for j in range(m + 1):
            q = j / m
            for i in range(n + 1):
                an = 2 * PI * i / n
                sq = (abs(math.cos(an)) ** 6 + abs(math.sin(an)) ** 6) ** (-1 / 6)                 # a square box under a cloth, not a round hood
                f = max(0, q - .25) / .75
                rr = (.66 * min(1, q / .25) + .06 * f) * sq + .035 * f * math.sin(an * 12 + 2 * q)
                zz = 3.66 - .05 * min(1, q / .25) ** 6 - 2.0 * f
                x, y = rr * math.cos(an), .9 + rr * math.sin(an)
                d = k * k
                x += -2.8 * d * (1.2 - .4 * q)
                zz += .8 * math.sin(PI * k) * (1 - q) - 3.4 * d * (1 - .6 * q)
                y += -.9 * d + .15 * math.sin(an * 3 + t * 14) * k
                co += (x, y, max(.02 + .05 * abs(math.sin(an * 5)), zz))
        CL.data.vertices.foreach_set("co", co)
        CL.data.update()
        CL.hide_render = k >= 1
        s = ease(seg(lt, a + .4, a + 1.0))
        w.E.location = Vector((2.6, -.6, 4.4)).lerp(Vector((.0, .86, 3.62)), s)
        w.E.rotation_euler = (-.2, 0, lerp(-1.0, .3, s))
        w.pose(t, 1 - s, s, look=(0, 0), blink=lt - a - 1.4)
        hands(z, HANG, ((.46, -.36, lerp(1.3, 1.85, ease(seg(lt, a - .2, a + .2))), .0, .6), (-.34, -.36, 1.10, .2, .5)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.0, jaw=T.amp(t, "Z"), yaw=.35, pitch=-.10, blink=lt - 1.0)
        S3.wear(z)
        place(b, 1.55, -.30, .16 * abs(math.sin(lt * 7)) * k, -.55)
        C.act(t, 0, look=(-.4, .8), wide=.9, brow=.8, nod=-.2, arms=(1.2 + k, 1.2 + k), blink=lt - 1.3)
        for o, x, y, p in CF:
            g = max(0, lt - a - .2 * p)
            o.location = (x + .1 * math.sin(t * 4 + 9 * p), y, 4.2 + p - 1.3 * g)
            o.rotation_euler = (t * 5 + 9 * p, t * 4, 0)
            o.hide_render = g <= 0
        cam((lerp(-2.0, .7, ease(u)), lerp(-4.6, -5.8, u), lerp(.6, 1.2, u)), (0, .6, lerp(1.6, 1.85, u)), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_plinth(S, T):
    """The other plinth is free. He tries three poses for the bronze."""
    K.world((.55, .22, .30), .6)
    K.light("SUN", (-7, -5, 4), 3.4, (1, .55, .30), .05, (0, 0, 1))
    K.light("AREA", (4, -4, 4), 110, (.40, .50, 1), 2.4, (0, 0, 1.6))
    K.prim("cylinder", "g", K.pbr("pav", (.34, .26, .28), .75, bump=.4, bscale=6, col2=(.26, .19, .23), cscale=3), None, loc=(0, 3, -.10), radius=16, depth=.2, vertices=90)
    for i in range(11):
        a = PI * (i + .5) / 11
        W.house((9.5 * math.cos(a), 3 + 7.5 * math.sin(a), 0), 2.0, 2.4 + .35 * (i % 3), ((.75, .52, .30), (.30, .36, .50), (.62, .22, .16))[i % 3], a - PI / 2, porch=False, seed=i + 20)
    st = K.pbr("mar", (.80, .70, .66), .5, bump=.2, bscale=8)
    for z, s, h in ((.08, .75, .08), (.45, .48, .32), (.80, .56, .05)):
        K.prim("cube", "pl", st, None, loc=(0, 0, z), scale=(s, s, h), bevel=.02, size=2)
    b = W.burghi()
    BR = W.bird((.42, -.25, .85), 1.1, (.95, .55, .08), 71)
    TO = K.empty("to")
    go = K.pbr("gol", (1, .66, .22), .22, 1.)                                             # a golden cup with two handles, already won
    V.lathe("t", [(0, -.10), (.085, -.10), (.085, -.07), (.03, -.05), (.022, .0), (.05, .03), (.125, .09), (.15, .19), (.16, .26), (.145, .26), (.115, .12), (0, .07)], go, TO, n=44)
    for d in (-1, 1):
        K.tube("t", [(d * .145, 0, .23), (d * .23, 0, .23), (d * .22, 0, .13), (d * .125, 0, .09)], .016, go, TO)

    def anim(t, lt, u):
        n = min(2, int(lt / .62))
        q = ease(seg(lt - .62 * n, 0, .16))
        A = ((1.3, 2.9, .0, .15), (2.6, .6, .9, -.12), (2.2, 2.2, -.5, .10))
        a0, a1 = A[max(0, n - 1)], A[n]
        v = [lerp(x, y, q) for x, y in zip(a0, a1)]
        place(b, 0, 0, .85 + .10 * math.sin(PI * q), v[2])
        C.act(t, T.amp(t, "B"), look=(-.3, .5), wide=.3, brow=.9, tilt=v[3], nod=-.16, arms=(v[0], v[1]), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = max((bpy.data.objects[k].matrix_world.translation.copy() for k in ("b_hand.1", "b_hand.-1")), key=lambda p: p.z)
        TO.location = h + Vector((0, -.04, .10))
        TO.rotation_euler.z = .5 * math.sin(lt * 2)
        BR[1](lt, 0, 0, (-.8, .6), lt - .9)
        cam((lerp(1.6, -.8, ease(u)), lerp(-2.8, -3.6, u), lerp(.5, .9, u)), (0, 0, lerp(1.55, 1.62, u)), 27, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_screws(S, T):
    """The bin behind him opens. Screws, a sea of them, and each one stands to attention for its name."""
    K.world((.03, .05, .10), 1)
    K.Fog(7, 26, (.05, .16, .24), .8)
    st, dk, br = K.pbr("scw", (.70, .73, .78), .2, 1.), K.pbr("scd", (.10, .11, .13), .3, 1.), K.pbr("scg", (.95, .55, .18), .2, 1.)
    n = 6                                                                                # one screw, then many copies of its mesh
    PR = []
    for mt in (st, br):
        v, f = [], []
        N = 14

        def ring(r, z):
            v.extend((r * math.cos(2 * PI * i / N), r * math.sin(2 * PI * i / N), z) for i in range(N))
        P = [(.002, 0), (.022, .06)] + [(.030 if k % 2 else .021, .06 + .012 * k) for k in range(1, 15)] + [(.022, .25), (.062, .285), (.062, .31), (.050, .322), (.001, .322)]
        for r_, z in P:
            ring(r_, z)
        for j in range(len(P) - 1):
            for i in range(N):
                f.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i))
        o = K.mesh("sc", v, f, mt)
        o.hide_render = True
        PR.append(o.data)
    r = random.Random(9)
    SC = []
    for i in range(1500):
        q = (i + .5) / 1500
        R = 7.5 * math.sqrt(q)
        a = i * 2.39996
        x, y = R * math.cos(a), 2.0 + R * math.sin(a)
        if y < -2.6 or math.hypot(x + 1.25, y + .35) < .42:
            continue
        o = bpy.data.objects.new("s", PR[i % 5 == 0])
        bpy.context.scene.collection.objects.link(o)
        s = r.uniform(.9, 1.35)
        o.scale = (s,) * 3
        z = .16 * math.sin(x * 1.3) * math.cos(y * 1.1) + .10 * max(0, y - 1)
        sl = K.prim("cube", "sl", dk, o, loc=(0, 0, .323), rot=(0, 0, r.uniform(0, 3)), scale=(.048, .008, .003), size=2) if R < 3.2 else None
        SC.append((o, x, y, z, r.random(), (r.uniform(-1.4, 1.4), r.uniform(-1.4, 1.4))))
    K.prim("cylinder", "f", dk, None, loc=(0, 2, -.35), radius=14, depth=.2, vertices=60)
    b = W.burghi()
    z = W.ziad((-1.25, -.35, -.05), .45)
    K.light("AREA", (-2.6, -3.2, 3.4), 200, (1, .74, .48), 1.3, (0, .5, .5))
    K.light("AREA", (3, 1.5, 3), 220, (.15, .65, 1), 1.5, (0, .8, .5))

    def anim(t, lt, u):
        for o, x, y, h, p, (ax, ay) in SC:
            d = math.hypot(x - .45, y + .1)
            k = ease(seg(lt, .35 + .22 * d + .1 * p, .6 + .22 * d + .1 * p))
            j = math.sin(PI * min(1, k)) * .16
            o.location = (x, y, h - .02 + j + .012 * math.sin(t * 6 + d * 3) * k)
            o.rotation_euler = (ax * (1 - k), ay * (1 - k), 6.3 * k)
        place(b, .45, -.10, .10, -.2 + .15 * math.sin(lt * 2))
        C.act(t, 0, look=(.6 * math.sin(lt * 2.4), -.5), wide=.9, brow=.6, tilt=.10 * math.sin(lt * 3), nod=.10, arms=(1.5, 1.5), blink=lt - 1.1)
        hands(z, HANG, ((.46, -.34, 1.10, .3, .7), (-.42, -.34, 1.10, .3, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.7, lids=.15, jaw=T.amp(t, "Z"), yaw=.40, pitch=.08, blink=lt - .9)
        S3.wear(z)
        cam((lerp(.3, -.2, u), lerp(-2.9, -5.2, ease(u)), lerp(1.3, 2.4, ease(u))), (lerp(-.1, -.2, u), .3, lerp(1.0, .85, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim
