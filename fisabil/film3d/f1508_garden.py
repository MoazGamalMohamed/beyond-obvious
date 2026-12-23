"""FILM 15, scene 8: the white garden.

Lines: (the door opens; light) 0 B oh my! this is a city of snow! | 1 Z this is not snow; this is a fungus, and this is their farm! | 2 B and is this their food? | 3 Z yes; they feed it leaf, and it feeds them | 4 Z do you see these little balls? | 5 B like grapes! | 6 Z this fungus makes them so that the ants eat them |
7 B may I taste just one? | 8 Z Burghi! do not touch anything! | (he slips; a long soft fall into the white; a puff) 9 B I have fallen into the lunch! | 10 Z but... your smell is now like their smell! | 11 B at last! I have become a real ant!
"""
import math
import random

try:
    import ants as A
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 6, "Smithsonian 2024")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_open)), dict(t0=w(0) - .3, f=live(s_snow)), dict(t0=w(1) - .3, f=live(s_farm)), dict(t0=w(2) - .3, f=live(s_food)), dict(t0=w(3) - .3, f=live(s_give)), dict(t0=w(4) - .3, f=live(s_balls)), dict(t0=w(5) - .3, f=live(s_grapes)),
            dict(t0=w(6) - .3, f=live(s_eat)), dict(t0=w(7) - .3, f=live(s_taste)), dict(t0=w(8) - .3, f=live(s_no)), dict(t0=T.we(8) + .1, f=live(s_fall)), dict(t0=w(9) - .3, f=live(s_lunch)), dict(t0=w(10) - .3, f=live(s_same)), dict(t0=w(11) - .3, f=live(s_ant))]


garden, bunch = A.garden, A.bunch


