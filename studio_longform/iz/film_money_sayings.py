# -*- coding: utf-8 -*-
"""Idiom Zoo long-form (Wed Feb 17 2027) - "Does Money Really Burn a Hole in Your Pocket? Money Sayings Put to the Test"
(1920x1080, 30 fps). Bruno has birthday money and a plan (sausages, obviously); Kiki tests nine money sayings while he
tries to spend it. It ends with Bruno spending it on someone else, which turns out to be saying number nine.

Same engine and look as the other Idiom Zoo films (film_animal_sayings.py); shared props from film_body_sayings.py.

Facts used (kept conservative; checked Dec 2026):
 1 People spend more with a card than with cash: Prelec & Simester, Marketing Letters 2001 ("Always leave home without
   it"): in a sealed-bid auction for sold-out basketball tickets, people told to pay by credit card bid up to about
   twice as much as people told to pay in cash. Paying in cash "hurts" more.                -> TRUE
 2 Money doesn't grow on trees: US banknote paper is 75 % cotton and 25 % linen (US Bureau of Engraving and
   Printing); cotton and flax are plants, but not trees; many countries (UK, Canada, Australia) now print on
   plastic (polymer).                                                                           -> MOSTLY TRUE
 3 "In mint condition" comes from brand-new coins: a mint is the factory where coins are struck; a coin straight
   from the mint has no wear at all (Merriam-Webster; Etymonline, mint from Latin moneta).      -> TRUE
 4 "Pay through the nose" came from a Viking nose tax: a popular story (Danes slitting the noses of Irish people who
   didn't pay); no historical record supports it, and the phrase is first recorded in the 1600s, centuries later
   (Phrase Finder; Oxford English Dictionary, first use 1672).                                  -> MYTH
 5 Biting a coin tells you if it's real gold: pure gold is soft (Mohs ~2.5, tooth enamel ~5), so a bite can dent
   it; but lead (Mohs ~1.5) dents too, old fakes were gold-plated lead, and most gold coins are harder 22-carat
   alloys. A dent proves very little.                                                           -> MOSTLY MYTH
 6 Roman soldiers were paid in salt: "salary" does come from Latin salarium (from sal, salt), but there is no ancient
   record of soldiers being paid in salt; the word's exact origin is unclear (Etymonline; Peter Gainsford 2016).
                                                                                                  -> MOSTLY MYTH
 7 The first coins were made more than 2,600 years ago: Lydia (in today's Turkey), about 600 BC or a little before,
   lumps of electrum (natural gold-silver mix) stamped with a lion's head; King Croesus (reigned c. 560-546 BC) is
   credited with the first pure gold and silver coins (British Museum).                        -> TRUE
 8 Benjamin Franklin said "a penny saved is a penny earned": his Poor Richard's Almanack (1737) has "A penny saved
   is two pence clear"; George Herbert's collection (1640) already had "A penny spar'd is twice got"; the modern
   wording came later.                                                                           -> MOSTLY MYTH
 9 Spending money on others makes you happier: Dunn, Aknin & Norton, Science 2008: people given $5 or $20 to spend
   by 5 pm were happier at the end of the day if they had spent it on someone else; the amount didn't matter.
                                                                                                  -> TRUE
No voiced grunts or interjections: every line is a real sentence; pings, rustles and cash-register dings are SFX.

  python film_money_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                       # shared props (also wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, stars_ring, cam_base, big_text, sub_text, show, rrect,
                                 IZ, C, LT, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, heart, win, food, RED

SLUG = "IdiomZoo_Money_Sayings_Put_to_the_Test"
NEXT_TEASE = "Next Wednesday: were sailors really three sheets to the wind?"
GOLD = (1.0, 0.82, 0.25)
GOLD_D = (0.80, 0.58, 0.10)
SILVER = (0.80, 0.82, 0.86)
NOTE = (0.62, 0.84, 0.62)
GREEN = (0.35, 0.72, 0.42)
BLUE = (0.35, 0.55, 0.90)

SEGMENTS = [
    dict(key="intro", set="day", music="Carefree", chapter="Is it true?", beats=[
        A("open", 1.4),
        K("Bruno, why are you so excited?", "sly", pad=0.2),
        B("It's my birthday money! Grandma sent me five shiny coins and a banknote.", "excited", act="cash", pad=0.2),
        K("Wow. What are you going to do with it?", "happy", pad=0.1),
        B("Spend it. All of it. Right now. On sausages.", "excited", act="spend", pad=0.3),
        K("Well, before you do, today we're putting nine money sayings to the test.", "wise", pad=0.1),
        A("montage", 4.4),
        K("Some are true. Some are total myths. Guess along, and keep score!", "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="card", set="town", music="Life_of_Riley", n=1, chapter="1. Card or cash",
         saying="PEOPLE SPEND MORE WITH A CARD THAN WITH CASH", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number one. People spend more when they pay with a card than with cash. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Money is money. A sausage costs the same either way.", "happy", pad=0.2),
        K("In two thousand and one, two researchers at MIT ran an auction for sold-out basketball tickets.", "wise",
          act="auction", chip="AN AUCTION FOR TICKETS"),
        K("Half the people were told they'd pay with cash. The other half, with a credit card.", "wise",
          act="split", chip="CASH OR CARD?"),
        K("The card group offered up to about twice as much money, for exactly the same tickets!", "happy",
          act="double", chip="UP TO TWICE AS MUCH"),
        K("Handing over real coins feels like losing something. Tapping a card hardly feels like paying at all.", "wise",
          chip="CASH FEELS LIKE LOSING"),
        K("Shops know this too. It's one reason they're so happy when you pay by card.", "sly"),
        B("So I should only pay in coins, and keep my sausage money longer.", "happy", act="clutch", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when money burns a hole in your pocket, you can't wait to spend it.", "wise", act="idiom",
          idiom=("money burns a hole in your pocket", "you can't wait to spend it")),
        A("out", 0.9),
    ]),
    dict(key="trees", set="meadow", music="Monkeys_Spinning_Monkeys", n=2, chapter="2. Money trees",
         saying="MONEY DOESN'T GROW ON TREES", verdict="MOSTLY_TRUE", beats=[
        A("in", 0.8),
        K("Saying number two. Money doesn't grow on trees. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! I'm going to plant a coin, and grow a money tree.", "excited", act="plant", pad=0.2),
        A("dig", 1.6),
        K("No tree, Bruno. But here's a surprise. American banknotes aren't really made of paper.", "sly",
          act="note", chip="NOT REALLY PAPER"),
        K("They're three quarters cotton and one quarter linen, and both of those come from plants.", "wise",
          act="cotton", chip="75% COTTON, 25% LINEN"),
        K("But cotton and flax are bushy plants, not trees. And many countries now print their money on plastic.", "wise",
          act="plastic", chip="SOME MONEY IS PLASTIC"),
        K("That's why banknotes are so tough. A dollar bill can be folded back and forth thousands of times before it tears.",
          "happy", chip="THOUSANDS OF FOLDS"),
        B("So money grows on bushes. That's nearly a tree.", "happy", act="bush", pad=0.2),
        K("Mostly true!", "happy", act="stamp", verdict="MOSTLY_TRUE", pad=0.9),
        K("So when someone says money doesn't grow on trees, they mean money is hard to get, so don't waste it.", "wise",
          act="idiom", idiom=("money doesn't grow on trees", "money is hard to get, so don't waste it")),
        A("out", 0.9),
    ]),
    dict(key="mint", set="kitchen", music="Fluffing_a_Duck", n=3, chapter="3. Mint condition",
         saying="'IN MINT CONDITION' COMES FROM BRAND-NEW COINS", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number three. In mint condition comes from brand-new coins. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Mint is a plant. My coins are in mint condition because I washed them with mint leaves.", "happy",
          act="leaves", pad=0.2),
        K("A different mint, Bruno. A mint is also the factory where coins are made.", "wise",
          act="factory", chip="A MINT = A COIN FACTORY"),
        K("A big press stamps the picture onto a plain metal disc, with a force of many tonnes.", "wise",
          act="press", chip="STAMPED IN A PRESS"),
        K("A coin straight from the mint has never been in a pocket. Not one scratch.", "happy",
          act="shine", chip="NOT ONE SCRATCH"),
        K("Both meanings come from the same old Latin word, moneta, which also gave us the word money.", "wise",
          chip="MONETA: MINT AND MONEY"),
        B("My coins smell minty and look minty. Double mint.", "happy", act="sniff", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So something in mint condition looks as good as new.", "wise", act="idiom",
          idiom=("in mint condition", "as good as new")),
        A("out", 0.9),
    ]),
    dict(key="nose", set="dusk", music="Sneaky_Snitch", n=4, chapter="4. Through the nose",
         saying="'PAY THROUGH THE NOSE' CAME FROM A VIKING NOSE TAX", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number four. Pay through the nose came from a Viking nose tax. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! A Viking taxman grabbed your nose until you paid. I'm protecting mine.", "shock", act="cover", pad=0.2),
        K("That's the story people tell. Vikings punished anyone who didn't pay by cutting their nose.", "sly",
          act="story", chip="THE STORY"),
        K("But historians have found no record of a nose tax, anywhere.", "wise", act="norecord", chip="NO RECORD AT ALL"),
        K("And the saying first turns up in writing in the sixteen hundreds, hundreds of years after the Vikings.", "wise",
          act="timeline", chip="FIRST WRITTEN: 1600s"),
        K("Nobody knows for sure where it came from. The Viking tale was probably made up later, to explain it.", "happy",
          chip="A TALE TO EXPLAIN IT"),
        B("So my nose is safe.", "happy", act="phew", pad=0.2),
        K("Myth!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So to pay through the nose means to pay far too much for something.", "wise", act="idiom",
          idiom=("pay through the nose", "to pay far too much for something")),
        A("out", 0.9),
    ]),
    dict(key="bite", set="room", music="Quirky_Dog", n=5, chapter="5. The gold bite",
         saying="BITING A COIN TELLS YOU IF IT'S REAL GOLD", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number five. Biting a coin tells you if it's real gold. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! I'll test mine. Grandma's coins could be pirate gold.", "excited", act="chomp", pad=0.2),
        K("Pure gold is quite soft. Softer than your teeth. So a bite can leave a little dent.", "wise",
          act="soft", chip="PURE GOLD IS SOFT"),
        K("It's so soft that it can be hammered into gold leaf, a sheet far thinner than a human hair.", "happy",
          chip="GOLD LEAF: THINNER THAN A HAIR"),
        K("But lead is even softer, and old fake coins were often lead with a thin gold coat.", "sly",
          act="lead", chip="LEAD DENTS TOO"),
        K("And most real gold coins are mixed with a little copper to make them harder. They don't dent at all.", "wise",
          act="alloy", chip="REAL COINS: HARDER MIX"),
        K("So a dent proves almost nothing. Experts weigh and measure coins instead.", "happy",
          chip="EXPERTS WEIGH THEM"),
        B("And mine are chocolate coins. That explains the taste.", "happy", act="choc", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So someone who is as good as gold is very well behaved.", "wise", act="idiom",
          idiom=("as good as gold", "very well behaved")),
        K("Enjoying the quiz? Follow Idiom Zoo, because there's a brand new film every Wednesday.", "happy", act="follow",
          chip="FOLLOW: NEW FILM EVERY WEDNESDAY", pad=0.2),
        A("out", 0.9),
    ]),
    dict(key="salt", set="river", music="Investigations", n=6, chapter="6. Paid in salt",
         saying="ROMAN SOLDIERS WERE PAID IN SALT", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number six. Roman soldiers were paid in salt. True, or myth?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("True! Salt is delicious. I'd work for salty sausages.", "excited", act="march", pad=0.2),
        K("Here's the true part. The word salary comes from an old Latin word, salarium, and sal means salt.", "wise",
          act="word", chip="SAL = SALT"),
        K("But there's no ancient record of soldiers being handed salt instead of pay.", "wise",
          act="pay", chip="PAID IN COINS"),
        K("Salt really was precious back then. It kept meat and fish from going bad, long before fridges.", "happy",
          chip="SALT KEPT FOOD FRESH"),
        K("Roman soldiers were paid in coins. The salt story was most likely made up much later, to explain the word.",
          "happy", act="coins", chip="SALT STORY: MADE UP LATER"),
        B("So I can't pay for sausages with salt.", "sad", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So someone who is worth their salt is good at their job.", "wise", act="idiom",
          idiom=("worth your salt", "good at your job")),
        A("out", 0.9),
    ]),
    dict(key="coins", set="meadow", music="Wallpaper", n=7, chapter="7. The first coins",
         saying="THE FIRST COINS WERE MADE MORE THAN 2,600 YEARS AGO", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven. The first coins were made more than two thousand six hundred years ago. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Coins were invented by my grandma. She has loads.", "happy", pad=0.2),
        K("Long ago, in a kingdom called Lydia, in what is now Turkey, people made the first coins.", "wise",
          act="lydia", chip="LYDIA, NOW IN TURKEY"),
        K("Before coins, people swapped things, or weighed out bits of metal every single time they bought something.",
          "wise", chip="BEFORE COINS: SWAPS"),
        K("They were little lumps of a natural gold and silver mix, stamped with a lion's head.", "wise",
          act="lion", chip="STAMPED WITH A LION"),
        K("That was around six hundred years before the year one. More than two thousand six hundred years ago.", "happy",
          act="years", chip="ABOUT 600 BC"),
        K("A later king of Lydia, Croesus, made coins of pure gold and pure silver. He became famous for being rich.", "wise",
          act="king", chip="KING CROESUS"),
        B("Grandma, you're not as old as Lydia.", "happy", pad=0.2),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So someone as rich as Croesus is very, very rich.", "wise", act="idiom",
          idiom=("as rich as Croesus", "very, very rich")),
        A("out", 0.9),
    ]),
    dict(key="penny", set="town", music="Life_of_Riley", n=8, chapter="8. A penny saved",
         saying="BENJAMIN FRANKLIN SAID 'A PENNY SAVED IS A PENNY EARNED'", verdict="MOSTLY_MYTH", beats=[
        A("in", 0.8),
        K("Saying number eight. Benjamin Franklin said, a penny saved is a penny earned. True, or myth?", "sly",
          act="card", pad=0.1),
        A("guess", GUESS),
        B("True! He's the man on the hundred dollar bill. He knows money.", "excited", pad=0.2),
        K("He really is. And because his face is on all that money, people love to say he said every money saying.", "sly"),
        K("Franklin did write about saving. In seventeen thirty seven, in his almanac, he wrote:", "wise",
          act="almanac", chip="FRANKLIN, 1737"),
        K("A penny saved is two pence clear. Close, but not quite the same.", "sly", act="quote", chip="'TWO PENCE CLEAR'"),
        K("And an even older book from sixteen forty already had: a penny spared is twice got.", "wise",
          act="older", chip="1640: 'TWICE GOT'"),
        K("The words we say today came later. Franklin just gets the credit.", "happy", chip="FRANKLIN GETS THE CREDIT"),
        B("I'll save one penny. Just one. For later.", "happy", act="save", pad=0.2),
        K("Mostly myth!", "happy", act="stamp", verdict="MOSTLY_MYTH", pad=0.9),
        K("So a penny saved is a penny earned means saving money is as good as earning it.", "wise", act="idiom",
          idiom=("a penny saved is a penny earned", "saving money is as good as earning it")),
        A("out", 0.9),
    ]),
    dict(key="give", set="river", music="Carefree", n=9, chapter="9. Spend it on others",
         saying="SPENDING MONEY ON OTHERS MAKES YOU HAPPIER", verdict="TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine. Spending money on other people makes you happier than spending it on yourself. True, or myth?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Myth! Sausages for me make me very happy.", "happy", pad=0.2),
        K("In two thousand and eight, scientists gave people an envelope with some money in it.", "wise",
          act="envelope", chip="AN ENVELOPE OF MONEY"),
        K("Some had to spend it on themselves by five o'clock. Others had to spend it on someone else.", "wise",
          act="groups", chip="ON YOU, OR ON OTHERS"),
        K("At the end of the day, the people who spent it on others were happier. And it didn't matter how much it was.",
          "happy", act="happier", chip="OTHERS: HAPPIER"),
        B("Even a little bit?", "shock", pad=0.1),
        K("Even a little bit.", "happy", pad=0.2),
        K("Even small things count, like buying a friend a snack.", "wise", chip="SMALL GIFTS COUNT"),
        K("True!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So when people say it's better to give than to receive, science agrees, at least a little.", "wise",
          act="idiom", idiom=("it's better to give than to receive", "giving makes you happier than getting")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="day", music="Carefree", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's four true, one mostly true, one myth, and three mostly myths. How many did you get right? Tell us in the comments!",
          "happy", act="cta", pad=0.3),
        B("I got all of them right!", "excited"),
        K("Bruno. You got none of them.", "sly", pad=0.3),
        A("last", 0.6),
        B("Kiki, I spent my birthday money. I bought you a cake.", "happy", act="give"),
        K("Bruno! That's so kind. And I bet you feel happier now.", "happy", pad=0.1),
        B("I do. I'd feel even happier with a slice.", "happy", act="slice", pad=0.3),
        A("end", 3.6),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("chirp", 0.3, None)], "cash": [("coin", 0.2, None), ("coin", 0.45, None), ("coin", 0.7, None)],
    "spend": [("boing", 0.1, 0.5)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "auction": [("bell", 0.3, None)], "double": [("till", 0.3, None)], "clutch": [("coin", 0.2, None)],
    "plant": [("plop", 0.5, None)], "dig": [("swish", 0.2, None), ("plop", 1.0, None)], "bush": [("sparkle", 0.2, 0.6)],
    "leaves": [("swish", 0.3, None)], "press": [("bump", 0.6, None), ("coin", 0.8, None)], "shine": [("sparkle", 0.2, 0.7)],
    "cover": [("boing", 0.2, 0.5)], "norecord": [("dundun", 0.0, None)], "phew": [("sparkle", 0.2, 0.5)],
    "chomp": [("crunch", 0.5, None)], "lead": [("bump", 0.4, None)], "choc": [("crunch", 0.2, None)],
    "march": [("tick2", 0.2 + 0.35 * i, None) for i in range(5)], "coins": [("coin", 0.3, None), ("coin", 0.6, None)],
    "lion": [("coin", 0.4, None)], "king": [("sparkle", 0.3, 0.7)],
    "almanac": [("swish", 0.3, None)], "save": [("coin", 0.4, None)],
    "envelope": [("swish", 0.3, None)], "happier": [("sparkle", 0.6, 0.6)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)], "give": [("sparkle", 0.3, 0.6)],
    "end": [("ding", 0.2, None)],
}


def sfx(kind, dur=None):
    SR = E.SR
    if kind in ("coin", "till"):                    # a metallic ping; "till" = ping + a cash-register drawer thunk
        d = dur or (0.6 if kind == "coin" else 0.9); n = int(SR * d); t = np.arange(n) / SR
        x = (np.sin(2 * np.pi * 2350 * t) + 0.6 * np.sin(2 * np.pi * 3720 * t) + 0.3 * np.sin(2 * np.pi * 5100 * t)) * np.exp(-t * 9)
        if kind == "till":
            x = x + 0.9 * np.sin(2 * np.pi * 1320 * t) * np.exp(-t * 6)
            tt = t - 0.35; m = tt >= 0
            x = x + m * np.sin(2 * np.pi * 90 * t) * np.exp(-np.clip(tt, 0, None) * 25) * 1.2
        return (x * 0.22).astype(np.float32)
    return BS.sfx(kind, dur)


# ================================================================== props (world space unless noted)
def coin(c, x, y, r=34, col=GOLD, a=1.0, mark="IZ", edge=None, tilt=1.0, dent=0.0):
    """A coin; tilt < 1 squashes it (spinning); dent draws a little tooth mark."""
    c.save(); c.translate(x, y); c.scale(max(0.08, tilt), 1.0)
    dk = tuple(v * 0.75 for v in col)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(max(3, r * 0.1)); c.stroke()
    c.arc(0, 0, r * 0.74, 0, 2 * math.pi); c.set_source_rgba(*dk, a); c.set_line_width(max(2, r * 0.06)); c.stroke()
    if mark and r >= 22 and tilt > 0.5:
        c.select_font_face("Anton"); c.set_font_size(r * 0.8); ext = c.text_extents(mark)
        c.move_to(-ext.x_advance / 2, r * 0.28); c.set_source_rgba(*dk, a); show(c, mark)
    if dent > 0:
        for k in range(3):
            c.arc(r * 0.55 + k * 4, -r * 0.55 + k * 10, r * 0.12 * dent, 0, 2 * math.pi)
        c.set_source_rgba(*dk, a); c.fill()
    c.restore()

def banknote(c, x, y, s=1.0, rot=0.0, a=1.0, col=NOTE, txt="10"):
    """A made-up Idiom Zoo banknote (no real currency design)."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -110, -55, 220, 110, 10); c.set_source_rgba(*col, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    rrect(c, -96, -42, 192, 84, 8); c.set_source_rgba(*(v * 0.8 for v in col), a); c.set_line_width(3); c.stroke()
    c.arc(0, 0, 26, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6 * a); c.fill()
    c.select_font_face("Anton"); c.set_font_size(36)
    for sx in (-1, 1):
        ext = c.text_extents(txt); c.move_to(sx * 66 - ext.x_advance / 2, 13); c.set_source_rgba(*INK, a); show(c, txt)
    c.restore()

