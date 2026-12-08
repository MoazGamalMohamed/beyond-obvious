# -*- coding: utf-8 -*-
"""Idiom Zoo long-form #6 - "Do Germans Really Say 'You Have Tomatoes on Your Eyes'? World Sayings: Real or Fake?"
(1920x1080, 30 fps). Same engine and look as films #1-#5 (film_animal_sayings.py); this file supplies the script, a new
Blender set ("harbour": a stone quay, fishing boats, a row of tall colourful gabled houses, sets.py), the scenes, props
and texts.

Nine sayings from nine countries. Kiki gives each one a meaning; the question is whether THAT meaning is the real one.
Meanings checked against dictionaries and phrase references for each language (Duden, Svenska Akademiens ordbok,
Le Robert / Larousse, Russian phraseology dictionaries, Japanese kotowaza references, Priberam, Polish usage notes,
Chinese dictionaries, Treccani):
 1 Germany  "Tomaten auf den Augen haben" (to have tomatoes on your eyes) = not to notice something obvious.      REAL
 2 Sweden   "Det är ingen ko på isen" (there's no cow on the ice) = relax, there's nothing to worry about;
            long form "... så länge rumpan är i land" (as long as its back end is on land).
            Claimed meaning "a disaster is coming" ->                                                          FAKE
 3 France   "poser un lapin" (to put down a rabbit) = to stand someone up. Claimed "a lovely surprise" ->       FAKE
 4 Russia   "вешать лапшу на уши" (to hang noodles on someone's ears) = to fool someone with made-up stories.  REAL
 5 Japan    "猫の手も借りたい" (neko no te mo karitai, "I'd even borrow a cat's paws") = so busy any help will do;
            a stock phrase for the year-end rush.                                                            REAL
 6 Portugal "pagar o pato" (to pay the duck) = to take the blame / pay for what someone else did (also Brazil).
            Claimed "to treat everyone to dinner" ->                                                         FAKE
 7 Poland   "Nie mój cyrk, nie moje małpy" (not my circus, not my monkeys) = not my problem; now common in English. REAL
 8 China    "马马虎虎" (mǎmǎhūhū, "horse horse, tiger tiger") = so-so; careless. The painter who mixed a horse and a
            tiger is a popular folk story (told as a story). Claimed "very fast and very strong" ->         FAKE
 9 Italy    "In bocca al lupo" (into the wolf's mouth) = good luck (exams, shows); the reply is "Crepi (il lupo)!"
            ("may the wolf croak"), like "break a leg".                                                     REAL
Foreign phrases are shown on screen and never read by the (English) voices.

  python film_world_sayings.py prep | render I N | assemble N | stills t1,t2 | qa | thumb
"""
import os, sys, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cairo
import film_animal_sayings as E
import film_body_sayings as BS                        # shared props (wires itself in; overridden below)
import film_weather_sayings as W2                     # snowy set + weather props (wires itself in; overridden below)
import film_phrase_origins as PO                      # goose / horse props (wires itself in; overridden below)
import film_nursery_rhymes as NR                      # night-town plates + props (wires itself in; overridden below)
from film_animal_sayings import (W, H, GY, KX, BX, K, B, A, GUESS, clamp, ease, prog, lerp, back, B_, mouth, dog_bob,
                                 kiki, bruno, burst, dust, cam_base, big_text, sub_text, show, rrect, fit_size,
                                 IZ, C, INK, fill_stroke)
from film_body_sayings import ell, panel, label, arrow, win
from film_weather_sayings import cloud

SLUG = "IdiomZoo_World_Sayings_Real_or_Fake"

SEGMENTS = [
    dict(key="intro", set="harbour", music="Monkeys_Spinning_Monkeys", chapter="Real or fake?", beats=[
        A("open", 0.4),
        B("Kiki, help! Everything went red, and I can't see a thing!", "panic", act="bump", pad=0.0),
        A("bonk", 1.0),
        K("Bruno. Why are there tomatoes on your eyes?", "sly", pad=0.2),
        B("I'm learning German! I read that Germans say you have tomatoes on your eyes. So I'm trying it.", "excited",
          act="explain", pad=0.1),
        K("And what do you think it means?", "sly", pad=0.1),
        B("That you really, really like tomatoes?", "happy", pad=0.2),
        K("Today, we're travelling around the world to test nine strange sayings from nine different countries.", "wise",
          act="travel", pad=0.1),
        A("montage", 4.4),
        K("We'll tell you what each one is supposed to mean. Some are real. Some are totally made up. Guess along, and keep score!",
          "happy", pad=0.2),
        A("title", 2.9),
    ]),
    dict(key="tomato", set="town", music="Investigations", n=1, chapter="1. Germany: tomatoes on your eyes",
         saying="GERMANY: 'TOMATOES ON YOUR EYES' = YOU CAN'T SEE WHAT'S RIGHT IN FRONT OF YOU",
         board="Germany: tomatoes on your eyes", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number one, from Germany. If you have tomatoes on your eyes, you can't see something that's right in front of you. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Tomatoes are just a snack. Watch, I can still see everything!", "happy", act="strut", pad=0.0),
        A("pretzel", 2.6),
        B("See? Nothing going on here.", "happy", pad=0.2),
        K("Bruno, a giant pretzel just bounced right past you.", "sly", pad=0.1),
        B("A pretzel? Where?", "shock", act="peek", pad=0.4),
        K("That's exactly what the saying means. If you have tomatoes on your eyes, you're missing something obvious, right in front of you.",
          "wise", act="german", chip="GERMAN: TOMATEN AUF DEN AUGEN"),
        K("In English, we'd say: if it were a snake, it would have bitten you!", "happy", act="snake",
          chip="ENGLISH: IF IT WERE A SNAKE, IT WOULD HAVE BITTEN YOU"),
        K("German has more fun ones. If you only understand train station, you don't understand a single thing!", "happy",
          act="bahnhof", chip="GERMAN: ICH VERSTEHE NUR BAHNHOF"),
        B("Kiki, I only understand train station.", "shock", act="confused", pad=0.2),
        K("This one is real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So, tomatoes on your eyes means you're missing something obvious.", "wise", act="idiom",
          idiom=("Tomaten auf den Augen haben", "you can't see what's right in front of you", "GERMANY")),
        A("out", 0.9),
    ]),
    dict(key="cow", set="snow", music="Carefree", n=2, chapter="2. Sweden: no cow on the ice",
         saying="SWEDEN: 'THERE'S NO COW ON THE ICE' = A DISASTER IS COMING",
         board="Sweden: no cow on the ice", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number two, from Sweden. 'There's no cow on the ice' means: watch out, a disaster is coming! Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! A cow on the ice is a total disaster. Don't worry, Mister Cow, I'll save you!", "excited", act="rescue", pad=0.0),
        A("slide", 2.8),
        B("Help! Now there's a cow and a dog on the ice!", "panic", pad=0.2),
        K("But the saying says there's no cow on the ice. And that's good news!", "sly", act="nocow",
          chip="SWEDISH: DET ÄR INGEN KO PÅ ISEN"),
        K("Swedes say it when they mean: relax, there's nothing to worry about.", "happy", act="relax",
          chip="= RELAX, NOTHING TO WORRY ABOUT"),
        K("The long version goes: there's no cow on the ice, as long as its back end is still on land.", "wise",
          act="backend", chip="...AS LONG AS ITS BACK END IS ON LAND"),
        B("So a cow with its back legs on land is totally fine.", "happy", pad=0.2),
        K("Exactly. It's the opposite of a disaster. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So, there's no cow on the ice means: relax, there's nothing to worry about.", "wise", act="idiom",
          idiom=("Det är ingen ko på isen", "relax, there's nothing to worry about", "SWEDEN")),
        A("out", 0.9),
    ]),
    dict(key="rabbit", set="river", music="Sneaky_Snitch", n=3, chapter="3. France: put down a rabbit",
         saying="FRANCE: 'TO PUT DOWN A RABBIT' = TO GIVE SOMEONE A LOVELY SURPRISE",
         board="France: put down a rabbit", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number three, from France. If you put down a rabbit for someone, you're giving them a lovely surprise. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! Everybody loves a bunny surprise. Here you go, Kiki!", "excited", act="gift", pad=0.0),
        A("hop", 2.4),
        B("Hey! Come back! You're the surprise!", "shock", pad=0.2),
        K("In French, if you put down a rabbit, you don't show up. You plan to meet someone, and then you never come.", "wise",
          act="date", chip="FRENCH: POSER UN LAPIN"),
        K("In English, we say you stand someone up.", "happy", act="clock", chip="= TO STAND SOMEONE UP"),
        B("So that rabbit just stood me up?", "sad", pad=0.2),
        K("French has a cat saying, too. If you have a cat in your throat, your voice is croaky. In English, we say a frog in your throat!",
          "sly", act="throat", chip="FRENCH: UN CHAT DANS LA GORGE"),
        K("He sure did. It's not a lovely surprise at all. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So, to put down a rabbit means to stand someone up.", "wise", act="idiom",
          idiom=("Poser un lapin", "to stand someone up", "FRANCE")),
        A("out", 0.9),
    ]),
    dict(key="noodles", set="townnight", music="Wallpaper", n=4, chapter="4. Russia: noodles on your ears",
         saying="RUSSIA: 'HANGING NOODLES ON YOUR EARS' = FOOLING YOU WITH A MADE-UP STORY",
         board="Russia: noodles on your ears", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number four, from Russia. If someone hangs noodles on your ears, they're fooling you with a made-up story. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Nobody puts noodles on ears. That's a waste of perfectly good noodles!", "happy", act="slurp", pad=0.0),
        A("spill", 1.8),
        K("Bruno, did I ever tell you that I once flew to the Moon on a goose?", "sly", act="tale", pad=0.1),
        B("Wow! Really? What was it like up there?", "excited", act="believe", pad=0.3),
        K("See? Noodles on your ears. In Russian, when someone hangs noodles on your ears, they're telling you tall tales.",
          "wise", act="russian", chip="RUSSIAN: VESHAT LAPSHU NA USHI"),
        K("And if you think someone is fooling you, you can say: don't hang noodles on my ears!", "happy", act="dont",
          chip="DON'T HANG NOODLES ON MY EARS!"),
        B("So you never flew to the Moon?", "sad", pad=0.2),
        K("Not even once. But this saying is real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So, hanging noodles on someone's ears means fooling them with a made-up story.", "wise", act="idiom",
          idiom=("Veshat lapshu na ushi", "to fool someone with a made-up story", "RUSSIA")),
        A("out", 0.9),
    ]),
    dict(key="cat", set="room", music="Quirky_Dog", n=5, chapter="5. Japan: borrow a cat's paws",
         saying="JAPAN: 'I'D EVEN BORROW A CAT'S PAWS' = I'M SO BUSY, ANY HELP WILL DO",
         board="Japan: borrow a cat's paws", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number five, from Japan. If you'd even borrow a cat's paws, you're so busy that any help at all will do. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Cats never help with anything. But I'm super busy, so let's try. Here, kitty. Can you help me with the dishes?",
          "happy", act="busy", pad=0.0),
        A("knock", 2.6),
        B("She knocked it right off the table!", "shock", pad=0.2),
        K("And that's the whole point. A cat is about the least helpful helper there is. So if you'd even borrow a cat's paws, you must be really, really busy.",
          "wise", act="japanese", chip="JAPANESE: NEKO NO TE MO KARITAI"),
        K("People in Japan often say it at the busiest time of the year, the rush before New Year.", "happy", act="year",
          chip="SO BUSY, ANY HELP WILL DO"),
        B("Next time, can I borrow your paws, Kiki?", "happy", pad=0.1),
        K("I have wings, Bruno.", "sly", pad=0.3),
        K("Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So, borrowing a cat's paws means you're so busy you'd take any help at all.", "wise", act="idiom",
          idiom=("Neko no te mo karitai", "so busy that any help at all will do", "JAPAN")),
        A("out", 0.9),
    ]),
    dict(key="duck", set="harbour", music="Fluffing_a_Duck", n=6, chapter="6. Portugal: pay the duck",
         saying="PORTUGAL: 'TO PAY THE DUCK' = TO TREAT EVERYONE TO A BIG DINNER",
         board="Portugal: pay the duck", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number six, from Portugal. If you pay the duck, you're treating everyone to a big dinner. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! I love treating my friends. Dinner time, ducks! Eat all you want!", "excited", act="feed", pad=0.0),
        A("feast", 2.4),
        K("Lovely. And who pays the bill?", "sly", act="bill", pad=0.3),
        B("Me? But I didn't eat a single crumb!", "shock", pad=0.2),
        K("And that's what it really means! In Portuguese, if you pay the duck, you take the blame, or pay the price, for something somebody else did.",
          "wise", act="blame", chip="PORTUGUESE: PAGAR O PATO"),
        K("People in Brazil say it too.", "happy", act="brazil", chip="= TAKE THE BLAME FOR SOMEONE ELSE"),
        B("Those ducks tricked me!", "sad", pad=0.2),
        K("In English, you'd say you were left holding the bag.", "wise", act="bag", chip="ENGLISH: LEFT HOLDING THE BAG"),
        K("They did. It's no treat at all. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So, paying the duck means taking the blame for something you didn't do.", "wise", act="idiom",
          idiom=("Pagar o pato", "to take the blame for something you didn't do", "PORTUGAL")),
        A("out", 0.9),
    ]),
    dict(key="circus", set="day", music="Life_of_Riley", n=7, chapter="7. Poland: not my circus",
         saying="POLAND: 'NOT MY CIRCUS, NOT MY MONKEYS' = IT'S NOT MY PROBLEM",
         board="Poland: not my circus, not my monkeys", verdict="TRUE", beats=[
        A("in", 0.8),
        K("Saying number seven, from Poland. 'Not my circus, not my monkeys' means: it's not my problem, so I'm staying out of it. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Who even has monkeys? Oh look, a circus!", "happy", act="tent", pad=0.0),
        A("chaos", 2.8),
        B("Not my circus! Not my monkeys!", "panic", act="leave", pad=0.4),
        K("Ha! You used it perfectly. In Polish, it means: this mess isn't mine, so I'm not getting involved.", "happy",
          act="polish", chip="POLISH: NIE MÓJ CYRK, NIE MOJE MAŁPY"),
        K("It's so handy that lots of English speakers say it now, too.", "wise", act="english",
          chip="NOW POPULAR IN ENGLISH TOO"),
        B("Can I at least keep one monkey?", "happy", pad=0.1),
        K("Not your circus, Bruno. Not your monkeys. Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So, not my circus, not my monkeys means: it's not my problem.", "wise", act="idiom",
          idiom=("Nie mój cyrk, nie moje małpy", "it's not my problem, I'm staying out of it", "POLAND")),
        A("out", 0.9),
    ]),
    dict(key="horse", set="meadow", music="Investigations", n=8, chapter="8. China: horse horse, tiger tiger",
         saying="CHINA: 'HORSE HORSE, TIGER TIGER' = VERY FAST AND VERY STRONG",
         board="China: horse horse, tiger tiger", verdict="MYTH", beats=[
        A("in", 0.8),
        K("Saying number eight, from China. 'Horse horse, tiger tiger' means very fast, and very strong. Real, or fake?",
          "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Real! Horses are fast, and tigers are strong. So I'll be both!", "excited", act="costume", pad=0.0),
        A("gallop", 2.4),
        B("Okay. Maybe not that fast.", "sad", pad=0.2),
        K("In Chinese, horse horse, tiger tiger means just so-so. Not good, not bad. It can also mean careless, or sloppy.",
          "wise", act="chinese", chip="CHINESE: MA MA HU HU"),
        K("One popular story says a careless painter couldn't decide if he was painting a horse or a tiger, so he painted half of each.",
          "sly", act="painter", chip="A POPULAR STORY"),
        K("It's a really common answer. Ask someone how their Chinese is going, and you might hear: horse horse, tiger tiger!",
          "happy", act="howru", chip="HOW'S IT GOING? SO-SO!"),
        B("So my costume is just so-so?", "sad", pad=0.2),
        K("Horse horse, tiger tiger. Fake!", "happy", act="stamp", verdict="MYTH", pad=0.9),
        K("So, horse horse, tiger tiger means just so-so.", "wise", act="idiom",
          idiom=("Mǎmǎhūhū", "so-so, not good and not bad", "CHINA")),
        A("out", 0.9),
    ]),
    dict(key="wolf", set="dusk", music="Sneaky_Snitch", n=9, chapter="9. Italy: into the wolf's mouth",
         saying="ITALY: 'INTO THE WOLF'S MOUTH' = GOOD LUCK!", board="Italy: into the wolf's mouth", verdict="TRUE", beats=[
        A("in", 0.8),
        K("And saying number nine, from Italy. 'Into the wolf's mouth' means: good luck! Real, or fake?", "sly", act="card", pad=0.1),
        A("guess", GUESS),
        B("Fake! Going into a wolf's mouth is the worst luck ever!", "panic", act="wolfin", pad=0.0),
        A("yawn", 2.4),
        K("Relax, he's just yawning. And it's real! In Italy, people say 'into the wolf's mouth' to wish someone luck, before an exam or a big show.",
          "happy", act="italian", chip="ITALIAN: IN BOCCA AL LUPO"),
        K("And you don't answer thank you. You answer: may the wolf croak!", "sly", act="reply", chip="THE REPLY: CREPI IL LUPO!"),
        A("huff", 1.6),
        K("So these days, some people answer: long live the wolf! It's much kinder to wolves.", "happy", act="viva",
          chip="OR: VIVA IL LUPO!"),
        K("It's a bit like actors saying break a leg.", "wise", act="leg", chip="LIKE SAYING 'BREAK A LEG'"),
        K("Real!", "happy", act="stamp", verdict="TRUE", pad=0.9),
        K("So, into the wolf's mouth means good luck!", "wise", act="idiom",
          idiom=("In bocca al lupo", "good luck!", "ITALY")),
        A("out", 0.9),
    ]),
    dict(key="outro", set="harbour", music="Monkeys_Spinning_Monkeys", chapter="The scoreboard", beats=[
        A("in", 0.8),
        K("So, let's count them up!", "happy", act="board", pad=0.1),
        A("board_fill", 6.2),
        K("That's five real and four fake. Which one surprised you most? And what's the strangest saying where you live? Tell us in the comments, and we might test it next time!",
          "happy", act="cta", pad=0.3),
        B("I'm pretty sure I got all nine right!", "excited"),
        K("Bruno. You've got tomatoes on your eyes.", "sly", pad=0.3),
        B("Wait. What did I miss?", "shock", act="last", pad=0.1),
        A("tom_end", 2.4),
        A("end", 3.8),
    ]),
]
QUIZ = [s for s in SEGMENTS if s.get("n")]

