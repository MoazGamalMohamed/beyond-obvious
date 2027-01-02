# -*- coding: utf-8 -*-
"""FS-B138 — ليه صوت عالي ممكن يكسّر الإزاز؟ 🔊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B138", kind="ليه", title="ليه صوت عالي ممكن يكسّر الإزاز؟ 🔊", hook="ليه صوت عالي ممكن يكسّر الإزاز؟",
          music=_m, credit=_c, lines=lines(
    ("E", "صوت بس من غير لمس… يكسّر كباية إزاز؟! إزاي؟"),
    ("P", "كل كباية ليها اهتزاز معيّن بتحبّه."),
    ("P", "لو الصوت ظبط على اهتزازها… بتهتزّ لحدّ ما تتكسّر."),
    ("E", "يعني الصوت بيلاقي نقطة ضعفها؟"),
    ("P", "بالظبط… نَفْس النغمة بالظبط… والإزاز مابيستحملش."),
    ("E", "يبقى الصوت… ممكن يبقى سلاح!"),
))
HEADER = "ليه صوت عالي ممكن يكسّر الإزاز؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه صوت عالي ممكن يكسّر الإزاز؟ 🔊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه صوت عالي ممكن يكسّر الإزاز؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("صوت بس من", "صوت"), props=[P("1f50a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f50a", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f50a", w="الصوت", x=540, y=720, size=250, anim="bob")], labels=[("بتهتزّ لحدّ ما تتكسّر", "بتهتزّ", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيلاقي نقطة ضعفها", "يعني"), props=[P("1f50a", w="الصوت", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a8", w="نفس", x=540, y=720, size=250, anim="bob")], labels=[("والإزاز مابيستحملش", "والإزاز", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ممكن يبقى سلاح", "يبقى"), confetti="يبقى", props=[P("1f50a", w="الصوت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
