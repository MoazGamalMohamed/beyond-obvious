"""Shared props for the second half of March 2027 (IZ-110 to IZ-126). Same conventions as iz_pack_props3:
(x, y) is the prop's anchor in world px (bottom centre or centre, as noted), s its scale; callers that pop a
prop in keep the scale(0) guard."""
import math
import draw as D
from draw import INK, WHITE
import iz_pack_common as C

RED = (0.92, 0.28, 0.30)
GOLD = (1.0, 0.80, 0.26)
BLUE = (0.30, 0.56, 0.94)
GREEN = (0.40, 0.76, 0.42)


def _ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()


# ---- books ----
def book(ctx, x, y, s=1.0, col=BLUE, rot=0.0, shiny=False, title=None):
    """Closed book standing face-on; (x, y) = centre."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    D.rrect(ctx, -70, -95, 140, 190, 12); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(-70, -95, 22, 190); ctx.set_source_rgba(*INK, 0.25); ctx.fill()
    if shiny:
        for k in range(3):
            ctx.move_to(-30 + 30 * k, -80); ctx.line_to(-50 + 30 * k, 80)
        ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(8); ctx.stroke()
    if title:
        D.text(ctx, title, 10, 10, 30, INK, WHITE, sw=0)
    ctx.restore()


def score_card(ctx, x, y, n, s=1.0, rot=0.0, col=WHITE):
    """A judge's paddle; (x, y) = handle bottom."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-8, -110, 16, 110); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=4)
    D.rrect(ctx, -70, -240, 140, 140, 16); D.fill_stroke(ctx, col, lw=6)
    D.text(ctx, str(n), 0, -142, 84, INK)
    ctx.restore()


def dragon(ctx, x, y, s=1.0, t=0.0, col=(0.40, 0.78, 0.46)):
    """Small friendly dragon popping up; (x, y) = bottom of its neck."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sgn in (-1, 1):                                   # wings
        ctx.save(); ctx.translate(sgn * 40, -60); ctx.rotate(sgn * (0.3 + 0.25 * math.sin(t * 8))); ctx.scale(sgn, 1)
        ctx.move_to(0, 0); ctx.line_to(90, -70); ctx.line_to(80, -20); ctx.line_to(110, -10); ctx.line_to(60, 20); ctx.close_path()
        D.fill_stroke(ctx, (0.98, 0.70, 0.40), lw=5); ctx.restore()
    _ell(ctx, 0, -50, 54, 60); D.fill_stroke(ctx, col, lw=6)
    ctx.arc(0, -140, 56, 0, 2 * math.pi); D.fill_stroke(ctx, col, lw=6)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 22, -186); ctx.line_to(sgn * 34, -228); ctx.line_to(sgn * 44, -180); ctx.close_path(); D.fill_stroke(ctx, GOLD, lw=4)
        ctx.arc(sgn * 20, -146, 12, 0, 2 * math.pi); D.fill_stroke(ctx, WHITE, lw=3)
        ctx.arc(sgn * 20, -144, 6, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, -118, 18, 0.15 * math.pi, 0.85 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


# ---- fence / flags ----
def pennant(ctx, x, y, s=1.0, col=RED, wave=0.0):
    """Hand flag; (x, y) = grip."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(0, -160); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(0, -160); ctx.curve_to(40, -150 + 10 * wave, 80, -140 - 10 * wave, 110, -130); ctx.line_to(0, -100); ctx.close_path()
    D.fill_stroke(ctx, col, lw=5)
    ctx.restore()


def fan(ctx, x, y, s=1.0, col=RED, t=0.0, k=0):
    """A little cheering fan blob (head and raised arms) in a team colour; (x, y) = bottom."""
    ctx.save(); ctx.translate(x, y + 8 * abs(math.sin(t * 6 + k))); ctx.scale(s, s)
    D.rrect(ctx, -40, -110, 80, 110, 30); D.fill_stroke(ctx, col, lw=5)
    ctx.arc(0, -140, 34, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.82, 0.66), lw=5)
    for sgn in (-1, 1):
        ctx.move_to(sgn * 34, -90); ctx.line_to(sgn * 64, -170)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(1); ctx.stroke()
    for sgn in (-1, 1):
        ctx.move_to(sgn * 34, -90); ctx.line_to(sgn * 64, -170)
    ctx.set_source_rgb(*col); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


