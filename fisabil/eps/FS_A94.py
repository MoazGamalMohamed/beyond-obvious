# -*- coding: utf-8 -*-
"""FS-A94 — رملة بتغنّي في الصحرا! 🏜️ (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-A94", kind="معلومة", title="رملة بتغنّي في الصحرا! 🏜️", hook="رملة بتغنّي في الصحرا",
          music=_m, credit=_c, lines=lines(
    ("E", "رملة بتغنّي؟ إنتو بتقولوا أي حاجة!"),
    ("P", "في بعض الكثبان… لما الرملة تنزلق من فوق، بتطلّع صوت زي الزن أو الطبل."),
    ("P", "الصوت ده ممكن يتسمع من كذا كيلو!"),
    ("E", "وجاي منين الصوت ده؟"),
    ("P", "ملايين الحبات بتتحرك مع بعض في نَفْس الإيقاع… فبيعملوا صوت واحد."),
    ("E", "يعني الصحرا عندها كورال!"),
))
HEADER = "رملة بتغنّي في الصحرا"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "رملة بتغنّي في الصحرا! 🏜️\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "رملة بتغنّي في الصحرا… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("رملة بتغنّي", "رملة"), props=[P("1f3dc_fe0f", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f3dc_fe0f", w="الرملة", x=380, y=720, size=230, anim="bob"), P("1f50a", w="صوت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f50a", w="الصوت", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("منين الصوت ده", "وجاي"), props=[P("1f50a", w="الصوت", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", kick="ملايين", number=("ملايين", "ملايين", 830, 470, 96), props=[P("1f4a8", w="نفس", x=380, y=720, size=230, anim="bob"), P("1f50a", w="صوت", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("الصحرا عندها كورال", "يعني"), confetti="يعني", props=[P("1f3dc_fe0f", w="الصحرا", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
