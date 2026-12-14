# -*- coding: utf-8 -*-
"""FS-A61 — أطول جبل في الدنيا… مش إفرست! ⛰️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A61", kind="معلومة", title="أطول جبل في الدنيا… مش إفرست! ⛰️", hook="أطول جبل في الدنيا… مش إفرست",
          music=_m, credit=_c, lines=lines(
    ("E", "أطول جبل هو إفرست… صح؟"),
    ("P", "إفرست أعلى قمة من سطح البحر… بس فيه جبل أطول منه."),
    ("P", "جبل في هاواي اسمه ماونا كيا… نصه تحت المَيَّة."),
    ("E", "يعني لو قسته من تحت؟"),
    ("P", "من قاع البحر لحد قمته أكتر من عشرة كيلو… أطول من إفرست بأكتر من كيلو!"),
    ("E", "يعني إفرست كسب عشان واقف على كرسي!"),
))
HEADER = "أطول جبل في الدنيا… مش إفرست"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أطول جبل في الدنيا… مش إفرست! ⛰️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "أطول جبل في الدنيا… مش إفرست… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أطول جبل هو", "أطول"), props=[P("26f0_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30a", w="البحر", x=380, y=720, size=230, anim="bob"), P("26f0_fe0f", w="جبل", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("26f0_fe0f", w="جبل", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="المية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("قسته من تحت", "يعني"), props=[P("26f0_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30a", w="البحر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("واقف على كرسي", "يعني"), confetti="يعني", props=[P("26f0_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