CUES = {
    "open": [("swish", 0.1, None)], "bump": [("pop", 0.4 + 0.6 * i, 0.2) for i in range(3)],
    "bonk": [("bump", 0.05, None), ("boing", 0.15, 0.4)], "explain": [("pop", 0.2, 0.3)],
    "travel": [("whoosh", 0.4, 0.6)],
    "montage": [("whoosh", 0.73 * i, 0.35) for i in range(6)], "title": [("ding", 0.1, None)],
    "guess": [("tick", float(i), None) for i in range(3)] + [("ding", 3.0, None)], "stamp": [("stamp", 0.0, 0.6)],
    "strut": [("pop", 0.3, 0.2)], "pretzel": [("boing", 0.35 + 0.55 * i, 0.4) for i in range(4)],
    "peek": [("pop", 0.0, 0.3), ("ding", 0.5, None)], "german": [("pop", 0.4, 0.3)], "snake": [("swish", 0.4, None)],
    "rescue": [("swish", 0.6, None)], "slide": [("whoosh", 0.3, 0.8), ("whoosh", 1.3, 0.8), ("bump", 2.3, None)],
    "nocow": [("pop", 0.4, 0.3)], "relax": [("sparkle", 0.4, None)], "backend": [("pop", 0.5, 0.3), ("ding", 2.2, None)],
    "gift": [("rustle", 0.6, None)], "hop": [("pop", 0.25, 0.3)] + [("boing", 0.6 + 0.42 * i, 0.3) for i in range(4)],
    "date": [("pop", 0.4, 0.3)], "clock": [("tick2", 0.3 + 0.5 * i, None) for i in range(6)],
    "slurp": [("swish", 0.4, None)], "spill": [("plop", 0.25, None), ("splash", 0.4, None), ("boing", 0.7, 0.4)],
    "tale": [("whoosh", 0.8, 0.6)], "believe": [("sparkle", 0.1, None)], "russian": [("pop", 0.4, 0.3)],
    "dont": [("pop", 0.4, 0.3)],
    "busy": [("pop", 0.3 + 0.35 * i, 0.2) for i in range(4)], "knock": [("swish", 1.0, None), ("crunch", 1.6, None),
                                                                        ("bump", 1.65, None)],
    "japanese": [("pop", 0.4, 0.3)], "year": [("rustle", 0.3, None)],
    "feed": [("rustle", 0.5, None)], "feast": [("plop", 0.2 + 0.25 * i, None) for i in range(8)],
    "bill": [("rustle", 0.2, None), ("bump", 0.75, None)], "blame": [("pop", 0.4, 0.3)], "brazil": [("pop", 0.3, 0.3)],
    "tent": [("ding", 0.6, None)], "chaos": [("boing", 0.3 + 0.5 * i, 0.3) for i in range(5)] + [("bump", 2.3, None)],
    "leave": [("swish", 0.4, None)], "polish": [("pop", 0.4, 0.3)], "english": [("pop", 0.4, 0.3)],
    "costume": [("sparkle", 0.4, None)], "gallop": [("tick2", 0.15 * i, None) for i in range(10)] + [("bump", 1.7, None),
                                                                                                    ("boing", 1.8, 0.4)],
    "chinese": [("pop", 0.4, 0.3)], "painter": [("swish", 0.6, None), ("swish", 1.4, None)],
    "wolfin": [("whoosh", 0.3, 0.6)], "yawn": [("boing", 1.6, 0.5)], "italian": [("pop", 0.4, 0.3)],
    "reply": [("pop", 0.4, 0.3)], "huff": [("swish", 0.3, None), ("whoosh", 0.8, 0.5)], "leg": [("ding", 0.5, None)],
    "bahnhof": [("pop", 0.4, 0.3)], "confused": [("boing", 0.2, 0.4)], "throat": [("pop", 0.4, 0.3)],
    "bag": [("pop", 0.3, 0.3)], "howru": [("pop", 0.4, 0.3), ("pop", 1.6, 0.3)], "viva": [("sparkle", 0.4, None)],
    "board_fill": [("ding", 0.25 + 0.62 * i, None) for i in range(9)],
    "tom_end": [("pop", 0.3, 0.3), ("pop", 0.6, 0.3), ("bump", 1.4, None), ("boing", 1.5, 0.4)], "end": [("ding", 0.2, None)],
}
sfx = W2.sfx

# ================================================================== props
PX, PY, PW, PH = 1180, 272, 660, 440
TOM, TOM_D = (0.90, 0.20, 0.16), (0.62, 0.10, 0.08)
LEAF = (0.30, 0.62, 0.26)
GOLD = (1.0, 0.86, 0.30)
MAROON = (0.55, 0.18, 0.20)

def during(s, act): b = B_(s, act); return b["t0"] <= s.t < b["t1"]
def t_of(s, act): return B_(s, act)["t0"]

def grouped(c, a, fn):
    if a <= 0: return
    c.push_group(); fn(); c.pop_group_to_source(); c.paint_with_alpha(min(1.0, a))

def card_panel(c, s, a0, a1, tag, draw, dark=False):
    a = win(s, a0, a1)
    if a <= 0: return
    panel(c, PX, PY, PW, PH, a, dark=dark)
    c.save(); rrect(c, PX + 8, PY + 8, PW - 16, PH - 16, 24); c.clip()
    grouped(c, a, lambda: draw(c, s))
    c.restore()
    if tag: panel_tag(c, PX, PY, tag, a)                                   # tab on top, so the panel art never clips it

def panel_tag(c, x0, y0, tag, a):
    c.select_font_face("Anton"); c.set_font_size(36); tw = c.text_extents(tag).x_advance
    rrect(c, x0 + 28, y0 - 26, tw + 44, 54, 20); c.set_source_rgba(*IZ.TEAL, a); c.fill_preserve()
    c.set_source_rgba(*INK, a); c.set_line_width(6); c.stroke()
    c.move_to(x0 + 50, y0 + 14); c.set_source_rgba(1, 1, 1, a); show(c, tag)

def text(c, txt, x, y, size, col=INK, font="Montserrat", a=1.0, bold=True):
    """Centred text in any script: Montserrat (Latin + Cyrillic) or the bundled CJK subset ('IZ CJK')."""
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e = c.text_extents(txt)
    c.move_to(x - e.x_advance / 2, y); c.set_source_rgba(*col, a); show(c, txt)