def paycard(c, x, y, s=1.0, rot=0.0, a=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    rrect(c, -100, -62, 200, 124, 14); c.set_source_rgba(*BLUE, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    rrect(c, -78, -30, 44, 34, 6); c.set_source_rgba(*GOLD, a); c.fill()
    c.rectangle(-78, 26, 156, 10); c.set_source_rgba(1, 1, 1, 0.7 * a); c.fill()
    c.restore()

def plant_cotton(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.35, 0.55, 0.25, a); c.set_line_width(8)
    for dx, h in ((-40, 140), (0, 190), (40, 150)):
        c.move_to(0, 0); c.line_to(dx, -h); c.stroke()
        for k in range(4):
            c.arc(dx + (-14 if k % 2 else 14), -h + 18 * k - 8, 18, 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, a); c.fill(); c.set_source_rgba(0.35, 0.55, 0.25, a)
    c.restore()

def mint_leaves(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, ang in enumerate((-0.7, 0.0, 0.7)):
        c.save(); c.rotate(ang); ell(c, 0, -40, 20, 42); c.set_source_rgba(0.30, 0.70, 0.38, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        c.move_to(0, -4); c.line_to(0, -76); c.stroke(); c.restore()
    c.restore()

def viking_helmet(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 60, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgba(*SILVER, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    for sx in (-1, 1):
        c.move_to(sx * 55, -20); c.curve_to(sx * 90, -30, sx * 100, -70, sx * 85, -100)
        c.curve_to(sx * 80, -70, sx * 70, -45, sx * 50, -38); c.close_path()
        c.set_source_rgba(0.98, 0.94, 0.84, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
    c.restore()

def gift(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -60, -50, 120, 100, 10); c.set_source_rgba(0.95, 0.45, 0.55, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.rectangle(-10, -50, 20, 100); c.set_source_rgba(*GOLD, a); c.fill()
    for sx in (-1, 1):
        ell(c, sx * 22, -62, 22, 14); c.set_source_rgba(*GOLD, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    c.restore()

def coins_float(c, x, y, T, n=5, a=1.0, spread=120):
    for i in range(n):
        q = (T * 0.5 + i / n) % 1
        coin(c, x + spread * math.sin(i * 2.1 + T), y - 160 * q, 18, a=a * (1 - q), mark=None, tilt=abs(math.cos(T * 3 + i)))

def during(s, act):
    b = B_(s, act)
    return b["t0"] <= s.t < b["t1"]

def money_in_paw(c, s, bob, n=5, note=True, k=1.0):
    """Bruno's birthday money held up: a banknote and a fan of coins."""
    if note: banknote(c, BX + 120, GY - 300 + bob, 0.7 * k, rot=-0.15)
    for i in range(n):
        coin(c, BX + 70 + 34 * i, GY - 230 + bob - 10 * math.sin(i), 22 * k, mark=None)

# ---------- intro (day)
def w_intro(c, s):
    t = s.t; sp = B_(s, "spend")
    zoom = 1.0 + 0.08 * ease(prog(t, sp["t0"], sp["t0"] + 0.3)) * (1 - ease(prog(t, sp["t1"], sp["t1"] + 0.6)))
    camx, zoom = cam_base(s, 100 * (1 - ease(prog(t, 0, 2.2))), zoom)
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; T = s.T
    cs, sp = B_(s, "cash"), B_(s, "spend")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= cs["t0"] else None)
    if t >= cs["t0"]:
        money_in_paw(c, s, bob, k=back(prog(t, cs["t0"], cs["t0"] + 0.5)))
    if t >= sp["t0"]:
        for i in range(3): food(c, "sausage", BX + 60 + 90 * i, GY - 470 - 30 * math.sin(T * 3 + i), 0.5)
    kiki(c, s, KX, look=(1, 0))

def montage_money(c, who, T):
    if who == "card":
        paycard(c, W / 2 - 200, 640, 1.6, rot=-0.1); coin(c, W / 2 + 220, 640, 90)
    elif who == "trees":
        c.set_source_rgba(0.45, 0.30, 0.18, 1); c.rectangle(W / 2 - 25, 560, 50, 240); c.fill()
        ell(c, W / 2, 500, 200, 150); c.set_source_rgba(0.35, 0.65, 0.35, 1); c.fill()
        for i in range(6): banknote(c, W / 2 - 150 + 60 * i, 470 + 40 * math.sin(i * 1.7 + T), 0.35, rot=0.3 * math.sin(i + T))
    elif who == "nose":
        viking_helmet(c, W / 2, 620, 2.0)
    elif who == "bite":
        coin(c, W / 2, 640, 150, dent=1.0 + 0.2 * math.sin(T * 4))
    elif who == "coins":
        coin(c, W / 2, 640, 150, col=(0.92, 0.78, 0.42), mark="ROAR")
    else:
        gift(c, W / 2, 660, 2.0); coins_float(c, W / 2, 520, T, n=6, spread=200)

# ---------- 1 card or cash (town)
def w_card(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_card(c, s)

def _w_card(c, s):
    t = s.t; T = s.T
    cl = B_(s, "clutch")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= cl["t0"] else None)
    if t >= cl["t0"]:
        money_in_paw(c, s, bob, n=5, note=False, k=1.0)
    kiki(c, s, KX, look=(1, 0))

def card_overlay(c, s):
    t = s.t
    au, sp, db = B_(s, "auction"), B_(s, "split"), B_(s, "double")
    if not (au["t0"] <= t < db["t1"] + 2.0): return
    a = win(s, "auction", "double", e1=2.0)
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHAT PEOPLE OFFERED")
    if t < sp["t0"]:
        rrect(c, x0 + 180, y0 + 130, 300, 160, 16); c.set_source_rgba(1.0, 0.86, 0.45, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        label(c, "TICKET", x0 + 330, y0 + 225, 54, a=a)
        label(c, "SOLD OUT GAME", x0 + 330, y0 + 360, 34, a=a, col=RED)
        return
    base = y0 + 320
    for j, (lab, v, col) in enumerate((("CASH", 1.0, GREEN), ("CARD", 2.0, BLUE))):
        q = ease(prog(t, sp["t0"] + 0.3 + 0.4 * j, sp["t0"] + 1.0 + 0.4 * j))
        if q <= 0: continue
        x = x0 + 200 + 260 * j
        hh = 95 * (1 + (v - 1) * ease(prog(t, db["t0"] + 0.2, db["t0"] + 1.0))) if (j == 1 and t >= db["t0"]) else 95
        rrect(c, x - 70, base - hh * q, 140, hh * q, 14); c.set_source_rgba(*col, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        label(c, lab, x, base + 42, 38, a=a * q)
        if j == 0: coin(c, x, base - hh * q - 40, 26, a=a * q, mark=None)
        else: paycard(c, x, base - hh * q - 50, 0.4, a=a * q)
    if t >= db["t0"]:
        q = ease(prog(t, db["t0"] + 0.8, db["t0"] + 1.3))
        label(c, "UP TO 2X", x0 + 200, y0 + 105, 46, a=a * q, col=RED)
    label(c, "PRELEC & SIMESTER, 2001", x0 + w / 2, y0 + h - 22, 24, a=a, col=(0.4, 0.4, 0.45))

# ---------- 2 money trees (meadow)
def w_trees(c, s):
    t = s.t; dg = B_(s, "dig")
    k = ease(prog(t, dg["t0"], dg["t0"] + 0.4)) * (1 - ease(prog(t, dg["t1"] + 0.6, dg["t1"] + 1.2)))
    camx, zoom = cam_base(s, 60 * k, 1.0 + 0.1 * k)
    return camx, zoom, lambda: _w_trees(c, s)

def _w_trees(c, s):
    t = s.t; T = s.T
    pl, dg, bu = B_(s, "plant"), B_(s, "dig"), B_(s, "bush")
    hx = BX + 170
    if t >= dg["t0"]:
        ell(c, hx, GY - 6, 60, 14); c.set_source_rgba(0.40, 0.28, 0.16, 1); c.fill()
    if t >= dg["t0"] + 0.9:                                   # a sad little sprout, no money on it
        q = ease(prog(t, dg["t0"] + 0.9, dg["t0"] + 1.5))
        c.set_source_rgba(0.35, 0.60, 0.30, 1); c.set_line_width(6); c.move_to(hx, GY - 8); c.line_to(hx, GY - 8 - 50 * q); c.stroke()
        ell(c, hx - 14, GY - 8 - 50 * q, 14 * q, 7 * q); ell(c, hx + 14, GY - 8 - 50 * q, 14 * q, 7 * q)
        c.set_source_rgba(0.40, 0.72, 0.35, 1); c.fill()
    if t >= bu["t0"]:
        plant_cotton(c, KX - 260, GY, 1.0 * back(prog(t, bu["t0"], bu["t0"] + 0.5)))
    bob = dog_bob(s, mouth(s, "bruno"))
    digging = during(s, "dig")
    bruno(c, s, BX, look=(1, 0) if digging else (-1, 0), pose="present" if (pl["t0"] <= t < dg["t0"]) else None)
    if pl["t0"] <= t < dg["t0"] + 0.5:
        coin(c, lerp(BX + 110, hx, ease(prog(t, dg["t0"], dg["t0"] + 0.5))), lerp(GY - 230 + bob, GY - 10, ease(prog(t, dg["t0"], dg["t0"] + 0.5))), 22, mark=None)
    if digging: dust(c, hx, GY - 10, t, dg["t0"], dg["t0"] + 0.9, 7)
    kiki(c, s, KX, look=(1, 0))

def trees_overlay(c, s):
    t = s.t
    nt, ct, pl = B_(s, "note"), B_(s, "cotton"), B_(s, "plastic")
    if not (nt["t0"] <= t < pl["t1"] + 0.3): return
    a = win(s, "note", "plastic")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHAT A US BANKNOTE IS MADE OF")
    banknote(c, x0 + 170, y0 + 150, 0.9, a=a)
    if t >= ct["t0"]:
        q = ease(prog(t, ct["t0"] + 0.2, ct["t0"] + 1.2))
        cx, cy, r = x0 + 170, y0 + 330, 80
        c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.75 * q); c.close_path()
        c.set_source_rgba(1, 1, 1, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
        if q >= 1:
            c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2 + 2 * math.pi * 0.75, 3 * math.pi / 2); c.close_path()
            c.set_source_rgba(0.75, 0.65, 0.45, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.stroke()
        label(c, "75% COTTON", x0 + 450, y0 + 300, 40, a=a * q, col=INK)
        label(c, "25% LINEN", x0 + 450, y0 + 360, 40, a=a * q, col=(0.6, 0.45, 0.2))
    if t >= pl["t0"]:
        q = ease(prog(t, pl["t0"] + 0.2, pl["t0"] + 0.8))
        rrect(c, x0 + 330, y0 + 90, 280, 120, 14); c.set_source_rgba(0.75, 0.88, 1.0, a * q * 0.9); c.fill_preserve()
        c.set_source_rgba(*INK, a * q); c.set_line_width(4); c.stroke()
        label(c, "PLASTIC MONEY:", x0 + 470, y0 + 140, 30, a=a * q)
        label(c, "UK, CANADA, AUSTRALIA", x0 + 470, y0 + 185, 26, a=a * q, col=BLUE)

# ---------- 3 mint condition (kitchen)
def w_mint(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_mint(c, s)

def _w_mint(c, s):
    t = s.t; T = s.T
    lv, sn = B_(s, "leaves"), B_(s, "sniff")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= lv["t0"] else None)
    if t >= lv["t0"]:
        mint_leaves(c, BX + 120, GY - 260 + bob, 0.9)
        for i in range(3): coin(c, BX + 80 + 40 * i, GY - 200 + bob, 20, mark=None)
    if t >= sn["t0"]:
        for i in range(4):
            q = ((T * 0.8) + i / 4) % 1
            c.arc(BX + 120 + 30 * math.sin(i * 2 + T * 2), GY - 300 - 120 * q, 8, 0, 2 * math.pi)
            c.set_source_rgba(0.55, 0.90, 0.65, 1 - q); c.fill()
    kiki(c, s, KX, look=(1, 0))

def mint_overlay(c, s):
    t = s.t; T = s.T
    fa, pr, sh = B_(s, "factory"), B_(s, "press"), B_(s, "shine")
    if not (fa["t0"] <= t < sh["t1"] + 0.3): return
    a = win(s, "factory", "shine")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="INSIDE A MINT")
    px = x0 + 330
    # the press: a heavy block that slams down on a blank
    down = 0.0
    if t >= pr["t0"]:
        ph = (t - pr["t0"]) % 1.6
        down = ease(prog(ph, 0.2, 0.45)) * (1 - ease(prog(ph, 0.7, 1.1)))
    py = y0 + 110 + 90 * down
    rrect(c, px - 90, py - 50, 180, 90, 10); c.set_source_rgba(0.45, 0.48, 0.55, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    c.rectangle(px - 15, y0 + 40, 30, py - 50 - (y0 + 40)); c.set_source_rgba(0.35, 0.38, 0.45, a); c.fill()
    c.rectangle(px - 150, y0 + 300, 300, 26); c.set_source_rgba(0.45, 0.48, 0.55, a); c.fill()
    struck = t >= pr["t0"] + 0.45
    coin(c, px, y0 + 270, 46, col=GOLD if struck else (0.86, 0.80, 0.62), mark="IZ" if struck else None, a=a)
    label(c, "PLAIN DISC" if not struck else "STAMPED COIN", px, y0 + 370, 34, a=a, col=INK)
    if t >= sh["t0"]:
        q = ease(prog(t, sh["t0"] + 0.2, sh["t0"] + 0.8))
        for k in range(4):
            ang = T * 2 + k * math.pi / 2
            c.move_to(px + 60 * math.cos(ang), y0 + 270 + 60 * math.sin(ang)); c.line_to(px + 85 * math.cos(ang), y0 + 270 + 85 * math.sin(ang))
        c.set_source_rgba(*GOLD_D, a * q); c.set_line_width(5); c.stroke()
        label(c, "MINT CONDITION", px, y0 + 420, 38, a=a * q, col=RED)

# ---------- 4 through the nose (dusk)
def w_nose(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_nose(c, s)

def _w_nose(c, s):
    t = s.t; T = s.T
    cv, ph = B_(s, "cover"), B_(s, "phew")
    bob = dog_bob(s, mouth(s, "bruno"))
    covering = cv["t0"] <= t < ph["t0"]
    bruno(c, s, BX, look=(-1, 0), pose="both_up" if covering else None, mood="shock" if covering and s.cur["who"] != "bruno" else None)
    if covering:
        viking_helmet(c, BX + 6, GY - 330 + bob, 0.75)
    kiki(c, s, KX, look=(1, 0))

def nose_overlay(c, s):
    t = s.t
    st, nr, tl = B_(s, "story"), B_(s, "norecord"), B_(s, "timeline")
    if not (st["t0"] <= t < tl["t1"] + 0.3): return
    a = win(s, "story", "timeline")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHEN DID IT START?")
    ly = y0 + 250
    c.move_to(x0 + 60, ly); c.line_to(x0 + w - 60, ly); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
    pts = [("800s", "VIKINGS", 0.0, st), ("1600s", "FIRST WRITTEN", 0.80, tl)]
    for lab, sub, f, bt in pts:
        q = ease(prog(t, bt["t0"] + 0.2, bt["t0"] + 0.8))
        if q <= 0: continue
        x = x0 + 90 + (w - 180) * f
        c.arc(x, ly, 14, 0, 2 * math.pi); c.set_source_rgba(*RED, a * q); c.fill()
        label(c, lab, x, ly - 40, 40, a=a * q)
        label(c, sub, x, ly + 60, 30, a=a * q, col=(0.35, 0.35, 0.40))
    viking_helmet(c, x0 + 90, y0 + 120, 0.55, a=a * ease(prog(t, st["t0"] + 0.2, st["t0"] + 0.8)))
    if t >= nr["t0"]:
        q = ease(prog(t, nr["t0"] + 0.2, nr["t0"] + 0.7))
        c.save(); c.translate(x0 + 240, y0 + 392); c.rotate(-0.06)
        rrect(c, -150, -36, 300, 64, 10); c.set_source_rgba(1, 1, 1, a * q); c.fill_preserve()
        c.set_source_rgba(*RED, a * q); c.set_line_width(5); c.stroke()
        label(c, "NO RECORD", 0, 14, 40, a=a * q, col=RED); c.restore()
    if t >= tl["t0"]:
        q = ease(prog(t, tl["t0"] + 0.6, tl["t0"] + 1.2))
        c.move_to(x0 + 110, ly - 90); c.line_to(x0 + 90 + (w - 180) * 0.8 - 20, ly - 90)
        c.set_source_rgba(*GOLD_D, a * q); c.set_line_width(4); c.set_dash([10, 8]); c.stroke(); c.set_dash([])
        label(c, "ABOUT 800 YEARS", x0 + w / 2, ly - 105, 30, a=a * q, col=GOLD_D)

# ---------- 5 the gold bite (room)
def w_bite(c, s):
    t = s.t; ch = B_(s, "chomp")
    k = ease(prog(t, ch["t0"], ch["t0"] + 0.4)) * (1 - ease(prog(t, B_(s, "soft")["t0"], B_(s, "soft")["t0"] + 0.8)))
    camx, zoom = cam_base(s, 120 * k, 1.0 + 0.14 * k)
    return camx, zoom, lambda: _w_bite(c, s)

def _w_bite(c, s):
    t = s.t; T = s.T
    ch, cc = B_(s, "chomp"), B_(s, "choc")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= ch["t0"] else None)
    if t >= ch["t0"]:
        q = ease(prog(t, ch["t0"] + 0.2, ch["t0"] + 0.5)) * (1 - ease(prog(t, ch["t0"] + 0.7, ch["t0"] + 1.0)))
        x = lerp(BX + 120, BX + 30, q); y = lerp(GY - 230 + bob, GY - 300 + bob, q)
        if t >= cc["t0"]:                                       # unwrapped: a chocolate coin with a bite out of it
            coin(c, BX + 120, GY - 230 + bob, 32, col=(0.48, 0.30, 0.18), mark=None, dent=1.6)
            c.arc(BX + 150, GY - 240 + bob, 30, -0.8, 1.2); c.set_source_rgba(*GOLD, 1); c.set_line_width(6); c.stroke()
        else:
            coin(c, x, y, 32, mark=None, dent=1.0 if t >= ch["t0"] + 0.6 else 0.0)
    kiki(c, s, KX, look=(1, 0))

def bite_overlay(c, s):
    t = s.t
    so, ld, al = B_(s, "soft"), B_(s, "lead"), B_(s, "alloy")
    if not (so["t0"] <= t < al["t1"] + 0.3): return
    a = win(s, "soft", "alloy")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="HOW HARD IS IT?")
    rows = [("LEAD", 1.5, (0.55, 0.57, 0.62), ld), ("PURE GOLD", 2.5, GOLD, so), ("COIN GOLD (MIXED)", 3.4, GOLD_D, al),
            ("YOUR TEETH", 5.0, (0.98, 0.97, 0.92), so)]
    for i, (lab, v, col, bt) in enumerate(rows):
        q = ease(prog(t, bt["t0"] + 0.2 + 0.15 * i, bt["t0"] + 0.8 + 0.15 * i))
        if q <= 0: continue
        y = y0 + 90 + 80 * i
        label(c, lab, x0 + 150, y + 12, 28, a=a * q)
        bw = 340 * v / 5.0 * q
        rrect(c, x0 + 270, y - 20, bw, 40, 12); c.set_source_rgba(*col, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(3); c.stroke()
    q = ease(prog(t, ld["t0"] + 0.6, ld["t0"] + 1.2))
    label(c, "SOFTER THAN TEETH = A BITE CAN DENT IT", x0 + w / 2, y0 + 420, 26, a=a * q, col=RED)

# ---------- 6 paid in salt (river)
def w_salt(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_salt(c, s)

def _w_salt(c, s):
    t = s.t; T = s.T
    mr = B_(s, "march")
    bob = dog_bob(s, mouth(s, "bruno"))
    marching = during(s, "march")
    bruno(c, s, BX + (20 * math.sin(T * 8) if marching else 0), look=(-1, 0), jump=-10 * abs(math.sin(T * 8)) if marching else 0)
    if marching:                                                  # a Roman crest on his head
        c.save(); c.translate(BX, GY - 380 + bob)
        ell(c, 0, 0, 70, 22); c.set_source_rgba(0.85, 0.20, 0.20, 1); c.fill_preserve(); c.set_source_rgba(*INK, 1); c.set_line_width(4); c.stroke()
        c.restore()
    kiki(c, s, KX, look=(1, 0))

def salt_overlay(c, s):
    t = s.t
    wd, py, cn = B_(s, "word"), B_(s, "pay"), B_(s, "coins")
    if not (wd["t0"] <= t < cn["t1"] + 0.3): return
    a = win(s, "word", "coins")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHERE 'SALARY' COMES FROM")
    steps = [("SAL", "SALT", 0.0), ("SALARIUM", "A ROMAN PAYMENT", 0.5), ("SALARY", "YOUR PAY", 1.0)]
    for i, (wd_, sub, d) in enumerate(steps):
        q = ease(prog(t, wd["t0"] + 0.3 + 0.6 * i, wd["t0"] + 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 100 + 90 * i
        label(c, wd_, x0 + 200, y + 10, 46, a=a * q, col=BLUE if i < 2 else RED)
        label(c, sub, x0 + 470, y + 6, 28, a=a * q, col=(0.35, 0.35, 0.40))
        if i < 2: arrow(c, x0 + 200, y + 26, x0 + 200, y + 64, a=a * q, col=INK, lw=4)
    if t >= py["t0"]:
        q = ease(prog(t, py["t0"] + 0.2, py["t0"] + 0.8))
        for i in range(4): coin(c, x0 + 400 + 46 * i, y0 + 380, 22, col=SILVER, mark=None, a=a * q)
        label(c, "SOLDIERS: PAID IN COINS", x0 + 220, y0 + 392, 30, a=a * q, col=INK)

# ---------- 7 the first coins (meadow)
def w_coins(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_coins(c, s)

def _w_coins(c, s):
    t = s.t; T = s.T
    bruno(c, s, BX, look=(-1, 0))
    kiki(c, s, KX, look=(1, 0))

def lion_coin(c, x, y, r, a=1.0):
    """An electrum lump (not perfectly round) stamped with a simple lion's head."""
    c.save(); c.translate(x, y)
    c.move_to(r, 0)
    for k in range(1, 25):
        ang = 2 * math.pi * k / 24; rr = r * (1 + 0.06 * math.sin(k * 2.3))
        c.line_to(rr * math.cos(ang), rr * 0.92 * math.sin(ang))
    c.close_path(); c.set_source_rgba(0.90, 0.78, 0.45, a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
    for k in range(10):                                                    # mane
        ang = 2 * math.pi * k / 10
        c.arc(r * 0.42 * math.cos(ang), r * 0.42 * math.sin(ang), r * 0.16, 0, 2 * math.pi)
    c.set_source_rgba(0.70, 0.55, 0.25, a); c.fill()
    c.arc(0, 0, r * 0.32, 0, 2 * math.pi); c.set_source_rgba(0.82, 0.68, 0.36, a); c.fill()
    c.arc(-r * 0.1, -r * 0.06, r * 0.05, 0, 2 * math.pi); c.arc(r * 0.12, -r * 0.06, r * 0.05, 0, 2 * math.pi)
    c.set_source_rgba(*INK, a); c.fill()
    c.restore()

def coins_overlay(c, s):
    t = s.t
    ly, li, yr, kg = B_(s, "lydia"), B_(s, "lion"), B_(s, "years"), B_(s, "king")
    if not (ly["t0"] <= t < kg["t1"] + 0.3): return
    a = win(s, "lydia", "king")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE FIRST COINS")
    if t < li["t0"]:                                                       # a simple map: the Aegean coast of Turkey
        c.save(); c.rectangle(x0 + 20, y0 + 60, w - 40, h - 90); c.clip()
        c.set_source_rgba(0.62, 0.80, 0.95, a); c.paint()
        c.move_to(x0 + 260, y0 + 60); c.line_to(x0 + 240, y0 + 160); c.line_to(x0 + 280, y0 + 220); c.line_to(x0 + 250, y0 + 300)
        c.line_to(x0 + 300, y0 + 400); c.line_to(x0 + w, y0 + 420); c.line_to(x0 + w, y0 + 60); c.close_path()
        c.set_source_rgba(0.85, 0.80, 0.62, a); c.fill()
        c.restore()
        c.arc(x0 + 360, y0 + 230, 14, 0, 2 * math.pi); c.set_source_rgba(*RED, a); c.fill()
        label(c, "LYDIA", x0 + 460, y0 + 240, 44, a=a, col=RED)
        label(c, "TODAY: TURKEY", x0 + 460, y0 + 290, 28, a=a)
        return
    lion_coin(c, x0 + 200, y0 + 240, 110, a=a)
    label(c, "ELECTRUM:", x0 + 480, y0 + 170, 34, a=a)
    label(c, "GOLD + SILVER", x0 + 480, y0 + 215, 30, a=a, col=GOLD_D)
    if t >= yr["t0"]:
        q = ease(prog(t, yr["t0"] + 0.2, yr["t0"] + 0.8))
        label(c, "ABOUT 600 BC", x0 + 480, y0 + 300, 40, a=a * q, col=RED)
    if t >= kg["t0"]:
        q = ease(prog(t, kg["t0"] + 0.2, kg["t0"] + 0.8))
        coin(c, x0 + 430, y0 + 375, 30, col=GOLD, mark=None, a=a * q); coin(c, x0 + 500, y0 + 375, 30, col=SILVER, mark=None, a=a * q)
        label(c, "CROESUS", x0 + 580, y0 + 388, 30, a=a * q)

# ---------- 8 a penny saved (town)
def w_penny(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_penny(c, s)

def _w_penny(c, s):
    t = s.t
    sv = B_(s, "save")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if t >= sv["t0"] else None)
    if t >= sv["t0"]:
        coin(c, BX + 120, GY - 240 + bob, 26, col=(0.80, 0.50, 0.30), mark=None)
    kiki(c, s, KX, look=(1, 0))

def penny_overlay(c, s):
    t = s.t
    al, qu, ol = B_(s, "almanac"), B_(s, "quote"), B_(s, "older")
    if not (al["t0"] <= t < ol["t1"] + 0.3): return
    a = win(s, "almanac", "older")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="WHO SAID IT FIRST?")
    rows = [("1640", "A PENNY SPAR'D IS TWICE GOT", "GEORGE HERBERT'S BOOK OF SAYINGS", ol),
            ("1737", "A PENNY SAVED IS TWO PENCE CLEAR", "FRANKLIN'S ALMANAC", al),
            ("LATER", "A PENNY SAVED IS A PENNY EARNED", "TODAY'S VERSION", ol)]
    for i, (yr, q_, who, bt) in enumerate(rows):
        q = ease(prog(t, bt["t0"] + 0.2 + (0.6 * i if bt is ol else 0), bt["t0"] + 0.8 + (0.6 * i if bt is ol else 0)))
        if i == 1 and t >= qu["t0"]: q = 1.0
        if q <= 0: continue
        y = y0 + 110 + 115 * i
        label(c, yr, x0 + 90, y + 14, 36, a=a * q, col=BLUE)
        label(c, "'" + q_ + "'", x0 + 390, y, 27, a=a * q, col=RED if i == 1 else INK)
        label(c, who, x0 + 390, y + 38, 22, a=a * q, col=(0.40, 0.40, 0.45))

# ---------- 9 spend it on others (river)
def w_give(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_give(c, s)

def _w_give(c, s):
    bruno(c, s, BX, look=(-1, 0))
    kiki(c, s, KX, look=(1, 0))

def give_overlay(c, s):
    t = s.t; T = s.T
    ev, gr, hp = B_(s, "envelope"), B_(s, "groups"), B_(s, "happier")
    if not (ev["t0"] <= t < hp["t1"] + 0.3): return
    a = win(s, "envelope", "happier")
    x0, y0, w, h = 1180, 250, 660, 440
    panel(c, x0, y0, w, h, a, tag="THE ENVELOPE EXPERIMENT")
    if t < gr["t0"]:
        rrect(c, x0 + 200, y0 + 140, 260, 170, 12); c.set_source_rgba(0.98, 0.94, 0.84, a); c.fill_preserve()
        c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        c.move_to(x0 + 200, y0 + 140); c.line_to(x0 + 330, y0 + 240); c.line_to(x0 + 460, y0 + 140); c.stroke()
        banknote(c, x0 + 330, y0 + 130, 0.6, a=a)
        label(c, "SPEND IT BY 5 PM", x0 + 330, y0 + 370, 34, a=a)
        return
    for j, (lab, v, col) in enumerate((("ON YOURSELF", 0.45, BLUE), ("ON SOMEONE ELSE", 0.85, RED))):
        q = ease(prog(t, gr["t0"] + 0.3 + 0.5 * j, gr["t0"] + 0.9 + 0.5 * j))
        if q <= 0: continue
        x = x0 + 190 + 280 * j; base = y0 + 340
        if j == 0: coin(c, x, y0 + 130, 34, mark=None, a=a * q)
        else: gift(c, x, y0 + 130, 0.55, a=a * q)
        label(c, lab, x, base + 50, 30, a=a * q)
        if t >= hp["t0"]:
            k = ease(prog(t, hp["t0"] + 0.2 + 0.3 * j, hp["t0"] + 1.0 + 0.3 * j))
            hh = 150 * v * k
            rrect(c, x - 60, base - hh, 120, hh, 12); c.set_source_rgba(*col, a); c.fill()
    if t >= hp["t0"]:
        q = ease(prog(t, hp["t0"] + 1.2, hp["t0"] + 1.7))
        label(c, "HAPPIER", x0 + 470, y0 + 200, 34, a=a * q, col=RED)
    label(c, "DUNN, AKNIN & NORTON, 2008", x0 + w / 2, y0 + h - 22, 24, a=a, col=(0.4, 0.4, 0.45))

# ---------- outro (day)
def w_outro(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; T = s.T
    gv, sl = B_(s, "give"), B_(s, "slice")
    bob = dog_bob(s, mouth(s, "bruno"))
    bruno(c, s, BX, look=(-1, 0), pose="present" if gv["t0"] <= t < sl["t0"] else None)
    if t >= gv["t0"]:
        q = ease(prog(t, gv["t0"] + 0.2, gv["t0"] + 1.0))
        food(c, "cake", lerp(BX - 140, KX + 150, q), GY - 240 + bob * (1 - q), 0.9)
        if t < sl["t0"] + 2.0:
            for i in range(4):
                qq = (T * 0.6 + i / 4) % 1
                heart(c, (BX + KX) / 2 + 80 * math.sin(i * 2 + T), GY - 380 - 120 * qq, 16, col=RED, a=1 - qq)
    kiki(c, s, KX, look=(1, 0))

def end_card(c, s):
    """D2 end card (Feb 2027+): follow chip, then the open-loop tease of next Wednesday's film."""
    bt = B_(s, "end")
    if s.t < bt["t0"]: return
    a = ease(prog(s.t, bt["t0"], bt["t0"] + 0.6))
    c.set_source_rgba(*INK, 0.55 * a); c.paint()
    big_text(c, "IDIOM ZOO", W / 2, 330, 130, a=a, fill=(1, 1, 1), sw=12)
    fa = ease(prog(s.t, bt["t0"] + 0.3, bt["t0"] + 0.8))
    c.select_font_face("Anton"); c.set_font_size(52); txt = "FOLLOW: A NEW FILM EVERY WEDNESDAY"; ext = c.text_extents(txt)
    rrect(c, W / 2 - ext.x_advance / 2 - 40, 400, ext.x_advance + 80, 84, 30); c.set_source_rgba(*IZ.CREST, fa); c.fill_preserve()
    c.set_source_rgba(*INK, fa); c.set_line_width(7); c.stroke()
    c.move_to(W / 2 - ext.x_advance / 2, 460); c.set_source_rgba(1, 1, 1, fa); show(c, txt)
    sub_text(c, NEXT_TEASE, W / 2, 580, 54, a=ease(prog(s.t, bt["t0"] + 1.0, bt["t0"] + 1.5)), fill=GOLD)

WORLD = {"intro": w_intro, "card": w_card, "trees": w_trees, "mint": w_mint, "nose": w_nose, "bite": w_bite,
         "salt": w_salt, "coins": w_coins, "penny": w_penny, "give": w_give, "outro": w_outro}

def money_overlays(c, s):
    f = {"card": card_overlay, "trees": trees_overlay, "mint": mint_overlay, "nose": nose_overlay, "bite": bite_overlay,
         "salt": salt_overlay, "coins": coins_overlay, "penny": penny_overlay, "give": give_overlay}.get(s.seg["key"])
    if f: f(c, s)

def no_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno with smoke curling out of his pocket of coins: BURNING A HOLE?"""
    T = 1.0
    s = E.make_state(0.5, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 150.0, 1.18
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "town", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1200
    IZ.dog(c, bx, GY, s=1.0, t=T, mood="shock", look=(-1, -0.2), pose="both_up")
    for i in range(5): coin(c, bx - 120 + 60 * i, GY - 470 - 40 * math.sin(i * 1.3), 34, mark=None, tilt=abs(math.cos(i * 0.9)) + 0.2)
    for k in range(4):
        c.arc(bx + 60 + 20 * math.sin(k), GY - 120 - 50 * k, 22 + 8 * k, 0, 2 * math.pi)
    c.set_source_rgba(0.45, 0.45, 0.50, 0.55); c.fill()
    c.restore()
    E.paint_layer(c, "town", "front", camx, zoom)
    big_text(c, "BURNING", 480, 290, 190, fill=(1, 1, 1), sw=20)
    big_text(c, "A HOLE?!", 520, 480, 190, fill=GOLD, sw=20)
    c.save(); c.translate(520, 600); c.rotate(math.radians(-4))
    big_text(c, "9 MONEY SAYINGS TESTED", 0, 0, 60, fill=(1, 0.45, 0.45), sw=10); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("CARD OR CASH?", "card"), ("MONEY TREES?", "trees"), ("A VIKING NOSE TAX?", "nose"),
             ("BITE THE GOLD?", "bite"), ("THE FIRST COIN?", "coins"), ("GIVE IT AWAY?", "give")]
E.MONTAGE_ART = montage_money
E.TITLE_SUB = "Money sayings put to the test"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = money_overlays
E.FRAME_FILTER = no_filter
E.end_card = end_card
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "cash", "spend", "montage", "title", "card", "guess", "auction", "split", "double", "clutch", "stamp",
             "idiom", "plant", "dig", "note", "cotton", "plastic", "bush", "leaves", "factory", "press", "shine", "sniff",
             "cover", "story", "norecord", "timeline", "phew", "chomp", "soft", "lead", "alloy", "choc", "follow", "march",
             "word", "pay", "coins", "lydia", "lion", "years", "king", "almanac", "quote", "older", "save", "envelope",
             "groups", "happier", "board_fill", "give", "slice", "end")
E.TEXTS = dict(
    title="Does Money Really Burn a Hole in Your Pocket? Money Sayings Put to the Test 💰",
    hook=("Do people really spend more with a card? Does money grow on trees? Were Roman soldiers paid in salt? "
          "Kiki and Bruno put nine famous money sayings to the test, and learn what each saying really means. "
          "Guess along and keep score: how many will you get right?"),
    facts=("Every fact is checked: card versus cash bids (Prelec & Simester, Marketing Letters 2001), what US banknotes "
           "are made of (US Bureau of Engraving and Printing), how coins are minted, the 'Viking nose tax' story (no "
           "record; the phrase is first written in the 1600s), why biting gold proves little, the word salary and the "
           "salt myth, the first coins of Lydia and King Croesus (British Museum), Franklin's 'two pence clear' (Poor "
           "Richard's Almanack, 1737), and spending on others (Dunn, Aknin & Norton, Science 2008)."),
    hashtags="#IdiomZoo #idioms #learnenglish #mythbusting #funfacts #money",
    tags=["idiom zoo", "money sayings", "idioms", "english idioms", "learn english", "burn a hole in your pocket",
          "money doesn't grow on trees", "mint condition", "pay through the nose", "as good as gold", "worth your salt",
          "rich as croesus", "a penny saved", "myth busting", "first coins", "money facts"])

if __name__ == "__main__":
    E.main(sys.argv)
