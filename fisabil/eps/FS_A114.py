# -*- coding: utf-8 -*-
"""FS-A114 — على قمة إفرست… نَفَسك فيه تلت الأكسجين بس! 🏔️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A114", kind="معلومة", title="على قمة إفرست… نَفَسك فيه تلت الأكسجين بس! 🏔️", hook="على قمة إفرست… نَفَسك فيه تلت الأكسجين بس",
          music=_m, credit=_c, lines=lines(
    ("E", "الهوا فوق الجبل نضيف… أكيد التنفس أحسن!"),
    ("P", "بالعكس! فوق قمة إفرست كل نَفَس فيه حوالي تلت الأكسجين اللي هنا."),
    ("P", "الهوا خفيف… فرئتِك بتمسك أكسجين أقل."),
    ("E", "أمال الناس بتطلع إزاي؟"),
    ("P", "أغلبهم بياخدوا أنابيب أكسجين… وبيقعدوا أسابيع يتعودوا."),
    ("E", "خلاص… أنا هتفرج على إفرست في الصور!"),
))
HEADER = "على قمة إفرست… نَفَسك فيه تلت الأكسجين بس"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "على قمة إفرست… نَفَسك فيه تلت الأكسجين بس! 🏔️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "على قمة إفرست… نَفَسك فيه تلت الأكسجين بس… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("الهوا فوق الجبل", "الهوا"), props=[P("1f3d4_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تلت", number=("تلت", "تلت", 540, 380, 120), props=[P("1f4a8", w="نفس", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الناس بتطلع إزاي", "أمال"), props=[P("1f3d4_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f3d4_fe0f", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("وبيقعدوا أسابيع يتعودوا", "وبيقعدوا", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("إفرست في الصور", "خلاص…"), confetti="خلاص…", props=[P("1f3d4_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
