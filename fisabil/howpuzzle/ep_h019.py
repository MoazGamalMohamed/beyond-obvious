"""FS-H019 «كيف يهبط الصاروخ واقفا» — reusable first stages (propulsive landing).

Expendable rockets drop their first stage into the sea after launch. A reusable first stage (e.g. Falcon 9)
separates, flips, does a boostback burn to head back, an entry burn to slow down, steers with grid fins, and
lights an engine one last time (landing burn) so that its speed reaches about zero at touchdown; four legs unfold
and it stands. It may land on a pad or on an uncrewed ship at sea. Its flight computer recomputes the guidance many
times per second. Some boosters have flown and landed more than twenty times.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["واقفا", "يرمى", "البحر", "ملايين", "تعود", "تستدير", "راجعه", "تشعل", "الزعانف", "الأخيره", "صفرا",
             "الأربع", "السفينة", "الحاسوب", "عشرات", "عشرين", "المصافحات"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
SKY = {"bg": "grad:6fb8ff:ffe0b0", "clouds": True, "sun": (0.5, -0.6, 0.6)}
HIGH = {"bg": "grad:1a2a6a:6fb8ff", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DUSK = {"bg": "grad:ff9a6a:ffd9a0", "clouds": True, "sun": (0.5, -0.6, 0.3)}
LAB = {"bg": "grad:1a1030:4a2a6a", "clouds": False, "vignette": 0.3}
HALL = {"bg": "grad:c8e8ff:f0e0ff", "clouds": False, "vignette": 0.25}
ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}

LEG_OUT = 2.55          # rad, deployed leg angle from 'folded up'
FOOT = 0.97             # base height above ground when standing on deployed legs


# ============================ the booster ============================
def booster(name, loc=(0, 0, 0), s=1.0, upper=False, soot=False, rot=(0, 0, 0)):
    """first stage, base (engines) at local z=0, about 10 units long. Returns a dict of the moving parts."""
    K.PAL.update(flame=(1.0, 0.55, 0.12), core=(1.0, 0.92, 0.45), soot=(0.42, 0.40, 0.40))
    b = {"root": K.empty(name, loc, rot=rot, scale=s)}
    r = b["root"]
    K.cyl(name + "_body", (0, 0, 5.0), 0.6, 9.4, "white", parent=r, verts=28)
    if soot:
        K.cyl(name + "_soot", (0, 0, 2.6), 0.606, 4.6, "soot", parent=r, verts=28)
    K.cyl(name + "_eng", (0, 0, 0.15), 0.62, 0.3, "dark", parent=r, verts=28)
    K.cyl(name + "_ist", (0, 0, 9.95), 0.62, 0.7, "black", parent=r, verts=28)
    K.cyl(name + "_noz", (0, 0, -0.15), 0.5, 0.3, "dark", parent=r, verts=20, r2=0.35)
    b["legs"], b["fins"] = [], []
    for k in range(4):
        ph = math.pi / 4 + k * math.pi / 2
        h = K.empty(name + "_lh%d" % k, (0.7 * math.cos(ph), 0.7 * math.sin(ph), 1.4), r, rot=(0, 0, ph))
        tl = K.empty(name + "_lt%d" % k, (0, 0, 0), h)
        K.cyl_between(name + "_leg%d" % k, (0, 0, 0), (0, 0, 3.0), 0.1, "black", parent=tl)
        K.box(name + "_foot%d" % k, (0, 0, 3.0), (0.36, 0.36, 0.1), "black", parent=tl)
        b["legs"].append(tl)
        ph2 = k * math.pi / 2
        h2 = K.empty(name + "_fh%d" % k, (0.64 * math.cos(ph2), 0.64 * math.sin(ph2), 9.2), r, rot=(0, 0, ph2))
        t2 = K.empty(name + "_ft%d" % k, (0, 0, 0), h2)
        parts = [K.box(name + "_fo%d_%d" % (k, j), c, sz, "grey", parent=t2) for j, (c, sz) in enumerate([
            ((0.1, 0, 0.05), (0.08, 0.8, 0.08)), ((0.1, 0, 0.85), (0.08, 0.8, 0.08)),
            ((0.1, -0.36, 0.45), (0.08, 0.08, 0.72)), ((0.1, 0.36, 0.45), (0.08, 0.08, 0.72)),
            ((0.1, 0, 0.45), (0.06, 0.66, 0.05)), ((0.1, 0, 0.45), (0.06, 0.05, 0.72)),
            ((0.1, -0.18, 0.45), (0.05, 0.04, 0.72)), ((0.1, 0.18, 0.45), (0.05, 0.04, 0.72)),
            ((0.1, 0, 0.25), (0.05, 0.66, 0.04)), ((0.1, 0, 0.65), (0.05, 0.66, 0.04))])]
        K.join(parts, name + "_fin%d" % k)
        b["fins"].append(t2)
    b["fl"] = K.empty(name + "_fl", (0, 0, -0.3), r)
    b["flo"] = K.cyl(name + "_flo", (0, 0, -1.5), 0.1, 3.0, "flame", parent=b["fl"], r2=0.5, verts=20)
    b["fli"] = K.cyl(name + "_fli", (0, 0, -0.9), 0.05, 1.8, "core", parent=b["fl"], r2=0.3, verts=16)
    if upper:
        b["up"] = K.empty(name + "_up", (0, 0, 10.3), r)
        K.cyl(name + "_u", (0, 0, 2.0), 0.6, 4.0, "white", parent=b["up"], verts=28)
        K.cyl(name + "_fa", (0, 0, 5.2), 0.62, 2.4, "white", parent=b["up"], verts=28, r2=0.06)
        K.cyl(name + "_ub", (0, 0, 0.2), 0.62, 0.3, "navy", parent=b["up"], verts=28)
    return b


def legs(b, u):
    a = LEG_OUT * K.ease(K.clamp(u))
    for tl in b["legs"]:
        tl.rotation_euler = (0, a, 0)


def fins(b, u, wig=0.0):
    a = 0.5 * math.pi * K.ease(K.clamp(u))
    for k, t2 in enumerate(b["fins"]):
        t2.rotation_euler = (wig * math.sin(3.0 * k), a, 0)


def flame(b, k, t, gimbal=0.0):
    on = k > 0.05
    K.hide(b["flo"], not on)
    K.hide(b["fli"], not on)
    if on:
        f = 1.0 + 0.12 * math.sin(41.0 * t) + 0.06 * math.sin(97.0 * t)
        b["fl"].scale = (0.75 + 0.25 * k, 0.75 + 0.25 * k, k * f)
        b["fl"].rotation_euler = (0, gimbal, 0)


def pad(name, loc=(0, 0, 0), size=12.0):
    K.cyl(name, (loc[0], loc[1], loc[2] + 0.1), size / 2, 0.2, "conc_d", verts=40)
    K.torus(name + "_ring", (loc[0], loc[1], loc[2] + 0.22), size * 0.33, 0.12, "yellow", seg=40, rseg=8)
    for a in (math.pi / 4, -math.pi / 4):
        K.box(name + "_x%d" % (a > 0), (loc[0], loc[1], loc[2] + 0.23), (size * 0.5, 0.35, 0.04), "yellow",
              rot=(0, 0, a))


# ============================ path diagram ============================
def bez(p0, p1, p2, u):
    return tuple((1 - u) ** 2 * p0[i] + 2 * (1 - u) * u * p1[i] + u * u * p2[i] for i in range(3))


def bez_tan(p0, p1, p2, u):
    return tuple(2 * (1 - u) * (p1[i] - p0[i]) + 2 * u * (p2[i] - p1[i]) for i in range(3))


PAD = (-8.0, 0.0, 0.4)
ASC = (PAD, (-8.0, 0.0, 14.0), (2.0, 0.0, 22.0))
UPP = ((2.0, 0.0, 22.0), (8.0, 0.0, 25.0), (16.0, 0.0, 27.0))
RET = ((3.0, 0.0, 23.5), (-3.0, 0.0, 27.0), (-7.0, 0.0, 12.0))
DOWN = ((-7.0, 0.0, 12.0), (-8.0, 0.0, 6.0), (-8.0, 0.0, 1.2))


def dashed(name, curve, m, n=26, r=0.2):
    out = []
    for i in range(n):
        if i % 2:
            continue
        a, c = bez(*curve, i / n), bez(*curve, (i + 1) / n)
        out.append(K.cyl_between(name + "%d" % i, a, c, r, m))
    return out


def path_scene(S):
    K.PAL.update(land=(0.55, 0.72, 0.38))
    K.box("sea", (0, 30, -0.3), (200, 120, 0.6), "water")
    K.box("land", (-14, 0, -0.15), (16, 40, 0.6), "land")
    pad("ppad", (PAD[0], 0, 0.1), 4.0)
    S.b = booster("pb", PAD, s=0.42, upper=True)
    S.ret = dashed("ret", RET, "lime") + dashed("dwn", DOWN, "lime", n=10)
    S.asc = K.join(dashed("asc", ASC, "white"), "asc")
    S.anchors.update(bst=(2.0, 0, 25.0), padA=(PAD[0], 0, 3.0))


def path_anim(S, T, t):
    b = S.b
    t_up0, t_sep = T.l0(3), T.w(4, 2)
    t_flip0, t_flip1, t_bb = T.w(4, 2) + 0.3, T.w(4, 4), T.w(4, 4)
    t_ret1 = T.l1(5)
    show_ret = t >= T.w(3, 4)
    for o in S.ret:
        K.hide(o, not show_ret)
    K.hide(S.asc, t < t_up0 + 0.2)
    up = b["up"]
    if t < t_sep:
        u = K.ease(K.seg(t, t_up0, t_sep))
        p = bez(*ASC, u)
        d = bez_tan(*ASC, max(u, 0.02))
        th = math.atan2(d[0], d[2])
        b["root"].location = p
        b["root"].rotation_euler = (0, th, 0)
        up.location, up.rotation_euler = (0, 0, 10.3), (0, 0, 0)
        flame(b, 1.0 if t > t_up0 else 0.0, t)
        K.hide(up, False)
        return
    # upper stage flies on (in world terms: drift it along UPP relative to the booster frame)
    u2 = K.seg(t, t_sep, t_sep + 2.5)
    pu = bez(*UPP, u2)
    if t < t_ret1:
        th_sep = math.atan2(*[bez_tan(*ASC, 1.0)[i] for i in (0, 2)])
        if t < t_bb:
            v = K.seg(t, t_sep, t_bb)
            p = (2.0 + 1.0 * v, 0.0, 22.0 + 1.5 * v)
            th = th_sep + (-0.5 * math.pi - th_sep) * K.ease(K.seg(t, t_flip0, t_flip1))
            fk = 0.0
        else:
            v = K.seg(t, t_bb, t_ret1)
            if v < 0.55:
                p = bez(*RET, v / 0.55)
            else:
                p = bez(*DOWN, (v - 0.55) / 0.45)
            th = -0.5 * math.pi + 0.5 * math.pi * K.ease(K.seg(t, T.l1(4) - 0.4, T.w(5, 1)))
            fk = 1.0 if t < T.l1(4) - 0.2 else (0.9 if T.w(5, 1) <= t < T.w(5, 5) + 0.3 else 0.0)
        b["root"].location = p
        b["root"].rotation_euler = (0, th, 0)
        flame(b, fk, t)
    # keep the upper stage in world space: undo the booster transform (scale 0.42, rotation about y)
    s = 0.42
    bp, th = b["root"].location, b["root"].rotation_euler[1]
    dx, dz = (pu[0] - bp[0]) / s, (pu[2] - bp[2]) / s
    c, sn = math.cos(th), math.sin(th)
    up.location = (c * dx - sn * dz, 0.0, sn * dx + c * dz)
    d = bez_tan(*UPP, max(u2, 0.02))
    up.rotation_euler = (0, math.atan2(d[0], d[2]) - th, 0)
    K.hide(up, u2 >= 0.999)


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # hook: the booster comes down on its flame and stands
    def bh(S):
        K.box("ground", (0, 0, -0.3), (200, 200, 0.6), "sand")
        pad("hpad", (0, 0, 0), 12.0)
        S.b = booster("hb", (0, 0, 6.0))
        S.puffs = [PR.cloud_puff("hp%d" % k, (x, y, 0.8), 0.9) for k, (x, y) in
                   enumerate(((-3.5, 1.0), (3.6, 0.5), (-2.0, -2.5), (2.4, -2.6)))]

    def ah(S, u, lt, t):
        t1 = T.l1(0)
        s = K.seg(t, 0.0, t1 - 0.3)
        z = FOOT + 5.0 * (1 - s) ** 2
        S.b["root"].location = (0, 0, z)
        legs(S.b, K.seg(t, t1 - 1.6, t1 - 0.6))
        fins(S.b, 1.0)
        flame(S.b, 1.0 if t < t1 - 0.3 else 0.0, t)
        for k, p in enumerate(S.puffs):
            g = K.seg(t, t1 - 1.2 + 0.1 * k, t1 + 0.6)
            K.hide(p, g <= 0.0)
            p.scale = (0.4 + 0.9 * g,) * 3
        K.cam_path(u, P((0, 0, 7.5), 27, -14, 4, 28), P((0, 0, 6.0), 23, -4, 6, 28))
    add(0.0, bh, ah, "hook", DUSK)

    # the past: the whole first stage falls into the sea
    def bp(S):
        K.box("sea", (0, 20, -0.3), (300, 200, 0.6), "water")
        K.box("land", (-30, 0, -0.1), (30, 60, 0.6), "sand")
        pad("opad", (-20, 0, 0.2), 5.0)
        S.b = booster("ob", (-20, 0, 0.4), s=0.5, upper=True)
        S.splash = [K.sphere("spl%d" % k, (4 + 0.9 * math.cos(k), 0.9 * math.sin(k), 0.3), 0.7, "white",
                             seg=10, rings=6) for k in range(6)]
        S.anchors.update(spl=(4.5, 0, 3.0))

    def ap(S, u, lt, t):
        b = S.b
        t_sep, t_fall1 = T.w(1, 5), T.w(2, 3)
        if t < t_sep:
            v = K.ease_in(K.seg(t, T.l0(1), t_sep))
            b["root"].location = (-20 + 14 * v * v, 0, 0.4 + 24 * v)
            b["root"].rotation_euler = (0, 0.6 * v, 0)
            b["up"].location = (0, 0, 10.3)
            flame(b, 1.0, t)
        else:
            v = K.seg(t, t_sep, t_fall1)
            b["root"].location = (-6 + 10 * v, 0, 24.4 - 24.0 * v * v)
            b["root"].rotation_euler = (0, 0.6 + 5.5 * v, 0)
            b["up"].location = (0, 0, 10.3 + 60 * K.seg(t, t_sep, t_sep + 1.6))
            flame(b, 0.0, t)
            K.hide(b["up"], t > t_sep + 1.6)
        for k, o in enumerate(S.splash):
            g = K.seg(t, t_fall1, t_fall1 + 0.8)
            K.hide(o, g <= 0.0)
            o.location = (4 + (0.9 + 2.0 * g) * math.cos(k), (0.9 + 2.0 * g) * math.sin(k), 0.3 + 2.5 * math.sin(math.pi * g))
        bl = b["root"].location
        tz = max(4.0, bl[2] + 3.0) if t < t_fall1 else 4.0
        tx = bl[0] if t < t_fall1 else 4.0
        K.cam_look((tx - 6.0, -30.0, tz + 1.0), (tx, 0, tz), lens=28)
    add(T.l0(1), bp, ap, "past", SKY)

    # today: the path out and back
    def apa(S, u, lt, t):
        path_anim(S, T, t)
        K.cam_path(u, P((-3, 0, 13.0), 44, -4, 4, 28), P((-3, 0, 13.0), 42, 4, 4, 28))
    add(T.l0(3), path_scene, apa, "path", HIGH)

    # grid fins open
    def bf(S):
        S.b = booster("fb", (0, 0, 20.0))
        S.anchors.update(fin=(0.0, -0.8, 29.6))

    def af(S, u, lt, t):
        z = 20.0 - 2.0 * u
        S.b["root"].location = (0, 0, z)
        S.b["root"].rotation_euler = (0, 0.04 * math.sin(1.3 * t), 0)
        fins(S.b, K.seg(t, T.w(6, 1), T.w(6, 1) + 0.9), wig=0.12 * K.seg(t, T.w(6, 4), T.l1(6)) * math.sin(5 * t))
        flame(S.b, 0.0, t)
        S.anchors.update(fin=(0.0, -0.8, z + 9.6))
        K.cam_look((7.0, -9.0, z + 11.5), (0, 0, z + 8.6), lens=28)
    add(T.l0(6), bf, af, "fins", HIGH)

    # landing burn, speed to zero, legs out, stand
    def bl(S):
        K.box("ground", (0, 0, -0.3), (200, 200, 0.6), "sand")
        pad("lpad", (0, 0, 0), 12.0)
        S.b = booster("lb", (0, 0, 24.0))
        S.puffs = [PR.cloud_puff("lp%d" % k, (x, y, 0.8), 0.9) for k, (x, y) in
                   enumerate(((-3.5, 1.0), (3.6, 0.5), (-2.0, -2.5), (2.4, -2.6)))]
        S.anchors.update(legA=(0, -0.8, 1.2))

    def al(S, u, lt, t):
        t_td = T.w(9, 3)
        s = K.seg(t, T.l0(7), t_td)
        z = FOOT + 24.0 * (1 - s) ** 2
        S.b["root"].location = (0, 0, z)
        fins(S.b, 1.0)
        legs(S.b, K.seg(t, T.w(9, 0), T.w(9, 2) + 0.2))
        on = T.w(7, 2) <= t < t_td
        flame(S.b, (0.6 + 0.4 * K.seg(t, T.w(7, 2), T.w(7, 2) + 0.4)) if on else 0.0, t)
        for k, p in enumerate(S.puffs):
            g = K.seg(t, t_td - 1.0 + 0.1 * k, t_td + 1.0)
            K.hide(p, g <= 0.0)
            p.scale = (0.4 + 0.9 * g,) * 3
        if t < T.l0(9):
            K.cam_look((9.0, -24.0, 3.0), (0, 0, z + 3.0), lens=28)
        else:
            K.cam_path(K.seg(t, T.l0(9), T.l1(9)), P((0, 0, 3.6), 17, -24, 6, 28), P((0, 0, 3.6), 15, -10, 8, 28))
    add(T.l0(7), bl, al, "land", SKY)

    # landing on a ship at sea
    def bs(S):
        K.PAL.update(deck=(0.42, 0.44, 0.48))
        K.box("sea", (0, 0, -0.4), (300, 300, 0.6), "water")
        K.box("hull", (0, 0, 0.3), (16, 10, 1.4), "dark")
        K.box("deck", (0, 0, 1.05), (15.6, 9.6, 0.1), "deck")
        pad("spad", (0, 0, 1.0), 8.0)
        for x in (-7.4, 7.4):
            K.box("wall%d" % (x > 0), (x, 0, 1.6), (0.4, 9.6, 1.0), "yellow")
        S.b = booster("sb", (0, 0, 24.0))
        legs(S.b, 1.0)
        fins(S.b, 1.0)
        S.anchors.update(ship=(0, -5.0, 2.5))

    def as_(S, u, lt, t):
        t_td = T.w(10, 5) + 0.2
        s = K.seg(t, T.l0(10), t_td)
        z = 1.2 + FOOT + 22.0 * (1 - s) ** 2
        S.b["root"].location = (0, 0, z)
        flame(S.b, 1.0 if t < t_td else 0.0, t)
        K.cam_path(u, P((0, 0, 5.0), 34, -30, 16, 28), P((0, 0, 4.0), 30, -16, 14, 28))
    add(T.l0(10), bs, as_, "ship", SKY)

    # the computer corrects the flight many times a second
    def bc(S):
        S.b = booster("cb", (0, 0, 0.0))
        legs(S.b, 0.0)
        fins(S.b, 1.0)
        S.al = PR.arrow3d("arL", (-4.2, -0.6, 4.0), (-1.4, -0.6, 4.0), "yellow", r=0.16, head=0.55)
        S.ar = PR.arrow3d("arR", (4.2, -0.6, 4.0), (1.4, -0.6, 4.0), "yellow", r=0.16, head=0.55)
        S.ring = K.torus("tgt", (0, 0, -9.0), 2.2, 0.15, "lime", seg=36, rseg=8)
        S.anchors.update(cpu=(0, -0.6, 11.5))

    def ac(S, u, lt, t):
        f = 1.0 + 1.5 * K.seg(t, T.l0(12), T.w(12, 4))
        psi = 0.12 * math.sin(2.3 * f * t) * (1.0 - 0.6 * K.seg(t, T.l0(12), T.l1(12)))
        S.b["root"].rotation_euler = (0, psi, 0)
        S.b["root"].location = (0, 0, -0.6 * u)
        flame(S.b, 0.9, t, gimbal=-1.8 * psi)
        K.hide(S.al, psi >= 0.0)
        K.hide(S.ar, psi < 0.0)
        K.cam_path(u, P((0, 0, 4.2), 31, -10, 4, 28), P((0, 0, 4.0), 29, 8, 4, 28))
    add(T.l0(11), bc, ac, "computer", HIGH)

    # reused boosters, a mark for every flight
    def br(S):
        K.box("floor", (0, 0, -0.3), (80, 80, 0.6), "conc_d")
        S.bs = [booster("rb%d" % k, (x, 1.5 * abs(k - 1), FOOT), soot=True) for k, x in enumerate((-3.6, 0.0, 3.6))]
        for b in S.bs:
            legs(b, 1.0)
            fins(b, 1.0)
            flame(b, 0.0, 0.0)
        S.marks = []
        for i in range(22):
            row, col = divmod(i, 6)
            x = -0.3 + 0.12 * col
            y = -math.sqrt(0.62 ** 2 - x * x)
            S.marks.append(K.box("mk%d" % i, (x, y, FOOT + 7.9 - 0.55 * row), (0.05, 0.05, 0.4), "ink"))
        S.anchors.update(marks=(0.0, -0.7, FOOT + 8.6))

    def ar(S, u, lt, t):
        for i, m in enumerate(S.marks):
            K.hide(m, t < T.w(13, 3) + 0.08 * i)
        K.cam_path(u, P((0, 0, 5.4), 29, -16, 6, 28), P((0, 0, 7.4), 15, -4, 4, 28))
    add(T.l0(13), br, ar, "reuse", HALL)

    # teaser: handshakes at a party
    def bt(S):
        K.box("floor", (0, 0, -0.3), (60, 60, 0.6), "wood")
        cols = ["orange", "teal", "pink", "purple", "lime"]
        S.p = []
        for k in range(5):
            a = math.pi / 2 + 2 * math.pi * k / 5
            x, y = 2.6 * math.cos(a), 2.6 * math.sin(a)
            bn = K.Bean("g%d" % k, (x, y, 0), body=cols[k], h=0.95, rot=a - math.pi / 2)
            S.p.append((bn, (x, y, 1.0)))
        S.lines = []
        for i in range(5):
            for j in range(i + 1, 5):
                S.lines.append(K.cyl_between("hs%d%d" % (i, j), S.p[i][1], S.p[j][1], 0.05, "yellow"))
        S.anchors.update(mid=(0, 0, 2.6))

    def at(S, u, lt, t):
        for k, (bn, _) in enumerate(S.p):
            bn.pose(t, arms=(0.9, 0.25), brow=0.4, mouth=0.4)
        t0 = T.w(14, 5)
        for i, o in enumerate(S.lines):
            K.hide(o, t < t0 + 0.12 * i)
        K.cam_path(u, P((0, 0, 0.8), 13, -20, 30, 28), P((0, 0, 0.8), 11.5, -6, 32, 28))
    add(T.w(14, 2), bt, at, "teaser", ROOM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="يهبط واقفا!", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="emoji", t0=T.w(0, 4), t1=T.l1(0) + 0.1, code="1f680", x=0.8, y=0.2, size=140)
    add(type="emoji", t0=T.w(1, 4), t1=T.l1(1) + 0.1, code="274c", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="ملايين الدولارات", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="emoji", t0=T.w(2, 5), t1=T.l1(2) + 0.1, code="1f4b8", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="المرحلة الأولى", x=0.5, y=0.13, size=100, bg=W_)
    add(type="emoji", t0=T.w(4, 3), t1=T.l1(4) + 0.1, code="1f501", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="تخفف سرعتها", x=0.5, y=0.13, size=100, bg=B)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="الزعانف الشبكية", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="للمرة الأخيرة", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="السرعة 0", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="4", x=0.5, y=0.13, size=130, bg=Y_)
    add(type="emoji", t0=T.w(10, 5), t1=T.l1(10) + 0.1, code="1f6a2", x=0.5, y=0.13, size=140)
    add(type="emoji", t0=T.w(11, 3), t1=T.l1(11) + 0.1, code="1f4bb", anchor="cpu", dy=-40, size=140)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.1, text="عشرات المرات كل ثانية", x=0.5, y=0.13, size=90, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.1, text="أكثر من عشرين مرة", x=0.5, y=0.13, size=95, bg=G_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 2), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 2), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 2), t1=T.l1(14) + 0.6, text="كم عدد المصافحات؟", x=0.42, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(14, 6), t1=T.l1(14) + 0.6, code="1f91d", x=0.75, y=0.14, size=140)
    return O


def sfx(T):
    return [("rumble", 0.0, -8), ("thud", T.l1(0) - 0.3, -4), ("rumble", T.l0(1), -10), ("whoosh", T.w(1, 5), -6),
            ("splash", T.w(2, 3), -6), ("coins", T.w(2, 5), -8), ("rumble", T.l0(3), -12), ("whoosh", T.w(3, 4), -8),
            ("whoosh", T.w(4, 3), -6), ("fizz", T.w(5, 1), -8), ("clang", T.w(6, 1) + 0.6, -8),
            ("rumble", T.w(7, 2), -8), ("ding", T.w(8, 3)), ("thud", T.w(9, 3), -4), ("pop", T.w(9, 2)),
            ("splash", T.w(10, 5), -10), ("pop", T.w(11, 3)), ("tick", T.w(12, 4)), ("tick", T.w(12, 4) + 0.15),
            ("tick", T.w(12, 4) + 0.3), ("tick", T.w(12, 4) + 0.45), ("ding", T.w(13, 5)), ("ding", T.l0(14)),
            ("whoosh", T.w(14, 2), -6), ("pop", T.w(14, 6))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the old-rocket loss; a stop right before the last burn; lifted when it stands."""
    return [("muffle", T.l0(1), T.l1(2)), ("cut", T.l1(6), T.l0(7)), ("lift", T.w(9, 3), T.l1(9) + 0.5)]
