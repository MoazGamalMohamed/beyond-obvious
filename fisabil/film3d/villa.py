"""Film 5 kit «الصيف الذي لم يأت»: the villa on the lake, 1816. Three silent guests (Mary with her pen, the poet, the pale doctor),
the hall with its fire and its tall window, the storm outside. Everything here is new to film 5."""
import math
import random

import bpy
import cast as C
import kit as K
import numpy as np
import sea5 as Z5
import space3 as S3
from mathutils import Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp


def lathe(name, prof, mat, par=None, n=64, sx=1., sy=1., wave=0., k=9):
    """Surface of revolution from (radius, z); wave = folds of cloth that grow towards the floor."""
    top, bot = max(z for _, z in prof), min(z for _, z in prof)
    v = []
    for r, z in prof:
        for i in range(n):
            a = 2 * PI * i / n
            q = r * (1 + wave * (top - z) / (top - bot) * math.cos(k * a + 1.3 * math.sin(2 * a)))
            v.append((q * math.cos(a) * sx, q * math.sin(a) * sy, z))
    m = len(prof)
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    o = K.mesh(name, v, f, mat, par)
    md = o.modifiers.new("s", "SUBSURF")
    md.levels = md.render_levels = 1
    return o


LOOK = dict(
    mary=dict(skin=(.86, .56, .43), hair=(.20, .045, .02), cloth=(.03, .13, .32), trim=(.93, .88, .76), h=1.0),
    poet=dict(skin=(.80, .50, .38), hair=(.025, .015, .015), cloth=(.42, .015, .07), trim=(.96, .94, .88), h=1.16),
    doctor=dict(skin=(.80, .82, .78), hair=(.05, .05, .06), cloth=(.06, .10, .07), trim=(.72, .74, .60), h=1.10))


