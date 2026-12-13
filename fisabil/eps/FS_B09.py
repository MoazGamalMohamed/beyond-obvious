# -*- coding: utf-8 -*-
"""FS-B09 — ليه وشك بيحمر لما تتكسف؟ (Set B). Facts: embarrassment releases adrenaline; most veins narrow under
adrenaline, but facial veins widen, so more blood flows near the skin of the face -> blush. Darwin called blushing
'the most peculiar and the most human of all expressions': no other animal is known to blush."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B09", kind="ليه", title="ليه وشك بيحمر لما تتكسف؟ 😳",
          hook="ليه وشك بيحمر؟", music=_m, credit=_c, lines=lines(
    ("E", "ليه وشي بيحمر كده… لما حد يمدحني؟"),
    ("P", "ده الأدرينالين… بيخلّي دمك يجري في وشك."),
    ("E", "طب اشمعنا وشي؟!"),   # Dec 13: final ى read as ي by the letter check; Egyptian spelling with ا
    ("P", "الأدرينالين بيفتح سكة الدم في وشك… وفي باقي جسمك العكس."),
    ("P", "والغريبة إن الإنسان هو الكائن الوحيد اللي بيحمر من الكسوف."),
    ("E", "القطة اللي كسرت الكوباية… مش مكسوفة خالص؟!"),
))
HEADER = "ليه وشك بيحمر؟"
TAIL = 1.4
CAPTION = "ليه وشك بيحمر لما تتكسف… وليه الوش بالذات؟ 😳\n#فى_سبيل_العلم #هل_تعلم #علوم #جسم_الإنسان"
PIN = "آخر مرة وشك احمر كانت إمتى؟ 😳👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", sticker=("وشي احمر!", "وشي", 540, 560), char={"blush": 1.0},
         props=[P("1f633", w="بيحمر", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f633", w="وشك", x=420, y=680, size=300, anim="pulse"),
         P("2764_fe0f", w="دمك", x=780, y=640, size=200, anim="pulse")], labels=[("أدرينالين", "الأدرينالين", 540, 360)]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("اشمعنا وشي؟", "اشمعنا"),
         props=[P("1f914", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f633", w="وشك", x=360, y=660, size=260, anim="pulse"),
         P("1f9cd", w="باقي", x=760, y=700, size=260, anim="pop")],
         labels=[("بيفتح", "بيفتح", 360, 400), ("العكس!", "العكس", 760, 400)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9d1", w="الإنسان", x=540, y=680, size=320, anim="pop")],
         labels=[("الوحيد!", "الوحيد", 540, 360)]),
    dict(shot="react", who="E", mood="angry", arms="hips", bg="burst3", sticker=("مش مكسوفة!", "مكسوفة"),
         props=[P("1f63c", w="القطة", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
