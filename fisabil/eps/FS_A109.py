# -*- coding: utf-8 -*-
"""FS-A109 — نجم يساع مليارات الشموس! ⭐ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-A109", kind="معلومة", title="نجم يساع مليارات الشموس! ⭐", hook="نجم يساع مليارات الشموس",
          music=_m, credit=_c, lines=lines(
    ("E", "الشمس ضخمة… مفيش أكبر منها كتير، صح؟"),
    ("P", "فيه نجوم عملاقة… لو حطيناها مكان الشمس، هتوصل لحد المشتري!"),
    ("P", "يعني جواها ممكن يدخل مليارات من شمسنا."),
    ("E", "مليارات؟! وإحنا فين من ده كله؟"),
    ("P", "والشمس نفسها جواها يدخل حوالي مليون أرض."),
    ("E", "يعني إحنا حباية رز في جوال رز!"),
))
HEADER = "نجم يساع مليارات الشموس"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "نجم يساع مليارات الشموس! ⭐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "نجم يساع مليارات الشموس… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الشمس ضخمة", "الشمس"), props=[P("2b50", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2b50", w="نجوم", x=380, y=720, size=230, anim="bob"), P("2600_fe0f", w="الشمس", x=720, y=740, size=210, anim="bob")], labels=[("هتوصل لحد المشتري", "هتوصل", 540, 1180)]),
    dict(shot="scene", who="P", bg="space", kick="مليارات", number=("مليارات", "مليارات", 540, 380, 120), props=[P("2b50", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ده كله", "مليارات"), props=[P("2b50", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="والشمس", x=380, y=720, size=230, anim="bob"), P("1f30d", w="أرض", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("جوال رز", "يعني"), confetti="يعني", props=[P("2b50", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
