"""FS-H033 «كيف تعمل شفرة توربين الرياح» — the wind-turbine blade.

Big offshore blades (over 100 m) are longer than the 80 m wingspan of the largest airliner. A blade is laid up
from glass-fibre cloth and resin in two half moulds and the halves are glued together. Its section is an airfoil,
so the wind gives it a sideways lift that turns the rotor. The tip travels much faster than the root (tip speeds
near 300 km/h), so the blade is twisted to meet the apparent wind at the right angle along its length. A gearbox
behind the hub speeds the slow rotor up for the generator, yaw motors turn the nacelle into the wind, and in a
storm the pitch system turns every blade edge-on to the wind so the rotor stops safely.
"""
import math

try:
    import kit3d as K
    import fbk as F
except ImportError:      # post.py imports this file outside Blender
    K = F = None

HIGHLIGHT = ["أطول", "الطائرات", "الزجاج", "النصفان", "جناح", "ملوية", "أسرع", "القطار", "التروس", "المولد",
             "الريح", "العاصفة", "بحافتها", "تسلم", "تسعة"]

SKY = {"bg": "grad:7fd3ff:fff4d6", "clouds": True, "sun": (0.5, -0.6, 0.7)}
SEA = {"bg": "grad:66c6ff:e8f8ff", "clouds": True, "sun": (0.4, -0.7, 0.6), "vignette": 0.15}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
SHOP = {"bg": "grad:ffe9c8:d8e6ff", "clouds": False, "vignette": 0.3}
STORM = {"bg": "grad:3b4a66:11182a", "clouds": False, "vignette": 0.45}