class Guest:
    """About 1.5 tall, stands at z=0, faces -y. pose() every frame."""

    def __init__(self, kind, loc=(0, 0, 0), rot=0., s=1.):
        L = LOOK[kind]
        self.kind, self.h = kind, L["h"]
        self.R = R = K.empty("gst", loc)
        R.rotation_euler.z, R.scale = rot, (s,) * 3
        self.B = B = K.empty("gsb", (0, 0, 0), R)
        sk = K.pbr("gk" + kind, L["skin"], .45, sss=.25, coat=.1)
        ha = K.pbr("gh" + kind, L["hair"], .42, coat=.35, bump=.5, bscale=40)
        cl = K.pbr("gc" + kind, L["cloth"], .75, bump=.35, bscale=120, sss=.05)
        tr = K.pbr("gt" + kind, L["trim"], .7, bump=.3, bscale=70, sss=.15)
        h = .98 * L["h"]
        if kind == "mary":
            lathe("gd", [(.43, 0), (.42, .03), (.36, .20), (.27, .45), (.185, .66), (.17, .72), (.20, .84), (.175, .94), (.09, 1.0)], cl, B, sy=.86, wave=.10)
            K.prim("torus", "gr", tr, B, loc=(0, 0, .69), scale=(1, .86, 1), major_radius=.182, minor_radius=.022, major_segments=60)
            K.prim("torus", "gr", tr, B, loc=(0, 0, .965), scale=(1, .9, .8), major_radius=.115, minor_radius=.032, major_segments=60)
        else:
            for q in (-1, 1):
                K.tube("gl", [(q * .09, 0, .56 * L["h"]), (q * .10, .0, .30), (q * .10, 0, .05)], .062, K.pbr("gp" + kind, (.03, .025, .03), .6), B, taper=(1.2, 1, .8))
                K.prim("ico_sphere", "gf", K.pbr("gsh", (.02, .012, .01), .15, coat=1.), B, loc=(q * .10, -.05, .045), scale=(.065, .13, .05), subdivisions=4)
            lathe("gd", [(.27, .34 * L["h"]), (.255, .40 * L["h"]), (.20, .60 * L["h"]), (.215, .80 * L["h"]), (.19, .92 * L["h"]), (.09, h)], cl, B, sy=.78, wave=.06, k=5)
            for q in (-1, 1):                                                            # the high collar of the time
                K.mesh("gco", [(q * .02, -.150, h - .10), (q * .15, -.10, h - .06), (q * .165, -.02, h + .10), (q * .05, -.135, h + .06)], [(0, 1, 2, 3)], cl, B).modifiers.new("t", "SOLIDIFY").thickness = .018
            for k in range(3):
                K.prim("uv_sphere", "gj", tr, B, loc=(0, -.115 - .012 * k, h - .02 - .045 * k), scale=(.075 - .012 * k, .045, .035), segments=28, ring_count=18)
            for k in range(3):
                K.prim("uv_sphere", "gb", K.pbr("gol", (1, .66, .22), .22, 1.), B, loc=(.045, -.165 - .012 * k, h - .24 - .09 * k), scale=(.015,) * 3, segments=16, ring_count=10)
        if kind == "poet":                                                                # a cape that thinks that it is a character too
            v, f, n, m = [], [], 30, 14
            for j in range(m + 1):
                q = j / m
                for i in range(n + 1):
                    a = PI * (-.10 + 1.20 * i / n)
                    r = lerp(.17, .46, q ** .8) * (1 + .10 * q * math.cos(i * 1.55))
                    v.append((r * math.cos(a), .02 + r * .8 * math.sin(a), lerp(h - .02, .10, q)))
            f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]
            self.cape = K.mesh("gca", v, f, K.pbr("cpe", (.02, .02, .05), .6, sss=.05, bump=.3, bscale=90), B)
            self.cape.modifiers.new("t", "SOLIDIFY").thickness = .015
        self.H = H = K.empty("ghd", (0, -.01, h + .02), B)
        K.prim("cylinder", "gn", sk, B, loc=(0, 0, h + .02), radius=.052, depth=.14, vertices=28)
        o = K.prim("ico_sphere", "gsk", sk, H, loc=(0, 0, .25), scale=(.225, .205, .245), subdivisions=6)
        for w in o.data.vertices:                                                         # cheeks and a chin
            c = w.co
            c.x *= 1 - .20 * max(0, -c.z - .35) + .05 * math.exp(-((c.z + .25) / .3) ** 2)
        for q in (-1, 1):
            K.prim("uv_sphere", "gea", sk, H, loc=(q * .222, .02, .235), scale=(.028, .045, .06), segments=24, ring_count=16)
            K.prim("uv_sphere", "gck", K.pbr("gck" + kind, (.95, .22, .16) if kind != "doctor" else (.62, .72, .66), .5, sss=.3), H, loc=(q * .128, -.158, .165), scale=(.040, .014, .026), segments=24, ring_count=14)
        self.nose = K.prim("uv_sphere", "gno", sk, H, loc=(0, -.215, .215), scale=(.030, .042, .034) if kind != "doctor" else (.028, .070, .040), segments=28, ring_count=18)
        if kind == "mary":
            K.prim("ico_sphere", "ink", K.pbr("ink", (.01, .012, .05), .15, coat=1.), H, loc=(.012, -.252, .222), scale=(.012, .006, .012), subdivisions=3)
        self.eyes = Z5.eyes(H, .062, .082, -.170, .275)
        self.lids = []
        for q in (-1, 1):
            u = K.prim("uv_sphere", "gli", sk, H, loc=(q * .082, -.170, .275), scale=(.068, .050, .074), segments=36, ring_count=24)
            K.keep(u, lambda c: c.z > .01)
            self.lids.append(u)
        self.brows = [K.tube("gbr", [(-.045, 0, 0), (0, -.012, .010), (.045, 0, 0)], .010, ha, K.empty("gbe", (q * .085, -.205, .375), H)).parent for q in (-1, 1)]
        self.mouth = K.prim("uv_sphere", "gmo", K.pbr("gmo", (.22, .01, .015), .4), H, loc=(0, -.186, .115), segments=36, ring_count=24)
        self.line = K.tube("gmi", [(-.050, .012, .010), (-.02, -.006, -.004), (.02, -.006, -.004), (.050, .012, .010)], .0065, K.pbr("gmk", (.35, .06, .05), .5), H)
        self.line.location = (0, -.196, .118)
        r = random.Random(5)
        if kind == "mary":
            for q in (-1, 1):                                                             # parted hair and curls
                for k in range(7):
                    a = lerp(.10, 1.35, k / 6)
                    K.tube("gha", [(q * .015, -.10 - .06 * math.cos(a), .485 - .01 * k), (q * (.10 + .02 * k), -.13 * math.cos(a) - .02, .44 - .015 * k), (q * .222, .02 + .10 * math.sin(a), .33 - .02 * k), (q * .17, .15 + .05 * math.sin(a), .28)], .042, ha, H, taper=(.7, 1, .9, .7))
                for k in range(3):
                    for j in range(6):
                        a = j * 1.15
                        K.prim("ico_sphere", "gcu", ha, H, loc=(q * (.232 + .012 * math.cos(a)), -.07 + .055 * k + .012 * math.sin(a), .27 - .032 * j), subdivisions=3, radius=.024)
            K.prim("ico_sphere", "gbk", ha, H, loc=(0, .06, .29), scale=(.225, .19, .22), subdivisions=5)
            K.prim("ico_sphere", "gbu", ha, H, loc=(0, .16, .47), scale=(.095, .095, .085), subdivisions=5)
            K.prim("torus", "gri", K.pbr("grb", (.75, .04, .08), .5, coat=.3), H, loc=(0, .135, .425), rot=(-.7, 0, 0), major_radius=.075, minor_radius=.014, major_segments=40)
        else:
            K.prim("ico_sphere", "gbk", ha, H, loc=(0, .035, .30), scale=(.232, .200, .222), subdivisions=5)
            n = 46 if kind == "poet" else 20
            for k in range(n):
                a, b = r.uniform(0, 2 * PI), r.uniform(.05, 1.15 if kind == "poet" else .7)
                p = Vector((.215 * math.sin(b) * math.cos(a), .02 + .19 * math.sin(b) * math.sin(a), .30 + .215 * math.cos(b)))
                if p.y < -.12 and p.z < .44:
                    continue
                if kind == "poet":
                    K.prim("ico_sphere", "gcu", ha, H, loc=p, subdivisions=3, radius=r.uniform(.045, .072))
                else:                                                                      # combed flat, very correct
                    K.tube("gcu", [(p.x, -.12, .49), (p.x * 1.15, .02, .535 - abs(p.x) * .4), (p.x * 1.3, .17, .42 - abs(p.x) * .4)], .030, ha, H, taper=(.6, 1, .8))
        if kind == "doctor":
            gl = K.pbr("gol", (1, .66, .22), .22, 1.)
            for q in (-1, 1):
                K.prim("torus", "gsp", gl, H, loc=(q * .082, -.235, .272), rot=(PI / 2, 0, 0), major_radius=.068, minor_radius=.0065, major_segments=48)
                K.tube("gst", [(q * .15, -.23, .275), (q * .215, -.10, .28), (q * .228, .02, .27)], .0055, gl, H)
            K.tube("gsb", [(-.014, -.24, .275), (0, -.25, .285), (.014, -.24, .275)], .0055, gl, H)
        self.arms = []
        z = h - .115
        for q in (-1, 1):
            up = K.tube("gau", [(0, 0, 0), (0, 0, -.5), (0, 0, -1)], .058, cl, None, taper=(1.15, 1, .9))
            fo = K.tube("gaf", [(0, 0, 0), (0, 0, -.5), (0, 0, -1)], .050, cl, None, taper=(1.05, 1, 1.05))
            cu = K.prim("torus", "gcf", tr, B, major_radius=.045, minor_radius=.018, major_segments=32)
            ha_ = K.empty("ghn", (0, 0, 0), B)
            K.prim("ico_sphere", "gpm", sk, ha_, scale=(.042, .026, .050), subdivisions=4)
            for k in range(4):
                K.tube("gfi", [(-.026 + .017 * k, 0, -.035), (-.030 + .020 * k, -.008, -.070), (-.028 + .019 * k, -.022, -.095 + .006 * abs(k - 1.5))], .0105, sk, ha_)
            K.tube("gfi", [(-.036 * q, -.008, -.005), (-.058 * q, -.022, -.030), (-.058 * q, -.034, -.055)], .0115, sk, ha_)
            for o in (up, fo):
                o.parent = B
            self.arms.append((q, Vector((q * (.165 if kind == "mary" else .185), 0, z)), up, fo, cu, ha_))
        self.quill = None
        if kind == "mary":
            Qe = self.quill = K.empty("gqu", (.0, -.035, -.055), self.arms[0][5])
            fe = K.pbr("gqf", (.97, .97, 1), .7, sss=.3)
            pts = [(0, 0, 0), (.02, .02, .10), (.05, .05, .22), (.10, .07, .34)]
            K.tube("gq0", pts, .004, fe, Qe)
            v = []
            for p, w in zip(pts[1:] + [(.14, .08, .40)], (.012, .034, .034, .002)):
                v += [(p[0] - w, p[1], p[2] + w * .3), (p[0], p[1] + .006, p[2]), (p[0] + w, p[1], p[2] - w * .3)]
            K.mesh("gq1", v, [(3 * j + i, 3 * j + i + 1, 3 * j + i + 4, 3 * j + i + 3) for j in range(3) for i in range(2)], fe, Qe)

    def hand(self, i, p, roll=0., tip=0.):
        """Hand i (0 = screen left) to p in the guest's own space: two bones, the elbow hangs down and back."""
        q, s, up, fo, cu, hn = self.arms[i]
        p = Vector(p)
        d = p - s
        L1, L2 = .27 * self.h, .25 * self.h
        r = min(d.length, (L1 + L2) * .995)
        p = s + d.normalized() * r
        x = (L1 ** 2 - L2 ** 2 + r * r) / (2 * r)
        y = math.sqrt(max(0., L1 ** 2 - x * x))
        n = Vector((q * .45, .55, -1.))
        dn = d.normalized()
        n = (n - dn * n.dot(dn)).normalized()
        e = s + dn * x + n * y
        for o, a, b in ((up, s, e), (fo, e, p)):
            o.location = a
            o.rotation_euler = (b - a).to_track_quat("-Z", "Y").to_euler()
            o.scale = (1, 1, (b - a).length)
        cu.location, cu.rotation_euler = p - (p - e).normalized() * .02, (p - e).to_track_quat("Z", "Y").to_euler()
        hn.location = p + (p - e).normalized() * .045
        hn.rotation_euler = (p - e).to_track_quat("-Z", "Y").to_euler()
        hn.rotation_euler.rotate_axis("Z", roll)
        hn.rotation_euler.rotate_axis("X", tip)

    def pose(self, t, look=(0, 0), wide=0., lids=.12, brow=0., mad=0., mouth=0., smile=.4, yaw=0., pitch=0., roll=0., lean=0., hop=0., turn=0., blink=9., hands=None):
        """hands = two points or None (they hang); mouth 0..1 opens; smile -1..1; brow -1 worried .. 1 raised."""
        b = math.sin(t * 1.9 + self.h * 9)
        self.B.location.z, self.B.rotation_euler = hop, (lean, .012 * math.sin(t * 1.1 + self.h * 5), turn)
        self.B.scale.z = 1 + .006 * b
        self.H.rotation_euler = (pitch, roll, yaw)
        Z5.look(self.eyes, look[0], look[1], .062, blink, wide)
        c = 1. if 0 <= blink < .16 else lids * (1 - .8 * wide)
        for o in self.lids:
            o.rotation_euler.x = lerp(-.95, .62, c)
        for q, o in zip((-1, 1), self.brows):
            o.location.z = .375 + .035 * brow + .02 * wide - .02 * mad
            o.rotation_euler.y = q * (-.35 * min(0, brow) * -1 + .45 * mad)
        self.mouth.scale = (.030 + .030 * mouth, .018, .001 + .062 * mouth)
        self.line.scale = (1, 1, 2.2 * smile if abs(smile) > .05 else .1)
        self.line.hide_render = mouth > .12
        for i, q in enumerate((-1, 1)):
            p = hands[i] if hands and hands[i] is not None else (q * (.27 if self.kind != "mary" else .30), -.06, self.arms[i][1].z - .44 * self.h + .006 * b)
            self.hand(i, p)


