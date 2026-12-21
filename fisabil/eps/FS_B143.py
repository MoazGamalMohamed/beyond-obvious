# -*- coding: utf-8 -*-
"""FS-B143 — ليه رجلك بتنمّل لو قعدت عليها؟ 🦵 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-B143", kind="ليه", title="ليه رجلك بتنمّل لو قعدت عليها؟ 🦵", hook="ليه رجلك بتنمّل لو قعدت عليها؟",
          music=_m, credit=_c, lines=lines(
    ("E", "قعدت على رجلي شويّة… قامت منمّلة! ليه؟"),
    ("P", "قعدتك ضغطت على أعصاب بتوصّل رسايل لرجلك."),
    ("P", "الرسايل اتقفلت شويّة… فحسّيتي بوخز غريب في رجلك."),
    ("E", "يعني رجلي مش نايمة… لكن الخطّ اتقطع؟"),
    ("P", "بالظبط… حرّكيها شويّة… والإحساس هيرجع بسرعة."),
    ("E", "يبقى رجلي… فصلت الخطّ وهي زعلانة!"),
))
HEADER = "ليه رجلك بتنمّل لو قعدت عليها؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه رجلك بتنمّل لو قعدت عليها؟ 🦵\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه رجلك بتنمّل لو قعدت عليها؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("قعدت على رجلي", "قعدت"), props=[P("1f9b5", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9b5", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9b6", w="رجلك", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("لكن الخطّ اتقطع", "يعني"), props=[P("1f9b5", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f9b5", w=0, x=540, y=720, size=250, anim="bob")], labels=[("والإحساس هيرجع بسرعة", "والإحساس", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الخطّ وهي زعلانة", "يبقى"), confetti="يبقى", props=[P("1f9b5", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
