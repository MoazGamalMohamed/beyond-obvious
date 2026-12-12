# -*- coding: utf-8 -*-
"""FS-A107 — لو تاريخ الأرض يوم واحد… إحنا ظهرنا إمتى؟ ⏰ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A107", kind="لو", title="لو تاريخ الأرض يوم واحد… إحنا ظهرنا إمتى؟ ⏰", hook="لو تاريخ الأرض يوم واحد… إحنا ظهرنا إمتى؟ ⏰",
          music=_m, credit=_c, lines=lines(
    ("E", "البشر موجودين من زمان أوي… صح؟"),
    ("P", "لو عمر الأرض كله كان أربعة وعشرين ساعة…"),
    ("P", "الديناصورات ظهرت قبل الساعة حداشر بالليل بشوية."),
    ("E", "وإحنا؟"),
    ("P", "إحنا ظهرنا في آخر ست ثواني قبل نص الليل!"),
    ("E", "يعني إحنا لسه داخلين الحفلة!"),
))
HEADER = "لو تاريخ الأرض يوم واحد… إحنا ظهرنا إمتى؟ ⏰"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لو تاريخ الأرض يوم واحد… إحنا ظهرنا إمتى؟ ⏰ ✨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "لو تاريخ الأرض يوم واحد… إحنا ظهرنا إمتى؟ ⏰… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("البشر موجودين من", "البشر"), props=[P("2728", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="أربعة", number=("أربعة وعشرين ساعة", "أربعة", 540, 380, 120), props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f996", w="الديناصورات", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وإحنا", "وإحنا"), props=[P("2728", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2728", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("لسه داخلين الحفلة", "يعني"), confetti="يعني", props=[P("2728", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
