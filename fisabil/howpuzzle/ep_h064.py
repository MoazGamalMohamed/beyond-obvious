"""FS-H064 «لماذا ترفع المدن ماءها فوق الأبراج» — the water tower (Apr 24).

Fact check (Dec 21 2026): a water tower stores treated water high above the area it serves; the weight of the
water column gives the pressure in the pipes (hydrostatic head: about 1 bar for every 10 m of height), so homes
below the water level get running water without a pump running at that moment. Pumps fill the tank mostly at
night when demand and electricity prices are low; at morning peak the tower supplies the demand, and during a
power cut it keeps supplying water until the tank runs low (USGS Water Science School "Water towers";
Practical Engineering, "How Do Water Towers Work?"; American Water Works Association material).

Cut-away scene, 1 unit = 1 m: tower on the left (tank floor at height H_T), a long pipe under the street to a
five-floor building on the right with a tap on every floor; the jet from a tap is drawn as a falling arc whose
reach grows with the height of the water above that tap (water only reaches floors below the tank level).
"""
import math

try:
    import kit3d as K
except ImportError:      # post.py imports this file outside Blender
    K = None

HIGHLIGHT = ["البرج", "الخزان", "الأرض", "مرتفع", "المرتفع", "يضغط", "الضغط", "مضخة", "المضخات", "ليلا", "أرخص",
             "الصنابير", "الكهرباء", "الدودة", "يتمدد"]

DAY = {"bg": "sky", "clouds": True, "sun": (0.5, -0.6, 0.6)}
CUT = {"bg": "grad:9fe0ff:fff4d6", "clouds": False, "vignette": 0.2}
NIGHT = {"bg": "grad:0b1030:2a2f6a", "clouds": False, "vignette": 0.4}
DAWN = {"bg": "grad:ff9a6a:ffe8b0", "clouds": True, "sun": (-0.4, -0.7, 0.25)}
DARK = {"bg": "grad:0e1430:28306a", "clouds": False, "vignette": 0.4}
GRASS = {"bg": "grad:8fe08a:f4ffd8", "clouds": False, "vignette": 0.25}

TX = 6.0           # tower x (right; the jets spray left, away from it)
FLOOR_H = 3.0
BX = -3.0          # building x
NDROP = 9
CX = (TX + BX) / 2 - 1.5   # centre of the wide shots


def tower(S, h_top=24.0, cut=False, level=1.0):
    """steel legs + riser (scaled together to set the height) and a round tank on top (cut open toward the
    camera when cut=True) with the water inside."""
    S.tower = g = K.empty("tower", (TX, 0, 0))
    S.tlegs = lg = K.empty("tlegs", (0, 0, 0), parent=g)
    for k in range(4):
        a = math.pi / 2 * k + math.pi / 4
        K.cyl_between("leg%d" % k, (3.2 * math.cos(a), 3.2 * math.sin(a), 0),
                      (2.2 * math.cos(a), 2.2 * math.sin(a), 24.0), 0.25, "grey", parent=lg)
    K.cyl_between("riser", (0, 0, 0), (0, 0, 24.0), 0.4, "steel", parent=lg)
    S.ttank = tk = K.empty("ttank", (0, 0, 24.0), parent=g)
    if cut:
        K.shell("tank", 3.5, 3.5, 6.0, 0.25, "teal", loc=(0, 0, 0), a0=0.0, a1=math.pi, cap="bottom", parent=tk)
        S.water = K.cyl("water", (0, 0.4, 0.2 + 2.8 * level), 3.2, 5.6 * level, "n2", verts=32, parent=tk)
    else:
        K.cyl("tank", (0, 0, 3.0), 3.5, 6.0, "teal", verts=36, parent=tk)
        K.cyl("roof", (0, 0, 6.4), 3.6, 0.8, "teal", r2=0.4, verts=36, parent=tk)
    set_height(S, h_top)
    S.anchors.update(tank=(TX, 0, h_top + 7.5), tank_mid=(TX - 4.0, 0, h_top + 3.0))
    return g


def set_height(S, h):
    S.tlegs.scale.z = max(0.01, h / 24.0)
    S.ttank.location.z = h


def set_level(S, level):
    S.water.dimensions = (6.4, 6.4, max(0.02, 5.6 * level))
    S.water.location.z = 0.2 + 2.8 * level


