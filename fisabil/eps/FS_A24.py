# -*- coding: utf-8 -*-
"""FS-A24 — لو جسمك اتحول لطاقة؟ (Set A). Facts: E = mc^2: 70 kg x (3e8 m/s)^2 = 6.3e18 J = ~1,750 TWh. Egypt
generates ~200-215 TWh of electricity a year -> a person's mass-energy would cover it for ~8 years. Because c is
huge (and squared), a little mass holds enormous energy."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A24", kind="لو", title="جسمك فيه طاقة تنوّر مصر كلها… كام سنة؟ ⚡",
          hook="لو جسمك اتحول لطاقة؟", music=_m, credit=_c, lines=lines(
    ("E", "لو جسمي كله اتحول لطاقة… هعمل إيه؟"),
    ("P", "هتنوّر مصر كلها… حوالي تمن سنين."),
    ("E", "أنا؟! تمن سنين؟!"),
    ("P", "أيوه ممكن… ومعادلة أينشتاين بتفسر ده!"),   # Dec 14 sense check: "this equation" pointed at nothing spoken
    ("P", "عشان المادة فيها طاقة كبيرة أوي… حتة صغيرة تنوّر بلد!"),
    ("E", "يعني فاتورة الكهربا في بيتنا… كان ممكن تبقى عليّا!"),
))
HEADER = "لو جسمك اتحول لطاقة؟"
TAIL = 1.4
CAPTION = "لو جسمك كله اتحول لطاقة… هيكفي ينوّر مصر كام سنة؟ ⚡\n#فى_سبيل_العلم #لو #فيزياء #أينشتاين"
PIN = "خمّن قبل الآخر: كام سنة؟ ⚡👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("طاقة!", "لطاقة"),
         props=[P("26a1", w="لطاقة", x=820, y=520, size=240, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f3d9_fe0f", w="مصر", x=560, y=720, size=420, anim="pop"),
         P("1f4a1", w="هتنوّر", x=820, y=440, size=200, anim="pulse")], number=("٨ سنين", "تمن", 540, 330, 120)),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst2", sticker=("أنا؟!", "أنا"),
         props=[P("1f4a1", w=0, x=820, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f9d1_200d_1f52c", w=0, x=420, y=700, size=280, anim="bob"),
         P("26a1", w="ممكن", x=800, y=640, size=220, anim="pulse")], number=("E = mc²", "ومعادلة", 560, 360, 120)),
    dict(shot="scene", bg="space", who="P", props=[P("1f4a1", w="طاقة", x=360, y=640, size=220, anim="pulse"),
         P("1f3d9_fe0f", w="بلد", x=760, y=660, size=300, anim="pop")], kick="كبيرة"),
    dict(shot="react", who="E", mood="smug", arms="hips", bg="burst3", sticker=("عليّا!", "عليّا"),
         props=[P("1f9fe", w="فاتورة", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
