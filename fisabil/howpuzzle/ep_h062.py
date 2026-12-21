"""FS-H062 «شريط الإغلاق اللاصق» — the hook-and-loop fastener (Apr 20).

Facts (checked Dec 21 2026): in 1941 the Swiss engineer George de Mestral came back from a walk in the Alps with
his dog and found burdock burrs stuck to his clothes and to the dog's fur. Under a microscope he saw that the burr's
spines end in tiny hooks that catch the loops of thread and hair. He spent years copying this in nylon: one tape
covered with small stiff hooks, the other with soft loops; pressed together the hooks catch the loops (no glue),
and when the tapes are pulled apart the hooks come free one after another, which makes the familiar ripping sound.
Patented in the 1950s and sold as Velcro; used by NASA astronauts in the Apollo era to keep things in place in
weightlessness.
Sources: Wikipedia "George de Mestral" and "Velcro"; Lemelson-MIT "George de Mestral"; History.com "Velcro
invention"; APS News "This Month in Physics History"; McGill OSS "Under the microscope: Velcro".

Units: 1 = 1 m in the walk, home and space shots; the hook-and-loop close-ups are drawn hugely enlarged
(one unit there is about 0.1 mm).
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["غراء", "بقوة", "السويسري", "الجبال", "الشوك", "بالمجهر", "خطاطيف", "دقيقة", "شريطين", "آلاف",
             "تعلقت", "بالتتابع", "الصوت", "الفضاء"]

SKY = {"bg": "grad:7cc4ff:e8f6ff", "clouds": True, "sun": (0.5, -0.6, 0.6)}
ALPS = {"bg": "grad:4aa3ff:d9f0ff", "clouds": True, "sun": (0.4, -0.7, 0.55)}
WARM = {"bg": "grad:ffb36b:ffe7c2", "clouds": False, "vignette": 0.25}
ROOM = {"bg": "grad:2f4f6f:8fb4d6", "clouds": False, "vignette": 0.3}
LAB = {"bg": "grad:12333a:4fa39a", "clouds": False, "vignette": 0.45}
MINT = {"bg": "grad:1f5e55:a6e3cf", "clouds": False, "vignette": 0.3}
SPACE = {"bg": "grad:03040c:1b2458", "clouds": False, "vignette": 0.35}
BOARD = {"bg": "grad:2d6cdf:9fd2ff", "clouds": False, "vignette": 0.25}

if K:
    K.PAL.update({"burr": (0.52, 0.32, 0.22), "spine": (0.78, 0.58, 0.36), "fur": (0.86, 0.62, 0.34),
                  "fur_d": (0.55, 0.36, 0.20), "snow": (0.97, 0.98, 1.0), "pine": (0.12, 0.45, 0.25),
                  "hookc": (0.98, 0.80, 0.20), "loopc": (0.97, 0.97, 0.97), "tape_h": (0.10, 0.55, 0.62),
                  "tape_l": (0.18, 0.22, 0.48)})

# ---------------- close-up mechanism geometry (shared by the burr and the tape) ----------------
NH = 5
XS = [-2.4 + 1.2 * k for k in range(NH)]
LR, LW, LZ = 0.42, 0.05, 0.22          # loop radius, wire radius, loop centre height
HR, HW = 0.30, 0.07                    # hook (J) outer radius, wire thickness
HC = 0.75                              # J centre height when engaged: the loop's top wire sits inside the J
XH = 3.5                               # hinge of the top tape (peel starts at the far left end)
REL = 0.38                             # lift at which a hook slips out of its loop
THMAX = 0.42                           # final peel angle (rad)


def hook(name, loc, stem, m, parent=None, s=1.0, rot=(0, 0, 0)):
    """J-shaped hook in the yz plane: J centre at the origin, stem rising from y = -r up to +z."""
    g = K.empty(name, loc, parent, rot=rot, scale=s)
    K.shell(name + "_j", HR, HR, HW, HW, m, loc=(-HW / 2, 0, 0), rot=(0, math.pi / 2, 0), parent=g,
            a0=math.radians(-90), a1=math.radians(150), seg=18)
    K.cyl(name + "_st", (0, -HR + HW / 2, stem / 2), HW / 2, stem, m, parent=g, verts=10)
    return g


def burr(name, loc, r, parent=None, spines=14, seed=1):
    """burdock burr: a ball with spines that end in hooks (hooks drawn only when big enough to read)."""
    from mathutils import Vector
    g = K.empty(name, loc, parent)
    K.sphere(name + "_b", (0, 0, 0), r, "burr", parent=g, seg=16, rings=10)
    ga = math.pi * (3 - math.sqrt(5))
    for k in range(spines):
        z = 1 - 2 * (k + 0.5) / spines
        rr = math.sqrt(1 - z * z)
        d = Vector((rr * math.cos(ga * k), rr * math.sin(ga * k), z))
        K.cyl_between(name + "_sp%d" % k, tuple(d * r * 0.8), tuple(d * r * 1.55), r * 0.08, "spine", parent=g,
                      r2=r * 0.05, verts=6)
    return g


def mech(S, top="tape"):
    """loops on cloth below; above: the hook tape (or the burr) on a hinge at x = XH."""
    cloth = "red" if top == "burr" else "tape_l"
    K.box("cloth", (0, 0, -0.2), (6.6, 1.6, 0.4), cloth)
    S.loops = []
    for k, x in enumerate(XS):
        col = ("loopc", "fur")[k % 2] if top == "burr" else "loopc"
        S.loops.append(K.torus("loop%d" % k, (x, 0, LZ), LR, LW, col, rot=(math.pi / 2, 0, 0), seg=28, rseg=8))
    S.top = K.empty("top", (XH, 0, 0))
    S.hooks = []
    if top == "tape":
        K.box("tape", (-XH, 0, HC + 1.0 + 0.15), (6.6, 1.4, 0.3), "tape_h", parent=S.top)
        for k, x in enumerate(XS):
            S.hooks.append(hook("hk%d" % k, (x - XH, 0, HC), 1.0, "hookc", parent=S.top))
    else:
        zc, R = 6.3, 4.6
        K.sphere("bigburr", (-XH, 0, zc), R, "burr", parent=S.top, seg=40, rings=24)
        for k, x in enumerate(XS):
            zs = zc - math.sqrt(R * R - x * x)
            S.hooks.append(hook("hk%d" % k, (x - XH, 0, HC), zs - HC + 0.3, "spine", parent=S.top))
    S.anchors.update(mid=(0, 0, 1.0), left=(XS[0], 0, 1.2), right=(XS[-1], 0, 1.2))


def engage(S, f):
    """f 0..1: the top comes down; the J slides in sideways over the last part so the loop wire ends up inside."""
    S.top.location = (XH, 0.34 * (1 - K.ease(K.seg(f, 0.6, 1.0))), 1.6 * (1 - K.ease(K.seg(f, 0.0, 0.7))))
    S.top.rotation_euler = (0, 0, 0)
    for lp in S.loops:
        lp.scale = (1, 1, 1)


def theta(t, p0, p1):
    return THMAX * K.ease(K.seg(t, p0, p1))


def release_times(p0, p1):
    out = []
    for x in XS:
        th = math.asin(min(1.0, REL / (XH - x)))
        lo, hi = p0, p1
        if theta(p1, p0, p1) < th:
            out.append(None)
            continue
        for _ in range(40):
            mid = 0.5 * (lo + hi)
            if theta(mid, p0, p1) < th:
                lo = mid
            else:
                hi = mid
        out.append(hi)
    return out


def peel(S, t, p0, p1):
    th = theta(t, p0, p1)
    S.top.location = (XH, 0, 0)
    S.top.rotation_euler = (0, th, 0)
    rts = release_times(p0, p1)
    for k, (x, lp) in enumerate(zip(XS, S.loops)):
        lift = (XH - x) * math.sin(th)
        if rts[k] is None or t < rts[k]:
            s = 1 + lift / (2 * LR)
        else:
            tau = t - rts[k]
            s = 1 + (REL / (2 * LR)) * math.exp(-5 * tau) * math.cos(16 * tau)
        lp.scale = (1, 1, s)
        lp.location.z = LZ - LR + LR * s          # bottom of the loop stays in the cloth


# ---------------- the Alpine walk (also the teaser of FS-Q061) ----------------
class Walkers:
    def __init__(self, man, dog):
        self.man, self.dog_q = man, dog

    def walk(self, t, speed=1.0):
        self.dog_q.walk(t, speed=speed)
        sw = 0.5 * math.sin(t * 2 * math.pi * 1.4) * speed
        self.man.pose(t, hop=0.12 * speed, arms_fwd=(sw, -sw), look=(0.6, 0.2))


def fur(q):
    """props.Quad wolf, repainted as a light brown dog."""
    for o in q.root.children_recursive:
        if getattr(o, "active_material", None) is not None:
            n = o.active_material.name
            if n.startswith("wolf_d"):
                o.active_material = K.mat("fur_d")
            elif n.startswith("wolf"):
                o.active_material = K.mat("fur")


def alps(S, path=True):
    K.box("ground", (0, 20, -0.1), (200, 120, 0.2), "grass")
    if path:
        K.box("path", (0, 0, 0.0), (200, 1.6, 0.04), "sand")
    for k, (x, y, r, h) in enumerate(((-34, 70, 26, 40), (8, 85, 30, 52), (46, 72, 24, 36), (-8, 60, 16, 24),
                                      (28, 58, 14, 20))):
        K.cyl("mt%d" % k, (x, y, h / 2), r, h, "rock", r2=0.0, verts=7, smooth=False)
        K.cyl("sn%d" % k, (x, y, h * 0.84), r * 0.32, h * 0.32, "snow", r2=0.0, verts=7, smooth=False)
    for k in range(9):
        x = -16 + 4.2 * k
        y = 7 + 3.0 * (k % 3)
        K.cyl("pine%d" % k, (x, y, 2.0), 1.0 + 0.2 * (k % 2), 4.0, "pine", r2=0.0, verts=9)
        K.cyl("ptr%d" % k, (x, y, 0.2), 0.18, 0.4, "wood_d", verts=8)


def walk(S):
    alps(S)
    man = K.Bean("man", (0, 0.0, 0), body="red", hair="dark", rot=math.pi / 2)
    dog = PR.Quad("dog", "wolf", (1.9, -0.6, 0), rot=math.pi / 2, s=0.62)
    fur(dog)
    S.man, S.dogq = man, dog
    S.dog = Walkers(man, dog)
    S.anchors.update(man=(0, 0, 2.3), dog=(1.9, -0.6, 1.3))


# ---------------- small scene pieces ----------------
def house(name, loc):
    g = K.empty(name, loc)
    K.box(name + "_w", (0, 0, 1.8), (6.0, 4.0, 3.6), "cream", parent=g)
    K.poly_prism(name + "_roof", [(-3.4, 0), (3.4, 0), (0, 2.2)], 4.6, "brick", loc=(0, 2.3, 3.6),
                 rot=(math.pi / 2, 0, 0), parent=g)
    K.box(name + "_door", (1.2, -2.02, 1.1), (1.1, 0.06, 2.2), "wood_d", parent=g)
    K.box(name + "_win", (-1.4, -2.02, 2.1), (1.2, 0.06, 1.0), "glassb", parent=g)
    return g


def microscope(name, loc):
    g = K.empty(name, loc)
    K.box(name + "_base", (0, 0, 0.06), (0.9, 0.7, 0.12), "ink", parent=g)
    K.box(name + "_arm", (0, 0.25, 0.55), (0.18, 0.18, 0.9), "ink", parent=g)
    K.box(name + "_stage", (0, -0.05, 0.42), (0.6, 0.5, 0.05), "metal", parent=g)
    K.cyl_between(name + "_tube", (0, 0.2, 1.0), (0, -0.05, 0.62), 0.09, "white", parent=g)
    K.cyl_between(name + "_eye", (0, 0.2, 1.0), (0, 0.32, 1.2), 0.06, "ink", parent=g)
    return g


def strip(name, loc, kind, nx=10, ny=3, size=(4.4, 1.4)):
    """a short tape: hooks (stiff, yellow) or loops (soft, white) on a coloured backing."""
    g = K.empty(name, loc)
    K.box(name + "_bk", (0, 0, 0.06), (size[0], size[1], 0.12), "tape_h" if kind == "hook" else "tape_l", parent=g)
    s = 0.16
    for i in range(nx):
        for j in range(ny):
            x = -size[0] / 2 + size[0] * (i + 0.5) / nx
            y = -size[1] / 2 + size[1] * (j + 0.5) / ny
            if kind == "hook":
                hook(name + "_h%d_%d" % (i, j), (x, y, 0.12 + 0.8 * s), 0.8, "hookc", parent=g, s=s,
                     rot=(math.pi, 0, math.pi / 2))
            else:
                K.torus(name + "_l%d_%d" % (i, j), (x, y, 0.12 + 0.05), 0.11, 0.022, "loopc", parent=g,
                        rot=(math.pi / 2, 0, 0.6 * ((i + j) % 2)), seg=16, rseg=6)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- a heavy box held to the wall by a tape, no glue ----------------
    def b0(S):
        K.box("floor", (0, 0, -0.05), (30, 20, 0.1), "wood")
        K.box("wall", (0, 1.2, 2.5), (14, 0.3, 5.0), "cream")
        K.box("wstrip", (0, 1.03, 2.6), (1.8, 0.04, 0.5), "tape_l")
        S.box = K.empty("tbox", (0, 0, 0))
        K.box("tb", (0, 0, 0), (1.9, 0.9, 1.1), "red", parent=S.box, bevel=0.08)
        K.box("tbh", (0, 0, 0.72), (0.9, 0.12, 0.3), "ink", parent=S.box)
        K.box("tbs", (0, 0.47, 0.05), (1.8, 0.04, 0.5), "tape_h", parent=S.box)
        S.man = K.Bean("man", (-1.5, -0.4, 0), body="navy", hair="dark", rot=-0.7)
        S.anchors.update(box=(0, 0.4, 3.2), strip=(0, 1.0, 2.6))

    def a0(S, u, lt, t):
        f = K.ease(K.seg(t, T.l0(0), T.w(0, 6)))
        S.box.location = (0, K.mix(-0.6, 0.53, f), K.mix(1.4, 2.55, f))
        drop = K.seg(t, T.w(0, 6), T.w(0, 6) + 0.25)
        S.box.rotation_euler = (0.03 * math.sin(drop * 9) * (1 - drop), 0, 0)
        held = t < T.w(0, 6)
        S.man.pose(t, arms=(1.0, 1.0) if held else (0.2, 0.2), arms_fwd=(1.2, 1.2) if held else (0, 0),
                   brow=0.6 if t > T.l0(1) else 0.0, mouth=0.3 if t > T.l0(1) else 0.0, look=(0.7, 0.4))
        g = K.ease(K.seg(t, T.l0(1), T.l1(1)))
        K.cam_orbit((K.mix(-0.5, 0, g), 0.6, K.mix(2.0, 2.5, g)), K.mix(11.0, 6.5, g), K.mix(-38, -28, g), 8, 30)
    add(T.l0(0), b0, a0, "box", WARM)

    # ---------------- a walk in the mountains with the dog ----------------
    def b2(S):
        walk(S)

    def a2(S, u, lt, t):
        x = -2.5 + 1.1 * lt
        S.man.root.location.x = x
        S.dogq.root.location.x = x + 1.9
        S.dog.walk(t)
        K.cam_orbit((x + 0.9, 0, 2.4), 15.0 - 1.5 * u, -10, 7, 30)
    add(T.l0(2), b2, a2, "walk", ALPS)

    # ---------------- back home: burrs on his clothes and on the dog ----------------
    def b3(S):
        alps(S, path=False)
        house("house", (0, 4.0, 0))
        S.man = K.Bean("man", (-1.0, 0, 0), body="red", hair="dark", rot=0.2)
        S.dogq = PR.Quad("dog", "wolf", (1.4, -0.3, 0), rot=-0.6, s=0.62)
        fur(S.dogq)
        S.burrs = []
        for k, (p, par) in enumerate((((-0.25, -0.42, 0.55), S.man.hip), ((0.2, -0.40, 0.85), S.man.hip),
                                      ((0.36, -0.2, 0.4), S.man.hip), ((-0.32, -0.25, 1.05), S.man.hip),
                                      ((0.0, -0.45, 1.25), S.dogq.body), ((0.4, 0.1, 1.35), S.dogq.body),
                                      ((-0.38, 0.4, 1.2), S.dogq.body), ((0.0, 0.85, 1.25), S.dogq.body))):
            S.burrs.append(burr("br%d" % k, p, 0.09, parent=par, spines=10, seed=k))
        S.anchors.update(man=(-1.0, 0, 2.4))

    def a3(S, u, lt, t):
        for k, b in enumerate(S.burrs):
            tk = T.w(3, 3) + 0.12 * k
            b.scale = (K.back_out(K.seg(t, tk, tk + 0.3)),) * 3
        S.dogq.walk(t, speed=0.0, wag=0.6)
        S.man.pose(t, brow=0.8 if t > T.w(3, 3) else 0.0, mouth=0.4 if t > T.w(3, 3) else 0.0, look=(0.4, -0.6),
                   arms=(0.6, 0.6))
        K.cam_orbit((0.2, 0, 1.4), 11.0 - 1.5 * u, -6, 6, 30)
    add(T.l0(3), b3, a3, "home", WARM)

    # ---------------- under the microscope ----------------
    def b4(S):
        K.box("floor", (0, 0, -0.05), (30, 20, 0.1), "wood_d")
        K.box("desk", (0, 0, 0.85), (3.0, 1.6, 0.1), "wood")
        microscope("mic", (0.3, 0, 0.9))
        burr("specimen", (0.3, -0.05, 0.9 + 0.48), 0.07, spines=10)
        S.man = K.Bean("man", (-0.6, 0.9, 0.0), body="red", hair="dark", rot=math.pi * 0.8)
        S.anchors.update(mic=(0.3, -0.05, 1.4))

    def a4(S, u, lt, t):
        S.man.pose(t, lean=0.25, brow=0.4, look=(0.2, -0.8))
        g = K.ease(K.seg(u, 0.35, 1.0))
        K.cam_orbit((K.mix(0.0, 0.3, g), 0.0, K.mix(1.5, 1.38, g)), K.mix(7.0, 1.6, g), -18, K.mix(14, 24, g), 30)
    add(T.l0(4), b4, a4, "microscope", ROOM)

    # ---------------- what he saw: every spine ends in a tiny hook ----------------
    def b5(S):
        from mathutils import Vector
        S.big = K.empty("bigb", (0, 0, 0))
        K.sphere("core", (0, 0, 0), 2.0, "burr", parent=S.big, seg=32, rings=18)
        S.spk = []
        ga = math.pi * (3 - math.sqrt(5))
        n = 26
        for k in range(n):
            z = 1 - 2 * (k + 0.5) / n
            rr = math.sqrt(1 - z * z)
            d = Vector((rr * math.cos(ga * k), rr * math.sin(ga * k), z))
            if d.y > 0.55:           # spines pointing away from the camera stay hidden behind the ball
                continue
            stem = 1.6
            q = (-d).to_track_quat('Z', 'Y').to_euler()
            h = hook("sp%d" % k, tuple(d * (2.0 + stem - 0.3)), stem, "spine", parent=S.big, s=1.0,
                     rot=(q.x, q.y, q.z))
            S.spk.append(h)
        S.anchors.update(tip=(0, -2.2, 3.4))

    def a5(S, u, lt, t):
        S.big.rotation_euler = (0.25, 0, 0.15 * t)
        g = K.ease(K.seg(t, T.w(5, 2), T.w(5, 4)))
        K.cam_orbit((0, 0, K.mix(0.3, 1.2, g)), K.mix(13.0, 9.0, g), -10, 10, 30)
    add(T.l0(5), b5, a5, "spines", LAB)

    # ---------------- the hooks catch loops of thread and hair ----------------
    def b6(S):
        mech(S, "burr")

    def a6(S, u, lt, t):
        engage(S, K.seg(t, T.l0(6) + 0.1, T.w(6, 3)))
        K.cam_orbit((0, 0, 1.8), 16.0 - 1.5 * u, -14, 6, 30)
    add(T.l0(6), b6, a6, "catch", LAB)

    # ---------------- two tapes: thousands of hooks, thousands of loops ----------------
    def b7(S):
        K.box("floor", (0, 0, -0.05), (30, 20, 0.1), "wood_d")
        K.box("bench", (0, 0, 0.9), (5.6, 3.4, 0.12), "wood")
        S.sa = strip("sa", (0, 0.85, 0.96), "hook", nx=12, ny=4)
        S.sb = strip("sb", (0, -0.85, 0.96), "loop", nx=12, ny=4)
        S.man = K.Bean("man", (-1.6, 2.8, 0), body="red", hair="dark", rot=math.pi)
        S.anchors.update(sa=(0, 0.85, 1.3), sb=(0, -0.85, 1.3))

    def a7(S, u, lt, t):
        S.man.pose(t, arms=(0.9, 0.9), arms_fwd=(0.8, 0.8), brow=0.3, look=(0, -0.8))
        for k, s in enumerate((S.sa, S.sb)):
            tk = T.w(7, 1) + 0.3 * k
            s.scale = (K.back_out(K.seg(t, tk, tk + 0.4)),) * 3
        a = K.ease(K.seg(t, T.l0(8), T.w(8, 2)))
        b = K.ease(K.seg(t, T.l0(9), T.w(9, 2)))
        tx = K.mix(K.mix(0, 0.85, a), -0.85, b)
        d = K.mix(K.mix(10.5, 5.0, a), 5.0, b)
        K.cam_orbit((0, tx, 1.0), d, -8, K.mix(34, 24, a), 30)
    add(T.l0(7), b7, a7, "tapes", ROOM)

    # ---------------- press: hooks catch loops; pull: the hooks come free one after another ----------------
    def b10(S):
        mech(S, "tape")

    def a10(S, u, lt, t):
        if t < T.l0(11):
            engage(S, K.seg(t, T.w(10, 0), T.w(10, 3)))
        else:
            peel(S, t, T.w(11, 1), T.w(11, 5))
        K.cam_orbit((0, 0, 1.6), 13.5, -14 + 6 * u, 8, 30)
    add(T.l0(10), b10, a10, "press", MINT)

    # ---------------- astronauts: things stay put with no gravity ----------------
    def b12(S):
        K.box("panel", (0, 1.5, 2.2), (6.0, 0.3, 5.0), "concrete")
        for k, (x, z) in enumerate(((-1.8, 3.6), (0.0, 3.9), (1.8, 3.4), (-1.5, 1.3), (1.6, 1.0))):
            K.box("pt%d" % k, (x, 1.33, z), (0.7, 0.04, 0.3), "tape_l")
        S.items = [K.cyl("pen", (-1.8, 1.22, 3.6), 0.06, 0.9, "navy", rot=(0, math.pi / 2, 0)),
                   K.box("note", (0.0, 1.22, 3.9), (0.7, 0.16, 0.9), "yellow"),
                   K.cyl("cam", (1.8, 1.15, 3.4), 0.28, 0.3, "ink", rot=(math.pi / 2, 0, 0)),
                   K.box("tool", (-1.5, 1.24, 1.3), (0.9, 0.12, 0.22), "red"),
                   K.sphere("cup", (1.6, 1.15, 1.0), 0.3, "white")]
        S.earth = K.sphere("earth", (11.0, 30.0, 3.0), 7.0, "water", seg=40, rings=24)
        K.sphere("land", (8.5, 24.5, 5.0), 3.0, "grass", scale=(1.0, 0.5, 0.8))
        S.astro = K.Bean("astro", (0.2, -0.6, 1.0), body="white", hair="dark", rot=0.0)
        K.torus("collar", (0, 0, 1.25), 0.34, 0.08, "metal", parent=S.astro.hip)
        K.box("pack", (0, 0.5, 0.75), (0.7, 0.35, 0.9), "white", parent=S.astro.hip)
        S.loose = K.box("loose", (-0.9, -0.8, 2.6), (0.4, 0.2, 0.25), "orange")
        S.anchors.update(astro=(0.2, -0.6, 3.2))

    def a12(S, u, lt, t):
        S.astro.root.location.z = 1.0 + 0.2 * math.sin(t * 1.3)
        S.astro.root.rotation_euler = (0.08 * math.sin(t * 0.9), 0.06 * math.sin(t * 1.1), 0)
        S.astro.pose(t, arms=(1.0, 0.7), arms_fwd=(0.5, 0.2), blink=True, brow=0.3, mouth=0.2, look=(0.3, 0.2))
        S.loose.location = (-2.4 + 0.2 * lt, -0.8, 2.2 + 0.15 * math.sin(t * 1.7))
        S.loose.rotation_euler = (0.6 * lt, 0.4 * lt, 0.2 * lt)
        K.cam_orbit((0.2, 0.3, 2.4), 12.0 - 1.5 * u, -12 + 6 * u, 6, 30)
    add(T.l0(12), b12, a12, "space", SPACE)

    # ---------------- teaser: the map and its colours (FS-Q062) ----------------
    def bt(S):
        import ep_q062 as Q
        Q.board(S)
        S.reg_cols = Q.COL
        S.paint = Q.paint

    def at(S, u, lt, t):
        for k, o in enumerate(S.reg):
            # only the first regions get a colour: the number of colours needed is tomorrow's answer
            S.paint(o, S.reg_cols[k] if k < 3 and t >= T.w(13, 3) + 0.25 * k else "white")
        K.cam_orbit((0, 0, 0), 20.0 - 2.0 * u, 0, 62, 30)
    add(T.w(13, 3), bt, at, "teaser", BOARD)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_ = (255, 221, 51), (255, 255, 255), (120, 230, 120)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="لا غراء", x=0.5, y=0.12, size=115, bg=Y_)
    add(type="card", t0=T.w(0, 7), t1=T.l1(0) + 0.1, text="بقوة", x=0.5, y=0.21, size=105, bg=W_)
    add(type="emoji", t0=T.l0(1), t1=T.l1(1) + 0.1, code="2753", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(2, 1), t1=T.l1(2) + 0.1, text="المهندس السويسري", x=0.5, y=0.12, size=95, bg=W_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="في الجبال", x=0.5, y=0.21, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 5), t1=T.l1(3) + 0.1, text="علق بثيابه", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="بالمجهر", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="خطاطيف دقيقة", x=0.5, y=0.12, size=110, bg=Y_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="حلقات الخيوط والشعر", x=0.5, y=0.12, size=90, bg=W_)
    add(type="card", t0=T.w(7, 1), t1=T.l1(7) + 0.1, text="شريطين", x=0.5, y=0.12, size=115, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="آلاف الخطاطيف", x=0.5, y=0.12, size=105, bg=Y_)
    add(type="card", t0=T.w(9, 3), t1=T.l1(9) + 0.1, text="آلاف الحلقات", x=0.5, y=0.12, size=105, bg=W_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="تعلقت", x=0.5, y=0.12, size=115, bg=G_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="بالتتابع", x=0.5, y=0.12, size=115, bg=Y_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="رواد الفضاء", x=0.5, y=0.12, size=110, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 3), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.6, text="كم لونا", x=0.5, y=0.14, size=115, bg=W_)
    return O


def sfx(T):
    out = [("pop", T.w(0, 2)), ("thud", T.w(0, 6), -6), ("pop", T.l0(1)), ("whoosh", T.l0(2), -10),
           ("boing", T.w(3, 3), -8), ("ding", T.w(4, 2), -6), ("pop", T.w(5, 3)), ("pop", T.w(6, 1)),
           ("pop", T.w(7, 1)), ("pop", T.w(8, 3)), ("pop", T.w(9, 3)), ("thud", T.w(10, 3) - 0.1, -8),
           ("riser", T.l0(12) - 0.3, -12), ("ding", T.l0(13)), ("pop", T.w(13, 3))]
    if True:
        p0, p1 = T.w(11, 1), T.w(11, 5)
        for k, x in enumerate(XS):
            th = math.asin(min(1.0, REL / (XH - x)))
            # theta(t) = THMAX * ease(u): find u by bisection on the smoothstep used by kit3d.ease
            lo, hi = 0.0, 1.0
            for _ in range(40):
                mid = 0.5 * (lo + hi)
                e = mid * mid * (3 - 2 * mid)
                if THMAX * e < th:
                    lo = mid
                else:
                    hi = mid
            out.append(("tick", p0 + hi * (p1 - p0), -4))
    return out


def music_cues(T):
    return [(0.0, "Carefree.mp3", None, 0.0)]


def music_moves(T):
    """one track: lift when he sees the hooks; muffled under the ripping sound; lift into space."""
    return [("lift", T.l0(5), T.l1(5)), ("muffle", T.w(11, 1), T.l1(11)), ("lift", T.l0(12), T.l1(12))]
