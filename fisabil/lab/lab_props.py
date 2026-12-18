"""lab_props.py - reusable drawn props for the lab line (all drawn around (0,0))."""
import math
import skia
from lab_engine import (rrect, circle, poly, line, shadow, text, paint, rgb, lerp, clamp, back, lin,
                        TOMATO, LEMON, MINT, GRAPE, INK, WHITE, ASPHALT, GREY, PAPER, OUT, W)

def wheel(c, x, y, r, spin):
    circle(c, x, y, r, INK, outline=False)
    circle(c, x, y, r * 0.55, GREY, ow=5)
    for k in range(3):
        a = spin + k * 2 * math.pi / 3
        line(c, x, y, x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, INK, 5)

def car_side(c, x, y, s=1.0, col=GRAPE, spin=0.0, face=True, wave=0.0):
    """Small sporty hatchback, facing right. (x,y) = ground centre."""
    c.save(); c.translate(x, y); c.scale(s, s)
    shadow(c, -150, -18, 300, 30)
    poly(c, [(-150, -40), (-150, -110), (-90, -120), (-40, -185), (70, -185), (120, -120),
             (160, -105), (165, -40)], col)
    poly(c, [(-28, -170), (60, -170), (98, -122), (-70, -122)], "#BFE9F5", ow=6)
    line(c, 18, -170, 18, -122, INK, 6)
    if face:  # driver silhouette in the window
        circle(c, 45, -146, 18, "#F2C29B", ow=5)
        if wave > 0:
            a = math.sin(wave * 14) * 0.5
            line(c, 62, -140, 62 + math.cos(-1.2 + a) * 42, -140 + math.sin(-1.2 + a) * 42, "#F2C29B", 12)
    rrect(c, 140, -98, 24, 16, 6, LEMON, ow=4)       # headlight
    rrect(c, -152, -98, 16, 18, 5, TOMATO, ow=4)     # tail light
    wheel(c, -88, -40, 38, spin); wheel(c, 98, -40, 38, spin)
    c.restore()

def microbus_side(c, x, y, s=1.0, spin=0.0, bob=0.0):
    """Egyptian white microbus with a blue stripe, facing right."""
    c.save(); c.translate(x, y + bob); c.scale(s, s)
    shadow(c, -220, -18, 440, 32)
    poly(c, [(-215, -45), (-215, -255), (150, -255), (205, -170), (215, -45)], WHITE)
    c.drawRect(skia.Rect.MakeXYWH(-213, -130, 424, 30), paint("#2B6CB0"))
    line(c, -215, -130, 211, -130, INK, 5); line(c, -215, -100, 213, -100, INK, 5)
    for k in range(4):
        rrect(c, -195 + k * 82, -235, 68, 70, 10, "#BFE9F5", ow=5)
    poly(c, [(140, -235), (190, -168), (140, -168)], "#BFE9F5", ow=5)
    # a few passengers' heads
    for k, xx in enumerate([-160, -78, 4]):
        circle(c, xx, -192, 15, ["#8B5A3C", "#F2C29B", "#C68B59"][k], ow=4)
    rrect(c, 196, -95, 20, 18, 6, LEMON, ow=4)
    wheel(c, -135, -45, 42, spin); wheel(c, 130, -45, 42, spin)
    c.restore()

def traffic_light(c, x, y, s=1.0, state="red", pole=260):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -10, 0, 20, pole, 8, INK, outline=False)
    rrect(c, -48, -230, 96, 240, 26, INK, ow=6)
    for k, (col, st) in enumerate([(TOMATO, "red"), (LEMON, "yellow"), ("#3DDC84", "green")]):
        on = state == st
        if on:
            circle(c, 0, -190 + k * 75, 42, col, a=70, outline=False)
        circle(c, 0, -190 + k * 75, 28, col if on else "#3A3548", outline=False)
    c.restore()

def skyline(c, base, scroll=0.0):
    """Pastel Cairo-ish blocks behind the road (parallax scroll)."""
    cols = ["#FFD9A0", "#BFE3DA", "#F7B7A3", "#D8C8F2", "#FFE9A8"]
    off = -(scroll * 0.25) % 1200
    for rep in (0, 1):
        x = off + rep * 1200 - 1200 if off > 0 else off + rep * 1200
        for k, (w, h) in enumerate([(170, 300), (130, 420), (200, 250), (150, 360), (180, 290), (140, 470), (230, 330)]):
            rrect(c, x, base - h, w - 12, h + 10, 8, cols[k % 5], ow=6)
            for wy in range(int(base - h + 30), int(base - 40), 70):
                for wx in range(int(x + 22), int(x + w - 40), 50):
                    c.drawRect(skia.Rect.MakeXYWH(wx, wy, 24, 34), paint(INK, 60))
            x += w