# ---------------------------------------------------------------- the house
def candle(loc=(0, 0, 0), h=.16, par=None, power=34):
    """Returns (root, flame, light)."""
    E = K.empty("can", loc, par)
    gd = K.pbr("gol", (1, .66, .22), .22, 1.)
    lathe("ca0", [(0, 0), (.075, 0), (.085, .012), (.070, .020), (.022, .026), (.020, .060), (.034, .070), (.030, .085), (.0, .085)], gd, E, n=48)
    wx = K.pbr("cwx", (.96, .88, .70), .35, sss=.5, emit=(1, .50, .15), es=.12)
    K.prim("cylinder", "ca1", wx, E, loc=(0, 0, .08 + h / 2), radius=.024, depth=h, vertices=32, bevel=.006)
    for k in range(4):
        a = k * 1.7
        K.tube("ca2", [(.022 * math.cos(a), .022 * math.sin(a), .08 + h - .005), (.027 * math.cos(a), .027 * math.sin(a), .08 + h * (.75 - .1 * k)), (.026 * math.cos(a), .026 * math.sin(a), .08 + h * (.62 - .12 * k))], .006, wx, E, taper=(1, .9, 1.4))
    F = K.empty("caf", (0, 0, .085 + h), E)
    fl = K.pbr("cfl", (1, .6, .2), .5, emit=(1, .42, .07), es=5.)
    lathe("ca3", [(0, 0), (.009, .008), (.0135, .024), (.010, .046), (.004, .066), (0, .078)], fl, F, n=24)
    L = K.light("POINT", (0, 0, .11), power, (1, .56, .22), .03, parent=F)
    return E, F, L