# ---- knight / train ----
def knight_helmet(ctx, x, y, s=1.0, plume=RED):
    """(x, y) = centre of the helmet (put it on Bruno's head centre)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-20, -100); ctx.curve_to(-60, -200, 40, -230, 60, -160); ctx.curve_to(30, -170, 0, -150, -20, -100)
    ctx.close_path(); D.fill_stroke(ctx, plume, lw=5)
    ctx.move_to(-100, 60); ctx.curve_to(-110, -60, -60, -110, 0, -110); ctx.curve_to(60, -110, 110, -60, 100, 60)
    ctx.close_path(); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=7)
    D.rrect(ctx, -70, -30, 140, 34, 10); ctx.set_source_rgb(0.20, 0.20, 0.26); ctx.fill()
    ctx.move_to(0, -110); ctx.line_to(0, 60); ctx.set_source_rgba(*INK, 0.4); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()


def train(ctx, x, y, s=1.0, t=0.0, col=RED):
    """Small steam train heading right; (x, y) = rail level under the engine's middle."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(3):                              # puffs
        ph = (t * 0.8 + k / 3) % 1.0
        ctx.arc(60 - 80 * ph, -260 - 90 * ph, 24 + 30 * ph, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.9 * (1 - ph)); ctx.fill()
    ctx.rectangle(-260, -150, 150, 110); D.fill_stroke(ctx, (0.36, 0.62, 0.94), lw=6)        # carriage
    for wx in (-230, -140):
        ctx.arc(wx, -30, 26, 0, 2 * math.pi); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=5)
    ctx.rectangle(-100, -150, 190, 110); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(-100, -230, 90, 80); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(-84, -214, 58, 44); D.fill_stroke(ctx, (1.0, 0.92, 0.60), lw=4)
    ctx.rectangle(40, -240, 40, 90); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=5)
    for wx in (-60, 50):
        ctx.arc(wx, -30, 34, 0, 2 * math.pi); D.fill_stroke(ctx, (0.30, 0.30, 0.36), lw=5)
    ctx.move_to(-280, 4); ctx.line_to(140, 4); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def scroll(ctx, x, y, s=1.0, text=None):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-80, -100, 160, 200); D.fill_stroke(ctx, (1.0, 0.95, 0.80), lw=5)
    for yy in (-100, 100):
        _ell(ctx, 0, yy, 96, 16); D.fill_stroke(ctx, (0.92, 0.84, 0.66), lw=5)
    if text:
        for k, ln in enumerate(text):
            D.text(ctx, ln, 0, -30 + 44 * k, 30, INK)
    ctx.restore()


# ---- chicken / pool ----
def comb(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(3):
        ctx.arc(-30 + 30 * k, -10 - 8 * (k == 1), 22, math.pi, 2 * math.pi)
    ctx.close_path(); D.fill_stroke(ctx, RED, lw=5); ctx.restore()


def beak(ctx, x, y, s=1.0, open_k=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, -10); ctx.line_to(30, -10 - 8 * open_k); ctx.line_to(0, 30); ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.70, 0.24), lw=5)
    ctx.restore()


def feather(ctx, x, y, s=1.0, rot=0.0, col=WHITE, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, -40); ctx.curve_to(24, -20, 20, 20, 0, 40); ctx.curve_to(-20, 20, -24, -20, 0, -40); ctx.close_path()
    ctx.set_source_rgba(*col, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.8 * a); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(0, -36); ctx.line_to(0, 40); ctx.stroke()
    ctx.restore()


def pool(ctx, x0, x1, y, t=0.0):
    ctx.rectangle(x0, y, x1 - x0, 400); D.fill_stroke(ctx, (0.40, 0.76, 0.96), lw=7)
    for k in range(6):
        xx = x0 + 40 + k * (x1 - x0 - 80) / 5
        ctx.move_to(xx, y + 40 + 10 * math.sin(t * 2 + k)); ctx.line_to(xx + 60, y + 40 + 10 * math.sin(t * 2 + k))
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()


