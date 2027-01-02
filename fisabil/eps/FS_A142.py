# -*- coding: utf-8 -*-
"""FS-A142 — أبرد مكان في الكون… صنعه البشر! ❄️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A142", kind="معلومة", title="أبرد مكان في الكون… صنعه البشر! ❄️", hook="أبرد مكان في الكون… صنعه البشر",
          music=_m, credit=_c, lines=lines(
    ("E", "أبرد مكان أكيد في الفضا البعيد… صح؟"),
    ("P", "الفضا بارد آه… لكن مش أبرد حاجة موجودة."),
    ("P", "العلما في معمل على الأرض وصلوا لبرودة أقل منه."),
    ("E", "يعني إحنا عملنا حاجة أبرد من الفضا كله؟!"),
    ("P", "بالظبط… في معمل صغيّر قريب من الصفر المطلق."),
    ("E", "يبقى أبرد نقطة في الوجود… عندنا!"),
))
HEADER = "أبرد مكان في الكون… صنعه البشر"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "أبرد مكان في الكون… صنعه البشر! ❄️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "أبرد مكان في الكون… صنعه البشر… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أبرد مكان أكيد", "أبرد"), props=[P("2744_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f680", w="الفضا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f30d", w="الأرض", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الفضا كله", "يعني"), props=[P("1f680", w="الفضا", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2744_fe0f", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("عندنا", "يبقى"), confetti="يبقى", props=[P("2744_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
