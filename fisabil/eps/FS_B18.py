# -*- coding: utf-8 -*-
"""FS-B18 — طقطقة الصوابع بتعمل خشونة؟ (Set B, myth-buster). Facts: the crack is a gas cavity forming in the
joint's synovial fluid (MRI study, Kawchuk 2015). Dr Donald Unger cracked the knuckles of his left hand only, for
~60 years, then compared hands: no arthritis in either (Ig Nobel Prize in Medicine 2009)."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B18", kind="ليه", title="طقطقة الصوابع بتعمل خشونة؟ دكتور جرّب ستين سنة 🤞",
          hook="طقطقة الصوابع بتعمل خشونة؟", music=_m, credit=_c, lines=lines(
    ("E", "طقطقت صوابعي… كده هيجيلي خشونة؟"),
    ("P", "الصوت ده فقاعة غاز… بتتكون في السايل اللي جوه المفصل."),
    ("E", "طب والخشونة؟"),
    ("P", "فيه دكتور طقطق صوابع إيد واحدة بس… ستين سنة."),
    ("P", "ولما قارن الإيدين ببعض… ملقاش أي فرق."),
    ("E", "ستين سنة طقطقة… عشان تجربة؟! ده نَفَس طويل!"),
))
HEADER = "طقطقة الصوابع بتعمل خشونة؟"
TAIL = 1.4
CAPTION = "طقطقة الصوابع بتعمل خشونة؟ دكتور جرّبها على إيد واحدة ستين سنة 🤞\n#فى_سبيل_العلم #خرافات #علوم #جسم_الإنسان"
PIN = "إنت بتطقطق صوابعك؟ 🤞👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", sticker=("خشونة؟", "خشونة"),
         props=[P("1f91e", w="صوابعي", x=820, y=540, size=220, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1fae7", w="فقاعة", x=560, y=660, size=320, anim="pulse")],
         labels=[("فقاعة غاز", "فقاعة", 540, 330)]),
    dict(shot="react", who="E", mood="hold", bg="burst2", sticker=("والخشونة؟", "والخشونة"),
         props=[P("270b", w=0, x=820, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f9d1_200d_2695_fe0f", w="دكتور", x=380, y=680, size=280, anim="bob"),
         P("270b", w="إيد", x=780, y=660, size=220, anim="shake")], number=("٦٠ سنة", "ستين", 540, 340, 120)),
    dict(shot="scene", bg="sky", who="P", props=[P("270b", w="الإيدين", x=380, y=660, size=240, anim="pop"),
         P("1f91a", w="الإيدين", x=740, y=660, size=240, anim="pop")], labels=[("مفيش فرق", "فرق", 540, 380)]),
    dict(shot="react", who="E", mood="shock", arms="up", bg="burst3", sticker=("نَفَس طويل!", "نَفَس"),
         props=[P("1f3c6", w="تجربة", x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
