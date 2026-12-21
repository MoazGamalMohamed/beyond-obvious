"""FS-H036 «كيف صنعوا جزيرة النخلة» — Palm Jumeirah, Dubai.

Built from 2001 out of sea sand: dredgers sucked sand from the sea floor and sprayed it in a high arc
("rainbowing") onto positions fixed by satellite (GPS) survey. A crescent breakwater about 11 km long, made of
millions of tonnes of quarried rock, shields the palm from the waves. The sprayed sand was loose, so it was
compacted by vibro-compaction (vibrating probes driven into it). Today tens of thousands of people live there.

Aerial shots: sea at z = 0, the palm's trunk along -y, fronds to +y.
"""
import math

try:
    import kit3d as K
    import fbk as F
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = F = PR = None

HIGHLIGHT = ["موجودة", "الإمارات", "بالرمل", "الحفر", "قزح", "المرسوم", "بالأقمار", "كاسر", "عشر", "الصخر",
             "ليحمي", "لين", "فهزوه", "تماسك", "آلاف", "الحبل"]

SEA = {"bg": "grad:66c6ff:e8f8ff", "clouds": True, "sun": (0.4, -0.7, 0.6), "vignette": 0.15}
SUN = {"bg": "grad:ffd27a:9adcff", "clouds": True, "sun": (0.6, -0.5, 0.5), "vignette": 0.2}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
SPACE = {"bg": "grad:0a1030:1d3a7a", "clouds": False, "vignette": 0.35}
ISL_Z = -0.55


def sea(S, z=-0.25):
    K.box("sea", (0, 0, z - 0.05), (600, 600, 0.1), "water")


def houses(S, isl):
    import random
    rnd = random.Random(5)
    n = 0
    for k in range(16):
        a = math.pi * (k + 0.5) / 16 - math.pi / 2
        L = 7.5 - 2.2 * abs(a) / (math.pi / 2)
        for j in range(4):
            r = 2.4 + (L - 1.2) * (j + 0.5) / 4
            x, y = math.sin(a) * r, 1.0 + math.cos(a) * r
            K.box("hs%d" % n, (x, y, 0.35), (0.35, 0.35, 0.3 + 0.2 * rnd.random()),
                  rnd.choice(("white", "cream", "pink", "orange")), rot=(0, 0, -a), parent=isl)
            n += 1
    for k in range(8):
        K.box("tw%d" % k, (rnd.uniform(-0.5, 0.5), -2.0 - 1.0 * k, 0.2 + 0.6), (0.6, 0.6, 1.2 + rnd.random() * 1.5),
              "glassb", parent=isl)


