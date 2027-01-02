# -*- coding: utf-8 -*-
"""FS-B120 — ليه صوابعك بتكرمش في المَيَّة؟ 🖐️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B120", kind="ليه", title="ليه صوابعك بتكرمش في المَيَّة؟ 🖐️", hook="ليه صوابعك بتكرمش في المَيَّة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "قعدت في البانيو… صوابعي بقت مكرمشة! ليه؟"),
    ("P", "الناس فاكرين إن الجلد بيشرب مَيَّة وينتفخ."),
    ("P", "لكن الحقيقة… مخّك بيكرمشها عشان تمسكي أحسن."),
    ("E", "يعني الكرمشة دي بتساعدني؟"),
    ("P", "زيّ كاوتش العربية في المطر… بتمسك المبلول أحسن."),
    ("E", "يبقى إيدي بتجهّز نَفْسها… لوحدها!"),
))
HEADER = "ليه صوابعك بتكرمش في المَيَّة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه صوابعك بتكرمش في المَيَّة؟ 🖐️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه صوابعك بتكرمش في المَيَّة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("قعدت في البانيو", "قعدت"), props=[P("1f590_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="مية", number=("مَيَّة", "مية", 830, 470, 96), props=[P("1f465", w="الناس", x=380, y=720, size=230, anim="bob"), P("1f9b4", w="الجلد", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f590_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الكرمشة دي بتساعدني", "يعني"), props=[P("1f590_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f697", w="العربية", x=380, y=720, size=230, anim="bob"), P("1f327_fe0f", w="المطر", x=720, y=740, size=210, anim="bob")], labels=[("بتمسك المبلول أحسن", "بتمسك", 540, 1180)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("لوحدها", "يبقى"), confetti="يبقى", props=[P("1f590_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
