"""IZ-150 'Every dog has its day' - gag: a wall-sized calendar with a dog on every day; the pages flip fast in the
wind (MONDAY a poodle, TUESDAY a pug, each one waving from its page) while Bruno hunts for his own day and finally
tugs at the page. Explain: your turn will come (a line of dogs, Bruno's spot glowing at the end). Payoff: the page
BRUNO'S DAY with his face and a gold star."""
import math
import iz_engine as E
from iz_engine import W, H, GROUND_Y
import draw as D
from draw import INK, WHITE
import iz_pack_common as C
import iz_pack_props as P
import iz_pack_props2 as Q
import iz_pack_props3 as R
import iz_pack_props4 as F
import iz_pack_props5 as V
import idiomzoo as IZ

PALETTE = {
    "gag":     dict(top=(0.94, 0.86, 0.98), bot=(0.99, 0.95, 1.00), floor=(0.74, 0.66, 0.86), glow=0.6),
    "hook":    dict(top=(0.56, 0.86, 0.80), bot=(0.86, 0.98, 0.94), floor=(0.34, 0.66, 0.60), glow=1.0),
    "explain": dict(top=(0.99, 0.97, 1.00), bot=(1.00, 1.00, 1.00), floor=(0.86, 0.82, 0.92), glow=0.4),
    "payoff":  dict(top=(1.00, 0.86, 0.56), bot=(1.00, 0.95, 0.80), floor=(0.86, 0.66, 0.34), glow=0.9),
}
PAGE_COLS = ((1.0, 0.80, 0.84), (0.80, 0.90, 1.0), (0.84, 0.96, 0.80), (1.0, 0.94, 0.74), (0.90, 0.84, 1.0))
# (day, breed, page colour index)
DAYS = (("WEDNESDAY", "husky", 2), ("THURSDAY", "dachshund", 3), ("FRIDAY", "poodle2", 4), ("SATURDAY", "pug2", 1),
        ("SUNDAY", "husky2", 0), ("MONDAY", "poodle", 0), ("TUESDAY", "pug", 1))
PX, PY, PW, PH = 540, 370, 700, 760                                   # calendar page: centre x, top, size
COVER_U = 0.44                                                        # cold open: the pug waves from TUESDAY (Dec 29: TUESDAY now shows u ~0.36-0.52)


_BK = {}


def _beats():
    """Gag moments from the sung words (Dec 29: every take skips the calendar setup lines, so the calendar
    follows the words, not fixed fractions of the gag): MONDAY, TUESDAY, the search, the tug."""
    tl = E._TL
    if _BK.get("tl") is tl:
        return _BK
    g0, g1 = next(((t0, t1) for a, t0, t1 in tl.spans if a == "gag"), (0.0, 1.0))

    def word(stem, frac):
        for ln in tl.lines:
            for w in ln.get("words") or ():
                if E.norm_txt(str(w[0])).startswith(stem) and g0 - 0.3 <= float(w[1]) <= g1:
                    return float(w[1])
        return g0 + frac * (g1 - g0)
    _BK.clear()
    _BK.update(tl=tl, g0=g0, g1=g1, mon=word("monday", 0.12), tue=word("tuesday", 0.36),
               where=word("where", 0.52), tug=word("gives", 0.80) - 0.15)
    return _BK


MON, TUE, SUN = DAYS[5], DAYS[6], DAYS[4]
SEARCH = (DAYS[6],) + DAYS[:5]                                        # TUESDAY, then WEDNESDAY..SUNDAY: no page for Bruno