def flick(cn, t, k=1., wind=0.):
    """A living flame; k = how much of it there is."""
    E, F, L = cn
    n = .5 + .5 * K.fbm(t * 5.3, 1.7, .3, 3)
    F.scale = (k * (.92 + .15 * n) + 1e-4, k * (.92 + .15 * n) + 1e-4, k * (.85 + .35 * n) + 1e-4)
    F.rotation_euler = (.10 * math.sin(t * 7.1), .10 * math.sin(t * 5.7) + wind, 0)
    if "e0" not in L:
        L["e0"] = L.data.energy
    L.data.energy = L["e0"] * k * (.85 + .3 * n)


def window(par, loc, w=1.5, h=2.6):
    """Tall window with an arch; behind it the storm. Returns (glass group empty, the storm panel's material strength node)."""
    E = K.empty("win", loc, par)
    fr = K.pbr("wfr", (.88, .82, .70), .5, coat=.3, bump=.2, bscale=20)
    n = 24
    arch = [(-w / 2, 0), (-w / 2, h - w / 2)] + [(-w / 2 * math.cos(PI * i / n), h - w / 2 + w / 2 * math.sin(PI * i / n)) for i in range(1, n)] + [(w / 2, h - w / 2), (w / 2, 0)]
    K.tube("wf0", [(x, 0, z) for x, z in arch], .055, fr, E)
    K.prim("cube", "wf1", fr, E, loc=(0, -.10, -.04), scale=(w / 2 + .14, .16, .05), bevel=.02, size=2)
    for x in (-w / 6, w / 6):
        K.prim("cylinder", "wf2", fr, E, loc=(x, 0, h / 2 - .05), radius=.020, depth=h - .12, vertices=16)
    for z in (.62, 1.24, 1.86):
        K.prim("cylinder", "wf3", fr, E, loc=(0, 0, z), rot=(0, PI / 2, 0), radius=.020, depth=w, vertices=16)
    cu = K.pbr("wcu", (.36, .01, .03), .85, sss=.08, bump=.4, bscale=80)
    for q in (-1, 1):
        v, m, k = [], 12, 34
        for j in range(m + 1):
            z = lerp(h + .25, -.35, j / m)
            wd = lerp(.62, .30 + .32 * abs(j / m - .55) * 2, min(1, j / 5))
            for i in range(k + 1):
                u = i / k
                v.append((q * (w / 2 + .42 - wd * u), -.13 - .05 * math.cos(u * 22) * (.5 + .5 * j / m), z))
        K.mesh("wcu", v, [(j * (k + 1) + i, j * (k + 1) + i + 1, (j + 1) * (k + 1) + i + 1, (j + 1) * (k + 1) + i) for j in range(m) for i in range(k)], cu, E).modifiers.new("t", "SOLIDIFY").thickness = .01
    K.prim("cylinder", "wro", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, -.13, h + .26), rot=(0, PI / 2, 0), radius=.028, depth=w + 1.2, vertices=24)
    return E


class Rain:
    """Streaks of rain or sleet in a box."""

    def __init__(self, box, n=160, seed=2, L=.22, col=(.60, .75, 1)):
        r = random.Random(seed)
        m = K.pbr("rai", col, .1, emit=col, es=.55)
        p = K.prim("cylinder", "ra0", m, None, radius=.0045, depth=1., vertices=6)
        p.hide_render = True
        self.b, self.O = box, []
        for _ in range(n):
            o = bpy.data.objects.new("ra", p.data)
            bpy.context.scene.collection.objects.link(o)
            o.scale.z = L * r.uniform(.6, 1.3)
            self.O.append((o, r.uniform(*box[0]), r.uniform(*box[1]), r.uniform(0, 1), r.uniform(.8, 1.2)))

    def move(self, t, v=7., wind=1.6):
        z0, z1 = self.b[2]
        H = z1 - z0
        for o, x, y, p, s in self.O:
            q = (t * v * s / H + p) % 1
            o.location = (x + wind * (.5 - q) * H / 4, y, z1 - q * H)
            o.rotation_euler.y = math.atan(wind / 4)


