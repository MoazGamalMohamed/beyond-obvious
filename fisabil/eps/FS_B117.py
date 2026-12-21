# -*- coding: utf-8 -*-
"""FS-B117 — ليه البصل بيعيّطك وإنت بتقطّعه؟ 🧅 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-B117", kind="ليه", title="ليه البصل بيعيّطك وإنت بتقطّعه؟ 🧅", hook="ليه البصل بيعيّطك وإنت بتقطّعه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "البصل بيخلّيني عيّانة من غير أي حزن! ليه؟"),
    ("P", "البصل جوّاه مواد محبوسة في خلاياه."),
    ("P", "أول ما تقطّعه بتخرج وتطير… وتوصل لعينك."),
    ("E", "يعني البصل بيدافع عن نَفْسه؟"),
    ("P", "نوعًا كده… والغاز ده بيهيّج العين فتدمع."),
    ("E", "يبقى البصل مظلوم… واحنا اللي بنفتح عليه!"),
))
HEADER = "ليه البصل بيعيّطك وإنت بتقطّعه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البصل بيعيّطك وإنت بتقطّعه؟ 🧅\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه البصل بيعيّطك وإنت بتقطّعه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("البصل بيخلّيني عيّانة", "البصل"), props=[P("1f9c5", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f9c5", w="البصل", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f9c5", w=0, x=540, y=720, size=250, anim="fly")], labels=[("وتوصل لعينك", "وتوصل", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيدافع عن نَفْسه", "يعني"), props=[P("1f9c5", w="البصل", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f441_fe0f", w="العين", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("اللي بنفتح عليه", "يبقى"), confetti="يبقى", props=[P("1f9c5", w="البصل", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
