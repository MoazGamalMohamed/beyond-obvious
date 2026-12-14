# -*- coding: utf-8 -*-
"""FS-A103 — بقك بيعمل حوالي لتر ريق كل يوم! 👅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A103", kind="معلومة", title="بقك بيعمل حوالي لتر ريق كل يوم! 👅", hook="بقك بيعمل حوالي لتر ريق كل يوم",
          music=_m, credit=_c, lines=lines(
    ("E", "لتر ريق؟! ده إزاي؟"),
    ("P", "من نص لتر للتر ونص كل يوم… من غدد صغيرة جنب ودنِك وتحت لسانِك."),
    ("P", "من غيره مش هتعرفي تبلعي… ولا تحسي بطعم الأكل."),
    ("E", "يعني الطعم محتاج ريق؟"),
    ("P", "أيوه… الأكل لازم يدوب في الريق الأول عشان لسانِك يحس بيه."),
    ("E", "يعني الريق ده طباخ صغير جوه بقي!"),
))
HEADER = "بقك بيعمل حوالي لتر ريق كل يوم"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "بقك بيعمل حوالي لتر ريق كل يوم! 👅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "بقك بيعمل حوالي لتر ريق كل يوم… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("لتر ريق", "لتر"), props=[P("1f445", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ونص", number=("ونص", "ونص", 540, 380, 120), props=[P("1f4c6", w="يوم", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f445", w=0, x=540, y=720, size=250, anim="bob")], labels=[("ولا تحسي بطعم الأكل", "ولا", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الطعم محتاج ريق", "يعني"), props=[P("1f4a6", w="ريق", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a6", w="الريق", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("صغير جوه بقي", "يعني"), confetti="يعني", props=[P("1f4a6", w="الريق", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
