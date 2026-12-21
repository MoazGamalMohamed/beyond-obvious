"""FS-H053 «كيف ترفع الرافعة نفسها» — the self-climbing tower crane.

Sources: HowStuffWorks "How Tower Cranes Work" p.4 (science.howstuffworks.com/transport/engines-equipment/
tower-crane4.htm); Liebherr tower systems page. A tower crane grows with its building: a climbing frame (climbing
cage) sits round the top of the mast under the slewing unit. A hydraulic ram in the frame pushes the top of the crane
up by about one mast section, which opens a gap in the mast; the crane lifts a new mast section with its own hook,
the crew slides it into the gap and bolts it in. Repeated as the building rises. To come down, the crane runs the
same steps in reverse; the last pieces on a tall roof are taken down by a smaller crane.

Units: 1 = about 2.5 m. Mast along z, jib along +x, camera on -y. crane() is reused by FS-Q052's teaser shot.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الرافعة", "ترتفع", "البرج", "وحدها", "الإطار", "الزيت", "فتحة", "الجديدة", "بالمسامير", "أمتار",
             "تنزل", "بالعكس", "نفسها", "المكعب"]

DAY = {"bg": "grad:6cc4ff:e8f6ff", "clouds": True, "sun": (0.5, -0.6, 0.7)}
WARM = {"bg": "grad:ffb070:fff0c8", "clouds": True, "sun": (-0.5, -0.6, 0.5)}
CLOSE = {"bg": "grad:9ad8ff:fff8e6", "clouds": False, "vignette": 0.2}

SEC = 2.0      # mast section height
W = 1.0        # mast width


def lattice(name, z0, h, m="yellow", parent=None, w=W):
    """one mast section: four chords + zig-zag braces on each face, joined into one object."""
    parts = []
    c = w / 2
    corners = [(-c, -c), (c, -c), (c, c), (-c, c)]
    for k, (x, y) in enumerate(corners):
        parts.append(K.cyl_between(name + "_ch%d" % k, (x, y, z0), (x, y, z0 + h), 0.07, m, verts=8))
    for k in range(4):
        (x0, y0), (x1, y1) = corners[k], corners[(k + 1) % 4]
        parts.append(K.cyl_between(name + "_b%da" % k, (x0, y0, z0 + 0.05), (x1, y1, z0 + h / 2), 0.04, m, verts=6))
        parts.append(K.cyl_between(name + "_b%db" % k, (x1, y1, z0 + h / 2), (x0, y0, z0 + h - 0.05), 0.04, m, verts=6))
        parts.append(K.cyl_between(name + "_r%d" % k, (x0, y0, z0 + 0.04), (x1, y1, z0 + 0.04), 0.045, m, verts=6))
    o = K.join(parts, name)
    if parent is not None:
        o.parent = parent
    return o


class Crane:
    """mast of n sections; a red climbing frame round the top; the turning top (cab, jib, counter-jib, hook)
    sits on the frame. .set(lift, hook_x, hook_z) moves the top up by `lift` and places the hook."""

    def __init__(self, name, n=8, loc=(0, 0, 0), jib=14.0, frame=True):
        self.root = K.empty(name, loc)
        self.n = n
        self.secs = [lattice(name + "_s%d" % k, k * SEC, SEC) for k in range(n)]
        for s in self.secs:
            s.parent = self.root
        K.box(name + "_base", (0, 0, -0.2), (2.6, 2.6, 0.4), "conc_d", parent=self.root)
        self.top = K.empty(name + "_top", (0, 0, n * SEC), self.root)
        self.frame = None
        if frame:      # climbing frame: hangs from the top, open on the -x face (where new sections go in)
            fr = []
            c = W / 2 + 0.25
            for (x, y) in ((c, -c), (c, c), (-c, c), (-c, -c)):
                fr.append(K.cyl_between(name + "_fp%d%d" % (x > 0, y > 0), (x, y, -SEC - 0.6), (x, y, 0.0), 0.09,
                                        "red", verts=8))
            for z in (-SEC - 0.6, -0.9, 0.0):
                fr.append(K.cyl_between(name + "_fr%d" % int(10 * z), (c, -c, z), (c, c, z), 0.07, "red", verts=6))
                fr.append(K.cyl_between(name + "_fq%d" % int(10 * z), (-c, -c, z), (c, -c, z), 0.07, "red", verts=6))
                fr.append(K.cyl_between(name + "_fs%d" % int(10 * z), (-c, c, z), (c, c, z), 0.07, "red", verts=6))
            self.frame = K.join(fr, name + "_frame")
            self.frame.parent = self.top
            K.box(name + "_deck", (-c - 0.55, 0, -SEC - 0.06), (1.1, 1.6, 0.08), "grey", parent=self.top)
            # hydraulic ram: grey cylinder + shiny rod, on the +y side of the frame
            self.ram_body = K.cyl(name + "_ram", (0, c + 0.12, -SEC - 0.1), 0.16, 1.0, "dark", parent=self.top, verts=14)
            self.ram_rod = K.cyl(name + "_rod", (0, c + 0.12, -0.6), 0.08, 1.0, "white", parent=self.top, verts=10)
        # slewing unit + cab + jib + counter-jib
        K.box(name + "_slew", (0, 0, 0.25), (1.5, 1.5, 0.5), "dark", parent=self.top)
        K.box(name + "_cab", (0.3, -0.95, 0.9), (0.9, 0.7, 0.9), "white", parent=self.top)
        K.box(name + "_win", (0.3, -1.31, 0.95), (0.7, 0.04, 0.5), "glass", parent=self.top)
        jb = []
        for y in (-0.35, 0.35):
            jb.append(K.cyl_between(name + "_jl%d" % (y > 0), (-4.5, y, 0.6), (jib, y, 0.6), 0.06, "yellow", verts=6))
        jb.append(K.cyl_between(name + "_jt", (-4.5, 0, 1.3), (jib, 0, 1.0), 0.06, "yellow", verts=6))
        for k in range(int(jib + 4.5) // 1):
            x0 = -4.5 + k
            jb.append(K.cyl_between(name + "_jd%d" % k, (x0, -0.35, 0.6), (x0 + 0.5, 0, 1.3 - 0.3 * (x0 + 4.5) / (jib + 4.5)),
                                    0.035, "yellow", verts=5))
            jb.append(K.cyl_between(name + "_je%d" % k, (x0 + 0.5, 0, 1.3 - 0.3 * (x0 + 4.5) / (jib + 4.5)),
                                    (x0 + 1, 0.35, 0.6), 0.035, "yellow", verts=5))
        j = K.join(jb, name + "_jib")
        j.parent = self.top
        K.box(name + "_peak", (0, 0, 1.7), (0.4, 0.4, 2.4), "yellow", parent=self.top)
        for k in range(3):
            K.box(name + "_cw%d" % k, (-3.4 + 0.45 * k, 0, 0.25), (0.4, 0.9, 0.9), "concrete", parent=self.top)
        self.trolley = K.box(name + "_trol", (6.0, 0, 0.45), (0.6, 0.8, 0.2), "dark", parent=self.top)
        self.cable = K.cyl(name + "_cab_l", (6.0, 0, 0), 0.03, 1.0, "ink", parent=self.top, verts=6)
        self.hook = K.box(name + "_hook", (6.0, 0, -3.0), (0.45, 0.45, 0.55), "red", parent=self.top)
        self.lift = 0.0

    def set(self, lift=0.0, hook_x=6.0, hook_dz=-3.0, ram=None):
        """lift: how far the top has climbed above the top section (0..SEC); hook_dz: hook below the jib."""
        self.lift = lift
        self.top.location.z = self.n * SEC + lift
        self.trolley.location.x = hook_x
        self.hook.location = (hook_x, 0, hook_dz)
        ln = max(0.05, -hook_dz + 0.35)
        self.cable.location = (hook_x, 0, 0.45 - ln / 2)
        self.cable.scale = (1, 1, ln)
        if self.frame is not None:
            r = lift if ram is None else ram
            # ram body stays on the frame bottom (moves with top); the rod reaches down to the top section
            self.ram_rod.scale = (1, 1, 0.6 + r)
            self.ram_rod.location.z = -SEC - 0.1 - (0.6 + r) / 2 + 0.55

    def mast_top(self):
        return self.n * SEC


def building(name, floors, loc=(0, 0, 0), w=(7.0, 5.0), fh=1.25, m="concrete"):
    """concrete frame of `floors` storeys: slabs + columns, glass on the lower floors."""
    parts, glass = [], []
    x0, y0, z0 = loc
    for f in range(floors + 1):
        parts.append(K.box(name + "_sl%d" % f, (x0, y0, z0 + f * fh), (w[0], w[1], 0.18), m))
    for f in range(floors):
        for (dx, dy) in ((-1, -1), (1, -1), (1, 1), (-1, 1), (0, -1), (0, 1)):
            parts.append(K.box(name + "_c%d_%d_%d" % (f, dx + 1, dy + 1),
                               (x0 + dx * (w[0] / 2 - 0.2), y0 + dy * (w[1] / 2 - 0.2), z0 + f * fh + fh / 2),
                               (0.3, 0.3, fh - 0.15), m))
        if f < floors - 2:
            glass.append(K.box(name + "_g%d" % f, (x0, y0 - w[1] / 2 + 0.05, z0 + f * fh + fh / 2),
                               (w[0] - 0.7, 0.06, fh - 0.3), "glassb" if f % 2 else "glass"))
    b = K.join(parts, name)
    g = K.join(glass, name + "_glass") if glass else None
    return b, g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- hook: the crane and the tower grow together ----------
    def b0(S):
        K.box("ground", (0, 0, -0.3), (400, 400, 0.6), "asphalt")
        K.box("yard", (0, 0, 0.02), (40, 30, 0.06), "sand_d")
        S.floors = []
        for f in range(18):
            S.floors.append(building("bf%d" % f, 1, loc=(-5.0, 0.5, f * 1.25)))
        S.cr = Crane("cr", n=9, loc=(0.6, -3.6, 0))
        S.cr_root = S.cr.root
        S.anchors.update(top=(0.6, -3.6, 21.0), tower=(-5, 0.5, 14))

    def a0(S, u, lt, t):
        g = K.ease(K.seg(t, 0.2, T.l1(0)))
        nf = int(8 + 10 * g)
        for f, (b, gl) in enumerate(S.floors):
            K.hide(b, f >= nf)
            if gl is not None:
                K.hide(gl, f >= nf)
        # the crane rises with the building: its root slides up through the yard (sections appear below)
        S.cr.n = 9
        S.cr.root.location.z = -2 * SEC * (1 - g)
        S.cr.set(0.0, hook_x=5.0 + 3 * math.sin(t), hook_dz=-4.0)
        K.cam_orbit((-1.0, -2.0, 11.0), 50.0 - 6 * u, -32 + 14 * u, 10, 28)
    add(0.0, b0, a0, "hook", DAY)

    # ---------- nothing above it: who lifts the crane? ----------
    def b1(S):
        K.box("ground", (0, 0, -0.3), (400, 400, 0.6), "asphalt")
        building("bld", 16, loc=(-5.0, 0.5, 0))
        S.cr = Crane("cr", n=9, loc=(0.6, -3.6, 0))
        S.anchors.update(top=(0.6, -3.6, 20.5), sky=(2.0, -3.6, 27.0))

    def a1(S, u, lt, t):
        S.cr.set(0.0, hook_x=7.0, hook_dz=-2.5 - 0.5 * math.sin(2 * t))
        K.cam_orbit((1.0, -3.6, 18.5), 26.0 + 6 * u, 20 - 10 * u, -8 + 4 * u, 26)
    add(T.l0(1), b1, a1, "alone", DAY)

    # ---------- the climbing frame: close-up of the top of the mast ----------
    def b2(S):
        building("bld", 13, loc=(-5.0, 0.5, 0))
        S.cr = Crane("cr", n=9, loc=(0.6, -3.6, 0))
        # the new section waits on the roof of the building
        S.new = lattice("newsec", 0.0, SEC, "orange")
        S.new.location = (-3.8, -0.5, 9 * SEC - 1.9)
        S.bolts = [K.sphere("bolt%d" % k, (0, 0, 0), 0.09, "white", seg=8, rings=6) for k in range(4)]
        S.anchors.update(frame=(0.6 + 0.9, -3.6, 9 * SEC - 1.0), ram=(0.6, -3.6 + 0.9, 9 * SEC - 1.2),
                         gap=(0.6, -3.6, 9 * SEC + 0.9), newsec=(-3.8, -0.5, 9 * SEC + 0.4))

    def a2(S, u, lt, t):
        cr = S.cr
        mx, my = 0.6, -3.6
        lift = SEC * K.ease(K.seg(t, T.w(4, 1), T.l1(4)))
        sx, sy, sz = -3.4, -1.0, 13 * 1.25 + 0.1          # the new section waits on the roof
        th0 = math.atan2(sy - my, sx - mx)
        r0 = math.hypot(sx - mx, sy - my)
        carry = K.ease(K.seg(t, T.w(6, 1), T.l1(6)))
        slide = K.ease(K.seg(t, T.l0(7), T.w(7, 3)))
        if t < T.l0(6):
            th, r, ez = th0, r0, sz
        else:
            th = K.mix(th0, math.pi, carry)
            r = K.mix(r0, 1.5, carry)
            ez = K.mix(sz, 9 * SEC, K.ease(K.seg(t, T.w(6, 1), T.l1(6) - 0.2)))
        ex, ey = mx + r * math.cos(th), my + r * math.sin(th)
        if slide > 0:
            ex, ey = K.mix(mx - 1.5, mx, slide), my
        S.new.location = (ex, ey, ez)
        cr.top.rotation_euler.z = th
        top_z = cr.mast_top() + lift
        hook_dz = (ez + SEC + 0.5) - top_z
        if slide > 0:                       # section rides the frame rails; the hook lets go and rises
            hook_dz = K.mix(hook_dz, -1.5, slide)
            r = 1.5 + 2.0 * slide
        cr.set(lift, hook_x=r, hook_dz=hook_dz)
        fixed = t >= T.w(7, 3)
        for k, b in enumerate(S.bolts):
            K.hide(b, not fixed)
            c = W / 2 + 0.02
            b.location = (mx + (-c if k < 2 else c), my - c - 0.04, 9 * SEC + 0.08 + (0 if k % 2 else SEC - 0.16))
        if t < T.l0(5):
            K.cam_orbit((mx + 0.2, my, 9 * SEC - 0.4), 8.0, -28 + 10 * u, 6, 28)
        elif T.l0(6) <= t < T.l0(7):
            K.cam_orbit((mx - 2.0, my + 1.2, 9 * SEC - 0.5), 15.0, -50 + 8 * u, 14, 28)
        else:
            K.cam_orbit((mx - 1.0, my + 0.6, 9 * SEC + 0.6), 10.5, -46 + 12 * u, 12, 28)
    add(T.l0(3), b2, a2, "frame", CLOSE)

    # ---------- taller by a few metres; again and again as the building rises ----------
    def b3(S):
        K.box("ground", (0, 0, -0.3), (400, 400, 0.6), "asphalt")
        S.floors = [building("bf%d" % f, 1, loc=(-5.0, 0.5, f * 1.25)) for f in range(24)]
        S.cr = Crane("cr", n=12, loc=(0.6, -3.6, 0))
        S.anchors.update(top=(0.6, -3.6, 25.0), mast=(1.6, -3.6, 18.0))

    def a3(S, u, lt, t):
        steps = 1 + int(3 * K.seg(t, T.l0(8), T.l1(9)))
        S.cr.n = 9 + steps
        for k, s in enumerate(S.cr.secs):
            K.hide(s, k >= S.cr.n)
        ph = (t - T.l0(8)) % 1.6 / 1.6
        S.cr.set(SEC * K.ease(K.seg(ph, 0.1, 0.6)), hook_x=6.0, hook_dz=-3.0)
        nf = min(24, 15 + 2 * steps)
        for f, (b, gl) in enumerate(S.floors):
            K.hide(b, f >= nf)
            if gl is not None:
                K.hide(gl, f >= nf)
        K.cam_orbit((-1.5, -2.0, 14.0), 52.0, -20 + 8 * u, 6, 28)
    add(T.l0(8), b3, a3, "again", DAY)

    # ---------- coming down: the steps in reverse ----------
    def b4(S):
        K.box("ground", (0, 0, -0.3), (400, 400, 0.6), "asphalt")
        building("bld", 22, loc=(-5.0, 0.5, 0))
        S.cr = Crane("cr", n=12, loc=(0.6, -3.6, 0))
        S.sec = lattice("outsec", 0.0, SEC, "orange")
        S.anchors.update(top=(0.6, -3.6, 25.0))

    def a4(S, u, lt, t):
        down = K.ease(K.seg(t, T.l0(11), T.l1(11)))
        on = t >= T.l0(11)
        S.cr.top.rotation_euler.z = math.pi * K.ease(K.seg(t, T.l0(10), T.l1(10)))
        top_z = 12 * SEC + (SEC * (1 - down) if on else SEC)
        sz = 12 * SEC - 10.0 * down
        S.cr.set(SEC * (1 - down) if on else SEC, hook_x=1.6, hook_dz=(sz + SEC + 0.5) - top_z if on else -3.0)
        S.sec.location = (0.6 - 1.6, -3.6, sz)
        K.hide(S.sec, not on)
        K.cam_orbit((-0.2, -3.6, 21.0), 22.0, 30 - 10 * u, 4, 28)
    add(T.l0(10), b4, a4, "down", WARM)

    # ---------- the crane builds itself as it builds the tower + teaser (painted cube) ----------
    def b5(S):
        K.box("ground", (0, 0, -0.3), (400, 400, 0.6), "asphalt")
        building("bld", 22, loc=(-5.0, 0.5, 0))
        S.cr = Crane("cr", n=12, loc=(0.6, -3.6, 0))
        S.cube = []
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    S.cube.append(K.box("cb%d%d%d" % (i, j, k), (6.0 + 1.02 * i, -6.0 + 1.02 * j, 0.5 + 1.02 * k),
                                        (1.0, 1.0, 1.0), "red"))
        S.anchors.update(cube=(7.0, -6.0, 3.6))

    def a5(S, u, lt, t):
        S.cr.set(0.0, hook_x=6.0 + 1.5 * u, hook_dz=-6.0)
        tease = t >= T.l0(13)
        for c in S.cube:
            K.hide(c, not tease)
        K.cam_orbit((2.0, -4.0, 12.0) if not tease else (7.0, -5.0, 1.6), 54.0 if not tease else 11.0,
                    -18 + 20 * u, 14 if not tease else 24, 28)
    add(T.l0(12), b5, a5, "finale", WARM)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="ترتفع مع البرج", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.l0(1), t1=T.l1(1) + 0.1, text="ليس فوقها ما يرفعها", x=0.5, y=0.13, size=88, bg=W_)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="كيف تصعد وحدها؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="2753", x=0.5, y=0.22, size=120)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="الإطار", anchor="frame", dx=150, dy=0, size=100, bg=R)
    add(type="card", t0=T.w(4, 1), t1=T.l1(4) + 0.1, text="مكبس الزيت", anchor="ram", dx=170, dy=-170, size=90, bg=Y_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="فتحة", anchor="gap", dx=-170, dy=-10, size=105, bg=Y_)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="القطعة الجديدة", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="بالمسامير", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="بضعة أمتار", anchor="mast", dx=180, dy=0, size=95, bg=Y_)
    add(type="text", t0=T.l0(10), t1=T.l1(10) + 0.1, text="كيف تنزل؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.l0(11), t1=T.l1(11) + 0.1, text="بالعكس", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="تبني نفسها", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.l1(13) + 0.6, text="المكعب المدهون", anchor="cube", dy=-90, size=95, bg=Y_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("rumble", 0.3, -14), ("pop", T.l0(1)), ("sting", T.l0(2)), ("clang", T.w(3, 3)),
            ("pump", T.w(4, 1), -6), ("pop", T.w(5, 1)), ("whoosh", T.w(6, 1), -8), ("clang", T.w(7, 3)),
            ("ding", T.w(8, 3)), ("rumble", T.l0(9), -12), ("sting", T.l0(10)), ("whoosh", T.l0(11), -8),
            ("ding", T.w(12, 2)), ("pop", T.l0(13))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the question hangs; cut before the frame reveal; lift on 'builds itself'."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l0(3) - 0.4, T.l0(3)), ("lift", T.l0(12), T.l1(12))]
