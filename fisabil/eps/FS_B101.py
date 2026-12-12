# -*- coding: utf-8 -*-
"""FS-B101 — ليه لما حد يضحك… بتضحك معاه؟ 😂 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B101", kind="ليه", title="ليه لما حد يضحك… بتضحك معاه؟ 😂", hook="ليه لما حد يضحك… بتضحك معاه؟",
          music=_m, credit=_c, lines=lines(
    ("E", "صاحبتي بتضحك على حاجة مش شايفاها… وأنا ضحكت معاها!"),
    ("P", "مخِّك فيه مناطق بتجهّزِك تقلّدي الناس اللي حواليكِ."),
    ("P", "ولما تسمعي ضحكة… المناطق دي بتشتغل وتجهّز وشِّك يضحك."),
    ("E", "يعني مخي بيضحك قبلي؟"),
    ("P", "تقريبًا… وإحنا بنضحك مع الناس أكتر بكتير من ما بنضحك لوحدنا."),
    ("E", "يبقى الكوميديا حلوة في السينما… مش في البيت لوحدي!"),
))
HEADER = "ليه لما حد يضحك… بتضحك معاه؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه لما حد يضحك… بتضحك معاه؟ 😂\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #جسمك #صحة"
PIN = "خمّن الأول: ليه لما حد يضحك… بتضحك معاه؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("صاحبتي بتضحك على", "صاحبتي"), props=[P("1f602", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f465", w="الناس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f602", w=0, x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("مخي بيضحك قبلي", "يعني"), props=[P("1f602", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f465", w="الناس", x=540, y=720, size=250, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("البيت لوحدي", "يبقى"), confetti="يبقى", props=[P("1f3e0", w="البيت", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
