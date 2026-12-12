# -*- coding: utf-8 -*-
"""FS-B96 — ليه البحر أزرق؟ 🌊 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B96", kind="ليه", title="ليه البحر أزرق؟ 🌊", hook="ليه البحر أزرق؟",
          music=_m, credit=_c, lines=lines(
    ("E", "المَيَّة في الكوباية مالهاش لون… البحر أزرق ليه؟"),
    ("P", "المَيَّة بتشرب اللون الأحمر من النور شوية شوية."),
    ("P", "في كوباية صغيرة ماتحسيش… بس في البحر العميق الأحمر بيختفي، ويفضل الأزرق."),
    ("E", "يعني مش انعكاس السما؟"),
    ("P", "السما بتساعد… بس المَيَّة نفسها لونها أزرق خفيف فعلًا."),
    ("E", "يعني البحر أزرق بجد… مش بيمثّل!"),
))
HEADER = "ليه البحر أزرق؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البحر أزرق؟ 🌊\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه البحر أزرق؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("المَيَّة في الكوباية", "المَيَّة"), props=[P("1f30a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f4a7", w="المية", x=380, y=720, size=230, anim="bob"), P("1f3a8", w="اللون", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f964", w="كوباية", x=380, y=720, size=230, anim="bob"), P("1f30a", w="البحر", x=720, y=740, size=210, anim="bob")], labels=[("ويفضل الأزرق", "ويفضل", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مش انعكاس السما", "يعني"), props=[P("1f30a", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a7", w="المية", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("مش بيمثّل", "يعني"), confetti="يعني", props=[P("1f30a", w="البحر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
