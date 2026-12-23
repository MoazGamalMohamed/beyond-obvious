"""FILM 14, scene 1: a bomb without a wire.

Lines: 0 B Ziad, do not move! We are standing on a bomb! | 1 Z what bomb? I see nothing but a lake | 2 B this is the bomb! | 3 Z it has no wire and no clock | 4 B and that is why it is the most dangerous bomb of my life! |
5 Z and what is this in your bag? | 6 B a bottle of fizzy water. I open it when we have done it! | 7 Z do not shake it, I beg you | 8 B Ziad... why is the water red? | 9 Z and why does not one bird sing? | 10 B not even a single fly! | 11 Z something happened here, in one night
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(8, 10, "Smithsonian Magazine")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_still)), dict(t0=w(1) - .3, f=live(s_lake)), dict(t0=w(2) - .3, f=live(s_this)), dict(t0=w(3) - .3, f=live(s_wire)), dict(t0=w(4) - .3, f=live(s_worst)), dict(t0=w(5) - .3, f=live(s_bag)), dict(t0=w(6) - .3, f=live(s_bottle)),
            dict(t0=w(7) - .3, f=live(s_shake)), dict(t0=w(8) - .3, f=live(s_red)), dict(t0=w(9) - .3, f=live(s_bird)), dict(t0=w(10) - .3, f=live(s_fly)), dict(t0=w(11) - .3, f=live(s_night))]


def s_still(S, T):
    """Do not move! Dawn. A pier over a lake as red as rust. The two stand on one leg each, stiff as herons; a plank creaks and both sink a little."""
    W_ = L.Country("dawn", c=(0, 10.5), r=(10, 9.5), grass=700)
    L.jetty(0, -2.6, 2.2)
    b, z = L.burghi(), L.ziad((.42, .42, .34), -.25)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = .02 * math.exp(-max(0, lt - 1.1) * 3) * math.sin(max(0, lt - 1.1) * 22)
        bu(T, t, lt, b, -.34, -.25, .28 + .04 * math.sin(lt * 9) * (lt < 1.2), z=.34 + k, look=(.6 * math.sin(lt * 2.4), -.5), wide=1., brow=.8, tilt=.06 * math.sin(lt * 2), arms=(2.5, 2.3), shake=.35, blink=lt - 1.9)
        L.visor(0)
        z.location.z = .34 + k
        zi(T, t, z, (.62, -.10, 1.25, -1.2, .4), (-.60, -.12, 1.20, -1.2, .4), 1, .7, brows=.7, pitch=.12, yaw=.2 * math.sin(lt * 1.7), lean=.03 * math.sin(lt * 2.2), blink=lt - 1.4)
        cam((lerp(1.5, .5, ease(u)), lerp(-4.6, -3.2, ease(u)), lerp(.85, 1.35, u)), (.02, 0, lerp(1.1, 1.38, u)), 33, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_lake(S, T):
    """What bomb? I only see a lake. From high above: the crater like a green bowl, in it the round red lake like an eye, on the pier two dots."""
    W_ = L.Country("dawn", c=(0, 11), r=(8.2, 7.4), grass=0, trees=46, bush=60, rise=1.5, amp=1.7, clear=((-1.2, 1.2), (-2, 5)))
    L.jetty(0, 1.6, 5.4, w=.4)
    b, z = L.burghi(), L.ziad((.25, 4.6, .34), 0)

    def anim(t, lt, u):
        W_.wave(t=t)
        bu(T, t, lt, b, -.25, 4.5, 0, z=.34, look=(0, -.4), wide=1., arms=(2.4, 2.4))
        zi(T, t, z, (.42, -.32, 1.30, -1., .4), (-.42, -.32, 1.30, -1., .4), ease(seg(u, .3, .5)), blink=9)
        cam((lerp(-2.6, 1.6, u), lerp(-3.8, -6.2, ease(u)), lerp(2.6, 8.4, ease(u))), (0, lerp(6, 9.6, ease(u)), lerp(.9, .2, u)), 33, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_this(S, T):
    """THIS is the bomb! He has already closed the whole shore with a warning line of small flags, in one hand the last end of the rope, and points with the other to the water."""
    W_ = L.Country("dawn", c=(.5, 10.8), r=(10, 9), seed=2., clear=((-3, 3), (-6, 3)))
    fl = L.flags([(x, y, W_.h(x, y)) for x, y in ((-6.5, 3.4), (-4.4, 2.1), (-2.2, 1.35), (.3, 1.05), (2.6, 1.35), (4.8, 2.2), (7., 3.6))])
    b = L.burghi()
    RL = L.coil(None, .10, 6)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        fl(t)
        q = ease(seg(u, .10, .30))
        bu(T, t, lt, b, .10, -.30, lerp(-.2, .35, q), z=W_.h(.1, -.3), look=(lerp(-.2, .3, q), .1), wide=.7, brow=-.8, nod=-.04, arms=(1.9 + .12 * math.sin(lt * 8), .9), blink=lt - .9)
        G.hold(b, RL, 1, (0, -.02, -.10), (.2, 0, 0))
        h = W_.h(.1, -.3)
        cam((lerp(-1.1, .5, u), lerp(-3.1, -3.8, u), h + lerp(1.0, 1.35, u)), (.12, 0, h + 1.12), 32, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_wire(S, T):
    """It has no wire and no clock. A magnifying glass as big as a plate; Ziad looks through it along the shore, first at a stone, then at us, then at the water."""
    W_ = L.Country("dawn", c=(1, 9.4), r=(11, 9.6), grass=700, seed=2., clear=((-1.6, 1.6), (-6, 2)))
    h0 = W_.h(0, 0)
    z = L.ziad((-.10, .15, h0), .1)
    LN = Q.lens(None, 1.9)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        a = .55 * math.sin(lt * 1.5)
        x = -.02 + .20 * math.sin(lt * 1.5)
        zi(T, t, z, (.52, -.20, 1.05, -.6, .4), (x - .10, -.55, 1.26, -1.2, .6), 1, 0, brows=.5, yaw=a * .6, pitch=.12, blink=9)
        LN.location, LN.rotation_euler = (x + .02, -.52, h0 + 1.66), (0, .1, a * .5)
        cam((lerp(.9, -.6, u), lerp(-2.5, -2.1, u), h0 + lerp(1.35, 1.6, u)), (0, 0, h0 + 1.46), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_worst(S, T):
    """And that is why it is the most dangerous bomb of my life. The helmet from very near: clack, the visor comes down; in the glass the whole red lake; his breath fogs it."""
    W_ = L.Country("dawn", c=(0, 10), r=(10, 9), grass=300)
    b = L.burghi()

    def anim(t, lt, u):
        W_.wave(t=t)
        k = seg(u, .20, .27)
        k = k + .10 * math.sin(PI * seg(u, .27, .36))
        bu(T, t, lt, b, 0, 0, .12, z=W_.h(0, 0), look=(.2 * math.sin(lt * 2), .05), wide=.8, brow=-.6, nod=.05 * math.exp(-max(0, u - .27) * 30) * (u > .27), arms=(1.2, lerp(2.7, 1.0, seg(u, .25, .5))), blink=lt - 1.4)
        L.visor(min(1.02, k))
        cam((lerp(.75, -.45, ease(u)), lerp(-1.75, -1.55, u), lerp(1.45, 1.62, u)), (0, 0, 1.58), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_bag(S, T):
    """What is this in your bag? Between tongs, brush and a rubber duck in the tool bag something glows green; Ziad bends over it."""
    W_ = L.Country("dawn", c=(-1, 11), r=(10, 9), seed=3., grass=700, clear=((-2, 2), (-6, 1.6)))
    h0 = W_.h(0, -.2)
    BG = K.empty("bag", (-.10, -.55, h0))
    lt_ = Q.mat("lth", (.24, .10, .03), .6, bump=.4, bscale=24)
    V.lathe("bg", [(0, .0), (.30, .0), (.34, .03), (.35, .20), (.33, .34), (.315, .35), (.32, .20), (.30, .05), (0, .04)], lt_, BG, n=60, sy=.62)
    for s in (-1, 1):
        K.tube("bg", [(-.16, s * .20, .33), (-.12, s * .26, .50), (.12, s * .26, .50), (.16, s * .20, .33)], .016, lt_, BG)
    B = L.Bottle(BG, 1.15)
    B.E.location, B.E.rotation_euler = (.05, 0, .10), (0, .22, 0)
    for i, (x, y, a) in enumerate(((-.17, .03, -.3), (-.10, -.06, -.12), (.20, .05, .35))):
        K.prim("cylinder", "tl", (L.STEEL(), L.ORNG(), L.WOOD())[i], BG, loc=(x, y, .36), rot=(0, a, 0), radius=.017, depth=.36, vertices=18, bevel=.004)
    K.prim("torus", "tl", L.STEEL(), BG, loc=(-.225, .03, .53), rot=(PI / 2, 0, 0), major_radius=.040, minor_radius=.012)
    K.light("POINT", (-.05, -.70, h0 + .62), 5, (.25, 1, .65), .1).visible_glossy = False
    z = L.ziad((.42, -.12, h0), -.65)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        B.set(t, .45)
        zi(T, t, z, (.30, -.44, .95, -.6, .3), (-.26, -.50, .86, -.3, .5), ease(seg(u, .05, .35)), brows=.6, yaw=.10, pitch=.35, lean=.42, blink=lt - 1.1)
        cam((lerp(-1.3, -.4, u), lerp(-3.5, -3.0, ease(u)), h0 + lerp(1.05, .95, u)), (lerp(.12, .08, u), -.3, h0 + lerp(1.0, .92, ease(u))), 31, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_bottle(S, T):
    """A bottle of fizzy water! He lifts it against the rising sun like a treasure; it glows, small bubbles climb."""
    W_ = L.Country("dawn", c=(0, 11), r=(10, 9), seed=4., grass=500)
    b = L.burghi()
    B = L.Bottle(None, 1.35)
    K.light("AREA", (1.6, 1.8, 2.2), 60, (1, .66, .28), .8, (.2, -.3, 1.6)).visible_glossy = False
    h0 = W_.h(0, 0)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = ease(seg(u, .02, .25))
        bu(T, t, lt, b, -.12, 0, .20, z=h0, look=(.55, lerp(.0, .55, k)), wide=.7, brow=.7, tilt=-.07, arms=(lerp(1.2, 2.35, k), .9), blink=lt - 1.6)
        G.hold(b, B.E, 1, (.02, -.03, -.13), (0, .10 * math.sin(lt * 2), 0))
        B.set(t, .30)
        cam((lerp(1.1, -.5, u), lerp(-2.5, -2.9, u), h0 + lerp(.95, 1.2, u)), (.08, 0, h0 + lerp(1.22, 1.28, u)), 31, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_shake(S, T):
    """Do not shake it, I beg you. Burghi waves it about like a flag in his joy; it foams; both of Ziad's hands come and stop the arm in the air."""
    W_ = L.Country("dawn", c=(0, 11), r=(10, 9), seed=2., grass=600, clear=((-2, 2), (-6, 2)))
    h0 = W_.h(0, 0)
    b, z = L.burghi(), L.ziad((.58, .02, h0), -.75)
    B = L.Bottle(None, 1.2)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        q = 1 - seg(u, .30, .40)
        s = math.sin(lt * 17) * q
        bu(T, t, lt, b, -.40, -.05, .30, z=h0, look=(.7, .1), wide=lerp(1., .4, q), brow=.7, tilt=.06 * s, arms=(2.05 + .30 * s, 1.0), blink=lt - 1.5)
        G.hold(b, B.E, 1, (.03, -.04, -.12), (0, .5 * s, 0))
        B.set(t * 1.6, lerp(.95, .7, u))
        zi(T, t, z, (.30, -.42, 1.30, -.9, .5), (-.12, -.50, 1.34, -.9, .5), ease(seg(u, .12, .34)), .8 * (1 - q), brows=.8, yaw=.12, blink=lt - 1.)
        cam((lerp(-.8, .5, u), lerp(-3.3, -2.8, u), h0 + lerp(1.2, 1.4, u)), (.10, 0, h0 + 1.22), 32, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_red(S, T):
    """Ziad... why is the water red? He has dipped his claw in: it comes out red up to the elbow, and red drops fall back into the mirror."""
    W_ = L.Country("dawn", c=(0, 9.2), r=(11, 9.6), grass=400, clear=((-9, 9), (-9, 1)))
    b = L.burghi()
    D = W.Dots(26, (.42, .05, .01), .05, "drr")
    D.o.data.materials[0] = K.pbr("drr", (.36, .040, .008), .08, coat=1.)
    q = np.random.default_rng(3)
    P, X = q.uniform(0, 1, 26), q.uniform(-.05, .05, (26, 2))
    rd = K.pbr("rdd", (.36, .045, .010), .15, coat=1.)
    for o in [o for o in bpy.data.objects if o.parent and o.parent.name == "b_hand.1"]:
        o.data.materials.clear()
        o.data.materials.append(rd)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .30))
        W_.wave(lambda X_, Y_: .012 * np.sin(8 * np.hypot(X_ - .1, Y_ - .1) - 8 * lt) * np.exp(-np.hypot(X_ - .1, Y_ - .1) * .7))
        h = max(.10, W_.h(-.2, -.25))
        bu(T, t, lt, b, -.25, -.30, .35, z=h, look=(.8, lerp(-.6, .1, k)), wide=.9, brow=.6, nod=.10 * (1 - k), arms=(lerp(.4, 1.75, k), 1.6), blink=lt - 1.5)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.1"].matrix_world.translation
        a = (P + lt * .9) % 1
        D.set(np.stack([p.x + X[:, 0], p.y + X[:, 1], np.maximum(.0, p.z - .12 - 1.3 * a ** 2)], 1), .013 * (1 - .4 * a) * (k > .4))
        cam((lerp(-.6, .7, u), lerp(-3.0, -2.6, u), lerp(.9, 1.25, u)), (.02, 0, lerp(1.10, 1.26, u)), 31, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bird(S, T):
    """And why does not one bird sing? A long bare branch over the lake with one, two, five woven nests; they swing, and all are empty."""
    W_ = L.Country("dawn", c=(0, 12), r=(12, 10), grass=300, seed=2.)
    bk = Q.mat("trk", (.26, .14, .06), .95, bump=.9, bscale=14)
    K.tube("br", [(-3.2, .2, 2.7), (-1.6, .0, 2.50), (.1, .1, 2.40), (1.7, 0, 2.18), (2.6, .1, 1.9)], .055, bk, None, [1.6, 1.2, 1, .7, .35])
    for i, (x, z) in enumerate(((-1.9, 2.52), (-.7, 2.43), (.6, 2.36), (1.5, 2.22))):
        K.tube("br", [(x, .05, z), (x + .25, -.1, z + .30), (x + .55, -.05, z + .42)], .022, bk, None, [1.2, .8, .4])
        for j in range(5):
            o = L.blob(None, (x + .25 + .09 * j, -.10 + .05 * (j % 2), z + .30 + .035 * j), .085, L.leafmat("dawn"), i * 5 + j, .35, .3, 3)
    st = Q.mat("nst", (.58, .38, .12), .95, bump=1.2, bscale=45)
    NS = []
    for i, x in enumerate((-1.55, -.72, .12, .95, 1.75)):
        E = K.empty("nst", (x, .05, (2.50, 2.44, 2.40, 2.30, 2.14)[i]))
        h = (.62, .42, .72, .50, .60)[i]
        K.tube("ns", [(0, 0, 0), (0, 0, -h)], .010, st, E)
        V.lathe("ns", [(.012, -h + .02), (.07, -h - .02), (.150, -h - .14), (.165, -h - .25), (.130, -h - .36), (.05, -h - .41), (0, -h - .415)], st, E, n=40, wave=.06)
        K.prim("uv_sphere", "nh", Q.BLACK(), E, loc=(.0, -.135, -h - .22), scale=(.062, .035, .070), segments=30, ring_count=20)
        K.prim("torus", "nr", st, E, loc=(0, -.150, -h - .22), rot=(PI / 2, 0, 0), scale=(.9, 1, 1), major_radius=.070, minor_radius=.016)
        NS.append(E)
    z = L.ziad((-.35, .75, W_.h(-.35, .75)), .1)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        for i, E in enumerate(NS):
            E.rotation_euler = (.06 * math.sin(t * 1.3 + i), .11 * math.sin(t * 1.1 + i * 1.7), .5 * math.sin(t * .6 + i))
        zi(T, t, z, (.40, -.30, 1.30, -1., .5), (-.30, -.10, .95, -.4, .4), ease(seg(lt, .2, .6)), brows=.7, pitch=-.28, yaw=.25 * math.sin(lt * .9), blink=lt - 1.3)
        cam((lerp(-1.3, .9, u), lerp(-2.7, -3.3, u), lerp(1.45, 1.25, u)), (lerp(-.2, .15, u), 0, lerp(1.72, 1.62, u)), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_fly(S, T):
    """Not even a single fly! A huge spider's web with drops of dew between two stalks; he looks through it with one big eye, then holds an open honey pot up to the empty air."""
    W_ = L.Country("dawn", c=(0, 11), r=(11, 9.5), seed=3., grass=700, clear=((-1.6, 1.6), (-6, 2)))
    h0 = W_.h(0, 0)
    for s in (-1, 1):
        K.tube("sk", [(s * 1.02, -.62, h0 - .1), (s * .92, -.62, h0 + 1.0), (s * .70, -.62, h0 + 2.1)], .020, L.leafmat("day"), None, [1.4, 1, .4])
    c = Vector((0, -.62, h0 + 1.30))
    wb, P = Q.mat("web", (.9, .9, .75), .4, emit=(.9, .85, .6), es=.35), []
    n = 15
    rr = [(.88 if abs(math.cos(2 * PI * i / n)) > .6 else .66) * (1 + .06 * math.sin(i * 5)) for i in range(n)]
    for i in range(n):
        a = 2 * PI * i / n
        K.tube("wb", [tuple(c), tuple(c + Vector((rr[i] * math.cos(a), 0, rr[i] * math.sin(a))))], .0028, wb)
    for j in range(1, 13):
        ring = []
        for i in range(n + 1):
            a = 2 * PI * i / n
            q = (j + i / n) / 13.5
            ring.append(c + Vector((rr[i % n] * q * math.cos(a), 0, rr[i % n] * q * math.sin(a))))
            if i:
                m_ = (ring[-1] + ring[-2]) / 2 * .5 + c * .5
                m_ = (ring[-1] + ring[-2]) / 2 + (c - (ring[-1] + ring[-2]) / 2) * .05
                K.tube("wb", [tuple(ring[-2]), tuple(m_), tuple(ring[-1])], .0020, wb)
                P += [tuple(m_)] * (j % 2) + [tuple(ring[-1])] * ((i + j) % 3 == 0)
    D = W.Dots(len(P), (.75, 1, .85), .5, "dew")
    D.o.data.materials[0] = K.pbr("dew", (.75, 1, .88), .03, coat=1., alpha=.75, emit=(.7, 1, .8), es=.3)
    b = L.burghi()
    HP = K.empty("hpt", (0, 0, 0))
    V.lathe("hp", [(0, 0), (.075, 0), (.095, .03), (.098, .10), (.075, .145), (.080, .165), (.066, .165), (.060, .14)], Q.mat("hpt", (.60, .26, .06), .4, coat=.5), HP, n=40)
    K.prim("cylinder", "hp", K.pbr("hny", (1, .52, .03), .1, coat=1., emit=(1, .40, .01), es=.25), HP, loc=(0, 0, .145), radius=.062, depth=.02, vertices=40)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        D.set(P, .0085 + .0015 * np.sin(np.arange(len(P)) + t))
        k = ease(seg(u, .30, .50))
        bu(T, t, lt, b, lerp(-.05, .05, u), lerp(.0, .10, k), .10, z=h0, look=(.7 * math.sin(lt * 3), .3 * math.cos(lt * 2.1)), wide=1., brow=.7, tilt=.08 * math.sin(lt * 1.6), arms=(lerp(1.0, 2.25, k), 1.2), blink=lt - 1.2)
        G.hold(b, HP, 1, (.0, -.06, -.02), (.15, 0, 0))
        cam((lerp(-.9, .7, u), lerp(-2.5, -2.8, u), h0 + lerp(1.2, 1.32, u)), (0, 0, h0 + 1.28), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_night(S, T):
    """Something happened here, in one night. Ziad alone on the pier, small, before the red mirror; the sun goes down again behind the hills, the picture runs back into the dark."""
    W_ = L.Country("dawn", c=(0, 12), r=(11, 10.5), grass=500, trees=34)
    L.jetty(0, -2.6, 3.4)
    z = L.ziad((0, 1.2, .34), 2.6)
    LG = [o for o in bpy.data.objects if o.type == "LIGHT"]
    E0 = [o.data.energy for o in LG]
    gm = [m for m in bpy.data.materials if m.name.startswith(("gr", "hgr", "grad")) and m.use_nodes]
    NT = [(n, n.inputs["Strength"].default_value) for m in bpy.data.materials if m.use_nodes for n in m.node_tree.nodes if n.type == "EMISSION"]

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = 1 - .93 * ease(seg(u, .35, 1))
        for o, e in zip(LG, E0):
            o.data.energy = e * k
        for n, e in NT:
            n.inputs["Strength"].default_value = e * lerp(.12, 1, k)
        zi(T, t, z, (.40, -.24, 1.02, -.5, .4), None, ease(seg(lt, .2, .7)), brows=.3, yaw=.7 * (1 - seg(u, .1, .4)), pitch=.05, blink=lt - 1.)
        cam((lerp(-1.2, .3, u), lerp(-2.6, -4.6, ease(u)), lerp(1.4, 2.3, u)), (0, 2, lerp(1.35, 1.1, u)), 33, roll=lerp(.03, -.03, u))
        return {}
    return anim
