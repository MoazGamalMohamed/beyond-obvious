"""FS-Q007 «لغز الأبواب الثلاثة» (the Monty Hall puzzle): three doors, a car behind one, goats behind two.

You pick door 1, the host (who knows where the car is) opens door 3 on a goat. Stay or switch?
Answer: switch. Your first pick holds 1/3; the other two doors hold 2/3, and the host's forced goat-door moves the
whole 2/3 onto the one closed door left. Shown with three gold "chance" orbs over the doors (one third each),
then the 100-door version, then a simulation tally (switchers win about 2/3 of the time).

Doors read right-to-left for an Arabic viewer: door 1 is on the right (x=+4), door 2 centre, door 3 left (x=-4).
The car is behind door 2 (so switching wins in our story).
"""
import math
import random

try:
    import kit3d as K
    import props as PR  # noqa: F401  (registers glassb, water, ... materials)
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثلاثة", "سياره", "عنزتان", "الأول", "الثالث", "عنزه", "يعرف", "تبقى", "تنتقل", "متساويه", "انتقل",
             "تتضاعف", "الثلث", "والثلثان", "العنزه", "المغلق", "مئة", "ستنتقل", "بالحاسوب", "ثلثي", "حبال",
             "البوابة", "الذهبية"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
STAGE = {"bg": "grad:2a1458:7a2a8a", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SEA = {"bg": "grad:9fd8ff:ffd2a0", "clouds": True, "sun": (0.5, -0.6, 0.5)}

DX = {1: 4.0, 2: 0.0, 3: -4.0}          # door centres (x); y = 0 is the wall's mid-plane
DW, DH = 2.4, 4.0                       # door opening
PRIZE = {1: "goat", 2: "car", 3: "goat"}
COLS = {1: "teal", 2: "pink", 3: "orange"}
ORB_Z = 5.2


# ============================ props ============================
def goat(name, loc, rot=0.0, s=1.0):
    """A small cartoon goat facing -y: white body, grey legs, horns, beard."""
    root = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    K.sphere(name + "_bd", (0, 0.1, 1.05), 1.0, "white", parent=root, scale=(0.5, 0.85, 0.5), seg=20, rings=12)
    for k, (x, y) in enumerate(((-0.25, -0.5), (0.25, -0.5), (-0.25, 0.65), (0.25, 0.65))):
        K.cyl(name + "_lg%d" % k, (x, y, 0.38), 0.09, 0.76, "grey", parent=root)
    hd = K.empty(name + "_hd", (0, -0.85, 1.55), root)
    K.sphere(name + "_sk", (0, -0.1, 0), 0.3, "white", parent=hd, scale=(0.9, 1.3, 0.95))
    K.sphere(name + "_nz", (0, -0.45, -0.08), 0.16, "pink", parent=hd, scale=(1, 0.8, 0.8))
    K.sphere(name + "_br", (0, -0.25, -0.35), 0.1, "white", parent=hd, scale=(0.8, 0.8, 1.6))
    for sd in (-1, 1):
        K.sphere(name + "_e%d" % sd, (0.17 * sd, -0.3, 0.1), 0.07, "black", parent=hd)
        K.cyl_between(name + "_hn%d" % sd, (0.12 * sd, 0.0, 0.2), (0.2 * sd, 0.3, 0.55), 0.06, "dark", parent=hd, r2=0.02)
        K.sphere(name + "_ea%d" % sd, (0.33 * sd, 0.0, 0.05), 0.08, "white", parent=hd, scale=(2.0, 0.6, 0.8))
    K.sphere(name + "_tl", (0, 0.95, 1.3), 0.1, "white", parent=root)
    return root, hd


def car(name, loc, col="red", s=1.0, rot=0.0):
    root = K.empty(name, loc, rot=(0, 0, rot), scale=s)
    K.box(name + "_b", (0, 0, 0.8), (1.9, 4.2, 0.9), col, parent=root, bevel=0.2)
    K.box(name + "_t", (0, 0.3, 1.55), (1.7, 2.2, 0.75), "glassb", parent=root, bevel=0.15)
    for sd in (-1, 1):
        K.sphere(name + "_l%d" % sd, (0.6 * sd, -2.08, 0.9), 0.2, "yellow", parent=root, scale=(1, 0.4, 0.8))
    for x in (-0.9, 0.9):
        for y in (-1.3, 1.3):
            K.cyl(name + "_w%s%s" % (x, y), (x, y, 0.4), 0.4, 0.3, "dark", parent=root, rot=(0, math.pi / 2, 0))
    return root


def stage(S, n_open=()):
    """The wall with three door openings, a booth behind each, the prizes, door panels on hinges, two Beans."""
    K.box("floor", (0, 0, -0.5), (80, 80, 1), "navy")
    K.cyl("disc", (0, -4.0, 0.01), 9.0, 0.02, "purple", verts=48)
    # one wall solid with three notches (counter-clockwise outline in x,z)
    hw, top = 7.0, 6.2
    pts = [(-hw, 0.0)]
    for d in (3, 2, 1):
        x = DX[d]
        pts += [(x - DW / 2, 0.0), (x - DW / 2, DH), (x + DW / 2, DH), (x + DW / 2, 0.0)]
    pts += [(hw, 0.0), (hw, top), (-hw, top)]
    K.poly_prism("wall", pts, 0.4, "purple")
    K.box("trim", (0, -0.25, top + 0.15), (2 * hw + 0.4, 0.5, 0.3), "gold")
    # booths behind the doors (seen only through the openings)
    K.box("back", (0, 5.6, 3.0), (2 * hw, 0.3, 6.0), "dark")
    for x in (-2.0, 2.0):
        K.box("sep%d" % int(x), (x, 2.9, 3.0), (0.2, 5.0, 6.0), "dark")
    K.box("booth_fl", (0, 2.9, 0.02), (2 * hw - 0.2, 5.0, 0.04), "grey")
    S.prize = {}
    for d in (1, 2, 3):
        if PRIZE[d] == "car":
            S.prize[d] = car("car", (DX[d], 2.9, 0.04), "red", s=0.8)
        else:
            S.prize[d] = goat("goat%d" % d, (DX[d], 2.4, 0.04), rot=0.25 * (1 if d == 1 else -1))[0]
    # door panels: pivot on the right-hand hinge (seen from the front), swing toward the viewer
    S.hinge = {}
    for d in (1, 2, 3):
        hx = DX[d] + DW / 2 - 0.03
        hg = K.empty("hinge%d" % d, (hx, -0.12, 0.0))
        K.box("door%d" % d, (-(DW - 0.06) / 2, 0, DH / 2), (DW - 0.06, 0.12, DH - 0.04), COLS[d], parent=hg, bevel=0.03)
        K.sphere("knob%d" % d, (-(DW - 0.35), -0.12, DH / 2), 0.11, "gold", parent=hg)
        K.box("star%d" % d, (-(DW - 0.06) / 2, -0.07, DH * 0.72), (0.9, 0.04, 0.9), "white", parent=hg,
              rot=(0, math.pi / 4, 0))
        S.hinge[d] = hg
        S.anchors["d%d" % d] = (DX[d], -0.3, DH + 0.9)
        S.anchors["m%d" % d] = (DX[d], -0.3, DH * 0.55)
    # the chance orbs (one third each)
    S.orb = {d: K.sphere("orb%d" % d, (DX[d], -0.8, ORB_Z), 0.42, "gold", seg=20, rings=12) for d in (1, 2, 3)}
    for o in S.orb.values():
        K.hide(o)
    S.ring = K.cyl("ring", (DX[1], -1.8, 0.03), 1.7, 0.03, "yellow", verts=40)
    K.hide(S.ring)
    S.player = K.Bean("player", (6.4, -3.2, 0), body="blue", h=1.2, hair="black", rot=math.pi * 0.78)
    S.host = K.Bean("host", (-6.4, -3.2, 0), body="red", h=1.3, hat="tophat", rot=-math.pi * 0.78)
    S.anchors.update(player=S.player.root, host=S.host.root, hosthead=S.host.head)


def door(S, d, u):
    """open fraction u (0 closed .. 1 wide open toward the viewer)."""
    S.hinge[d].rotation_euler = (0, 0, 1.85 * K.ease(K.clamp(u)))


def orb_at(S, d, pos, s=1.0):
    o = S.orb[d]
    K.hide(o, s < 0.03)
    o.location = pos
    o.scale = (max(0.02, s),) * 3


def walk(B, p0, p1, u, t, face0, face1):
    u = K.clamp(u)
    B.root.location = (p0[0] + (p1[0] - p0[0]) * K.ease(u), p0[1] + (p1[1] - p0[1]) * K.ease(u), 0)
    B.root.rotation_euler.z = face0 + (face1 - face0) * K.ease(u)
    moving = 0.0 < u < 1.0
    B.pose(t, hop=0.08 if moving else 0.0, arms_fwd=((0.4 * math.sin(t * 9), -0.4 * math.sin(t * 9)) if moving else (0, 0)))


# ============================ the 100 doors ============================
NX, NY, PX, PY = 10, 10, 1.05, 1.6
PICK, KEEP = 23, 67


def outline(name, loc, m):
    """a thick picture-frame around one small door, in front of it (one solid)."""
    w, h, b = 1.1, 1.58, 0.24
    root = K.empty(name, loc)
    bars = [K.box(name + "_t", (0, 0, h / 2), (w + b, 0.08, b), m, parent=root),
            K.box(name + "_b", (0, 0, -h / 2), (w + b, 0.08, b), m, parent=root),
            K.box(name + "_l", (-w / 2, 0, 0), (b, 0.08, h - b), m, parent=root),
            K.box(name + "_r", (w / 2, 0, 0), (b, 0.08, h - b), m, parent=root)]
    K.join(bars, name + "_f")
    return root


def hundred(S):
    K.box("floor", (0, 0, -0.5), (80, 80, 1), "navy")
    wW, wH = NX * PX + 0.8, NY * PY + 0.8
    K.box("hwall", (0, 0.3, wH / 2), (wW, 0.4, wH), "dark")
    S.cells = []
    for k in range(NX * NY):
        i, j = k % NX, k // NX
        x = (NX - 1) / 2 * PX - i * PX                # numbered right-to-left
        z = 0.4 + (NY - 1 - j) * PY + PY / 2
        hg = K.empty("hg%d" % k, (x + 0.42, -0.02, z - 0.65))
        K.box("hd%d" % k, (-0.42, 0, 0.65), (0.84, 0.08, 1.3), ("teal", "pink", "orange", "lime")[(i + j) % 4], parent=hg)
        S.cells.append(hg)
    xy = lambda k: ((NX - 1) / 2 * PX - (k % NX) * PX, 0.4 + (NY - 1 - k // NX) * PY + PY / 2)
    px, pz = xy(PICK)
    kx, kz = xy(KEEP)
    S.pick = outline("pickf", (px, -0.14, pz), "yellow")
    S.keep = outline("keepf", (kx, -0.14, kz), "lime")
    K.hide(S.keep)
    S.anchors.update(pick=(px, -0.2, pz + 1.0), keep=(kx, -0.2, kz + 1.0), wall=(0, 0, NY * PY + 1.6))
    rnd = random.Random(7)
    S.order = [k for k in range(NX * NY) if k not in (PICK, KEEP)]
    rnd.shuffle(S.order)


# ============================ the tally ============================
def tally(S):
    K.box("floor", (0, 0, -0.5), (80, 80, 1), "navy")
    K.box("screen", (0, 0.6, 5.0), (12.0, 0.4, 10.0), "dark", bevel=0.2)
    K.box("panel", (0, 0.35, 5.0), (11.0, 0.1, 9.0), "navy")
    K.box("base", (0, 0.2, 0.15), (13.0, 1.6, 0.3), "grey")
    S.bars = {}
    for nm, x, col in (("sw", -2.4, "green"), ("st", 2.4, "red")):
        S.bars[nm] = K.box("bar_" + nm, (x, 0.0, 1.0), (2.6, 0.5, 1.0), col)
    S.anchors.update(sw=(-2.4, -0.4, 1.2), st=(2.4, -0.4, 1.2), top=(0, 0, 9.0))


def set_bar(b, h):
    h = max(0.02, h)
    b.scale.z = h
    b.location.z = 0.6 + h / 2


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        stage(S)

    t_open3 = T.w(2, 2)          # the host opens door 3 in the story
    t_jump = T.w(6, 2)           # the player switches to door 2

    def story(S, t):
        """state of the doors and the two Beans in the story part (lines 0-6)."""
        door(S, 3, K.seg(t, t_open3, t_open3 + 0.7))
        door(S, 1, 0); door(S, 2, 0)
        # the host walks to door 3, opens it, then steps back
        if t < t_open3 + 0.9:
            walk(S.host, (-6.4, -3.2), (-4.6, -1.6), K.seg(t, T.l0(2), t_open3), t, -math.pi * 0.78, -math.pi * 0.95)
        else:
            walk(S.host, (-4.6, -1.6), (-6.4, -3.2), K.seg(t, t_open3 + 0.9, t_open3 + 1.8), t, -math.pi * 0.95, -math.pi * 0.78)
        if T.w(2, 7) <= t < T.l1(2):
            S.host.pose(t, brow=0.6, mouth=0.4, arms=(0.25, 1.2))
        # the player: points at door 1, thinks, then switches to door 2
        if t < t_jump:
            walk(S.player, (6.4, -3.2), (5.2, -2.4), K.seg(t, T.w(1, 0), T.w(1, 2)), t, math.pi * 0.78, math.pi * 0.9)
            if T.w(1, 2) <= t < T.l1(1) + 0.3:
                S.player.pose(t, arms=(0.25, 1.5), brow=0.5)
            if T.l0(3) <= t < T.l1(5):
                S.player.pose(t, brow=-0.6, look=(math.sin(t * 2.5), 0), arms=(0.25, 0.9))
        else:
            walk(S.player, (5.2, -2.4), (2.3, -2.6), K.seg(t, t_jump, t_jump + 0.8), t, math.pi * 0.9, math.pi * 1.0)
            if t > t_jump + 0.8:
                S.player.pose(t, hop=0.25, arms=(1.8, 1.8), brow=1.0, mouth=0.7)
        # the yellow choice ring: on door 1, then on door 2
        K.hide(S.ring, t < T.w(1, 2))
        x = DX[1] + (DX[2] - DX[1]) * K.ease(K.seg(t, t_jump, t_jump + 0.6))
        S.ring.location = (x, -1.8, 0.03)

    def a0(S, u, lt, t):
        K.cam_path(u, P((0, -1, 2.8), 26, -16, 12, 28), P((0, -1, 2.8), 23, -5, 9, 28))
        story(S, t)
    add(0.0, b, a0, "hook", STAGE)

    def a1(S, u, lt, t):
        K.cam_path(u, P((3.5, -1.5, 2.4), 16, 18, 8, 28), P((3.8, -1.5, 2.4), 14, 26, 8, 28))
        story(S, t)
    add(T.l0(1), b, a1, "pick", STAGE)

    def a2(S, u, lt, t):
        if t < T.w(2, 6):
            K.cam_path(K.seg(t, T.l0(2), T.w(2, 6)), P((-4.0, -1.0, 2.2), 15, -20, 8, 28), P((-4.0, 0.5, 1.6), 11, -8, 6, 28))
        else:
            K.cam_path(K.seg(t, T.w(2, 6), T.l1(2)), P((-5.0, -1.6, 2.2), 13, -35, 8, 28), P((-5.0, -1.6, 2.2), 11.5, -25, 6, 28))
        story(S, t)
    add(T.l0(2), b, a2, "host", STAGE)

    def a3(S, u, lt, t):
        K.cam_path(u, P((1.5, -1.5, 2.6), 20, 10, 10, 28), P((2.0, -1.5, 2.6), 18, -4, 10, 28))
        story(S, t)
    add(T.l0(3), b, a3, "stay_or_switch", STAGE)

    def a4(S, u, lt, t):
        K.cam_path(u, P((2.0, -1, 2.6), 19, 0, 6, 28), P((2.0, -1, 2.6), 21, 0, 10, 28))
        story(S, t)
    add(T.l0(4), b, a4, "even", STAGE)

    def a5(S, u, lt, t):
        K.cam_orbit((0, -1, 2.6), 30 - 4 * u, -30 + 40 * u, 16, 28)
        story(S, t)
    add(T.l0(5), b, a5, "pause", DARK)

    def a6(S, u, lt, t):
        K.cam_path(u, P((2.0, -1.5, 2.4), 17, 12, 8, 28), P((1.0, -1.5, 2.4), 14, -6, 8, 28))
        story(S, t)
        door(S, 2, K.seg(t, T.w(6, 4), T.w(6, 4) + 0.8))       # door 2 opens: the car!
    add(T.l0(6), b, a6, "switch", STAGE)

    # ---- why: the chance orbs (lines 7-10), doors closed again, door 3 opens at line 9 ----
    def why(S, t):
        S.player.root.location = (6.4, -3.2, 0)
        S.player.pose(t, look=(-0.5, 0.3))
        S.host.root.location = (-6.4, -3.2, 0)
        S.host.pose(t)
        K.hide(S.ring, False)
        S.ring.location = (DX[1], -1.8, 0.03)
        for d in (1, 2):
            door(S, d, 0)
        door(S, 3, K.seg(t, T.w(9, 4), T.w(9, 4) + 0.7))
        g = lambda tk: K.back_out(K.seg(t, tk, tk + 0.35))
        orb_at(S, 1, (DX[1], -0.8, ORB_Z), g(T.w(7, 0)))
        orb_at(S, 2, (DX[2], -0.8, ORB_Z), g(T.w(8, 0)))
        # orb 3: appears with orb 2, then flies over to door 2 when the host opens door 3
        u = K.ease(K.seg(t, T.w(10, 1), T.w(10, 4)))
        x = DX[3] + (DX[2] - 0.9 - DX[3]) * u
        z = ORB_Z + 2.2 * math.sin(math.pi * u)
        orb_at(S, 3, (x, -0.8, z), g(T.w(8, 0) + 0.15))
        if u > 0:
            S.orb[2].location = (DX[2] + 0.9 * u, -0.8, ORB_Z)
        S.anchors["o2"] = (DX[2], -0.8, ORB_Z + 0.4)
        S.anchors["o1"] = (DX[1], -0.8, ORB_Z + 0.4)
        S.anchors["o23"] = ((DX[2] + DX[3]) / 2, -0.8, ORB_Z + 0.4)

    def a7(S, u, lt, t):
        if t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(7), T.l0(8)), P((3.5, -1, 3.6), 15, 15, 8, 28), P((3.8, -1, 3.6), 13, 22, 8, 28))
        elif t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(8), T.l0(9)), P((-1.5, -1, 3.4), 20, -14, 8, 28), P((-2.0, -1, 3.4), 18, -4, 8, 28))
        elif t < T.l0(10):
            K.cam_path(K.seg(t, T.l0(9), T.l0(10)), P((-3.5, -1, 3.0), 15, -22, 6, 28), P((-3.5, -1, 3.0), 13, -12, 6, 28))
        else:
            K.cam_path(K.seg(t, T.l0(10), T.l1(10)), P((0, -1, 3.6), 26, 0, 10, 28), P((-0.5, -1, 3.6), 22, -6, 10, 28))
        why(S, t)
    add(T.l0(7), b, a7, "orbs", STAGE)

    # ---- 100 doors (lines 11-12) ----
    def b11(S):
        hundred(S)

    def a11(S, u, lt, t):
        if t < T.w(11, 6):
            K.cam_path(K.seg(t, T.l0(11), T.w(11, 6)), P((0, 0, 8.4), 34, -12, 6, 28), P((0, 0, 8.4), 30, -4, 6, 28))
        else:
            K.cam_path(K.seg(t, T.w(11, 6), T.l1(12)), P((0, 0, 8.4), 30, -4, 6, 28), P((0, 0, 8.4), 28, 6, 6, 28))
        t0, t1 = T.w(11, 6), T.w(11, 12)
        n = len(S.order)
        for r, k in enumerate(S.order):
            tk = t0 + (t1 - t0) * r / n
            S.cells[k].rotation_euler = (0, 0, 1.8 * K.ease(K.seg(t, tk, tk + 0.35)))
        K.hide(S.pick, t < T.w(11, 5))
        K.hide(S.keep, t < T.w(11, 12))
        if t >= T.w(12, 6):           # the choice moves to the one closed door left
            u2 = K.ease(K.seg(t, T.w(12, 6), T.w(12, 6) + 0.6))
            a, c = S.anchors["pick"], S.anchors["keep"]
            S.pick.location = (a[0] + (c[0] - a[0]) * u2, -0.14 - 0.3 * math.sin(math.pi * u2), a[2] - 1.0 + (c[2] - a[2]) * u2)
    add(T.l0(11), b11, a11, "hundred", STAGE)

    # ---- the computer tally (line 13) ----
    def b13(S):
        tally(S)

    def a13(S, u, lt, t):
        K.cam_path(u, P((0, 0, 4.8), 26, -10, 6, 28), P((0, 0, 4.8), 23, 6, 6, 28))
        g = K.ease(K.seg(t, T.w(13, 3), T.w(13, 10)))
        wob = 0.25 * math.sin(t * 13) * (1 - g) * (g > 0)
        set_bar(S.bars["sw"], 7.2 * (2 / 3) * g + wob)
        set_bar(S.bars["st"], 7.2 * (1 / 3) * g - wob)
        S.anchors["sw_top"] = (-2.4, -0.4, 0.6 + 7.2 * (2 / 3) * g + 0.9)
    add(T.l0(13), b13, a13, "tally", DARK)

    # ---- 14 tomorrow: the Golden Gate and its two great cables ----
    def b14(S):
        K.box("sea", (0, 0, -0.5), (500, 500, 1), "water")
        for sd in (-1, 1):
            K.sphere("hill%d" % sd, (sd * 70, 25, -6), 1, "grass", scale=(40, 30, 16), seg=24, rings=12)
            for k, x in enumerate((sd * 16,)):
                for yy in (-1.4, 1.4):
                    K.box("leg%d%d" % (sd, int(yy * 10)), (x, yy, 11), (1.0, 1.0, 22), "red")
                for z in (8, 14, 20):
                    K.box("cb%d%d" % (sd, z), (x, 0, z), (0.8, 2.8, 0.8), "red")
        K.box("deck", (0, 0, 6.0), (90, 3.2, 0.8), "red")
        S.cab = []
        for yy in (-1.4, 1.4):
            pts = []
            for i in range(41):
                x = -45 + 90 * i / 40
                if abs(x) <= 16:
                    z = 6.5 + 15.5 * (x / 16) ** 2
                else:
                    z = 22 - (abs(x) - 16) * 0.5
                pts.append((x, yy, z))
            segs = [K.cyl_between("cab%d_%d" % (int(yy * 10), i), pts[i], pts[i + 1], 0.22, "red") for i in range(40)]
            S.cab.append(K.join(segs, "cable%d" % int(yy * 10)))
        S.anchors["bridge"] = (0, 0, 24)
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0, 12), 95, -62, 8, 28), P((0, 0, 12), 82, -50, 6, 28))
    add(T.w(14, 3), b14, a14, "teaser", SEA)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="سيارة أم عنزة؟", x=0.5, y=0.12, size=115, fill=Y)
    add(type="emoji", t0=T.w(0, 5), t1=T.l1(0) + 0.1, code="1f697", x=0.5, y=0.13, size=170)
    add(type="emoji", t0=T.w(0, 9), t1=T.l1(0) + 0.1, code="1f410", x=0.25, y=0.15, size=130, rot=-8)
    add(type="emoji", t0=T.w(0, 9) + 0.1, t1=T.l1(0) + 0.1, code="1f410", x=0.75, y=0.15, size=130, rot=8)
    # door numbers in the wide story shots
    for d in (1, 2, 3):
        add(type="card", t0=T.w(0, 2), t1=T.l0(1), text=str(d), anchor="d%d" % d, size=95, bg=W_)
    add(type="card", t0=T.w(1, 0), t1=T.l1(1) + 0.1, text="1", anchor="d1", size=110, bg=Y)
    add(type="emoji", t0=T.w(2, 4), t1=T.w(2, 6), code="1f410", anchor="m3", dy=-40, size=140)
    add(type="emoji", t0=T.w(2, 8), t1=T.l1(2) + 0.1, code="1f92b", anchor="hosthead", dx=-110, dy=-60, size=120)
    for d in (1, 2, 3):
        add(type="card", t0=T.l0(3), t1=T.l1(4) + 0.1, text=str(d), anchor="d%d" % d, size=90, bg=W_ if d != 1 else Y)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="تبقى", anchor="m1", size=95, bg=Y)
    add(type="card", t0=T.w(3, 9), t1=T.l1(3) + 0.1, text="تنتقل", anchor="m2", size=95, bg=G)
    add(type="emoji", t0=T.w(4, 4), t1=T.l1(4) + 0.1, code="2696_fe0f", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(4, 5), t1=T.l1(4) + 0.1, text="الفرصة متساوية؟", x=0.5, y=0.25, size=90, bg=W_)
    add(type="emoji", t0=T.w(5, 3), t1=T.l1(5) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y)
    add(type="card", t0=T.l0(6), t1=T.w(6, 3), text="الجواب", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="انتقل!", x=0.5, y=0.13, size=130, bg=G)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="فرصتك تتضاعف", x=0.5, y=0.24, size=90, bg=Y)
    # the thirds
    add(type="frac", t0=T.w(7, 5), t1=T.l1(9) + 0.1, num=1, den=3, anchor="o1", dy=-120, size=110, bg=(240, 190, 40))
    add(type="frac", t0=T.w(8, 0) + 0.2, t1=T.l0(10) + 0.1, num=2, den=3, anchor="o23", dy=-120, size=110, bg=(90, 200, 110))
    add(type="emoji", t0=T.w(9, 5), t1=T.l1(9) + 0.1, code="1f410", anchor="m3", dy=-40, size=130)
    add(type="frac", t0=T.w(10, 4), t1=T.l1(10) + 0.1, num=2, den=3, anchor="o2", dy=-130, size=120, bg=(90, 200, 110))
    add(type="frac", t0=T.w(10, 4), t1=T.l1(10) + 0.1, num=1, den=3, anchor="o1", dy=-120, size=90, bg=(240, 190, 40))
    # the 100 doors
    add(type="card", t0=T.w(11, 1), t1=T.w(11, 6), text="100 باب", anchor="wall", size=110, bg=W_)
    add(type="emoji", t0=T.w(11, 5), t1=T.w(12, 6), code="1f449", anchor="pick", dy=-40, size=100)
    add(type="emoji", t0=T.w(12, 6) + 0.6, t1=T.l1(12) + 0.1, code="2705", anchor="keep", dy=-50, size=110)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="ستنتقل!", x=0.5, y=0.13, size=120, bg=G)
    # the tally
    add(type="emoji", t0=T.w(13, 3), t1=T.l1(13) + 0.1, code="1f4bb", x=0.5, y=0.12, size=140)
    add(type="card", t0=T.w(13, 4), t1=T.w(13, 10), text="آلاف المرات", x=0.5, y=0.22, size=95, bg=W_)
    add(type="card", t0=T.w(13, 7), t1=T.l1(13) + 0.1, text="من انتقل", anchor="sw", dy=60, size=85, bg=G)
    add(type="emoji", t0=T.w(13, 7), t1=T.l1(13) + 0.1, code="270b", anchor="st", dy=60, size=110)
    add(type="frac", t0=T.w(13, 10), t1=T.l1(13) + 0.1, num=2, den=3, anchor="sw_top", dy=-40, size=110, bg=(90, 200, 110))
    add(type="card", t0=T.l0(14), t1=T.w(14, 3), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 3), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.6, text="غدا: جسر البوابة الذهبية", x=0.5, y=0.14, size=80, bg=W_)
    return O


def sfx(T):
    S = [("whoosh", 0.1), ("ding", T.w(0, 5)), ("boing", T.w(0, 9)), ("pop", T.w(1, 0)), ("ding", T.w(1, 2)),
         ("whoosh", T.w(2, 2), -4), ("boing", T.w(2, 4)), ("pop", T.w(3, 4)), ("pop", T.w(3, 9)),
         ("sting", T.w(5, 0)), ("stamp", T.l0(6)), ("whoosh", T.w(6, 2), -4), ("ding", T.w(6, 4)),
         ("pop", T.w(7, 0)), ("pop", T.w(8, 0)), ("pop", T.w(8, 0) + 0.15), ("boing", T.w(9, 5)),
         ("whoosh", T.w(10, 1), -4), ("ding", T.w(10, 4)), ("ding", T.w(11, 5)), ("whoosh", T.w(11, 6), -6),
         ("whoosh", T.w(12, 6), -4), ("ding", T.w(12, 6) + 0.6), ("coins", T.w(13, 10), -4), ("ding", T.l0(14))]
    return S


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the thinking pause; a stop before the answer; lifted when the switch wins."""
    return [("muffle", T.l0(5), T.l1(5)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(12), T.l1(13))]
