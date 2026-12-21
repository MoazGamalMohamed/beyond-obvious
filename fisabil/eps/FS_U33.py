# -*- coding: utf-8 -*-
"""FS-U33 — البومة مابتحرّكش عينها! 🦉 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-U33", kind="معلومة", title="البومة مابتحرّكش عينها! 🦉", hook="البومة مابتحرّكش عينها",
          music=_m, credit=_c, lines=lines(
    ("P", "البومة عينها ثابتة مابتلفّش… فبتلفّ راسها كلها بدالها."),
    ("E", "يعني عشان تبصّ جنب… تلفّ راسها؟!"),
))
HEADER = "البومة مابتحرّكش عينها"
TAIL = 1.6
ULTRA = True
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "البومة مابتحرّكش عينها! 🦉\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "البومة مابتحرّكش عينها… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="P", mood="smug", arms="point", sticker=("البومة عينها ثابتة", "البومة"), props=[P("1f989", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("تلفّ راسها", "يعني"), confetti="يعني", props=[P("1f989", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
