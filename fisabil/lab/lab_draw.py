"""lab_draw.py - crafted, hand-drawn replacements for face emoji and symbol tiles (moaz Dec 20:
"smiley or angry faces ... seem cheap"). Characters and objects keep their art; every face becomes
an illustrated person (same ink-outline flat style as the cat and the cars), every symbol tile a drawn
graphic. lab_kit.emo() routes the mapped emoji here automatically, so specs keep their layout."""
import math
import skia
from lab_engine import paint, rrect, circle, poly, line, text, INK, WHITE, TOMATO, LEMON, MINT, GRAPE, GREY

SKIN, SKIN2, HAIR, SHIRT = "#F2C29B", "#E3A57C", "#3B2A22", "#2EC4B6"
RED, BLUE, BROWN = "#E63946", "#3FA9F5", "#9C6B3E"

def _arc(c, x, y, r, a0, sweep, col=INK, w=7, a=255):
    p = paint(col, a, stroke=w); p.setStrokeCap(skia.Paint.kRound_Cap)
    c.drawArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), a0, sweep, False, p)

def _eye(c, x, y, kind, a):
    if kind == "open":
        circle(c, x, y, 13, WHITE, a, ow=5); circle(c, x + 2, y + 2, 6, INK, a, outline=False)
    elif kind == "wide":
        circle(c, x, y, 17, WHITE, a, ow=5); circle(c, x, y, 5, INK, a, outline=False)
    elif kind == "happy":
        _arc(c, x, y + 6, 12, 200, 140, INK, 7, a)
    elif kind == "closed":
        _arc(c, x, y - 4, 12, 20, 140, INK, 7, a)
    elif kind == "flat":
        line(c, x - 12, y, x + 12, y, INK, 7, a)
    elif kind == "x":
        line(c, x - 10, y - 10, x + 10, y + 10, INK, 6, a); line(c, x + 10, y - 10, x - 10, y + 10, INK, 6, a)
    elif kind == "squint":
        line(c, x - 12, y - 6, x + 10, y, INK, 6, a); line(c, x - 12, y + 6, x + 10, y, INK, 6, a)
    elif kind == "spiral":
        for r in (12, 7): _arc(c, x, y, r, 0, 300, INK, 4, a)

