"""FS-H002 «نفق المانش» — how the Channel Tunnel was dug from both ends under the sea.

Facts (checked): 50 km long, ~38 km under the sea; lowest point ~75 m below sea level; bored mostly through the
chalk marl (soft, easy to cut, nearly watertight); 11 TBMs, the sea-section machines ~200+ m long with their
back-up trains; lined with concrete/cast-iron rings as the machine advances; guided by satellite (GPS) survey tying
the British and French grids + laser guidance; service-tunnel breakthrough 1 Dec 1990 (Graham Fagg / Philippe Cozette
shook hands); misalignment ~36 cm horizontally and ~58 cm vertically; Eurotunnel shuttle ~20 min in the tunnel
(35 min terminal to terminal).
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["فريقان", "بلدين", "الظلام", "المانش", "سبعين", "الطباشير", "لينة", "العملاقة", "مئتي", "حلقات",
             "الشمس", "النجوم", "مئات", "بالأقمار", "الليزر", "الأخرى", "وتصافح", "والمفاجأة", "ذراعك", "عشرين",
             "تابعنا", "الذئب", "والخروف"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "sky", "sun": (0.4, -0.7, 0.6)}
SECT = {"bg": "sky", "sun": (0.3, -0.8, 0.5), "clouds": True}
DARK = {"bg": "night", "clouds": False, "vignette": 0.45, "sat": 1.15}
TUN = {"bg": "grad:2b2f45:11131f", "clouds": False, "vignette": 0.4}
MAP = {"bg": "grad:7fd3ff:2f8fe8", "clouds": False}

ZT = -15.0                     # tunnel axis (section scale is squeezed)
XS = 14.0                      # half the sea width in the section (portrait frame)
RT = 1.8                       # bore radius
LAYERS = (("seabed", -8.0, -11.0), ("chalk", -11.0, -19.0), ("clayrock", -19.0, -70.0))


# ============================ section (side cut-away) ============================
def section(S, xu=-XS, xf=XS, sea=True):
    """side cut-away, cut face at y = 0 toward the camera. The chalk layer is bored by two cutters that end at
    the two cutter-heads (xu from Britain, xf from France)."""
    for m, z0, z1 in LAYERS:
        o = K.box("L_" + m, (0, 25, (z0 + z1) / 2), (150, 50, z0 - z1), m)
        if m == "chalk":
            S.chalk = o
            S.cut = []
            for k, (xa, xb) in enumerate(((-75.0, xu), (xf, 75.0))):
                c = K.cyl("bore%d" % k, ((xa + xb) / 2, 0, ZT), RT, max(0.05, xb - xa), "dark", rot=(0, math.pi / 2, 0),
                          verts=24)
                c.hide_render = True
                c["L0"] = max(0.05, xb - xa)
                md = o.modifiers.new("bore%d" % k, "BOOLEAN")
                md.operation, md.solver, md.object = "DIFFERENCE", "EXACT", c
                S.cut.append(c)
    if sea:
        S.sea = K.box("sea", (0, 25, -4.0), (2 * XS, 50, 8.0), "water")
    for sd, name, col in ((-1, "uk", "white"), (1, "fr", "grass")):
        K.box("land_" + name, (sd * (XS + 17.5), 25, -4.0 + 2.5), (35, 50, 13), "chalk" if sd < 0 else "grass_d")
        K.box("top_" + name, (sd * (XS + 17.5), 25, 5.0), (35.2, 50.2, 0.6), "grass")
    for k in range(2):
        lin = K.shell("lining%d" % k, RT - 0.02, RT - 0.02, 1.0, 0.22, "concrete", rot=(0, math.pi / 2, 0),
                      a0=0.0, a1=math.pi, seg=24)
        S["lin%d" % k] = lin
    set_bores(S, xu, xf)


def set_bores(S, xu, xf):
    """move the bore ends (and the concrete lining that follows 9 m behind each head)."""
    for k, (xa, xb) in enumerate(((-75.0, xu), (xf, 75.0))):
        c = S.cut[k]
        c.scale.z = max(0.05, xb - xa) / c["L0"]
        c.location.x = (xa + xb) / 2
    lu, lf = S.lin0, S.lin1
    for lin, xa, xb in ((lu, -XS - 3, xu - 5), (lf, xf + 5, XS + 3)):
        ln = max(0.05, xb - xa)
        lin.scale.z = ln
        lin.location = (xa, 0, ZT)


def tbm(name, x, d, col="steel", train=6, s=1.0, s0=1.0):
    """tunnel-boring machine pointing +x (d=+1) or -x (d=-1); a spinning cutter-head + a long back-up train.
    Returns (root, head)."""
    root = K.empty(name, (x, 0, ZT), rot=(0, 0, 0 if d > 0 else math.pi), scale=s)
    K.cyl(name + "_body", (-2.5 * s0, 0, 0), RT - 0.12, 5.0 * s0, col, parent=root, rot=(0, math.pi / 2, 0), verts=24)
    head = K.empty(name + "_hd", (0.15, 0, 0), root)
    K.cyl(name + "_disc", (0.25, 0, 0), RT - 0.05, 0.3, "yellow", parent=head, rot=(0, math.pi / 2, 0), verts=24)
    for k in range(6):
        a = math.pi * k / 6
        K.box(name + "_spk%d" % k, (0.45, 0, 0), (0.18, 2 * RT - 0.3, 0.28), "dark", parent=head, rot=(a, 0, 0))
    K.sphere(name + "_hub", (0.55, 0, 0), 0.45, "dark", parent=head)
    for k in range(train):
        K.box(name + "_car%d" % k, (-5.0 * s0 - 1.8 - 3.6 * k, 0, -0.45), (3.2, 2.0, 2.0), ("blue", "metal", "yellow")[k % 3],
              parent=root, bevel=0.15)
        for w in (-1.1, 1.1):
            K.cyl(name + "_wh%d_%s" % (k, w), (-5.0 * s0 - 1.8 - 3.6 * k + w, 0, -1.45), 0.35, 2.1, "dark", parent=root,
                  rot=(math.pi / 2, 0, 0))
    return root, head


def flag(name, loc, kind, s=1.0):
    root = K.empty(name, loc, scale=s)
    K.cyl(name + "_pole", (0, 0, 2.5), 0.08, 5.0, "metal", parent=root)
    cloth = K.empty(name + "_cl", (0, 0, 4.3), root)
    if kind == "uk":
        K.box(name + "_bg", (1.1, 0, 0), (2.2, 0.06, 1.3), "navy", parent=cloth)
        K.box(name + "_wh", (1.1, -0.03, 0), (2.2, 0.06, 0.4), "white", parent=cloth)
        K.box(name + "_wv", (1.1, -0.03, 0), (0.45, 0.06, 1.3), "white", parent=cloth)
        K.box(name + "_rh", (1.1, -0.06, 0), (2.2, 0.06, 0.2), "uk", parent=cloth)
        K.box(name + "_rv", (1.1, -0.06, 0), (0.25, 0.06, 1.3), "uk", parent=cloth)
    else:
        for k, c in enumerate(("fr", "white", "uk")):
            K.box(name + "_s%d" % k, (0.37 + 0.73 * k, 0, 0), (0.73, 0.06, 1.3), c, parent=cloth)
    return root, cloth


def wave(cloth, t):
    cloth.rotation_euler = (0, 0, 0.15 * math.sin(t * 3))


def worker(name, loc, rot=0.0, body="orange", h=1.0):
    return K.Bean(name, loc, body=body, hat="helmet", h=h, rot=rot)


def tunnel_inside(S, x0=-30.0, x1=0.0, rings=True, lamps=True, open_=False):
    """inside view: a concrete tube along x (axis y = 0, z = ZT) with lamps; camera goes inside.
    open_=True keeps only the back half (y > 0): a cut-away a camera on -y can look into."""
    n = int((x1 - x0) / 1.5)
    S.rings = []
    a1 = math.pi if open_ else 2 * math.pi
    for k in range(n):
        r = K.shell("ring%d" % k, RT + 1.2, RT + 1.2, 1.45, 0.35, "concrete" if k % 2 else "conc_d",
                    loc=(x0 + 1.5 * k, 0, ZT), rot=(0, math.pi / 2, 0), a0=0.0, a1=a1)
        S.rings.append(r)
    K.box("floor", ((x0 + x1) / 2, 0, ZT - RT - 0.6), (x1 - x0, 3.2, 0.4), "asphalt")
    if lamps:
        for k in range(0, n, 3):
            K.sphere("lamp%d" % k, (x0 + 1.5 * k + 0.7, 2.6, ZT + 1.3), 0.16, "yellow")


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def sect(S, pu, pf, sea=True):
        xu, xf = -XS + XS * pu, XS - XS * pf
        section(S, xu, xf, sea)
        S.mu, S.hu = tbm("tbm_uk", xu, 1, "red", train=3, s=0.7)
        S.mf, S.hf = tbm("tbm_fr", xf, -1, "blue", train=3, s=0.7)
        S.anchors.update(uk=(xu, 0, ZT + 3), fr=(xf, 0, ZT + 3))

    def go(S, t, pu0, pu1, pf0, pf1, ta, tb):
        u = K.seg(t, ta, tb)
        xu, xf = -XS + XS * K.mix(pu0, pu1, u), XS - XS * K.mix(pf0, pf1, u)
        S.mu.location.x, S.mf.location.x = xu, xf
        S.hu.rotation_euler.x = t * 3
        S.hf.rotation_euler.x = -t * 3
        set_bores(S, xu, xf)

    # 1 hook: two machines dig toward each other under the sea
    def b(S):
        sect(S, 0.45, 0.45)
        S.f1 = flag("fl_uk", (-XS - 4, 3, 5), "uk", 1.6)
        S.f2 = flag("fl_fr", (XS + 4, 3, 5), "fr", 1.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, -9), 56, 0, 8, 26), P((0, 0, -11), 46, 0, 4, 26))
        go(S, t, 0.45, 0.62, 0.45, 0.62, 0.0, T.l0(1))
        wave(S.f1[1], t); wave(S.f2[1], t)
    add(0.0, b, a, "hook", SECT)

    # 2 from two different countries: the flag on each cliff
    for k, (sd, kind, w_) in enumerate(((-1, "uk", 4), (1, "fr", 5))):
        def b(S, sd=sd, kind=kind):
            sect(S, 0.5, 0.5)
            S.fl = flag("fl", (sd * (XS + 3), 2, 5.3), kind, 1.4)
        def a(S, u, lt, t, sd=sd):
            K.cam_path(u, P((sd * (XS + 4.5), 2, 10.5), 17, 25 * sd, 6, 30), P((sd * (XS + 4.5), 2, 10.5), 14, 12 * sd, 4, 30))
            wave(S.fl[1], t)
            go(S, t, 0.5, 0.52, 0.5, 0.52, 0, 99)
        add(T.w(0, w_), b, a, "flag_" + kind, DAY)

    # 3 can they meet in the dark?
    def b(S):
        sect(S, 0.9, 0.9)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, ZT), 13, -10, 6, 30), P((0, 0, ZT), 9, 0, 3, 30))
        go(S, t, 0.9, 0.93, 0.9, 0.93, T.w(0, 9), T.l1(0))
    add(T.w(0, 9), b, a, "dark_meet", DARK)

    # 4 the Channel tunnel between Britain and France (map)
    def b(S):
        K.box("sea_map", (0, 0, -0.5), (200, 200, 1), "water")
        # Britain (south-east coast, north-west of the strait) and France (south-east), as soft flattened blobs
        gbl = [K.sphere("gb%d" % k, (x, y, 0.0), r, "grass", scale=(1, 1, 0.06), seg=24, rings=8)
               for k, (x, y, r) in enumerate(((-30, 30, 22), (-14, 22, 12), (-40, 8, 16), (-22, 12, 10)))]
        frl = [K.sphere("fr%d" % k, (x, y, 0.0), r, "grass_d", scale=(1, 1, 0.06), seg=24, rings=8)
               for k, (x, y, r) in enumerate(((30, -26, 24), (14, -12, 11), (40, -4, 16), (22, -30, 14)))]
        K.join(gbl, "gb"); K.join(frl, "frl")
        S.line = K.cyl("tline", (0, 4, 1.4), 0.5, 22, "red", rot=(0, math.pi / 2, -0.45))
        S.anchors.update(gb=(-18, 18, 2), fr=(18, -16, 2), tl=(0, 4, 2))
    def a(S, u, lt, t):
        K.cam_orbit((0, 3, 0), 90 - 18 * u, 6 * u, 72, 30)
        S.line.scale.z = max(0.02, K.ease(K.seg(t, T.w(1, 1), T.w(1, 5))))
    add(T.l0(1), b, a, "map", MAP)

    # 5 down to more than 70 m under the sea surface
    def b(S):
        sect(S, 0.7, 0.7)
        S.anchors.update(top=(-6, -1, 0), bot=(-6, -1, ZT - RT))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, -9), 38, 0, 4, 28), P((0, 0, -9), 33, -6, 3, 28))
        go(S, t, 0.7, 0.75, 0.7, 0.75, T.w(1, 6), T.l1(1))
    add(T.w(1, 6), b, a, "depth", SECT)

    # 6 the layers under the seabed; the chalk marl is soft and watertight
    def b(S):
        sect(S, 0.25, 0.25)
        S.drops = [K.sphere("drop%d" % k, (-5 + 2 * k, -0.6, -9.0), 0.35, "water", scale=(1, 1, 1.4)) for k in range(6)]
        S.anchors["chalk"] = (0, -0.5, -12.0)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, -14), 30, -10, 6, 28), P((0, 0, -14), 24, 4, 4, 28))
        go(S, t, 0.25, 0.3, 0.25, 0.3, T.l0(2), T.l1(2))
        pulse = K.seg(t, T.w(2, 8), T.w(2, 8) + 0.25) * (1 - K.seg(t, T.w(2, 8) + 0.5, T.w(2, 8) + 0.9))
        S.chalk.location.y = 25 - 1.0 * pulse
        for k, d in enumerate(S.drops):
            ph = K.seg(t, T.w(2, 13) + 0.1 * k, T.w(2, 13) + 0.1 * k + 0.9)
            d.location.z = -2.0 - 8.6 * min(1, ph * 2) + 1.6 * max(0, ph * 2 - 1) * (2 - ph * 2)
            K.hide(d, t < T.w(2, 13) - 0.2)
    add(T.l0(2), b, a, "layers", SECT)

    # 7 the giant machine, more than 200 m with its train
    def b(S):
        tunnel_inside(S, -60, 6, open_=True)
        S.m, S.h = tbm("tbm", 0, 1, "red", train=14)
        S.w = [worker("wk%d" % k, (-7 - 7 * k, -1.0, ZT - RT - 0.4), rot=0.2, h=0.8) for k in range(5)]
    def a(S, u, lt, t):
        K.cam_path(u, P((-3, 0, ZT), 14, -25, 8, 24), P((-44, 0, ZT), 22, -10, 10, 24))
        S.h.rotation_euler.x = t * 3
        for k, w in enumerate(S.w):
            w.pose(t + k, arms=(0.4, 0.4), look=(0.5, 0.3))
    add(T.l0(3), b, a, "giant", TUN)

    # 8 the head turns and grinds the rock; the belt carries it back
    def b(S):
        K.box("rockface", (3.5, 6, ZT), (2.0, 12, 14), "chalk")
        S.m, S.h = tbm("tbm", 0, 1, "red", train=0)
        S.chips = []
        rnd = random.Random(3)
        for k in range(18):
            S.chips.append((K.rock("chip%d" % k, (0, 0, 0), rnd.uniform(0.18, 0.3), "chalk", seed=k), rnd.uniform(0, 1)))
        S.belt = K.box("belt", (-8, 0, ZT - 0.8), (16, 0.9, 0.15), "dark")
    def a(S, u, lt, t):
        if t < T.w(4, 7):
            K.cam_path(K.seg(t, T.l0(4), T.w(4, 7)), P((0.6, 0, ZT), 7.0, 58, 4, 24), P((0.6, 0, ZT), 5.5, 72, 2, 24))
        else:
            K.cam_path(K.seg(t, T.w(4, 7), T.l1(4)), P((-6, 0, ZT - 0.6), 6, -30, 18, 26), P((-10, 0, ZT - 0.6), 6, -20, 16, 26))
        S.h.rotation_euler.x = t * 4
        for k, (o, ph) in enumerate(S.chips):
            p = (t * 0.6 + ph) % 1.0
            if t < T.w(4, 7):
                a_ = t * 4 + ph * 6.28
                o.location = (0.9 + 0.3 * p, 1.4 * math.cos(a_) * (1 - p), ZT + 1.4 * math.sin(a_) * (1 - p) - 0.5 * p)
            else:
                o.location = (-1.0 - 15 * p, 0.0, ZT - 0.55)
    add(T.l0(4), b, a, "cutter", TUN)

    # 9 right behind the head the machine sets the concrete rings
    def b(S):
        tunnel_inside(S, -24, 0)
        S.m, S.h = tbm("tbm", 2.0, 1, "red", train=0)
    def a(S, u, lt, t):
        K.cam_orbit((-6, 0, ZT), 0.1 + 0.0 * u, -90, 0, 18)
        K.cam_look((-20 + 6 * u, 0.0, ZT + 0.2), (2, 0, ZT), 18)
        S.h.rotation_euler.x = t * 3
        n = len(S.rings)
        for k, r in enumerate(S.rings):
            t_in = T.w(5, 3) + (n - 1 - k) * 0.12 - 0.12 * n + 1.2
            g = K.back_out(K.seg(t, t_in, t_in + 0.3)) if k > n - 12 else 1.0
            r.scale = (max(0.02, g), max(0.02, g), 1.0)
    add(T.l0(5), b, a, "rings", TUN)

    # 10 but how do you know your heading with no sun and no stars?
    def b(S):
        tunnel_inside(S, -20, 4, lamps=False, open_=True)
        S.w = worker("lost", (-4, 0, ZT - RT - 0.4), rot=0.4)
        S.lamp = K.sphere("hlamp", (-4, -0.35, ZT - RT + 1.75), 0.1, "yellow")
    def a(S, u, lt, t):
        K.cam_look((-6.0, -7.5, ZT + 0.8), (-4, 0, ZT - 0.6), 30)
        S.w.pose(t, look=(math.sin(t * 2.5), 0.4 * math.sin(t * 1.3)), brow=-0.8, arms=(0.3, 0.3), mouth=0.2)
        S.w.root.rotation_euler.z = 0.4 + 0.9 * math.sin(t * 1.2)
    add(T.l0(6), b, a, "lost", DARK)

    # 11 a tiny turn at the start and the two tunnels would pass side by side (top view)
    def b(S):
        K.box("chalk_top", (0, 0, -1), (200, 200, 1), "chalk")
        S.tu = K.box("t_uk", (-20, 0, 0), (40, 2.4, 0.6), "red")
        S.tf = K.empty("t_frp", (40, 0, 0))
        K.box("t_fr", (-20, 0, 0), (40, 2.4, 0.6), "blue", parent=S.tf)
        S.anchors["gap"] = (0, 6, 1)
        S.plan = K.join([K.box("plan%d" % k, (-38 + 4 * k, 0, 0.0), (2.0, 0.5, 0.4), "white") for k in range(20)], "plan")
    def a(S, u, lt, t):
        K.cam_orbit((0, 3, 0), 72, 0, 88, 30)
        ang = 0.18 * K.ease(K.seg(t, T.w(7, 1), T.w(7, 4)))
        S.tf.rotation_euler.z = -ang
        g = K.ease(K.seg(t, T.w(7, 4), T.w(7, 9)))
        S.tu.scale.x = 0.2 + 0.8 * g
        S.tu.location.x = -40 + 20 * (0.2 + 0.8 * g)
    add(T.l0(7), b, a, "miss", MAP)

    # 12 satellites tie the maps of both countries; a laser steers each machine
    def b(S):
        K.box("sea_map", (0, 0, -0.5), (300, 300, 1), "water")
        K.box("gb", (-40, 0, 0.3), (40, 60, 1.2), "grass")
        K.box("frl", (40, 0, 0.3), (40, 60, 1.2), "grass_d")
        S.sats = []
        for k, (x, y, z) in enumerate(((-22, 14, 34), (22, 10, 38), (0, 26, 44))):
            r = K.empty("sat%d" % k, (x, y, z))
            K.box("satb%d" % k, (0, 0, 0), (2.4, 2.4, 2.4), "gold", parent=r)
            for sd in (-1, 1):
                K.box("satp%d%d" % (k, sd), (sd * 4.2, 0, 0), (5, 2.2, 0.15), "navy", parent=r)
            S.sats.append(r)
        S.beams = []
        for k, (x, y) in enumerate(((-30, -6), (30, -6))):
            for j, sat in enumerate(S.sats):
                S.beams.append(K.cyl_between("beam%d_%d" % (k, j), (x, y, 2.5), tuple(sat.location), 0.15, "yellow"))
            K.cyl("st%d" % k, (x, y, 1.5), 0.8, 2, "white")
            K.sphere("dish%d" % k, (x, y, 2.8), 1.0, "metal", scale=(1, 1, 0.4))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 8, 18), 95, -10, 14, 26), P((0, 8, 18), 80, 8, 12, 26))
        for k, s in enumerate(S.sats):
            s.rotation_euler.z = 0.3 * t + k
        for k, bm in enumerate(S.beams):
            K.hide(bm, t < T.w(8, 2) + 0.15 * k)
    add(T.l0(8), b, a, "sats", dict(DARK, sat=1.25))

    def b(S):
        tunnel_inside(S, -30, 4, open_=True)
        S.m, S.h = tbm("tbm", 2.0, 1, "red", train=0)
        S.beam = K.cyl("laser", (-14, 0.0, ZT + 0.9), 0.08, 32, "laser", rot=(0, math.pi / 2, 0))
        S.tgt = K.cyl("target", (-3.15, 0, ZT + 0.9), 0.6, 0.1, "white", rot=(0, math.pi / 2, 0))
        K.cyl("target_c", (-3.25, 0, ZT + 0.9), 0.25, 0.1, "laser", rot=(0, math.pi / 2, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((-6, 0, ZT + 0.5), 12, -35, 10, 26), P((-4, 0, ZT + 0.5), 9, -20, 8, 26))
        S.h.rotation_euler.x = t * 3
        g = K.seg(t, T.w(8, 9), T.w(8, 9) + 0.4)
        S.beam.scale.z = max(0.02, g)
        S.beam.location.x = -30 + 13.0 * g
    add(T.w(8, 9), b, a, "laser", TUN)

    # 13 years later the workers hear the other machine through the rock
    def b(S):
        tunnel_inside(S, -16, 0, lamps=True, open_=True)
        K.box("lastwall", (1.0, 4, ZT), (2.0, 8, 9), "chalk")
        S.w = worker("ear", (-1.0, 0.2, ZT - RT - 0.4), rot=-1.5)
        S.rr = [K.torus("snd%d" % k, (0.0, 0, ZT + 0.4), 0.6, 0.06, "yellow", rot=(0, math.pi / 2, 0)) for k in range(3)]
        S.anchors["ear"] = (-1, 0, ZT + 1.0)
    def a(S, u, lt, t):
        K.cam_look((-4.5, -8.0, ZT + 0.8), (-1.0, 0, ZT - 0.2), 30)
        S.w.pose(t, lean=0.15, brow=1.0 if t > T.w(9, 6) else 0.0, mouth=0.4 if t > T.w(9, 6) else 0.0, arms=(0.3, 1.9),
                 look=(1, 0.2))
        for k, r in enumerate(S.rr):
            p = ((t - T.w(9, 4)) * 1.2 + k / 3) % 1.0 if t > T.w(9, 4) else 0
            r.scale = (max(0.02, 0.3 + 1.3 * p),) * 3
            K.hide(r, t < T.w(9, 4))
    add(T.l0(9), b, a, "hear", TUN)

    # 14 they open the last wall; the British and the French worker shake hands
    def b(S):
        tunnel_inside(S, -14, 14, open_=True)
        S.wall = K.box("lastwall", (0, 3.5, ZT), (0.6, 7, 7), "chalk")
        rnd = random.Random(4)
        S.bits = [(K.rock("bit%d" % k, (0, 0, ZT), 0.3, "chalk", seed=k), rnd.uniform(-1, 1), rnd.uniform(-1, 1)) for k in range(14)]
        S.wu = worker("w_uk", (-1.2, 0, ZT - RT - 0.4), rot=-1.57, body="uk")
        S.wf = worker("w_fr", (1.2, 0, ZT - RT - 0.4), rot=1.57, body="fr")
        S.f1 = flag("hf_uk", (-3.5, 1.4, ZT - RT - 0.4), "uk", 0.5)
        S.f2 = flag("hf_fr", (3.0, 1.4, ZT - RT - 0.4), "fr", 0.5)
        S.anchors["hand"] = (0, 0, ZT + 0.6)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, ZT - 0.4), 10, -12, 6, 26), P((0, 0, ZT - 0.4), 8, 6, 4, 26))
        tb = T.w(10, 0) + 0.3
        K.hide(S.wall, t > tb)
        for o, vy, vz in S.bits:
            p = K.seg(t, tb, tb + 0.8)
            K.hide(o, not (tb <= t < tb + 0.8))
            o.location = (0.2 * vy, 4 * vy * p, ZT + 3 * vz * p - 4 * p * p)
        meet = K.ease(K.seg(t, T.w(10, 3) - 0.3, T.w(10, 3) + 0.2))
        S.wu.pose(t, arms=(0.3, 0.3), arms_fwd=(0, 1.5 * meet), brow=1.0, mouth=0.5, hop=0.3 * meet)
        S.wf.pose(t, arms=(0.3, 0.3), arms_fwd=(1.5 * meet, 0), brow=1.0, mouth=0.5, hop=0.3 * meet)
        S.wu.root.location.x = -1.6 + 0.5 * meet
        S.wf.root.location.x = 1.6 - 0.5 * meet
        wave(S.f1[1], t); wave(S.f2[1], t)
    add(T.l0(10), b, a, "handshake", TUN)

    # 15 the surprise: the two ends missed by less than your arm
    def b(S):
        K.box("chalk_top", (0, 0, -1), (100, 100, 1), "chalk")
        S.tu = K.box("t_uk", (-10, 0, 0), (20, 2.4, 0.6), "red")
        S.tf = K.box("t_fr", (10, 0.35, 0.02), (20, 2.4, 0.6), "blue")
        S.anchors.update(off=(0, 2.5, 1), bean=(3.0, -3.0, 1))
    def a(S, u, lt, t):
        K.cam_path(u, P((0.5, -1, 0), 26, 0, 72, 30), P((0.8, -1.5, 0), 15, 0, 55, 30))
    add(T.l0(11), b, a, "offset", MAP)

    # 16 today the train crosses under the sea in about twenty minutes
    def b(S):
        tunnel_inside(S, -60, 60)
        S.train = K.empty("train", (0, 0, ZT - 0.6))
        for k in range(10):
            K.box("car%d" % k, (-5.2 * k, 0, 0.3), (5.0, 2.4, 2.6), "white" if k else "yellow", parent=S.train, bevel=0.3)
            K.box("stripe%d" % k, (-5.2 * k, -1.22, 0.0), (5.0, 0.06, 0.4), "uk", parent=S.train)
            for j in range(3):
                K.box("win%d_%d" % (k, j), (-5.2 * k - 1.5 + 1.5 * j, -1.22, 0.85), (1.0, 0.05, 0.6), "glassb", parent=S.train)
    def a(S, u, lt, t):
        K.cam_look((-6, -2.6, ZT + 0.2), (6, 0, ZT - 0.2), 22)
        S.train.location.x = -30 + 70 * u
    add(T.l0(12), b, a, "train", TUN)

    # 17 tomorrow: the farmer, the wolf, the sheep
    def b(S):
        PR.river_scene(S)
        S.wolf = PR.Quad("wolf", "wolf", (-2.5, -7.6, 0.35), s=0.9)
        S.sheep = PR.Quad("sheep", "sheep", (0.5, -8.0, 0.35), s=0.85)
        PR.hay("hay", (3.2, -7.4, 0.35), s=0.9)
        S.bt = PR.boat("boat", (5.0, -2.9, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((1, -7, 1), 22, -20, 26, 28), P((1, -7, 1), 15, -6, 14, 28))
        S.wolf.walk(t, 0.0, head=0.1 * math.sin(t * 2))
        S.sheep.walk(t, 0.0, head=0.1 * math.sin(t * 2.4))
        PR.row(S.bt, t, 0.3)
    add(T.w(13, 1), b, a, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="نفق تحت البحر!", x=0.5, y=0.14, size=130, fill=Y)
    add(type="card", t0=0.4, t1=T.w(0, 4), text="بريطانيا", anchor="uk", dy=-120, size=80, bg=(255, 150, 150))
    add(type="card", t0=0.4, t1=T.w(0, 4), text="فرنسا", anchor="fr", dy=-120, size=80, bg=(150, 190, 255))
    add(type="text", t0=T.w(0, 9), t1=T.l1(0) + 0.1, text="هل يلتقيان؟", x=0.5, y=0.14, size=140, fill=Y)
    add(type="emoji", t0=T.w(0, 10), t1=T.l1(0) + 0.1, code="1f440", x=0.5, y=0.25, size=150)
    add(type="card", t0=T.w(1, 1), t1=T.w(1, 6), text="نفق المانش", x=0.5, y=0.14, size=115, bg=(255, 214, 40))
    add(type="card", t0=T.w(1, 3), t1=T.w(1, 6), text="بريطانيا", anchor="gb", dy=-60, size=80, bg=W_)
    add(type="card", t0=T.w(1, 5), t1=T.w(1, 6), text="فرنسا", anchor="fr", dy=-60, size=80, bg=W_)
    add(type="ruler", t0=T.w(1, 8), t1=T.l1(1) + 0.1, top="top", bot="bot", text="+70 م", ticks=4, tdx=-130)
    add(type="card", t0=T.w(2, 8), t1=T.w(2, 12), text="الطباشير الطيني", anchor="chalk", dy=-110, size=85, bg=W_)
    add(type="card", t0=T.w(2, 12), t1=T.l1(2) + 0.1, text="لينة", x=0.32, y=0.14, size=100, bg=G)
    add(type="emoji", t0=T.w(2, 13), t1=T.l1(2) + 0.1, code="1f4a7", x=0.7, y=0.14, size=130)
    add(type="emoji", t0=T.w(2, 14), t1=T.l1(2) + 0.1, code="1f6ab", x=0.8, y=0.18, size=110)
    add(type="text", t0=T.w(3, 9), t1=T.l1(3) + 0.1, text="+200 م", x=0.5, y=0.14, size=170, fill=Y)
    add(type="emoji", t0=T.w(4, 3), t1=T.w(4, 7), code="1f4a5", x=0.78, y=0.2, size=150)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="حلقات الإسمنت", x=0.5, y=0.14, size=100, bg=W_)
    add(type="card", t0=T.w(6, 4), t1=T.w(6, 11), text="أين الاتجاه؟", x=0.5, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(6, 12), t1=T.l1(6) + 0.1, code="1f319", x=0.33, y=0.15, size=150)
    add(type="emoji", t0=T.w(6, 14), t1=T.l1(6) + 0.1, code="2b50", x=0.63, y=0.15, size=150)
    add(type="emoji", t0=T.w(6, 12) + 0.1, t1=T.l1(6) + 0.1, code="274c", x=0.36, y=0.17, size=120)
    add(type="emoji", t0=T.w(6, 14) + 0.1, t1=T.l1(6) + 0.1, code="274c", x=0.66, y=0.17, size=120)
    add(type="card", t0=T.w(7, 13), t1=T.l1(7) + 0.1, text="مئات الأمتار", anchor="gap", dy=-90, size=95, bg=R)
    add(type="card", t0=T.w(8, 3), t1=T.w(8, 9), text="الأقمار الصناعية", x=0.5, y=0.14, size=100, bg=W_)
    add(type="card", t0=T.w(8, 9), t1=T.l1(8) + 0.1, text="الليزر", x=0.5, y=0.14, size=120, bg=R)
    add(type="card", t0=T.l0(9), t1=T.w(9, 4), text="بعد سنوات", x=0.5, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(9, 5), t1=T.l1(9) + 0.1, code="1f442", anchor="ear", dx=-130, dy=-120, size=140)
    add(type="emoji", t0=T.w(9, 7), t1=T.l1(9) + 0.1, code="1f50a", x=0.78, y=0.16, size=140)
    add(type="emoji", t0=T.w(10, 0) + 0.3, t1=T.w(10, 3), code="1f4a5", anchor="hand", dy=-160, size=200)
    add(type="emoji", t0=T.w(10, 3), t1=T.l1(10) + 0.1, code="1f389", x=0.8, y=0.15, size=150)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="1990", x=0.38, y=0.15, size=110, bg=(255, 214, 40))
    add(type="text", t0=T.l0(11), t1=T.w(11, 5), text="والمفاجأة!", x=0.5, y=0.14, size=150, fill=Y)
    add(type="card", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="أقل من ذراعك", anchor="off", dy=-140, size=100, bg=G)
    add(type="emoji", t0=T.w(11, 7), t1=T.l1(11) + 0.1, code="1f4aa", anchor="bean", dx=150, dy=-40, size=140)
    add(type="text", t0=T.w(12, 7), t1=T.l1(12) + 0.1, text="20 دقيقة", x=0.5, y=0.14, size=150, fill=Y)
    add(type="card", t0=T.l0(13), t1=T.w(13, 1), text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 1), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 1), t1=T.l1(13) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=105, bg=W_)
    add(type="emoji", t0=T.w(13, 6), t1=T.l1(13) + 0.6, code="1f411", x=0.5, y=0.25, size=140)
    return O


def sfx(T):
    S = [("rumble", 0.0, -2), ("dig", 0.8), ("dig", 1.6), ("whoosh", T.w(0, 4)), ("sting", T.w(0, 9)),
         ("pop", T.w(1, 1)), ("whoosh", T.w(1, 6)), ("tick", T.w(1, 10)), ("pop", T.w(2, 8)), ("ding", T.w(2, 12)),
         ("bubble", T.w(2, 13)), ("boom", T.l0(3), -3), ("ding", T.w(3, 9)), ("dig", T.l0(4)), ("dig", T.l0(4) + 0.5),
         ("dig", T.l0(4) + 1.0), ("rumble", T.w(4, 7), -4), ("clang", T.w(5, 3)), ("clang", T.w(5, 5)),
         ("clang", T.w(5, 7)), ("sting", T.w(6, 4)), ("boing", T.w(6, 12)), ("boing", T.w(6, 14)),
         ("whoosh", T.w(7, 4)), ("boing", T.w(7, 13)), ("ding", T.w(8, 2)), ("pop", T.w(8, 9)),
         ("dig", T.w(9, 4)), ("dig", T.w(9, 5)), ("dig", T.w(9, 7)), ("boom", T.w(10, 0) + 0.3),
         ("ding", T.w(10, 3)), ("laugh", T.w(10, 3) + 0.2, -6), ("sting", T.l0(11)), ("ding", T.w(11, 5)),
         ("whoosh", T.l0(12)), ("whoosh", T.l0(12) + 1.2), ("ding", T.w(12, 7)), ("ding", T.l0(13)), ("riser", T.w(13, 1), -4)]
    S += [("riser", T.l0(8) - 2.6, -4), ("riser", T.l0(10) - 2.6, -4)]
    return S


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the dark problem (no sun, no stars, the near-miss), dead stop, back full for the
    satellites + laser; muffled while they listen through the rock, stop, full + lifted for the breakthrough."""
    return [("muffle", T.l0(6), T.l0(8) - 0.7), ("cut", T.l0(8) - 0.7, T.l0(8)), ("lift", T.l0(8), T.l0(9)),
            ("muffle", T.l0(9), T.l0(10) - 0.7), ("cut", T.l0(10) - 0.7, T.l0(10)), ("lift", T.l0(10), T.l1(11))]
