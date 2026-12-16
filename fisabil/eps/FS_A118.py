# -*- coding: utf-8 -*-
"""FS-A118 — re-cut of the winner FS-A02 «لو الأرض وقفت فجأة» with a sharper first second: the payoff image
(you flying at 1,450 km/h, faster than the plane) is on screen at frame 0 and the first line states it outright.
Facts as FS-A02: Cairo moves east at ~1,450 km/h with Earth's spin (airliner ~900 km/h); with no spin one solar day
lasts a year (about six months of day, six of night)."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A118", kind="لو", title="لو الأرض وقفت فجأة… هتطير أسرع من الطيارة! 😱", hook="لو الأرض وقفت… هتطير!",
          music=_m, credit=_c, lines=lines(
    ("P", "لو الأرض وقفت فجأة… هتطير ألف وربعمية كيلو في الساعة!"),
    ("E", "أطير؟! ليه؟"),
    ("P", "عشان إحنا لافين معاها بالسرعة دي… ولو وقفت، إحنا هنكمّل."),
    ("E", "أسرع من الطيارة؟"),
    ("P", "أسرع من الطيارة! واليوم هيبقى طوله سنة… ست شهور نهار، وست شهور ليل."),
    ("E", "ست شهور ليل؟ أخيرًا هنام كفاية!"),
))
HEADER = "لو الأرض وقفت… هتطير!"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو الأرض وقفت فجأة… هتطير أسرع من الطيارة! 🌍\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #لو #علوم #الأرض"
PIN = "لو عندك ست شهور ليل… هتعمل إيه فيهم؟ 😴"
BEATS = [
    dict(shot="scene", bg="sky", who="P", kick="ألف", number=("١٤٥٠ كم/س", "لو", 540, 400, 120),
         props=[P("1f9cd", w=0, x=760, y=620, size=230, anim="fly"), P("1f30d", w=0, x=300, y=760, size=230, anim="shake")],
         arrow=("هتطير", 980, 560, 820, 620)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أطير؟!", "أطير"),
         props=[P("1f631", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=720, size=480, anim="spin"),
         P("1f9cd", w="هنكمّل", x=800, y=440, size=170, anim="fly")], arrow=("هنكمّل", 880, 430, 600, 700)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أسرع من الطيارة؟", "أسرع"),
         props=[P("2708_fe0f", w="الطيارة", x=820, y=560, size=200, anim="fly")]),
    dict(shot="scene", bg="space", who="P", props=[P("2708_fe0f", w=0, x=860, y=560, size=150, anim="fly"),
         P("2600_fe0f", w="نهار", x=330, y=740, size=260, anim="pulse"), P("1f319", w="ليل", x=760, y=740, size=240, anim="bob")],
         number=("سنة = يوم", "سنة", 540, 400, 110)),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("أخيرًا!", "أخيرًا"), confetti="أخيرًا",
         props=[P("1f634", w="هنام", x=800, y=560, size=230, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
