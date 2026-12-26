# -*- coding: utf-8 -*-
"""FS-B131 — ليه قطّة الورق بتوجع أكتر من الجرح الكبير؟ 📄 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B131", kind="ليه", title="ليه قطّة الورق بتوجع أكتر من الجرح الكبير؟ 📄", hook="ليه قطّة الورق بتوجع أكتر من الجرح الكبير؟",
          music=_m, credit=_c, lines=lines(
    ("E", "جرح صغيّر من ورقة بيوجعني أكتر من أي حاجة! ليه؟"),
    ("P", "أطراف صوابعك مليانة حسّاسات إحساس كتير أوي."),
    ("P", "والورقة بتعمل جرح رفيّع بيهيّج الحسّاسات دي كلها."),
    ("E", "يعني الجرح صغيّر… لكن الإحساس كبير؟"),
    ("P", "بالظبط… وبيفضل مكشوف… فبتحسّيه طول الوقت."),
    ("E", "يبقى الورق… سلاح خطير في إيد بريئة!"),
))
HEADER = "ليه قطّة الورق بتوجع أكتر من الجرح الكبير؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه قطّة الورق بتوجع أكتر من الجرح الكبير؟ 📄\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه قطّة الورق بتوجع أكتر من الجرح الكبير؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("جرح صغيّر من", "جرح"), props=[P("1f4c4", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4c4", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4c4", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("لكن الإحساس كبير", "يعني"), props=[P("1f4c4", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("23f3", w="الوقت", x=540, y=720, size=250, anim="bob")], labels=[("فبتحسّيه طول الوقت", "فبتحسّيه", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("إيد بريئة", "يبقى"), confetti="يبقى", props=[P("1f342", w="الورق", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
