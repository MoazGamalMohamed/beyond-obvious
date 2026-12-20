"""FS-H038 «كيف نقل الرومان الماء فوق الوادي» — the Pont du Gard (southern France), built by the Romans about
2000 years ago to carry water to Nimes. The whole channel is about 50 km long, with no pumps: water runs by
gravity because the channel slopes, but very gently (a span, about 25 cm, per km). At the Gardon valley the slope
had to be kept, so the channel was lifted on three tiers of arches (about 50 m high). The big stones of the
arches hold without mortar, and the bridge still stands.
"""
import math
import random

try:
    import kit3d as K
    import fbk as F
    import props as P
except ImportError:      # post.py imports this file outside Blender
    K = F = P = None

HIGHLIGHT = ["للماء", "غار", "ألفي", "نيم", "خمسين", "مضخات", "بالجاذبيه", "يرى", "شبر", "الميل", "ثلاث", "مترا",
             "ملاط", "اليوم", "الشطرنج"]

SKY = {"bg": "grad:7fd3ff:fff4d6", "clouds": True, "sun": (0.5, -0.6, 0.7)}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:fff0c8:ffd0e0", "clouds": False, "vignette": 0.25}
DUSK = {"bg": "grad:ffb070:7a5cff", "clouds": True, "sun": (0.7, -0.4, 0.3), "vignette": 0.2}

CH_Z = 16.9      # water level in the channel (aqueduct frame)


def flow(name, n, x0, x1, z, m="white", y=0.0):
    """small foam dashes that ride the water from x0 to x1."""
    return [(K.box("%s%d" % (name, k), (0, y, z), (0.5, 0.5, 0.06), m), k / n) for k in range(n)], (x0, x1)


def place_flow(fl, t, speed=0.12):
    dashes, (x0, x1) = fl
    for o, ph in dashes:
        o.location.x = x0 + ((t * speed + ph) % 1.0) * (x1 - x0)


