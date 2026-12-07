# -*- coding: utf-8 -*-
"""FS-A54 — النور بيلف حوالين الأرض كام مرة وإنت بترمش؟ (Set A; Jan 29). Facts: light travels ~300,000 km/s; Earth's
circumference is ~40,000 km, so light could circle it ~7.5 times a second; a blink lasts ~0.3 s, about twice round.
Sunlight takes ~8 minutes 20 seconds to reach us, so we see the Sun as it was 8 minutes ago."""
from fs_auto import P, build, lines, music

_m, _c = music("Sneaky_Snitch")
EP = dict(code="FS-A54", kind="لو", title="النور بيلف حوالين الأرض كام مرة وإنت بترمش؟ 💡", hook="النور في رمشة عين؟",
          music=_m, credit=_c, lines=lines(
    ("E", "رمشة عيني دي… مفيش حاجة تسبقها!"),
    ("P", "النور بيلف حوالين الأرض سبع مرات ونص… في لحظة واحدة!"),
    ("P", "يعني النور بيلف الأرض مرتين… في رمشة واحدة!"),
    ("E", "طب ونور الشمس بيجيلنا في لحظة؟"),
    ("P", "لأ… بياخد تمن دقايق عشان يقطع المسافة دي كلها!"),
    ("E", "يعني الشمس اللي شايفاها دي… صورة قديمة؟!"),
))
HEADER = "النور في رمشة عين؟"
TAIL = 1.4
CAPTION = "رمشة عينك سريعة… بس النور أسرع منها بكتير! تفتكر بيلف حوالين الأرض كام مرة؟ 💡\n#فى_سبيل_العلم #لو #فيزيا #النور"
PIN = "ارمش دلوقتي… النور لف الأرض كام مرة؟ اكتبها 💡👇"
BEATS = [
    dict(shot="hook", who="E", mood="smug", arms="hips", sticker=("مفيش أسرع!", "تسبقها"),
         props=[P("1f441_fe0f", w=0, x=820, y=500, size=240, anim="pulse"), P("26a1", w="تسبقها", x=250, y=560, size=200, anim="shake")]),
    dict(shot="scene", bg="space", who="P", props=[P("1f4a1", w="النور", x=380, y=720, size=240, anim="pulse"),
         P("1f30d", w="الأرض", x=780, y=720, size=260, anim="spin")], number=("٧.٥ لفة", "سبع", 540, 380, 140)),
    dict(shot="scene", bg="space", who="P", props=[P("1f30d", w="الأرض", x=540, y=720, size=300, anim="spin")],
         number=("× ٢", "مرتين", 540, 380, 170), kick="رمشة"),
    dict(shot="react", who="E", mood="shock", bg="burst2", sticker=("والشمس؟", "الشمس"),
         props=[P("2600_fe0f", w="الشمس", x=820, y=560, size=220, anim="pulse")]),
    dict(shot="scene", bg="space", who="P", props=[P("2600_fe0f", w="بياخد", x=360, y=720, size=240, anim="pulse"),
         P("23f1_fe0f", w="دقايق", x=780, y=720, size=230, anim="spin")], number=("٨ دقايق", "تمن", 540, 380, 140)),
    dict(shot="react", who="E", mood="shock", arms="point", bg="burst3", sticker=("صورة قديمة!", "صورة"),
         props=[P("1f4f8", w="صورة", x=820, y=560, size=220, anim="pop"), P("2600_fe0f", w="الشمس", x=250, y=560, size=190, anim="pulse")],
         end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
