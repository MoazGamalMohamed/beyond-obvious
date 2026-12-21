"""FS-Q010 «لغز المفاتيح الثلاثة» — three switches outside a closed room, one of them lights the bulb inside;
you may go in only once.

Answer: switch 1 on for a few minutes, then off; switch 2 on; go in. Lit -> switch 2. Dark but warm -> switch 1
(it was on long enough to heat the bulb). Dark and cold -> switch 3.

Cut-away house seen from the front (camera at -y): the hallway with the switch plate on the left (x < 0), the
partition wall with the door at x = 0, the room with the hanging bulb on the right (x > 0).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ثلاثة", "مفاتيح", "ومصباح", "مغلق", "يضيء", "ترى", "تحرك", "مرة", "الحل", "الأول", "بضع",
             "دقائق", "الثاني", "مضيئا", "فالمسه", "ساخنا", "باردا", "الثالث", "الحرارة", "الضوء", "القلب"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
HOUSE = {"bg": "grad:ffd9a0:f59a6a", "clouds": False, "vignette": 0.2}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
SWX = [-4.2, -3.2, -2.2]                 # the three switches (1 on the right: read right-to-left)
BULB = (3.2, 0.0, 3.6)


def world(S):
    K.box("floor", (0, 0, -0.25), (30, 14, 0.5), "wood")
    K.box("back_l", (-4.0, 3.2, 3.0), (8.0, 0.4, 6.0), "cream")
    K.box("back_r", (4.0, 3.2, 3.0), (8.0, 0.4, 6.0), "pink")
    # partition wall at x = 0 with a door opening (one solid)
    pts = [(-3.0, 0.0), (-0.9, 0.0), (-0.9, 4.0), (0.9, 4.0), (0.9, 0.0), (3.0, 0.0), (3.0, 6.0), (-3.0, 6.0)]
    K.poly_prism("partition", pts, 0.4, "cream", loc=(0, 0.2, 0), rot=(0, 0, math.pi / 2))
    S.door = K.empty("doorh", (0.0, -0.85, 0.0))
    K.box("door", (0, 0.85, 2.0), (0.14, 1.7, 3.9), "wood_d", parent=S.door)
    K.sphere("knob", (-0.12, 1.45, 2.0), 0.09, "gold", parent=S.door)
    # switch plate (switches 1, 2, 3 from right to left)
    K.box("plate", (-3.2, 2.97, 2.6), (3.0, 0.06, 1.1), "white")
    S.sw = []
    for k in range(3):
        h = K.empty("swh%d" % k, (SWX[2 - k], 2.9, 2.6))
        K.box("sw%d" % k, (0, -0.06, 0), (0.42, 0.14, 0.62), "dark", parent=h)
        S.sw.append(h)
        S.anchors["s%d" % k] = (SWX[2 - k], 2.8, 3.5)
    # the bulb on its cord
    K.cyl_between("cord", (BULB[0], BULB[1], 6.0), (BULB[0], BULB[1], BULB[2] + 0.45), 0.04, "dark")
    K.cyl("socket", (BULB[0], BULB[1], BULB[2] + 0.4), 0.18, 0.3, "grey")
    S.bulb = K.sphere("bulb", BULB, 0.38, "white", scale=(1, 1, 1.15), seg=20, rings=12)
    S.glow = K.sphere("glow", BULB, 0.95, "yellow", seg=20, rings=12)
    K.hide(S.glow)
    K.box("table", (5.4, 1.4, 0.6), (1.6, 1.2, 1.2), "wood_d")
    S.man = K.Bean("man", (-4.9, -0.6, 0), body="blue", h=1.15, hair="black", rot=math.pi * 0.8)
    S.anchors.update(bulb=(BULB[0], 0, BULB[2] + 1.0), door=(0, -0.5, 4.6), man=S.man.head, hall=(-3.5, 0, 5.4))


def set_sw(S, k, on):
    S.sw[k].rotation_euler = (0.5 if on else -0.5, 0, 0)


def set_bulb(S, state):
    """state: on / warm / cold."""
    K.hide(S.glow, state != "on")
    S.bulb.data.materials[0] = K.mat({"on": "yellow", "warm": "orange", "cold": "white"}[state])
    S.glow.scale = (1, 1, 1)


def walk(S, p0, p1, u, t, face0, face1):
    u = K.clamp(u)
    e = K.ease(u)
    S.man.root.location = (p0[0] + (p1[0] - p0[0]) * e, p0[1] + (p1[1] - p0[1]) * e, 0)
    S.man.root.rotation_euler.z = face0 + (face1 - face0) * e
    mv = 0 < u < 1
    S.man.pose(t, hop=0.08 if mv else 0, arms_fwd=(0.4 * math.sin(t * 9), -0.4 * math.sin(t * 9)) if mv else (0, 0))


def story(S, T, t):
    """switches, door, man and bulb over the whole episode."""
    on = [False, False, False]
    if T.w(4, 3) <= t < T.l1(4):                           # playing with the switches
        ph = int((t - T.w(4, 3)) * 3)
        on = [ph % 3 == 0, ph % 3 == 1, ph % 3 == 2]
    if T.w(7, 1) <= t < T.w(8, 1):
        on[0] = True
    if t >= T.w(8, 3):
        on[1] = True
    for k in range(3):
        set_sw(S, k, on[k])
    # the man: at the switches, then through the door to the bulb
    if t < T.w(8, 5):
        walk(S, (-4.9, -0.6), (-3.2, 1.6), K.seg(t, T.w(4, 0), T.w(4, 3)), t, math.pi * 0.8, math.pi)
        if T.w(7, 4) <= t < T.w(8, 1):
            S.man.pose(t, look=(0.6, 0.6), arms=(0.25, 0.25), brow=0.4)
    else:
        if t < T.l1(8):
            walk(S, (-3.2, 1.6), (-1.0, -0.6), K.seg(t, T.w(8, 5), T.w(8, 5) + 0.5), t, math.pi, math.pi * 1.5)
            if t > T.w(8, 5) + 0.5:
                walk(S, (-1.0, -0.6), (2.4, -0.4), K.seg(t, T.w(8, 5) + 0.5, T.l1(8)), t, math.pi * 1.5, math.pi * 1.6)
        else:
            S.man.root.location = (2.4, -0.4, 0)
            S.man.root.rotation_euler.z = math.pi * 1.6
            touch = T.w(10, 3) <= t < T.l1(12)
            S.man.pose(t, arms=(0.25, 2.6 if touch else 0.3), arms_fwd=(0, 0.6 if touch else 0), look=(0.6, 1.0),
                       brow=0.8 if T.l0(9) <= t < T.l1(9) else 0.0, mouth=0.4 if T.l0(9) <= t < T.l1(9) else 0)
    door = K.seg(t, T.w(8, 5), T.w(8, 5) + 0.5) if t < T.l1(8) else (1 - K.seg(t, T.l1(8), T.l1(8) + 0.4))
    S.door.rotation_euler = (0, 0, -1.4 * K.ease(door))
    # the bulb: lit in the first look; then the three cases of the solution
    if t < T.l0(4):
        set_bulb(S, "on" if T.w(2, 6) <= t < T.l1(2) else "cold")
    elif t < T.l0(9):
        set_bulb(S, "cold")
    elif t < T.l0(10):
        set_bulb(S, "on")
    elif t < T.l0(12):
        set_bulb(S, "warm")
    else:
        set_bulb(S, "cold")


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def b(S):
        world(S)

    def a0(S, u, lt, t):
        K.cam_path(u, P((-3.2, 2.0, 2.6), 7.5, -4, 6, 28), P((-3.2, 2.0, 2.6), 6.5, 6, 4, 28))
        story(S, T, t)
    add(0.0, b, a0, "hook", HOUSE)

    def a1(S, u, lt, t):
        K.cam_path(u, P((-0.6, 0.6, 2.6), 26, -6, 22, 28), P((-0.4, 0.6, 2.6), 23, 5, 16, 28))
        story(S, T, t)
    add(T.l0(1), b, a1, "house", HOUSE)

    def a3(S, u, lt, t):
        K.cam_path(u, P((-4.0, 0.8, 2.4), 12, -24, 6, 28), P((-3.6, 0.8, 2.4), 11, -12, 6, 28))
        story(S, T, t)
    add(T.l0(3), b, a3, "hall", HOUSE)

    def a5(S, u, lt, t):
        K.cam_path(u, P((-0.5, 0, 2.4), 12, -40, 8, 28), P((-0.5, 0, 2.4), 10, -25, 6, 28))
        story(S, T, t)
    add(T.l0(5), b, a5, "door", HOUSE)

    def a6(S, u, lt, t):
        K.cam_orbit((-0.5, 0.6, 2.6), 26 - 2 * u, -8 + 14 * u, 24, 28)
        story(S, T, t)
    add(T.w(6, 4), b, a6, "pause", DARK)

    def a7(S, u, lt, t):
        if t < T.w(8, 5):
            K.cam_path(K.seg(t, T.l0(7), T.w(8, 5)), P((-3.2, 1.0, 2.6), 9, -15, 6, 28), P((-3.2, 1.0, 2.6), 8, 0, 6, 28))
        elif t < T.l0(9):
            K.cam_path(K.seg(t, T.w(8, 5), T.l0(9)), P((0.5, 0, 2.6), 16, -10, 6, 28), P((1.5, 0, 2.6), 14, 5, 6, 28))
        else:
            K.cam_path(K.seg(t, T.l0(9), T.l1(13)), P((3.0, 0, 2.8), 9, -15, 6, 28), P((3.0, 0, 2.8), 8, 10, 6, 28))
        story(S, T, t)
    add(T.l0(7), b, a7, "solve", HOUSE)

    # 14 tomorrow: a pencil and its core
    def b14(S):
        K.box("desk", (0, 0, -0.3), (30, 30, 0.6), "wood")
        S.pen = K.empty("pen", (0, 0, 0.6))
        r = 0.6
        pts = [(r * math.cos(math.pi / 3 * k + math.pi / 6), r * math.sin(math.pi / 3 * k + math.pi / 6)) for k in range(6)]
        K.poly_prism("pen_body", pts, 8.0, "yellow", parent=S.pen)
        K.cyl("pen_tip", (0, -4.6, 0), 0.6, 1.2, "wood", parent=S.pen, rot=(math.pi / 2, 0, 0), r2=0.12)
        K.cyl("pen_core", (0, -5.3, 0), 0.12, 0.3, "ink", parent=S.pen, rot=(math.pi / 2, 0, 0), r2=0.02)
        K.cyl("pen_eraser", (0, 4.3, 0), 0.6, 0.6, "pink", parent=S.pen, rot=(math.pi / 2, 0, 0))
        S.anchors["pen"] = (0, 0, 2.2)
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, -1.5, 0.6), 13, 60, 22, 28), P((0, -1.5, 0.6), 11, 35, 16, 28))
        S.pen.rotation_euler = (0, 0, 0.3 * math.sin(t * 1.5))
    add(T.w(14, 4), b14, a14, "teaser", HOUSE)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="أي مفتاح يضيء المصباح؟", x=0.5, y=0.12, size=100, fill=Y)
    for k in range(3):
        add(type="card", t0=T.w(0, 2) + 0.15 * k, t1=T.l1(0) + 0.1, text=str(k + 1), anchor="s%d" % k, size=95, bg=W_)
        add(type="card", t0=T.w(7, 0), t1=T.l1(8) + 0.1, text=str(k + 1), anchor="s%d" % k, size=90,
            bg=Y if k == 0 else (G if k == 1 else W_))
    add(type="emoji", t0=T.w(1, 0), t1=T.l1(1) + 0.1, code="1f4a1", anchor="bulb", dy=-20, size=110)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="مغلق", anchor="door", size=95, bg=R)
    add(type="emoji", t0=T.w(3, 3), t1=T.l1(3) + 0.1, code="274c", x=0.5, y=0.14, size=140)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="مرة", anchor="door", size=110, bg=Y)
    add(type="emoji", t0=T.w(6, 4), t1=T.l1(6) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(6, 6), t1=T.l1(6) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y)
    add(type="card", t0=T.l0(7), t1=T.w(7, 2), text="الحل", x=0.5, y=0.13, size=125, bg=R)
    add(type="emoji", t0=T.w(7, 5), t1=T.l1(7) + 0.1, code="23f3", x=0.5, y=0.14, size=140)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="بضع دقائق", x=0.5, y=0.25, size=95, bg=W_)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="2", anchor="bulb", dy=-140, size=120, bg=G)
    add(type="emoji", t0=T.w(10, 3), t1=T.l1(10) + 0.1, code="1f590_fe0f", anchor="bulb", dx=120, dy=-40, size=110)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="1f321", x=0.3, y=0.14, size=130)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="ساخن", x=0.6, y=0.14, size=105, bg=(255, 160, 90))
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="1", anchor="bulb", dy=-140, size=120, bg=Y)
    add(type="emoji", t0=T.w(12, 2), t1=T.l1(12) + 0.1, code="1f9ca", x=0.3, y=0.14, size=130)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="بارد", x=0.6, y=0.14, size=105, bg=B)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="3", anchor="bulb", dy=-140, size=120, bg=W_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="الحرارة", x=0.5, y=0.14, size=115, bg=(255, 160, 90))
    add(type="emoji", t0=T.w(13, 4), t1=T.l1(13) + 0.1, code="2705", x=0.8, y=0.14, size=110)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: قلم الرصاص", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("tick", T.w(0, 2)), ("tick", T.w(0, 2) + 0.15), ("tick", T.w(0, 2) + 0.3),
            ("ding", T.w(1, 0)), ("thud", T.w(1, 5), -6), ("ding", T.w(2, 6)), ("boing", T.w(3, 3)),
            ("tick", T.w(4, 3)), ("tick", T.w(4, 3) + 0.33), ("tick", T.w(4, 3) + 0.66), ("pop", T.w(5, 2)),
            ("sting", T.w(6, 4)), ("stamp", T.l0(7)), ("tick", T.w(7, 1)), ("tick", T.w(8, 1)), ("tick", T.w(8, 3)),
            ("whoosh", T.w(8, 5), -6), ("ding", T.w(9, 6)), ("pop", T.w(10, 3)), ("fizz", T.w(11, 2), -8),
            ("ding", T.w(11, 4)), ("pop", T.w(12, 2)), ("ding", T.w(12, 5)), ("coins", T.w(13, 3), -4), ("ding", T.l0(14))]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled during the thinking pause; a stop before the answer; lifted at 'heat, not light'."""
    return [("muffle", T.w(6, 4), T.l1(6)), ("cut", T.l1(6), T.l0(7)), ("lift", T.l0(13), T.l1(13))]
