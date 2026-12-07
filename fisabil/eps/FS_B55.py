# -*- coding: utf-8 -*-
"""FS-B55 — نعناع في الكولا (Set B; Jan 30). Facts: carbonated soda holds dissolved CO2; the candy's rough, pitted surface gives
millions of nucleation sites (and its gum arabic/gelatin lowers surface tension), so the gas escapes all at once.
Eating both does not make a stomach explode (tested on MythBusters), it only causes burping/bloating."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B55", kind="ليه", title="حط حتة نعناع في الكولا… ليه بتفور كده؟ 🥤", hook="نعناع في الكولا؟",
          music=_m, credit=_c, lines=lines(
    ("E", "رميت نعناعة في الكولا… عملت نافورة!"),
    ("P", "الكولا مليانة غاز محبوس… مستني فرصة يطلع."),
    ("P", "والنعناعة دي سطحها مليان خروم صغيرة… فالغاز يطلع منها مرة واحدة!"),
    ("E", "طب لو شربت كولا وكلت نعناعة؟"),
    ("P", "متخافيش… مش هتنفجري، بس بطنِك هتتنفخ شوية!"),
    ("E", "خلاص… هعمل النافورة في الجنينة بس!"),
))
HEADER = "نعناع في الكولا؟"
TAIL = 1.4
CAPTION = "رميت حتة نعناع في الكولا وطلعت نافورة؟ ده السر 🥤⛲\n#فى_سبيل_العلم #ليه #تجارب #كيميا"
PIN = "جربتها قبل كده؟ النافورة طلعت لفين؟ ⛲👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="up", sticker=("نافورة!", "نافورة"),
         props=[P("1f964", w=0, x=820, y=500, size=240, anim="shake"), P("26f2", w="نافورة", x=250, y=560, size=210, anim="grow")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f964", w="الكولا", x=540, y=720, size=300, anim="shake")],
         labels=[("غاز محبوس", "محبوس", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f36c", w="والنعناعة", x=380, y=720, size=230, anim="spin"),
         P("1f4a8", w="فالغاز", x=780, y=700, size=240, anim="fly")], labels=[("خروم صغيرة", "خروم", 540, 380)], kick="واحدة"),
    dict(shot="react", who="E", mood="panic", bg="burst2", sticker=("في بطني؟!", "نعناعة"),
         props=[P("1f964", w="كولا", x=820, y=560, size=210, anim="pop"), P("1f36c", w="نعناعة", x=250, y=560, size=190, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f62e_200d_1f4a8", w="بطنِك", x=540, y=720, size=280, anim="pulse")],
         labels=[("مش هتنفجري!", "هتنفجري", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("في الجنينة!", "الجنينة"),
         props=[P("1f333", w="الجنينة", x=820, y=560, size=220, anim="bob"), P("26f2", w="النافورة", x=250, y=560, size=200, anim="grow")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
