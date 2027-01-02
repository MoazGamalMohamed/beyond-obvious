# -*- coding: utf-8 -*-
"""FS-U30 — الجمبري قلبه في راسه! 🦐 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-U30", kind="معلومة", title="الجمبري قلبه في راسه! 🦐", hook="الجمبري قلبه في راسه",
          music=_m, credit=_c, lines=lines(
    ("P", "الجمبري قلبه مش في صدره… قلبه في راسه بالظبط."),
    ("E", "يعني هو بيفكّر وبيحبّ من نَفْس المكان؟!"),
))
HEADER = "الجمبري قلبه في راسه"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الجمبري قلبه في راسه! 🦐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "الجمبري قلبه في راسه… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("الجمبري قلبه مش", "الجمبري"), props=[P("1f990", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("نَفْس المكان", "يعني"), confetti="يعني", props=[P("1f4a8", w="نفس", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
