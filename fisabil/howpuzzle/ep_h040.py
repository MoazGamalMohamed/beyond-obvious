"""FS-H040 «كيف يعمل المحرك النفاث» — the turbofan.

Suck, squeeze, bang, blow: the big fan draws air in; rows of compressor blades squeeze the core air; fuel burns in
the compressed air; the hot gas expands and rushes out the back, turning the turbine on its way. The turbine
shaft drives the fan and the compressor, so the cycle keeps itself going while fuel burns. Pushing air backwards
pushes the engine forwards (Newton's third law). In modern high-bypass engines most of the thrust comes from the
cold fan air that flows around the core.

Cut-away side view: engine axis along x (air flows toward +x), camera on -y; the near half of the casing is
removed.
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["يبتلع", "النفاث", "أربع", "المروحه", "الشفرات", "الوقود", "الخلف", "التوربين", "محور", "الدوره",
             "الطائره", "الأمام", "الثالث", "البارد", "أختها"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
LAB = {"bg": "grad:1b2240:3c2a66", "clouds": False, "vignette": 0.35}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}

XF, XC0, XC1, XB0, XB1, XT0, XT1, XE = -3.3, -2.4, -0.3, 0.0, 1.3, 1.5, 2.5, 4.2
RCASE, RCORE = 2.05, 1.05
AX = (0, math.pi / 2, 0)          # turns a z-axis primitive onto the x axis


def rotor(name, x, r, n, m, chord=0.22, twist=0.6):
    g = K.empty(name, (x, 0, 0))
    parts = [K.cyl(name + "_hub", (0, 0, 0), 0.32 * r + 0.1, 0.18, "dark", rot=AX, parent=g, verts=20)]
    for k in range(n):
        a = 2 * math.pi * k / n
        parts.append(K.box(name + "_b%d" % k, (0, 0.55 * r * math.cos(a), 0.55 * r * math.sin(a)),
                           (chord, 0.06, 0.9 * r), m, rot=(a - math.pi / 2, twist, 0), parent=g))
    K.join(parts, name + "_r")
    return g


def engine(S, cut=True):
    a0, a1 = (0.0, math.pi) if cut else (0.0, 2 * math.pi)
    K.shell("case", RCASE, RCASE - 0.15, XE - XF + 0.6, 0.12, "grey", rot=AX, loc=(XF - 0.6, 0, 0), a0=a0, a1=a1, seg=48)
    K.shell("core", RCORE, RCORE - 0.3, XE - XC0 - 0.4, 0.1, "concrete", rot=AX, loc=(XC0, 0, 0), a0=a0, a1=a1,
            seg=40)
    S.fan = rotor("fan", XF, 2.2 * RCASE / 2.2 - 0.1, 18, "dark", chord=0.35, twist=0.5)
    S.spin = K.sphere("spinner", (XF - 0.35, 0, 0), 0.42, "white", scale=(1.5, 1, 1), seg=16, rings=10)
    S.comp = [rotor("c%d" % k, XC0 + 0.5 * k, RCORE * (0.95 - 0.07 * k), 12, "steel_d" if k % 2 else "orange",
                    chord=0.18, twist=0.3) for k in range(4)]
    S.burn = K.shell("burner", 0.85, 0.85, XB1 - XB0, 0.22, "red", rot=AX, loc=(XB0, 0, 0), a0=a0, a1=a1, seg=32)
    S.turb = [rotor("t%d" % k, XT0 + 0.5 * k, 0.85 + 0.08 * k, 14, "gold", chord=0.18, twist=-0.3) for k in range(3)]
    S.shaft = K.cyl("shaft", ((XF + XT1) / 2, 0, 0), 0.12, XT1 - XF, "dark", rot=AX, verts=12)
    S.shaft_hi = K.cyl("shaft_hi", ((XF + XT1) / 2, -0.02, 0), 0.16, XT1 - XF, "yellow", rot=AX, verts=12)
    S.flames = [K.sphere("fl%d" % k, (0, 0, 0), 0.1, "orange" if k % 2 else "yellow", seg=10, rings=6)
                for k in range(14)]
    rnd = random.Random(4)
    S.air = []
    for k in range(70):
        core = k % 3 == 0
        r = rnd.uniform(0.25, 0.8) if core else rnd.uniform(1.25, 1.85)
        a = rnd.uniform(0, 2 * math.pi)
        o = K.sphere("air%d" % k, (0, 0, 0), 0.075, "n2", seg=8, rings=6)
        S.air.append(dict(o=o, core=core, r=r, a=a, ph=rnd.random()))
    S.hot = [K.sphere("hot%d" % k, (0, 0, 0), 0.085, "orange", seg=8, rings=6) for k in range(24)]
    S.anchors.update(fan=(XF, 0, RCASE + 0.6), comp=(XC0 + 0.9, 0, RCORE + 0.7), burn=((XB0 + XB1) / 2, 0, 1.6),
                     turb=((XT0 + XT1) / 2, 0, 1.6), shaft=(0, 0, -1.0), engine=(0, 0, RCASE + 0.8),
                     back=(XE + 0.6, 0, 0.6), bypass=(XC0, 0, 1.55))


def run(S, t, speed=1.0, burn=True, bypass_big=False):
    S.fan.rotation_euler = (10.0 * t * speed, 0, 0)
    S.spin.rotation_euler = (10.0 * t * speed, 0, 0)
    for k, g in enumerate(S.comp):
        g.rotation_euler = (14.0 * t * speed + k, 0, 0)
    for k, g in enumerate(S.turb):
        g.rotation_euler = (14.0 * t * speed + k, 0, 0)
    for d in S.air:
        ph = (d["ph"] + 0.22 * t * speed) % 1.0
        x = XF - 1.6 + (XE + 1.6 - XF + 1.6) * ph
        r = d["r"]
        if d["core"] and x > XC0:
            r = d["r"] * max(0.55, 1.0 - 0.45 * K.clamp((x - XC0) / (XC1 - XC0)))
        if d["core"] and x > XB0:
            K.hide(d["o"], True)
            continue
        K.hide(d["o"], False)
        s = 1.8 if (bypass_big and not d["core"]) else 1.0
        d["o"].scale = (s * 1.8, s, s)
        d["o"].location = (x, r * math.cos(d["a"]), r * math.sin(d["a"]))
    for k, o in enumerate(S.hot):
        ph = (k / 24.0 + 0.45 * t * speed) % 1.0
        x = XB1 + (XE + 2.0 - XB1) * ph
        a = 2.4 * k
        r = 0.45 + 0.15 * math.sin(k)
        K.hide(o, not burn)
        o.scale = (2.2 + 2.0 * ph, 1, 1)
        o.location = (x, r * math.cos(a), r * math.sin(a))
    for k, f in enumerate(S.flames):
        a = 2 * math.pi * k / 14
        K.hide(f, not burn)
        s = 0.8 + 0.5 * abs(math.sin(9 * t + k))
        f.scale = (s * 1.6, s, s)
        f.location = (XB0 + 0.3 + 0.7 * ((k * 0.37 + t) % 1.0), 0.72 * math.cos(a), 0.72 * math.sin(a))


def airliner(name, loc, s=1.0):
    g = K.empty(name, loc, scale=s)
    body = [K.cyl(name + "_f", (0, 0, 0), 0.9, 12.0, "white", rot=AX, parent=g, verts=28),
            K.sphere(name + "_n", (6.0, 0, 0), 0.9, "white", parent=g, scale=(1.8, 1, 1), seg=20, rings=12),
            K.sphere(name + "_t", (-6.0, 0, 0.1), 0.85, "white", parent=g, scale=(2.2, 1, 0.9), seg=20, rings=12)]
    K.join(body, name + "_body")
    K.box(name + "_win", (0.6, -0.86, 0.25), (9.0, 0.06, 0.18), "navy", parent=g)
    for sd in (-1, 1):
        K.box(name + "_w%d" % sd, (0.3, sd * 4.6, -0.3), (2.4, 8.0, 0.18), "blue", rot=(0, 0, sd * -0.35), parent=g)
        K.box(name + "_h%d" % sd, (-6.4, sd * 1.6, 0.3), (1.1, 2.8, 0.12), "blue", rot=(0, 0, sd * -0.4), parent=g)
        eng = K.cyl(name + "_e%d" % sd, (0.9, sd * 3.6, -1.0), 0.55, 2.2, "grey", rot=AX, parent=g, verts=20)
        K.cyl(name + "_ei%d" % sd, (2.02, sd * 3.6, -1.0), 0.42, 0.04, "dark", rot=AX, parent=g, verts=20)
        del eng
    K.box(name + "_fin", (-6.6, 0, 1.6), (1.6, 0.14, 2.4), "red", rot=(0, -0.45, 0), parent=g)
    return g


def coins(S, cx=0.0, cz=0.0, r=1.2):
    """two equal coins standing, front view (teaser of FS-Q040): one fixed, one rolling round it."""
    S.c0 = K.cyl("coin0", (cx, 0, cz), r, 0.22, "gold", rot=(math.pi / 2, 0, 0), verts=40)
    K.torus("rim0", (cx, -0.12, cz), r * 0.86, 0.05, "orange", rot=(math.pi / 2, 0, 0), seg=40, rseg=6)
    S.c1 = K.empty("coin1", (cx, 0, cz + 2 * r))
    K.cyl("coin1d", (0, 0, 0), r, 0.22, "yellow", rot=(math.pi / 2, 0, 0), parent=S.c1, verts=40)
    K.box("coin1m", (0, -0.13, 0.55 * r), (0.18, 0.04, 0.7 * r), "red", parent=S.c1)
    S.coin_r, S.coin_c = r, (cx, cz)


def roll_coin(S, f):
    """f in 0..1 = one trip round the fixed coin; the rolling coin turns twice."""
    r = S.coin_r
    cx, cz = S.coin_c
    a = 2 * math.pi * f
    S.c1.location = (cx + 2 * r * math.sin(a), 0, cz + 2 * r * math.cos(a))
    S.c1.rotation_euler = (0, 2 * a, 0)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the engine swallows air and blasts it out ----------------
    def b0(S):
        engine(S, cut=False)

    def a0(S, u, lt, t):
        run(S, t, 1.2)
        K.cam_orbit((-0.6, 0, 0.0), 15.0 - 1.5 * u, -64 + 10 * u, 10, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the cut-away: fan, compressor, burner, turbine, shaft ----------------
    def b1(S):
        engine(S, cut=True)

    def a1(S, u, lt, t):
        run(S, t, 0.7, burn=t >= T.w(5, 2))
        K.hide(S.shaft_hi, not (T.l0(8) <= t < T.l1(9)))
        # camera walks from the fan to the turbine as each step is named
        keys = [(T.l0(2), (0.4, 0, 0.0), 21.0, -10), (T.l0(3), (XF + 0.4, 0, 0.0), 8.0, -32),
                (T.l0(4), ((XC0 + XC1) / 2, 0, 0.0), 6.5, -24), (T.l0(5), ((XB0 + XB1) / 2, 0, 0.0), 6.0, -20),
                (T.l0(6), ((XB1 + XE) / 2, 0, 0.0), 7.5, -16), (T.l0(7), ((XT0 + XT1) / 2, 0, 0.0), 6.0, -22),
                (T.l0(8), (0.4, 0, 0.0), 21.0, -8)]
        cur = keys[0]
        prev = keys[0]
        for k in keys:
            if t >= k[0]:
                prev, cur = cur, k
        f = K.ease(K.seg(t, cur[0], cur[0] + 0.9))
        K.cam_path(f, dict(target=prev[1], dist=prev[2], yaw=prev[3], pitch=12, lens=28),
                   dict(target=cur[1], dist=cur[2], yaw=cur[3], pitch=12, lens=28))
    add(T.l0(2), b1, a1, "cutaway", LAB)

    # ---------------- the plane: air back, engine forward ----------------
    def b2(S):
        S.plane = airliner("plane", (0, 0, 0))
        S.back = [PR.arrow3d("ab%d" % sd, (-0.5, sd * 3.6, -1.0), (-7.0, sd * 3.6, -1.0), "n2", r=0.3, head=1.2)
                  for sd in (-1, 1)]
        S.fwd = PR.arrow3d("fw", (3.0, 0, 2.6), (10.0, 0, 2.6), "lime", r=0.35, head=1.4)
        for k in range(6):
            PR.cloud_puff("cl%d" % k, (-14 + 6 * k, 12 + 3 * (k % 2), -4 + 3 * (k % 3)), s=1.6)
        S.anchors.update(plane=(0, 0, 3.4), back=(-4.0, 0, -1.0), fwd=(5.0, 0, 3.2))

    def a2(S, u, lt, t):
        S.plane.location = (0, 0, 0.15 * math.sin(1.3 * t))
        for a in S.back:
            K.hide(a, t < T.l0(11))
        K.hide(S.fwd, t < T.l0(12))
        K.cam_orbit((0.0, 0, 0.6), 30.0 - 2 * u, -62 + 8 * u, 14, 28)
    add(T.l0(10), b2, a2, "plane", SKY)

    # ---------------- bypass: most thrust from the cold fan air ----------------
    def b3(S):
        engine(S, cut=True)

    def a3(S, u, lt, t):
        run(S, t, 0.8, bypass_big=True)
        K.hide(S.shaft_hi, True)
        K.cam_orbit((0.4, 0, 0.0), 21.0, -14 + 8 * u, 12, 28)
    add(T.l0(14), b3, a3, "bypass", LAB)

    # ---------------- teaser: a coin rolling round its twin ----------------
    def bt(S):
        coins(S)
        K.box("felt", (0, 0.4, 0), (20, 0.2, 20), "green")

    def at(S, u, lt, t):
        roll_coin(S, 0.4 * u)
        K.cam_orbit((0, 0, 1.2), 17.5, -6 + 6 * u, 4, 28)
    add(T.w(15, 4), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="يبتلع الهواء", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="المحرك النفاث", anchor="engine", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="أربع خطوات", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(3, 1), t1=T.l1(3) + 0.1, text="1  المروحة", x=0.5, y=0.12, size=105, bg=B)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="2  الضاغط", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(6) + 0.1, text="3  الوقود يحترق", x=0.5, y=0.12, size=100, bg=R)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="4  التوربين", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.l0(8), t1=T.l1(8) + 0.1, text="محور التوربين", anchor="shaft", dy=80, size=95, bg=Y_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="الهواء إلى الخلف", anchor="back", dy=-90, size=90, bg=B)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="المحرك إلى الأمام", anchor="fwd", dy=-80, size=90,
        bg=G_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="الفعل ورد الفعل", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(14, 3), t1=T.l1(14) + 0.1, text="هواء المروحة البارد", anchor="bypass", dy=-120, size=88,
        bg=B)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: لغز القطعتين", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -4), ("rumble", 0.3, -10), ("pop", T.w(1, 1)), ("ding", T.w(2, 1)), ("whoosh", T.w(3, 1), -8),
            ("whoosh", T.w(4, 1), -8), ("boom", T.w(5, 2), -8), ("whoosh", T.l0(6), -6), ("clang", T.w(7, 1), -8),
            ("ding", T.l0(8)), ("riser", T.l0(10), -10), ("whoosh", T.w(11, 2), -6), ("whoosh", T.w(12, 2), -6),
            ("ding", T.w(13, 3)), ("pop", T.w(14, 3)), ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before 'but how does the plane move?'; lift on the third law."""
    return [("cut", T.l1(9), T.l0(10)), ("lift", T.l0(13), T.l1(13))]
