# -*- coding: utf-8 -*-
"""FS-U18 — لسانك ليه بصمة! 👅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-U18", kind="معلومة", title="لسانك ليه بصمة! 👅", hook="لسانك ليه بصمة",
          music=_m, credit=_c, lines=lines(
    ("P", "لسانِك ليه بصمة… مفيش حد في الدنيا لسانه زيه بالظبط!"),
    ("E", "يعني ممكن أفتح الموبايل بلساني؟!"),
))
HEADER = "لسانك ليه بصمة"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "لسانك ليه بصمة! 👅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "لسانك ليه بصمة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("لسانِك ليه بصمة", "لسانِك"), props=[P("1f445", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أفتح الموبايل بلساني", "يعني"), confetti="يعني", props=[P("1f4f1", w="الموبايل", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
