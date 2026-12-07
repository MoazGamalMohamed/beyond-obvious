# -*- coding: utf-8 -*-
"""FS-A42 — إيه أبعد حاجة الإنسان بعتها؟ (Set A; Jan 17). Facts (NASA/JPL): Voyager 1, launched 5 Sep 1977, crossed one
light-day from Earth on 18 Nov 2026, so a command now takes about a day to reach it; it moves ~17 km/s and carries
the Golden Record (sounds, music and greetings from Earth)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A42", kind="لو", title="إيه أبعد حاجة الإنسان بعتها؟ 🛰️", hook="أبعد حاجة بعتناها؟",
          music=_m, credit=_c, lines=lines(
    ("E", "إيه أبعد حاجة الإنسان بعتها في الفضا؟"),
    ("P", "مركبة صغيرة طلعت من حوالي خمسين سنة… ولسه بتبعد كل يوم!"),
    ("P", "بقت بعيدة أوي… أي رسالة نبعتها النهارده، مش هتستلمها غير بكرة!"),
    ("E", "يوم كامل؟! أنا بزهق لو الرد اتأخر شوية!"),
    ("P", "ومعاها أسطوانة دهب… فيها أصوات وأغاني من الأرض!"),
    ("E", "يعني الفضائيين هيسمعوا أغانينا؟ دي فضيحة!"),
))
HEADER = "أبعد حاجة بعتناها؟"
TAIL = 1.4
CAPTION = "أبعد حاجة بعتناها في الكون… أي رسالة ليها بتاخد يوم كامل عشان توصل 🛰️\n#فى_سبيل_العلم #فضاء #ناسا #فوياجر"
PIN = "لو هتبعت رسالة للفضائيين… هتقولهم إيه؟ 👽👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="point", sticker=("أبعد حاجة؟", "أبعد"),
         props=[P("1f6f0_fe0f", w=0, x=820, y=500, size=250, anim="bob"), P("1f30c", w="الفضا", x=250, y=560, size=210, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f6f0_fe0f", w="مركبة", x=540, y=720, size=300, anim="bob")],
         number=("١٩٧٧", "خمسين", 540, 380, 150)),
    dict(shot="scene", bg="space", who="P", props=[P("1f4e8", w="رسالة", x=360, y=720, size=230, anim="fly"),
         P("1f4c5", w="بكرة", x=780, y=720, size=240, anim="pop")], labels=[("يوم كامل!", "بكرة", 540, 380)], kick="بكرة"),
    dict(shot="react", who="E", mood="angry", bg="burst2", sticker=("يوم كامل؟!", "كامل"),
         props=[P("1f629", w="بزهق", x=820, y=560, size=220, anim="shake"), P("1f4f1", w="الرد", x=250, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f4c0", w="أسطوانة", x=380, y=720, size=280, anim="spin"),
         P("1f3b5", w="وأغاني", x=780, y=700, size=220, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("فضيحة!", "فضيحة"),
         props=[P("1f47d", w="الفضائيين", x=820, y=560, size=230, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