def tomato(c, x, y, r=40, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    c.save(); c.scale(1.0, 0.88); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill_stroke(c, TOM, lw=max(3, r / 9), alpha=a)
    ell(c, -r * 0.35, -r * 0.35, r * 0.22, r * 0.13); c.set_source_rgba(1, 1, 1, 0.5 * a); c.fill()
    for k in range(5):                                                    # green star calyx
        ang = -math.pi / 2 + k * 2 * math.pi / 5
        c.move_to(0, -r * 0.78); c.line_to(r * 0.42 * math.cos(ang), -r * 0.78 + r * 0.30 * math.sin(ang) + r * 0.05)
    c.set_source_rgba(*LEAF, a); c.set_line_width(max(3, r / 7)); c.set_line_cap(1); c.stroke()
    c.restore()

def bruno_eyes(s, x, y=GY, sc=1.0, jump=0.0, flip=False, rot=0.0):
    """Screen positions of Bruno's two eyes (follows the rig's idle bob and talk lift)."""
    bob = 5 * math.sin(s.T * 2 * math.pi * 0.7 + 1) - 4 * mouth(s, "bruno")
    out = []
    for ex in (-34, 34):
        ex2 = -ex if flip else ex
        px, py = ex2 * sc, (-250 + bob) * sc
        out.append((x + px * math.cos(rot) - py * math.sin(rot), y + jump + px * math.sin(rot) + py * math.cos(rot)))
    return out

def tomato_eyes(c, s, x, y=GY, sc=1.0, jump=0.0, flip=False, rot=0.0, a=1.0, off=0.0):
    """Two tomatoes on Bruno's eyes; off 0..1 lifts them up and away."""
    for i, (ex, ey) in enumerate(bruno_eyes(s, x, y, sc, jump, flip, rot)):
        tomato(c, ex + (i * 2 - 1) * 60 * off, ey - 140 * off, 40 * sc, a=a, rot=0.2 * (i * 2 - 1) * off)

def pretzel(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    def path():
        c.move_to(-70, 60); c.curve_to(-150, -10, -110, -110, -30, -90); c.curve_to(40, -70, 50, 30, 0, 40)
        c.curve_to(-50, 30, -40, -70, 30, -90); c.curve_to(110, -110, 150, -10, 70, 60)
    c.set_line_cap(1); c.set_line_join(1)
    path(); c.set_source_rgb(*INK); c.set_line_width(46); c.stroke()
    path(); c.set_source_rgb(0.72, 0.42, 0.18); c.set_line_width(34); c.stroke()
    path(); c.set_source_rgba(0.90, 0.62, 0.30, 0.8); c.set_line_width(12); c.stroke()
    R = random.Random(3)
    for k in range(14):
        c.rectangle(R.uniform(-110, 110), R.uniform(-90, 40), 6, 6); c.set_source_rgb(1, 1, 1); c.fill()
    c.restore()

def flag(c, x, y, w, h, kind):
    """Simple flat national flags, top-left corner at (x, y)."""
    c.save(); rrect(c, x, y, w, h, 6); c.clip()
    def bands(cols, vertical=False):
        for i, col in enumerate(cols):
            if vertical: c.rectangle(x + w * i / len(cols), y, w / len(cols) + 1, h)
            else: c.rectangle(x, y + h * i / len(cols), w, h / len(cols) + 1)
            c.set_source_rgb(*col); c.fill()
    if kind == "DE": bands([(0.08, 0.08, 0.08), (0.86, 0.10, 0.10), (1.0, 0.80, 0.0)])
    elif kind == "SE":
        c.rectangle(x, y, w, h); c.set_source_rgb(0.0, 0.42, 0.66); c.fill()
        c.rectangle(x + w * 0.31, y, w * 0.125, h); c.rectangle(x, y + h * 0.4, w, h * 0.2); c.set_source_rgb(1.0, 0.80, 0.0); c.fill()
    elif kind == "FR": bands([(0.0, 0.14, 0.58), (1, 1, 1), (0.93, 0.16, 0.22)], vertical=True)
    elif kind == "RU": bands([(1, 1, 1), (0.0, 0.22, 0.65), (0.84, 0.17, 0.12)])
    elif kind == "JP":
        c.rectangle(x, y, w, h); c.set_source_rgb(1, 1, 1); c.fill()
        c.arc(x + w / 2, y + h / 2, h * 0.3, 0, 2 * math.pi); c.set_source_rgb(0.74, 0.0, 0.18); c.fill()
    elif kind == "PT":
        c.rectangle(x, y, w * 0.4, h); c.set_source_rgb(0.0, 0.40, 0.0); c.fill()
        c.rectangle(x + w * 0.4, y, w * 0.6, h); c.set_source_rgb(0.85, 0.0, 0.0); c.fill()
        c.arc(x + w * 0.4, y + h / 2, h * 0.22, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.85, 0.0); c.set_line_width(h * 0.06); c.stroke()
    elif kind == "BR":
        c.rectangle(x, y, w, h); c.set_source_rgb(0.0, 0.61, 0.23); c.fill()
        c.move_to(x + w * 0.08, y + h / 2); c.line_to(x + w / 2, y + h * 0.1); c.line_to(x + w * 0.92, y + h / 2); c.line_to(x + w / 2, y + h * 0.9)
        c.close_path(); c.set_source_rgb(1.0, 0.87, 0.0); c.fill()
        c.arc(x + w / 2, y + h / 2, h * 0.24, 0, 2 * math.pi); c.set_source_rgb(0.0, 0.15, 0.46); c.fill()
    elif kind == "PL": bands([(1, 1, 1), (0.86, 0.08, 0.24)])
    elif kind == "CN":
        c.rectangle(x, y, w, h); c.set_source_rgb(0.87, 0.16, 0.06); c.fill()
        def star5(cx, cy, r, rot=0.0):
            for k in range(10):
                rr = r if k % 2 == 0 else r * 0.4; ang = -math.pi / 2 + rot + k * math.pi / 5
                (c.move_to if k == 0 else c.line_to)(cx + rr * math.cos(ang), cy + rr * math.sin(ang))
            c.close_path(); c.set_source_rgb(1.0, 0.87, 0.0); c.fill()
        star5(x + w * 0.17, y + h * 0.28, h * 0.15)
        for (fx, fy) in ((0.33, 0.1), (0.4, 0.2), (0.4, 0.35), (0.33, 0.45)):
            star5(x + w * fx, y + h * fy, h * 0.05, 0.4)
    elif kind == "IT": bands([(0.0, 0.57, 0.27), (1, 1, 1), (0.81, 0.17, 0.22)], vertical=True)
    c.restore()
    rrect(c, x, y, w, h, 6); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()

def phrase_card(c, s, kind, native, literal, font="Montserrat", nsize=50, bg=(0.98, 0.95, 0.86), roman=None):
    """A card: the flag, the phrase in its own language (+ optional romanisation), and what it says word for word."""
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(*bg); c.fill()
    flag(c, x0 + PW / 2 - 90, y0 + 50, 180, 120, kind)
    sz = nsize
    c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(sz)
    while c.text_extents(native).x_advance > PW - 80 and sz > 24:
        sz -= 2; c.set_font_size(sz)
    text(c, native, x0 + PW / 2, y0 + (238 if roman else 250), sz, col=MAROON, font=font)
    if roman: text(c, roman, x0 + PW / 2, y0 + 280, 26, col=(0.35, 0.35, 0.40), bold=False)
    yl = y0 + (300 if roman else 290)
    c.move_to(x0 + 120, yl); c.line_to(x0 + PW - 120, yl); c.set_source_rgba(*INK, 0.25); c.set_line_width(3); c.stroke()
    label(c, "WORD FOR WORD:", x0 + PW / 2, y0 + 340, 28, col=(0.35, 0.35, 0.40))
    text(c, literal, x0 + PW / 2, y0 + 392, 34, col=INK)

def cow(c, x, y, s=1.0, t=0.0, splay=0.0, look=(-1, 0), flip=False, spin=0.0, happy=1.0, a=1.0):
    """A Holstein cow in side view facing left, hooves on y. splay 0..1 = legs sliding apart on the ice."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s); c.rotate(spin)
    WH, BL, PK = (0.98, 0.97, 0.94), (0.16, 0.15, 0.18), (0.98, 0.70, 0.72)
    sw = 0.25 * math.sin(t * 3)
    c.set_line_cap(1)
    c.move_to(118, -150); c.curve_to(150, -120 + 20 * sw, 150, -80, 140, -60); c.set_source_rgb(*INK); c.set_line_width(7); c.stroke()
    c.arc(140, -56, 9, 0, 2 * math.pi); c.set_source_rgb(*BL); c.fill()
    for i, lx in enumerate((-80, -50, 60, 92)):                         # legs (splay outwards on ice)
        dx = (-1 if lx < 0 else 1) * 70 * splay * (1 if i % 2 else 0.7)
        C.limb(c, [(lx, -70), (lx + dx, -4)], WH, 26)
        rrect(c, lx + dx - 16, -14, 32, 16, 5); c.set_source_rgb(*BL); c.fill()
    ell(c, 0, -120, 140, 72); fill_stroke(c, WH, lw=7)
    for (px, py, rx, ry) in ((-30, -140, 40, 28), (60, -110, 32, 34), (-90, -100, 22, 18)):    # patches
        c.save(); ell(c, 0, -120, 136, 68); c.clip(); ell(c, px, py, rx, ry); c.set_source_rgb(*BL); c.fill(); c.restore()
    ell(c, 20, -54, 26, 14); c.set_source_rgb(*PK); c.fill()             # udder
    c.save(); c.translate(-140, -170); c.rotate(-0.15)                   # head
    for sgn in (-1, 1):
        c.move_to(sgn * 34, -40); c.curve_to(sgn * 50, -66, sgn * 64, -64, sgn * 66, -54); c.set_source_rgb(*INK); c.set_line_width(12); c.stroke()
        c.move_to(sgn * 34, -40); c.curve_to(sgn * 50, -66, sgn * 64, -64, sgn * 66, -54); c.set_source_rgb(0.98, 0.92, 0.75); c.set_line_width(7); c.stroke()
        ell(c, sgn * 62, -14, 26, 12); fill_stroke(c, WH, lw=5)
    ell(c, 0, 0, 52, 58); fill_stroke(c, WH, lw=6)
    ell(c, 0, 36, 44, 28); fill_stroke(c, PK, lw=5)
    for sgn in (-1, 1):
        ell(c, sgn * 14, 38, 6, 8); c.set_source_rgb(0.62, 0.30, 0.34); c.fill()
        C.eye(c, sgn * 20, -8, 12, look=look, s=1.0)
    c.restore()
    c.restore()

def ice_pond(c, x0, x1, y, crack=0.0):
    ell(c, (x0 + x1) / 2, y, (x1 - x0) / 2, 46); fill_stroke(c, (0.74, 0.90, 0.98), lw=5)
    for k in range(4):
        R = random.Random(k); px = lerp(x0 + 60, x1 - 60, R.random())
        c.move_to(px - 40, y - 10 + R.uniform(-10, 10)); c.line_to(px + 30, y - 20 + R.uniform(-8, 8))
        c.set_source_rgba(1, 1, 1, 0.8); c.set_line_width(5); c.stroke()

def rabbit(c, x, y, s=1.0, t=0.0, hop=0.0, flip=False, look=(1, 0), a=1.0):
    """A white-and-grey rabbit in side view facing right, paws on y. hop 0..1 = mid-hop stretch."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    FUR, PK = (0.88, 0.86, 0.84), (0.98, 0.72, 0.74)
    st = math.sin(math.pi * clamp(hop))
    ell(c, -48 - 10 * st, -34, 34 + 16 * st, 22); fill_stroke(c, FUR, lw=5)                   # back leg
    c.save(); c.rotate(-0.25 * st)
    ell(c, -10, -70, 66, 48); fill_stroke(c, FUR, lw=6)                                       # body
    c.arc(-72, -84, 18, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw=4)                       # tail
    c.restore()
    ell(c, 40 + 12 * st, -16, 18, 10); fill_stroke(c, FUR, lw=4)                               # front paw
    c.save(); c.translate(56, -118)
    for k, (dx, rt) in enumerate(((-14, -0.35), (8, -0.1))):                                    # ears
        c.save(); c.translate(dx, -30); c.rotate(rt - 0.3 * st)
        ell(c, 0, -46, 15, 46); fill_stroke(c, FUR, lw=5); ell(c, 0, -46, 7, 34); c.set_source_rgb(*PK); c.fill()
        c.restore()
    ell(c, 0, 0, 46, 40); fill_stroke(c, FUR, lw=6)
    C.eye(c, 14, -8, 11, look=look)
    c.arc(42, 8, 7, 0, 2 * math.pi); c.set_source_rgb(*PK); c.fill()
    c.restore()
    c.restore()

def gift_box(c, x, y, s=1.0, lid=0.0):
    """Gift box sitting on y; lid 0..1 pops off."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-70, -110, 140, 110); fill_stroke(c, (0.36, 0.60, 0.92), lw=6)
    c.rectangle(-12, -110, 24, 110); c.set_source_rgb(*GOLD); c.fill()
    c.save(); c.translate(70 * lid, -110 - 90 * math.sin(math.pi * min(1, lid)) + 110 * max(0, lid - 0.5) * 2 * (lid > 0.5)); c.rotate(0.9 * lid)
    c.rectangle(-80, -26, 160, 26); fill_stroke(c, (0.28, 0.50, 0.84), lw=6)
    c.rectangle(-12, -26, 24, 26); c.set_source_rgb(*GOLD); c.fill()
    for sgn in (-1, 1):
        ell(c, sgn * 26, -40, 28, 16); fill_stroke(c, GOLD, lw=4)
    c.restore()
    c.restore()

def bouquet(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, ang in enumerate((-0.5, -0.15, 0.2, 0.5)):
        c.move_to(0, 0); c.line_to(80 * math.sin(ang), -80 * math.cos(ang)); c.set_source_rgb(*LEAF); c.set_line_width(5); c.stroke()
        c.arc(80 * math.sin(ang), -80 * math.cos(ang), 18, 0, 2 * math.pi)
        fill_stroke(c, ((0.98, 0.40, 0.50), (1.0, 0.80, 0.30), (0.90, 0.30, 0.40), (0.98, 0.60, 0.80))[k], lw=3)
    c.move_to(-16, 0); c.line_to(16, 0); c.line_to(6, 40); c.line_to(-6, 40); c.close_path(); fill_stroke(c, (0.95, 0.92, 0.80), lw=3)
    c.restore()

def bench(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-110, 110):
        C.limb(c, [(dx, -60), (dx, 0)], (0.45, 0.30, 0.20), 14)
    rrect(c, -150, -76, 300, 22, 6); fill_stroke(c, (0.66, 0.44, 0.27), lw=5)
    rrect(c, -150, -150, 300, 20, 6); fill_stroke(c, (0.66, 0.44, 0.27), lw=5)
    for dx in (-120, 120):
        C.limb(c, [(dx, -150), (dx, -70)], (0.45, 0.30, 0.20), 12)
    c.restore()

def clock_face(c, x, y, r, hours, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, (1, 1, 1), lw=max(4, r / 12), alpha=a)
    for k in range(12):
        ang = k * math.pi / 6
        c.move_to(x + 0.82 * r * math.sin(ang), y - 0.82 * r * math.cos(ang)); c.line_to(x + 0.92 * r * math.sin(ang), y - 0.92 * r * math.cos(ang))
    c.set_source_rgba(*INK, a); c.set_line_width(max(2, r / 25)); c.stroke()
    for frac, L, lw in ((hours / 12.0, 0.5, r / 10), (hours % 1.0, 0.78, r / 16)):
        ang = 2 * math.pi * frac
        c.move_to(x, y); c.line_to(x + L * r * math.sin(ang), y - L * r * math.cos(ang))
        c.set_source_rgba(*INK, a); c.set_line_width(lw); c.set_line_cap(1); c.stroke()

def noodle_bowl(c, x, y, s=1.0, rot=0.0, full=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if full > 0:
        for k in range(5):
            c.move_to(-60 + 30 * k, -40); c.curve_to(-50 + 30 * k, -70, -30 + 30 * k, -60, -40 + 30 * k, -36)
            c.set_source_rgb(0.98, 0.88, 0.55); c.set_line_width(8); c.stroke()
    c.move_to(-90, -40); c.curve_to(-90, 30, 90, 30, 90, -40); c.close_path(); fill_stroke(c, (0.86, 0.30, 0.26), lw=6)
    c.move_to(-60, -10); c.line_to(60, -10); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(6); c.stroke()
    c.restore()

def noodles_on_ears(c, s, x, y=GY, sc=1.0, a=1.0, drop=0.0):
    """Limp noodles draped over both of Bruno's floppy ears (they swing a little)."""
    bob = 5 * math.sin(s.T * 2 * math.pi * 0.7 + 1) - 4 * mouth(s, "bruno")
    for sgn in (-1, 1):
        ex, ey = x + sgn * 96 * sc, y + (-250 + bob) * sc - 260 * (1 - drop)
        for k in range(4):
            sw = 6 * math.sin(s.T * 3 + k + sgn)
            c.move_to(ex - sgn * 14 + k * 8 * sgn, ey - 4)
            c.curve_to(ex + sgn * (12 + 6 * k), ey + 30, ex + sgn * (6 + 4 * k) + sw, ey + 70 + 10 * k, ex + sgn * (10 + 3 * k) + sw * 1.5, ey + 104 + 12 * k)
            c.set_source_rgba(*INK, a); c.set_line_width(11); c.set_line_cap(1); c.stroke()
            c.move_to(ex - sgn * 14 + k * 8 * sgn, ey - 4)
            c.curve_to(ex + sgn * (12 + 6 * k), ey + 30, ex + sgn * (6 + 4 * k) + sw, ey + 70 + 10 * k, ex + sgn * (10 + 3 * k) + sw * 1.5, ey + 104 + 12 * k)
            c.set_source_rgba(0.98, 0.88, 0.55, a); c.set_line_width(7); c.stroke()

def dining_table(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for dx in (-150, 150):
        C.limb(c, [(dx, -150), (dx * 1.04, -4)], (0.45, 0.30, 0.20), 18)
    rrect(c, -200, -176, 400, 30, 8); fill_stroke(c, (0.66, 0.44, 0.27), lw=6)
    c.rectangle(-200, -170, 400, 30); c.set_source_rgba(0.86, 0.30, 0.30, 0.0); c.fill()
    c.restore()
    return y - 176 * s

def plate_prop(c, x, y, s=1.0, rot=0.0, broken=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    if broken <= 0:
        ell(c, 0, 0, 60, 16); fill_stroke(c, (0.96, 0.97, 1.0), lw=5)
        ell(c, 0, -2, 38, 9); c.set_source_rgba(0.55, 0.70, 0.90, 0.6); c.set_line_width(3); c.stroke()
    else:
        for k, (dx, r_) in enumerate(((-50, -0.4), (0, 0.3), (46, 0.7))):
            c.save(); c.translate(dx * (1 + broken), -10 * broken * (k % 2)); c.rotate(r_ * broken)
            c.move_to(-22, 0); c.line_to(20, -8); c.line_to(26, 6); c.line_to(-16, 10); c.close_path(); fill_stroke(c, (0.96, 0.97, 1.0), lw=4)
            c.restore()
    c.restore()

def dish_stack(c, x, y, n, s=1.0):
    for k in range(n):
        plate_prop(c, x + 4 * math.sin(k * 1.7), y - 14 * k, s)

def duck(c, x, y, s=1.0, t=0.0, flip=False, peck=0.0, walk=0.0, a=1.0):
    """A mallard drake standing on y, facing left. peck 0..1 = head down to eat; walk = waddle phase."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    wd = math.sin(walk * 2 * math.pi) if walk else 0.0
    c.rotate(0.08 * wd)
    for i, lx in enumerate((-12, 16)):
        lift = max(0, (1 if i else -1) * wd) * 10
        c.move_to(lx, -40); c.line_to(lx, -6 - lift); c.set_source_rgba(*INK, a); c.set_line_width(5); c.stroke()
        ell(c, lx - 8, -4 - lift, 14, 6); c.set_source_rgba(1.0, 0.60, 0.15, a); c.fill()
    ell(c, 10, -66, 56, 34); fill_stroke(c, (0.66, 0.60, 0.56), lw=5, alpha=a)                 # body
    c.move_to(30, -80); c.curve_to(70, -92, 84, -70, 60, -56); c.curve_to(48, -60, 36, -66, 30, -80); c.close_path()
    fill_stroke(c, (0.42, 0.36, 0.34), lw=4, alpha=a)                                           # tail / wing tip
    ell(c, 0, -62, 30, 18); c.set_source_rgba(0.52, 0.42, 0.36, a); c.fill()                     # wing
    ell(c, -36, -84, 22, 14); c.set_source_rgba(0.55, 0.32, 0.26, a); c.fill()                   # chestnut breast
    hx, hy = lerp(-44, -70, peck), lerp(-118, -40, peck)
    c.move_to(-34, -92); c.line_to(hx + 8, hy + 10); c.set_source_rgba(*INK, a); c.set_line_width(26); c.stroke()
    c.move_to(-34, -92); c.line_to(hx + 8, hy + 10); c.set_source_rgba(0.12, 0.45, 0.25, a); c.set_line_width(18); c.stroke()
    c.move_to(-30, -90); c.line_to(-40, -96); c.set_source_rgba(1, 1, 1, a); c.set_line_width(6); c.stroke()   # white collar
    ell(c, hx, hy, 24, 20); fill_stroke(c, (0.12, 0.45, 0.25), lw=4, alpha=a)
    c.move_to(hx - 18, hy + 2); c.line_to(hx - 50, hy + 8); c.line_to(hx - 18, hy + 14); c.close_path()
    fill_stroke(c, (1.0, 0.80, 0.20), lw=3, alpha=a)
    c.arc(hx - 4, hy - 6, 4.5, 0, 2 * math.pi); c.set_source_rgba(*INK, a); c.fill()
    c.restore()

def crumbs(c, x, y, n, seed=1, a=1.0):
    R = random.Random(seed)
    for k in range(n):
        ell(c, x + R.uniform(-70, 70), y - R.uniform(0, 8), R.uniform(6, 11), R.uniform(4, 7)); c.set_source_rgba(0.90, 0.72, 0.42, a); c.fill()

def bill_paper(c, x, y, s=1.0, rot=0.0, L=1.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    h = 120 + 260 * L
    c.move_to(-70, 0); c.line_to(70, 0); c.line_to(70, h)
    for k in range(8): c.line_to(70 - 17.5 * (k + 1), h + (12 if k % 2 == 0 else 0))
    c.close_path(); fill_stroke(c, (1, 1, 1), lw=5)
    label(c, "BILL", 0, 44, 36, col=MAROON)
    for k in range(int(3 + 7 * L)):
        c.move_to(-50, 74 + 26 * k); c.line_to(20, 74 + 26 * k); c.set_source_rgba(*INK, 0.35); c.set_line_width(5); c.stroke()
        c.move_to(34, 74 + 26 * k); c.line_to(52, 74 + 26 * k); c.stroke()
    c.restore()

def circus_tent(c, x, y, s=1.0, T=0.0):
    """Striped big top standing on y."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(6):                                                    # wall stripes
        c.rectangle(-300 + 100 * k, -260, 100, 260); c.set_source_rgb(*((0.90, 0.20, 0.22) if k % 2 == 0 else (1, 0.97, 0.92))); c.fill()
    c.rectangle(-300, -260, 600, 260); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.move_to(-60, 0); c.curve_to(-50, -120, 50, -120, 60, 0); c.close_path(); fill_stroke(c, (0.22, 0.16, 0.24), lw=5)
    for k in range(6):                                                    # roof
        c.move_to(0, -480); c.line_to(-300 + 100 * k, -260); c.line_to(-200 + 100 * k, -260); c.close_path()
        fill_stroke(c, (0.90, 0.20, 0.22) if k % 2 else (1, 0.97, 0.92), lw=5)
    for k in range(6):                                                    # scalloped valance
        c.arc(-250 + 100 * k, -260, 50, 0, math.pi); fill_stroke(c, (1.0, 0.80, 0.25), lw=4)
    C.limb(c, [(0, -480), (0, -560)], INK, 8)
    c.move_to(0, -560); c.line_to(70, -540 + 10 * math.sin(T * 5)); c.line_to(0, -515); c.close_path(); fill_stroke(c, (1.0, 0.80, 0.25), lw=4)
    c.restore()

def banana(c, x, y, s=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    c.move_to(-40, -10); c.curve_to(-20, 30, 30, 30, 44, -10); c.curve_to(26, 12, -16, 12, -40, -10); c.close_path()
    fill_stroke(c, (1.0, 0.86, 0.25), lw=4)
    c.move_to(44, -10); c.line_to(50, -18); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    c.restore()

def monkey(c, x, y, s=1.0, t=0.0, arms=0.0, flip=False, hang=False, look=(1, 0), grin=1.0):
    """A cheeky brown monkey; (x, y) = feet (or the hanging hand when hang=True). arms 0..1 = arms raised."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    FUR, FACE = (0.52, 0.34, 0.20), (0.96, 0.82, 0.62)
    if hang: c.translate(0, 230); c.rotate(0.25 * math.sin(t * 3))
    c.set_line_cap(1)
    c.move_to(30, -40); c.curve_to(110, -20, 120, -120, 80, -140); c.set_source_rgb(*INK); c.set_line_width(14); c.stroke()
    c.move_to(30, -40); c.curve_to(110, -20, 120, -120, 80, -140); c.set_source_rgb(*FUR); c.set_line_width(8); c.stroke()
    for sgn in (-1, 1):                                                   # legs
        C.limb(c, [(sgn * 22, -50), (sgn * 34, -4)], FUR, 20)
    if hang:
        C.limb(c, [(-30, -120), (0, -230)], FUR, 18); C.limb(c, [(30, -120), (40, -60 - 40 * arms)], FUR, 18)
    else:
        for sgn in (-1, 1):
            ay = -60 - 120 * arms + 10 * math.sin(t * 8 + sgn)
            C.limb(c, [(sgn * 40, -110), (sgn * 76, ay)], FUR, 18)
    ell(c, 0, -90, 46, 54); fill_stroke(c, FUR, lw=5)
    ell(c, 0, -80, 26, 34); c.set_source_rgb(*FACE); c.fill()
    for sgn in (-1, 1):
        c.arc(sgn * 50, -170, 18, 0, 2 * math.pi); fill_stroke(c, FUR, lw=4)
        c.arc(sgn * 50, -170, 9, 0, 2 * math.pi); c.set_source_rgb(*FACE); c.fill()
    c.arc(0, -172, 44, 0, 2 * math.pi); fill_stroke(c, FUR, lw=5)
    ell(c, 0, -160, 32, 28); c.set_source_rgb(*FACE); c.fill()
    ell(c, -12, -186, 16, 14); c.set_source_rgb(*FACE); c.fill(); ell(c, 12, -186, 16, 14); c.fill()
    for sgn in (-1, 1): C.eye(c, sgn * 13, -186, 9, look=look)
    c.move_to(-16, -150); c.curve_to(-6, -140 + 4 * grin, 6, -140 + 4 * grin, 16, -150); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
    c.restore()

def hobby_horse(c, x, y, s=1.0, rot=0.0, T=0.0, flip=False):
    """A stick horse ridden by a front-facing Bruno: (x, y) = his feet. The stick crosses his tummy from the
    ground behind him up to a horse's head poking out at his side (never over his face); faces right unless flip."""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s * (-1 if flip else 1), s)
    C.limb(c, [(-120, -6), (118, -150)], (0.62, 0.44, 0.28), 14)
    c.save(); c.translate(150, -172); c.rotate(0.35)
    for k in range(5):                                                     # mane along the back of the neck
        mx, my = -46 + 9 * k, -26 - 5 * k
        c.move_to(mx, my); c.line_to(mx - 22 + 6 * math.sin(T * 9 + k), my - 20)
        c.set_source_rgb(0.30, 0.20, 0.14); c.set_line_width(9); c.set_line_cap(1); c.stroke()
    c.move_to(-34, -34); c.line_to(-26, -70); c.line_to(-12, -36); c.close_path(); fill_stroke(c, (0.62, 0.40, 0.24), lw=4)   # ear
    ell(c, 0, 0, 58, 30); fill_stroke(c, (0.62, 0.40, 0.24), lw=5)        # head, muzzle to the right
    ell(c, 44, 6, 16, 18); c.set_source_rgb(0.50, 0.32, 0.20); c.fill()
    c.arc(48, 0, 4, 0, 2 * math.pi); c.set_source_rgb(*INK); c.fill()     # nostril
    C.eye(c, -12, -12, 9, look=(1, 0))
    c.move_to(-58, 10); c.line_to(-80, 16); c.set_source_rgb(0.86, 0.20, 0.22); c.set_line_width(6); c.stroke()   # red bridle
    c.restore()
    c.restore()

def tiger_ears(c, s, x, y=GY, sc=1.0, jump=0.0, rot=0.0):
    """A tiger-ears headband on Bruno."""
    bob = 5 * math.sin(s.T * 2 * math.pi * 0.7 + 1) - 4 * mouth(s, "bruno")
    c.save(); c.translate(x, y + jump); c.rotate(rot); c.scale(sc, sc); c.translate(0, bob)
    c.arc(0, -232, 96, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(*INK); c.set_line_width(16); c.stroke()
    c.arc(0, -232, 96, math.pi * 1.12, math.pi * 1.88); c.set_source_rgb(0.98, 0.58, 0.12); c.set_line_width(10); c.stroke()
    for sgn in (-1, 1):
        c.save(); c.translate(sgn * 62, -318)
        c.arc(0, 0, 32, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.58, 0.12), lw=5)
        c.arc(0, 4, 16, 0, 2 * math.pi); c.set_source_rgb(1.0, 0.92, 0.80); c.fill()
        c.move_to(-14, -24); c.line_to(-6, -6); c.move_to(14, -24); c.line_to(6, -6); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
        c.restore()
    c.restore()

def wolf(c, x, y, s=1.0, t=0.0, yawn=0.0, look=(-1, 0), flip=False, huff=0.0, blink=False):
    """A big friendly grey wolf sitting on y, facing left. yawn 0..1 opens the jaws wide."""
    c.save(); c.translate(x, y); c.scale(s * (-1 if flip else 1), s)
    GR, GR_L = (0.56, 0.58, 0.64), (0.86, 0.87, 0.90)
    sw = 0.2 * math.sin(t * 2.5)
    c.move_to(90, -30); c.curve_to(190, -40 + 20 * sw, 200, -130, 160, -150); c.curve_to(170, -100, 140, -60, 80, -50); c.close_path()
    fill_stroke(c, GR, lw=6)                                              # tail
    c.move_to(-90, 0); c.curve_to(-110, -150, -60, -250, 10, -250); c.curve_to(90, -250, 120, -130, 100, 0); c.close_path()
    fill_stroke(c, GR, lw=7)                                              # body
    ell(c, -20, -100, 40, 70); c.set_source_rgb(*GR_L); c.fill()
    for dx in (-50, 10):
        ell(c, dx, -8, 30, 14); fill_stroke(c, GR, lw=5)
    c.save(); c.translate(-40, -290); c.rotate(-0.2 * yawn - 0.05 * huff)
    jaw = 70 * yawn
    for sgn in (-1, 1):                                                   # ears
        c.move_to(sgn * 20, -50); c.line_to(sgn * 50, -110); c.line_to(sgn * 64, -30); c.close_path(); fill_stroke(c, GR, lw=5)
        c.move_to(sgn * 28, -54); c.line_to(sgn * 47, -94); c.line_to(sgn * 54, -44); c.close_path(); c.set_source_rgb(0.95, 0.72, 0.74); c.fill()
    c.save(); c.translate(-30, 0)                                         # long tapered snout, drawn under the head
    lift = jaw * 0.35
    c.move_to(30, -48); c.curve_to(-20, -40 - lift, -70, -26 - lift, -92, -14 - lift)
    c.curve_to(-108, -8 - lift, -108, 14 - lift, -90, 18 - lift * 0.8); c.curve_to(-50, 24, 0, 40, 30, 46); c.close_path()
    fill_stroke(c, GR, lw=6)
    c.move_to(-88, 14 - lift * 0.8); c.curve_to(-50, 20, -10, 32, 24, 40); c.line_to(24, 30); c.curve_to(-20, 22, -60, 12, -88, 8 - lift * 0.8)
    c.close_path(); c.set_source_rgb(*GR_L); c.fill()
    c.restore()
    c.arc(0, -20, 64, 0, 2 * math.pi); fill_stroke(c, GR, lw=6)
    ell(c, 6, 18, 36, 28); c.set_source_rgb(*GR_L); c.fill()                                    # pale cheek
    c.arc(0, -20, 64, 2.45, 3.36); c.set_source_rgb(*GR); c.set_line_width(9); c.set_line_cap(0); c.stroke()  # snout grows out of the head
    c.save(); c.translate(-30, 0)
    if yawn > 0.05:                                                       # open jaws: dark mouth, tongue, teeth
        c.move_to(-86, 16 - lift * 0.8); c.curve_to(-50, 22 - lift * 0.5, -10, 30, 22, 40)
        c.curve_to(-10, 46 + jaw * 0.6, -50, 46 + jaw * 0.8, -80, 26 + jaw * 0.7); c.close_path()
        c.set_source_rgb(0.62, 0.16, 0.22); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
        c.move_to(-64, 26 + jaw * 0.6); c.curve_to(-44, 18 + jaw * 0.6, -24, 22 + jaw * 0.5, -6, 36); c.set_source_rgb(0.95, 0.55, 0.60); c.set_line_width(10); c.stroke()
        for k in range(3):
            tx = -76 + 20 * k; ty = 16 - lift * 0.7 + 3 * k
            c.move_to(tx, ty); c.line_to(tx + 7, ty + 13); c.line_to(tx + 14, ty + 1); c.close_path(); fill_stroke(c, (1, 1, 1), lw=2)
    else:
        c.move_to(-84, 16); c.curve_to(-60, 24, -30, 30, 0, 34); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()   # smile line
    ell(c, -98, -6 - lift, 15, 11); c.set_source_rgb(*INK); c.fill()      # big nose at the tip
    ell(c, -102, -10 - lift, 5, 3); c.set_source_rgba(1, 1, 1, 0.6); c.fill()
    c.restore()
    if yawn > 0.6:
        for sgn in (-1, 1):
            c.move_to(sgn * 22 - 12, -30); c.line_to(sgn * 22 + 12, -30); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    else:
        for sgn in (-1, 1): C.eye(c, sgn * 22 - 14, -34, 13, look=look, blink=blink)
    if huff > 0:
        c.move_to(-10, -62); c.line_to(-46, -56); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    c.restore()
    c.restore()

def snake_icon(c, x, y, s=1.0, T=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-160, 40)
    for k in range(6):
        c.curve_to(-140 + 50 * k, 0, -120 + 50 * k, 80, -100 + 50 * k + 10, 40 + 6 * math.sin(T * 3 + k))
    c.set_source_rgb(*INK); c.set_line_width(40); c.set_line_cap(1); c.stroke_preserve()
    c.set_source_rgb(0.40, 0.72, 0.30); c.set_line_width(30); c.stroke()
    c.arc(150, 40, 34, 0, 2 * math.pi); fill_stroke(c, (0.40, 0.72, 0.30), lw=5)
    C.eye(c, 160, 26, 9, look=(1, 0))
    c.move_to(182, 50); c.line_to(214, 52); c.line_to(222, 44); c.move_to(214, 52); c.line_to(222, 60)
    c.set_source_rgb(0.86, 0.15, 0.20); c.set_line_width(4); c.stroke()
    c.restore()

def speech(c, x, y, w, h, txt, size=34, col=INK, fill=(1, 1, 1), tail=(-1, 1), font="Anton"):
    rrect(c, x - w / 2, y - h / 2, w, h, 26); fill_stroke(c, fill, lw=5)
    c.move_to(x + tail[0] * w * 0.2 - 20, y + h / 2 - 3); c.line_to(x + tail[0] * w * 0.32, y + h / 2 + 46); c.line_to(x + tail[0] * w * 0.2 + 20, y + h / 2 - 3)
    c.close_path(); c.set_source_rgb(*fill); c.fill_preserve(); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    lines = txt.split("\n")
    for i, ln in enumerate(lines):
        label(c, ln, x, y + size * 0.35 + (i - (len(lines) - 1) / 2) * size * 1.15, size, col=col, font=font)

def moon_disc(c, x, y, r, a=1.0):
    c.arc(x, y, r, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.95, 0.80), lw=5, alpha=a)
    for (dx, dy, rr) in ((-0.3, -0.2, 0.18), (0.25, 0.15, 0.12), (-0.05, 0.35, 0.1)):
        c.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); c.set_source_rgba(0.86, 0.82, 0.66, a); c.fill()

# ================================================================== scenes
def P(s, act, a=0.0, b=1.0):
    t0 = t_of(s, act); return prog(s.t, t0 + a, t0 + b)

def street_lamp(c, x, y=GY, s=1.0, wob=0.0):
    c.save(); c.translate(x, y); c.rotate(wob); c.scale(s, s)
    rrect(c, -26, -30, 52, 30, 6); fill_stroke(c, (0.22, 0.24, 0.30), lw=5)
    C.limb(c, [(0, -30), (0, -440)], (0.22, 0.24, 0.30), 18)
    c.move_to(-40, -440); c.line_to(40, -440); c.line_to(30, -520); c.line_to(-30, -520); c.close_path(); fill_stroke(c, (1.0, 0.90, 0.55), lw=6)
    c.move_to(-46, -520); c.line_to(46, -520); c.line_to(0, -560); c.close_path(); fill_stroke(c, (0.22, 0.24, 0.30), lw=5)
    c.restore()

def stars_over(c, x, y, t, t0, n=4, r=90):
    q = t - t0
    if not 0 <= q < 1.6: return
    for k in range(n):
        ang = q * 5 + k * 2 * math.pi / n
        IZ_star(c, x + r * math.cos(ang), y + 0.3 * r * math.sin(ang), 16, a=1 - q / 1.6)

def IZ_star(c, x, y, r, a=1.0):
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45; ang = -math.pi / 2 + k * math.pi / 5
        (c.move_to if k == 0 else c.line_to)(x + rr * math.cos(ang), y + rr * math.sin(ang))
    c.close_path(); fill_stroke(c, GOLD, lw=3, alpha=a)

# ---------- intro (harbour): Bruno stumbles in with tomatoes on his eyes
LAMPX = 830
def w_intro(c, s):
    camx, zoom = cam_base(s, 30, 1.06 - 0.04 * ease(prog(s.t, 0, 3)))
    return camx, zoom, lambda: _w_intro(c, s)

def _w_intro(c, s):
    t = s.t; bu, bo, tr = B_(s, "bump"), B_(s, "bonk"), B_(s, "travel")
    wob = 0.10 * math.sin(14 * (t - bo["t0"])) * math.exp(-3 * (t - bo["t0"])) if t >= bo["t0"] else 0.0
    street_lamp(c, LAMPX, wob=wob)
    kiki(c, s, KX - 150, look=(1, 0))
    if t < bo["t0"]:                                                      # shuffling left, paws out, wobbling
        q = prog(t, 0.2, bo["t0"])
        x = lerp(1650, LAMPX + 170, ease(q)); sway = 0.08 * math.sin(t * 6)
        bruno(c, s, x, look=(-1, 0), pose="both_up", rot=sway, jump=-8 * abs(math.sin(t * 7)))
        tomato_eyes(c, s, x, rot=sway, jump=-8 * abs(math.sin(t * 7)))
    elif t < tr["t0"] + 0.2:
        q = prog(t, bo["t0"], bo["t0"] + 0.25); back_k = ease(prog(t, bo["t0"] + 0.2, bo["t0"] + 0.7))
        x = LAMPX + 170 + 90 * back_k; rot = 0.25 * math.sin(math.pi * min(1, q * 2)) if t < bo["t1"] else 0.0
        bruno(c, s, x, look=(-1, 0), rot=rot, mood="shock" if t < bo["t1"] else None)
        tomato_eyes(c, s, x, rot=rot)
        stars_over(c, x, GY - 360, t, bo["t0"] + 0.05)
    else:
        q = ease(P(s, "travel", 0.2, 0.9)); x = LAMPX + 260
        bruno(c, s, x, look=(-1, -0.3) if q < 1 else (-1, 0), pose="both_up" if q < 1 else None)
        if q < 1: tomato_eyes(c, s, x, off=q, a=1 - q)

def montage_world(c, who, T):
    if who == "tomato":
        for i in range(5):
            tomato(c, W / 2 - 360 + 180 * i, 640 + 40 * math.sin(T * 3 + i), 70, rot=0.2 * math.sin(T * 2 + i))
    elif who == "cow":
        ice_pond(c, W / 2 - 420, W / 2 + 420, 860)
        cow(c, W / 2 + 40, 860, 1.6, T, splay=0.5 + 0.5 * math.sin(T * 2), spin=0.15 * math.sin(T * 3))
    elif who == "noodles":
        noodle_bowl(c, W / 2, 760, 2.2, rot=0.15 * math.sin(T * 3))
        for k in range(6):
            c.move_to(W / 2 - 150 + 60 * k, 600); c.curve_to(W / 2 - 130 + 60 * k, 520 - 30 * math.sin(T * 4 + k), W / 2 - 110 + 60 * k, 480, W / 2 - 100 + 60 * k, 420)
            c.set_source_rgb(0.98, 0.88, 0.55); c.set_line_width(12); c.stroke()
    elif who == "cat":
        C.cat(c, W / 2, 900, 2.0, T, look=(0.4, 0.2), mood="smug", lick=0.5 + 0.5 * math.sin(T * 4))
    elif who == "duck":
        for k in range(3):
            duck(c, W / 2 - 300 + 300 * k, 880, 1.8, T, walk=T * 1.5 + k * 0.3, flip=k == 2)
    else:
        wolf(c, W / 2 + 100, 920, 1.5, T, yawn=0.5 + 0.5 * math.sin(T * 2))

# ---------- 1 Germany: tomatoes on your eyes (town)
def w_tomato(c, s):
    t = s.t; pz = B_(s, "pretzel")
    camx, zoom = cam_base(s, 0, 1.0 + 0.05 * ease(prog(t, pz["t0"], pz["t0"] + 0.6)) * (1 - ease(prog(t, pz["t1"], pz["t1"] + 0.6))))
    return camx, zoom, lambda: _w_tomato(c, s)

def _w_tomato(c, s):
    t = s.t; st, pz, pk = B_(s, "strut"), B_(s, "pretzel"), B_(s, "peek")
    if pz["t0"] <= t < pz["t1"] + 0.6:                                    # the giant pretzel bounces past BEHIND Bruno
        q = prog(t, pz["t0"], pz["t1"] + 0.6)
        x = lerp(2200, -400, q); ph = (q * 4.4) % 1
        y = GY - 140 - 360 * math.sin(math.pi * ph)
        E.LT.shadow(c, x, GY + 2, 130 * (1 - 0.5 * math.sin(math.pi * ph)), 18)
        pretzel(c, x, y, 1.5, rot=-q * 9)
    kiki(c, s, KX, look=(1, 0) if not (pz["t0"] <= t < pz["t1"]) else (1, -0.2))
    if t < st["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    on = ease(P(s, "strut", 0.0, 0.6)); off = ease(P(s, "peek", 0.0, 0.45)) if t >= pk["t0"] else 0.0
    strut = t < pk["t0"]
    x = BX + (30 * math.sin((t - st["t0"]) * 3) if strut and t >= st["t0"] + 0.6 else 0)
    if t >= pk["t0"]:
        look = (-1, 0) if t < pk["t0"] + 0.6 else ((1, 0) if t < pk["t0"] + 1.1 else (-1, 0))
        bruno(c, s, x, look=look, mood="shock" if t < pk["t1"] else None)
    else:
        bruno(c, s, x, look=(0.3, -0.4), pose="present" if s.cur["who"] == "bruno" else "rest", jump=-6 * abs(math.sin(t * 5)))
    if during(s, "confused"):
        for k in range(3):
            q = ((t - t_of(s, "confused")) * 0.8 + k / 3) % 1
            PO.question(c, x - 120 + 120 * k, GY - 380 - 120 * q, 60, a=1 - q)
    if off < 1:
        if on < 1:                                                        # tomatoes rise from his paws onto his eyes
            for i, (ex, ey) in enumerate(bruno_eyes(s, x)):
                tomato(c, lerp(x + (i * 2 - 1) * 110, ex, on), lerp(GY - 130, ey, on), 40)
        else:
            tomato_eyes(c, s, x, off=off, a=1 - off, jump=0 if t >= pk["t0"] else -6 * abs(math.sin(t * 5)))

def draw_german(c, s):
    phrase_card(c, s, "DE", "Tomaten auf den Augen", "tomatoes on the eyes")
    for i in range(2):
        tomato(c, PX + 120 + 420 * i, PY + 110, 34, rot=0.2 * math.sin(s.T * 2 + i))

def draw_snake(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.92, 0.97, 0.90); c.fill()
    snake_icon(c, x0 + PW / 2 - 40, y0 + 200, 1.3, T=s.T)
    label(c, "IF IT WERE A SNAKE,", x0 + PW / 2, y0 + 340, 40, col=INK)
    label(c, "IT WOULD HAVE BITTEN YOU!", x0 + PW / 2, y0 + 392, 40, col=MAROON)

def draw_bahnhof(c, s):
    x0, y0 = PX, PY; q = P(s, "bahnhof", 0.2, 3.0)
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.90, 0.94, 0.98); c.fill()
    c.rectangle(x0, y0 + 300, PW, 14); c.set_source_rgb(0.45, 0.40, 0.36); c.fill()             # rails
    for k in range(12): c.rectangle(x0 + 20 + 56 * k, y0 + 314, 24, 10); c.set_source_rgb(0.55, 0.42, 0.30); c.fill()
    tx = lerp(x0 + PW + 40, x0 + PW / 2 - 205, ease(prog(q, 0.0, 0.45)))     # a little train pulls into the station
    for k in range(3):
        rrect(c, tx + 140 * k, y0 + 200, 130, 96, 12); fill_stroke(c, ((0.86, 0.20, 0.22), (0.98, 0.80, 0.30), (0.30, 0.55, 0.85))[k], lw=5)
        for w_ in (0, 1): c.arc(tx + 140 * k + 30 + 70 * w_, y0 + 300, 16, 0, 2 * math.pi); fill_stroke(c, (0.25, 0.25, 0.30), lw=4)
    rrect(c, x0 + PW / 2 - 150, y0 + 40, 300, 80, 10); fill_stroke(c, (0.0, 0.35, 0.65), lw=5)   # station sign
    label(c, "BAHNHOF", x0 + PW / 2, y0 + 98, 50, col=(1, 1, 1))
    label(c, "= TRAIN STATION", x0 + PW / 2, y0 + 160, 30, col=INK)
    label(c, "= I DON'T UNDERSTAND A THING!", x0 + PW / 2, y0 + 400, 34, col=MAROON, a=ease(prog(q, 0.4, 0.6)))

# ---------- 2 Sweden: no cow on the ice (snow)
PX0, PX1 = 1180, 1880                    # the frozen pond
COWX = 1560
def w_cow(c, s):
    t = s.t; sl = B_(s, "slide")
    camx, zoom = cam_base(s, 60, 1.0 + 0.05 * ease(prog(t, sl["t0"], sl["t0"] + 0.5)) * (1 - ease(prog(t, B_(s, "nocow")["t0"], B_(s, "nocow")["t0"] + 0.8))))
    return camx, zoom, lambda: _w_cow(c, s)

def _w_cow(c, s):
    t = s.t; rs, sl, nc = B_(s, "rescue"), B_(s, "slide"), B_(s, "nocow")
    ice_pond(c, PX0, PX1, GY - 12)
    kiki(c, s, KX, look=(1, 0))
    if t < sl["t0"]:
        cow(c, COWX, GY - 10, 0.9, s.T, splay=0.25 + 0.1 * math.sin(s.T * 4), look=(1, 0) if t < rs["t0"] else (-1, 0))
        x = lerp(BX, COWX - 300, ease(P(s, "rescue", 0.3, 1.6))) if t >= rs["t0"] else BX
        bruno(c, s, x, look=(1, 0) if t >= rs["t0"] else (-1, 0), jump=-14 * abs(math.sin(t * 9)) if 0 < P(s, "rescue", 0.3, 1.6) < 1 else 0)
        return
    if t < nc["t0"] + 0.4:                                                # both slide and spin on the ice
        q = t - sl["t0"]
        fall = ease(prog(t, sl["t0"] + 2.2, sl["t0"] + 2.5))
        cx = COWX + 70 * math.sin(q * 2.4)
        cow(c, cx, GY - 10, 0.9, s.T, splay=min(1, 0.3 + q * 0.5), spin=0.25 * math.sin(q * 5) * (1 - fall) + 0.0, look=(math.sin(q * 6), -0.4))
        bx = COWX - 300 + 160 * math.sin(q * 1.8 + 1)
        bruno(c, s, bx, look=(1, -0.2), rot=(0.5 * math.sin(q * 6)) * (1 - fall) + 1.45 * fall, pose="both_up", mood="panic" if t < nc["t0"] else None)
        return
    q = ease(P(s, "nocow", 0.4, 2.0))                                     # the cow walks off the ice; Bruno back to his spot
    cow(c, lerp(COWX, 1980, q), GY - 10, 0.9, s.T, splay=0.3 * (1 - q), look=(-1, 0))
    up = ease(P(s, "nocow", 0.4, 1.0))
    bruno(c, s, lerp(COWX - 300 + 160 * math.sin((nc["t0"] - sl["t0"]) * 1.8 + 1), BX, q), look=(-1, 0), rot=1.45 * (1 - up))

def draw_nocow(c, s):
    phrase_card(c, s, "SE", "Det är ingen ko på isen", "there's no cow on the ice", bg=(0.92, 0.96, 1.0))

def draw_relax(c, s):
    x0, y0 = PX, PY; q = ease(P(s, "relax", 0.3, 1.0))
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.94, 0.99); c.fill()
    c.rectangle(x0, y0 + 300, PW, PH - 300); c.set_source_rgb(0.97, 0.98, 1.0); c.fill()
    ell(c, x0 + 420, y0 + 330, 200, 34); fill_stroke(c, (0.74, 0.90, 0.98), lw=4)            # an empty, calm pond
    cow(c, x0 + 160, y0 + 330, 0.62, s.T, look=(1, -0.2))
    label(c, "NO COW ON THE ICE", x0 + 420, y0 + 250, 34, col=(0.20, 0.45, 0.70), a=q)
    label(c, "= RELAX!", x0 + PW / 2, y0 + 110, 76, col=(0.10, 0.55, 0.30), a=q)

def draw_backend(c, s):
    x0, y0 = PX, PY; q = ease(P(s, "backend", 1.6, 2.4))
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.86, 0.94, 0.99); c.fill()
    c.rectangle(x0, y0 + 300, PW, PH - 300); c.set_source_rgb(0.97, 0.98, 1.0); c.fill()
    ell(c, x0 + 220, y0 + 316, 220, 30); fill_stroke(c, (0.74, 0.90, 0.98), lw=4)           # ice on the left, land on the right
    label(c, "ICE", x0 + 160, y0 + 390, 34, col=(0.20, 0.45, 0.70))
    label(c, "LAND", x0 + 520, y0 + 390, 34, col=(0.35, 0.50, 0.30))
    cow(c, x0 + 400, y0 + 312, 0.75, s.T, look=(-1, 0))                  # front hooves on the ice, back end on land
    c.save(); c.translate(x0 + PW - 90, y0 + 110); c.scale(q + 0.01, q + 0.01)
    c.arc(0, 0, 52, 0, 2 * math.pi); fill_stroke(c, (0.10, 0.62, 0.30), lw=5)
    c.move_to(-24, 2); c.line_to(-6, 22); c.line_to(26, -18); c.set_source_rgb(1, 1, 1); c.set_line_width(10); c.set_line_cap(1); c.stroke()
    c.restore()

# ---------- 3 France: put down a rabbit (river)
BOXX = 870
def w_rabbit(c, s):
    camx, zoom = cam_base(s, 20, 1.0)
    return camx, zoom, lambda: _w_rabbit(c, s)

def _w_rabbit(c, s):
    t = s.t; gf, hp = B_(s, "gift"), B_(s, "hop")
    kiki(c, s, KX - 120, look=(1, 0) if t < hp["t0"] + 0.5 else (1, -0.3))
    if t < gf["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    put = ease(P(s, "gift", 0.8, 1.6))
    if t < hp["t0"]:
        bx = lerp(BX + 60, BOXX + 20, put)
        gift_box(c, bx, lerp(GY - 150, GY, put), 0.8)
        bruno(c, s, BX, look=(-1, 0.2), pose="present")
        return
    lid = ease(P(s, "hop", 0.0, 0.5))
    gift_box(c, BOXX + 20, GY, 0.8, lid=lid)
    q = prog(t, hp["t0"] + 0.4, hp["t0"] + 2.6)                           # the rabbit springs out, hops past Bruno and away
    if q > 0:
        n = 4; k = min(n - 1, int(q * n)); f = q * n - k
        x = lerp(BOXX + 20, 2150, q); y = GY - 260 * math.sin(math.pi * f) - (90 if k == 0 and f < 0.3 else 0)
        rabbit(c, x, y, 0.9, s.T, hop=f)
    bruno(c, s, BX, look=(1, -0.2) if q > 0.4 else (-1, 0.3), mood="shock" if t >= hp["t0"] + 0.4 else None,
          pose="both_up" if t >= hp["t0"] + 1.4 else None)

def draw_date(c, s):
    phrase_card(c, s, "FR", "Poser un lapin", "to put down a rabbit")
    rabbit(c, PX + 120, PY + 160, 0.55, s.T, look=(1, 0))

def draw_clock(c, s):
    x0, y0 = PX, PY; q = P(s, "clock", 0.0, 3.4)
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.95, 0.92, 0.98); c.fill()
    bench(c, x0 + 230, y0 + 390, 0.9)
    bouquet(c, x0 + 150, y0 + 300, 0.9)
    clock_face(c, x0 + 500, y0 + 170, 110, 7.0 + 2.5 * q)
    label(c, "WAITING...", x0 + 500, y0 + 360, 40, col=MAROON)
    label(c, "...AND WAITING", x0 + 500, y0 + 410, 30, col=INK, a=ease(prog(q, 0.5, 0.7)))

def draw_throat(c, s):
    x0, y0 = PX, PY; q = ease(P(s, "throat", 3.0, 3.8))
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    flag(c, x0 + 60, y0 + 50, 120, 80, "FR")
    label(c, "UN CHAT DANS LA GORGE", x0 + PW / 2 + 60, y0 + 104, 36, col=MAROON)
    C.cat(c, x0 + 180, y0 + 360, 0.62, s.T, look=(1, 0))
    label(c, "A CAT", x0 + 180, y0 + 410, 30, col=INK)
    if q > 0:
        W2.frog(c, x0 + 480, y0 + 330, 1.6 * q + 0.01, s.T)
        label(c, "A FROG", x0 + 480, y0 + 410, 30, col=INK, a=q)
        arrow(c, x0 + 290, y0 + 280, x0 + 380, y0 + 280, a=q)
    label(c, "= A CROAKY VOICE", x0 + PW / 2, y0 + 190, 30, col=(0.35, 0.35, 0.40))

# ---------- 4 Russia: noodles on your ears (night town)
def w_noodles(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_noodles(c, s)

def _w_noodles(c, s):
    t = s.t; sp, tl, bl = B_(s, "slurp"), B_(s, "spill"), B_(s, "believe")
    kiki(c, s, KX, look=(1, 0))
    if t < sp["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    if t < tl["t0"]:                                                      # holding the bowl, slurping
        bruno(c, s, BX, look=(-1, 0.3), pose="present")
        noodle_bowl(c, BX - 40, GY - 150 + 6 * math.sin(t * 6), 0.8)
        return
    q = prog(t, tl["t0"], tl["t0"] + 0.55)                                # the bowl flips up and lands upside-down on his head
    bob = 5 * math.sin(s.T * 2 * math.pi * 0.7 + 1) - 4 * mouth(s, "bruno")
    hx, hy = BX, GY + (-318 + bob)
    bx = lerp(BX - 40, hx, ease(q)); by = lerp(GY - 150, hy, ease(q)) - 220 * math.sin(math.pi * q)
    excited = bl["t0"] <= t < bl["t1"]
    bruno(c, s, BX, look=(-1, -0.2), mood="shock" if t < tl["t1"] else ("excited" if excited else None),
          pose="both_up" if t < tl["t0"] + 1.0 or excited else None)
    noodles_on_ears(c, s, BX, drop=ease(prog(t, tl["t0"] + 0.3, tl["t0"] + 0.7)), a=min(1, prog(t, tl["t0"] + 0.3, tl["t0"] + 0.4) * 10))
    noodle_bowl(c, bx, by, 0.8, rot=math.pi * ease(q), full=1 - q)
    if excited:
        for k in range(3):
            IZ_star(c, BX + 140 * math.cos(s.T * 3 + k * 2.1), GY - 420 + 30 * math.sin(s.T * 4 + k), 14)

def draw_tale(c, s):
    x0, y0 = PX, PY; q = P(s, "tale", 0.3, 4.0)
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.10, 0.12, 0.28); c.fill()
    R = random.Random(4)
    for k in range(40):
        c.arc(x0 + R.uniform(0, PW), y0 + R.uniform(0, PH), R.uniform(1.5, 3.5), 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.9, 0.9); c.fill()
    moon_disc(c, x0 + PW - 130, y0 + 120, 80)
    gx, gy = lerp(x0 + 120, x0 + PW - 240, ease(q)), lerp(y0 + 360, y0 + 160, ease(q))
    PO.goose(c, gx, gy, 1.2, flap=math.sin(s.T * 9))
    IZ.parrot(c, gx - 4, gy - 22, s=0.28, t=s.T, mood="happy", look=(1, -0.3), pose="rest")
    label(c, "KIKI'S STORY", x0 + 140, y0 + 60, 30, col=GOLD)

def draw_russian(c, s):
    phrase_card(c, s, "RU", "Вешать лапшу на уши", "to hang noodles on someone's ears", nsize=48)

def draw_dont(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    speech(c, x0 + PW / 2, y0 + 170, 560, 190, "DON'T HANG NOODLES\nON MY EARS!", size=46, col=MAROON)
    label(c, "= STOP FOOLING ME!", x0 + PW / 2, y0 + 380, 42, col=INK)

# ---------- 5 Japan: borrow a cat's paws (room)
TABX = 1430
def w_cat(c, s):
    t = s.t; kn = B_(s, "knock")
    camx, zoom = cam_base(s, 40, 1.0 + 0.06 * ease(prog(t, kn["t0"], kn["t0"] + 0.6)) * (1 - ease(prog(t, kn["t1"], kn["t1"] + 0.5))))
    return camx, zoom, lambda: _w_cat(c, s)

def _w_cat(c, s):
    t = s.t; bz, kn = B_(s, "busy"), B_(s, "knock")
    top = C.side_table(c, TABX, GY, 1.0)
    n = 1 + int(5 * P(s, "busy", 0.2, 1.6)) if t >= bz["t0"] else 1
    dish_stack(c, TABX + 70, top - 8, n, 0.8)
    smug = t >= kn["t0"] + 1.0
    swipe = 0.0
    if kn["t0"] <= t < kn["t0"] + 1.2:
        swipe = 0.5 + 0.5 * math.sin((t - kn["t0"]) * 9) if t > kn["t0"] + 0.4 else P(s, "knock", 0.0, 0.4)
    C.cat(c, TABX - 60, top, 0.72, s.T, look=(-0.6, 0.4) if t < kn["t0"] + 1.0 else (0.5, -0.1), mood="smug" if smug else "calm",
          lick=swipe)
    if t >= bz["t0"]:                                                      # the plate Bruno gives her, then the fall
        if t < kn["t0"] + 0.9:
            px = lerp(BX + 90, TABX - 160, ease(P(s, "busy", 0.6, 1.4))); py = lerp(GY - 160, top - 8, ease(P(s, "busy", 0.6, 1.4)))
            if t >= kn["t0"] + 0.5: px = lerp(TABX - 160, TABX - 225, ease(P(s, "knock", 0.5, 0.9)))
            plate_prop(c, px, py, 0.8)
        else:
            q = prog(t, kn["t0"] + 0.9, kn["t0"] + 1.6)
            if q < 1: plate_prop(c, TABX - 240 - 20 * q, lerp(top - 8, GY - 10, q * q), 0.8, rot=3 * q)
            else: plate_prop(c, TABX - 260, GY - 10, 0.8, broken=min(1, (t - kn["t0"] - 1.6) * 4))
    kiki(c, s, KX - 120, look=(1, 0))
    look = (1, 0.2) if kn["t0"] <= t < kn["t1"] + 0.6 else (-1, 0)
    bruno(c, s, BX - 40, look=look, mood="shock" if kn["t0"] + 1.6 <= t < kn["t1"] + 1.5 else None,
          pose="present" if bz["t0"] <= t < kn["t0"] else None)

def draw_japanese(c, s):
    phrase_card(c, s, "JP", "猫の手も借りたい", "I'd even borrow a cat's paws", font="IZ CJK", nsize=60, roman="neko no te mo karitai")

def draw_year(c, s):
    x0, y0 = PX, PY; q = P(s, "year", 0.3, 3.0)
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    rrect(c, x0 + 60, y0 + 60, 220, 250, 14); fill_stroke(c, (1, 1, 1), lw=5)                 # calendar page
    c.rectangle(x0 + 60, y0 + 60, 220, 66); c.set_source_rgb(0.86, 0.20, 0.22); c.fill()
    label(c, "DECEMBER", x0 + 170, y0 + 106, 32, col=(1, 1, 1))
    label(c, "31", x0 + 170, y0 + 260, 120, col=INK)
    jobs = ["CLEAN THE HOUSE", "WRITE CARDS", "COOK", "SHOP", "WASH DISHES", "AND MORE..."]
    for i, j in enumerate(jobs):
        a = ease(prog(q, i * 0.12, i * 0.12 + 0.12))
        c.rectangle(x0 + 330, y0 + 76 + 52 * i, 26, 26); c.set_source_rgba(*INK, a); c.set_line_width(4); c.stroke()
        c.select_font_face("Montserrat", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(26)
        c.move_to(x0 + 372, y0 + 99 + 52 * i); c.set_source_rgba(*INK, a); show(c, j)
    label(c, "THE NEW YEAR RUSH", x0 + PW / 2, y0 + 400, 40, col=MAROON)

# ---------- 6 Portugal: pay the duck (harbour)
DUCKS = [(1300, 0.0), (1480, 0.35), (1650, 0.7)]
def w_duck(c, s):
    camx, zoom = cam_base(s, 30, 1.0)
    return camx, zoom, lambda: _w_duck(c, s)

def _w_duck(c, s):
    t = s.t; fd, fe, bl = B_(s, "feed"), B_(s, "feast"), B_(s, "bill")
    kiki(c, s, KX - 100, look=(1, 0))
    if t >= fd["t0"]:
        cr = 1 - P(s, "feast", 0.2, 2.2)
        if cr > 0: crumbs(c, 1470, GY - 6, int(26 * cr) + 1, seed=5)
        for i, (dx, ph) in enumerate(DUCKS):
            arrive = ease(P(s, "feed", 0.8 + ph, 2.0 + ph))
            leave = ease(P(s, "bill", 0.6 + 0.2 * i, 2.2 + 0.2 * i)) if t >= bl["t0"] else 0.0
            x = lerp(2150 + 120 * i, dx, arrive) + 900 * leave
            pk = max(0, math.sin((t - fe["t0"]) * 9 + i * 1.7)) if fe["t0"] <= t < fe["t1"] + 0.3 else 0.0
            duck(c, x, GY - 4, 0.95, s.T, peck=pk, walk=(s.T * 1.8 + ph) if (0 < arrive < 1 or leave > 0) else 0.0, flip=leave > 0)
    if t < fd["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    throw = fd["t0"] + 0.4 <= t < fd["t0"] + 1.6
    bruno(c, s, BX, look=(1, 0.2) if t < bl["t0"] else (0, -0.6) if t < bl["t0"] + 0.8 else (-1, 0),
          pose="up" if throw else ("present" if t >= bl["t0"] + 0.7 else None),
          mood="shock" if bl["t0"] + 0.7 <= t < bl["t1"] + 2.5 else None)
    if throw:
        for k in range(6):
            q = ((t - fd["t0"] - 0.4) * 1.6 + k / 6) % 1
            ell(c, lerp(BX + 80, 1470 + 40 * math.sin(k), q), GY - 220 - 200 * math.sin(math.pi * q) + 210 * q, 8, 6)
            c.set_source_rgb(0.90, 0.72, 0.42); c.fill()
    if t >= bl["t0"]:                                                     # the bill floats down into Bruno's paws and unrolls
        q = ease(P(s, "bill", 0.0, 0.75)); L = ease(P(s, "bill", 0.75, 1.6))
        bill_paper(c, BX + 185, lerp(-300, GY - 330, q), 0.75, rot=0.3 * (1 - q) * math.sin(t * 6), L=L)   # at his side: never over his face

def draw_blame(c, s):
    phrase_card(c, s, "PT", "Pagar o pato", "to pay the duck")
    duck(c, PX + 110, PY + 200, 0.6, s.T)

def draw_brazil(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    flag(c, x0 + 90, y0 + 90, 210, 140, "PT"); flag(c, x0 + PW - 300, y0 + 90, 210, 140, "BR")
    label(c, "PORTUGAL", x0 + 195, y0 + 280, 34, col=INK); label(c, "BRAZIL", x0 + PW - 195, y0 + 280, 34, col=INK)
    label(c, "SAME SAYING, SAME MEANING", x0 + PW / 2, y0 + 380, 36, col=MAROON)

# ---------- 7 Poland: not my circus, not my monkeys (savanna)
TENTX = 1600
def w_circus(c, s):
    t = s.t; ch = B_(s, "chaos")
    camx, zoom = cam_base(s, 50, 1.0 + 0.06 * ease(prog(t, ch["t0"], ch["t0"] + 0.6)) * (1 - ease(prog(t, ch["t1"], ch["t1"] + 0.8))))
    return camx, zoom, lambda: _w_circus(c, s)

def _w_circus(c, s):
    t = s.t; tn, ch, lv = B_(s, "tent"), B_(s, "chaos"), B_(s, "leave")
    if t >= tn["t0"]:
        g = back(P(s, "tent", 0.6, 1.3))
        c.save(); c.translate(TENTX, GY - 4); c.scale(max(1e-3, g), max(1e-3, g)); circus_tent(c, 0, 0, 0.9, T=s.T); c.restore()
    if t >= ch["t0"]:                                                      # monkeys juggling, bouncing, flinging bananas
        q = t - ch["t0"]
        for i in range(2):
            mx = TENTX - 160 + 320 * i + 60 * math.sin(q * 2 + i * 2)
            hop = -120 * abs(math.sin(q * 4 + i * 1.3))
            monkey(c, mx, GY - 6 + hop, 0.85, s.T, arms=1.0, flip=i == 1, look=(-1, 0) if i == 0 else (1, 0))
            for k in range(3):
                ang = q * 5 + k * 2 * math.pi / 3 + i
                banana(c, mx + 70 * math.cos(ang), GY - 300 + hop + 60 * math.sin(ang), 0.7, rot=ang)
        if q < 2.4:
            fq = prog(q, 1.6, 2.3)                                          # one banana flies at Bruno
            if 0 < fq < 1: banana(c, lerp(TENTX - 160, BX + 20, fq), GY - 300 - 160 * math.sin(math.pi * fq), 0.8, rot=fq * 12)
        monkey(c, TENTX + 230, GY - 470, 0.7, s.T, hang=True, arms=0.5 + 0.5 * math.sin(q * 6))
    kiki(c, s, KX - 60, look=(1, 0))
    if t < lv["t0"]:
        hit = ch["t0"] + 2.3 <= t < ch["t0"] + 3.0
        bruno(c, s, BX, look=(1, -0.2) if t >= tn["t0"] else (-1, 0), mood="shock" if hit else None, rot=-0.15 if hit else 0)
        if hit: stars_over(c, BX, GY - 360, t, ch["t0"] + 2.3, n=3, r=70)
    else:                                                                 # turns his back on it and marches off
        q = ease(P(s, "leave", 0.2, 1.4))
        bruno(c, s, lerp(BX, KX + 260, q), look=(-1, 0), flip=False, pose="rest" if q >= 1 else None,
              jump=-12 * abs(math.sin(t * 9)) if 0 < q < 1 else 0)

def draw_polish(c, s):
    phrase_card(c, s, "PL", "Nie mój cyrk, nie moje małpy", "not my circus, not my monkeys", nsize=42)

def draw_english(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    speech(c, x0 + PW / 2, y0 + 160, 560, 180, "NOT MY CIRCUS,\nNOT MY MONKEYS!", size=46, col=MAROON)
    label(c, "= NOT MY PROBLEM", x0 + PW / 2, y0 + 380, 44, col=INK)

# ---------- 8 China: horse horse, tiger tiger (meadow)
def w_horse(c, s):
    camx, zoom = cam_base(s, 0, 1.0)
    return camx, zoom, lambda: _w_horse(c, s)

def _w_horse(c, s):
    t = s.t; co, ga = B_(s, "costume"), B_(s, "gallop")
    kiki(c, s, KX, look=(1, 0))
    if t < co["t0"]:
        bruno(c, s, BX, look=(-1, 0)); return
    on = ease(P(s, "costume", 0.3, 0.9))
    if t < ga["t0"]:
        bruno(c, s, BX, look=(-1, -0.2))
        hobby_horse(c, BX, GY, 0.9 * on + 0.01, T=s.T)
        tiger_ears(c, s, BX, jump=-200 * (1 - on))
        return
    q = t - ga["t0"]                                                       # gallops right and back, then trips
    trip = ease(prog(t, ga["t0"] + 1.7, ga["t0"] + 2.0))
    x = BX + 300 * math.sin(min(q, 1.7) / 1.7 * math.pi) * (1 if q < 1.7 else 0) + (0 if q < 1.7 else 0)
    hop = -40 * abs(math.sin(q * 10)) * (1 - trip)
    fl = 0.4 < q / 1.7 * 2 < 1.4 and q < 1.7 and math.cos(min(q, 1.7) / 1.7 * math.pi) < 0
    rot = 1.45 * trip
    still_down = t < ga["t1"] + 1.4
    if not still_down:
        up = ease(prog(t, ga["t1"] + 1.4, ga["t1"] + 1.9)); rot = 1.45 * (1 - up)
    bruno(c, s, x, look=(1, -0.2) if not fl else (-1, -0.2), flip=fl, jump=hop, rot=rot, pose="up" if q < 1.7 else None,
          mood="excited" if q < 1.7 else ("sad" if t >= ga["t1"] else "shock"))
    if trip <= 0:                                                          # ridden: bobs with each hop
        hobby_horse(c, x, GY + hop, 0.9, rot=0.08 * math.sin(q * 10), T=s.T, flip=fl)
    else:                                                                  # dropped: flies ahead and lands flat on the grass
        hobby_horse(c, x + 520 * trip, GY - 60 * math.sin(trip * math.pi) + 52 * trip, 0.9, rot=0.55 * trip, T=s.T)
    tiger_ears(c, s, x, jump=hop, rot=rot)

def draw_chinese(c, s):
    phrase_card(c, s, "CN", "马马虎虎", "horse horse, tiger tiger", font="IZ CJK", nsize=64, roman="mǎ mǎ hū hū")

def tiger_horse_painting(c, x, y, w, h, T):
    c.rectangle(x, y, w, h); fill_stroke(c, (1.0, 0.98, 0.92), lw=5)
    c.save(); c.rectangle(x + 6, y + 6, w - 12, h - 12); c.clip()
    PO.horse(c, x + w * 0.45, y + h * 0.72, 2.2, t=0.0, rider=(0.98, 0.98, 0.95), a=1.0)
    hx, hy = x + w * 0.72, y + h * 0.30                                       # a tiger's head on the horse's neck
    c.arc(hx, hy, 46, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.58, 0.12), lw=5)
    for k in (-1, 0, 1):
        c.move_to(hx + 20 * k, hy - 44); c.line_to(hx + 14 * k, hy - 20); c.set_source_rgb(*INK); c.set_line_width(6); c.stroke()
    for sgn in (-1, 1):
        c.arc(hx + sgn * 34, hy - 34, 14, 0, 2 * math.pi); fill_stroke(c, (0.98, 0.58, 0.12), lw=4)
        C.eye(c, hx + sgn * 16, hy - 6, 8)
    ell(c, hx, hy + 22, 20, 12); c.set_source_rgb(1.0, 0.92, 0.80); c.fill()
    c.restore()

def draw_painter(c, s):
    x0, y0 = PX, PY; q = ease(P(s, "painter", 0.4, 2.2))
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.96, 0.93, 0.88); c.fill()
    for sgn in (-1, 1):
        C.limb(c, [(x0 + 330, y0 + 60), (x0 + 330 + sgn * 160, y0 + 420)], (0.55, 0.36, 0.22), 12)
    c.save(); c.rectangle(x0 + 150, y0 + 70, 360 * q + 1, 260); c.clip()
    tiger_horse_painting(c, x0 + 150, y0 + 70, 360, 260, s.T)
    c.restore()
    c.rectangle(x0 + 150, y0 + 70, 360, 260); c.set_source_rgb(*INK); c.set_line_width(5); c.stroke()
    label(c, "HORSE? TIGER?", x0 + PW / 2, y0 + 395, 44, col=MAROON, a=ease(P(s, "painter", 2.0, 2.6)))

def draw_howru(c, s):
    x0, y0 = PX, PY; q = ease(P(s, "howru", 2.6, 3.2))
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    speech(c, x0 + 250, y0 + 120, 400, 110, "HOW'S YOUR CHINESE?", size=36, col=INK, tail=(-1, 1))
    if q > 0:
        c.save(); c.translate(x0 + PW - 230, y0 + 290); c.scale(q, q)
        rrect(c, -170, -60, 340, 120, 26); fill_stroke(c, (1.0, 0.96, 0.80), lw=5)
        text(c, "马马虎虎!", 0, 26, 64, col=MAROON, font="IZ CJK")
        c.restore()
        label(c, "= SO-SO!", x0 + PW - 230, y0 + 410, 34, col=MAROON, a=q)

# ---------- 9 Italy: into the wolf's mouth (dusk)
WOLFX = 1560
def w_wolf(c, s):
    t = s.t; yw = B_(s, "yawn")
    camx, zoom = cam_base(s, 40, 1.0 + 0.06 * ease(prog(t, yw["t0"], yw["t0"] + 0.8)) * (1 - ease(prog(t, yw["t1"], yw["t1"] + 0.6))))
    return camx, zoom, lambda: _w_wolf(c, s)

def _w_wolf(c, s):
    t = s.t; wi, yw, hf = B_(s, "wolfin"), B_(s, "yawn"), B_(s, "huff")
    if t >= wi["t0"]:
        arrive = ease(P(s, "wolfin", 0.2, 1.4)); leave = ease(P(s, "huff", 0.6, 1.6)) if t >= hf["t0"] else 0.0
        vv = B_(s, "viva")
        if t >= vv["t0"]: leave = 1 - ease(P(s, "viva", 0.6, 1.8))
        yq = P(s, "yawn", 0.2, 2.0); yawn = math.sin(math.pi * yq) if 0 < yq < 1 else 0.0
        huff = 1.0 if hf["t0"] <= t < vv["t0"] + 0.6 else 0.0
        wolf(c, lerp(2200, WOLFX, arrive) + 900 * leave, GY - 4, 1.05, s.T, yawn=yawn, huff=huff,
             flip=leave > 0.05 and t < vv["t0"],
             look=(-1, 0.2), blink=int(s.T * 2) % 7 == 0)
    kiki(c, s, KX - 60, look=(1, 0) if t < hf["t0"] else (1, -0.2))
    yq = P(s, "yawn", 0.0, 2.4)
    if wi["t0"] <= t < yw["t1"] + 0.3:
        lean = 0.0 if t < yw["t0"] else 0.18 * math.sin(math.pi * clamp(yq * 1.6)) if yq < 0.62 else -0.1
        jump = -90 * math.sin(math.pi * prog(yq, 0.62, 0.85)) if 0.62 <= yq < 0.85 else 0
        bruno(c, s, BX - 30 * (yq > 0.62), look=(1, 0), rot=lean, jump=jump, mood="panic" if t < yw["t0"] or yq > 0.62 else "shock",
              pose="both_up")
    else:
        bruno(c, s, BX, look=(1, 0) if t < hf["t1"] else (-1, 0))

def draw_italian(c, s):
    phrase_card(c, s, "IT", "In bocca al lupo", "into the wolf's mouth")

def draw_reply(c, s):
    x0, y0 = PX, PY; q = ease(P(s, "reply", 1.4, 2.0))
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.98, 0.95, 0.86); c.fill()
    speech(c, x0 + 240, y0 + 120, 380, 110, "IN BOCCA AL LUPO!", size=36, col=INK, tail=(-1, 1))
    label(c, "= GOOD LUCK!", x0 + 240, y0 + 225, 28, col=(0.10, 0.55, 0.30))
    if q > 0:
        c.save(); c.translate(x0 + PW - 230, y0 + 300); c.scale(q, q)
        speech(c, 0, 0, 380, 110, "CREPI IL LUPO!", size=38, col=MAROON, tail=(1, 1), fill=(1.0, 0.96, 0.80))
        c.restore()
        label(c, "= MAY THE WOLF CROAK!", x0 + PW - 310, y0 + 412, 28, col=MAROON, a=q)

def draw_leg(c, s):
    x0, y0 = PX, PY
    c.rectangle(x0, y0, PW, PH); c.set_source_rgb(0.20, 0.10, 0.16); c.fill()
    for sgn in (-1, 1):                                                   # stage curtains
        for k in range(4):
            cx = x0 + PW / 2 + sgn * (PW / 2 - 40 - 34 * k)
            c.move_to(cx, y0); c.curve_to(cx - 20 * sgn, y0 + 150, cx + 10 * sgn, y0 + 300, cx - 10 * sgn, y0 + PH)
            c.set_source_rgb(0.70, 0.08, 0.14); c.set_line_width(46); c.stroke()
    c.rectangle(x0, y0 + 330, PW, PH - 330); c.set_source_rgb(0.55, 0.36, 0.22); c.fill()
    c.arc(x0 + PW / 2, y0 + 60, 260, math.pi * 0.25, math.pi * 0.75); c.set_source_rgba(1, 0.95, 0.7, 0.25); c.fill()
    speech(c, x0 + PW / 2, y0 + 170, 420, 120, "BREAK A LEG!", size=52, col=MAROON, tail=(0, 1))
    label(c, "= GOOD LUCK ON STAGE", x0 + PW / 2, y0 + 400, 36, col=(1, 0.92, 0.7))

# ---------- outro (harbour)
def w_outro(c, s):
    camx, zoom = cam_base(s, 30, 1.0)
    return camx, zoom, lambda: _w_outro(c, s)

def _w_outro(c, s):
    t = s.t; te = B_(s, "tom_end")
    street_lamp(c, LAMPX + 760, wob=0.10 * math.sin(14 * (t - te["t0"] - 1.4)) * math.exp(-3 * (t - te["t0"] - 1.4)) if t >= te["t0"] + 1.4 else 0.0)
    kiki(c, s, KX, look=(1, 0))
    if t < te["t0"]:
        bruno(c, s, BX, look=(1, -0.3) if s.t >= B_(s, "last")["t0"] else (-1, 0)); return
    x = lerp(BX, LAMPX + 760 - 170, ease(P(s, "tom_end", 0.8, 1.4)))
    hit = t >= te["t0"] + 1.4
    bruno(c, s, x, look=(1, 0), pose="both_up", rot=0.2 if hit else 0.06 * math.sin(t * 6), mood="shock" if hit else None)
    for i, (ex, ey) in enumerate(bruno_eyes(s, x, rot=0.2 if hit else 0.06 * math.sin(t * 6))):
        q = ease(P(s, "tom_end", 0.2 + 0.3 * i, 0.55 + 0.3 * i))
        if q > 0: tomato(c, ex, lerp(-120, ey, q), 40)
    if hit: stars_over(c, x, GY - 360, t, te["t0"] + 1.45)

WORLD = {"intro": w_intro, "tomato": w_tomato, "cow": w_cow, "rabbit": w_rabbit, "noodles": w_noodles, "cat": w_cat,
         "duck": w_duck, "circus": w_circus, "horse": w_horse, "wolf": w_wolf, "outro": w_outro}

def world_overlays(c, s):
    k = s.seg["key"]
    if k == "tomato":
        card_panel(c, s, "german", None, "GERMANY", draw_german)
        card_panel(c, s, "snake", None, "IN ENGLISH", draw_snake)
        card_panel(c, s, "bahnhof", None, "ANOTHER GERMAN ONE", draw_bahnhof)
    elif k == "cow":
        card_panel(c, s, "nocow", None, "SWEDEN", draw_nocow)
        card_panel(c, s, "relax", None, "WHAT IT MEANS", draw_relax)
        card_panel(c, s, "backend", None, "THE LONG VERSION", draw_backend)
    elif k == "rabbit":
        card_panel(c, s, "date", None, "FRANCE", draw_date)
        card_panel(c, s, "clock", None, "WHAT IT MEANS", draw_clock)
        card_panel(c, s, "throat", None, "ANOTHER FRENCH ONE", draw_throat)
    elif k == "noodles":
        card_panel(c, s, "tale", "believe", "THE STORY", draw_tale, dark=True)
        card_panel(c, s, "russian", None, "RUSSIA", draw_russian)
        card_panel(c, s, "dont", None, "HOW TO USE IT", draw_dont)
    elif k == "cat":
        card_panel(c, s, "japanese", None, "JAPAN", draw_japanese)
        card_panel(c, s, "year", None, "WHEN PEOPLE SAY IT", draw_year)
    elif k == "duck":
        card_panel(c, s, "blame", None, "PORTUGAL", draw_blame)
        card_panel(c, s, "brazil", None, "ALSO IN BRAZIL", draw_brazil)
    elif k == "circus":
        card_panel(c, s, "polish", None, "POLAND", draw_polish)
        card_panel(c, s, "english", None, "IN ENGLISH", draw_english)
    elif k == "horse":
        card_panel(c, s, "chinese", None, "CHINA", draw_chinese)
        card_panel(c, s, "painter", None, "A POPULAR STORY", draw_painter)
        card_panel(c, s, "howru", None, "HOW PEOPLE USE IT", draw_howru)
    elif k == "wolf":
        card_panel(c, s, "italian", None, "ITALY", draw_italian)
        card_panel(c, s, "reply", "huff", "THE REPLY", draw_reply)
        card_panel(c, s, "leg", None, "IN ENGLISH", draw_leg, dark=True)

def world_filter(surf, c, s):
    return False

# ================================================================== thumbnail
def thumbnail(env):
    """Bruno with two tomatoes on his eyes on the harbour quay: TOMATOES ON YOUR EYES?!"""
    s = E.make_state(30.0, env)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(surf)
    camx, zoom = 60.0, 1.5
    for nm in ("sky", "far", "mid", "ground"): E.paint_layer(c, "harbour", nm, camx, zoom)
    c.save(); E.char_xform(c, camx, zoom)
    bx = 1320
    bruno(c, s, bx, look=(-1, 0), mood="happy", pose="both_up", rot=-0.08)
    tomato_eyes(c, s, bx, rot=-0.08)
    c.restore()
    E.paint_layer(c, "harbour", "front", camx, zoom)
    big_text(c, "TOMATOES", 560, 250, 150, fill=(1, 0.86, 0.3), sw=18)
    big_text(c, "ON YOUR EYES?!", 560, 430, 128, fill=(1, 1, 1), sw=18)
    c.save(); c.translate(1010, 150); c.rotate(math.radians(10))               # a German flag sticker
    rrect(c, -96, -66, 192, 132, 18); fill_stroke(c, (1, 1, 1), lw=8); flag(c, -80, -50, 160, 100, "DE"); c.restore()
    c.save(); c.translate(560, 585); c.rotate(math.radians(-4))
    rrect(c, -400, -58, 800, 104, 52); fill_stroke(c, INK, lw=6)
    big_text(c, "WORLD SAYINGS: REAL OR FAKE?", 0, 22, 56, fill=(1, 0.86, 0.3), sw=0); c.restore()
    surf.write_to_png(os.path.join(E.BUILD, SLUG + "_thumb.png"))

# ================================================================== wire into the engine
E.VERDICT.update({"MYTH": (("FAKE!",), (0.86, 0.12, 0.16)), "TRUE": (("REAL!",), (0.10, 0.62, 0.30))})
E.VERDICT_SHORT.update({"MYTH": "FAKE", "TRUE": "REAL"})
E.CARD_LABELS = ("REAL", "FAKE")
E.ITEM_WORD = "SAYING"
E.TITLE_TEXT = "REAL OR FAKE?"
E.END_SUB = "What's the strangest saying where you live?"
E.plate = NR.rhyme_plate
E.SLUG = SLUG
E.SEGMENTS = SEGMENTS
E.QUIZ = QUIZ
E.CUES = CUES
E.sfx = sfx
E.WORLD = WORLD
E.MONTAGE = [("TOMATOES ON YOUR EYES?", "tomato"), ("A COW ON THE ICE?", "cow"), ("NOODLES ON YOUR EARS?", "noodles"),
             ("A CAT'S PAWS?", "cat"), ("PAY THE DUCK?", "duck"), ("INTO THE WOLF'S MOUTH?", "wolf")]
E.MONTAGE_ART = montage_world
E.TITLE_SUB = "Nine strange sayings from nine countries"
E.BOARD_END = "last"
E.EXTRA_OVERLAYS = world_overlays
E.FRAME_FILTER = world_filter
E.thumbnail = thumbnail
E.QA_ACTS = ("open", "bump", "bonk", "explain", "travel", "montage", "title", "card", "guess", "strut", "pretzel", "peek",
             "german", "snake", "stamp", "idiom", "rescue", "slide", "nocow", "relax", "backend", "gift", "hop", "date",
             "clock", "slurp", "spill", "tale", "believe", "russian", "dont", "busy", "knock", "japanese", "year", "feed",
             "feast", "bill", "blame", "brazil", "tent", "chaos", "leave", "polish", "english", "costume", "gallop",
             "chinese", "painter", "howru", "bahnhof", "confused", "throat", "bag", "viva", "wolfin", "yawn", "italian", "reply", "huff", "leg", "board", "board_fill", "cta",
             "last", "tom_end", "end")
E.TEXTS = dict(
    title="Do Germans Really Say \"You Have Tomatoes on Your Eyes\"? World Sayings: Real or Fake? 🍅",
    hook=("Do Germans really say you have tomatoes on your eyes? Is there a cow on the ice in Sweden? Why would anyone hang "
          "noodles on your ears, or pay for a duck? Kiki and Bruno travel the world to test nine strange sayings from nine "
          "countries. For each one we tell you what it supposedly means: real, or made up? Guess along and keep score!"),
    facts=("Every meaning is checked against dictionaries and phrase references for each language: German \"Tomaten auf den "
           "Augen haben\", Swedish \"Det är ingen ko på isen\" (and its long version), French \"poser un lapin\", Russian "
           "\"вешать лапшу на уши\", Japanese \"猫の手も借りたい\" (neko no te mo karitai), Portuguese \"pagar o pato\", Polish "
           "\"Nie mój cyrk, nie moje małpy\", Chinese \"马马虎虎\" (mǎmǎhūhū) and Italian \"In bocca al lupo\" with its reply "
           "\"Crepi il lupo\"."),
    hashtags="#IdiomZoo #idioms #languages #funfacts #learnenglish #realorfake",
    tags=["idiom zoo", "idioms from around the world", "funny idioms", "foreign idioms", "world sayings", "german idioms",
          "tomatoes on your eyes", "no cow on the ice", "poser un lapin", "noodles on your ears", "cat's paws japanese",
          "pagar o pato", "not my circus not my monkeys", "ma ma hu hu", "in bocca al lupo", "real or fake",
          "learn english", "language facts"])

if __name__ == "__main__":
    E.main(sys.argv)
