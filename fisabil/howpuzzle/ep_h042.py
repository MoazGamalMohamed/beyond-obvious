"""FS-H042 «كيف يضبط البندول الساعة» — the anchor escapement.

A falling weight turns the escape wheel; left free, the wheel would spin away in moments. The pendulum rocks an
anchor above the wheel; its two pallets let the wheel advance one step per swing and then catch it again (the
tick), and each release gives the pendulum a small push so it keeps swinging. A pendulum about 1 m long takes
about one second per swing, and the swing time depends on the length (Huygens' pendulum clock, 1656, made
clocks far more accurate).

Front view, wheel in the x-z plane, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_q041 import pendulum_clock
except ImportError:      # post.py imports this file outside Blender
    K = PR = pendulum_clock = None

HIGHLIGHT = ["قلب", "الإفلات", "الثقل", "لحظات", "البندول", "المرساة", "طرفان", "خطوة", "الآخر", "صوت",
             "دفعة", "ثانية", "طول", "أدق", "الذهب"]

ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
RW = 1.6                 # escape wheel radius
NT = 15                  # teeth
PIV = (0, -0.3, RW + 1.7)
PER = 2.0                # pendulum period (s): one second per swing
AMP = 0.16
STEP = 360.0 / NT / 2    # degrees per swing


def wheel(name, loc):
    g = K.empty(name, loc)
    parts = [K.cyl(name + "_d", (0, 0, 0), RW * 0.82, 0.16, "gold", rot=(math.pi / 2, 0, 0), parent=g, verts=40)]
    for k in range(NT):
        a = 2 * math.pi * k / NT
        parts.append(K.box(name + "_t%d" % k, (0.9 * RW * math.sin(a), 0, 0.9 * RW * math.cos(a)), (0.14, 0.16, 0.42),
                           "gold", rot=(0, a + 0.45, 0), parent=g))
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        parts.append(K.box(name + "_win%d" % k, (0.45 * RW * math.sin(a), -0.02, 0.45 * RW * math.cos(a)),
                           (0.42, 0.2, 0.42), "orange", rot=(0, a, 0), parent=g))
    K.join(parts, name + "_w")
    K.cyl(name + "_ax", (0, 0.2, 0), 0.12, 0.8, "dark", rot=(math.pi / 2, 0, 0), parent=g, verts=12)
    return g


def anchor(S):
    S.anc = K.empty("anchor", PIV)
    px, pz = PIV[0], PIV[2]
    arms = []
    for sd in (-1, 1):
        tip = (sd * 0.75 * RW, -0.3, 0.72 * RW)
        arms.append(K.cyl_between("arm%d" % sd, (0, 0, 0), (tip[0] - px, 0, tip[2] - pz), 0.11, "red", parent=S.anc))
        arms.append(K.box("pal%d" % sd, (tip[0] - px, 0, tip[2] - pz - 0.12), (0.2, 0.2, 0.36), "red",
                          rot=(0, sd * 0.5, 0), parent=S.anc))
    arms.append(K.sphere("ahub", (0, 0, 0), 0.2, "red", parent=S.anc, seg=12, rings=8))
    K.join(arms, "anchor_body")
    S.tips = [K.sphere("tip%d" % sd, (sd * 0.75 * RW, -0.55, 0.62 * RW), 0.16, "pink", seg=10, rings=6)
              for sd in (-1, 1)]
    S.pend = K.empty("pend", PIV)
    K.box("rod", (0, -0.45, -4.2), (0.08, 0.06, 8.4), "dark", parent=S.pend)
    K.cyl("bob", (0, -0.45, -8.6), 0.75, 0.22, "gold", rot=(math.pi / 2, 0, 0), parent=S.pend, verts=32)
    S.anchors.update(anchor=(0, 0, PIV[2] + 0.9), tips=(0, 0, 0.8 * RW), bob=(0, 0, PIV[2] - 7.5))


def movement(S, weight=True):
    K.box("plate", (0, 0.6, 0.0), (9.0, 0.3, 14.0), "wood_d")
    S.w = wheel("ew", (0, 0, 0))
    S.drum = K.cyl("drum", (0, 0.35, 0), 0.5, 0.4, "steel_d", rot=(math.pi / 2, 0, 0), verts=24)
    if weight:
        S.rope = K.box("rope", (0.5, 0.3, -2.0), (0.05, 0.05, 4.0), "cream")
        S.wt = K.cyl("weight", (0.5, 0.3, -4.2), 0.45, 1.4, "navy", verts=20)
    anchor(S)
    S.ring = K.torus("ring", (0, -0.6, 0.7 * RW), 0.3, 0.05, "yellow", rot=(math.pi / 2, 0, 0), seg=24, rseg=6)
    S.anchors.update(wheel=(0, 0, RW + 0.5), weight=(0.5, 0, -3.0))


def tick_state(t, t0):
    """pendulum angle, wheel angle (deg) and fraction since the last release."""
    tt = max(0.0, t - t0)
    th = AMP * math.sin(2 * math.pi * tt / PER)
    n = int(tt / (PER / 2))
    f = (tt - n * PER / 2) / (PER / 2)
    snap = K.ease(K.clamp(f / 0.12))
    return th, STEP * (n + snap), f


def set_tick(S, t, t0, weight_drop=0.0):
    th, wa, f = tick_state(t, t0)
    S.pend.rotation_euler = (0, th, 0)
    S.anc.rotation_euler = (0, th, 0)
    S.w.rotation_euler = (0, math.radians(wa), 0)
    if getattr(S, "wt", None) is not None:
        S.wt.location = (0.5, 0.3, -4.2 - weight_drop)
        S.rope.scale = (1, 1, (4.0 + weight_drop) / 4.0)
        S.rope.location = (0.5, 0.3, -2.0 - weight_drop / 2)
    return f


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: the anchor and the wheel, ticking ----------------
    def b0(S):
        movement(S)

    def a0(S, u, lt, t):
        f = set_tick(S, t, 0.0)
        K.hide(S.ring, f > 0.35)
        S.ring.scale = (1 + 3 * f,) * 3
        for o in S.tips:
            K.hide(o, True)
        K.cam_orbit((0, 0, 1.2), 9.0 - 1.0 * u, -24 + 14 * u, 10, 28)
    add(0.0, b0, a0, "hook", ROOM)

    # ---------------- the weight; without the pendulum the wheel runs away ----------------
    def b1(S):
        movement(S)

    def a1(S, u, lt, t):
        free = t >= T.w(3, 2)
        if not free:
            f = set_tick(S, t, 0.0, weight_drop=0.3 * u)
            K.hide(S.ring, True)
        else:
            g = t - T.w(3, 2)
            drop = min(5.0, 0.3 + 1.6 * g * g)
            S.w.rotation_euler = (0, drop / 0.5, 0)
            S.wt.location = (0.5, 0.3, -4.2 - drop)
            S.rope.scale = (1, 1, (4.0 + drop) / 4.0)
            S.rope.location = (0.5, 0.3, -2.0 - drop / 2)
            K.hide(S.ring, True)
        K.hide(S.anc, free)
        K.hide(S.pend, free)
        for o in S.tips:
            K.hide(o, True)
        K.cam_orbit((0, 0, -1.6), 21.0, -14 + 8 * u, 6, 28)
    add(T.l0(2), b1, a1, "weight", ROOM)

    # ---------------- the pendulum, the anchor, one step per swing ----------------
    def b2(S):
        movement(S)
        S.push = PR.arrow3d("push", (-1.6, -0.9, PIV[2] - 6.0), (-0.4, -0.9, PIV[2] - 6.0), "lime", r=0.12, head=0.4)

    def a2(S, u, lt, t):
        f = set_tick(S, t, T.l0(4))
        K.hide(S.ring, not (T.l0(9) <= t < T.l1(9)) or f > 0.35)
        S.ring.scale = (1 + 3 * f,) * 3
        th = S.anc.rotation_euler[1]
        for k, o in enumerate(S.tips):
            K.hide(o, not (T.l0(6) <= t < T.l1(8)))
            sd = (-1, 1)[k]
            x0, z0 = sd * 0.75 * RW - PIV[0], 0.6 * RW - PIV[2]
            o.location = (PIV[0] + x0 * math.cos(th) + z0 * math.sin(th), -0.55,
                          PIV[2] - x0 * math.sin(th) + z0 * math.cos(th))
        K.hide(S.push, not (T.w(10, 3) <= t < T.l1(10)) or f > 0.5)
        if t < T.l0(6):
            K.cam_orbit((0, 0, -2.0), 24.0, -10 + 6 * u, 6, 28)
        else:
            K.cam_orbit((0, 0, 1.0), 10.0, -12 + 6 * u, 8, 28)
        if t >= T.l0(10):
            K.cam_orbit((0, 0, -2.0), 24.0, -6, 6, 28)
    add(T.l0(4), b2, a2, "pendulum", ROOM)

    # ---------------- length sets the swing time ----------------
    def b3(S):
        K.box("beam", (0, 0, 9.2), (9, 0.6, 0.4), "wood_d")
        S.p1 = K.empty("p1", (-1.5, 0, 9.0))
        K.box("p1r", (0, 0, -3.5), (0.07, 0.06, 7.0), "dark", parent=S.p1)
        K.sphere("p1b", (0, 0, -7.2), 0.55, "gold", parent=S.p1, seg=16, rings=10)
        S.p2 = K.empty("p2", (2.0, 0, 9.0))
        K.box("p2r", (0, 0, -0.9), (0.07, 0.06, 1.8), "dark", parent=S.p2)
        K.sphere("p2b", (0, 0, -2.0), 0.55, "red", parent=S.p2, seg=16, rings=10)
        S.anchors.update(p1=(-1.5, 0, -0.2), p2=(2.0, 0, 5.4))

    def a3(S, u, lt, t):
        tt = t - T.l0(11)
        S.p1.rotation_euler = (0, 0.26 * math.sin(2 * math.pi * tt / PER), 0)
        S.p2.rotation_euler = (0, 0.26 * math.sin(2 * math.pi * tt / (PER / 2)), 0)
        K.cam_orbit((0.2, 0, 4.4), 22.5, -6 + 6 * u, 4, 28)
    add(T.l0(11), b3, a3, "length", SOFT)

    # ---------------- clocks became far more accurate ----------------
    def b4(S):
        S.clk = pendulum_clock("gclock", (0, 0, 0))
        K.box("pwall", (0, 1.4, 4.0), (20, 0.4, 20), "teal")
        K.box("pfloor", (0, -4, -0.1), (20, 12, 0.2), "wood_d")

    def a4(S, u, lt, t):
        S.clk["bob"].rotation_euler = (0, 0.25 * math.sin(2 * math.pi * t / PER), 0)
        S.clk["minute"].rotation_euler = (0, 2.0 + 0.3 * t, 0)
        K.cam_orbit((0, 0, 3.6), 16.0, 12 - 10 * u, 6, 28)
    add(T.l0(13), b4, a4, "clock", ROOM)

    # ---------------- teaser: a gold bar in sevenths ----------------
    def bt(S):
        gold_bar(S)

    def at(S, u, lt, t):
        S.bar.rotation_euler = (0, 0, 0.3 * math.sin(0.8 * t))
        K.cam_orbit((0, 0, 0.6), 20.0, -14 + 10 * u, 34, 28)
    add(T.w(14, 4), bt, at, "teaser", DARK)
    return L


def gold_bar(S, cut=None):
    """a gold bar of seven equal parts with marked cut lines (teaser of FS-Q042)."""
    S.bar = K.empty("bar", (0, 0, 0))
    parts = [K.box("bar%d" % k, (-3.0 + k, 0, 0.35), (0.98, 1.4, 0.7), "gold", bevel=0.04, parent=S.bar)
             for k in range(7)]
    K.join(parts, "bar_body")
    K.box("velvet", (0, 0, -0.1), (12, 8, 0.2), "red")
    return S.bar


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="قلب الساعة", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.l0(1), t1=T.l1(1) + 0.1, text="آلية الإفلات", anchor="anchor", dy=-60, size=100, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="الثقل", anchor="weight", dy=-40, size=105, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="في لحظات", x=0.5, y=0.12, size=110, bg=R)
    add(type="card", t0=T.l0(4), t1=T.l1(4) + 0.1, text="البندول", anchor="bob", dy=-90, size=110, bg=G_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="المرساة", anchor="anchor", dy=-60, size=105, bg=W_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="طرفان", x=0.5, y=0.12, size=115, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="خطوة", x=0.5, y=0.12, size=120, bg=G_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="صوت الساعة", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="دفعة", anchor="bob", dy=-90, size=110, bg=G_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="بطول متر، ثانية", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="طول البندول", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="أدق بكثير", x=0.5, y=0.12, size=115, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: سبيكة الذهب", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    out = [("tick", 0.05 + k * PER / 2, -8) for k in range(int(T.l0(2) / (PER / 2)))]
    out += [("thud", T.w(2, 3), -10), ("whoosh", T.w(3, 2), -4), ("clang", T.w(3, 2) + 1.4, -6)]
    out += [("tick", T.l0(4) + k * PER / 2, -8) for k in range(int((T.l1(10) - T.l0(4)) / (PER / 2)))]
    out += [("pop", T.w(6, 1)), ("ding", T.w(7, 3)), ("pop", T.w(10, 3)), ("ding", T.w(11, 2)),
            ("ding", T.w(13, 3)), ("ding", T.l0(14)), ("coins", T.w(14, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the ticking at the start; a cut before 'here comes the pendulum'; lift at the end."""
    return [("muffle", 0.0, T.l1(1)), ("cut", T.l1(3), T.l0(4)), ("lift", T.l0(13), T.l1(13))]
