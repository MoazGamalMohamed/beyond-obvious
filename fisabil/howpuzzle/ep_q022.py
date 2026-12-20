"""FS-Q022 «لغز عقربي الساعة» — from 12:00 to the next 12:00, how many times do the hands meet?

In 12 hours the minute hand turns 12 times, the hour hand once, so the minute hand gains 11 laps and passes the
hour hand 11 times: at 12/11 = 1 h 5 min 27 s apart, i.e. ~1:05, 2:11, ..., 10:55, and 12:00. Each meeting is
~5.5 minutes later past the hour than the one before, so there is no meeting between 11 and 12; the 11th is 12:00.
Meeting k sits at the clock angle 360·k/11 degrees.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h022 import clock, set_hands
except ImportError:      # post.py imports this file outside Blender
    K = PR = clock = set_hands = None

HIGHLIGHT = ["الثانية", "فوق", "يلتقيان", "ساعه", "إحدى", "الكبير", "الصغير", "دورته", "يسبقه", "التقيا",
             "قليلا", "الحادية", "معا", "المتحرك"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
ROOM = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
R = 3.0


def dial_pt(deg, rr):
    a = math.radians(deg)
    return (rr * math.sin(a), -0.35, rr * math.cos(a))


def scene(S):
    K.box("wall", (0, 1.0, 0), (40, 0.4, 40), "teal")
    clock(S, R)
    S.hourdots = [K.sphere("hd%d" % k, dial_pt(30 * k, 1.12 * R), 0.2, "lime", seg=14, rings=8) for k in range(12)]
    S.meets = [K.sphere("md%d" % k, dial_pt(360.0 * (k + 1) / 11, 1.12 * R), 0.24, "gold", seg=16, rings=10)
               for k in range(11)]
    S.gap = K.shell("gap", 1.18 * R, 1.18 * R, 0.3, 0.5, "red", rot=(math.pi / 2, 0, 0), a0=math.radians(90),
                    a1=math.radians(120), loc=(0, -0.2, 0), seg=10)
    S.flash = K.torus("flash", (0, -0.5, 0), 0.35, 0.07, "yellow", rot=(math.pi / 2, 0, 0), seg=24, rseg=6)
    S.anchors.update(clock=(0, 0, R + 0.9), gap=(0.7 * R * math.sin(math.radians(345)), 0, 0.9 * R * math.cos(math.radians(345))))


def show_flash(S, deg, u):
    """gold ring growing at the meeting point; u in 0..1 (None hides)."""
    if u is None or u >= 1.0:
        K.hide(S.flash, True)
        return
    K.hide(S.flash, False)
    x, y, z = dial_pt(deg, 0.8 * R)
    S.flash.location = (x, -0.5, z)
    s = 0.6 + 2.4 * u
    S.flash.scale = (s, s, s)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def hide_marks(S, hour=False, meet=0, gap=False):
        for d in S.hourdots:
            K.hide(d, not hour)
        for k, d in enumerate(S.meets):
            K.hide(d, k >= meet)
        K.hide(S.gap, not gap)

    def a0(S, u, lt, t):
        hide_marks(S)
        ts = T.w(1, 2)
        spin = K.ease(K.seg(t, ts, T.l1(1))) * 12.0
        set_hands(S, 12.0 + spin)
        show_flash(S, 0.0, K.seg(t, T.w(0, 6), T.w(0, 6) + 0.6) if t >= T.w(0, 6) else None)
        K.cam_orbit((0, 0, 0.0), 17.0 + 1.5 * u, -14 + 10 * u, 4, 28)
    add(0.0, scene, a0, "clock", ROOM)

    def ap(S, u, lt, t):
        hide_marks(S)
        set_hands(S, 12.0)
        show_flash(S, 0, None)
        K.cam_orbit((0, 0, 0.0), 18.0, -30 + 60 * u, 10, 28)
    add(T.l0(2), scene, ap, "pause", DARK)

    def a1(S, u, lt, t):
        th = T.w(3, 4)
        nmeet = 0
        if t >= T.w(4, 2):
            nmeet = min(11, int((t - T.w(4, 2)) / 0.09) + 1)
        hide_marks(S, hour=(th <= t < T.w(4, 1)), meet=nmeet)
        set_hands(S, 12.0)
        show_flash(S, 0, None)
        K.cam_orbit((0, 0, 0.0), 18.0, -8 + 10 * u, 4, 28)
    add(T.l0(3), scene, a1, "guess", WARM)

    # one hour = one full turn of the big hand; twelve hours = one turn of the small hand
    def a2(S, u, lt, t):
        hide_marks(S)
        t0, t1 = T.w(5, 2), T.l1(6)
        h = 12.0 * K.seg(t, t0, t1) if t < T.l0(7) else 12.0
        set_hands(S, 12.0 + h)
        show_flash(S, 0, None)
        K.cam_orbit((0, 0, 0.0), 17.5, -6 + 8 * u, 4, 28)
    add(T.l0(5), scene, a2, "laps", ROOM)

    # every lap gained is one meeting: eleven gold marks round the dial
    def a3(S, u, lt, t):
        t0, t1 = T.l0(8), T.l1(9)
        h = 12.0 * K.seg(t, t0, t1)
        if t >= T.l0(10):
            h = 11.0 + 0.92 * K.seg(t, T.l0(10), T.l1(10))
        if t >= T.l0(11):
            h = 12.0
        set_hands(S, 12.0 + h)
        k_done = min(11, int(h * 11 / 12 + 1e-6))
        hide_marks(S, meet=k_done, gap=(t >= T.w(10, 3)))
        fl = None
        for k in range(1, 12):
            hk = 12.0 * k / 11
            if hk <= h < hk + 0.5 and t < T.l0(10):
                fl = (360.0 * k / 11, (h - hk) / 0.5)
        if t >= T.l0(11):
            fl = (0.0, K.seg(t, T.l0(11), T.l0(11) + 0.7))
        show_flash(S, *(fl if fl else (0, None)))
        K.cam_orbit((0, 0, 0.0), 18.0, -10 + 14 * u, 4, 28)
    add(T.l0(8), scene, a3, "meet", ROOM)

    # teaser: an escalator
    def bt(S):
        escalator(S)

    def at(S, u, lt, t):
        move_steps(S, t)
        K.cam_orbit((0, 0, 2.6), 15.0, -55 + 10 * u, 14, 28)
    add(T.w(12, 4), bt, at, "teaser", WARM)
    return L


NSTEP, RISE = 16, 0.45


def escalator(S):
    """an escalator rising along +x: steps ride a loop; side panels and handrails."""
    K.box("floor_lo", (-6.5, 0, -0.15), (5, 6, 0.3), "grey")
    K.box("floor_hi", (6.5, 0, 4.8 - 0.15), (5, 6, 0.3), "grey")
    ang = math.atan2(4.8, 8.0)
    for sd in (-1, 1):
        K.box("side%d" % sd, (0, sd * 1.05, 2.2), (9.4, 0.15, 1.6), "navy", rot=(0, -ang, 0))
        K.box("rail%d" % sd, (0, sd * 1.05, 3.25), (9.6, 0.22, 0.16), "dark", rot=(0, -ang, 0))
    S.steps = [K.box("st%d" % k, (0, 0, 0), (0.6, 1.8, RISE), "yellow" if k % 2 else "orange") for k in range(NSTEP)]


def move_steps(S, t):
    for k, s in enumerate(S.steps):
        ph = ((t * 0.35 + k / NSTEP) % 1.0)
        x = -4.0 + 8.0 * ph
        z = 4.8 * ph + RISE / 2
        s.location = (x, 0, z - 0.1)


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="كم مرة يلتقيان؟", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(0, 3), t1=T.l1(0) + 0.1, text="12:00", anchor="clock", dy=-40, size=110, bg=W_)
    add(type="emoji", t0=T.w(1, 2), t1=T.l1(1) + 0.1, code="2753", x=0.5, y=0.13, size=150)
    add(type="emoji", t0=T.l0(2), t1=T.l1(2) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 4), t1=T.w(4, 1), text="كل ساعة؟ 12", x=0.5, y=0.13, size=105, bg=W_)
    add(type="emoji", t0=T.w(4, 0), t1=T.w(4, 2), code="274c", x=0.5, y=0.24, size=130)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="11 مرة", x=0.5, y=0.13, size=125, bg=G_)
    add(type="card", t0=T.w(5, 2), t1=T.l1(5) + 0.1, text="الكبير: دورة كل ساعة", x=0.5, y=0.13, size=90, bg=W_)
    add(type="card", t0=T.w(6, 1), t1=T.l1(6) + 0.1, text="الصغير: دورة واحدة", x=0.5, y=0.13, size=90, bg=B)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="12 − 1 = 11", x=0.5, y=0.13, size=115, bg=Y_)
    for k in range(1, 12):
        t0 = T.l0(8) + (T.l1(9) - T.l0(8)) * k / 11.0
        add(type="card", t0=t0, t1=min(t0 + (T.l1(9) - T.l0(8)) / 11.0, T.l1(9) + 0.1), text=str(k), x=0.5, y=0.13,
            size=130, bg=G_ if k == 11 else W_, pop=True)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="لا يلتقيان", anchor="gap", dy=-80, size=95, bg=R_)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="12:00", x=0.5, y=0.13, size=120, bg=G_)
    add(type="card", t0=T.l0(12), t1=T.w(12, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(12, 4), t1=T.l1(12) + 0.6, text="غدا: السلم المتحرك", x=0.5, y=0.14, size=105, bg=W_)
    return O


def sfx(T):
    out = [("tick", 0.1), ("ding", T.w(0, 6)), ("whoosh", T.w(1, 2), -6), ("sting", T.l0(2)), ("stamp", T.l0(3)),
           ("ding", T.w(4, 2)), ("whoosh", T.w(5, 2), -8), ("pop", T.w(6, 1)), ("ding", T.w(7, 2))]
    out += [("ding", T.l0(8) + (T.l1(9) - T.l0(8)) * k / 11.0, -8) for k in range(1, 12)]
    out += [("groan", T.w(10, 3), -10), ("ding", T.w(11, 2)), ("ding", T.l0(12)), ("whoosh", T.w(12, 4), -6)]
    return out


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a stop before 'but they meet eleven times'; lift at the 12:00 return."""
    return [("muffle", T.l0(2), T.l1(2)), ("cut", T.l1(3), T.l0(4)), ("lift", T.l0(11), T.l1(11))]
