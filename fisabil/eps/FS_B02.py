# -*- coding: utf-8 -*-
"""FS-B02 — ليه البصل بيعيّطنا؟ (Set B, everyday science). Facts: cutting an onion lets the enzyme
lachrymatory-factor synthase make syn-propanethial-S-oxide, a volatile gas that stings the eye's nerves; tears wash
it out. Chilling the onion first slows the reaction and the gas -> fewer tears."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B02", kind="ليه", title="ليه البصل بيعيّطك؟ السبب مش اللي إنت فاكره 🧅",
          hook="ليه البصل بيعيّطنا؟", music=_m, credit=_c, lines=lines(
    ("E", "مش زعلانة والله… ده البصل!"),
    ("P", "البصل بيدافع عن نَفْسُه."),
    ("P", "أول ما السكينة تلمسه، ينط منه غاز على عينك… وعينك تنزّل دموع عشان تغسله."),
    ("E", "يعني أنا مضروبة بسلاح كيماوي؟!"),
    ("P", "تقريبًا… بس لو حطيته في التلاجة قبلها، الغاز هيبقى أقل."),
    ("E", "يبقى دموعي للمسلسل وبس!"),
))
HEADER = "ليه البصل بيعيّطنا؟"
TAIL = 1.4
CAPTION = "البصل بيعيّطك ليه بجد؟ وإزاي توقفه؟ 🧅\n#فى_سبيل_العلم #هل_تعلم #علوم #مطبخ"
PIN = "إنت من اللي بيعيّطوا من البصل ولا محصّن؟ 😭🧅"
BEATS = [
    dict(shot="hook", who="E", mood="cry", bg="burst2", sticker=("مش زعلانة!", "زعلانة"),
         props=[P("1f9c5", w="البصل", x=820, y=560, size=240, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9c5", w=0, x=540, y=700, size=380, anim="pulse"),
         P("1f6e1_fe0f", w="بيدافع", x=830, y=460, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f52a", w="السكينة", x=280, y=600, size=220, anim="shake"),
         P("1f4a8", w="غاز", x=560, y=560, size=200, anim="fly"),
         P("1f441_fe0f", w="عينك", x=820, y=640, size=220, anim="pop"),
         P("1f4a7", w="دموع", x=830, y=830, size=150, anim="bob")]),
    dict(shot="react", who="E", mood="shock", sticker=("سلاح كيماوي!", "بسلاح"),
         props=[P("1f9ea", w="كيماوي", x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ca", w="التلاجة", x=380, y=680, size=260, anim="pop"),
         P("1f9c5", w="التلاجة", x=720, y=680, size=260, anim="squash")], labels=[("غاز أقل", "أقل", 540, 400)]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("للمسلسل وبس!", "للمسلسل"),
         props=[P("1f4fa", w="للمسلسل", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
