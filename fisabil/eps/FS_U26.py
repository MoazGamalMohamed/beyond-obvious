# -*- coding: utf-8 -*-
"""FS-U26 — الأخطبوط دمّه أزرق! 🐙 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-U26", kind="معلومة", title="الأخطبوط دمّه أزرق! 🐙", hook="الأخطبوط دمّه أزرق",
          music=_m, credit=_c, lines=lines(
    ("P", "الأخطبوط دمّه أزرق بجدّ… عشان بيشيل الأكسجين بطريقة مش زيّ دمّنا."),
    ("E", "يعني دمّه مش أحمر زيّي خالص؟!"),
))
HEADER = "الأخطبوط دمّه أزرق"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الأخطبوط دمّه أزرق! 🐙\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "الأخطبوط دمّه أزرق… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("الأخطبوط دمّه أزرق", "الأخطبوط"), props=[P("1f419", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أحمر زيّي خالص", "يعني"), confetti="يعني", props=[P("1f419", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
