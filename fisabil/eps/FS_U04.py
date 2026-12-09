# -*- coding: utf-8 -*-
"""FS-U04 — ultra-short (Thu Jan 14, 15:00Z), the day before the pyramid film (FS-F01, Fri Jan 15). Every word is one
moaz read aloud (his film reading, Dec 9).
Fact: the Great Pyramid of Khufu (~146.6 m, finished ~2560 BC) stayed the tallest building on Earth until the spire of
Lincoln Cathedral (~1311 AD), about 3,800 years (Encyclopaedia Britannica; Guinness World Records)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-U04", kind="معلومة", title="أعلى مبنى في الدنيا ٣٨٠٠ سنة! 🔺", hook="أعلى مبنى ٣٨٠٠ سنة",
          music=_m, credit=_c, lines=lines(
    ("P", "الهرم ده فضل أعلى مبنى في الدنيا… آلاف السنين!"),
    ("E", "ده العمارة اللي جنبنا وقعت بعد عشرين سنة!"),
))
HEADER = "أعلى مبنى ٣٨٠٠ سنة!"
TAIL = 1.6          # room for the 1.5 s follow nudge, then the loop back to frame 0
ULTRA = True
CAPTION = ("الهرم الأكبر فضل أعلى مبنى في الدنيا حوالي ٣٨٠٠ سنة… لحد ما اتبنت كنيسة في إنجلترا 🔺\n"
           "والفيلم الكامل عن الهرم نازل الجمعة على يوتيوب 🎬\n#فى_سبيل_العلم #معلومة #الهرم #مصر")
PIN = "تفتكر المصريين رفعوا الحجر ده إزاي؟ الإجابة في فيلم الجمعة 🔺👇"
BEATS = [
    dict(shot="scene", bg="desert", who="P",   # the drawn pyramids are on screen from frame 0 (no pyramid emoji exists)
         number=("٣٨٠٠ سنة", "آلاف", 540, 380, 140), kick="أعلى"),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst2", sticker=("وقعت بعد ٢٠ سنة!", "وقعت"),
         props=[P("1f3e2", w="العمارة", x=820, y=560, size=220, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