def road_side(c, y, scroll=0.0, lanes=2, lane_h=230):
    """Side-view road band starting at y, lanes stacked; dashed lines scroll left."""
    h = lanes * lane_h + 30
    c.drawRect(skia.Rect.MakeXYWH(0, y, W, h), paint(ASPHALT))
    c.drawRect(skia.Rect.MakeXYWH(0, y - 14, W, 14), paint("#B9B0A2"))
    c.drawRect(skia.Rect.MakeXYWH(0, y + h, W, 14), paint("#B9B0A2"))
    for L in range(1, lanes):
        yy = y + L * lane_h + 10
        off = -(scroll % 140)
        for k in range(-1, W // 140 + 2):
            x0 = off + k * 140
            c.drawRect(skia.Rect.MakeXYWH(x0, yy, 80, 10), paint(WHITE, 220))

def speed_lines(c, x, y, n=4, a=200, length=120):
    for k in range(n):
        yy = y - 60 + k * 40
        line(c, x - length - k * 18, yy, x - 20 - k * 8, yy, INK, 6, a)

def mini_car(c, x, y, s, col):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -30, -22, 60, 26, 9, col, ow=4)
    rrect(c, -16, -36, 30, 16, 6, col, ow=4)
    circle(c, -16, 6, 8, INK, outline=False); circle(c, 16, 6, 8, INK, outline=False)
    c.restore()

def dial(c, x, y, r, frac, col=TOMATO, label=None):
    """Timer dial: frac 0..1 filled clockwise from 12 o'clock."""
    circle(c, x, y, r, WHITE, ow=6)
    if frac > 0:
        path = skia.Path()
        path.moveTo(x, y)
        path.arcTo(skia.Rect.MakeXYWH(x - r + 8, y - r + 8, 2 * r - 16, 2 * r - 16), -90, 360 * min(frac, 0.9999), False)
        path.close()
        c.drawPath(path, paint(col))
    circle(c, x, y, r, WHITE, a=0, ow=6)
    if label:
        text(c, label, x, y + r + 34, 34, INK, "ExtraBold")

def bar(c, x, y, w, h, frac, col, back_col=WHITE):
    rrect(c, x, y, w, h, h / 2, back_col, ow=6)
    if frac > 0.01:
        rrect(c, x + 6, y + 6, max(h - 12, (w - 12) * frac), h - 12, (h - 12) / 2, col, outline=False)

def cat(c, x, y, s=1.0, blink=False, tilt=0.0):
    """«الدكتورة شك»: a small sceptic cat in a lab coat with glasses."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    poly(c, [(-95, 40), (95, 40), (120, 230), (-120, 230)], WHITE)                 # coat
    poly(c, [(-20, 40), (20, 40), (0, 110)], MINT, ow=5)                           # collar
    poly(c, [(-80, -90), (-95, -175), (-30, -120)], "#F4A259")                      # ears
    poly(c, [(80, -90), (95, -175), (30, -120)], "#F4A259")
    circle(c, 0, -40, 100, "#F4A259")                                                # head
    for sx in (-1, 1):                                                               # glasses
        circle(c, sx * 42, -50, 30, WHITE, ow=6)
        if blink:
            line(c, sx * 42 - 14, -50, sx * 42 + 14, -50, INK, 6)
        else:
            circle(c, sx * 42 + 4, -46, 9, INK, outline=False)
    line(c, -12, -50, 12, -50, INK, 6)
    line(c, -60, -82, -25, -94, INK, 7); line(c, 60, -92, 25, -82, INK, 7)         # sceptical brows
    poly(c, [(-10, -8), (10, -8), (0, 4)], TOMATO, ow=4)                            # nose
    line(c, -20, 22, 20, 18, INK, 6)                                                 # flat mouth
    for sy in (-6, 10):
        line(c, -40, sy, -110, sy - 8, INK, 4); line(c, 40, sy, 110, sy - 8, INK, 4)
    c.restore()

def bubble(c, s, x, y, t, t0, w=520):
    if t < t0: return
    k = back(lin(t, t0, t0 + 0.35))
    c.save(); c.translate(x, y); c.scale(k, k)
    img_w = w
    rrect(c, -img_w / 2, -70, img_w, 140, 60, WHITE, ow=7)
    poly(c, [(-img_w / 2 + 70, 60), (-img_w / 2 + 40, 130), (-img_w / 2 + 130, 64)], WHITE, ow=7)
    c.drawRect(skia.Rect.MakeXYWH(-img_w / 2 + 70, 52, 70, 16), paint(WHITE))
    text(c, s, 0, 2, 60, INK, "Black")
    c.restore()

def mosquito(c, x, y, s=1.0, flap=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        c.save(); c.rotate(sx * (20 + 18 * math.sin(flap)))
        rrect(c, -30 if sx < 0 else -30, -160, 60, 150, 30, "#D7F0FF", a=200, ow=5)
        c.restore()
    for k in range(3):
        line(c, -30 + k * 30, 20, -70 + k * 40, 120, INK, 6)
    rrect(c, -40, -20, 200, 60, 30, "#6B5B4B")
    circle(c, -60, 0, 42, "#6B5B4B")
    circle(c, -72, -10, 10, WHITE, ow=3)
    line(c, -100, 10, -230, 50, INK, 8)                                              # the proboscis
    c.restore()

def flag_ireland(c, x, y, w=150, h=96):
    for k, col in enumerate(["#169B62", WHITE, "#FF883E"]):
        c.drawRect(skia.Rect.MakeXYWH(x + k * w / 3, y, w / 3, h), paint(col))
    rrect(c, x, y, w, h, 6, WHITE, a=0, ow=5)
