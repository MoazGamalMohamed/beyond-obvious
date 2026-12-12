# -*- coding: utf-8 -*-
"""FS-B84 — ليه الصوت بيوصل أبعد بالليل؟ 🌙 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B84", kind="ليه", title="ليه الصوت بيوصل أبعد بالليل؟ 🌙", hook="ليه الصوت بيوصل أبعد بالليل؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بالليل بسمع صوت الشارع اللي ورانا… والنهار لأ!"),
    ("P", "بالنهار الأرض سخنة… والصوت بيطلع لفوق ويهرب."),
    ("P", "بالليل الهوا اللي جنب الأرض بيبرد… والصوت بينحني لتحت."),
    ("E", "يعني الصوت بيرجعلنا تاني؟"),
    ("P", "بالظبط… وكمان الدوشة بالليل أقل، فبتسمعي أبعد."),
    ("E", "يبقى الجيران سامعيني أنا كمان؟!"),
))
HEADER = "ليه الصوت بيوصل أبعد بالليل؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الصوت بيوصل أبعد بالليل؟ 🌙\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الصوت بيوصل أبعد بالليل؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("بالليل بسمع صوت", "بالليل"), props=[P("1f319", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30d", w="الأرض", x=380, y=720, size=230, anim="bob"), P("1f50a", w="والصوت", x=720, y=740, size=210, anim="bob")], labels=[("والصوت بيطلع لفوق ويهرب", "والصوت", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=380, y=720, size=230, anim="bob"), P("1f30d", w="الأرض", x=720, y=740, size=210, anim="bob")], labels=[("والصوت بينحني لتحت", "والصوت", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الصوت بيرجعلنا تاني", "يعني"), props=[P("1f50a", w="الصوت", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f319", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فبتسمعي أبعد", "فبتسمعي", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("سامعيني أنا كمان", "يبقى"), confetti="يبقى", props=[P("1f319", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
