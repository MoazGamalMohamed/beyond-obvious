# -*- coding: utf-8 -*-
"""FS-B118 — ليه التلج بيبرد إيدك أكتر من المَيَّة؟ 🧊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B118", kind="ليه", title="ليه التلج بيبرد إيدك أكتر من المَيَّة؟ 🧊", hook="ليه التلج بيبرد إيدك أكتر من المَيَّة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المَيَّة الساقعة والتلج نَفْس البرودة… لكن التلج أقوى! ليه؟"),
    ("P", "التلج بيسحب الحرارة من إيدك بسرعة أكبر."),
    ("P", "وكمان عشان يدوب بياخد حرارة زيادة من جلدك."),
    ("E", "يعني هو بيشرب من دفا إيدي؟"),
    ("P", "بالظبط… فبتحسّي ببرد أقوى من المَيَّة العادية."),
    ("E", "يبقى التلج… حرامي دفا محترف!"),
))
HEADER = "ليه التلج بيبرد إيدك أكتر من المَيَّة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه التلج بيبرد إيدك أكتر من المَيَّة؟ 🧊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه التلج بيبرد إيدك أكتر من المَيَّة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المَيَّة الساقعة والتلج", "المَيَّة"), props=[P("1f9ca", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("2744_fe0f", w="التلج", x=380, y=720, size=230, anim="bob"), P("1f321_fe0f", w="الحرارة", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f321_fe0f", w="حرارة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("دفا إيدي", "يعني"), props=[P("1f9ca", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="المية", number=("المَيَّة", "المية", 540, 380, 120), props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("حرامي دفا محترف", "يبقى"), confetti="يبقى", props=[P("2744_fe0f", w="التلج", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
