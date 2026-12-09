# -*- coding: utf-8 -*-
"""FS-U07 — ultra-short (Mon Jan 25, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other).
Fact: Earth's spin flattens it: the equatorial diameter (12,756 km) is about 43 km larger than the pole-to-pole diameter (12,714 km)."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-U07", kind="معلومة", title="الأرض مش كورة بالظبط! 🌍", hook="الأرض كورة؟",
          music=_m, credit=_c, lines=lines(
    ("P", "الأرض مش كورة بالظبط… عند خط الاستوا تخينة شوية!"),
    ("E", "يعني الأرض تخينة من النص؟!"),
))
HEADER = "الأرض مش كورة بالظبط!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "الأرض بتلف بسرعة… فبتتمدد من النص: قطرها عند خط الاستوا أكبر بحوالي ٤٣ كيلو 🌍\n#فى_سبيل_العلم #معلومة #الأرض #فضاء"
PIN = "تفتكر لو الأرض لفت أسرع… هتتخن أكتر؟ 🌍👇"
BEATS = [
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=740, size=320, anim="spin")],
         number=("+٤٣ كم", "تخينة", 540, 380, 150), kick="الاستوا"),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("تخينة من النص!", "النص"),
         props=[P("1f30e", w="الأرض", x=820, y=560, size=220, anim="pulse")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
