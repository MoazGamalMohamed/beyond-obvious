# -*- coding: utf-8 -*-
"""FS-A81 — البحر الميت… بيشيلك لوحده! 🏊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A81", kind="معلومة", title="البحر الميت… بيشيلك لوحده! 🏊", hook="البحر الميت… بيشيلك لوحده",
          music=_m, credit=_c, lines=lines(
    ("E", "إزاي بحر بيشيلك لوحده؟"),
    ("P", "البحر الميت ملحه أكتر من البحر العادي بحوالي عشر مرات."),
    ("P", "الملح بيخلي المَيَّة تقيلة… فتزق جسمِك لفوق."),
    ("E", "يعني أنام على المَيَّة وأقرا جرنال؟"),
    ("P", "بالظبط… الناس بتعمل كده هناك! بس إوعي المَيَّة تدخل عينِك."),
    ("E", "خلاص… هاخد الجرنال وأسيب العوم!"),
))
HEADER = "البحر الميت… بيشيلك لوحده"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "البحر الميت… بيشيلك لوحده! 🏊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "البحر الميت… بيشيلك لوحده… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("إزاي بحر بيشيلك", "إزاي"), props=[P("1f3ca", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="الميت", number=("الميت", "الميت", 540, 380, 120), props=[P("1f30a", w="البحر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9c2", w="الملح", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")], labels=[("فتزق جسمِك لفوق", "فتزق", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("المَيَّة وأقرا جرنال", "يعني"), props=[P("1f4a7", w="المية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="الناس", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الجرنال وأسيب العوم", "خلاص"), confetti="خلاص", props=[P("1f3ca", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
