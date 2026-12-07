# -*- coding: utf-8 -*-
"""FS-A55 — أعلى صوت في التاريخ (Set A; Jan 30). Facts: the 1883 Krakatoa eruption (Indonesia) was heard ~4,800 km away (Rodrigues
Island); its pressure wave was recorded by barometers worldwide as it circled the globe several times."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A55", kind="لو", title="أعلى صوت في التاريخ… اتسمع من بعيد قد إيه؟ 🌋", hook="أعلى صوت في التاريخ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أعلى صوت سمعته في حياتي… فرقعة البالونة!"),
    ("P", "من أكتر من مِيَّة سنة… انفجر بركان في إندونيسيا!"),
    ("P", "الناس سمعوه على بعد حوالي خمس تلاف كيلو!"),
    ("E", "خمس تلاف كيلو؟! ده أنا مش بسمع صوت المنبه!"),
    ("P", "والموجة بتاعته لفت حوالين الأرض كذا مرة… والأجهزة سجلتها!"),
    ("E", "يعني الأرض كلها سمعته؟ ده أعلى من فرح جيرانا!"),
))
HEADER = "أعلى صوت في التاريخ؟"
TAIL = 1.4
CAPTION = "أعلى صوت سمعته الأرض… الناس سمعوه على بعد آلاف الكيلومترات 🌋\n#فى_سبيل_العلم #تاريخ #براكين #صوت"
PIN = "إيه أعلى صوت سمعته في حياتك؟ 🔊👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("فرقعة!", "فرقعة"),
         props=[P("1f388", w=0, x=820, y=500, size=230, anim="pulse"), P("1f4a5", w="فرقعة", x=250, y=560, size=210, anim="pop")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f30b", w="بركان", x=540, y=720, size=330, anim="shake")],
         labels=[("إندونيسيا", "إندونيسيا", 540, 380)], kick="انفجر"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f442", w="سمعوه", x=380, y=720, size=240, anim="pulse"),
         P("1f30b", w="بعد", x=800, y=720, size=200, anim="shake")], number=("٤٨٠٠ كم", "خمس", 540, 380, 140)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("٥٠٠٠ كيلو؟!", "تلاف"),
         props=[P("23f0", w="المنبه", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w="الأرض", x=380, y=720, size=260, anim="spin"),
         P("1f4e1", w="والأجهزة", x=780, y=720, size=230, anim="pulse")], labels=[("لفت الأرض!", "لفت", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("أعلى من الفرح!", "فرح"),
         props=[P("1f389", w="فرح", x=820, y=560, size=220, anim="pop"), P("1f50a", w="أعلى", x=250, y=560, size=200, anim="shake")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
