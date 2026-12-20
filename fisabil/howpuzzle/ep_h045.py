"""FS-H045 «كيف يصنع اللوح الشمسي الكهرباء» — the solar cell.

A panel is a grid of silicon cells. Each cell is a p-n junction: the top layer (n-type) has extra electrons, the
bottom layer (p-type) is short of electrons. At the boundary an electric field forms that pushes electrons toward
the top layer. Light frees electrons near the junction; the field drives them up to the top contact, out through the
wire (the lamp lights) and back in at the bottom contact. One cell gives about half a volt, so dozens of cells are
wired together in a panel; most panels turn about a fifth of the sunlight into electricity.

Cross-section of the cell: x to the right, z up, camera on -y; things on the front face sit at y = -0.85.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_q044 import solar_panel
except ImportError:      # post.py imports this file outside Blender
    K = PR = solar_panel = None

HIGHLIGHT = ["الكهرباء", "الشمس", "يتحرك", "السيليكون", "طبقتان", "زياده", "نقص", "الحد", "قوه", "الضوء", "يحرر",
             "فوق", "السلك", "ضعيفه", "عشرات", "خمس"]

SUNNY = {"bg": "grad:7cc8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
LAB = {"bg": "grad:1b2a4a:3b5a8a", "clouds": False, "vignette": 0.35}
KITCH = {"bg": "grad:fff3d6:ffd6b8", "clouds": False, "vignette": 0.2}

FY = -0.85                     # front face of the cell
TOP, MID, BOT = 1.25, 0.0, -2.05
WIRE = [(2.6, TOP + 0.1), (2.6, 2.6), (3.6, 2.6), (3.6, -3.0), (2.6, -3.0), (2.6, BOT - 0.1)]
XS = (-2.2, -1.1, 0.0, 1.1, 2.0)


def flow_path(x0):
    """the loop an electron follows: junction -> top contact -> wire round the lamp -> bottom contact -> junction."""
    return [(x0, MID + 0.1), (x0, TOP + 0.1)] + WIRE + [(x0, BOT - 0.1), (x0, MID + 0.1)]


def along(pts, f):
    seg = [math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)]
    d = (f % 1.0) * sum(seg)
    for i, s in enumerate(seg):
        if d <= s or i == len(seg) - 1:
            g = d / s if s > 0 else 0.0
            return (pts[i][0] + (pts[i + 1][0] - pts[i][0]) * g, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * g)
        d -= s


def ice_glass(S, loc=(0, 0, 0)):
    """a glass filled to the brim with an ice cube floating in it (teaser of FS-Q045); brim at loc z + 4."""
    x, y, z = loc
    K.shell("glass_wall", 1.7, 2.0, 4.0, 0.12, "glass", loc=(x, y, z), seg=40)
    K.cyl("glass_base", (x, y, z + 0.1), 1.72, 0.2, "glass", verts=40)
    S.gwater = K.cyl("glass_water", (x, y, z + 2.05), 1.82, 3.9, "water", verts=40)
    S.ice = K.box("ice", (x + 0.1, y, z + 4.05), (1.4, 1.4, 1.4), "white", bevel=0.18, rot=(0.0, 0.0, 0.4))
    S.anchors.update(glass=(x, y, z + 6.2))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the panel in the sun ----------------
    def b0(S):
        K.box("grass", (0, 0, -6.0), (80, 80, 0.4), "grass")
        solar_panel(S, (0, 0, -1.0))
        S.rays = [PR.arrow3d("ray%d" % k, (1.4 + 1.2 * k, -2.6, 5.4 - 0.6 * k), (-1.0 + 1.0 * k, -0.9, 0.8 - 1.0 * k),
                             "yellow", r=0.09, head=0.35) for k in range(3)]
        S.post = K.cyl("lamp_post", (5.0, 0, -3.6), 0.1, 4.6, "dark", verts=10)
        S.bulb_off = K.sphere("bulb_off", (5.0, 0, -1.0), 0.45, "white", seg=16, rings=10)
        S.bulb_on = K.sphere("bulb_on", (5.0, 0, -1.0), 0.5, "yellow", seg=16, rings=10)
        S.cable = K.cyl_between("cable", (1.3, 0.9, -5.3), (5.0, 0.0, -5.75), 0.06, "ink")

    def a0(S, u, lt, t):
        for k, r in enumerate(S.rays):
            K.hide(r, (t * 2.0 + 0.33 * k) % 1.0 > 0.75)
        on = t >= T.w(0, 3)
        K.hide(S.bulb_on, not on)
        K.hide(S.bulb_off, on)
        K.cam_orbit((1.2, 0, -1.2), 21.0 - 1.5 * u, -22 + 6 * u, 14, 28)
    add(0.0, b0, a0, "panel", SUNNY)

    # ---------------- inside: silicon cells ----------------
    def b1(S):
        K.box("grass", (0, 0, -6.0), (80, 80, 0.4), "grass")
        solar_panel(S, (0, 0, -1.0), tilt=0.0)
        S.one = K.box("one_cell", (0.31, -0.1, -0.69), (0.56, 0.06, 0.56), "blue")
        S.anchors.update(cell=(0, 0, 1.0))

    def a1(S, u, lt, t):
        f = K.ease(K.seg(t, T.w(2, 3), T.l1(2) + 0.3))
        S.one.location = (0.31 - 0.31 * f, -0.1 - 3.5 * f, -0.69 + 0.4 * f)
        s = 1 + 3.5 * f
        S.one.scale = (s, 1 + 2 * f, s)
        K.cam_look((0.0, -14.0 + 3.0 * u, -0.3), (0.0, 0.0, -0.6), 28)
    add(T.l0(2), b1, a1, "cells", SUNNY)

    # ---------------- the cell in cross-section ----------------
    def b2(S):
        S.top = K.box("n_layer", (0, 0, (MID + TOP) / 2), (5.6, 1.6, TOP - MID), "n2")
        S.bot = K.box("p_layer", (0, 0, (BOT + MID) / 2), (5.6, 1.6, MID - BOT), "pink")
        S.cTop = K.box("contact_top", (0.3, 0, TOP + 0.08), (5.0, 1.0, 0.16), "grey")
        S.cBot = K.box("contact_bot", (0, 0, BOT - 0.08), (5.6, 1.6, 0.16), "grey")
        w = []
        for i in range(len(WIRE) - 1):
            a, b = WIRE[i], WIRE[i + 1]
            w.append(K.cyl_between("wire%d" % i, (a[0], 0, a[1]), (b[0], 0, b[1]), 0.07, "ink"))
        S.wire = K.join(w, "wire")
        S.bulb_off = K.sphere("cbulb_off", (3.6, -0.1, -0.2), 0.45, "white", seg=16, rings=10)
        S.bulb_on = K.sphere("cbulb_on", (3.6, -0.1, -0.2), 0.5, "yellow", seg=16, rings=10)
        S.bulb_dim = K.sphere("cbulb_dim", (3.6, -0.1, -0.2), 0.47, "cream", seg=16, rings=10)
        S.jline = K.box("junction", (0, FY - 0.02, MID), (5.6, 0.04, 0.08), "yellow")
        S.free = [K.sphere("e_n%d" % k, (0, 0, 0), 0.13, "navy", seg=10, rings=6) for k in range(14)]
        S.holes = [K.torus("h_p%d" % k, (0, 0, 0), 0.15, 0.05, "white", rot=(math.pi / 2, 0, 0), seg=14, rseg=5)
                   for k in range(10)]
        S.field = [PR.arrow3d("field%d" % k, (x, FY - 0.05, MID - 0.45), (x, FY - 0.05, MID + 0.45), "lime",
                              r=0.06, head=0.22) for k, x in enumerate((-2.3, -1.15, 0.0, 1.15, 2.3))]
        S.phot = [PR.arrow3d("phot%d" % k, (x - 1.0, FY - 0.1, 3.6), (x, FY - 0.1, MID + 0.15), "yellow", r=0.06,
                             head=0.25) for k, x in enumerate(XS)]
        S.flow = [K.sphere("e_f%d" % k, (0, 0, 0), 0.15, "navy", seg=10, rings=6) for k in range(len(XS))]
        S.flow_h = [K.torus("h_f%d" % k, (x, FY, MID - 0.25), 0.15, 0.05, "white", rot=(math.pi / 2, 0, 0), seg=14,
                            rseg=5) for k, x in enumerate(XS)]
        S.anchors.update(top=(0, 0, TOP + 1.2), bot=(0, 0, BOT - 0.3), mid=(-1.8, 0, MID), bulb=(3.6, 0, 0.9),
                         wire=(2.4, 0, 3.4))

    def a2(S, u, lt, t):
        split = K.ease(K.seg(t, T.w(3, 2) - 0.2, T.w(3, 2) + 0.5))
        S.top.location = (0, 0, (MID + TOP) / 2 + 0.35 * math.sin(math.pi * split))
        S.bot.location = (0, 0, (BOT + MID) / 2 - 0.35 * math.sin(math.pi * split))
        K.hide(S.cTop, t < T.l0(9) - 0.5)
        K.hide(S.cBot, t < T.l0(9) - 0.5)
        K.hide(S.wire, t < T.l0(9) - 0.5)
        lit = t >= T.l0(10)
        dim = t >= T.l0(11)
        K.hide(S.bulb_on, not (lit and not dim))
        K.hide(S.bulb_dim, not dim)
        K.hide(S.bulb_off, lit or t < T.l0(9) - 0.5)
        for k, e in enumerate(S.free):
            x = -2.5 + 5.0 * ((k * 0.37) % 1.0) + 0.12 * math.sin(3 * t + k)
            z = MID + 0.25 + 0.75 * ((k * 0.61) % 1.0) + 0.08 * math.cos(2.6 * t + 2 * k)
            e.location = (x, FY, z)
            K.hide(e, t < T.w(4, 3) + 0.05 * k)
        for k, h in enumerate(S.holes):
            x = -2.4 + 4.8 * ((k * 0.43 + 0.1) % 1.0) + 0.1 * math.sin(2.4 * t + k)
            z = BOT + 0.35 + 1.4 * ((k * 0.71) % 1.0)
            h.location = (x, FY, z)
            K.hide(h, t < T.w(5, 2) + 0.05 * k)
        K.hide(S.jline, t < T.l0(6))
        for k, a in enumerate(S.field):
            K.hide(a, not (T.w(6, 3) <= t < T.l0(7) + 0.4 or T.l0(8) <= t < T.l1(8)))
        # photons strike and free electrons; the field drives them up and round the wire
        for k, (p, e, h) in enumerate(zip(S.phot, S.flow, S.flow_h)):
            th = T.w(7, 1) + 0.25 * k
            K.hide(p, not (th <= t < th + 0.6 and t < T.l0(9) + 1.0))
            born = t >= th + 0.5
            K.hide(h, not (born and t < T.l0(12)))
            K.hide(e, not born)
            if not born:
                continue
            if t < T.l0(8):
                e.location = (XS[k], FY, MID + 0.15)
            elif t < T.l0(9):
                f = K.ease(K.seg(t, T.l0(8) + 0.1 * k, T.l1(8)))
                e.location = (XS[k], FY, MID + 0.15 + (TOP - MID - 0.1) * f)
            else:
                pts = flow_path(XS[k])
                f = 0.06 + max(0.0, 0.2 * (t - T.l0(9) - 0.7 * k))
                x, z = along(pts, f)
                e.location = (x, FY if abs(x) < 2.8 else -0.1, z)
        K.cam_orbit((0.5, 0, -0.3), 18.0, -4 + 4 * u, 6, 28)
    add(T.l0(3), b2, a2, "cell", LAB)

    # ---------------- dozens of cells in one panel; a fifth of the sunlight ----------------
    def b3(S):
        K.box("grass", (0, 0, -6.0), (80, 80, 0.4), "grass")
        solar_panel(S, (0, 0, -1.0), tilt=0.25)
        S.glow = [K.box("gl%d_%d" % (i, j), (-1.55 + 0.62 * i, -0.09, -2.79 + 0.62 * j), (0.5, 0.02, 0.5), "lime",
                        parent=S.panel) for i in range(6) for j in range(10)]
        S.beams = [PR.arrow3d("beam%d" % k, (-2.0 + 1.0 * k, -2.6, 5.6), (-2.0 + 1.0 * k, -1.0, 1.4), "yellow",
                              r=0.12, head=0.4) for k in range(5)]
        S.lost = [PR.arrow3d("lost%d" % k, (-2.0 + 1.0 * k, -2.6, 5.6), (-2.0 + 1.0 * k, -1.0, 1.4), "grey",
                             r=0.12, head=0.4) for k in range(5) if k != 2]
        S.out = PR.arrow3d("beam_out", (0.0, -2.6, 5.6), (0.0, -1.0, 1.4), "lime", r=0.16, head=0.45)

    def a3(S, u, lt, t):
        for n, g in enumerate(S.glow):
            K.hide(g, not (t >= T.w(12, 1) + 0.025 * n and t < T.l0(13)))
        split = t >= T.w(13, 3)
        for k, b in enumerate(S.beams):
            K.hide(b, t < T.l0(13) or split)
        for b in S.lost:
            K.hide(b, not split)
        K.hide(S.out, t < T.w(13, 3))
        K.cam_orbit((0, 0, 0.2), 22.0 - 1.5 * u, -14 + 8 * u, 12, 28)
    add(T.l0(12), b3, a3, "many", SUNNY)

    # ---------------- teaser: an ice cube in a full glass ----------------
    def bt(S):
        K.box("table", (0, 0, -0.3), (40, 40, 0.6), "wood")
        ice_glass(S)

    def at(S, u, lt, t):
        S.ice.location = (0.1, 0, 4.05 + 0.04 * math.sin(2 * t))
        K.cam_orbit((0, 0, 2.6), 15.0 - 1.0 * u, -16 + 8 * u, 22, 28)
    add(T.w(14, 4), bt, at, "teaser", KITCH)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="يصنع الكهرباء", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="الكهرباء من ضوء الشمس", x=0.5, y=0.12, size=90, bg=Y_)
    add(type="card", t0=T.l0(1), t1=T.l1(1) + 0.1, text="لا يتحرك فيه شيء", x=0.5, y=0.12, size=95, bg=W_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="رقائق السيليكون", x=0.5, y=0.12, size=100, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="طبقتان", x=0.5, y=0.1, size=115, bg=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="زيادة في الشحنات السالبة", anchor="top", dy=0, size=72, bg=B)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="نقص في الشحنات السالبة", x=0.5, y=0.12, size=72, bg=W_)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="قوة", anchor="top", dy=0, size=110, bg=G_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="يحرر الشحنات", anchor="top", dy=0, size=85, bg=Y_)
    add(type="card", t0=T.w(8, 2), t1=T.l1(8) + 0.1, text="إلى فوق", anchor="top", dy=0, size=105, bg=G_)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="السلك", anchor="wire", dy=0, size=100, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="الكهرباء", anchor="bulb", dy=-60, size=100, bg=Y_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="ضعيفة", anchor="bulb", dy=-60, size=100, bg=R_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="عشرات الرقائق", x=0.5, y=0.12, size=100, bg=G_)
    add(type="card", t0=T.w(13, 3), t1=T.l1(13) + 0.1, text="خمس ضوء الشمس", x=0.5, y=0.12, size=100, bg=Y_)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="غدا: مكعب الثلج الذائب", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("riser", 0.1, -12), ("ding", T.w(0, 3)), ("pop", T.w(2, 3)), ("whoosh", T.w(3, 2), -8),
            ("fizz", T.w(4, 3), -10), ("pop", T.w(5, 2)), ("pop", T.w(6, 3)), ("ding", T.w(7, 1)),
            ("whoosh", T.l0(8), -8), ("fizz", T.l0(9), -10), ("ding", T.l0(10)), ("tick", T.w(11, 2)),
            ("pop", T.w(12, 1)), ("coins", T.w(12, 1) + 0.5, -12), ("ding", T.w(13, 3)), ("ding", T.l0(14)),
            ("whoosh", T.w(14, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled inside the cell while the layers are explained, lift when the lamp lights."""
    return [("muffle", T.l0(4), T.l1(6)), ("cut", T.l1(9), T.l0(10)), ("lift", T.l0(10), T.l1(10))]
