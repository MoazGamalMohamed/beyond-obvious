# -*- coding: utf-8 -*-
"""FS-B07 — ليه الفشار بيفرقع؟ (Set B). Facts: each kernel holds ~14% water; heated to ~180 °C it turns to steam;
the hard hull holds until ~9 atm (135 psi), then bursts and the starch puffs into foam. Unpopped kernels ('old
maids') have cracked or leaky hulls (or too little water), so the steam escapes early."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B07", kind="ليه", title="ليه فيه حباية فشار مبتفرقعش أبدًا؟ 🍿",
          hook="ليه الفشار بيفرقع؟", music=_m, credit=_c, lines=lines(
    ("E", "يا خبر! الحلة بتفرقع!"),
    ("P", "كل حباية فشار… فيها مَيَّة محبوسة."),
    ("P", "لما تسخن تعمل بخار… والحباية مقفولة، فالضغط يوصل تسع مرات ضغط الجو."),
    ("P", "وبعدين… تفرقع، والنشا ينفش زي الإسفنج."),
    ("E", "طب والحباية اللي مبتفرقعش؟"),
    ("P", "فيها شرخ… البخار هرب منها بدري."),
    ("E", "يعني نفّست بدري… وارتاحت!"),   # Dec 13: «فضفضت» unheard by every listener in 16 takes
))
HEADER = "ليه الفشار بيفرقع؟"
TAIL = 1.4
CAPTION = "ليه فيه حباية فشار مبتفرقعش مهما سخنت؟ 🍿\n#فى_سبيل_العلم #هل_تعلم #علوم #مطبخ"
PIN = "تاكل الحباية اللي مفرقعتش ولا ترميها؟ 🍿😂"
BEATS = [
    dict(shot="hook", who="E", mood="panic", sticker=("بتفرقع!", "بتفرقع"),
         props=[P("1f4a5", w="بتفرقع", x=280, y=520, size=220, anim="pop"),
                P("1f37f", w=0, x=800, y=560, size=240, anim="shake")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f33d", w="حباية", x=420, y=680, size=300, anim="pulse"),
         P("1f4a7", w="مية", x=740, y=640, size=160, anim="pop")], arrow=("محبوسة", 720, 620, 900, 900)),
    dict(shot="scene", bg="sky", who="P", props=[P("1f525", w="تسخن", x=540, y=900, size=220, anim="pulse"),
         P("2668_fe0f", w="بخار", x=540, y=640, size=260, anim="bob")], number=("٩ مرات", "تسع", 540, 360, 120)),
    dict(shot="scene", bg="burst", who="P", props=[P("1f4a5", w="تفرقع", x=540, y=640, size=380, anim="pop"),
         P("1f37f", w="والنشا", x=770, y=840, size=240, anim="grow"),
         P("1f9fd", w="الإسفنج", x=300, y=840, size=180, anim="pop")], confetti="تفرقع"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("مبتفرقعش!", "مبتفرقعش"),
         props=[P("1f33d", w="مبتفرقعش", x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f33d", w=0, x=480, y=680, size=300, anim="shake"),
         P("1f4a8", w="البخار", x=780, y=560, size=200, anim="fly")], labels=[("فيها شرخ", "شرخ", 480, 400)]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("نفّست بدري!", "نفّست"),
         props=[P("1f37f", w=0, x=820, y=560, size=200, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
