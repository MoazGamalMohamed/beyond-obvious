# -*- coding: utf-8 -*-
"""FS-A125 — أبعد حاجة بعتها البشر… رايحة فين؟ 🛰️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A125", kind="معلومة", title="أبعد حاجة بعتها البشر… رايحة فين؟ 🛰️", hook="أبعد حاجة بعتها البشر… رايحة فين؟",
          music=_m, credit=_c, lines=lines(
    ("E", "إحنا بعتنا حاجة بعيد في الفضا بجدّ؟"),
    ("P", "آه… مركبة سافرت بعيد أوي من آلاف الملايين من الكيلومترات."),
    ("P", "الإشارة بتاعتها بتوصلنا بعد يوم كامل تقريبًا."),
    ("E", "يوم كامل عشان الإشارة توصل لنا؟!"),
    ("P", "أبعد شيء صنعه الإنسان… ولسّه ماشي لبَرّه."),
    ("E", "يا جماعة… ده أطول سفر في التاريخ!"),
))
HEADER = "أبعد حاجة بعتها البشر… رايحة فين؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أبعد حاجة بعتها البشر… رايحة فين؟ 🛰️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "خمّن الأول: أبعد حاجة بعتها البشر… رايحة فين؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("إحنا بعتنا حاجة", "إحنا"), props=[P("1f6f0_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="الملايين", number=("الملايين", "الملايين", 540, 380, 120), props=[P("1f6f0_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4c6", w="يوم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الإشارة توصل لنا", "يوم"), props=[P("1f4c6", w="يوم", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f6f0_fe0f", w=0, x=540, y=720, size=250, anim="bob")], labels=[("ولسّه ماشي لبَرّه", "ولسّه", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("سفر في التاريخ", "يا"), confetti="يا", props=[P("1f4dc", w="التاريخ", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
