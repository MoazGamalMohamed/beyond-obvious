"""FS-Q031 «لغز القطار والنفق» — a 1 km train, a 1 km tunnel, 1 km per minute. How long to cross?

Quick answer "one minute" is wrong. After one minute the front comes out of the tunnel, but every car is still
inside; the last car leaves after a second minute. The front must travel the tunnel length plus the train length:
2 km at 1 km per minute = 2 minutes.

Scene: rails along +x, a tunnel from x = 0 to x = 10 with its front wall cut away, a train of length 10 (front at the
root). Story clock: the front is at x = 10 m(t) (m in minutes, 10 units per minute), so the picture is exact.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

from ep_h031 import train, tunnel, rails

HIGHLIGHT = ["كيلومتر", "النفق", "الدقيقة", "دقيقة", "دقيقتان", "مقدمة", "داخل", "الثانية", "آخر", "طول",
             "كيلومتران", "دقيقتين", "فرن"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}

LT = 10.0          # tunnel length = train length (1 km)
NC, CL, GAP = 4, 2.35, 0.2   # 4 cars of 2.35 with 0.2 gaps -> 10.0


# ============================ microwave oven (teaser; reused by FS-H032) ============================
def microwave(name, loc, cut=False, door_open=0.0):
    """a counter-top microwave: metal box, door with a dark window on the left, control panel on the right,
    turntable and a bowl inside. cut=True removes the front and top so the cavity shows (for FS-H032)."""
    g = K.empty(name, loc)
    W, D, H = 5.0, 3.4, 3.0
    P = dict(root=g)
    K.box(name + "_floor", (0, 0, 0.1), (W, D, 0.2), "grey", parent=g)
    K.box(name + "_back", (0, D / 2 - 0.1, H / 2), (W, 0.2, H), "grey", parent=g)
    K.box(name + "_left", (-W / 2 + 0.1, 0, H / 2), (0.2, D, H), "grey", parent=g)
    K.box(name + "_right", (W / 2 - 0.1, 0, H / 2), (0.2, D, H), "grey", parent=g)
    if cut:      # the side compartment stays open so the magnetron shows; a thin wall closes the cavity
        K.box(name + "_div", (W / 2 - 1.22, 0, H / 2), (0.06, D, H), "grey", parent=g)
    else:
        K.box(name + "_panel", (W / 2 - 0.65, 0, H / 2), (1.1, D, H), "white", parent=g)
    for k in range(3 if not cut else 0):
        K.cyl(name + "_knob%d" % k, (W / 2 - 0.65, -D / 2 - 0.05, 2.3 - 0.6 * k), 0.18, 0.12, "dark", parent=g,
              rot=(math.pi / 2, 0, 0))
    if not cut:
        K.box(name + "_lcd", (W / 2 - 0.65, -D / 2 - 0.02, 2.75), (0.8, 0.04, 0.25), "lime", parent=g)
    if not cut:
        K.box(name + "_top", (0, 0, H - 0.1), (W, D, 0.2), "white", parent=g)
        hinge = K.empty(name + "_hinge", (-W / 2, -D / 2, 0), parent=g)
        K.box(name + "_door", (1.95, -0.08, H / 2), (3.9, 0.16, H), "white", parent=hinge)
        K.box(name + "_window", (1.75, -0.18, H / 2), (2.7, 0.04, 1.9), "navy", parent=hinge)
        K.box(name + "_handle", (3.7, -0.3, H / 2), (0.14, 0.2, 1.6), "grey", parent=hinge)
        hinge.rotation_euler = (0, 0, -1.6 * door_open)
        P["hinge"] = hinge
    P["plate"] = K.cyl(name + "_plate", (-0.6, 0, 0.26), 1.15, 0.08, "glass", parent=g, verts=32)
    P["bowl"] = K.cyl(name + "_bowl", (-0.6, 0, 0.6), 0.65, 0.6, "orange", parent=g, r2=0.85, verts=24)
    return P


# ============================ scene ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def scene(S, measure=False):
        K.box("ground", (10, 0, -0.1), (90, 60, 0.2), "grass")
        rails("rl", -20, 40)
        tunnel("tn", 0.0, LT, cut=True)
        S.tr, _ = train("tr", (0, 0, 0), ncars=NC, carlen=CL, gap=GAP)
        S.flag = K.box("flag", (-LT + 0.15, 0, 1.75), (0.06, 0.06, 0.9), "white", parent=S.tr)
        K.box("flag_c", (-LT + 0.45, 0, 2.0), (0.55, 0.04, 0.38), "yellow", parent=S.tr)
        for k, (x, y) in enumerate(((-8, 6), (18, 7), (26, 5), (-14, -6), (30, -7))):
            PR.tree("tr%d" % k, (x, y, 0), h=3.0, seed=k)
        # the two lengths, as bars beside the track
        S.bt = K.box("bar_tn", (LT / 2, -2.2, 0.12), (LT - 0.1, 0.9, 0.2), "blue")
        S.bq = K.box("bar_tr", (LT * 1.5, -2.2, 0.12), (LT - 0.1, 0.9, 0.2), "yellow")
        S.ticks = [K.box("tickb%d" % k, (x, -2.2, 0.25), (0.14, 1.1, 0.45), "ink")
                   for k, x in enumerate((0.0, LT, 2 * LT))]
        S.anchors.update(train=(-LT / 2, 0, 3.2), tunnel=(LT / 2, 0, 4.2), exit=(LT + 0.6, 0, 3.0),
                         bt=(LT / 2, -2.2, 0.8), bq=(LT * 1.5, -2.2, 0.8), tail=(LT, 0, 3.2))

    def place(S, m):
        S.tr.location.x = LT * m

    # story minutes against show time
    def m_of(t):
        if t < T.l0(7):
            return 0.0
        if t < T.l1(7):
            return K.seg(t, T.l0(7), T.l1(7))
        if t < T.l0(9):
            return 1.0
        return 1.0 + K.seg(t, T.l0(9), T.w(9, 6) + 0.3)

    def cam_wide(u):
        K.cam_orbit((LT * 0.75, 0, 0.8), 30.0, -58 + 4 * u, 22, 28)

    # ---------------- the question ----------------
    def a0(S, u, lt, t):
        x = -LT * 0.6 + LT * 0.6 * K.ease(K.seg(t, 0.2, T.l1(2)))
        S.tr.location.x = x
        for o in [S.bt, S.bq] + S.ticks:
            K.hide(o, True)
        K.cam_orbit((x * 0.5 + LT * 0.25, 0, 0.8), 30.0 - 2 * u, -50 + 6 * u, 20, 28)
    add(0.0, scene, a0, "question", SKY)

    def ap(S, u, lt, t):
        place(S, 0.0)
        for o in [S.bt, S.bq] + S.ticks:
            K.hide(o, True)
        K.cam_orbit((LT * 0.4, 0, 0.8), 28.0, -52 + 4 * u, 20, 28)
    add(T.l0(4), scene, ap, "pause", DARK)

    def a5(S, u, lt, t):
        place(S, 0.0)
        for o in [S.bt, S.bq] + S.ticks:
            K.hide(o, True)
        K.cam_orbit((LT * 0.4, 0, 0.8), 28.0, -48 + 4 * u, 20, 28)
    add(T.l0(5), scene, a5, "guess", SOFT)

    # ---------------- the answer ----------------
    def a7(S, u, lt, t):
        m = m_of(t)
        place(S, m)
        K.hide(S.bt, t < T.w(10, 5))
        K.hide(S.bq, t < T.w(10, 7))
        for o in S.ticks:
            K.hide(o, t < T.w(10, 5))
        if t < T.l0(10):
            K.cam_orbit((LT * (0.5 + 0.5 * m), 0, 0.8), 28.0, -56, 22, 28)
        else:
            f = K.ease(K.seg(t, T.l0(10), T.l0(10) + 1.0))
            K.cam_path(f, dict(target=(LT, 0, 0.8), dist=28.0, yaw=-56, pitch=22, lens=28),
                       dict(target=(LT, -1.0, 0.4), dist=44.0, yaw=-8, pitch=30, lens=28))
    add(T.l0(7), scene, a7, "solve", SKY)

    # ---------------- teaser: the microwave oven ----------------
    def bt(S):
        K.box("counter", (0, 0.4, -0.2), (12, 5, 0.4), "wood")
        K.box("wall", (0, 3.2, 3), (14, 0.2, 8), "cream")
        S.mw = microwave("mw", (0, 0, 0), door_open=0.0)
        S.anchors.update(mw=(0, 0, 3.6))

    def at(S, u, lt, t):
        S.mw["hinge"].rotation_euler.z = -1.4 * K.ease(K.seg(lt, 0.8, 1.6))
        K.cam_orbit((0.2, 0, 1.5), 12.0 - 1.0 * u, -16 + 8 * u, 10, 28)
    add(T.w(12, 7), bt, at, "teaser", SOFT)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(1), text="كم دقيقة؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="كيلومتر", anchor="train", dy=-40, size=105, bg=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="كيلومتر", anchor="tunnel", dy=-40, size=105, bg=B)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="كيلومترا في الدقيقة", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.l0(3), t1=T.l1(3) + 0.1, text="فكم دقيقة؟", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="emoji", t0=T.w(5, 3), t1=T.l1(5) + 0.1, code="274c", x=0.5, y=0.12, size=120)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="دقيقة", x=0.5, y=0.22, size=120, bg=R)
    add(type="emoji", t0=T.w(6, 2), t1=T.l1(6) + 0.1, code="2705", x=0.5, y=0.12, size=120)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="دقيقتان", x=0.5, y=0.22, size=125, bg=G_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="بعد دقيقة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="مقدمة القطار", anchor="exit", dy=-40, size=95, bg=W_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="داخل النفق", anchor="tunnel", dy=-40, size=100, bg=R)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="الدقيقة الثانية", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="آخر عربة", anchor="tail", dy=-40, size=100, bg=W_)
    add(type="card", t0=T.w(10, 5), t1=T.l1(11) + 0.1, text="طول النفق", anchor="bt", dy=40, size=90, bg=B)
    add(type="card", t0=T.w(10, 7), t1=T.l1(11) + 0.1, text="طول القطار", anchor="bq", dy=-330, size=90, bg=Y_)
    add(type="card", t0=T.l0(11), t1=T.l1(11) + 0.1, text="كيلومتران في دقيقتين", x=0.5, y=0.13, size=95, bg=G_)
    add(type="card", t0=T.l0(12), t1=T.w(12, 7), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 7), t1=T.l1(12) + 0.6, text="فرن الموجات", anchor="mw", dy=-40, size=105, bg=W_)
    return O


def sfx(T):
    return [("riser", 0.1, -12), ("pop", T.w(0, 2)), ("pop", T.w(1, 2)), ("pop", T.w(2, 2)), ("tick", T.l0(3)),
            ("tick", T.l0(4)), ("buzz", T.w(5, 3), -8), ("ding", T.w(6, 2)), ("whoosh", T.l0(7), -10),
            ("ding", T.w(7, 3)), ("pop", T.w(8, 4)), ("whoosh", T.l0(9), -10), ("ding", T.w(9, 6)),
            ("pop", T.w(10, 5)), ("pop", T.w(10, 7)), ("ding", T.l0(11)), ("ding", T.l0(12)),
            ("pop", T.w(12, 7) + 0.8)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'the answer is two'; lift on the rule."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(11), T.l1(11))]
