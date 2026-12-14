"""Shared props for the March 2027 Idiom Zoo packs (IZ-096 on). Same conventions as iz_pack_props and
iz_pack_props2: (x, y) is the prop's anchor in world px (usually its bottom centre or its centre, as noted),
s its scale; callers that pop a prop in keep the scale(0) guard."""
import math
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

RED = (0.92, 0.28, 0.30)
GOLD = (1.0, 0.80, 0.26)
GREY = (0.64, 0.62, 0.72)
HIPPO = (0.62, 0.56, 0.74)
TOMATO = (0.92, 0.26, 0.24)
BUTTER = (1.0, 0.88, 0.40)


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# ---- time flies ----
def winged_clock(ctx, x, y, s=1.0, t=0.0, flap=True):
    """Alarm clock with flapping wings; (x, y) = face centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    f = 0.55 * math.sin(t * 14) if flap else 0.2
    for sgn in (-1, 1):                         # wings behind the clock
        ctx.save(); ctx.translate(sgn * 70, -10); ctx.rotate(sgn * (-0.35 + f)); ctx.scale(sgn, 1)
        ctx.move_to(0, 0); ctx.curve_to(40, -80, 120, -100, 150, -60); ctx.curve_to(120, -40, 130, -10, 100, 0)
        ctx.curve_to(110, 20, 60, 30, 0, 20); ctx.close_path(); D.fill_stroke(ctx, WHITE, lw=6)
        for k in range(3):
            ctx.move_to(40 + 30 * k, 10 - 8 * k); ctx.line_to(70 + 25 * k, -40 - 10 * k)
        ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    for sgn in (-1, 1):                         # bells and legs
        ctx.arc(sgn * 48, -78, 26, math.pi, 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, GOLD, lw=6)
        ctx.move_to(sgn * 40, 70); ctx.line_to(sgn * 58, 100); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.arc(0, 0, 84, 0, 2 * math.pi); D.fill_stroke(ctx, RED, lw=7)
    ctx.arc(0, 0, 66, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=5)
    for k in range(12):
        a = k * math.pi / 6
        ctx.move_to(56 * math.cos(a), 56 * math.sin(a)); ctx.line_to(62 * math.cos(a), 62 * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    for L, w, sp in ((40, 8, 1.0), (54, 5, 12.0)):
        a = t * sp - math.pi / 2
        ctx.move_to(0, 0); ctx.line_to(L * math.cos(a), L * math.sin(a))
        ctx.set_line_width(w); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(0, 0, 8, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def butterfly_net(ctx, x0, y0, ang, L=260, r=70):
    """Net held at (x0, y0) (the paw), pointing at angle ang (radians, 0 = right)."""
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(ang)
    ctx.move_to(0, 0); ctx.line_to(L, 0); ctx.set_source_rgb(0.62, 0.42, 0.26); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    ctx.save(); ctx.translate(L + r, 0)
    ctx.move_to(-r * 0.9, -r * 0.4); ctx.curve_to(-r * 0.2, r * 1.9, r * 0.9, r * 1.6, r * 0.9, 0)
    ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(4); ctx.stroke()
    for k in range(4):
        u = -0.6 + 0.4 * k
        ctx.move_to(u * r, -r * 0.3); ctx.curve_to(u * r, r * 0.6, u * r * 0.6 + 10, r * 1.2, r * 0.2, r * 1.3)
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(3); ctx.stroke()
    _ell(ctx, 0, 0, r, r * 0.42); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.restore(); ctx.restore()


def calendar(ctx, x, y, s=1.0, day="MON", a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -110, -120, 220, 240, 22); D.fill_stroke(ctx, WHITE, lw=7)
    D.rrect(ctx, -110, -120, 220, 70, 22); D.fill_stroke(ctx, RED, lw=7)
    for sx in (-60, 60):
        D.rrect(ctx, sx - 8, -140, 16, 44, 8); D.fill_stroke(ctx, (0.80, 0.80, 0.86), lw=4)
    D.text(ctx, day, 0, 50, 64, INK)
    ctx.restore()


# ---- sneeze ----
def tissue_box(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -80, -80, 160, 80, 12); D.fill_stroke(ctx, (0.56, 0.78, 0.98), lw=6)
    ctx.move_to(-20, -80); ctx.curve_to(-40, -140, 10, -150, 0, -170); ctx.curve_to(30, -140, 40, -110, 24, -80)
    ctx.close_path(); D.fill_stroke(ctx, WHITE, lw=5)
    ctx.restore()


def sneeze_cloud(ctx, x, y, s=1.0, a=1.0, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    for dx, dy, r in ((0, 0, 40), (50, -20, 46), (100, 6, 52), (150, -14, 44), (60, 30, 36)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.set_source_rgba(0.86, 0.96, 0.86, 0.85 * a); ctx.fill()
    for k in range(9):
        ctx.arc(20 + 19 * k, -30 + 34 * math.sin(k * 2.1), 6, 0, 2 * math.pi)
        ctx.set_source_rgba(0.46, 0.80, 0.36, a); ctx.fill()
    ctx.restore()


def sleeve_arm(ctx, x, y, s=1.0, col=(0.36, 0.62, 0.94)):
    """A bent arm with the elbow raised in front of a face: the vampire sneeze shield. (x, y) = elbow."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-160, 120); ctx.line_to(0, 0); ctx.line_to(-150, -70)
    ctx.set_source_rgb(*INK); ctx.set_line_width(82); ctx.set_line_cap(1); ctx.set_line_join(1); ctx.stroke()
    ctx.move_to(-160, 120); ctx.line_to(0, 0); ctx.line_to(-150, -70)
    ctx.set_source_rgb(*col); ctx.set_line_width(66); ctx.stroke()
    ctx.restore()


