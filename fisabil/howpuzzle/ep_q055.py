"""FS-Q055 «لغز برج الأقراص» — the Tower of Hanoi.

Sources: Wikipedia "Tower of Hanoi"; MacTutor "The Towers of Hanoi" (mathshistory.st-andrews.ac.uk/Extras/Hanoi/).
Move a stack of discs to the last peg, one top disc at a time, never a larger disc on a smaller one. n discs need
2^n - 1 moves at least (3 discs: 7). Each extra disc roughly doubles the count, because the stack above the largest
disc must be moved twice (once off it, once back on top of it). In Édouard Lucas's 1883 story, temple priests move
64 golden discs; at one move per second that is 2^64 - 1 seconds, about 585 billion years: some 40 times the age of
the universe (13.8 billion years).

Pegs along x, camera on -y. hanoi() is reused by FS-H055's teaser.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
    from ep_h056 import terminal
except ImportError:      # post.py imports this file outside Blender
    K = PR = terminal = None

HIGHLIGHT = ["العمود", "ثلاثة", "أقراص", "الكبير", "الصغير", "الأخير", "العلوي", "سبع", "نقلات", "الذهبية",
             "الأربعة", "والستين", "ثانية", "أيام", "تتضاعف", "مرتين", "خمسمئة", "مليار", "الكون", "المبنى"]

NIGHT = {"bg": "grad:1a1636:3c3470", "clouds": False, "vignette": 0.4}
TEAL = {"bg": "grad:1f8a8a:c8f5ee", "clouds": False, "vignette": 0.25}
TEMPLE = {"bg": "grad:7a3a12:f5c070", "clouds": False, "vignette": 0.35}
SPACE = {"bg": "grad:05040f:1d1840", "clouds": False, "vignette": 0.5}
SKY = {"bg": "grad:7cc8ff:fff4d6", "clouds": True, "sun": (0.4, -0.7, 0.6)}

PX = (-2.5, 0.0, 2.5)
DH = 0.32
COLS = ("red", "orange", "yellow", "green", "teal", "blue", "purple", "pink")


def hanoi(S, n=3, gold=False, scale=1.0):
    """board + 3 pegs + n discs on the first peg (largest at the bottom). S.disc[k], k = 0 is the smallest."""
    K.box("board", (0, 0, -0.15), (8.2 * scale, 3.0, 0.3), "wood_d")
    for k, x in enumerate(PX):
        K.cyl("peg%d" % k, (x * scale, 0, 1.6), 0.12, 3.2, "wood", verts=12)
    S.disc = []
    for k in range(n):
        r = (0.45 + 0.95 * k / max(1, n - 1)) * scale if n > 1 else 0.9
        d = K.torus("d%d" % k, (PX[0] * scale, 0, 0), r * 0.62 + 0.18, 0.2, "gold" if gold else COLS[k % 8],
                    seg=36, rseg=10)
        d.scale = (1, 1, 0.75)
        S.disc.append(d)
    S.n = n
    S.scale = scale
    place(S, [list(range(n - 1, -1, -1)), [], []])
    return S.disc


def place(S, pegs):
    for p, stack in enumerate(pegs):
        for h, k in enumerate(stack):
            S.disc[k].location = (PX[p] * S.scale, 0, 0.17 + DH * h)


def moves(n, a=0, b=2, c=1, out=None):
    out = [] if out is None else out
    if n == 0:
        return out
    moves(n - 1, a, c, b, out)
    out.append((n - 1, a, b))
    moves(n - 1, c, b, a, out)
    return out


def play(S, f):
    """position the discs after f moves (fractional part = the disc in flight, lifted over the pegs)."""
    mv = moves(S.n)
    pegs = [list(range(S.n - 1, -1, -1)), [], []]
    whole = int(min(f, len(mv)))
    for k in range(whole):
        d, a, b = mv[k]
        pegs[a].remove(d)
        pegs[b].append(d)
    place(S, pegs)
    if whole < len(mv):
        fr = f - whole
        d, a, b = mv[whole]
        if fr > 0:
            h0 = 0.17 + DH * (len(pegs[a]) - 1)
            h1 = 0.17 + DH * len(pegs[b])
            top = 3.6
            x = K.mix(PX[a], PX[b], K.ease(K.seg(fr, 0.3, 0.7))) * S.scale
            if fr < 0.3:
                z = K.mix(h0, top, fr / 0.3)
            elif fr < 0.7:
                z = top
            else:
                z = K.mix(top, h1, (fr - 0.7) / 0.3)
            S.disc[d].location = (x, 0, z)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- three discs, the rules ----------
    def b0(S):
        hanoi(S, 3)
        S.anchors.update(pegA=(PX[0], 0, 3.4), pegC=(PX[2], 0, 3.4), big=(PX[0] + 1.4, 0, 0.2),
                         small=(PX[0] + 1.0, 0, 0.9))

    def a0(S, u, lt, t):
        # an illegal try on line 4: the big disc hovers over the small one, then drops back
        if T.l0(4) <= t < T.l1(4):
            k = math.sin(math.pi * K.seg(t, T.l0(4), T.l1(4)))
            S.disc[0].location = (PX[2], 0, 0.17)
            S.disc[2].location = (K.mix(PX[0], PX[2], k), 0, 0.17 + 2.4 * k)
            S.disc[1].location = (PX[0], 0, 0.17)
        elif t >= T.l0(3) and t < T.l0(4):
            k = math.sin(math.pi * K.seg(t, T.l0(3), T.l1(3)))
            S.disc[0].location = (PX[0], 0, 0.17 + 2 * DH + 1.2 * k)
        K.cam_orbit((0, 0, 1.2), 13.5 - 1.0 * u, -10 + 15 * u, 18, 30)
    add(0.0, b0, a0, "rules", TEAL)

    # ---------- solved in seven moves ----------
    def b1(S):
        hanoi(S, 3)

    def a1(S, u, lt, t):
        play(S, 7.0 * K.seg(t, T.w(5, 3), T.l1(5) + 0.2))
        K.cam_orbit((0, 0, 1.2), 13.0, 8 * math.sin(t * 0.5), 20, 30)
    add(T.l0(5), b1, a1, "seven", TEAL)

    # ---------- the story: 64 golden discs, one move a second ----------
    def b2(S):
        K.box("floor", (0, 0, -0.4), (40, 40, 0.4), "stone_d")
        for k in range(6):
            K.cyl("col%d" % k, (-7.0 + 2.8 * k, 4.0, 3.0), 0.45, 6.0, "stone", verts=16)
        S.board = K.box("board", (0, 0, -0.1), (8.2, 3.0, 0.3), "gold")
        for k, x in enumerate(PX):
            K.cyl("peg%d" % k, (x, 0, 3.0), 0.1, 6.2, "gold", verts=12)
        S.d = [K.cyl("g%d" % k, (PX[0], 0, 0.1 + 0.085 * k), 1.45 - 0.019 * k, 0.07, "gold" if k % 2 else "orange",
                     verts=32) for k in range(64)]
        S.pr = [K.Bean("pr%d" % k, (x, -2.6, 0), body="cream", h=0.9) for k, x in enumerate((-4.3, 2.4))]
        S.anchors.update(tower=(PX[0], 0, 6.6), clock=(2.5, 0, 5.0))

    def a2(S, u, lt, t):
        for k, b in enumerate(S.pr):
            b.root.rotation_euler.z = math.radians(25 if k == 0 else -25)
            b.pose(t, arms=(0.4, 0.4), brow=0.2)
        K.cam_orbit((-0.9, 0, 2.8), 15.0 - 1.5 * u, -12 + 20 * u, 10, 28)
        return {"bg": "grad:1a1636:3c3470"} if t >= T.l0(9) else {}
    add(T.l0(6), b2, a2, "story", dict(TEMPLE, subcut=0))     # 64 discs fully in frame

    # ---------- why it doubles: the stack above the biggest disc moves twice ----------
    def b3(S):
        hanoi(S, 4)
        S.anchors.update(top=(0, 0, 3.4))

    def a3(S, u, lt, t):
        # 15 moves of 4 discs during lines 11-12, with the two big halves clearly visible
        play(S, 15.0 * K.seg(t, T.l0(11), T.l1(12) - 0.2))
        K.cam_orbit((0, 0, 1.2), 13.5, -12 + 18 * u, 20, 30)
    add(T.l0(10), b3, a3, "double", TEAL)

    # ---------- 64 discs: more than five hundred billion years; longer than the age of the universe ----------
    def b4(S):
        S.stars = [K.sphere("st%d" % k, ((k * 37 % 41) - 20, 12 + (k * 13 % 7), (k * 29 % 31) - 8), 0.08 + 0.04 * (k % 3),
                            "white", seg=6, rings=4) for k in range(70)]
        S.sun = K.sphere("sun", (-6, 6, 4), 1.2, "yellow", seg=24, rings=12)
        S.earth = K.sphere("earth", (-2.5, 3, 1.5), 0.5, "blue", seg=20, rings=10)
        S.d = [K.cyl("g%d" % k, (2.6, 0, -4 + 0.14 * k), 1.6 - 0.02 * k, 0.11, "gold" if k % 2 else "orange", verts=28)
               for k in range(64)]
        S.anchors.update(tower=(2.6, 0, 5.6))

    def a4(S, u, lt, t):
        K.cam_orbit((0.4, 2.0, 1.2), 17.0 + 3 * u, -6 + 10 * u, 6, 28)
    add(T.l0(13), b4, a4, "years", SPACE)

    # ---------- teaser: the building that stays still while the ground shakes ----------
    def b5(S):
        terminal(S, (0, 0, 0), w=18.0)
        S.anchors.update(bld=(0, 0, 5.0))

    def a5(S, u, lt, t):
        S.ground.location.x = 0.35 * math.sin(13 * t)
        K.cam_orbit((0, 0, 2.0), 30.0, -25 + 15 * u, 12, 28)
    add(T.l0(15), b5, a5, "tease", SKY)
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="ثلاثة أقراص", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 0), t1=T.l1(1) + 0.1, text="الكبير في الأسفل", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(2, 5), t1=T.l1(2) + 0.1, text="العمود الأخير", anchor="pegC", dy=-60, size=95, bg=Y_)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="القرص العلوي فقط", x=0.5, y=0.13, size=95, bg=W_)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="لا يجلس الكبير فوق الصغير", x=0.5, y=0.13, size=78, bg=R)
    add(type="emoji", t0=T.w(4, 3), t1=T.l1(4) + 0.1, code="274c", x=0.5, y=0.22, size=110)
    add(type="card", t0=T.w(5, 6), t1=T.l1(5) + 0.4, text="سبع نقلات", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="الأربعة والستين", anchor="tower", dy=-60, size=95, bg=Y_)
    add(type="card", t0=T.w(7, 4), t1=T.l1(7) + 0.1, text="في ثانية", x=0.5, y=0.13, size=110, bg=W_)
    add(type="text", t0=T.l0(8), t1=T.l1(8) + 0.1, text="فمتى ينهون اللغز؟", x=0.5, y=0.12, size=105, fill=Y_)
    add(type="emoji", t0=T.l0(9), t1=T.l1(9) + 0.1, code="23f8", x=0.5, y=0.14, size=150)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="اكتب جوابك", x=0.5, y=0.25, size=95, bg=Y_)
    add(type="card", t0=T.w(10, 6), t1=T.l1(10) + 0.1, text="في أيام", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(11, 2), t1=T.l1(11) + 0.1, text="تتضاعف", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(12, 5), t1=T.l1(12) + 0.1, text="مرتين", x=0.5, y=0.13, size=120, bg=B)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.1, text="أكثر من خمسمئة مليار سنة", x=0.5, y=0.13, size=78,
        bg=Y_)
    add(type="card", t0=T.w(14, 3), t1=T.l1(14) + 0.1, text="أطول من عمر الكون", x=0.5, y=0.13, size=92, bg=W_)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.1, text="بعشرات المرات", x=0.5, y=0.21, size=95, bg=G_)
    add(type="card", t0=T.w(15, 5), t1=T.l1(15) + 0.6, text="والأرض تهتز", anchor="bld", dy=-80, size=100, bg=Y_)
    return O


def sfx(T):
    return [("pop", 0.2), ("pop", T.w(1, 0)), ("whoosh", T.w(2, 2), -8), ("pop", T.w(3, 3)), ("buzz", T.w(4, 3), -8),
            ("tick", T.w(5, 3), -6), ("ding", T.w(5, 6)), ("rumble", T.l0(6), -12), ("tick", T.w(7, 4)),
            ("sting", T.l0(9)), ("groan", T.w(10, 6), -10), ("riser", T.w(11, 2), -10), ("ding", T.w(12, 5)),
            ("boom", T.w(13, 5), -8), ("ding", T.w(14, 3)), ("rumble", T.l0(15), -8)]


def music_cues(T):
    return [(0.0, "Run_Amok.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled in the pause; a cut before 'but the moves double'; lift on the huge number."""
    return [("muffle", T.l0(9), T.l1(9)), ("cut", T.l0(11) - 0.5, T.l0(11)), ("lift", T.l0(13), T.l1(14))]
