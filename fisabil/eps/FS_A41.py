# -*- coding: utf-8 -*-
"""FS-A41 — لو وقعت في رمال متحركة؟ (Set A; Jan 16). Facts (Bonn et al. 2005, Nature 437:1-2): quicksand is about twice as
dense as the human body, so a person floats and sinks at most to about the waist; pulling a foot out fast (1 cm/s)
needs a force comparable to lifting a medium-sized car; slow wiggling lets water back in and frees you."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A41", kind="لو", title="لو وقعت في رمال متحركة… هتغرق؟ 🏜️", hook="لو وقعت في رمال متحركة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "إلحقني! أنا في رمال متحركة… هغرق!"),
    ("P", "متخافيش… جسمِك أخف من الرمل ده، فهتعومي زي الكورة!"),
    ("P", "بالكتير الرمل هيغطي نص جسمِك… مش أكتر!"),
    ("E", "طب يبقى أشد رجلي وأطلع بسرعة!"),
    ("P", "اسحبي رجلِك بالراحة… لو شديتي مرة واحدة، الرمل هيبقى تقيل زي عربية!"),
    ("E", "خلاص… أنا قاعدة هنا، هاتولي مخدة!"),
))
HEADER = "لو وقعت في رمال متحركة؟"
TAIL = 1.4
CAPTION = "رمال متحركة سحبتك… هتغرق فعلًا زي الأفلام؟ 🏜️\n#فى_سبيل_العلم #لو #أفلام #صحرا"
PIN = "كنت فاكر الرمال المتحركة بتبلع الناس؟ 🎬👇"
BEATS = [
    dict(shot="hook", who="E", mood="panic", arms="up", sticker=("هغرق!", "هغرق"),
         props=[P("1f3dc_fe0f", w=0, x=820, y=500, size=250, anim="shake"), P("1f631", w="رمال", x=250, y=560, size=200, anim="pulse")]),
    dict(shot="scene", bg="desert", who="P", props=[P("1f3ca", w="فهتعومي", x=380, y=720, size=260, anim="bob"),
         P("26bd", w="الكورة", x=780, y=720, size=220, anim="bob")], labels=[("أخف من الرمل!", "أخف", 540, 380)]),
    dict(shot="scene", bg="desert", who="P", props=[P("1f9cd", w="نص", x=540, y=740, size=320, anim="bob")],
         labels=[("نص الجسم بس!", "نص", 540, 380)]),
    dict(shot="react", who="E", mood="smug", arms="point", bg="burst2", sticker=("هطلع بسرعة!", "بسرعة"),
         props=[P("1f3c3", w="وأطلع", x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f9b6", w="رجلِك", x=360, y=740, size=220, anim="pop"),
         P("1f697", w="عربية", x=780, y=720, size=280, anim="grow")], labels=[("بالراحة!", "بالراحة", 540, 380)], kick="عربية"),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("هاتولي مخدة!", "مخدة"),
         props=[P("1f6cc", w="مخدة", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
