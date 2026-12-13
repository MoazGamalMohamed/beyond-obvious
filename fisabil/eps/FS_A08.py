# -*- coding: utf-8 -*-
"""FS-A08 — لو كل البشر نطّوا مع بعض؟ (Set A). Facts: ~8 billion people ≈ 5e11 kg vs Earth 6e24 kg (1e13 times
heavier) -> Earth recoils far less than an atom's width and comes straight back when everyone lands. The real
problem is logistics: 8 billion people in one spot can't get home."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A08", kind="لو", title="لو كل البشر نطّوا في نَفْس اللحظة… الأرض هتتحرك؟ 🌍",
          hook="لو كل البشر نطّوا مع بعض؟", music=_m, credit=_c, lines=lines(
    ("E", "لو كل البشر اتلمّوا في حتة واحدة… ونطّوا مع بعض؟"),
    ("E", "الأرض هتتزحزح من مكانها!"),
    ("P", "هتتحرك… أقل من عرض ذرة واحدة."),
    ("E", "بس؟! ده إحنا كتير أوي!"),
    ("P", "الأرض أتقل من البشر كلهم بكتير أوي… بس المصيبة بعد النطة."),   # Dec 13: «مننا» came out «منه» (from him) in 13 takes
    ("P", "تمانية مليار واحد في حتة واحدة… هيروّحوا إزاي؟"),
    ("E", "يعني هنموت كلنا من الزحمة؟!"),
))
HEADER = "لو كل البشر نطّوا مع بعض؟"
TAIL = 1.4
CAPTION = "لو تمانية مليار إنسان نطّوا في نَفْس اللحظة… الأرض هتتحرك؟ 🌍\n#فى_سبيل_العلم #لو #علوم #فيزياء"
PIN = "تفتكر الأرض هتتحرك قد إيه؟ اكتب تخمينك 👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("نطّوا!", "ونطّوا"),
         props=[P("1f9d1_200d_1f91d_200d_1f9d1", w="اتلمّوا", x=280, y=560, size=240, anim="bob"),
                P("1f30d", w=0, x=800, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="space", who="E", props=[P("1f30d", w=0, x=540, y=700, size=480, anim="shake")],
         kick="هتتزحزح"),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=540, y=720, size=440, anim="spin"),
         P("269b_fe0f", w="ذرة", x=820, y=420, size=200, anim="pulse")], labels=[("أقل من ذرة", "أقل", 540, 330)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", number=("٨ مليار", "كتير", 540, 470, 120),
         props=[P("1f46a", w=0, x=820, y=640, size=200, anim="bob")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w=0, x=400, y=720, size=420, anim="spin"),
         P("1f9cd", w="البشر", x=830, y=780, size=110, anim="bob")], sticker=("المصيبة!", "المصيبة", 760, 460)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f697", w="هيروّحوا", x=320, y=700, size=220, anim="shake"),
         P("1f6a6", w="هيروّحوا", x=760, y=640, size=220, anim="pulse"),
         P("1f9d1_200d_1f91d_200d_1f9d1", w="تمانية", x=540, y=900, size=260, anim="bob")],
         number=("٨ مليار", "تمانية", 540, 360, 110)),
    dict(shot="react", who="E", mood="panic", bg="burst3", sticker=("هنموت؟!", "هنموت"),
         props=[P("1f6a7", w="الزحمة", x=820, y=560, size=220, anim="shake")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