def cal_state(t):
    """(top page, page underneath, fold, phase); phase is flip / show / search / tug."""
    B = _beats()
    if t < B["tue"] - 0.30:
        a = B["g0"]
        b = min(B["mon"] - 0.08, a + 0.25)
        if t < b:
            return SUN, MON, min(1.0, max(0.0, (t - a) / max(0.05, b - a))), "flip"
        return MON, TUE, 0.0, "show"
    if t < B["where"]:
        a, b = B["tue"] - 0.30, B["tue"] - 0.10
        if t < b:
            return MON, TUE, (t - a) / (b - a), "show"
        return TUE, DAYS[0], 0.0, "show"
    if t < B["tug"]:
        n = len(SEARCH) - 1
        x = (t - B["where"]) / max(0.1, B["tug"] - B["where"]) * n
        i = min(n - 1, int(x))
        return SEARCH[i], SEARCH[i + 1], x - i, "search"
    return SUN, MON, 0.0, "tug"


def _ease(k):
    k = min(1.0, max(0.0, k))
    return k * k * (3 - 2 * k)


def dog_face(ctx, x, y, s, breed, t, wave=0.0):
    """Portrait of a dog's head (and one waving paw)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    kind = breed.rstrip("2")
    fur = {"poodle": (0.98, 0.98, 0.98), "pug": (0.90, 0.76, 0.56), "husky": (0.70, 0.72, 0.78), "dachshund": (0.66, 0.38, 0.20)}[kind]
    if breed.endswith("2"):
        fur = {"poodle": (0.70, 0.52, 0.40), "pug": (0.30, 0.28, 0.30), "husky": (0.86, 0.66, 0.44)}.get(kind, fur)
    if kind == "poodle":
        for a in range(7):                                              # curly top knot and ears
            ctx.arc(-60 + 20 * a, -110 - 12 * math.sin(a), 30, 0, 2 * math.pi); D.fill_stroke(ctx, fur, lw=5)
        for sx in (-1, 1):
            for k in range(3):
                ctx.arc(sx * 100, -20 + 40 * k, 30, 0, 2 * math.pi); D.fill_stroke(ctx, fur, lw=5)
    elif kind == "husky":
        for sx in (-1, 1):
            ctx.move_to(sx * 40, -80); ctx.line_to(sx * 90, -170); ctx.line_to(sx * 100, -50); ctx.close_path(); D.fill_stroke(ctx, fur, lw=5)
    elif kind == "dachshund":
        for sx in (-1, 1):
            ctx.save(); ctx.translate(sx * 86, 10); ctx.scale(0.5, 1.2); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore()
            D.fill_stroke(ctx, (0.46, 0.26, 0.14), lw=5)
    else:
        for sx in (-1, 1):
            ctx.move_to(sx * 50, -90); ctx.line_to(sx * 100, -80); ctx.line_to(sx * 80, -30); ctx.close_path(); D.fill_stroke(ctx, (0.30, 0.24, 0.22), lw=5)
    ctx.arc(0, 0, 100, 0, 2 * math.pi); D.fill_stroke(ctx, fur, lw=7)
    if kind == "husky":
        ctx.move_to(-70, -10); ctx.curve_to(-40, 40, 40, 40, 70, -10); ctx.line_to(60, 80); ctx.line_to(-60, 80); ctx.close_path()
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if kind == "pug":                                                   # black mask and wrinkles
        ctx.save(); ctx.translate(0, 34); ctx.scale(1.2, 0.9); ctx.arc(0, 0, 50, 0, 2 * math.pi); ctx.restore()
        ctx.set_source_rgb(*((0.12, 0.10, 0.10) if breed.endswith("2") else (0.22, 0.18, 0.18))); ctx.fill()
        for k in range(2):
            ctx.move_to(-30, -50 + 14 * k); ctx.curve_to(-10, -58 + 14 * k, 10, -58 + 14 * k, 30, -50 + 14 * k)
        ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(4); ctx.stroke()
    if kind == "dachshund":
        ctx.save(); ctx.translate(0, 50); ctx.scale(1.0, 0.7); ctx.arc(0, 0, 56, 0, 2 * math.pi); ctx.restore(); D.fill_stroke(ctx, fur, lw=5)
    for sx in (-1, 1):
        ctx.arc(sx * 36, -20, 16, 0, 2 * math.pi); ctx.set_source_rgb(*WHITE); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.arc(sx * 36 + 3, -18, 8, 0, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.save(); ctx.translate(0, 28); ctx.scale(1.3, 1.0); ctx.arc(0, 0, 14, 0, 2 * math.pi); ctx.restore(); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.arc(0, 50, 22, 0.2, math.pi - 0.2); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if wave > 0:
        ang = 0.2 + 0.35 * math.sin(t * 8)                              # waves on the outside, never over the face
        ctx.save(); ctx.translate(120, 90); ctx.rotate(ang)
        D.rrect(ctx, -22, -110, 44, 110, 20); D.fill_stroke(ctx, fur, lw=5)
        ctx.arc(0, -110, 30, 0, 2 * math.pi); D.fill_stroke(ctx, fur, lw=5)
        ctx.restore()
    ctx.restore()


def page(ctx, t, day, breed, col, fold=0.0, tug=0.0):
    """One calendar page hanging from the rings; fold in [0, 1] flips it up over the top."""
    k = math.cos(math.pi * fold)
    if abs(k) < 0.02:
        return
    ctx.save(); ctx.translate(PX, PY); ctx.scale(1.0, k)
    ctx.move_to(-PW / 2, 0); ctx.line_to(PW / 2, 0); ctx.line_to(PW / 2, PH); ctx.curve_to(PW / 2 - 100, PH + 60 * tug, -PW / 2 + 160, PH + 120 * tug, -PW / 2, PH + 260 * tug)
    ctx.close_path(); D.fill_stroke(ctx, col if k > 0 else (0.96, 0.96, 0.98), lw=7)
    if k > 0:
        D.rrect(ctx, -PW / 2 + 30, 40, PW - 60, 120, 16); D.fill_stroke(ctx, WHITE, lw=5)
        D.font(ctx, 60, True)
        size = min(60, int(60 * 330 / max(1.0, D.text_w(ctx, day))))    # Dec 29: <= 330 px wide, inside both close-ups (x 335-753)
        D.text(ctx, day, 0, 100, size, color=INK, sw=0)
        dog_face(ctx, 0, 440, 1.5, breed, t, wave=1.0 if day in ("MONDAY", "TUESDAY") else 0.0)
    ctx.restore()


def calendar(ctx, t):
    """MONDAY flips in, then TUESDAY, a fast search through the rest of the week while he asks where his
    day is, then he tugs at the last page (SUNDAY)."""
    cur, nxt, f, ph = cal_state(t)
    page(ctx, t, nxt[0], nxt[1], PAGE_COLS[nxt[2]])                     # the page underneath
    tug = _ease((t - _beats()["tug"]) / 0.27) * (0.6 + 0.4 * math.sin(t * 7)) if ph == "tug" else 0.0
    page(ctx, t, cur[0], cur[1], PAGE_COLS[cur[2]], fold=min(0.999, f), tug=tug)
    for k in range(6):                                                  # the rings
        x = PX - PW / 2 + 70 + k * (PW - 140) / 5
        ctx.arc(x, PY, 22, math.pi, 2 * math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
        ctx.arc(x, PY, 22, math.pi, 2 * math.pi); ctx.set_source_rgb(0.80, 0.82, 0.88); ctx.set_line_width(7); ctx.stroke()


def paint_back(ctx, t, act, Pp):
    C.backdrop(ctx, Pp, room=True)
    beat = 60.0 / E._TL.bpm
    if act == "gag":
        if cal_state(t)[3] != "show":                                   # loose pages fluttering in the wind, behind the calendar
            for i in range(5):
                ph = (t * 0.7 + i / 5) % 1.0
                ctx.save(); ctx.translate(1100 - 1300 * ph, 300 + 160 * i + 60 * math.sin(t * 2 + i)); ctx.rotate(t * 2 + i)
                ctx.rectangle(-40, -30, 80, 60); D.fill_stroke(ctx, PAGE_COLS[i], lw=4); ctx.restore()
        calendar(ctx, t)
    elif act == "hook":
        def flip(x, y, i):
            k = abs(math.cos(math.pi * (t / beat + 0.2 * i)))
            ctx.save(); ctx.translate(x, y - 60); ctx.scale(1.0, max(0.05, k))
            ctx.rectangle(-70, 0, 140, 160); D.fill_stroke(ctx, PAGE_COLS[i % 5], lw=5)
            ctx.restore()
        F.bounce_row(ctx, t, beat, flip, amp=110)
    elif act == "explain":
        C.sign(ctx, t, "YOUR TURN WILL COME", (0.56, 0.44, 0.86))
        a = C.pop(t)
        if a > 0.05:
            ctx.save(); ctx.translate(540, 0); ctx.scale(a, a); ctx.translate(-540, 0)
            for i, breed in enumerate(("poodle", "pug", "husky", "dachshund")):
                hop = 14 * abs(math.sin(t * 4 + i))
                dog_face(ctx, 190 + 165 * i, 790 - hop, 0.62, breed, t)
            gl = 0.6 + 0.4 * math.sin(t * 4)
            ctx.arc(880, 790, 90, 0, 2 * math.pi); ctx.set_source_rgba(1.0, 0.86, 0.30, 0.4 * gl); ctx.fill()
            ctx.arc(880, 790, 64, 0, 2 * math.pi); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve()
            ctx.set_dash([12, 10]); ctx.set_source_rgb(0.56, 0.44, 0.86); ctx.set_line_width(6); ctx.stroke(); ctx.set_dash([])
            R.qmark(ctx, 880, 790, 90, col=(0.56, 0.44, 0.86))
            P.arrow(ctx, 160, 940, 900, 940, col=INK, lw=8, head=26)
            ctx.restore()
    else:
        ctx.save(); ctx.translate(900, 880); ctx.rotate(0.05)            # BRUNO'S DAY, with a gold star
        D.rrect(ctx, -150, -60, 300, 340, 18); D.fill_stroke(ctx, (1.0, 0.94, 0.74), lw=6)
        D.text(ctx, "BRUNO'S DAY", 0, -14, 32, color=INK, sw=0)
        ctx.restore()
        IZ.dog(ctx, 900, 1170, 0.5, t, 0.0, "happy", (0, 0), "rest")
        ctx.save(); ctx.translate(902, 948); ctx.rotate(0.3 * math.sin(t * 2)); ctx.new_path()   # star sits between the title and the portrait
        for j in range(10):
            r = 42 if j % 2 == 0 else 18
            ang = -math.pi / 2 + j * math.pi / 5
            ctx.line_to(r * math.cos(ang), r * math.sin(ang))
        ctx.close_path(); D.fill_stroke(ctx, (1.0, 0.80, 0.20), lw=5); ctx.restore()


def stage_duo(ctx, t, act, beat):
    if act == "gag":
        ph = cal_state(t)[3]
        E.kiki(ctx, t, "happy" if ph != "tug" else "shock", "point", (-0.6, -0.4), dx=960 - E.KIKI_X, dy=0, scale=0.62)
        if ph != "tug":
            busy = ph in ("flip", "search")
            flip = int(t * 4) % 2 == 0 and busy
            E.bruno(ctx, t, "excited" if ph != "search" else "sly", "up" if flip else "point", (0.2, -0.8),
                    dx=-90, dy=0, scale=0.96)
            if ph == "search" and int(t * 4) % 2 == 0:
                C.burst(ctx, 300, 380, 66, "FLIP!", size=28)
        else:                                                           # tugging at the page corner
            pull = 30 * math.sin(t * 7)
            E.bruno(ctx, t, "panic", "both_up", (0.0, -1.0), dx=-200 + pull * 0.3, dy=-10, scale=0.96)
            C.burst(ctx, 640, 1210, 70, "TUG!", size=30)
            P.speech(ctx, 360, 1210 - 170, "MY DAY?", 40)
    else:
        C.rest(ctx, t, act, beat)
