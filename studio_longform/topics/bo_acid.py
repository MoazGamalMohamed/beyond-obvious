# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "Your Stomach Acid Dissolves Metal. Why Doesn't It Eat You?" (~8.5 min). Fri Apr 2 2027.

Your stomach is full of hydrochloric acid strong enough to dissolve zinc. The film shows how strong it is, where it
comes from (parietal cells pumping acid against a gradient of about a million to one), why it doesn't digest you
(a paper-thin mucus and bicarbonate shield, sealed cells, an enzyme with a safety catch, and a lining that is
replaced every few days), the man who let a doctor watch his digestion through a hole in his side (Beaumont and
St. Martin), what happens when the shield fails (heartburn, ulcers, and Barry Marshall drinking the germ that causes
them), and the animals with even stronger stomachs. All visuals are our own drawings.

Facts (checked Dec 21 2026; rounded on screen):
- Gastric acid is hydrochloric acid; stomach contents are typically around pH 1.5-3.5 and close to pH 1-2 when
  empty. Battery acid (sulfuric) is below pH 1. The stomach makes roughly 1.5-2 litres of gastric juice a day.
- Parietal cells secrete H+ with the H+/K+-ATPase ("proton pump"); acid in the stomach can be around a million times
  more concentrated in H+ than blood (pH ~1 vs 7.4: about 2.5 million fold).
- Acid kills many microbes in food, unfolds proteins and switches pepsinogen into pepsin (pepsin only works in acid);
  parietal cells also make intrinsic factor, needed to absorb vitamin B12.
