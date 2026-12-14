# -*- coding: utf-8 -*-
"""FS-B92 — ليه النعناع بيبرّد بقك؟ 🌿 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B92", kind="ليه", title="ليه النعناع بيبرّد بقك؟ 🌿", hook="ليه النعناع بيبرّد بقك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "النعناع مش ساقع… ليه بقي بيبرد؟"),
    ("P", "النعناع فيه مادة اسمها المنتول… بتلمس حساسات البرد في بقِّك."),
    ("P", "الحساسات دي بتقول للمخ ساقع… مع إن الحرارة ماتغيّرتش."),
    ("E", "يعني النعناع بيضحك على مخي؟"),
    ("P", "بالظبط… وعشان كده لما تشربي بعده تحسيه تلج."),
    ("E", "يعني النعناع ده نصاب لطيف!"),
))
HEADER = "ليه النعناع بيبرّد بقك؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه النعناع بيبرّد بقك؟ 🌿\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه النعناع بيبرّد بقك؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("النعناع مش ساقع", "النعناع"), props=[P("1f33f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f33f", w="النعناع", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9e0", w="للمخ", x=380, y=720, size=230, anim="bob"), P("1f321_fe0f", w="الحرارة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيضحك على مخي", "يعني"), props=[P("1f33f", w="النعناع", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2744_fe0f", w="تلج", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ده نصاب لطيف", "يعني"), confetti="يعني", props=[P("1f33f", w="النعناع", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
