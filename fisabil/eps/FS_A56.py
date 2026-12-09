# -*- coding: utf-8 -*-
"""FS-A56 — أبرد مكان في الكون (Set A; Jan 31). Facts: deep space sits ~2.7 K (-270 C), but labs on Earth cool atoms with lasers
and magnetic traps to billionths of a degree above absolute zero (record ~38 picokelvin, Bremen 2021), billions of times
colder than space; there atoms almost stop moving."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A56", kind="لو", title="أبرد مكان في الكون… فين؟ 🥶", hook="أبرد مكان في الكون؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أبرد مكان في الكون… أكيد في الفضا!"),
    ("P", "الفضا برد أوي… بس فيه مكان على الأرض برد أكتر منه!"),
    ("P", "العلماء في المعمل بيهدّوا الذرات… زي ما تكون نايمة!"),
    ("E", "أبرد من الفضا؟! طب بيبردوها بإيه؟"),
    ("P", "بليزر ومغناطيس… وتبقى أبرد من الفضا بمليارات المرات!"),
    ("E", "خلاص… هحط الآيس كريم بتاعي هناك!"),
))
HEADER = "أبرد مكان في الكون؟"
TAIL = 1.4
CAPTION = "أبرد مكان في الكون كله مش في الفضا… ده هنا على الأرض! 🥶\n#فى_سبيل_العلم #فضاء #فيزيا #برد"
PIN = "خمّن قبل النهاية: أبرد مكان في الكون فين؟ 🥶👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("في الفضا!", "الفضا"),
         props=[P("1f976", w=0, x=820, y=500, size=240, anim="shake"), P("1f30c", w="الفضا", x=250, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w="الأرض", x=540, y=720, size=300, anim="spin")],
         labels=[("هنا على الأرض!", "الأرض", 540, 380)], kick="الأرض"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ea", w="المعمل", x=380, y=720, size=250, anim="pop"),
         P("269b_fe0f", w="الذرات", x=780, y=720, size=240, anim="spin")], labels=[("الذرات نايمة!", "نايمة", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بإيه؟!", "بيبردوها"),
         props=[P("2744_fe0f", w="أبرد", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f9f2", w="ومغناطيس", x=380, y=720, size=240, anim="pulse"),
         P("2744_fe0f", w="أبرد", x=780, y=720, size=240, anim="spin")], number=("× مليارات", "بمليارات", 540, 380, 120)),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("آيس كريم هناك!", "الآيس"),
         props=[P("1f366", w="الآيس", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
