# -*- coding: utf-8 -*-
"""FS-U31 — الفلامنجو بيتولد رمادي! 🦩 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-U31", kind="معلومة", title="الفلامنجو بيتولد رمادي! 🦩", hook="الفلامنجو بيتولد رمادي",
          music=_m, credit=_c, lines=lines(
    ("P", "الفلامنجو بيتولد لونه رمادي… والأكل هو اللي بيوردّه."),
    ("E", "يعني لونه الوردي… من الغدا؟!"),
))
HEADER = "الفلامنجو بيتولد رمادي"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الفلامنجو بيتولد رمادي! 🦩\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "الفلامنجو بيتولد رمادي… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("الفلامنجو بيتولد لونه", "الفلامنجو"), props=[P("1f9a9", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الغدا", "يعني"), confetti="يعني", props=[P("1f9a9", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