def bridge_scene(S, lid=False):
    F.valley("val")
    S.aq, S.water, S.half = F.aqueduct("aq", (0, 0, 0), lid=lid)
    S.flow = flow("fl", 14, -S.half, S.half, CH_Z + 0.2, y=0.0)
    S.anchors.update(top=(0, 0, 18.5), mid=(0, 0, 10.0))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: a bridge built for water, not for people ----------------
    def a0(S, u, lt, t):
        place_flow(S.flow, t)
        z = K.ease(K.seg(t, T.w(0, 5), T.l1(0) + 0.4))
        K.cam_path(z, dict(target=(0, 0, 9.0), dist=72.0, yaw=-24, pitch=8),
                   dict(target=(-6.0, 0, 16.8), dist=12.0, yaw=-34, pitch=36))
    add(0.0, bridge_scene, a0, "hook", SKY)

    # ---------------- the Pont du Gard; Roman; two thousand years ----------------
    def a1(S, u, lt, t):
        place_flow(S.flow, t)
        K.cam_orbit((0, 0, 8.5), 70.0 - 6 * u, -30 + 20 * u, 6 + 6 * u, 28)
    add(T.l0(1), lambda S: bridge_scene(S, lid=True), a1, "bridge", SKY)

    # ---------------- the route to Nimes on a map: about fifty kilometres ----------------
    PATH = [(-5.5, 7.5), (-4.6, 5.8), (-2.2, 5.2), (-1.0, 3.6), (-2.6, 2.0), (-1.4, 0.4), (0.8, 0.2), (1.6, -1.6),
            (0.4, -3.2), (1.8, -4.8), (3.6, -5.4), (4.4, -7.2)]

    def b3(S):
        K.box("map", (0, 0, -0.2), (16, 20, 0.4), "sand")
        rnd = random.Random(3)
        for k in range(16):
            K.sphere("hill%d" % k, (rnd.uniform(-7, 7), rnd.uniform(-9, 9), -0.3), rnd.uniform(0.8, 1.6), "grass",
                     scale=(1, 1, 0.45), seg=12, rings=8)
        K.box("gardon", (0.4, 0.2, 0.02), (16, 0.6, 0.06), "water", rot=(0, 0, -0.25))
        S.segs = []
        for i in range(len(PATH) - 1):
            (x0, y0), (x1, y1) = PATH[i], PATH[i + 1]
            S.segs.append(K.cyl_between("ch%d" % i, (x0, y0, 0.25), (x1, y1, 0.25), 0.16, "n2"))
        K.cyl("spring", (PATH[0][0], PATH[0][1], 0.3), 0.6, 0.3, "blue", verts=24)
        F.town("nimes", (PATH[-1][0] - 0.9, PATH[-1][1] - 0.6, 0.0), n=6)
        F.aqueduct("mini", (-1.3, 0.5, 0.2), s=0.06)
        S.drop = K.sphere("drop", (0, 0, 0), 0.32, "blue", seg=14, rings=8)
        S.anchors.update(nimes=(PATH[-1][0], PATH[-1][1], 2.5), route=(0, 0, 1.0))

    def a3(S, u, lt, t):
        grow = K.ease(K.seg(t, T.l0(3), T.l0(3) + 2.2))
        n = len(S.segs)
        for i, o in enumerate(S.segs):
            K.hide(o, grow * n < i + 0.5)
        s = ((t - T.l0(3)) * 0.22) % 1.0
        f = s * (len(PATH) - 1)
        i = min(int(f), len(PATH) - 2)
        a, b = PATH[i], PATH[i + 1]
        r = f - i
        S.drop.location = (a[0] + (b[0] - a[0]) * r, a[1] + (b[1] - a[1]) * r, 0.5)
        K.cam_orbit((0.6, -0.4, 0), 35.0 - 2 * u, -4 + 4 * u, 64, 28)
    add(T.l0(3), b3, a3, "map", WARM)

    # ---------------- no pumps: gravity along a channel that slopes; but you can hardly see it ----------------
    def b5(S):
        K.box("gnd5", (0, 3, -2.6), (60, 10, 0.4), "grass")
        S.chan = K.empty("chan", (0, 0, 0))
        K.box("cbed", (0, 0, -0.35), (16, 1.6, 0.3), "stone_d", parent=S.chan)
        for sd in (-1, 1):
            K.box("cwall%d" % sd, (0, sd * 0.7, 0.1), (16, 0.2, 0.9), "stone", parent=S.chan)
        K.box("cwat", (0, 0, -0.05), (15.8, 1.2, 0.3), "water", parent=S.chan)
        S.cfl = [K.box("cf%d" % k, (0, 0, 0.12), (0.5, 0.5, 0.05), "white", parent=S.chan) for k in range(10)]
        S.pump = K.empty("pump", (2.0, -0.2, 0.5))
        K.box("pbody", (0, 0, 0.6), (1.6, 1.2, 1.2), "grey", parent=S.pump, bevel=0.08)
        K.cyl("pwheel", (0, -0.7, 0.6), 0.5, 0.15, "red", rot=(math.pi / 2, 0, 0), parent=S.pump)
        S.post = [K.box("post%d" % k, (x, -1.0, -1.2), (0.15, 0.15, 2.4), "wood_d") for k, x in enumerate((-3.0, 3.0))]
        a = math.radians(5.0)
        ztop = lambda x: 0.55 - x * math.tan(a)
        S.post.append(K.box("ref", (0.15, -1.0, ztop(-3.0)), (6.3, 0.06, 0.06), "ink"))
        S.span = K.box("span", (3.0, -1.05, (ztop(3.0) + ztop(-3.0)) / 2), (0.3, 0.1, ztop(-3.0) - ztop(3.0)), "yellow")
        S.anchors.update(chan=(0, 0, 1.5), span=(3.0, 0, 0.8))

    def a5(S, u, lt, t):
        steep = K.ease(K.seg(t, T.w(6, 4), T.w(6, 5) + 0.4))
        flat = K.ease(K.seg(t, T.l0(7), T.w(7, 3)))
        ang = math.radians(9.0) * steep * (1 - flat) + math.radians(0.8) * flat
        S.chan.rotation_euler = (0, ang, 0)
        moving = t >= T.w(6, 1)
        for k, o in enumerate(S.cfl):
            o.location.x = -7.5 + ((t * (2.2 if moving else 0.0) + 1.6 * k) % 15.0)
        drop = K.ease(K.seg(t, T.w(5, 2), T.w(5, 2) + 0.8))
        S.pump.location.z = 0.5 - 6.0 * drop
        K.hide(S.pump, drop > 0.98)
        for o in S.post + [S.span]:
            K.hide(o, t < T.l0(8))
        if t >= T.l0(8):
            # one kilometre between the posts: the water drops one span (drawn large)
            S.chan.rotation_euler = (0, math.radians(5.0), 0)
        zoom = K.ease(K.seg(t, T.l0(8) - 0.2, T.l0(8) + 0.8))
        K.cam_path(zoom, dict(target=(0, 0, 0.0), dist=15.0 - 1 * u, yaw=-10, pitch=32),
                   dict(target=(3.0, 0, 0.0), dist=9.0, yaw=-14, pitch=8))
    add(T.l0(5), b5, a5, "slope", SOFT)

    # ---------------- at the valley: keep the slope, lift the channel on three tiers of arches ----------------
    def b9(S):
        bridge_scene(S, lid=False)
        S.tiers = [bpy_get("aq_t1"), bpy_get("aq_t2"), bpy_get("aq_t3")]
        S.top = [o for o in (bpy_get("aq_cb"), bpy_get("aq_cw-1"), bpy_get("aq_cw1"), S.water)]
        S.line = K.box("level", (0, -1.0, CH_Z), (60, 0.4, 0.4), "red")
        S.vbar = P.arrow3d("hgt", (-8.0, -4.0, 0.0), (-8.0, -4.0, 17.6), "red", r=0.35, head=1.4)
        S.anchors.update(hgt=(-8.0, -4.0, 19.0))

    def a9(S, u, lt, t):
        place_flow(S.flow, t)
        times = [T.w(10, 3), T.w(10, 4), T.w(10, 5)]
        for o, tt, zb in zip(S.tiers, times, (0.0, 7.4, 14.1)):
            e = K.ease(K.seg(t, tt, tt + 0.6))
            o.scale = (1, 1, max(e, 0.01))
            o.location.z = zb * (1 - max(e, 0.01))
            K.hide(o, e < 0.02)
        K.hide(S.line, t >= times[2] + 0.6)
        e = K.ease(K.seg(t, T.w(11, 2), T.w(11, 2) + 0.6))
        S.vbar.scale = (1, 1, max(e, 0.01))
        K.hide(S.vbar, e < 0.02)
        K.cam_orbit((-1.0, 0, 8.5), 68.0 - 4 * u, -10 + 8 * u, 6, 28)
    add(T.l0(9), b9, a9, "valley", SKY)

    # ---------------- dry stones: the arch holds without mortar ----------------
    def b12(S):
        K.box("gnd12", (0, 0, -0.2), (60, 60, 0.4), "grass")
        for sd in (-1, 1):
            K.box("pier%d" % sd, (sd * 2.35, 0, 1.0), (0.7, 1.2, 2.0), "stone")
        S.vs = F.voussoir_arch("va", R=2.0, th=0.7, n=9, depth=1.2)
        for o in S.vs:
            o.location.z = 2.0
        S.anchors.update(key=(0, 0, 5.2))

    def a12(S, u, lt, t):
        n = len(S.vs)
        order = sorted(range(n), key=lambda k: abs(k - (n - 1) / 2), reverse=True)    # sides first, key last
        for j, k in enumerate(order):
            t0 = T.l0(12) + 0.25 * j
            e = K.ease_out(K.seg(t, t0, t0 + 0.35))
            S.vs[k].location.z = 2.0 + 5.0 * (1 - e)
            K.hide(S.vs[k], t < t0)
        K.cam_orbit((0, 0, 3.0), 13.0, -12 + 8 * u, 8, 28)
    add(T.l0(12), b12, a12, "stones", WARM)

    # ---------------- still standing today ----------------
    def a13(S, u, lt, t):
        place_flow(S.flow, t)
        K.cam_orbit((0, 0, 8.5), 66.0, 16 - 22 * u, 10, 28)
    add(T.l0(13), lambda S: bridge_scene(S, lid=True), a13, "today", DUSK)

    # ---------------- teaser: a chessboard ----------------
    def bt(S):
        S.tiles = F.chessboard("cb", (0, 0, 0))
        S.anchors.update(cb=(0, 0, 4.6))

    def at_(S, u, lt, t):
        K.cam_orbit((0, 0, -0.5), 22.0, -12 + 12 * u, 14, 28)
    add(T.w(14, 5), bt, at_, "teaser", SOFT)
    return L


