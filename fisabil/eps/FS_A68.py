# -*- coding: utf-8 -*-
"""FS-A68 — إنت بتقضي نص ساعة كل يوم وعينك مقفولة… وإنت صاحي! 👁️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-A68", kind="معلومة", title="إنت بتقضي نص ساعة كل يوم وعينك مقفولة… وإنت صاحي! 👁️", hook="إنت بتقضي نص ساعة كل يوم وعينك مقفولة… وإنت صاحي",
          music=_m, credit=_c, lines=lines(
    ("E", "أنا صاحية… إزاي عيني مقفولة؟"),
    ("P", "إنتِ بترمشي حوالي خمستاشر مرة في الدقيقة."),
    ("P", "كل رمشة جزء صغير من الثانية… بس لو جمعناهم؟"),
    ("E", "لو جمعناهم يطلعوا قد إيه؟"),
    ("P", "حوالي نص ساعة كل يوم… عينِك مقفولة وإنتِ صاحية!"),
    ("E", "يعني فاتني نص ساعة من اليوم؟!"),
))
HEADER = "إنت بتقضي نص ساعة كل يوم وعينك مقفولة… وإنت صاحي"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "إنت بتقضي نص ساعة كل يوم وعينك مقفولة… وإنت صاحي! 👁️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "إنت بتقضي نص ساعة كل يوم وعينك مقفولة… وإنت صاحي… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أنا صاحية", "أنا"), props=[P("1f441_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="مرة", number=("مرة", "مرة", 540, 380, 120), props=[P("23f1_fe0f", w="الدقيقة", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("23f1_fe0f", w="الثانية", x=540, y=720, size=250, anim="bob")], labels=[("بس لو جمعناهم", "بس", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("يطلعوا قد إيه", "لو"), props=[P("1f441_fe0f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f441_fe0f", w="عينك", x=540, y=720, size=250, anim="bob")], labels=[("عينِك مقفولة وإنتِ صاحية", "عينِك", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("ساعة من اليوم", "يعني"), confetti="يعني", props=[P("23f0", w="ساعة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
