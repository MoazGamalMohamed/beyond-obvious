# -*- coding: utf-8 -*-
"""FS-U14 — ultra-short (Thu Feb 18, 15:00Z). Every word is one moaz read aloud (fs_make check refuses any other); lines are
taken from his film reading (FS_F03) where possible, so the gate has his own reading of them.
Fact: the 10% brain myth: imaging shows activity across the whole brain over a day, and damage to any small area has effects; the brain is ~2% of body mass but uses ~20% of its energy."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-U14", kind="معلومة", title="بنستخدم ١٠٪ بس من مخنا؟ 🧠", hook="١٠٪ بس؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بنستخدم جزء صغير بس من مخنا!"),
    ("P", "غلط… مفيش حتة في المخ قاعدة على الفاضي!"),
))
HEADER = "مخك شغال كله!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = "الأجهزة اللي بتصور المخ بتشوف كل حتة فيه شغالة على مدار اليوم… والمخ بياكل حوالي ٢٠٪ من طاقتك 🧠\n#فى_سبيل_العلم #معلومة #جسمك #خرافات"
PIN = "سمعت خرافة الـ١٠٪ دي فين أول مرة؟ 🧠👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("١٠٪ بس!", "صغير"),
         props=[P("1f9e0", w=0, x=820, y=520, size=230, anim="pulse")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f9e0", w=0, x=540, y=740, size=320, anim="pulse"),
         P("274c", w="غلط", x=820, y=560, size=170, anim="pop")], number=("١٠٠٪", "مفيش", 540, 380, 170), kick="غلط", end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
