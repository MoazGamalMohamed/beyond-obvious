"""FS-H058 «كيف تغلق بوابة عائمة نهرا كاملا» — the Maeslantkering, Rotterdam's storm surge barrier.

Facts (checked): the Maeslant barrier (in use since 1997) guards the Nieuwe Waterweg, the entrance to the port of
Rotterdam. Two hollow steel gates, each about 210 m long and 22 m high, rest in dry docks on the two banks. When a
storm surge of about 3 m is forecast, the docks are flooded, the gates float, and they are swung into the river on
truss arms that turn around huge ball joints (about 10 m across). Once the two gates meet in the middle, their hollow
compartments are filled with water and they sink onto a concrete sill on the river bed, closing the waterway. When
the storm is over, the water is pumped out, the gates float up and return to their docks. Two football pitches are
about 210 m long, so one gate is about the length of two pitches.
Sources: Rijkswaterstaat "Maeslant Barrier" (rijkswaterstaat.nl/en/projects/iconic-structures/maeslant-barrier);
Wikipedia "Maeslantkering"; Watersnoodmuseum "Maeslant Storm Surge Barrier".

Aerial shots: 1 unit = 10 m. River along y (the sea toward +y), banks at |x| > 18. Each gate turns about a pivot on
its bank; gate(f): f = 0 in the dock, 1 closed across the river (the two walls meet at x = 0).
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["عملاقتان", "ملعبي", "روتردام", "العاصفة", "تطفو", "وسط", "عشرة", "مجوفة", "تغوص", "قاع",
             "جدارا", "بالمضخات", "حوضها", "البطاقات"]

DAY = {"bg": "grad:7fc6ff:eaf6ff", "clouds": True, "sun": (0.4, -0.6, 0.55)}
STORM = {"bg": "grad:39455e:8c98ad", "clouds": True, "sun": (-0.2, -0.5, 0.3), "vignette": 0.3}
CUT = {"bg": "grad:5c6a85:b8c4d6", "clouds": False, "vignette": 0.3}
JOINT = {"bg": "grad:9fd8ff:ffffff", "clouds": True, "sun": (0.5, -0.5, 0.6)}
TABLE = {"bg": "grad:2b1f4a:5a3f8a", "clouds": False, "vignette": 0.3}

WALL = 24.0          # gate wall length (closed it spans x = 0 .. side * 24)
PIV = 24.0           # pivot x (on the bank), y = -22


def gate(name, piv=None, side=-1):
    """returns the root (at the pivot). Wall: hollow white box with ribs, held by a grey truss to the pivot ball."""
    piv = piv if piv is not None else (side * PIV, -22.0, 0.0)
    g = K.empty(name, piv)
    cx, cy = -side * WALL / 2, 22.0
    K.box(name + "_wall", (cx, cy, 1.0), (WALL, 1.2, 2.2), "white", parent=g, bevel=0.05)
    ribs = [K.box(name + "_rib%d" % k, (cx - WALL / 2 + 1.5 + 3.0 * k, cy - 0.66, 1.0), (0.25, 0.12, 2.1), "conc_d",
                  parent=g) for k in range(8)]
    K.join(ribs, name + "_ribs")
    arms = []
    for ex in (0.0, -side * WALL):
        for z in (0.1, 2.0):
            arms.append(K.cyl_between(name + "_a%d_%d" % (int(ex), int(z * 10)), (0, 0, 0.6), (ex, cy - 0.6, z),
                                      0.28, "grey", parent=g, verts=10))
    for k in range(1, 5):
        f = k / 5
        arms.append(K.cyl_between(name + "_x%d" % k, (0, 0, 0.6), (-side * WALL * f, cy - 0.6, 1.0), 0.16, "grey",
                                  parent=g, verts=8))
    K.join(arms, name + "_truss")
    K.sphere(name + "_ball", (0, 0, 0.6), 0.6, "steel_d", parent=g, seg=20, rings=12)
    return g


def set_gate(g, side, f, z=0.0):
    g.rotation_euler.z = math.radians(-side * 90.0 * (1 - f))
    g.location.z = z


def river(S, dock_fill=0.0, ships=True):
    K.box("river", (0, 0, -1.0), (36.0, 400.0, 2.0), "water")
    for sd in (-1, 1):
        # land around each dock (dock: |x| in 42..52, y in -27..5)
        K.box("land_in%d" % sd, (sd * 30.0, 0, -0.4), (24.0, 400.0, 2.0), "grass")
        K.box("land_out%d" % sd, (sd * 101.0, 0, -0.4), (98.0, 400.0, 2.0), "grass")
        K.box("land_dn%d" % sd, (sd * 47.0, -116.0, -0.4), (10.0, 178.0, 2.0), "grass")
        K.box("land_up%d" % sd, (sd * 47.0, 105.0, -0.4), (10.0, 200.0, 2.0), "grass")
        K.box("dockbed%d" % sd, (sd * 47.0, -11.0, -1.6), (10.0, 32.0, 0.4), "concrete")
        S["dockw%d" % sd] = K.box("dockw%d" % sd, (sd * 47.0, -11.0, -1.4), (10.0, 32.0, 0.2), "water")
        K.box("quay%d" % sd, (sd * 18.6, 0, 0.0), (1.2, 400.0, 1.4), "concrete")
    K.box("sill", (0, 0.0, -1.95), (36.0, 3.0, 0.1), "conc_d")
    if ships:
        S.ship = K.empty("ship", (6.0, -60.0, 0.0))
        K.box("hull", (0, 0, 0.3), (5.0, 26.0, 1.6), "red", parent=S.ship, bevel=0.2)
        K.box("deck", (0, 0, 1.15), (4.6, 24.0, 0.1), "conc_d", parent=S.ship)
        for k in range(5):
            K.box("cont%d" % k, (0, -9.0 + 4.2 * k, 1.9), (4.0, 3.8, 1.4), ("blue", "orange", "teal", "yellow",
                                                                             "green")[k], parent=S.ship)
        K.box("bridge", (0, 11.0, 2.4), (4.0, 2.4, 2.4), "white", parent=S.ship)


def set_dock(S, fill):
    for sd in (-1, 1):
        w = S["dockw%d" % sd]
        w.scale.z = 1.0 + 7.0 * fill
        w.location.z = -1.5 + 0.7 * fill


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def gates(S, f=0.0, z=-0.6):
        S.gl = gate("gl", side=-1)
        S.gr = gate("gr", side=1)
        set_gate(S.gl, -1, f, z)
        set_gate(S.gr, 1, f, z)

    # ---------------- two giant gates asleep in their docks; a gate is as long as two pitches ----------------
    def b0(S):
        river(S)
        gates(S)
        S.pitch = []
        for k in range(2):
            p = K.empty("pitch%d" % k, (-62.0, -21.0 + 10.6 * k + 5.3, -0.3))
            K.box("pg%d" % k, (0, 0, 0.62), (6.8, 10.4, 0.04), "green", parent=p)
            K.box("pl%d" % k, (0, 0, 0.66), (6.8, 0.12, 0.02), "white", parent=p)
            K.torus("pc%d" % k, (0, 0, 0.66), 0.9, 0.06, "white", parent=p, seg=28, rseg=4)
            S.pitch.append(p)
        S.anchors.update(gl=(-47.0, -10.0, 3.0), pitch=(-62.0, -10.0, 3.0), river=(0, 10.0, 3.0))

    def a0(S, u, lt, t):
        set_dock(S, 0.0)
        S.ship.location.y = -80.0 + 18.0 * lt
        on = t >= T.w(1, 3)
        for k, p in enumerate(S.pitch):
            K.hide(p, not on or t < T.w(1, 3) + 0.25 * k)
        if t < T.l0(1):
            K.cam_orbit((0.0, -10.0, 0.0), 150.0 - 20.0 * K.seg(t, 0, T.l1(0)), -90, 46, 28)
        else:
            f = K.ease(K.seg(t, T.l0(1), T.w(1, 3)))
            K.cam_orbit((K.mix(0.0, -55.0, f), -10.0, 0.0), K.mix(130.0, 75.0, f), -90, K.mix(46, 60, f), 28)
    add(0.0, b0, a0, "docks", DAY)

    def a2(S, u, lt, t):
        set_dock(S, 0.0)
        S.ship.location.y = -40.0 + 14.0 * lt
        K.hide(S.pitch[0], True)
        K.hide(S.pitch[1], True)
        K.cam_orbit((0.0, 0.0, 0.0), 190.0 - 20.0 * u, 150 - 20 * u, 32, 28)
    add(T.l0(2), b0, a2, "port", DAY)

    # ---------------- storm: the docks flood and the gates float ----------------
    def b3(S):
        river(S, ships=False)
        gates(S)
        S.anchors.update(gl=(-47.0, -10.0, 3.5), gr=(47.0, -10.0, 3.5))

    def a3(S, u, lt, t):
        fill = K.ease(K.seg(t, T.w(3, 3), T.l1(3)))
        set_dock(S, fill)
        fl = K.ease(K.seg(t, T.l0(4), T.l1(4)))
        for g, sd in ((S.gl, -1), (S.gr, 1)):
            set_gate(g, sd, 0.0, -0.6 + 0.6 * fl + 0.05 * math.sin(3 * t + sd) * fl)
        K.cam_orbit((-47.0, -10.0, 0.0), 70.0 - 6.0 * u, -70 + 10 * u, 38, 28)
    add(T.l0(3), b3, a3, "flood", STORM)

    # ---------------- the gates swing in and meet in the middle ----------------
    def a5(S, u, lt, t):
        set_dock(S, 1.0)
        f = K.ease(K.seg(t, T.l0(5), T.l1(5) - 0.2))
        for g, sd in ((S.gl, -1), (S.gr, 1)):
            set_gate(g, sd, f, 0.05 * math.sin(3 * t + sd))
        S.anchors["mid"] = (0, 0, 3.0)
        K.cam_orbit((0.0, -6.0, 0.0), 150.0 - 10.0 * u, -15 + 6 * u, 60, 28)
    add(T.l0(5), b3, a5, "swing", STORM)

    # ---------------- close-up: the ball joint (1 unit = 1 m here), a worker for scale ----------------
    def b6(S):
        K.box("ground", (0, 0, -0.1), (80, 80, 0.2), "concrete")
        K.box("socket", (0, 0, 2.0), (13.0, 13.0, 4.0), "conc_d", bevel=0.3)
        S.ball = K.sphere("bigball", (0, 0, 6.0), 5.0, "steel_d", seg=32, rings=20)
        for k in (-1, 1):
            K.cyl_between("armx%d" % k, (0, 0, 7.0), (k * 9.0, 30.0, 9.0), 1.1, "grey", verts=14)
        S.man = K.Bean("worker", (3.2, -5.6, 4.0), body="orange", h=0.9, hat="helmet", rot=math.radians(-25))
        S.anchors.update(ball=(0, 0, 12.0), man=(3.2, -5.6, 6.4))

    def a6(S, u, lt, t):
        S.man.pose(t, arms=(1.4, 0.3), brow=0.6, look=(-0.6, 0.8))
        K.cam_orbit((1.0, 0, 6.0), 34.0 - 4.0 * u, -24 + 12 * u, 12, 28)
    add(T.l0(6), b6, a6, "ball", JOINT)

    # ---------------- question: it floats... how can it close the river? ----------------
    def a7(S, u, lt, t):
        set_dock(S, 1.0)
        for g, sd in ((S.gl, -1), (S.gr, 1)):
            set_gate(g, sd, 1.0, 0.08 * math.sin(3 * t + sd))
        K.cam_orbit((0.0, 0.0, 0.5), 80.0 - 6.0 * u, -28 + 14 * u, 30, 28)
    add(T.l0(7), b3, a7, "question", STORM)

    # ---------------- cut-away across the gate: water in, it sinks onto the sill, a wall against the surge -------
    # here 1 unit = 1 m: river bed z = -17, gate 22 m high, 12 m thick, seen along x (sea toward +y)
    def b8(S):
        K.box("bed", (0, 0, -19.0), (8.0, 120.0, 4.0), "clayrock")
        K.box("sillc", (0, 0, -16.5), (8.0, 16.0, 1.0), "conc_d")
        S.g = K.empty("cg", (0, 0, 0))
        K.box("cg_front", (0, -5.6, 0), (8.0, 0.8, 22.0), "white", parent=S.g)
        K.box("cg_back", (0, 5.6, 0), (8.0, 0.8, 22.0), "white", parent=S.g)
        K.box("cg_bot", (0, 0, -10.6), (8.0, 10.4, 0.8), "white", parent=S.g)
        K.box("cg_top", (0, 0, 10.6), (8.0, 10.4, 0.8), "white", parent=S.g)
        K.box("cg_mid", (0, 0, 0), (8.0, 10.4, 0.5), "conc_d", parent=S.g)
        S.ballast = K.box("cg_water", (0, 0, -10.2), (7.6, 10.2, 1.0), "water", parent=S.g)
        S.anchors.update(hollow=(0, 0, 5.0), bed=(0, 0, -16.0), sea=(0, 30.0, 4.0))
        S.wave = [K.box("wv%d" % k, (0, 20.0 + 7.0 * k, 0.0), (8.2, 3.0, 1.2), "white") for k in range(4)]

    def a8(S, u, lt, t):
        fill = K.ease(K.seg(t, T.w(8, 1), T.l1(9)))
        S.ballast.scale.z = 1.0 + 19.0 * fill
        S.ballast.location.z = -10.7 + 10.0 * fill * 1.0
        sink = K.ease(K.seg(t, T.l0(9), T.l1(9)))
        S.g.location.z = K.mix(-1.0, -5.0, sink)
        surge = K.ease(K.seg(t, T.l0(10), T.l1(10)))
        sea_z = K.mix(0.0, 4.0, surge)
        for k, w in enumerate(S.wave):
            w.location = (0, 12.0 + 7.0 * k - 3.0 * ((t * 0.8) % 1.0), sea_z + 0.6 * math.sin(2 * t + k))
            K.hide(w, surge < 0.05)
        S.anchors["sea"] = (0, 30.0, sea_z + 4.0)
        return {"sea_z": sea_z}
    look8 = dict(CUT, water={"box": [-4.1, 4.1, -60.0, 60.0, -17.0, 0.0], "holes": [], "k": 30.0, "kd": 60.0})

    def a8w(S, u, lt, t):
        dyn = a8(S, u, lt, t)
        K.cam_orbit((0, 2.0, -3.0), 62.0 - 4.0 * u, -88, 4, 28)
        return dyn
    add(T.l0(8), b8, a8w, "sink", look8)

    # ---------------- the storm is over: pump out, float up, swing home ----------------
    def a11(S, u, lt, t):
        set_dock(S, 1.0)
        up = K.ease(K.seg(t, T.w(11, 2), T.l1(11)))
        back = K.ease(K.seg(t, T.l0(12), T.l1(12)))
        for g, sd in ((S.gl, -1), (S.gr, 1)):
            set_gate(g, sd, 1.0 - back, K.mix(-1.4, 0.0, up))
        K.cam_orbit((0.0, -6.0, 0.0), 150.0 - 10.0 * u, -10 - 6 * u, 60, 28)
    add(T.l0(11), b3, a11, "home", DAY)

    # ---------------- teaser: four cards on a table (FS-Q058) ----------------
    def bt(S):
        import ep_q058 as C
        C.table(S)

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 0.0), 10.0 - 1.0 * u, -6 + 6 * u, 55, 30)
    add(T.w(13, 2), bt, at, "teaser", TABLE)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="بوابتان عملاقتان", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="هولندا", x=0.5, y=0.21, size=100, bg=W_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="ملعبي كرة القدم", anchor="pitch", dy=-50, size=95, bg=G_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="ميناء روتردام", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="العاصفة", x=0.5, y=0.13, size=115, bg=R)
    add(type="card", t0=T.w(4, 0), t1=T.l1(4) + 0.1, text="تطفو", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="وسط النهر", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="عشرة أمتار", anchor="ball", dy=-40, size=105, bg=Y_)
    add(type="text", t0=T.l0(7), t1=T.l1(7) + 0.1, text="وهي تطفو؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="مجوفة", anchor="hollow", dy=-40, size=115, bg=W_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="قاع النهر", anchor="bed", dy=40, size=105, bg=Y_)
    add(type="card", t0=T.w(10, 1), t1=T.l1(10) + 0.1, text="جدارا", x=0.5, y=0.13, size=120, bg=G_)
    add(type="card", t0=T.w(11, 5), t1=T.l1(11) + 0.1, text="بالمضخات", x=0.5, y=0.13, size=110, bg=W_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="إلى حوضها", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 2), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.6, text="لغز البطاقات", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("pop", T.w(0, 3)), ("stamp", T.w(1, 3)), ("pop", T.w(2, 3)),
            ("rumble", T.l0(3), -8), ("pour", T.w(3, 3), -8), ("bubble", T.l0(4), -6), ("rumble", T.l0(5), -10),
            ("clang", T.l1(5) - 0.3), ("pop", T.w(6, 4)), ("sting", T.l0(7)), ("pour", T.w(8, 1), -6),
            ("thud", T.l1(9) - 0.4), ("splash", T.l0(10), -6), ("pump", T.w(11, 2), -8), ("whoosh", T.l0(12), -8),
            ("ding", T.l0(13)), ("pop", T.w(13, 2))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the storm, a cut before the question, lift as the gate becomes a wall."""
    return [("muffle", T.l0(3), T.l1(5)), ("cut", T.l0(7) - 0.4, T.l0(7)), ("lift", T.l0(10), T.l1(10))]
