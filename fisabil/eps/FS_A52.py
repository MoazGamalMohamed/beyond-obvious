# -*- coding: utf-8 -*-
"""FS-A52 — لو بقيت قد البكتيريا ونزلت تعوم؟ (Set A; Jan 27). Facts (Purcell 1977, "Life at low Reynolds number"): at bacterial
size water feels as thick as honey; with no inertia a swimmer that stops pushing halts within less than an atom's
width. Bacteria swim by rotating corkscrew-shaped flagella."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A52", kind="لو", title="لو بقيت قد البكتيريا ونزلت تعوم؟ 🦠", hook="لو بقيت قد البكتيريا؟",
          music=_m, credit=_c, lines=lines(
    ("E", "لو بقيت صغيرة زي البكتيريا… هعوم زي السمكة!"),
    ("P", "بالعكس… المَيَّة هتحسيها تقيلة زي العسل!"),
    ("P", "وأول ما تبطلي تعومي… هتقفي مكانِك في نَفْس اللحظة!"),
    ("E", "يعني مستحيل أتزحلق في المَيَّة؟"),
    ("P", "عشان كده البكتيريا بتلف ديلها زي البريمة… عشان تتحرك!"),
    ("E", "خلاص… أنا عايزة ديل بريمة زيها!"),
))
HEADER = "لو بقيت قد البكتيريا؟"
TAIL = 1.4
CAPTION = "لو صغرت لحجم البكتيريا ونزلت حمام السباحة… هتعوم إزاي؟ 🦠🏊\n#فى_سبيل_العلم #لو #بكتيريا #فيزيا"
PIN = "تفتكر البكتيريا بتعوم زي السمك؟ الإجابة في الآخر 🦠👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("هعوم زي السمكة!", "السمكة"),
         props=[P("1f9a0", w=0, x=820, y=500, size=240, anim="bob"), P("1f41f", w="السمكة", x=250, y=560, size=200, anim="fly")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f36f", w="العسل", x=540, y=720, size=300, anim="pop")],
         labels=[("زي العسل!", "العسل", 540, 380)], kick="العسل"),
    dict(shot="scene", bg="sky", who="P", props=[P("1f3ca", w="تعومي", x=380, y=720, size=250, anim="bob"),
         P("1f6d1", w="هتقفي", x=780, y=720, size=230, anim="pop")], labels=[("وقفة فورية!", "هتقفي", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("مفيش زحلقة؟!", "أتزحلق"),
         props=[P("1f4a7", w="المَيَّة", x=820, y=560, size=220, anim="drop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9a0", w="البكتيريا", x=380, y=720, size=250, anim="bob"),
         P("1f300", w="البريمة", x=780, y=720, size=240, anim="spin")], labels=[("ديل بريمة", "ديلها", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("ديل بريمة!", "بريمة"),
         props=[P("1f300", w="بريمة", x=820, y=560, size=220, anim="spin")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
