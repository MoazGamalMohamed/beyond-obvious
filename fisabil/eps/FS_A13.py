# -*- coding: utf-8 -*-
"""FS-A13 — لو بقيت قد النملة؟ (Set A). Facts: air drag grows with area (size^2) but weight with volume (size^3),
so tiny animals have a very low terminal velocity (an ant: a few km/h) and walk away from any fall (Haldane,
'On Being the Right Size')."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-A13", kind="لو", title="لو بقيت قد النملة ووقعت من الدور العاشر… هتتعور؟ 🐜",
          hook="لو بقيت قد النملة؟", music=_m, credit=_c, lines=lines(
    ("E", "لو صغرت لحد ما أبقى قد النملة… ووقعت من الدور العاشر؟"),
    ("P", "هتنزل على الأرض… وتقوم تمشي عادي."),
    ("E", "إزاي؟! ده الدور العاشر!"),
    ("P", "الهوا بيزق الحاجات الصغيرة قوي… فبتنزل بالراحة زي الريشة."),
    ("P", "عشان كده النمل مبيتعورش مهما وقع من فوق."),
    ("E", "يعني النملة بتنزل من الدور العاشر عادي… وأنا بتعب من السلم؟!"),
))
HEADER = "لو بقيت قد النملة؟"
TAIL = 1.4
CAPTION = "نملة وقعت من الدور العاشر… تفتكر حصلها إيه؟ 🐜\n#فى_سبيل_العلم #لو #علوم #فيزياء"
PIN = "لو صغرت قد النملة يوم واحد… هتعمل إيه؟ 🐜👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("الدور العاشر!", "العاشر"),
         props=[P("1f41c", w="النملة", x=280, y=600, size=200, anim="shake"),
                P("1f3e2", w="ووقعت", x=820, y=560, size=260, anim="pop")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f3e2", w=0, x=760, y=640, size=420, anim="pop"),
         P("1f41c", w="هتنزل", x=420, y=640, size=140, anim="drop")], kick="عادي"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("العاشر!", "العاشر"),
         props=[P("1f3e2", w=0, x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f4a8", w="الهوا", x=360, y=760, size=220, anim="fly"),
         P("1fab6", w="الريشة", x=760, y=600, size=240, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41c", w="النمل", x=540, y=700, size=300, anim="bob")],
         labels=[("مبيتعورش", "مبيتعورش", 540, 380)]),
    dict(shot="react", who="E", mood="cry", bg="burst3", sticker=("بتعب من السلم!", "السلم"),
         props=[P("1f41c", w=0, x=820, y=560, size=180, anim="bob")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
