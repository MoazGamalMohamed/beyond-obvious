# -*- coding: utf-8 -*-
"""FS-A84 — وادي الحيتان… حيتان في صحرا مصر! 🐋 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A84", kind="معلومة", title="وادي الحيتان… حيتان في صحرا مصر! 🐋", hook="وادي الحيتان… حيتان في صحرا مصر",
          music=_m, credit=_c, lines=lines(
    ("E", "حيتان في الصحرا؟! إزاي؟"),
    ("P", "في الفيوم فيه مكان اسمه وادي الحيتان… مليان هياكل حيتان قديمة."),
    ("P", "من حوالي أربعين مليون سنة… المكان ده كان تحت البحر."),
    ("E", "وكانت الحيتان دي ليها رجلين؟"),
    ("P", "بالظبط! كان ليها رجلين صغيرين… ده بيقول إن أجداد الحيتان كانوا عايشين على البر."),
    ("E", "يعني الحوت رجع البحر عشان الحر؟"),
))
HEADER = "وادي الحيتان… حيتان في صحرا مصر"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "وادي الحيتان… حيتان في صحرا مصر! 🐋\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "وادي الحيتان… حيتان في صحرا مصر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("حيتان في الصحرا", "حيتان"), props=[P("1f40b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f3de_fe0f", w="وادي", x=380, y=720, size=230, anim="bob"), P("1f40b", w="الحيتان", x=720, y=740, size=210, anim="bob")], labels=[("مليان هياكل حيتان قديمة", "مليان", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", kick="أربعين", number=("أربعين مليون سنة", "أربعين", 540, 380, 120), props=[P("1f30a", w="البحر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("دي ليها رجلين", "وكانت"), props=[P("1f40b", w="الحيتان", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f40b", w="الحيتان", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("البحر عشان الحر", "يعني"), confetti="يعني", props=[P("1f40b", w="الحوت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
