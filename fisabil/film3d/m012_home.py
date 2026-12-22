"""FS-M001 «من على الباب؟», scene 12: the way up, the sun, the next case. And one last knock.

Lines: 0 B how do we go up, the button is broken | 1 Z we drop the weights, as the two men did | 2 B we are flying | 3 Z look, the sun | 4 B if you were in the submarine, would you open the door |
5 Z the next case is waiting, follow us | 6 B and what is the case | 7 Z the water that melts lead | 8 B this time you go down alone | knock | 9 B Ziad, the bag is with me, so who is at the door | knock.
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as A
    import m002_button as B2
    import numpy as np
    import paper as Pp
    import sea
    import sea2 as Q
    import sea3 as Q3
    import sea4 as Z4
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    from m005_lights import dark, eyes_glow, specks, window_out
    from m006_press import grip
    from m010_bag import swim, tag
    from m011_true import old_bag
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_burst", "s_race")


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_broken)), dict(t0=w(1) - .3, f=live(s_lever)), dict(t0=w(1, 2) - .1, f=live(s_drop)), dict(t0=w(2) - .35, f=live(s_fly)), dict(t0=T.we(2) + .25, f=live(s_race)),
            dict(t0=w(3) - 1.15, f=live(s_burst)), dict(t0=w(3) - .1, f=live(s_sun)), dict(t0=w(4) - .55, f=live(s_you)), dict(t0=w(5) - .35, f=live(s_board)), dict(t0=w(6) - .3, f=live(s_peek)),
            dict(t0=w(7) - .3, f=live(s_lead)), dict(t0=w(8) - .4, f=live(s_alone)), dict(t0=T.k[0][0] - .3, f=live(s_quiet)), dict(t0=w(9) - .25, f=live(s_bagin)), dict(t0=w(9, 3) - .2, f=live(s_whose)), dict(t0=T.k[1][0] - .22, f=live(s_last))]


def s_broken(S, T):
    """A hole where the red button was, a spring, and a robot who pushes the spring anyway."""
    c = C.cabin()
    B2.console(red=False, loc=(0, -.98, 0))
    z, b = pair(c, .56, -.14, zy=.25, by=-.42)
    K.light("AREA", (.6, -1.9, 1.9), 26, (1, .75, .5), .8, (.1, -.6, 1.1))
    a0 = T.w(0, 2) - .1

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["alarm"].data.energy = 26 * (.5 + .5 * math.sin(t * 7))
        k = ease(seg(lt, a0, a0 + .25))
        hit = abs(math.sin(lt * 7)) * k
        C.act(t, T.amp(t, "B"), look=(.35, lerp(.2, -1, k)), wide=.6, brow=-1, yaw=lerp(.5, .12, k), nod=lerp(0, .24, k), arms=(lerp(1.6, .9 + .7 * hit, k), lerp(1.6, .9 + .7 * (1 - hit), k)), shake=.7, blink=lt - 1.2)
        for o in bpy.data.objects:
            if o.name.startswith("k_spring"):
                o.scale = (1, 1, 1 + .55 * math.exp(-2.2 * max(0, lt - a0)) * math.sin(max(0, lt - a0) * 26))
        hands(z, HANG, ((.30, -.24, 1.30, -1.0, .2), (-.30, -.24, 1.30, -1.0, .2)), ease(seg(lt, .6, .9)))
        K.face(z, brows=.7, lids=.3, yaw=-.35, pitch=.12, blink=lt - 2.1)
        cam((lerp(-.65, .45, ease(u)), lerp(-1.86, -1.90, u), lerp(1.75, 1.50, u)), (.05, -.6, lerp(1.10, 1.08, u)), 26, roll=lerp(-.12, .08, u))
        return {"depth": 10935}
    return anim


def s_lever(S, T):
    """A lever as tall as Ziad. He hangs his whole weight on it."""
    c = C.cabin()
    z, b = pair(c, .36, -.72, zy=-.30, by=.05, zr=-.35)
    K.light("AREA", (-1.0, -1.8, 1.0), 24, (1, .45, .2), .7, (0, -.4, 1.3))
    K.light("AREA", (1.1, -1.3, 2.2), 20, (.8, .9, 1), .7, (0, -.4, 1.3))
    L = K.empty("lev", (.02, -.55, .40))
    stl, red, yl = K.pbr("ls", (.6, .63, .67), .2, 1.), K.pbr("lr", (.9, .04, .02), .2, coat=.8), K.pbr("ly", (1, .62, .03), .4, coat=.4)
    K.prim("cube", "lb", yl, None, loc=(.02, -.55, .30), scale=(.13, .24, .14), bevel=.03, size=2)
    K.prim("cylinder", "l1", stl, L, loc=(0, 0, .52), radius=.030, depth=1.05, vertices=28)
    K.prim("cylinder", "l2", red, L, loc=(0, 0, 1.06), rot=(0, PI / 2, 0), radius=.045, depth=.36, vertices=32, bevel=.02)
    p0 = T.w(1, 1) - T.w(1) + .3

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, p0 - .1, p0 + .35))
        st = .02 * math.sin(t * 40) * (1 - k) * (lt > .2)
        a = lerp(-.25, .85, k) + st
        L.rotation_euler = (a, 0, 0)
        tp = L.location + Vector((0, -math.sin(a) * 1.06, math.cos(a) * 1.06))
        z.location.z = -.10 * k
        loc = z.matrix_world.inverted() @ tp
        hands(z, ((loc.x + .13, loc.y + .12, loc.z, .1, 1.3), (loc.x - .13, loc.y + .12, loc.z, .1, 1.3)))
        K.face(z, brows=-.4, lids=lerp(.1, -.35, 1 - k), jaw=max(T.amp(t, "Z"), .25), yaw=-.20, pitch=lerp(.02, .15, k), lean=.15 * k, blink=9)
        C.act(t, 0, look=(.8, .1), wide=.5, brow=-.7, yaw=.4, arms=(.5, .5), blink=lt - .8)
        cam((lerp(-.75, -.35, ease(u)), lerp(-1.84, -1.85, u), lerp(.65, 1.05, u)), (.12, -.4, lerp(1.25, 1.12, u)), 24, roll=lerp(.12, -.08, u))
        return {"depth": 10935}
    return anim


def s_drop(S, T):
    """Two blocks of iron fall, and the submarine jumps like a cork."""
    K.world((.005, .015, .055), 1)
    K.Fog(9, 38, (.012, .035, .11), .6)
    Z4.ooze(seed=41., n=200)
    sub = K.submarine()
    K.head_beams(sub, 1300, .5, 9)
    ir = K.pbr("ir", (.20, .21, .24), .45, .8, bump=.4, bscale=14)
    yl = K.pbr("iy", (1, .62, .03), .4, coat=.3)
    W = []
    for s in (-1, 1):
        E = K.empty("wt", (0, 0, 0))
        K.prim("cube", "w", ir, E, scale=(.26, .62, .20), bevel=.04, size=2)
        for y in (-.35, .35):
            K.prim("cube", "wy", yl, E, loc=(0, y, 0), scale=(.265, .06, .205), bevel=.02, size=2)
        W.append((E, s))
    P = Z4.puffs(60, 13)
    K.light("AREA", (-4.4, -5, 4), 460, (1, .92, .8), 2, (0, 0, 1.2))
    K.light("AREA", (5, 4, 3.5), 620, (.25, .55, 1), 2.6, (0, 0, 1.2))
    st = specks(110, ((-9, 9), (-4, 12), (0, 8)), 105, ((.9, .95, 1),), (.006, .018), 1.4)
    a = .42

    def anim(t, lt, u):
        swim(st, t)
        q = max(0, lt - a)
        up = .9 * q * q + .25 * q
        sub.location = (0, 0, 1.55 + up + .03 * math.sin(t * 25) * (q <= 0))
        sub.rotation_euler = (-.10 * ease(seg(q, 0, .8)), .05 * math.sin(q * 5) * math.exp(-q), .62)
        for E, s in W:
            z = max(.16, 1.00 - 3.2 * q * q)
            c_, s_ = math.cos(.62), math.sin(.62)
            E.location = (s * .34 * c_, s * .34 * s_, z if q > 0 else 1.0)
            E.rotation_euler = (.35 * s * seg(q, .1, .5), .2 * s * seg(q, .1, .5), .62)
        Z4.puff_move(P, (0, 0, -.05), max(0, q - .48), 2.3, .30)
        cam((lerp(-4.4, -2.8, ease(u)), lerp(-5.6, -6.6, u), lerp(.40, .55, u)), (0, 0, lerp(1.1, 1.7, ease(u))), 27, roll=lerp(-.08, .06, u))
        return {"depth": int(10935 - 6 * up)}
    return anim


def s_fly(S, T):
    """No gravity in a rising submarine (in Burghi's opinion). Everything loose takes off."""
    c = C.cabin()
    z, b = pair(c, .52, -.20, zy=-.05, by=-.45)
    K.light("AREA", (-.8, -1.9, 1.2), 30, (.35, .75, 1), .8, (0, -.4, 1.4))
    K.light("AREA", (1.0, -1.7, 2.1), 18, (1, .8, .55), .7, (0, -.4, 1.4))
    rnd = random.Random(6)
    ms = [K.pbr("fl%d" % i, q, .25, coat=.6) for i, q in enumerate(((.95, .10, .05), (1, .66, .05), (.05, .55, .60), (.95, .93, .85)))]
    F = []
    for i in range(16):
        k = ("cylinder", "cube", "uv_sphere", "torus")[i % 4]
        kw = dict(cylinder=dict(radius=.045, depth=.10), cube=dict(size=.08), uv_sphere=dict(radius=.04), torus=dict(major_radius=.05, minor_radius=.014))[k]
        F.append((K.prim(k, "fo", ms[i % 4], None, **kw), rnd.uniform(-1.1, 1.1), rnd.uniform(.25, .9), rnd.uniform(0, 6), rnd.uniform(.5, 1.1)))
    bg = tagged = C.lunch()
    bg.scale = (.62,) * 3

    def anim(t, lt, u):
        C.knock(c, t, [])
        up = ease(seg(lt, .1, .6))
        b.location = (-.20 + .06 * math.sin(t * 3), -.45, .02 + .34 * up + .05 * math.sin(t * 5))
        b.rotation_euler = (0, .22 * math.sin(t * 3.2) * up, .1)
        C.act(t, T.amp(t, "B"), look=(.2 * math.sin(t * 4), .5), wide=.8, brow=.6, yaw=.25 * math.sin(t * 2.5), arms=(1.55 + .5 * math.sin(t * 11), 1.55 - .5 * math.sin(t * 11)), blink=lt - 1.1)
        z.location.z = .10 * up + .02 * math.sin(t * 4)
        hands(z, HANG, ((.52, -.10, 1.38 + .08 * math.sin(t * 8), -.1, .1), (-.52, -.10, 1.38 - .08 * math.sin(t * 8), -.1, .1)), up)
        K.face(z, brows=.9, lids=.5, jaw=.45, yaw=-.30, pitch=-.06, blink=lt - .7)
        for o, x, y, p, v in F:
            o.location = (x + .1 * math.sin(t + p), y, .35 + up * (.5 + .9 * v * lt * .55) + .1 * math.sin(t * 2 + p))
            o.rotation_euler = (t * v * 2 + p, t * v * 1.5, p)
        bg.location, bg.rotation_euler = (-.86 + .06 * math.sin(t * 2), -.10, 1.0 + .40 * lt), (.3 * math.sin(t * 2), .4 * math.sin(t * 1.6), t)
        cam((lerp(-.65, .60, ease(u)), lerp(-1.88, -1.86, u), lerp(.75, 1.35, u)), (.08, -.3, lerp(1.25, 1.45, u)), 23, roll=lerp(-.22, .16, u))
        return {"depth": int(10500 - 900 * lt)}
    return anim


def s_race(S, T):
    """Up through every world of the film: the ghost fish, the living lights, the whale, the blue."""
    fog = K.Fog(9, 46, (.01, .03, .1), .6)
    sub = K.submarine()
    sub.scale = (.62,) * 3
    K.head_beams(sub, 700, .35, 7)
    H = 62.
    sn = [Q3.snailfish("sn%d" % i) for i in range(2)]
    for i, q in enumerate(sn):
        r = q[0] if isinstance(q, tuple) else (q["root"] if isinstance(q, dict) else q)
        sn[i] = (q, r)
    cj = [Q.comb_jelly("rc%d" % i, .9, ((.35, .75, 1), (1, .5, .8), (.5, 1, .8))[i]) for i in range(3)]
    js = [(C.jelly("rj%d" % i, A.COLS[i % 5], (.9, .7, .8, .6)[i], i + 5), Vector(((-2.6, 2.7, -2.0, 3.2)[i], (1.6, 2.6, 3.4, .8)[i], 17 + 5.5 * i)), i * 1.7) for i in range(4)]
    wh = sea.whale()
    wf = sea.bendable(wh)
    wh["root"].scale = (.55,) * 3
    fm = K.pbr("fsh", (.80, .88, .92), .2, .6)
    rnd = random.Random(3)
    fish = [(K.prim("uv_sphere", "fs", fm, None, scale=(.05, .22, .09), segments=16, ring_count=10), rnd.uniform(0, 6.28), rnd.uniform(2.6, 4.8), 47 + rnd.uniform(0, 9), rnd.uniform(1.2, 1.8)) for _ in range(90)]
    air = K.pbr("bub", (.8, .97, 1), .02, coat=1., alpha=.35, emit=(.7, 1, 1), es=.4)
    bs = [(K.prim("uv_sphere", "bb", air, None, scale=(q, q, q), segments=14, ring_count=8), rnd.uniform(-1.2, 1.2), rnd.uniform(-1, 1), rnd.uniform(0, 9)) for q in [rnd.uniform(.02, .08) for _ in range(70)]]
    top = K.prim("cylinder", "sun", K.beam_mat("sn", (.8, 1, 1), 1.4, 1.6), None, loc=(0, 2, H + 16), radius=9, depth=.1, vertices=96)
    key = K.light("AREA", (0, 0, 0), 300, (1, .95, .88), 2)
    rim = K.light("AREA", (0, 0, 0), 420, (.3, .6, 1), 2.4)
    cols = [(.004, .010, .04), (.010, .018, .12), (.03, .02, .20), (.01, .10, .42), (.02, .34, .70), (.08, .62, .85)]
    try:
        cr = [Q.cuke_move and None]
    except Exception:
        cr = []

    def anim(t, lt, u):
        e = u ** 1.35
        z = lerp(0, H, e)
        q = min(4.999, e * 5)
        i = int(q)
        col = [lerp(a, b, q - i) for a, b in zip(cols[i], cols[i + 1])]
        K.world(col, 1)
        fog.col(col)
        sub.location = (.25 * math.sin(t * 2), 0, z)
        sub.rotation_euler = (-.16, .10 * math.sin(t * 2.6), .7 + 1.1 * u)
        for k, (q_, r) in enumerate(sn):
            r.location = ((-1.9, 2.1)[k], (1.2, .6)[k], 5 + 3.4 * k)
            r.rotation_euler = (0, .1 * math.sin(t * 2), (.4, 2.6)[k])
        for (r, cells), k in zip(cj, range(3)):
            Q.rainbow(cells, t * 1.6 + k)
            r.location = ((2.4, -2.7, 1.8)[k], (1.4, 2.0, 3.0)[k], 13.5 + 4.2 * k)
            r.rotation_euler = (.3, .3 * math.sin(t + k), t + k)
        for j, p, ph in js:
            C.pulse(j, t * 1.6, ph)
            j[0].location = p
        wh["root"].location = (-5.2 + 1.1 * lt, 7.5, 41)
        wh["root"].rotation_euler = (-.5, 0, 1.2)
        sea.swim_whale(wf, t * 2.4, .6)
        for o, a, r, h, v in fish:
            a_ = a + t * v
            o.location = (r * math.cos(a_), r * math.sin(a_) + .5, h)
            o.rotation_euler = (0, 0, a_ + PI)
        for o, x, y, h in bs:
            o.location = (x + .2 * math.sin(t * 5 + h), y, z - 1.0 - (h + 8 * lt) % 9)
        key.location, rim.location = (-3, -4, z + 4), (3.4, 3, z + 2)
        for L, p in ((key, sub.location), (rim, sub.location)):
            L.rotation_euler = (Vector(p) - L.location).to_track_quat("-Z", "Y").to_euler()
        a = lerp(-.8, .7, ease(u))
        cam((7.4 * math.sin(a), -7.4 * math.cos(a), z + lerp(1.6, -3.2, ease(u))), (.1, .4, z + lerp(.6, 1.1, u)), 24, roll=.14 * math.sin(lt * 1.4) + .012 * math.sin(t * 37))
        return {"depth": int(max(0, lerp(9000, 60, u ** .9)) // 10 * 10)}
    return anim


def ocean(size=260, n=260, amp=.5, z=0.):
    m = K.pbr("oc", (.0, .20, .36), .10, coat=.8, bump=.5, bscale=1.2)
    W = K.terrain("oc", m, (size, size), n, lambda x, y: amp * K.fbm(x * .11, y * .16, 2., 5))
    W.location = (0, 0, z)
    return W


def sky(sun=(.62, 0, .5), e=5.5):
    K.world((.05, .30, .95), 1.0)
    K.Fog(150, 900, (.03, .27, .95), .15)
    K.light("SUN", (0, 0, 10), e, (1, .86, .64), .02, None).rotation_euler = sun
    cl = K.pbr("cl", (1, 1, 1), 1., emit=(1, .97, .94), es=.55)
    rnd = random.Random(5)
    for i in range(9):
        x, y = -110 + 27 * i + rnd.uniform(-8, 8), rnd.uniform(110, 140)
        h = rnd.uniform(16, 38)
        for j in range(7):
            K.prim("uv_sphere", "cl", cl, None, loc=(x + rnd.uniform(-10, 10), y, h + rnd.uniform(-2, 2)), scale=(rnd.uniform(5, 9), 5, rnd.uniform(2, 4)), segments=24, ring_count=14)


def s_burst(S, T):
    """Out of the water like a whale, into the first daylight for eleven kilometres."""
    sky((.95, .25, -.6), 5.5)
    W = ocean(140, 340, .28)
    base = [v.co.z for v in W.data.vertices]
    near = [v for v in W.data.vertices if v.co.x ** 2 + v.co.y ** 2 < 200]
    sub = K.submarine()
    wm = K.pbr("wtr", (.75, .93, 1), .03, coat=1., alpha=.55, emit=(.7, .9, 1), es=.15)
    fo = K.pbr("foam", (1, 1, 1), .8, emit=(1, 1, 1), es=.12)
    rnd = random.Random(7)
    D = [(K.prim("uv_sphere", "dr", wm if i % 3 else fo, None, scale=(q, q, q * 1.35), segments=14, ring_count=10), rnd.uniform(0, 2 * PI), rnd.uniform(1.0, 5.2), rnd.uniform(4.5, 11.5), rnd.uniform(0, .16)) for i, q in enumerate([rnd.uniform(.03, .13) for _ in range(300)])]
    h = .16

    def anim(t, lt, u):
        q = max(0, lt - h)
        z = lerp(-3.6, .2, min(1, lt / h)) if lt < h else .2 + 7.6 * q - 7.2 * q * q
        sub.location = (0, 0, z)
        sub.rotation_euler = (-.55 + .75 * q, .12, .75 + .3 * q)
        for v in near:
            r = math.hypot(v.co.x, v.co.y)
            v.co.z = base[v.index] + 1.0 * math.exp(-1.1 * q) * math.sin(r * 2.0 - q * 9) * math.exp(-.45 * abs(r - 1.2 - q * 5)) * (q > 0)
        W.data.update()
        for o, a, vr, vz, d in D:
            g = q - d
            o.hide_render = g <= 0
            g = max(0, g)
            r = 1.0 + vr * g
            o.location = (r * math.cos(a), r * math.sin(a), vz * g - 7.5 * g * g)
        cam((lerp(-5.2, -4.0, u), lerp(-7.8, -8.6, u), lerp(.75, 1.15, u)), (0, 0, lerp(.9, 2.0, ease(u))), 24, roll=lerp(-.12, .05, u))
        return {"depth": 0}
    return anim


def top_of_sub():
    """The submarine floats, hatch open; Ziad and Burghi look out."""
    sub = K.submarine()
    sub.scale = (1.7,) * 3
    for o in bpy.data.objects:
        if o.name.startswith("hatch"):
            o.location, o.rotation_euler = (0, .52, 1.72), (1.35, 0, 0)
        if o.name.startswith("rail"):
            o.hide_render = True
    return sub


def s_sun(S, T):
    """Look, Burghi: this is the sun."""
    sky((1.05, .0, .75), 5.0)
    W = ocean(260, 260, .5, -.95)
    sub = top_of_sub()
    z = C.ziad((.24, .30, 1.10), -.15)
    b = C.robot()
    b.location, b.scale, b.rotation_euler = (-.55, .05, 1.72), (.72,) * 3, (0, 0, -.1)
    for r, e in ((2.6, 2.2), (4.2, .45), (7., .20), (11, .10)):
        o = K.prim("uv_sphere", "sn", K.beam_mat("sn%d" % int(r * 10), (1, .86, .52), e, .9 if r > 3 else .05), None, loc=(26, 95, 17), scale=(r * 1.5,) * 3, segments=64, ring_count=32)
        for a in ("visible_shadow", "visible_diffuse", "visible_glossy"):
            setattr(o, a, False)
    K.light("AREA", (-3.4, -4.4, 4.4), 260, (.75, .88, 1), 2, (0, 0, 2.5))
    k0 = T.w(3, 3) - T.w(3) + .1

    def anim(t, lt, u):
        rk = .05 * math.sin(t * 1.5)
        for o in (sub, z, b):
            o.rotation_euler.y = rk
        W.location.z = -.95 + .06 * math.sin(t * 1.2)
        k = ease(seg(lt, k0 - .2, k0 + .15))
        hands(z, HANG, ((.40, -.18, 1.74, -1.1, .2), (-.40, -.18, 1.74, -1.1, .2)), k)
        K.face(z, brows=.8, lids=lerp(.4, -.35, k), jaw=T.amp(t, "Z"), yaw=lerp(-.4, .35, k), pitch=-.12, blink=lt - .7)
        C.act(t, 0, look=(.7, .7), wide=.9, brow=.4, yaw=.35, nod=-.12, arms=(.6, 1.6), blink=lt - 1.3)
        a = lerp(-.55, .35, ease(u))
        cam((3.1 * math.sin(a), .1 - 3.1 * math.cos(a), lerp(2.75, 3.05, u)), (-.10, .2, 2.72), 27, roll=.04 * math.sin(lt * 1.3))
        return {"depth": 0}
    return anim


def s_you(S, T):
    """Burghi climbs right up to our nose and asks."""
    sky((.95, .0, -.55), 5.0)
    W = ocean(260, 260, .5, -.95)
    sub = top_of_sub()
    b = C.robot()
    b.location, b.scale = (.0, -.55, 1.62), (.85,) * 3
    z = C.ziad((.62, .55, 1.10), -.35)
    K.light("AREA", (-2.4, -4.2, 3.4), 130, (1, .92, .80), 1.4, (0, -.4, 2.5))
    k0, d0 = T.w(4, 4) - T.w(4) + .5, T.w(4, 7) - T.w(4) + .5

    def anim(t, lt, u):
        rk = .05 * math.sin(t * 1.5)
        sub.rotation_euler.y = rk
        W.location.z = -.95 + .06 * math.sin(t * 1.2)
        k = ease(seg(lt, k0 - .3, k0 + .1))
        d = ease(seg(lt, d0 - .1, d0 + .15))
        b.location = (0, lerp(-.35, -.95, ease(seg(lt, .1, 1.0))), 1.62)
        b.rotation_euler = (.10 * k, rk, 0)
        C.act(t, T.amp(t, "B"), look=(0, .05), wide=.15 + .3 * d, brow=lerp(.1, -.4, k), yaw=.10 * math.sin(t * 1.4), tilt=lerp(-.08, .18, k), nod=.05, arms=(.5, lerp(.6, 2.3, ease(seg(lt, .5, .8)) * (1 - k)) + 1.4 * d), blink=lt - 1.9)
        hands(z, HANG, ((.34, -.24, 1.12, -.2, .9), HANG[1]), ease(seg(lt, 1.5, 1.9)))
        K.face(z, brows=.5, lids=.1, yaw=-.35, pitch=.06, blink=lt - 2.6)
        cam((lerp(-.85, .22, ease(u)), lerp(-3.7, -2.95, ease(u)), lerp(2.75, 2.62, u)), (.03, -.6, lerp(2.62, 2.66, u)), 28, roll=lerp(.08, -.03, u))
        return {"depth": 0}
    return anim


def s_board(S, T):
    """The wall of open cases. Red thread runs from picture to picture, and Ziad follows it with his torch."""
    K.world((.05, .035, .03), 1)
    ck = K.pbr("ck", (.52, .30, .13), .95, bump=.5, bscale=30, col2=(.42, .22, .09), cscale=9)
    wd = K.pbr("bw", (.22, .08, .03), .4, coat=.4)
    K.prim("cube", "ck", ck, None, loc=(0, .12, 0), scale=(6.4, .06, 2.6), size=2)
    for zz in (-2.6, 2.6):
        K.prim("cube", "bw", wd, None, loc=(0, .05, zz), scale=(6.5, .12, .10), bevel=.03, size=2)
    red, pin = K.pbr("thr", (.85, .02, .02), .7), K.pbr("pin", (.95, .10, .05), .15, coat=1.)
    dk, wh = (.05, .07, .12), (.95, .92, .84)
    J = []

    def card(x, z, rot, bg, draw):
        E = K.empty("cd", (x, 0, z))
        E.rotation_euler = (0, rot, 0)
        Pp.sheet("wh", Pp.rrect(0, 0, .80, .95, .03), wh, -.02, E)
        Pp.sheet("bg", Pp.rrect(0, .10, .70, .72, .02), bg, -.05, E)
        draw(E)
        K.prim("uv_sphere", "pn", pin, E, loc=(0, -.13, .84), scale=(.055,) * 3, segments=24, ring_count=16)
        J.append(Vector((x + .84 * math.sin(rot), -.15, z + .84 * math.cos(rot))))
        return E

    def volcano(E):
        Pp.sheet("a", [(-.62, -.5), (-.16, .22), (.16, .22), (.62, -.5)], (.20, .10, .12), -.09, E)
        Pp.sheet("b", [(-.16, .22), (-.10, .0), (-.03, .12), (.04, -.12), (.10, .10), (.16, .22)], (1, .35, .03), -.12, E)
        for i, (x, z_, r) in enumerate(((-.02, .42, .17), (.16, .55, .15), (-.18, .58, .14))):
            Pp.sheet("c", Pp.ell(x, z_, r, r * .8), (.75, .70, .72), -.10 - .03 * i, E)

    def dino(E):
        Pp.sheet("a", [(-.60, -.28), (-.30, -.08), (-.12, .06), (.08, .10), (.22, .28), (.24, .52), (.36, .62), (.56, .56), (.58, .46), (.40, .44), (.38, .26), (.30, .02), (.24, -.14), (.24, -.45), (.14, -.45), (.12, -.20), (-.06, -.20), (-.08, -.45), (-.18, -.45), (-.20, -.16), (-.40, -.20)], (.10, .42, .18), -.09, E)
        Pp.sheet("e", Pp.ell(.42, .55, .025, .025), dk, -.13, E)

    def planet(E):
        Pp.sheet("r", Pp.ell(0, .12, .62, .15), (.95, .78, .40), -.07, E)
        Pp.sheet("p", Pp.ell(0, .12, .36, .36), (.90, .48, .16), -.10, E)
        Pp.sheet("q", [(math.cos(a) * .62, .12 + math.sin(a) * .15) for a in [PI + PI * i / 24 for i in range(25)]] + [(math.cos(a) * .50, .12 + math.sin(a) * .10) for a in [2 * PI - PI * i / 24 for i in range(25)]], (.95, .78, .40), -.13, E)

    def storm(E):
        for i, (x, z_, r) in enumerate(((-.25, .35, .22), (.02, .45, .26), (.28, .34, .21))):
            Pp.sheet("c", Pp.ell(x, z_, r, r * .75), (.58, .64, .78), -.09 - .03 * i, E)
        Pp.sheet("b", [(.08, .28), (-.16, -.10), (.0, -.08), (-.12, -.46), (.24, .02), (.06, .02), (.20, .28)], (1, .82, .08), -.19, E)

    card(-3.9, .55, .08, (.30, .62, .85), volcano)
    card(-1.95, -.65, -.10, (.95, .80, .50), dino)
    card(-.1, .75, .06, (.06, .07, .22), planet)
    card(1.75, -.55, -.07, (.20, .24, .40), storm)
    # the last one hangs under a black cloth
    X = K.empty("x", (3.9, 0, .35))
    X.rotation_euler = (0, .05, 0)
    Pp.sheet("wh", Pp.rrect(0, 0, 1.0, 1.2, .03), wh, -.02, X)
    cl = K.pbr("clo", (.05, .06, .10), .9, sss=.0, bump=.2, bscale=20)
    n = 40
    cv = K.mesh("clo", [(-1.08 + 2.16 * i / n, 0, 1.28 - 2.62 * j / n) for j in range(n + 1) for i in range(n + 1)], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], cl, X)
    qm = Pp.sheet("q1", [(-x, z) for x, z in [(.0 + r * math.cos(a), .18 + r * math.sin(a)) for r, a in [(.40, PI * .95 - PI * 1.35 * i / 26) for i in range(27)]] + [(.10, -.12), (.10, -.32), (-.10, -.32), (-.10, -.05)] + [(.0 + r * math.cos(a), .18 + r * math.sin(a)) for r, a in [(.20, -PI * .32 + PI * 1.27 * i / 26) for i in range(27)]]], (1, .80, .08), -.36, X)   # the Arabic question mark
    qd = Pp.sheet("q2", Pp.ell(0, -.58, .13, .13), (1, .80, .08), -.36, X)
    J.append(Vector((3.9, -.34, 1.45)))
    K.prim("uv_sphere", "pn", pin, None, loc=(3.92, -.33, 1.50), scale=(.06,) * 3, segments=24, ring_count=16)
    for a, b in zip(J, J[1:]):
        mid = (a + b) / 2 + Vector((0, -.05, -.16))
        K.tube("thr", [tuple(a), tuple(mid), tuple(b)], .013, red)
    sp = K.light("SPOT", (0, -5.5, .3), 560, (1, .90, .70), .10, (0, 0, 0), None, 32, .5)
    K.light("AREA", (-5, -5, 5), 90, (.4, .55, 1), 3, (0, 0, 0))
    K.light("AREA", (5, -4, 3), 60, (1, .6, .35), 2, (2, 0, 0))

    def anim(t, lt, u):
        for v in cv.data.vertices:
            x, z_ = v.co.x, v.co.z
            h = (1.28 - z_) / 2.62
            v.co.y = -.22 - .05 * math.sin(x * 9 + t * 1.6) * h - .05 * math.sin(x * 4 - t * 2.1 + h * 3) * h
        cv.data.update()
        e = ease(u)
        x = lerp(-3.7, 3.85, e ** 1.1)
        sp.location = (x - .5, -5.5, .8)
        tgt = Vector((x + .08 * math.sin(t * 3), 0, .2 + .5 * math.sin(e * 9) * (1 - e)))
        sp.rotation_euler = (tgt - sp.location).to_track_quat("-Z", "Y").to_euler()
        cam((x - lerp(1.6, .5, e), lerp(-4.0, -3.9, u), .1 + .25 * math.sin(e * 5)), (x + lerp(.6, .0, e), 0, lerp(.1, .28, e)), 30, roll=lerp(-.07, .03, u))
        return {}
    return anim


def s_peek(S, T):
    """What is it? Burghi lifts one corner of the cloth."""
    K.world((.05, .035, .03), 1)
    ck = K.pbr("ck", (.52, .30, .13), .95, bump=.5, bscale=30, col2=(.42, .22, .09), cscale=9)
    K.prim("cube", "ck", ck, None, loc=(0, .9, 1.4), scale=(5, .06, 3), size=2)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-.62, -.10, 0), (0, 0, .35), (1.,) * 3
    cl = K.pbr("clo", (.05, .06, .10), .9, bump=.2, bscale=20)
    n = 40
    cv = K.mesh("clo", [(-.15 + 1.9 * i / n, .45, 2.4 - 2.0 * j / n) for j in range(n + 1) for i in range(n + 1)], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(n) for i in range(n)], cl)
    rest = [v.co.copy() for v in cv.data.vertices]
    gl = K.light("AREA", (.75, .62, 1.0), 0, (1, .42, .08), .8, (-.6, -.6, 1.2))
    fr = K.prim("cube", "hot", K.pbr("hot", (1, .3, .02), .5, emit=(1, .32, .03), es=2.5), None, loc=(.8, .80, 1.4), scale=(.85, .02, .9), size=2)
    K.light("AREA", (-2.4, -3, 2.8), 80, (.9, .93, 1), 1.2, (-.5, 0, 1.2))
    K.light("AREA", (2.2, -2.4, 2.2), 26, (1, .75, .5), 1, (0, 0, 1.2))

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .8))
        gl.data.energy = 70 * k * (1 + .2 * math.sin(t * 13))
        for v, r in zip(cv.data.vertices, rest):
            i, j = (r.x + .15) / 1.9, (2.4 - r.z) / 2.0
            q = max(0, j - i * .9 - .1) * k
            v.co = r + Vector((.35 * q + .012 * math.sin(r.x * 14 + t * 2) * j, -.75 * q + .04 * math.sin(r.x * 12 + t) * j, .95 * q))
        cv.data.update()
        C.act(t, T.amp(t, "B"), look=(.95, .0), wide=.5 + .3 * k, brow=-.3, yaw=.42, tilt=.12 * k, arms=(.3, lerp(.6, 2.1, k)), blink=lt - 1.0)
        cam((lerp(-1.6, -.4, ease(u)), lerp(-2.8, -2.3, u), lerp(1.1, 1.3, u)), (lerp(-.35, -.12, u), 0, 1.22), 29, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_lead(S, T):
    """A place where the water itself is hot enough to melt lead: black smoke, orange light, and a lead soldier."""
    K.world((.10, .035, .03), 1)
    K.Fog(6, 26, (.30, .10, .035), .8)
    rock = K.pbr("vr", (.07, .055, .06), .85, bump=.9, bscale=5, col2=(.20, .10, .05), cscale=2)
    K.terrain("gd", rock, (30, 30), 240, lambda x, y: .35 * K.ridge(x * .5, y * .5, 3.) - .35 + .10 * K.fbm(x * 2, y * 2, 3.))
    hot = K.pbr("vh", (1, .25, .02), .5, emit=(1, .24, .02), es=5)
    CH = [(-1.9, 1.8, 2.6, .42), (.0, 2.6, 3.4, .50), (1.9, 1.5, 2.1, .38), (3.3, 3.6, 3.0, .5), (-3.6, 3.9, 3.3, .5)]
    for i, (x, y, h, r) in enumerate(CH):
        n, m = 48, 40
        v = []
        for j in range(m + 1):
            q = j / m
            for k in range(n):
                a = 2 * PI * k / n
                rr = r * (1.7 - 1.0 * q ** .6) * (1 + .25 * noise.noise(Vector((math.cos(a) * 1.6, math.sin(a) * 1.6, q * h * 1.7 + i * 9))) + .10 * noise.noise(Vector((math.cos(a) * 5, math.sin(a) * 5, q * h * 5 + i))))
                v.append((x + rr * math.cos(a) + .15 * math.sin(q * 3 + i), y + rr * math.sin(a), h * q - .2))
        K.mesh("ch", v, [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(m) for k in range(n)], rock)
        K.prim("cylinder", "vh", hot, None, loc=(x + .15 * math.sin(3 + i), y, h - .26), radius=r * .60, depth=.05, vertices=40)
        K.light("POINT", (x + .15 * math.sin(3 + i), y - .1, h + .25), 95, (1, .35, .08), .2)
    P = [Z4.puffs(34, 20 + i, (.035, .030, .035)) for i in range(5)]
    for m in bpy.data.materials:                              # smoke: much thicker than mud
        if m.name.startswith("puff2") and m.use_nodes:
            for nd in m.node_tree.nodes:
                if nd.type == "MATH" and nd.operation == "MULTIPLY":
                    nd.inputs[1].default_value = .85
    # the lead soldier
    ld = K.pbr("ld", (.42, .45, .52), .22, 1., bump=.05, bscale=8)
    E = K.empty("sol", (-.10, -.55, .16))
    E.scale = (1.0,) * 3
    PR = []
    for kind, loc, sc in (("cylinder", (0, 0, .04), (.30, .22, .04)), ("cylinder", (-.07, 0, .28), (.055, .055, .22)), ("cylinder", (.07, 0, .28), (.055, .055, .22)), ("uv_sphere", (0, 0, .62), (.15, .11, .22)), ("uv_sphere", (0, 0, .93), (.095, .095, .105)),
                          ("cylinder", (0, 0, 1.08), (.085, .085, .10)), ("cylinder", (-.19, -.02, .62), (.035, .035, .17)), ("cylinder", (.19, -.02, .62), (.035, .035, .17)), ("cylinder", (.23, -.06, .85), (.018, .018, .48))):
        o = K.prim(kind, "so", ld, E, loc=loc, **(dict(radius=1, depth=2, vertices=40) if kind == "cylinder" else dict(segments=40, ring_count=24)))
        o.scale = sc
        PR.append((o, Vector(loc), Vector(sc)))
    pud = K.prim("uv_sphere", "pu", ld, E, loc=(0, 0, .0), scale=(.01, .01, .01), segments=64, ring_count=24)
    K.light("AREA", (-2.8, -4.2, 2.6), 170, (.55, .72, 1), 1.4, (0, -.4, .7))
    K.light("AREA", (2.2, -.2, 1.6), 90, (1, .45, .15), .8, (0, -.5, .6))
    st = specks(120, ((-5, 5), (-3, 6), (0, 5)), 111, ((1, .55, .2),), (.004, .012), 2.4)
    m0 = T.w(7, 3) - T.w(7) + .35

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = (p.x + .1 * math.sin(t * v + ph), p.y, (p.z + 1.1 * lt) % 5)
        for (x, y, h, r), pf in zip(CH, P):
            for k, q in enumerate(pf):
                g = (t * .55 + k / len(pf)) % 1
                a = k * 2.4 + t * .8
                q[0].location = (x + .15 * math.sin(h) + (.10 + 1.0 * g) * .45 * math.cos(a), y + (.10 + g) * .45 * math.sin(a), h - .1 + 4.6 * g)
                s = r * (.55 + 2.4 * g)
                q[0].scale = (s, s, s)
        m = ease(seg(lt, m0, m0 + 1.25))
        for o, l, sc in PR:
            f = max(.02, 1 - m * (1.02 - .10 * (1 - l.z)))
            o.location = (l.x * (1 + .5 * m) + .05 * m * math.sin(l.z * 7 + t * 3), l.y, max(.02, l.z * f ** 1.2))
            o.scale = (sc.x * (1 + .8 * m), sc.y * (1 + .8 * m), sc.z * max(.06, f))
            o.rotation_euler = (.0, .35 * m * math.sin(l.z * 5), 0)
        pud.scale = (.05 + .62 * m, .04 + .46 * m, .012 + .05 * m)
        cam((lerp(1.5, -.7, ease(u)), lerp(-3.5, -2.9, u), lerp(.55, .95, u)), (lerp(.2, -.06, u), 0, lerp(1.10, .80, ease(u))), 26, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_alone(S, T):
    """You go alone, says Burghi, and he leaves the picture backwards, without a sound."""
    c = C.cabin()
    z, b = pair(c, .30, -.30, zy=-.05, by=-.50)
    K.world((.10, .35, .8), 1)
    K.light("AREA", (.2, -2.0, 1.9), 34, (1, .90, .72), .9, (0, -.4, 1.3))
    g0 = T.w(8, 2) - T.w(8) + .4

    def anim(t, lt, u):
        C.knock(c, t, [])
        k = ease(seg(lt, .3, .5))
        g = seg(lt, g0, T.k[0][0] - .3 - (T.w(8) - .4))
        b.location = (-.30 - 1.25 * g ** 1.3, -.50 + .35 * g, .02)
        C.act(t, T.amp(t, "B"), look=(.6 * (1 - k) + .2, .0), wide=0, brow=-.5, yaw=lerp(.6, .35, k), tilt=0, arms=(.2, lerp(.3, 1.5, ease(seg(lt, g0, g0 + .2)))), blink=lt - .9)
        hands(z, HANG, ((.30, -.30, 1.14, -.2, .9), (-.30, -.30, 1.14, -.2, .9)), ease(seg(lt, g0 + .5, g0 + .9)))
        K.face(z, brows=.5, lids=.1, yaw=lerp(-.35, -.75, g), pitch=.05, blink=lt - 1.4)
        cam((lerp(.45, .05, ease(u)), lerp(-2.15, -1.95, u), 1.30), (lerp(.0, .05, u), -.2, 1.28), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_quiet(S, T):
    """Three knocks, in daylight, on the surface. The camera is behind them; the door is in front."""
    c = C.cabin()
    dark(c, 30)
    K.world((.15, .45, .9), 1)
    z, b = pair(c, .46, -.48, zy=-.55, by=-.65)
    z.rotation_euler, b.rotation_euler = (0, 0, PI - .2), (0, 0, PI + .2)
    K.light("AREA", (0, -1.9, 1.7), 30, (.75, .90, 1), 1.0, (0, 1.2, 1.4))
    k0 = T.k[0][0]

    def anim(t, lt, u):
        C.knock(c, t, T.k[0])
        hit = ease(seg(t, k0, k0 + .1))
        c["key"].data.energy = lerp(40, 14, hit)
        c["alarm"].data.energy = 30 * hit * (.6 + .4 * math.sin(t * 9))
        hands(z, HANG, ((.34, -.12, 1.20, .2, .2), (-.34, -.12, 1.20, .2, .2)), hit)
        K.face(z, brows=1, lids=.5, yaw=0, pitch=0)
        C.act(t, 0, look=(0, .1), wide=1, brow=-1, yaw=.0, shake=.9 * hit, arms=(.5 + .8 * hit, .5 + .8 * hit))
        cam((lerp(.35, -.10, ease(u)), lerp(-2.05, -1.55, u), lerp(1.75, 1.55, u)), (0, 1.6, lerp(1.35, 1.45, u)), 27, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_bagin(S, T):
    """Burghi holds up the bag. It is here. With him."""
    c = C.cabin()
    dark(c, 34)
    K.world((.10, .30, .7), 1)
    z, b = pair(c, .62, -.06, zy=.15, by=-.60)
    R = C.lunch()
    R.scale = (.66,) * 3
    tag(R, (0, -.215, -.02), .13)
    K.light("AREA", (-.9, -2.0, 1.9), 22, (1, .9, .75), .7, (0, -.5, 1.2))
    K.light("AREA", (1.4, -.6, .7), 14, (1, .25, .12), .6, (0, -.5, 1.2))
    k0 = T.w(9, 1) - T.w(9) + .15

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 26
        k = ease(seg(lt, k0 - .15, k0 + .2))
        C.act(t, T.amp(t, "B"), look=(lerp(.7, -.2, k), lerp(.1, -.1, k)), wide=.7, brow=-1, yaw=lerp(.55, -.12, k), shake=.5, arms=(.3, lerp(.9, 2.9, k)), blink=lt - 1.0)
        p = grip(.12, 1)
        R.location = p + Vector((0, -.02, -.29))
        R.rotation_euler = (0, .16 * math.sin(t * 5), .1)
        hands(z, HANG, HANG)
        K.face(z, brows=.8, lids=.5, yaw=-.45, pitch=.05, blink=lt - .6)
        cam((lerp(.50, .10, ease(u)), lerp(-1.90, -1.90, u), lerp(1.15, 1.28, u)), (.12, -.5, lerp(1.05, 1.02, u)), 24, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_whose(S, T):
    """So who..."""
    c = C.cabin()
    dark(c, 16)
    K.world((.10, .30, .7), 1)
    z, b = pair(c, .33, -.33, zy=-.42, by=-.62)
    b.scale = (.95,) * 3
    K.light("AREA", (.1, -1.9, .9), 15, (1, .25, .10), .6, (0, -.5, 1.4))
    K.light("AREA", (.0, -1.8, 2.2), 12, (.7, .88, 1), .7, (0, -.5, 1.4))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 14
        q = ease(seg(lt, .35, .9))
        C.act(t, T.amp(t, "B"), look=(lerp(.0, .7, q), .1), wide=1, brow=-1, yaw=lerp(.0, .35, q), shake=.6, arms=(.7, .7), blink=9)
        hands(z, HANG, HANG)
        K.face(z, brows=1, lids=.8, yaw=lerp(.0, -.35, q), pitch=.0, blink=9)
        cam((lerp(.10, -.02, u), lerp(-1.85, -1.38, ease(u)), 1.40), (0, -.4, 1.42), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_last(S, T):
    """The wheel of the door starts to turn. By itself. Black."""
    c = C.cabin()
    c["alarm"].data.energy = 30
    wheel = [o for o in bpy.data.objects if o.name.startswith(("wheel", "wh", "door_w"))]
    k2 = T.k[1][-1] - T.k[1][0] + .22

    def anim(t, lt, u):
        C.knock(c, t, T.k[1])
        c["alarm"].data.energy = 14 + 12 * math.sin(t * 5)
        cam((lerp(-.65, -.1, u), lerp(.25, .85, ease(u)), 1.35), (.0, 2.1, 1.47), 31, roll=lerp(.12, -.03, u))
        return {"fade": ease(seg(lt, k2 + .16, k2 + .22))}
    return anim


TITLE = None
SOURCES = [(1, 1, "IEEE Spectrum"), (7, 7, "NOAA Ocean Exploration")]


# ---------- sound ----------
def music_moves(T):
    return [("lift", T.w(1, 2), T.w(3) - .2), ("lift", T.w(3), T.we(3) + .8), ("cut", T.w(4, 7), T.we(4) + .3), ("lift", T.w(7), T.we(7) + .2), ("cut", T.w(8, 2), T.dur)]


def sfx(T):
    out = [("boing", T.w(0, 2) + .1, -6), ("clang", T.w(1, 1) + .3, -4), ("thud", T.w(1, 2) + .8, 4), ("bubble", T.w(1, 2) + .4, 2), ("whoosh", T.we(2) + .2, 0), ("riser", T.we(2) + .4, -6), ("boom", T.w(3) - 1.0, 0), ("whoosh", T.w(3) - 1.0, 2),
           ("ding", T.w(4, 7), -10), ("whoosh", T.w(5), -10), ("rumble", T.w(7) - .2, 2), ("boom", T.w(7, 3), -4), ("boing", T.w(8, 2) + .2, -9), ("ding", T.w(9, 1), -10)]
    for g in T.k:
        for q in g:
            out += [("thud", q, 7), ("clang", q, -9)]
    return out
