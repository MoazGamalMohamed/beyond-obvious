# -*- coding: utf-8 -*-
"""FS-B137 — ليه الآيس كريم بيعمل صداع فجأة؟ 🍦 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B137", kind="ليه", title="ليه الآيس كريم بيعمل صداع فجأة؟ 🍦", hook="ليه الآيس كريم بيعمل صداع فجأة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "باكل آيس كريم بسرعة… ييجي صداع رهيب فجأة! ليه؟"),
    ("P", "البرد بيلمس سقف بقّك بسرعة وبيضيّق عروقه."),
    ("P", "مخّك بيتلخبط في الإشارة… فيحسّها وجع في راسك."),
    ("E", "يعني الوجع في راسي… وأصله في بقّي؟"),
    ("P", "بالظبط… كُلي بالراحة… وحطّي لسانك في سقف بقّك."),
    ("E", "يبقى الآيس كريم… بيوجعني من بعيد!"),
))
HEADER = "ليه الآيس كريم بيعمل صداع فجأة؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الآيس كريم بيعمل صداع فجأة؟ 🍦\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الآيس كريم بيعمل صداع فجأة؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("باكل آيس كريم", "باكل"), props=[P("1f366", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f366", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f366", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فيحسّها وجع في راسك", "فيحسّها", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("وأصله في بقّي", "يعني"), props=[P("1f366", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f366", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيوجعني من بعيد", "يبقى"), confetti="يبقى", props=[P("1f366", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
