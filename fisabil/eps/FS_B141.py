# -*- coding: utf-8 -*-
"""FS-B141 — ليه الحمار الوحشي بخطوط؟ 🦓 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B141", kind="ليه", title="ليه الحمار الوحشي بخطوط؟ 🦓", hook="ليه الحمار الوحشي بخطوط؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الحمار الوحشي أبيض وأسود… الخطوط دي ليه؟"),
    ("P", "الناس فاكرينها للتمويه… بس فيه سبب أحلى."),
    ("P", "الخطوط بتلخبط الدبّان اللي بيعضّه… فيبعد عنه."),
    ("E", "يعني الخطوط دي طارد حشرات طبيعي؟"),
    ("P", "بالظبط… الدبّان بيتوه في الخطوط… فمبينزلش عليه."),
    ("E", "يبقى الخطوط دي… لبس وطارد في نَفْس الوقت!"),
))
HEADER = "ليه الحمار الوحشي بخطوط؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الحمار الوحشي بخطوط؟ 🦓\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الحمار الوحشي بخطوط؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الحمار الوحشي أبيض", "الحمار"), props=[P("1f993", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f465", w="الناس", x=540, y=720, size=250, anim="bob")], labels=[("بس فيه سبب أحلى", "بس", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f993", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فيبعد عنه", "فيبعد", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("طارد حشرات طبيعي", "يعني"), props=[P("1f993", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f993", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فمبينزلش عليه", "فمبينزلش", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("نَفْس الوقت", "يبقى"), confetti="يبقى", props=[P("1f4a8", w="نفس", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