def diving_board(ctx, x, top_y, y_ground, reach=260):
    """Ladder tower at x, board sticking out to the right at top_y."""
    for sx in (-40, 40):
        ctx.move_to(x + sx, y_ground); ctx.line_to(x + sx, top_y)
    ctx.set_source_rgb(0.80, 0.82, 0.88); ctx.set_line_width(14); ctx.stroke()
    for yy in range(int(top_y) + 40, int(y_ground), 70):
        ctx.move_to(x - 40, yy); ctx.line_to(x + 40, yy)
    ctx.set_line_width(8); ctx.stroke()
    D.rrect(ctx, x - 40, top_y - 16, reach + 40, 26, 10); D.fill_stroke(ctx, (0.98, 0.94, 0.84), lw=6)


# ---- bread ----
def loaf(ctx, x, y, s=1.0, slices=5):
    """Sliced loaf lying on its side; (x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(slices):
        xx = -120 + 50 * k
        ctx.move_to(xx, 0); ctx.line_to(xx, -110); ctx.curve_to(xx, -170, xx + 60, -170, xx + 60, -110); ctx.line_to(xx + 60, 0); ctx.close_path()
        D.fill_stroke(ctx, (0.98, 0.90, 0.70), lw=5)
        ctx.move_to(xx + 4, -6); ctx.line_to(xx + 4, -108); ctx.curve_to(xx + 4, -160, xx + 56, -160, xx + 56, -108)
        ctx.set_source_rgb(0.80, 0.54, 0.28); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()


def crown(ctx, x, y, s=1.0):
    """(x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 0); ctx.line_to(-80, -80); ctx.line_to(-40, -40); ctx.line_to(0, -100); ctx.line_to(40, -40); ctx.line_to(80, -80)
    ctx.line_to(70, 0); ctx.close_path(); D.fill_stroke(ctx, GOLD, lw=6)
    for k, c in enumerate((RED, BLUE, RED)):
        ctx.arc(-40 + 40 * k, -20, 10, 0, 2 * math.pi); D.fill_stroke(ctx, c, lw=3)
    ctx.restore()