def zap(t, times):
    """0..1 light of a lightning that strikes at the given times: two quick blinks and a tail."""
    k = 0.
    for s in times:
        a = t - s
        if a >= 0:
            k = max(k, math.exp(-a * 16), .85 * math.exp(-(a - .13) * 9) if a > .13 else 0)
    return k


class Hall:
    """The room of the ghost stories: panelled walls, a fire on the left, the tall window in the middle, books on the right."""

    def __init__(self, seed=1, fire=True, rain=True):
        K.world((.010, .016, .040), 1)
        R = self.R = K.empty("hal")
        wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
        wl = K.pbr("hwl", (.035, .13, .115), .85, bump=.3, bscale=30, col2=(.05, .17, .14), cscale=5)
        fl = K.pbr("hfl", (.20, .085, .035), .28, coat=.6, bump=.25, bscale=4, col2=(.13, .05, .022), cscale=1.5)
        for i in range(32):
            K.prim("cube", "hf", fl, R, loc=(-9.3 + .6 * i, .2, -.02), scale=(.296, 4.6, .02), bevel=.006, size=2)
        y = 2.9
        for x0, x1 in ((-9.6, -.80), (.80, 9.6)):
            K.prim("cube", "hw", wl, R, loc=((x0 + x1) / 2, y + .1, 2.3), scale=((x1 - x0) / 2, .1, 2.4), size=2)
        K.prim("cube", "hw", wl, R, loc=(0, y + .1, .30), scale=(.82, .1, .42), size=2)
        K.prim("cube", "hw", wl, R, loc=(0, y + .1, 4.05), scale=(.82, .1, .65), size=2)
        for x in [-9.38 + .78 * i for i in range(25)]:
            if abs(x) > .9:
                K.prim("cube", "hp", wd, R, loc=(x, y - .03, .52), scale=(.33, .03, .42), bevel=.03, size=2)
                K.prim("cube", "hp", wd, R, loc=(x, y - .07, .52), scale=(.24, .02, .32), bevel=.02, size=2)
        K.prim("cube", "hr", wd, R, loc=(0, y - .06, 1.02), scale=(9.6, .07, .045), bevel=.015, size=2)
        K.prim("cube", "hr", wd, R, loc=(0, y - .06, 4.2), scale=(9.6, .12, .09), bevel=.03, size=2)
        self.win = window(R, (0, y - .04, .86), 1.55, 2.75)
        # the storm: a lake, mountains, clouds that light up
        self.sky = K.pbr("hsk", (.02, .03, .06), .9, emit=(.10, .17, .34), es=.32, col2=(.05, .07, .13), cscale=.8)
        K.prim("plane", "hs", self.sky, R, loc=(0, 13, 4), rot=(PI / 2, 0, 0), size=26)
        mt = K.pbr("hmt", (.015, .022, .045), .9)
        v = [(x, 11.5, .8 + 1.9 * max(0, K.fbm(x * .35 + seed, 2.2, 0, 5) + .45)) for x in np.linspace(-9, 9, 120)]
        K.mesh("hm", v + [(x, 11.5, -2) for x, _, _ in v], [(i, i + 1, 121 + i, 120 + i) for i in range(119)], mt, R, smooth=False)
        W = K.terrain("hl", K.pbr("hlk", (.01, .025, .05), .08, coat=1., bump=1., bscale=3), (18, 8), 90, lambda x, y_: .06 * K.fbm(x * 1.4, y_ * 1.4, 1, 3))
        W.location = (0, 7.6, -.1)
        self.zl = K.light("AREA", (0, 5.0, 4.2), 0, (.62, .78, 1), 1.4, (0, 0, .8))
        self.zi = K.light("AREA", (1.2, -4.2, 3.6), 0, (.62, .78, 1), 1.6, (0, 1, 1))
        self.moon = K.light("AREA", (.5, 5.2, 4.4), 95, (.38, .55, 1), 1.0, (0, 0, .6))
        self.rain = Rain(((-2.6, 2.6), (3.3, 4.6), (.2, 4.6)), 150, seed) if rain else None
        self.fire = None
        if fire:
            st = K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2)
            F = K.empty("hfi", (-2.75, y - .12, 0), R)
            for q in (-1, 1):
                K.prim("cube", "h0", st, F, loc=(q * .78, -.12, .62), scale=(.17, .26, .62), bevel=.03, size=2)
            K.prim("cube", "h1", st, F, loc=(0, -.15, 1.32), scale=(1.08, .34, .09), bevel=.03, size=2)
            K.prim("cube", "h2", st, F, loc=(0, -.02, 2.5), scale=(.80, .16, 1.1), bevel=.04, size=2)
            K.prim("cube", "h3", K.pbr("hsoot", (.012, .010, .010), .95), F, loc=(0, .02, .62), scale=(.62, .02, .62), size=2)
            lg = K.pbr("hlg", (.10, .04, .02), .9, bump=1., bscale=14, emit=(1, .06, .003), es=.25)
            for p, a in (((-.18, -.16, .10), .3), ((.18, -.20, .10), -.35), ((0, -.14, .22), .05)):
                K.prim("cylinder", "h4", lg, F, loc=p, rot=(0, PI / 2 + .1 * a, a), radius=.075, depth=.72, vertices=24, bevel=.01)
            self.fire = []
            r = random.Random(4)
            ms = [K.pbr("hf%d" % i, (1, .4, .1), .6, emit=c, es=e) for i, (c, e) in enumerate((((1, .040, .002), 1.1), ((1, .13, .010), 1.6), ((1, .34, .05), 2.4)))]
            for i in range(15):
                k = i % 3
                o = lathe("h5", [(0, 0), (.075, .05), (.095, .14), (.055, .30), (.02, .42), (0, .50)], ms[k], F, n=20)
                self.fire.append((o, r.uniform(-.34, .34), -.20 - .05 * k, r.uniform(0, 9), (1.05, .78, .5)[k] * r.uniform(.8, 1.2)))
            self.fl = K.light("AREA", (-2.75, y - .75, .45), 130, (1, .40, .12), .7, (-1.2, 0, .8))
        bk = random.Random(seed + 7)
        for j in range(4):                                                                 # books
            z = 1.35 + .62 * j
            K.prim("cube", "hb", wd, R, loc=(3.0, y - .20, z - .03), scale=(1.25, .20, .025), bevel=.008, size=2)
            x = 1.85
            while x < 4.15:
                w, h = bk.uniform(.035, .075), bk.uniform(.34, .50)
                c = bk.choice(((.40, .03, .03), (.03, .16, .22), (.42, .24, .05), (.05, .14, .07), (.30, .10, .03), (.55, .48, .36)))
                K.prim("cube", "hk", K.pbr("bk%d" % int(c[0] * 99), c, .6, coat=.2), R, loc=(x + w / 2, y - .24, z + h / 2), rot=(0, bk.uniform(-.05, .05), 0), scale=(w * .47, .14, h / 2), bevel=.006, size=2)
                x += w + (.18 if bk.random() < .08 else .004)
        self.zaps = []

    def move(self, t, zaps=(), fire=1.):
        k = zap(t, zaps)
        self.zl.data.energy = 2600 * k
        self.zi.data.energy = 420 * k
        n = self.sky.node_tree.nodes.get("Principled BSDF")
        n.inputs["Emission Strength"].default_value = .32 + 3.2 * k
        if self.rain:
            self.rain.move(t)
        if self.fire:
            f = .5 + .5 * K.fbm(t * 4.1, .4, .9, 3)
            self.fl.data.energy = 130 * fire * (.8 + .5 * f)
            for o, x, y, p, s in self.fire:
                a = .5 + .5 * K.fbm(t * 3.3 + p, p, 0, 3)
                o.location = (x + .03 * math.sin(t * 5 + p), y, .14)
                o.scale = (s * (.9 + .3 * a) * fire + 1e-4,) * 2 + (s * (.65 + .95 * a) * fire + 1e-4,)
                o.rotation_euler = (.08 * math.sin(t * 4 + p), .16 * math.sin(t * 6.3 + p * 2), 0)
        return k


