# -*- coding: utf-8 -*-
"""FS-B98 — ليه التوست بيقع على وش المربى؟ 🍞 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B98", kind="ليه", title="ليه التوست بيقع على وش المربى؟ 🍞", hook="ليه التوست بيقع على وش المربى؟",
          music=_m, credit=_c, lines=lines(
    ("E", "كل ما التوست يقع… يقع على المربى!"),
    ("P", "ده مش نحس! التوست بيبتدي يلف وهو بيقع من على الترابيزة."),
    ("P", "والترابيزة واطية… فيلحق يلف نص لفة بس قبل ما يوصل الأرض."),
    ("E", "يعني الوش اللي فوق يبقى تحت؟"),
    ("P", "بالظبط… ولو الترابيزة كانت أعلى بكتير، كان لف لفة كاملة."),
    ("E", "يبقى أفطر فوق الدولاب!"),
))
HEADER = "ليه التوست بيقع على وش المربى؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه التوست بيقع على وش المربى؟ 🍞\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه التوست بيقع على وش المربى؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("كل ما التوست", "كل"), props=[P("1f35e", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f35e", w="التوست", x=540, y=720, size=250, anim="spin")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="spin")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("فوق يبقى تحت", "يعني"), props=[P("1f35e", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f35e", w=0, x=540, y=720, size=250, anim="bob")], labels=[("كان لف لفة كاملة", "كان", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("أفطر فوق الدولاب", "يبقى"), confetti="يبقى", props=[P("1f35e", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
