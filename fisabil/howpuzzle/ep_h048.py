"""FS-H048 «كيف تشق السفينة الجليد» — the icebreaker.

An icebreaker does not cut the ice: its raked, spoon-shaped bow slides up onto the ice edge and the ship's weight
breaks the ice from above; the hull pushes the broken pieces aside. If it gets stuck, heeling tanks on both sides
pump water from side to side quickly, so the ship rolls and breaks the ice around it. The hull steel is far
stronger than an ordinary ship's, and the strongest (nuclear) icebreakers break Arctic ice more than two metres
thick, opening a channel for the ships behind.

Side view: ship heading -x, water level z = 0, ice sheet top at z = ICE_T. Camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_q047 import icebreaker
except ImportError:      # post.py imports this file outside Blender
    K = PR = icebreaker = None

HIGHLIGHT = ["الجليد", "كاسحة", "مائله", "فوق", "وزنها", "الجانبين", "علقت", "خزانات", "المضخات", "فتتمايل",
             "أقوى", "المترين", "الطريق", "العصير"]

ICE = {"bg": "grad:bfe8ff:f4fbff", "clouds": False, "vignette": 0.2}
POLAR = {"bg": "grad:7fa8d8:e9f3ff", "clouds": False, "vignette": 0.25}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
ICE_T = 0.15
NSTRIP = 26
SW = 0.9            # strip width along x


def ice_field(S, x0=-26.0, width=10.0, gap=3.4):
    """ice strips ahead of the ship: each strip is two halves (left/right of the channel) that tip when broken."""
    S.strips = []
    for k in range(NSTRIP):
        x = x0 + SW * k
        pair = []
        for sd in (-1, 1):
            p = K.empty("ip%d_%d" % (k, sd > 0), (x, sd * 0.02, 0.0))
            K.box("ib%d_%d" % (k, sd > 0), (0, sd * gap / 4, ICE_T / 2 - 0.25), (SW - 0.06, gap / 2 - 0.05, 0.5),
                  "white", parent=p)
            pair.append(p)
        S.strips.append((x, pair))
    for sd in (-1, 1):
        K.box("shelf%d" % (sd > 0), (x0 + SW * NSTRIP / 2, sd * (gap / 2 + width / 2), ICE_T / 2 - 0.25),
              (SW * NSTRIP + 30, width, 0.5), "white")
    K.box("sea", (0, 0, -0.6), (200, 200, 1.0), "blue")


def break_ice(S, bow_x, t):
    """strips the bow has passed are cracked: halves tip down and slide to the sides."""
    for x, pair in S.strips:
        f = K.clamp((x - bow_x) / 1.6)
        for sd, p in zip((-1, 1), pair):
            p.rotation_euler = (sd * 0.55 * f, 0, 0.15 * sd * f)
            p.location = (x, sd * (0.02 + 0.9 * f), -0.25 * f)


def cup(name, loc, liquid="orange", level=0.7, r=0.9, h=1.8):
    g = K.empty(name, loc)
    K.shell(name + "_g", r, r * 1.08, h, 0.05, "glass", parent=g, cap="bottom", seg=28)
    liq = K.cyl(name + "_l", (0, 0, h * level / 2 + 0.06), r - 0.09, h * level, liquid, parent=g, verts=28)
    return g, liq


def spoon(name, loc, rot=(0, 0, 0)):
    g = K.empty(name, loc, rot=rot)
    K.cyl(name + "_h", (0, 0, 1.2), 0.06, 2.4, "grey", parent=g, verts=10)
    K.sphere(name + "_b", (0, 0, 0.0), 0.32, "grey", parent=g, scale=(0.7, 1.0, 0.35), seg=14, rings=8)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the ship rides up and the ice cracks under it ----------------
    def b0(S):
        ice_field(S)
        S.ship = icebreaker("ship", (0, 0, 0.55), s=1.0)
        S.anchors.update(ship=(0, 0, 4.0), bow=(-6.0, 0, 1.6))

    def ride(S, t, x_start, speed):
        x = x_start - speed * t
        S.ship.location = (x, 0, 0.55 + 0.12 * math.sin(2.1 * t))
        S.ship.rotation_euler = (0, -0.05 - 0.03 * math.sin(2.1 * t), 0)
        break_ice(S, x - 6.0, t)
        return x

    def a0(S, u, lt, t):
        x = ride(S, t, -1.0, 0.9)
        K.cam_orbit((x - 2.0, 0, 1.6), 19.0, -40 + 10 * u, 20, 28)
    add(0.0, b0, a0, "hook", ICE)

    # ---------------- side view: the spoon bow slides on, the weight breaks the ice ----------------
    def a1(S, u, lt, t):
        t0 = T.l0(2)
        x = ride(S, t - t0, -9.0, 0.75)
        climb = K.ease(K.seg(t, T.l0(3), T.l1(3))) * (1 - K.ease(K.seg(t, T.w(4, 3), T.w(4, 3) + 0.6)))
        S.ship.location.z += 0.55 * climb
        S.ship.rotation_euler = (0, -0.05 - 0.09 * climb, 0)
        K.cam_orbit((x - 3.0, 0, 1.4), 14.0, -10 + 4 * u, 12, 28)
    add(T.l0(2), b0, a1, "side", ICE)

    # ---------------- stuck? heeling tanks pump water side to side ----------------
    def b2(S):
        K.box("sea2", (0, 31.0, -0.6), (80, 60, 1.0), "blue")
        K.box("seawall", (0, 1.2, -4.0), (80, 0.4, 7.8), "navy")
        S.boat = K.empty("boat", (0, 0, 0))
        hp = [K.box("hb", (0, 0, -0.75), (4.6, 1.0, 0.3), "red", parent=S.boat)]
        for sd in (-1, 1):
            hp.append(K.box("hs%d" % (sd > 0), (sd * 2.62, 0, -0.1), (0.3, 1.0, 1.5), "red", rot=(0, sd * 0.5, 0),
                            parent=S.boat))
            hp.append(K.box("hw%d" % (sd > 0), (sd * 2.85, 0, 1.85), (0.3, 1.0, 2.5), "red", parent=S.boat))
        K.join(hp, "hullx")
        K.box("inside", (0, 0.45, 1.0), (5.4, 0.1, 3.8), "cream", parent=S.boat)
        K.box("deckx", (0, 0, 3.05), (6.1, 1.0, 0.12), "white", parent=S.boat)
        K.box("bridgex", (0, 0, 4.0), (3.0, 0.9, 1.8), "white", parent=S.boat)
        S.tanks = []
        for sd in (-1, 1):
            K.box("tk%d" % (sd > 0), (sd * 2.1, -0.05, 1.3), (0.9, 0.9, 2.2), "glass", parent=S.boat)
            S.tanks.append(K.box("tw%d" % (sd > 0), (sd * 2.1, -0.12, 0.3), (0.8, 0.9, 0.6), "n2", parent=S.boat))
        S.pipe = K.box("pipe", (0, -0.12, 0.05), (3.4, 0.2, 0.16), "yellow", parent=S.boat)
        K.box("pump", (0, -0.12, 0.3), (0.6, 0.4, 0.5), "dark", parent=S.boat)
        S.chunks = []
        for k in range(10):
            sd = -1 if k < 5 else 1
            c = K.box("ch%d" % k, (sd * (3.6 + 1.1 * (k % 5)), -0.3, 0.05), (1.0, 1.6, 0.5), "white",
                      rot=(0, 0.1 * (k % 3), 0))
            S.chunks.append(c)
        S.anchors.update(tanks=(-2.1, 0, 2.8), pump=(0, 0, 0.9))

    def a2(S, u, lt, t):
        tp = T.l0(8)
        w = 0.0
        if t >= tp:
            w = math.sin(2 * math.pi * (t - tp) / 2.2)
        for sd, tw in zip((-1, 1), S.tanks):
            lvl = 0.5 + 0.45 * sd * w
            tw.scale = (1, 1, max(0.05, lvl / 0.5 * 1.0))
            tw.location.z = 0.2 + 0.3 * tw.scale.z * 1.0 + 0.0
        roll = 0.16 * w if t >= T.l0(9) - 0.4 else 0.0
        S.boat.rotation_euler = (0, roll, 0)
        S.boat.location = (0, 0, -0.3)
        for k, c in enumerate(S.chunks):
            sd = -1 if k < 5 else 1
            f = K.clamp((t - T.w(9, 2) - 0.1 * (k % 5)) / 0.6) if t >= T.l0(9) else 0.0
            c.rotation_euler = (0, 0.1 * (k % 3) + sd * 0.7 * f, 0)
            c.location = (sd * (3.6 + 1.1 * (k % 5) + 0.8 * f), -0.3, 0.05 - 0.2 * f)
        K.cam_orbit((0, 0, 1.6), 17.0, -4 + 4 * u, 6, 28)
    add(T.l0(6), b2, a2, "tanks", POLAR)

    # ---------------- the steel: far stronger than an ordinary ship's ----------------
    def b3(S):
        K.box("thick", (-2.2, 0, 1.6), (2.4, 0.9, 3.2), "red", bevel=0.04)
        K.box("thin", (2.2, 0, 1.6), (2.4, 0.25, 3.2), "grey", bevel=0.02)
        K.box("base", (0, 0, -0.1), (12, 6, 0.2), "stone_d")
        S.anchors.update(thick=(-2.2, 0, 3.8), thin=(2.2, 0, 3.8))

    def a3(S, u, lt, t):
        K.cam_orbit((0, 0, 1.6), 15.0, -30 + 14 * u, 14, 28)
    add(T.l0(10), b3, a3, "steel", SOFT)

    # ---------------- the convoy: an open channel for the ships behind ----------------
    def b4(S):
        ice_field(S, x0=-30.0, width=14.0, gap=4.0)
        S.ship = icebreaker("lead", (0, 0, 0), s=1.0)
        S.cargo = K.empty("cargo", (14, 0, 0))
        K.poly_prism("cg_h", [(-5, 0), (6, 0), (6.4, 1.6), (-5.6, 1.6)], 2.4, "navy", loc=(0, 1.2, -0.8),
                     rot=(math.pi / 2, 0, 0), parent=S.cargo)
        for k in range(4):
            K.box("cn%d" % k, (-3 + 2.2 * k, 0, 1.4), (2.0, 2.0, 1.0), ("orange", "green", "yellow", "red")[k],
                  parent=S.cargo)
        K.box("cg_b", (5.0, 0, 2.2), (1.4, 2.0, 2.0), "white", parent=S.cargo)
        S.anchors.update(lead=(0, 0, 4.4), channel=(8, 0, 1.0))

    def a4(S, u, lt, t):
        t0 = T.l0(11)
        x = -2.0 - 0.9 * (t - t0)
        S.ship.location = (x, 0, 0.55)
        S.cargo.location = (x + 14.0, 0, 0.4)
        break_ice(S, x - 6.0, t)
        K.cam_orbit((x + 5.0, 0, 1.4), 25.0, -40 + 12 * u, 30, 28)
    add(T.l0(11), b4, a4, "convoy", POLAR)

    # ---------------- teaser: a spoon of juice and a glass of water ----------------
    def bt(S):
        cup("juice", (-1.3, 0, 0), "orange")
        cup("water", (1.3, 0, 0), "n2")
        S.sp = spoon("spoon", (0, -0.2, 2.6), rot=(0, 0.5, 0))
        K.box("table", (0, 0, -0.15), (8, 4, 0.3), "wood")

    def at(S, u, lt, t):
        S.sp.location = (-1.0 + 2.0 * K.ease(K.seg(t, T.w(13, 4) + 0.3, T.w(13, 4) + 1.4)), -0.2,
                         2.6 + 0.5 * math.sin(math.pi * K.seg(t, T.w(13, 4) + 0.3, T.w(13, 4) + 1.4)))
        K.cam_orbit((0, 0, 1.0), 9.5, -12 + 10 * u, 40, 28)
    add(T.w(13, 4), bt, at, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 6), text="فوق الجليد!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="كاسحة الجليد", anchor="ship", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="مقدمتها مائلة", anchor="bow", dy=-80, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="وزنها الهائل", x=0.5, y=0.13, size=105, bg=R)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="إلى الجانبين", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="خزانات الماء", anchor="tanks", dy=-60, size=95, bg=B)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="المضخات", anchor="pump", dy=60, size=100, bg=Y_)
    add(type="card", t0=T.w(9, 0), t1=T.l1(9) + 0.1, text="فتتمايل السفينة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="فولاذ جسمها", anchor="thick", dy=-40, size=90, bg=R)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="السفن العادية", anchor="thin", dy=-40, size=90, bg=W_)
    add(type="card", t0=T.w(11, 6), t1=T.l1(11) + 0.1, text="يتجاوز المترين", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="فتفتح الطريق", anchor="channel", dy=-60, size=100, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: ملعقة العصير وكوب الماء", x=0.5, y=0.14,
        size=86, bg=W_)
    return O


def sfx(T):
    return [("rumble", 0.1, -10), ("clang", T.w(0, 6), -8), ("pop", T.w(1, 1)), ("pop", T.w(2, 1)),
            ("whoosh", T.l0(3), -8), ("boom", T.w(4, 3), -6), ("thud", T.w(5, 3), -6), ("groan", T.l0(6), -10),
            ("pop", T.w(7, 2)), ("pump", T.w(8, 1), -8), ("pour", T.w(8, 1), -10), ("rumble", T.w(9, 0), -8),
            ("clang", T.w(10, 1), -6), ("riser", T.l0(11), -10), ("ding", T.w(12, 1)), ("ding", T.l0(13)),
            ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut on 'what if it gets stuck?'; lift when the ship rocks free."""
    return [("cut", T.l0(6) - 0.4, T.l0(6) + 0.2), ("muffle", T.l0(6) + 0.2, T.l1(8)), ("lift", T.l0(9), T.l1(9))]
