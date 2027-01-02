# -*- coding: utf-8 -*-
"""FS-A145 — كوكب بتنزل عليه الدنيا… زجاج! 🪟 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A145", kind="معلومة", title="كوكب بتنزل عليه الدنيا… زجاج! 🪟", hook="كوكب بتنزل عليه الدنيا… زجاج",
          music=_m, credit=_c, lines=lines(
    ("E", "بتمطر زجاج؟! ده كوكب من فيلم رعب!"),
    ("P", "فيه كوكب أزرق بعيد جوّه حرّ وريح رهيبة."),
    ("P", "الريح بتطيّر فيه حبّات زجاج صغيّرة في كل مكان."),
    ("E", "يعني المطر هناك… زجاج طاير جنبك؟"),
    ("P", "بالظبط… وبسرعة رهيبة… مكان مرعب بجدّ."),
    ("E", "يبقى أجمل لون أزرق… بأخطر مطرة!"),
))
HEADER = "كوكب بتنزل عليه الدنيا… زجاج"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "كوكب بتنزل عليه الدنيا… زجاج! 🪟\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "كوكب بتنزل عليه الدنيا… زجاج… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بتمطر زجاج", "بتمطر"), props=[P("1fa9f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w="كوكب", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="وريح", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الريح", x=540, y=720, size=250, anim="fly")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("زجاج طاير جنبك", "يعني"), props=[P("1f327_fe0f", w="المطر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa9f", w=0, x=540, y=720, size=250, anim="bob")], labels=[("مكان مرعب بجدّ", "مكان", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بأخطر مطرة", "يبقى"), confetti="يبقى", props=[P("1f3a8", w="لون", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