def trophy(ctx, x, y, s=1.0):
    """(x, y) = bottom centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -70, -40, 140, 40, 10); D.fill_stroke(ctx, (0.62, 0.42, 0.26), lw=5)
    ctx.rectangle(-14, -80, 28, 40); D.fill_stroke(ctx, GOLD, lw=4)
    for sgn in (-1, 1):
        ctx.arc(sgn * 80, -190, 34, -math.pi / 2 if sgn > 0 else math.pi / 2, math.pi / 2 if sgn > 0 else 3 * math.pi / 2)
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        ctx.arc(sgn * 80, -190, 34, -math.pi / 2 if sgn > 0 else math.pi / 2, math.pi / 2 if sgn > 0 else 3 * math.pi / 2)
        ctx.set_source_rgb(*GOLD); ctx.set_line_width(8); ctx.stroke()
    ctx.move_to(-90, -240); ctx.line_to(90, -240); ctx.curve_to(80, -130, 40, -90, 0, -80); ctx.curve_to(-40, -90, -80, -130, -90, -240)
    ctx.close_path(); D.fill_stroke(ctx, GOLD, lw=6)
    ctx.restore()


def confetti(ctx, t, x0=0, x1=1080, y0=300, y1=1300, n=24, speed=0.4):
    cols = ((0.95, 0.36, 0.46), (1.0, 0.84, 0.30), (0.36, 0.70, 0.96), (0.50, 0.82, 0.46))
    for i in range(n):
        ph = (t * speed + i / n) % 1.0
        ctx.save(); ctx.translate(x0 + ((i * 151) % 1000) / 1000.0 * (x1 - x0), y0 + (y1 - y0) * ph); ctx.rotate(t * 3 + i)
        ctx.rectangle(-10, -5, 20, 10); ctx.set_source_rgb(*cols[i % 4]); ctx.fill(); ctx.restore()


def firework(ctx, x, y, r, t, col=GOLD):
    k = (t * 0.8) % 1.0
    for j in range(12):
        a = j * math.pi / 6
        ctx.move_to(x + r * k * 0.4 * math.cos(a), y + r * k * 0.4 * math.sin(a)); ctx.line_to(x + r * k * math.cos(a), y + r * k * math.sin(a))
    ctx.set_source_rgba(*col, 1 - k); ctx.set_line_width(7); ctx.set_line_cap(1); ctx.stroke()


# ---- heart ----
def stethoscope(ctx, x0, y0, x1, y1, spread=90, bulge=45):
    """Ear tips at (x0 +- spread, y0); tubes swing outside the cheeks and meet at the chest piece (x1, y1)."""
    def tubes():
        for sg in (-1, 1):
            ex = x0 + sg * spread
            ctx.move_to(ex, y0); ctx.curve_to(ex + sg * bulge, y0 + 90, x1 + sg * 60, y1 - 10, x1, y1)
    tubes(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    tubes(); ctx.set_source_rgb(0.36, 0.40, 0.48); ctx.set_line_width(6); ctx.stroke()
    for sg in (-1, 1):
        ctx.arc(x0 + sg * spread, y0, 9, 0, 2 * math.pi); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=3)
    ctx.arc(x1, y1 + 14, 24, 0, 2 * math.pi); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=5)


def counter(ctx, x, y, n, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    D.rrect(ctx, -90, -60, 180, 120, 30); D.fill_stroke(ctx, (0.80, 0.82, 0.88), lw=6)
    D.rrect(ctx, -70, -36, 140, 56, 10); D.fill_stroke(ctx, WHITE, lw=4)
    D.text(ctx, str(n), 0, 6, 40, INK)
    ctx.rectangle(-16, -90, 32, 30); D.fill_stroke(ctx, RED, lw=4)
    ctx.restore()


def tally(ctx, x, y, groups, s=1.0, col=INK):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for g in range(groups):
        gx = (g % 6) * 80; gy = (g // 6) * 90
        for k in range(4):
            ctx.move_to(gx + 12 * k, gy); ctx.line_to(gx + 12 * k, gy + 60)
        ctx.move_to(gx - 8, gy + 50); ctx.line_to(gx + 50, gy + 10)
    ctx.set_source_rgba(*col, 0.7); ctx.set_line_width(5); ctx.set_line_cap(1); ctx.stroke()
    ctx.restore()


# ---- boats / tea ----
def rowboat(ctx, x, y, w=520, col=(0.36, 0.62, 0.94)):
    """(x, y) = water line at the middle."""
    ctx.move_to(x - w / 2, y - 60); ctx.line_to(x + w / 2, y - 60); ctx.curve_to(x + w / 2 - 40, y + 40, x - w / 2 + 40, y + 40, x - w / 2, y - 60)
    ctx.close_path(); D.fill_stroke(ctx, col, lw=7)
    ctx.move_to(x - w / 2 + 20, y - 40); ctx.line_to(x + w / 2 - 20, y - 40)
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(8); ctx.stroke()


def water(ctx, t, y, col=(0.32, 0.62, 0.88)):
    ctx.move_to(0, 1920); ctx.line_to(0, y)
    for k in range(13):
        ctx.line_to(90 * k, y + 12 * math.sin(t * 2.4 + k))
    ctx.line_to(1080, 1920); ctx.close_path(); D.fill_stroke(ctx, col, lw=6)


def cup(ctx, x, y, s=1.0, name=None, col=WHITE, band=(0.96, 0.50, 0.60)):
    """Teacup on a saucer; (x, y) = saucer centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    _ell(ctx, 0, 0, 90, 18); D.fill_stroke(ctx, col, lw=5)
    ctx.arc(66, -50, 24, -math.pi / 2, math.pi / 2); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.arc(66, -50, 24, -math.pi / 2, math.pi / 2); ctx.set_source_rgb(*col); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-60, -100); ctx.line_to(60, -100); ctx.curve_to(60, -20, 30, -6, 0, -6); ctx.curve_to(-30, -6, -60, -20, -60, -100)
    ctx.close_path(); D.fill_stroke(ctx, col, lw=6)
    ctx.rectangle(-58, -84, 116, 16); ctx.set_source_rgb(*band); ctx.fill()
    if name:
        D.font(ctx, 26); tw = D.text_w(ctx, name) + 20
        D.rrect(ctx, -tw / 2, -66, tw, 34, 8); D.fill_stroke(ctx, (1.0, 0.97, 0.88), lw=3)
        D.text(ctx, name, 0, -40, 26, INK)
    ctx.restore()


