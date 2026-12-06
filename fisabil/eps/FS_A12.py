# -*- coding: utf-8 -*-
"""FS-A12 — لو بطّلت تنام خالص؟ (Set A). Facts: 1963-64, US student Randy Gardner stayed awake 264 h (~11 days)
under observation. He had microsleeps (brief involuntary sleep while 'awake'), then hallucinations, memory lapses
and confusion; he recovered after sleeping."""
from fs_auto import P, build, lines, music

_m, _c = music("Wallpaper")
EP = dict(code="FS-A12", kind="لو", title="لو بطّلت تنام خالص… هيحصلك إيه؟ 😵",
          hook="لو بطّلت تنام خالص؟", music=_m, credit=_c, lines=lines(
    ("E", "مش هنام تاني… النوم ده تضييع وقت!"),
    ("P", "فيه طالب أمريكاني عمل كده… حداشر يوم من غير نوم."),
    ("P", "وبعد يومين بس، مخه بدأ ينام لوحده لحظات… وهو صاحي."),
    ("E", "ينام وهو صاحي؟!"),
    ("P", "وبعدها بدأ يتخيّل حاجات مش موجودة… وينسى هو بيعمل إيه."),
    ("E", "خلاص… هنام دلوقتي، وصحّوني بعد حداشر يوم!"),
))
HEADER = "لو بطّلت تنام خالص؟"
TAIL = 1.4
CAPTION = "واحد فضل صاحي حداشر يوم من غير نوم… حصله إيه؟ 😵\n#فى_سبيل_العلم #لو #علوم #النوم"
PIN = "إنت آخرك تسهر كام ساعة؟ 😴👇"
BEATS = [
    dict(shot="hook", who="E", mood="angry", sticker=("مش هنام!", "هنام"),
         props=[P("2615", w=0, x=820, y=560, size=220, anim="shake")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f62b", w="طالب", x=540, y=700, size=320, anim="bob")],
         number=("١١ يوم", "حداشر", 540, 330, 120)),
    dict(shot="scene", bg="night", who="P", props=[P("1f9e0", w="مخه", x=380, y=660, size=260, anim="pulse"),
         P("1f634", w="ينام", x=760, y=660, size=240, anim="bob")]),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("وهو صاحي؟!", "صاحي"),
         props=[P("1f635_200d_1f4ab", w=0, x=820, y=560, size=200, anim="bob")]),
    dict(shot="scene", bg="night", who="P", props=[P("1f47b", w="يتخيّل", x=360, y=640, size=240, anim="bob"),
         P("1f914", w="وينسى", x=760, y=680, size=240, anim="shake")]),
    dict(shot="react", who="E", mood="happy", bg="burst3", sticker=("صحّوني بعد ١١ يوم!", "وصحّوني"),
         props=[P("1f634", w="هنام", x=820, y=560, size=220, anim="bob")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
