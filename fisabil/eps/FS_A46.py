# -*- coding: utf-8 -*-
"""FS-A46 — قطتك ولا أسرع راجل في العالم؟ (Set A; Jan 21). Facts: a house cat sprints at ~48 km/h (~30 mph) over short
distances; the fastest human top speed measured is ~44.7 km/h (2009, 100 m world record). Cats sleep 12-16 h a day,
saving energy for short ambush bursts."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A46", kind="لو", title="قطتك ولا أسرع راجل في العالم… مين يكسب؟ 🐈", hook="قطتك ولا البطل؟",
          music=_m, credit=_c, lines=lines(
    ("E", "سباق بين مشمش وأسرع راجل في العالم… مين يكسب؟"),
    ("P", "البطل ده بيجري زي الصاروخ… بس مشمش بتسبقه!"),
    ("P", "القطة العادية بتجري خمسين كيلو في الساعة… في المسافات القصيرة."),
    ("E", "قطتي؟! دي مابتقومش من على الكنبة!"),
    ("P", "عشان بتنام طول اليوم… وتصحى للهجمة بس!"),
    ("E", "يعني لما بتجري ورا الصرصار… دي بطلة أولمبية؟!"),
))
HEADER = "قطتك ولا البطل؟"
TAIL = 1.4
CAPTION = "سباق بين قطة البيت وأسرع راجل في العالم… النتيجة هتصدمك 🐈🏃\n#فى_سبيل_العلم #حيوانات #قطط #رياضة"
PIN = "قطتك بتجري ورا إيه في البيت؟ 🐈👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("مين يكسب؟", "يكسب"),
         props=[P("1f408", w=0, x=820, y=500, size=240, anim="bob"), P("1f3c3", w="وأسرع", x=250, y=560, size=210, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f3c3", w="البطل", x=380, y=720, size=250, anim="fly"),
         P("1f408", w="مشمش", x=780, y=720, size=240, anim="fly")], labels=[("مشمش بتسبقه!", "بتسبقه", 540, 380)], kick="بتسبقه"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f408", w="القطة", x=540, y=720, size=300, anim="fly")],
         number=("٥٠ كم/س", "خمسين", 540, 380, 130)),
    dict(shot="react", who="E", mood="deadpan", bg="burst2", sticker=("على الكنبة!", "الكنبة"),
         props=[P("1f6cb_fe0f", w="الكنبة", x=820, y=560, size=230, anim="pop"), P("1f634", w="مابتقومش", x=250, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f634", w="بتنام", x=380, y=720, size=240, anim="pulse"),
         P("1f408", w="للهجمة", x=780, y=720, size=240, anim="shake")], labels=[("نوم… وهجمة!", "للهجمة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("بطلة أولمبية!", "بطلة"),
         props=[P("1fab3", w="الصرصار", x=820, y=560, size=200, anim="shake"), P("1f947", w="أولمبية", x=250, y=560, size=200, anim="pop")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
