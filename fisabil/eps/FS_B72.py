# -*- coding: utf-8 -*-
"""FS-B72 — ليه رجلك بتنمّل؟ 🦶 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B72", kind="ليه", title="ليه رجلك بتنمّل؟ 🦶", hook="ليه رجلك بتنمّل؟",
          music=_m, credit=_c, lines=lines(
    ("E", "قعدت على رجلي… قمت لقيتها بتنمّل!"),
    ("P", "لما بتقعدي عليها… بتضغطي على العصب اللي بيوصلها."),
    ("P", "العصب بيبطّل يبعت إشارات كويس… فالرجل بتنام."),
    ("E", "والنمل ده جه منين؟"),
    ("P", "لما تقومي… العصب بيرجع يشتغل مرة واحدة ويبعت إشارات ملخبطة."),
    ("E", "يعني رجلي كانت مقفولة وبتعمل ريستارت!"),
))
HEADER = "ليه رجلك بتنمّل؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه رجلك بتنمّل؟ 🦶\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #حيوانات #غرايب"
PIN = "خمّن الأول: ليه رجلك بتنمّل؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("قعدت على رجلي", "قعدت"), props=[P("1f9b6", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9b6", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9b6", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("فالرجل بتنام", "فالرجل", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("ده جه منين", "والنمل"), props=[P("1f41c", w="والنمل", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="مرة", number=("مرة", "مرة", 540, 380, 120), props=[P("1f9b6", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مقفولة وبتعمل ريستارت", "يعني"), confetti="يعني", props=[P("1f9b6", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
