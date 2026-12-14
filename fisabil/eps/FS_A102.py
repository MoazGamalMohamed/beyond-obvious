# -*- coding: utf-8 -*-
"""FS-A102 — معلقة تراب… فيها كائنات أكتر من البشر! 🌱 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A102", kind="معلومة", title="معلقة تراب… فيها كائنات أكتر من البشر! 🌱", hook="معلقة تراب… فيها كائنات أكتر من البشر",
          music=_m, credit=_c, lines=lines(
    ("E", "التراب ده ناشف وميت… صح؟"),
    ("P", "معلقة واحدة من تراب الجنينة فيها مليارات البكتيريا!"),
    ("P", "يعني ممكن تبقى أكتر من عدد البشر كلهم على الأرض."),
    ("E", "كل ده في معلقة؟!"),
    ("P", "وهما اللي بيفكّوا الورق والأكل القديم… ويرجّعوه غذا للزرع."),
    ("E", "خلاص… هحترم الزرعة اللي في البلكونة!"),
))
HEADER = "معلقة تراب… فيها كائنات أكتر من البشر"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "معلقة تراب… فيها كائنات أكتر من البشر! 🌱\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #علوم #معلومة"
PIN = "معلقة تراب… فيها كائنات أكتر من البشر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("التراب ده ناشف", "التراب"), props=[P("1f331", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="مليارات", number=("مليارات", "مليارات", 830, 470, 96), props=[P("1f944", w="معلقة", x=540, y=430, size=150, anim="bob"), P("1fab4", w="تراب", x=540, y=860, size=220, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ده في معلقة", "كل"), props=[P("1f944", w="معلقة", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f342", w="الورق", x=540, y=720, size=250, anim="bob")], labels=[("ويرجّعوه غذا للزرع", "ويرجّعوه", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("اللي في البلكونة", "خلاص"), confetti="خلاص", props=[P("1f331", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
