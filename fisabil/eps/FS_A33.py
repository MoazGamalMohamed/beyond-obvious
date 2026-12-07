# -*- coding: utf-8 -*-
"""FS-A33 — لو صحيت على كوكب الزهرة؟ (Set A; Jan 8). Facts: Venus spins retrograde, so the Sun rises in the west; one rotation
takes 243 Earth days, longer than its 225-day year; surface ~465 C (hot enough to melt lead, 327 C)."""
from fs_auto import P, build, lines, music

_m, _c = music("Investigations")
EP = dict(code="FS-A33", kind="لو", title="لو صحيت على كوكب الزهرة؟ ☀️", hook="لو صحيت على الزهرة؟",
          music=_m, credit=_c, lines=lines(
    ("E", "صباح الخير من كوكب الزُّهَرَة! مستنية الشمس تطلع من الشرق…"),
    ("P", "هنا الشمس بتيجي من الغرب… الكوكب بيلف بالعكس!"),
    ("P", "وبيلف ببطء أوي… لفته الواحدة أطول من سنته كلها!"),
    ("E", "طب والجو هناك عامل إزاي؟"),
    ("P", "حرارته أكتر من أربعمية وستين درجة… الرصاص بيسيح هناك!"),
    ("E", "خلاص… أنا راجعة أنام على الأرض!"),
))
HEADER = "لو صحيت على الزهرة؟"
TAIL = 1.4
CAPTION = "لو صحيت الصبح على كوكب الزهرة… هتشوف إيه؟ ☀️\n#فى_سبيل_العلم #لو #فضاء #الزهرة"
PIN = "لو اليوم عندك أطول من السنة… هتحتفل بعيد ميلادك إزاي؟ 🎂👇"
BEATS = [
    dict(shot="hook", who="E", mood="happy", arms="up", sticker=("صباح الخير!", "صباح"),
         props=[P("1f305", w=0, x=820, y=520, size=250, anim="pulse"), P("2600_fe0f", w="الشرق", x=250, y=520, size=200, anim="spin")]),
    dict(shot="scene", bg="space", who="P", props=[P("2600_fe0f", w="الغرب", x=300, y=640, size=260, anim="pulse"),
         P("1f504", w="بالعكس", x=780, y=700, size=240, anim="spin")], labels=[("من الغرب!", "الغرب", 540, 380)]),
    dict(shot="scene", bg="space", who="P", props=[P("1f40c", w="ببطء", x=540, y=720, size=320, anim="bob")],
         number=("لفة > سنة", "أطول", 540, 380, 120)),
    dict(shot="react", who="E", mood="smug", bg="burst2", sticker=("والجو؟", "والجو"),
         props=[P("1f60e", w="عامل", x=820, y=560, size=210, anim="bob")]),
    dict(shot="scene", bg="burst", who="P", props=[P("1f30b", w="حرارته", x=380, y=720, size=300, anim="shake"),
         P("1fae0", w="الرصاص", x=780, y=720, size=250, anim="pulse")], number=("٤٦٥°", "أربعمية", 540, 380, 150), kick="بيسيح"),
    dict(shot="react", who="E", mood="panic", bg="burst3", sticker=("راجعة!", "راجعة"),
         props=[P("1f6cc", w="أنام", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
