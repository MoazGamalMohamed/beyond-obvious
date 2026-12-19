"""FS-Q002 «المزارع والذئب والخروف والعشب» — the classic river-crossing puzzle (Alcuin of York, 9th c.).

Logic (checked): wolf alone with sheep -> sheep eaten; sheep alone with grass -> grass eaten; wolf + grass are safe.
Solution in 7 crossings: sheep over, back alone, wolf over, SHEEP BACK, grass over, back alone, sheep over.
Starting with the wolf leaves sheep + grass; starting with the grass leaves wolf + sheep: both fail.
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["ذئب", "وخروف", "عشب", "الذئب", "الخروف", "العشب", "بالخروف", "بالذئب", "بالعشب", "سالمين", "الحيلة",
             "يعيد", "سبع", "رحلات", "تراجعا", "الوحيد", "السر", "التعليقات", "تابعنا", "خليفة"]

P = lambda target, dist, yaw, pitch, lens=32: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "sky", "sun": (0.4, -0.7, 0.6)}
WARM = {"bg": "sunset", "sun": (-0.6, 0.5, 0.25), "sat": 1.2}
THINK = {"bg": "grad:1d3d7a:0b1a3a", "clouds": False, "vignette": 0.35}

BX = 5.0                                   # the boat lane (x)
NEAR = {"wolf": (-4.2, -7.6), "sheep": (-1.2, -8.0), "hay": (1.6, -7.4), "farmer": (5.0, -6.6)}
FAR = {k: (x, -y) for k, (x, y) in NEAR.items()}
BOAT_Y = {"N": -2.9, "F": 2.9}
HOP = 0.32


# ============================ cast ============================
def farmer(loc=(0, 0, 0), rot=0.0):
    f = K.Bean("farmer", loc, body="green", h=1.15, rot=rot, belt="wood_d", hair="wood_d")
    K.cyl("farmer_brim", (0, 0, 0.34 * 1.15), 0.62, 0.05, "yellow", parent=f.head)
    K.cyl("farmer_crown", (0, 0, 0.52 * 1.15), 0.34, 0.36, "yellow", parent=f.head)
    K.cyl("farmer_band", (0, 0, 0.42 * 1.15), 0.35, 0.1, "red", parent=f.head)
    return f


def cast(S, side0=None):
    side0 = side0 or {k: "N" for k in NEAR}
    S.wolf = PR.Quad("wolf", "wolf", s=0.9)
    S.sheep = PR.Quad("sheep", "sheep", s=0.85)
    S.hay = PR.hay("hay", s=0.9)
    S.far = farmer()
    S.boat = PR.boat("boat", (BX, BOAT_Y[side0["farmer"]], 0.0))
    S.side0 = side0
    S.roots = {"wolf": S.wolf.root, "sheep": S.sheep.root, "hay": S.hay, "farmer": S.far.root}
    S.trips = []


def bank(name, side):
    x, y = (NEAR if side == "N" else FAR)[name]
    return (x, y, 0.35)


def seat(name, by):
    return (BX, by + (1.25 if name == "farmer" else -0.9), 0.45)


def _arc(p0, p1, u, h=1.2):
    e = K.ease(u)
    return tuple(p0[i] + (p1[i] - p0[i]) * e for i in range(3))[:2] + (p0[2] + (p1[2] - p0[2]) * e + h * math.sin(math.pi * u),)


def boat_y(S, t):
    side = S.side0["farmer"]
    for who, t0, t1 in S.trips:
        dest = "F" if side == "N" else "N"
        if t < t0 + HOP:
            return BOAT_Y[side]
        if t < t1 - HOP:
            return K.mix(BOAT_Y[side], BOAT_Y[dest], K.ease(K.seg(t, t0 + HOP, t1 - HOP)))
        side = dest
    return BOAT_Y[side]


def where(S, name, t):
    """(position, moving) of one actor at time t from the shot's trip list."""
    side, fside = S.side0[name], S.side0["farmer"]
    for who, t0, t1 in S.trips:
        dest = "F" if fside == "N" else "N"
        if name in ("farmer", who):
            if t < t0:
                break
            if t < t0 + HOP:
                return _arc(bank(name, side), seat(name, BOAT_Y[side]), (t - t0) / HOP), True
            if t < t1 - HOP:
                return seat(name, boat_y(S, t)), True
            if t < t1:
                return _arc(seat(name, BOAT_Y[dest]), bank(name, dest), (t - t1 + HOP) / HOP), True
            side = dest
        elif t < t0:
            break
        fside = dest
    return bank(name, side), False


