# -*- coding: utf-8 -*-
"""FS-A105 — بلوتو مكمّلش لفة واحدة من ساعة ما اكتشفناه! 🪐 (auto-storyboard from slate; visuals only, voice-ready).
One beat per spoken line; topical Noto emoji on the word it names; headline number slammed on screen;
curiosity-gap cover (HEADER), follow nudge after the payoff, open-loop pinned comment. Script = fisabil/slate."""
from fs_auto import P, build, lines, music

_m, _c = music("Monkeys_Spinning_Monkeys")
EP = dict(code="FS-A105", kind="معلومة", title="بلوتو مكمّلش لفة واحدة من ساعة ما اكتشفناه! 🪐", hook="بلوتو مكمّلش لفة واحدة من ساعة ما اكتشفناه",
          music=_m, credit=_c, lines=lines(
    ("E", "بلوتو بيلف حوالين الشمس في قد إيه؟"),
    ("P", "في حوالي مِيتين وتمانية وأربعين سنة!"),
    ("P", "واكتشفناه من أقل من مِيت سنة… يعني لسه مكمّلش لفة واحدة."),
    ("E", "يعني عيد ميلاده الأول لسه ماجاش؟"),
    ("P", "بالظبط… ومحدش فينا هيحضره."),
    ("E", "يبقى نسيبله التورتة في التلاجة!"),
))
HEADER = "بلوتو مكمّلش لفة واحدة من ساعة ما اكتشفناه"
TAIL = 2.2
NUDGE = "تابع «فى سبيل العلم» — معلومة غريبة كل يوم"
CAPTION = "بلوتو مكمّلش لفة واحدة من ساعة ما اكتشفناه! 🪐\nتابع «فى سبيل العلم» — معلومة غريبة كل يوم ✨\n#فى_سبيل_العلم #فضاء #فلك"
PIN = "بلوتو مكمّلش لفة واحدة من ساعة ما اكتشفناه… تخيّل! 👇"
BEATS = [
    dict(shot="hook", who="E", mood="shock", arms="point", sticker=("بلوتو بيلف حوالين", "بلوتو"), props=[P("1fa90", w=0, x=820, y=520, size=230, anim="pop")]),
    dict(shot="scene", who="P", bg="sky", kick="ميتين", number=("مِيتين", "ميتين", 540, 380, 120), props=[P("1fa90", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="scene", who="P", bg="burst2", props=[P("1fa90", w=0, x=380, y=720, size=250, anim="pulse")]),
    dict(shot="react", who="E", mood="shock", bg="burst3", sticker=("الأول لسه ماجاش", "يعني"), props=[P("1fa90", w=0, x=820, y=560, size=200, anim="pop")]),
    dict(shot="scene", who="P", bg="space", props=[P("1fa90", w=0, x=380, y=720, size=250, anim="pulse")], labels=[("بالظبط… ومحدش فينا هيحضره", "بالظبط…", 540, 380)]),
    dict(shot="react", who="E", mood="happy", arms="cheer", bg="burst3", end_sfx="boing", sticker=("التورتة في التلاجة", "يبقى"), confetti="يبقى", props=[P("1fa90", w=0, x=820, y=560, size=200, anim="pop")]),
]
SHOTS, TRANS, SFX, SCREEN_TEXT = build(EP, BEATS)
