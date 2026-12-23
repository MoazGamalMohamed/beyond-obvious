"""FILM 19, scene 1: a tomato where nobody may enter.

Lines: (wind; a siren; the barrier) 0 B stop where you are! Where is your passport? | 1 Z Burghi... you are talking to a tomato | 2 B a tomato?! On an island that nobody may enter?! | 3 Z yes, it was found growing alone between black stones | 4 B and there is no house here, no farm, no restaurant! |
5 Z and only a few scientists come in, with a permit | 6 B then there is a smuggler! And I am the officer of the border and I shall find him! | 7 Z to find him we must see how this place was born | 8 B born? Are islands born? | 9 Z this one was born before people's eyes. And my grandfather is older than she is!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Iceland Review"), (5, 5, "Environment Agency of Iceland")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_glow)), dict(t0=w(0) - .3, f=live(s_halt)), dict(t0=w(1) - .3, f=live(s_talk)), dict(t0=w(2) - .3, f=live(s_nose)), dict(t0=w(3) - .3, f=live(s_alone)), dict(t0=w(4) - .3, f=live(s_menu)), dict(t0=w(5) - .3, f=live(s_permit)),
            dict(t0=w(6) - .3, f=live(s_vow)), dict(t0=w(7) - .3, f=live(s_rewind)), dict(t0=w(8) - .3, f=live(s_cradle)), dict(t0=w(9) - .3, f=live(s_grandpa))]


def s_glow(S, T):
    """Black lava in green mist; a red glow; the camera creeps nearer over cracks: a tomato, asleep. A search light finds it, it opens its eyes, the red and yellow barrier falls down in front of it."""
    h = I.lava(look="mist", k=.55, seed=6)
    TM = I.Tomato((0, 3.0, h(0, 3.0)))
    B = I.Barrier((-1.25, 2.15, h(-1.25, 2.15) - .05), 2.5, h=.62)
    ST = I.steam(1500, ((-3, 8), (2.4, 6.5), (5, 11), (-6, 12)))
    K.light("AREA", (.2, 1.9, 1.5), 9, (1, .30, .10), .4, (0, 3, .4)).visible_glossy = False
    l = K.light("SPOT", (4.5, -2.5, 4.2), 0, (1, .86, .52), .1, (0, 3, .4), angle=11, blend=.25)

    def anim(t, lt, u):
        ST(lt)
        k = seg(u, .42, .60)
        l.data.energy = 2600 * (k > 0)
        p = Vector((lerp(-3.2, 0, ease(k)), lerp(5, 3, ease(k)), .35))
        l.rotation_euler = (p - l.location).to_track_quat("-Z", "Y").to_euler()
        TM.act(lt, (.5, .4), ease(seg(u, .62, .68)), .8 * seg(u, .80, .84))
        q = seg(u, .74, .84)
        B.set(1.35 * (1 - q * q) + .10 * math.sin(PI * seg(u, .84, .92)))
        cam((lerp(1.5, -.25, ease(u)), lerp(-2.4, .55, ease(u)), lerp(.95, .72, u)), (lerp(.2, .05, u), 3.0, lerp(.30, .48, u)), 27, roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_halt(S, T):
    """Stop where you are! Where is your passport? Burghi storms in from the mist with a lantern, skids to a halt behind the barrier and holds out his hand to the tomato."""
    h = I.lava(look="mist", k=.9, seed=6)
    TM = I.Tomato((.52, .62, h(.52, .62)), 1.25)
    TM.E.rotation_euler.z = PI * .80
    B = I.Barrier((-1.3, 1.05, h(-1.3, 1.05) - .04), 2.6, h=.66)
    b = I.burghi()
    I.steam(900, ((-3, 8), (2.4, 9), (5, 11)))(1)
    I.key(1.3, (0, 1.8, 1.1))

    def anim(t, lt, u):
        q = ease(seg(u, 0, .22))
        y = lerp(5.2, 1.72, q)
        s = math.sin(lt * 6)
        bu(T, t, lt, b, lerp(-1.2, -.12, q), y, .10, z=h(-.1, 1.7) + .02, look=(.4, -.75), wide=.8, brow=-1., nod=.10 + .05 * s, tilt=-.10 * (1 - q) + .04 * s, arms=(1.2 + .10 * s, 2.4 * (u < .55) + 1.5), blink=lt - 1.9)
        TM.act(lt, (-.4, .8), 1., .5)
        B.set(.03 * math.sin(lt * 9) * math.exp(-lt * 2))
        cam((lerp(1.5, .75, ease(u)), lerp(-1.35, -.95, u), lerp(.55, .80, u)), (.10, 1.7, lerp(.80, .92, u)), 25, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_talk(S, T):
    """Burghi, you are talking to a tomato. Ziad crouches a little beside the plant, points at it with an open hand, eyebrows up, half laughing."""
    h = I.lava(look="mist", k=1., seed=8)
    z = I.ziad((.32, 1.5, h(.32, 1.5)), -.15)
    TM = I.Tomato((-.42, .85, h(-.42, .85)), 1.35)
    I.key(1.3, (0, 1.4, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        g = z.matrix_basis.inverted() @ Vector((-.28, .86, .82))
        zi(T, t, z, (.42, -.20, 1.12 + .03 * s, -.6, .5), (g.x, g.y, g.z + .02 * s, -1.0, .35), ease(seg(u, .05, .30)), yaw=.25 - .5 * seg(u, .5, .7), pitch=.12, lean=.16, brows=.6, blink=lt - .8, tilt=-.10)
        TM.act(lt, (.3, .5), 1., 0.)
        cam((lerp(-.75, .15, ease(u)), lerp(-1.55, -1.25, u), lerp(.95, 1.15, u)), (.02, 1.3, lerp(1.0, 1.08, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_nose(S, T):
    """A tomato?! On an island that nobody may enter?! Burghi has laid himself on his belly, visor to skin with the tomato; the cap jumps; the tomato smiles politely."""
    h = I.lava(look="lemon", k=.9, seed=9)
    TM = I.Tomato((.36, .35, h(.36, .35) + .02), 1.75)
    TM.E.rotation_euler.z = -.75
    b = I.burghi()
    I.key(1.35, (0, .4, .9))

    def anim(t, lt, u):
        p = math.exp(-((u - .08) / .05) ** 2) + math.exp(-((u - .60) / .05) ** 2)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, lerp(-.62, -.46, ease(seg(u, .1, .4))), .55, .62, z=h(-.5, .55) - .02 + .05 * p, look=(.75, -.6), wide=1.2, brow=.9, nod=.26 + .03 * s, tilt=.10, arms=(2.1 + .3 * p, 2.1 + .3 * p), blink=lt - 2.2)
        bpy.data.objects["ocap"].location.z = .410 + .16 * p
        TM.act(lt, (-.9, .8), 1., .9 * seg(u, .35, .42) * (1 - seg(u, .9, 1)))
        cam((lerp(.62, -.10, ease(u)), lerp(-1.75, -1.45, u), lerp(.66, .92, u)), (-.02, .5, .86), 28, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_alone(S, T):
    """It was found growing alone between black stones. One red dot; the camera rises from the tomato higher and higher: black lava, black cliffs, the whole black island in a green sea, not one other green leaf."""
    tick, sh = I.sea(.25, look="sea", k=1., w=40, y0=-40)
    f = lambda x, y: 3.2 * max(0, 1 - (math.hypot(x / 13, (y - 9) / 10) * (1 + .10 * K.fbm(x * .2, y * .2, 3, 3))) ** 5) - 1.2 + .5 * K.fbm(x * .35, y * .35, 4, 5) + 2.2 * math.exp(-(((x + 5) / 3) ** 2 + ((y - 14) / 3) ** 2)) + 1.6 * math.exp(-(((x - 5) / 3) ** 2 + ((y - 13) / 3) ** 2))
    K.terrain("il", I.LAVA(), (60, 60), 330, lambda x, y: max(f(x, y + 9), -1.3), None).location = (0, 9, 0)
    z0 = f(0, 3.0)
    TM = I.Tomato((0, 3.0, z0))
    GL = K.prim("ico_sphere", "gw", K.pbr("i_gw", (1, .06, .01), .5, emit=(1, .05, .005), es=2.), None, loc=(0, 3.0, z0 + .4), radius=.12, subdivisions=3)
    K.light("AREA", (-1, 1.0, z0 + 2.0), 60, (1, .84, .52), 1, (0, 3, z0 + .4)).visible_glossy = False
    G = I.Gulls(14, I.circle(14, (0, 6, 9.5), (5, 13), 1.5, .5), 1.2)

    def anim(t, lt, u):
        tick(t)
        G.act(t)
        k = ease(seg(u, .10, 1))
        TM.act(lt, (0, .8 * seg(u, .1, .3)))
        GL.scale = (1 + 2.2 * k,) * 3 if u > .45 else (1e-4,) * 3
        cam((lerp(.35, -7, k), lerp(1.75, -13, k), z0 + lerp(.62, 17, k ** 1.4)), (0, lerp(3.0, 6.5, k), z0 + lerp(.42, -1, k)), lerp(28, 24, k), roll=lerp(.03, -.10, u))
        return {}
    return anim


def s_menu(S, T):
    """No house, no farm, no restaurant! Burghi, a napkin round his neck, sits at a set table in the middle of the black nothing, knife and fork up; the wind takes the table cloth."""
    h = I.lava(look="lemon", k=1.05, seed=12)
    b = I.burghi()
    for x, y in ((-.42, .55), (.42, .55), (-.42, 1.05), (.42, 1.05)):
        K.prim("cylinder", "tb", A.WOOD(), None, loc=(x, y, .32), radius=.03, depth=.70, vertices=20)
    K.prim("cube", "tb", A.WOOD(), None, loc=(0, .8, .68), scale=(.52, .34, .02), size=2, bevel=.008)
    K.prim("cylinder", "pl", A.CREAM(), None, loc=(0, .72, .712), radius=.17, depth=.014, vertices=50, bevel=.005)
    CL = M.sheet("cl", 26, 14, lambda a, c: (0, 0, 0), I.VERM(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 26), np.linspace(0, 1, 14))
    H = [bpy.data.objects["b_hand.%d" % s] for s in (-1, 1)]
    K.tube("kn", [(0, -.02, -.10), (0, -.02, .10)], .012, A.LEATH(), H[0])
    K.prim("uv_sphere", "kn", A.STEEL(), H[0], loc=(0, -.02, .20), scale=(.026, .006, .12), segments=24, ring_count=14)
    K.tube("fk", [(0, -.02, -.10), (0, -.02, .16)], .011, A.STEEL(), H[1])
    for q in (-1, 0, 1):
        K.tube("fk", [(q * .024, -.02, .16), (q * .024, -.02, .27)], .006, A.STEEL(), H[1])
    I.key(1.35, (0, 1, 1))

    def anim(t, lt, u):
        s = math.sin(lt * 4.2)
        k = seg(u, .55, 1)
        bu(T, t, lt, b, 0, 1.28, .10 * s, z=.05, look=(math.sin(lt * 2.6), -.1), wide=.7, brow=-.3, nod=.05 * s, tilt=.08 * s, arms=(2.0 + .3 * abs(s), 2.0 + .3 * abs(s)), blink=lt - 1.5)
        x = X * .60 + 3.4 * k ** 1.5
        z_ = .716 + .5 * k + (.10 + .5 * k) * k * np.sin(X * 4 + Y * 3 - lt * 9) - .20 * np.maximum(0, np.abs(X) - .86) / .14 * (1 - k)
        A.put(CL, np.column_stack([x.ravel(), (.42 + .76 * Y).ravel(), z_.ravel() - .004]))
        cam((lerp(-1.3, 1.1, ease(u)), lerp(-2.0, -1.7, u), lerp(1.25, 1.55, u)), (.05, 1.1, lerp(.95, 1.05, u)), 25, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_permit(S, T):
    """Only a few scientists come in, with a permit. A line of three small people with rucksacks walks over the lava to the barrier, holds up papers; it opens for them; Ziad stands in front and counts them on his fingers."""
    h = I.lava(look="mist", k=1.15, seed=14)
    z = I.ziad((-.72, 1.15, h(-.72, 1.15)), .30)
    B = I.Barrier((.05, 3.1, h(.05, 3.1)), 2.4, h=.9)
    P = []
    for i, (c, ht, bd) in enumerate((((.50, .20, .02), "cap", (.32, .16, .05)), ((.05, .24, .13), "scarf", None), ((.55, .34, .03), None, (.50, .42, .28)))):
        m = A.Man((0, 0, 0), 0, c, hat=ht, beard=bd, glasses=i != 1, s=.92)
        K.prim("cube", "rs", I.OFFI(), m.E, loc=(0, .27, 1.02), scale=(.17, .10, .22), size=2, bevel=.05)
        pp = K.empty("pp", (0, 0, 0), m.E)
        K.prim("cube", "pp", A.PAPER(), pp, scale=(.09, .004, .12), size=2)
        K.prim("cylinder", "pp", I.VERM(), pp, loc=(.03, -.008, -.06), rot=(PI / 2, 0, 0), radius=.028, depth=.004, vertices=24)
        P.append((m, pp))
    I.key(1.3, (0, 1.6, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        zi(T, t, z, (.40, -.26, 1.34 + .03 * s, -1.6, .15), (-.22, -.20, 1.02, -.8, .6), ease(seg(u, .05, .30)), yaw=-.35 + .5 * seg(u, .5, .7), brows=.35, blink=lt - 1.2)
        for i, (m, pp) in enumerate(P):
            d = lt * .62 - i * 1.05
            y = 5.6 - d
            m.E.location.x, m.E.location.y = 1.15 + .12 * math.sin(i * 2), y
            m.z0 = h(1.15, y)
            m.walk(lt * 5.4 + i, 1.)
            m.arm(1, (.20, -.38, 1.42))
            m.arm(-1, (-.30, -.10 * math.sin(lt * 5.4 + i), .82))
            m.look(-.4, 0, 1)
            pp.location, pp.rotation_euler = (.20, -.44, 1.54), (0, .06 * math.sin(lt * 4 + i), 0)
        B.set(1.35 * ease(seg(u, .14, .34)))
        cam((lerp(.9, -.15, ease(u)), lerp(-1.75, -1.45, u), lerp(1.45, 1.30, u)), (.18, 2, lerp(1.05, 1.12, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_vow(S, T):
    """There is a smuggler! And I am the officer of the border, I shall find him! Burghi on top of his desk, salutes, the whistle, a cape of wind; from below, the sky lemon and huge behind him; the tomato in the foreground salutes with a leaf."""
    h = I.lava(look="lemon", k=1.1, seed=16)
    I.post((0, 1.5, h(0, 1.5) - .02))
    b = I.burghi()
    CP = M.sheet("cp", 18, 14, lambda a, c: (0, 0, 0), I.OFFI(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 18), np.linspace(0, 1, 14))
    TM = I.Tomato((.92, .55, h(.92, .55)), 1.1)
    B = I.Barrier((-1.9, 2.6, 0), 2.0, h=1.0)
    I.key(1.4, (0, 1.5, 1.6))
    z0 = h(0, 1.5) + .73

    def anim(t, lt, u):
        s = math.sin(lt * 3.4)
        up = seg(u, .28, .40)
        bu(T, t, lt, b, 0, 1.55, .12 * s, z=z0, look=(.2 * s, .35), wide=.5, brow=-.8, nod=-.10, tilt=.05 * s, arms=(lerp(.6, 2.75, ease(up)), .7 + .2 * s), blink=lt - 2.7)
        A.put(CP, np.column_stack([(X * (.17 + .30 * Y) + .75 * Y ** 1.3).ravel(), (1.76 + .10 * np.sin(Y * 6 - lt * 9 + X)).ravel(), (z0 + .90 - .62 * Y + .09 * np.sin(Y * 7 - lt * 10 + X * 2) * Y).ravel()]))
        TM.act(lt, (-.7, .9), 1., .4)
        B.set(.5 + .4 * math.sin(lt * 2))
        cam((lerp(-1.25, .95, ease(u)), lerp(-1.75, -1.5, u), lerp(.45, .62, u)), (.05, 1.5, lerp(1.42, 1.52, u)), 23, roll=lerp(-.10, .09, u))
        return {}
    return anim


def s_rewind(S, T):
    """We must see how this place was born. Ziad turns his hand anticlockwise like a clock, and behind him the whole island runs backwards: it sinks, smokes, glows, and is gone; only the sea stays."""
    tick, sh = I.sea(.20, look="lemon", k=1.05)
    for i, (x, y, r) in enumerate(((-.7, 1.4, .55), (-.2, 1.7, .5), (-1.2, 1.8, .6))):
        M.chunk(None, r, i + 3, I.LAVA(), .55, 4).location = (x, y, .02)
    z = I.ziad((-.62, 1.4, .27), .28)
    VO = I.Volcano((2.4, 17, 0), 1.35, 12600, 4800, 500)
    I.key(1.35, (0, 1.4, 1.4))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .25, .92))
        VO.act(60 - lt * 2.4, 1 - k, 1.0 * seg(u, .22, .40) * (1 - seg(u, .88, .97)), seg(u, .30, .45) * (1 - seg(u, .84, .95)))
        a = -lt * 2.2
        g = z.matrix_basis.inverted() @ Vector((.05, 1.02, 1.55))
        zi(T, t, z, (g.x + .13 * math.cos(a), g.y, g.z + .13 * math.sin(a), -1.3, .2), None, ease(seg(u, .05, .25)), yaw=-.15 + .55 * seg(u, .35, .6), brows=.4, blink=lt - .7, lean=.05)
        cam((lerp(-1.3, -.2, ease(u)), lerp(-1.7, -1.35, u), lerp(1.75, 1.60, u)), (lerp(.05, .35, u), 3, lerp(1.45, 1.55, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_cradle(S, T):
    """Born? Are islands born? Burghi rocks a wooden cradle; in it, tucked up under a blanket, a little black island that smokes and hiccups a spark."""
    h = I.lava(look="mist", k=1.05, seed=18)
    b = I.burghi()
    CR = K.empty("cr", (.42, .62, .0))
    for q in (-1, 1):
        K.prim("cube", "cr", A.WOOD(), CR, loc=(q * .40, 0, .46), rot=(0, q * .16, 0), scale=(.022, .30, .26), size=2, bevel=.01)
        K.prim("cube", "cr", A.WOOD(), CR, loc=(0, q * .28, .36), rot=(-q * .16, 0, 0), scale=(.40, .020, .16), size=2, bevel=.01)
        K.tube("cr", [(q * .36, -.36, .24), (q * .36, -.18, .10), (q * .36, 0, .06), (q * .36, .18, .10), (q * .36, .36, .24)], .026, A.WOOD(), CR)
    K.prim("cube", "cr", A.WOOD(), CR, loc=(0, 0, .22), scale=(.38, .26, .02), size=2)
    IS = K.empty("bi", (0, 0, .42), CR)
    K.terrain("bi", I.LAVA(), (.72, .52), 70, lambda x, y: .42 * math.exp(-(math.hypot(x, y) / .17) ** 2) - .22 * math.exp(-(math.hypot(x, y) / .055) ** 2) + .05 * K.fbm(x * 8, y * 8, 3, 4), IS)
    for q in (-1, 1):
        K.prim("uv_sphere", "be", A.CREAM(), IS, loc=(q * .055, -.150, .20), scale=(.040, .024, .044), segments=26, ring_count=16)
        K.prim("uv_sphere", "be", A.BLACK(), IS, loc=(q * .052, -.171, .20), scale=(.018, .010, .022), segments=20, ring_count=12)
    BK = K.terrain("bk", I.YEL(), (.74, .26), 40, lambda x, y: .10 * math.exp(-(x / .22) ** 2) + .012 * math.sin(x * 40) * math.sin(y * 40), CR)
    BK.location = (0, -.15, .49)
    SM = W.Dots(900, (.26, .22, .15), .05, "sm")
    SP = W.Dots(60, (1, .34, .04), 2.4, "sp")
    q_ = np.random.default_rng(3).random((900, 4))
    I.key(1.35, (0, .8, 1))

    def anim(t, lt, u):
        s = math.sin(lt * 3.2)
        hic = math.exp(-((u - .62) / .04) ** 2)
        CR.rotation_euler = (0, .16 * s, 0)
        CR.location.x = .42 + .04 * s
        IS.scale = (1, 1, 1 + .16 * hic + .03 * s)
        bu(T, t, lt, b, -.48, .98, .50, z=h(-.48, .98) + .03, look=(.75, -.65), wide=.9, brow=.6, nod=.16, tilt=.14 * s, arms=(1.1 + .22 * s, .6), blink=lt - 1.1)
        bpy.context.view_layer.update()
        p = IS.matrix_world @ Vector((0, 0, .25))
        g = (lt * .5 + q_[:, 0]) % 1
        SM.set(np.column_stack([p.x + (.03 + .16 * g) * (q_[:, 1] - .5) + .10 * g * np.sin(g * 5 + lt), p.y + (.03 + .16 * g) * (q_[:, 2] - .5), p.z + .85 * g]), (.004 + .016 * g) * (1 - g) * (.4 + q_[:, 3]) + 1e-5)
        k = seg(u, .60, .86)
        a = q_[:60, 0] * 6.283
        r = .30 * k * (.3 + q_[:60, 1])
        SP.set(np.column_stack([p.x + r * np.cos(a), p.y + r * np.sin(a), p.z + .9 * k * (.4 + .6 * q_[:60, 2]) - 1.1 * k * k]), (.010 * (0 < k < 1) + 1e-5) * (.4 + q_[:60, 3]))
        cam((lerp(1.2, -.15, ease(u)), lerp(-1.75, -1.45, u), lerp(1.45, 1.20, u)), (-.02, .8, lerp(.80, .86, u)), 26, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_grandpa(S, T):
    """She was born before people's eyes, and my grandfather is older! Ziad with his arm round a small old man with a white beard and a stick; at the grandfather's knee the little volcano puffs; he pats her head."""
    h = I.lava(look="lemon", k=1.1, seed=20)
    z = I.ziad((-.45, 1.2, h(-.45, 1.2)), .18)
    G = A.Man((.42, 1.12, 0), -.12, (.12, .22, .10), hat=None, beard=(.62, .56, .42), glasses=True, s=.93, skin=(.27, .12, .055))
    G.z0 = h(.42, 1.12)
    K.tube("st", [(.05, 0, 0), (.0, 0, .75), (.03, 0, .90), (.10, 0, .92)], .018, A.WOOD(), None).location = (.86, .86, h(.86, .86))
    IS = K.empty("bi", (.12, .42, h(.28, .42) - .02))
    K.terrain("bi", I.LAVA(), (.95, .8), 80, lambda x, y: .52 * math.exp(-(math.hypot(x, y) / .20) ** 2) - .24 * math.exp(-(math.hypot(x, y) / .06) ** 2) + .05 * K.fbm(x * 8, y * 8, 3, 4), IS)
    for q in (-1, 1):
        K.prim("uv_sphere", "be", A.CREAM(), IS, loc=(q * .062, -.175, .24), scale=(.046, .028, .050), segments=26, ring_count=16)
        K.prim("uv_sphere", "be", A.BLACK(), IS, loc=(q * .058, -.199, .25), scale=(.020, .011, .025), segments=20, ring_count=12)
    SM = W.Dots(700, (.26, .22, .15), .05, "sm")
    q_ = np.random.default_rng(3).random((700, 4))
    I.key(1.35, (0, 1.2, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        zi(T, t, z, (.42, .02, 1.42, -.5, .5), (-.40, -.24, 1.20 + .03 * s, -.6, .3), ease(seg(u, .05, .3)), yaw=-.30 + .30 * seg(u, .5, .7), brows=.4, blink=lt - 1.6, tilt=.08)
        G.walk(0, 0)
        G.arm(1, (.42, -.24, .98))
        G.arm(-1, (-.20, -.50, .76 + .04 * abs(math.sin(lt * 4))))
        G.H.rotation_euler = (.22 * (u < .55), .06 * s, -.2 * (u < .55))
        G.look(-.3 * (u < .55), -.6 * (u < .55), 1, .5 * seg(u, .55, .65) * abs(math.sin(lt * 6)))
        IS.scale = (1, 1, 1 + .05 * math.sin(lt * 8))
        p = Vector((.12, .42, h(.28, .42) + .30))
        g = (lt * .5 + q_[:, 0]) % 1
        SM.set(np.column_stack([p.x + (.04 + .22 * g) * (q_[:, 1] - .5) + .16 * g, p.y + (.04 + .16 * g) * (q_[:, 2] - .5), p.z + .75 * g]), (.004 + .016 * g) * (1 - g) * (.4 + q_[:, 3]) + 1e-5)
        cam((lerp(-.85, .45, ease(u)), lerp(-2.3, -1.9, u), lerp(1.05, 1.25, u)), (.02, 1.1, lerp(.90, .95, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim
