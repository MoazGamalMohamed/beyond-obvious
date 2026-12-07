# -*- coding: utf-8 -*-
"""FS-B30 — صوت البحر في الصدفة (Set B; Jan 5). Facts: a shell (or any cup) is a resonator: it amplifies the room's
own background noise at its resonant frequencies, which sounds like surf. A cup or a cupped hand gives the same
"sea", with a different pitch; in a soundproof room you hear almost nothing. It is not your blood (myth)."""
from fs_auto import P, build, lines, music

_m, _c = music("Life_of_Riley")
EP = dict(code="FS-B30", kind="ليه", title="الصوت اللي في الصدفة… ده صوت البحر بجد؟ 🐚", hook="البحر في الصدفة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "حطيت الصَّدَفَة على ودني… سامعة البحر!"),
    ("P", "لأ، مش البحر… ده صوت الأوضة اللي إنتي فيها."),
    ("P", "الصَّدَفَة بتمسك الدوشة اللي حواليكي… وتكبرها."),
    ("E", "مستحيل! ده صوت موج بجد."),
    ("P", "جربي كوباية فاضية… هتسمعي نَفْس الموج."),
    ("E", "يا نهار! الكوباية فيها بحر هي كمان!"),
))
HEADER = "البحر في الصدفة؟"
TAIL = 1.4
CAPTION = "الصوت اللي بتسمعه في الصدفة… جاي من البحر فعلًا؟ 🐚 جرّب بكوباية!\n#فى_سبيل_العلم #ليه #صوت #تجربة"
PIN = "جرّب كوباية على ودنك دلوقتي… سمعت البحر؟ 🌊👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="hold", sticker=("سامعة البحر!", "سامعة"),
         props=[P("1f41a", w=0, x=820, y=520, size=250, anim="bob"), P("1f30a", w="البحر", x=250, y=560, size=210, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f3e0", w="الأوضة", x=540, y=720, size=360, anim="pop")],
         labels=[("صوت الأوضة!", "صوت", 540, 380)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f41a", w="الصَّدَفَة", x=360, y=740, size=280, anim="pulse"),
         P("1f50a", w="وتكبرها", x=780, y=720, size=240, anim="pulse")], labels=[("دوشة", "الدوشة", 560, 400)]),
    dict(shot="react", who="E", mood="angry", bg="burst2", sticker=("مستحيل!", "مستحيل"),
         props=[P("1f30a", w="موج", x=820, y=560, size=220, anim="swing")]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f964", w="كوباية", x=380, y=720, size=280, anim="pop"),
         P("1f442", w="هتسمعي", x=780, y=720, size=240, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", arms="cheer", bg="burst3", sticker=("فيها بحر!", "بحر"),
         props=[P("1f964", w="الكوباية", x=820, y=560, size=220, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
