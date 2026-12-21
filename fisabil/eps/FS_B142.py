# -*- coding: utf-8 -*-
"""FS-B142 — ليه القطة بتخرخر وهي مبسوطة؟ 🐱 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B142", kind="ليه", title="ليه القطة بتخرخر وهي مبسوطة؟ 🐱", hook="ليه القطة بتخرخر وهي مبسوطة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "القطة بتعمل صوت خرخرة وهي في حضني! ليه؟"),
    ("P", "القطة بتهزّ عضلات في زورها بسرعة فيطلع الصوت."),
    ("P", "بتعمله وهي مبسوطة… وأحيانًا وهي تعبانة عشان تهدّي نَفْسها."),
    ("E", "يعني الخرخرة دي بتريّحها؟"),
    ("P", "بالظبط… فيه ناس بتقول الاهتزاز ده بيساعد جسمها كمان."),
    ("E", "يبقى القطة… بتعالج نَفْسها بالموسيقى!"),
))
HEADER = "ليه القطة بتخرخر وهي مبسوطة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه القطة بتخرخر وهي مبسوطة؟ 🐱\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه القطة بتخرخر وهي مبسوطة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("القطة بتعمل صوت", "القطة"), props=[P("1f431", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f408", w="القطة", x=380, y=720, size=230, anim="bob"), P("1f50a", w="الصوت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f431", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الخرخرة دي بتريّحها", "يعني"), props=[P("1f431", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="ناس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بتعالج نَفْسها بالموسيقى", "يبقى"), confetti="يبقى", props=[P("1f408", w="القطة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
