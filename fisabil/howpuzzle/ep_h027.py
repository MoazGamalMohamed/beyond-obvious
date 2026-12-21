"""FS-H027 «كيف يفتح المفتاح القفل» — the pin tumbler lock.

A plug (cylinder) turns inside a fixed housing. Five pin stacks sit in drilled holes: a key pin (bottom, in the
plug) and a driver pin (top) pushed down by a spring. With no key, the driver pins cross the gap between plug and
housing (the shear line), so the plug cannot turn. The right key's cuts lift each key pin so its top lands exactly
on the shear line: every split lines up and the plug turns. A wrong key leaves at least one pin across the line.
The ancient Egyptian wooden lock (~4000 years ago) used the same idea: wooden pins dropped into a bolt and a
wooden key with pegs lifted them out.

Cut-away side view: x along the key, z up, camera on -y. Shear line at z = SH.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["مسامير", "الصحيح", "أسطوانة", "الغلاف", "النوابض", "قطعتان", "تعبر", "تدور", "ترتفع",
             "الفاصل", "يفتح", "الخاطئ", "المصريون", "الخشب", "صيد"]

SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.35}
SAND = {"bg": "grad:ffe9b8:f4c27a", "clouds": False, "vignette": 0.25}
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

PX = [-1.6, -0.8, 0.0, 0.8, 1.6]            # pin x positions
KL = [0.55, 0.95, 0.40, 0.80, 0.65]         # key pin lengths
DL = 0.75                                    # driver pin length
SH = 1.0                                     # shear line (top of the plug)
REST = -0.30                                 # key-pin bottom with no key (chamber floor in the plug)
TOPZ = 3.1                                   # spring chamber ceiling
PR_ = 0.20                                   # pin radius
GOOD = [SH - k for k in KL]                  # key cut height under each pin
BAD = [GOOD[0], GOOD[1], GOOD[2] - 0.32, GOOD[3], GOOD[4]]
KEY_IN = 0.0                                 # key x offset when fully in


def key_profile(cuts):
    """top edge of the key blade (key frame, x along the blade), V-shaped cuts under each pin."""
    pts = [(-2.6, -0.55), (-2.35, 0.10)]
    for x, c in zip(PX, cuts):
        pts += [(x - 0.30, c + 0.18), (x - 0.10, c), (x + 0.10, c), (x + 0.30, c + 0.18)]
    pts += [(2.25, 0.10), (2.55, -0.25), (2.55, -0.55)]
    return pts


def edge_z(pts, x):
    if x <= pts[1][0] or x >= pts[-2][0]:
        return -9.0
    for (x0, z0), (x1, z1) in zip(pts[1:-2], pts[2:-1]):
        if x0 <= x <= x1:
            return z0 + (z1 - z0) * (x - x0) / max(x1 - x0, 1e-6)
    return -9.0


def make_key(name, cuts, col="gold"):
    g = K.empty(name)
    top = key_profile(cuts)
    outline = [(-2.6, -0.62)] + top[1:-1] + [(2.55, -0.62)]
    K.poly_prism(name + "_blade", outline, 0.16, col, parent=g)
    K.cyl(name + "_bow", (-3.7, 0, -0.2), 1.0, 0.18, col, rot=(math.pi / 2, 0, 0), parent=g, verts=36)
    K.cyl(name + "_hole", (-3.9, -0.1, -0.2), 0.3, 0.06, "ink", rot=(math.pi / 2, 0, 0), parent=g, verts=20)
    return g, top


def spring(name, z0, z1, parent=None):
    g = K.empty(name, (0, 0, z0), parent=parent)
    coils = [K.torus(name + "_c%d" % k, (0, 0, 0.11 * k + 0.06), 0.15, 0.035, "pink", parent=g, seg=14, rseg=6)
             for k in range(8)]
    K.join(coils, name + "_coil")
    return g


def lock(S, key_cuts=None, glass=False):
    """housing (back plate + front cut face), plug, 5 pin stacks with springs, optional key."""
    K.box("house", (0, 0.45, 1.0), (5.6, 0.5, 5.0), "metal")
    S.plug = K.empty("plug", (0, 0, 0))
    K.box("plug_face", (0, 0.12, 0.0), (5.0, 0.3, 2.0), "gold", parent=S.plug)
    K.box("keyway", (0, -0.06, -0.15), (5.1, 0.1, 1.2), "ink", parent=S.plug)
    S.holes = []
    for k, x in enumerate(PX):
        K.box("ch%d" % k, (x, 0.05, 1.95), (2 * PR_ + 0.06, 0.12, 2.3), "ink")
        K.box("chp%d" % k, (x, -0.04, 0.4), (2 * PR_ + 0.06, 0.12, 1.2), "ink", parent=S.plug)
    S.shear = K.box("shear", (0, -0.42, SH), (5.6, 0.05, 0.05), "red")
    S.kp, S.dp, S.sp = [], [], []
    for k, x in enumerate(PX):
        S.kp.append(K.cyl("kp%d" % k, (x, -0.3, 0), PR_, KL[k], "orange", verts=16))
        S.dp.append(K.cyl("dp%d" % k, (x, -0.3, 0), PR_, DL, "blue", verts=16))
        S.sp.append(spring("sp%d" % k, 0, 1))
        S.sp[-1].location = (x, -0.3, 0)
    S.key = None
    if key_cuts is not None:
        S.key, S.prof = make_key("key", key_cuts)
        S.key.location = (-8.0, -0.06, -0.15)
    set_pins(S, [REST] * 5)


def set_pins(S, bottoms):
    for k, x in enumerate(PX):
        b = bottoms[k]
        S.kp[k].location = (x, -0.3, b + KL[k] / 2)
        dtop = b + KL[k] + DL
        S.dp[k].location = (x, -0.3, b + KL[k] + DL / 2)
        S.sp[k].location = (x, -0.3, dtop)
        S.sp[k].scale = (1, 1, max(0.2, (TOPZ - dtop) / 0.95))


def ride(S, kx):
    """pins resting on the key blade whose origin is at x = kx; returns bottoms."""
    out = []
    for x in PX:
        z = edge_z(S.prof, x - kx) - 0.15
        out.append(max(REST, z))
    return out


def door(S):
    """wooden door with a brass lock face; the bolt slides out of the frame when the key turns."""
    S.door = K.empty("door", (-1.8, 0, 0))
    K.box("door_p", (1.8, 0, 3.0), (3.6, 0.25, 6.0), "wood", parent=S.door, bevel=0.03)
    for k, z in enumerate((1.4, 4.4)):
        K.box("door_pan%d" % k, (1.8, -0.14, z), (2.6, 0.04, 2.2), "wood_d", parent=S.door)
    K.cyl("door_lock", (3.1, -0.16, 3.0), 0.32, 0.08, "gold", rot=(math.pi / 2, 0, 0), parent=S.door, verts=28)
    S.dkey = K.empty("dkey", (3.1, -0.22, 3.0), parent=S.door)
    K.box("dkey_b", (0, -0.25, 0), (0.08, 0.5, 0.3), "gold", parent=S.dkey)
    K.cyl("dkey_bow", (0, -0.62, 0), 0.32, 0.08, "gold", rot=(0, math.pi / 2, 0), parent=S.dkey, verts=24)
    S.bolt = K.box("bolt", (3.7, 0.0, 3.0), (0.6, 0.18, 0.22), "metal", parent=S.door)
    K.box("frame_r", (2.0, 0.1, 3.0), (0.5, 0.5, 6.4), "wood_d")
    K.box("frame_l", (-2.0, 0.1, 3.0), (0.5, 0.5, 6.4), "wood_d")
    K.box("frame_t", (0, 0.1, 6.3), (4.5, 0.5, 0.4), "wood_d")
    K.box("wall", (0, 0.5, 3.2), (14, 0.3, 7.0), "cream")
    K.box("floor", (0, -3, -0.1), (14, 8, 0.2), "wood_d")


def egypt_lock(S):
    """ancient Egyptian wooden pin lock: bolt with 3 holes, 3 pins dropping in from the staple, key with 3 pegs."""
    S.bolt = K.empty("ebolt", (0, 0, 0))
    K.box("ebolt_b", (0, 0, 0), (6.0, 0.8, 0.7), "wood", parent=S.bolt)
    for k, x in enumerate((-0.6, 0.0, 0.6)):
        K.box("ebolt_h%d" % k, (x, -0.41, 0.15), (0.26, 0.04, 0.4), "ink", parent=S.bolt)
    K.box("staple", (0, 0, 1.25), (2.2, 1.0, 1.2), "wood_d")
    S.epins = [K.box("epin%d" % k, (x, -0.58, 0.6), (0.22, 0.1, 0.9), "cream") for k, x in
               enumerate((-0.6, 0.0, 0.6))]
    S.ekey = K.empty("ekey", (0, 0, 0))
    K.box("ekey_b", (-2.6, -0.66, 0.0), (5.0, 0.1, 0.22), "sand", parent=S.ekey)
    for k, x in enumerate((-0.6, 0.0, 0.6)):
        K.box("ekey_p%d" % k, (x, -0.66, 0.25), (0.18, 0.1, 0.35), "sand", parent=S.ekey)
    K.box("edoor", (0, 0.8, 0.5), (9.0, 0.6, 6.0), "stone")


def fishing(S, loc=(0, 0, 0)):
    """teaser of FS-Q027: three people in one boat, three fish (grandfather, father, son)."""
    K.box("lake", (0, 0, -0.3), (80, 80, 0.6), "water")
    b = PR.boat("fboat", loc, rot=math.pi / 2, s=1.1)
    S.fam = [K.Bean("gp", (loc[0] - 1.6, loc[1], 0.45), body="purple", h=1.1, beard=True, rot=0.0),
             K.Bean("fa", (loc[0], loc[1], 0.45), body="blue", h=1.0, hat="cap", rot=0.0),
             K.Bean("so", (loc[0] + 1.5, loc[1], 0.45), body="orange", h=0.75, rot=0.0)]
    S.fish = []
    for k, x in enumerate((-1.6, 0.0, 1.5)):
        K.cyl_between("rod%d" % k, (loc[0] + x + 0.3, -0.5, 1.1), (loc[0] + x + 0.85, -0.9, 2.9), 0.03, "wood_d")
        K.cyl_between("line%d" % k, (loc[0] + x + 0.85, -0.9, 2.9), (loc[0] + x + 0.85, -0.9, 2.2), 0.008, "ink")
        f = K.empty("fish%d" % k, (loc[0] + x + 0.85, -0.9, 1.8))
        K.sphere("fish%d_b" % k, (0, 0, 0), 0.3, "teal", parent=f, scale=(0.55, 0.4, 1.2), seg=16, rings=10)
        K.cyl("fish%d_t" % k, (0, 0, -0.42), 0.2, 0.22, "teal", parent=f, r2=0.01, verts=12, rot=(math.pi, 0, 0))
        K.sphere("fish%d_e" % k, (0.1, -0.12, 0.2), 0.05, "ink", parent=f, seg=8, rings=6)
        S.fish.append(f)
    for c in b.root.children:
        if c.name.endswith("_rim"):
            c.hide_render = True
    return b


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: a door lock, the key comes in, we dive into the keyhole ----------------
    def bh(S):
        door(S)
        S.anchors.update(pins=(1.3, 0, 3.6), lockface=(1.3, 0, 3.4))

    def ah(S, u, lt, t):
        fk = K.ease(K.seg(t, 0.3, T.l1(0)))
        S.dkey.location = (3.1, -0.22 - 1.6 * (1 - fk), 3.0)
        S.dkey.rotation_euler = (0, 0, 0)
        f = K.ease_in(K.seg(t, T.l0(1), T.l1(1)))
        K.cam_orbit(K.mix((0.4, 0, 3.0), (1.3, 0, 3.0), f), K.mix(14.0 - 1.5 * K.seg(t, 0, T.l0(1)), 2.4, f), K.mix(-30, -6, f), K.mix(6, 2, f), 28)
    add(0.0, bh, ah, "door_in", WARM)

    # ---------------- explanation: the cut-away lock ----------------
    def b0(S):
        lock(S)
        S.anchors.update(pins=(0, 0, 3.4), plug=(-1.8, 0, -1.3), house=(2.4, 0, 3.6), spr=(1.6, 0, 3.4),
                         shear=(2.6, 0, SH + 0.3))

    def a0(S, u, lt, t):
        jig = 0.04 * math.sin(7 * t) if t < T.l0(2) else 0.0
        set_pins(S, [REST + jig * (k % 2) for k in range(5)])
        # pulse the two pieces of each pin on line 5
        on5 = T.w(5, 2) <= t < T.l1(5)
        for k in range(5):
            s = 1.0 + (0.12 * abs(math.sin(5 * t)) if on5 else 0.0)
            S.kp[k].scale = (s, s, 1)
            S.dp[k].scale = (s, s, 1)
        K.hide(S.shear, t < T.l0(6))
        sh = 0.06 * math.sin(30 * t) * K.seg(t, T.l0(7), T.l0(7) + 0.3) * (1 - K.seg(t, T.l1(7) - 0.4, T.l1(7)))
        S.plug.rotation_euler = (sh, 0, 0)
        # a different view for each idea: whole lock, springs, one pin's two parts, the shear line
        views = [(T.l0(2), dict(target=(0, 0, 1.6), dist=12.5, yaw=-20, pitch=6, lens=28)),
                 (T.l0(4), dict(target=(0.8, 0, 2.6), dist=8.0, yaw=-12, pitch=8, lens=28)),
                 (T.l0(5), dict(target=(0.0, 0, 1.2), dist=5.2, yaw=-26, pitch=4, lens=28)),
                 (T.l0(6), dict(target=(0.4, 0, SH), dist=7.0, yaw=-8, pitch=2, lens=28)),
                 (T.l0(7), dict(target=(0, 0, 1.4), dist=11.0, yaw=-4, pitch=3, lens=28))]
        cur = views[0][1]
        for k in range(1, len(views)):
            if t >= views[k][0]:
                f = K.ease(K.seg(t, views[k][0], views[k][0] + 0.9))
                a, b = views[k - 1][1], views[k][1]
                cur = dict(target=K.mix(a["target"], b["target"], f), dist=K.mix(a["dist"], b["dist"], f),
                           yaw=K.mix(a["yaw"], b["yaw"], f), pitch=K.mix(a["pitch"], b["pitch"], f), lens=28)
        K.cam_orbit(cur["target"], cur["dist"], cur["yaw"] + 3 * u, cur["pitch"], 28)
    add(T.l0(2), b0, a0, "lock", SOFT)

    # ---------------- the right key goes in ----------------
    def b1(S):
        lock(S, GOOD)
        S.anchors.update(key=(-2.0, 0, -1.4), shear=(2.6, 0, SH + 0.3))

    def a1(S, u, lt, t):
        f = K.ease(K.seg(t, T.l0(8) + 0.3, T.l1(9)))
        kx = -8.0 + (8.0 - KEY_IN) * f
        S.key.location.x = kx
        set_pins(S, ride(S, kx))
        aligned = f > 0.999
        S.shear.data.materials[0] = K.mat("green" if aligned else "red")
        K.hide(S.shear, False)
        K.cam_orbit((-0.6, 0, 1.8), 12.0, -8 + 6 * u, 3, 28)
    add(T.l0(8), b1, a1, "key", SOFT)

    # ---------------- turn: the door opens ----------------
    def b2(S):
        door(S)
        S.anchors.update(door=(1.3, 0, 4.0))

    def a2(S, u, lt, t):
        ft = K.ease(K.seg(lt, 0.2, 1.0))
        S.dkey.rotation_euler = (0, ft * math.pi / 2, 0)
        S.bolt.location.x = 3.7 - 0.5 * ft
        fo = K.ease(K.seg(lt, 1.1, 2.4))
        S.door.rotation_euler = (0, 0, -1.2 * fo)
        K.cam_orbit((0.4, 0, 3.0), 13.0, -18 + 6 * u, 6, 28)
    add(T.l0(11), b2, a2, "door", WARM)

    # ---------------- the wrong key ----------------
    def b3(S):
        lock(S, BAD)
        S.key.location.x = KEY_IN
        S.anchors.update(bad=(PX[2], 0, SH + 0.9), shear=(2.6, 0, SH + 0.3))

    def a3(S, u, lt, t):
        set_pins(S, ride(S, KEY_IN))
        S.shear.data.materials[0] = K.mat("red")
        sh = 0.07 * math.sin(30 * t) * K.seg(lt, 1.0, 1.3)
        S.plug.rotation_euler = (sh, 0, 0)
        S.key.rotation_euler = (sh, 0, 0)
        S.dp[2].data.materials[0] = K.mat("red")
        K.cam_orbit((0.2, 0, 1.8), 11.0, -10 + 6 * u, 4, 28)
    add(T.l0(12), b3, a3, "wrong", DARK)

    # ---------------- the ancient Egyptian wooden lock ----------------
    def b4(S):
        egypt_lock(S)
        S.anchors.update(wood=(0, 0, 2.6))

    def a4(S, u, lt, t):
        fk = K.ease(K.seg(lt, 0.3, 1.2))
        S.ekey.location = (2.6 * fk, 0, -0.1)
        fl = K.ease(K.seg(lt, 1.4, 2.0))
        for p in S.epins:
            p.location.z = 0.6 + 0.6 * fl
        fb = K.ease(K.seg(lt, 2.2, 3.2))
        S.bolt.location.x = -2.2 * fb
        S.ekey.location.x += -2.2 * fb
        K.cam_orbit((-0.4, 0, 0.7), 9.0, -18 + 6 * u, 10, 28)
    add(T.l0(13), b4, a4, "egypt", SAND)

    # ---------------- teaser: grandfather, father and son fishing ----------------
    def bt(S):
        S.bt = fishing(S)
        S.anchors.update(boat=(0, 0, 2.6))

    def at(S, u, lt, t):
        for k, b in enumerate(S.fam):
            b.pose(t, arms=(0.9, 0.3), look=(0.4, 0.3))
        for k, f in enumerate(S.fish):
            f.location.z = 1.8 + 0.08 * math.sin(6 * t + k)
        K.cam_orbit((0.2, 0, 1.3), 11.0, -12 + 8 * u, 10, 28)
    add(T.w(14, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="مسامير صغيرة", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="المفتاح الصحيح؟", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="أسطوانة", anchor="plug", dy=60, size=105, bg=Y_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="غلاف القفل", anchor="house", dy=-40, size=95, bg=W_)
    add(type="card", t0=T.w(4, 4), t1=T.l1(4) + 0.1, text="النوابض", anchor="spr", dy=-60, size=105, bg=R)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="جزءان", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(6, 3), t1=T.l1(7) + 0.1, text="تمنع الأسطوانة", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="أسنان المفتاح", anchor="key", dy=60, size=95, bg=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="الفاصل على الحد", x=0.5, y=0.13, size=95, bg=G_)
    add(type="emoji", t0=T.w(10, 4), t1=T.l1(10) + 0.1, code="2705", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="يفتح الباب", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="المفتاح الخاطئ", x=0.5, y=0.13, size=100, bg=R)
    add(type="emoji", t0=T.w(12, 4), t1=T.l1(12) + 0.1, code="274c", anchor="bad", dy=-40, size=120)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="أقفال الخشب", anchor="wood", dy=-40, size=100, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: الآباء والأبناء", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("tick", 0.1), ("tick", 0.5), ("pop", T.w(1, 3)), ("pop", T.w(2, 2)), ("clang", T.w(3, 2), -8),
            ("boing", T.w(4, 4), -8), ("pop", T.w(5, 2)), ("groan", T.w(6, 3), -10), ("clang", T.l0(7), -8),
            ("whoosh", T.l0(8) + 0.3, -8), ("tick", T.l0(9)), ("tick", T.l0(9) + 0.4), ("ding", T.w(10, 4)),
            ("clang", T.l0(11) + 0.4, -6), ("whoosh", T.l0(11) + 1.1, -8), ("groan", T.w(12, 4), -10),
            ("pop", T.w(13, 2)), ("ding", T.l0(14)), ("splash", T.w(14, 4), -8)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the pins block the plug; a cut before the key goes in; lift when the door opens."""
    return [("muffle", T.l0(6), T.l1(7)), ("cut", T.l1(7), T.l0(8)), ("lift", T.l0(11), T.l1(11))]