- Zinc reacts with hydrochloric acid and gives off hydrogen. US pennies since 1982 are 97.5% zinc with a thin copper
  coat; swallowed pennies retained in the stomach corrode (O'Hara et al., Pediatric Radiology 1999; case reports).
- Protection: an adherent mucus gel (in humans roughly 0.1-0.2 mm) with bicarbonate keeps the cell surface near
  neutral while the inside of the stomach is very acidic; tight junctions seal the cells; enzymes are made in an
  inactive form. Surface cells of the stomach lining are replaced every few days (about 3-5).
- William Beaumont treated Alexis St. Martin after an accidental musket shot on Mackinac Island, June 6 1822. The
  wound left a permanent opening into the stomach; Beaumont studied digestion through it (food on silk threads) and
  published "Experiments and Observations on the Gastric Juice and the Physiology of Digestion" (1833).
  St. Martin lived until 1880.
- Barry Marshall and Robin Warren linked Helicobacter pylori to gastritis and ulcers; in 1984 Marshall drank a
  culture and developed gastritis within days. Nobel Prize in Physiology or Medicine, 2005. H. pylori makes urease,
  which turns urea into ammonia and neutralises acid around it. Roughly half of all people carry it.
- Heartburn: acid flowing back into the oesophagus, which lacks the stomach's mucus shield.
- Vultures have very acidic stomachs (pH near 1) that let them eat carcasses (Roggenbuck et al., Nat. Commun. 2014).
  The bearded vulture lives mostly on bone. Spotted hyenas digest bone and leave white, calcium-rich droppings.
"""

TITLE = "Your Stomach Acid Dissolves Metal. Why Doesn't It Eat You?"
SLUG = "BeyondObvious_Stomach_Acid"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Acid Inside You"),
    ("hour",    "How Strong Is It?"),
    ("week",    "The Invisible Shield"),
    ("year",    "A New Lining Every Few Days"),
    ("k1000",   "The Man With a Window"),
    ("million", "When the Shield Breaks"),
    ("payoff",  "Stronger Stomachs"),
]

PAL = {   # Beyond Obvious: deep night, acid green, signature yellow
    "cold":    ("0b1210", "B6F25A", "FFC23D"),
    "hour":    ("0c1226", "FFC23D", "B6F25A"),
    "week":    ("101822", "73E0FF", "FFC23D"),
    "year":    ("140c18", "FF8A9A", "B6F25A"),
    "k1000":   ("16120c", "FFC23D", "FF8A4C"),
    "million": ("1a0c10", "FF6A5A", "FFC23D"),
    "payoff":  ("0e1030", "B6F25A", "FFD24D"),
}

CLIPS = {}

NEXT = dict(when="Next Friday", title="SEE YOU NEXT FRIDAY",
            line="Next Friday: you are taller when you wake up than when you go to bed. So where does that height go?",
            card="Next Friday: You're Taller in the Morning")
COMMENT = ("Would you have drunk the germ to prove your point, like Barry Marshall did? 👇 "
           "(The study: Marshall & Warren, The Lancet, 1984. Nobel Prize 2005.)")


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Drop a piece of zinc into a glass of the liquid in your stomach, and it starts to fizz. Give it time, and the metal is gone.",
      title="IT DISSOLVES METAL", viz="beaker"),
    S("cold", "shot",
      "That's not a figure of speech. Doctors have taken swallowed coins out of people's stomachs with the zinc inside them eaten away.",
      viz="penny"),
    S("cold", "shot",
      "The acid that did that is sitting inside you right now. About a litre and a half of it is made every single day, a few centimetres from your heart.",
      viz="body", vopt={"zoom": 0}),
    S("cold", "shot",
      "And your stomach is made of meat. The same stuff that acid is built to break down. So why doesn't it digest itself? Why doesn't it eat you?",
      viz="body", vopt={"zoom": 1}),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. HOW STRONG IS IT ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Chemists measure acid with the pH scale. Seven is neutral, like pure water. Every step down is ten times more acidic.",
      viz="phscale", vopt={"upto": 1}),
    S("hour", "shot",
      "Black coffee sits around five. Vinegar and lemon juice, between two and three. That's sour enough to make your face scrunch up.",
      viz="phscale", vopt={"upto": 2}),
    S("hour", "shot",
      "An empty stomach sits between one and two. That can be up to a hundred times more acidic than lemon juice. Battery acid is only a little further down the scale.",
      viz="phscale", vopt={"upto": 3}),
    S("hour", "statement",
      "Your stomach runs on the same kind of acid factories use to clean steel.",
      title="HYDROCHLORIC ACID", viz="phscale"),
    S("hour", "shot",
      "It's made by special cells in the stomach wall, called parietal cells. Each one is covered in tiny pumps that push acid out into the stomach.",
      viz="pumps"),
    S("hour", "shot",
      "And they push hard. The acid in your stomach can be around a million times more concentrated than in your blood, just a fraction of a millimetre away.",
      viz="pumps", vopt={"million": True}),
    S("hour", "shot",
      "Why carry something that dangerous? Because food is full of germs, and the acid kills most of them before they reach your gut.",
      viz="germs"),
    S("hour", "shot",
      "It also unravels the proteins in your food, so they can be cut up. And it helps you take in iron and vitamin B twelve. Without acid, you'd be sick far more often.",
      viz="germs", vopt={"protein": True}),
    S("hour", "shot",
      "You've actually tasted it. That sharp, burning sourness at the back of your throat when you're sick to your stomach? That's this acid, going the wrong way.",
      viz="phscale", vopt={"upto": 3}),

    # ==================== 2. THE INVISIBLE SHIELD ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "So the stomach has a problem. It's a bag of muscle and living cells, holding something built to break down muscle and living cells. Here's how it survives.",
      viz="dive", vopt={"stage": 0}),
    S("week", "shot",
      "Zoom into the stomach wall. The inside is coated with a layer of slime. Thick, sticky mucus, about as thin as a sheet of paper.",
      viz="dive", vopt={"stage": 1}),
    S("week", "shot",
      "The cells underneath keep pumping something else into that slime: bicarbonate. It's the same chemical as baking soda, and it cancels acid out.",
      viz="shield"),
    S("week", "shot",
      "So across that tiny layer, the acid fades away. On the stomach side, the pH is around one or two. Right against your cells, it's close to seven. Almost neutral.",
      viz="shield", vopt={"gradient": True}),
    S("week", "statement",
      "A paper-thin layer of slime is all that stands between you and the acid.",
      title="PAPER-THIN", viz="shield", vopt={"gradient": True}),
    S("week", "shot",
      "Then the cells themselves are sealed together at the edges, like tiles with waterproof grout, so the acid can't seep between them.",
      viz="tiles"),
    S("week", "shot",
      "And the stomach's own digesting enzyme has a safety catch. It's made switched off, and it only switches on when it meets the acid, out in the open stomach.",
      viz="catch"),
    S("week", "shot",
      "So inside the cells, where it's made, it can't do any harm. It's like a knife that only unfolds once it leaves the drawer.",
      viz="catch", vopt={"knife": True}),
    S("week", "shot",
      "Even the slime doesn't last. Food and acid scrape it away all day long, so the wall keeps making fresh mucus to replace it, around the clock, even while you sleep.",
      viz="shield"),

    # ==================== 3. A NEW LINING EVERY FEW DAYS ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "shot",
      "But no shield is perfect. Some acid always gets through, and the cells on the surface take damage, every day.",
      viz="conveyor", vopt={"stage": 1}),
    S("year", "shot",
      "So your body does something remarkable. It doesn't try to save those cells. It replaces them. New cells grow up from little pits in the wall and slide up to take their place.",
      viz="conveyor"),
    S("year", "shot",
      "The old ones are shed into the stomach and digested along with your lunch. The whole surface of your stomach lining is replaced every few days.",
      viz="conveyor"),
    S("year", "statement",
      "You grow a brand new stomach lining every few days.",
      title="A NEW LINING EVERY FEW DAYS", viz="conveyor"),
    S("year", "shot",
      "Count that up, and the surface of your stomach is rebuilt about a hundred times a year. The stomach you had last month is already gone.",
      viz="counter"),
    S("year", "shot",
      "And if a small patch is damaged, cells nearby can stretch and slide across to cover the gap within hours, long before new ones are ready.",
      viz="conveyor", vopt={"repair": True}),
    S("year", "shot",
      "If that just changed how you think about your own stomach, follow Beyond Obvious. There's a new film like this every Friday.",
      title="FOLLOW: A NEW FILM EVERY FRIDAY", viz="body", vopt={"zoom": 1}),

    # ==================== 4. THE MAN WITH A WINDOW ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "For most of history, nobody could see any of this. What happened inside the stomach was a total mystery. Until one terrible accident.",
      viz="musket", vopt={"stage": 0}),
    S("k1000", "shot",
      "On June the sixth, eighteen twenty two, at a trading post on Mackinac Island, a young fur trader called Alexis St. Martin was shot by accident, from less than a metre away.",
      viz="musket"),
    S("k1000", "shot",
      "An army doctor, William Beaumont, treated him. Against all odds, St. Martin survived. But the wound never fully closed. It left a hole, straight from the outside into his stomach.",
      viz="window"),
    S("k1000", "statement",
      "A living man, with a window into his stomach.",
      title="A WINDOW INTO A STOMACH", viz="window"),
    S("k1000", "shot",
      "Beaumont saw a chance no doctor had ever had. He tied pieces of food to silk threads, lowered them through the hole, and pulled them out again, hour by hour, to see what the stomach had done.",
      viz="window", vopt={"thread": True}),
    S("k1000", "shot",
      "He drew out the stomach juice itself, and showed it could digest meat in a glass, outside the body. Digestion wasn't some mystery life force. It was chemistry.",
      viz="window", vopt={"jar": True}),
    S("k1000", "shot",
      "Over the years he ran hundreds of experiments. He found the juice worked best at body temperature, and that when St. Martin was angry or upset, his digestion slowed right down.",
      viz="window", vopt={"thread": True}),
    S("k1000", "shot",
      "He published it all in eighteen thirty three. It's still one of the most famous books in the history of medicine.",
      viz="book"),
    S("k1000", "shot",
      "And St. Martin, the man with the hole in his side, went on to live for nearly sixty more years. His stomach lining, rebuilding itself every few days, kept the acid in the whole time.",
      viz="book", vopt={"years": True}),

    # ==================== 5. WHEN THE SHIELD BREAKS ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "shot",
      "Sometimes the acid does get out. Where your food pipe joins your stomach, a ring of muscle acts as a one-way valve.",
      viz="valve", vopt={"stage": 1}),
    S("million", "shot",
      "If it leaks, acid splashes up into the food pipe. That pipe has no mucus shield, so it burns. That's heartburn. Nothing to do with your heart at all.",
      viz="valve"),
    S("million", "shot",
      "And sometimes the stomach's own shield wears through, leaving a raw sore in the wall. An ulcer.",
      viz="ulcer", vopt={"stage": 1}),
    S("million", "shot",
      "For most of the twentieth century, doctors were sure ulcers were caused by stress and spicy food. Nothing, they thought, could live in all that acid.",
      viz="ulcer", vopt={"stage": 1, "blame": True}),
    S("million", "shot",
      "Then two Australian doctors, Robin Warren and Barry Marshall, kept finding the same curved bacteria in the stomachs of ulcer patients. Nobody believed them.",
      viz="ulcer"),
    S("million", "shot",
      "So in nineteen eighty four, Marshall did something extreme. He drank a glass of the bacteria himself.",
      viz="drink"),
    S("million", "statement",
      "To prove his point, he drank the germ.",
      title="HE DRANK THE GERM", viz="drink"),
    S("million", "shot",
      "Within days, he was vomiting, and his stomach was inflamed. He'd shown the germ could do it. In two thousand and five, the pair won the Nobel Prize.",
      viz="drink", vopt={"nobel": True}),
    S("million", "shot",
      "And how does that germ survive the acid? It makes its own antacid. It turns a chemical in your body into ammonia, and wraps itself in a little cloud where the acid is cancelled out.",
      viz="hpylori"),
    S("million", "shot",
      "About half of all people carry it, mostly without any trouble at all. But it's why most ulcers today are treated as an infection, not a matter of stress.",
      viz="hpylori", vopt={"half": True}),

    # ==================== 6. STRONGER STOMACHS ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "shot",
      "As strong as your stomach is, some animals beat it. Vultures eat dead animals that have been rotting in the sun, full of germs that would make you seriously ill.",
      viz="champs", vopt={"upto": 1}),
    S("payoff", "shot",
      "Their stomach acid is stronger than ours, close to pH one. It kills most of what they swallow. One kind, the bearded vulture, lives mostly on bones, and digests them.",
      viz="champs", vopt={"upto": 2}),
    S("payoff", "shot",
      "Hyenas crunch up bones too. They digest so much of them that their droppings come out chalky white, from all the calcium.",
      viz="champs", vopt={"upto": 3}),
    S("payoff", "shot",
      "And a python can swallow an animal whole, then spend days dissolving it, bones and all. About the only thing that comes out the other end is the fur.",
      viz="champs", vopt={"upto": 4}),
    S("payoff", "shot",
      "So here's the whole story. Your stomach makes a strong acid that can dissolve metal. It kills germs and starts breaking down your food.",
      viz="arecap", vopt={"upto": 2}),
    S("payoff", "shot",
      "It doesn't eat you because of a paper-thin shield of slime and baking soda, cells sealed tight, an enzyme with a safety catch, and a lining that rebuilds itself every few days.",
      viz="arecap"),
    S("payoff", "shot",
      "Your stomach isn't something that resists the acid forever. It loses a little every day, and quietly wins it back.",
      viz="conveyor"),
    S("payoff", "statement",
      "Your stomach is losing a battle with acid every day, and rebuilding itself so fast that you never notice.",
      title="IT NEVER STOPS REBUILDING", viz="body", vopt={"zoom": 1}),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """Your stomach is full of acid that can dissolve metal. So why doesn't it digest you?

Inside: how strong stomach acid really is on the pH scale, the parietal cells that pump it, why you need it, the paper-thin mucus and bicarbonate shield, the enzyme with a safety catch, the lining that replaces itself every few days, the man with a window into his stomach (William Beaumont and Alexis St. Martin, 1822), heartburn, ulcers and the doctor who drank the germ (Barry Marshall, Nobel Prize 2005), and the animals with even stronger stomachs.

Sources: W. Beaumont, Experiments and Observations on the Gastric Juice and the Physiology of Digestion (1833); B. Marshall & R. Warren, The Lancet (1984); Nobel Prize in Physiology or Medicine 2005 (nobelprize.org); O'Hara et al., Pediatric Radiology (1999); Roggenbuck et al., Nature Communications (2014). Figures are rounded. This film is general science, not medical advice."""

TAGS = "#science #biology #stomach #humanbody #beyondobvious"

THUMB = {
    "viz": ("beaker", {"shift": 420}),
    "lines": [("IT EATS", "F4F7FB"), ("METAL", "B6F25A")],
    "sub": "So why doesn't your stomach acid eat you?",
    "size": 120,
}
