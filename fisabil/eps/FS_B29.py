# -*- coding: utf-8 -*-
"""FS-B29 — امسك مناخيرك وكُل حاجة حلوة (Set B, viewer self-experiment; Jan 4). Facts: the tongue detects basic tastes
(sweet, salty, sour, bitter, umami); "flavour" (strawberry, mint...) is mostly smell reaching the nose from the back
of the mouth (retronasal olfaction). Pinch the nose: only "sweet" is left; release and breathe: the flavour rushes
back. That is also why food tastes flat with a blocked nose."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B29", kind="جرّب", title="امسك مناخيرك وكُل حاجة حلوة… هيحصل إيه؟ 👃", hook="الطعم هيختفي!",
          music=_m, credit=_c, lines=lines(
    ("E", "امسك مناخيرك وحط حتة حلاوة في بُقك…"),
    ("E", "مش حاسة غير إنها مسكّرة… فين الطعم؟"),
    ("P", "طب سيبي مناخيرِك وخدي نَفَس بالراحة."),
    ("E", "يا خبر! الطعم رجع… فراولة!"),
    ("P", "لسانِك بيعرف الحلو والمالح بس… والنكهة بتشمها مناخيرِك من ورا!"),
    ("E", "عشان كده لما باخد برد… مبحسش بطعم الأكل!"),
))
HEADER = "الطعم هيختفي!"
TAIL = 1.4
CAPTION = "جرّب: امسك مناخيرك وكُل حتة حلاوة… الطعم هيروح فين؟ 👃🍬\n#فى_سبيل_العلم #جرّب #جسمك #تجربة"
PIN = "جربتها بإيه؟ وطعمها رجع إمتى؟ 🍬👇"
BEATS = [
    dict(shot="hook", who="E", mood="hold", arms="up", sticker=("امسك مناخيرك!", "امسك"),
         props=[P("1f443", w=0, x=820, y=520, size=230, anim="pulse"), P("1f36c", w="حلاوة", x=250, y=560, size=200, anim="spin")]),
    dict(shot="react", who="E", mood="deadpan", bg="burst2", sticker=("بس مسكّرة؟", "مسكّرة"),
         props=[P("1f36c", w="مسكّرة", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f443", w="مناخيرِك", x=540, y=700, size=340, anim="pulse")],
         labels=[("خدي نَفَس", "نَفَس", 540, 380)]),
    dict(shot="react", who="E", mood="shock", arms="cheer", bg="burst3", sticker=("فراولة!", "فراولة"),
         props=[P("1f353", w="فراولة", x=820, y=560, size=240, anim="pop")], confetti="فراولة"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f445", w="لسانِك", x=360, y=760, size=260, anim="pop"),
         P("1f443", w="والنكهة", x=780, y=640, size=260, anim="pulse")], arrow=("ورا", 760, 560, 480, 820),
         labels=[("حلو ومالح بس", "الحلو", 360, 1000)]),
    dict(shot="react", who="E", mood="cry", bg="burst2", sticker=("أكل ماسخ!", "الأكل"),
         props=[P("1f927", w="برد", x=820, y=560, size=220, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
