# -*- coding: utf-8 -*-
"""FS-A116 — لو الأرض وقفت لحظة واحدة بس؟ (sequel 1 of the winner FS-A02, same angle, new fact).
Facts: at Cairo's latitude the ground moves east at ~1,450 km/h with Earth's spin, and so does the air. If the solid
Earth stopped, everything loose, the air included, keeps that speed: a ~1,450 km/h wind. Strongest gust ever measured
~408 km/h (Barrow Island, Australia, 1996, WMO) -> the wind would be more than three times faster."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A116", kind="لو", title="لو الأرض وقفت لحظة واحدة بس… هيحصل إيه؟ 😱", hook="لو الأرض وقفت لحظة واحدة بس؟",
          music=_m, credit=_c, lines=lines(
    ("E", "طب لو الأرض وقفت لحظة واحدة بس؟ لحظة!"),
    ("P", "لحظة كفاية! إحنا والبيوت والعربيات هنكمّل بنفس السرعة."),
    ("E", "حتى الهوا؟"),
    ("P", "حتى الهوا! رياح ألف وربعمية كيلو في الساعة."),
    ("P", "وأقوى ريح اتقاست في التاريخ كانت حوالي أربعمية… دي أسرع منها أكتر من تلات مرات!"),
    ("E", "يبقى أحسن حاجة إنها ما تقفش خالص!"),
))
HEADER = "لو الأرض وقفت لحظة واحدة بس؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو الأرض وقفت لحظة واحدة بس… هيحصل إيه؟ 🌍\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #لو #علوم #الأرض"
PIN = "الجاية: لو الأرض وقفت ما تلفش حوالين الشمس… خمّن هيحصل إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("لحظة واحدة بس!", "لحظة"),
         props=[P("1f30d", w=0, x=820, y=520, size=250, anim="shake"), P("23f1_fe0f", w="لحظة", x=250, y=540, size=190, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", kick="بنفس",
         props=[P("1f3e0", w="والبيوت", x=300, y=700, size=200, anim="fly"), P("1f697", w="والعربيات", x=560, y=760, size=190, anim="fly"),
                P("1f9cd", w="إحنا", x=800, y=640, size=190, anim="fly")], arrow=("بنفس", 960, 700, 700, 700)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("حتى الهوا؟", "حتى"),
         props=[P("1f32c_fe0f", w="الهوا", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", kick="ألف", number=("١٤٥٠ كم/س", "ألف", 540, 400, 116),
         props=[P("1f32c_fe0f", w="رياح", x=380, y=720, size=260, anim="fly"), P("1f32a_fe0f", w="رياح", x=760, y=740, size=220, anim="spin")]),
    dict(shot="scene", bg="space", who="P", number=("أكتر من ٣ مرات", "تلات", 540, 400, 108),
         props=[P("1f32a_fe0f", w="وأقوى", x=330, y=740, size=170, anim="bob"), P("1f32c_fe0f", w="دي", x=740, y=720, size=280, anim="shake")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ما تقفش خالص!", "خالص"), confetti="خالص",
         props=[P("1f30d", w=0, x=820, y=560, size=220, anim="spin")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