def s_open(S, T):
    """First only light. Then the glare goes down, and out of it step towers, bridges, domes: a white city under honey-coloured moons; we float in over the roofs."""
    fh, GD, tick = garden(seed=1)
    vl = K.prim("plane", "vei", K.pbr("vei", (1, .92, .70), 1., emit=(1, .88, .58), es=1.3, alpha=1.), None, loc=(0, 0, 0), rot=(PI / 2, 0, 0), scale=(8, 6, 1), size=1)
    vl.visible_shadow = False
    al = vl.active_material.node_tree.nodes["Principled BSDF"].inputs["Alpha"]
    a0 = A.Ant(.42)
    AN = [a0] + [A.clone(a0) for _ in range(7)]

    def anim(t, lt, u):
        tick(t)
        e = ease(u)
        c = Vector((lerp(-1.6, 1.3, e), lerp(-5.2, -2.6, e), lerp(3.3, 2.4, e)))
        g = Vector((lerp(-.6, .5, e), 4, lerp(1.2, 1.1, e)))
        al.default_value = 1 - ease(seg(u, .06, .55))
        d = (g - c).normalized()
        vl.location, vl.rotation_euler = c + d * .8, d.to_track_quat("Z", "Y").to_euler()
        vl.hide_render = u > .55
        for i, a in enumerate(AN):
            x, y, z, r = GD.P[i % 5]
            an = i * 1.9 + lt * .25 * (-1) ** i
            a.put(x + (r + .35) * math.cos(an), y + (r + .25) * math.sin(an), fh(x, y), an + PI / 2 * (-1) ** i)
            a.set(t + i * .2, .8, blink=(lt + i) % 2.3)
        cam(tuple(c), tuple(g), 25, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_snow(S, T):
    """Oh my! This is a city of snow! Tiny before the white towers, arms wide; he spins, flakes of dust dance round his spoons."""
    fh, GD, tick = garden(seed=2)
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        r = lerp(PI, .15, ease(seg(u, .12, .55)))
        bu(T, t, lt, b, -.2, -.4, r + .15 * math.sin(lt * 2), z=fh(-.2, -.4) + .02, look=(.4 * math.sin(lt * 2), .6), wide=1., brow=.6, nod=-.16, arms=(2.5 + .2 * math.sin(lt * 4), 2.5 - .2 * math.sin(lt * 4)), blink=lt - 1.9)
        A.jiggle(t, 1.2)
        cam((lerp(.9, -.9, ease(u)), lerp(-3.6, -4.6, u), lerp(.9, 1.7, u)), (0, 1.2, lerp(1.35, 1.45, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_farm(S, T):
    """This is not snow; this is a fungus, and this is their farm! Ziad between the heaps; everywhere farmers: one plucks, one waters with a drop, one presses a green ball into the white."""
    fh, GD, tick = garden(seed=3)
    z = A.ziad((-.55, -.2, fh(-.55, -.2)), .3)
    AN = [A.Ant(.62)]
    AN += [A.clone(AN[0]) for _ in range(4)]
    DG = [L.blob(None, (0, 0, 0), .15, R.mat("dgh", (.20, .42, .05), .6, coat=.35, bump=.6, bscale=14, col2=(.10, .30, .03), cscale=4, sss=.2), 5, .9, .08, 3) for _ in range(5)]
    SP = [(-1.55, .95, .9), (1.0, 1.55, 2.0), (2.2, .75, 1.0), (.1, 1.75, 1.6), (-3.6, 1.1, .8)]

    def anim(t, lt, u):
        tick(t)
        for i, (a, o) in enumerate(zip(AN, DG)):
            x, y, r = SP[i]
            a.put(x, y, fh(x, y), r)
            k = .5 + .5 * math.sin(lt * 2.4 + i * 1.7)
            a.set(t, 0, pitch=.25 * k - .15, jaw=.25 + .15 * math.sin(lt * 11 + i), blink=(lt + i * .6) % 2.4)
            bpy.context.view_layer.update()
            o.location = a.H.matrix_world @ Vector((.42, 0, -.03))
        zi(T, t, z, (.42, -.30, 1.30, -1.5, .2), (-.36, -.32, 1.12, -1.3, .3), ease(seg(u, .1, .3)), brows=.7, yaw=.25 * math.sin(lt * 1.1), blink=lt - 1.4)
        cam((lerp(-1.6, .4, ease(u)), lerp(-3.7, -3.2, u), lerp(1.2, 1.7, u)), (lerp(-.2, .3, u), 1, 1.25), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_food(S, T):
    """And is this their food? He bends down to a farmer and talks to her with big gestures: this? you? yum-yum? She shows her full cheeks."""
    fh, GD, tick = garden([(-2.3, 2.6, 0, 1.4), (1.9, 2.0, 0, 1.3), (.2, 5.2, 0, 1.9), (4.4, 4.6, 0, 1.6), (-4.8, 4.6, 0, 1.7)], seed=4)
    b = A.burghi()
    a = A.Ant(1.)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .1, .35))
        bu(T, t, lt, b, -.62, -.2, .75, z=fh(-.6, -.2) + .02, look=(.7, -.2), wide=.6, brow=.6, nod=.16 * k, arms=(1.3 + .5 * math.sin(lt * 6), 1.8 + .5 * math.sin(lt * 6 + 1)), blink=lt - 1.2)
        b.rotation_euler.x = .12 * k
        A.jiggle(t, .9)
        a.put(1.15, .15, fh(1.1, .1), PI + .4)
        a.set(t, 0, pitch=-.15 + .16 * math.sin(lt * 7) * seg(u, .5, .6), jaw=.15 + .12 * math.sin(lt * 14), wide=.4, brow=-.2, blink=lt - .9)
        cam((lerp(1.0, -.5, ease(u)), lerp(-3.0, -2.6, u), lerp(1.3, 1.2, u)), (.15, 0, 1.0), 29, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_give(S, T):
    """Yes; they feed it leaf, and it feeds them. A wheel in the air: green balls travel in from the left along an arc, touch the white tower and flare up; golden pearls leave on the right down into the open jaws of the ants."""
    fh, GD, tick = garden([(0, 1.6, 0, 1.45), (-4.2, 5.2, 0, 1.6), (4.2, 5.4, 0, 1.7), (0, 7.2, 0, 1.9)], seed=5, n=46, pearls=12)
    dg = R.mat("dgh", (.20, .42, .05), .6, coat=.35, bump=.6, bscale=14, col2=(.10, .30, .03), cscale=4, sss=.2)
    pm = bpy.data.materials["prl"]
    N = 7
    DG = [L.blob(None, (0, 0, 0), .15, dg, 5 + i, .9, .08, 3) for i in range(N)]
    PL = [K.prim("uv_sphere", "pr2", pm, None, radius=.10, segments=30, ring_count=20) for _ in range(N)]
    a, c = A.Ant(1.), A.Ant(1.)
    fl = K.light("POINT", (0, .1, 1.5), 0, (1, .84, .4), .3)
    fl.visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        a.put(-2.15, .1, fh(-2.1, .1), .25)
        c.put(2.15, .1, fh(2.1, .1), PI - .25)
        a.set(t, 0, pitch=-.25 + .12 * math.sin(lt * 5), jaw=.4 + .3 * math.sin(lt * 5), blink=lt - 1.1, wide=.2)
        c.set(t, 0, pitch=-.25 + .12 * math.sin(lt * 5 + 2), jaw=.5 + .3 * math.sin(lt * 5 + 2), blink=lt - 1.7, wide=.4)
        h = 0
        for i in range(N):
            f = (lt * .42 + i / N) % 1
            p, q = Vector((-1.62, -.02, .72)), Vector((-.45, .45, 1.35))
            DG[i].location = p.lerp(q, f) + Vector((0, -.25 * math.sin(PI * f), .75 * math.sin(PI * f)))
            DG[i].scale = (min(1, f * 6, (1 - f) * 9 + .02),) * 3
            DG[i].rotation_euler = (f * 5, 0, i)
            f = (lt * .42 + i / N + .5 / N) % 1
            p, q = Vector((.45, .40, 1.35)), Vector((1.62, -.02, .74))
            k = seg(u, .25, .35)
            PL[i].location = p.lerp(q, f) + Vector((0, -.25 * math.sin(PI * f), .75 * math.sin(PI * f)))
            PL[i].scale = (max(1e-3, k * min(1, f * 6, (1 - f) * 9 + .02)),) * 3
            h = max(h, math.exp(-60 * ((lt * .42 + i / N) % 1 - .0) ** 2))
        fl.data.energy = 26 * h
        cam((lerp(-1.4, 1.4, ease(u)), lerp(-4.4, -4.0, u), lerp(1.6, 1.8, u)), (0, .6, 1.05), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_balls(S, T):
    """Do you see these little balls? Between two white columns hang pearls like drops of light; in every one of them the lamps stand on their heads."""
    fh, GD, tick = garden([(-.9, 1.2, 0, 1.3), (1.3, 1.5, 0, 1.4), (.2, 4.2, 0, 1.8), (-4, 4, 0, 1.6), (4.4, 4.2, 0, 1.6)], seed=6, n=44, pearls=20)
    O = bunch((-.35, -.05, 1.12), 1.25, 1) + bunch((.52, .15, 1.38), 1.05, 2) + bunch((.25, -.15, .74), .9, 3)
    for x, y, z0, z1 in ((-.55, .35, .3, 1.12), (.70, .5, .4, 1.38), (.35, .3, .1, .74)):
        K.tube("stl", [(x, y, z0), (x + .1, y - .15, (z0 + z1) / 2), (x + .2 * (1 if x < 0 else -1), y - .35, z1)], .07, bpy.data.materials["fgs"], None, [1.8, 1.2, 1.3])
    a = A.Ant(.33, "minim")

    def anim(t, lt, u):
        tick(t)
        for o, p, f in O:
            o.location = p + Vector((.006 * math.sin(t * 2 + f), 0, .006 * math.cos(t * 1.7 + f)))
        a.put(-.35 + .02 * math.sin(lt), -.05, 1.12 + .22, -1.1 + .3 * math.sin(lt * 1.2))
        a.set(t, .3, pitch=.3, wide=.4, blink=lt - 1.3)
        cam((lerp(-.9, .75, ease(u)), lerp(-1.75, -1.55, u), lerp(1.0, 1.35, u)), (0, 0, lerp(1.05, 1.15, u)), 31, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_grapes(S, T):
    """Like grapes! He holds his face so near that a pearl reflects both his eyes; the pupils become two little bunches."""
    fh, GD, tick = garden([(-1.9, 2.0, 0, 1.4), (2.4, 2.6, 0, 1.5), (.2, 5.2, 0, 1.8), (4.6, 5, 0, 1.6), (-4.6, 4.6, 0, 1.6)], seed=7)
    b = A.burghi()
    O = bunch((.52, -.52, 1.24), 1.1, 1)
    K.tube("stl", [(1.3, .2, .0), (1.0, -.2, .9), (.62, -.50, 1.24)], .07, bpy.data.materials["fgs"], None, [2.2, 1.3, 1.3])

    def anim(t, lt, u):
        tick(t)
        for o, p, f in O:
            o.location = p + Vector((.006 * math.sin(t * 2 + f), 0, .006 * math.cos(t * 1.7 + f)))
        k = ease(seg(u, .05, .4))
        bu(T, t, lt, b, lerp(-.35, -.12, k), 0, .45 + .1 * k, z=fh(0, 0) + .02, look=(.55, -.1), wide=lerp(.4, 1., k), brow=.8, tilt=.10 * math.sin(lt * 3), nod=.05, arms=(1.5 + .3 * math.sin(lt * 9), 2.0), blink=lt - 1.1)
        A.jiggle(t, .8)
        cam((lerp(-.7, .5, ease(u)), lerp(-2.4, -2.1, u), lerp(1.4, 1.25, u)), (.16, -.1, 1.22), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_eat(S, T):
    """This fungus makes them so that the ants eat them. Tiny ants climb the bunch, pluck a pearl with both jaws, roll it down a slide of white threads, and below a whole nursery opens its mouths."""
    fh, GD, tick = garden([(-1.1, 1.3, 0, 1.5), (2.6, 3.4, 0, 1.6), (-4, 4.6, 0, 1.7), (.8, 6, 0, 1.9)], seed=8, n=44, pearls=22)
    f0 = bpy.data.materials["fgs"]
    SL = [Vector((-.7, .1, 1.62)), Vector((-.1, -.35, 1.22)), Vector((.6, -.35, .72)), Vector((1.2, -.3, .42)), Vector((1.55, -.3, .36))]

    def at(f):
        g = f * (len(SL) - 1)
        i = min(len(SL) - 2, int(g))
        return SL[i].lerp(SL[i + 1], g - i)
    for d in (-.10, .10):
        K.tube("sld", [tuple(p + Vector((0, d, -.09))) for p in SL], .035, f0)
    K.tube("sld", [tuple(p + Vector((0, 0, -.13))) for p in SL], .06, f0)
    O = bunch((-.78, .05, 1.70), .9, 4)
    PL = [K.prim("uv_sphere", "pr2", bpy.data.materials["prl"], None, radius=.085, segments=30, ring_count=20) for _ in range(5)]
    m0 = A.Ant(.34, "minim")
    MM = [m0] + [A.clone(m0) for _ in range(2)]
    gm = R.mat("grb", (.88, .74, .42), .35, coat=.5, sss=.4)
    GR = []
    for i in range(6):                                                                 # larvae: fat commas with a mouth
        E = K.empty("grb", (1.75 + .34 * (i % 3), -.55 + .42 * (i // 3), .16))
        for j in range(6):
            K.prim("uv_sphere", "grb", gm, E, loc=(.05 * j * math.cos(j * .3), 0, .05 + .055 * j), scale=(.13 - .012 * j, .13 - .012 * j, .075), segments=26, ring_count=16)
        mo = K.prim("uv_sphere", "grm", Q.BLACK(), E, loc=(-.02, 0, .40), scale=(.03, .03, .015), segments=18, ring_count=12)
        for s in (-1, 1):
            K.prim("uv_sphere", "gre", Q.BLACK(), E, loc=(-.045, s * .035, .365), radius=.014, segments=14, ring_count=10)
        GR.append((E, mo, i))

    def anim(t, lt, u):
        tick(t)
        for i, a in enumerate(MM):
            a.put((-1.12, -.80, -.44)[i], (.0, .15, .1)[i], (1.60, 1.93, 1.62)[i], (.2, -1.2, PI - .3)[i])
            a.set(t, 0, pitch=.2 + .25 * math.sin(lt * 5 + i), jaw=.3 + .3 * math.sin(lt * 9 + i), blink=(lt + i * .7) % 2.2)
        for i, o in enumerate(PL):
            f = (lt * .40 + i / 5) % 1
            o.location = at(f ** 1.3)
            o.scale = (min(1, f * 8, (1 - f) * 12 + .01),) * 3
        for E, mo, i in GR:
            k = .5 + .5 * math.sin(lt * 7 + i * 1.4)
            mo.scale = (.03 + .02 * k, .03 + .02 * k, .03)
            E.rotation_euler = (.12 * math.sin(lt * 3 + i), -.25 + .12 * math.sin(lt * 4 + i * 2), .3 * math.sin(i))
        cam((lerp(-1.6, 1.1, ease(u)), lerp(-2.8, -2.5, u), lerp(2.0, 1.2, ease(u))), (lerp(-.6, 1.0, ease(u)), 0, lerp(1.45, .65, ease(u))), 30, roll=lerp(-.06, .06, u))
        return {}
    return anim


def ledge(seed):
    """He stands on a bridge of earth over the garden: the white below him."""
    fh, GD, tick = garden([(0, 1.0, -1.7, 2.0), (-3.4, 2.2, -1.7, 2.0), (3.4, 2.4, -1.7, 2.0), (0, 4.6, -1.7, 2.6), (-4.5, 6, -1.7, 2.4), (4.7, 6, -1.7, 2.4)], seed=seed, n=40)
    K.tube("lde", [(-4.5, -.35, -.28), (-1.5, -.30, -.22), (.6, -.30, -.24), (1.0, -.28, -.27)], .30, A.earth(0), None, [1.3, 1.1, 1., .6])
    return GD, tick


def s_taste(S, T):
    """May I taste just one? On tiptoe on the edge of a bridge, one claw already stretched out over the white, he gives the innocent look back over the shoulder."""
    GD, tick = ledge(9)
    b = A.burghi()
    O = bunch((1.10, -.42, 1.05), .95, 1)
    K.tube("stl", [(1.9, .5, -1.0), (1.6, .0, .4), (1.18, -.38, 1.05)], .08, bpy.data.materials["fgs"], None, [2.2, 1.3, 1.2])

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .1, .5))
        bk = ease(seg(u, .55, .68))
        bu(T, t, lt, b, .15 + .15 * k, -.30, .9 - .7 * bk, z=.06, look=(lerp(.7, -.7, bk), lerp(0, .3, bk)), wide=.6 + .4 * bk, brow=lerp(.6, -.5, bk), tilt=.08, arms=(1.1, 1.75), blink=(lt - .72 * lt / max(u, .01)) if u > .72 else 9)
        b.rotation_euler.y = .16 * k
        A.jiggle(t, .8)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.0, -2.6, u), lerp(1.5, 1.35, u)), (.45, 0, lerp(1.0, 1.08, u)), 30, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_no(S, T):
    """Burghi! Do not touch anything! Ziad runs along the bridge, arms forward; in front of the lens the claw is already closing on a pearl."""
    GD, tick = ledge(10)
    z = A.ziad((-3.2, -.30, .05), 1.35)
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        x = lerp(-2.6, -.75, u)
        z.location = (x, -.30, .06 + .05 * abs(math.sin(lt * 9)))
        zi(T, t, z, (.20, -.52, 1.36, -1.5, .1), (-.20, -.50, 1.30, -1.5, .1), ease(seg(u, .0, .15)), brows=.9, lean=.20, yaw=.1, blink=9)
        k = seg(u, .55, .95)
        bu(T, t, lt, b, .75, -.30, .35, z=.06, look=(-.8, .2), wide=1., brow=-.9, tilt=.30 * k * math.sin(lt * 11), arms=(1.6 + .9 * k * math.sin(lt * 13), 1.6 - .9 * k * math.sin(lt * 13)), blink=9)
        b.rotation_euler.y = .28 * k * math.sin(lt * 7)
        A.jiggle(t, 1 + 2 * k)
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.5, u)), (lerp(-.4, .1, u), 0, 1.1), 28, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_fall(S, T):
    """He slips. A long soft fall in slow motion: past towers, past an astonished ant, turning head over wheel; poff: a mushroom cloud of cream-white dust, and only two spoons look out."""
    fh, GD, tick = garden([(0, .8, -.2, 2.1), (-3.4, 2.4, 0, 1.8), (3.5, 2.6, 0, 1.8), (0, 5.2, 0, 2.4), (-5.2, 5.6, 0, 2.), (5.2, 5.6, 0, 2.)], (10, 11, 8.5), seed=11, n=60, lamps=[(-2.3, 2.6, 5.0, .26), (2.5, 2.8, 5.2, .28), (-.4, 3.9, 4.2, .24)])
    b = A.burghi()
    a = A.Ant(.6)
    MS = L.Mist(26, (.92, .86, .62), .22, .10, 3)
    q = np.random.default_rng(2)
    an, rr, hh = q.uniform(0, 6.3, 26), q.uniform(.3, 1.5, 26), q.uniform(0, 1, 26)
    n = 200
    D = W.Dots(n, (1, .88, .56), .6, "pof")
    v = q.normal(0, 1, (n, 3)) * (1.3, 1., .7) + (0, 0, 1.5)

    def anim(t, lt, u):
        tick(t)
        h = seg(u, .0, .60)
        z = lerp(5.2, .55, h ** 1.5)
        b.hide_render = False
        bu(T, t, lt, b, .15 * math.sin(lt * 2), -.35, .2, z=0, look=(.4 * math.sin(lt * 5), -.4), wide=1., brow=-1., arms=(2.6 + .5 * math.sin(lt * 9), 2.6 - .5 * math.sin(lt * 9)), blink=9)
        r = 2 * PI * 1.5 * h                                                         # turns about his middle; lands head up again, sunk in
        r = 2 * PI * h * 1.0
        M_ = Vector((0, 0, .75))
        o = Matrix.Rotation(r, 3, "Y") @ -M_
        s = seg(u, .60, .66)
        b.location = Vector((.15 * math.sin(lt * 2), -.35, z + .75)) + o - Vector((0, 0, 1.15 * s))
        b.rotation_euler = (0, r, .2)
        A.jiggle(t, 2.5)
        k = seg(u, .60, 1.)
        MS.set([(rr[i] * math.cos(an[i]) * (.3 + 1.2 * k ** .5), -.5 + .6 * rr[i] * math.sin(an[i]), .9 + 1.5 * hh[i] * k ** .5) for i in range(26)], [(.10 + .75 * k ** .5) * (.6 + .6 * hh[i]) * (1 - .5 * k) if k > 0 else 0 for i in range(26)], .85)
        D.set(np.array((0, -.5, 1.2)) + v * (1 - math.exp(-2.5 * k)) * .9 - np.array((0, 0, 1.3)) * k ** 2, .020 * (k > 0) * (1 - .7 * k) * np.ones(n) + 1e-5)
        a.put(1.75, .6, 1.6, PI + .6)
        a.set(t, 0, pitch=lerp(-.6, .5, seg(h, .45, .75)), wide=1., brow=-.6, blink=9)
        e = ease(h)
        cam((lerp(-1.1, .8, ease(u)), lerp(-4.0, -4.4, u), lerp(4.4, 1.9, e)), (0, 0, lerp(5.2, 1.3, h ** 1.4)), 27, roll=lerp(-.16, .10, u))
        return {}
    return anim


def flour(k=1., seed=3):
    """White fluff on Burghi: hat, shoulders, spoons."""
    q = random.Random(seed)
    P0 = []

    def puff(par, p, r, i):
        if len(P0) < 4:
            P0.append(L.blob(None, (0, 0, -40), 1., m, i, .8, .25, 3))
        o = P0[i % 4 if len(P0) == 4 else -1].copy()
        bpy.context.scene.collection.objects.link(o)
        o.parent, o.location, o.scale, o.rotation_euler = par, p, (r,) * 3, (i, i * 2., 0)
    m = bpy.data.materials["fgs"]
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    for i in range(44):
        a, e = q.uniform(0, 2 * PI), q.uniform(.55, 1.45)
        p = (.33 * math.cos(a) * math.cos(e), .27 * math.sin(a) * math.cos(e), .22 + .25 * math.sin(e))
        puff(H, p, q.uniform(.035, .075) * k, i)
    for i in range(34):
        a = q.uniform(0, 2 * PI)
        puff(B, (.285 * math.cos(a), .26 * math.sin(a), q.uniform(.34, .43)), q.uniform(.03, .065) * k, i)


def s_lunch(S, T):
    """I have fallen into the lunch! Out of the white a head comes up with a crown of fluff, a pearl on each spoon; an ant next to him goes on eating, quite calm."""
    fh, GD, tick = garden([(0, 1.1, -.45, 1.9), (-3.4, 2.4, 0, 1.7), (3.5, 2.6, 0, 1.7), (0, 5.2, 0, 2.2), (-.35, -1.35, -.42, .75)], seed=12, n=70, pearls=20)
    b = A.burghi()
    flour()
    for s in (-1, 1):
        K.prim("uv_sphere", "pr3", bpy.data.materials["prl"], bpy.data.objects["sfeel.%d" % s], loc=(s * .118, -.11, .32), radius=.06, segments=30, ring_count=20)
    a = A.Ant(.8)

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .0, .22))
        bu(T, t, lt, b, -.25, -.55, .1, z=lerp(-.9, -.05, k), look=(.4 * math.sin(lt * 2), .3), wide=.9, brow=-.3 + .8 * u, tilt=.13 * math.sin(lt * 19) * seg(u, .2, .25) * (1 - seg(u, .4, .5)), arms=(2.3, 2.3), blink=lt - 1.)
        A.jiggle(t, 1.6)
        a.put(1.35, -.55, .15, PI + .5)
        a.set(t, 0, pitch=.1 + .08 * math.sin(lt * 6), jaw=.2 + .2 * math.sin(lt * 12), look=(-.5, .3), lid=.2, blink=lt - 1.5)
        cam((lerp(.8, -.5, ease(u)), lerp(-3.0, -2.6, u), lerp(1.4, 1.3, u)), (.12, 0, lerp(.95, 1.05, u)), 30, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_same(S, T):
    """But... your smell is now like their smell! Ziad sniffs, stops, sniffs again; behind Burghi's back a big guard walks past, feels him with one feeler, and simply nods."""
    fh, GD, tick = garden([(-2.8, 2.6, 0, 1.5), (2.9, 2.8, 0, 1.5), (0, 5.2, 0, 2.2), (-5, 5, 0, 1.6)], seed=13)
    b, z = A.burghi(), A.ziad((-.72, -.1, fh(-.7, -.1)), .75)
    flour()
    g = A.Ant(1.35, "guard")

    def anim(t, lt, u):
        tick(t)
        s = math.sin(PI * seg(u, .05, .22)) + math.sin(PI * seg(u, .28, .45))
        zi(T, t, z, (.22, -.36, 1.12, -1.2, .3), (-.24, -.34, 1.05, -1.1, .3), ease(seg(u, .4, .55)), brows=.5 + .4 * seg(u, .45, .5), lean=.14 * s, yaw=.1, pitch=.05, blink=lt - 1.8)
        bu(T, t, lt, b, .32, 0, -.25, z=fh(.3, 0) + .02, look=(-.6 + 1.3 * seg(u, .55, .65), .2), wide=.8, brow=-.4, arms=(1.2, 1.2), blink=lt - 1.2)
        A.jiggle(t, .6)
        x = lerp(4.2, 1.35, ease(seg(u, .2, .6)))
        g.put(x, 1.35, fh(x, 1.3), PI + .35)
        g.set(t, 1 - seg(u, .52, .6), pitch=.18 * math.sin(PI * seg(u, .72, .88)), feel=1.6, wide=.1, blink=lt - 2.4)
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.1, -2.7, u), lerp(1.3, 1.45, u)), (lerp(-.1, .25, u), .2, 1.24), 29, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_ant(S, T):
    """At last! I have become a real ant! He joins the row of farmers, feelers up, plucks, dances with six cardboard legs; the ants look at each other."""
    fh, GD, tick = garden([(-2.7, 2.7, 0, 1.6), (2.8, 2.9, 0, 1.6), (0, 4.8, 0, 2.2), (5.2, 5, 0, 1.6), (-5.2, 5, 0, 1.6)], seed=14)
    b = A.burghi()
    flour()
    a, c = A.Ant(1.), A.Ant(1.)

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 8)
        bu(T, t, lt, b, .25 * math.sin(lt * 4), -.1, .5 * s, z=fh(0, 0) + .02 + .09 * abs(s), look=(0, .3), wide=.6, brow=1., tilt=.12 * s, nod=-.1, arms=(1.9 + .8 * s, 1.9 - .8 * s), blink=lt - 1.4)
        A.jiggle(t, 2.4, 1.)
        k = seg(u, .45, .55)
        a.put(-1.75, .45, fh(-1.7, .4), -.75)
        c.put(1.75, .45, fh(1.7, .4), PI + .75)
        a.set(t, 0, yaw=.25 * k, look=(.5 * k, 0), wide=.7 * k, brow=-.5 * k, blink=lt - 1.9)
        c.set(t, 0, yaw=-.25 * k, look=(-.5 * k, 0), wide=.7 * k, brow=-.5 * k, blink=lt - 2.1)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.8, -3.3, u), lerp(1.0, 1.6, u)), (0, .2, 1.1), 28, roll=lerp(-.07, .07, u))
        return {}
    return anim
