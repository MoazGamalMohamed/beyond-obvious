# -*- coding: utf-8 -*-
"""FS-B134 — ليه بتشوف نفَسك في البرد؟ 💨 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B134", kind="ليه", title="ليه بتشوف نفَسك في البرد؟ 💨", hook="ليه بتشوف نفَسك في البرد؟",
          music=_m, credit=_c, lines=lines(
    ("E", "في البرد بيطلع من بقّي شبه الدخان! إيه الحكاية؟"),
    ("P", "نفَسك طالع دافي ومليان بخار مَيَّة متخبّي."),
    ("P", "أول ما يقابل الهوا البارد… البخار بيتحوّل نقط صغيّرة."),
    ("E", "يعني ده مش دخان… ده مَيَّة؟"),
    ("P", "بالظبط… سحابة صغيّرة بتتكوّن قدّام بقّك."),
    ("E", "يبقى أنا في الشتا… بعمل سحاب بنَفْسي!"),
))
HEADER = "ليه بتشوف نفَسك في البرد؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بتشوف نفَسك في البرد؟ 💨\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بتشوف نفَسك في البرد؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("في البرد بيطلع", "في"), props=[P("1f4a8", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="مية", number=("مَيَّة", "مية", 830, 470, 96), props=[P("1f4a8", w="بخار", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="مية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")], labels=[("البخار بيتحوّل نقط صغيّرة", "البخار", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ده مَيَّة", "يعني"), props=[P("1f32b_fe0f", w="دخان", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2601_fe0f", w="سحابة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بعمل سحاب بنَفْسي", "يبقى"), confetti="يبقى", props=[P("2601_fe0f", w="سحاب", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
