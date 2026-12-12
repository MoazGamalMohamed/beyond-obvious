# -*- coding: utf-8 -*-
"""FS-A65 — الصخرة اللي موّتت الديناصورات… كانت قد إيه؟ ☄️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A65", kind="معلومة", title="الصخرة اللي موّتت الديناصورات… كانت قد إيه؟ ☄️", hook="الصخرة اللي موّتت الديناصورات… كانت قد إيه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الصخرة دي كانت قد إيه؟ قد جبل؟"),
    ("P", "أكبر! عرضها حوالي عشرة كيلو… قد مدينة."),
    ("P", "خبطت الأرض أسرع من الرصاصة بعشرين مرة."),
    ("E", "وده كفاية يموّت كل الديناصورات؟"),
    ("P", "التراب اللي طار غطّى الشمس شهور… الزرع مات، واللي بياكله مات."),
    ("E", "يعني معظمهم ماتوا من الجوع مش من الخبطة!"),
))
HEADER = "الصخرة اللي موّتت الديناصورات… كانت قد إيه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الصخرة اللي موّتت الديناصورات… كانت قد إيه؟ ☄️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: الصخرة اللي موّتت الديناصورات… كانت قد إيه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الصخرة دي كانت", "الصخرة"), props=[P("2604_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="عشرة", number=("عشرة كيلو", "عشرة", 540, 380, 120), props=[P("1f3d9_fe0f", w="مدينة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يموّت كل الديناصورات", "وده"), props=[P("1f996", w="الديناصورات", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fab4", w="التراب", x=380, y=720, size=230, anim="bob"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="bob")], labels=[("واللي بياكله مات", "واللي", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مش من الخبطة", "يعني"), confetti="يعني", props=[P("2604_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