# ---- doghouse ----
def doghouse(ctx, x, y, w=300, h=260, name="BRUNO", col=(0.88, 0.32, 0.30)):
    """(x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(-w / 2, -h, w, h); D.fill_stroke(ctx, col, lw=7)
    for k in range(1, 4):
        ctx.move_to(-w / 2, -h * k / 4); ctx.line_to(w / 2, -h * k / 4)
    ctx.set_source_rgba(*INK, 0.25); ctx.set_line_width(4); ctx.stroke()
    ctx.move_to(-w / 2 - 34, -h + 6); ctx.line_to(0, -h - h * 0.62); ctx.line_to(w / 2 + 34, -h + 6); ctx.close_path()
    D.fill_stroke(ctx, (0.40, 0.30, 0.26), lw=7)
    dw = w * 0.46
    ctx.move_to(-dw / 2, 0); ctx.line_to(-dw / 2, -h * 0.5); ctx.arc(0, -h * 0.5, dw / 2, math.pi, 2 * math.pi)
    ctx.line_to(dw / 2, 0); ctx.close_path(); D.fill_stroke(ctx, (0.18, 0.14, 0.16), lw=6)
    if name:
        D.font(ctx, 34); tw = D.text_w(ctx, name) + 30
        D.rrect(ctx, -tw / 2, -h - h * 0.34, tw, 48, 10); D.fill_stroke(ctx, (1.0, 0.95, 0.84), lw=5)
        D.text(ctx, name, 0, -h - h * 0.34 + 36, 34, INK)
    ctx.restore()


def pillow(ctx, x, y, s=1.0, rot=0.0, col=(0.70, 0.86, 1.0)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-80, -50); ctx.curve_to(-30, -36, 30, -36, 80, -50); ctx.curve_to(66, 0, 66, 0, 80, 50)
    ctx.curve_to(30, 36, -30, 36, -80, 50); ctx.curve_to(-66, 0, -66, 0, -80, -50); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6); ctx.restore()


def bowl(ctx, x, y, s=1.0, col=(0.36, 0.62, 0.94), food=(0.70, 0.46, 0.26)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(6):
        ctx.arc(-50 + 20 * k, -34 - 8 * (k % 2), 16, 0, 2 * math.pi); D.fill_stroke(ctx, food, lw=4)
    ctx.move_to(-80, -36); ctx.line_to(80, -36); ctx.line_to(60, 0); ctx.line_to(-60, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6); ctx.restore()


def whole_cake(ctx, x, y, s=1.0, candles=3, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -130, -130, 260, 130, 20); D.fill_stroke(ctx, (0.98, 0.88, 0.62), lw=7)
    ctx.move_to(-130, -100)
    for k in range(9):
        ctx.curve_to(-130 + 29 * k + 10, -60, -130 + 29 * k + 20, -60, -130 + 29 * (k + 1), -100)
    ctx.line_to(130, -130); ctx.line_to(-130, -130); ctx.close_path(); D.fill_stroke(ctx, (0.98, 0.62, 0.74), lw=6)
    for k in range(candles):
        cx = -60 + 60 * k
        ctx.rectangle(cx - 8, -190, 16, 60); D.fill_stroke(ctx, (0.56, 0.78, 0.98), lw=4)
        fl = 1 + 0.15 * math.sin(t * 9 + k)
        _ell(ctx, cx, -210, 10 * fl, 18 * fl); D.fill_stroke(ctx, GOLD, lw=3)
    ctx.restore()


# ---- piano ----
def keyboard(ctx, x, y, w=440, h=110, lit=-1, n=10):
    """Piano keys facing the viewer; (x, y) = top centre. lit = index of a key lit up (or -1)."""
    kw = w / n
    for i in range(n):
        ctx.rectangle(x - w / 2 + i * kw, y, kw, h)
        D.fill_stroke(ctx, (1.0, 0.90, 0.46) if i == lit else WHITE, lw=4)
    for i in range(n - 1):
        if i % 7 in (2, 6):
            continue
        ctx.rectangle(x - w / 2 + (i + 1) * kw - kw * 0.3, y, kw * 0.6, h * 0.6); ctx.set_source_rgb(*INK); ctx.fill()


def grand_piano(ctx, x, y, s=1.0):
    """Side view grand piano body with its lid up; (x, y) = floor under the keyboard end."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for lx in (20, 380):
        ctx.rectangle(lx, -220, 26, 220); D.fill_stroke(ctx, (0.16, 0.14, 0.18), lw=5)
    ctx.move_to(0, -300); ctx.line_to(420, -300); ctx.curve_to(470, -300, 480, -230, 420, -220); ctx.line_to(0, -220)
    ctx.close_path(); D.fill_stroke(ctx, (0.16, 0.14, 0.18), lw=6)
    ctx.move_to(10, -300); ctx.line_to(380, -470); ctx.line_to(400, -450); ctx.line_to(60, -300); ctx.close_path()
    D.fill_stroke(ctx, (0.22, 0.20, 0.26), lw=6)
    ctx.move_to(60, -300); ctx.line_to(380, -455); ctx.set_source_rgb(0.80, 0.70, 0.40); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