def place(S, t, skip=()):
    for n, r in S.roots.items():
        if n in skip:
            continue
        p, mv = where(S, n, t)
        r.location = p
    S.boat.root.location.y = boat_y(S, t)
    PR.row(S.boat, t, 1.0 if any(t0 + HOP <= t < t1 - HOP for _, t0, t1 in S.trips) else 0.2)
    S.wolf.walk(t, 0.0, head=0.06 * math.sin(t * 1.7))
    S.sheep.walk(t + 1, 0.0, head=0.05 * math.sin(t * 2.1), wag=0.5)
    S.far.pose(t, brow=0.2, arms=(0.3, 0.3), arms_fwd=(0.6 * math.sin(t * 6), 0.6 * math.sin(t * 6 + 3)) if
               any(t0 + HOP <= t < t1 - HOP for _, t0, t1 in S.trips) else (0, 0), look=(0, 0.2))


def eaten_puff(S, t, t0, at):
    """the cartoon 'gone!' puff: a white cloud pops where the eaten one stood."""
    if S.puff is None:
        S.puff = PR.cloud_puff("puff", at, s=0.02)
    g = K.seg(t, t0, t0 + 0.25)
    s = 0.8 * K.back_out(g) * (1 - K.seg(t, t0 + 0.9, t0 + 1.3))
    S.puff.scale = (max(0.02, s),) * 3
    S.puff.location = at


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))
    SOL = [("sheep", T.l0(7), T.w(7, 3)), (None, T.l0(8), T.w(8, 3)), ("wolf", T.w(8, 3), T.l1(8)),
           ("sheep", T.w(9, 7), T.l1(9)), ("hay", T.w(10, 5), T.l1(10)), (None, T.l0(11), T.w(11, 3)),
           ("sheep", T.w(11, 3), T.w(11, 7))]

    def world(S, trips=(), side0=None, seed=2):
        PR.river_scene(S, seed=seed)
        cast(S, side0)
        S.trips = list(trips)
        S.anchors.update(wolf=S.wolf.head, sheep=S.sheep.head, hay=S.hay, farmer=S.far.head, boat=S.boat.root)

    # 1 hook: the farmer, his three and a tiny boat
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0.5, -6, 1), 24, -24, 30, 28), P((0.5, -7, 1), 17, -6, 16, 28))
        place(S, t)
    add(0.0, b, a, "hook", DAY)

    for k, (who, tgt, yaw) in enumerate((("wolf", NEAR["wolf"], -20), ("sheep", NEAR["sheep"], 15),
                                         ("hay", NEAR["hay"], -15))):
        def b(S):
            world(S)
        def a(S, u, lt, t, who=who, tgt=tgt, yaw=yaw):
            K.cam_path(u, P((tgt[0], tgt[1], 1.1), 6.5, yaw, 8, 34), P((tgt[0], tgt[1], 1.1), 5.2, yaw * 0.5, 6, 34))
            place(S, t)
            if who == "wolf":
                S.wolf.jaw(0.5 + 0.5 * math.sin(lt * 5))
        add(T.w(0, 6 + k), b, a, "meet_" + who, DAY)

    # 5 the boat holds him and ONE more
    def b(S):
        world(S)
        S.ring = K.torus("seat_ring", (BX, BOAT_Y["N"] - 0.9, 0.5), 0.75, 0.09, "yellow")
    def a(S, u, lt, t):
        K.cam_path(u, P((BX, -3.5, 0.8), 9, -35, 30, 30), P((BX, -3.2, 0.8), 7, -20, 24, 30))
        place(S, t)
        S.ring.scale = (1 + 0.12 * math.sin(lt * 8),) * 3
    add(T.w(0, 10), b, a, "boat", DAY)

    # 6 if he leaves the wolf with the sheep...
    def b(S):
        world(S, side0={"wolf": "N", "sheep": "N", "hay": "F", "farmer": "F"})
        S.t_eat = T.w(1, 6)
    def a(S, u, lt, t):
        K.cam_path(u, P((-2.7, -7.8, 1), 11, -10, 12, 30), P((-2.4, -7.8, 1), 8, 0, 8, 30))
        place(S, t, skip=("wolf", "sheep"))
        c = K.seg(t, T.w(1, 2), S.t_eat)
        S.wolf.root.location = (NEAR["wolf"][0] + 1.8 * K.ease(c), NEAR["wolf"][1], 0.35)
        S.wolf.root.rotation_euler.z = 1.2
        S.wolf.walk(t, 0.6 if c < 1 else 0.0)
        S.wolf.jaw(K.seg(t, S.t_eat - 0.6, S.t_eat))
        gone = t >= S.t_eat + 0.12
        S.sheep.root.location = NEAR["sheep"] + (0.35,)
        S.sheep.root.rotation_euler.z = 0.15 * math.sin(t * 30) * (1 - c)
        S.sheep.root.scale = (0.02,) * 3 if gone else (0.85,) * 3
        if t >= S.t_eat:
            eaten_puff(S, t, S.t_eat, (NEAR["sheep"][0], NEAR["sheep"][1], 1.2))
    add(T.l0(1), b, a, "wolf_sheep", WARM)

    # 7 ...or the sheep with the grass
    def b(S):
        world(S, side0={"wolf": "F", "sheep": "N", "hay": "N", "farmer": "F"})
    def a(S, u, lt, t):
        K.cam_path(u, P((0.4, -7.6, 0.9), 9, 12, 12, 30), P((0.6, -7.6, 0.9), 7, 4, 8, 30))
        place(S, t, skip=("sheep",))
        c = K.seg(t, T.w(2, 1), T.w(2, 5))
        S.sheep.root.location = (NEAR["sheep"][0] + 1.6 * K.ease(c), NEAR["sheep"][1], 0.35)
        S.sheep.root.rotation_euler.z = -1.2 * K.ease(c)
        S.sheep.walk(t, 0.8 if c < 1 else 0.0, head=0.35 * K.seg(t, T.w(2, 5), T.w(2, 5) + 0.3))
        e = K.seg(t, T.w(2, 5), T.l1(2))
        S.hay.scale = (max(0.02, 0.9 * (1 - e)),) * 3
    add(T.l0(2), b, a, "sheep_hay", WARM)

    # 8 how does he cross with all three?
    def b(S):
        world(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 34, -8, 62, 30), P((0, -1, 0), 30, 6, 70, 30))
        place(S, t)
        S.far.pose(t, arms=(0.3, 2.6), brow=-0.6, look=(0.5 * math.sin(t * 3), 0.3), mouth=0.15)
    add(T.l0(3), b, a, "question", DAY)

    # 9-10 try the wolf first: the sheep eats the grass behind him
    def b(S):
        world(S, trips=[("wolf", T.l0(4), T.w(4, 3) + 0.6)])
    def a(S, u, lt, t):
        K.cam_path(u, P((2, 0, 1), 24, -28, 22, 30), P((2, 1, 1), 20, -16, 18, 30))
        place(S, t)
    add(T.l0(4), b, a, "try_wolf", DAY)

    def b(S):
        world(S, trips=[("wolf", T.l0(4) - 3, T.l0(4) - 1)])
    def a(S, u, lt, t):
        K.cam_path(u, P((0.3, -7.6, 0.9), 8, 10, 10, 30), P((0.3, -7.6, 0.9), 6.5, 2, 8, 30))
        place(S, t, skip=("sheep",))
        S.sheep.root.location = (NEAR["hay"][0] - 1.3, NEAR["hay"][1] - 0.2, 0.35)
        S.sheep.root.rotation_euler.z = -1.4
        S.sheep.walk(t, 0.0, head=0.35)
        S.hay.scale = (max(0.02, 0.9 * (1 - K.seg(t, T.w(4, 3), T.l1(4)))),) * 3
    add(T.w(4, 3), b, a, "fail_hay", WARM)

    # 11-12 try the grass first: the wolf eats the sheep
    def b(S):
        world(S, trips=[("hay", T.l0(5), T.w(5, 3) + 0.6)])
    def a(S, u, lt, t):
        K.cam_path(u, P((2, 0, 1), 24, 26, 22, 30), P((2, 1, 1), 20, 14, 18, 30))
        place(S, t)
    add(T.l0(5), b, a, "try_hay", DAY)

    def b(S):
        world(S, trips=[("hay", T.l0(5) - 3, T.l0(5) - 1)])
        S.t_eat = T.w(5, 4) + 0.2
    def a(S, u, lt, t):
        K.cam_path(u, P((-2.7, -7.8, 1), 8, -6, 10, 30), P((-2.5, -7.8, 1), 6.8, 2, 8, 30))
        place(S, t, skip=("wolf", "sheep"))
        c = K.seg(t, T.w(5, 3), S.t_eat)
        S.wolf.root.location = (NEAR["wolf"][0] + 1.8 * K.ease(c), NEAR["wolf"][1], 0.35)
        S.wolf.root.rotation_euler.z = 1.2
        S.wolf.walk(t, 0.6 if c < 1 else 0.0)
        S.wolf.jaw(K.seg(t, S.t_eat - 0.5, S.t_eat))
        S.sheep.root.location = NEAR["sheep"] + (0.35,)
        S.sheep.root.scale = (0.02,) * 3 if t >= S.t_eat + 0.12 else (0.85,) * 3
        if t >= S.t_eat:
            eaten_puff(S, t, S.t_eat, (NEAR["sheep"][0], NEAR["sheep"][1], 1.2))
    add(T.w(5, 3), b, a, "fail_sheep", WARM)

    # 13 pause and think: the board from above
    def b(S):
        world(S)
        S.q = [K.sphere("qdot%d" % i, (x, y, 3.2), 0.35, "yellow") for i, (x, y) in enumerate(list(NEAR.values())[:3])]
    def a(S, u, lt, t):
        K.cam_orbit((0, -5, 0), 20, 20 * u - 10, 70, 30)
        place(S, t)
        for i, o in enumerate(S.q):
            o.location.z = 3.2 + 0.25 * math.sin(t * 4 + i)
    add(T.l0(6), b, a, "think", dict(DAY, sat=0.9))

    # 14.. the solution, one shared world so every cut agrees on who is where
    def sol(S):
        world(S, trips=SOL)
    def a(S, u, lt, t):
        K.cam_path(u, P((2, -1, 1), 25, -26, 24, 30), P((2, 0, 1), 21, -14, 20, 30))
        place(S, t)
    add(T.l0(7), sol, a, "sol_sheep", DAY)

    def a(S, u, lt, t):    # the wolf doesn't care about grass
        K.cam_path(u, P((0.4, -7.6, 0.9), 9, 35, 12, 30), P((0.4, -7.6, 0.9), 7.5, 25, 9, 30))
        place(S, t, skip=("wolf",))
        S.wolf.root.location = (NEAR["hay"][0] - 1.6, NEAR["hay"][1] - 0.4, 0.35)
        S.wolf.root.rotation_euler.z = -1.2 + 2.4 * K.seg(t, T.w(7, 5), T.w(7, 6))
        S.wolf.walk(t, 0.0, head=0.25 * math.sin(t * 3))
    add(T.w(7, 3), sol, a, "wolf_bored", DAY)

    def a(S, u, lt, t):
        K.cam_path(u, P((3, 0, 1), 22, 24, 26, 30), P((3, 0, 1), 19, 10, 20, 30))
        place(S, t)
    add(T.l0(8), sol, a, "sol_wolf", DAY)

    def a(S, u, lt, t):    # the trick: on the far bank the wolf eyes the sheep; the farmer takes it BACK
        K.cam_path(u, P((-0.5, 6.5, 1), 13, 160, 22, 30), P((1, 5.5, 1), 15, 175, 26, 30))
        place(S, t)
        S.wolf.jaw(0.4 * K.seg(t, T.w(9, 3), T.w(9, 5)) * (1 - K.seg(t, T.w(9, 7), T.w(9, 7) + 0.3)))
        S.wolf.look(0.6 * K.seg(t, T.l0(9), T.w(9, 3)))
    add(T.l0(9), sol, a, "trick", WARM)

    def a(S, u, lt, t):
        K.cam_path(u, P((2, 0, 1), 26, -30, 30, 30), P((2, 0, 1), 22, -18, 24, 30))
        place(S, t)
    add(T.l0(10), sol, a, "sol_hay", DAY)

    def a(S, u, lt, t):
        K.cam_path(u, P((2, 1, 1), 24, 24, 26, 30), P((1, 3, 1), 20, 8, 20, 30))
        place(S, t)
        if t > T.w(11, 7):
            S.far.pose(t, hop=0.4, arms=(2.4, 2.4), brow=1, mouth=0.6)
            S.sheep.walk(t, 0.0, head=0.2 * math.sin(t * 8))
    add(T.l0(11), sol, a, "sol_done", DAY)

    # 20 the secret: going back looks like a retreat but is the only road — the 7 trips as arrows
    def b(S):
        PR.river_scene(S, trees=False, flowers=False)
        S.arrows = []
        cols = ["white", "dark", "orange", "red", "lime", "dark", "white"]
        for i in range(7):
            x = -9 + 3 * i
            d = 1 if i % 2 == 0 else -1
            ar = PR.arrow3d("trip%d" % i, (x, -4.0 * d, 0.6), (x + 0.4, 4.0 * d, 0.6), m=cols[i], r=0.22)
            ar.scale = (0.02,) * 3
            S.arrows.append(ar)
        S.anchors["back"] = (3.2, 0, 1.5)
    def a(S, u, lt, t):
        K.cam_orbit((0, 0, 0), 30, 0, 82, 30)
        for i, ar in enumerate(S.arrows):
            g = K.back_out(K.seg(t, T.l0(12) + 0.25 * i, T.l0(12) + 0.25 * i + 0.3))
            ar.scale = (max(0.02, g * (1 + 0.25 * math.sin(t * 7) * (i == 3) * (t > T.w(12, 4)))),) * 3
    add(T.l0(12), b, a, "secret", THINK)

    # 21 tomorrow: the tallest building in the world
    def b(S):
        K.box("ground", (0, 0, -0.5), (300, 300, 1), "sand")
        x = 0
        for k, (r, h) in enumerate(((5, 40), (4, 34), (3.2, 30), (2.4, 26), (1.6, 22), (0.9, 18), (0.35, 22))):
            K.cyl("tower%d" % k, (0, 30, x + h / 2), r, h, "glassb" if k % 2 == 0 else "metal", verts=6)
            x += h
        for i in range(14):
            a = 2 * math.pi * i / 14
            r = 22 + 6 * (i % 3)
            hh = 12 + 9 * ((i * 7) % 4)
            K.box("city%d" % i, (r * math.cos(a), 30 + r * math.sin(a), hh / 2), (6, 6, hh),
                  ("glassb", "metal", "stone", "cream")[i % 4])
        S.f = farmer((0, -2, 0))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 30, 25), 75, 0, 4, 24), P((0, 30, 70), 120, 12, 8, 24))
        S.f.pose(t, brow=1.0, mouth=0.4, look=(0, 1), arms=(0.4, 0.4))
    add(T.w(13, 4), b, a, "teaser", WARM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 6), text="هل يعبرون سالمين؟", x=0.5, y=0.14, size=120, fill=Y)
    add(type="card", t0=T.w(0, 6), t1=T.w(0, 7), text="ذئب", anchor="wolf", dy=-170, size=100, bg=(150, 160, 190))
    add(type="card", t0=T.w(0, 7), t1=T.w(0, 8), text="خروف", anchor="sheep", dy=-170, size=100, bg=W_)
    add(type="card", t0=T.w(0, 8), t1=T.w(0, 10), text="عشب", anchor="hay", dy=-190, size=100, bg=G)
    add(type="emoji", t0=T.w(0, 8) + 0.1, t1=T.w(0, 10), code="1f33e", x=0.8, y=0.14, size=150)
    add(type="card", t0=T.w(0, 11), t1=T.l1(0) + 0.1, text="له ولواحد فقط", x=0.5, y=0.14, size=100, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(1, 3), t1=T.l1(1), code="1f631", anchor="sheep", dy=-150, size=150)
    add(type="emoji", t0=T.w(1, 6), t1=T.l1(1) + 0.1, code="274c", x=0.8, y=0.15, size=170)
    add(type="emoji", t0=T.w(2, 5), t1=T.l1(2) + 0.1, code="274c", x=0.8, y=0.15, size=170)
    add(type="text", t0=T.l0(3), t1=T.l1(3) + 0.1, text="كيف يعبر بالثلاثة؟", x=0.5, y=0.14, size=115, fill=Y)
    add(type="emoji", t0=T.w(3, 1), t1=T.l1(3) + 0.1, code="1f914", anchor="farmer", dx=150, dy=-80, size=140)
    add(type="card", t0=T.l0(4), t1=T.w(4, 3), text="الذئب أولًا؟", x=0.5, y=0.14, size=105, bg=W_)
    add(type="emoji", t0=T.w(4, 4), t1=T.l1(4) + 0.1, code="274c", x=0.8, y=0.15, size=170)
    add(type="card", t0=T.l0(5), t1=T.w(5, 3), text="العشب أولًا؟", x=0.5, y=0.14, size=105, bg=G)
    add(type="emoji", t0=T.w(5, 4) + 0.2, t1=T.l1(5) + 0.1, code="274c", x=0.8, y=0.15, size=170)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 3), code="23f8", x=0.5, y=0.15, size=200)
    cd = (T.l1(6) - T.w(6, 3)) / 3
    for i, n in enumerate("321"):
        add(type="text", t0=T.w(6, 3) + i * cd, t1=T.w(6, 3) + (i + 1) * cd, text=n, x=0.5, y=0.15, size=240, fill=W_)
    add(type="card", t0=T.w(6, 7), t1=T.l1(6) + 0.1, text="اكتب الحل", x=0.5, y=0.27, size=100, bg=(255, 214, 40))
    add(type="emoji", t0=T.w(6, 7) + 0.1, t1=T.l1(6) + 0.1, code="1f447", x=0.5, y=0.36, size=130)
    add(type="card", t0=T.l0(7), t1=T.w(7, 3), text="الحل", x=0.5, y=0.14, size=140, bg=R, rot=-6)
    add(type="emoji", t0=T.w(7, 4), t1=T.l1(7) + 0.1, code="2705", x=0.8, y=0.15, size=160)
    trips = [T.l0(7), T.l0(8), T.w(8, 3), T.w(9, 7), T.w(10, 5), T.l0(11), T.w(11, 3)]
    ends = trips[1:] + [T.l1(11) + 0.1]
    for i, (a, b) in enumerate(zip(trips, ends)):
        add(type="card", t0=max(a, T.w(7, 3)) if i == 0 else a, t1=b, text="الرحلة %d" % (i + 1), x=0.24, y=0.86,
            size=75, bg=W_)
    add(type="card", t0=T.l0(9), t1=T.w(9, 7), text="الحيلة", x=0.5, y=0.14, size=130, bg=(255, 214, 40), rot=-5)
    add(type="emoji", t0=T.w(9, 7), t1=T.l1(9) + 0.1, code="1f504", x=0.5, y=0.15, size=200)
    add(type="text", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="7 رحلات", x=0.5, y=0.14, size=150, fill=Y)
    add(type="emoji", t0=T.w(11, 7), t1=T.l1(11) + 0.1, code="2728", x=0.8, y=0.24, size=150)
    add(type="card", t0=T.w(12, 2), t1=T.w(12, 6), text="تراجع؟", anchor="back", dy=-160, size=105, bg=R)
    add(type="card", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="الطريق الوحيد", anchor="back", dy=-160, size=100, bg=G)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=(255, 214, 40))
    add(type="emoji", t0=T.l0(13) + 0.1, t1=T.w(13, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدًا: برج خليفة", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    S = [("whoosh", 0.1), ("pop", T.w(0, 6)), ("pop", T.w(0, 7)), ("pop", T.w(0, 8)), ("ding", T.w(0, 11)),
         ("sting", T.w(1, 3)), ("pop", T.w(1, 6)), ("boing", T.w(1, 6) + 0.2), ("pop", T.w(2, 5)), ("boing", T.w(2, 6)),
         ("whoosh", T.l0(3)), ("splash", T.l0(4) + 0.4), ("boing", T.w(4, 4)), ("splash", T.l0(5) + 0.4),
         ("pop", T.w(5, 4) + 0.2), ("boing", T.w(5, 4) + 0.4), ("tick", T.w(6, 3)),
         ("countdown", T.w(6, 3)), ("countdown", T.w(6, 3) + (T.l1(6) - T.w(6, 3)) / 3),
         ("countdown", T.w(6, 3) + 2 * (T.l1(6) - T.w(6, 3)) / 3), ("stamp", T.l0(7)), ("ding", T.w(7, 4)),
         ("splash", T.l0(8) + 0.3), ("splash", T.w(8, 3) + 0.3), ("sting", T.l0(9)), ("whoosh", T.w(9, 7)),
         ("splash", T.w(10, 5) + 0.3), ("splash", T.l0(11) + 0.3), ("splash", T.w(11, 3) + 0.3), ("ding", T.w(11, 5)),
         ("ding", T.w(11, 7)), ("pop", T.w(12, 2)), ("ding", T.w(12, 6)), ("ding", T.w(13, 0)), ("riser", T.w(13, 4), -3)]
    S += [("pop", T.l0(12) + 0.25 * i, -6) for i in range(7)]
    S += [("riser", T.l0(7) - 2.6, -4)]
    return S


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the two wrong tries fail, muffled thinking time; dead stop, then full + lifted at «الحل»."""
    return [("muffle", T.l0(4), T.l0(6) - 0.1), ("muffle", T.l0(6), T.l0(7) - 0.7), ("cut", T.l0(7) - 0.7, T.l0(7)),
            ("lift", T.l0(7), T.l0(8)), ("lift", T.w(11, 5), T.l1(11))]