def building(S, floors=5):
    K.box("bld", (BX, 1.5, floors * FLOOR_H / 2), (6.0, 3.0, floors * FLOOR_H), "cream")
    S.taps = []
    for f in range(floors):
        z = f * FLOOR_H + 1.6
        K.box("fl%d" % f, (BX, -0.2, f * FLOOR_H), (6.2, 0.4, 0.2), "conc_d")
        K.cyl_between("tap%d" % f, (BX - 3.0, -0.2, z), (BX - 3.6, -0.2, z), 0.12, "steel")
        S.taps.append((BX - 3.6, -0.2, z))
    K.cyl_between("main", (TX, 0, -0.6), (BX + 0.5, 0, -0.6), 0.3, "steel")
    K.cyl_between("up", (BX + 0.5, 0, -0.6), (BX + 0.5, 0, floors * FLOOR_H - 1.0), 0.2, "steel")
    for f in range(floors):
        z = f * FLOOR_H + 1.6
        K.cyl_between("br%d" % f, (BX + 0.5, 0, z), (BX - 3.0, -0.2, z), 0.1, "steel")
    S.anchors.update(bld=(BX, 0, floors * FLOOR_H + 1.5), top_tap=(BX - 4.0, -0.2, (floors - 1) * FLOOR_H + 2.6))


def jets(S):
    S.drops = [[K.sphere("dr%d_%d" % (f, i), (0, 0, 0), 0.16, "n2", seg=8, rings=6) for i in range(NDROP)]
               for f in range(len(S.taps))]


def set_jets(S, water_top, t, on=True):
    """each tap: horizontal speed ~ sqrt(height of water above it); no jet if the tap is above the water."""
    for f, (x, y, z) in enumerate(S.taps):
        head = water_top - z
        v = math.sqrt(max(0.0, head)) * 0.9 if on else 0.0
        for i, d in enumerate(S.drops[f]):
            s = ((i + (t * 6.0) % 1.0) / NDROP) * 0.9
            d.location = (x - v * s * 1.0, y, z - 4.9 * s * s * 0.9)
            K.hide(d, v < 0.3)


