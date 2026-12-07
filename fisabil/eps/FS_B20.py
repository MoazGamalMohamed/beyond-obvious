# -*- coding: utf-8 -*-
"""FS-B20 — ليه الموز بيسود في التلاجة؟ (Set B). Facts: bananas are tropical; cold below ~13 °C causes 'chilling
injury': peel cell walls break down and enzymes (polyphenol oxidase) oxidise phenolics into dark pigments. The
flesh inside is fine (its ripening just slows)."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B20", kind="ليه", title="ليه الموز بيسود في التلاجة؟ 🍌",
          hook="ليه الموز بيسود في التلاجة؟", music=_m, credit=_c, lines=lines(
    ("E", "حطيت الموز في التلاجة… اسود!"),
    ("P", "القشرة بس اللي اسودت… جوه لسه زي ما هو."),
    ("P", "البرد بيبوّظ خلاياها… وده اللي بيسوّدها."),
    ("E", "يعني الموز بيبرد؟"),
    ("P", "الموز أصله من بلاد حر… فالتلاجة بالنسباله زي القطب الشمالي."),
    ("E", "يعني الموزة دي… عايزة كوباية شاي!"),
))
HEADER = "ليه الموز بيسود في التلاجة؟"
TAIL = 1.4
CAPTION = "الموز بيسود في التلاجة… بس جوه سليم؟ وده السبب 🍌\n#فى_سبيل_العلم #هل_تعلم #علوم #مطبخ"
PIN = "بتحط الموز في التلاجة ولا برّه؟ 🍌👇"
BEATS = [
    dict(shot="hook", who="E", mood="disgust", sticker=("اسود!", "اسود"),
         props=[P("1f34c", w="الموز", x=820, y=540, size=220, anim="shake"), P("1f9ca", w="التلاجة", x=280, y=580, size=180, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f34c", w="جوه", x=560, y=680, size=340, anim="pulse")],
         labels=[("جوه سليم", "جوه", 540, 330)]),
    dict(shot="scene", bg="sky", who="P", props=[P("2744_fe0f", w="البرد", x=380, y=640, size=220, anim="spin"),
         P("1f34c", w="خلاياها", x=780, y=680, size=240, anim="fade")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بيبرد؟", "بيبرد"),
         props=[P("1f976", w="بيبرد", x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f334", w="حر", x=380, y=660, size=260, anim="bob"),
         P("1f9ca", w="القطب", x=780, y=660, size=240, anim="shake")], labels=[("القطب الشمالي", "القطب", 540, 360)]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("كوباية شاي!", "شاي"),
         props=[P("1f34c", w="الموزة", x=820, y=560, size=200, anim="bob"), P("2615", w="كوباية", x=300, y=600, size=200, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
