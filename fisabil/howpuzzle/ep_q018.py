"""FS-Q018 «لغز الكعكة والقطعات الثلاث» — eight pieces of cake with three straight cuts.

Three vertical cuts through the centre give only six pieces. Two vertical cuts in a plus sign give four; the third
cut goes horizontally through the middle of the cake's height, turning each of the four into two: eight pieces.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None
import ep_h019 as H19

HIGHLIGHT = ["ثمانية", "ثماني", "ثلاث", "مستقيما", "ست", "الثالثة", "الجمع", "أربع", "أفقيا", "قطعتين",
             "قطعات", "خارج", "الصاروخ"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
ROOM2 = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
DUSK = {"bg": "grad:ff9a6a:ffd9a0", "clouds": True, "sun": (0.5, -0.6, 0.3)}

R, HC = 2.2, 1.4          # cake radius and height
TOP = HC + 0.2            # with icing


def table(S):
    K.PAL.update(sponge=(1.0, 0.86, 0.55), icing=(1.0, 0.55, 0.72), plate=(0.98, 0.98, 1.0), berry=(0.92, 0.12, 0.2))
    K.box("floor", (0, 0, -1.3), (60, 60, 0.6), "wood_d")
    K.cyl("table", (0, 0, -0.55), 5.2, 0.9, "wood", verts=48)
    K.cyl("tray", (0, 0, 0.05), 2.8, 0.1, "plate", verts=40)


def plates(S):
    S.plates = []
    for k in range(8):
        a = math.pi / 2 + 2 * math.pi * k / 8
        S.plates.append(K.cyl("pl%d" % k, (4.2 * math.cos(a), 4.2 * math.sin(a), 0.05), 0.55, 0.08, "plate", verts=24))


BERRY = [math.pi / 4 + q * math.pi / 2 for q in range(4)]


def piece(name, a0, a1, z0, z1, top):
    """one wedge of cake (sponge), with icing and its strawberries if it is a top piece."""
    root = K.empty(name, (0, 0, 0))
    seg = max(4, int(28 * (a1 - a0) / (2 * math.pi)))
    K.shell(name + "_s", R, R, z1 - z0, R - 0.001, "sponge", loc=(0, 0, z0), parent=root, a0=a0, a1=a1, seg=seg)
    if top:
        K.shell(name + "_i", R + 0.04, R + 0.04, 0.2, R + 0.039, "icing", loc=(0, 0, z1), parent=root, a0=a0, a1=a1,
                seg=seg)
        for j, c in enumerate(BERRY):
            cc = c if c >= a0 else c + 2 * math.pi
            if a0 <= cc < a1:
                K.sphere(name + "_b%d" % j, (1.5 * math.cos(c), 1.5 * math.sin(c), z1 + 0.35), 0.22, "berry",
                         parent=root, seg=12, rings=8)
    return root


def wedges(prefix, bounds, layers=1):
    """the cake cut along lines through the centre at the angles in bounds (each line gives two bounds);
    layers=2 also cuts it through the middle of its height. Returns [(root, centre angle, layer)]."""
    b = sorted(x % (2 * math.pi) for x in bounds)
    spans = [(0.0, 2 * math.pi)] if not b else [(b[i], b[(i + 1) % len(b)] + (2 * math.pi if i == len(b) - 1 else 0))
                                               for i in range(len(b))]
    out = []
    for i, (a0, a1) in enumerate(spans):
        for lay in range(layers):
            if layers == 1:
                z0, z1, top = 0.1, 0.1 + HC, True
            else:
                z0, z1, top = (0.1, 0.1 + HC / 2, False) if lay == 0 else (0.1 + HC / 2, 0.1 + HC, True)
            out.append((piece("%s%d_%d" % (prefix, i, lay), a0, a1, z0, z1, top), 0.5 * (a0 + a1), lay if layers == 2 else 1))
    return out


def cake(S, eight=True):
    """the cake at each stage: whole, then after every cut (pieces are separate objects only once they are cut)."""
    if eight:
        S.stages = [wedges("s0_", []), wedges("s1_", [0.0, math.pi]), wedges("s2_", [0.0, math.pi / 2, math.pi, 1.5 * math.pi]),
                    wedges("s3_", [0.0, math.pi / 2, math.pi, 1.5 * math.pi], layers=2)]
    else:
        lines = [math.pi / 2 + j * math.pi / 3 for j in range(3)]
        S.stages = [wedges("w%d_" % n, sum(([a, a + math.pi] for a in lines[:n]), [])) for n in range(4)]
    S.anchors.update(cake=(0, 0, TOP + 0.9), knife=(0, 0, TOP + 1.6))


def show_stage(S, n):
    for k, st in enumerate(S.stages):
        for o, _, _ in st:
            K.hide(o, k != n)


def stage_at(t, times):
    return sum(1 for x in times if t >= x)


def knife(S):
    K.PAL.update(blade=(0.82, 0.84, 0.9))
    S.kn = K.empty("knife", (0, 0, 6.0))
    K.box("kb", (0, 0, 0), (5.4, 0.05, 0.7), "blade", parent=S.kn)
    K.box("kh", (3.4, 0, 0.1), (1.6, 0.22, 0.4), "dark", parent=S.kn)
    S.cuts = []


def cut_line(name, ang, z, horiz=False):
    """thin ink line left by a cut: across the top (vertical cut) or round the side (horizontal cut)."""
    if horiz:
        return K.torus(name, (0, 0, z), R + 0.01, 0.025, "ink", seg=48, rseg=6)
    return K.box(name, (0, 0, z), (2 * R + 0.12, 0.05, 0.03), "ink", rot=(0, 0, ang))


def knife_at(S, t, cuts):
    """cuts: list of (t0, kind, ang): kind 'v' = straight down along angle ang; 'h' = horizontal pass."""
    kn = S.kn
    K.hide(kn, True)
    for t0, kind, ang in cuts:
        u = K.seg(t, t0, t0 + 0.7)
        if 0.0 < u < 1.0:
            K.hide(kn, False)
            if kind == "v":
                z = TOP + 1.8 - (TOP + 1.6) * K.ease(K.seg(u, 0.0, 0.7)) + 2.5 * K.ease(K.seg(u, 0.7, 1.0))
                kn.location = (0, 0, z)
                kn.rotation_euler = (0, 0, ang)
            else:
                x = -6.5 + 13.0 * K.ease(u)
                kn.location = (x, 0, 0.1 + HC / 2)
                kn.rotation_euler = (math.pi / 2, 0, 0)


def place(S, n, spread, lift):
    show_stage(S, n)
    for o, c, lay in S.stages[n]:
        o.location = (spread * math.cos(c), spread * math.sin(c), lift if lay == 1 and n == 3 else 0.0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # the cake, the guests' plates, three strokes of the knife
    def b0(S):
        table(S)
        plates(S)
        cake(S, True)
        knife(S)

    def a0(S, u, lt, t):
        place(S, 0, 0.0, 0.0)
        for k, p in enumerate(S.plates):
            g = K.seg(t, T.w(0, 5) + 0.07 * k, T.w(0, 5) + 0.07 * k + 0.25)
            p.location = (p.location[0], p.location[1], 0.05 + 0.4 * math.sin(math.pi * g))
        knife_at(S, t, [(T.w(2, 4), "v", 0.3), (T.w(2, 4) + 0.45, "v", 1.3), (T.w(2, 4) + 0.9, "v", 2.3)])
        K.cam_orbit((0, 0, 0.8), 13.5 - 1.0 * u, -20 + 30 * u, 34, 28)
    add(0.0, b0, a0, "cake", ROOM)
    def ap(S, u, lt, t):
        place(S, 0, 0.0, 0.0)
        K.hide(S.kn, True)
        K.cam_orbit((0, 0, 0.8), 13.5, -40 + 80 * u, 38, 28)
    add(T.l0(4), b0, ap, "pause", DARK)

    # the usual way: three cuts through the middle -> six
    def b1(S):
        table(S)
        cake(S, False)
        knife(S)
        S.lines = [cut_line("cl%d" % j, math.pi / 2 + j * math.pi / 3, 0.1 + HC + 0.22) for j in range(3)]

    def a1(S, u, lt, t):
        tc = [T.w(5, 3), T.w(5, 3) + 0.7, T.w(5, 3) + 1.4]
        knife_at(S, t, [(tc[j], "v", math.pi / 2 + j * math.pi / 3) for j in range(3)])
        for j, ln in enumerate(S.lines):
            K.hide(ln, t < tc[j] + 0.35)
        place(S, stage_at(t, [x + 0.35 for x in tc]), 0.55 * K.back_out(K.seg(t, T.w(6, 3), T.w(6, 3) + 0.5)), 0.0)
        K.cam_orbit((0, 0, 0.8), 12.0, -14 + 20 * u, 46, 28)
    add(T.l0(5), b1, a1, "six", ROOM2)

    # the trick: plus sign, then a horizontal pass, then lift the top layer
    def b2(S):
        table(S)
        plates(S)
        cake(S, True)
        knife(S)
        S.lines = [cut_line("cx", 0.0, 0.1 + HC + 0.22), cut_line("cy", math.pi / 2, 0.1 + HC + 0.22),
                   cut_line("ch", 0.0, 0.1 + HC / 2, horiz=True)]

    def a2(S, u, lt, t):
        tc = [T.w(8, 1), T.w(8, 1) + 0.8, T.w(10, 2)]
        knife_at(S, t, [(tc[0], "v", 0.0), (tc[1], "v", math.pi / 2), (tc[2], "h", 0.0)])
        for j, ln in enumerate(S.lines):
            K.hide(ln, t < tc[j] + 0.35 or t >= (T.w(9, 2) if j < 2 else T.w(11, 2)))
        spread = 0.35 * K.back_out(K.seg(t, T.w(9, 2), T.w(9, 2) + 0.5)) + 0.45 * K.ease(K.seg(t, T.l0(13), T.w(13, 2)))
        lift = 1.1 * K.back_out(K.seg(t, T.w(11, 2), T.w(11, 2) + 0.6))
        place(S, stage_at(t, [x + 0.35 for x in tc]), spread, lift)
        if t < T.l0(10):
            K.cam_orbit((0, 0, 0.9), 12.5, -10 + 14 * K.seg(t, T.l0(7), T.l0(10)), 44, 28)
        elif t < T.l0(13):
            K.cam_path(K.seg(t, T.l0(10), T.l0(13)), P((0, 0, 1.0), 13.0, -24, 16, 28), P((0, 0, 1.2), 12.0, -10, 20, 28))
        else:
            K.cam_orbit((0, 0, 1.0), 16.0, -10 + 40 * K.seg(t, T.l0(13), T.l1(14)), 42, 28)
    add(T.l0(7), b2, a2, "eight", ROOM)

    # teaser: tomorrow's booster comes down on its flame
    def bt(S):
        K.box("ground", (0, 0, -0.3), (200, 200, 0.6), "sand")
        H19.pad("tpad", (0, 0, 0), 12.0)
        S.b = H19.booster("tb", (0, 0, 9.0))
        H19.fins(S.b, 1.0)

    def at(S, u, lt, t):
        S.b["root"].location = (0, 0, H19.FOOT + 6.0 * (1 - K.ease_out(u)) + 1.0)
        H19.legs(S.b, K.seg(u, 0.5, 0.9))
        H19.flame(S.b, 1.0, t)
        K.cam_path(u, P((0, 0, 7.0), 27, -16, 4, 28), P((0, 0, 6.0), 24, -4, 6, 28))
    add(T.w(15, 4), bt, at, "teaser", DUSK)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="8 قطع بثلاث قطعات؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="emoji", t0=T.w(0, 3), t1=T.l1(0) + 0.1, code="1f382", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="8", anchor="cake", dy=-60, size=130, bg=W_)
    for j in range(3):
        add(type="card", t0=T.w(2, 4) + 0.45 * j, t1=T.l1(3) + 0.1, text=str(j + 1), x=0.32 + 0.18 * j, y=0.13,
            size=110, bg=R_)
    add(type="emoji", t0=T.w(2, 2), t1=T.l1(2) + 0.1, code="1f52a", x=0.82, y=0.25, size=120)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="6", x=0.4, y=0.13, size=130, bg=W_)
    add(type="emoji", t0=T.w(6, 3) + 0.2, t1=T.l1(6) + 0.1, code="274c", x=0.62, y=0.13, size=120)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="القطعة الثالثة", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="emoji", t0=T.w(8, 4), t1=T.l1(8) + 0.1, code="2795", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="4", x=0.5, y=0.13, size=130, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="أفقيا", x=0.5, y=0.13, size=110, bg=B)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="× 2", x=0.5, y=0.13, size=120, bg=G_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="4", x=0.35, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="4", x=0.65, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="8", x=0.5, y=0.13, size=140, bg=Y_)
    add(type="emoji", t0=T.w(14, 2), t1=T.l1(14) + 0.1, code="1f4a1", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: الصاروخ يعود", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    out = [("whoosh", 0.1), ("pop", T.w(0, 3))] + [("pop", T.w(0, 5) + 0.07 * k, -10) for k in range(0, 8, 2)]
    out += [("whoosh", T.w(2, 4) + 0.45 * j, -8) for j in range(3)]
    out += [("sting", T.l0(4)), ("stamp", T.l0(5))]
    out += [("whoosh", T.w(5, 3) + 0.7 * j, -8) for j in range(3)]
    out += [("groan", T.w(6, 3) + 0.2, -8), ("ding", T.w(7, 2)), ("whoosh", T.w(8, 1), -6), ("whoosh", T.w(8, 1) + 0.8, -6),
            ("pop", T.w(9, 2)), ("whoosh", T.w(10, 2), -4), ("boing", T.w(11, 2)), ("tick", T.w(12, 1)),
            ("tick", T.w(12, 4)), ("ding", T.w(13, 2)), ("ding", T.w(14, 2)), ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the pause; a stop before the trick; lifted when the top layer comes up."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(6), T.l0(7)), ("lift", T.w(11, 2), T.l1(12))]
