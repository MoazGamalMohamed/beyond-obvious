# -*- coding: utf-8 -*-
"""FS-A106 — أورانوس بيلف وهو نايم على جنبه! 🔵 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A106", kind="معلومة", title="أورانوس بيلف وهو نايم على جنبه! 🔵", hook="أورانوس بيلف وهو نايم على جنبه",
          music=_m, credit=_c, lines=lines(
    ("E", "الكواكب كلها بتلف زي النحلة… صح؟"),
    ("P", "أورانوس لأ! ده مايل تقريبًا على جنبه… بيتدحرج زي الكورة."),
    ("P", "فكل قطب فيه بيقعد في الشمس حوالي اتنين وأربعين سنة… وبعدها اتنين وأربعين سنة ضلمة!"),
    ("E", "اتنين وأربعين سنة ليل؟!"),
    ("P", "العلماء شايفين إن حاجة كبيرة خبطته زمان وقلبته."),
    ("E", "يعني اتخبط ونام… ولسه ماقامش!"),
))
HEADER = "أورانوس بيلف وهو نايم على جنبه"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أورانوس بيلف وهو نايم على جنبه! 🔵\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "أورانوس بيلف وهو نايم على جنبه… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الكواكب كلها بتلف", "الكواكب"), props=[P("1f535", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f535", w="أورانوس", x=540, y=720, size=250, anim="bob")], labels=[("بيتدحرج زي الكورة", "بيتدحرج", 540, 380)]),
    dict(shot="scene", who="P", bg="space", kick="اتنين", number=("اتنين وأربعين سنة", "اتنين", 830, 470, 96), props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="drop"), P("1f311", w="ضلمة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وأربعين سنة ليل", "اتنين"), props=[P("1f4c5", w="سنة", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f52c", w="العلماء", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ولسه ماقامش", "يعني"), confetti="يعني", props=[P("1f535", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
