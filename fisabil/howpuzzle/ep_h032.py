"""FS-H032 «كيف يسخن فرن الموجات طعامك» — where the heat in a microwave oven comes from.

Facts (checked): the magnetron in the side of the oven sends 2.45 GHz microwaves through a waveguide into the metal
box; the metal walls reflect them. The electric field of the wave reverses about five billion times a second. A
water molecule is a dipole (the O end negative, the H end positive); the reversing field turns it back and forth,
the turning molecules jostle their neighbours, and that disordered motion is heat (dielectric heating). The waves
form a standing pattern of hot and cold spots, so a turntable moves the food through them. Percy Spencer (Raytheon,
1945) is said to have noticed a chocolate bar melting in his pocket near a working magnetron; the script says يقال.

Scene: a counter-top oven cut away to show the magnetron, the waves bouncing in the box, a zoom into water molecules
that turn with the flipping field and then jostle, the hot/cold spots with the turntable, and the chocolate story.
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

from ep_q031 import microwave

HIGHLIGHT = ["فرن", "نار", "الحراره", "الماجنترون", "الموجات", "تعكسها", "الكهرباء", "تنقلب", "مليارات", "الماء",
             "موجب", "وسالب", "فيدور", "فتتصادم", "ساخنه", "بارده", "الطبق", "بالتساوي", "الشوكولاته", "العملات"]

SOFT = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
BLUE = {"bg": "grad:1a2a5a:4a3a8a", "clouds": False, "vignette": 0.35}
DARK = {"bg": "grad:0c0a1c:24183e", "clouds": False, "vignette": 0.45}

MAG = (1.85, 0.4, 2.2)          # magnetron, inside the side panel of the oven
CAV = (-2.3, 1.3, -1.6, 1.4, 0.25, 2.8)   # cavity x0, x1, y0, y1, z0, z1


# ============================ coin (teaser; reused by FS-Q032) ============================
def coin(name, loc, pic_up=True, parent=None):
    """a gold coin; the picture side carries a raised head. pic_up=False shows the plain side."""
    g = K.empty(name, loc, parent=parent)
    K.cyl(name + "_d", (0, 0, 0), 0.5, 0.1, "gold", parent=g, verts=28)
    K.torus(name + "_rim", (0, 0, 0.05), 0.44, 0.03, "yellow", parent=g)
    K.sphere(name + "_head", (0, 0, 0.06), 0.22, "orange", parent=g, scale=(0.8, 1.0, 0.25))
    K.torus(name + "_ring_b", (0, 0, -0.05), 0.2, 0.03, "yellow", parent=g, rot=(0, 0, 0))
    g.rotation_euler = (0 if pic_up else math.pi, 0, 0)
    return g


# ============================ pieces ============================
def magnetron(name, loc, parent=None):
    g = K.empty(name, loc, parent=parent)
    K.cyl(name + "_body", (0, 0, 0), 0.38, 0.7, "steel", parent=g, verts=20, rot=(math.pi / 2, 0, 0))
    for k in range(5):
        K.box(name + "_fin%d" % k, (0, -0.3 + 0.15 * k, 0), (0.95, 0.04, 0.95), "grey", parent=g)
    K.box(name + "_guide", (-0.45, 0, 0), (0.6, 0.5, 0.35), "grey", parent=g)
    return g


def wave_path(name, pts, amp=0.14, per=0.55, m="yellow", r=0.045):
    """a wavy line along a polyline (the wave), as a list of small segments to reveal one by one."""
    segs = []
    sp = []
    for (a, b) in zip(pts, pts[1:]):
        L = math.dist(a, b)
        n = max(2, int(L / 0.12))
        for i in range(n):
            u = i / n
            sp.append(tuple(a[j] + (b[j] - a[j]) * u for j in range(3)))
    sp.append(pts[-1])
    s = 0.0
    prev = None
    for i, p in enumerate(sp):
        if prev is not None:
            s += math.dist(prev, p)
        q = (p[0], p[1], p[2] + amp * math.sin(2 * math.pi * s / per))
        if i > 0:
            segs.append(K.cyl_between("%s_%d" % (name, i), qprev, q, r, m))
        prev, qprev = p, q
    return segs


def molecule(name, loc, s=1.0):
    """water: the big O (negative end) and two H (positive end) at 104.5 degrees; the dipole points along +z."""
    g = K.empty(name, loc)
    K.sphere(name + "_O", (0, 0, 0), 0.42 * s, "red", parent=g)
    for sd in (-1, 1):
        a = math.radians(52.25) * sd
        K.sphere(name + "_H%d" % sd, (0.48 * s * math.sin(a), 0, 0.48 * s * math.cos(a)), 0.25 * s, "white",
                 parent=g)
    return g


def field_sign(t, f=1.3):
    return 1.0 if math.sin(2 * math.pi * f * t) >= 0 else -1.0


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def kitchen(S):
        K.box("counter", (0, 0.4, -0.2), (14, 6, 0.4), "wood")
        K.box("wall", (0, 3.6, 3), (16, 0.2, 8), "cream")

    # ---------------- hook: food gets hot with no fire ----------------
    def b0(S):
        kitchen(S)
        S.mw = microwave("mw", (0, 0, 0))
        S.steam = [K.sphere("st%d" % k, (-0.6, -0.4, 1.2), 0.16, "white") for k in range(6)]
        S.anchors.update(mw=(0, 0, 3.6))

    def a0(S, u, lt, t):
        S.mw["hinge"].rotation_euler.z = -1.4 * K.ease(K.seg(lt, 0.4, 1.4))
        S.mw["plate"].rotation_euler.z = 0.8 * t
        for k, o in enumerate(S.steam):
            ph = (t * 0.45 + k / 6) % 1.0
            o.location = (-0.6 + 0.25 * math.sin(3 * ph + k), -0.4, 1.1 + 2.2 * ph)
            o.scale = (1 + ph,) * 3
            K.hide(o, lt < 1.2)
        K.cam_orbit((0, 0, 1.6), 13.0 - 1.5 * u, -18 + 8 * u, 12, 28)
    add(0.0, b0, a0, "hook", SOFT)

    # ---------------- the magnetron and the bouncing waves ----------------
    def b1(S):
        kitchen(S)
        S.mw = microwave("mw", (0, 0, 0), cut=True)
        S.mag = magnetron("mag", MAG)
        x0, x1, y0, y1, z0, z1 = CAV
        paths = [
            [(1.3, 0.4, 2.2), (-2.3, 0.4, 1.0), (0.2, 0.4, 0.3), (1.3, 0.4, 1.4), (-0.8, 0.4, 2.8), (-2.3, 0.4, 2.0)],
            [(1.3, -0.4, 2.2), (-0.6, -0.4, 2.8), (-2.3, -0.4, 1.6), (-0.9, -0.4, 0.3), (1.3, -0.4, 0.9)],
            [(1.3, 0.0, 2.2), (-2.3, 0.0, 2.6), (-1.2, 0.0, 0.3), (1.3, 0.0, 1.8)],
        ]
        S.waves = [wave_path("wv%d" % k, p, m=("yellow", "orange", "lime")[k]) for k, p in enumerate(paths)]
        S.anchors.update(mag=(MAG[0], -1.6, MAG[2] + 0.9), box=(-0.5, -1.6, 3.4), wall=(-2.3, -1.6, 2.2))

    def a1(S, u, lt, t):
        S.mw["plate"].rotation_euler.z = 0.8 * t
        t3, t4 = T.w(3, 1), T.l0(4)
        for k, segs in enumerate(S.waves):
            if k == 0:
                f = K.seg(t, t3, t3 + 2.0)
            else:
                f = K.seg(t, t4 + 0.4 * (k - 1), t4 + 1.6 + 0.4 * (k - 1))
            n = int(f * len(segs))
            for i, o in enumerate(segs):
                K.hide(o, i >= n)
        K.cam_orbit((0.4, 0, 1.5), 13.0, 4 + 6 * u, 24, 28)
    add(T.l0(2), b1, a1, "waves", SOFT)

    # ---------------- the electric force flips; water molecules turn and shake ----------------
    def b2(S):
        S.E = PR.arrow3d("E", (0, 0, 0), (0, 0, 1.8), "blue", r=0.2, head=0.7)
        S.Eroot = K.empty("Er", (-1.6, 0, 2.6))
        S.E.parent = S.Eroot
        S.wv = wave_path("wvE", [(-6.0, 0.4, 2.6), (3.0, 0.4, 2.6)], amp=0.9, per=4.0, m="yellow", r=0.07)
        rnd = random.Random(4)
        S.mols = []
        for k in range(13):
            if k == 0:
                p, s = (0.4, -1.2, 2.4), 1.7
            else:
                while True:
                    p = (rnd.uniform(-2.6, 3.4), rnd.uniform(0.0, 2.5), rnd.uniform(0.0, 5.2))
                    if math.dist((p[0], p[2]), (0.4, 2.4)) > 1.9:
                        break
                s = 1.0
            S.mols.append((molecule("m%d" % k, p, s), p, rnd.uniform(0, 6.28), rnd.uniform(-0.5, 0.5)))
        S.anchors.update(E=(-3.2, 0, 4.8), mol=(0.4, -1.2, 4.0), plus=(0.4, -1.2, 3.4), minus=(0.4, -1.2, 1.4))

    def a2(S, u, lt, t):
        t5, t7, t9, t10, t11 = T.l0(5), T.l0(7), T.l0(9), T.l0(10), T.l0(11)
        fl = t >= T.w(5, 5)
        ev = math.sin(2 * math.pi * 1.3 * t) if fl else 1.0
        sg = 1.0 if ev >= 0 else -1.0
        S.Eroot.rotation_euler = (0, 0 if sg > 0 else math.pi, 0)
        S.Eroot.scale = (1, 1, max(abs(ev), 0.05))
        S.Eroot.location.x = -1.6 if t < t7 else -3.4
        K.hide(S.Eroot, t < T.w(5, 2) or t >= t11)
        for o in S.wv:
            K.hide(o, t >= t7)
        heat = K.seg(t, t10, t10 + 1.5)
        for k, (o, p, ph, sp) in enumerate(S.mols):
            K.hide(o, t < t7)
            # turn with the field from line 9, with a little lag; shake grows; then collide and wander
            if t >= t9:
                tgt = 0.0 if sg > 0 else math.pi
                o.rotation_euler = (0, tgt + 0.25 * math.sin(9 * t + ph), 0)
            else:
                o.rotation_euler = (0, ph if k > 0 else 0.0, 0)
            j = 0.06 * (t >= t9) + 0.35 * heat
            wx = j * math.sin(11 * t + ph) + 0.9 * heat * math.sin(1.7 * t + 3 * ph)
            wz = j * math.cos(13 * t + 2 * ph) + 0.6 * heat * math.cos(1.3 * t + ph)
            o.location = (p[0] + wx, p[1], p[2] + wz)
        if t < t7:
            K.cam_orbit((-1.6, 0, 2.6), 11.0, 0, 4, 28)
        elif t < T.l0(9):
            K.cam_orbit((0.4, -1.2, 2.6), 10.0, -6, 4, 28)
        else:
            f = K.ease(K.seg(t, t9, t9 + 1.0))
            K.cam_path(f, dict(target=(0.4, -1.2, 2.6), dist=10.0, yaw=-6, pitch=4, lens=28),
                       dict(target=(0.0, 0, 2.6), dist=15.0, yaw=0, pitch=4, lens=28))
    add(T.l0(5), b2, a2, "molecules", BLUE)

    # ---------------- hot and cold spots, and the turning plate ----------------
    def b3(S):
        kitchen(S)
        S.mw = microwave("mw", (0, 0, 0), cut=True)
        magnetron("mag", MAG)
        S.mw["bowl"].scale = (1.3, 1.3, 0.35)
        S.peas = []
        for k in range(5):
            a = 2 * math.pi * k / 5
            pea = K.sphere("pea%d" % k, (0.75 * math.cos(a), 0.75 * math.sin(a), 0.82), 0.13, "green")
            pea.parent = S.mw["plate"]
            pea.location = (0.75 * math.cos(a), 0.75 * math.sin(a), 0.5)
            S.peas.append(pea)
        S.hot, S.cold = [], []
        for k, (x, y) in enumerate(((-1.2, -0.5), (0.1, 0.5), (-0.5, 0.0))):
            S.hot.append(K.sphere("hot%d" % k, (x, y, 1.05), 0.42, "red", scale=(1, 1, 0.12)))
        for k, (x, y) in enumerate(((0.1, -0.6), (-1.3, 0.6))):
            S.cold.append(K.sphere("cold%d" % k, (x, y, 1.05), 0.42, "n2", scale=(1, 1, 0.12)))
        S.anchors.update(hot=(-1.2, -0.5, 1.6), cold=(0.1, -0.6, 1.6), plate=(-0.6, -1.2, 0.6))

    def a3(S, u, lt, t):
        for o in S.hot:
            K.hide(o, t < T.w(12, 5))
        for o in S.cold:
            K.hide(o, t < T.w(12, 7))
        S.mw["plate"].rotation_euler.z = 1.6 * max(0.0, t - T.l0(13))
        K.cam_orbit((-0.5, 0, 1.0), 9.0, -6 + 4 * u, 52, 28)
    add(T.l0(12), b3, a3, "spots", SOFT)

    # ---------------- the chocolate story ----------------
    def b4(S):
        K.box("floor", (0, 0, -0.1), (30, 30, 0.2), "grey")
        K.box("bench", (2.2, 0.4, 0.8), (2.6, 1.6, 1.6), "dark")
        magnetron("mag", (2.2, 0.4, 2.1))
        S.eng = K.Bean("eng", (0.0, -0.4, 0), body="white", h=1.3, hair="wood_d")
        S.choc = K.box("choc", (-0.3, -1.0, 1.0), (0.34, 0.1, 0.5), "wood_d", rot=(0.15, 0, 0))
        K.box("pocket", (-0.3, -1.06, 0.86), (0.46, 0.06, 0.34), "grey", rot=(0.15, 0, 0))
        S.drip = K.cyl("drip", (-0.3, -1.08, 0.58), 0.05, 0.36, "wood_d")
        S.anchors.update(choc=(-0.32, -0.7, 1.8), eng=(0, -0.4, 2.6))

    def a4(S, u, lt, t):
        m = K.ease(K.seg(t, T.w(14, 5), T.w(14, 5) + 1.2))
        S.choc.scale = (1 + 0.3 * m, 1, 1 - 0.55 * m)
        S.choc.location.z = 1.0 - 0.12 * m
        K.hide(S.drip, m < 0.5)
        S.eng.pose(t, brow=0.9 * m, mouth=0.5 * m, look=(-0.6 * m, -0.6 * m), arms=(0.3, 0.3 + 0.4 * m))
        K.cam_orbit((0.6, 0, 1.2), 7.5 - 1.0 * u, -14 + 6 * u, 8, 28)
    add(T.l0(14), b4, a4, "chocolate", SOFT)

    # ---------------- teaser: coins in the dark ----------------
    def bt(S):
        K.box("table", (0, 0.4, -0.15), (10, 6, 0.3), "wood_d")
        rnd = random.Random(7)
        for k in range(24):
            coin("c%d" % k, (rnd.uniform(-3.5, 3.5), rnd.uniform(-1.5, 2.6), 0.06 + 0.002 * k), rnd.random() < 0.3)
        S.anchors.update(coins=(0, 0, 1.6))

    def at(S, u, lt, t):
        K.cam_orbit((0, 0.4, 0.2), 9.5 - 1.0 * u, -10 + 8 * u, 40, 28)
    add(T.w(15, 5), bt, at, "teaser", DARK)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="فرن الموجات الدقيقة", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="card", t0=T.w(0, 5), t1=T.l1(0) + 0.1, text="بلا نار", x=0.5, y=0.22, size=115, bg=R)
    add(type="card", t0=T.l0(1), t1=T.l1(1) + 0.1, text="فمن أين تأتي الحرارة", x=0.5, y=0.13, size=95, bg=Y_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(3) + 0.1, text="الماجنترون", anchor="mag", dy=-40, size=100, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="الموجات الدقيقة", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="تعكسها في كل اتجاه", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(5, 2), t1=T.w(5, 5), text="قوة الكهرباء", x=0.5, y=0.13, size=95, bg=B)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="تنقلب بسرعة", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.l0(6), t1=T.l1(6) + 0.1, text="مليارات المرات في الثانية", x=0.5, y=0.13, size=90,
        bg=Y_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="جزيئات الماء", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="موجب", anchor="plus", dx=170, size=95, bg=W_)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="سالب", anchor="minus", dx=170, size=95, bg=R)
    add(type="card", t0=T.l0(9), t1=T.l1(9) + 0.1, text="يدور مع القوة", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="تتصادم الجزيئات", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="الحرارة", x=0.5, y=0.13, size=125, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="أماكن ساخنة", x=0.5, y=0.13, size=95, bg=R)
    add(type="card", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="أماكن باردة", x=0.5, y=0.23, size=95, bg=B)
    add(type="card", t0=T.l0(13), t1=T.l1(13) + 0.1, text="يدور الطبق", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.1, text="بالتساوي", x=0.5, y=0.23, size=110, bg=G_)
    add(type="card", t0=T.w(14, 6), t1=T.l1(14) + 0.1, text="قطعة الشوكولاتة", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(14, 9), t1=T.l1(14) + 0.1, text="جيب مهندس", anchor="eng", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 5), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 5), t1=T.l1(15) + 0.6, text="العملات في الظلام", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("riser", 0.1, -12), ("ding", 1.4), ("pop", T.w(0, 5)), ("tick", T.l0(1)), ("pop", T.w(2, 4)),
            ("whoosh", T.w(3, 1), -10), ("whoosh", T.l0(4), -10), ("pop", T.w(5, 2)), ("buzz", T.w(5, 5), -10),
            ("pop", T.l0(6)), ("pop", T.w(7, 2)), ("pop", T.w(8, 4)), ("pop", T.w(8, 5)), ("rumble", T.l0(10), -12),
            ("ding", T.w(11, 3)), ("pop", T.w(12, 4)), ("pop", T.w(12, 6)), ("whoosh", T.l0(13), -10),
            ("ding", T.w(13, 5)), ("pop", T.w(14, 6)), ("ding", T.l0(15)), ("tick", T.w(15, 5) + 0.5)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the molecules; lift on 'motion is heat'."""
    return [("cut", T.l1(6), T.l0(7)), ("lift", T.l0(11), T.l1(11))]