def armchair(loc, rot=0., col=(.30, .03, .05), s=1.):
    E = K.empty("arm", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    ve = K.pbr("ach%d" % int(col[0] * 99), col, .8, sss=.1, bump=.35, bscale=60)
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    K.prim("cube", "a0", ve, E, loc=(0, 0, .34), scale=(.36, .34, .10), bevel=.07, size=2)
    K.prim("cube", "a1", ve, E, loc=(0, .32, .82), rot=(-.12, 0, 0), scale=(.38, .09, .46), bevel=.08, size=2)
    for q in (-1, 1):
        K.prim("cube", "a2", ve, E, loc=(q * .40, .02, .48), scale=(.075, .33, .17), bevel=.06, size=2)
        for y in (-.27, .27):
            K.prim("cone", "a3", wd, E, loc=(q * .32, y, .12), rot=(PI, 0, 0), radius1=.038, radius2=.020, depth=.24, vertices=20)
    r = random.Random(1)
    for x in (-.2, 0, .2):
        for z in (.66, .88, 1.08):
            K.prim("uv_sphere", "a4", ve, E, loc=(x, .235 + .12 * (z - .6), z), scale=(.018, .012, .018), segments=16, ring_count=10)
    return E


def desk(loc=(0, 0, 0), rot=0.):
    E = K.empty("dsk", loc)
    E.rotation_euler.z = rot
    wd = K.pbr("hwd", (.16, .055, .025), .4, coat=.4, bump=.5, bscale=5, col2=(.09, .028, .014), cscale=2)
    K.prim("cube", "d0", wd, E, loc=(0, 0, .70), scale=(.62, .36, .025), bevel=.015, size=2)
    for x in (-.54, .54):
        for y in (-.28, .28):
            lathe("d1", [(.020, 0), (.032, .05), (.022, .12), (.036, .35), (.026, .52), (.042, .60), (.042, .68)], wd, E, n=24).location = (x, y, 0)
    pp = K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30)
    r = random.Random(3)
    for k in range(6):
        K.prim("cube", "d2", pp, E, loc=(-.02 + r.uniform(-.03, .03), -.08 + r.uniform(-.02, .02), .728 + .0022 * k), rot=(0, 0, r.uniform(-.12, .12)), scale=(.125, .165, .001), size=2)
    ik = K.pbr("dik", (.01, .015, .05), .08, coat=1.)
    lathe("d3", [(0, 0), (.040, 0), (.046, .02), (.040, .045), (.020, .055), (.024, .070), (.018, .070), (.012, .055), (0, .054)], ik, E, n=32).location = (.27, .06, .726)
    return E


# ---------------------------------------------------------------- winter in June
def snowfield(seed=1., size=(60, 60), n=170, flat=4., amp=1.):
    m = K.pbr("snf", (.86, .91, .98), .75, sss=.3, bump=.35, bscale=10, col2=(.78, .85, .96), cscale=1.2)

    def h(x, y):
        d = math.hypot(x, y)
        return amp * ((.55 * K.fbm(x * .16 + seed, y * .16, 1, 4) + .4) * ease(seg(d, flat, flat + 9)) + .035 * K.fbm(x * .9, y * .9, 2, 4))
    return K.terrain("snw", m, size, n, h), h