# ---- koala / sheep ----
def koala(ctx, x, y, s=1.0, t=0.0, asleep=True):
    """Koala hugging a branch; (x, y) = its belly centre."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    grey = (0.66, 0.66, 0.72)
    _ell(ctx, 0, 20, 80, 96); D.fill_stroke(ctx, grey, lw=6)
    _ell(ctx, 0, 40, 46, 60); ctx.set_source_rgb(0.92, 0.92, 0.94); ctx.fill()
    for sgn in (-1, 1):
        ctx.arc(sgn * 92, -110, 52, 0, 2 * math.pi); D.fill_stroke(ctx, grey, lw=6)
        ctx.arc(sgn * 92, -110, 30, 0, 2 * math.pi); ctx.set_source_rgb(0.96, 0.92, 0.94); ctx.fill()
    ctx.arc(0, -90, 90, 0, 2 * math.pi); D.fill_stroke(ctx, grey, lw=7)
    _ell(ctx, 0, -76, 30, 40); D.fill_stroke(ctx, (0.30, 0.28, 0.32), lw=4)
    for sgn in (-1, 1):
        if asleep:
            ctx.arc(sgn * 44, -110, 14, 0.1 * math.pi, 0.9 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        else:
            ctx.arc(sgn * 44, -110, 10, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()


def gum_tree(ctx, x, y_ground, branch_y, s=1.0):
    ctx.rectangle(x - 40 * s, branch_y - 40, 80 * s, y_ground - branch_y + 40); D.fill_stroke(ctx, (0.84, 0.80, 0.74), lw=6)
    ctx.move_to(x, branch_y); ctx.line_to(x + 320 * s, branch_y - 60 * s); ctx.set_source_rgb(*INK); ctx.set_line_width(44 * s); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(x, branch_y); ctx.line_to(x + 320 * s, branch_y - 60 * s); ctx.set_source_rgb(0.84, 0.80, 0.74); ctx.set_line_width(32 * s); ctx.stroke()
    for k in range(9):
        lx = x - 160 * s + 70 * k * s; ly = branch_y - 200 * s + 40 * math.sin(k * 1.9) * s
        _ell(ctx, lx, ly, 70 * s, 28 * s); D.fill_stroke(ctx, (0.46, 0.66, 0.54), lw=5)


def sheep(ctx, x, y, s=1.0, t=0.0, flip=1):
    """(x, y) = feet on the ground."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * flip, s)
    for lx in (-40, 40):
        ctx.rectangle(lx - 10, -50, 20, 50); D.fill_stroke(ctx, (0.26, 0.24, 0.28), lw=4)
    for dx, dy, r in ((-50, -100, 50), (0, -120, 58), (50, -100, 50), (-20, -70, 46), (30, -70, 46)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    for dx, dy, r in ((-50, -100, 44), (0, -120, 52), (50, -100, 44), (-20, -70, 40), (30, -70, 40)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    _ell(ctx, -96, -120, 34, 42); D.fill_stroke(ctx, (0.26, 0.24, 0.28), lw=4)
    ctx.arc(-106, -128, 8, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.restore()


# ---- money ----
def piggy(ctx, x, y, s=1.0, cracked=0.0, col=(0.98, 0.66, 0.74)):
    """(x, y) = feet on the ground; cracked 0..1 splits it."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for lx in (-50, 40):
        ctx.rectangle(lx - 12, -40, 24, 40); D.fill_stroke(ctx, col, lw=4)
    if cracked > 0:
        for sgn in (-1, 1):
            ctx.save(); ctx.translate(sgn * 30 * cracked, 0); ctx.rotate(sgn * 0.25 * cracked)
            ctx.save(); ctx.rectangle(-200 if sgn < 0 else 0, -260, 200, 260); ctx.clip()
            _ell(ctx, 0, -110, 110, 80); D.fill_stroke(ctx, col, lw=6)
            ctx.restore(); ctx.restore()
        ctx.move_to(0, -190); ctx.line_to(-14, -150); ctx.line_to(12, -110); ctx.line_to(-10, -60); ctx.line_to(6, -30)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    else:
        _ell(ctx, 0, -110, 110, 80); D.fill_stroke(ctx, col, lw=6)
        D.rrect(ctx, -24, -196, 48, 12, 6); ctx.set_source_rgb(*INK); ctx.fill()
    _ell(ctx, -116, -110, 22, 28); D.fill_stroke(ctx, col, lw=5)
    for k in (-8, 8):
        ctx.arc(-116, -110 + k, 4, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(-70, -140, 8, 0, 2 * math.pi); ctx.fill()
    ctx.move_to(-60, -186); ctx.line_to(-80, -216); ctx.line_to(-40, -196); ctx.close_path(); D.fill_stroke(ctx, col, lw=4)
    ctx.restore()


def coin(ctx, x, y, r=26, spin=0.0):
    w = abs(math.cos(spin))
    _ell(ctx, x, y, max(4, r * w), r); D.fill_stroke(ctx, GOLD, lw=4)
    if w > 0.4:
        D.text(ctx, "$", x, y + r * 0.35, r * 1.0, (0.70, 0.50, 0.10))


# ---- camel / straw ----
def camel(ctx, x, y, s=1.0, sag=0.0):
    """(x, y) = feet on the ground; sag 0..1 folds the legs."""
    col = (0.86, 0.68, 0.44)
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    leg = 200 * (1 - 0.7 * sag)
    for lx in (-110, -60, 60, 110):
        ctx.move_to(lx, 0); ctx.line_to(lx + 20 * sag * (1 if lx > 0 else -1), -leg)
    ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.set_line_cap(1); ctx.stroke()
    for lx in (-110, -60, 60, 110):
        ctx.move_to(lx, 0); ctx.line_to(lx + 20 * sag * (1 if lx > 0 else -1), -leg)
    ctx.set_source_rgb(*col); ctx.set_line_width(20); ctx.stroke()
    by = -leg
    _ell(ctx, 0, by - 40, 170, 80); D.fill_stroke(ctx, col, lw=7)
    _ell(ctx, -10, by - 110, 80, 70); D.fill_stroke(ctx, col, lw=7)          # hump
    ctx.move_to(-150, by - 60); ctx.curve_to(-220, by - 120, -230, by - 200, -220, by - 250)
    ctx.set_source_rgb(*INK); ctx.set_line_width(56); ctx.stroke()
    ctx.move_to(-150, by - 60); ctx.curve_to(-220, by - 120, -230, by - 200, -220, by - 250)
    ctx.set_source_rgb(*col); ctx.set_line_width(42); ctx.stroke()
    _ell(ctx, -250, by - 260, 60, 38); D.fill_stroke(ctx, col, lw=6)
    ctx.arc(-240, by - 272, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-300, by - 248); ctx.line_to(-286, by - 244); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    return x, y + (by - 170) * s


def straw_bundle(ctx, x, y, w=160, h=60, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    D.rrect(ctx, -w / 2, -h / 2, w, h, 16); D.fill_stroke(ctx, (0.98, 0.86, 0.44), lw=5)
    for k in range(6):
        ctx.move_to(-w / 2 + 10, -h / 2 + 8 + k * (h - 16) / 5); ctx.line_to(w / 2 - 10, -h / 2 + 8 + k * (h - 16) / 5)
    ctx.set_source_rgba(0.80, 0.62, 0.20, 0.7); ctx.set_line_width(3); ctx.stroke()
    ctx.move_to(-w / 2 + 30, -h / 2); ctx.line_to(-w / 2 + 30, h / 2); ctx.move_to(w / 2 - 30, -h / 2); ctx.line_to(w / 2 - 30, h / 2)
    ctx.set_source_rgb(0.62, 0.42, 0.26); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


def one_straw(ctx, x, y, L=120, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(-L / 2, 0); ctx.line_to(L / 2, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    ctx.move_to(-L / 2, 0); ctx.line_to(L / 2, 0); ctx.set_source_rgb(0.98, 0.86, 0.44); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()


# ---- eggs ----
EGG_COLS = ((0.98, 0.62, 0.74), (0.56, 0.80, 0.98), (1.0, 0.86, 0.40), (0.66, 0.88, 0.56), (0.80, 0.66, 0.98))


def egg(ctx, x, y, s=1.0, rot=0.0, k=0, cracked=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, -46); ctx.curve_to(34, -46, 40, 10, 34, 24); ctx.curve_to(26, 44, -26, 44, -34, 24); ctx.curve_to(-40, 10, -34, -46, 0, -46)
    ctx.close_path(); D.fill_stroke(ctx, EGG_COLS[k % 5], lw=5)
    ctx.move_to(-34, 0); ctx.curve_to(-12, -12, 12, 12, 34, 0); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6); ctx.stroke()
    if cracked:
        ctx.move_to(-30, -10); ctx.line_to(-14, 4); ctx.line_to(0, -12); ctx.line_to(14, 4); ctx.line_to(30, -10)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        _ell(ctx, 20, 50, 40, 12); D.fill_stroke(ctx, (1.0, 0.84, 0.30), lw=3)
    ctx.restore()


# ---- star / ice cream / cherry ----
def star_face(ctx, x, y, r, mood="grumpy", t=0.0, col=GOLD):
    ctx.save(); ctx.translate(x, y); ctx.rotate(0.08 * math.sin(t * 2))
    ctx.new_path()
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.48
        ctx.line_to(rr * math.cos(a), rr * math.sin(a))
    ctx.close_path(); D.fill_stroke(ctx, col, lw=7)
    for sgn in (-1, 1):
        ctx.arc(sgn * r * 0.2, -r * 0.05, r * 0.09, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
        if mood == "grumpy":
            ctx.move_to(sgn * r * 0.34, -r * 0.24); ctx.line_to(sgn * r * 0.08, -r * 0.14)
            ctx.set_line_width(r * 0.06); ctx.stroke()
    if mood == "grumpy":
        ctx.arc(0, r * 0.32, r * 0.16, 1.15 * math.pi, 1.85 * math.pi)
    else:
        ctx.arc(0, r * 0.10, r * 0.16, 0.15 * math.pi, 0.85 * math.pi)
    ctx.set_source_rgb(*INK); ctx.set_line_width(r * 0.06); ctx.stroke()
    ctx.restore()


def ice_cream(ctx, x, y, s=1.0, rot=0.0, dropped=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if dropped:                                           # splat on the ground with the cone upside down
        _ell(ctx, 0, 0, 80, 22); D.fill_stroke(ctx, (0.98, 0.70, 0.80), lw=5)
        ctx.move_to(-34, -10); ctx.line_to(34, -10); ctx.line_to(0, -120); ctx.close_path(); D.fill_stroke(ctx, (0.92, 0.70, 0.40), lw=5)
    else:
        ctx.move_to(-40, 0); ctx.line_to(40, 0); ctx.line_to(0, 120); ctx.close_path(); D.fill_stroke(ctx, (0.92, 0.70, 0.40), lw=5)
        ctx.arc(0, -20, 46, 0, 2 * math.pi); D.fill_stroke(ctx, (0.98, 0.70, 0.80), lw=5)
    ctx.restore()


def cherry(ctx, x, y, r=40, stem=True):
    """(x, y) = fruit centre."""
    if stem:
        ctx.move_to(x, y - r * 0.8); ctx.curve_to(x + r * 0.2, y - r * 1.6, x + r * 0.7, y - r * 1.9, x + r * 0.9, y - r * 2.0)
        ctx.set_source_rgb(0.26, 0.50, 0.24); ctx.set_line_width(max(3, r * 0.14)); ctx.set_line_cap(1); ctx.stroke()
    ctx.arc(x, y, r, 0, 2 * math.pi); D.fill_stroke(ctx, (0.86, 0.12, 0.22), lw=max(3, r * 0.12))
    ctx.arc(x - r * 0.35, y - r * 0.3, r * 0.22, 0, 2 * math.pi); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()


def mic(ctx, x, y, s=1.0):
    """Mic stand; (x, y) = floor."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.line_to(60, 0); ctx.move_to(0, 0); ctx.line_to(0, -300)
    ctx.set_source_rgb(0.30, 0.30, 0.36); ctx.set_line_width(12); ctx.set_line_cap(1); ctx.stroke()
    D.rrect(ctx, -20, -370, 40, 80, 20); D.fill_stroke(ctx, (0.62, 0.64, 0.72), lw=5)
    ctx.restore()


def brick_wall(ctx, x0, y0, x1, y1, col=(0.86, 0.48, 0.40)):
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*col); ctx.fill()
    row = 0
    for yy in range(int(y0), int(y1), 60):
        off = 60 if row % 2 else 0
        ctx.move_to(x0, yy); ctx.line_to(x1, yy)
        for xx in range(int(x0) - off, int(x1), 120):
            ctx.move_to(xx, yy); ctx.line_to(xx, min(yy + 60, y1))
        row += 1
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5); ctx.stroke()
    ctx.restore()


def bounce_row(ctx, t, beat, fn, n=5, y=880, amp=130, x0=130, dx=205):
    """Hook backdrop: n props bouncing on the beat; fn(x, y, i) draws prop i."""
    for i in range(n):
        b = abs(math.sin((t / beat) * math.pi + i * 0.6))
        fn(x0 + i * dx, y - amp * b, i)
