"""FS-Q003 «الحارسان والبابان» — the truth-teller / liar door puzzle (classic logic puzzle).

Logic (checked): ask either guard "If I asked your friend which door leads out, which would he point to?".
Truth-teller: reports the liar's answer -> the lion door. Liar: the truthful friend would point to the exit, the
liar inverts it -> the lion door. Either way the answer passes through the liar exactly once, so it is always the
wrong door: take the other one.
Layout: exit = right door (x > 0), lion = left door (x < 0). The guards look the same on purpose.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["بابان", "للخروج", "الأسد", "حارسان", "يصدق", "يكذب", "الصادق", "الكاذب", "مره", "المخادع", "الحل",
             "صاحبك", "الآخر", "تغيير", "سيغير", "الحالتين", "بسلام", "والسر", "فينقلب", "التعليقات", "تابعنا", "الأهرام"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
HALL = {"bg": "grad:5a2a1a:2a120a", "clouds": False, "vignette": 0.3}
THINK = {"bg": "grad:1d3d7a:0b1a3a", "clouds": False, "vignette": 0.35}
DX = 3.6                      # doors at x = -DX (lion) and +DX (exit)


# ============================ set ============================
def hall(S, open_l=0.0, open_r=0.0):
    K.box("floor", (0, 0, -0.5), (60, 60, 1), "stone")
    K.box("wall_l", (-8.85, 4.5, 4), (7.5, 1, 8), "brick")
    K.box("wall_r", (8.85, 4.5, 4), (7.5, 1, 8), "brick")
    K.box("wall_m", (0, 4.5, 4), (4.2, 1, 8), "brick")
    for sd in (-1, 1):
        K.box("lintel%d" % sd, (sd * DX, 4.5, 6.35), (3.0, 1.0, 3.3), "brick")
    # behind the left door: the lion's cage; behind the right one: daylight
    K.box("cage_back", (-DX, 9.5, 3), (6, 0.5, 6), "dark")
    K.box("cage_floor", (-DX, 7.0, -0.45), (6, 5, 0.9), "stone_d")
    for k in range(6):
        K.cyl("bar%d" % k, (-DX - 2.5 + k, 6.0, 2.4), 0.08, 4.8, "metal")
    S.lion = PR.Quad("lion", "lion", (-DX, 7.6, 0), s=1.0)
    K.box("out_light", (DX, 9.5, 3), (6, 0.5, 6), "yellow")
    K.box("out_floor", (DX, 7.0, -0.45), (6, 5, 0.9), "grass")
    K.box("out_sign", (DX, 4.0, 5.25), (2.2, 0.12, 0.8), "green", bevel=0.05)
    S.doors = []
    for k, (sd, op) in enumerate(((-1, open_l), (1, open_r))):
        piv = K.empty("hinge%d" % k, (sd * DX - 1.5, 4.0, 0))
        K.box("door%d" % k, (1.5, 0, 2.35), (3.0, 0.2, 4.7), "wood", parent=piv, bevel=0.04)
        K.sphere("knob%d" % k, (2.5, -0.15, 2.3), 0.16, "gold", parent=piv)
        piv.rotation_euler.z = 1.6 * op
        S.doors.append(piv)
    S.anchors.update(lion_door=(-DX, 4, 5.8), exit_door=(DX, 4, 5.8))


def guards(S):
    S.g = [K.Bean("guard%d" % k, (x, 1.6, 0), body="blue", h=1.3, hat="cap", belt="gold") for k, x in enumerate((-1.3, 1.3))]
    S.noses = []
    for k, g in enumerate(S.g):
        n = K.sphere("nose%d" % k, (0, -0.55 * 1.3, -0.02), 0.09, "skin", parent=g.head, scale=(1, 1.0, 1))
        S.noses.append(n)
    S.anchors.update(g0=S.g[0].head, g1=S.g[1].head)


def you(S, loc=(0, -3.2, 0)):
    S.you = K.Bean("you", loc, body="orange", h=1.15, rot=math.pi, hair="wood_d")
    S.anchors["you"] = S.you.head


def door_open(S, k, t, t0, d=0.5):
    S.doors[k].rotation_euler.z = 1.6 * K.ease(K.seg(t, t0, t0 + d))


def point(g, t, side, u=1.0, **kw):
    """raise the arm on the door's side: side -1 = lion (left), +1 = exit (right)."""
    arms = (0.25 + 1.3 * u, 0.25) if side < 0 else (0.25, 0.25 + 1.3 * u)
    g.pose(t, arms=arms, **kw)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 1 hook: two doors — one way out, one lion
    def b(S):
        hall(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 4, 3), 20, -14, 10, 28), P((0, 4, 3), 15, 0, 6, 28))
        door_open(S, 1, t, T.w(0, 3) - 0.2)
        door_open(S, 0, t, T.w(0, 5) - 0.2)
        S.lion.walk(t, 0.0, head=0.1 * math.sin(t * 3))
        S.lion.jaw(K.seg(t, T.w(0, 6), T.w(0, 6) + 0.3))
    add(0.0, b, a, "doors", HALL)

    # 2 two guards: one always tells the truth, one always lies
    def b(S):
        hall(S); guards(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1.6, 1.9), 9, -10, 6, 30), P((0, 1.6, 1.9), 7.5, 6, 4, 30))
        for k, g in enumerate(S.g):
            g.pose(t + 2 * k, brow=0.3 if k == 0 else -0.6, arms=(0.25, 0.25), look=(0.4 * math.sin(t * 2 + k), 0))
        grow = K.seg(t, T.w(1, 9), T.w(1, 9) + 0.4)
        S.noses[1].scale = (1, 1 + 5 * grow, 1)
        S.noses[1].location.y = -0.55 * 1.3 - 0.4 * grow
    add(T.l0(1), b, a, "guards", HALL)

    # 3 you can't tell who is who (they look the same)
    def b(S):
        hall(S); guards(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 1.6, 1.9), 8, 25, 8, 30), P((0, 1.6, 1.9), 7, -25, 8, 30))
        for k, g in enumerate(S.g):
            g.pose(t + k, brow=0.0, look=(math.sin(t * 3 + k), 0))
    add(T.l0(2), b, a, "same", HALL)

    # 4 one question, to one guard
    def b(S):
        hall(S); guards(S); you(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.0), 13, -25, 16, 28), P((0, -0.5, 2.0), 10, -10, 12, 28))
        S.you.pose(t, arms=(0.3, 1.2), brow=-0.3)
        for k, g in enumerate(S.g):
            g.pose(t + k, look=(0, -0.3))
    add(T.l0(3), b, a, "one_q", HALL)

    # 5 so what do you ask?
    def b(S):
        hall(S); guards(S); you(S, (0, -1.8, 0))
        S.you.root.rotation_euler.z = 0.0
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -1.8, 1.4), 5.5, -15, 6, 30), P((0, -1.8, 1.4), 4.5, 0, 4, 30))
        S.you.pose(t, arms=(0.3, 2.5), brow=-0.7, look=(0.7 * math.sin(t * 2.5), 0.4), mouth=0.15)
    add(T.l0(4), b, a, "think", THINK)

    # 6 ask him straight and the liar sends you to the lion
    def b(S):
        hall(S); guards(S); you(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 2, 2.5), 16, 0, 10, 28), P((-1.5, 3, 2.5), 14, -10, 8, 28))
        S.you.pose(t, talk=0.6 if t < T.w(5, 5) else 0.0)
        pu = K.ease(K.seg(t, T.w(5, 8), T.w(5, 9)))
        point(S.g[0], t, -1, pu, brow=-0.6, mouth=0.2)
        S.g[1].pose(t, brow=0.0)
        S.noses[0].scale = (1, 1 + 5 * pu, 1)
        S.noses[0].location.y = -0.55 * 1.3 - 0.4 * pu
        door_open(S, 0, t, T.w(5, 10))
        S.lion.walk(t, 0.0, head=0.1 * math.sin(t * 3))
        S.lion.jaw(K.seg(t, T.w(5, 11), T.w(5, 11) + 0.3))
    add(T.l0(5), b, a, "trap", HALL)

    # 7 pause and write your question
    def b(S):
        hall(S); guards(S); you(S)
    def a(S, u, lt, t):
        K.cam_orbit((0, 1, 1.5), 16, -20 + 40 * u, 35, 28)
        for k, g in enumerate(S.g):
            g.pose(t + k)
        S.you.pose(t, arms=(0.3, 2.5), brow=-0.6)
    add(T.l0(6), b, a, "pause", dict(HALL, sat=0.9))

    # 8 the solution question: "which door would your friend point to?"
    def b(S):
        hall(S); guards(S); you(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((-0.6, -1, 1.8), 8, -30, 8, 28), P((-0.6, -1, 1.8), 6.5, -15, 6, 28))
        S.you.pose(t, talk=0.6, arms=(0.3, 0.3), arms_fwd=(0, 0.8))
        S.g[0].pose(t, look=(0.8 if t > T.w(7, 7) else 0, 0), brow=0.6)
        S.g[1].pose(t)
    add(T.l0(7), b, a, "ask", HALL)

    # 9 then take the OTHER door
    def b(S):
        hall(S); guards(S); you(S)
        S.ring = K.torus("ring", (DX, 3.8, 2.4), 1.9, 0.12, "green", rot=(math.pi / 2, 0, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((1.5, 2, 2.5), 15, 15, 10, 28), P((2.5, 2, 2.5), 12, 10, 8, 28))
        point(S.g[0], t, -1, 1.0)
        S.you.pose(t, hop=0.2, arms=(0.3, 1.6))
        S.ring.scale = (1 + 0.08 * math.sin(t * 8),) * 3
    add(T.l0(8), b, a, "other", HALL)

    # 10 why: ask the truthful one — he passes on the liar's answer unchanged
    for k, (ln, asked) in enumerate(((9, 0), (10, 1))):
        def b(S, asked=asked):
            hall(S); guards(S)
            S.ar = PR.arrow3d("relay", (S.g[asked].root.location.x, 1.6, 3.6), (S.g[1 - asked].root.location.x, 1.6, 3.6),
                              m="yellow", r=0.12)
            S.ar.scale = (0.02,) * 3
        def a(S, u, lt, t, ln=ln, asked=asked):
            K.cam_path(u, P((0, 1.6, 2.4), 10, -8, 10, 28), P((0, 1.6, 2.4), 8.5, 4, 8, 28))
            S.ar.scale = (max(0.02, K.ease(K.seg(t, T.w(ln, 2), T.w(ln, 2) + 0.4))),) * 3
            liar = 1 - asked if ln == 9 else asked
            pu = K.ease(K.seg(t, T.w(ln, 3) + 0.3, T.w(ln, 3) + 0.7))
            point(S.g[asked], t, -1, pu, brow=0.3)
            S.g[1 - asked].pose(t)
            S.noses[liar].scale = (1, 4, 1)
            S.noses[liar].location.y = -0.55 * 1.3 - 0.3
        add(T.l0(ln), b, a, "why%d" % k, HALL)

    # 12 either way the answer points to the lion: go through the other door
    def b(S):
        hall(S, open_l=0.0); guards(S); you(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((1, 2, 2.4), 16, -5, 12, 28), P((2.5, 4, 2.0), 13, 10, 8, 28))
        for g in S.g:
            point(g, t, -1, 1.0)
        door_open(S, 1, t, T.w(11, 6))
        w = K.ease(K.seg(t, T.w(11, 7), T.l1(11)))
        S.you.root.location = (DX * w, -3.2 + 10 * w, 0)
        S.you.pose(t, hop=0.4, arms=(1.6, 1.6) if w > 0.8 else (0.3, 0.3))
    add(T.l0(11), b, a, "escape", HALL)

    # 13 the secret: the answer passes through the liar once, so it always flips
    def b(S):
        K.box("floor", (0, 0, -0.5), (60, 60, 1), "navy")
        S.g = [K.Bean("guard%d" % k, (x, 0, 0), body=("green", "red")[k], h=1.3, hat="cap", belt="gold") for k, x in enumerate((-2.2, 2.2))]
        S.a1 = PR.arrow3d("a1", (-5.5, 0, 3.4), (-2.6, 0, 3.4), m="green", r=0.14)
        S.a2 = PR.arrow3d("a2", (-1.6, 0, 3.4), (1.6, 0, 3.4), m="green", r=0.14)
        S.a3 = PR.arrow3d("a3", (2.6, 0, 3.4), (5.5, 0, 3.4), m="red", r=0.14)
        S.anchors.update(flip=(2.2, 0, 4.4))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.2), 15, 0, 8, 28), P((0, 0, 2.2), 12.5, 0, 6, 28))
        for k, ar in enumerate((S.a1, S.a2, S.a3)):
            ar.scale = (max(0.02, K.back_out(K.seg(t, T.w(12, 2) + 0.35 * k, T.w(12, 2) + 0.35 * k + 0.3))),) * 3
        for k, g in enumerate(S.g):
            g.pose(t + k, brow=0.4 if k == 0 else -0.6, hop=0.3 if (k == 1 and t > T.w(12, 7)) else 0)
    add(T.l0(12), b, a, "secret", THINK)

    # 14 tomorrow: how the Egyptians moved the heavy pyramid stones
    def b(S):
        K.box("ground", (0, 0, -0.5), (400, 400, 1), "sand")
        K.cyl("pyr", (0, 60, 14), 30, 28, "limestone", verts=4, r2=0.01, rot=(0, 0, math.pi / 4), smooth=False)
        K.box("block", (0, 2, 0.9), (2.4, 1.8, 1.8), "limestone")
        K.box("sled", (0, 2, -0.05), (2.8, 3.4, 0.2), "wood_d")
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 6, 3), 26, -25, 8, 26), P((0, 12, 8), 40, -5, 6, 26))
    add(T.w(13, 4), b, a, "teaser", {"bg": "sunset", "sun": (-0.6, 0.5, 0.2), "sat": 1.2})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="أي باب تختار؟", x=0.5, y=0.14, size=140, fill=Y)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="للخروج", anchor="exit_door", dy=-80, size=90, bg=G)
    add(type="card", t0=T.w(0, 5), t1=T.l1(0) + 0.1, text="قفص الأسد", anchor="lion_door", dy=-80, size=90, bg=R)
    add(type="emoji", t0=T.w(1, 4), t1=T.w(1, 8), code="2705", anchor="g0", dy=-150, size=130)
    add(type="emoji", t0=T.w(1, 9), t1=T.l1(1) + 0.1, code="274c", anchor="g1", dy=-150, size=130)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="2753", anchor="g0", dy=-150, size=130)
    add(type="emoji", t0=T.l0(2) + 0.15, t1=T.l1(2) + 0.1, code="2753", anchor="g1", dy=-150, size=130)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="سؤال واحد", x=0.5, y=0.14, size=115, bg=(255, 214, 40))
    add(type="text", t0=T.l0(4), t1=T.l1(4) + 0.1, text="ماذا تسأل؟", x=0.5, y=0.14, size=150, fill=Y)
    add(type="emoji", t0=T.w(4, 1), t1=T.l1(4) + 0.1, code="1f914", anchor="you", dx=140, dy=-60, size=140)
    add(type="card", t0=T.w(5, 1), t1=T.w(5, 5), text="أين باب الخروج؟", anchor="you", dy=-140, size=85, bg=W_)
    add(type="emoji", t0=T.w(5, 11), t1=T.l1(5) + 0.1, code="1f631", anchor="you", dy=-150, size=150)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 3), code="23f8", x=0.5, y=0.15, size=200)
    cd = (T.l1(6) - T.w(6, 3)) / 3
    for i, n in enumerate("321"):
        add(type="text", t0=T.w(6, 3) + i * cd, t1=T.w(6, 3) + (i + 1) * cd, text=n, x=0.5, y=0.15, size=240, fill=W_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="اكتب سؤالك", x=0.5, y=0.27, size=100, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(6, 4), t1=T.l1(6) + 0.1, code="1f447", x=0.5, y=0.36, size=130)
    add(type="card", t0=T.l0(7), t1=T.w(7, 1), text="الحل", x=0.5, y=0.14, size=140, bg=R, rot=-6)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="إلى أي باب سيشير صاحبك؟", x=0.5, y=0.14, size=78, bg=W_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="الباب الآخر", anchor="exit_door", dy=-80, size=95, bg=G)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="الصادق", anchor="g0", dy=-170, size=80, bg=G)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="المخادع", anchor="g1", dy=-170, size=80, bg=R)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="المخادع", anchor="g1", dy=-170, size=80, bg=R)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="الصادق", anchor="g0", dy=-170, size=80, bg=G)
    for ln in (9, 10):
        add(type="emoji", t0=T.w(ln, 3) + 0.6, t1=T.l1(ln) + 0.1, code="274c", anchor="lion_door", dy=-60, size=130)
    add(type="card", t0=T.w(11, 1), t1=T.w(11, 6), text="في الحالتين", x=0.5, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(11, 9), t1=T.l1(11) + 0.1, code="1f389", x=0.8, y=0.15, size=160)
    add(type="card", t0=T.w(12, 7), t1=T.l1(12) + 0.1, text="ينقلب!", anchor="flip", dy=-80, size=110, bg=R, rot=-4)
    add(type="emoji", t0=T.w(12, 7), t1=T.l1(12) + 0.1, code="1f504", x=0.8, y=0.15, size=150)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدًا: أحجار الأهرام", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    S = [("sting", 0.1), ("clang", T.w(0, 3) - 0.2), ("clang", T.w(0, 5) - 0.2), ("groan", T.w(0, 6)),
         ("ding", T.w(1, 4)), ("boing", T.w(1, 9)), ("pop", T.w(2, 3)), ("pop", T.w(2, 5)), ("ding", T.w(3, 4)),
         ("whoosh", T.l0(4)), ("boing", T.w(5, 8)), ("clang", T.w(5, 10)), ("groan", T.w(5, 11)),
         ("tick", T.w(6, 3)), ("countdown", T.w(6, 3)), ("countdown", T.w(6, 3) + (T.l1(6) - T.w(6, 3)) / 3),
         ("countdown", T.w(6, 3) + 2 * (T.l1(6) - T.w(6, 3)) / 3), ("stamp", T.l0(7)), ("pop", T.w(7, 5)),
         ("ding", T.w(8, 1)), ("whoosh", T.w(9, 2)), ("pop", T.w(9, 6)), ("whoosh", T.w(10, 2)), ("boing", T.w(10, 1)),
         ("ding", T.w(11, 1)), ("clang", T.w(11, 6)), ("ding", T.w(11, 9)), ("pop", T.w(12, 2)),
         ("pop", T.w(12, 2) + 0.35), ("boing", T.w(12, 7)), ("ding", T.l0(13)), ("riser", T.w(13, 4), -4)]
    S += [("riser", T.l0(7) - 2.6, -4)]
    return S


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled when the straight question fails and while you think; stop; full + lifted at «الحل»."""
    return [("muffle", T.w(5, 5), T.l0(7) - 0.7), ("cut", T.l0(7) - 0.7, T.l0(7)), ("lift", T.l0(7), T.l0(8)),
            ("lift", T.l0(11), T.l1(11))]
