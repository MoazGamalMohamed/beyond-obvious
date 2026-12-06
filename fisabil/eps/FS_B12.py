# -*- coding: utf-8 -*-
"""FS-B12 — ليه بتتكهرب من أوكرة الباب في الشتا؟ (Set B). Facts: walking on carpet transfers electrons
(triboelectric charging) and your body can reach thousands of volts. Humid air lets the charge leak away; dry
winter air does not, so it stays on you until you touch metal and it jumps across in one spark."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B12", kind="ليه", title="ليه بتتكهرب من أوكرة الباب في الشتا بالذات؟ ⚡",
          hook="ليه الأوكرة بتكهربك؟", music=_m, credit=_c, lines=lines(
    ("E", "آه! الأوكرة كهربتني!"),
    ("P", "مش الأوكرة… ده إنت اللي متشحن."),
    ("P", "لما تمشي على السجادة، جسمك بيلم شحنات… زي البطارية."),
    ("E", "طب ليه في الشتا بالذات؟"),
    ("P", "الهوا في الشتا ناشف… فالشحنة متتسرّبش، وتفضل متخزنة فيك."),
    ("P", "ولما تلمس معدن… الشحنة كلها بتنط مرة واحدة."),
    ("E", "يعني أنا بطارية ماشية… ومحدش بيشحن موبايله مني؟!"),
))
HEADER = "ليه الأوكرة بتكهربك؟"
TAIL = 1.4
CAPTION = "الأوكرة بتكهربك في الشتا؟ العيب مش في الأوكرة ⚡\n#فى_سبيل_العلم #هل_تعلم #علوم #فيزياء"
PIN = "مين بيتكهرب من الأوكرة كل يوم؟ ⚡😂"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("كهربتني!", "كهربتني"),
         props=[P("26a1", w=0, x=820, y=520, size=220, anim="shake"), P("1f6aa", w="الأوكرة", x=280, y=600, size=220, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9cd", w="إنت", x=560, y=700, size=320, anim="pulse"),
         P("26a1", w="متشحن", x=820, y=460, size=180, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f6b6", w="تمشي", x=360, y=700, size=260, anim="bob"),
         P("1f50b", w="البطارية", x=760, y=660, size=240, anim="pulse")], labels=[("شحنات", "شحنات", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("في الشتا؟", "الشتا"),
         props=[P("2744_fe0f", w="الشتا", x=820, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="night", who="P", props=[P("2744_fe0f", w="الشتا", x=360, y=620, size=240, anim="spin"),
         P("1f50b", w="متخزنة", x=760, y=660, size=240, anim="pulse")], labels=[("هوا ناشف", "ناشف", 540, 380)]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f6aa", w="معدن", x=700, y=660, size=300, anim="pop"),
         P("26a1", w="بتنط", x=480, y=600, size=260, anim="shake")], confetti="بتنط"),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("بطارية ماشية!", "بطارية"),
         props=[P("1f4f1", w="موبايله", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
