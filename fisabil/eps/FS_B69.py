# -*- coding: utf-8 -*-
"""FS-B69 — ليه الشباك بيبقى مراية بالليل؟ 🪟 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Carefree")
EP = dict(code="FS-B69", kind="ليه", title="ليه الشباك بيبقى مراية بالليل؟ 🪟", hook="ليه الشباك بيبقى مراية بالليل؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بالنهار بشوف الشارع… بالليل بشوف نفسي في الشباك!"),
    ("P", "الإزاز بيعكس حتة صغيرة من النور دايمًا… ليل ونهار."),
    ("P", "بالنهار نور الشارع أقوى بكتير… فبيغطّي على الانعكاس."),
    ("E", "وبالليل الأوضة هي اللي منوّرة؟"),
    ("P", "بالظبط… فالانعكاس بيكسب، واللي برّه بيشوفوكِ كويس!"),
    ("E", "يعني أقفل الستارة… حالًا!"),
))
HEADER = "ليه الشباك بيبقى مراية بالليل؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الشباك بيبقى مراية بالليل؟ 🪟\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الشباك بيبقى مراية بالليل؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بالنهار بشوف الشارع", "بالنهار"), props=[P("1fa9f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a1", w="النور", x=380, y=720, size=250, anim="pulse")], labels=[("ليل ونهار", "ليل", 540, 380)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a1", w="نور", x=380, y=720, size=250, anim="pulse")], labels=[("فبيغطّي على الانعكاس", "فبيغطّي", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هي اللي منوّرة", "وبالليل"), props=[P("1fa9f", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa9f", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("واللي برّه بيشوفوكِ كويس", "واللي", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("حالًا", "يعني"), confetti="يعني", props=[P("1fa9f", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
