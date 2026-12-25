"""The kit of film 53 «مطر من لحم!»: a food inspector, his cook and a small yellow van look for the kitchen that let it rain meat in March 1876.

Look: a green yard under a clean honey sky; a black soap kettle; four kitchens like four planets (jelly, pond, space, the high sky); the last suspect: vultures in bow ties.
"""
import math
import random

try:
    import bpy
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import strata as S0
    import taiga as A
    import villa as V
    from bronze import folk
    from mathutils import Matrix, Vector
    from milky import BRAS, IVOR, OLIV, STEEL
    from milpa import glow
    from post import CREAM, INK, LEATHER, hb
    from rogue import ball, cyl, ease, lerp, ring, seg
    from strata import Eyes, _dye
    from taxi import MUST, PETR
    import club
    import lostprop as L0
    A.SKY.update({
        "yard53": ((.085, .092, .052), [(0, (.10, .13, .040)), (.27, (.96, .78, .36)), (.5, (.42, .56, .34)), (1, (.045, .26, .23))], (-5, -4, 6), 2.7, (1, .88, .62)),
        "noon53": ((.095, .100, .064), [(0, (.12, .14, .05)), (.27, (.88, .82, .50)), (.5, (.30, .52, .40)), (1, (.030, .22, .22))], (4, -5, 8), 2.6, (1, .92, .72)),
        "kitc53": ((.090, .070, .042), [(0, (.050, .034, .016)), (.4, (.30, .21, .095)), (1, (.085, .078, .044))], (-3, -4, 7), 2.1, (1, .85, .58)),
        "jell53": ((.045, .066, .030), [(0, (.030, .050, .014)), (.35, (.20, .30, .085)), (1, (.020, .080, .046))], (-3, -3, 7), 1.8, (.98, 1, .66)),
        "pond53": ((.050, .062, .034), [(0, (.030, .042, .014)), (.27, (.66, .42, .12)), (.5, (.18, .24, .10)), (1, (.014, .070, .056))], (5, -4, 4), 2.0, (1, .80, .46)),
        "spac53": ((.024, .026, .022), [(0, (.010, .012, .012)), (.5, (.022, .030, .026)), (1, (.006, .010, .012))], (-5, -3, 3), 2.6, (1, .86, .58)),
        "labo53": ((.080, .070, .046), [(0, (.040, .034, .018)), (.4, (.20, .19, .095)), (1, (.050, .070, .050))], (3, -4, 7), 2.0, (1, .86, .62)),
        "porc53": ((.074, .054, .032), [(0, (.10, .055, .020)), (.27, (.96, .50, .13)), (.5, (.40, .30, .14)), (1, (.030, .11, .095))], (-6, -4, 3), 2.5, (1, .80, .48)),
        "high53": ((.095, .104, .074), [(0, (.62, .58, .34)), (.3, (.90, .78, .42)), (.55, (.28, .48, .38)), (1, (.020, .17, .18))], (-4, -4, 7), 2.7, (1, .90, .68)),
        "dusk53": ((.066, .052, .034), [(0, (.10, .055, .022)), (.27, (.84, .38, .085)), (.5, (.26, .22, .10)), (1, (.018, .080, .072))], (5, -4, 4), 2.3, (1, .80, .50))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- stuff
def GRASS():
    return K.pbr("g_grs", (.115, .20, .040), .95, bump=.45, bscale=60, col2=(.20, .27, .060), cscale=1.2)


def MEAT():
    return K.pbr("g_met", (.27, .028, .010), .42, coat=.5, bump=.5, bscale=16, col2=(.36, .060, .020), cscale=5)


def FAT():
    return K.pbr("g_fat", (.76, .60, .36), .5, coat=.4)


def BONEW():
    return K.pbr("g_bon", (.80, .70, .48), .55, coat=.3)


def FEA(n=0):
    return K.pbr("g_fea%d" % (n % 3), ((.046, .030, .017), (.075, .049, .026), (.115, .082, .046))[n % 3], .85, bump=.9, bscale=34)


def HEADR():
    return K.pbr("g_hdr", (.62, .13, .035), .55, coat=.3, bump=1.1, bscale=22, sss=.06)


def VANY():
    return K.pbr("g_van", (.80, .47, .055), .28, coat=.8)


def meadow(z=0., seed=1, y=(.8, 30), x=(-18, 18), amp=.12):
    """Grass land; returns h(x, y)."""
    return L0.dunes(z, seed, y, x, amp, GRASS())


# ---------------------------------------------------------------- what falls
def steak(kind=0, par=None, s=1.):
    """A piece of meat about .5 wide, faces -y: 0 a chop with a bone, 1 a drum stick, 2 a chain of sausages, 3 a flat flake."""
    E = K.empty("stk", (0, 0, 0), par)
    E.scale = (s,) * 3
    if kind == 0:
        hb(FAT(), E, (0, 0, 0), (.25, .050, .19), bevel=.05)
        hb(MEAT(), E, (.02, -.012, .0), (.205, .050, .145), bevel=.045)
        K.tube("stk", [(-.24, -.02, .10), (-.12, -.066, .02), (-.02, -.066, -.06)], .030, BONEW(), E, [1.3, .8, 1.])
        ring(BONEW(), E, (.10, -.060, .03), .042, .016, (PI / 2, 0, 0))
    elif kind == 1:
        V.lathe("stk", [(0, -.26), (.10, -.24), (.155, -.12), (.13, .02), (.060, .14), (.035, .18)], K.pbr("g_drm", (.46, .19, .055), .42, coat=.5, bump=.5, bscale=18), E, n=44)
        cyl(BONEW(), E, (0, 0, .24), .026, .16)
        for q in (-1, 1):
            ball(BONEW(), E, (q * .028, 0, .32), .036)
    elif kind == 2:
        for i in range(4):
            a = -.6 + .4 * i
            K.tube("stk", [(-.36 + .19 * i, 0, .02 * a), (-.27 + .19 * i, 0, -.050), (-.18 + .19 * i, 0, .02 * a)], .055, K.pbr("g_sau", (.36, .075, .018), .36, coat=.7), E, [.55, 1.2, .55])
            ball(FAT(), E, (-.365 + .19 * i, 0, .01), .018)
    else:
        n = 26
        r_ = random.Random(int(s * 977))
        ph = [r_.uniform(0, 6) for _ in range(3)]
        for m, k, y in ((FAT(), 1, 0), (MEAT(), .82, -.012)):
            pts = [(k * .20 * (1 + .22 * math.sin(2 * a + ph[0]) + .12 * math.sin(3 * a + ph[1])) * math.cos(a), k * .15 * (1 + .20 * math.sin(3 * a + ph[2])) * math.sin(a)) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
            v = [(x, y - .022, z_) for x, z_ in pts] + [(x, y + .022, z_) for x, z_ in pts]
            K.mesh("stk", v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], m, E, smooth=False)
    return E


class Shower:
    """n pieces fall from a clear sky and stay on the ground. put(t, k): t seconds since the first one, k = amount 0..1; ground(x, y) gives the height."""

    def __init__(self, n=40, seed=3, box=((-6, 6), (4, 16)), s=(.35, .75), kinds=(3, 3, 3, 0), top=7., span=6., g=None):
        r = random.Random(seed)
        self.top, self.g = top, g or (lambda x, y: 0.)
        self.o = [(steak(kinds[i % len(kinds)], None, r.uniform(*s)), r.uniform(*box[0]), r.uniform(*box[1]), r.uniform(0, span), r.uniform(0, 6), r.uniform(1.5, 4)) for i in range(n)]

    def put(self, t, fall=1.5):
        for o, x, y, t0, a, w in self.o:
            q = (t - t0) / fall
            z0 = self.g(x, y) + .035
            if q <= 0:
                o.location = (0, 0, -40)
            elif q < 1:
                o.location, o.rotation_euler = (x + .25 * math.sin(3 * q + a), y, lerp(self.top, z0, q ** 1.4)), (w * 2 * (1 - q) - PI / 2, 0, a + w * (1 - q))
            else:
                b = .14 * abs(math.sin(9 * (q - 1) * fall)) * math.exp(-4 * (q - 1) * fall)
                o.location, o.rotation_euler = (x + .25 * math.sin(3 + a), y, z0 + b), (-PI / 2, 0, a)


# ---------------------------------------------------------------- the two of them
def toque(par, z=.30, s=1.):
    """The hat of a cook: a cream band with a cloud on it."""
    m = K.pbr("g_tqe", (.80, .70, .50), .85, bump=.3, bscale=20)
    E = K.empty("tqe", (0, .03, z), par)
    E.scale = (s,) * 3
    V.lathe("tqe", [(.185, -.06), (.190, .10), (.180, .12), (0, .12)], m, E, n=60)
    for i in range(7):
        a = 2 * PI * i / 7
        ball(m, E, (.125 * math.cos(a), .125 * math.sin(a), .19 + .015 * (i % 2)), (.105, .105, .115))
    ball(m, E, (0, 0, .25), (.14, .14, .115))
    return E


def burghi():
    """Burghi the cook: the tall hat, an apron with a pocket, a tomato neckerchief."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    toque(H_, .27, 1.12)
    ap = K.pbr("g_apr", (.72, .62, .42), .9, bump=.4, bscale=40)
    n, j = 26, 12
    a, q = np.meshgrid(np.linspace(-PI * .5 - .95, -PI * .5 + .95, n), np.linspace(0, 1, j))
    z_ = -.235 + .44 * q
    r = np.sqrt(np.maximum(.004, .285 ** 2 - z_ ** 2)) + .004
    w = 1 - .45 * np.maximum(0, q - .6) / .4
    b_ = -PI / 2 + (a + PI / 2) * w
    K.mesh("apn", np.stack([r * np.cos(b_), r * np.sin(b_), z_], -1).reshape(-1, 3), OK.grid(n, j), ap, B).modifiers.new("s", "SOLIDIFY").thickness = .012
    hb(ap, B, (0, -.288, -.03), (.085, .012, .055), (.12, 0, 0), bevel=.01)
    ring(LEATHER(), B, (0, 0, .0), .288, .010)
    return b


def cap(par, loc=(0, 0, 0), s=1.):
    """The inspector's cap: mustard, a petrol band, a brass fork as a badge."""
    E = K.empty("icp", loc, par)
    E.scale = (s,) * 3
    V.lathe("icp", [(.165, 0), (.170, .05), (.215, .10), (.205, .135), (0, .150)], MUST(), E, n=70)
    V.lathe("icp", [(.168, .004), (.174, .048)], PETR(), E, n=70)
    n, j = 22, 5
    a, q = np.meshgrid(np.linspace(PI * 1.12, PI * 1.88, n), np.linspace(0, 1, j))
    K.mesh("icp", np.stack([(.165 + .085 * q) * np.cos(a), (.165 + .085 * q) * np.sin(a), .012 - .035 * q], -1).reshape(-1, 3), OK.grid(n, j), INK(), E).modifiers.new("s", "SOLIDIFY").thickness = .010
    f = K.empty("icf", (0, -.215, .095), E)
    f.scale = (.13,) * 3
    fork(f)
    return E


def fork(par=None, s=1.):
    """A steel fork, 1 high, faces -y, the tines up."""
    E = K.empty("frk", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = STEEL()
    K.tube("frk", [(0, 0, -.5), (0, 0, -.2), (0, 0, .12)], .032, m, E, [1.3, .8, .7])
    K.tube("frk", [(-.12, 0, .22), (-.09, 0, .13), (0, 0, .10), (.09, 0, .13), (.12, 0, .22)], .030, m, E)
    for x in (-.12, -.04, .04, .12):
        K.tube("frk", [(x, 0, .13 if abs(x) < .1 else .20), (x, 0, .5)], .022, m, E, [1, .5])
    return E


def ladle(par=None, s=1.):
    """A big spoon, 1 high, faces -y, the bowl up."""
    E = K.empty("ldl", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.tube("ldl", [(0, 0, -.5), (0, 0, -.1), (0, 0, .20)], .030, STEEL(), E, [1.3, .8, .8])
    ball(STEEL(), E, (0, 0, .34), (.115, .035, .17))
    return E


def glass(par=None, s=1.):
    """A loupe in brass, faces -y, the handle down; radius .3."""
    E = K.empty("lup", (0, 0, 0), par)
    E.scale = (s,) * 3
    ring(BRAS(), E, (0, 0, 0), .30, .032, (PI / 2, 0, 0))
    cyl(K.pbr("g_lup", (.80, .90, .70), .03, coat=1., alpha=.16), E, (0, 0, 0), .29, .012, (PI / 2, 0, 0), n=60)
    K.tube("lup", [(0, 0, -.32), (0, 0, -.50), (0, 0, -.82)], .042, LEATHER(), E, [.7, 1, 1.1])
    return E


def ziad(loc=(0, 0, 0), rot=0., hat=True):
    """Ziad the inspector: a petrol-green coat, brown trousers, a mustard scarf, the cap with the fork."""
    z = U.ziad(loc, rot)
    _dye((("z_c25", (.035, .155, .130), (.024, .115, .095)), ("z_o25", (.150, .085, .035), (.105, .060, .024)), ("v_scf", (.66, .40, .055), (.50, .29, .040))))
    if hat:
        bpy.context.view_layer.update()
        E = K.empty("zsc", (0, 0, 0))
        c = cap(E, (0, .005, .262), .98)
        c.rotation_euler = (-.06, .05, 0)
        club.S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


# ---------------------------------------------------------------- the van
class Van:
    """The inspection van, 2.3 long, nose to +x, seen from its side (-y): a yellow loaf on wheels, a fork and a spoon crossed on the roof.
    put(loc, rot, t, spin = way driven, tilt, bounce, back = 0..1 how far the flap in the side is open)."""

    def __init__(self, s=1., par=None):
        self.E = E = K.empty("van", (0, 0, 0), par)
        self.s = s
        E.scale = (s,) * 3
        B = self.B = K.empty("vnb", (0, 0, 0), E)
        y_, bk = VANY(), K.pbr("f_blk", (.030, .028, .020), .6)
        hb(y_, B, (-.28, 0, .80), (.86, .44, .54), bevel=.16)
        hb(y_, B, (.78, 0, .52), (.36, .40, .24), bevel=.12)
        hb(PETR(), B, (-.10, 0, .34), (1.10, .455, .055), bevel=.03)
        gl = K.pbr("f_gls", (.42, .52, .34), .08, coat=1.)
        hb(gl, B, (.590, 0, .98), (.012, .33, .20), bevel=.05)
        for q in (-1, 1):
            hb(gl, B, (.30, q * .438, .98), (.19, .012, .18), bevel=.05)
            cyl(BRAS(), B, (1.13, q * .26, .56), .085, .06, (0, PI / 2, 0), n=40)
            ball(glow("f_hla", (1, .80, .44), 1.7), B, (1.150, q * .26, .56), (.020, .066, .066))
        hb(BRAS(), B, (1.15, 0, .34), (.030, .40, .045), bevel=.02)
        self.F = K.empty("vnf", (-.46, -.455, 1.20), B)                                        # the flap: it opens upwards like a kiosk
        hb(IVOR(), self.F, (0, -.012, -.20), (.34, .014, .20), bevel=.02)
        hb(K.pbr("g_vin", (.055, .045, .025), .8), B, (-.46, -.442, 1.00), (.32, .010, .185), bevel=.02)
        for k, q in ((fork, 1), (ladle, -1)):                                                 # the sign
            o = k(B, .62)
            o.location, o.rotation_euler = (-.42 , -.02 * q, 1.62), (0, q * .62, 0)
        cyl(BRAS(), B, (-.42, 0, 1.36), .030, .14)
        self.W = []
        for x in (-.72, .70):
            for q in (-1, 1):
                w = K.empty("whl", (x, q * .42, .21), E)
                cyl(bk, w, (0, 0, 0), .21, .12, (PI / 2, 0, 0), n=60, bevel=.03)
                cyl(IVOR(), w, (0, 0, 0), .115, .135, (PI / 2, 0, 0), n=50, bevel=.01)
                for i in range(4):
                    a = PI * i / 2
                    ball(PETR(), w, (.065 * math.cos(a), q * .070, .065 * math.sin(a)), .018)
                self.W.append(w)

    def put(self, loc=(0, 0, 0), rot=0., t=0., spin=0., tilt=0., bounce=1., flap=0.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, rot)
        self.B.location.z = .014 * bounce * math.sin(21 * t)
        self.B.rotation_euler = (0, tilt + .010 * bounce * math.sin(15 * t), 0)
        self.F.rotation_euler.x = -1.45 * flap
        for w in self.W:
            w.rotation_euler.y = spin / (.21 * self.s)


# ---------------------------------------------------------------- people of 1876
def _kinds():
    import cola
    cola.KINDS.update(
        crouc=dict(skin=(.60, .37, .23), cloth=(.46, .20, .060), pants=(.46, .20, .060), hair=(.20, .10, .040), w=.94, h=1.02),
        grand=dict(skin=(.60, .37, .23), cloth=(.62, .50, .26), pants=(.13, .10, .055), hair=(.34, .17, .050), w=.96, h=.92),
        tast0=dict(skin=(.58, .34, .20), cloth=(.10, .15, .090), pants=(.075, .062, .040), hair=(.065, .040, .022), w=1.10, h=1.04),
        tast1=dict(skin=(.46, .27, .15), cloth=(.40, .24, .085), pants=(.060, .070, .050), hair=(.045, .030, .018), w=.92, h=1.14),
        trapp=dict(skin=(.55, .31, .18), cloth=(.27, .155, .070), pants=(.16, .095, .045), hair=(.12, .060, .028), w=1.12, h=1.08),
        postm=dict(skin=(.55, .33, .19), cloth=(.045, .14, .125), pants=(.040, .080, .075), hair=(.060, .040, .024), w=.94, h=1.10),
        prof0=dict(skin=(.60, .38, .24), cloth=(.080, .070, .046), pants=(.080, .070, .046), hair=(.52, .46, .36), w=1.0, h=1.10),
        prof1=dict(skin=(.42, .25, .14), cloth=(.30, .095, .035), pants=(.070, .055, .035), hair=(.050, .036, .022), w=1.06, h=1.06),
        prof2=dict(skin=(.58, .35, .21), cloth=(.055, .16, .105), pants=(.060, .070, .050), hair=(.36, .15, .040), w=.90, h=1.14),
        farmo=dict(skin=(.56, .33, .19), cloth=(.52, .33, .10), pants=(.060, .115, .105), hair=(.62, .56, .44), w=1.0, h=1.04),
        docto=dict(skin=(.52, .31, .18), cloth=(.13, .10, .055), pants=(.075, .062, .040), hair=(.070, .045, .025), w=1.0, h=1.10),
        joker=dict(skin=(.60, .37, .23), cloth=(.62, .36, .060), pants=(.050, .12, .105), hair=(.10, .055, .026), w=.94, h=1.12),
        curat=dict(skin=(.60, .37, .23), cloth=(.085, .17, .12), pants=(.085, .075, .050), hair=(.24, .13, .055), w=.96, h=1.12))


def crouch(s=1.):
    """Mrs. Crouch: a rust-brown dress to the ground, an apron, a bonnet, sleeves rolled up."""
    _kinds()
    f = folk("crouc", (0, 0, 0), 0, s)
    m = K.pbr("g_drs", (.46, .20, .060), .9, bump=.5, bscale=40)
    ap = K.pbr("g_apr", (.72, .62, .42), .9, bump=.4, bscale=40)
    o = V.lathe("drs", [(.43, .02), (.425, .06), (.37, .30), (.30, .55), (.235, .72), (.215, .84), (.13, .93)], m, f.B, n=80)
    o.scale.y = .92
    n, j = 16, 12
    a, q = np.meshgrid(np.linspace(-2.15, -.99, n), np.linspace(0, 1, j))
    R_ = np.interp(q, [0, .3, .62, .85, 1], [.425, .372, .302, .240, .225]) + .012
    K.mesh("apr", np.stack([R_ * np.cos(a), .92 * R_ * np.sin(a) - .006, .10 + .66 * q], -1).reshape(-1, 3), OK.grid(n, j), ap, f.B)
    b = K.pbr("g_bnt", (.76, .56, .22), .9, bump=.4, bscale=40)                                 # the bonnet
    n, j = 34, 9
    a, q = np.meshgrid(np.linspace(-.35, PI + .35, n), np.linspace(0, 1, j))
    K.mesh("bnt", np.stack([(.275 + .055 * (1 - q)) * np.cos(a), -.16 + .33 * q, .17 + (.285 + .055 * (1 - q)) * np.sin(a)], -1).reshape(-1, 3), OK.grid(n, j), b, f.H).modifiers.new("s", "SOLIDIFY").thickness = .012
    ball(b, f.H, (0, .13, .20), (.275, .20, .275))
    return f


def grandson(s=.74):
    """The boy: braces, a straw hat that is too big."""
    _kinds()
    f = folk("grand", (0, 0, 0), 0, s)
    st = K.pbr("g_str", (.76, .56, .20), .85, bump=1.2, bscale=50)
    V.lathe("sth", [(.40, .335), (.245, .33), (.235, .46), (.19, .52), (0, .53)], st, f.H, n=70)
    for q in (-1, 1):
        K.tube("brc", [(q * .10, -.20, .56), (q * .115, -.225, .74), (q * .11, -.13, .92)], .014, LEATHER(), f.B)
    return f


def taster(i=0, s=1.):
    """Two gentlemen who eat what falls from the sky: a round one with a bowler hat, a long one with a napkin."""
    _kinds()
    f = folk("tast%d" % (i % 2), (0, 0, 0), 0, s)
    m = K.pbr("g_bwl%d" % (i % 2), ((.040, .034, .024), (.23, .115, .040))[i % 2], .8, bump=.4, bscale=40)
    V.lathe("bwl", [(.33, .37), (.32, .352), (.235, .35), (.232, .43), (.20, .54), (.10, .60), (0, .61)] if i % 2 == 0 else [(.31, .36), (.225, .35), (.205, .66), (.19, .68), (0, .685)], m, f.H, n=70)
    nk = K.pbr("g_apr", (.72, .62, .42), .9, bump=.4, bscale=40)
    K.mesh("nap", [(-.12, -.215, .92), (.12, -.215, .92), (0, -.275, .66)], [(0, 1, 2)], nk, f.B, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012
    ms = K.pbr("g_mst%d" % (i % 2), ((.065, .040, .022), (.045, .030, .018))[i % 2], .8, bump=1., bscale=40)
    for q in (-1, 1):
        K.tube("mst", [(0, -.262, .118), (q * .07, -.285, .110), (q * .15, -.262, .085 + .05 * (i % 2))], .024, ms, f.H, [1, 1, .4])
    return f


def trapper(s=1.):
    """The trapper: a cap of fur with a ringed tail, a beard like a bush."""
    _kinds()
    f = folk("trapp", (0, 0, 0), 0, s)
    fu = K.pbr("g_fur", (.19, .115, .055), .95, bump=1.4, bscale=30, col2=(.30, .20, .10), cscale=6)
    V.lathe("fur", [(.255, .30), (.275, .36), (.265, .46), (.20, .53), (0, .55)], fu, f.H, n=60)
    K.tube("fut", [(.16, .18, .36), (.27, .24, .18), (.30, .22, -.05), (.28, .18, -.22)], .055, fu, f.H, [.8, 1.1, 1.2, .4])
    for z_ in (.10, -.02, -.12):
        ring(INK(), f.H, (.285, .22, z_), .052, .012, (.1, .2, 0))
    be = K.pbr("g_brd", (.12, .060, .028), .95, bump=1.4, bscale=30)
    for i in range(9):
        a = -1.25 + 2.5 * i / 8
        ball(be, f.H, (.20 * math.sin(a), -.205 * math.cos(a) + .01, .045 - .035 * math.cos(a)), (.062, .055, .085))
    return f


def postman(s=1.):
    """The postman: a petrol cap with a brass horn, a sack."""
    _kinds()
    f = folk("postm", (0, 0, 0), 0, s)
    E = K.empty("pcp", (0, .01, .335), f.H)
    E.scale = (1.36,) * 3
    V.lathe("pcp", [(.165, 0), (.170, .06), (.175, .11), (.160, .125), (0, .128)], PETR(), E, n=70)
    n, j = 22, 5
    a, q = np.meshgrid(np.linspace(PI * 1.12, PI * 1.88, n), np.linspace(0, 1, j))
    K.mesh("pcp", np.stack([(.165 + .085 * q) * np.cos(a), (.165 + .085 * q) * np.sin(a), .012 - .035 * q], -1).reshape(-1, 3), OK.grid(n, j), INK(), E).modifiers.new("s", "SOLIDIFY").thickness = .010
    ring(BRAS(), E, (0, -.178, .062), .026, .008, (PI / 2, 0, 0))
    K.tube("pst", [(-.17, -.16, .92), (.0, -.27, .72), (.20, -.20, .52)], .022, LEATHER(), f.B)
    hb(LEATHER(), f.B, (.30, -.08, .46), (.09, .15, .12), bevel=.03)
    return f


def prof(i=0, s=1.):
    """Three scholars who never agree: 0 white side whiskers, 1 a dark goatee and spectacles, 2 a red beard and a tall hat."""
    _kinds()
    f = folk("prof%d" % (i % 3), (0, 0, 0), 0, s)
    m = K.pbr("g_phr%d" % (i % 3), ((.58, .52, .41), (.050, .036, .022), (.36, .15, .040))[i % 3], .95, bump=1.2, bscale=30)
    if i % 3 == 0:
        for q in (-1, 1):
            for k in range(4):
                ball(m, f.H, (q * (.215 - .012 * k), -.06 - .035 * k, .22 - .055 * k), (.055, .060, .060))
    elif i % 3 == 1:
        V.lathe("gte", [(.0, -.13), (.030, -.09), (.058, .0), (.0, .03)], m, f.H, n=30).location = (0, -.215, .035)
    else:
        for k in range(8):
            a = -1.15 + 2.3 * k / 7
            ball(m, f.H, (.195 * math.sin(a), -.205 * math.cos(a) + .01, .030 - .055 * math.cos(a)), (.060, .055, .10))
        V.lathe("tht", [(.33, .36), (.225, .35), (.215, .72), (.23, .735), (0, .74)], K.pbr("g_tht", (.030, .040, .032), .5, coat=.4), f.H, n=70)
    if i % 3 != 2:
        for q in (-1, 1):
            ring(BRAS(), f.H, (q * .085, -.262, .235), .062, .007, (PI / 2, 0, 0))
        K.tube("spc", [(-.028, -.268, .240), (0, -.274, .25), (.028, -.268, .240)], .006, BRAS(), f.H)
    K.tube("tie", [(-.085, -.232, .905), (0, -.250, .895), (.085, -.232, .905)], .030, K.pbr("g_tie%d" % (i % 3), ((.42, .10, .030), (.62, .36, .055), (.46, .30, .10))[i % 3], .8), f.B, [1.4, .5, 1.4])
    return f


def farmer(s=1.):
    """The old farmer: a straw hat with a bite out of it, a long pale beard, petrol dungarees."""
    _kinds()
    f = folk("farmo", (0, 0, 0), 0, s)
    st = K.pbr("g_str", (.76, .56, .20), .85, bump=1.2, bscale=50)
    V.lathe("sth", [(.42, .31), (.40, .325), (.245, .34), (.235, .46), (.17, .53), (0, .54)], st, f.H, n=70)
    be = K.pbr("g_fbd", (.66, .60, .47), .95, bump=1.4, bscale=30)
    V.lathe("fbd", [(0, -.40), (.05, -.34), (.115, -.16), (.150, .0), (.12, .06), (0, .07)], be, f.H, n=40, sy=.55).location = (0, -.215, .055)
    dg = K.pbr("g_dng", (.060, .115, .105), .9, bump=.6, bscale=50)
    hb(dg, f.B, (0, -.215, .72), (.125, .020, .115), bevel=.02)
    for q in (-1, 1):
        K.tube("dng", [(q * .10, -.225, .82), (q * .125, -.13, .93)], .020, dg, f.B)
        ball(BRAS(), f.B, (q * .10, -.242, .81), .018)
    return f


def doctor(s=1.):
    """The clever doctor: a waistcoat with a watch chain, a small pointed beard, a cork in his nose if need be."""
    _kinds()
    f = folk("docto", (0, 0, 0), 0, s)
    hb(K.pbr("g_wst", (.44, .28, .070), .8, bump=.5, bscale=50), f.B, (0, -.185, .70), (.125, .050, .17), bevel=.04)
    K.tube("chn", [(-.10, -.245, .68), (0, -.262, .64), (.10, -.245, .70)], .007, BRAS(), f.B)
    m = K.pbr("g_dbd", (.070, .045, .025), .95, bump=1.2, bscale=30)
    V.lathe("dbd", [(.0, -.10), (.030, -.06), (.062, .01), (.0, .04)], m, f.H, n=30).location = (0, -.215, .03)
    for q in (-1, 1):
        K.tube("mst", [(0, -.262, .118), (q * .06, -.280, .112), (q * .12, -.258, .125)], .018, m, f.H, [1, 1, .3])
    V.lathe("dht", [(.30, .36), (.225, .35), (.215, .50), (.17, .54), (0, .52)], K.pbr("g_dht", (.10, .078, .044), .85, bump=.4, bscale=40), f.H, n=70)
    return f


def joker(s=1.):
    """The newspaper man: a mustard suit, a pencil behind the ear, an eyeshade."""
    _kinds()
    f = folk("joker", (0, 0, 0), 0, s)
    n, j = 24, 5
    a, q = np.meshgrid(np.linspace(PI * 1.05, PI * 1.95, n), np.linspace(0, 1, j))
    K.mesh("vis", np.stack([(.245 + .14 * q) * np.cos(a), (.235 + .14 * q) * np.sin(a), .345 - .05 * q], -1).reshape(-1, 3), OK.grid(n, j), K.pbr("g_vis", (.045, .24, .12), .15, coat=1., alpha=.85), f.H).modifiers.new("s", "SOLIDIFY").thickness = .010
    ring(LEATHER(), f.H, (0, .01, .345), .236, .016)
    p = K.empty("pcl", (.245, -.02, .27), f.H)
    p.rotation_euler = (1.25, 0, .15)
    cyl(MUST(), p, (0, 0, 0), .017, .30)
    ball(INK(), p, (0, 0, .165), .014)
    K.tube("tie", [(-.085, -.232, .905), (0, -.250, .895), (.085, -.232, .905)], .034, PETR(), f.B, [1.4, .5, 1.4])
    return f


# ---------------------------------------------------------------- the yard
def fence(x0, x1, y, n=9, h=.95, par=None, seed=1):
    r = random.Random(seed)
    m = O.WOOD(1)
    for i in range(n):
        x = lerp(x0, x1, i / (n - 1))
        o = hb(m, par, (x, y, h * .5), (.055, .045, h * .52), bevel=.015)
        o.rotation_euler = (0, r.uniform(-.05, .05), 0)
    for k in (.36, .74):
        hb(m, par, ((x0 + x1) / 2, y - .06, h * k), (abs(x1 - x0) / 2 + .1, .022, .055), bevel=.012)


def farmhouse(loc=(0, 0, 0), s=1., rot=0.):
    """A small house of honey boards, a petrol roof, a porch with two posts, a chimney."""
    E = K.empty("fmh", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    w = K.pbr("g_hse", (.66, .50, .26), .85, bump=.5, bscale=20)
    hb(w, E, (0, 0, .85), (1.35, .95, .85), bevel=.02)
    for i in range(9):
        hb(K.pbr("g_hsd", (.42, .30, .14), .9), E, (0, -.955, .16 + .18 * i), (1.35, .006, .008), bevel=.002)
    K.mesh("fmr", [(-1.6, -1.25, 1.62), (1.6, -1.25, 1.62), (1.6, 0, 2.55), (-1.6, 0, 2.55), (-1.6, 1.25, 1.62), (1.6, 1.25, 1.62)], [(0, 1, 2, 3), (3, 2, 5, 4)], PETR(), E, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .08
    for q in (-1, 1):
        K.mesh("fmg", [(q * 1.34, -.95, 1.62), (q * 1.34, .95, 1.62), (q * 1.34, 0, 2.42)], [(0, 1, 2)], w, E, smooth=False)
    hb(LEATHER(), E, (.0, -.965, .62), (.24, .02, .60), bevel=.02)
    ball(BRAS(), E, (.17, -1.0, .62), .03)
    for x in (-.82, .82):
        hb(IVOR(), E, (x, -.965, .95), (.27, .02, .30), bevel=.02)
        hb(glow("g_win", (1, .72, .30), .8), E, (x, -.985, .95), (.22, .010, .25), bevel=.01)
        hb(IVOR(), E, (x, -.997, .95), (.012, .006, .25), bevel=.002)
        hb(IVOR(), E, (x, -.997, .95), (.22, .006, .012), bevel=.002)
    hb(K.pbr("g_chm", (.34, .115, .045), .9, bump=.8, bscale=24), E, (.8, .2, 2.45), (.16, .16, .42), bevel=.02)
    return E


def tree(loc=(0, 0, 0), s=1., seed=1):
    E = K.empty("tre", loc)
    E.scale = (s,) * 3
    r = random.Random(seed)
    K.tube("tre", [(0, 0, 0), (.04, 0, .7), (-.03, 0, 1.4)], .11, LEATHER(), E, [1.5, 1, .7])
    m = K.pbr("g_lef%d" % (seed % 2), ((.075, .17, .045), (.17, .20, .045))[seed % 2], .95, bump=1.2, bscale=14)
    for i in range(9):
        ball(m, E, (r.uniform(-.55, .55), r.uniform(-.4, .4), r.uniform(1.35, 2.25)), r.uniform(.36, .58))
    return E


class Kettle:
    """The soap kettle, 1.2 wide: iron on three legs over a small fire, foam that breathes, bubbles. put(t, boil 0..1, stir = angle of the paddle or None)."""

    def __init__(self, loc=(0, 0, 0), s=1., pad=True):
        E = self.E = K.empty("ktl", loc)
        E.scale = (s,) * 3
        ir = K.pbr("g_irn", (.045, .042, .034), .55, .35, bump=.6, bscale=30)
        V.lathe("ktl", [(0, .26), (.36, .30), (.56, .50), (.60, .74), (.55, .92), (.60, .97), (.62, .95), (.64, .74), (.60, .47), (.38, .25), (0, .21)], ir, E, n=80)
        for i in range(3):
            a = 2 * PI * i / 3 + .5
            K.tube("ktl", [(.42 * math.cos(a), .42 * math.sin(a), .40), (.52 * math.cos(a), .52 * math.sin(a), 0)], .05, ir, E, [1, .8])
        for q in (-1, 1):
            ring(ir, E, (q * .66, 0, .80), .085, .020, (0, PI / 2, 0))
        cyl(K.pbr("g_sop", (.78, .66, .36), .3, coat=.6), E, (0, 0, .82), .57, .04, n=70)
        r = random.Random(4)
        self.F = [(ball(K.pbr("g_foa", (.86, .78, .54), .35, coat=.6, sss=.1), E, (0, 0, -30), .1), r.uniform(0, 6.28), .52 * math.sqrt(r.random()), r.uniform(.05, .12), r.uniform(0, 6)) for _ in range(38)]
        self.U = [(ball(K.pbr("g_bub", (.86, .88, .62), .03, coat=1., alpha=.22), None, (0, 0, -30), .05), r.random(), r.uniform(-.4, .4), r.uniform(-.3, .3), r.uniform(.03, .085)) for _ in range(20)]
        for i in range(7):
            a = 2 * PI * i / 7
            K.tube("log", [(.36 * math.cos(a), .36 * math.sin(a), .05), (.06 * math.cos(a + .6), .06 * math.sin(a + .6), .10)], .045, LEATHER(), E)
        from firehole import Flames
        self.fl = Flames([(.20 * math.cos(i * 2.4), .16 * math.sin(i * 2.4) - .05, .02, .30 + .05 * (i % 3)) for i in range(9)], 5, E)
        self.loc, self.s = Vector(loc), s
        self.P = K.empty("pdl", (0, 0, .85), E) if pad else None
        if pad:
            K.tube("pdl", [(0, 0, -.35), (0, 0, .5), (0, 0, 1.15)], .030, O.WOOD(2), self.P)
            hb(O.WOOD(2), self.P, (0, 0, -.42), (.085, .02, .16), bevel=.02)

    def put(self, t, boil=1., stir=None):
        self.fl.put(t)
        for o, a, r_, k, p in self.F:
            o.location = (r_ * math.cos(a + .2 * t), r_ * math.sin(a + .2 * t), .85 + .02 * boil * math.sin(5 * t + p))
            o.scale = (k * (1 + .25 * boil * math.sin(4 * t + p)),) * 3
        for o, p, x, y, k in self.U:
            f = (.22 * t + p) % 1
            o.location = self.loc + self.s * Vector((x + .12 * math.sin(5 * f + 9 * p), y, .95 + 1.7 * f)) if boil > 0 else (0, 0, -30)
            o.scale = (k * min(1, 6 * f) * (f < .95) * self.s + 1e-5,) * 3
        if self.P and stir is not None:
            self.P.location = (.18 * math.cos(stir), .14 * math.sin(stir), .88)
            self.P.rotation_euler = (-.16 - .16 * math.sin(stir), .22 * math.cos(stir), 0)

    def top(self, stir):
        """World point of the upper end of the paddle."""
        m = Matrix.Translation((.18 * math.cos(stir), .14 * math.sin(stir), .88)) @ Matrix.Rotation(.22 * math.cos(stir), 4, "Y") @ Matrix.Rotation(-.16 - .16 * math.sin(stir), 4, "X")
        return self.loc + self.s * (m @ Vector((0, 0, .95)))


class Cat:
    """The cat of the farm: cream with dark brown patches, a torn ear, a belly. Sits, faces -y, .62 high.
    put(t, loc, rot, s, look, wide, blink, brow, nod, lick 0..1, belly 0..1, tail)."""

    def __init__(self, par=None):
        E = self.E = K.empty("kat", (0, 0, 0), par)
        c, d = K.pbr("g_cat", (.74, .58, .34), .9, bump=.9, bscale=46, sss=.05), K.pbr("g_cad", (.12, .062, .026), .9, bump=.9, bscale=46)
        self.b = ball(c, E, (0, 0, .21), (.17, .16, .23))
        ball(d, E, (.09, .06, .29), (.105, .11, .13))
        self.H = H = K.empty("kah", (0, -.05, .50), E)
        ball(c, H, (0, 0, 0), (.165, .140, .135))
        ball(d, H, (-.075, -.025, .055), (.095, .105, .085))
        for q in (-1, 1):
            K.prim("cone", "kat", d if q < 0 else c, H, loc=(q * .105, .01, .135), rot=(0, q * .32, 0), radius1=.055, radius2=.004, depth=.13, vertices=22)
            ball(IVOR(), H, (q * .035, -.125, -.040), (.046, .034, .034))
            ball(c, E, (q * .075, -.135, .035), (.048, .075, .036))
            K.tube("kat", [(q * .085, -.09, .24), (q * .080, -.135, .05)], .040, c, E)
            for k in (-1, 0, 1):
                K.tube("kat", [(q * .05, -.15, -.040 + .010 * k), (q * .20, -.17, -.030 + .030 * k)], .0024, INK(), H)
        ball(K.pbr("g_cno", (.44, .14, .055), .5), H, (0, -.158, -.020), (.018, .012, .012))
        self.tg = ball(K.pbr("g_tng", (.62, .15, .060), .45, coat=.5), H, (0, 0, -30), (.022, .03, .010))
        self.ey = Eyes(H, (0, -.112, .035), .62, .105, brow=d)
        self.T = K.tube("kat", [(0, 0, 0), (0, 0, .1), (0, 0, .2), (0, 0, .3)], .032, d, E, [1.1, 1, 1, .8])

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.8, blink=9., brow=.0, nod=0., lick=0., belly=0., yaw=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        self.b.scale = (.17 + .10 * belly, .16 + .08 * belly, .23)
        self.H.location = (0, -.05 - .03 * nod, .50 - .16 * nod)
        self.H.rotation_euler = (.7 * nod, .05 * math.sin(2 * t), yaw)
        l_ = lick * max(0, math.sin(7 * t))
        self.tg.location = (.02 * math.sin(3 * t), -.150 - .02 * l_, -.068 + .035 * l_) if l_ > .05 else (0, 0, -30)
        self.ey.put(look, wide, blink, brow)
        w = .10 * math.sin(2.2 * t)
        A.pts(self.T, [(.12, .10, .04), (.27, .08, .03), (.33 + .3 * w, .02, .14), (.29 + w, .0, .29)])


# ---------------------------------------------------------------- the suspects
class Jelly:
    """Nostoc, the first suspect: an olive-green heap of jelly with two sleepy eyes; dry it is a crumpled leaf. About .8 wide and .55 high.
    put(t, loc, s, wet 0..1, look, wide, blink, brow, wob, mouth)."""

    def __init__(self, par=None, seed=1, face=True):
        self.E = E = K.empty("jly", (0, 0, 0), par)
        self.n, self.m = 60, 26
        self.a, self.v = np.meshgrid(np.linspace(0, 2 * PI, self.n), np.linspace(0, 1, self.m))
        self.o = K.mesh("jly", np.zeros((self.n * self.m, 3)), OK.grid(self.n, self.m), K.pbr("g_jly", (.20, .30, .040), .10, coat=1., alpha=.90, sss=.25, bump=.15, bscale=8, col2=(.30, .36, .055), cscale=2.4), E)
        self.sd = seed
        self.ey = Eyes(E, (0, 0, 0), 1.0, .11, lid=K.pbr("g_jld", (.16, .25, .040), .2, coat=1.), brow=K.pbr("g_jlb", (.060, .10, .018), .6)) if face else None
        self.M = K.tube("jlm", [(0, 0, .1 * i) for i in range(5)], .012, INK(), E, [.4, 1, 1, 1, .4]) if face else None

    def put(self, t, loc=(0, 0, 0), s=1., wet=1., look=(0, 0), wide=.7, blink=9., brow=.2, wob=.5, smile=.5, rot=0.):
        self.E.location, self.E.scale, self.E.rotation_euler = loc, (s,) * 3, (0, 0, rot)
        a, v, p = self.a, self.v, self.sd
        th = v * PI / 2
        h = lerp(.045, .52, wet) * (1 + .05 * wob * math.sin(7 * t))
        r = lerp(.34, .42, wet) * (1 - .04 * wob * math.sin(7 * t))
        lump = 1 + (.10 - .04 * wet) * np.sin(3 * a + p) + .06 * np.sin(5 * a + 2 * p + 3 * v) + .035 * wob * np.sin(4 * a + 8 * t)
        cr = (1 - wet) * .035 * np.sin(9 * a + 11 * v + p) * np.sin(8 * v)
        x, y, z = r * lump * np.cos(th) ** .8 * np.cos(a), .85 * r * lump * np.cos(th) ** .8 * np.sin(a), h * np.sin(th) ** .9 * (1 + .10 * np.sin(3 * a + p) * np.cos(th)) + cr + .004
        x = x + .05 * wob * math.sin(5 * t) * v ** 2 * wet
        A.put(self.o, np.stack([x, y, z], -1).reshape(-1, 3))
        if self.ey:
            self.ey.E.location = (.05 * wob * math.sin(5 * t) * .5 * wet, -.33 * wet if wet > .35 else 0, h * .66 if wet > .35 else -30)
            self.ey.E.rotation_euler.x = -.25
            self.ey.put(look, wide, blink, brow)
            A.pts(self.M, [(q * .10, -.385 + .02 * abs(q), h * .30 + .035 * smile * q * q - .012) if wet > .35 else (0, 0, -30 - .01 * q) for q in (-1, -.5, 0, .5, 1)])


def _beak(H, s=1.):
    m = K.pbr("g_bek", (.80, .68, .42), .35, coat=.5)
    K.tube("bek", [(0, -.09, .010), (0, -.19, .012), (0, -.27, -.012), (0, -.295, -.070)], .040, m, H, [1.15, 1., .72, .18])
    J = K.empty("bkj", (0, -.09, -.030), H)
    K.tube("bek", [(0, 0, 0), (0, -.09, -.008), (0, -.155, -.004)], .026, m, J, [1.1, .9, .3])
    for q in (-1, 1):
        ball(INK(), H, (q * .030, -.165, .035), (.007, .018, .009))
    return J


def _head(par):
    """The bald head of a turkey vulture, faces -y. Returns (H, jaw, eyes)."""
    H = K.empty("vuh", (0, 0, 0), par)
    ball(HEADR(), H, (0, 0, .02), (.105, .125, .105))
    J = _beak(H)
    for i in range(3):
        K.tube("vuw", [(-.055, -.02 - .035 * i, .118 - .012 * i), (0, -.025 - .035 * i, .128 - .012 * i), (.055, -.02 - .035 * i, .118 - .012 * i)], .008, HEADR(), H, [.4, 1, .4])
    ey = Eyes(H, (0, -.082, .070), .62, .085, lid=HEADR(), brow=FEA(0))
    return H, J, ey


class Waiter:
    """A turkey vulture as a waiter, 1.35 high, faces -y: folded wings like a tail coat, a bow tie, a napkin over the wing, a small silver tray if he is given one.
    put(t, loc, rot, s, look, wide, blink, brow, jaw, bow, yaw, nod, tilt, step, wa / wb = points of the wing tips (screen right / left) or None, gulp 0..1 = a lump in the neck)."""

    def __init__(self, par=None, tie=True, cloth=True):
        E = self.E = K.empty("wai", (0, 0, 0), par)
        B = self.B = K.empty("wab", (0, 0, .42), E)
        ball(FEA(0), B, (0, .03, .20), (.25, .23, .34))
        ball(FEA(2), B, (0, -.075, .20), (.165, .14, .27))
        for k in range(3):                                                                    # shirt feathers
            for i in range(-1, 2):
                ball(FEA(2), B, (.085 * i, -.205 + .02 * abs(i), .10 + .09 * k), (.050, .018, .060))
        for i in range(5):
            o = hb(FEA(1), B, (-.10 + .05 * i, .30, -.13), (.028, .012, .20), (.35, 0, .05 * (i - 2)), bevel=.01)
        self.N = K.tube("wan", [(0, 0, .1 * i) for i in range(5)], .058, HEADR(), B, [1.5, 1.1, .95, .95, 1.1])
        self.lp = ball(HEADR(), B, (0, 0, -30), .07)
        for i in range(12):
            a = 2 * PI * i / 12
            ball(FEA(2), B, (.115 * math.cos(a), .02 + .10 * math.sin(a), .50), (.060, .060, .050))
        self.H, self.J, self.ey = _head(B)
        if tie:
            for q in (-1, 1):
                K.prim("cone", "wat", MUST(), B, loc=(q * .060, -.145, .455), rot=(0, q * -PI / 2, 0), radius1=.058, radius2=.012, depth=.11, vertices=24)
            ball(MUST(), B, (0, -.150, .455), .022)
        self.W = []
        for q in (-1, 1):
            w = K.tube("waw", [(0, 0, .1 * i) for i in range(5)], .085, FEA(0), B, [.8, 1.25, 1.2, .95, .4])
            fs = [K.tube("waf", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .026, FEA(1), B, [1, 1, .3]) for _ in range(4)]
            self.W.append((q, w, fs))
        self.L = []
        lm = K.pbr("g_leg", (.62, .40, .16), .6, coat=.3)
        for q in (-1, 1):
            ball(FEA(1), B, (q * .10, .02, -.10), (.085, .085, .13))
            self.L.append((q, K.tube("wal", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .024, lm, E), [K.tube("wac", [(0, 0, 0), (0, -.07, 0), (0, -.12, -.01)], .017, lm, E, [1.2, 1, .4]) for _ in range(4)]))
        self.nap = hb(IVOR(), B, (0, 0, -30), (.10, .014, .13), bevel=.01) if cloth else None

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., look=(0, 0), wide=.7, blink=9., brow=.3, jaw=0., bow=0., yaw=0., nod=0., tilt=0., step=None, wa=None, wb=None, gulp=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        B = self.B
        bz = 0 if step is None else .02 * abs(math.sin(step))
        B.location, B.rotation_euler = (0, 0, .42 + bz + .006 * math.sin(2.2 * t)), (.75 * bow, 0 if step is None else .06 * math.sin(step), 0)
        hd = Vector((0, -.15 - .02 * math.sin(1.4 * t), .74))
        A.pts(self.N, [(0, .02, .46), (0, .055, .57), (0, .035, .67), (0, -.055, .735), hd])
        g = gulp % 1
        self.lp.location = (0, lerp(.05, .0, g), lerp(.50, .70, g)) if 0 < g < 1 else (0, 0, -30)
        self.H.location, self.H.rotation_euler = hd, (nod - .5 * bow, tilt, yaw)
        self.J.rotation_euler.x = -.75 * jaw
        self.ey.put(look, wide, blink, brow)
        for (q, w, fs), p in zip(self.W, (wb, wa)):
            sh = Vector((q * .215, .02, .40))
            tip = Vector(p) if p is not None else Vector((q * .235, .02, -.12))
            out = Vector((q * .15, -.02, -.03)) if p is not None else Vector((q * .06, -.03, 0))
            mid = (sh + tip) / 2 + out
            A.pts(w, [sh, sh.lerp(mid, .55), mid, mid.lerp(tip, .55), tip])
            d = (tip - mid).normalized()
            for i, f in enumerate(fs):
                side = Vector((0, 0, 1)).cross(d) if abs(d.z) < .9 else Vector((1, 0, 0))
                k = (i - 1.5) * .030
                A.pts(f, [mid.lerp(tip, .45) + side * k, tip + side * k * 1.6 + d * .02, tip + d * (.13 - .02 * abs(i - 1.5)) + side * k * 2.4])
            if self.nap and q < 0:
                self.nap.location = mid.lerp(tip, .30) + Vector((0, -.09, -.10)) if p is not None else (0, 0, -30)
        for q, l_, toes in self.L:
            ph = 0 if step is None else step + (0 if q < 0 else PI)
            dy = 0 if step is None else -.10 * math.sin(ph)
            up = 0 if step is None else .09 * max(0, math.cos(ph))
            A.pts(l_, [(q * .10, .02, .34 + bz), (q * .10, .06 + dy * .5, .18 + up), (q * .10, .0 + dy, .035 + up)])
            for i, o in enumerate(toes):
                o.location, o.rotation_euler = (q * .10, dy, .025 + up), (0, 0, (-.55, 0, .55, PI)[i])


class Flyer:
    """The same bird in the air: two wide dark wings in a flat V with fingers at the tips, a small red head. Looks to -y; span 2.0.
    put(t, loc, rot (Euler), s, vee, flap = angle, look, wide, blink, brow, jaw, tuck 0..1 = wings half shut, nod)."""

    def __init__(self, par=None, name="fly", face=True):
        E = self.E = K.empty(name, (0, 0, 0), par)
        K.tube("flb", [(0, -.26, .02), (0, -.12, 0), (0, .10, -.01), (0, .30, .01), (0, .44, .02)], .125, FEA(0), E, [.55, 1.05, 1.1, .7, .3])
        self.H = K.empty("flh", (0, -.33, .03), E)
        H, self.J, self.ey = _head(self.H)
        for i in range(9):
            a = 2 * PI * i / 9
            ball(FEA(2), E, (.070 * math.cos(a), -.25, .02 + .065 * math.sin(a)), (.045, .050, .045))
        for i in range(5):
            hb(FEA(1), E, (.050 * (i - 2), .52 - .012 * abs(i - 2), .02), (.030, .16, .007), (0, 0, -.13 * (i - 2)), bevel=.004)
        self.n, self.m = 22, 9
        self.W = []
        for q in (-1, 1):
            o = K.mesh("flw", np.zeros((self.n * self.m, 3)), OK.grid(self.n, self.m), FEA(0), E)
            o.modifiers.new("s", "SOLIDIFY").thickness = .022
            p = K.mesh("flw", np.zeros((self.n * self.m, 3)), OK.grid(self.n, self.m), FEA(2), E)
            p.modifiers.new("s", "SOLIDIFY").thickness = .016
            fs = [K.tube("flf", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .026, FEA(1), E, [1, .9, .3]) for _ in range(6)]
            self.W.append((q, o, p, fs))
        for q in (-1, 1):
            K.tube("fll", [(q * .06, .16, -.08), (q * .06, .32, -.10), (q * .06, .42, -.08)], .016, K.pbr("g_leg", (.62, .40, .16), .6, coat=.3), E, [1.2, 1, .7])

    def put(self, t, loc=(0, 0, 0), rot=(0, 0, 0), s=1., vee=.22, flap=0., look=(0, 0), wide=.7, blink=9., brow=.3, jaw=0., tuck=0., nod=0., yaw=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (s,) * 3
        self.H.rotation_euler = (nod, 0, yaw)
        self.J.rotation_euler.x = -.75 * jaw
        self.ey.put(look, wide, blink, brow)
        u, v = np.meshgrid(np.linspace(0, 1, self.n), np.linspace(0, 1, self.m))
        L_ = .80 * (1 - .45 * tuck)
        for q, o, p, fs in self.W:
            ang = vee + flap * u + .10 * math.sin(1.3 * t + q) * u * .3
            x = .09 + L_ * u * np.cos(ang)
            z = .05 + L_ * u * np.sin(ang) + .030 * np.sin(PI * v)
            ch = .34 * (1 - .28 * u ** 2)
            y = -.14 - .05 * np.sin(PI * u) + .30 * tuck * u + ch * v
            A.put(o, np.stack([q * x, y, z], -1).reshape(-1, 3))
            A.put(p, np.stack([q * (.09 + (x - .09) * .96), y + ch * .28 + .02, z - .022], -1).reshape(-1, 3))
            a1 = vee + flap
            for i, f in enumerate(fs):
                e = Vector((q * (.09 + L_ * .97 * math.cos(a1)), -.14 + .30 * tuck + .245 * i / 5, .06 + L_ * .97 * math.sin(a1)))
                d = Vector((q * math.cos(a1) * (1 - .35 * tuck), -.28 + .17 * i + .5 * tuck, math.sin(a1) + .22)).normalized()
                k = .30 - .025 * abs(i - 1.5)
                A.pts(f, [e - d * .06, e + d * k * .55, e + d * k + Vector((0, 0, .025))])


# ---------------------------------------------------------------- the scholars' things
def mjar(kind=3, par=None, s=1., lid=True, m=None):
    """A jar .36 high with a piece of meat in honey-coloured spirit. Returns (E, piece)."""
    E = K.empty("mjr", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("mjr", [(0, .004), (.125, .004), (.135, .03), (.135, .27), (.105, .32), (.105, .345)], K.pbr("g_jar", (.80, .86, .64), .04, coat=1., alpha=.07), E, n=60)
    cyl(m or K.pbr("g_spr", (.76, .50, .14), .05, alpha=.13, coat=1.), E, (0, 0, .135), .127, .24)
    p = steak(kind, E, .62)
    p.location = (0, .02, .14)
    if lid:
        V.lathe("crk", [(0, .335), (.095, .335), (.105, .40), (0, .405)], K.pbr("g_crk", (.52, .34, .15), .9, bump=1.2, bscale=40), E, n=40)
    hb(L0.PAPR(), E, (0, -.137, .045), (.060, .003, .025), bevel=.001)
    return E, p


class Scope:
    """A brass microscope 1.2 high that bends its neck: put(t, loc, rot, s, nod, focus). The stage is at z = .46."""

    def __init__(self, par=None):
        E = self.E = K.empty("sco", (0, 0, 0), par)
        go, bk = BRAS(), K.pbr("f_blk", (.030, .028, .020), .6)
        V.lathe("sco", [(0, .0), (.34, .0), (.35, .04), (.30, .075), (.09, .10), (.07, .18), (0, .18)], bk, E, n=70)
        K.tube("sco", [(0, .10, .14), (0, .26, .40), (0, .30, .70), (0, .16, .92)], .050, bk, E, [1.1, 1, 1, .9])
        cyl(go, E, (0, 0, .46), .20, .030, n=60)
        cyl(INK(), E, (0, 0, .477), .040, .006, n=30)
        o = cyl(IVOR(), E, (0, -.02, .27), .11, .022, (.7, 0, 0), n=50)
        T_ = self.T = K.empty("sct", (0, 0, .92), E)
        V.lathe("sct", [(.0, -.36), (.030, -.36), (.042, -.28), (.065, -.26), (.070, -.02), (.085, 0), (.085, .22), (.070, .24), (.070, .36), (.092, .38), (.088, .43), (.06, .44)], go, T_, n=60)
        for z in (-.14, .06, .30):
            ring(bk, T_, (0, 0, z), .078 if z < 0 else .088, .008)
        for q in (-1, 1):
            self.kn = cyl(go, E, (q * .10, .28, .60), .075, .05, (0, PI / 2, 0), n=40)

    def put(self, t, loc=(0, 0, 0), rot=0., s=1., nod=0., focus=0.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, (0, 0, rot), (s,) * 3
        self.T.location.z = .92 + .04 * focus
        self.T.rotation_euler.x = nod


class Star:
    """A star for restaurants, brass, .5 wide, faces -y: put(loc, rot, s)."""

    def __init__(self, par=None, m=None):
        E = self.E = K.empty("sta", (0, 0, 0), par)
        p = [((.25 if i % 2 == 0 else .115) * math.sin(PI * i / 5), (.25 if i % 2 == 0 else .115) * math.cos(PI * i / 5)) for i in range(10)]
        v = [(x, 0, z) for x, z in p] + [(0, -.07, 0), (0, .07, 0)]
        K.mesh("sta", v, [(i, (i + 1) % 10, 10) for i in range(10)] + [((i + 1) % 10, i, 11) for i in range(10)], m or BRAS(), E, smooth=False)

    def put(self, loc, rot=(0, 0, 0), s=1.):
        self.E.location, self.E.rotation_euler, self.E.scale = loc, rot, (max(s, 1e-4),) * 3


# ---------------------------------------------------------------- small helpers of the scenes
def yard(seed=3, house=(-4.2, 13.5), hrot=.25, trees=((5.4, 13.5, 1.25, 1), (7.6, 16, 1.5, 2)), fen=((1.2, 9.5, 12.0),), hs=1.15):
    """Mrs. Crouch's yard; returns h(x, y)."""
    h = meadow(-.03, seed)
    if house:
        farmhouse((house[0], house[1], h(*house) - .05), hs, hrot)
    for x, y, s, k in trees:
        tree((x, y, h(x, y) - .05), s, k)
    for a, b, y in fen:
        fence(a, b, y, int(abs(b - a) * 1.4) + 2)
    return h


def plate(par=None, s=1., m=None):
    """A plate .6 wide that lies on z = 0."""
    o = V.lathe("plt", [(0, .012), (.17, .012), (.29, .045), (.30, .055), (.29, .058), (.17, .026), (0, .026)], m or IVOR(), par, n=80)
    o.scale = (s,) * 3
    return o


def rtable(loc=(0, 0, 0), r=.62, h=.72, cloth=True):
    """A round table with a cloth in folds."""
    E = K.empty("rtb", loc)
    if cloth:
        n, m = 90, 12
        a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, m))
        q = np.maximum(0, v - .45) / .55
        rr = np.where(v < .45, r * v / .45, r + (.02 + .06 * q) * (1 + .6 * np.sin(9 * a)) * (q > 0))
        z = np.where(v < .45, h, h - .46 * q)
        K.mesh("rtb", np.stack([rr * np.cos(a), rr * np.sin(a), z], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("g_clo", (.62, .20, .055), .9, bump=.4, bscale=40), E)
    else:
        cyl(O.WOOD(1), E, (0, 0, h - .025), r, .05, n=70)
    V.lathe("rtl", [(.30, 0), (.28, .04), (.06, .09), (.05, h - .04)], O.WOOD(2), E, n=50)
    return E


class Puff:
    """A round puff of dust, flour or steam: put(t0..1, loc, s)."""

    def __init__(self, n=14, col=(.62, .50, .28), alpha=.55, seed=1):
        r = random.Random(seed)
        self.o = [(ball(K.pbr("g_pf%d%d" % (int(col[0] * 99), int(col[1] * 99)), col, .95, alpha=alpha), None, (0, 0, -30), .1), 2 * PI * i / n + r.uniform(-.2, .2), r.uniform(.5, 1.1), r.uniform(-.4, 1)) for i in range(n)]

    def put(self, u, loc=(0, 0, 0), s=1., flat=.6):
        for o, a, k, z in self.o:
            if 0 < u < 1:
                e = 1 - (1 - u) ** 3
                o.location = Vector(loc) + s * Vector((k * e * math.cos(a), k * e * math.sin(a) * .6, .5 * flat * e * (.3 + z)))
                o.scale = (s * (.06 + .20 * math.sin(PI * u ** .7)) * k,) * 3
            else:
                o.location = (0, 0, -30)


def cloud(par=None, s=1., seed=1, m=None):
    """One fat cream cloud about 2.4 wide."""
    E = K.empty("cld", (0, 0, 0), par)
    E.scale = (s,) * 3
    r = random.Random(seed)
    m = m or K.pbr("g_cld", (.80, .72, .52), .95, sss=.2, emit=(.9, .75, .45), es=.10)
    for i in range(11):
        x = -1.05 + .21 * i
        ball(m, E, (x, r.uniform(-.2, .2), r.uniform(-.08, .10)), r.uniform(.24, .34) * (1.45 - .9 * abs(x)))
    return E


def sheep(par=None, s=1.):
    """A sheep like a small cloud on four sticks, faces -y. Returns (E, eyes)."""
    E = K.empty("shp", (0, 0, 0), par)
    E.scale = (s,) * 3
    w = K.pbr("g_wol", (.80, .70, .48), .95, bump=1.2, bscale=18)
    r = random.Random(6)
    for i in range(34):
        a, b = r.uniform(0, 2 * PI), r.uniform(-.9, 1.3)
        ball(w, E, (.36 * math.cos(a) * math.cos(b), .42 * math.sin(a) * math.cos(b) + .05, .62 + .28 * math.sin(b)), r.uniform(.13, .19))
    d = K.pbr("g_shd", (.24, .135, .060), .8, bump=.4, bscale=30)
    ball(d, E, (0, -.44, .74), (.125, .16, .165), (.35, 0, 0))
    for q in (-1, 1):
        ball(d, E, (q * .17, -.36, .80), (.09, .03, .045), (0, q * .5, 0))
        for y in (-.18, .30):
            cyl(d, E, (q * .17, y, .19), .042, .38)
    for i in range(5):
        ball(w, E, (.05 * (i - 2), -.38, .93 - .01 * abs(i - 2)), .062)
    ey = Eyes(E, (0, -.555, .80), .62, .10)
    return E, ey


def deer(par=None, s=1.):
    """A deer, faces -y, 1.5 high with its antlers. Returns (E, head, eyes)."""
    E = K.empty("der", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, c = K.pbr("g_der", (.42, .215, .070), .9, bump=.6, bscale=40), K.pbr("g_dec", (.76, .62, .38), .9, bump=.5, bscale=40)
    ball(m, E, (0, .12, .66), (.20, .38, .20))
    ball(c, E, (0, -.12, .62), (.13, .17, .15))
    for q in (-1, 1):
        for y in (-.12, .38):
            K.tube("der", [(q * .10, y, .56), (q * .11, y + .02, .28), (q * .11, y, .03)], .038, m, E, [1.3, .8, .8])
    K.tube("der", [(0, -.16, .72), (0, -.27, .92), (0, -.31, 1.08)], .085, m, E, [1.3, 1, .9])
    H = K.empty("drh", (0, -.33, 1.14), E)
    ball(m, H, (0, 0, 0), (.115, .125, .12))
    K.tube("der", [(0, -.05, -.02), (0, -.17, -.055), (0, -.24, -.065)], .068, m, H, [1.1, .85, .7])
    ball(INK(), H, (0, -.285, -.045), (.034, .024, .026))
    for q in (-1, 1):
        ball(m, H, (q * .17, .04, .06), (.10, .025, .050), (0, -q * .35, 0))
        K.tube("ant", [(q * .05, .03, .10), (q * .14, .05, .26), (q * .13, .04, .44)], .020, BONEW(), H, [1.2, 1, .5])
        K.tube("ant", [(q * .125, .05, .23), (q * .23, .03, .32), (q * .25, .02, .42)], .015, BONEW(), H, [1, 1, .5])
    ey = Eyes(H, (0, -.105, .030), .52, .115)
    return E, H, ey


def bear(par=None, s=1.):
    """A bear that stands on its hind legs, faces -y, 1.9 high. Returns (E, head, eyes, jaw, arms); arms = [(q, tube, paw)]."""
    E = K.empty("ber", (0, 0, 0), par)
    E.scale = (s,) * 3
    m, c = K.pbr("g_ber", (.155, .080, .034), .95, bump=1.3, bscale=24), K.pbr("g_bec", (.46, .29, .13), .9, bump=.8, bscale=30)
    ball(m, E, (0, .05, .82), (.46, .40, .60))
    ball(c, E, (0, -.17, .80), (.30, .22, .40))
    for q in (-1, 1):
        ball(m, E, (q * .24, .0, .24), (.19, .21, .28))
        ball(m, E, (q * .25, -.13, .07), (.14, .20, .075))
    H = K.empty("beh", (0, -.05, 1.50), E)
    ball(m, H, (0, 0, .08), (.31, .28, .28))
    ball(c, H, (0, -.24, .0), (.145, .15, .115))
    ball(INK(), H, (0, -.385, .055), (.052, .035, .038))
    J = ball(K.pbr("f_mth", (.14, .020, .004), .7), H, (0, -.335, -.055), (.07, .035, .012))
    for q in (-1, 1):
        ball(m, H, (q * .23, .04, .30), (.095, .05, .095))
        ball(c, H, (q * .23, .0, .30), (.055, .03, .055))
    ey = Eyes(H, (0, -.235, .155), .78, .12, brow=INK())
    R_ = [(q, K.tube("ber", [(0, 0, .1 * i) for i in range(4)], .125, m, E, [1.1, 1.05, 1., 1.]), ball(m, E, (0, 0, 0), (.135, .12, .14))) for q in (-1, 1)]
    return E, H, ey, J, R_


def bear_arms(R_, a, b):
    """a, b = the paws (screen right, screen left) in the bear's own space."""
    for (q, o, p), e in zip(R_, (b, a)):
        s, e = Vector((q * .36, -.02, 1.12)), Vector(e)
        A.pts(o, [s, s.lerp(e, .35) + Vector((q * .08, 0, 0)), s.lerp(e, .7) + Vector((q * .06, 0, -.02)), e])
        p.location = e


def frog(par=None, s=1., m=0):
    """A round pond frog for a choir, faces -y, .5 high. Returns (E, eyes, sac, mouth)."""
    E = K.empty("frg", (0, 0, 0), par)
    E.scale = (s,) * 3
    g = K.pbr("g_frg%d" % (m % 3), ((.16, .30, .045), (.30, .33, .050), (.095, .235, .105))[m % 3], .35, coat=.7, bump=.3, bscale=26)
    c = K.pbr("g_frc", (.72, .62, .30), .4, coat=.5)
    ball(g, E, (0, .03, .20), (.24, .21, .19))
    ball(c, E, (0, -.075, .17), (.19, .14, .155))
    ball(g, E, (0, -.05, .33), (.215, .17, .115))
    for q in (-1, 1):
        ball(g, E, (q * .20, .04, .10), (.12, .17, .095))
        K.tube("frg", [(q * .13, -.15, .14), (q * .16, -.21, .03)], .034, g, E)
        for k in (-1, 0, 1):
            ball(g, E, (q * .16 + .045 * k, -.255 + .01 * abs(k), .016), (.020, .034, .014))
        ball(g, E, (q * .105, -.055, .435), (.072, .062, .068))
    ey = Eyes(E, (0, -.095, .450), .62, .17)
    sac = ball(c, E, (0, -.185, .225), .02)
    mo = K.tube("frm", [(-.14, -.165, .335), (0, -.215, .305), (.14, -.165, .335)], .007, INK(), E, [.4, 1, .4])
    return E, ey, sac, mo
