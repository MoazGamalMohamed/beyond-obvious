# -*- coding: utf-8 -*-
"""FS-A04 — لو القمر اختفى؟ (Set A). Facts: without the Moon, tides shrink to the Sun's share (~1/3 of today's);
nights much darker; the Moon steadies Earth's axial tilt (without it the tilt could wander over millions of years).
Lunar laser ranging: the Moon recedes ~3.8 cm/year, about the rate fingernails grow (~3-4 cm/year)."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A04", kind="لو", title="القمر بيبعد عننا كل سنة… بنَفْس سرعة حاجة في جسمك 🌕",
          hook="لو القمر اختفى؟", music=_m, credit=_c, lines=lines(
    ("E", "لو القمر اختفى… هيقولوا عليّا زي إيه؟!"),
    ("P", "دي أقل مشكلة… المد والجزر هيضعف جامد."),
    ("P", "والليالي هتبقى ضلمة كحل… ومحور الأرض ممكن يتلخبط."),
    ("E", "طب هو ممكن يختفي بجد؟"),
    ("P", "هو أصلًا بيبعد عننا… حوالي أربعة سانتي كل سنة."),
    ("P", "بنَفْس سرعة ضوافرك وهي بتطول!"),
    ("E", "يعني كل ما أطوّل ضوافري… القمر يبعد؟!"),
))
HEADER = "لو القمر اختفى؟"
TAIL = 1.4
CAPTION = "القمر بيبعد عننا كل سنة… وبنَفْس سرعة حاجة صغيرة في جسمك 🌕\n#فى_سبيل_العلم #لو #القمر #علوم"
PIN = "كنت تعرف إن القمر بيبعد عننا كل سنة؟ 🌕👇"
BEATS = [
    dict(shot="hook", who="E", mood="cry", arms="up", sticker=("زي إيه؟!", "زي"),
         props=[P("1f315", w="القمر", x=800, y=520, size=260, anim="fade")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f30a", w="المد", x=560, y=760, size=420, anim="squash")],
         labels=[("المد والجزر", "المد", 540, 380)], kick="جامد"),
    dict(shot="scene", bg="night", who="P", props=[P("1f311", w="ضلمة", x=760, y=520, size=280, anim="pulse"),
         P("1f30d", w="ومحور", x=420, y=820, size=380, anim="shake")], labels=[("ضلمة كحل", "ضلمة", 760, 330)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بجد؟", "بجد"),
         props=[P("1f315", w=0, x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=300, y=760, size=300, anim="spin"),
         P("1f315", w="بيبعد", x=800, y=740, size=170, anim="fly")],
         number=("٤ سم كل سنة", "أربعة", 540, 380, 110), arrow=("بيبعد", 700, 740, 460, 740)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f485", w="ضوافرك", x=380, y=720, size=300, anim="grow"),
         P("1f4cf", w="بتطول", x=780, y=720, size=260, anim="pop")], labels=[("نَفْس السرعة!", "بنفس", 540, 380)]),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst3", sticker=("القمر يبعد؟!", "القمر"),
         props=[P("1f485", w=0, x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
