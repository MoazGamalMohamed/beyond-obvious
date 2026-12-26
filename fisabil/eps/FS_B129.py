# -*- coding: utf-8 -*-
"""FS-B129 — ليه بنزُقّط من غير مقدّمات؟ 😤 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B129", kind="ليه", title="ليه بنزُقّط من غير مقدّمات؟ 😤", hook="ليه بنزُقّط من غير مقدّمات؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بزُقّط فجأة ومش عارفة أوقّفه! ليه؟"),
    ("P", "فيه عضلة كبيرة تحت صدرك بتتشنّج فجأة."),
    ("P", "بتقفل الهوا بسرعة… فيطلع صوت الزُّقطة."),
    ("E", "يعني الزُّقطة دي غلطة في العضلة؟"),
    ("P", "نوعًا… ومعظم الحيل بتوقّفها بتهدّي نفَسك."),
    ("E", "يبقى جسمي… بيعمل موسيقى من غير إذني!"),
))
HEADER = "ليه بنزُقّط من غير مقدّمات؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه بنزُقّط من غير مقدّمات؟ 😤\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه بنزُقّط من غير مقدّمات؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("بزُقّط فجأة ومش", "بزُقّط"), props=[P("1f624", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f624", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f50a", w="صوت", x=720, y=740, size=210, anim="bob")], labels=[("فيطلع صوت الزُّقطة", "فيطلع", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("غلطة في العضلة", "يعني"), props=[P("1f624", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f624", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("غير إذني", "يبقى"), confetti="يبقى", props=[P("1f624", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
