"""FS-L011 (Tue 12 Jan 2027) «ليه العربية اللي سبقتها بتلحقك في الإشارة؟»
Study: C. Boland (Dublin City University), Royal Society Open Science, 2026 (DOI 10.1098/rsos.260310).
Numbers from the Australian Science Media Centre summary: 5 s lead, lights every 30 s ->
42% caught at the first light, over 98% after eight lights.
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skia
from lab_engine import *
from lab_props import *

META = {"code": "FS-L011", "theme": "حياتك اليومية", "lead": TOMATO,
        "music": os.path.join(os.path.dirname(HERE), "music", "Fluffing_a_Duck.mp3"), "music_start": 0.0,
        "cap_y": {0: 440, 5: 1680, 6: 1690, 8: 1640}}

# (on-screen caption, estimated seconds until the voice lands)
# Silent line (moaz Dec 18): no narration; the captions carry the whole story.
# Durations come from reading time (see lab_engine.read_time), with scene minimums.
LINES = [
    ("العربية البطيئة اللي سبقتها… هتلاقيها جنبك في الإشارة. ودي مش نحس… دي رياضيات!", 0),
    ("عالم أيرلندي اسمه كونور بولاند حسبها… ونشرها في بحث علمي سنة ٢٠٢٦", 0),
    ("تخيل إنك سابق الميكروباص ٥ ثواني بس", 0),
    ("والإشارة بتقلب كل نص دقيقة", 0),
    ("فرصة إنه يلحقك في أول إشارة؟ ٤٢ مرة من كل ١٠٠", 0),
    ("ولو فضلتوا ماشيين ٨ إشارات؟ أكتر من ٩٨ من كل ١٠٠… هيبقى جنبك", 0),
    ("السر: الأحمر بياكل السبق بتاعك… انت بتقف تستنى، وهو بيوصل قبل ما يخضر", 0),
    ("بس ده حساب على شارع مثالي… وشوارع القاهرة ليها رأي تاني", 0),
    ("الميكروباص وقف جنبك؟ متتعصبش… دي رياضيات، مش حظ", 0),
    (None, 0),
]
FLOOR = [4.2, 4.0, 3.2, 3.6, 4.2, 4.8, 4.6, 4.2, 3.6, 5.2]
LINES = [(cap, max(f, read_time(cap))) for (cap, _), f in zip(LINES, FLOOR)]

ROAD_Y = 1000      # top of the side-view road
LANE_CAR = ROAD_Y + 175
LANE_BUS = ROAD_Y + 445

# ------------------------------------------------------------------ 0 hook
def s0(c, t, d):
    # 0-1.6 s: car overtakes the microbus at speed; 1.6-2.6 s light turns red, both brake;
    # bus rolls up beside the car; stamp at 3.0 s. Frame 0 = mid-overtake + hook caption.
    sc = t * 900 * (1 - ease(lin(t, 1.6, 2.8)))
    skyline(c, ROAD_Y - 14, sc); road_side(c, ROAD_Y, scroll=sc)
    st = "green" if t < 1.5 else ("yellow" if t < 1.9 else "red")
    traffic_light(c, 960, ROAD_Y + 40, 1.0, st)
    car_x = lerp(420, 700, eout(lin(t, 0, 2.6)))
    bus_x = lerp(330, 640, eout(lin(t, 0.6, 3.2)))
    sp = 1 - lin(t, 2.0, 2.8)
    car_side(c, car_x, LANE_CAR, 0.85, GRAPE, spin=t * 14 * sp)
    microbus_side(c, bus_x, LANE_BUS, 0.95, spin=t * 9 * sp, bob=math.sin(t * 20) * 2 * sp)
    if sp > 0.05:
        speed_lines(c, car_x - 130, LANE_CAR - 90, a=int(220 * sp))
    stamp(c, "رياضيات!", 540, 760, t, 3.0, GRAPE, 92)

# ------------------------------------------------------------------ 1 proof card
def s1(c, t, d):
    k = back(lin(t, 0.05, 0.5))
    c.save(); c.translate(540, 900); c.scale(k, k); c.rotate(-2.5)
    rrect(c, -380 + 14, -330 + 16, 760, 640, 30, INK, outline=False)
    rrect(c, -380, -330, 760, 640, 30, WHITE, ow=8)
    c.drawRect(skia.Rect.MakeXYWH(-372, -322, 744, 90), paint(MINT))
    line(c, -380, -232, 380, -232, INK, 6)
    text(c, "Royal Society Open Science", 0, -277, 52, INK, "Black")
    text(c, "2026", 0, -150, 110, TOMATO, "Black")
    flag_ireland(c, -75, -70, 150, 96)
    text(c, "Dublin City University", 0, 80, 46, INK, "ExtraBold")
    for k_ in range(4):
        rrect(c, -300, 140 + k_ * 36, 600 - k_ * 90, 14, 7, GREY, outline=False)
    c.restore()
    stamp(c, "بحث حقيقي", 760, 1260, t, 1.1, TOMATO, 80, rot=8)

# ------------------------------------------------------------------ 2 five-second lead
def s2(c, t, d):
    skyline(c, ROAD_Y - 14, t * 600); road_side(c, ROAD_Y, scroll=t * 600)
    car_x, bus_x = 840, lerp(560, 300, eout(lin(t, 0, 0.9)))
    car_side(c, car_x, LANE_CAR, 0.85, GRAPE, spin=t * 14)
    microbus_side(c, bus_x, LANE_BUS, 0.95, spin=t * 9)
    # gap bracket between bus nose and car tail
    x0, x1 = bus_x + 205, car_x - 140
    g = ease(lin(t, 0.7, 1.3))
    if g > 0:
        yb = ROAD_Y - 120
        for xx, yy in ((x0, LANE_BUS - 250), (x1, LANE_CAR - 120)):
            for k_ in range(int((yy - yb) // 36)):
                line(c, xx, yb + 40 + k_ * 36, xx, yb + 56 + k_ * 36, TOMATO, 8, int(255 * g))
        for col, w in ((WHITE, 30), (TOMATO, 14)):
            line(c, x0, yb, lerp(x0, x1, g), yb, col, w)
            line(c, x0, yb - 34, x0, yb + 34, col, w)
            if g >= 1: line(c, x1, yb - 34, x1, yb + 34, col, w)
        sticker(c, t, 1.2, (x0 + x1) / 2, yb - 150,
                lambda cc: (rrect(cc, -190, -75, 380, 150, 36, LEMON, ow=8),
                            text(cc, "٥ ثواني", 0, 6, 90, INK, "Black")))

# ------------------------------------------------------------------ 3 lights every 30 s
def s3(c, t, d):
    road_side(c, 1250, scroll=0, lanes=1)
    for k in range(3):
        x = 220 + k * 320
        u = t - k * 0.25
        frac = clamp(u / 2.6)
        state = "red" if frac >= 1 else "green"
        if u > 0:
            sticker(c, t, k * 0.25, x, 1245, lambda cc, s=state: traffic_light(cc, 0, 0, 0.8, s, pole=250))
            dial(c, x, 720, 95, frac, TOMATO if frac >= 1 else MINT)
            text(c, "٣٠", x, 720, 70, INK, "Black")
    text(c, "ثانية", 540, 870, 50, INK, "ExtraBold")

# ------------------------------------------------------------------ 4 42 of 100
def s4(c, t, d):
    n = int(42 * ease(lin(t, 0.4, 2.8)))
    for k in range(100):
        r, q = divmod(k, 10)
        x = 140 + q * 89
        y = 560 + r * 72
        mini_car(c, x, y, 0.95, TOMATO if k < n else "#E9E1D2")
    pct = int(42 * ease(lin(t, 0.4, 2.8)))
    sticker(c, t, 0.3, 540, 1350, lambda cc: (rrect(cc, -230, -95, 460, 190, 50, WHITE, ow=8),
                                               text(cc, f"{pct}٪".translate(AR), 0, 8, 130, TOMATO, "Black")))

AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")

# ------------------------------------------------------------------ 5 eight lights -> over 98%
def s5(c, t, d):
    for k in range(8):
        r, q = divmod(k, 4)
        x, y = 200 + q * 230, 650 + r * 270
        on = t > 0.4 + k * 0.42
        sticker(c, t, 0.1 + k * 0.06, x, y,
                lambda cc, on=on: traffic_light(cc, 0, 0, 0.62, "red" if on else "green", pole=110))
    f = ease(lin(t, 0.4, 0.4 + 8 * 0.42))
    bar(c, 110, 1000, 860, 90, 0.98 * f, TOMATO)
    if t > 0.4 + 8 * 0.42:
        sticker(c, t, 0.4 + 8 * 0.42, 540, 1230,
                lambda cc: (rrect(cc, -330, -85, 660, 170, 46, LEMON, ow=8),
                            text(cc, "أكتر من ٩٨٪", 0, 8, 100, INK, "Black")))

# ------------------------------------------------------------------ 6 the red light eats your lead
def s6(c, t, d):
    skyline(c, ROAD_Y - 14); road_side(c, ROAD_Y, scroll=0)
    st = "red" if t < 3.6 else "green"
    traffic_light(c, 960, ROAD_Y + 40, 1.0, st)
    car_x = 700
    bus_x = lerp(150, 640, ease(lin(t, 0.5, 3.4)))
    car_side(c, car_x, LANE_CAR, 0.85, GRAPE, spin=0)
    microbus_side(c, bus_x, LANE_BUS, 0.95, spin=t * 6 * (1 - lin(t, 3.0, 3.4)))
    # lead bar shrinking (car's lead over bus)
    lead = clamp((car_x - bus_x) / (car_x - 150))
    text(c, "السبق بتاعك", 540, 520, 56, INK, "Black")
    bar(c, 140, 570, 800, 80, lead, GRAPE)
    if t < 3.6:
        circle(c, 960, ROAD_Y - 150, 70 + 8 * math.sin(t * 8), TOMATO, a=50, outline=False)

# ------------------------------------------------------------------ 7 the catch + badge
def s7(c, t, d):
    sticker(c, t, 0.05, 330, 1080, lambda cc: cat(cc, 0, 0, 1.25, blink=(1.6 < t < 1.75), tilt=-0.05 * math.sin(t * 3)))
    bubble(c, "طب ده متأكد؟", 700, 720, t, 0.45, w=560)
    stamp(c, "بداية مبشرة", 700, 1290, t, 2.4, MINT, 86, rot=-7, tcol=INK)

# ------------------------------------------------------------------ 8 so what
def s8(c, t, d):
    skyline(c, ROAD_Y - 14); road_side(c, ROAD_Y, scroll=0)
    traffic_light(c, 960, ROAD_Y + 40, 1.0, "red")
    car_side(c, 700, LANE_CAR, 0.85, GRAPE, wave=t if t > 0.6 else 0.0)
    microbus_side(c, 640, LANE_BUS, 0.95)

# ------------------------------------------------------------------ 9 follow + tomorrow
def s9(c, t, d):
    sticker(c, t, 0.05, 540, 560, lambda cc: (rrect(cc, -300, -90, 600, 180, 90, TOMATO, ow=8),
                                               text(cc, "تابعنا", 0, 8, 100, WHITE, "Black")))
    if t > 0.5:
        text(c, "كل يوم بحث حقيقي", 540, 730, 64, INK, "Black", a=int(255 * clamp((t - 0.5) / 0.3)))
    sticker(c, t, 2.4, 540, 1200, lambda cc: (rrect(cc, -400, -260, 800, 520, 40, WHITE, ow=8),
                                               mosquito(cc, 60, -10, 1.1, flap=t * 40),
                                               text(cc, "بكرة", -250, -190, 60, TOMATO, "Black")))
    if t > 2.9:
        text(c, "بوز الناموسة… سن طابعة؟", 540, 1560, 66, INK, "Black", stroke=6, scol=WHITE)

SCENES = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9]
EP = Episode(LINES, SCENES, META)

if __name__ == "__main__":
    cli(EP)
