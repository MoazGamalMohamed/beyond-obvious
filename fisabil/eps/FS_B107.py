# -*- coding: utf-8 -*-
"""FS-B107 — ليه القهوة بتصحّيك؟ ☕ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B107", kind="ليه", title="ليه القهوة بتصحّيك؟ ☕", hook="ليه القهوة بتصحّيك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "فنجان قهوة… وبقيت صاحية زي الفل! إزاي؟"),
    ("P", "طول اليوم مخِّك بيجمّع مادة بتقوله إنِك تعبانة."),
    ("P", "القهوة بتسد الأماكن اللي المادة دي بتقعد فيها… فمخِّك مايحسش بالتعب."),
    ("E", "يعني التعب لسه موجود؟"),
    ("P", "أيوه… ولما مفعول القهوة يخلص، بيرجع مرة واحدة."),
    ("E", "عشان كده بعد العصر بقع!"),
))
HEADER = "ليه القهوة بتصحّيك؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه القهوة بتصحّيك؟ ☕\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه القهوة بتصحّيك؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("فنجان قهوة", "فنجان"), props=[P("2615", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4c6", w="اليوم", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("2615", w="القهوة", x=380, y=720, size=250, anim="pulse")], labels=[("فمخِّك مايحسش بالتعب", "فمخِّك", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("التعب لسه موجود", "يعني"), props=[P("2615", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="مرة", number=("مرة", "مرة", 540, 380, 120), props=[P("2615", w="القهوة", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بعد العصر بقع", "عشان"), confetti="عشان", props=[P("2615", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