# ---- hippo / horse ----
def hippo(ctx, x, y, s=1.0, t=0.0, shades=True, hat=False):
    """Hippo head floating at the water line; (x, y) = water line under the snout."""
    ctx.save(); ctx.translate(x, y + 6 * math.sin(t * 2)); ctx.scale(s, s)
    _ell(ctx, -10, -150, 150, 110); D.fill_stroke(ctx, HIPPO, lw=8)            # head
    _ell(ctx, 40, -60, 170, 90); D.fill_stroke(ctx, HIPPO, lw=8)               # snout
    for sx in (-30, 100):
        _ell(ctx, sx, -110, 16, 10); ctx.set_source_rgb(*INK); ctx.fill()     # nostrils
    for sx in (-110, 60):
        _ell(ctx, sx, -250, 28, 22); D.fill_stroke(ctx, HIPPO, lw=6)          # ears
        _ell(ctx, sx, -250, 12, 9); ctx.set_source_rgb(0.92, 0.62, 0.70); ctx.fill()
    if shades:
        for ex in (-80, 30):
            D.rrect(ctx, ex - 42, -215, 84, 52, 16); D.fill_stroke(ctx, (0.12, 0.12, 0.16), lw=5)
            ctx.move_to(ex - 20, -200); ctx.line_to(ex + 4, -200); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(-38, -190); ctx.line_to(-12, -190); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    else:
        for ex in (-80, 30):
            ctx.arc(ex, -195, 20, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=4)
            ctx.arc(ex + 5, -192, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-40, -40); ctx.curve_to(20, -10, 100, -10, 160, -40); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    if hat:
        cowboy_hat(ctx, -20, -240, 1.0)
    ctx.restore()


