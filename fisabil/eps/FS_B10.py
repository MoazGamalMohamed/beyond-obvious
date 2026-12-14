# -*- coding: utf-8 -*-
"""FS-B10 — بتعطس لما تطلع في الشمس؟ (Set B, viewer self-check). Facts: the photic sneeze reflex ('ACHOO
syndrome') affects roughly 1 in 4 people (estimates 18-35%). Leading idea: the optic signal spills over to the
nearby trigeminal nerve that senses the nose, so the brain reads bright light as a nose irritant."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B10", kind="ليه", title="بتعطس لما تطلع في الشمس؟ إنت مش لوحدك 🤧",
          hook="بتعطس من الشمس؟", music=_m, credit=_c, lines=lines(
    ("E", "أطلع من الضلمة للشمس… أعطس على طول!"),
    ("P", "إنت مش الوحيد… حوالي واحد من كل أربعة زيك."),
    ("E", "طب النور ماله ومال مناخيري؟"),
    ("P", "عصب العين… جنبه على طول عصب الإحساس بتاع المناخير."),   # moaz Dec 14 20:19Z: old line made no sense
    ("P", "فالمخ بيتلخبط… ويفتكر إن فيه حاجة في مناخيرك!"),
    ("E", "يعني مخي هو اللي غلطان… وأنا اللي بعطس؟!"),
))
HEADER = "بتعطس من الشمس؟"
TAIL = 1.4
CAPTION = "بتعطس أول ما تطلع في نور قوي؟ ده ليه اسم وليه سبب 🤧\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "إنت من اللي بيعطسوا من النور؟ قولنا 🤧👇"
BEATS = [
    dict(shot="hook", who="E", mood="hold", sticker=("هعطس!", "أعطس"),
         props=[P("2600_fe0f", w="للشمس", x=820, y=520, size=240, anim="spin"),
                P("1f927", w="أعطس", x=280, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f927", w="واحد", x=330, y=680, size=240, anim="pop"),
         P("1f642", w="أربعة", x=760, y=680, size=220, anim="pop")], number=("١ من ٤", "واحد", 540, 340, 120)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("ماله ومال مناخيري؟", "مناخيري"),
         props=[P("1f443", w="مناخيري", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f441_fe0f", w="العين", x=360, y=640, size=240, anim="pulse"),
         P("1f443", w="المناخير", x=760, y=640, size=240, anim="pulse")], labels=[("جنب بعض", "جنبه", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9e0", w="فالمخ", x=440, y=660, size=280, anim="shake"),
         P("1f927", w="مناخيرك", x=780, y=660, size=240, anim="pop")]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("مخي غلطان!", "غلطان"),
         props=[P("1f9e0", w="مخي", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
