# -*- coding: utf-8 -*-
"""FS-B103 — ليه بنقول 'آه' لما نتخبط؟ 🤕 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B103", kind="ليه", title="ليه بنقول \"آه\" لما نتخبط؟ 🤕", hook="ليه بنقول \"آه\" لما نتخبط؟",
          music=_m, credit=_c, lines=lines(
    ("E", "اتخبطت في الترابيزة وقلت \"آه\"… هو الصوت ده بيفرق؟"),
    ("P", "فيه تجارب لقت إن الناس اللي بيقولوا آه بيستحملوا الوجع أكتر."),
    ("P", "الصوت ممكن يلخبط إشارات الوجع اللي رايحة للمخ… شوية."),
    ("E", "يعني آه دي مسكّن؟"),
    ("P", "مسكّن صغير… ببلاش، وجاهز في أي وقت."),
    ("E", "يبقى أقول \"آه\" بصوت عالي… عشان العلاج يبقى أقوى!"),
))
HEADER = "ليه بنقول \"آه\" لما نتخبط؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بنقول \"آه\" لما نتخبط؟ 🤕\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بنقول \"آه\" لما نتخبط؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("اتخبطت في الترابيزة", "اتخبطت"), props=[P("1f915", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f465", w="الناس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9e0", w="للمخ", x=380, y=720, size=230, anim="bob"), P("1f50a", w="الصوت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("آه دي مسكّن", "يعني"), props=[P("1f915", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("23f3", w="وقت", x=540, y=720, size=250, anim="bob")], labels=[("وجاهز في أي وقت", "وجاهز", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("العلاج يبقى أقوى", "يبقى"), confetti="يبقى", props=[P("1f50a", w="بصوت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
