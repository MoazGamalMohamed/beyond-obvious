# -*- coding: utf-8 -*-
"""FS-A39 — لو التلج مكانش بيعوم؟ (Set A; Jan 14). Facts: most substances are denser as solids and sink; water expands
~9% when it freezes, so ice floats. Lakes freeze from the top and the ice layer insulates the water below; if ice
sank, lakes would freeze from the bottom up and trap fish."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A39", kind="لو", title="لو التلج مكانش بيعوم… هيحصل إيه؟ 🧊", hook="لو التلج بيغرق؟",
          music=_m, credit=_c, lines=lines(
    ("E", "التلج بيعوم على المَيَّة… وإيه الغريب؟"),
    ("P", "الغريب إن أغلب الحاجات لما بتجمد… بتغرق."),
    ("P", "لكن المَيَّة لما بتجمد… حجمها بيكبر فبتخف!"),
    ("E", "ولو كان التلج بيغرق؟ إيه المشكلة؟"),
    ("P", "البحيرات كانت هتتجمد من تحت لفوق… والسمك هيتحبس في التلج!"),
    ("E", "يعني التلج اللي في الكوباية… بينقذ السمك؟!"),
))
HEADER = "لو التلج بيغرق؟"
TAIL = 1.4
CAPTION = "التلج بيعوم على المية… طب لو كان بيغرق؟ الدنيا هتتقلب 🧊\n#فى_سبيل_العلم #لو #المية #علوم"
PIN = "كنت تعرف إن أغلب الحاجات لما بتجمد بتغرق؟ 🧊👇"
BEATS = [
    dict(shot="hook", who="E", mood="deadpan", arms="hips", sticker=("وإيه الغريب؟", "الغريب"),
         props=[P("1f9ca", w=0, x=820, y=500, size=230, anim="bob"), P("1f964", w="المَيَّة", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1faa8", w="بتغرق", x=540, y=760, size=260, anim="drop")],
         labels=[("بتغرق!", "بتغرق", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ca", w="المَيَّة", x=540, y=640, size=320, anim="grow")],
         labels=[("حجمها بيكبر", "حجمها", 540, 360)], kick="فبتخف"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("لو بيغرق؟", "بيغرق"),
         props=[P("1f9ca", w="التلج", x=820, y=560, size=210, anim="drop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ca", w="هتتجمد", x=360, y=720, size=260, anim="grow"),
         P("1f41f", w="والسمك", x=780, y=720, size=240, anim="shake")], arrow=("لفوق", 540, 520, 540, 900)),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("بينقذ السمك!", "بينقذ"),
         props=[P("1f41f", w="السمك", x=820, y=560, size=220, anim="swing")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