def person(mood="happy"):
    """Illustrated bust (head + shoulders) with an expression; returns an emo()-style draw fn."""
    def fn(c, x, y, size, rot=0.0, a=255):
        s = size / 200.0
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
        v = (int(x // 97) + len(mood)) % 3          # a small cast: boy, girl, girl in hijab
        base = ("#F2C29B", "#D9A27A", "#E8B48E")[v]
        skin = "#BFE3F5" if mood == "cold" else ("#F7A8A0" if mood in ("flushed", "angry") else base)
        shirt = (SHIRT, TOMATO, GRAPE)[v]
        if v == 2:                                   # hijab frames the face, drawn behind it
            circle(c, 0, 6, 84, "#F28C8C" if mood != "cold" else "#9BC7E8", a, ow=7)
            rrect(c, -84, 40, 168, 84, 40, "#F28C8C" if mood != "cold" else "#9BC7E8", a, ow=7)
        else:
            rrect(c, -78, 52, 156, 70, 34, shirt, a, ow=7)
        if v == 1:                                   # long hair behind the head
            rrect(c, -80, -40, 160, 120, 50, HAIR, a, ow=7)
        if v != 2:
            circle(c, -66, 0, 16, SKIN2, a, ow=6); circle(c, 66, 0, 16, SKIN2, a, ow=6)
        circle(c, 0, -2, 68, skin, a, ow=7)
        if v != 2:
            c.save(); c.clipRect(skia.Rect.MakeXYWH(-80, -90, 160, 52 if v == 0 else 46))
            circle(c, 0, -2, 68, HAIR, a, outline=False); c.restore()
            _arc(c, 0, -2, 68, 200, 140, INK, 7, a)
        eyes = {"happy": "happy", "laugh": "happy", "cry": "closed", "angry": "open", "scared": "wide",
                "think": "open", "mindblown": "spiral", "sleepy": "closed", "yawn": "closed", "tired": "flat",
                "surprised": "wide", "neutral": "flat", "yum": "happy", "sneeze": "squint", "cold": "open",
                "flushed": "wide", "grimace": "wide", "shush": "open", "eyeroll": "open", "dizzy": "x",
                "sick": "flat", "plead": "wide", "raised": "open", "smug": "happy"}[mood]
        _eye(c, -26, -2, eyes, a); _eye(c, 26, -2, eyes, a)
        if mood == "angry":
            line(c, -42, -26, -12, -16, INK, 8, a); line(c, 42, -26, 12, -16, INK, 8, a)
        if mood == "raised":
            line(c, -42, -22, -12, -22, INK, 7, a); _arc(c, 26, -14, 16, 200, 140, INK, 7, a)
        if mood in ("cry", "laugh"):
            for sx in (-1, 1):
                poly(c, [(sx * 34, 8), (sx * 44, 30), (sx * 34, 40), (sx * 24, 30)], BLUE, a, ow=4)
        if mood == "flushed":
            for sx in (-1, 1): circle(c, sx * 40, 20, 12, RED, a * 0.5, outline=False)
        # mouth
        if mood in ("happy", "yum", "smug"):
            _arc(c, 0, 18, 22, 20, 140, INK, 7, a)
            if mood == "yum": rrect(c, 4, 34, 18, 16, 8, RED, a, ow=4)
        elif mood == "laugh":
            poly(c, [(-28, 18), (28, 18), (18, 42), (-18, 42)], INK, a, outline=False)
            rrect(c, -14, 32, 28, 10, 5, RED, a, outline=False)
        elif mood in ("angry", "grimace", "tired", "sick"):
            if mood == "grimace":
                rrect(c, -26, 22, 52, 20, 6, WHITE, a, ow=5); line(c, -26, 32, 26, 32, INK, 4, a)
            elif mood == "sick":
                rrect(c, -40, 8, 80, 42, 12, "#EAF6FF", a, ow=5)
            else:
                _arc(c, 0, 46, 20, 210, 120, INK, 7, a)
        elif mood in ("scared", "surprised", "mindblown", "yawn", "sneeze"):
            r = {"scared": 18, "surprised": 13, "mindblown": 16, "yawn": 20, "sneeze": 10}[mood]
            circle(c, 0, 32, r, INK, a, outline=False)
        elif mood in ("cry", "plead"):
            _arc(c, 0, 46, 16, 210, 120, INK, 7, a)
        elif mood == "dizzy":
            _arc(c, 0, 32, 10, 0, 360, INK, 6, a)
        else:
            line(c, -16, 32, 16, 32, INK, 7, a)
        # props
        if mood == "think":
            circle(c, 40, 52, 18, SKIN, a, ow=6)
        if mood == "shush":
            rrect(c, -6, 14, 12, 44, 6, SKIN, a, ow=5)
        if mood in ("sleepy",):
            text(c, "z", 86, -70, 46, GRAPE, "Black"); text(c, "z", 112, -102, 34, GRAPE, "Black")
        if mood == "yawn":
            rrect(c, 20, 30, 40, 26, 12, SKIN, a, ow=5)
        if mood == "sneeze":
            for i in range(5): circle(c, 50 + i * 14, 34 + (i % 2) * 10, 5, BLUE, a, outline=False)
        if mood == "cold":
            for i in range(3): line(c, -90 + i * 10, -40 + i * 8, -110 + i * 10, -40 + i * 8, BLUE, 5, a)
        if mood == "mindblown":
            for i in range(7):
                ang = math.radians(-160 + i * 23)
                line(c, 60 * math.cos(ang) * 1.2, -70 + 30 * math.sin(ang), 100 * math.cos(ang) * 1.2,
                     -100 + 50 * math.sin(ang), [TOMATO, LEMON, GRAPE][i % 3], 10, a)
        if mood == "eyeroll":
            circle(c, -26, -2, 13, WHITE, a, ow=5); circle(c, 26, -2, 13, WHITE, a, ow=5)
            circle(c, -24, -10, 6, INK, a, outline=False); circle(c, 28, -10, 6, INK, a, outline=False)
        c.restore()
    return fn

def _shape(draw):
    def fn(c, x, y, size, rot=0.0, a=255):
        s = size / 200.0
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); draw(c, a); c.restore()
    return fn

def burst(col=LEMON, col2=TOMATO):
    def d(c, a):
        pts = [((90 if i % 2 == 0 else 48) * math.cos(math.radians(i * 22.5)), (90 if i % 2 == 0 else 48) * math.sin(math.radians(i * 22.5))) for i in range(16)]
        poly(c, pts, col, a, ow=7); circle(c, 0, 0, 30, col2, a, ow=5)
    return _shape(d)

def sparkle(col=LEMON):
    def d(c, a):
        for (sx, sy, k) in ((0, 0, 1.0), (60, -55, 0.45), (-58, 48, 0.35)):
            r1, r2 = 70 * k, 18 * k
            pts = [((r1 if i % 2 == 0 else r2) * math.cos(math.radians(i * 45 - 90)) + sx,
                    (r1 if i % 2 == 0 else r2) * math.sin(math.radians(i * 45 - 90)) + sy) for i in range(8)]
            poly(c, pts, col, a, ow=5)
    return _shape(d)

def badge_mark(kind):
    col = {"check": MINT, "cross": RED, "q": GRAPE, "bang": TOMATO, "plus": MINT}[kind]
    def d(c, a):
        circle(c, 0, 0, 78, col, a, ow=8)
        if kind == "check": poly(c, [(-38, 0), (-12, 28), (40, -30)], col, 0, ow=0); line(c, -36, 2, -10, 28, WHITE, 18, a); line(c, -10, 28, 38, -28, WHITE, 18, a)
        elif kind == "cross": line(c, -30, -30, 30, 30, WHITE, 18, a); line(c, 30, -30, -30, 30, WHITE, 18, a)
        elif kind == "plus": line(c, 0, -36, 0, 36, WHITE, 18, a); line(c, -36, 0, 36, 0, WHITE, 18, a)
        else: text(c, "؟" if kind == "q" else "!", 0, 6, 120, WHITE, "Black")
    return _shape(d)

def sphere(col, ring=None):
    def d(c, a):
        circle(c, 0, 0, 80, col, a, ow=7)
        circle(c, -26, -26, 22, WHITE, a * 0.45, outline=False)
        for (bx, by, br) in ((22, 18, 12), (-8, 38, 8)): circle(c, bx, by, br, INK, a * 0.12, outline=False)
    return _shape(d)

def arrow_icon(direction):
    ang = {"r": 0, "l": 180, "u": -90, "d": 90}[direction]
    def d(c, a):
        c.rotate(ang)
        poly(c, [(-70, -22), (10, -22), (10, -55), (75, 0), (10, 55), (10, 22), (-70, 22)], TOMATO, a, ow=7)
    return _shape(d)

def cycle_icon(col=GRAPE):
    def d(c, a):
        for k in (0, 180):
            c.save(); c.rotate(k)
            _arc(c, 0, 0, 58, 200, 130, col, 20, a)
            poly(c, [(40, -62), (72, -34), (30, -22)], col, a, ow=5)
            c.restore()
    return _shape(d)

def speaker(muted=False):
    def d(c, a):
        poly(c, [(-70, -24), (-36, -24), (0, -58), (0, 58), (-36, 24), (-70, 24)], GREY, a, ow=7)
        if muted: line(c, 22, -30, 70, 30, RED, 12, a); line(c, 70, -30, 22, 30, RED, 12, a)
        else:
            for r in (30, 56): _arc(c, 4, 0, r, -50, 100, INK, 9, a)
    return _shape(d)

def balloon(thought=False):
    def d(c, a):
        rrect(c, -85, -60, 170, 110, 50, WHITE, a, ow=7)
        if thought:
            circle(c, -50, 70, 14, WHITE, a, ow=5); circle(c, -72, 92, 8, WHITE, a, ow=4)
        else:
            poly(c, [(-40, 44), (-62, 86), (-8, 48)], WHITE, a, ow=6)
        for i in range(3): circle(c, -36 + i * 36, -5, 9, GREY, a, outline=False)
    return _shape(d)

def misc(kind):
    def d(c, a):
        if kind == "diamond": poly(c, [(0, -70), (55, 0), (0, 70), (-55, 0)], BLUE, a, ow=7)
        elif kind == "wave":
            p = skia.Path(); p.moveTo(-80, 0)
            for i in range(4): p.quadTo(-60 + i * 40, -40 * (1 if i % 2 == 0 else -1), -40 + i * 40, 0)
            c.drawPath(p, paint(INK, a, stroke=14))
        elif kind == "stop": rrect(c, -55, -55, 110, 110, 14, RED, a, ow=7)
        elif kind == "warn":
            poly(c, [(0, -80), (80, 62), (-80, 62)], LEMON, a, ow=8); text(c, "!", 0, 18, 100, INK, "Black")
        elif kind == "no":
            circle(c, 0, 0, 72, WHITE, a, outline=False); _arc(c, 0, 0, 66, 0, 360, RED, 18, a); line(c, -46, -46, 46, 46, RED, 18, a)
        elif kind == "anger":
            for k in range(4):
                c.save(); c.rotate(k * 90); _arc(c, 46, 46, 34, 180, 90, RED, 14, a); c.restore()
        elif kind == "wind":
            for i, (w, yy) in enumerate(((130, -34), (100, 0), (150, 34))):
                _arc(c, w / 2 - 70, yy - 14, 14, 90, -270, BLUE, 10, a); line(c, -80, yy, w / 2 - 70, yy, BLUE, 10, a)
        elif kind == "fog":
            for (bx, by, br) in ((-40, 10, 46), (20, -10, 56), (62, 20, 38)): circle(c, bx, by, br, "#E6EEF5", a, ow=6)
        elif kind == "pyramid":
            poly(c, [(0, -70), (85, 60), (-85, 60)], "#F2C46D", a, ow=7); poly(c, [(0, -70), (85, 60), (10, 60)], "#D99A3E", a, outline=False)
        elif kind == "star":
            pts = [((80 if i % 2 == 0 else 34) * math.cos(math.radians(i * 36 - 90)), (80 if i % 2 == 0 else 34) * math.sin(math.radians(i * 36 - 90))) for i in range(10)]
            poly(c, pts, LEMON, a, ow=7)
    return _shape(d)

FACES = {
    "😀": "happy", "😃": "happy", "😄": "happy", "🙂": "happy", "😊": "happy", "😌": "happy", "🤗": "happy",
    "🙆": "happy", "😆": "laugh", "😂": "laugh", "🤣": "laugh", "🤭": "laugh", "😭": "cry", "🥺": "plead",
    "😠": "angry", "😤": "angry", "😡": "angry", "😱": "scared", "😨": "scared", "😖": "grimace",
    "🤔": "think", "🤯": "mindblown", "😴": "sleepy", "🥱": "yawn", "😫": "tired", "😩": "tired",
    "😮": "surprised", "😳": "flushed", "😑": "neutral", "😐": "neutral", "😶\u200d🌫️": "neutral",
    "😋": "yum", "🤧": "sneeze", "🥶": "cold", "😬": "grimace", "🤫": "shush", "🙄": "eyeroll",
    "😵": "dizzy", "😷": "sick", "🤨": "raised", "😏": "smug",
}
ICONS = {
    "✨": sparkle(), "💥": burst(), "✅": badge_mark("check"), "❌": badge_mark("cross"), "❓": badge_mark("q"),
    "❗": badge_mark("bang"), "➕": badge_mark("plus"), "🔴": sphere(RED), "🟡": sphere(LEMON),
    "🔵": sphere(BLUE), "🟤": sphere(BROWN), "🔄": cycle_icon(), "🔁": cycle_icon(TOMATO),
    "⬅️": arrow_icon("l"), "➡️": arrow_icon("r"), "⬆️": arrow_icon("u"), "⬇️": arrow_icon("d"),
    "🔇": speaker(True), "🔊": speaker(False), "💬": balloon(), "💭": balloon(True), "🔹": misc("diamond"),
    "〰️": misc("wave"), "⏹️": misc("stop"), "⚠️": misc("warn"), "🚫": misc("no"), "💢": misc("anger"),
    "🌬️": misc("wind"), "🔺": misc("pyramid"), "⭐": misc("star"),
}

def replacement(e):
    """Drawn stand-in for a face emoji or symbol tile, or None if the emoji is an allowed character/object."""
    if e in FACES: return person(FACES[e])
    if e in ICONS: return ICONS[e]
    return None