def sunflower(loc, s=1., hat=True, rot=0.):
    """Two metres of summer in a woolly hat. Returns (root, head empty, hat empty, eyes)."""
    E = K.empty("sfl", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    g = K.pbr("sfg", (.10, .34, .05), .5, sss=.25, bump=.3, bscale=30)
    K.tube("s0", [(0, 0, 0), (.03, 0, .5), (-.02, .02, 1.), (0, 0, 1.45)], .035, g, E, taper=(1.2, 1, .9, .8))
    import court as Q
    for q, z in ((-1, .55), (1, .85)):
        v, f = Q.leaf("sl", L=.46, W=.17, n=12, bend=.7, fold=.2)
        o = K.mesh("s1", v, f, g, E, loc=(0, 0, z))
        o.rotation_euler = (.35, 0, q * PI / 2)
    H = K.empty("sfh", (0, -.03, 1.52), E)
    ye = K.pbr("sfy", (1, .52, .015), .45, sss=.3, col2=(1, .36, .01), cscale=5)
    for ring, n, L, y in ((0, 20, .34, 0), (1, 18, .29, -.018)):
        for k in range(n):
            a = 2 * PI * (k + .5 * ring) / n
            v, f = Q.leaf("sp", L=L, W=.075, n=8, bend=.25, fold=.12)
            P = K.empty("spe", (.17 * math.cos(a), y, .17 * math.sin(a)), H)
            P.rotation_euler = (0, -a + PI / 2, 0)
            o = K.mesh("s2", v, f, ye, P)
            o.rotation_euler = (-PI / 2, 0, 0)
    K.prim("uv_sphere", "s3", K.pbr("sfb", (.13, .045, .015), .8, bump=1., bscale=38, kind="voronoi", col2=(.24, .10, .03), cscale=9), H, scale=(.215, .07, .215), segments=60, ring_count=40)
    e = Z5.eyes(H, .055, .075, -.058, .045)
    hatE = None
    if hat:
        hatE = K.empty("sha", (0, .01, .16), H)
        wo = K.pbr("wol", (.80, .05, .07), .9, bump=1., bscale=26, sss=.15)
        wt = K.pbr("wot", (.95, .93, .88), .9, bump=1., bscale=26, sss=.2)
        lathe("s4", [(.235, 0), (.240, .05), (.225, .14), (.16, .24), (.06, .29), (0, .30)], wo, hatE, n=60, sy=.75)
        K.prim("torus", "s5", wt, hatE, loc=(0, 0, .02), scale=(1, .77, 1.3), major_radius=.232, minor_radius=.036, major_segments=60)
        o = K.prim("ico_sphere", "s6", wt, hatE, loc=(0, 0, .33), subdivisions=5, radius=.075)
        for w in o.data.vertices:
            w.co *= 1 + .30 * K.fbm(w.co.x * 40, w.co.y * 40, w.co.z * 40, 2)
    return E, H, hatE, e


def bobble(par, loc, r=.235, col=(.80, .05, .07), name="", sy=.95, tilt=0.):
    """A knitted hat with a ball on top."""
    E = K.empty("bbl", loc, par)
    E.rotation_euler.y = tilt
    k = r / .235
    wo = K.pbr("wol" + name, col, .9, bump=1., bscale=26, sss=.15)
    wt = K.pbr("wot", (.95, .93, .88), .9, bump=1., bscale=26, sss=.2)
    lathe("s4", [(.235 * k, 0), (.240 * k, .05 * k), (.225 * k, .14 * k), (.16 * k, .24 * k), (.06 * k, .29 * k), (0, .30 * k)], wo, E, n=60, sy=sy)
    K.prim("torus", "s5", wt, E, loc=(0, 0, .02 * k), scale=(1, sy, 1.3), major_radius=.232 * k, minor_radius=.036 * k, major_segments=60)
    o = K.prim("ico_sphere", "s6", wt, E, loc=(0, 0, .33 * k), subdivisions=5, radius=.075 * k)
    for w in o.data.vertices:
        w.co *= 1 + .30 * K.fbm(w.co.x * 40, w.co.y * 40, w.co.z * 40, 2)
    return E


def scarf(par, z=1.40, r=.115, col=(.95, .42, .02), name="z", s=1.):
    """Two turns of wool and an end that likes the wind. Returns the loose end (rotate it)."""
    m = K.pbr("scf" + name, col, .9, bump=1., bscale=30, sss=.12, col2=tuple(.45 * c for c in col), cscale=9)
    for k in (0, 1):
        K.prim("torus", "sc0", m, par, loc=(0, -.005, z + .040 * k), rot=(.10 - .16 * k, .06 * (1 - 2 * k), 0), scale=(1, .92, 1), major_radius=r - .008 * k, minor_radius=.034, major_segments=48)
    E = K.empty("sce", (.07 * s, -r * .85, z + .01), par)
    v, f, n = [], [], 16
    for i in range(n + 1):
        q = i / n
        for x in (-.045, 0, .045):
            v.append((x + .02 * math.sin(q * 6), -.025 - .018 * math.sin(q * 7), -.42 * q))
    f = [(3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3) for i in range(n) for j in range(2)]
    K.mesh("sc1", v, f, m, E).modifiers.new("t", "SOLIDIFY").thickness = .018
    return E


def ziad(loc=(0, 0, 0), rot=0., wool=True):
    """Ziad of film 5: a scarf against the summer. Returns (z, scarf end)."""
    import court as Q
    z = Q.ziad(loc, rot)
    A = K.empty("zsc", loc)
    A.rotation_euler.z = rot
    return z, (scarf(A) if wool else None), A


def burghi(hat=True):
    b = C.robot()
    if hat:
        bobble(bpy.data.objects["b_head"], (0, .02, .25), .285, (.03, .22, .55), "b", .95, .06)
    return b


def grey(k=0.):
    """The sky of that June: white, tired, a little yellow; k 1 = storm."""
    import court as Q
    m = lambda a, b: tuple(lerp(p, q, k) for p, q in zip(a, b))
    return Q.dusk(top=m((.14, .20, .30), (.012, .018, .040)), mid=m((.42, .47, .54), (.05, .07, .12)), low=m((.80, .70, .56), (.16, .19, .25)), sun=None, k=.95)


def snowlight(k=1., tgt=(0, 0, 1.)):
    return [K.light("AREA", (-3, -4.2, 4.4), 480 * k, (.90, .95, 1), 2.8, tgt), K.light("AREA", (3.2, -3.4, 2.2), 190 * k, (1, .74, .50), 1.8, tgt), K.light("AREA", (.5, 4, 3.4), 240 * k, (.62, .78, 1), 2.2, tgt)]


def digits(txt, mat, size=1., depth=.12, bevel=.03, par=None, loc=(0, 0, 0)):
    """Solid letters or digits that stand up and face -y."""
    import os
    F = next(p for p in (os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "howpuzzle", "fonts", "Lalezar-Regular.ttf"), "/tmp/wt/l6/fisabil/howpuzzle/fonts/Lalezar-Regular.ttf") if os.path.exists(p))
    c = bpy.data.curves.new("dgt", "FONT")
    c.font = bpy.data.fonts.load(F, check_existing=True)
    c.body, c.size, c.extrude, c.bevel_depth, c.bevel_resolution, c.align_x = txt, size, depth, bevel, 4, "CENTER"
    o = bpy.data.objects.new("dgt", c)
    bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(mat)
    o.parent, o.location, o.rotation_euler = par, loc, (PI / 2, 0, 0)
    return o


