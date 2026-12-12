# -*- coding: utf-8 -*-
"""FS-B68 — ليه الكوباية الساقعة بتعرق؟ 🥤 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B68", kind="ليه", title="ليه الكوباية الساقعة بتعرق؟ 🥤", hook="ليه الكوباية الساقعة بتعرق؟",
          music=_m, credit=_c, lines=lines(
    ("E", "الكوباية دي ساقعة… جابت المَيَّة دي منين برّه؟"),
    ("P", "المَيَّة دي مش من جوه الكوباية… جاية من الهوا!"),
    ("P", "الهوا فيه بخار مَيَّة… ولما يلمس الإزاز الساقع بيبرد ويتحول نقط."),
    ("E", "يعني الهوا بيعيّط على الكوباية؟"),
    ("P", "تقريبًا… ونَفْس الحكاية بتحصل في التكييف، عشان كده بينقّط."),
    ("E", "يبقى التكييف بيعيّط هو كمان!"),
))
HEADER = "ليه الكوباية الساقعة بتعرق؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الكوباية الساقعة بتعرق؟ 🥤\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الكوباية الساقعة بتعرق؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("الكوباية دي ساقعة", "الكوباية"), props=[P("1f964", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="المية", number=("المَيَّة", "المية", 830, 470, 96), props=[P("1f4a7", w="المية", x=380, y=720, size=230, anim="bob"), P("1f964", w="الكوباية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f4a7", w="مية", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بيعيّط على الكوباية", "يعني"), props=[P("1f4a8", w="الهوا", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f4a8", w="ونفس", x=540, y=720, size=250, anim="bob")], labels=[("عشان كده بينقّط", "عشان", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("بيعيّط هو كمان", "يبقى"), confetti="يبقى", props=[P("1f964", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
