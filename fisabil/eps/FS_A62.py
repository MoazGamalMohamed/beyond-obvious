# -*- coding: utf-8 -*-
"""FS-A62 — لو نطيت على المريخ؟ 🔴 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A62", kind="لو", title="لو نطيت على المريخ؟ 🔴", hook="لو نطيت على المريخ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو رحت المريخ… أقدر أنط أعلى؟"),
    ("P", "الجاذبية هناك حوالي تلت جاذبية الأرض بس."),
    ("P", "يعني النطة اللي هنا نص متر… هناك توصل أكتر من متر!"),
    ("E", "الله! أبقى بطلة نط!"),
    ("P", "بس الهوا هناك خفيف أوي… ومفيهوش أكسجين تتنفسيه."),
    ("E", "خلاص… هنط هنا وأنا بتنفس أحسن!"),
))
HEADER = "لو نطيت على المريخ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو نطيت على المريخ؟ 🔴\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: لو نطيت على المريخ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("لو رحت المريخ", "لو"), props=[P("1f534", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تلت", number=("تلت", "تلت", 830, 470, 96), props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("1f9f2", w="الجاذبية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f534", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("أبقى بطلة نط", "الله"), props=[P("1f534", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")], labels=[("ومفيهوش أكسجين تتنفسيه", "ومفيهوش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وأنا بتنفس أحسن", "خلاص"), confetti="خلاص", props=[P("1f534", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
