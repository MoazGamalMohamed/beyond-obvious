# -*- coding: utf-8 -*-
"""FS-A115 — المَيَّة اللي في كوبايتك… أقدم من الشمس! 💧 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A115", kind="معلومة", title="المَيَّة اللي في كوبايتك… أقدم من الشمس! 💧", hook="المَيَّة اللي في كوبايتك… أقدم من الشمس",
          music=_m, credit=_c, lines=lines(
    ("E", "المَيَّة اللي في الكوباية دي جديدة من الحنفية!"),
    ("P", "الحنفية جديدة… بس جزء من المَيَّة دي أقدم من الشمس نفسها!"),
    ("P", "العلماء لقوا إن جزء من مَيَّة الأرض كان تلج في الفضاء… قبل ما الشمس تتولد."),
    ("E", "يعني بشرب مَيَّة عمرها مليارات السنين؟"),
    ("P", "بالظبط… وكل نقطة فيها لفّت الدنيا كذا مرة قبل ما توصلِك."),
    ("E", "يبقى لازم أشربها باحترام!"),
))
HEADER = "المَيَّة اللي في كوبايتك… أقدم من الشمس"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "المَيَّة اللي في كوبايتك… أقدم من الشمس! 💧\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "المَيَّة اللي في كوبايتك… أقدم من الشمس… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("المَيَّة اللي في", "المَيَّة"), props=[P("1f4a7", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f4a7", w="المية", x=380, y=720, size=230, anim="bob"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f52c", w="العلماء", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="مية", x=720, y=740, size=210, anim="bob")], labels=[("قبل ما الشمس تتولد", "قبل", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("عمرها مليارات السنين", "يعني"), props=[P("1f4a7", w="مية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a7", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("لازم أشربها باحترام", "يبقى"), confetti="يبقى", props=[P("1f4a7", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
