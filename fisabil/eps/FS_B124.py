# -*- coding: utf-8 -*-
"""FS-B124 — ليه الشارع بيبان مبلول في الحرّ؟ 🛣️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B124", kind="ليه", title="ليه الشارع بيبان مبلول في الحرّ؟ 🛣️", hook="ليه الشارع بيبان مبلول في الحرّ؟",
          music=_m, credit=_c, lines=lines(
    ("E", "في الحرّ الشارع يبان قدّامي مبلول… وأقرّب يبقى ناشف! ليه؟"),
    ("P", "الهوا السخن جنب الأرض بيلوي النور شويّة."),
    ("P", "فنور السما بينعكس… وعينك تفتكره مَيَّة على الأرض."),
    ("E", "يعني المَيَّة دي وهم؟"),
    ("P", "بالظبط… سراب… نور اتلوى وخدع عينك."),
    ("E", "يبقى الشارع… بيلعب معايا الاستغمّاية!"),
))
HEADER = "ليه الشارع بيبان مبلول في الحرّ؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الشارع بيبان مبلول في الحرّ؟ 🛣️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الشارع بيبان مبلول في الحرّ؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("في الحرّ الشارع", "في"), props=[P("1f6e3_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f525", w="السخن", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", kick="مية", number=("مَيَّة", "مية", 830, 470, 96), props=[P("1f441_fe0f", w="وعينك", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="مية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("المَيَّة دي وهم", "يعني"), props=[P("1f4a7", w="المية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f441_fe0f", w="عينك", x=380, y=720, size=230, anim="bob"), P("1f4a1", w="نور", x=720, y=740, size=210, anim="bob")], labels=[("نور اتلوى وخدع عينك", "نور", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيلعب معايا الاستغمّاية", "يبقى"), confetti="يبقى", props=[P("1f6e3_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
