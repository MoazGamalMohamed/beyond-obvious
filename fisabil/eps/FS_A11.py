# -*- coding: utf-8 -*-
"""FS-A11 — لو سُقت عربية للقمر؟ (Set A). Facts: Earth-Moon ~384,400 km -> at 100 km/h non-stop = 3,844 h ≈ 160
days (over 5 months). Earth-Sun ~149.6 million km -> ~1.5 million h ≈ 171 years."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A11", kind="لو", title="لو سُقت عربية للقمر من غير ما تقف… توصل إمتى؟ 🚗",
          hook="لو سُقت عربية للقمر؟", music=_m, credit=_c, lines=lines(
    ("E", "هروح القمر بالعربية… بسرعة مِيَّة في الساعة طول السكة!"),
    ("P", "من غير ما تقف أبدًا… هتاخد أكتر من خمس شهور."),
    ("E", "خمس شهور؟! طب والشمس؟"),
    ("P", "للشمس؟ حوالي مِيَّة وسبعين سنة."),
    ("P", "يعني أحفاد أحفادك هما اللي هيوصلوا."),
    ("E", "خلاص… هاخد أكل كتير معايا!"),
))
HEADER = "لو سُقت عربية للقمر؟"
TAIL = 1.4
CAPTION = "عربية ماشية مية في الساعة من غير ما تقف… توصل القمر إمتى؟ 🚗🌕\n#فى_سبيل_العلم #لو #الفضاء #علوم"
PIN = "هتاخد معاك مين في الرحلة دي؟ 😂🚗"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("على القمر!", "القمر"),
         props=[P("1f697", w=0, x=280, y=600, size=240, anim="shake"),
                P("1f315", w="القمر", x=820, y=500, size=220, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f697", w=0, x=540, y=720, size=260, anim="fly"),
         P("1f315", w="هتاخد", x=830, y=430, size=220, anim="pop")], number=("+٥ شهور", "خمس", 540, 330, 120)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("والشمس؟", "والشمس"),
         props=[P("2600_fe0f", w="والشمس", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("2600_fe0f", w=0, x=760, y=520, size=300, anim="pulse"),
         P("1f697", w="حوالي", x=320, y=760, size=220, anim="fly")], number=("١٧٠ سنة", "مية", 540, 330, 120)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f474", w="أحفاد", x=360, y=700, size=260, anim="bob"),
         P("1f476", w="أحفادك", x=740, y=720, size=220, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("أكل كتير!", "أكل"),
         props=[P("1f96a", w="معايا", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
