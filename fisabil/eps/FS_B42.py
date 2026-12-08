# -*- coding: utf-8 -*-
"""FS-B42 — ليه الأسبوع سبع أيام؟ (Set B; Jan 17). Facts: Babylonian sky-watchers followed seven "wandering" lights seen with the
naked eye (Sun, Moon, Mercury, Venus, Mars, Jupiter, Saturn) and gave a day to each; the Moon also changes phase about
every 7.4 days. English Sunday, Monday and Saturday still carry the names."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B42", kind="ليه", title="ليه الأسبوع سبع أيام بالذات؟ 📅", hook="ليه سبع أيام؟",
          music=_m, credit=_c, lines=lines(
    ("E", "ليه الأسبوع سبع أيام بالذات؟ مش عشرة؟"),
    ("P", "الفلكيين زمان كانوا شايفين سبع حاجات بتتحرك في السما."),
    ("P", "يعني القمر والشمس وخمس كواكب… فكل واحد خد يوم!"),
    ("E", "يعني كل يوم ليه كوكب؟!"),
    ("P", "وكمان كل أسبوع تقريبًا… القمر بيغير شكله!"),
    ("E", "يعني لو كانوا شافوا كوكب كمان… كان عندنا يوم أجازة زيادة؟!"),
))
HEADER = "ليه سبع أيام؟"
TAIL = 1.4
CAPTION = "ليه الأسبوع سبع أيام مش عشرة؟ السر في السما من آلاف السنين 📅✨\n#فى_سبيل_العلم #ليه #تاريخ #فلك"
PIN = "لو الأسبوع بقى تمن أيام… اليوم الزيادة يبقى أجازة ولا شغل؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="hips", sticker=("ليه سبعة؟", "سبع"),
         props=[P("1f4c5", w=0, x=820, y=500, size=240, anim="pop"), P("1f51f", w="عشرة", x=250, y=560, size=200, anim="pop")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f52d", w="الفلكيين", x=380, y=720, size=260, anim="bob"),
         P("2728", w="بتتحرك", x=780, y=700, size=220, anim="pulse")], number=("٧", "سبع", 540, 380, 180)),
    dict(shot="scene", bg="space", who="P", props=[P("2600_fe0f", w="والشمس", x=300, y=700, size=200, anim="pulse"),
         P("1f319", w="القمر", x=540, y=700, size=200, anim="pop"), P("1fa90", w="كواكب", x=780, y=700, size=200, anim="spin")],
         labels=[("٢ + ٥ = ٧", "كواكب", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst2", sticker=("كل يوم وكوكبه!", "كوكب"),
         props=[P("1fa90", w="كوكب", x=820, y=560, size=220, anim="spin")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f313", w="القمر", x=540, y=720, size=300, anim="spin")],
         labels=[("كل أسبوع شكل", "شكله", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", sticker=("أجازة زيادة!", "أجازة"),
         props=[P("1f3d6_fe0f", w="أجازة", x=820, y=560, size=220, anim="pop")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
