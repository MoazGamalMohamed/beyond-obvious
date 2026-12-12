# -*- coding: utf-8 -*-
"""FS-A85 — عاصفة على المشتري أكبر من الأرض… ومخلصتش من قرنين! 🌀 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A85", kind="معلومة", title="عاصفة على المشتري أكبر من الأرض… ومخلصتش من قرنين! 🌀", hook="عاصفة على المشتري أكبر من الأرض… ومخلصتش من قرنين",
          music=_m, credit=_c, lines=lines(
    ("E", "عاصفة أكبر من الأرض؟!"),
    ("P", "المشتري عليه بقعة حمرا كبيرة… دي عاصفة العلماء بيتابعوها من حوالي مِيتين سنة."),
    ("P", "وكبيرة لدرجة إن الأرض كلها تدخل جواها!"),
    ("E", "والهوا فيها سريع قد إيه؟"),
    ("P", "أسرع من أقوى إعصار عندنا… وبتلف حوالين نفسها كل كام يوم."),
    ("E", "وإحنا بنقفل المدارس عشان شوية تراب!"),
))
HEADER = "عاصفة على المشتري أكبر من الأرض… ومخلصتش من قرنين"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "عاصفة على المشتري أكبر من الأرض… ومخلصتش من قرنين! 🌀\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "عاصفة على المشتري أكبر من الأرض… ومخلصتش من قرنين… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("عاصفة أكبر من", "عاصفة"), props=[P("1f300", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="ميتين", number=("مِيتين سنة", "ميتين", 830, 470, 96), props=[P("1f7e0", w="المشتري", x=380, y=720, size=230, anim="bob"), P("1f32a_fe0f", w="عاصفة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("سريع قد إيه", "والهوا"), props=[P("1f4a8", w="والهوا", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4c6", w="يوم", x=540, y=720, size=250, anim="spin")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("عشان شوية تراب", "وإحنا"), confetti="وإحنا", props=[P("1fab4", w="تراب", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
