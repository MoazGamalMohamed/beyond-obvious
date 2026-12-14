# -*- coding: utf-8 -*-
"""FS-A98 — الأرض بتتقل كل يوم… بتراب من الفضاء! ✨ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A98", kind="معلومة", title="الأرض بتتقل كل يوم… بتراب من الفضاء! ✨", hook="الأرض بتتقل كل يوم… بتراب من الفضاء",
          music=_m, credit=_c, lines=lines(
    ("E", "الأرض بتتقل؟ إزاي؟"),
    ("P", "كل يوم بينزل علينا تراب وصخور صغيرة من الفضاء… حوالي خمسين طن."),
    ("E", "خمسين طن كل يوم؟! كده هنتقل وننزل!"),
    ("P", "لأ… الأرض كبيرة أوي، والرقم ده ولا حاجة بالنسبالها."),
    ("P", "وكمان الأرض بتخسر غاز خفيف بيهرب للفضاء… أكتر من اللي بيجيلها."),
    ("E", "يعني الأرض بترجيم من غير ما تحس!"),
))
HEADER = "الأرض بتتقل كل يوم… بتراب من الفضاء"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الأرض بتتقل كل يوم… بتراب من الفضاء! ✨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "الأرض بتتقل كل يوم… بتراب من الفضاء… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الأرض بتتقل", "الأرض"), props=[P("2728", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="خمسين", number=("خمسين طن", "خمسين", 830, 470, 96), props=[P("1fab4", w="تراب", x=380, y=720, size=230, anim="bob"), P("1f680", w="الفضاء", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", bg="burst2", sticker=("كده هنتقل وننزل", "خمسين"), props=[P("1f4c6", w="يوم", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("1f680", w="للفضاء", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("غير ما تحس", "يعني"), confetti="يعني", props=[P("1f30d", w="الأرض", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
