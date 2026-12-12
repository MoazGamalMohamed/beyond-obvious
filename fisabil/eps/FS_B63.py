# -*- coding: utf-8 -*-
"""FS-B63 — ليه البيضة بتجمد لما تتسلق؟ 🥚 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-B63", kind="ليه", title="ليه البيضة بتجمد لما تتسلق؟ 🥚", hook="ليه البيضة بتجمد لما تتسلق؟",
          music=_m, credit=_c, lines=lines(
    ("E", "البيضة سايلة… إزاي بتبقى ناشفة في المَيَّة السخنة؟"),
    ("P", "البياض فيه بروتين ملفوف زي الكُوَر الصغيرة."),
    ("P", "الحرارة بتفك الكُوَر دي… فتتشابك في بعض زي الشبكة."),
    ("E", "والشبكة دي هي البياض الجامد؟"),
    ("P", "بالظبط… وعشان كده عمرِك ما هتقدري ترجّعيها سايلة تاني."),
    ("E", "يعني البيضة المسلوقة قرار نهائي!"),
))
HEADER = "ليه البيضة بتجمد لما تتسلق؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه البيضة بتجمد لما تتسلق؟ 🥚\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #الطبيعة #أرض"
PIN = "خمّن الأول: ليه البيضة بتجمد لما تتسلق؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("البيضة سايلة", "البيضة"), props=[P("1f95a", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", props=[P("1f95a", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f321_fe0f", w="الحرارة", x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("هي البياض الجامد", "والشبكة"), props=[P("1f95a", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f95a", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("المسلوقة قرار نهائي", "يعني"), confetti="يعني", props=[P("1f95a", w="البيضة", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
