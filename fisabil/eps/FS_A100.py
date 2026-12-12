# -*- coding: utf-8 -*-
"""FS-A100 — شجرة عايشة من قبل الهرم الأكبر! 🌲 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A100", kind="معلومة", title="شجرة عايشة من قبل الهرم الأكبر! 🌲", hook="شجرة عايشة من قبل الهرم الأكبر",
          music=_m, credit=_c, lines=lines(
    ("E", "أكبر شجرة سنًا… عمرها قد إيه؟"),
    ("P", "فيه شجرة صنوبر في أمريكا عمرها حوالي أربعتلاف وتمنمية سنة!"),
    ("E", "يعني عاشت وقت الفراعنة؟"),
    ("P", "كانت عندها حوالي مِيتين سنة لما اتبنى الهرم الأكبر."),
    ("P", "ومكانها سر… عشان محدش يأذيها."),
    ("E", "شجرة عندها حراسة؟ ده أنا معنديش!"),
))
HEADER = "شجرة عايشة من قبل الهرم الأكبر"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "شجرة عايشة من قبل الهرم الأكبر! 🌲\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "شجرة عايشة من قبل الهرم الأكبر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أكبر شجرة سنًا", "أكبر"), props=[P("1f332", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="وتمنمية", number=("وتمنمية", "وتمنمية", 540, 380, 120), props=[P("1f332", w="شجرة", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("عاشت وقت الفراعنة", "يعني"), props=[P("23f3", w="وقت", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4c5", w="سنة", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f332", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("عشان محدش يأذيها", "عشان", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ده أنا معنديش", "شجرة"), confetti="شجرة", props=[P("1f332", w="شجرة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