def cowboy_hat(ctx, x, y, s=1.0, rot=0.0, col=(0.70, 0.46, 0.24)):
    """(x, y) = middle of the brim."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-150, 0); ctx.curve_to(-120, 30, 120, 30, 150, 0); ctx.curve_to(120, 10, -120, 10, -150, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6)
    ctx.move_to(-80, 8); ctx.curve_to(-90, -80, -60, -110, -20, -90); ctx.curve_to(0, -80, 0, -80, 20, -90)
    ctx.curve_to(60, -110, 90, -80, 80, 8); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(-82, -22, 164, 18); D.fill_stroke(ctx, (0.40, 0.24, 0.14), lw=4)
    ctx.restore()


def saddle(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-110, 0); ctx.curve_to(-100, -60, -60, -40, 0, -40); ctx.curve_to(50, -40, 70, -110, 110, -90)
    ctx.curve_to(120, -40, 100, 20, 60, 30); ctx.curve_to(0, 40, -80, 40, -110, 0); ctx.close_path()
    D.fill_stroke(ctx, (0.62, 0.34, 0.20), lw=6)
    ctx.move_to(-10, 30); ctx.line_to(-10, 110); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.rrect(ctx, -30, 100, 40, 30, 8); D.fill_stroke(ctx, GOLD, lw=4)
    ctx.restore()


def horse_head(ctx, x, y, s=1.0, col=(0.74, 0.50, 0.30), mane=(0.36, 0.22, 0.14), stripes=False):
    """Simple side-view horse head facing right; (x, y) = neck base. stripes=True paints a zebra."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-50, 0); ctx.curve_to(-60, -120, -40, -200, 10, -220); ctx.curve_to(60, -230, 140, -160, 160, -110)
    ctx.curve_to(170, -80, 140, -60, 110, -70); ctx.curve_to(80, -80, 50, -80, 40, -40); ctx.line_to(40, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=7)
    if stripes:
        ctx.save(); ctx.move_to(-50, 0); ctx.curve_to(-60, -120, -40, -200, 10, -220); ctx.curve_to(60, -230, 140, -160, 160, -110)
        ctx.curve_to(170, -80, 140, -60, 110, -70); ctx.curve_to(80, -80, 50, -80, 40, -40); ctx.line_to(40, 0); ctx.close_path(); ctx.clip()
        for k in range(7):
            ctx.move_to(-60 + 30 * k, 10); ctx.curve_to(-40 + 30 * k, -80, -10 + 34 * k, -150, 20 + 30 * k, -240)
        ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.stroke(); ctx.restore()
        ctx.move_to(-50, 0); ctx.curve_to(-60, -120, -40, -200, 10, -220); ctx.curve_to(60, -230, 140, -160, 160, -110)
        ctx.curve_to(170, -80, 140, -60, 110, -70); ctx.curve_to(80, -80, 50, -80, 40, -40); ctx.line_to(40, 0); ctx.close_path()
        ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-10, -215); ctx.line_to(-20, -270); ctx.line_to(20, -225); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    for k in range(5):                           # mane
        ctx.move_to(-48 + 2 * k, -30 - 40 * k); ctx.curve_to(-90, -40 - 40 * k, -86, -70 - 40 * k, -40 + 4 * k, -70 - 40 * k)
    ctx.set_source_rgb(*mane); ctx.set_line_width(20); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(60, -160, 12, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(140, -100, 7, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


# ---- rain ----
def kitten(ctx, x, y, s=1.0, col=(0.98, 0.70, 0.40), t=0.0):
    """(x, y) = head centre; a tiny body hangs below."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 52, 30, 34); D.fill_stroke(ctx, col, lw=5)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 18, -36); ctx.line_to(sgn * 40, -66); ctx.line_to(sgn * 44, -20); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    ctx.arc(0, 0, 44, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    for sgn in (-1, 1):
        ctx.arc(sgn * 16, -6, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        for k in (-1, 1):
            ctx.move_to(sgn * 22, 12); ctx.line_to(sgn * 58, 8 + 10 * k)
        ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-6, 8); ctx.line_to(6, 8); ctx.line_to(0, 15); ctx.close_path(); ctx.set_source_rgb(0.92, 0.46, 0.52); ctx.fill()
    ctx.move_to(30, 60); ctx.curve_to(70, 50 + 10 * math.sin(t * 5), 70, 20, 56, 10)
    ctx.set_source_rgb(*INK); ctx.set_line_width(13); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(30, 60); ctx.curve_to(70, 50 + 10 * math.sin(t * 5), 70, 20, 56, 10)
    ctx.set_source_rgb(*col); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()


def puppy(ctx, x, y, s=1.0, col=(0.92, 0.86, 0.76), ear=(0.52, 0.36, 0.24)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 54, 30, 34); D.fill_stroke(ctx, col, lw=5)
    for sgn in (-1, 1):
        _ell(ctx, sgn * 44, 6, 16, 34); D.fill_stroke(ctx, ear, lw=5)
    ctx.arc(0, 0, 44, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    for sgn in (-1, 1):
        ctx.arc(sgn * 16, -8, 7, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    _ell(ctx, 0, 10, 10, 7); ctx.fill()
    ctx.arc(0, 22, 7, 0, math.pi); ctx.set_source_rgb(1.0, 0.5, 0.52); ctx.fill()
    ctx.restore()


def basket(ctx, x, y, s=1.0):
    """(x, y) = rim centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    ctx.arc(0, 0, 90, math.pi, 2 * math.pi); ctx.set_source_rgb(0.80, 0.58, 0.32); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(-110, 0); ctx.line_to(110, 0); ctx.line_to(80, 110); ctx.line_to(-80, 110); ctx.close_path()
    D.fill_stroke(ctx, (0.80, 0.58, 0.32), lw=7)
    for k in range(1, 3):
        ctx.move_to(-110 + 10 * k, 36 * k); ctx.line_to(110 - 10 * k, 36 * k)
    for k in range(-3, 4):
        ctx.move_to(30 * k, 0); ctx.line_to(24 * k, 110)
    ctx.set_source_rgba(*INK, 0.35); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def rain(ctx, t, x0=0, x1=1080, y0=140, y1=1300, n=40, speed=1.6, a=0.6, lw=5):
    for i in range(n):
        ph = (t * speed + i * 0.137) % 1.0
        x = x0 + ((i * 211) % 1000) / 1000.0 * (x1 - x0) - 40 * ph
        y = y0 + (y1 - y0) * ph
        ctx.move_to(x, y); ctx.line_to(x - 14, y + 46)
    ctx.set_source_rgba(0.40, 0.60, 0.92, a); ctx.set_line_width(lw); ctx.set_line_cap(1); ctx.stroke()


# ---- boxing / towels ----
def kangaroo(ctx, x, y, s=1.0, t=0.0, gloves=True, flip=1, mood="happy"):
    """Standing kangaroo facing left (flip=-1 faces right); (x, y) = feet on the ground."""
    col = (0.80, 0.56, 0.36)
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    ctx.move_to(60, -60); ctx.curve_to(160, -40, 200, 0, 220, 0); ctx.curve_to(170, -10, 120, -10, 60, -20)
    ctx.close_path(); D.fill_stroke(ctx, col, lw=6)                                   # tail
    _ell(ctx, 0, -10, 80, 18); D.fill_stroke(ctx, col, lw=5)                            # feet
    _ell(ctx, 10, -140, 90, 130); D.fill_stroke(ctx, col, lw=7)                        # body
    _ell(ctx, -10, -120, 50, 80); D.fill_stroke(ctx, (0.96, 0.86, 0.70), lw=4)          # belly
    for sgn in (-1, 1):
        _ell(ctx, sgn * 34 + 10, -384, 18, 52); D.fill_stroke(ctx, col, lw=5)          # ears
    _ell(ctx, -10, -310, 66, 60); D.fill_stroke(ctx, col, lw=7)                        # head
    _ell(ctx, -60, -290, 40, 28); D.fill_stroke(ctx, col, lw=6)                        # snout
    ctx.arc(-92, -296, 9, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for ex in (-34, 6):
        ctx.arc(ex, -326, 13, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=3)
        ctx.arc(ex - 4, -324, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    if mood == "happy":
        ctx.arc(-62, -276, 14, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    if gloves:
        for k, (gx, gy) in enumerate(((-90, -190), (-50, -230))):
            ctx.save(); ctx.translate(gx + 6 * math.sin(t * 8 + k * 2), gy)
            _ell(ctx, 0, 0, 34, 30); D.fill_stroke(ctx, RED, lw=6); ctx.restore()
    ctx.restore()


def towel(ctx, x, y, s=1.0, rot=0.0, col=WHITE, stripe=(0.36, 0.62, 0.94)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-60, -40); ctx.curve_to(-20, -54, 20, -30, 60, -44); ctx.line_to(66, 40)
    ctx.curve_to(20, 54, -20, 30, -66, 44); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    ctx.move_to(-62, 20); ctx.curve_to(-20, 30, 20, 10, 64, 22); ctx.set_source_rgb(*stripe); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def ring_ropes(ctx, y_floor, x0=-20, x1=1100, t=0.0):
    for x in (60, 1020):
        if x0 < x < x1:
            D.rrect(ctx, x - 18, y_floor - 470, 36, 470, 10); D.fill_stroke(ctx, (0.88, 0.88, 0.92), lw=6)
    for k, col in enumerate(((0.92, 0.28, 0.30), WHITE, (0.30, 0.52, 0.92))):
        yy = y_floor - 420 + 120 * k
        ctx.move_to(x0, yy); ctx.curve_to(400, yy + 16, 700, yy + 16, x1, yy)
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(x0, yy); ctx.curve_to(400, yy + 16, 700, yy + 16, x1, yy)
        ctx.set_source_rgb(*col); ctx.set_line_width(9); ctx.stroke()


# ---- tomatoes ----
def tomato_slice(ctx, x, y, r=40, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.arc(0, 0, r, 0, 2 * math.pi); D.fill_stroke(ctx, TOMATO, lw=5)
    ctx.arc(0, 0, r * 0.78, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.46, 0.40); ctx.fill()
    for k in range(5):
        a = k * 2 * math.pi / 5
        _ell(ctx, r * 0.42 * math.cos(a), r * 0.42 * math.sin(a), r * 0.13, r * 0.2)
        ctx.set_source_rgb(1.0, 0.90, 0.60); ctx.fill()
    ctx.arc(0, 0, r * 0.14, 0, 2 * math.pi); ctx.set_source_rgb(0.98, 0.70, 0.62); ctx.fill()
    ctx.restore()


def tomato(ctx, x, y, r=50):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, TOMATO, lw=6)
    for k in range(5):
        a = -math.pi / 2 + (k - 2) * 0.6
        ctx.move_to(x, y - r * 0.9); ctx.line_to(x + r * 0.5 * math.cos(a), y - r * 0.9 + r * 0.5 * math.sin(a) + r * 0.3)
    ctx.set_source_rgb(0.26, 0.62, 0.30); ctx.set_line_width(9); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(x - r * 0.35, y - r * 0.3, r * 0.16, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()


def keys(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.arc(0, 0, 26, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for k, ang in enumerate((0.3, -0.5)):
        ctx.save(); ctx.rotate(ang); ctx.translate(26, 0)
        D.rrect(ctx, 0, -18, 44, 36, 12); D.fill_stroke(ctx, GOLD if k == 0 else (0.80, 0.82, 0.88), lw=5)
        ctx.rectangle(44, -6, 70, 12); D.fill_stroke(ctx, GOLD if k == 0 else (0.80, 0.82, 0.88), lw=4)
        ctx.rectangle(90, 6, 10, 14); ctx.rectangle(104, 6, 8, 10); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.restore()
    ctx.restore()


def flag_de(ctx, x, y, w=150, h=96):
    for k, col in enumerate(((0.10, 0.10, 0.12), (0.86, 0.16, 0.18), (1.0, 0.80, 0.10))):
        ctx.rectangle(x - w / 2, y - h / 2 + k * h / 3, w, h / 3 + 0.5); ctx.set_source_rgb(*col); ctx.fill()
    ctx.rectangle(x - w / 2, y - h / 2, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()


def qmark(ctx, x, y, size=70, a=1.0, col=(0.36, 0.62, 0.94)):
    D.text(ctx, "?", x, y, size, col, INK, sw=5, alpha=a)


# ---- butter ----
def butter_knife(ctx, x, y, s=1.0, rot=0.0):
    """(x, y) = grip end; the blade points along +x before rotation."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, 0, -18, 120, 36, 16); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=6)
    ctx.move_to(120, -20); ctx.line_to(330, -26); ctx.curve_to(380, -24, 380, 20, 330, 22); ctx.line_to(120, 20); ctx.close_path()
    D.fill_stroke(ctx, (0.86, 0.88, 0.94), lw=6)
    ctx.move_to(260, -26); ctx.curve_to(300, -40, 350, -36, 370, -10); ctx.line_to(330, 0); ctx.close_path()
    D.fill_stroke(ctx, BUTTER, lw=4)
    ctx.restore()


def butter_pat(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-60, -10); ctx.line_to(30, -34); ctx.line_to(70, -10); ctx.line_to(-20, 14); ctx.close_path()
    D.fill_stroke(ctx, (1.0, 0.95, 0.66), lw=5)
    ctx.move_to(-60, -10); ctx.line_to(-20, 14); ctx.line_to(-20, 44); ctx.line_to(-60, 20); ctx.close_path(); D.fill_stroke(ctx, BUTTER, lw=5)
    ctx.move_to(-20, 14); ctx.line_to(70, -10); ctx.line_to(70, 20); ctx.line_to(-20, 44); ctx.close_path(); D.fill_stroke(ctx, (0.96, 0.80, 0.30), lw=5)
    ctx.restore()


def cookie(ctx, x, y, r=40):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.86, 0.62, 0.34), lw=5)
    for k in range(5):
        a = k * 1.3
        ctx.arc(x + r * 0.5 * math.cos(a), y + r * 0.5 * math.sin(a), r * 0.13, 0, 2 * math.pi)
    ctx.set_source_rgb(0.32, 0.20, 0.14); ctx.fill()


def cookie_jar(ctx, x, y, s=1.0):
    """(x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -90, -220, 180, 220, 50); ctx.set_source_rgba(0.80, 0.92, 1.0, 0.6); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    for k, (cx, cy) in enumerate(((-30, -50), (34, -60), (0, -110), (-36, -150), (36, -140))):
        cookie(ctx, cx, cy, 34)
    D.rrect(ctx, -70, -250, 140, 40, 14); D.fill_stroke(ctx, RED, lw=6)
    ctx.restore()


# ---- ice ----
def crack(ctx, x, y, k, seed=1, r=260):
    """Ice crack spreading out from (x, y); k in 0..1 grows it."""
    if k <= 0.02:
        return
    for j in range(7):
        a = seed * 0.7 + j * 2 * math.pi / 7
        ctx.move_to(x, y); px, py = x, y
        for step in range(1, 5):
            u = step / 4.0 * k
            aa = a + 0.35 * math.sin(seed * 3 + j * 5 + step * 2.3)
            px = x + r * u * math.cos(aa); py = y + r * u * math.sin(aa) * 0.32
            ctx.line_to(px, py)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_join(1); ctx.stroke()


def skates(ctx, t, bx, by, s=1.0):
    """Two skate blades under Bruno's feet; (bx, by) = his ground point."""
    for fx in (-40, 40):
        x = bx + fx * s
        ctx.move_to(x - 40 * s, by + 18 * s); ctx.line_to(x + 44 * s, by + 18 * s); ctx.curve_to(x + 60 * s, by + 18 * s, x + 60 * s, by + 4 * s, x + 50 * s, by)
        ctx.set_source_rgb(0.82, 0.86, 0.92); ctx.set_line_width(8 * s); ctx.set_line_cap(1); ctx.stroke()
        for sx in (-24, 24):
            ctx.move_to(x + sx * s, by + 6 * s); ctx.line_to(x + sx * s, by + 18 * s)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5 * s); ctx.stroke()


def mug(ctx, x, y, s=1.0, t=0.0, col=(0.36, 0.62, 0.94)):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1.0
        ctx.move_to(-30 + 30 * k, -120 - 60 * ph); ctx.curve_to(-50 + 30 * k, -150 - 60 * ph, -10 + 30 * k, -170 - 60 * ph, -30 + 30 * k, -200 - 60 * ph)
        ctx.set_source_rgba(1, 1, 1, 0.8 * (1 - ph)); ctx.set_line_width(8); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(70, -55, 30, -math.pi / 2, math.pi / 2); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    ctx.arc(70, -55, 30, -math.pi / 2, math.pi / 2); ctx.set_source_rgb(*col); ctx.set_line_width(8); ctx.stroke()
    D.rrect(ctx, -70, -110, 140, 110, 20); D.fill_stroke(ctx, col, lw=6)
    _ell(ctx, 0, -108, 66, 12); ctx.set_source_rgb(0.50, 0.30, 0.20); ctx.fill()
    for k in range(3):
        ctx.arc(-26 + 26 * k, -114, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def gauge(ctx, x, y, r, frac, labels=None):
    """Semicircle meter: green on the left, red on the right; frac 0..1 sets the needle."""
    for k, col in enumerate(((0.40, 0.78, 0.42), (1.0, 0.80, 0.26), (0.92, 0.28, 0.30))):
        ctx.arc(x, y, r, math.pi + k * math.pi / 3, math.pi + (k + 1) * math.pi / 3); ctx.line_to(x, y); ctx.close_path()
        D.fill_stroke(ctx, col, lw=6)
    ctx.arc(x, y, r * 0.42, math.pi, 2 * math.pi); ctx.close_path(); D.fill_stroke(ctx, WHITE, lw=6)
    a = math.pi + math.pi * min(1.0, max(0.0, frac))
    ctx.move_to(x, y); ctx.line_to(x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a))
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(x, y, 20, 0, 2 * math.pi); ctx.fill()


# ---- hummingbird ----
def hummingbird(ctx, x, y, s=1.0, t=0.0, flip=1, col=(0.20, 0.70, 0.56), throat=(0.92, 0.28, 0.40)):
    """Hovering hummingbird, beak pointing right (flip=-1: left); (x, y) = body centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    w = math.sin(t * 40)
    for k, alpha in ((-1, 0.35), (1, 0.85)):     # blurred wing pair
        ctx.save(); ctx.translate(-6, -10); ctx.rotate(-0.9 - 0.7 * w * k)
        _ell(ctx, 0, -50, 22, 56); ctx.set_source_rgba(0.80, 0.94, 1.0, alpha); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, alpha); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
    ctx.move_to(-40, 10); ctx.line_to(-100, 40); ctx.line_to(-90, 6); ctx.close_path(); D.fill_stroke(ctx, col, lw=5)   # tail
    _ell(ctx, -10, 10, 56, 30); D.fill_stroke(ctx, col, lw=6)
    ctx.arc(40, -16, 30, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    _ell(ctx, 30, 8, 24, 12); ctx.set_source_rgb(*throat); ctx.fill()
    ctx.move_to(66, -20); ctx.line_to(140, -16); ctx.line_to(66, -8); ctx.close_path(); D.fill_stroke(ctx, INK, lw=3)
    ctx.arc(46, -24, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(44, -27, 3, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


def bush(ctx, x, y, s=1.0, col=(0.30, 0.64, 0.36)):
    for dx, dy, r in ((-110, -60, 80), (0, -110, 100), (110, -60, 84), (-50, -30, 70), (60, -30, 70)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for dx, dy, r in ((-110, -60, 74), (0, -110, 94), (110, -60, 78), (-50, -30, 64), (60, -30, 64)):
        ctx.arc(x + dx * s, y + dy * s, r * s, 0, 2 * math.pi); ctx.set_source_rgb(*col); ctx.fill()


def leaf(ctx, x, y, s=1.0, rot=0.0, col=(0.36, 0.72, 0.40)):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-30, 0); ctx.curve_to(-10, -24, 20, -24, 30, 0); ctx.curve_to(20, 24, -10, 24, -30, 0); ctx.close_path()
    D.fill_stroke(ctx, col, lw=4); ctx.restore()


# ---- food ----
def pancake_stack(ctx, x, y, n=6, w=150, s=1.0, syrup=True):
    """(x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(n):
        _ell(ctx, 0, -20 - 30 * k, w / 2, 24); D.fill_stroke(ctx, (0.94, 0.72, 0.40), lw=5)
    top = -20 - 30 * (n - 1)
    if syrup:
        ctx.move_to(-w * 0.4, top - 6); ctx.curve_to(-w * 0.2, top - 20, w * 0.3, top - 20, w * 0.42, top)
        ctx.line_to(w * 0.42, top + 40); ctx.curve_to(w * 0.38, top + 54, w * 0.30, top + 40, w * 0.30, top + 12)
        ctx.curve_to(0, top + 20, -w * 0.3, top + 16, -w * 0.4, top - 6); ctx.close_path()
        ctx.set_source_rgb(0.66, 0.34, 0.14); ctx.fill()
        D.rrect(ctx, -22, top - 34, 44, 26, 6); D.fill_stroke(ctx, BUTTER, lw=4)
    ctx.restore()


def pizza_slice(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, 90); ctx.line_to(-70, -50); ctx.curve_to(-30, -70, 30, -70, 70, -50); ctx.close_path()
    D.fill_stroke(ctx, (1.0, 0.82, 0.40), lw=6)
    ctx.move_to(-70, -50); ctx.curve_to(-30, -70, 30, -70, 70, -50); ctx.set_source_rgb(0.86, 0.58, 0.30); ctx.set_line_width(18); ctx.stroke()
    for px, py in ((-20, -20), (24, -10), (0, 30)):
        ctx.arc(px, py, 13, 0, 2 * math.pi); ctx.set_source_rgb(0.86, 0.26, 0.24); ctx.fill()
    ctx.restore()


def big_eye(ctx, x, y, r, look=(0, 0), vein=True):
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=6)
    if vein:
        for k in range(4):
            a = k * 1.6 + 0.4
            ctx.move_to(x + r * 0.95 * math.cos(a), y + r * 0.95 * math.sin(a))
            ctx.line_to(x + r * 0.7 * math.cos(a + 0.15), y + r * 0.7 * math.sin(a + 0.15))
        ctx.set_source_rgba(0.92, 0.36, 0.40, 0.6); ctx.set_line_width(3); ctx.stroke()
    px, py = x + look[0] * r * 0.35, y + look[1] * r * 0.35
    ctx.arc(px, py, r * 0.48, 0, 2 * math.pi); ctx.set_source_rgb(0.42, 0.26, 0.16); ctx.fill()
    ctx.arc(px, py, r * 0.28, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(px - r * 0.18, py - r * 0.2, r * 0.13, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()


def seesaw(ctx, x, y, w, ang):
    ctx.move_to(x - 50, y + 90); ctx.line_to(x, y); ctx.line_to(x + 50, y + 90); ctx.close_path(); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=6)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    D.rrect(ctx, -w / 2, -16, w, 26, 10); D.fill_stroke(ctx, (0.96, 0.62, 0.30), lw=6)
    ctx.restore()


# ---- steam ----
def puff(ctx, x, y, r, a=1.0):
    for dx, dy, rr in ((0, 0, 1.0), (-0.7, 0.2, 0.7), (0.7, 0.2, 0.75), (0.1, -0.5, 0.7)):
        ctx.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi)
        ctx.set_source_rgba(1, 1, 1, 0.92 * a); ctx.fill()


def teapot(ctx, x, y, s=1.0, col=(0.96, 0.50, 0.60)):
    """(x, y) = bottom centre; spout points right."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(70, -60); ctx.curve_to(110, -70, 130, -110, 150, -130); ctx.line_to(160, -120)
    ctx.curve_to(150, -80, 120, -30, 80, -24); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    ctx.arc(-96, -70, 34, 0.5 * math.pi, 1.5 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    ctx.arc(-96, -70, 34, 0.5 * math.pi, 1.5 * math.pi); ctx.set_source_rgb(*col); ctx.set_line_width(8); ctx.stroke()
    _ell(ctx, 0, -66, 96, 70); D.fill_stroke(ctx, col, lw=7)
    _ell(ctx, 0, -134, 50, 14); D.fill_stroke(ctx, col, lw=5)
    ctx.arc(0, -154, 12, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=4)
    for k in range(3):
        ctx.arc(-40 + 40 * k, -60, 10, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


# ---- boring ----
def megaphone(ctx, x, y, s=1.0, rot=0.0, col=(0.98, 0.62, 0.20)):
    """(x, y) = mouthpiece; the bell opens along +x."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, -18); ctx.line_to(150, -70); ctx.line_to(150, 70); ctx.line_to(0, 18); ctx.close_path()
    D.fill_stroke(ctx, col, lw=6)
    _ell(ctx, 150, 0, 22, 70); D.fill_stroke(ctx, WHITE, lw=6)
    D.rrect(ctx, 30, 10, 26, 60, 8); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=4)
    ctx.restore()


def lion_head(ctx, x, y, s=1.0, yawn=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(14):
        a = k * 2 * math.pi / 14
        ctx.arc(96 * math.cos(a), 96 * math.sin(a), 46, 0, 2 * math.pi)
    ctx.set_source_rgb(*INK); ctx.fill()
    for k in range(14):
        a = k * 2 * math.pi / 14
        ctx.arc(96 * math.cos(a), 96 * math.sin(a), 40, 0, 2 * math.pi)
    ctx.set_source_rgb(0.80, 0.44, 0.18); ctx.fill()
    for sgn in (-1, 1):
        ctx.arc(sgn * 62, -66, 24, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.76, 0.38), lw=5)
    ctx.arc(0, 0, 90, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.76, 0.38), lw=7)
    for sgn in (-1, 1):                               # sleepy closed eyes
        ctx.arc(sgn * 32, -20, 14, 0.1 * math.pi, 0.9 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    _ell(ctx, 0, 14, 18, 12); ctx.set_source_rgb(0.50, 0.28, 0.20); ctx.fill()
    h = 14 + 46 * yawn
    _ell(ctx, 0, 52 + h * 0.3, 26 + 6 * yawn, h * 0.6); D.fill_stroke(ctx, (0.50, 0.12, 0.18), lw=5)
    ctx.restore()


def tv(ctx, x, y, s=1.0, t=0.0, snail_on=True):
    """(x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 20, -230); ctx.line_to(sgn * 70, -300)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    D.rrect(ctx, -150, -230, 300, 210, 28); D.fill_stroke(ctx, (0.46, 0.40, 0.56), lw=7)
    D.rrect(ctx, -126, -206, 230, 162, 18); D.fill_stroke(ctx, (0.78, 0.92, 0.98), lw=5)
    for k in range(2):
        ctx.arc(128, -170 + 50 * k, 10, 0, 2 * math.pi); D.fill_stroke(ctx, GOLD, lw=3)
    if snail_on:
        snail(ctx, -60 + 50 * ((t * 0.08) % 1.0), -70, 0.55)
    for sx in (-100, 100):
        ctx.move_to(sx, -20); ctx.line_to(sx * 1.1, 0)
    ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def snail(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-80, 0); ctx.line_to(80, 0); ctx.curve_to(100, 0, 100, -40, 80, -46); ctx.line_to(60, -40)
    ctx.curve_to(20, -10, -60, -10, -80, 0); ctx.close_path(); D.fill_stroke(ctx, (0.82, 0.86, 0.64), lw=5)
    for k in range(2):
        ctx.move_to(78 + 10 * k, -46); ctx.line_to(84 + 16 * k, -90)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(0, -60, 54, 0, 2 * math.pi); D.fill_stroke(ctx, (0.86, 0.56, 0.36), lw=6)
    ctx.arc(0, -60, 34, 0, 2 * math.pi); ctx.arc(0, -60, 14, 0, 2 * math.pi)
    ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def fence(ctx, y, x0=0, x1=1080, col=(0.84, 0.66, 0.44)):
    for x in range(int(x0) + 20, int(x1), 90):
        ctx.move_to(x, y); ctx.line_to(x, y - 190); ctx.line_to(x + 30, y - 220); ctx.line_to(x + 60, y - 190); ctx.line_to(x + 60, y)
        ctx.close_path(); D.fill_stroke(ctx, col, lw=5)
    for yy in (y - 150, y - 60):
        ctx.rectangle(x0, yy, x1 - x0, 26); D.fill_stroke(ctx, col, lw=5)


def burst(ctx, cx, cy, label, size=34, fill=(1.0, 0.93, 0.45), col=(0.86, 0.22, 0.24), rmin=90):
    """C.burst with the radius fitted to the label, so the word never spills past the star's points."""
    D.font(ctx, size)
    r = max(rmin, D.text_w(ctx, label) / (2 * 0.60) + 10)
    C.burst(ctx, cx, cy, r, label, size, fill=fill, col=col)
