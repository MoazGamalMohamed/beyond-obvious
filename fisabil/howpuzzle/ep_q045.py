"""FS-Q045 «لغز مكعب الثلج» — does a glass filled to the brim overflow when the floating ice melts?

No. Floating ice displaces its own weight of water (ice is about 0.92 as dense as water, so about nine tenths sits
below the surface). Melting keeps the weight, so the meltwater has exactly the volume of the water the ice was
displacing: it fills the space the ice occupied below the surface and the level stays put. Hence melting sea ice
does not raise the sea level, while ice that rests on land does when it melts and runs into the sea.

Glass in cross-section: x to the right, z up, camera on -y; the water is cut away in front (y > 0 only), so the ice
at y = 0 shows its submerged part.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_h046 import colosseum
except ImportError:      # post.py imports this file outside Blender
    K = PR = colosseum = None

HIGHLIGHT = ["الثلج", "يطفو", "حافة", "يفيض", "نعم", "فوق", "لا", "وزن", "يذوب", "المكان", "تحت", "ينخفض",
             "يرتفع", "الطافي", "البحر", "اليابسة"]

KITCH = {"bg": "grad:fff3d6:ffd6b8", "clouds": False, "vignette": 0.2}
SEA = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
SKY = {"bg": "grad:9ad8ff:ffe9c0", "clouds": True, "sun": (0.5, -0.6, 0.6)}

BRIM = 4.2
ICE = 2.0
SUB = 0.9            # fraction of the ice below the surface (ice/water density about 0.92)


def glass(S):
    K.box("table", (0, 0, -0.4), (40, 40, 0.6), "wood")
    parts = [K.box("g_base", (0, 0.5, 0.1), (4.4, 2.2, 0.2), "glass"),
             K.box("g_l", (-2.1, 0.5, BRIM / 2), (0.2, 2.2, BRIM), "glass"),
             K.box("g_r", (2.1, 0.5, BRIM / 2), (0.2, 2.2, BRIM), "glass"),
             K.box("g_back", (0, 1.55, BRIM / 2), (4.4, 0.1, BRIM), "glass")]
    K.join(parts, "glass")
    S.water = K.box("water", (0, 0.75, (0.2 + BRIM) / 2), (4.0, 1.5, BRIM - 0.2), "water")
    S.ice = K.box("ice", (0, 0, 0), (ICE, ICE, ICE), "white", bevel=0.1)
    S.hi = K.box("ice_top", (0, -1.02, BRIM + (1 - SUB) * ICE / 2), (ICE + 0.1, 0.04, (1 - SUB) * ICE + 0.06),
                 "yellow")
    S.brim = K.box("brim", (0, -1.2, BRIM), (5.0, 0.04, 0.06), "red")
    S.drops = [K.sphere("drop%d" % k, (0, 0, 0), 0.16, "water", seg=10, rings=6) for k in range(4)]
    # outline of the space the ice fills below the surface
    z0, z1, x = BRIM - SUB * ICE, BRIM, ICE / 2 + 0.05
    fr = [K.cyl_between("of%d" % k, a, b, 0.04, "ink") for k, (a, b) in enumerate((
        ((-x, -1.1, z0), (x, -1.1, z0)), ((x, -1.1, z0), (x, -1.1, z1)), ((x, -1.1, z1), (-x, -1.1, z1)),
        ((-x, -1.1, z1), (-x, -1.1, z0))))]
    S.frame = K.join(fr, "outline")
    S.melt = K.box("meltwater", (0, -0.02, 0), (ICE, ICE, 1.0), "water_d")
    S.anchors.update(glass=(0, 0, BRIM + 1.6), brim=(1.6, 0, BRIM + 0.5), under=(0, 0, BRIM - SUB * ICE / 2))


def set_ice(S, s):
    """ice of edge ICE*s floating with SUB of it below the surface."""
    e = ICE * s
    S.ice.scale = (max(s, 0.01),) * 3
    S.ice.location = (0, 0, BRIM - SUB * e + e / 2)
    K.hide(S.ice, s <= 0.01)


def floes(S):
    """open sea with floating ice, a coast with an ice sheet, and a gauge post (sea level z = 0)."""
    S.sea = K.box("sea", (0, 0, -3.0), (120, 120, 6.0), "water")
    S.bergs = K.empty("bergs", (-1.7, 0.5, 0), scale=0.55)
    b = [K.box("berg%d" % k, (dx, dy, 0.1), (w, d, 1.2), "white", bevel=0.15)
         for k, (dx, dy, w, d) in enumerate(((0, 0, 3.0, 2.2), (2.2, 1.6, 1.6, 1.4), (-1.6, 2.2, 1.4, 1.2)))]
    K.join(b, "bergs_mesh").parent = S.bergs
    K.box("land", (4.6, 2.0, -0.5), (4.6, 8.0, 3.0), "rock")
    S.cap = K.sphere("icecap", (4.2, 1.0, 1.0), 1.7, "white", scale=(1.0, 1.5, 0.8), seg=24, rings=12)
    S.stream = K.cyl_between("melt_stream", (2.8, -0.6, 0.95), (2.0, -1.2, 0.0), 0.16, "water_d")
    post = [K.box("post", (0.7, -1.8, 0.0), (0.3, 0.3, 6.0), "white")]
    post += [K.box("mark%d" % k, (0.7, -1.96, -1.5 + 0.6 * k), (0.32, 0.02, 0.3), "red") for k in range(6)]
    K.join(post, "gauge")
    S.lvl = K.box("sea_mark", (0.7, -2.0, 0.0), (1.2, 0.04, 0.08), "lime")
    S.anchors.update(bergs=(-1.7, 0, 2.4), cap=(3.6, 0, 3.8), gauge=(0.7, 0, 3.6))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- the glass, the ice and the puzzle; then why ----------------
    def b0(S):
        glass(S)

    def a0(S, u, lt, t):
        m = K.ease(K.seg(t, T.w(8, 1), T.l1(9)))          # melt fraction
        set_ice(S, 1.0 - m)
        S.ice.location = (S.ice.location[0], 0, S.ice.location[2] + 0.03 * math.sin(2 * t) * (1 - m))
        K.hide(S.hi, not (T.w(5, 1) <= t < T.l1(5) + 0.2))
        K.hide(S.brim, not (T.w(1, 3) <= t < T.l1(3) or t >= T.l0(10)))
        # the answer most people give: water spilling over the brim (shown, then crossed out)
        for k, d in enumerate(S.drops):
            ph = (t * 0.8 + 0.25 * k) % 1.0
            d.location = (2.3 + 0.2 * ph, 0.0, BRIM + 0.15 - 3.8 * ph * ph)
            K.hide(d, not (T.w(4, 3) <= t < T.l0(6)))
        K.hide(S.frame, not (T.w(7, 3) <= t < T.l1(10)))
        h = SUB * ICE * m
        S.melt.scale = (1, 1, max(h, 0.01))
        S.melt.location = (0, -0.02, BRIM - SUB * ICE + h / 2)
        K.hide(S.melt, m <= 0.0 or t >= T.l0(11))
        K.cam_orbit((0.2, 0, 2.3), 15.5 - 2.5 * u, -8 + 8 * u, 6, 28)
    add(0.0, b0, a0, "glass", KITCH)

    # ---------------- sea ice and land ice ----------------
    def b1(S):
        floes(S)

    def a1(S, u, lt, t):
        mb = K.ease(K.seg(t, T.w(11, 5), T.l1(11)))
        S.bergs.scale = (max(1.0 * (1 - mb), 0.001),) * 3
        K.hide(S.bergs, mb > 0.95)
        mc = K.ease(K.seg(t, T.w(12, 3), T.l1(12)))
        S.cap.scale = (1.0 - 0.4 * mc, 1.5 * (1 - 0.4 * mc), 0.8 * (1 - 0.45 * mc))
        K.hide(S.stream, not (T.w(12, 3) <= t))
        rise = 0.6 * mc
        S.sea.location = (0, 0, -3.0 + rise)
        S.lvl.location = (0.7, -2.0, rise)
        K.cam_orbit((1.1, 0, 0.6), 25.0 - 1.0 * u, -4 + 3 * u, 30, 28)
    add(T.l0(11), b1, a1, "sea", SEA)

    # ---------------- teaser: the Colosseum ----------------
    def bt(S):
        colosseum(S)

    def at(S, u, lt, t):
        K.cam_orbit((0, 0, 2.6), 46.0 - 3 * u, -40 + 12 * u, 18, 28)
    add(T.w(13, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="مكعب الثلج", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="card", t0=T.w(1, 3), t1=T.l1(1) + 0.1, text="حافة الكوب", anchor="brim", dy=0, size=95, bg=W_)
    add(type="card", t0=T.w(2, 4), t1=T.l1(2) + 0.1, text="هل يفيض الماء؟", x=0.5, y=0.12, size=100, bg=Y_)
    add(type="emoji", t0=T.l0(3), t1=T.l1(3) + 0.1, code="23f8", x=0.5, y=0.13, size=150)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="اكتب جوابك", x=0.5, y=0.42, size=95, bg=Y_)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="نعم؟", x=0.5, y=0.12, size=120, bg=W_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="فوق سطح الماء", x=0.5, y=0.12, size=100, bg=W_)
    add(type="emoji", t0=T.l0(6), t1=T.w(6, 2), code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="لا يفيض", x=0.5, y=0.12, size=120, bg=G_)
    add(type="emoji", t0=T.w(6, 2), t1=T.l1(6) + 0.1, code="2705", x=0.5, y=0.24, size=120)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="بقدر وزن الثلج", x=0.5, y=0.12, size=100, bg=Y_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="وزن الماء كما كان", x=0.5, y=0.12, size=95, bg=W_)
    add(type="card", t0=T.w(9, 5), t1=T.l1(9) + 0.1, text="تحت السطح", x=0.5, y=0.12, size=110, bg=B)
    add(type="card", t0=T.l0(10), t1=T.l1(10) + 0.1, text="لا يرتفع ولا ينخفض", x=0.5, y=0.12, size=95, bg=G_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="جبال الثلج الطافية", anchor="bergs", dy=-120, size=95, bg=W_)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="جليد اليابسة", anchor="cap", dy=-120, size=95, bg=W_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="فيرفعه", anchor="gauge", dy=330, size=95, bg=R_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: الكولوسيوم", x=0.5, y=0.14, size=100, bg=W_)
    return O


def sfx(T):
    return [("pop", 0.1), ("ding", T.w(1, 3)), ("pop", T.w(2, 4)), ("sting", T.l0(3)), ("leak", T.w(4, 3), -10),
            ("pop", T.w(5, 2)), ("ding", T.w(6, 2)), ("pop", T.w(7, 3)), ("fizz", T.w(8, 1), -12),
            ("bubble", T.l0(9), -10), ("ding", T.l0(10)), ("splash", T.w(11, 1), -10), ("pour", T.w(12, 3), -8),
            ("ding", T.l0(13)), ("whoosh", T.w(13, 4), -6)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but it does not overflow'; lift on the answer."""
    return [("muffle", T.l0(3), T.l1(3)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(6), T.l1(6))]
