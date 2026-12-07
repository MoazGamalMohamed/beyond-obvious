# -*- coding: utf-8 -*-
"""FS-B38 — ليه بتشوف وشوش في الحاجات؟ (Set B; Jan 13). Facts: pareidolia: the brain's face-detection system (fusiform face
area) fires on any "two eyes + mouth" pattern; fast face detection helped survival; newborns already prefer
face-like patterns (Johnson et al. 1991)."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B38", kind="ليه", title="ليه بتشوف وشوش في البريزة والشنط؟ 😮", hook="وشوش في كل حتة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "البريزة دي بتبصلي… وشكلها متخضة!"),
    ("P", "المخ بيدور على الوشوش في كل حتة… حتى في البريزة!"),
    ("P", "عشان معرفة الوشوش بسرعة… كانت بتنقذ حياة أجدادنا."),
    ("E", "عشان كده الشنطة دي شكلها زعلانة؟"),
    ("P", "حتى الأطفال الصغيرين… بيبصوا للوش قبل أي حاجة تانية."),
    ("E", "طب والقمر؟ أنا شايفة فيه وش بيضحك!"),
))
HEADER = "وشوش في كل حتة؟"
TAIL = 1.4
CAPTION = "البريزة دي بتبصلك؟ مش لوحدك… مخك بيشوف وشوش في كل حاجة 😮\n#فى_سبيل_العلم #ليه #المخ #غريبة"
PIN = "صوّر أغرب وش شفته في حاجة… واكتب لنا هو إيه 😂👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("بتبصلي!", "بتبصلي"),
         props=[P("1f50c", w=0, x=820, y=500, size=230, anim="shake"), P("1f62e", w="متخضة", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="المخ", x=380, y=720, size=260, anim="pulse"),
         P("1f440", w="الوشوش", x=780, y=700, size=240, anim="bob")], labels=[("بيدور على وشوش", "بيدور", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f440", w="معرفة", x=540, y=720, size=320, anim="pop")],
         labels=[("بسرعة = نجاة", "بسرعة", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("زعلانة؟!", "زعلانة"),
         props=[P("1f45c", w="الشنطة", x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f476", w="الأطفال", x=540, y=720, size=320, anim="pop")],
         labels=[("الوش الأول", "للوش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("وش بيضحك!", "بيضحك"),
         props=[P("1f31d", w="والقمر", x=820, y=520, size=240, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
