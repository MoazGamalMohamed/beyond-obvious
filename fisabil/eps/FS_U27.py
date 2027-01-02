# -*- coding: utf-8 -*-
"""FS-U27 — القرش أقدم من الشجر! 🦈 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-U27", kind="معلومة", title="القرش أقدم من الشجر! 🦈", hook="القرش أقدم من الشجر",
          music=_m, credit=_c, lines=lines(
    ("P", "القرش عايش على الأرض من قبل ما يطلع أول شجرة أصلًا."),
    ("E", "يعني هو شاف الأرض وهي لسّه فاضية؟!"),
))
HEADER = "القرش أقدم من الشجر"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "القرش أقدم من الشجر! 🦈\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "القرش أقدم من الشجر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("القرش عايش على", "القرش"), props=[P("1f988", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("وهي لسّه فاضية", "يعني"), confetti="يعني", props=[P("1f30d", w="الأرض", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
