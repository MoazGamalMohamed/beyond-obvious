# -*- coding: utf-8 -*-
"""FS-A74 — حيوان عاش في الفضاء من غير بدلة! 🐻 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A74", kind="معلومة", title="حيوان عاش في الفضاء من غير بدلة! 🐻", hook="حيوان عاش في الفضاء من غير بدلة",
          music=_m, credit=_c, lines=lines(
    ("E", "مفيش حاجة تعيش في الفضاء من غير بدلة!"),
    ("P", "فيه! حيوان صغير اسمه دب المَيَّة… طوله أقل من مللي."),
    ("P", "بعتوه الفضاء سنة ألفين وسبعة… وكتير منه رجع عايش!"),
    ("E", "إزاي؟! من غير هوا ولا مَيَّة؟"),
    ("P", "بيطلّع كل المَيَّة من جسمه ويقفل على نفسه زي البذرة… ويستنى."),
    ("E", "ده أشطر مني… أنا بموت لو النت قطع!"),
))
HEADER = "حيوان عاش في الفضاء من غير بدلة"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "حيوان عاش في الفضاء من غير بدلة! 🐻\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "حيوان عاش في الفضاء من غير بدلة… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("مفيش حاجة تعيش", "مفيش"), props=[P("1f43b", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f98a", w="حيوان", x=380, y=720, size=250, anim="pulse")], labels=[("طوله أقل من مللي", "طوله", 540, 380)]),
    dict(shot="scene", who="P", bg="space", props=[P("1f680", w="الفضاء", x=380, y=720, size=250, anim="pulse")], labels=[("وكتير منه رجع عايش", "وكتير", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هوا ولا مَيَّة", "إزاي؟!"), props=[P("1f4a8", w="هوا", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="المية", number=("المَيَّة", "المية", 540, 380, 120), props=[P("1f4a7", w="المية", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("لو النت قطع", "ده"), confetti="ده", props=[P("1f43b", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
