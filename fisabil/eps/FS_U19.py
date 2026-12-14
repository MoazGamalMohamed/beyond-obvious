# -*- coding: utf-8 -*-
"""FS-U19 — الحديد اللي في دمك يعمل مسمار! 🔩 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-U19", kind="معلومة", title="الحديد اللي في دمك يعمل مسمار! 🔩", hook="الحديد اللي في دمك يعمل مسمار",
          music=_m, credit=_c, lines=lines(
    ("P", "الحديد اللي في دمِّك… يكفي تعملي منه مسمار صغير!"),
    ("E", "يعني أنا شايلة عِدّة نجارة جوايا؟!"),
))
HEADER = "الحديد اللي في دمك يعمل مسمار"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الحديد اللي في دمك يعمل مسمار! 🔩\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "الحديد اللي في دمك يعمل مسمار… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("الحديد اللي في", "الحديد"), props=[P("1f529", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("عِدّة نجارة جوايا", "يعني"), confetti="يعني", props=[P("1f529", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
