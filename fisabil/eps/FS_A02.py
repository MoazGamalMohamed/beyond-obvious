# -*- coding: utf-8 -*-
"""FS-A02 — لو الأرض وقفت فجأة؟ (Set A, what if). Facts: Cairo moves east at ~1,450 km/h with Earth's spin
(equator ~1,670 km/h; airliner ~900 km/h). With no spin, one solar day = one year (6 months day / 6 months night)."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A02", kind="لو", title="لو الأرض وقفت فجأة… هيحصلنا إيه؟ 😱", hook="لو الأرض وقفت فجأة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الأرض وقفت فجأة… طب وإحنا؟ هيحصلنا إيه؟"),
    ("P", "لأ، إحنا هنكمّل طيران ناحية الشرق."),
    ("P", "بسرعة ألف وأربعمية كيلو في الساعة… أسرع من الطيارة!"),
    ("E", "يا نهار أبيض! وبعدين؟"),
    ("P", "واليوم هيبقى طوله سنة… ست شهور نهار، وست شهور ليل."),
    ("E", "ست شهور ليل؟ أخيرًا هنام كفاية!"),
))
HEADER = "لو الأرض وقفت فجأة؟"
TAIL = 1.4
CAPTION = "لو الأرض وقفت تلف فجأة… تفتكر هيحصلنا إيه؟ 🌍\n#فى_سبيل_العلم #لو #علوم #الأرض"
PIN = "لو عندك ست شهور ليل… هتعمل إيه فيهم؟ 😴"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("وقفت!", "وقفت"),
         props=[P("1f30d", w=0, x=800, y=520, size=260, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=720, size=520, anim="spin"),
         P("1f9cd", w="طيران", x=760, y=420, size=170, anim="fly")], arrow=("الشرق", 860, 430, 560, 760),
         labels=[("الشرق", "الشرق", 880, 300)]),
    dict(shot="scene", bg="sky", who="P", props=[P("2708_fe0f", w="الطيارة", x=300, y=520, size=220, anim="fly"),
         P("1f9cd", w="بسرعة", x=760, y=760, size=200, anim="fly")], number=("١٤٥٠ كم/س", "ألف", 560, 330, 112),
         kick="أسرع"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("يا نهار أبيض!", "نهار"),
         props=[P("1f635_200d_1f4ab", w="وبعدين", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="space", who="P", props=[P("2600_fe0f", w="نهار", x=330, y=640, size=300, anim="pulse"),
         P("1f319", w="ليل", x=760, y=640, size=280, anim="bob")], number=("سنة = يوم", "سنة", 540, 360, 110)),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("أخيرًا!", "أخيرًا"),
         props=[P("1f634", w="هنام", x=800, y=560, size=230, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
