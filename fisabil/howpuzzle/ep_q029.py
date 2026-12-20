"""FS-Q029 «لغز عمر أختي» — when I was 6 my sister was half my age; now I am 70. How old is she?

Wrong: half of 70 = 35. At 6 she was 3, so she is 3 years younger, and an age difference never changes: at 70 she
is 67. The difference stays, the ratio changes (3/6 = 1/2 then, 67/70 now).

Scenes: the two children at a height chart, the two as old people, and two age bars that grow together with a
constant gap.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_h029 import siblings
except ImportError:      # post.py imports this file outside Blender
    K = PR = siblings = None

HIGHLIGHT = ["ست", "نصف", "السبعين", "أختي", "الثالثه", "الفرق", "ثلاث", "يتغير", "والستين", "النسبه",
             "القبه"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SOFT = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffd2a0:ffeed8", "clouds": False, "vignette": 0.25}

HK = 0.055                       # bar height per year


def elders(S):
    K.box("floor", (0, 0, -0.1), (20, 20, 0.2), "wood")
    K.box("wall", (0, 1.4, 2.0), (20, 0.2, 6), "cream")
    S.old = K.Bean("oldme", (-0.8, 0, 0), body="blue", h=1.1, beard=True, rot=0.0)
    S.olds = K.Bean("oldsis", (0.9, 0, 0), body="pink", h=1.0, hair="white", dress=True, rot=0.0)
    K.cyl("cane", (-0.1, -0.3, 0.55), 0.04, 1.1, "wood_d")


def bars(S):
    K.box("floor", (0, 0, -0.1), (20, 20, 0.2), "cream")
    S.bme = K.box("bme", (-0.8, 0, 0.5), (1.0, 1.0, 1.0), "blue")
    S.bsis = K.box("bsis", (0.8, 0, 0.5), (1.0, 1.0, 1.0), "pink")
    S.gap = K.box("gapbar", (1.45, -0.3, 0.5), (0.3, 0.3, 1.0), "yellow")


def set_bars(S, me):
    sis = me - 3
    hm, hs = me * HK, sis * HK          # heights proportional to the ages
    S.bme.scale = (1, 1, hm)
    S.bme.location.z = hm / 2
    S.bsis.scale = (1, 1, hs)
    S.bsis.location.z = hs / 2
    S.gap.scale = (1, 1, 3 * HK)
    S.gap.location.z = hs + 1.5 * HK
    S.anchors.update(me=(-0.8, 0, hm + 0.5), sis=(0.8, 0, hs + 0.5), gap=(1.9, 0, hs + 0.4))


def dome_house(S):
    """teaser of FS-H030: a round dome sitting on a square hall."""
    K.box("hall", (0, 0, 2.0), (6.0, 6.0, 4.0), "limestone")
    for k in range(4):
        a = k * math.pi / 2
        K.cyl("arch%d" % k, (3.05 * math.sin(a), -3.05 * math.cos(a), 2.6), 1.6, 0.3, "stone_d",
              rot=(math.pi / 2, 0, a), verts=24)
    K.cyl("drum", (0, 0, 4.4), 2.9, 0.8, "stone", verts=40)
    K.sphere("dome", (0, 0, 4.8), 2.9, "n2", scale=(1, 1, 0.75), seg=40, rings=20)
    K.box("ground", (0, 0, -0.1), (40, 40, 0.2), "sand")
    S.anchors.update(dome=(0, 0, 7.4))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        siblings(S)
        S.anchors.update(boy=(-0.8, 0, 1.9), girl=(0.9, 0, 1.4))

    def a0(S, u, lt, t):
        S.boy.pose(t, arms=(0.5, 0.3))
        S.girl.pose(t, arms=(0.3, 0.9), hop=0.15)
        K.cam_orbit((0.1, 0, 1.2), 7.5, -10 + 8 * u, 8, 28)
    add(0.0, b0, a0, "kids", SKY)

    def b1(S):
        elders(S)
        S.anchors.update(oldme=(-0.8, 0, 2.0), oldsis=(0.9, 0, 1.9))

    def a1(S, u, lt, t):
        S.old.pose(t, arms=(0.2, 0.2), brow=0.3)
        S.olds.pose(t, arms=(0.4, 0.2), brow=0.6 if t >= T.l0(2) else 0.0, mouth=0.3 if t >= T.l0(2) else 0.0)
        K.cam_orbit((0.1, 0, 1.2), 7.5, -14 + 8 * u, 8, 28)
    add(T.l0(1), b1, a1, "now", WARM)

    def ap(S, u, lt, t):
        S.old.pose(t)
        S.olds.pose(t)
        K.cam_orbit((0.1, 0, 1.2), 8.0, -10 + 6 * u, 8, 28)
    add(T.l0(3), b1, ap, "pause", DARK)

    # ---------------- the wrong half ----------------
    def b2(S):
        bars(S)

    def a2(S, u, lt, t):
        set_bars(S, 70)
        S.bsis.scale = (1, 1, 35 * HK)
        S.bsis.location.z = 35 * HK / 2
        S.bsis.data.materials[0] = K.mat("red")
        K.hide(S.bsis, t < T.w(4, 4))
        K.hide(S.gap, True)
        K.cam_orbit((0.0, 0, 2.2), 9.5, -12 + 6 * u, 8, 28)
    add(T.l0(4), b2, a2, "half", SOFT)

    # ---------------- the gap: three years, always ----------------
    def b3(S):
        bars(S)

    def a3(S, u, lt, t):
        if t < T.l0(9):
            me = 6
        else:
            me = 6 + 64 * K.ease(K.seg(t, T.l0(9), T.l1(10)))
        set_bars(S, me)
        K.hide(S.gap, t < T.l0(8))
        z = max(0.25, me * HK * 0.55)
        K.cam_orbit((0.1, 0, z), 6.4 + me * 0.045, -12 + 6 * u, 12, 28)
    add(T.l0(7), b3, a3, "gap", SOFT)

    def b4(S):
        elders(S)
        S.anchors.update(oldme=(-0.8, 0, 2.0), oldsis=(0.9, 0, 1.9))

    def a4(S, u, lt, t):
        S.old.pose(t, arms=(0.6, 0.2), mouth=0.3)
        S.olds.pose(t, arms=(0.2, 0.8), hop=0.1, mouth=0.4)
        K.cam_orbit((0.1, 0, 1.2), 7.5, -16 + 10 * u, 8, 28)
    add(T.l0(11), b4, a4, "end", WARM)

    def bt(S):
        dome_house(S)

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 3.6), 21.0, -30 + 14 * u, 16, 28)
    add(T.w(12, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="نصف عمري", x=0.5, y=0.12, size=125, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="6", anchor="boy", dy=-80, size=130, bg=B)
    add(type="card", t0=T.w(0, 8), t1=T.l1(0) + 0.1, text="3", anchor="girl", dy=-80, size=130, bg=R)
    add(type="card", t0=T.w(1, 3), t1=T.l1(2) + 0.1, text="70", anchor="oldme", dy=-90, size=130, bg=B)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="؟", anchor="oldsis", dy=-90, size=130, bg=R)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(5) + 0.1, text="نصف السبعين؟", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.l0(6), t1=T.l1(6) + 0.1, code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="النصف لا يدوم", x=0.5, y=0.13, size=105, bg=R)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="6", anchor="me", dy=-50, size=120, bg=B)
    add(type="card", t0=T.w(7, 7), t1=T.l1(7) + 0.1, text="3", anchor="sis", dy=-50, size=120, bg=R)
    add(type="card", t0=T.w(8, 2), t1=T.l0(10), text="ثلاث سنوات", anchor="gap", dy=-40, size=90, bg=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="70", anchor="me", dy=-50, size=120, bg=B)
    add(type="card", t0=T.w(10, 6), t1=T.l1(10) + 0.1, text="67", anchor="sis", dy=-50, size=120, bg=G_)
    add(type="emoji", t0=T.w(10, 6), t1=T.l1(10) + 0.1, code="2705", anchor="sis", dy=-190, size=110)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="الفرق ثابت", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="النسبة تتغير", x=0.5, y=0.28, size=105, bg=W_)
    add(type="card", t0=T.l0(12), t1=T.w(12, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.6, text="غدا: القبة فوق المربع", x=0.5, y=0.14, size=100,
        bg=W_)
    return O


def sfx(T):
    return [("pop", 0.1), ("pop", T.w(0, 3)), ("pop", T.w(0, 8)), ("whoosh", T.l0(1), -8), ("pop", T.w(1, 3)),
            ("tick", T.w(2, 2)), ("sting", T.l0(3)), ("stamp", T.l0(4)), ("pop", T.w(4, 2)), ("groan", T.l0(6), -10),
            ("pop", T.w(7, 3)), ("pop", T.w(7, 7)), ("ding", T.w(8, 2)), ("riser", T.l0(9), -10),
            ("ding", T.w(10, 6)), ("pop", T.w(11, 1)), ("pop", T.w(11, 2)), ("ding", T.l0(12)),
            ("whoosh", T.w(12, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'half does not last'; lift as the bars grow to 70."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(9), T.l1(10))]