def ground(S):
    K.box("soil", (0, 0, -1.5), (80, 6, 3.0), "clay")
    K.box("street", (0, 0, 0.0), (80, 6, 0.05), "asphalt")


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: a tank high above the houses ----------------
    def b0(S):
        K.box("grass", (0, 0, -0.05), (300, 300, 0.1), "green")
        tower(S)
        for k in range(10):
            x = -20 + 5 * k
            K.box("house%d" % k, (x, -9 + 3 * (k % 2), 1.4), (3.6, 3.6, 2.8), ("brick", "cream", "stone")[k % 3])
            K.box("hroof%d" % k, (x, -9 + 3 * (k % 2), 3.0), (4.0, 4.0, 0.4), "wood_d")

    def a0(S, u, lt, t):
        K.cam_look((TX - 2.0 - 4 * u, -34.0, 2.0 + 2 * u), (TX, 0, 17.0), 28)
    add(0.0, b0, a0, "hook", DAY)

    # ---------------- the tank stores the water of nearby homes ----------------
    def b1(S):
        ground(S)
        tower(S, cut=True)
        building(S)

    def a1(S, u, lt, t):
        K.cam_look((CX, -48.0, 17.0), (CX, 0, 15.0), 20)
    add(T.l0(1), b1, a1, "tank", CUT)

    # ---------------- why not on the ground? a ground tank: the taps barely run ----------------
    def b2(S):
        ground(S)
        tower(S, h_top=0.3, cut=True)
        building(S)
        jets(S)

    def a2(S, u, lt, t):
        set_jets(S, 0.3 + 5.8, t)
        K.cam_look((CX, -44.0, 9.0), (CX, 0, 8.0), 20)
    add(T.l0(2), b2, a2, "ground", CUT)

    # ---------------- the secret is height: the tower rises and the jets grow ----------------
    def b3(S):
        ground(S)
        tower(S, h_top=24.0, cut=True)
        building(S)
        jets(S)

    def a3(S, u, lt, t):
        r = K.ease(K.seg(t, T.l0(3), T.l1(5)))
        h = 4.0 + 20.0 * r
        set_height(S, h)
        set_jets(S, h + 5.8, t)
        K.cam_look((CX, -48.0, 16.0), (CX, 0, 14.5), 20)
    add(T.l0(3), b3, a3, "height", CUT)

    def a4(S, u, lt, t):
        set_jets(S, 24.0 + 5.8, t)
        K.cam_look((BX - 4.0, -24.0, 9.0 + 2 * u), (BX - 4.0, 0, 8.0), 30)
    add(T.l0(6), b3, a4, "floors", CUT)

    # ---------------- at night the pumps fill the tank ----------------
    def b5(S):
        ground(S)
        tower(S, cut=True, level=0.3)
        building(S)
        S.pump = K.empty("pump", (TX + 5.0, -1.2, 0.9))
        K.box("pump_b", (0, 0, 0), (2.2, 1.6, 1.8), "red", parent=S.pump, bevel=0.1)
        S.wheel = K.cyl("pump_w", (0, -0.85, 0.2), 0.6, 0.1, "yellow", rot=(math.pi / 2, 0, 0), verts=6,
                        parent=S.pump)
        K.cyl_between("pump_pipe", (TX + 3.9, -1.2, 0.9), (TX + 0.5, 0, 1.0), 0.2, "steel")
        K.sphere("moon", (TX - 8, 30, 36), 2.2, "cream")
        for k in range(6):
            K.box("hs%d" % k, (-24 + 4.2 * k, 8, 1.6), (3.4, 3.4, 3.2), "navy")
        S.anchors.update(pump=(TX + 5.0, -1.2, 3.0))

    def a5(S, u, lt, t):
        set_level(S, 0.3 + 0.65 * K.ease(K.seg(t, T.l0(8), T.l1(9))))
        S.wheel.rotation_euler.y = t * 6.0
        K.cam_look((TX + 1.0, -44.0, 16.0), (TX + 1.0, 0, 15.5), 22)
    add(T.l0(8), b5, a5, "night", NIGHT)

    # ---------------- morning: everyone opens the taps; water comes down from the tower ----------------
    def b6(S):
        ground(S)
        tower(S, cut=True, level=0.95)
        building(S)
        jets(S)
        S.pump = K.box("pump_b", (TX + 5.0, -1.2, 0.9), (2.2, 1.6, 1.8), "red", bevel=0.1)

    def a6(S, u, lt, t):
        lvl = 0.95 - 0.35 * K.seg(t, T.l0(10), T.l1(11))
        set_level(S, lvl)
        top = 24.0 + 0.2 + 5.6 * lvl
        set_jets(S, top, t, on=t >= T.w(10, 4))
        K.cam_look((CX, -48.0, 16.0), (CX, 0, 14.5), 20)
    add(T.l0(10), b6, a6, "morning", DAWN)

    # ---------------- power cut: still water until the tank empties ----------------
    def a7(S, u, lt, t):
        lvl = 0.6 - 0.58 * K.seg(t, T.w(12, 3), T.l1(12))
        set_level(S, lvl)
        top = 24.0 + 0.2 + 5.6 * lvl
        set_jets(S, top, t)
        S.pump.active_material = K.mat("dark")
        K.cam_look((CX, -48.0, 16.0), (CX, 0, 14.5), 20)
    add(T.l0(12), b6, a7, "powercut", DARK)

    # ---------------- teaser: a worm at the start of a rubber rope ----------------
    def b8(S):
        K.box("grass", (0, 0, -0.05), (200, 200, 0.1), "green")
        K.cyl_between("rope", (-6, 0, 0.6), (8, 0, 0.6), 0.12, "red")
        for x in (-6.3, 8.3):
            K.cyl("post%d" % (x > 0), (x, 0, 0.6), 0.3, 1.2, "wood_d", verts=12)
        S.worm = [K.sphere("wm%d" % k, (-5.4 + 0.36 * k, 0, 0.95), 0.26, "pink", seg=12, rings=8) for k in range(6)]

    def a8(S, u, lt, t):
        for k, w in enumerate(S.worm):
            w.location.z = 0.95 + 0.12 * max(0.0, math.sin(t * 7 - k))
        K.cam_look((-5.5 + 1.5 * u, -9.0, 2.6), (-3.8, 0, 0.8), 24)
    add(T.w(13, 5), b8, a8, "teaser", GRASS)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="إلى أعلى البرج؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="ماء البيوت القريبة", x=0.5, y=0.13, size=95, bg=B)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="على الأرض؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="مرتفع", x=0.5, y=0.13, size=125, bg=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="يضغط", x=0.5, y=0.13, size=120, bg=W_)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="زاد الضغط", x=0.5, y=0.13, size=115, bg=G_)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="بلا مضخة", anchor="top_tap", dy=-60, size=105, bg=Y_)
    add(type="text", t0=T.l0(7), t1=T.l1(7) + 0.1, text="من يرفع الماء؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="ليلا", anchor="pump", dy=-40, size=120, bg=W_)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="في الليل أرخص", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(11) + 0.1, text="الصنابير", x=0.5, y=0.13, size=115, bg=B)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="انقطعت الكهرباء", x=0.5, y=0.13, size=100, bg=R)
    add(type="card", t0=T.l0(13), t1=T.w(13, 5), text="تابعنا", x=0.5, y=0.14, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="هل تصل الدودة؟", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("splash", T.w(1, 3), -10), ("leak", T.l0(2), -8), ("pop", T.w(3, 3)),
            ("pour", T.l0(4), -8), ("riser", T.l0(5), -10), ("ding", T.w(5, 3)), ("splash", T.w(6, 5), -10),
            ("sting", T.l0(7)), ("pump", T.l0(8), -6), ("pump", T.l0(9), -8), ("pop", T.w(9, 3)),
            ("pour", T.w(10, 4), -6), ("thud", T.w(12, 1), -6), ("leak", T.w(12, 4), -8), ("ding", T.l0(13)),
            ("whoosh", T.w(13, 5), -6)]


def music_cues(T):
    return [(0.0, "Wallpaper.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled at the question; dead stop before «the secret is height»; muffled in the power cut."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l0(3) - 0.5, T.l0(3)), ("lift", T.l0(5), T.l1(6)),
            ("muffle", T.l0(12), T.l1(12))]
