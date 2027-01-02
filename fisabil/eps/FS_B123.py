# -*- coding: utf-8 -*-
"""FS-B123 — ليه الأكل الحرّاق بيولّع في بقّك؟ 🌶️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B123", kind="ليه", title="ليه الأكل الحرّاق بيولّع في بقّك؟ 🌶️", hook="ليه الأكل الحرّاق بيولّع في بقّك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الشطّة بتحرق بقّي… بس هي مش نار! ليه؟"),
    ("P", "الفلفل الحرّاق جوّاه مادة بتخدع جسمك."),
    ("P", "بتضغط على نَفْس الحسّاس اللي بيحسّ بالنار."),
    ("E", "يعني مخّي فاكر إن فيه حريقة؟"),
    ("P", "بالظبط… مفيش حرق حقيقي… لكن الإحساس واحد."),
    ("E", "يبقى الشطّة… بتمثّل مسرحية في بقّي!"),
))
HEADER = "ليه الأكل الحرّاق بيولّع في بقّك؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الأكل الحرّاق بيولّع في بقّك؟ 🌶️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الأكل الحرّاق بيولّع في بقّك؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الشطّة بتحرق بقّي", "الشطّة"), props=[P("1f336_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f336_fe0f", w="الفلفل", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f525", w="بالنار", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="نفس", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("إن فيه حريقة", "يعني"), props=[P("1f336_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f336_fe0f", w=0, x=540, y=720, size=250, anim="bob")], labels=[("لكن الإحساس واحد", "لكن", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مسرحية في بقّي", "يبقى"), confetti="يبقى", props=[P("1f336_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
