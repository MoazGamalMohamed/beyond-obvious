# -*- coding: utf-8 -*-
"""FS-A15 — لو نزلت لأعمق حتة في المحيط؟ (Set A). Facts: Challenger Deep (Mariana Trench) ~10.9 km deep; pressure
~1,100 atm, often compared to ~50 jumbo jets stacked on a person. Everest (8,849 m) placed there would still have
its summit ~2 km under water."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A15", kind="لو", title="لو نزلت لأعمق حتة في المحيط… هتلاقي إيه فوق راسك؟ 🌊",
          hook="لو نزلت لأعمق حتة في المحيط؟", music=_m, credit=_c, lines=lines(
    ("E", "هنزل لأعمق حتة في المحيط… بالمايوه!"),
    ("P", "الضغط هناك… زي ما يكون خمسين طيارة واقفة فوقك."),
    ("E", "خمسين طيارة؟! طب عمقها قد إيه؟"),
    ("P", "حوالي حداشر كيلو… أعمق من أعلى جبل في الدنيا."),
    ("P", "لو حطيت الجبل ده جواها… قمته هتفضل تحت المية بحوالي اتنين كيلو."),
    ("E", "خلاص… هلبس المايوه في البيسين بس!"),
))
HEADER = "لو نزلت لأعمق حتة في المحيط؟"
TAIL = 1.4
CAPTION = "أعمق حتة في المحيط أعمق من أعلى جبل في الدنيا… بكام؟ 🌊\n#فى_سبيل_العلم #لو #البحر #علوم"
PIN = "تنزل غواصة لأعمق حتة في المحيط ولا لأ؟ 🌊👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("بالمايوه!", "بالمايوه"),
         props=[P("1fa71", w="بالمايوه", x=280, y=600, size=200, anim="pop"),
                P("1f30a", w=0, x=820, y=560, size=240, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("2708_fe0f", w="طيارة", x=540, y=500, size=240, anim="drop"),
         P("1f93f", w="فوقك", x=540, y=820, size=200, anim="squash")], number=("×٥٠", "خمسين", 820, 330, 120)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("خمسين طيارة؟!", "خمسين"),
         props=[P("2708_fe0f", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f3d4_fe0f", w="جبل", x=540, y=700, size=380, anim="pop")],
         number=("١١ كم", "حداشر", 540, 330, 120)),
    dict(shot="scene", bg="night", who="P", props=[P("1f3d4_fe0f", w="الجبل", x=540, y=820, size=380, anim="grow"),
         P("1f30a", w="المية", x=540, y=460, size=300, anim="bob")], labels=[("٢ كم مية فوقه", "اتنين", 540, 300)]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("البيسين بس!", "البيسين"),
         props=[P("1f3ca", w="البيسين", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
