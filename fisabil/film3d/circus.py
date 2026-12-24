"""The kit of film 46 «دب خرج إلى الفضاء بلا بدلة»: the big top of ringmaster Burghi and his star Dabdoub, a tardigrade: eight legs, claws, a snout, and a barrel when he is dry.

Look: coral and cream canvas, petrol velvet, amber bulbs, honey bear; moss green for his home, black and gold for orbit. No pink, no light blue.
"""
import math
import random

try:
    import bpy
    import bronze as Z                                                                               # noqa: F401
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import strata as S0
    import taiga as A
    import villa as V
    from mathutils import Vector
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, ring
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    A.SKY.update({
        "tent46": ((.095, .060, .032), [(0, (.030, .020, .012)), (.3, (.30, .13, .040)), (.6, (.12, .055, .022)), (1, (.040, .024, .012))], (-3, -4, 7), 1.5, (1, .80, .50)),
        "moss46": ((.085, .115, .040), [(0, (.030, .060, .014)), (.27, (.55, .62, .16)), (.5, (.22, .40, .085)), (1, (.050, .13, .035))], (4, -4, 7), 2.4, (1, .94, .60)),
        "dry46": ((.125, .095, .045), [(0, (.10, .060, .020)), (.27, (.95, .66, .24)), (.5, (.62, .44, .16)), (1, (.26, .18, .070))], (4, -4, 7), 2.9, (1, .84, .50)),
        "cold46": ((.090, .105, .078), [(0, (.040, .070, .054)), (.27, (.55, .62, .42)), (.5, (.26, .38, .27)), (1, (.080, .15, .115))], (4, -4, 7), 2.0, (.98, .98, .78)),
        "orb46": ((.030, .032, .028), [(0, (.004, .006, .008)), (1, (.004, .006, .008))], (6, -4, 5), 3.2, (1, .90, .68)),
        "eve46": ((.095, .070, .038), [(0, (.060, .040, .016)), (.27, (.92, .50, .14)), (.5, (.36, .30, .13)), (1, (.060, .085, .055))], (-4, -4, 6), 2.0, (1, .78, .44))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- stuff
def HONEY():
    return K.pbr("o_hon", (.52, .27, .075), .42, sss=.35, bump=.35, bscale=16, coat=.25, col2=(.66, .39, .13), cscale=3.)


def HON2():
    return K.pbr("o_hn2", (.70, .47, .20), .45, sss=.35, bump=.3, bscale=16)


def SAND():
    return K.pbr("o_snd", (.56, .36, .145), .95, bump=1.0, bscale=26, col2=(.46, .28, .105), cscale=2.)


def GLASS(a=.16):
    return K.pbr("o_gls%.2f" % a, (.80, .86, .66), .03, coat=1., alpha=a)


def DROP():
    return K.pbr("o_drp", (.36, .56, .36), .02, coat=1., alpha=.18)


def GREEN(n=0):
    return K.pbr("o_grn%d" % (n % 3), ((.10, .24, .030), (.18, .33, .045), (.065, .165, .030))[n % 3], .5, sss=.35, coat=.35, bump=.3, bscale=12)


def GOLDF():
    return K.pbr("i_gld2", (.80, .48, .10), .22, metal=.85, bump=1.6, bscale=14)


# ---------------------------------------------------------------- the star
class Dab:
    """Dabdoub the water bear, 1.25 long, looks to -y. put(t, loc, yaw, walk=, look=, wide=, blink=, brow=, tun=0..1, up=0..1 (stands up like a dancing bear), wave=, s=, jaw=)."""

    def __init__(self, bow=True, hat_=False, kid=False, m=None, par=None):
        self.E = E = K.empty("dab", (0, 0, 0), par)
        self.B = B = K.empty("dbb", (0, 0, 0), E)
        self.m = m or HONEY()
        self.n, self.k = 34, 40
        self.mesh = K.mesh("dbm", np.zeros((self.n * self.k, 3)), OK.grid(self.n, self.k), self.m, B)
        self.L = []
        for j in range(4):
            for q in (-1, 1):
                J = K.empty("dbl", (0, 0, 0), B)
                ball(self.m, J, (0, 0, -.09), (.088, .082, .125))
                ball(HON2(), J, (0, -.012, -.205), (.066, .068, .045))
                for i in range(3):
                    K.prim("cone", "dbc", LEATHER(), J, loc=((i - 1) * .040, -.062, -.222), rot=(1.9, 0, (i - 1) * .35), radius1=.013, radius2=.002, depth=.060, vertices=8)
                self.L.append((j, q, J))
        self.H = H = K.empty("dbh", (0, 0, 0), B)                                        # his head: front of the barrel
        ball(self.m, H, (0, 0, 0), (.235, .20, .215))
        sn = V.lathe("dbs", [(.125, 0), (.118, .06), (.098, .12), (.104, .15), (.080, .165), (.055, .150), (0, .135)], HON2(), H, n=40)
        sn.rotation_euler, sn.location = (PI / 2, 0, 0), (0, -.145, -.055)
        self.J = ball(K.pbr("o_mth", (.10, .025, .012), .5), H, (0, -.296, -.055), (.050, .012, .050))
        self.ey = Eyes(H, (0, -.175, .115), 1.05, gap=.092)
        for q in (-1, 1):                                                                 # round little ears: a bear for the circus
            ball(self.m, H, (q * .165, .02, .185), (.062, .035, .062))
            ball(HON2(), H, (q * .165, -.010, .185), (.036, .020, .036))
        self.bw = K.empty("dbw", (0, -.13, -.215), H)
        if bow:
            for q in (-1, 1):
                ball(S0.TOM(), self.bw, (q * .075, 0, 0), (.070, .030, .046), (0, q * .2, 0))
            ball(CREAM(), self.bw, (0, -.02, 0), (.026, .022, .026))
        if hat_:
            h = K.empty("dht", (.03, .0, .205), H)
            h.rotation_euler = (-.10, .16, 0)
            tophat(h, .42)
        if kid:
            K.prim("cone", "cap", MUST(), H, loc=(0, .02, .29), rot=(-.1, .2, 0), radius1=.10, radius2=.012, depth=.20, vertices=24)
            ball(CREAM(), H, (.02, .03, .40), .032)

    def put(self, t, loc=(0, 0, 0), yaw=0., walk=0., look=(0, 0), wide=1., blink=9., brow=.3, tun=0., up=0., wave=0., s=1., jaw=0., nod=0., tilt=0., rot=None, turn=0.):
        E = self.E
        E.location, E.scale = loc, (s,) * 3
        E.rotation_euler = rot or (0, 0, yaw)
        k = max(0., min(1., tun))
        n, K_ = self.n, self.k
        f = np.linspace(0, 1, K_)
        a = np.linspace(0, 2 * PI, n)
        ln = 1.02 - .42 * k                                                               # dry: half as long
        env = np.sin(PI * np.clip(f, .0, 1.)) ** (.42 - .12 * k)
        seg_ = 1 + (.045 + .02 * k) * np.cos(2 * PI * 4 * (f + .02 * math.sin(2 * t) * (1 - k)))
        r = (.262 - .035 * k) * env * seg_ * (1 + .015 * math.sin(2.3 * t) * (1 - k))
        y = -.40 * (1 - .30 * k) + ln * f - .02
        w = 1 + k * .050 * np.cos(9 * a)                                                  # wrinkles
        sw = .05 * math.sin(6 * t) * walk
        z = .355 - .10 * k
        V_ = [np.stack([r[i] * w * np.cos(a) + sw * math.sin(3 * f[i]), 0 * a + y[i], z + r[i] * w * np.sin(a) * .96], -1) for i in range(K_)]
        A.put(self.mesh, np.concatenate(V_))
        self.B.rotation_euler = (-1.02 * up, 0, 0)
        self.B.location = (0, .10 * up, .26 * up)
        g = 1 - .80 * k
        for j, q, J in self.L:
            ph = 5.5 * t + PI * ((j + (q > 0)) % 2) + .5 * j
            st = math.sin(ph) * walk
            y0 = -.24 + .245 * j
            y0 = y0 * (1 - .35 * k) - .03 * k
            lift = .045 * max(0, math.cos(ph)) * walk
            J.location = (q * (.195 - .06 * k), y0, .275 + lift + .03 * k)
            J.rotation_euler = (.42 * st, -q * (.30 - .1 * k), 0)
            J.scale = (g, g, g)
            if up > 0:                                                                    # paws in the air
                fr = max(0, 2 - j) / 2 if j < 2 else 0
                J.rotation_euler = (.42 * st + up * (-.9 * fr + (.95 if j == 3 else .1)), -q * (.30 + .75 * fr * up + (.55 * math.sin(9 * t) if q > 0 and j == 0 else .15 * math.sin(4 * t + j)) * wave * fr), 0)
        H = self.H
        H.location = (.03 * sw, -.47 + .20 * k, .40 - .09 * k)
        H.rotation_euler = (nod + 1.36 * up, tilt, turn)
        H.scale = (1 - .55 * k, 1 - .55 * k, 1 - .62 * k)
        self.J.scale = (.050, .012, .016 + .050 * jaw)
        self.ey.put(look=look, wide=wide * (1 - .75 * k), blink=blink if k < .55 else 0., brow=.35 * brow)
        for q in self.ey.o:                                                              # his brows sit on his eyes
            q[5].location.z -= .030
            q[5].location.y -= .022
        self.bw.scale = (max(.001, 1 - k),) * 3


def tophat(par, s=1., loc=(0, 0, 0)):
    h = K.empty("tph", loc, par)
    h.scale = (s,) * 3
    V.lathe("tph", [(.40, .03), (.42, .015), (.36, -.005), (.265, .0), (.255, .06), (.245, .30), (.275, .46), (.262, .478), (0, .47)], PETR(), h, n=80)
    V.lathe("tph", [(.262, .012), (.270, .018), (.262, .085), (.255, .088)], S0.TOM(), h, n=80)
    return h


# ---------------------------------------------------------------- people
def master(hat_=True):
    """Burghi the ringmaster: a tall hat, coral lapels, a great bow tie."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat_:
        h = K.empty("mht", (0, .05, .305), H_)
        h.rotation_euler = (-.12, .10, 0)
        tophat(h)
    n, k = 50, 8
    a, f = np.meshgrid(np.linspace(-PI + .42, PI - .42, n), np.linspace(0, 1, k))
    r = .175 + .125 * f
    K.mesh("col", np.stack([r * np.sin(a), r * np.cos(a), .375 + .085 * f * (1 - f * .6)], -1).reshape(-1, 3), OK.grid(n, k), S0.TOM(), B).modifiers.new("s", "SOLIDIFY").thickness = .02
    for q in (-1, 1):
        ball(MUST(), B, (q * .085, -.215, .400), (.080, .034, .055), (0, q * .15, 0))
        for i in range(2):
            ball(O.BRASS(), B, (q * .10, -.262 + .012 * i, .245 - .075 * i), .017)
    ball(CREAM(), B, (0, -.236, .400), (.028, .024, .030))
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad behind the scenes: a petrol jumper, brown trousers, an amber scarf."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.030, .165, .145), (.020, .120, .105)), ("z_o25", (.120, .072, .036), (.085, .050, .024)), ("v_scf", (.76, .46, .10), (.60, .34, .06))))
    return z


class Public:
    """The people on the benches: round heads, hats, big eyes. put(t, joy=0..1.5, o=0..1 mouths open)."""

    def __init__(self, n=54, y=7.2, rows=4, x=5.2, seed=1, z0=.35, lens=False):
        r = random.Random(seed)
        sk = [K.pbr("o_sk%d" % i, c, .55, sss=.25) for i, c in enumerate(((.60, .34, .17), (.42, .21, .095), (.72, .47, .27), (.27, .13, .060)))]
        for j in range(rows):
            hb(O.WOOD(j % 3), None, (0, y + .62 * j - .12, z0 + .36 * j - .06), (x + .5, .30, .035), bevel=.01)
            hb(PETR(), None, (0, y + .62 * j - .42, z0 + .36 * j - .24), (x + .5, .02, .17), bevel=0)
        self.o = []
        for i in range(n):
            j = i % rows
            m = i // rows
            nn = math.ceil(n / rows)
            E = K.empty("pub", (0, 0, 0))
            c = (S0.TOM(), CREAM(), PETR(), MUST(), LEATHER())[r.randrange(5)]
            V.lathe("pub", [(.17, 0), (.175, .10), (.12, .26), (.05, .31), (0, .31)], c, E, n=20)
            H = K.empty("puh", (0, 0, .42), E)
            ball(sk[r.randrange(4)], H, (0, 0, 0), (.145, .135, .150))
            for q in (-1, 1):
                ball(CREAM(), H, (q * .052, -.110, .030), (.040, .026, .048))
                ball(INK(), H, (q * .050, -.134, .028), (.017, .009, .021))
            k = r.randrange(4)
            hm = (LEATHER(), INK(), S0.TOM(), MUST())[r.randrange(4)]
            if k == 0:
                V.lathe("pht", [(.20, .0), (.15, .0), (.14, .12), (0, .13)], hm, H, n=20).location = (0, .01, .09)
            elif k == 1:
                ball(hm, H, (0, .03, .05), (.158, .150, .130))
            elif k == 2:
                ball((LEATHER(), INK())[r.randrange(2)], H, (0, .035, .045), (.156, .140, .135))
                ball((LEATHER(), INK())[r.randrange(2)], H, (0, .06, .18), .062)
            else:
                ball(INK(), H, (0, .035, .042), (.155, .142, .133))
            mo = ball(K.pbr("o_mth", (.10, .025, .012), .5), H, (0, -.132, -.055), (.03, .010, .010))
            if lens:
                ring(O.BRASS(), H, (.052, -.165, .03), .062, .010, (PI / 2, 0, 0))
            self.o.append((E, H, mo, Vector((-x + 2 * x * (m + .5 + .25 * (j % 2)) / nn + r.uniform(-.08, .08), y + .62 * j, z0 + .36 * j)), r.random()))

    def put(self, t, joy=.2, o=0., look=0.):
        for E, H, mo, l, q in self.o:
            E.location = l + Vector((.02 * math.sin(2 * t + 9 * q), 0, .13 * min(1.6, joy) * abs(math.sin((4 + 2 * joy) * t + 6.3 * q))))
            E.rotation_euler = (0, .07 * (1 + joy) * math.sin(3 * t + 7 * q), 0)
            H.rotation_euler = (.12 * math.sin(1.3 * t + 5 * q), .10 * math.sin(1.7 * t + 9 * q), look - .10 * l.x + .12 * math.sin(.9 * t + 11 * q))
            mo.scale = (.030 + .008 * o, .010, .010 + .034 * o)


# ---------------------------------------------------------------- places
def tent(lamps=True, floor=True, y=11.5, curb=True, k=1., door=True):
    """The big top from inside: canvas in broad coral and cream strips that run together at the top, poles, strings of bulbs, the round ring of sand (centre 0, 4.6, radius 2.9)."""
    n, m = 121, 14
    a = np.linspace(-1.75, 1.75, n)
    f = np.linspace(0, 1, m)
    for g, c in ((0, S0.TOM()), (1, K.pbr("o_cnv", (.70, .55, .30), .85, bump=.5, bscale=30, sss=.2))):
        for s in range(20):
            if s % 2 != g:
                continue
            aa = np.linspace(a[0] + s * 3.5 / 20, a[0] + (s + 1) * 3.5 / 20, 7)
            P_ = []
            for q in f:
                z = 3.3 * min(1, q / .42) + 4.6 * max(0, (q - .42) / .58) ** .80
                r = 8.4 * (1 - .92 * max(0, (q - .42) / .58))
                fold = 1 + .012 * np.cos((aa - aa[0]) / (aa[-1] - aa[0]) * 2 * PI)
                P_.append(np.stack([r * fold * np.sin(aa), 4.0 + (y - 4.0) * r / 8.4 * fold * np.cos(aa), 0 * aa + z], -1))
            K.mesh("tnt", np.concatenate(P_), OK.grid(7, m), c, None)
    ns = 100
    b = np.linspace(-1.75, 1.75, ns)                                                      # a scalloped edge where wall and roof meet
    K.mesh("scl", np.concatenate([np.stack([8.28 * np.sin(b), 4.0 + (y - 4.14) * np.cos(b), 0 * b + z - (.30 * np.abs(np.sin(15 * b)) if z < 3.3 else 0)], -1) for z in (3.42, 3.10)]), OK.grid(ns, 2), PETR(), None)
    if floor:
        hb(K.pbr("o_grd", (.13, .080, .040), .95, bump=1., bscale=14), None, (0, 5, -.06), (10, 9, .05), bevel=0)
        cyl(SAND(), None, (0, 4.6, -.012), 2.9, .03, n=120)
    if curb:
        nn = 160
        b = np.linspace(0, 2 * PI, nn)
        C = [(2.86, -.02), (2.86, .17), (2.94, .21), (3.12, .21), (3.18, .17), (3.18, -.02)]
        keep = np.concatenate([np.stack([q * np.sin(b), 4.6 + q * np.cos(b), 0 * b + z], -1) for q, z in C])
        o = K.mesh("crb", keep, [fc for fc in OK.grid(nn, 6) if min(keep[i][1] for i in fc) > 3.6], S0.TOM(), None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
        for i in range(18):
            c = -1.9 + 3.8 * i / 17
            if 4.6 + 3.0 * math.cos(c) > 3.7:
                ball(O.BRASS(), None, (2.845 * math.sin(c), 4.6 + 2.845 * math.cos(c), .10), (.05, .05, .05))
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (q * 3.9, 6.6, 2.6), .085, 5.4)
        for i in range(6):
            ring(CREAM(), None, (q * 3.9, 6.6, .5 + .55 * i), .092, .018)
        ball(O.BRASS(), None, (q * 3.9, 6.6, 5.35), .15)
    if lamps:
        gm = glow("o_blb", (1, .70, .30), 2.2)
        for q in (-1, 1):
            for j in range(2):
                p0, p1 = Vector((q * 3.9, 6.6, 4.9 - .1 * j)), Vector((0 if j == 0 else q * 7.4, 8.6 if j == 0 else 7.6, 4.6 if j == 0 else 3.4))
                pts = [p0.lerp(p1, i / 12) + Vector((0, 0, -.55 * math.sin(PI * i / 12))) for i in range(13)]
                K.tube("wir", pts, .010, INK(), None)
                for i in range(1, 12):
                    ball(gm, None, pts[i] - Vector((0, 0, .06)), .048)
        for x, w in ((-2.2, 70), (2.2, 70), (0, 90)):
            l = K.light("SPOT" if False else "POINT", (x, 4.4, 4.3), w * k, (1, .74, .42), .5)
            l.visible_glossy = False


def spot(par=None, loc=(0, 4.4, 0), r=.75, a=.10, col=(1, .84, .50)):
    """The round light of a follow spot on the sand, with its beam. Returns empty."""
    E = K.empty("spt", loc, par)
    cyl(K.pbr("o_spt", col, .9, emit=col, es=.30, alpha=.45), E, (0, 0, .012), r, .004, n=80)
    V.lathe("spt", [(r, .01), (r * .16, 6.)], K.pbr("o_bem", col, 1., emit=col, es=.10, alpha=a), E, n=60)
    return E


class Lens:
    """A magnifying glass as large as a door: rim radius 1 (scale s), a lit disc behind; what is put into .I appears in it, big."""

    def __init__(self, back=None, par=None):
        self.E = E = K.empty("lns", (0, 0, 0), par)
        cyl(back or K.pbr("o_lbk", (.62, .52, .26), .8, emit=(.62, .50, .24), es=.22), E, (0, .52, 0), 1.0, .02, (PI / 2, 0, 0), n=90)
        V.lathe("lnt", [(1.0, -.52), (1.0, .02)], K.pbr("o_ltb", (.30, .22, .10), .8), E, n=90).rotation_euler = (PI / 2, 0, 0)
        ring(O.BRASS(), E, (0, 0, 0), 1.0, .075, (PI / 2, 0, 0))
        ball(GLASS(.02), E, (0, 0, 0), (.97, .05, .97))
        cyl(O.WOOD(1), E, (.92, 0, -.92), .075, .95, (0, -PI / 4, 0))
        cyl(O.BRASS(), E, (.74, 0, -.74), .085, .12, (0, -PI / 4, 0))
        self.I = K.empty("lni", (0, .22, 0), E)

    def put(self, loc, s=1., rot=(0, 0, 0)):
        self.E.location, self.E.scale, self.E.rotation_euler = loc, (s,) * 3, rot


def moss(n=26, seed=1, box_=((-4.2, 4.2), (4.2, 13)), h=(1.8, 4.6), gap=1.25, dry=False):
    """The forest of moss: stalks with thin leaves all round, light behind them. Returns the empties."""
    r = random.Random(seed)
    ms = [GREEN(i) for i in range(3)] if not dry else [K.pbr("o_dry%d" % i, c, .9, bump=.6, bscale=12) for i, c in enumerate(((.42, .27, .085), (.52, .36, .12), (.33, .20, .065)))]
    Q = []
    for k in range(4):
        E = K.empty("mos", (0, 0, 0))
        hh = 1.
        K.tube("mos", [(0, 0, 0), (.02, 0, .35), (-.015, .01, .7), (.01, 0, 1.)], .016, ms[2], E, [1.3, 1, .9, .5])
        for i in range(46):
            f = i / 46
            a = 2.4 * i
            l = (.24 - .13 * f) * r.uniform(.8, 1.15)
            z = .06 + .92 * f * hh
            u = Vector((math.cos(a), math.sin(a), 0))
            w = Vector((-u.y, u.x, 0))
            c = .10 if dry else .55
            P_ = []
            for j in range(6):
                q = j / 5
                ce = u * (l * q * (1 - (.55 * q if dry else 0))) + Vector((0, 0, z + l * (c * q + .15 * math.sin(PI * q)) + (.3 * l * q * q if dry else 0)))
                b = .036 * math.sin(PI * min(1, .15 + .85 * q)) + .002
                P_.append((ce - w * b, ce + Vector((0, 0, -.012)), ce + w * b))
            K.mesh("lef", np.array(P_).reshape(-1, 3), OK.grid(3, 6), ms[i % 2], E)
        Q.append(E)
    out = []
    for i in range(n):
        for _ in range(60):
            x, y = r.uniform(*box_[0]), r.uniform(*box_[1])
            if abs(x) > gap * (.7 + .06 * y):
                break
        T_ = Q[i % 4]
        if i >= 4:
            T_ = K.empty("mos", (0, 0, 0))
            for c in Q[i % 4].children:
                o = c.copy()
                bpy.context.scene.collection.objects.link(o)
                o.parent = T_
        hh = r.uniform(*h)
        T_.location, T_.scale, T_.rotation_euler = (x, y, -.05), (hh * .92, hh * .92, hh), (r.uniform(-.10, .10), r.uniform(-.10, .10), r.uniform(0, 6))
        out.append(T_)
    return out


def drops(n=16, seed=2, box_=((-3.4, 3.4), (4.4, 10), (.3, 3.4)), s=(.05, .22)):
    r = random.Random(seed)
    o = []
    for _ in range(n):
        q = r.uniform(*s)
        p = Vector((r.uniform(*box_[0]), r.uniform(*box_[1]), r.uniform(*box_[2])))
        o.append((ball(K.pbr("o_dro", (.34, .52, .30), .06, coat=1., sss=.5), None, p, (q, q, q * .92)), p, q, r.random()))
    return o


def ground(col=(.115, .085, .035), col2=(.10, .17, .035), amp=.10, y=6, seed=1):
    n = 80
    x, yy = np.meshgrid(np.linspace(-9, 9, n), np.linspace(.4, 17, n))
    r = random.Random(seed)
    z = 0 * x
    for _ in range(9):
        z = z + amp / 4 * np.sin(r.uniform(.5, 2.2) * x + r.uniform(.5, 2.2) * yy + r.uniform(0, 6))
    z = z * np.clip((yy - 2) / 3, .15, 1)
    return K.mesh("gnd", np.stack([x, yy, z - .04], -1).reshape(-1, 3), OK.grid(n, n), K.pbr("o_gnd%.2f" % col[0], col, .95, bump=1.4, bscale=14, col2=col2, cscale=2.), None)


def stars(n=200, seed=4, y=30.):
    hb(K.pbr("i_blk", (.004, .006, .008), 1.), None, (0, y + 1, 4), (40, .05, 26), bevel=0)
    r = random.Random(seed)
    for _ in range(n):
        ball(glow("i_str", (1, .96, .82), 1.2), None, (r.uniform(-15, 15), y, r.uniform(-8, 15)), r.uniform(.014, .046))


class Capsule:
    """The small golden capsule: put(loc, rot, op=0..1 lid open)."""

    def __init__(self, par=None, wings=True):
        self.E = E = K.empty("cap", (0, 0, 0), par)
        gm = GOLDF()
        V.lathe("cap", [(0, -.50), (.30, -.42), (.48, -.18), (.50, .05), (.50, .10), (.44, .10), (.43, .0), (.28, -.30), (0, -.38)], gm, E, n=60)
        ring(O.BRASS(), E, (0, 0, .08), .49, .03)
        self.L = L = K.empty("lid", (0, .48, .10), E)
        V.lathe("lid", [(.50, 0), (.47, .20), (.30, .38), (0, .46)], gm, L, n=60).location = (0, -.48, 0)
        ring(PETR(), L, (0, -.48, .22), .455, .022)
        if wings:
            for q in (-1, 1):
                cyl(O.BRASS(), E, (q * .62, 0, -.10), .02, .30, (0, PI / 2, 0))
                hb(PETR(), E, (q * 1.05, 0, -.10), (.32, .02, .20), bevel=.01)
                for i in range(3):
                    hb(O.BRASS(), E, (q * (.85 + .20 * i), -.022, -.10), (.008, .004, .19), bevel=0)

    def put(self, loc, rot=(0, 0, 0), op=0.):
        self.E.location, self.E.rotation_euler = loc, rot
        self.L.rotation_euler = (-2.1 * op, 0, 0)


def earth(loc=(-1.2, 19, -8.6), s=8.2, seed=4):
    """The round edge of the Earth from orbit. Returns its empty."""
    r = random.Random(seed)
    E = K.empty("ear", loc)
    E.scale = (s,) * 3
    ball(K.pbr("i_eb", (.020, .15, .20), .35, coat=.6), E, (0, 0, 0), 1.15)
    for i in range(30):
        a, b = r.uniform(-1.4, 1.4), r.uniform(.05, 1.45)
        ball(K.pbr("i_eg", (.09, .24, .05), .9) if i % 2 else CREAM(), E, (1.10 * math.sin(a) * math.cos(b), -1.10 * math.cos(a) * math.cos(b), 1.10 * math.sin(b)), (.17, .10, .10 if i % 2 else .028))
    return E


def snail(no="7", s=1.):
    """A snail with a race number, crawls to +x. Returns its empty."""
    SN = K.empty("sna", (0, 0, 0))
    SN.scale = (s,) * 3
    bm = K.pbr("i_snb", (.55, .36, .16), .4, coat=.6)
    K.tube("sna", [(-.34, 0, .03), (-.10, 0, .06), (.16, 0, .07), (.30, 0, .14), (.36, 0, .28)], .075, bm, SN, [.3, 1, 1.1, 1, .95])
    ball(bm, SN, (.37, 0, .32), (.085, .075, .08))
    K.tube("snh", [(-.05 + (.20 - .032 * a) * math.cos(a + 3.6), 0, .27 + (.20 - .032 * a) * math.sin(a + 3.6)) for a in np.linspace(0, 5.6, 40)], .10, PETR(), SN, [float(f) for f in np.linspace(1.15, .4, 40)])
    for q in (-1, 1):
        K.tube("sna", [(.38, q * .03, .37), (.42, q * .05, .52)], .012, bm, SN)
        ball(CREAM(), SN, (.42, q * .05, .54), .038)
        ball(INK(), SN, (.445, q * .05 - .018, .545), .018)
    hb(CREAM(), SN, (-.05, -.115, .27), (.075, .006, .075), bevel=.004)
    U.number(no, .10, INK(), SN, (-.05, -.128, .27), (PI / 2, 0, 0), ext=.002)
    return SN


def cloud(seed=1, m=None):
    """A soft flat cloud, about 1.6 wide; returns its empty."""
    r = random.Random(seed)
    E = K.empty("cld", (0, 0, 0))
    m = m or K.pbr("o_cld", (.86, .74, .52), 1., sss=.5)
    for i in range(11):
        x = r.uniform(-.75, .75)
        q = .16 + .26 * (1 - abs(x)) * r.uniform(.7, 1.1)
        ball(m, E, (x, r.uniform(-.18, .18), q * .55), (q * 1.25, q, q * .85))
    return E
