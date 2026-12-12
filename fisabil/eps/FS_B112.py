# -*- coding: utf-8 -*-
"""FS-B112 — ليه القطة بتخرخر؟ 🐈 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B112", kind="ليه", title="ليه القطة بتخرخر؟ 🐈", hook="ليه القطة بتخرخر؟",
          music=_m, credit=_c, lines=lines(
    ("E", "القطة بتعمل صوت موتور وهي على رجلي… ده إيه؟"),
    ("P", "ده اسمه الخرخرة… بيطلع من عضلات في الزور بتتهز بسرعة."),
    ("P", "غالبًا معناه إنها مرتاحة ومبسوطة."),
    ("E", "غالبًا؟ يعني فيه معنى تاني؟"),
    ("P", "أحيانًا بتخرخر وهي تعبانة أو خايفة… يمكن عشان تهدّي نفسها."),
    ("E", "يعني الخرخرة دي مسكّن ومهدّي في نَفْس الوقت!"),
))
HEADER = "ليه القطة بتخرخر؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه القطة بتخرخر؟ 🐈\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه القطة بتخرخر؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("القطة بتعمل صوت", "القطة"), props=[P("1f408", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f408", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f408", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("فيه معنى تاني", "غالبًا؟"), props=[P("1f408", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f408", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("نَفْس الوقت", "يعني"), confetti="يعني", props=[P("1f4a8", w="نفس", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
