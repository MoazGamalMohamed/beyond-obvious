# -*- coding: utf-8 -*-
"""FS-U34 — القوقعة عندها آلاف السنان! 🐌 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-U34", kind="معلومة", title="القوقعة عندها آلاف السنان! 🐌", hook="القوقعة عندها آلاف السنان",
          music=_m, credit=_c, lines=lines(
    ("P", "القوقعة الصغيّرة دي في بقّها آلاف من السنان الرفيّعة."),
    ("E", "كل ده سنان في كائن بهدوء كده؟!"),
))
HEADER = "القوقعة عندها آلاف السنان"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "القوقعة عندها آلاف السنان! 🐌\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "القوقعة عندها آلاف السنان… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("القوقعة الصغيّرة دي", "القوقعة"), props=[P("1f40c", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("كائن بهدوء كده", "كل"), confetti="كل", props=[P("1f40c", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
