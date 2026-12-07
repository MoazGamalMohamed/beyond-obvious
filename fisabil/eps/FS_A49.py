# -*- coding: utf-8 -*-
"""FS-A49 — كل مية الأرض في كورة واحدة (Set A; Jan 24). Facts (USGS): all of Earth's water, ~1.39 billion km3, would form a
sphere about 1,385 km across; the Moon (3,474 km) is about 2.5 times wider. Oceans are a thin film, averaging ~3.7 km
deep on a planet 12,700 km across."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A49", kind="لو", title="كل مِيَّة الأرض في كورة واحدة… حجمها قد إيه؟ 💧", hook="كل مِيَّة الأرض؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو جمعنا كل مَيَّة الأرض في كورة واحدة… أكيد ضخمة!"),
    ("P", "كل البحار والمحيطات والأنهار… في كورة واحدة صغيرة!"),
    ("P", "قطرها حوالي ألف وأربعمية كيلو… والقمر أكبر منها مرتين ونص!"),
    ("E", "بس البحر بيبان مالوش نهاية!"),
    ("P", "عشان المَيَّة طبقة رفيعة أوي… متفرشة على الأرض كلها!"),
    ("E", "خلاص… من النهارده مش هسيب الحنفية مفتوحة!"),
))
HEADER = "كل مِيَّة الأرض؟"
TAIL = 1.4
CAPTION = "لو جمعنا كل مِيَّة البحار والمحيطات والأنهار في كورة واحدة… هتطلع صغيرة بشكل يخض 💧\n#فى_سبيل_العلم #لو #الأرض #مية"
PIN = "خمّن: الكورة دي أكبر من القمر ولا أصغر؟ 🌕💧👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("أكيد ضخمة!", "ضخمة"),
         props=[P("1f30d", w=0, x=820, y=500, size=250, anim="spin"), P("1f4a7", w="مَيَّة", x=250, y=560, size=200, anim="drop")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w="البحار", x=380, y=720, size=280, anim="spin"),
         P("1f4a7", w="صغيرة", x=780, y=740, size=140, anim="pop")], labels=[("صغيرة!", "صغيرة", 540, 380)], kick="صغيرة"),
    dict(shot="scene", bg="space", who="P", props=[P("1f4a7", w="قطرها", x=360, y=760, size=160, anim="pop"),
         P("1f315", w="والقمر", x=760, y=720, size=330, anim="grow")], number=("١٤٠٠ كم", "ألف", 540, 380, 140)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("مالوش نهاية!", "نهاية"),
         props=[P("1f30a", w="البحر", x=820, y=560, size=230, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f30d", w="الأرض", x=540, y=720, size=330, anim="spin")],
         labels=[("طبقة رفيعة", "رفيعة", 540, 380)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst3", sticker=("اقفل الحنفية!", "الحنفية"),
         props=[P("1f6b0", w="الحنفية", x=820, y=560, size=220, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
