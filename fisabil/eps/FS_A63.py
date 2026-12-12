# -*- coding: utf-8 -*-
"""FS-A63 — يوم واحد على القمر… قد إيه؟ 🌕 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A63", kind="معلومة", title="يوم واحد على القمر… قد إيه؟ 🌕", hook="يوم واحد على القمر… قد إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو بتّ على القمر… الصبح هيطلع إمتى؟"),
    ("P", "الشمس هناك بتفضل طالعة حوالي أسبوعين!"),
    ("P", "وبعدها ليل طوله أسبوعين كمان."),
    ("E", "يعني يوم القمر قد شهر عندنا؟"),
    ("P", "بالظبط… لأن القمر بيلف حوالين نفسه في نَفْس الوقت اللي بيلف فيه حوالينا."),
    ("E", "أسبوعين نوم؟ ده المكان المناسب ليا!"),
))
HEADER = "يوم واحد على القمر… قد إيه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "يوم واحد على القمر… قد إيه؟ 🌕\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: يوم واحد على القمر… قد إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("لو بتّ على", "لو"), props=[P("1f315", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f315", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("شهر عندنا", "يعني"), props=[P("1f315", w="القمر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=380, y=720, size=230, anim="spin"), P("1f4a8", w="نفس", x=720, y=740, size=210, anim="spin")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("المكان المناسب ليا", "أسبوعين"), confetti="أسبوعين", props=[P("1f634", w="نوم", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