def rotor_angle(t, w=0.9):
    return -w * t


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: one blade on its trailer, the largest airliner over it ----------------
    def b0(S):
        K.box("ground", (0, 0, -0.1), (120, 120, 0.2), "grass")
        K.box("road", (0, 0, 0.0), (60, 4.0, 0.06), "dark")
        for k in range(12):
            K.box("lane%d" % k, (-27 + 5 * k, 0, 0.04), (2.0, 0.15, 0.02), "white")
        bl = F.blade("big", 13.6, 1.5, 0.45, 12, "white")
        bl.rotation_euler = (0, math.pi / 2, 0)
        bl.location = (-6.8, 0, 1.15)
        K.box("tipband", (6.5, 0, 1.15), (0.5, 0.55, 0.6), "red")
        K.box("trail_a", (-5.8, 0, 0.45), (2.6, 2.0, 0.3), "orange")
        K.box("trail_b", (4.0, 0, 0.45), (2.0, 1.8, 0.3), "orange")
        for x in (-6.6, -5.0, 3.4, 4.6):
            for sd in (-1, 1):
                K.cyl("wh%.1f%d" % (x, sd), (x, sd * 0.9, 0.3), 0.3, 0.25, "ink", rot=(math.pi / 2, 0, 0), verts=16)
        S.plane = F.airliner("jet", (0, 0, 6.2), s=1.31, rot=math.pi / 2)
        S.anchors.update(blade=(0, 0, 2.0), jet=(0, 0, 7.5))

    def a0(S, u, lt, t):
        S.plane.location = (0.0, 0, 6.2 + 0.2 * math.sin(2 * t))
        K.cam_orbit((0.0, 0, 3.2), 33.0 - 2.0 * u, -16 + 8 * u, 16, 28)
    add(0.0, b0, a0, "hook", SKY)

    # ---------------- the giant turning at sea ----------------
    def b1(S):
        K.box("sea", (0, 0, -0.05), (400, 400, 0.1), "water")
        S.tb = F.Turbine("t0", (0, 0, 0), s=1.0, sea=True)
        S.far = [F.Turbine("t%d" % k, (x, y, 0), s=1.0, sea=True) for k, (x, y) in
                 enumerate(((-14, 30), (12, 38), (-30, 60), (26, 70)), 1)]
        S.anchors.update(rotor=(0, 0, 11.5))

    def a1(S, u, lt, t):
        S.tb.spin(rotor_angle(t))
        for k, f in enumerate(S.far):
            f.spin(rotor_angle(t) + k)
        K.cam_look((4.0 - 3.0 * u, -15.0, 2.0), (0.0, 0, 8.8), 28)
    add(T.l0(1), b1, a1, "giant", SEA)

    # ---------------- the factory: glass cloth in two half moulds ----------------
    def b2(S):
        K.box("floor", (0, 0, -0.7), (60, 60, 0.2), "concrete")
        foil = F.airfoil(n=14)
        n = len(foil)
        up = [p for p in foil if p[1] >= 0.0]
        lo = [p for p in foil if p[1] <= 0.0]
        S.halves = []
        for nm, pts, col, z0 in (("top", up, "white", 0.0), ("bot", lo, "cream", 0.0)):
            secs = []
            for i in range(9):
                s = i / 8
                c = 2.6 * (1 - 0.65 * s)
                secs.append([((x - 0.3) * c, 10.0 * s - 5.0, y * c * 1.6) for x, y in pts] +
                            [((pts[-1][0] - 0.3) * c, 10.0 * s - 5.0, 0.0), ((pts[0][0] - 0.3) * c, 10.0 * s - 5.0, 0.0)])
            S.halves.append(F.loft("half_" + nm, secs, col))
        S.halves[0].rotation_euler = (0, 0, 0)
        K.box("mould_lo", (0, 0, -0.32), (3.6, 10.8, 0.5), "blue", bevel=0.05)
        S.cloth = [K.box("cloth%d" % k, (0, 0, 0), (2.3 - 0.15 * k, 9.6, 0.03), "white") for k in range(5)]
        S.anchors.update(mould=(0, 0, 1.0))

    def a2(S, u, lt, t):
        t_lay0, t_lay1 = T.l0(2), T.w(2, 3)
        for k, c in enumerate(S.cloth):
            f = K.ease_out(K.seg(t, t_lay0 + 0.35 * k, t_lay0 + 0.35 * k + 0.6))
            c.location = (0.0, 0.0, 6.0 - 5.6 * f + 0.03 * k)
            K.hide(c, t >= T.w(2, 3) + 0.8)
        fj = K.ease(K.seg(t, T.w(3, 3), T.w(3, 4) + 0.3))
        top = S.halves[0]
        top.location = (0, 0, 3.2 * (1 - fj) + 0.001)
        top.rotation_euler = (0, math.pi * (1 - fj), 0)
        K.hide(top, t < T.l0(3))
        S.halves[1].location = (0, 0, 0)
        K.cam_orbit((0, 0, 0.8), 22.0 - 1.5 * u, -38 + 12 * u, 36, 28)
    add(T.l0(2), b2, a2, "mould", SHOP)

    # ---------------- the section is a wing: wind pulls it sideways ----------------
    def b3(S):
        pts = [((x - 0.4) * 6.0, y * 6.0) for x, y in F.airfoil(n=20, thick=0.16, camber=0.06)]
        K.poly_prism("foil", pts[::-1], 1.0, "white", rot=(0, 0, 0))
        S.st = []
        for k in range(14):
            o = K.box("air%d" % k, (0, 0, 0), (1.1, 0.06, 0.07), "n2")
            S.st.append((o, -1.6 + 0.26 * k))
        S.lift = __import__("props").arrow3d("lift", (0.4, -0.7, 0.6), (0.4, -0.7, 3.6), "pink", r=0.12, head=0.45)
        S.anchors.update(foil=(0, 0, 1.4), lift=(0.4, 0, 3.4))

    def a3(S, u, lt, t):
        for k, (o, z) in enumerate(S.st):
            x = -6.0 + ((t * 3.0 + (k % 3) * 1.3) % 12.0)
            bump = 0.45 * math.exp(-((x + 0.2) / 1.6) ** 2) * (1 if z > 0 else 0.4)
            o.location = (x, -0.8, z + (bump if z > 0 else -0.2 * bump))
        K.hide(S.lift, t < T.w(4, 6))
        K.cam_orbit((0.0, 0, 0.5), 15.0, 0, 2, 28)
    add(T.l0(4), b3, a3, "foil", SOFT)

    # ---------------- twisted: the tip is fast, the root is slow ----------------
    def b4(S):
        S.tb = F.Turbine("tw", (0, 0, -9.0), s=1.0, stripe=True, twist=26)
        S.marks = [S.tb.chord_mark(0, 0.15), S.tb.chord_mark(0, 0.93, "yellow")]
        P = __import__("props")
        S.a_tip = P.arrow3d("v_tip", (0, -0.9, 0), (4.4, -0.9, 0), "red", r=0.12, head=0.5)
        S.a_root = P.arrow3d("v_root", (0, -0.9, 0), (1.3, -0.9, 0), "red", r=0.12, head=0.4)
        S.anchors.update(tip=(0, 0, 7.2), root=(0, 0, 1.6))

    def a4(S, u, lt, t):
        t6 = T.l0(6)
        a6 = rotor_angle(t6, 0.35)
        ang = rotor_angle(t, 0.35) if t < t6 else a6 + (round(a6 / (2 * math.pi / 3)) * 2 * math.pi / 3 - a6) * K.ease(K.seg(t, t6, t6 + 0.6))
        S.tb.spin(ang)
        S.a_tip.location = (0, 0, 6.9)
        S.a_root.location = (0, 0, 2.0)
        show = T.l0(6) <= t < T.l0(8)
        for m in S.marks:
            K.hide(m, t < T.l0(8))
        for p in S.tb.pitch[1:]:
            K.hide(p, t >= T.l0(8) + 0.5)
        K.hide(S.a_tip, not show)
        K.hide(S.a_root, not show)
        K.cam_orbit((0.4, 0, 3.4), 15.5, -10 + 6 * u, 6, 28)
    add(T.l0(5), b4, a4, "twist", SKY)

    # ---------------- one blade seen from its tip: root bar and tip bar cross ----------------
    def b4b(S):
        S.g = K.empty("bl_g", (0, 0, 0))
        F.blade("solo", 6.2, 0.75, 0.22, 26, "white", parent=S.g)
        for sp, m in ((0.15, "pink"), (0.93, "yellow")):
            c = 0.75 + (0.22 - 0.75) * ((sp - 0.08) / 0.92) ** 0.8
            tw = math.radians(26 * (1 - sp) ** 1.5)
            K.box("cm%d" % int(100 * sp), (0.0, 0, 6.2 * sp), (c + 0.6, 0.08, 0.08), m, rot=(0, 0, tw), parent=S.g)
        K.cyl("root_disc", (0, 0, -0.15), 0.6, 0.3, "grey", verts=32)
        S.anchors.update(tipv=(0, 0, 6.6))

    def a4b(S, u, lt, t):
        S.g.rotation_euler = (0, 0, 0.25 * math.sin(1.2 * t))
        f = K.ease(K.seg(t, T.l0(8), T.l0(8) + 1.2))
        K.cam_path(f, dict(target=(0, 0, 3.2), dist=9.5, yaw=-25, pitch=12, lens=28),
                   dict(target=(0, 0, 3.0), dist=6.0, yaw=-25, pitch=89, lens=40))
    add(T.l0(8), b4b, a4b, "twist2", SOFT)

    # ---------------- behind the hub: the gearbox speeds up the generator ----------------
    def b5(S):
        S.big = K.empty("g_big", (-1.6, 0, 0))
        K.cyl("g_big_d", (0, 0, 0), 2.0, 0.5, "orange", rot=(math.pi / 2, 0, 0), parent=S.big, verts=48)
        for k in range(30):
            a = 2 * math.pi * k / 30
            K.box("gbt%d" % k, (2.08 * math.cos(a), 0, 2.08 * math.sin(a)), (0.22, 0.5, 0.2), "orange",
                  rot=(0, -a, 0), parent=S.big)
        S.small = K.empty("g_small", (1.06, 0, 0))
        K.cyl("g_small_d", (0, 0, 0), 0.6, 0.5, "yellow", rot=(math.pi / 2, 0, 0), parent=S.small, verts=24)
        for k in range(9):
            a = 2 * math.pi * k / 9
            K.box("gst%d" % k, (0.68 * math.cos(a), 0, 0.68 * math.sin(a)), (0.2, 0.5, 0.18), "yellow",
                  rot=(0, -a, 0), parent=S.small)
        K.box("gen", (3.3, 0.6, 0), (2.4, 1.6, 1.8), "blue", bevel=0.12)
        S.shaft = K.empty("shaft", (1.06, 0, 0))
        K.box("shaft_b", (1.1, 0, 0), (2.2, 0.16, 0.16), "grey", parent=S.shaft)
        K.box("shaft_s", (1.1, 0, 0.1), (2.2, 0.17, 0.04), "red", parent=S.shaft)
        K.cyl("hub_shaft", (-3.8, 0, 0), 0.3, 2.4, "grey", rot=(0, math.pi / 2, 0))
        S.anchors.update(gears=(-1.0, 0, 2.6), gen=(3.3, 0, 1.3))

    def a5(S, u, lt, t):
        S.big.rotation_euler = (0, 0.25 * t, 0)
        S.small.rotation_euler = (0, -0.25 * t * 30 / 9, 0)
        S.shaft.rotation_euler = (-0.25 * t * 30 / 9 * 3, 0, 0)
        K.cam_orbit((0.2, 0, 0.2), 14.0, -18 + 10 * u, 16, 28)
    add(T.l0(9), b5, a5, "gears", SOFT)

    # ---------------- yaw: the head turns to face the wind ----------------
    def b6(S):
        K.box("sea", (0, 0, -0.05), (400, 400, 0.1), "water")
        S.tb = F.Turbine("yw", (0, 0, 0), s=1.0, sea=True)
        S.st = F.wind_streaks("wind", n=16, x=(-5, 5), z=(5, 14))
        S.anchors.update(head=(0, 0, 10.6))

    def a6(S, u, lt, t):
        S.tb.spin(rotor_angle(t))
        f = K.ease(K.seg(t, T.w(11, 1), T.l1(11)))
        S.tb.face(-0.9 * (1 - f))
        F.place_streaks(S.st, t, speed=7.0, rot=0.0)
        K.cam_orbit((0, 0, 8.6), 26.0, -48, 40, 28)
    add(T.l0(11), b6, a6, "yaw", SEA)

    # ---------------- storm: every blade turns edge-on and the rotor stops ----------------
    def b7(S):
        K.box("sea", (0, 0, -0.05), (400, 400, 0.1), "navy")
        S.tb = F.Turbine("st", (0, 0, 0), s=1.0, sea=True)
        S.rain = F.wind_streaks("rain", n=40, x=(-7, 7), z=(0, 16), length=0.9, m="n2", seed=7)
        S.anchors.update(rotor=(0, 0, 11.0), blade=(2.0, 0, 13.0))

    def a7(S, u, lt, t):
        tf = T.w(12, 2)
        fe = K.ease(K.seg(t, tf, tf + 1.6))
        S.tb.feather(fe)
        # rotor slows after feathering: integrate a decaying speed
        w0 = 1.2
        if t < tf:
            ang = -w0 * (t - T.l0(12))
        else:
            tau = 1.4
            ang = -w0 * (tf - T.l0(12)) - w0 * tau * (1 - math.exp(-(t - tf) / tau))
        S.tb.spin(ang)
        for o, x, z, ph in S.rain:
            y = -10 + ((t * 0.9 + ph) % 1.0) * 16
            o.location = (x + 0.6 * math.sin(t + ph * 9), y, z - ((t * 5 + ph * 7) % 16))
            o.rotation_euler = (0.9, 0, 0)
        if t < T.l0(13):
            K.cam_orbit((0, 0, 9.2), 22.0, -24, 6, 28)
        else:
            K.cam_orbit((0, 0, 9.2), 22.0 - 4.0 * K.ease(K.seg(t, T.l0(13), T.l1(13))), -24 + 18 * u, 6, 28)
    add(T.l0(12), b7, a7, "storm", STORM)

    # ---------------- teaser: the numbers to one hundred, the nines lit ----------------
    def bt(S):
        hi = set()
        for n in range(1, 101):
            if "9" in str(n):
                hi.add(((n - 1) % 10, (n - 1) // 10))
        S.tl = F.tiles("num", 10, 10, size=0.85, gap=0.12, hi=hi)
        S.anchors.update(grid=(0, 0, 5.2))

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 0), 22.5 - 1.0 * u, -8 + 8 * u, 4, 28)
    add(T.w(14, 4), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="أطول من جناحي الطائرة", x=0.5, y=0.12, size=98, fill=Y_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="ألياف الزجاج", anchor="mould", dy=-80, size=95, bg=W_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="النصفان", anchor="mould", dy=-80, size=105, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="مثل جناح الطائرة", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="ملوية؟", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="أسرع", anchor="tip", dy=-60, size=110, bg=R)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="بسرعة القطار السريع", x=0.5, y=0.13, size=88, bg=W_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="صندوق التروس", anchor="gears", dy=-60, size=95, bg=Y_)
    add(type="card", t0=T.w(10, 5), t1=T.l1(10) + 0.1, text="المولد أسرع", anchor="gen", dy=-60, size=105, bg=B)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="رأس التوربين", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="بحافتها", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="تسلم الشفرات", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: الرقم تسعة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -6), ("rumble", T.l0(1), -12), ("pop", T.w(2, 2)), ("clang", T.w(3, 4), -8),
            ("whoosh", T.l0(4), -8), ("pop", T.w(4, 6)), ("pop", T.w(5, 3)), ("whoosh", T.w(6, 3), -6),
            ("ding", T.w(7, 3)), ("clang", T.w(9, 1), -8), ("pop", T.w(10, 5)), ("whoosh", T.w(11, 1), -8),
            ("rumble", T.l0(12), -8), ("ding", T.w(13, 2)), ("ding", T.l0(14)), ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled through the storm; a cut before the safe stop; lift as the blades are saved."""
    return [("muffle", T.l0(12), T.l1(12) - 0.4), ("cut", T.l1(12) - 0.4, T.l0(13)), ("lift", T.l0(13), T.l1(13))]
