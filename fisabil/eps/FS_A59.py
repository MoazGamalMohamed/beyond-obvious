# -*- coding: utf-8 -*-
"""FS-A59 — الدي إن إيه اللي فيك لو اتفرد؟ 🧬 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A59", kind="معلومة", title="الدي إن إيه اللي فيك لو اتفرد؟ 🧬", hook="الدي إن إيه اللي فيك لو اتفرد؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الدي إن إيه ده مش حاجة صغيرة جوه الخلية؟"),
    ("P", "صغيرة آه… بس لو فردتي اللي في خلية واحدة يبقى حوالي مترين!"),
    ("E", "مترين في خلية واحدة؟! أمال جسمي كله؟"),
    ("P", "كل اللي في جسمِك لو اتفرد… يروح للشمس ويرجع مئات المرات!"),
    ("P", "ومتلفوف جوه حتة أصغر من إنك تشوفيها بعينِك."),
    ("E", "أنا كده محتاجة أرتّب نفسي من جوه!"),
))
HEADER = "الدي إن إيه اللي فيك لو اتفرد؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "الدي إن إيه اللي فيك لو اتفرد؟ 🧬\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: الدي إن إيه اللي فيك لو اتفرد؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الدي إن إيه", "الدي"), props=[P("1f9ec", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="مترين", number=("مترين", "مترين", 540, 380, 120), props=[P("1f9a0", w="خلية", x=540, y=720, size=250, anim="stretch")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("أمال جسمي كله", "مترين"), props=[P("1f9a0", w="خلية", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("2600_fe0f", w="للشمس", x=540, y=720, size=250, anim="stretch")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f441_fe0f", w="بعينك", x=540, y=720, size=250, anim="spin")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("جوه", "أنا"), confetti="أنا", props=[P("1f9ec", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
