# -*- coding: utf-8 -*-
"""FS-B122 — ليه الصدفة بتوديك البحر في ودنك؟ 🐚 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Fluffing_a_Duck")
EP = dict(code="FS-B122", kind="ليه", title="ليه الصدفة بتوديك البحر في ودنك؟ 🐚", hook="ليه الصدفة بتوديك البحر في ودنك؟",
          music=_m, credit=_c, lines=lines(
    ("E", "بحطّ الصدفة على ودني… أسمع البحر! إزاي؟"),
    ("P", "ده مش صوت البحر… ده أصوات حواليكِ أصلًا."),
    ("P", "الصدفة بتحبس الأصوات وتردّها… فتسمعيها كأنها موج."),
    ("E", "يعني مفيش بحر جوّه الصدفة؟"),
    ("P", "ولا بحر… دي أصوات الأوضة نَفْسها راجعة لك."),
    ("E", "يبقى الصدفة… بتضحك عليّا بصوت حلو!"),
))
HEADER = "ليه الصدفة بتوديك البحر في ودنك؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه الصدفة بتوديك البحر في ودنك؟ 🐚\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه الصدفة بتوديك البحر في ودنك؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("بحطّ الصدفة على", "بحطّ"), props=[P("1f41a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f30a", w="البحر", x=380, y=720, size=230, anim="bob"), P("1f50a", w="صوت", x=720, y=740, size=210, anim="bob")], labels=[("ده أصوات حواليكِ أصلًا", "ده", 540, 1180)]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f41a", w=0, x=540, y=720, size=250, anim="bob")], labels=[("فتسمعيها كأنها موج", "فتسمعيها", 540, 380)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("بحر جوّه الصدفة", "يعني"), props=[P("1f30a", w="بحر", x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f30a", w="بحر", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("عليّا بصوت حلو", "يبقى"), confetti="يبقى", props=[P("1f50a", w="بصوت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
