"""FS-H003 «برج خليفة» — how the tallest building got its concrete up and beat the wind.

Facts (checked): 828 m; Dubai summers pass 50 C; concrete poured at night with ice in the mix so it sets slowly;
high-pressure pumps pushed concrete to ~600 m (a world record at the time); the Y plan follows the desert flower
Hymenocallis, three wings set back in a spiral as the tower rises, so the wind never meets the same shape and its
vortices cannot organise; ~192 bored piles, 1.5 m wide, more than 40 m deep; the top moves ~1.5 m in strong wind.
Scale here: 1 unit = 10 m.
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ستمئة", "يجف", "خليفة", "أعلى", "ثمانمئة", "الحراره", "خمسين", "يتشقق", "الليل", "بالثلج", "الأصعب",
             "المضخات", "أحد", "الريح", "الدوامات", "الأرجوحه", "زهرة", "أجنحه", "بالتناوب", "مرتين", "مئتي",
             "أربعين", "رجل", "حارسان", "الحق"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "desert", "sun": (0.45, -0.6, 0.55)}
HOT = {"bg": "sunset", "sun": (0.2, -0.8, 0.5), "sat": 1.3, "tint": ("ffb070", 0.12)}
NIGHT = {"bg": "night", "clouds": False, "vignette": 0.35, "sat": 1.15}
DUSK = {"bg": "dusk", "sun": (-0.6, 0.5, 0.1), "sat": 1.2}
WIND = {"bg": "grad:9ed8ff:3a8de0", "clouds": False}
GROUND = {"bg": "desert", "sun": (0.45, -0.6, 0.55), "clouds": False}

H = 83.0          # height in units (828 m)


# ============================ the tower ============================
def burj(name, loc=(0, 0, 0), tiers=26, top=1.0, s=1.0, wl=6.0, ww=2.6):
    """Y-plan tower: three wings at 120 deg, set back in a spiral (each tier shortens the next wing in turn),
    a central core and a spire. top in 0..1 = how much of it is built. One object per wing (no tier seams)."""
    root = K.empty(name, loc, scale=s)
    body_h = H * 0.72
    th = body_h / tiers
    lens = [wl, wl, wl]
    built = int(round(tiers * top))
    wings = [[], [], []]
    for i in range(built):
        lens[i % 3] *= 0.88
        for k in range(3):
            a = math.radians(90 + 120 * k)
            ln = lens[k]
            if ln < ww * 0.55:
                continue
            wings[k].append(K.box("%s_w%d_%d" % (name, k, i), (math.cos(a) * ln / 2, math.sin(a) * ln / 2, th * (i + 0.5)),
                                  (ln, ww, th * 0.995), "glassb" if i % 2 else "metal", rot=(0, 0, a), parent=root))
    for k in range(3):
        if wings[k]:
            K.join(wings[k], "%s_wing%d" % (name, k))
    if top >= 1.0:
        K.cyl(name + "_core", (0, 0, body_h + (H * 0.18) / 2), ww * 0.45, H * 0.18, "metal", parent=root, r2=ww * 0.3)
        K.cyl(name + "_spire", (0, 0, body_h + H * 0.18 + H * 0.05), ww * 0.3, H * 0.1, "white", parent=root, r2=0.05)
    return root


def city(seed=4, n=26, r0=18, r1=60):
    rnd = random.Random(seed)
    for i in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(r0, r1)
        h = rnd.uniform(6, 26)
        K.box("city%d" % i, (r * math.cos(a), r * math.sin(a), h / 2), (rnd.uniform(4, 7), rnd.uniform(4, 7), h),
              ("glassb", "cream", "stone", "metal")[i % 4])


def desert_ground(size=400):
    K.box("ground", (0, 0, -0.5), (size, size, 1), "sand")


def worker(name, loc, rot=0.0, body="orange", h=1.0):
    return K.Bean(name, loc, body=body, hat="helmet", h=h, rot=rot)


def pump(name, loc, rot=0.0):
    root = K.empty(name, loc, rot=(0, 0, rot))
    K.box(name + "_base", (0, 0, 0.8), (5.0, 2.4, 1.6), "red", parent=root, bevel=0.15)
    K.box(name + "_cab", (-1.6, 0, 2.1), (1.6, 2.2, 1.2), "white", parent=root, bevel=0.1)
    pist = K.empty(name + "_pi", (1.0, 0, 1.6), root)
    K.cyl(name + "_cyl", (0, 0, 0.8), 0.45, 1.6, "metal", parent=pist)
    for w in (-1.6, 1.6):
        K.cyl(name + "_wh%s" % w, (w, 0, 0.35), 0.45, 2.6, "dark", parent=root, rot=(math.pi / 2, 0, 0))
    return root, pist


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def pipe_up(S, x=3.4, y=-0.6, z1=60.0):
        S.pipe = K.cyl("pipe", (x, y, z1 / 2), 0.35, z1, "orange")
        S.blob = K.sphere("blob", (x, y, 0), 0.7, "conc_d", scale=(1, 1, 1.8))
        S.px, S.py, S.pz1 = x, y, z1

    def blob_at(S, t, t0, t1):
        u = K.seg(t, t0, t1)
        S.blob.location = (S.px, S.py, 1 + (S.pz1 - 1) * K.ease_in(u))
        K.hide(S.blob, not (t0 <= t <= t1 + 0.2))

    # 1 hook: liquid concrete climbs 600 m up a half-built tower before it sets
    def b(S):
        desert_ground(); city(n=14)
        burj("burj", top=0.8)
        pipe_up(S, z1=58)
        S.anchors.update(top=(3.4, -0.6, 58), bot=(3.4, -0.6, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 8), 40, -25, -2, 22), P((0, 0, 40), 75, -10, -4, 22))
        blob_at(S, t, 0.4, T.w(0, 7))
    add(0.0, b, a, "hook", DUSK)

    # 2 the Burj Khalifa in Dubai, the tallest building in the world
    def b(S):
        desert_ground(); city(n=30)
        burj("burj")
        S.anchors.update(top=(0, 0, H), bot=(0, 0, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 30), 130, -40, 5, 26), P((0, 0, 45), 125, 15, 10, 26))
    add(T.l0(1), b, a, "burj", DAY)

    # 3 problem one: summer heat over 50 C; concrete cracks when it dries fast
    def b(S):
        desert_ground()
        S.sun = K.sphere("sun", (8, 40, 26), 6, "yellow")
        S.thm = K.cyl("therm", (-0.6, 3.6, 3.5), 0.45, 5.0, "white")
        S.merc = K.cyl("merc", (-0.6, 3.25, 1.5), 0.25, 1.0, "red")
        K.sphere("bulb", (-0.6, 3.3, 1.0), 0.6, "red")
        S.slab = K.box("slab", (2.5, 0, 0.3), (6, 6, 0.6), "concrete")
        S.cracks = []
        rnd = random.Random(8)
        for k in range(7):
            o = K.box("crack%d" % k, (2.5 + rnd.uniform(-2, 2), rnd.uniform(-2.4, 1.0), 0.62), (rnd.uniform(1.2, 2.6), 0.1, 0.04),
                      "dark", rot=(0, 0, rnd.uniform(-1.2, 1.2)))
            S.cracks.append(o)
    def a(S, u, lt, t):
        K.cam_path(u, P((1.0, 1.0, 2.4), 15, -15, 16, 28), P((1.5, 0.5, 1.6), 12, 5, 26, 28))
        h = 1.0 + 4.0 * K.ease(K.seg(t, T.w(2, 4), T.w(2, 8)))
        S.merc.scale.z = h
        S.merc.location.z = 1.0 + h / 2
        S.sun.scale = (1 + 0.06 * math.sin(t * 6),) * 3
        for k, c in enumerate(S.cracks):
            g = K.seg(t, T.w(2, 10) + 0.12 * k, T.w(2, 10) + 0.12 * k + 0.25)
            c.scale.x = max(0.02, g)
    add(T.l0(2), b, a, "heat", HOT)

    # 4 so they poured at night and mixed in ice
    def b(S):
        desert_ground()
        K.sphere("moon", (-12, 50, 30), 3, "cream")
        S.drum = K.empty("drum", (0, 0, 2.6), rot=(0, math.radians(70), 0))
        K.cyl("drum_b", (0, 0, 0), 1.6, 4.0, "orange", parent=S.drum, r2=1.0)
        for k in range(4):
            K.box("drum_s%d" % k, (0, 0, -1.2 + 0.9 * k), (3.3, 0.2, 0.25), "white", parent=S.drum)
        K.box("truck", (-0.4, 0, 0.9), (6.5, 2.6, 1.0), "white", bevel=0.1)
        K.box("cab", (-3.4, 0, 2.0), (1.8, 2.6, 1.6), "red", bevel=0.15)
        S.ice = [K.box("ice%d" % k, (2.0 + 0.3 * (k % 3), -0.5 + 0.4 * (k % 2), 7), (0.6, 0.6, 0.6), "glassb",
                       rot=(0.3 * k, 0.5 * k, 0), bevel=0.08) for k in range(8)]
        S.w = worker("wk", (4.2, -2.2, 0), rot=0.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0.5, 0, 3.0), 20, -30, 12, 28), P((1.5, 0, 3.0), 16, -12, 10, 28))
        S.drum.rotation_euler.z = t * 2
        for k, c in enumerate(S.ice):
            p = K.seg(t, T.w(3, 5) + 0.12 * k, T.w(3, 5) + 0.12 * k + 0.5)
            c.location.z = 7 - 3.6 * K.ease_in(p)
            K.hide(c, p >= 1.0 or t < T.w(3, 5) - 0.3)
        S.w.pose(t, arms=(0.3, 0.3), arms_fwd=(0.8, 0.8) if t > T.w(3, 5) else (0, 0), brow=0.2)
    add(T.l0(3), b, a, "night_ice", NIGHT)

    # 5 the hardest question: how does heavy concrete climb to the top?
    def b(S):
        desert_ground(); city(n=12)
        burj("burj", top=0.85)
        S.w = worker("wk", (5, -6, 0), rot=0.4, h=1.4)
        S.bucket = K.cyl("bucket", (3.5, -4.5, 0.7), 0.9, 1.4, "conc_d", r2=1.1)
        S.anchors["head"] = S.w.head
    def a(S, u, lt, t):
        K.cam_path(u, P((3, -4, 2.2), 10, -20, -10, 22), P((0, 0, 30), 70, -8, -12, 22))
        S.w.pose(t, look=(0, 1), brow=-0.6, arms=(0.3, 2.6), mouth=0.3)
    add(T.l0(4), b, a, "question", DAY)

    # 6 the strongest pumps of the day pushed it more than 600 m — a record
    def b(S):
        desert_ground(); city(n=12)
        burj("burj", top=0.8)
        S.pp, S.pist = pump("pump", (3.4, -5.0, 0))
        pipe_up(S, z1=58)
        S.anchors.update(top=(3.4, -0.6, 58), bot=(3.4, -0.6, 0))
    def a(S, u, lt, t):
        if t < T.w(5, 6):
            K.cam_path(K.seg(t, T.l0(5), T.w(5, 6)), P((3.4, -5, 1.6), 9, -35, 10, 26), P((3.4, -5, 1.6), 7, -20, 8, 26))
        else:
            K.cam_path(K.seg(t, T.w(5, 6), T.l1(5)), P((2, 0, 10), 40, -20, -6, 22), P((0, 0, 40), 80, -10, -4, 22))
        S.pist.location.z = 1.6 + 0.35 * abs(math.sin(t * 5))
        blob_at(S, t, T.w(5, 6), T.w(5, 14))
    add(T.l0(5), b, a, "pump", DAY)

    # 7 the most dangerous problem: the wind
    def b(S):
        desert_ground(); city(n=20)
        burj("burj")
        rnd = random.Random(2)
        S.streaks = [(K.cyl("st%d" % k, (0, 0, 0), 0.12, 9, "white", rot=(0, math.pi / 2, 0)), rnd.uniform(-8, 8),
                      rnd.uniform(10, 75), rnd.uniform(0, 1)) for k in range(22)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 45), 120, -30, 5, 26), P((0, 0, 50), 100, -10, 8, 26))
        for o, y, z, ph in S.streaks:
            p = (t * 0.5 + ph) % 1.0
            o.location = (-60 + 120 * p, y - 12, z)
    add(T.l0(6), b, a, "wind", WIND)

    # 8 vortices peel off behind it and rock it left and right (top view)
    def b(S):
        K.box("ground", (0, 0, -0.5), (300, 300, 1), "sand")
        S.tw = K.cyl("tw", (0, 0, 3), 2.0, 6, "glassb")
        S.vx = [K.torus("vx%d" % k, (0, 0, 0.2), 1.3, 0.25, "white") for k in range(8)]
        S.ar = [PR.arrow3d("wind%d" % k, (-18, -6 + 3 * k, 0.4), (-11, -6 + 3 * k, 0.4), m="n2", r=0.25) for k in range(5)]
    def a(S, u, lt, t):
        K.cam_orbit((4, 0, 0), 36, 0, 89, 30)
        f = 1.1
        S.tw.location.y = 0.7 * math.sin(2 * math.pi * f * t / 2) if t > T.w(7, 7) else 0.0
        for k, v in enumerate(S.vx):
            tk = T.w(7, 4) + k * 0.45
            p = t - tk
            K.hide(v, p < 0)
            sd = 1 if k % 2 == 0 else -1
            v.location = (2.5 + 4.2 * max(0, p), sd * 1.6, 0.2)
            v.rotation_euler.z = -sd * p * 5
            v.scale = (max(0.02, min(1.0, 0.3 + p)),) * 3
    add(T.l0(7), b, a, "vortex", WIND)

    # 9 they shaped it like a desert flower with three wings
    def b(S):
        K.box("ground", (0, 0, -0.5), (300, 300, 1), "sand")
        S.petals = []
        for k in range(3):
            a_ = math.radians(90 + 120 * k)
            r = K.empty("pet%d" % k, (0, 0, 0.3), rot=(0, 0, a_))
            K.sphere("pets%d" % k, (2.2, 0, 0), 2.0, "white", parent=r, scale=(1.4, 0.55, 0.15))
            S.petals.append(r)
        K.sphere("pistil", (0, 0, 0.5), 0.8, "yellow", scale=(1, 1, 0.5))
        S.plan = burj("plan", (0, 0, 0), tiers=3, top=1.0, s=1.0, wl=5.0, ww=2.0)
        S.plan.scale = (0.02, 0.02, 0.02)
    def a(S, u, lt, t):
        K.cam_orbit((0, 0, 0), 18, 30 * u, 80, 30)
        g = K.ease(K.seg(t, T.w(8, 6), T.w(8, 7) + 0.4))
        for p in S.petals:
            p.scale = (max(0.02, 1 - g),) * 3
        S.plan.scale = (max(0.02, g),) * 3
        S.plan.rotation_euler.z = 0.3 * (1 - g)
    add(T.l0(8), b, a, "flower", GROUND)

    # 10 the higher it rises, the wings step back in turn like a spiral stair
    def b(S):
        desert_ground(); city(n=10, r0=30)
        S.bj = burj("burj", tiers=26, top=1.0)
    def a(S, u, lt, t):
        K.cam_orbit((0, 0, 32), 110, -60 + 110 * u, 12, 26)
    add(T.l0(9), b, a, "spiral", DAY)

    # 11 the wind never meets the same shape twice: its vortices break up small
    def b(S):
        K.box("ground", (0, 0, -0.5), (300, 300, 1), "sand")
        S.plan = burj("plan", (0, 0, 0), tiers=3, top=1.0, wl=3.0, ww=1.4)
        rnd = random.Random(6)
        S.vx = [(K.torus("vs%d" % k, (0, 0, 0.3), 0.45, 0.12, "white"), rnd.uniform(-2.2, 2.2), rnd.uniform(0, 1)) for k in range(16)]
        S.ar = [PR.arrow3d("wind%d" % k, (-18, -6 + 3 * k, 0.4), (-11, -6 + 3 * k, 0.4), m="n2", r=0.25) for k in range(5)]
    def a(S, u, lt, t):
        K.cam_orbit((4, 0, 0), 36, 0, 89, 30)
        S.plan.rotation_euler.z = 0.8 * math.sin(t * 0.7)
        for v, y, ph in S.vx:
            p = (t * 0.6 + ph) % 1.0
            v.location = (2.5 + 14 * p, y * (1 + p), 0.3)
            v.scale = (max(0.02, 1.0 - 0.9 * p),) * 3
            v.rotation_euler.z = t * 6
    add(T.l0(10), b, a, "break_up", WIND)

    # 12 underground: about 200 piles going down more than 40 m
    def b(S):
        K.box("soil", (0, 22, -10), (200, 40, 20), "clay")          # cut face y = 2
        K.box("raft", (0, 6, 0.9), (30, 12, 1.8), "concrete")
        burj("burj", (0, 6, 1.8), tiers=26, top=1.0, s=0.5)
        S.piles = []
        for i in range(9):
            for j in range(1):
                x = -12 + 3 * i
                p = K.cyl("pile%d_%d" % (i, j), (x + 1.5 * j, 2.0 + 0.0 * j, -4.2), 0.55, 8.4, "conc_d")
                S.piles.append((p, i))
        S.anchors.update(top=(-14.5, 1.5, 0), bot=(-14.5, 1.5, -8.4))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, -3), 36, -8, 6, 26), P((0, 2, -3.5), 30, 6, 4, 26))
        for p, i in S.piles:
            g = K.ease(K.seg(t, T.w(11, 6) + 0.06 * i, T.w(11, 6) + 0.06 * i + 0.5))
            p.scale.z = max(0.02, g)
            p.location.z = -8.4 * g / 2
    add(T.l0(11), b, a, "piles", GROUND)

    # 13 in storms its head moves only about a man's height
    def b(S):
        desert_ground(); city(n=16)
        S.bj = burj("burj")
        S.man = K.Bean("man", (6.5, -2, H * 0.72 - 0.2), body="green", h=1.6)   # a giant man for scale (1 unit = 10 m)
        S.man.root.scale = (0.19,) * 3
        S.anchors["top"] = (0, 0, H * 0.95)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, H * 0.8), 40, -20, 2, 28), P((0, 0, H * 0.8), 32, -6, 0, 28))
        sway = 0.012 * math.sin(t * 2.2)
        S.bj.rotation_euler.y = sway
        S.man.pose(t, brow=1.0, mouth=0.3, look=(-1, 0.3))
    add(T.l0(12), b, a, "sway", dict(NIGHT, bg="dusk"))

    # 14 tomorrow's puzzle: two guards, two doors, one never tells the truth
    def b(S):
        K.box("floor", (0, 0, -0.5), (60, 60, 1), "stone")
        K.box("wall", (0, 4.5, 4), (24, 1, 8), "brick")
        for k, x in enumerate((-3.5, 3.5)):
            K.box("door%d" % k, (x, 3.95, 2.2), (3.0, 0.2, 4.4), "wood", bevel=0.05)
            K.sphere("knob%d" % k, (x + 1.0, 3.8, 2.1), 0.18, "gold")
        S.g = [K.Bean("guard%d" % k, (x, 1.8, 0), body="blue", h=1.3, hat="cap", belt="gold") for k, x in enumerate((-1.2, 1.2))]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, 2.2), 13, -10, 6, 30), P((0, 2, 2.2), 10, 0, 4, 30))
        for k, g in enumerate(S.g):
            g.pose(t + k, brow=-0.6 if k else 0.4, arms=(0.2, 0.2), look=(0.6 * math.sin(t * 2 + k), 0))
    add(T.w(13, 1), b, a, "teaser", dict(DAY, bg="grad:5a2a1a:2a120a", clouds=False))
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 5), text="إسمنت سائل… إلى السماء؟", x=0.5, y=0.14, size=105, fill=Y)
    add(type="ruler", t0=T.w(0, 5), t1=T.l1(0) + 0.1, top="top", bot="bot", text="600 م", ticks=6, tdx=-140)
    add(type="card", t0=T.w(1, 1), t1=T.w(1, 5), text="برج خليفة", x=0.5, y=0.14, size=120, bg=(255, 214, 40))
    add(type="ruler", t0=T.w(1, 8), t1=T.l1(1) + 0.1, top="top", bot="bot", text="+800 م", ticks=8, tdx=-150)
    add(type="text", t0=T.w(2, 6), t1=T.w(2, 9), text="+50°", x=0.5, y=0.14, size=190, fill=R)
    add(type="emoji", t0=T.w(2, 6), t1=T.w(2, 9), code="1f525", x=0.8, y=0.15, size=150)
    add(type="card", t0=T.w(2, 10), t1=T.l1(2) + 0.1, text="يتشقق!", x=0.5, y=0.14, size=120, bg=R, rot=-4)
    add(type="emoji", t0=T.w(3, 3), t1=T.l1(3) + 0.1, code="1f319", x=0.78, y=0.13, size=150)
    add(type="emoji", t0=T.w(3, 5), t1=T.l1(3) + 0.1, code="1f9ca", x=0.25, y=0.15, size=150)
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="كيف يصعد؟", x=0.5, y=0.14, size=150, fill=Y)
    add(type="emoji", t0=T.w(4, 4), t1=T.l1(4) + 0.1, code="1f914", anchor="head", dx=140, dy=-60, size=140)
    add(type="card", t0=T.w(5, 1), t1=T.w(5, 6), text="أقوى المضخات", x=0.5, y=0.14, size=105, bg=W_)
    add(type="ruler", t0=T.w(5, 10), t1=T.l1(5) + 0.1, top="top", bot="bot", text="+600 م", ticks=6, tdx=-150)
    add(type="emoji", t0=T.w(5, 15), t1=T.l1(5) + 0.1, code="1f3c6", x=0.78, y=0.15, size=170)
    add(type="text", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="الريح!", x=0.5, y=0.14, size=190, fill=W_)
    add(type="emoji", t0=T.w(6, 3), t1=T.l1(6) + 0.1, code="1f4a8", x=0.8, y=0.24, size=160)
    add(type="card", t0=T.w(7, 4), t1=T.w(7, 7), text="الدوامات", x=0.5, y=0.14, size=115, bg=W_)
    add(type="emoji", t0=T.w(7, 5), t1=T.w(7, 7), code="1f300", x=0.8, y=0.15, size=150)
    add(type="card", t0=T.w(7, 7), t1=T.l1(7) + 0.1, text="اليمين واليسار", x=0.5, y=0.14, size=105, bg=R)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="زهرة الصحراء", x=0.5, y=0.14, size=110, bg=(255, 214, 40))
    add(type="text", t0=T.w(8, 6), t1=T.l1(8) + 0.1, text="3", x=0.82, y=0.25, size=200, fill=W_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="بالتناوب", x=0.5, y=0.14, size=115, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.w(10, 7), text="شكل جديد", x=0.5, y=0.14, size=115, bg=G)
    add(type="emoji", t0=T.w(10, 7), t1=T.l1(10) + 0.1, code="2705", x=0.8, y=0.15, size=160)
    add(type="text", t0=T.w(11, 5), t1=T.w(11, 11), text="~200", x=0.5, y=0.14, size=170, fill=Y)
    add(type="ruler", t0=T.w(11, 11), t1=T.l1(11) + 0.1, top="top", bot="bot", text="+40 م", ticks=4, tdx=-140)
    add(type="card", t0=T.w(12, 2), t1=T.w(12, 6), text="العواصف", x=0.5, y=0.14, size=110, bg=W_)
    add(type="card", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="طول رجل فقط", x=0.5, y=0.14, size=105, bg=G)
    add(type="card", t0=T.l0(13), t1=T.w(13, 1), text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 1), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=105, bg=W_)
    add(type="emoji", t0=T.w(13, 7), t1=T.l1(13) + 0.6, code="1f6aa", x=0.5, y=0.25, size=140)
    return O


def sfx(T):
    S = [("pump", 0.2, -4), ("whoosh", T.w(0, 5)), ("riser", T.w(0, 3), -6), ("ding", T.w(1, 1)), ("whoosh", T.w(1, 5)),
         ("tick", T.w(1, 11)), ("sting", T.w(2, 3)), ("fizz", T.w(2, 6), -4), ("clang", T.w(2, 10)), ("clang", T.w(2, 11)),
         ("pour", T.w(3, 1), -4), ("pop", T.w(3, 5)), ("pop", T.w(3, 5) + 0.25), ("pop", T.w(3, 5) + 0.5),
         ("whoosh", T.l0(4)), ("pump", T.w(5, 1)), ("whoosh", T.w(5, 6)), ("ding", T.w(5, 14)), ("ding", T.w(5, 16)),
         ("air", T.l0(6)), ("air", T.l0(7), -3), ("whoosh", T.w(7, 4)), ("whoosh", T.w(7, 5)), ("boing", T.w(7, 9)),
         ("pop", T.w(8, 4)), ("ding", T.w(8, 6)), ("whoosh", T.l0(9)), ("ding", T.w(10, 4)), ("pop", T.w(10, 7)),
         ("dig", T.w(11, 6)), ("dig", T.w(11, 6) + 0.3), ("thud", T.w(11, 8)), ("rumble", T.l0(12), -6),
         ("ding", T.w(12, 8)), ("ding", T.l0(13)), ("riser", T.w(13, 1), -4)]
    S += [("riser", T.l0(5) - 2.6, -4), ("riser", T.l0(8) - 2.6, -4)]
    return S


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled through the heat problem and the hard question, stop, full + lifted at the record pumps;
    muffled under the wind danger, stop, full + lifted at the desert-flower answer."""
    return [("muffle", T.l0(2), T.l0(3) - 0.1), ("muffle", T.l0(4), T.l0(5) - 0.7), ("cut", T.l0(5) - 0.7, T.l0(5)),
            ("lift", T.l0(5), T.l0(6)), ("muffle", T.l0(6), T.l0(8) - 0.7), ("cut", T.l0(8) - 0.7, T.l0(8)),
            ("lift", T.l0(8), T.l1(10))]
