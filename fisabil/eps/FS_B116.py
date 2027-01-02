# -*- coding: utf-8 -*-
"""FS-B116 — ليه السما بتحمرّ وقت المغرب؟ 🌇 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B116", kind="ليه", title="ليه السما بتحمرّ وقت المغرب؟ 🌇", hook="ليه السما بتحمرّ وقت المغرب؟",
          music=_m, credit=_c, lines=lines(
    ("E", "السما بتبقى زرقا النهار… وتحمرّ بالليل. ليه؟"),
    ("P", "نور الشمس فيه كل الألوان متخبّية جوّاه."),
    ("P", "وقت المغرب النور بيعدّي في هوا أكتر… فالأحمر لوحده اللي يوصلك."),
    ("E", "يعني الهوا بيفلتر الألوان التانية؟"),
    ("P", "بالظبط… الأزرق بيتشتّت بدري… والأحمر بيكمّل لعندك."),
    ("E", "يبقى المغرب… فلتر طبيعي من السما!"),
))
HEADER = "ليه السما بتحمرّ وقت المغرب؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه السما بتحمرّ وقت المغرب؟ 🌇\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه السما بتحمرّ وقت المغرب؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("السما بتبقى زرقا", "السما"), props=[P("1f307", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="الشمس", x=380, y=720, size=230, anim="bob"), P("1f308", w="الألوان", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("23f3", w="وقت", x=380, y=720, size=230, anim="bob"), P("1f4a8", w="هوا", x=720, y=740, size=210, anim="bob")], labels=[("فالأحمر لوحده اللي يوصلك", "فالأحمر", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيفلتر الألوان التانية", "يعني"), props=[P("1f4a8", w="الهوا", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f307", w=0, x=540, y=720, size=250, anim="bob")], labels=[("والأحمر بيكمّل لعندك", "والأحمر", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("طبيعي من السما", "يبقى"), confetti="يبقى", props=[P("1f307", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
