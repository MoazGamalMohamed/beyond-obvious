"""FS-H054 «كيف تخيط آلة الخياطة» — the lockstitch: the needle never passes through the cloth.

Sources: HowStuffWorks "How Sewing Machines Work" (home.howstuffworks.com/sewing-machine.htm); Wikipedia "Lockstitch"
and "Rotary hook". A hand needle goes right through the cloth and back. A machine needle has its eye near the POINT;
it only goes down and up. Going down it carries the top thread under the cloth; rising a little, the thread forms a
loop; the spinning hook's point catches the loop and carries it round the bobbin (the second thread under the
cloth), so the bobbin thread passes through the loop; the needle rises and the take-up pulls the loop up, locking the
two threads together inside the cloth. One lock per stitch. (Elias Howe's 1846 patent: eye-pointed needle + a second
thread.)

Close-ups are a side cut-away: cloth slab along x, camera on -y, the hook turns in the x-z plane. machine() is reused
by FS-Q053's teaser.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_q054 import truck, bridge
except ImportError:      # post.py imports this file outside Blender
    K = PR = truck = bridge = None

HIGHLIGHT = ["باليد", "الآلة", "أبدا", "تنزل", "وتصعد", "تحت", "ثقب", "رأسها", "ذيلها", "البكرة", "حلقة",
             "الحلقة", "خطاف", "فيتشابك", "الخيطان", "غرزة", "أسرع", "الشاحنة"]

ROOM = {"bg": "grad:ffd59e:fff5e4", "clouds": False, "vignette": 0.2}
CUT = {"bg": "grad:23364f:5a7aa6", "clouds": False, "vignette": 0.35}
PINK = {"bg": "grad:ff9bb3:ffe9f0", "clouds": False, "vignette": 0.2}
SKY = {"bg": "grad:7cc8ff:fff4d6", "clouds": True, "sun": (0.4, -0.7, 0.6)}

TOP_T = "white"      # upper thread colour
BOB_T = "blue"       # bobbin thread colour


def polyline(name, pts, r, m, parent=None):
    segs = [K.cyl_between(name + "_%d" % k, pts[k], pts[k + 1], r, m, verts=8) for k in range(len(pts) - 1)]
    o = K.join(segs, name)
    if parent is not None:
        o.parent = parent
    return o


def machine(name, loc=(0, 0, 0), col="teal"):
    """a desk sewing machine facing -y: bed, pillar, arm, head with needle bar and needle, hand wheel."""
    x, y, z = loc
    g = K.empty(name, loc)
    K.box(name + "_bed", (0, 0, 0.35), (5.4, 2.2, 0.7), col, parent=g, bevel=0.1)
    K.box(name + "_plate", (-1.6, -0.2, 0.72), (1.2, 1.0, 0.06), "grey", parent=g)
    K.box(name + "_pillar", (1.9, 0, 1.9), (1.2, 1.4, 2.4), col, parent=g, bevel=0.1)
    K.box(name + "_arm", (0.1, 0, 2.9), (4.4, 1.2, 0.9), col, parent=g, bevel=0.1)
    K.box(name + "_head", (-1.6, 0, 2.3), (0.9, 1.1, 1.6), col, parent=g, bevel=0.08)
    K.cyl(name + "_wheel", (2.7, 0, 2.6), 0.75, 0.3, "dark", rot=(0, math.pi / 2, 0), parent=g, verts=24)
    K.cyl(name + "_spool", (0.6, 0, 3.6), 0.22, 0.5, "pink", parent=g, verts=16)
    bar = K.cyl(name + "_bar", (-1.6, -0.2, 1.35), 0.07, 0.6, "grey", parent=g, verts=10)
    needle = K.cyl(name + "_needle", (-1.6, -0.2, 0.95), 0.03, 0.5, "white", parent=g, verts=8)
    K.box(name + "_cloth", (-1.6, -0.2, 0.78), (2.6, 1.6, 0.05), "pink", parent=g)
    return {"root": g, "needle": needle, "bar": bar, "nz": 0.95}


def needle_obj(name, eye_at_tip=True, L=4.0, r=0.09, m="grey"):
    """big needle along z (tip at local z = 0); the eye is a dark slot near the tip or near the tail."""
    g = K.empty(name)
    K.cyl(name + "_shaft", (0, 0, (L + 0.25) / 2), r, L - 0.25, m, parent=g, verts=14)
    K.cyl(name + "_tip", (0, 0, 0.125), r, 0.25, m, parent=g, verts=14, r2=0.01)
    ez = 0.45 if eye_at_tip else L - 0.4
    K.box(name + "_eye", (0, -r - 0.005, ez), (0.06, 0.02, 0.28), "ink", parent=g)
    return g, ez


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- by hand: the needle goes right through and comes back ----------
    def b0(S):
        K.box("cloth", (0, 0, 0), (9.0, 4.0, 0.25), "teal")
        S.n, _ = needle_obj("hand", eye_at_tip=False, L=2.4, r=0.06, m="grey")
        S.done = [K.cyl_between("hs%d" % k, (-3.4 + 1.4 * k, -0.3, 0.14), (-2.7 + 1.4 * k, -0.3, 0.14), 0.05, "red",
                                verts=8) for k in range(6)]
        S.thr = K.cyl("thr", (0, 0, 0), 0.04, 1.0, "red", verts=8)
        S.anchors.update(cloth=(0, 0, 0.4))

    def a0(S, u, lt, t):
        per = 1.4                                  # one stitch: down through the cloth, then up through it
        k = int(t / per)
        ph = (t % per) / per
        x0 = -3.4 + 1.4 * k
        for j, d in enumerate(S.done):
            K.hide(d, j >= k)
        # needle path: comes down at x0 + 0.7 (goes under), comes up at x0 + 1.4
        if ph < 0.5:
            f = ph / 0.5
            x, z = x0 + 0.7, 1.4 - 2.6 * f
        else:
            f = (ph - 0.5) / 0.5
            x, z = x0 + 0.7 + 0.7 * f, -1.2 + 2.6 * f
        S.n.location = (x, -0.3, z - 0.0)
        S.n.rotation_euler = (0, 0.25 if ph >= 0.5 else -0.25, 0)
        tail = (x, -0.3, z + 2.3)
        start = (x0, -0.3, 0.14)
        mid = ((tail[0] + start[0]) / 2, -0.3, (tail[2] + start[2]) / 2)
        L_ = math.dist(tail, start)
        S.thr.location = mid
        S.thr.scale = (1, 1, L_)
        S.thr.rotation_euler = (0, math.atan2(tail[0] - start[0], tail[2] - start[2]), 0)
        K.cam_orbit((-2.4 + 1.4 * t / per * 0.9, -0.3, 0.4), 7.0, -20 + 25 * u, 18, 30)
    add(0.0, b0, a0, "hand", PINK)

    # ---------- the machine: up and down only ----------
    def b1(S):
        K.box("table", (0, 0, -0.1), (30, 30, 0.2), "wood")
        S.m = machine("sm", (0, 0, 0))
        S.anchors.update(needle=(-1.6, -0.2, 1.4))

    def a1(S, u, lt, t):
        sp = 4.0 if t > T.l0(2) else 1.3
        S.m["needle"].location.z = S.m["nz"] - 0.18 * (0.5 + 0.5 * math.sin(sp * 2 * math.pi * t))
        S.m["bar"].location.z = 1.35 - 0.18 * (0.5 + 0.5 * math.sin(sp * 2 * math.pi * t))
        if t < T.l0(2):
            K.cam_orbit((-1.6, -0.2, 1.0), 3.2, -10 + 10 * u, 10, 32)
        else:
            K.cam_orbit((0, 0, 1.8), 14.0, -35 + 20 * u, 16, 30)
    add(T.l0(1), b1, a1, "machine", ROOM)

    # ---------- the question: how is the thread tied under the cloth? ----------
    def b2(S):
        K.box("cloth", (0, 0, 0), (7.0, 3.0, 0.3), "pink")
        S.n, ez = needle_obj("mn", eye_at_tip=True)
        S.n.location = (0, 0, 0.9)
        S.anchors.update(under=(0, 0, -1.2))

    def a2(S, u, lt, t):
        S.n.location.z = 0.9 - 1.7 * (0.5 + 0.5 * math.sin(3 * t))
        K.cam_orbit((0, 0, -0.2), 5.0, -10, -10 + 6 * u, 30)
    add(T.l0(3), b2, a2, "ask", CUT)

    # ---------- secret 1: the eye is at the point, not at the tail ----------
    def b3(S):
        S.a, _ = needle_obj("mach", eye_at_tip=True, L=4.0, r=0.12)
        S.b, _ = needle_obj("handn", eye_at_tip=False, L=4.0, r=0.12, m="dark")
        S.a.location = (-0.9, 0, -2.0)
        S.b.location = (0.9, 0, -2.0)
        S.anchors.update(tip=(-0.9, 0, -1.4), tail=(0.9, 0, 1.6))

    def a3(S, u, lt, t):
        K.cam_orbit((0, 0, -0.3), 7.5 - 1.0 * u, -10 + 10 * u, 4, 30)
    add(T.l0(4), b3, a3, "eye", PINK)

    # ---------- the cut-away under the cloth: bobbin, needle, loop, hook ----------
    HC = (0.0, 0.0, -2.2)      # hook / bobbin centre
    HR = 1.15

    def b4(S):
        K.box("cloth", (0, 0.4, 0), (8.0, 1.2, 0.3), "pink")         # cut-away: cloth slab behind the needle line
        K.box("plate", (0, 0.4, -0.25), (8.0, 1.2, 0.08), "grey")
        S.n, S.ez = needle_obj("mn", eye_at_tip=True)
        S.bob = K.cyl("bobbin", HC, 0.55, 0.5, "white", rot=(math.pi / 2, 0, 0), verts=28)
        K.cyl("bobcore", (HC[0], -0.27, HC[2]), 0.42, 0.04, BOB_T, rot=(math.pi / 2, 0, 0), verts=28)
        S.hook = K.empty("hook", HC)
        K.torus("hring", (0, 0.1, 0), HR, 0.08, "steel_d", parent=S.hook, rot=(math.pi / 2, 0, 0), seg=40, rseg=8)
        K.cyl("beak", (HR + 0.05, 0.1, 0.25), 0.09, 0.55, "steel", parent=S.hook, r2=0.01, verts=8)
        S.loop = K.torus("loop", (0, 0, 0), 1.0, 0.05, TOP_T, rot=(math.pi / 2, 0, 0), seg=40, rseg=6)
        S.knot = K.sphere("knot", (0, -0.2, 0), 0.12, "yellow", seg=12, rings=8)
        S.lower = K.cyl("lower", (0, -0.25, -1.1), 0.045, 1.6, BOB_T, verts=8)
        S.upper = K.cyl("upper", (0.12, -0.18, 2.0), 0.045, 4.0, TOP_T, verts=8)
        S.anchors.update(bobbin=(HC[0] - 0.9, 0, HC[2] - 0.6), hook=(HC[0] + HR, 0, HC[2] + 0.5),
                         loop=(0.6, 0, -1.0), knot=(0, 0, 0.3))

    def a4(S, u, lt, t):
        # needle: down (line 6), up a little (7), waits, up (11)
        down = K.ease(K.seg(t, T.l0(6), T.w(6, 2)))
        rise1 = K.ease(K.seg(t, T.l0(7), T.w(7, 3)))
        rise2 = K.ease(K.seg(t, T.l0(11), T.w(11, 3)))
        tip = 1.6 - 3.0 * down + 0.4 * rise1 + 2.2 * rise2
        S.n.location = (0, 0, tip)
        # upper thread runs down beside the needle to its eye
        eye = tip + S.ez
        top = 4.2
        S.upper.location = (0.13, -0.18, (top + eye) / 2)
        S.upper.scale = (1, 1, (top - eye) / 4.0)
        # loop: appears as the needle rises (7), caught by the hook (8), carried round the bobbin (9-10),
        # pulled up into the cloth (11)
        grow = K.ease(K.seg(t, T.l0(7), T.w(7, 6)))
        catch = K.ease(K.seg(t, T.w(8, 1), T.l1(8)))
        round_ = K.ease(K.seg(t, T.l0(9), T.l1(10)))
        pull = K.ease(K.seg(t, T.w(11, 3), T.l1(11)))
        if t < T.l0(7):
            K.hide(S.loop, True)
        else:
            K.hide(S.loop, False)
            r = 0.18 + 0.12 * grow + (HR + 0.1 - 0.30) * round_
            cx = K.mix(0.2, HC[0], round_)
            cz = K.mix(-0.65, HC[2], round_)
            if pull > 0:
                r = K.mix(r, 0.08, pull)
                cx = K.mix(cx, 0.0, pull)
                cz = K.mix(cz, 0.0, pull)
            S.loop.location = (cx, -0.15, cz)
            S.loop.scale = (r, r, r)
        S.hook.rotation_euler = (0, -2 * math.pi * (0.35 * catch + 1.0 * round_) - 0.6, 0)
        # lower (bobbin) thread: from the bobbin up to the cloth
        K.hide(S.knot, pull < 0.95)
        S.lower.location = (0.0, -0.25, (HC[2] + 0.0) / 2)
        S.lower.scale = (1, 1, abs(HC[2]) / 1.6)
        # camera
        if t < T.l0(6):
            K.cam_orbit((0, 0, -1.2), 9.0, -8, 4, 30)
        elif t < T.l0(8):
            K.cam_orbit((0, 0, -0.6), 6.5, -6, 2, 30)
        elif t < T.l0(11):
            K.cam_orbit((HC[0], 0, -1.6), 7.5, -4 + 6 * K.seg(t, T.l0(8), T.l0(11)), 0, 30)
        else:
            K.cam_orbit((0, 0, -0.4), 6.0 - 1.5 * pull, -6, 2, 30)
    add(T.l0(5), b4, a4, "cutaway", CUT)

    # ---------- a row of stitches: threads locked inside the cloth ----------
    def b5(S):
        S.cl = K.box("cloth", (0, 0, 0), (9.0, 3.0, 0.5), "teal")
        N = 5
        S.st = []
        for k in range(N):
            x = -3.0 + 1.2 * k
            parts = [K.cyl_between("top%d" % k, (x - 0.5, -0.4, 0.28), (x + 0.6, -0.4, 0.28), 0.07, TOP_T, verts=8),
                     K.cyl_between("bot%d" % k, (x - 0.5, -0.4, -0.28), (x + 0.6, -0.4, -0.28), 0.07, BOB_T, verts=8),
                     K.cyl_between("tin%d" % k, (x + 0.6, -1.53, 0.28), (x + 0.6, -1.53, 0.0), 0.06, TOP_T, verts=8),
                     K.cyl_between("bin%d" % k, (x + 0.6, -1.53, -0.28), (x + 0.6, -1.53, 0.0), 0.06, BOB_T, verts=8),
                     K.sphere("kn%d" % k, (x + 0.6, -1.55, 0.0), 0.1, "yellow", seg=10, rings=6)]
            S.st.append(parts)
        S.anchors.update(stitch=(0, -1.5, 0.6))

    def a5(S, u, lt, t):
        n = int(2 + 4 * K.seg(t, T.l0(12), T.l1(13) - 0.6))
        for k, parts in enumerate(S.st):
            for o in parts:
                K.hide(o, k >= n)
        K.cam_orbit((0, -1.0, 0), 8.5, -14 + 18 * u, 4, 30)
    add(T.l0(12), b5, a5, "stitches", PINK)

    # ---------- teaser: the lorry stuck under the bridge ----------
    def b6(S):
        K.box("ground", (0, 0, -0.3), (300, 300, 0.6), "weed")
        K.box("road", (0, 0, 0.02), (6.0, 300, 0.06), "asphalt")
        bridge("br", (0, 0, 0))
        S.tr = truck("tr", (0, -4.0, 0))
        S.anchors.update(truck=(0, -4.0, 4.6))

    def a6(S, u, lt, t):
        S.tr["root"].location.y = -6.0 + 3.0 * K.ease(K.seg(t, T.l0(14), T.l0(14) + 1.5))
        K.cam_orbit((0, -2.0, 3.0), 22.0, -40 + 15 * u, 10, 28)
    add(T.l0(14), b6, a6, "tease", SKY)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="باليد", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="لا تعبر القماش", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.l0(2), t1=T.l1(2) + 0.1, text="تنزل وتصعد", x=0.5, y=0.13, size=105, bg=W_)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="كيف يربط تحت القماش؟", x=0.5, y=0.12, size=95, fill=Y_)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="في رأسها", anchor="tip", dx=-200, dy=0, size=95, bg=G_)
    add(type="card", t0=T.w(4, 6), t1=T.l1(4) + 0.1, text="لا في ذيلها", anchor="tail", dx=200, dy=0, size=95, bg=R)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="خيط البكرة", anchor="bobbin", dx=-120, dy=90, size=95,
        bg=B)
    add(type="card", t0=T.w(7, 7), t1=T.l1(7) + 0.1, text="حلقة", anchor="loop", dx=150, dy=0, size=105, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="خطاف", anchor="hook", dx=150, dy=0, size=105, bg=W_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="خيط البكرة في الحلقة", x=0.5, y=0.13, size=85, bg=B)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="داخل القماش", anchor="knot", dy=-90, size=95, bg=G_)
    add(type="card", t0=T.l0(12), t1=T.l1(12) + 0.1, text="يتشابك الخيطان", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="في كل غرزة", x=0.5, y=0.21, size=95, bg=W_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="أسرع من أمهر خياط", x=0.5, y=0.13, size=90, bg=G_)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.6, text="الشاحنة العالقة", anchor="truck", dy=-80, size=95, bg=Y_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("pop", T.w(1, 2)), ("tick", T.l0(2), -6), ("sting", T.l0(3)),
            ("pop", T.w(4, 2)), ("pop", T.w(4, 6)), ("pop", T.w(5, 2)), ("whoosh", T.l0(6), -8), ("pop", T.w(7, 7)),
            ("clang", T.w(8, 2), -6), ("whoosh", T.l0(9), -8), ("ding", T.w(10, 1)), ("ding", T.w(11, 3)),
            ("ding", T.l0(12)), ("riser", T.l0(13), -12), ("pop", T.w(14, 5))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled on the question; cut before the hook catches the loop; lift on the locked stitch."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l0(8) - 0.4, T.l0(8)), ("lift", T.l0(12), T.l1(13))]
