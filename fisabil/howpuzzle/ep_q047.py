"""FS-Q047 «لغز البيضتين والمئة طابق» — two eggs, 100 floors: 14 drops are enough.

With one egg left you must test floor by floor from the bottom. So with two eggs, drop the first from floor 14:
if it breaks, test 1..13 with the second (at most 13 more, 14 in all); if not, go up 13 to floor 27, then 12 to
39, 11 to 50, ... (14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100). Each jump is one floor shorter, so the
worst case stays 14 drops; 14 + 13 + ... + 1 = 105 covers 100 floors, while 13 + 12 + ... + 1 = 91 does not.
Starting at 50 can cost up to 50 drops (49 single tests + 1).

Tower: 100 floors of height FH; floor k (1..100) is the slab at z = FH*k. Camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h047 import egg
except ImportError:      # post.py imports this file outside Blender
    K = PR = egg = None

HIGHLIGHT = ["بيضتان", "الكسر", "تسلم", "الرميات", "الخمسين", "الثانيه", "خمسين", "الأذكى", "الرابع",
             "السابع", "القفزه", "المئه", "أربع", "الجليد"]

SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
ICE = {"bg": "grad:bfe8ff:f4fbff", "clouds": False, "vignette": 0.2}
FH = 0.12
TW = 2.2
STOPS = [14, 27, 39, 50, 60, 69, 77, 84, 90, 95, 99, 100]
BREAK = 33          # the hidden break floor used in the drawings


def fz(k):
    return FH * k


def tower100(S):
    parts, bands = [], []
    for k in range(100):
        parts.append(K.box("f%d" % k, (0, 0, FH * (k + 0.5)), (TW, TW * 0.8, FH * 0.92),
                           "cream" if (k // 10) % 2 else "concrete"))
    S.tower = K.join(parts, "tower100")
    for k in range(10, 101, 10):
        bands.append(K.box("tb%d" % k, (0, -TW * 0.4 - 0.02, fz(k) - 0.02), (TW + 0.1, 0.06, 0.07), "navy"))
    K.join(bands, "tens")
    K.box("ground", (0, 0, -0.1), (60, 60, 0.2), "green")
    S.anchors.update(top=(0, 0, fz(100) + 1.2), base=(TW, 0, 1.0))


def marker(name, k, m="yellow"):
    return K.box(name, (0, -TW * 0.4 - 0.06, fz(k) - 0.12), (TW + 0.5, 0.1, FH * 0.9), m)


def splat(name, loc):
    g = K.empty(name, loc)
    K.cyl(name + "_w", (0, 0, 0.02), 0.55, 0.04, "white", parent=g, verts=16)
    K.cyl(name + "_y", (0, 0, 0.05), 0.24, 0.05, "yellow", parent=g, verts=16)
    for k in range(5):
        a = 2 * math.pi * k / 5 + 0.3
        K.box(name + "_s%d" % k, (0.5 * math.cos(a), 0.5 * math.sin(a), 0.08), (0.22, 0.12, 0.1), "white",
              rot=(0.4, 0.2, a), parent=g)
    return g


def drop(S, e, sp, t, t0, k, breaks, dur=0.9, x=0.0):
    """egg e falls from floor k at time t0 to the ground in dur s; shows splat sp if it breaks."""
    h0 = fz(k) + 0.3
    if t < t0:
        e.location = (x, -TW * 0.4 - 0.5, h0)
        K.hide(e, False)
        K.hide(sp, True)
        return
    f = K.clamp((t - t0) / dur)
    z = h0 + (0.35 - h0) * f * f
    e.location = (x, -TW * 0.4 - 0.5, z)
    landed = f >= 1.0
    K.hide(e, landed and breaks)
    K.hide(sp, not (landed and breaks))
    sp.location = (x, -TW * 0.4 - 0.5, 0.0)


def icebreaker(name, loc=(0, 0, 0), s=1.0, rot=0.0):
    """red icebreaker with a spoon-shaped raked bow (facing -x), white bridge and a funnel."""
    g = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    hull = [(-5.0, 0.0), (5.0, 0.0), (5.4, 1.8), (-3.2, 1.8), (-6.6, 1.6), (-6.0, 0.6)]
    K.poly_prism(name + "_hull", hull, 2.6, "red", loc=(0, 1.3, -0.9), rot=(math.pi / 2, 0, 0), parent=g)
    K.poly_prism(name + "_deck", [(-3.0, 0.0), (5.0, 0.0), (5.0, 0.15), (-3.2, 0.15)], 2.5, "white",
                 loc=(0, 1.25, 0.9), rot=(math.pi / 2, 0, 0), parent=g)
    K.box(name + "_bridge", (1.6, 0, 2.0), (2.6, 2.0, 1.8), "white", parent=g, bevel=0.05)
    K.box(name + "_win", (0.28, 0, 2.4), (0.06, 1.8, 0.4), "navy", parent=g)
    K.cyl(name + "_fun", (3.4, 0, 2.6), 0.4, 1.6, "yellow", parent=g, verts=16)
    K.cyl(name + "_mast", (-0.4, 0, 3.0), 0.07, 2.4, "dark", parent=g, verts=8)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b0(S):
        tower100(S)
        S.e1 = egg("e1", (0, 0, 0), s=1.3)
        S.e2 = egg("e2", (0, 0, 0), s=1.3)
        S.sp1 = splat("sp1", (0, 0, 0))
        S.sp2 = splat("sp2", (0, 0, 0))
        S.brk = marker("brk", BREAK, "red")
        S.ring = K.torus("ring", (0, 0, 0), 1.75, 0.07, "yellow", seg=32, rseg=6)
        S.anchors.update(brk=(TW, 0, fz(BREAK)))

    def full(u, z=7.2, d=21.0, yaw=-18):
        K.cam_orbit((1.0, 0, z), d, yaw + 8 * u, 6, 28)

    # ---------------- the question: one egg breaks from high, one survives from low ----------------
    def a0(S, u, lt, t):
        K.hide(S.ring, True)
        K.hide(S.brk, not (T.w(1, 6) <= t < T.l0(3)))
        if t < T.l0(1):
            S.e1.location = (-0.5, 0, fz(100) + 0.5)
            S.e2.location = (0.5, 0, fz(100) + 0.5)
            K.hide(S.sp1, True)
            K.hide(S.sp2, True)
        else:
            drop(S, S.e1, S.sp1, t, T.w(1, 4), 60, True, x=-0.8)
            drop(S, S.e2, S.sp2, t, T.w(2, 3), 12, False, x=0.8)
        full(u)
    add(0.0, b0, a0, "ask", SKY)

    def ap(S, u, lt, t):
        for o in (S.sp1, S.sp2, S.brk, S.ring):
            K.hide(o, True)
        S.e1.location = (-0.5, 0, fz(100) + 0.5)
        S.e2.location = (0.5, 0, fz(100) + 0.5)
        K.cam_orbit((0, 0, 7.2), 21.0, -30 + 60 * u, 10, 28)
    add(T.l0(4), b0, ap, "pause", DARK)

    # ---------------- start at fifty: if it breaks, floor by floor with the last egg ----------------
    def a1(S, u, lt, t):
        K.hide(S.brk, True)
        drop(S, S.e1, S.sp1, t, T.w(5, 3), 50, True, x=-0.8)
        K.hide(S.ring, t < T.l0(7))
        if t >= T.l0(7):
            g = K.seg(t, T.l0(7), T.l1(8))
            k = 1 + int(g * 48)
            S.ring.location = (0, 0, fz(k))
            S.e2.location = (0.8, -TW * 0.4 - 0.5, fz(k) + 0.3)
        else:
            S.e2.location = (0.8, -TW * 0.4 - 0.5, 0.35)
        K.hide(S.sp2, True)
        if t < T.l0(7):
            full(u, 5.0, 19.0)
        else:
            K.cam_orbit((1.0, 0, 1.5 + 4.5 * K.seg(t, T.l0(7), T.l1(8))), 14.0, -14, 6, 28)
    add(T.l0(5), b0, a1, "fifty", WARM)

    # ---------------- the smarter way: 14, then 27, 39 ... each jump one floor shorter ----------------
    def b2(S):
        b0(S)
        S.stops = [marker("st%d" % k, k, "lime" if i % 2 else "yellow") for i, k in enumerate(STOPS)]
        S.small = [K.sphere("sm%d" % k, (TW / 2 + 0.4, -TW * 0.4 - 0.3, fz(k) - 0.12), 0.06, "pink", seg=8, rings=6)
                   for k in range(1, 14)]
        S.anchors.update(f14=(TW, 0, fz(14)), f27=(TW, 0, fz(27)), f100=(TW, 0, fz(100)))

    def a2(S, u, lt, t):
        K.hide(S.brk, True)
        K.hide(S.ring, True)
        K.hide(S.sp2, True)
        n = 0
        if t >= T.w(9, 5):
            n = 1
        if t >= T.l0(11):
            n = 2
        if t >= T.l0(12):
            n = min(len(STOPS), 2 + int(10 * K.seg(t, T.l0(12), T.l1(13))) + (1 if t >= T.l1(13) else 0))
        for i, m in enumerate(S.stops):
            K.hide(m, i >= n)
        for k, sm in enumerate(S.small):
            K.hide(sm, not (T.l0(10) + 0.06 * k <= t < T.l0(11)))
        if t < T.l0(10):
            drop(S, S.e1, S.sp1, t, T.w(9, 5) + 0.3, 14, False, x=-0.8)
            K.hide(S.sp1, True)
        else:
            K.hide(S.sp1, True)
            S.e1.location = (-0.8, -TW * 0.4 - 0.5, fz(STOPS[min(len(STOPS) - 1, max(0, n - 1))]) + 0.3)
        S.e2.location = (0.8, -TW * 0.4 - 0.5, 0.35)
        if t < T.l0(12):
            K.cam_orbit((1.0, 0, 2.4), 13.0, -14 + 6 * u, 6, 28)
        else:
            full(u)
    add(T.l0(9), b2, a2, "smart", SKY)

    # ---------------- teaser: an icebreaker on the frozen sea ----------------
    def bt(S):
        K.box("ice", (0, 0, -0.1), (80, 80, 0.3), "white")
        S.ship = icebreaker("ship", (2.0, 0, 0.0), s=1.0)
        cr = [K.box("cr%d" % k, (-6.0 - 1.4 * k, 0.4 * math.sin(k), 0.06), (1.2, 0.08, 0.05), "n2",
                    rot=(0, 0, 0.5 * math.sin(2 * k))) for k in range(8)]
        K.join(cr, "cracks")

    def at(S, u, lt, t):
        S.ship.location = (2.0 - 1.5 * u, 0, 0.05 * math.sin(3 * t))
        K.cam_orbit((0.0, 0, 1.2), 22.0, -30 + 10 * u, 16, 28)
    add(T.w(15, 4), bt, at, "teaser", ICE)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="بيضتان و 100 طابق", x=0.5, y=0.12, size=100, fill=Y_)
    add(type="card", t0=T.w(1, 6), t1=T.l1(2) + 0.1, text="طابق الكسر؟", anchor="brk", dy=-50, size=90, bg=R)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="تسلم", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="أقل عدد من الرميات؟", x=0.5, y=0.13, size=92, bg=W_)
    add(type="emoji", t0=T.l0(4), t1=T.l1(4) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="50", x=0.5, y=0.13, size=135, bg=W_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="البيضة الثانية", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.l1(7) + 0.1, text="بالترتيب", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="50 رمية", x=0.5, y=0.13, size=120, bg=R)
    add(type="emoji", t0=T.w(8, 3), t1=T.l1(8) + 0.1, code="274c", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="14", anchor="f14", dy=-30, size=120, bg=Y_)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="1 ... 13", x=0.5, y=0.13, size=115, bg=W_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="27", anchor="f27", dy=-30, size=120, bg=G_)
    add(type="card", t0=T.l0(12), t1=T.l1(12) + 0.1, text="14، 13، 12 ...", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.1, text="105 > 100", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.1, text="14 رمية", x=0.5, y=0.13, size=130, bg=G_)
    add(type="emoji", t0=T.w(14, 2), t1=T.l1(14) + 0.1, code="2705", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: كيف تشق السفينة الجليد؟", x=0.5, y=0.14,
        size=86, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("whoosh", T.w(1, 4), -8), ("thud", T.w(1, 4) + 0.9, -4), ("whoosh", T.w(2, 3), -8),
            ("boing", T.w(2, 3) + 0.9, -8), ("pop", T.w(3, 3)), ("sting", T.l0(4)), ("stamp", T.l0(5)),
            ("thud", T.w(5, 3) + 0.9, -4), ("pop", T.w(6, 3)), ("tick", T.l0(7)), ("groan", T.w(8, 3), -10),
            ("ding", T.w(9, 5)), ("pop", T.l0(10)), ("ding", T.w(11, 3)), ("riser", T.l0(12), -10),
            ("ding", T.w(13, 1)), ("ding", T.w(14, 2)), ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'the smarter way'; lift at 14 drops."""
    return [("muffle", T.l0(4), T.l1(4)), ("cut", T.l0(9) - 0.6, T.l0(9)), ("lift", T.l0(14), T.l1(14))]
