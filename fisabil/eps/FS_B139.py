# -*- coding: utf-8 -*-
"""FS-B139 — ليه البوميرانج بيرجعلك تاني؟ 🪃 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B139", kind="ليه", title="ليه البوميرانج بيرجعلك تاني؟ 🪃", hook="ليه البوميرانج بيرجعلك تاني؟",
          music=_m, credit=_c, lines=lines(
    ("E", "أرميه بعيد… يلفّ ويرجعلي في إيدي! إزاي؟"),
    ("P", "شكله مظبوط… طرف بيقطع الهوا أسرع من التاني."),
    ("P", "الفرق ده بيلويه في الهوا… فيعمل دايرة ويرجع."),
    ("E", "يعني شكله هو سرّ الرجوع؟"),
    ("P", "بالظبط… رمية مظبوطة… ولفّة بتوديه ليك تاني."),
    ("E", "يبقى البوميرانج… أوفى صاحب في الألعاب!"),
))
HEADER = "ليه البوميرانج بيرجعلك تاني؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البوميرانج بيرجعلك تاني؟ 🪃\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه البوميرانج بيرجعلك تاني؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("أرميه بعيد", "أرميه"), props=[P("1fa83", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f4a8", w="الهوا", x=540, y=720, size=250, anim="bob")], labels=[("فيعمل دايرة ويرجع", "فيعمل", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هو سرّ الرجوع", "يعني"), props=[P("1fa83", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa83", w=0, x=540, y=720, size=250, anim="bob")], labels=[("ولفّة بتوديه ليك تاني", "ولفّة", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("صاحب في الألعاب", "يبقى"), confetti="يبقى", props=[P("1fa83", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
