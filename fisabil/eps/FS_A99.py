# -*- coding: utf-8 -*-
"""FS-A99 — نبات بيطول قريب من متر في اليوم! 🎋 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A99", kind="معلومة", title="نبات بيطول قريب من متر في اليوم! 🎋", hook="نبات بيطول قريب من متر في اليوم",
          music=_m, credit=_c, lines=lines(
    ("E", "نبات بيطول متر في يوم؟ مستحيل!"),
    ("P", "فيه أنواع من البامبو بتطول حوالي تسعين سنتي في اليوم!"),
    ("P", "يعني لو قعدتي جنبه ساعة… ممكن يطول حوالي أربعة سنتي."),
    ("E", "يعني أشوفه وهو بيكبر بعيني؟"),
    ("P", "تقريبًا… وفي ناس بيقولوا إنهم بيسمعوا صوته وهو بيطول."),
    ("E", "البامبو ده أسرع مني في كل حاجة!"),
))
HEADER = "نبات بيطول قريب من متر في اليوم"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "نبات بيطول قريب من متر في اليوم! 🎋\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "نبات بيطول قريب من متر في اليوم… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("نبات بيطول متر", "نبات"), props=[P("1f38b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="تسعين", number=("تسعين", "تسعين", 540, 380, 120), props=[P("1f4c6", w="اليوم", x=540, y=720, size=250, anim="stretch")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("23f0", w="ساعة", x=540, y=720, size=250, anim="stretch")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وهو بيكبر بعيني", "يعني"), props=[P("1f38b", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="ناس", x=540, y=720, size=250, anim="stretch")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("حاجة", "البامبو"), confetti="البامبو", props=[P("1f38b", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
