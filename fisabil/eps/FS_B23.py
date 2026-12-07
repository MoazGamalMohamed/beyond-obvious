# -*- coding: utf-8 -*-
"""FS-B23 — انفخ على إيدك (Set B, viewer self-experiment). Facts: your breath leaves at ~body temperature either
way. Blown through pursed lips it is a fast jet that drags in (entrains) lots of cooler room air and speeds
evaporation from your skin -> feels cold; a slow open-mouth 'haaa' arrives warm and moist."""
from fs_auto import P, build, lines, music

_m, _c = music("Quirky_Dog")
EP = dict(code="FS-B23", kind="ليه", title="انفخ على إيدك… ليه الهوا بيبقى ساقع مرة وسخن مرة؟ 🌬️",
          hook="ليه نفخك ساقع وسخن؟", music=_m, credit=_c, lines=lines(
    ("E", "انفخ على إيدك… الهوا تلج!"),
    ("E", "ولو قلت هاه… الهوا سخن؟! إزاي من نَفْس البق؟"),
    ("P", "الهوا اللي طالع من بقك هو هو… سخن زي جسمك."),
    ("P", "لما تنفخ بسرعة… النفخة بتشد معاها هوا الأوضة."),
    ("P", "ولما تفتح بقك… الهوا بيطلع بالراحة، ويوصل لإيدك سخن."),
    ("E", "جرّبها دلوقتي على إيدك… واكتبلنا حسيت بإيه!"),
))
HEADER = "ليه نفخك ساقع وسخن؟"
TAIL = 1.4
CAPTION = "جرّب دلوقتي: انفخ على إيدك… وبعدين قول هاه. ليه الفرق؟ 🌬️\n#فى_سبيل_العلم #جرّب #علوم #فيزياء"
PIN = "جرّبت؟ حسيت بالفرق؟ 🌬️👇"
BEATS = [
    dict(shot="hook", who="E", mood="inhale", sticker=("تلج!", "تلج"),
         props=[P("1f32c_fe0f", w="انفخ", x=820, y=520, size=220, anim="fly"), P("270b", w="إيدك", x=280, y=580, size=200, anim="pop")]),
    dict(shot="scene", bg="sky", who="E", props=[P("1f976", w="هاه", x=360, y=660, size=220, anim="pop"),
         P("1f975", w="سخن", x=760, y=660, size=220, anim="pop")], labels=[("نَفْس البق؟", "البق", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f62e_200d_1f4a8", w="بقك", x=560, y=680, size=300, anim="pulse")],
         labels=[("سخن زي جسمك", "جسمك", 540, 330)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f32c_fe0f", w="تنفخ", x=380, y=640, size=240, anim="fly"),
         P("2744_fe0f", w="الأوضة", x=780, y=640, size=200, anim="spin")],
         labels=[("هوا الأوضة أبرد", "الأوضة", 540, 360)]),
    dict(shot="scene", bg="sky", who="P", props=[P("1f62e", w="تفتح", x=380, y=660, size=240, anim="pop"),
         P("270b", w="لإيدك", x=780, y=660, size=220, anim="pulse")], labels=[("بالراحة = سخن", "بالراحة", 540, 360)]),
    dict(shot="react", who="E", mood="happy", arms="point", bg="burst3", sticker=("جرّبها!", "جرّبها"),
         props=[P("270b", w="إيدك", x=820, y=560, size=200, anim="shake")], end_sfx="boing"),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