def pines(n=26, seed=1, r0=5., r1=16., back=True, fog=.0):
    """Snowy firs around the scene (never in front of the camera)."""
    pn = K.pbr("pin", lerp3((.02, .13, .09), (.34, .42, .50), fog), .75, bump=.8, bscale=12)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    tk = K.pbr("ptk", (.13, .06, .03), .9, bump=.8, bscale=14)
    r = random.Random(seed)
    for i in range(n):
        a = r.uniform(.12, PI - .12) if back else r.uniform(0, 2 * PI)
        d = lerp(r0, r1, r.random() ** 1.3)
        x, y, s = d * math.cos(a), d * math.sin(a), r.uniform(.9, 1.9)
        K.prim("cylinder", "pt", tk, None, loc=(x, y, .15 * s), radius=.06 * s, depth=.6 * s, vertices=16)
        for j in range(4):
            w = s * (.62 - .125 * j)
            z = s * (.42 + .36 * j)
            for nm, m, k, up in (("pn", pn, 1., 0), ("ps", sn, .80, .10 * s)):
                o = K.prim("cone", nm, m, None, loc=(x, y, z + up), rot=(0, 0, r.uniform(0, 6)), radius1=w * k, radius2=.03 * s, depth=s * .52 * k, vertices=30)
                for v in o.data.vertices:
                    if v.co.z < 0:
                        v.co.z -= .07 * s * (1 + math.sin(9 * math.atan2(v.co.y, v.co.x)))


def lerp3(a, b, k):
    return tuple(lerp(p, q, k) for p, q in zip(a, b))


def farm(loc=(0, 0, 0), s=1., rot=0., lit=True):
    """A small house up to its knees in snow, with one warm window."""
    E = K.empty("frm", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    wl = K.pbr("fwl", (.36, .10, .06), .8, bump=.5, bscale=9)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    K.prim("cube", "f0", wl, E, loc=(0, 0, .55), scale=(.9, .65, .55), bevel=.02, size=2)
    K.mesh("f1", [(-.9, -.65, 1.1), (-.9, .65, 1.1), (-.9, 0, 1.75), (.9, -.65, 1.1), (.9, .65, 1.1), (.9, 0, 1.75)], [(0, 1, 2), (5, 4, 3)], wl, E, smooth=False)
    for q in (-1, 1):
        K.prim("cube", "f2", sn, E, loc=(0, q * .38, 1.46), rot=(q * -.785, 0, 0), scale=(1.05, .56, .075), bevel=.07, size=2)
    K.prim("cube", "f3", K.pbr("chm", (.35, .14, .10), .9, bump=.6, bscale=12), E, loc=(.5, .1, 1.85), scale=(.11, .11, .30), size=2)
    K.prim("cube", "f4", sn, E, loc=(.5, .1, 2.17), scale=(.14, .14, .05), bevel=.04, size=2)
    wi = K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2 if lit else .05)
    for x in (-.48, .48):
        K.prim("cube", "f5", wi, E, loc=(x, -.655, .66), scale=(.14, .012, .17), size=2)
        K.prim("cube", "f6", K.pbr("wfr", (.88, .82, .70), .5, coat=.3, bump=.2, bscale=20), E, loc=(x, -.67, .66), scale=(.012, .012, .17), size=2)
    K.prim("cube", "f7", K.pbr("fdo", (.10, .20, .22), .6, coat=.2), E, loc=(0, -.655, .40), scale=(.17, .015, .36), bevel=.01, size=2)
    return E
