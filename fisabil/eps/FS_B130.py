# -*- coding: utf-8 -*-
"""FS-B130 — ليه القطة دايمًا بتقع على رجلها؟ 🐈 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B130", kind="ليه", title="ليه القطة دايمًا بتقع على رجلها؟ 🐈", hook="ليه القطة دايمًا بتقع على رجلها؟",
          music=_m, credit=_c, lines=lines(
    ("E", "القطة تقع من فوق وتنزل واقفة! إزاي؟"),
    ("P", "القطة جواها حسّاس بيحسّ بالاتجاه وهي بتقع."),
    ("P", "فبتلوي جسمها في الهوا بسرعة وتظبط رجلها لتحت."),
    ("E", "يعني بتعدّل نَفْسها وهي طايرة؟"),
    ("P", "بالظبط… ودي موهبة طبيعية… مش بتتعلّمها."),
    ("E", "يبقى القطة… بهلوانة من غير تدريب!"),
))
HEADER = "ليه القطة دايمًا بتقع على رجلها؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه القطة دايمًا بتقع على رجلها؟ 🐈\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه القطة دايمًا بتقع على رجلها؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("القطة تقع من", "القطة"), props=[P("1f408", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f408", w="القطة", x=540, y=720, size=250, anim="drop")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("نَفْسها وهي طايرة", "يعني"), props=[P("1f408", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f408", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مش بتتعلّمها", "مش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("غير تدريب", "يبقى"), confetti="يبقى", props=[P("1f408", w="القطة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