def bpy_get(name):
    import bpy
    return bpy.data.objects[name]


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 5), text="لم يحمل سيارة", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(0, 5), t1=T.l1(0) + 0.1, text="بل حمل الماء", x=0.5, y=0.13, size=120, bg=B)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="بون دو غار", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(1, 6), t1=T.l1(1) + 0.1, text="جنوب فرنسا", x=0.5, y=0.23, size=95, bg=Y_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="قبل ألفي سنة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="المدينة الكبيرة", anchor="nimes", dy=-70, size=110, bg=W_)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="خمسين كيلومترا", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="ليس فيها مضخات", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="بالجاذبية", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="لا يكاد يرى", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="شبرا كلما قطعت كيلومترا", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="يحافظوا على الميل", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="ثلاث طبقات أقواس", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="خمسين مترا", anchor="hgt", dy=-60, size=105, bg=R)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="لم يضعوا الإسمنت", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="صامدا إلى اليوم", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.6, text="غدا: رقعة الشطرنج", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("pour", 0.3, -10), ("pop", T.w(0, 5)), ("pop", T.w(1, 2)), ("ding", T.w(2, 1)), ("bubble", T.l0(3), -10),
            ("pop", T.w(3, 3)), ("pop", T.w(4, 4)), ("thud", T.w(5, 2) + 0.6), ("pour", T.w(6, 1), -10),
            ("pop", T.w(7, 2)), ("tick", T.w(8, 5), -6), ("pop", T.w(9, 1)), ("thud", T.w(10, 3)),
            ("thud", T.w(10, 4)), ("thud", T.w(10, 5)), ("riser", T.w(11, 2), -10)]+ \
        [("clang", T.l0(12) + 0.25 * j, -12) for j in range(9)] + \
        [("ding", T.w(13, 3)), ("ding", T.l0(14)), ("whoosh", T.w(14, 5), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'no pumps'; muffled while the stones fall into place; lift at 'still standing'."""
    return [("cut", T.l0(5) - 0.4, T.l0(5)), ("muffle", T.l0(12), T.l1(12)), ("lift", T.l0(13), T.l1(13))]
