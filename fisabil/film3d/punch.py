"""The kit of film 38 «البطل الذي لا يخرج»: a boxing night on a reef; the champion is a mantis shrimp the size of a small banana.

Look: deep sea-green water with amber jellyfish lamps; coral stands in orange, ochre and moss; brass and driftwood. No light blue, no pink.
"""
import math
import random

try:
    import aqua as AQ
    import bpy
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from band import beam
    from club import bubbles
    from mathutils import Vector
    from milpa import glow
    from rogue import GOLD, IRON, ball, box, cyl, ease, lerp, mat, ring, seg          # noqa: F401
    A.SKY.update({
        "lag38": ((.030, .095, .070), [(0, (.050, .085, .045)), (.27, (.060, .23, .15)), (.45, (.030, .20, .14)), (.75, (.10, .36, .22)), (1, (.55, .72, .36))], (-3, -2, 8), 1.5, (1, .88, .60)),
        "nit38": ((.016, .046, .036), [(0, (.012, .024, .016)), (.27, (.016, .070, .050)), (.5, (.008, .045, .034)), (1, (.030, .110, .070))], (4, -3, 8), .50, (.86, 1, .78)),
        "day38": ((.080, .150, .090), [(0, (.12, .13, .06)), (.27, (.22, .42, .22)), (.5, (.10, .38, .23)), (1, (.85, .92, .50))], (3, -3, 8), 2.6, (1, .92, .66)),
        "amb38": ((.050, .036, .020), [(0, (.020, .012, .006)), (.4, (.075, .042, .016)), (1, (.030, .018, .010))], (-3, -6, 7), .30, (1, .80, .50)),
        "gol38": ((.170, .135, .085), [(0, (.12, .075, .035)), (.27, (1., .66, .24)), (.36, (.78, .56, .26)), (.55, (.24, .40, .30)), (1, (.030, .17, .17))], (-6, -1, 5), 3.2, (1, .82, .50)),
        "dus38": ((.090, .075, .055), [(0, (.05, .03, .015)), (.27, (1., .40, .08)), (.34, (.58, .34, .13)), (.48, (.10, .20, .15)), (1, (.010, .055, .065))], (6, 6, 2.6), 1.6, (1, .62, .30)),
        "blk38": ((.010, .022, .018), [(0, (.004, .008, .006)), (.4, (.008, .030, .022)), (1, (.004, .012, .010))], (3, -6, 7), .25, (1, .85, .6))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- the two heroes
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad under water: a moss-green diving suit, an amber mask on the forehead."""
    AQ.PINK = (.95, .42, .04)
    z = AQ.ziad(loc, rot)
    for n, c in (("z_suit2", (.030, .034, .026)), ("z_suit", (.035, .165, .085))):
        for m in bpy.data.materials:
            if m.name == n or m.name.startswith(n + "."):
                m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1)
    for m in bpy.data.materials:
        if m.name.startswith("mkg"):
            m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.55, .85, .60, 1)
    return z


def burghi(gloves=False, bow=True, hat=False):
    """Burghi the announcer: a big gold bow tie; for the ring a pair of red gloves and a padded helmet."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if bow:
        m = mat("p_bow", (.95, .46, .035), .4, coat=.7)
        for s in (-1, 1):
            ball(m, B, (s * .072, -.258, .425), (.072, .024, .048), (0, s * .18, 0), "bow")
        ball(m, B, (0, -.272, .425), (.024, .022, .026), name="bow")
    if gloves:
        m, c = mat("p_glv", (.60, .035, .010), .32, coat=.9), mat("p_cuf", (.92, .74, .42), .6)
        for s in (-1, 1):
            h = bpy.data.objects["b_hand.%d" % s]
            for o in h.children:
                o.hide_render = True
            ball(m, h, (0, -.02, -.105), (.092, .100, .108), name="glv")
            ball(m, h, (-s * .070, -.050, -.070), (.036, .044, .060), (0, s * .4, 0), "glv")
            cyl(c, h, (0, 0, -.005), .062, .050, bevel=.012)
    if hat:
        o = K.prim("uv_sphere", "hlm", mat("p_hlm", (.62, .30, .05), .5, coat=.4), H_, loc=(0, .01, .235), scale=(.352, .295, .272), segments=80, ring_count=50)
        K.keep(o, lambda c: not (c.y < .05 and c.z < .55 * (1 if abs(c.x) < .75 else -1)))
        o.modifiers.new("th", "SOLIDIFY").thickness = .05
    return b


# ---------------------------------------------------------------- the star
KIND = {                                                            # body, second body colour, edges, legs, glove, eye
    "champ": ((.060, .215, .055), (.13, .28, .050), (.80, .27, .030), (.80, .22, .020), (.62, .050, .010), (.62, .50, .16)),
    "rival": ((.170, .040, .018), (.27, .075, .022), (.86, .50, .080), (.33, .12, .030), (.095, .050, .025), (.70, .42, .08)),
    "wife": ((.36, .20, .040), (.50, .30, .055), (.90, .56, .14), (.62, .24, .040), (.55, .18, .030), (.62, .50, .16)),
    "soft": ((.78, .56, .32), (.86, .66, .42), (.92, .74, .48), (.88, .60, .34), (.90, .62, .38), (.62, .50, .16)),
    "husk": ((.85, .50, .14), (.85, .50, .14), (.80, .42, .10), (.85, .50, .14), (.85, .46, .12), (.85, .60, .25)),
    "glass": ((.72, .92, .66), (.80, .94, .70), (.95, .66, .22), (.90, .74, .36), (.98, .52, .10), (.80, .60, .16))}


def _m(k):
    a, b, c, l, g, e = KIND[k]
    al = {"husk": .42, "glass": .34}.get(k, 1.)
    q = dict(alpha=al) if al < 1 else {}
    ss = .35 if k == "soft" else .06
    return dict(b=mat("p_b" + k, a, .30 if k != "soft" else .55, coat=.7 if k != "soft" else .15, bump=.12, bscale=34, col2=b, cscale=9., sss=ss, **q),
                d=mat("p_d" + k, c, .32, coat=.6, sss=ss, **q), l=mat("p_l" + k, l, .35, coat=.5, sss=ss, **q),
                g=mat("p_g" + k, g, .22 if k != "soft" else .55, coat=1. if k != "soft" else .1, sss=ss, **({} if k != "husk" else q)),
                e=mat("p_e" + k, e, .10, coat=1., emit=e, es=.10, **({} if k != "husk" else q)))


class Champ:
    """A mantis shrimp about 1.1 long at s = 1; faces -y, stands on z = 0.

    pose(t, loc, rot, rear 0..1 (the front lifts, the fists are free), curl (tail up +, under the belly -), back 0..1 (lies on its back), look (x, z), eyes ((x, z), (x, z)) each on its own, wide, blink, brow,
    yaw, nod, tilt, fists ((x, y, z), (x, y, z)) from the head: first = screen left, walk, swim, jelly 0..1 (soft body), talk, sway)"""
    F = ((.075, .30), (.075, .34), (.080, .34), (.25, .22))                                                  # length, share of the lift
    B = ((.100, .10), (.100, .10), (.100, .12), (.098, .14), (.095, .16), (.090, .18), (.17, .20))

    def __init__(self, kind="champ", s=1., scar=False, detail=1, belt=False):
        self.k, self.s, C = kind, s, _m(kind)
        E = self.E = K.empty("chp", (0, 0, 0))
        E.scale = (s,) * 3
        q = 40 if detail else 20
        bl = lambda m, p, l, sc, r=(0, 0, 0): K.prim("uv_sphere", "pb", m, p, loc=l, rot=r, scale=sc, segments=q, ring_count=q // 2 + 4)          # noqa: E731

        def plate(p, w, h, ln):
            """One armour ring: a domed plate, a bright back edge, a pale belly."""
            bl(C["b"], p, (0, 0, 0), (w, ln * .72, h))
            o = K.prim("torus", "pb", C["d"], p, loc=(0, ln * .40, 0), rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.05, major_segments=q, minor_segments=8)
            o.scale = (w * .93, h * .93, .20)
            for i in (-1, 1):
                bl(C["d"], p, (i * w * .93, ln * .10, -h * .42), (w * .17, ln * .45, h * .30), (0, i * .3, 0))
        self.fr, self.bk = [], []
        for j, (l, _) in enumerate(self.F):
            e = K.empty("pf", (0, 0, 0), E)
            if j < 3:
                plate(e, .118 + .006 * j, .098, l)
            else:
                bl(C["b"], e, (0, .010, .012), (.142, .165, .108))                                                   # the shield behind the head
                bl(C["d"], e, (0, -.02, -.030), (.120, .140, .085))
                for i in (-1, 1):
                    for a in range(3):                                                                              # leopard spots
                        bl(mat("p_sp" + kind, (.035, .030, .012), .4, coat=.6) if kind not in ("husk", "glass", "soft") else C["d"], e, (i * (.125 - .012 * a), .10 - .075 * a, .045 + .020 * (a % 2)), (.020, .026, .022))
            self.fr.append(e)
        for j, (l, _) in enumerate(self.B):
            e = K.empty("pa", (0, 0, 0), E)
            if j < 6:
                plate(e, .138 + .010 * math.sin(PI * j / 5), .098 - .003 * j, l)
            else:                                                                                                    # the tail shield (telson) with ridges and teeth, and the fan
                bl(C["b"], e, (0, .005, 0), (.120, .105, .055))
                for a in (-.055, 0, .055):
                    bl(C["d"], e, (a, .010, .045 - abs(a) * .25), (.013, .085, .018))
                for a in range(6):
                    x = -.075 + .030 * a
                    K.prim("cone", "pb", C["d"], e, loc=(x, .105 - 3 * x * x, 0), rot=(-PI / 2, 0, 0), radius1=.013, radius2=.002, depth=.045, vertices=14)
                for i in (-1, 1):
                    bl(C["l"], e, (i * .140, .045, -.010), (.050, .115, .014), (0, i * .25, -i * .50))
                    bl(C["d"], e, (i * .165, .095, -.015), (.038, .080, .012), (0, i * .25, -i * .75))
            self.bk.append(e)
        H = self.H = K.empty("phd", (0, -.125, .035), self.fr[3])
        bl(C["b"], H, (0, -.010, .000), (.098, .075, .072))
        self.M_ = bl(mat("p_mou", (.10, .014, .008), .5), H, (0, -.083, -.030), (.030, .012, .010))
        for i in (-1, 1):                                                                                           # the two oar-shaped scales beside the head, and the feelers
            self_ = K.empty("psc", (i * .080, -.02, -.030), H)
            bl(C["d"], self_, (i * .085, -.030, 0), (.085, .040, .012), (0, -i * .30, i * .45))
            bl(C["l"], self_, (i * .085, -.030, .004), (.060, .022, .012), (0, -i * .30, i * .45))
            for a in range(3 if detail else 1):
                K.tube("pan", [(i * .030, -.060, .010), (i * (.075 + .05 * a), -.17 - .03 * a, .055 + .06 * a), (i * (.17 + .08 * a), -.23 - .04 * a, .04 + .13 * a)], .0065, C["l"], H, [1.5, .8, .25])
        self.ey = []
        em, pm, wm = C["e"], mat("n_pup", (.004, .004, .004), .08, coat=1.), mat("n_glt", (1, .97, .88), .2, emit=(1, .97, .88), es=.7)
        for i in (-1, 1):                                                                                           # each eye on its own stalk
            st = K.empty("pst", (i * .052, -.030, .045), H)
            K.tube("pst", [(0, 0, 0), (i * .012, -.004, .035), (i * .020, -.008, .070)], .021, C["d"], st, [1.3, .9, 1.])
            e = K.empty("pey", (i * .026, -.012, .112), st)
            bl(em, e, (0, 0, 0), (.066, .060, .072))
            if kind != "husk":
                p = K.empty("ppu", (0, 0, 0), e)
                for z_ in (-.012, 0, .012):                                                                       # the band of six rows across the eye
                    o = K.prim("torus", "pb", C["d"], p, loc=(0, 0, z_), rot=(0, 0, 0), major_radius=.0615, minor_radius=.0032, major_segments=40, minor_segments=6)
                    o.scale = (1.03, .96, 1)
                bl(pm, p, (0, -.050, 0), (.027, .013, .034))
                bl(wm, p, (.009, -.0615, .012), (.008, .004, .009))
                l = K.prim("uv_sphere", "pld", C["b"], e, scale=(.0715, .0655, .0775), segments=q, ring_count=q // 2 + 4)
                K.keep(l, lambda v: v.z > .02)
                self.ey.append((st, p, l, i))
        if scar:
            K.tube("scr", [(-.105, -.080, .105), (-.060, -.105, .118), (-.030, -.100, .100)], .007, C["d"], self.fr[3])
        self.ar = []
        for i in (-1, 1):
            u = K.tube("pau", [(0, 0, 0), (0, 0, .05), (0, 0, .1)], .036, C["b"], E, [.8, 1.25, .85])
            f = K.tube("paf", [(0, 0, 0), (0, 0, .05), (0, 0, .1)], .027, C["l"], E, [1.1, 1., 1.1])
            c = K.empty("pcl", (0, 0, 0), E)
            bl(C["g"], c, (0, 0, 0), (.070, .078, .070))                                                           # the glove: a round hammer
            bl(C["d"], c, (0, .055, 0), (.046, .030, .046))
            if kind not in ("husk", "glass"):
                bl(mat("p_hl" + kind, tuple(min(1, x * 1.5 + .05) for x in KIND[kind][4]), .15, coat=1.), c, (0, -.030, .030), (.034, .040, .028))
            sd = bl(C["d"], E, (0, 0, 0), (.030, .040, .022))                                                       # the saddle: the spring
            self.ar.append((u, f, c, i, sd))
        self.lg = [(K.tube("plg", [(0, 0, 0), (0, 0, .05), (0, 0, .1)], .014, C["l"], E, [1.3, 1, .45]), i, j) for j in range(3) for i in (-1, 1)]
        self.pl = [(bl(C["l"], self.bk[j], (i * .060, 0, -.095), (.032, .014, .058)), i, j) for j in range(5) for i in (-1, 1)] if detail else []
        self.belt = None
        if belt:
            b = self.belt = K.empty("blt", (0, 0, 0), self.fr[1])
            o = K.prim("torus", "pb", mat("p_lea", (.16, .055, .018), .6), b, rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.12, major_segments=60)
            o.scale = (.128, .108, .30)
            for x, r in ((0, .062), (-.090, .036), (.090, .036)):
                bl(GOLD(), b, (x, -.030, -.098 + .30 * abs(x)), (r, .030, r), (.0, 0, 0))
        self.ph = random.random() * 6

    def pose(self, t, loc=(0, 0, 0), rot=0., rear=.0, curl=0., back=0., look=(0, 0), eyes=None, wide=.6, blink=9., brow=0., yaw=0., nod=0., tilt=0., fists=None, walk=0., swim=0., jelly=0., talk=0., sway=.5, pitch=0.):
        E, s = self.E, self.s
        j_ = jelly * math.sin(9 * t + self.ph)
        E.location = (loc[0], loc[1], loc[2] + s * .20 * back)
        E.rotation_euler = (pitch, PI * back, rot)
        E.scale = (s * (1 + .035 * j_), s * (1 + .02 * j_), s * (1 - .045 * j_))
        rear = rear + .020 * math.sin(2.0 * t + self.ph)
        o = Vector((0, 0, .165 + .02 * rear))
        p, a = o.copy(), 0.
        for e, (l, f) in zip(self.fr, self.F):
            a += 1.12 * rear * f
            d = Vector((sway * .02 * math.sin(1.7 * t + self.ph) * rear, -math.cos(a), math.sin(a)))
            e.location, e.rotation_euler = p + d * l * .5, (-a, 0, 0)
            p += d * l * .92
        lift = a
        self.H.rotation_euler = (.92 * lift + nod - .10 * rear, 0, 0)
        self.H.rotation_euler.rotate_axis("Z", yaw)
        self.H.rotation_euler.rotate_axis("Y", tilt)
        self.H.location = (0, -.125 + .02 * rear, .035 + .055 * rear)
        p, a = o.copy(), 0.
        for i, (e, (l, f)) in enumerate(zip(self.bk, self.B)):
            a += curl * f * 2.6 + swim * .16 * math.sin(6 * t - .8 * i)
            d = Vector((sway * .015 * i * math.sin(1.4 * t - .5 * i + self.ph), math.cos(a), math.sin(a))) if True else None
            e.location, e.rotation_euler = p + d * l * .5, (a, 0, 0)
            p += d * l * .95
        b = 1. if not 0 < blink < .16 else 0.
        for n, (st, pu, l, i) in enumerate(self.ey):
            x, z = eyes[n] if eyes else look
            st.rotation_euler = (.18 * z * -1 + .05 * math.sin(1.9 * t + i), .22 * x + .05 * math.sin(1.3 * t + 2 * i), 0)
            pu.rotation_euler = (-.55 * z, .10 * i, .75 * x)
            l.rotation_euler = (lerp(1.30, -1.15, min(1, .35 + .60 * wide)) if b else 1.75, -.40 * brow * i, 0)
        self.M_.scale = (.030 - .006 * talk, .012, .008 + .024 * talk)
        M = Matrix_loc(self.fr[3])
        for n, (u, f, c, i, sd) in enumerate(self.ar):
            sh = M @ Vector((i * .100, -.030, -.055))
            q = fists[n] if fists else (i * .105, -.200, -.085 + .01 * math.sin(2.3 * t + i))
            hd = M @ (Vector((0, -.12, .02)) + rotx(Vector(q), lift * .75))
            md = (sh + hd) / 2
            dd = hd - sh
            r = max(0., .30 - dd.length) * .62
            el = md + Vector((i * (.055 + .35 * r), .02, -r - .035))
            A.pts(u, [sh, (sh + el) / 2 + Vector((i * .022, 0, .006)), el])
            A.pts(f, [el, (el + hd) / 2 + Vector((i * .012, 0, -.008)), hd])
            c.location = hd
            c.rotation_euler = (hd - el).to_track_quat("-Y", "Z").to_euler()
            sd.location = (sh + el) / 2 + Vector((i * .030, 0, .028))
        for o_, i, j in self.lg:
            hp = self.fr[2 - j].location if False else self.fr[j].location
            w = walk * math.sin(11 * t + 2.1 * j + (0 if i > 0 else PI))
            ft = Vector((i * (.25 + .02 * j), -.10 + .17 * (1 - j) * -1 + .06 * w, .010 + .05 * max(0, walk * math.cos(11 * t + 2.1 * j + (0 if i > 0 else PI)))))
            if back > .5:
                ft = Vector((i * (.20 + .03 * math.sin(5 * t + j)), hp.y + .02, hp.z - .24))
            h = Vector((i * .085, hp.y, hp.z - .060))
            A.pts(o_, [h, (h + ft) / 2 + Vector((i * .055, 0, .055)), ft])
        for o_, i, j in self.pl:
            o_.rotation_euler = (.55 * math.sin(7 * t - .9 * j + i * .2), 0, i * .15)


def rotx(v, a):
    """Turn a vector about x so that the fists keep their place before the face when the body rears."""
    c, s = math.cos(a), math.sin(a)
    return Vector((v.x, c * v.y - s * v.z, s * v.y + c * v.z))


def Matrix_loc(e):
    """The matrix of an empty inside its parent, before Blender has updated the scene."""
    from mathutils import Matrix
    return Matrix.Translation(e.location) @ e.rotation_euler.to_matrix().to_4x4()


GUARD = ((-.115, -.170, .050), (.115, -.170, .020))                                                                   # fists up
SPREAD = ((-.270, -.080, .190), (.270, -.080, .190))                                                                  # the great threat


def jab(k, side=1, reach=.36, a=GUARD):
    """Fists for a punch: k 0..1 out and back."""
    f = [list(q) for q in a]
    n = 1 if side > 0 else 0
    f[n] = [f[n][0] * (1 - .6 * k), f[n][1] - reach * k, f[n][2] + .05 * k]
    return tuple(tuple(q) for q in f)


# ---------------------------------------------------------------- the water and the reef
def water(look="lag38", k=1., fog=.0, tgt=(0, 2.5, 1.), start=5., far=26., bub=36, seed=1, rays=True, col=None):
    """The world under water. Returns the pearls of air: set(t)."""
    P.air(look, k, tgt)
    c = col or {"lag38": (.022, .135, .092), "nit38": (.008, .048, .036), "day38": (.070, .27, .155), "amb38": (.035, .024, .012), "blk38": (.004, .018, .014)}[look]
    K.Fog(start, far, c, .72)
    if rays and look in ("lag38", "day38", "nit38"):
        q = random.Random(seed)
        for i in range(5):
            x = -5 + 2.4 * i + q.uniform(-.5, .5)
            beam((x + 1.2, 8.5, -.4), (x - .6, 9.5, 8), .8 + .5 * q.random(), (.85, 1, .55), {"lag38": .030, "day38": .055, "nit38": .012}[look])
    return bubbles(bub, ((-3.6, 3.6), (.8, 5.5), (0, 3.8)), seed) if bub else (lambda t: None)


def key(k=1., tgt=(0, 2.4, .8), warm=(1, .80, .50), cool=(.55, 1, .70)):
    K.light("AREA", (-2.6, -2.6, 3.2), 150 * k, warm, 1.6, tgt).visible_glossy = False
    K.light("AREA", (3.0, -1.6, 2.4), 60 * k, cool, 1.6, tgt).visible_glossy = False
    K.light("AREA", (1.0, 5.6, 3.6), 130 * k, (1, .86, .52), 1.4, tgt).visible_glossy = False


def floor(col=(.44, .34, .165), amp=.6, flat=2.6, seed=2., size=(44, 34)):
    """A sandy bed with ripples."""
    def h(x, y):
        r = math.hypot(x, y - 2.5)
        return amp * min(1, max(0, (r - flat) / 5)) * (.9 * K.fbm(x * .22 + seed, y * .22, 0, 4) + .25) + .012 * math.sin(4.2 * y + 6 * K.fbm(x * .4, y * .4, seed, 2))
    K.terrain("sd", mat("p_snd", col, .95, bump=.5, bscale=16, col2=tuple(c * .72 for c in col), cscale=1.4), size, 150, lambda x, y: h(x, y + 6)).location = (0, 6, 0)
    return h


CORAL = ((.82, .19, .030), (.90, .50, .060), (.34, .42, .055), (.070, .30, .12), (.58, .10, .020), (.78, .62, .22))


def _proto(kind, col, seed):
    e = AQ.coral(kind, (0, 0, 0), 1., col, seed)
    o, _ = K.fuse(e)
    o.parent = None
    return o


def reef(n=60, box_=((-7, 7), (4.6, 10), 0.), seed=1, s=(.6, 1.4), gap=None, zf=None):
    """Many corals of a few kinds (shared meshes)."""
    q = random.Random(seed)
    Q = [_proto(k, CORAL[(i + seed) % 6], seed + i) for i, k in enumerate(("branch", "fan", "tubes", "brain", "table", "plume", "branch", "tubes"))]
    U_ = set()
    for i in range(n):
        for _ in range(20):
            x, y = q.uniform(*box_[0]), q.uniform(*box_[1])
            if not gap or not gap(x, y):
                break
        o = Q[i % len(Q)]
        if i % len(Q) in U_:
            o = o.copy()
            bpy.context.scene.collection.objects.link(o)
        U_.add(i % len(Q))
        k = q.uniform(*s)
        o.location, o.rotation_euler, o.scale = (x, y, (zf(x, y) if zf else box_[2]) - .02), (0, 0, q.uniform(-1, 1)), (k,) * 3
    for i, o in enumerate(Q):
        if i not in U_:
            o.location = (0, 0, -60)


def ridge(seed=1, y=13., n=7):
    """Dark reef hills far behind."""
    q = random.Random(seed + 90)
    for i in range(n):
        rock((-13 + 26 * i / (n - 1) + q.uniform(-1, 1), y + q.uniform(-1.5, 2), -.4), (q.uniform(2.2, 3.4), 1.8, q.uniform(2.0, 4.4)), seed + i, (.050, .095, .045), (.16, .11, .035), rough=.30)


def rock(loc, s=(1, 1, 1), seed=1, col=(.105, .085, .050), col2=(.10, .15, .055), par=None, rough=.22):
    """A rounded reef rock."""
    o = K.prim("ico_sphere", "prk", mat("p_rk%.2f" % col[0], col, .9, bump=.9, bscale=9, col2=col2, cscale=2.6), par, subdivisions=6, radius=1.)
    n = len(o.data.vertices)
    v = np.zeros(n * 3, np.float32)
    o.data.vertices.foreach_get("co", v)
    v = v.reshape(-1, 3)
    f = np.array([K.fbm(x * 1.7 + seed * 7, y * 1.7, z * 1.7, 4) for x, y, z in v])
    v *= (1 + rough * 1.6 * f)[:, None]
    o.data.vertices.foreach_set("co", v.ravel())
    o.location, o.scale = loc, s
    return o


def jelly(loc=(0, 0, 0), s=.3, watt=14, col=(1, .56, .13), seed=0, n=9):
    """An amber jellyfish that serves as a lamp. set(t)."""
    E = K.empty("jly", loc)
    E.scale = (s,) * 3
    pr = [(.0, .52), (.20, .49), (.38, .38), (.49, .20), (.52, .02), (.47, .0), (.44, .16), (.33, .32), (.17, .42), (0, .45)]
    B = V.lathe("jly", pr, mat("p_jl%.2f" % col[1], col, .25, coat=.8, alpha=.70, emit=col, es=.42), E, n=60, wave=.02, k=8)
    ball(mat("p_jc%.2f" % col[1], col, .4, emit=(1, .66, .22), es=1.05), E, (0, 0, .24), (.15, .15, .13))
    TN = [K.tube("jlt", [(0, 0, 0)] * 5, .018, mat("p_jt%.2f" % col[1], col, .5, emit=col, es=.32), E, [1.2, 1, .8, .6, .2]) for _ in range(n)]
    L = K.light("POINT", (loc[0], loc[1], loc[2] - .05), watt, (1, .68, .30), .22 * s) if watt else None

    def f(t, at=None, k=1.):
        p = math.sin(2.2 * t + 1.7 * seed)
        a = at or loc
        z = .035 * math.sin(1.1 * t + seed)
        E.location = (a[0], a[1], a[2] + z)
        B.scale = (1 + .07 * p, 1 + .07 * p, 1 - .08 * p)
        for i, o in enumerate(TN):
            g = 2 * PI * i / n + .3
            A.pts(o, [((.36 - .05 * j) * math.cos(g) + .07 * math.sin(2 * t - .9 * j + i) * j / 3, (.36 - .05 * j) * math.sin(g) + .05 * math.cos(1.7 * t - .8 * j + i) * j / 3, .08 - .26 * j) for j in range(5)])
        if L:
            L.location = (a[0], a[1], a[2] + z - .08)
            L.data.energy = watt * k * (1 + .12 * p)
    f.E = E
    return f


FC = ((.90, .36, .030), (.92, .62, .10), (.16, .30, .060), (.50, .065, .015), (.66, .46, .20))


def fan(col, i=0, hat=0):
    """A round fish that looks at us with big eyes: one of the crowd (one mesh)."""
    E = K.empty("ffn", (0, 0, 0))
    m = mat("p_fn%d" % i, col, .35, coat=.6, bump=.15, bscale=30, sss=.08)
    d = mat("p_fd%d" % i, tuple(c * .35 for c in col), .5)
    ball(m, E, (0, .10, .5), (.34, .46, .42))
    for q in (-1, 1):
        ball(m, E, (q * .40, .12, .46), (.16, .05, .11), (0, q * .5, q * .5))
        ball(mat("n_gew", (.94, .88, .72), .1, coat=1.), E, (q * .165, -.27, .60), (.125, .085, .140))
        ball(mat("n_pup", (.004, .004, .004), .08, coat=1.), E, (q * .150, -.350, .60), (.055, .022, .065))
    K.mesh("ff", [(0, -.05, .88), (0, .10, 1.10), (0, .36, 1.02), (0, .48, .72)], [(0, 1, 2, 3)], d, E, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .04
    ball(mat("p_mou", (.10, .014, .008), .5), E, (0, -.345, .36), (.10, .03, .055))
    for a in (-.05, .12):
        o = K.prim("torus", "ff", d, E, loc=(0, a + .10, .5), rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.05, major_segments=40, minor_segments=8)
        o.scale = (.34 * math.sqrt(1 - (a / .46) ** 2), .42 * math.sqrt(1 - (a / .46) ** 2), .6)
    if hat:
        V.lathe("fht", [(.30, .86), (.30, .88), (.17, .90), (.15, 1.10), (0, 1.12)], mat("p_ht%d" % hat, ((.10, .07, .03), (.52, .34, .10))[hat % 2], .7), E, n=30)
    o, _ = K.fuse(E)
    o.parent = None
    return o


def crowd(place, n=60, s=(.24, .34), seed=1):
    """place(i, r) -> (x, y, z), turn. Returns set(t, joy)."""
    Q = [fan(c, i, (i % 3) if i < 3 else 0) for i, c in enumerate(FC)]
    r, L = random.Random(seed), []
    for i in range(n):
        o = Q[i % 5] if i < 5 else Q[i % 5].copy()
        if i >= 5:
            bpy.context.scene.collection.objects.link(o)
        l, a = place(i, r)
        o.scale = (r.uniform(*s),) * 3
        L.append((o, Vector(l), a, r.random()))
    for o in Q[n:]:
        o.location = (0, 0, -60)

    def f(t, joy=.3, turn=0.):
        for o, l, a, q in L:
            j = abs(math.sin((3 + 4 * joy) * t + 6.3 * q))
            o.location = l + Vector((.02 * math.sin(2 * t + 9 * q), 0, .03 + .16 * joy * j))
            o.rotation_euler = (0, .10 * (1 + joy) * math.sin(4 * t + 7 * q), a + turn + .10 * math.sin(1.3 * t + 5 * q))
    f.L = L
    return f


def stands(n=70, y=4.6, seed=1, rows=3, x=4.6, s=(.34, .50)):
    """Coral steps round the ring, full of fans. Returns set(t, joy)."""
    for j in range(rows):
        m = mat("p_st%d" % (j % 2), ((.30, .115, .030), (.36, .20, .055))[j % 2], .9, bump=1., bscale=10, col2=((.42, .19, .045), (.24, .20, .060))[j % 2], cscale=2.)
        P_ = [(x * 1.25 * math.sin(a), y + .75 * j + 1.6 - 2.2 * (1 - math.cos(a)) * 1.2, .22 + .42 * j) for a in np.linspace(-1.25, 1.25, 15)]
        K.tube("stn", P_, .36, m, None)

    q = random.Random(seed + 5)
    Q = [_proto(k, CORAL[(i * 2 + seed) % 6], seed + 40 + i) for i, k in enumerate(("branch", "tubes", "plume", "table", "fan"))]
    for i in range(54):                                                          # corals grow between the seats
        j, a = i % rows, q.uniform(-1.2, 1.2)
        o = Q[i % 5] if i < 5 else Q[i % 5].copy()
        if i >= 5:
            bpy.context.scene.collection.objects.link(o)
        o.location = (x * 1.25 * math.sin(a), y + .75 * j + 1.75 - 2.2 * (1 - math.cos(a)) * 1.2, .44 + .42 * j)
        o.rotation_euler.z, o.scale = q.uniform(-2, 2), (q.uniform(.45, .85),) * 3
    ridge(seed)

    def pl(i, r):
        j = i % rows
        a = r.uniform(-1.15, 1.15)
        return (x * 1.25 * math.sin(a), y + .75 * j + 1.45 - 2.2 * (1 - math.cos(a)) * 1.2, .52 + .42 * j), -.55 * math.sin(a)
    return crowd(pl, n, s, seed)


def arena(loc=(0, 3.0, 0), r=1.55, lamps=True, watt=22, seed=1):
    """The ring: sand, four driftwood posts, three ropes, amber jellyfish lamps. Returns set(t)."""
    x0, y0, z0 = loc
    cyl(mat("p_rng", (.62, .43, .19), .95, bump=.5, bscale=20), None, (x0, y0, z0 + .03), r * 1.22, .10, bevel=.04, n=80)
    w, rp = O.WOOD(1), mat("p_rop", (.66, .30, .055), .8, bump=.8, bscale=60)
    C_ = [(x0 + q * r, y0 + p * r * .62, z0) for q, p in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    for x, y, z in C_:
        cyl(w, None, (x, y, z + .45), .050, .90, bevel=.012)
        ball(GOLD(), None, (x, y, z + .93), (.065,) * 3)
    for a in range(4):
        if a == 0:
            continue                                                             # open towards us
        p, q = C_[a], C_[(a + 1) % 4]
        for h in (.35, .58, .80):
            K.tube("rop", [Vector(p) + Vector((0, 0, h)), (Vector(p) + Vector(q)) / 2 + Vector((0, 0, h - .035)), Vector(q) + Vector((0, 0, h))], .016, rp, None)
    J = [jelly((x0 + dx, y0 + dy, z0 + dz), s, watt, seed=i) for i, (dx, dy, dz, s) in enumerate(((-1.25, .5, 1.95, .34), (0, .9, 2.25, .42), (1.25, .5, 1.95, .34)))] if lamps else []

    def f(t, k=1.):
        for j in J:
            j(t, None, k)
    return f


def burrow(loc=(0, 0, 0), s=1., rot=0., lit=True, seed=3, plate=True):
    """The champion's house: a rock with a round shell door on a hinge, a knocker and a small keyhole. Returns set(open 0..1, light)."""
    E = K.empty("brw", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    rk = lambda l, sc, sd: rock(l, sc, sd, par=E)                                                                       # noqa: E731
    for l, sc, sd in (((-.78, .42, .30), (.46, .55, .62), 1), ((.78, .42, .30), (.48, .55, .58), 2), ((0, .50, 1.12), (.95, .55, .36), 3), ((-.40, .70, .85), (.55, .5, .5), 4), ((.45, .72, .85), (.55, .5, .5), 5)):
        rk(l, sc, seed + sd)
    ball(glow("p_in", (1, .55, .14), .55), E, (0, .75, .50), (.62, .10, .62))
    st = mat("p_fr", (.62, .44, .19), .85, bump=.7, bscale=22)
    for i in range(17):
        a = 2 * PI * i / 17
        ball(st, E, (.56 * math.cos(a), -.02, .52 + .56 * math.sin(a)), (.115, .13, .085), (0, -a, 0))
    D = K.empty("dor", (-.50, -.05, .52), E)
    V.lathe("dor", [(0, .075), (.16, .070), (.34, .050), (.46, .020), (.49, -.010), (.47, -.03), (0, -.03)], mat("p_dor", (.62, .20, .040), .38, coat=.8, bump=.4, bscale=14, col2=(.80, .38, .080), cscale=5.), D, n=80).rotation_euler = (PI / 2, 0, 0)
    D.children[0].location = (.50, 0, 0)
    for a in range(9):                                                                                                  # ribs of the shell
        g = PI * (a + .5) / 9
        K.tube("rib", [(.50, -.070, -.40), (.50 + .20 * math.cos(g), -.072, -.40 + .42 * math.sin(g)), (.50 + .40 * math.cos(g), -.028, -.36 + .74 * math.sin(g))], .013, mat("p_rib", (.88, .58, .20), .4, coat=.6), D)
    ring(GOLD(), D, (.50, -.115, .10), .075, .014, (PI / 2, 0, 0))
    ball(GOLD(), D, (.50, -.095, .175), (.028, .028, .028))
    ball(O.INK(), D, (.80, -.060, -.02), (.022, .012, .022))
    box(O.INK(), D, (.80, -.060, -.055), (.018, .012, .050), bevel=.002)
    L = K.light("POINT", (loc[0], loc[1] + .15 * s, loc[2] + .5 * s), 1., (1, .62, .24), .12 * s)

    def f(k=0., light=8., shake=0.):
        D.rotation_euler = (shake, 0, -1.9 * k)
        L.data.energy = light if lit else 0
    f.E, f.D = E, D
    return f


def puff(n=40, seed=1, col=(.72, .56, .30)):
    """Sand that flies up. set(at, k 0..1, size)."""
    q = np.random.default_rng(seed)
    a, v, u = q.uniform(0, 2 * PI, n), q.uniform(.3, 1, n), q.uniform(.4, 1, n)
    m = [ball(mat("p_puf", col, .95), None, (0, 0, -9), (.02,) * 3, name="puf") for _ in range(n)]

    def f(at, k, size=.6):
        for i, o in enumerate(m):
            if not 0 < k < 1:
                o.location = (0, 0, -9)
                continue
            r = size * v[i] * (1 - (1 - k) ** 2)
            o.location = (at[0] + r * math.cos(a[i]), at[1] + r * math.sin(a[i]) * .6, at[2] + size * u[i] * (1.6 * k - 1.5 * k * k) + .02)
            o.scale = (.012 + .030 * u[i] * (1 - k),) * 3
    return f


def flash(col=(1, .82, .42)):
    """A star of light and ring that opens (a hit). set(at, k)."""
    E = K.empty("fls", (0, 0, -9))
    m = glow("p_fls", col, 1.25)
    for i in range(10):
        a = 2 * PI * i / 10
        K.prim("cone", "fls", m, E, loc=(.30 * math.cos(a), 0, .30 * math.sin(a)), rot=(0, PI / 2 - a, 0), radius1=.05 if i % 2 else .03, radius2=0, depth=.40 if i % 2 else .24, vertices=8)
    R_ = ring(m, None, (0, 0, -9), 1., .03, (PI / 2, 0, 0))

    def f(at, k, s=1.):
        if not 0 < k < 1:
            E.location = R_.location = (0, 0, -9)
            return
        E.location = R_.location = at
        c = s * math.sin(PI * min(1, k * 1.2 + .15))
        E.scale = (max(.001, c),) * 3
        R_.scale = (s * (.15 + .75 * k),) * 3
    return f


def snail(s=1., kind=0, loc=(0, 0, 0), tip=.62):
    """A glossy sea snail's shell: ivory with rust bands and knobs on the shoulder (kind 1: moss with gold bands); it lies a little on its side. Returns the empty."""
    E = K.empty("snl", loc)
    E.scale = (s,) * 3
    I_ = K.empty("sni", (0, .05, .40), E)
    I_.rotation_euler = (.35, tip, 0)
    c, c2, kb = (((.84, .66, .36), (.40, .15, .030), (.92, .50, .10)), ((.13, .30, .10), (.88, .56, .10), (.90, .74, .40)))[kind]
    m, m2, m3 = mat("p_sn%d" % kind, c, .24, coat=.9, bump=.10, bscale=24, sss=.10), mat("p_sb%d" % kind, c2, .24, coat=.9), mat("p_sk%d" % kind, kb, .28, coat=.8)
    N, M_ = 240, 26
    f = lambda q: (2 * PI * 4.2 * q, (1 - q) ** 1.35 + .010)

    def at(q, b, k=1.):
        a, g = f(q)
        R_, r = .36 * g, .30 * g
        h = -.30 + 1.45 * (1 - (1 - q) ** 1.35)
        d = r * k
        return Vector(((R_ + d * math.cos(b)) * math.cos(a), (R_ + d * math.cos(b)) * math.sin(a), h + d * math.sin(b) * 1.12))
    K.mesh("snl", [at(i / (N - 1), 2 * PI * j / M_) for i in range(N) for j in range(M_)], [(i * M_ + j, i * M_ + (j + 1) % M_, (i + 1) * M_ + (j + 1) % M_, (i + 1) * M_ + j) for i in range(N - 1) for j in range(M_)], m, I_)
    for b_, w in ((-.55, .030), (-.05, .042)):                                    # the painted bands
        Q = np.linspace(0, .93, 110)
        K.tube("snl", [at(q, b_, .955) for q in Q], w, m2, I_, [f(q)[1] for q in Q])
    for i in range(30):                                                          # knobs on the shoulder
        q = 1 - (1 - .012) * .915 ** i
        if q > .90:
            break
        g = f(q)[1]
        ball(m3, I_, at(q, .62, 1.02), (.062 * g, .062 * g, .070 * g), name="snl")
    lp = [at(0, 2 * PI * j / 24, 1.02) for j in range(25)]                         # the mouth: a thick lip, dark inside
    K.tube("snl", lp, .045, m3, I_)
    o = K.mesh("snl", [at(0, 2 * PI * j / 24, .98) for j in range(24)] + [at(.012, 0, 0.)], [(j, (j + 1) % 24, 24) for j in range(24)], mat("p_snm", (.22, .055, .018), .6), I_)
    assert o
    return E


def rig(par, loc=(0, 0, 0)):
    """A round porthole lamp on a wall."""
    ring(GOLD(), par, loc, .26, .035, (PI / 2, 0, 0))
    ball(glow("p_por", (.70, .80, .30), .9), par, loc, (.24, .02, .24))


def castle(loc=(0, 4.2, 0), s=2.3, seed=1):
    """The snail's shell as a fortress: walls, gate, lit windows, flags. Returns (whole, gate, flags, windows material)."""
    E = K.empty("cst", loc)
    sh = snail(s, 0, tip=.0)
    sh.parent, sh.children[0].rotation_euler = E, (.05, .10, 0)
    m = mat("p_cas", (.42, .30, .15), .9, bump=.9, bscale=12, col2=(.30, .27, .12), cscale=3.)
    wn = glow("p_cwn", (1, .58, .16), .85)
    G_, FL = K.empty("gat", (0, -.98, 0), E), []
    for x in (-1.25, 1.25):                                                      # two gate towers and a wall
        cyl(m, E, (x * .62, -.92, .55), .27, 1.1, bevel=.02)
        for a in range(8):
            g = 2 * PI * a / 8
            box(m, E, (x * .62 + .24 * math.cos(g), -.92 + .24 * math.sin(g), 1.16), (.10, .10, .14), (0, 0, g), bevel=.012)
        ball(wn, E, (x * .62, -1.185, .72), (.045, .02, .085))
        box(m, E, (x * 1.22, -.86, .36), (.85, .22, .72), bevel=.02)
        for i in range(4):
            box(m, E, (x * 1.22 - .30 + .2 * i, -.86, .77), (.10, .22, .12), bevel=.012)
    box(m, E, (0, -.92, .98), (1.1, .26, .26), bevel=.02)
    w = O.WOOD(0)
    for i in range(7):
        box(w, G_, (-.45 + .15 * i, 0, .43), (.14, .07, .86), bevel=.008)
    for z in (.18, .68):
        box(IRON(), G_, (0, -.045, z), (1.02, .02, .06), bevel=.004)
    q = random.Random(seed)
    for i in range(11):                                                          # windows up the spiral
        a, h = -PI / 2 + q.uniform(-1.2, 1.2), .55 + 2.5 * i / 16
        r = s * (.55 * (1 - i / 16.5) ** 1.25 - .01)
        ball(wn, E, (r * math.cos(a), r * math.sin(a), h + .35), (.050, .035, .080))
    for x, y, z in ((0, 0, s * 1.56), (-.78, -.92, 1.18), (.78, -.92, 1.18)):
        cyl(IRON(), E, (x, y, z + .28), .012, .60)
        n = 9
        o = K.mesh("flg", np.zeros((2 * n, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], mat("p_flg0", (.88, .32, .03), .7), E)
        o.modifiers.new("t", "SOLIDIFY").thickness = .006
        FL.append((o, (x, y, z + .56)))

    def fl(t):
        for o, (x, y, z) in FL:
            A.put(o, [(x + .05 * i, y + .035 * math.sin(4 * t - .9 * i) * i / 4, z - .20 * j + (.010 * i if j else -.010 * i)) for i in range(9) for j in (0, 1)])
    fl(0)
    return E, G_, fl, wn


class Bubble:
    """The bubble of steam that a fast fist leaves in the water. set(at, r, dent 0..1, t, core)."""

    def __init__(self, n=5, watt=60):
        m = mat("p_bub", (.92, .96, .70), .03, coat=1., alpha=.24, emit=(1, .90, .55), es=.20)
        self.o = K.prim("ico_sphere", "bbl", m, None, subdivisions=n, radius=1.)
        v = np.zeros(len(self.o.data.vertices) * 3, np.float32)
        self.o.data.vertices.foreach_get("co", v)
        self.V = v.reshape(-1, 3)
        self.o.visible_shadow = False
        self.c = ball(mat("p_sun", (1, .80, .40), .4, emit=(1, .74, .32), es=1.35), None, (0, 0, -9), (.1,) * 3)
        self.L = K.light("POINT", (0, 0, -9), 0, (1, .80, .45), .12)
        self.w = watt

    def set(self, at, r, dent=0., t=0., core=0.):
        r = max(r, .0005)
        V_ = self.V
        a = 1 + .05 * np.sin(5 * V_[:, 0] + 3 * t) * np.cos(4 * V_[:, 2] - 2.2 * t) + .03 * np.sin(9 * V_[:, 1] + 4 * t)
        d = np.maximum(0, V_[:, 0]) ** 6 * dent * 1.7                            # the jet goes in from the side of the wall
        P_ = V_ * a[:, None]
        P_[:, 0] -= d
        A.put(self.o, P_)
        self.o.location, self.o.scale = at, (r,) * 3
        self.c.location, self.c.scale = (at if core > 0 else (0, 0, -9)), (max(.001, core),) * 3
        self.L.location, self.L.data.energy = at, self.w * min(1, core * 6)


def rings(n=5, col=(.95, .86, .50), par=None):
    """Waves of sound that open like hoops. set(at, k, size, rot)."""
    m = K.pbr("p_wav", col, .3, coat=1., alpha=.55, emit=col, es=.30)
    R_ = [ring(m, par, (0, 0, -9), 1., .018, (PI / 2, 0, 0)) for _ in range(n)]

    def f(at, k, size=1.6, sp=.14, rot=None):
        for i, o in enumerate(R_):
            g = k - sp * i
            if not 0 < g < 1:
                o.location = (0, 0, -9)
                continue
            o.location, o.scale = at, (size * (.05 + g), size * (.05 + g), 1 - g)
            if rot:
                o.rotation_euler = rot
    return f


def den(seed=1, k=1., bed=True, look="amb38", cradle=False):
    """The round room behind the shell door: honey clay, a bed of sponge, a mirror of mother of pearl, trophies on a shelf. Returns set(t)."""
    bb = water(look, 1.2, start=9, far=30, seed=seed, rays=False, bub=14)
    n, h = 100, 60
    v = []
    for j in range(h):
        b = PI * .5 * j / (h - 1)
        for i in range(n):
            a = PI * (-.12 + 1.24 * i / (n - 1))
            r = 1 + .035 * K.fbm(3 * math.cos(a) + seed, 3 * math.sin(a), 2.5 * b, 4)
            v.append((3.0 * r * math.cos(a) * math.cos(b) ** .55, 2.0 + 2.9 * r * math.sin(a) * math.cos(b) ** .55, 3.0 * r * math.sin(b)))
    K.mesh("den", v, OK.grid(n, h), mat("p_den", (.50, .27, .095), .85, bump=.7, bscale=9, col2=(.62, .38, .15), cscale=2.4))
    cyl(mat("p_dnf", (.44, .27, .11), .95, bump=.6, bscale=14), None, (0, 2.4, -.05), 4.2, .10, n=80)
    J = [jelly((-1.25, 3.2, 2.05), .30, 36, seed=1, n=8), jelly((1.75, 3.5, 2.1), .26, 24, seed=2, n=7)]
    if bed:
        sp = mat("p_spg", (.82, .50, .11), .95, bump=1., bscale=30, kind="voronoi", sss=.2)
        ball(sp, None, (1.65, 3.55, .16), (.85, .55, .26))
        ball(mat("p_pil", (.88, .74, .46), .9, sss=.2), None, (2.10, 3.62, .42), (.28, .26, .13))
    ring(GOLD(), None, (-1.95, 3.75, 1.15), .52, .06, (PI / 2, 0, .75))
    ball(K.pbr("p_mir", (.86, .82, .60), .06, .9), None, (-1.95, 3.76, 1.15), (.50, .02, .50), (0, 0, .75))
    box(O.WOOD(0), None, (.25, 4.62, 1.62), (1.7, .26, .05), bevel=.012)
    for i in range(4):                                                           # cups on the shelf
        x = -.40 + .43 * i
        V.lathe("cup", [(0, 0), (.09, .005), (.035, .04), (.03, .11), (.085, .16), (.115, .29), (.10, .29), (.07, .18), (0, .15)], GOLD(), None, n=40).location = (x, 4.58, 1.645)
        for q in (-1, 1):
            K.tube("cph", [(x + q * .10, 4.58, 1.90), (x + q * .165, 4.58, 1.87), (x + q * .09, 4.58, 1.81)], .010, GOLD(), None)
    key(.75 * k, (0, 2.6, .8))

    def f(t):
        bb(t)
        for j in J:
            j(t)
    return f


def eggs(r=.26, n=420, par=None, seed=2):
    """A ball of amber eggs, two dark dots in each. Returns (empty, set(t, glow))."""
    E = K.empty("egs", (0, 0, 0), par)
    m = mat("p_egb", (.95, .46, .06), .12, coat=1., sss=.4, emit=(1, .42, .05), es=.22)
    q = np.random.default_rng(seed)
    i = np.arange(n) + .5
    ph, th = np.arccos(1 - 2 * i / n), PI * (1 + 5 ** .5) * i
    P_ = np.stack([np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)], -1) * (r * (1 + .05 * q.normal(size=n)))[:, None]
    W.Dots(n, (.95, .46, .06), .20, "egs", E).set(P_, r * .105)
    ball(m, E, (0, 0, 0), (r * .95,) * 3)
    D = P_ * (1 + .095)
    W.Dots(n, (.05, .015, .004), .0, "egy", E).set(D + q.normal(size=(n, 3)) * r * .02, r * .030)

    def f(t):
        s = 1 + .02 * math.sin(2 * t)
        E.scale = (s, s, 2 - s)
    return E, f


class Screwlight:
    """A light that walks and turns like a screw: a ribbon of gold round an axis. set(a, b, t, k)."""

    def __init__(self, n=220, r=.20, turns=6, col=(1, .74, .26), w=.05):
        self.n, self.r, self.k = n, r, turns
        self.o = K.mesh("scl", np.zeros((n * 2, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], glow("p_scl", col, 1.1), None)
        self.o.modifiers.new("t", "SOLIDIFY").thickness = .008
        self.w = w

    def set(self, a, b, t, k=1., grow=1.):
        a, b = np.array(a, float), np.array(b, float)
        d = b - a
        L = np.linalg.norm(d)
        d = d / L
        e1 = np.cross(d, (0, 0, 1.))
        e1 /= max(1e-6, np.linalg.norm(e1))
        e2 = np.cross(d, e1)
        q = np.linspace(0, max(.002, k), self.n)
        g = 2 * PI * self.turns_(q) - 5 * t
        r = self.r * np.minimum(1, np.minimum(q * 12, (k - q) * 12 + .05)) * grow
        c = a[None] + d[None] * (q * L)[:, None] + (np.cos(g) * r)[:, None] * e1[None] + (np.sin(g) * r)[:, None] * e2[None]
        A.put(self.o, np.stack([c - d[None] * self.w / 2, c + d[None] * self.w / 2], 1).reshape(-1, 3))

    def turns_(self, q):
        return self.k * q


def club_shell(loc, r, i=0):
    """A small scallop on a wall (faces -y)."""
    from club import shell
    c = ((.90, .56, .16), (.84, .30, .05), (.86, .72, .40))[i % 3]
    return shell(None, loc, r, mat("p_sl%d" % (20 + i % 3), c, .35, coat=.7), 7)
