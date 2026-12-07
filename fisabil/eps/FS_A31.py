# -*- coding: utf-8 -*-
"""FS-A31 — لو الأكسجين اتضاعف؟ (Set A; Jan 6). Facts: in the late Carboniferous (~300 million years ago) oxygen
reached ~30-35% (today 21%); griffinflies like Meganeura had ~70 cm wingspans (longer than an adult's arm), and at
such levels even damp vegetation burns readily, so wildfires were frequent."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A31", kind="لو", title="لو الأكسجين اتضاعف فجأة… هنبقى أقوى؟ 🔥", hook="لو الأكسجين زاد؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو الأكسجين زاد… هنتنفس أحسن ومش هنتعب أبدًا!"),
    ("P", "حصل فعلًا… من تلتمية مليون سنة."),
    ("P", "والحشرات كبرت أوي… فيه حشرة طيارة جناحها زي جناح الحمامة!"),
    ("E", "حشرة أكبر من الحمامة؟! أنا مش نازلة من البيت!"),
    ("P", "وأي شرارة صغيرة… كانت بتولع حتى الشجر المبلول!"),
    ("E", "طب سيبوا الأكسجين زي ما هو… أحسن!"),
))
HEADER = "لو الأكسجين زاد؟"
TAIL = 1.4
CAPTION = "لو الأكسجين اللي حوالينا زاد… هنبقى أقوى ولا هتحصل مصيبة؟ 🔥\n#فى_سبيل_العلم #لو #الأرض #تاريخ"
PIN = "حشرة جناحها زي جناح الحمامة… تجري ولا تصورها؟ 😱👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("أكسجين أكتر!", "الأكسجين"),
         props=[P("1fac1", w=0, x=820, y=520, size=250, anim="pulse"), P("1f4aa", w="هنتعب", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f333", w="حصل", x=380, y=740, size=330, anim="grow"),
         P("1f332", w="مليون", x=760, y=740, size=300, anim="grow")], number=("٣٠٠ مليون سنة", "تلتمية", 540, 380, 110)),
    dict(shot="scene", bg="sky", who="P", props=[P("1fab0", w="حشرة", x=540, y=700, size=420, anim="fly")],
         labels=[("٧٠ سم!", "جناحها", 540, 360)], kick="الحمامة"),
    dict(shot="react", who="E", mood="panic", bg="burst2", sticker=("مش نازلة!", "نازلة"),
         props=[P("1f54a_fe0f", w="الحمامة", x=820, y=560, size=200, anim="fly")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f525", w="شرارة", x=380, y=740, size=300, anim="pulse"),
         P("1f333", w="الشجر", x=760, y=740, size=300, anim="shake")], labels=[("حتى المبلول!", "المبلول", 560, 380)]),
    dict(shot="react", who="E", mood="deadpan", arms="hips", bg="burst3", sticker=("زي ما هو!", "سيبوا"),
         props=[P("1f605", w="الأكسجين", x=820, y=560, size=210, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
