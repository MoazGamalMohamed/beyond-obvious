"""FS-Q066 «لغز الكؤوس والحركة الواحدة» — six glasses, touch one (Apr 29).

Fact check (Dec 21 2026): classic lateral-thinking puzzle (in old puzzle books, e.g. Dudeney-style collections):
six glasses in a row, the first three full and the last three empty; make them alternate full / empty by touching
only one glass. Moving one glass to another place in the row never gives the pattern (checked by _check). Pick up the second glass, pour its water into the fifth glass and put
it back: full, empty, full, empty, full, empty.

Glasses are counted from the RIGHT (Arabic reading order): glass 1 is at x = +2.5, glass 6 at x = -2.5.
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["كؤوس", "ممتلئة", "فارغة", "تتناوب", "واحدة", "تحرك", "ينجحون", "ماءها", "الثانية", "الخامسة",
             "أعدها", "فقط", "خارج", "الكرة"]

TABLE = {"bg": "grad:ff8f6a:ffe6c4", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
MINT = {"bg": "grad:2f7f6a:c8f2e0", "clouds": False, "vignette": 0.25}
HARBOUR = {"bg": "sky", "clouds": True, "sun": (-0.4, -0.6, 0.7)}

GX = [2.5 - 1.0 * i for i in range(6)]      # glass i (0-based; glass 1 = i 0) at x = GX[i]
START = [1, 1, 1, 0, 0, 0]
GOAL = [1, 0, 1, 0, 1, 0]


def _check():
    """pouring glass 2 into glass 5 gives the goal; sliding any one glass never does."""
    s = START[:]
    s[4], s[1] = 1, 0
    assert s == GOAL
    for i in range(6):
        rest = START[:i] + START[i + 1:]
        for j in range(6):
            assert rest[:j] + [START[i]] + rest[j:] != GOAL


_check()


def glass(S, i, full, x=None, y=0.0, scale=1.0, name="g"):
    """a glass on its own pivot (base centre) with water that fills from the bottom (level 0..1)."""
    x = GX[i] if x is None else x
    g = K.empty("%s%d" % (name, i), (x, y, 0.0), scale=scale)
    # a clear glass, drawn as its back wall, its rim and its base, so the water inside is always in view
    K.shell("%sw%d" % (name, i), 0.36, 0.42, 1.2, 0.04, "glass", parent=g, a0=0.0, a1=math.pi, seg=16)
    K.torus("%sr%d" % (name, i), (0, 0, 1.2), 0.40, 0.03, "glass", parent=g, seg=32, rseg=6)
    K.cyl("%sb%d" % (name, i), (0, 0, 0.03), 0.37, 0.06, "glass", parent=g, verts=24)
    lv = K.empty("%sl%d" % (name, i), (0, 0, 0.04), parent=g)
    K.cyl("%sq%d" % (name, i), (0, 0, 0.5), 0.33, 1.0, "n2", parent=lv, verts=24)
    lv.scale.z = 1.0 if full else 0.001
    return g, lv


def table(S):
    K.box("table", (0, 0.3, -0.1), (9.0, 4.0, 0.2), "wood", bevel=0.05)
    K.box("floor", (0, 0, -3.0), (60, 60, 0.2), "wood_d")


def row(S):
    S.g, S.lv = [], []
    for i in range(6):
        g, lv = glass(S, i, START[i])
        S.g.append(g)
        S.lv.append(lv)
        S.anchors["g%d" % i] = (GX[i], 0.0, 1.6)


def set_levels(S, lev):
    for lv, v in zip(S.lv, lev):
        lv.scale.z = max(0.001, v)


def cam_front(u=0.0, z=3.0):
    K.cam_look((0.6 - 1.2 * u, -14.0, z + 2.5), (0.0, 0.0, 0.9), 24)


def sph(lat, lon, R):
    return (R * math.cos(lat) * math.cos(lon), R * math.cos(lat) * math.sin(lon), R * math.sin(lat))


def patch(name, R, w, h, m, n=10, loc=(0, 0, 0), rot=(0, 0, 0)):
    """spherical triangle (same construction as ep_h067.patch)."""
    import bpy
    w, h = math.radians(w), math.radians(h)
    A, B, C = sph(0, -w, 1), sph(0, w, 1), sph(h, 0, 1)
    idx, verts, faces = {}, [], []
    for i in range(n + 1):
        for j in range(n + 1 - i):
            k = n - i - j
            p = [(i * A[c] + j * B[c] + k * C[c]) / n for c in range(3)]
            s = math.sqrt(sum(q * q for q in p))
            idx[i, j] = len(verts)
            verts.append(tuple(R * q / s for q in p))
    for i in range(n):
        for j in range(n - i):
            faces.append((idx[i, j], idx[i + 1, j], idx[i, j + 1]))
            if i + j < n - 1:
                faces.append((idx[i + 1, j], idx[i + 1, j + 1], idx[i, j + 1]))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    return K._obj(name, me, m, loc, rot, None, smooth=True)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- six glasses; the first three full ----------------
    def b0(S):
        table(S)
        row(S)

    def a0(S, u, lt, t):
        for i, g in enumerate(S.g):
            s = K.back_out(K.seg(t, 0.15 + 0.12 * i, 0.55 + 0.12 * i))
            g.scale = (s, s, s)
        fill = K.ease(K.seg(t, T.l0(1), T.w(1, 2) + 0.2))
        set_levels(S, [fill, fill, fill, 0, 0, 0])
        cam_front(u)
    add(0.0, b0, a0, "row", TABLE)

    # ---------------- the goal: full and empty take turns (shelf shows the target) ----------------
    def b2(S):
        table(S)
        row(S)
        K.box("shelf", (0, 2.6, 3.0), (6.8, 0.9, 0.12), "wood_d", bevel=0.03)
        S.tg = []
        for i in range(6):
            g, lv = glass(S, i, GOAL[i], x=GX[i] * 0.8, y=2.6, scale=0.6, name="t")
            g.location.z = 3.06
            S.tg.append(g)
        S.anchors["shelf"] = (0, 2.6, 4.2)
        S.ring = K.torus("ring", (GX[0], 0.0, 0.02), 0.6, 0.06, "yellow", seg=32, rseg=6)

    def a2(S, u, lt, t):
        for i, g in enumerate(S.tg):
            s = 0.6 * K.back_out(K.seg(t, T.w(2, 2) + 0.1 * i, T.w(2, 2) + 0.1 * i + 0.4))
            g.scale = (s, s, s)
        # «touch one glass»: a ring hops along the row, never stopping (no hint)
        on = t >= T.l0(3)
        K.hide(S.ring, not on)
        if on:
            k = (lt * 3.0) % 6.0
            S.ring.location = (GX[0] - k, 0.0, 0.02 + 0.25 * abs(math.sin(math.pi * k)))
        K.cam_look((0.3 - 0.6 * u, -15.0, 6.0), (0.0, 1.0, 1.8), 24)
    add(T.l0(2), b2, a2, "goal", TABLE)

    def a5(S, u, lt, t):
        for g in S.tg:
            g.scale = (0.6, 0.6, 0.6)
        K.hide(S.ring)
        K.cam_look((0.0, -15.0, 6.5 - u), (0.0, 1.0, 1.8), 24)
    add(T.l0(5), b2, a5, "pause", DARK)

    # ---------------- most people move glasses, and fail ----------------
    def b6(S):
        table(S)
        row(S)
        S.b = K.Bean("p", (0.0, 2.2, 0.0), body="orange", h=1.0, rot=math.pi)

    def a6(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(6, 3), T.w(6, 4) + 0.4))
        x = K.mix(GX[2], -3.5, f)
        S.g[2].location = (x, 0.0, 1.2 * math.sin(math.pi * f))
        fail = t >= T.w(6, 5)
        S.b.pose(t, brow=-0.8 if fail else 0.3, mouth=0.4 if fail else 0.0, arms=(1.4, 1.4) if fail else (0.3, 0.3))
        if fail:
            S.g[2].rotation_euler = (0, 0.12 * math.sin(lt * 30), 0)
        cam_front(u, 3.4)
    add(T.l0(6), b6, a6, "move", TABLE)

    # ---------------- the trick: move the water, not the glass ----------------
    def b7(S):
        table(S)
        row(S)
        S.stream = K.cyl("stream", (0, 0, 0), 0.07, 1.0, "n2", verts=10)
        S.anchors.update(g1=(GX[1], 0.0, 1.8), g4=(GX[4], 0.0, 1.8))

    def pour(S, t, ta, tb, tc, td):
        """lift glass 2 (ta..tb), pour into glass 5 (tb..tc), put it back empty (tc..td)."""
        g = S.g[1]
        up = K.ease(K.seg(t, ta, tb))
        back = K.ease(K.seg(t, tc, td))
        over = (GX[4] + 0.75, 0.0, 1.55)
        if t < tc:
            pos = K.mix((GX[1], 0.0, 0.0), over, up)
            tilt = -1.9 * K.ease(K.seg(t, tb - 0.3, tb + 0.4))
        else:
            pos = K.mix(over, (GX[1], 0.0, 0.0), back)
            tilt = -1.9 * (1 - K.ease(K.seg(t, tc, tc + 0.4)))
        g.location = pos
        g.rotation_euler = (0, tilt, 0)
        f = K.seg(t, tb, tc - 0.2)
        set_levels(S, [1, 1 - f, 1, 0, f, 0])
        flowing = 0.0 < f < 1.0
        K.hide(S.stream, not flowing)
        if flowing:
            lx = pos[0] + (-0.42 * math.cos(tilt) + 1.2 * math.sin(tilt))
            lz = pos[2] + (0.42 * math.sin(tilt) + 1.2 * math.cos(tilt))
            z1 = 0.1 + 0.9 * f
            S.stream.location = (lx, 0.0, (lz + z1) / 2)
            S.stream.scale = (1, 1, max(0.01, lz - z1))

    def a7(S, u, lt, t):
        set_levels(S, START)
        K.hide(S.stream)
        S.g[1].location.z = 0.15 * abs(math.sin(lt * 6)) if t >= T.w(7, 5) else 0.0
        K.cam_look((GX[1] + 0.5, -7.5, 4.0), (GX[1] - 0.3, 0.0, 0.7), 30)
    add(T.l0(7), b7, a7, "trick", MINT)

    def a8(S, u, lt, t):
        pour(S, t, T.w(8, 0), T.w(8, 3), T.l1(8) + 0.1, T.l1(9))
        cam_front(0.3 * u, 3.2)
    add(T.l0(8), b7, a8, "pour", TABLE)

    # ---------------- full, empty, full, empty ----------------
    def a10(S, u, lt, t):
        set_levels(S, GOAL)
        K.hide(S.stream)
        for i, g in enumerate(S.g):
            tw = T.w(10, 2 + i) if i < 4 else T.w(10, 5) + 0.3 * (i - 3)
            g.location = (GX[i], 0.0, 0.35 * math.sin(math.pi * K.seg(t, tw, tw + 0.35)))
        K.cam_look((0.0, -14.0 - 1.5 * u, 5.5 + 0.5 * u), (0.0, 0.0, 0.9), 24)
    add(T.l0(10), b7, a10, "alternate", TABLE)

    # ---------------- only the second glass was touched ----------------
    def b11(S):
        table(S)
        row(S)
        set_levels(S, GOAL)
        K.torus("ring", (GX[1], 0.0, 0.02), 0.62, 0.07, "yellow", seg=32, rseg=6)

    def a11(S, u, lt, t):
        S.g[1].location.z = 0.2 * abs(math.sin(lt * 5))
        K.cam_look((GX[1] + 1.0 - u, -10.0, 4.5), (GX[1] - 1.2, 0.0, 0.7), 26)
    add(T.l0(11), b11, a11, "touched", TABLE)

    # ---------------- sometimes the answer is outside what you imagined ----------------
    def b12(S):
        table(S)
        row(S)
        set_levels(S, GOAL)
        cage = []
        for (x0, z0, x1, z1) in [(-3.3, 0, 3.3, 0), (-3.3, 1.6, 3.3, 1.6), (-3.3, 0, -3.3, 1.6), (3.3, 0, 3.3, 1.6)]:
            cage.append(K.cyl_between("cg%d%d" % (x0 > 0, z0 > 0), (x0, -0.7, z0), (x1, -0.7, z1), 0.04, "dark",
                                      verts=6))
        S.drop = K.sphere("drop", (GX[1], 0.0, 1.0), 0.18, "n2", scale=(1, 1, 1.3))
        S.b = K.Bean("p", (4.6, -0.6, 0.0), body="orange", h=1.0, rot=math.radians(30))
        S.bulb = K.sphere("bulb", (4.6, -0.6, 2.4), 0.25, "grey", seg=14, rings=8)

    def a12(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(12, 2) - 0.3, T.l1(12)))
        S.drop.location = (GX[1] + 1.2 * f, -1.8 * f, 1.0 + 1.6 * math.sin(math.pi * min(1, f * 1.2)))
        on = t >= T.w(12, 2)
        S.bulb.active_material = K.mat("yellow" if on else "grey")
        S.b.pose(t, brow=0.7 if on else 0.0, mouth=0.5 if on else 0.0)
        K.cam_look((1.0, -16.0, 5.0), (1.0, 0.0, 1.2), 24)
    add(T.l0(12), b12, a12, "outside", MINT)

    # ---------------- teaser: roofs cut from a sphere ----------------
    def b13(S):
        K.box("sea", (0, 0, -0.3), (400, 400, 0.6), "n2")
        K.box("podium", (0, 0, 0.5), (16.0, 9.0, 1.0), "stone")
        K.sphere("ball", (4.0, 12.0, 8.0), 7.4, "blue", seg=40, rings=20)
        S.p = []
        for k, (x, w, h) in enumerate([(-3.0, 26, 56), (0.4, 21, 46), (3.2, 17, 37)]):
            d = 7.5 * math.cos(math.radians(w))
            S.p.append((patch("tp%d" % k, 7.5, w, h, "cream", n=10), (x - d, 0.0, 1.0)))

    def a13(S, u, lt, t):
        for k, (o, end) in enumerate(S.p):
            f = K.ease(K.seg(t, T.w(13, 7) + 0.2 * k, T.w(13, 7) + 0.2 * k + 1.0))
            o.location = K.mix((4.0, 12.0, 8.0), end, f)
            o.rotation_euler = (0, 0, -1.2 + 0.4 * k + (1.2 - 0.4 * k) * f)
        K.cam_look((-20.0, -20.0, 10.0), (1.0, 3.0, 4.0), 26)
    add(T.w(13, 5), b13, a13, "teaser", HARBOUR)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="ست كؤوس", x=0.5, y=0.12, size=125, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="ممتلئة", anchor="g1", dy=-50, size=95, bg=B)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="فارغة", anchor="g4", dy=-50, size=95, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="تتناوب", anchor="shelf", dy=-40, size=110, bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(4) + 0.1, text="كأسا واحدة", x=0.5, y=0.13, size=110, bg=R)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="2753", x=0.5, y=0.24, size=120)
    add(type="emoji", t0=T.l0(5), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="نقل الكؤوس", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.w(6, 5), t1=T.l1(6) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="بل ماءها!", x=0.5, y=0.13, size=125, bg=Y_)
    for i in range(6):
        add(type="text", t0=T.l0(8), t1=T.l1(9) + 0.1, text=str(i + 1), anchor="g%d" % i, dy=-20, size=80,
            fill=Y_ if i in (1, 4) else W_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="الثانية", x=0.68, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="الخامسة", x=0.32, y=0.13, size=100, bg=B)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="فارغة", x=0.5, y=0.22, size=110, bg=W_)
    add(type="emoji", t0=T.w(10, 5), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.14, size=130)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="الكأس الثانية فقط", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="خارج ما تخيلت", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 5), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.6, text="سقوف دار الأوبرا", x=0.5, y=0.14, size=105, bg=W_)
    return O


def sfx(T):
    s = [("whoosh", 0.05, -10)] + [("pop", 0.15 + 0.12 * i, -6) for i in range(6)]
    s += [("pour", T.l0(1), -8), ("ding", T.w(2, 2)), ("boing", T.l0(3), -10), ("sting", T.l0(4)),
          ("countdown", T.l0(5), -10), ("whoosh", T.w(6, 3), -8), ("buzz", T.w(6, 5), -6), ("ding", T.w(7, 5)),
          ("whoosh", T.w(8, 0), -8), ("pour", T.w(8, 3)), ("splash", T.l1(8) - 0.3, -8), ("thud", T.l1(9) - 0.2, -10)]
    s += [("pop", T.w(10, 2 + i), -4) for i in range(4)]
    s += [("ding", T.w(10, 5) + 0.6), ("pop", T.w(11, 2)), ("ding", T.w(12, 2)), ("ding", T.l0(13)),
          ("whoosh", T.w(13, 7), -6)]
    return s


def music_cues(T):
    return [(0.0, "Fluffing_a_Duck.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled through the pause; dead stop before «the trick»; lift on the alternating row."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l0(7) - 0.4, T.l0(7)), ("lift", T.l0(10), T.l1(10))]
