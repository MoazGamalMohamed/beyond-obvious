# -*- coding: utf-8 -*-
"""FS-B93 — ليه القمر بيبان كبير وهو طالع؟ 🌕 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-B93", kind="ليه", title="ليه القمر بيبان كبير وهو طالع؟ 🌕", hook="ليه القمر بيبان كبير وهو طالع؟",
          music=_m, credit=_c, lines=lines(
    ("E", "القمر وهو طالع بيبقى ضخم… وبعد شوية يصغر!"),
    ("P", "القمر نفسه مابيكبرش… لو صوّرتيه هتلاقيه نَفْس الحجم تقريبًا."),
    ("P", "دي خدعة من مخِّك… لما يبقى جنب البيوت والشجر، مخِّك بيحسبه أكبر."),
    ("E", "يعني عيني بتكدب عليا؟"),
    ("P", "العلماء لسه بيتناقشوا فيها… بس الأكيد إن القمر مابيتغيرش."),
    ("E", "يعني القمر بريء… ومخي هو اللي بيكبّر!"),
))
HEADER = "ليه القمر بيبان كبير وهو طالع؟"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "ليه القمر بيبان كبير وهو طالع؟ 🌕\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "خمّن الأول: ليه القمر بيبان كبير وهو طالع؟ 👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="point", sticker=("القمر وهو طالع", "القمر"), props=[P("1f315", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f315", w="القمر", x=380, y=720, size=230, anim="grow"), P("1f4a8", w="نفس", x=720, y=740, size=210, anim="grow")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1f3e0", w="البيوت", x=380, y=720, size=230, anim="bob"), P("1f333", w="والشجر", x=720, y=740, size=210, anim="bob")], labels=[("مخِّك بيحسبه أكبر", "مخِّك", 540, 1180)]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("عيني بتكدب عليا", "يعني"), props=[P("1f315", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1f52c", w="العلماء", x=380, y=720, size=230, anim="bob"), P("1f315", w="القمر", x=720, y=740, size=210, anim="bob")]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("هو اللي بيكبّر", "يعني"), confetti="يعني", props=[P("1f315", w="القمر", x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
