# -*- coding: utf-8 -*-
"""FS-A29 — كل الدهب اللي اتطلع في التاريخ حجمه قد إيه؟ (Set A; Jan 4). Facts (World Gold Council): ~216,000 t of gold
mined in all history (end-2023); gold density 19.3 t/m^3 -> ~11,200 m^3, a cube ~22 m on a side (a ~7-floor
building). Shared over ~8.1 billion people: ~27 g each."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A29", kind="لو", title="كل الدهب اللي اتطلع في التاريخ… حجمه قد إيه؟ 🥇", hook="كل دهب الدنيا؟",
          music=_m, credit=_c, lines=lines(
    ("E", "كل الدهب اللي في الدنيا… أكيد يملا مصر كلها!"),
    ("P", "كل الدهب اللي طلّعناه من الأرض… يتحط في مكعب واحد."),
    ("P", "طوله اتنين وعشرين متر بس… زي عمارة سبع أدوار."),
    ("E", "بس؟! ده كل الدهب من أيام الفراعنة؟"),
    ("P", "ولو اتقسم علينا كلنا… كل واحد ياخد سبعة وعشرين جرام."),
    ("E", "طب نصيبي فين؟ أنا عايزاه النهارده!"),
))
HEADER = "كل دهب الدنيا؟"
TAIL = 1.4
CAPTION = "كل الدهب اللي البشر طلّعوه من أيام الفراعنة لحد النهارده… حجمه قد إيه؟ 🥇\n#فى_سبيل_العلم #دهب #تاريخ #أرقام"
PIN = "لو نصيبك من دهب الدنيا جالك النهارده… هتعمل بيه إيه؟ 💍👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="cheer", sticker=("كل الدهب!", "الدهب"),
         props=[P("1f947", w=0, x=820, y=520, size=250, anim="pulse"), P("1fa99", w="مصر", x=250, y=560, size=200, anim="spin")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ca", w="مكعب", x=540, y=720, size=380, anim="grow")],
         labels=[("مكعب دهب واحد", "مكعب", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9ca", w=0, x=360, y=760, size=300, anim="pop"),
         P("1f3e2", w="عمارة", x=780, y=740, size=320, anim="pop")], number=("٢٢ متر", "اتنين", 540, 380, 130)),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("بس؟!", "بس"),
         props=[P("1f3fa", w="الفراعنة", x=820, y=560, size=220, anim="bob")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f465", w="علينا", x=330, y=720, size=280, anim="pop"),
         P("1fa99", w="ياخد", x=780, y=720, size=220, anim="spin")], number=("٢٧ جرام", "سبعة", 540, 400, 130), kick="جرام"),
    dict(shot="react", who="E", mood="smug", arms="hips", bg="burst3", sticker=("نصيبي فين؟", "نصيبي"),
         props=[P("1f911", w="عايزاه", x=820, y=560, size=220, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
