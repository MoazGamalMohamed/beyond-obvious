"""FS-H061 «كيف ترفع يدك السيارة» — the hydraulic jack (Pascal's principle).

Facts (checked): a bottle or trolley jack holds oil in a narrow pump cylinder and a wide ram cylinder joined by a
channel. Pressure applied to an enclosed liquid is passed on equally everywhere (Pascal's principle), so force =
pressure x area: if the ram's area is 20 times the pump piston's, the ram pushes with 20 times the force of the hand.
Energy is conserved: the pump piston must travel 20 times as far as the ram rises (20 cm of pumping for 1 cm of lift),
so the handle is worked many times; a one-way (check) valve stops the oil flowing back. A car (about 1.5 t) weighs
about twenty times a 75 kg person. Hydraulic car brakes use the same principle (small master cylinder at the pedal,
larger pistons at the wheels).
Sources: Wikipedia "Pascal's law", "Hydraulic jack", "Hydraulic brake"; HyperPhysics "Pascal's principle" (hydraulic
press: force ratio = area ratio, distance ratio inverse).

Units: 1 = 10 cm in the jack cut-away; 1 = 1 m around the car.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["بيدك", "عشرين", "الرافعة", "بالزيت", "الضيق", "الواسع", "الضغط", "نفسه", "قوة", "ثمن",
             "سنتيمترا", "الذراع", "الصمام", "فرامل", "التاجر"]

SKY = {"bg": "grad:8fd0ff:fff2d8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
SHOP = {"bg": "grad:2c3e50:6a8caf", "clouds": False, "vignette": 0.3}
BLUE = {"bg": "grad:0f2a4a:2f6f9f", "clouds": False, "vignette": 0.3}
WARM = {"bg": "grad:ffe1c0:ff9f7a", "clouds": False, "vignette": 0.25}


def car(name, loc=(0, 0, 0), col="teal"):
    """small car along x, wheels at x = +-1.3, y = +-0.8; returns the root (pivot at the rear axle line)."""
    g = K.empty(name, loc)
    K.box(name + "_body", (0, 0, 0.75), (3.9, 1.7, 0.7), col, parent=g, bevel=0.15)
    K.box(name + "_cab", (-0.2, 0, 1.4), (2.2, 1.5, 0.7), col, parent=g, bevel=0.2)
    K.box(name + "_win", (-0.2, -0.76, 1.42), (1.9, 0.04, 0.5), "glassb", parent=g)
    for sx in (-1, 1):
        for sy in (-1, 1):
            K.cyl(name + "_w%d%d" % (sx > 0, sy > 0), (sx * 1.3, sy * 0.8, 0.38), 0.38, 0.28, "ink",
                  parent=g, rot=(math.pi / 2, 0, 0), verts=18)
            K.cyl(name + "_h%d%d" % (sx > 0, sy > 0), (sx * 1.3, sy * 0.95, 0.38), 0.16, 0.05, "grey",
                  parent=g, rot=(math.pi / 2, 0, 0), verts=12)
    K.box(name + "_lamp", (1.95, -0.55, 0.85), (0.04, 0.3, 0.15), "yellow", parent=g)
    return g


def garage(S):
    K.box("floor", (0, 0, -0.05), (30, 30, 0.1), "conc_d")
    K.box("wall", (0, 4.0, 2.0), (30, 0.2, 4.0), "cream")
    S.car = car("car", (0, 0, 0))
    S.jack = K.empty("jack", (1.3, -1.3, 0))
    K.box("jbase", (0, 0, 0.08), (0.5, 0.5, 0.16), "red", parent=S.jack, bevel=0.03)
    K.cyl("jbody", (0, 0, 0.35), 0.16, 0.4, "red", parent=S.jack, verts=16)
    S.ram = K.cyl("jram", (0, 0, 0.6), 0.1, 0.4, "metal", parent=S.jack, verts=14)
    S.lever = K.empty("lever", (0.15, -0.1, 0.3), parent=S.jack)
    K.cyl_between("lev", (0, 0, 0), (0.9, -0.6, 0.35), 0.03, "metal", parent=S.lever, verts=8)
    S.man = K.Bean("man", (2.6, -2.3, 0.0), body="orange", h=0.75, hat="cap", rot=math.radians(-60))
    S.anchors.update(car=(0, 0, 2.4), hand=(2.6, -2.3, 2.0))


def pump(S, t, rate=1.6, lift=0.0):
    """lever strokes; the car's front lifts by `lift` (rad tilt about the rear axle)."""
    ph = math.sin(2 * math.pi * rate * t)
    S.lever.rotation_euler = (0, 0.35 * ph, 0)
    S.man.pose(t, arms=(0.9 + 0.3 * ph, 0.2), arms_fwd=(0.6 + 0.3 * ph, 0.0), look=(0.6, -0.3))
    S.car.rotation_euler.y = -lift
    S.car.location.x = -1.3 * (1 - math.cos(lift))


