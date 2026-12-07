# -*- coding: utf-8 -*-
"""FS-B36 — الشطة ولّعت بُقك؟ (Set B; Jan 11). Facts: capsaicin binds TRPV1, the receptor that senses painful heat, so
the brain reports burning; capsaicin is oil-soluble, water spreads it around; milk's casein (and fat) binds and
washes it away."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B36", kind="ليه", title="الشطة ولّعت بُقك؟ المية مش هتنفعك 🌶️", hook="الشطة ولعت بُقك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الشطة ولعت في بُقي! هات مَيَّة بسرعة!"),
    ("P", "استني! المَيَّة هتنشر الحرقان في بُقِك أكتر."),
    ("P", "الشطة فيها مادة بتضحك على عصب الحرارة… فيحس إن فيه نار!"),
    ("E", "طب أطفي النار دي إزاي؟!"),
    ("P", "اشربي لبن… هو اللي بيشيل الشطة بجد!"),
    ("E", "يبقى الكشري… لازم يتاكل مع كوباية لبن!"),
))
HEADER = "الشطة ولعت بُقك؟"
TAIL = 1.4
CAPTION = "الشطة ولّعت في بقك وجريت على المية؟ غلط! ده اللي بيطفيها بجد 🌶️🥛\n#فى_سبيل_العلم #ليه #أكل #شطة"
PIN = "إنت من فريق الشطة ولا بتخاف منها؟ 🌶️👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("ولعت!", "ولعت"),
         props=[P("1f336_fe0f", w=0, x=820, y=500, size=240, anim="shake"), P("1f525", w="بُقي", x=250, y=560, size=210, anim="pulse")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f4a7", w="المَيَّة", x=380, y=720, size=240, anim="drop"),
         P("1f975", w="الحرقان", x=780, y=720, size=250, anim="shake")], labels=[("هتنشره!", "هتنشر", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f336_fe0f", w="الشطة", x=360, y=720, size=260, anim="pop"),
         P("1f9e0", w="عصب", x=780, y=720, size=250, anim="pulse")], labels=[("نار وهمية!", "نار", 540, 380)]),
    dict(shot="react", who="E", mood="cry", bg="burst2", sticker=("أطفيها إزاي؟!", "أطفي"),
         props=[P("1f525", w="النار", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f95b", w="لبن", x=540, y=720, size=340, anim="pop")],
         labels=[("لبن!", "اشربي", 540, 360)], kick="بجد"),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("كشري + لبن!", "الكشري"),
         props=[P("1f35d", w="الكشري", x=820, y=560, size=220, anim="bob"), P("1f95b", w="لبن", x=250, y=560, size=190, anim="pop")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
