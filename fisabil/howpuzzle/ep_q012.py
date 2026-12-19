"""FS-Q012 «لغز خراف الراعي» — "all but nine died" (a reading trap).

Classic trick question (it appears in puzzle books as "a farmer had 17 sheep; all but 9 died"): "all but nine died"
means nine are left. The other number only pulls the reader into a subtraction. Here the flock has ten sheep, so one
sheep died and nine are left; the quick subtraction 10 - 9 = 1 is the trap.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["عشرة", "المرض", "إلا", "تسعه", "الباقيه", "واحد", "تأمل", "التسعة", "نفسها", "لتشتيت", "السؤال",
             "فتمهل", "الكرة", "العملاقة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DUSK = {"bg": "grad:ffb37a:8a5a9a", "clouds": True, "sun": (0.4, -0.5, 0.4)}
FACT = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}

SPOT = [(-2.6 + 1.3 * (k % 5), -0.2 + 1.7 * (k // 5)) for k in range(10)]
DEAD = 2                  # the one sheep that dies


def world(S):
    K.box("ground", (0, 0, -0.3), (80, 80, 0.6), "grass")
    for k in range(7):            # low hills on the horizon
        K.sphere("hill%d" % k, (-24 + 8.0 * k, 34 + 3.0 * (k % 2), -2.0), 6.0 + 1.5 * (k % 3), "grass_d",
                 scale=(1.6, 1.0, 0.7), seg=20, rings=10)
    pts = [(4.6 * math.cos(2 * math.pi * k / 14), 1.0 + 3.4 * math.sin(2 * math.pi * k / 14)) for k in range(14)]
    for k, (x, y) in enumerate(pts):
        if y < 0.0:               # leave the front of the pen open toward the camera
            continue
        K.cyl("fp%d" % k, (x, y, 0.5), 0.1, 1.0, "wood_d")
        x2, y2 = pts[(k + 1) % 14]
        if y2 >= 0.0:
            K.cyl_between("fr%d" % k, (x, y, 0.75), (x2, y2, 0.75), 0.05, "wood")
    S.sheep = [PR.Quad("sh%d" % k, "sheep", loc=(x, y, 0), rot=0.15 * ((k * 7) % 3 - 1), s=0.55)
               for k, (x, y) in enumerate(SPOT)]
    S.halo = K.torus("halo", (0, 0, 0), 0.32, 0.05, "gold", seg=24, rseg=8)
    S.shep = K.Bean("shep", (4.0, -1.6, 0), body="teal", h=1.15, hat="keffiyeh", beard=True, rot=-0.5)
    K.cyl_between("staff", (0.55, 0.0, 0.0), (0.55, 0.0, 2.6), 0.05, "wood_d", parent=S.shep.root)
    S.anchors.update(flock=(0, 0.6, 1.8), dead=(SPOT[DEAD][0] + 0.2, SPOT[DEAD][1] - 0.4, 1.2), shep=S.shep.head)


def flock(S, T, t, show_n=None):
    """sheep state: wobble at 'all died', then one lies down; show_n hides all but that many (the wrong answer)."""
    tw0, tw1 = T.w(2, 0), T.w(2, 3)
    for k, q in enumerate(S.sheep):
        q.walk(t + 0.37 * k, speed=0.0, head=0.25 if T.l0(1) <= t < T.l0(3) else 0.0)
        wob = 0.25 * math.sin(t * 18 + k) if tw0 <= t < tw1 else 0.0
        q.root.rotation_euler = (0, wob, 0.15 * ((k * 7) % 3 - 1))
        if k == DEAD and t >= tw1:
            u = K.ease(K.seg(t, tw1, tw1 + 0.5))
            q.root.rotation_euler = (0, -1.45 * u, 0.15 * ((k * 7) % 3 - 1))
        hide = False
        if show_n is not None:
            hide = (k != DEAD) if show_n == 1 else (k == DEAD)
        K.hide(q.root, hide)
    x, y = SPOT[DEAD]
    K.hide(S.halo, t < tw1 + 0.4 or show_n is not None)
    S.halo.location = (x + 0.2, y - 0.4, 0.85 + 0.08 * math.sin(t * 3))
    S.shep.pose(t, look=(-0.5, 0), brow=-0.6 if T.l0(1) <= t < T.l0(3) else 0.3, mouth=0.2)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)

    def a0(S, u, lt, t):
        K.cam_path(u, P((0.0, 0.4, 0.6), 7.0, -16, 16, 28), P((0.0, 0.6, 0.6), 10, -6, 22, 28))
        flock(S, T, t)
        for k, q in enumerate(S.sheep):
            g = 1.0 + 0.18 * math.sin(math.pi * K.seg(t, 0.15 + 0.08 * k, 0.45 + 0.08 * k))   # all there at frame 0
            q.root.scale = [0.55 * g] * 3
    add(0.0, b, a0, "hook", DAY)

    def a1(S, u, lt, t):
        K.cam_path(u, P((0, 0.6, 0.6), 11, -10, 22, 28), P((0, 0.6, 0.6), 10, 6, 20, 28))
        flock(S, T, t)
    add(T.l0(1), b, a1, "sick", DUSK)

    def a3(S, u, lt, t):
        K.cam_orbit((0, 0.4, 0.6), 11 - u, -24 + 30 * u, 26, 28)
        flock(S, T, t)
    add(T.l0(3), b, a3, "question", DAY)

    def a4(S, u, lt, t):
        K.cam_orbit((0, 0.6, 0.8), 16 - u, 20 - 30 * u, 36, 28)
        flock(S, T, t)
    add(T.l0(4), b, a4, "pause", DARK)

    def a5(S, u, lt, t):          # the trap: 10 - 9 = 1, one sheep left
        K.cam_path(u, P((0.4, 0.6, 0.8), 12, -8, 22, 28), P((0.4, 0.6, 0.8), 11, 4, 20, 28))
        flock(S, T, t, show_n=1 if t >= T.w(5, 5) else None)
    add(T.l0(5), b, a5, "trap", DUSK)

    def a6(S, u, lt, t):          # read it again: nine are left
        if t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(6), T.l0(8)), P((0, 0.6, 0.8), 15, -6, 26, 28), P((0, 0.6, 0.8), 14, 4, 26, 28))
        else:
            K.cam_path(K.seg(t, T.l0(8), T.l0(9)), P((-0.4, 0.4, 0.8), 11, -14, 18, 28), P((-0.4, 0.4, 0.8), 10, 0, 16, 28))
        flock(S, T, t, show_n=9 if t >= T.w(8, 1) else None)
    add(T.l0(6), b, a6, "nine", DAY)

    def a9(S, u, lt, t):          # the ten only distracts, the mind rushes to compute
        K.cam_path(u, P((1.4, 0.0, 1.0), 10, -24, 10, 28), P((2.4, -0.6, 1.2), 7.5, -30, 8, 28))
        flock(S, T, t, show_n=9)
    add(T.l0(9), b, a9, "mind", DUSK)

    def a11(S, u, lt, t):
        K.cam_path(u, P((3.4, -1.2, 1.2), 7.5, -24, 6, 28), P((3.2, -1.0, 1.2), 6.5, -12, 6, 28))
        flock(S, T, t, show_n=9)
        S.shep.pose(t, look=(0, 0), brow=0.5, mouth=0.4, arms=(1.2, 0.25))
    add(T.l0(11), b, a11, "calm", DAY)

    # 12 tomorrow: a skyscraper with a giant golden ball near the top
    def b12(S):
        K.box("ground", (0, 0, -0.3), (80, 80, 0.6), "asphalt")
        for k in range(8):
            w = 3.2 - 0.18 * k
            K.box("seg%d" % k, (0, 0, 2.0 + 4.0 * k), (w, w, 4.0), "glassb" if k % 2 else "teal")
        K.box("crown", (0, 0, 33.2), (1.4, 1.4, 2.4), "glassb")
        K.cyl("spire", (0, 0, 36.4), 0.12, 4.0, "grey")
        S.ball = K.sphere("ball", (0, -1.9, 27.0), 0.95, "gold", seg=24, rings=14)
        S.anchors.update(ball=(0, -1.9, 28.4))
    def a12(S, u, lt, t):
        K.cam_path(u, P((0, 0, 22.0), 34, -18, 4, 28), P((0, 0, 25.0), 22, -10, 4, 28))
        S.ball.location = (0.25 * math.sin(t * 2.2), -1.9, 27.0)
    add(T.w(12, 4), b12, a12, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="كم بقي؟", x=0.5, y=0.12, size=130, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="10", anchor="flock", dy=-140, size=140, bg=W_)
    add(type="emoji", t0=T.w(1, 3), t1=T.l1(1) + 0.1, code="1f912", anchor="flock", dy=-130, size=140)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="إلا تسعة", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="emoji", t0=T.w(2, 4) + 0.3, t1=T.l1(3) + 0.1, code="1f607", anchor="dead", dy=-90, size=110)
    add(type="emoji", t0=T.w(3, 0), t1=T.l1(3) + 0.1, code="2753", x=0.5, y=0.14, size=150)
    add(type="emoji", t0=T.w(4, 0), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="10 − 9 = 1", x=0.5, y=0.13, size=120, bg=W_)
    add(type="emoji", t0=T.w(5, 6), t1=T.l1(5) + 0.1, code="274c", x=0.5, y=0.25, size=140)
    add(type="emoji", t0=T.w(6, 1), t1=T.l1(6) + 0.1, code="1f50d", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.l0(7), t1=T.w(7, 3), text="ماتت كل الخراف", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="إلا تسعة", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="9", anchor="flock", dy=-140, size=150, bg=G_)
    add(type="emoji", t0=T.w(8, 2) + 0.2, t1=T.l1(8) + 0.1, code="2705", x=0.5, y=0.14, size=140)
    add(type="card", t0=T.w(9, 0), t1=T.l1(9) + 0.1, text="10", x=0.4, y=0.13, size=130, bg=W_)
    add(type="emoji", t0=T.w(9, 2), t1=T.l1(9) + 0.1, code="1f635_200d_1f4ab", x=0.66, y=0.13, size=130)
    add(type="emoji", t0=T.w(10, 0), t1=T.l1(10) + 0.1, code="1f9e0", x=0.36, y=0.13, size=140)
    add(type="emoji", t0=T.w(10, 3), t1=T.l1(10) + 0.1, code="1f9ee", x=0.64, y=0.13, size=140)
    add(type="emoji", t0=T.w(11, 0), t1=T.l1(11) + 0.1, code="1f422", x=0.36, y=0.13, size=140)
    add(type="emoji", t0=T.w(11, 1), t1=T.l1(11) + 0.1, code="1f4d6", x=0.64, y=0.13, size=140)
    add(type="card", t0=T.l0(12), t1=T.w(12, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(12) + 0.1, t1=T.w(12, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.6, text="غدا: الكرة العملاقة", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1)] + [("pop", 0.2 + 0.1 * k, -8) for k in range(0, 10, 2)] + [
        ("groan", T.w(1, 3), -8), ("boing", T.w(2, 0), -6), ("thud", T.w(2, 3) + 0.3), ("ding", T.w(2, 4) + 0.3),
        ("boing", T.w(3, 0)), ("sting", T.l0(4)), ("stamp", T.l0(5)), ("tick", T.w(5, 2)), ("groan", T.w(5, 6), -6),
        ("whoosh", T.w(6, 1), -6), ("ding", T.w(7, 3)), ("ding", T.w(8, 2)), ("boing", T.w(9, 2)),
        ("tick", T.w(10, 3)), ("tick", T.w(10, 3) + 0.2), ("pop", T.w(11, 0)), ("ding", T.l0(12)),
        ("whoosh", T.w(12, 5), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled when the flock falls ill and during the pause; a stop before the answer; lifted at nine."""
    return [("muffle", T.l0(1), T.l1(2)), ("muffle", T.l0(4), T.l1(4)), ("cut", T.l1(4), T.l0(5)),
            ("lift", T.w(8, 2), T.l1(8))]