def cut(S):
    """cut-away jack: narrow pump cylinder (left), wide ram (right), oil channel and the valve ball."""
    K.box("bench", (0, 0, -0.6), (30, 12, 0.4), "wood_d")
    K.shell("pumpc", 0.55, 0.55, 5.0, 0.18, "steel", loc=(-3.0, 0, -0.4), a0=math.pi, a1=2 * math.pi, cap="bottom")
    K.shell("ramc", 1.95, 1.95, 5.0, 0.25, "steel", loc=(2.0, 0, -0.4), a0=math.pi, a1=2 * math.pi, cap="bottom")
    K.box("chan", (-0.5, 0.25, -0.15), (4.2, 0.5, 0.5), "steel")
    S.oil_p = K.cyl("oilp", (-3.0, 0.05, 1.0), 0.37, 2.8, "orange", verts=24)
    S.oil_r = K.cyl("oilr", (2.0, 0.05, 1.0), 1.66, 2.8, "orange", verts=40)
    K.box("oilc", (-0.5, 0.25, -0.15), (4.0, 0.42, 0.32), "orange")
    S.pis = K.cyl("pis", (-3.0, 0.05, 2.7), 0.37, 0.5, "metal", verts=24)
    K.cyl_between("rod", (-3.0, 0.05, 2.9), (-3.0, 0.05, 4.6), 0.1, "metal", parent=S.pis)
    S.ramp = K.cyl("ramp", (2.0, 0.05, 2.7), 1.66, 0.5, "metal", verts=40)
    S.load = car("mini", (2.0, 0.5, 3.4), col="teal")
    S.load.scale = (0.9, 0.9, 0.9)
    S.valve = K.sphere("valve", (-1.6, 0.25, -0.15), 0.18, "red", seg=12, rings=8)
    S.anchors.update(narrow=(-3.0, 0, 6.0), wide=(2.0, 0, 7.2), oil=(-0.5, 0, 0.6), valve=(-1.6, 0, 0.6))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- one hand lifts the car ----------------
    def b0(S):
        garage(S)
        S.ppl = [K.Bean("pp%d" % k, (-2.6 + 0.42 * (k % 10), -2.6 - 0.6 * (k // 10), 0), body="orange", h=0.24)
                 for k in range(20)]
        S.anchors.update(ppl=(-0.7, -2.9, 1.2))

    def a0(S, u, lt, t):
        lift = 0.12 * K.ease(K.seg(t, 0.3, T.l1(0)))
        pump(S, t, lift=lift)
        many = t >= T.l0(1)
        for k, p in enumerate(S.ppl):
            K.hide(p.root, not many or t < T.l0(1) + 0.05 * k)
            p.pose(t + k)
        K.cam_orbit((0.0, -1.2, 0.9), 13.0 - 1.0 * u, -30 + 8 * u, 16, 30)
    add(0.0, b0, a0, "lift", SKY)

    def a2(S, u, lt, t):
        pump(S, t, lift=0.12)
        for p in S.ppl:
            K.hide(p.root, True)
        K.cam_orbit((1.3, -1.3, 0.5), 4.0 - 0.6 * u, -40 + 10 * u, 10, 30)
    add(T.l0(2), b0, a2, "jack", SKY)

    # ---------------- inside: two tubes full of oil; the narrow one pushed by the hand, the wide one lifts ---------
    def b3(S):
        cut(S)
        S.push = PR.arrow3d("push", (-3.0, -0.6, 7.4), (-3.0, -0.6, 5.2), "red", r=0.16, head=0.5)
        S.up = PR.arrow3d("upa", (2.0, -2.9, 2.2), (2.0, -2.9, 4.6), "yellow", r=0.22, head=0.6)
        S.pres = [PR.arrow3d("pr%d" % k, (x, -0.8, z), (x + dx, -0.8, z + dz), "white", r=0.08, head=0.25)
                  for k, (x, z, dx, dz) in enumerate([(-3.0, 1.2, -0.3, 0), (-3.0, 1.2, 0.3, 0), (2.0, 1.2, -1.1, 0),
                                                     (2.0, 1.2, 1.1, 0), (2.0, 1.4, 0, 0.9), (-0.5, -0.15, 0.8, 0)])]

    def a3(S, u, lt, t):
        down = 0.6 * (0.5 - 0.5 * math.cos(2 * math.pi * 0.8 * t)) if t >= T.l0(4) else 0.0
        S.pis.location.z = 2.7 - down
        rise = 0.15 * K.ease(K.seg(t, T.l0(5), T.l1(6)))
        S.ramp.location.z = 2.7 + rise
        S.load.location.z = 3.4 + rise
        K.hide(S.push, not (T.l0(4) <= t < T.l1(4) + 0.2))
        K.hide(S.up, t < T.l0(5))
        for a in S.pres:
            K.hide(a, t < T.w(6, 2))
        K.cam_orbit((-0.4, 0, 2.6), 21.0 - 1.5 * u, -6 + 6 * u, 8, 28)
    add(T.l0(3), b3, a3, "inside", BLUE)

    # ---------------- twenty narrow pistons fit in the wide one: twenty times the force ----------------
    def b7(S):
        K.box("plate", (0, 0, -0.1), (20, 20, 0.2), "dark")
        r = 0.6
        S.small = K.cyl("small", (-3.6, 0, 0.1), r, 0.2, "orange", verts=32)
        Rb = r * math.sqrt(20.0)                 # twenty times the area
        K.cyl("big", (1.4, 0, 0.05), Rb + 0.12, 0.1, "metal", verts=64)
        S.tiles = []
        for k in range(20):
            a0, a1 = 2 * math.pi * k / 20, 2 * math.pi * (k + 1) / 20
            pts = [(0.0, 0.0)] + [(Rb * math.cos(a0 + (a1 - a0) * j / 6), Rb * math.sin(a0 + (a1 - a0) * j / 6))
                                  for j in range(7)]
            S.tiles.append(K.poly_prism("wd%d" % k, pts, 0.12, "orange" if k % 2 else "yellow", loc=(1.4, 0, 0.18),
                                        rot=(math.pi / 2, 0, 0)))
        S.anchors.update(small=(-3.6, 0, 1.2), big=(1.4, 0, 3.2))

    def a7(S, u, lt, t):
        for k, tl in enumerate(S.tiles):
            K.hide(tl, t < T.w(7, 2) + 0.06 * k)
        K.cam_orbit((-0.6, 0, 0.0), 15.0 - 1.0 * u, 0, 72, 28)
    add(T.l0(7), b7, a7, "area", BLUE)

    # ---------------- the price: twenty centimetres of pushing for one centimetre of lift ----------------
    def b10(S):
        cut(S)
        S.rl = K.box("ruler_l", (-4.0, 0.0, 4.0), (0.2, 0.1, 2.0), "yellow")
        S.rr = K.box("ruler_r", (4.8, 0.0, 3.0), (0.2, 0.1, 0.1), "yellow")
        S.anchors.update(rl=(-4.9, 0, 4.0), rr=(5.6, 0, 3.4))

    def a10(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(10, 1), T.w(10, 3)))
        S.pis.location.z = 2.7 - 2.0 * f
        S.ramp.location.z = 2.7 + 0.1 * f
        S.load.location.z = 3.4 + 0.1 * f
        S.valve.location.z = -0.15 + (0.12 if (int(t * 3) % 2) else 0.0) * (t >= T.l0(12))
        if t >= T.l0(11):
            ph = 0.5 - 0.5 * math.cos(2 * math.pi * 1.2 * (t - T.l0(11)))
            S.pis.location.z = 2.7 - 2.0 * ph
            n = int(1.2 * (t - T.l0(11)))
            S.ramp.location.z = 2.8 + 0.1 * n
            S.load.location.z = 3.5 + 0.1 * n
        K.cam_orbit((-0.4, 0, 2.6), 21.0 - 1.0 * u, -6 + 4 * u, 8, 28)
    add(T.l0(10), b10, a10, "price", BLUE)

    # ---------------- the same idea in your car's brakes ----------------
    def b13(S):
        K.box("floor", (0, 0, -0.05), (30, 30, 0.1), "asphalt")
        S.wheel = K.cyl("disc", (0, 0, 1.6), 1.3, 0.12, "metal", rot=(math.pi / 2, 0, 0), verts=40)
        K.cyl("tyre", (0, 0.35, 1.6), 1.6, 0.5, "ink", rot=(math.pi / 2, 0, 0), verts=40)
        S.cal = K.box("caliper", (0.0, -0.2, 2.75), (1.0, 0.6, 0.6), "red", bevel=0.08)
        S.pedal = K.empty("pedal", (-4.0, -0.2, 0.6))
        K.box("pd", (0, 0, 0.6), (0.5, 0.15, 1.2), "dark", parent=S.pedal)
        S.pipe = K.cyl_between("pipe", (-3.7, -0.2, 0.6), (0.0, -0.2, 2.75), 0.06, "orange", verts=8)
        S.anchors.update(brake=(0.0, 0, 4.2))

    def a13(S, u, lt, t):
        S.pedal.rotation_euler.y = 0.35 * K.ease(K.seg(t, T.w(13, 2), T.w(13, 3)))
        S.wheel.rotation_euler.z = 0.0
        K.cam_orbit((-1.6, 0, 1.6), 11.0 - 1.0 * u, -20 + 8 * u, 10, 28)
    add(T.l0(13), b13, a13, "brakes", SHOP)

    # ---------------- teaser: a merchant's balance with weights (FS-Q061) ----------------
    def bt(S):
        import ep_q061 as Q
        Q.shop(S)

    def at(S, u, lt, t):
        K.cam_orbit((0.3, 0, 2.0), 21.0 - 1.0 * u, -10 + 8 * u, 8, 30)
    add(T.w(14, 2), bt, at, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="بيدك وحدها!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="أثقل منك عشرين مرة", x=0.5, y=0.12, size=90, bg=W_)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="فما السر؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="بالزيت", anchor="oil", dy=-20, size=105, bg=(255, 170, 90))
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="الضيق", anchor="narrow", dy=-30, size=100, bg=W_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="الواسع", anchor="wide", dy=-30, size=100, bg=W_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="الضغط نفسه", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="أكبر بعشرين مرة", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="قوة يدك", x=0.5, y=0.12, size=110, bg=G_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="عشرين مرة", x=0.5, y=0.21, size=105, bg=G_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="لها ثمن", x=0.5, y=0.12, size=115, bg=R)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="عشرين سنتيمترا", anchor="rl", dy=-40, size=85, bg=Y_)
    add(type="card", t0=T.w(10, 6), t1=T.l1(10) + 0.1, text="سنتيمترا", anchor="rr", dy=-40, size=85, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="تكرر الحركة", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(12, 0), t1=T.l1(12) + 0.1, text="الصمام", anchor="valve", dy=-40, size=105, bg=R)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="فرامل سيارتك", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.6, text="أثقال الميزان", x=0.5, y=0.14, size=105, bg=W_)
    return O


def sfx(T):
    return [("pump", 0.2, -6), ("pump", 0.8, -6), ("pop", T.w(1, 1)), ("pop", T.l0(2)), ("whoosh", T.l0(3), -8),
            ("pour", T.w(3, 4), -10), ("pump", T.l0(4), -6), ("rumble", T.l0(5), -12), ("ding", T.w(6, 2)),
            ("pop", T.w(7, 2)), ("ding", T.w(8, 4)), ("groan", T.w(9, 3), -10), ("pop", T.w(10, 2)),
            ("pop", T.w(10, 6)), ("pump", T.l0(11), -6), ("clang", T.w(12, 0), -8), ("thud", T.w(13, 3), -6),
            ("ding", T.l0(14)), ("pop", T.w(14, 2))]


def music_cues(T):
    return [(0.0, "Wallpaper.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the inside view; lift on the twenty-times force; muffle under the cost."""
    return [("cut", T.l0(3) - 0.5, T.l0(3)), ("lift", T.l0(8), T.l1(8)), ("muffle", T.l0(9), T.l1(10))]