def satellite(name, loc):
    g = K.empty(name, loc)
    K.box(name + "_b", (0, 0, 0), (1.0, 1.0, 1.3), "gold", parent=g, bevel=0.05)
    for sd in (-1, 1):
        K.box("%s_p%d" % (name, sd), (sd * 2.0, 0, 0), (2.6, 0.06, 1.0), "navy", parent=g)
        K.box("%s_a%d" % (name, sd), (sd * 0.6, 0, 0), (0.4, 0.06, 0.08), "grey", parent=g)
    K.cyl(name + "_dish", (0, 0, -0.85), 0.5, 0.15, "white", parent=g, r2=0.15, verts=20)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the island ... it was not there; then it is Dubai's Palm ----------------
    def b0(S):
        sea(S)
        S.isl = F.palm_island("palm", s=1.0)
        houses(S, S.isl)
        K.box("shore", (0, -36, -0.1), (200, 22, 0.5), "sand")
        for k in range(10):
            K.box("city%d" % k, (-16 + 3.6 * k, -33.0 - (k % 3), 1.5 + (k % 4)), (1.6, 1.6, 3.0 + 2 * (k % 4)), "glassb")
        S.anchors.update(isl=(0, 1, 2))

    def a0(S, u, lt, t):
        gone = K.ease(K.seg(t, T.w(0, 2), T.w(0, 4) + 0.3))
        back = K.ease(K.seg(t, T.l0(1) - 0.2, T.l0(1) + 0.7))
        S.isl.location.z = -4.5 * gone * (1 - back)
        K.cam_orbit((0, -5.0, 0), 50.0 - 4 * u, 166 + 10 * u, 50, 28)
    add(0.0, b0, a0, "palm", SEA)

    # ---------------- the dredger sucks sand from the sea floor (cut-away) ----------------
    def b1(S):
        K.box("bed", (0, 0, -6.2), (80, 10, 1.0), "sand")
        K.box("waterback", (0, 2.6, -3.0), (80, 0.2, 6.0), "water_d")
        K.box("surface", (0, 0, -0.06), (80, 5.0, 0.12), "water")
        S.ship = K.empty("dredger", (0, 0, 0))
        F.hull("dr_hull", L=14.0, B=3.2, D=1.6, m="red", parent=S.ship, deck="red")
        K.box("dr_bridge", (-5.2, 0, 1.1), (1.8, 2.4, 2.2), "white", parent=S.ship)
        K.box("dr_bin", (0.6, 0, 0.4), (6.0, 2.6, 0.8), "orange", parent=S.ship)
        S.pipe_a = (2.0, -1.8, 0.3)
        S.pipe_b = (9.0, -1.8, -5.6)
        K.cyl_between("drag", S.pipe_a, S.pipe_b, 0.22, "dark")
        K.box("draghead", (9.2, -1.8, -5.6), (1.0, 0.8, 0.5), "yellow")
        S.gr = [K.sphere("gr%d" % k, (0, 0, 0), 0.14, "sand_d", seg=8, rings=6) for k in range(16)]
        S.anchors.update(head=(9.2, 0, -4.6), ship=(0, 0, 2.6))

    def a1(S, u, lt, t):
        S.ship.location.z = 0.05 * math.sin(1.4 * t)
        a, b = S.pipe_a, S.pipe_b
        for k, g in enumerate(S.gr):
            ph = (t * 0.5 + k / len(S.gr)) % 1.0
            g.location = (b[0] + (a[0] - b[0]) * ph, -2.15, b[2] + (a[2] - b[2]) * ph)
            K.hide(g, t < T.l0(3))
        K.cam_orbit((4.0, 0, -2.4), 29.0, -4 + 4 * u, 4, 28)
    add(T.l0(2), b1, a1, "suck", SOFT)

    # ---------------- rainbowing: a high arc of sand onto the mark ----------------
    def b2(S):
        sea(S)
        S.ship = K.empty("dredger2", (-9, 0, 0), rot=(0, 0, 0))
        F.hull("dr2_hull", L=14.0, B=3.2, D=1.6, m="red", parent=S.ship)
        K.box("dr2_bridge", (-5.2, 0, 1.1), (1.8, 2.4, 2.2), "white", parent=S.ship)
        K.cyl("nozzle", (6.6, 0, 1.0), 0.25, 1.2, "dark", rot=(0, 0.9, 0), parent=S.ship, verts=12)
        S.mound = K.sphere("mound", (6, 0, -0.3), 3.0, "sand", scale=(1.6, 1.3, 0.35), seg=24, rings=12)
        S.jet = [K.sphere("jet%d" % k, (0, 0, 0), 0.22, "sand_d", seg=8, rings=6) for k in range(40)]
        S.marks = [K.cyl("mk%d" % k, (0, 0, 0), 0.12, 1.6, "yellow", verts=8) for k in range(8)]
        S.anchors.update(arc=(0, 0, 6.5), mound=(6, 0, 1.5))

    def a2(S, u, lt, t):
        x0, z0 = -9 + 7.2, 1.4
        x1, z1 = 6.0, 0.2
        for k, j in enumerate(S.jet):
            ph = (t * 0.7 + k / len(S.jet)) % 1.0
            x = x0 + (x1 - x0) * ph
            z = z0 + (z1 - z0) * ph + 6.0 * 4 * ph * (1 - ph)
            j.location = (x, 0.25 * math.sin(k * 2.1), z)
            K.hide(j, t < T.w(4, 2))
        grow = K.seg(t, T.w(4, 2), T.l1(5))
        S.mound.location.z = -0.9 + 0.9 * grow
        show_m = t >= T.l0(6)
        for k, m in enumerate(S.marks):
            a = 2 * math.pi * k / 8
            m.location = (6 + 5.0 * math.cos(a), 4.0 * math.sin(a), 0.6)
            K.hide(m, not show_m)
        if t < T.l0(6):
            K.cam_orbit((-1.0, 0, 3.0), 26.0, -18 + 8 * u, 12, 28)
        else:
            K.cam_orbit((3.0, 0, 3.0), 30.0, -10, 44, 28)
    add(T.l0(4), b2, a2, "rainbow", SUN)

    # ---------------- satellites fix the places ----------------
    def b3(S):
        S.sat = satellite("sat", (0, 0, 0))
        S.beam = [K.torus("sig%d" % k, (0, 0, 0), 1.0, 0.05, "yellow", seg=32, rseg=6) for k in range(3)]
        K.sphere("earth", (0, 0, -42.0), 36.0, "blue", seg=64, rings=32)
        S.anchors.update(sat=(0, 0, 2.0))

    def a3(S, u, lt, t):
        S.sat.rotation_euler = (0.1, 0.1 * math.sin(t), 0.3 * t)
        S.sat.location = (0, 0, 1.0)
        for k, r in enumerate(S.beam):
            ph = (t * 0.8 + k / 3) % 1.0
            r.location = (0, 0, 0.0 - 4.5 * ph)
            s = 0.6 + 2.4 * ph
            r.scale = (s, s, s)
        K.cam_orbit((0, 0, -1.0), 15.0, -20 + 14 * u, 10, 28)
    add(T.l0(6), b3, a3, "sat", SPACE)

    # ---------------- the crescent breakwater ----------------
    def b4(S):
        sea(S)
        S.isl = F.palm_island("palm2", s=1.0, crescent=False)
        S.cr = []
        for k in range(36):
            a = -math.pi * 0.62 + 1.24 * math.pi * k / 35
            S.cr.append(K.box("cr%d" % k, (math.sin(a) * 11.5, 1.5 + math.cos(a) * 11.5, -0.2), (0.6, 2.1, 0.5),
                              "rock", rot=(0, 0, -a)))
        S.waves = [K.box("wv%d" % k, (0, 0, 0), (3.0, 0.25, 0.06), "white") for k in range(14)]
        S.anchors.update(cres=(0, 13.0, 1.0), isl=(0, 0, 1.0))

    def a4(S, u, lt, t):
        n = 36 * K.seg(t, T.w(7, 2), T.l1(7))
        for k, c in enumerate(S.cr):
            K.hide(c, k >= n)
        for k, w in enumerate(S.waves):
            a = -1.4 + 2.8 * k / 13
            ph = (t * 0.35 + k * 0.37) % 1.0
            r = 18.0 - 5.6 * ph
            w.location = (math.sin(a) * r, 1.5 + math.cos(a) * r, -0.15)
            w.rotation_euler = (0, 0, -a)
            K.hide(w, t < T.l0(10))
        K.cam_orbit((0, 2.0, 0), 50.0 - 3 * u, -6 + 10 * u, 62, 28)
    add(T.l0(7), b4, a4, "crescent", SEA)

    # ---------------- rocks dropped by the million tonnes ----------------
    def b5(S):
        sea(S)
        S.rocks = [K.rock("rk%d" % k, (0, 0, 0), 0.55 + 0.25 * ((k * 7) % 3), seed=k) for k in range(30)]
        S.barge = K.empty("barge", (0, 2.6, 0))
        F.hull("bg_hull", L=7.0, B=2.6, D=1.0, m="navy", parent=S.barge)
        K.box("bg_crane", (1.0, 0, 1.6), (0.3, 0.3, 3.2), "yellow", parent=S.barge)
        K.box("bg_arm", (1.0, -1.3, 3.2), (0.25, 2.8, 0.25), "yellow", parent=S.barge)
        S.anchors.update(pile=(0, -1.5, 2.4))

    def a5(S, u, lt, t):
        import random
        for k, r in enumerate(S.rocks):
            rnd = random.Random(k)
            land = T.l0(9) + 0.09 * k
            x = rnd.uniform(-4, 4)
            zf = -0.4 + 0.9 * min(k, 20) / 20 + rnd.uniform(-0.2, 0.2)
            z = zf + 6.0 * (1 - K.ease_in(K.seg(t, land - 0.6, land)))
            r.location = (x, -1.4 + rnd.uniform(-0.8, 0.8), z)
            K.hide(r, t < land - 0.6)
        K.cam_orbit((0, -0.5, 1.0), 15.0, -20 + 10 * u, 18, 28)
    add(T.l0(9), b5, a5, "rocks", SUN)

    # crescent again for the waves
    add(T.l0(10), b4, a4, "waves", SEA)

    # ---------------- loose sand, vibrated until it holds ----------------
    def b6(S):
        K.box("base", (0, 0, -2.6), (20, 8, 0.4), "sand_d")
        K.box("sandback", (0, 2.2, -1.0), (9.0, 0.2, 3.4), "sand_d")
        K.box("sea_top", (0, 2.0, 1.4), (30, 0.1, 2.0), "water")
        S.grains = []
        import random
        rnd = random.Random(3)
        for k in range(150):
            S.grains.append((K.sphere("g%d" % k, (0, 0, 0), 0.19, "sand", seg=8, rings=6),
                             rnd.uniform(-3.6, 3.6), rnd.uniform(-2.3, 0.5), rnd.random()))
        S.probe = K.empty("probe", (0, -0.3, 0))
        K.cyl("pr_rod", (0, 0, 1.0), 0.22, 6.5, "grey", parent=S.probe, verts=16)
        K.box("pr_top", (0, 0, 4.4), (1.2, 1.0, 0.8), "yellow", parent=S.probe)
        S.anchors.update(probe=(0, 0, 5.4), sand=(0, 0, 2.2))

    def a6(S, u, lt, t):
        tv = T.l0(12)
        c = K.ease(K.seg(t, tv, T.l1(12)))
        for o, x, z, ph in S.grains:
            zz = z - 0.6 * c * (z + 2.3) / 2.8
            o.location = (x * (1 - 0.06 * c) + (0.05 * math.sin(40 * t + 9 * ph) if tv <= t < T.l1(12) else 0),
                          0.2 * math.sin(ph * 13), zz)
        S.probe.location = (0.03 * math.sin(60 * t) if t >= tv else 0.0, -0.6,
                            2.2 - 3.0 * K.ease(K.seg(t, tv - 0.3, tv + 0.6)))
        K.cam_orbit((0, 0, 0.0), 13.0, -4 + 4 * u, 6, 28)
    add(T.l0(11), b6, a6, "vibro", SOFT)

    # ---------------- today: homes on every frond ----------------
    add(T.l0(13), b0, lambda S, u, lt, t: (K.cam_orbit((0, 2.0, 0), 34.0 - 4 * u, 30 - 20 * u, 40, 28)),
        "today", SUN)

    # ---------------- teaser: a rope round the Earth ----------------
    def bt(S):
        K.sphere("globe", (0, 0, 0), 4.0, "blue", seg=48, rings=24)
        for k in range(6):
            K.sphere("land%d" % k, (4.0 * math.cos(k * 1.1) * 0.9, 4.0 * math.sin(k * 1.1) * 0.4 - 0.5,
                                    1.5 * math.sin(k * 2.3)), 1.1, "green", scale=(1.2, 0.5, 0.8), seg=12, rings=8)
        S.rope = K.torus("rope", (0, 0, 0), 4.1, 0.08, "orange", seg=96, rseg=8)
        S.anchors.update(globe=(0, 0, 4.6))

    def at_(S, u, lt, t):
        s = 1.0 + 0.05 * K.ease(K.seg(t, T.w(14, 4) + 0.5, T.w(14, 4) + 1.5))
        S.rope.scale = (s, s, 1)
        K.cam_orbit((0, 0, 0), 23.0, -10 + 10 * u, 20, 28)
    add(T.w(14, 4), bt, at_, "teaser", SPACE)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="لم تكن موجودة!", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="نخلة جميرا", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="رمال قاع البحر", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="سفن الحفر", anchor="ship", dy=-80, size=100, bg=W_)
    add(type="card", t0=T.w(4, 5), t1=T.l1(4) + 0.1, text="قوس قزح", anchor="arc", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="المكان المرسوم", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="الأقمار الصناعية", x=0.5, y=0.13, size=95, bg=B)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="كاسر الأمواج", anchor="cres", dy=-70, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="11 كيلومترا", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="ملايين أطنان الصخر", x=0.5, y=0.13, size=92, bg=(255, 170, 80))
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="يحمي الرمل", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="لين", x=0.5, y=0.13, size=125, bg=R)
    add(type="card", t0=T.w(12, 0), t1=T.l1(12) + 0.1, text="هزوه", anchor="probe", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="تماسك الرمل", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="البيوت والفنادق", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: الحبل حول الأرض", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -8), ("groan", T.w(0, 3), -10), ("riser", T.l0(1), -10), ("pop", T.w(2, 1)),
            ("rumble", T.w(3, 1), -10), ("whoosh", T.w(4, 2), -6), ("pop", T.w(5, 3)), ("ding", T.w(6, 2)),
            ("pop", T.w(7, 1)), ("pop", T.w(8, 1)), ("rumble", T.l0(9), -8), ("splash", T.l0(10), -8),
            ("pop", T.w(11, 3)), ("rumble", T.l0(12), -8), ("ding", T.w(12, 4)), ("ding", T.w(13, 3)),
            ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut at 'it was not there'; muffled under the vibrating; lift at 'today'."""
    return [("cut", T.w(0, 2), T.l0(1)), ("muffle", T.l0(12), T.l1(12)), ("lift", T.l0(13), T.l1(13))]
