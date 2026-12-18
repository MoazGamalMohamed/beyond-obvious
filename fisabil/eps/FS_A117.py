# -*- coding: utf-8 -*-
"""FS-A117 — لو الأرض وقفت ما تلفش حوالين الشمس؟ (sequel 2 of the winner FS-A02, same angle, new fact).
Facts: Earth orbits the Sun at ~30 km/s; that sideways speed is what keeps it from falling in. Stopped dead, Earth
would fall straight into the Sun in about 65 days (radial free-fall time = orbital period / (4*sqrt 2) = 365.25/5.66
~ 64.6 days); the Sun would grow in the sky and the heat rise every day of the fall."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A117", kind="لو", title="لو الأرض وقفت ما تلفش حوالين الشمس؟ 😱", hook="لو الأرض وقفت ما تلفش حوالين الشمس؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ولو الأرض وقفت ما تلفش حوالين الشمس؟"),
    ("P", "إحنا بنجري حوالين الشمس تلاتين كيلو في الثانية… والسرعة دي هي اللي مانعانا نقع."),
    ("E", "يعني لو وقفنا… هنقع في الشمس؟!"),
    ("P", "أيوه! هنفضل نقع ناحيتها حوالي خمسة وستين يوم بس."),
    ("P", "وكل يوم الشمس هتكبر في السما… والجو هيسخن أكتر."),
    ("E", "خلاص، خليها تلف… أنا مبسوطة كده!"),
))
HEADER = "لو الأرض وقفت ما تلفش حوالين الشمس؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو الأرض وقفت ما تلفش حوالين الشمس… هيحصل إيه؟ ☀️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #لو #علوم #الأرض"
PIN = "خمّن الأول: لو وقعنا في الشمس… هنوصل بعد قد إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("ما تلفش؟!", "تلفش"),
         props=[P("2600_fe0f", w=0, x=250, y=540, size=230, anim="pulse"), P("1f30d", w="الأرض", x=830, y=540, size=200, anim="shake")]),
    dict(shot="scene", bg="space", who="P", kick="تلاتين", number=("٣٠ كم في الثانية", "تلاتين", 540, 400, 104),
         props=[P("2600_fe0f", w="الشمس", x=540, y=740, size=230, anim="pulse"), P("1f30d", w="بنجري", x=860, y=640, size=150, anim="spin")],
         arrow=("بنجري", 860, 560, 640, 520)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("هنقع في الشمس؟!", "هنقع"),
         props=[P("2600_fe0f", w="الشمس", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", kick="خمسة", number=("٦٥ يوم", "خمسة", 540, 400, 120),
         props=[P("2600_fe0f", w="ناحيتها", x=330, y=740, size=260, anim="pulse"), P("1f30d", w="نقع", x=800, y=700, size=150, anim="drop")]),
    dict(shot="scene", bg="sky", who="P",
         props=[P("2600_fe0f", w="الشمس", x=330, y=720, size=200, anim="grow"), P("1f975", w="هيسخن", x=760, y=720, size=210, anim="shake"),
                P("1f321_fe0f", w="والجو", x=560, y=760, size=170, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("خليها تلف!", "خليها"), confetti="خليها",
         props=[P("1f30d", w=0, x=820, y=560, size=220, anim="spin")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
