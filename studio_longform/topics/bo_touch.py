# -*- coding: utf-8 -*-
"""Beyond Obvious long-form: "You've Never Actually Touched Anything" (~10 min).

One self-relevant claim: when you touch something, your atoms never meet its atoms. What you feel is the
electric push between electron clouds. The film tests the claim and lands on the real answer: touch IS
that electric push, so you have been touching everything with electricity all along.

Physics (checked; numbers rounded on screen):
- Atom ~1e-10 m across, nucleus ~1e-15 m (1.7 fm proton .. ~15 fm uranium): ratio ~1e4..1e5. Volume fraction
  of the nucleus ~(1e-5)^3 = 1e-15.
- Grain of salt ~0.06 mg NaCl -> ~1e18 atoms ("more than a billion billion").
- Humanity's mass ~8e9 x ~60 kg ~ 5e11 kg; at nuclear density ~2.3e17 kg/m^3 that is ~2 cm^3: a sugar cube.
- Geiger & Marsden (Manchester, 1909): alpha particles on gold foil ~0.4 um thick (~1,000-2,000 atoms);
  about 1 in 8,000 reflected. Rutherford's 1911 nuclear model; his "15-inch shell ... tissue paper" remark.
- Coulomb's law F = k q1 q2 / r^2. Electric/gravitational force between two protons ~1.2e36.
- Pauli exclusion principle: no two electrons in the same quantum state; with Coulomb repulsion it makes
  bulk matter stable (Dyson & Lenard 1967).
- Typical closest approach of atoms in contact ~0.3 nm; 3e-10/1e-15 ~ 3e5.
- Skedung et al., Sci. Rep. 3, 2617 (2013): people told apart surfaces whose wrinkles were ~13 nm tall.
- Gecko adhesion: van der Waals forces from hundreds of millions of spatulae (Autumn et al., PNAS 2002).
- Cold welding of clean metals in vacuum (a known spacecraft design issue, ESA studies).
- Electrons are delocalised probability clouds (orbitals); the cloud sets the atom's size.
- Rubbing a balloon on hair transfers electrons (triboelectric effect); charged hair and balloon attract.
- Friction and heat conduction are electromagnetic interactions between surface/skin atoms.
- Neutron star: ~20 km across, density ~4e17 kg/m^3 -> 1 cm^3 ~ 4e11 kg, about humanity's mass (~5e11 kg).
  Core collapse drives electron capture (p + e -> n + neutrino).
- Solar core ~15 million K; proton fusion needs quantum tunnelling; the Sun fuses ~600 million tonnes of
  hydrogen every second.
"""

TITLE = "You've Never Actually Touched Anything"
SLUG = "BeyondObvious_Never_Touched_Anything"
BRAND = "BEYOND OBVIOUS"
BRAND_NAME = "Beyond Obvious"
VOICE = "af_heart"
SPEED = 0.95
CINEMATIC = True

CHAPTERS = [
    ("cold",    "Right Now"),
    ("hour",    "Mostly Nothing"),
    ("week",    "The Shell That Came Back"),
    ("year",    "Why You Don't Fall Through Your Chair"),
    ("k1000",   "What Your Fingers Really Feel"),
    ("million", "When Atoms Really Touch"),
    ("payoff",  "So, Have You Ever Touched Anything?"),
]

PAL = {   # Beyond Obvious: night navy, signature yellow, teal
    "cold":    ("0f1030", "FFC23D", "33D1BF"),
    "hour":    ("0c1430", "7FB8FF", "FFC23D"),
    "week":    ("120e2a", "FFC23D", "FF7A5C"),
    "year":    ("0f1030", "33D1BF", "FFC23D"),
    "k1000":   ("101236", "FF9A7A", "FFC23D"),
    "million": ("140e22", "FFB23D", "FF6B4A"),
    "payoff":  ("0c1430", "FFD24D", "33D1BF"),
}

CLIPS = {}


def S(chapter, scene, narration, **d):
    d.update(chapter=chapter, scene=scene, text=narration)
    return d


SCRIPT = [
    # ==================== COLD OPEN ====================
    S("cold", "statement",
      "Press your finger on the screen in front of you. Feels solid, right? Here's the strange part. The atoms in your finger never actually touched the atoms in the glass.",
      title="YOU NEVER TOUCHED IT", imgs=["finger touching smartphone screen"]),
    S("cold", "shot",
      "Not when you shook someone's hand. Not when you sat down. Not even right now. What you felt was a push, across a gap far too small to see.",
      cap="What you feel is a push across a gap", imgs=["handshake closeup", "person sitting on chair"]),
    S("cold", "statement",
      "So what are you really touching? To find out, we have to shrink down. A lot. All the way into a single atom.",
      title="WHAT IS TOUCH, REALLY?", imgs=["fingertip fingerprint macro"]),
    S("cold", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=3.2),

    # ==================== 1. MOSTLY NOTHING ====================
    S("hour", "chapter", "", idx=1, hold=2.4),
    S("hour", "shot",
      "Everything you can touch is made of atoms. They are so small that a single grain of salt holds more than a billion billion of them.",
      cap="1 grain of salt ≈ a billion billion atoms", imgs=["salt grains macro"]),
    S("hour", "shot",
      "At the centre of every atom sits the nucleus, where almost all of its mass lives. Around it is a cloud of electrons.",
      viz="atom"),
    S("hour", "shot",
      "And those electrons are not little balls whizzing around like planets. Quantum physics says each one is smeared out into a haze, a cloud of places where it might be found. That haze is what gives an atom its size.",
      cap="Electrons: a haze, not tiny balls", viz="atom"),
    S("hour", "equation",
      "And the nucleus is tiny. An atom is about a ten-billionth of a metre across. Its nucleus is tens of thousands of times smaller still.",
      tex=r"$\frac{d_{\mathrm{atom}}}{d_{\mathrm{nucleus}}}\;\approx\;\frac{10^{-10}\,\mathrm{m}}{10^{-15}\,\mathrm{m}}\;=\;10^{5}$",
      sub="an atom is up to 100,000 times wider than its nucleus", viz="atom"),
    S("hour", "shot",
      "Blow an atom up to the size of a football stadium, and the nucleus would be a pea sitting on the centre spot. The electrons would be out by the top row of seats. And in between? Nothing solid at all.",
      cap="Atom = a stadium · nucleus = a pea", imgs=["football stadium aerial view", "green peas closeup"]),
    S("hour", "equation",
      "By volume, the nucleus fills about one millionth of a billionth of its atom.",
      tex=r"$\left(10^{-5}\right)^{3}\;=\;10^{-15}$", sub="the share of an atom's volume the nucleus fills", viz="atom"),
    S("hour", "statement",
      "Which means you are mostly empty space. So is your phone. So is the chair you're sitting on.",
      title="YOU ARE MOSTLY EMPTY SPACE", imgs=["crowd of people walking city street"]),
    S("hour", "stat",
      "Squeeze the empty space out of every person on Earth, all eight billion of us, and the whole human race would fit into a sugar cube.",
      num=8, suffix=" BILLION", title="people in one sugar cube", imgs=["sugar cubes closeup"]),
    S("hour", "shot",
      "It would still weigh as much as all of us put together. Hundreds of billions of kilograms, in a cube you could pinch between two fingers.",
      cap="Hundreds of billions of kg · one sugar cube", imgs=["sugar cube"]),

    # ==================== 2. THE SHELL THAT CAME BACK ====================
    S("week", "chapter", "", idx=2, hold=2.4),
    S("week", "shot",
      "How do we know atoms are so empty? In 1909, in Manchester, two young physicists, Hans Geiger and Ernest Marsden, fired tiny particles at a sheet of gold foil, beaten so thin it was only about a thousand atoms thick.",
      cap="Geiger & Marsden · Manchester · 1909", imgs=["gold leaf foil sheet"]),
    S("week", "shot",
      "Almost all of the particles flew straight through, as if the gold wasn't there at all. But about one in every eight thousand bounced right back.",
      cap="About 1 in 8,000 bounced back", viz="foil"),
    S("week", "shot",
      "Their professor, Ernest Rutherford, was stunned. He said it was as if you fired a fifteen-inch shell at a piece of tissue paper, and it came back and hit you.",
      cap="Ernest Rutherford", imgs=["ernest rutherford portrait"]),
    S("week", "statement",
      "There was only one explanation. Nearly all of an atom's mass is packed into a tiny, dense core, and the rest is almost empty.",
      title="A TINY, HEAVY CORE", viz="atom"),
    S("week", "shot",
      "That core is the nucleus. Rutherford had just discovered it, and with it, the fact that the solid world is built almost entirely out of nothing.",
      cap="1911: the atomic nucleus", viz="foil"),

    # ==================== 3. WHY YOU DON'T FALL THROUGH YOUR CHAIR ====================
    S("year", "chapter", "", idx=3, hold=2.4),
    S("year", "statement",
      "So if atoms are mostly empty, why doesn't your hand slide straight through the table? Why don't you sink through your chair?",
      title="WHY DON'T YOU FALL THROUGH?", imgs=["empty wooden chair"]),
    S("year", "shot",
      "Because the empty space isn't really empty. It's full of electric force. Every atom wears an outer coat of electrons, and every electron carries a negative charge.",
      cap="Every atom wears a coat of electrons", viz="repel"),
    S("year", "equation",
      "Like charges push each other away, and the closer they get, the harder they push. Halve the distance, and the push gets four times stronger.",
      tex=r"$F\;=\;k\,\frac{q_{1}\,q_{2}}{r^{2}}$", sub="Coulomb's law: closer means a much harder push", viz="repel"),
    S("year", "shot",
      "So when your hand comes down on the table, the electrons on the outside of your skin meet the electrons on the outside of the wood, and they push back. Hard.",
      cap="Electrons push on electrons", viz="repel"),
    S("year", "shot",
      "A second rule, from quantum physics, makes the wall even firmer. It's called the Pauli exclusion principle: no two electrons can be in exactly the same state. So electron clouds refuse to be squeezed into one another.",
      cap="The Pauli exclusion principle", viz="repel"),
    S("year", "equation",
      "And electric forces are absurdly strong. Between two protons, the electric push is about a trillion trillion trillion times stronger than the pull of their gravity.",
      tex=r"$\frac{F_{\mathrm{electric}}}{F_{\mathrm{gravity}}}\;\approx\;10^{36}$", sub="for two protons", viz="repel"),
    S("year", "shot",
      "Try this. Stick a magnet on your fridge. That little magnet is holding itself up against the gravity of the entire planet, and winning.",
      cap="A fridge magnet beats the whole Earth", imgs=["fridge magnets on refrigerator door"]),
    S("year", "shot",
      "You can even watch this force reach across empty space. Rub a balloon on your hair, then lift it slowly. Your hair rises to meet it. Rubbing moved electrons from your hair onto the balloon, and now the two pull on each other without touching.",
      cap="TRY IT: a balloon and your hair", imgs=["balloon static electricity hair"]),
    S("year", "shot",
      "That's what is happening under you right now. The whole Earth is pulling you down, and a layer of electrons a few atoms thick is holding you up.",
      cap="A few atoms thick, holding you up", imgs=["person sitting on chair"]),
    S("year", "statement",
      "So in a sense, you are not sitting on your chair at all. You are hovering on it, held up by electric force across a gap about the size of an atom.",
      title="YOU ARE HOVERING ON YOUR CHAIR", imgs=["armchair in living room"]),

    # ==================== 4. WHAT YOUR FINGERS REALLY FEEL ====================
    S("k1000", "chapter", "", idx=4, hold=2.4),
    S("k1000", "shot",
      "So when you touch something, your atoms come to within about a third of a billionth of a metre of its atoms. And there the push takes over.",
      cap="Closest approach: about 0.3 billionths of a metre", imgs=["fingertip touching surface macro"]),
    S("k1000", "equation",
      "That sounds close. But compare it with the size of a nucleus. The centres of your atoms stay hundreds of thousands of times farther apart than their own size.",
      tex=r"$\frac{3\times10^{-10}\,\mathrm{m}}{10^{-15}\,\mathrm{m}}\;\approx\;3\times10^{5}$", sub="the nuclei never come close", viz="repel"),
    S("k1000", "shot",
      "What your nerves feel is the push. Pressure sensors in your skin, hundreds of them in every fingertip, measure how hard those electric forces squeeze back.",
      cap="Your skin measures electric pushes", imgs=["fingertip fingerprint macro"]),
    S("k1000", "shot",
      "And they are astonishingly sensitive. In a 2013 experiment, people could feel the difference between surfaces whose wrinkles were just thirteen billionths of a metre tall.",
      cap="Felt: wrinkles 13 nanometres tall", imgs=["smooth glass surface"]),
    S("k1000", "statement",
      "Try it now. Slide a fingertip across glass, then across paper. Every difference you feel is a difference in electric forces, at the scale of molecules.",
      title="TRY IT NOW", sub="glass, then paper", imgs=["hand touching paper"]),
    S("k1000", "shot",
      "Friction is the same story. Rub your palms together, fast. Tiny bumps on your skin snag and tug on each other, atom against atom, and the warmth you feel is that electric tugging turning into heat.",
      cap="Friction: electric tugs turned into heat", imgs=["hands rubbing together"]),
    S("k1000", "shot",
      "Even warmth reaches you this way. Wrap your hands around a hot mug, and its fast, jiggling molecules shove on the molecules in your skin, making them jiggle faster too. That shove, passed along, is what you feel as heat.",
      cap="Heat = jiggling molecules shoving yours", imgs=["hands holding hot coffee mug"]),
    S("k1000", "shot",
      "Geckos push this to the limit. The hairs on their toes split into hundreds of millions of tiny tips that get so close to a wall that weak electric attractions hold the whole gecko up, even on glass.",
      cap="Geckos stick with electric forces", imgs=["gecko on glass"]),

    # ==================== 5. WHEN ATOMS REALLY TOUCH ====================
    S("million", "chapter", "", idx=5, hold=2.4),
    S("million", "statement",
      "So do atoms ever truly touch? Yes. And when they do, they stop being separate things.",
      title="WHEN ATOMS REALLY TOUCH", imgs=["water droplet macro"]),
    S("million", "shot",
      "When atoms get close enough for their electron clouds to overlap and share, they bond. That's chemistry. Two hydrogen atoms and one oxygen atom sharing electrons become a molecule of water.",
      cap="Shared electrons = a chemical bond", imgs=["water droplet macro", "ice crystal macro"]),
    S("million", "shot",
      "Metals can do it too. Press two perfectly clean pieces of metal together in a vacuum, and their atoms can't tell where one piece ends and the other begins. They fuse into one. It's called cold welding, and spacecraft engineers have to design around it.",
      cap="Cold welding: clean metal fuses in a vacuum", imgs=["polished metal blocks"]),
    S("million", "shot",
      "And nuclei? They only meet in the most violent places in the universe. In the core of the Sun, at about fifteen million degrees, hydrogen nuclei crash close enough to fuse, and that releases the energy that lights our day.",
      cap="The Sun: where nuclei really touch", imgs=["sun solar dynamics observatory"], src="nasa"),
    S("million", "shot",
      "Even there, the electric push is so strong that almost every collision fails. Nuclei only fuse thanks to a quantum trick called tunnelling, slipping through a barrier they shouldn't be able to cross.",
      cap="Quantum tunnelling", imgs=["solar flare sun"], src="nasa"),
    S("million", "stat",
      "Every second, the Sun fuses about six hundred million tonnes of hydrogen.",
      num=600, suffix=" MILLION T", title="of hydrogen fused every second", imgs=["sun corona"], src="nasa"),
    S("million", "shot",
      "And push matter hard enough, and the electric wall finally breaks. When a giant star runs out of fuel, its core collapses under its own gravity. Electrons are crushed into protons and turn them into neutrons. The empty space is squeezed out, and what's left is a neutron star: a city-sized ball of pure nuclear matter.",
      cap="Neutron star: the empty space squeezed out", imgs=["neutron star"], src="nasa"),
    S("million", "statement",
      "Remember the sugar cube from earlier? A sugar cube of neutron star would weigh about as much as every human on Earth put together.",
      title="ONE SUGAR CUBE = ALL OF HUMANITY", imgs=["sugar cubes closeup"]),

    # ==================== 6. SO, HAVE YOU EVER TOUCHED ANYTHING? ====================
    S("payoff", "chapter", "", idx=6, hold=2.4),
    S("payoff", "statement",
      "So, have you ever actually touched anything?",
      title="HAVE YOU EVER TOUCHED ANYTHING?", imgs=["hands almost touching"]),
    S("payoff", "shot",
      "If touching means atoms crashing into each other like billiard balls, then no. Never. Not once in your whole life.",
      cap="Like billiard balls? Never.", imgs=["billiard balls"]),
    S("payoff", "shot",
      "But that was never what touching was. For a physicist, touching is exactly this: the electric push between your electrons and everything else's.",
      cap="Touch = the electric push", viz="repel"),
    S("payoff", "shot",
      "Every handshake, every high five, every hug is two clouds of electrons meeting, and pushing back.",
      imgs=["two people hugging", "high five hands"]),
    S("payoff", "statement",
      "So you've never touched anything the way you imagined. But you have been touching everything, with electricity, your whole life.",
      title="YOU TOUCH EVERYTHING WITH ELECTRICITY", imgs=["finger touching smartphone screen"]),
    S("payoff", "chapter", "", card="BEYOND OBVIOUS", sub=TITLE, hold=4.0),
]

DESC = """When you touch your phone, your atoms never meet its atoms. So what are you actually feeling?

Atoms are mostly empty space (squeeze it out and all 8 billion of us would fit in a sugar cube), the 1909 gold-foil experiment that found the nucleus, why you don't fall through your chair (electric repulsion and the Pauli exclusion principle), how your fingertips can feel wrinkles 13 nanometres tall, how geckos walk on glass, why a balloon lifts your hair, what friction and warmth really are, and the only places atoms and nuclei truly touch: chemical bonds, cold welding, the core of the Sun, and neutron stars, where a sugar cube weighs as much as all of humanity.

Numbers are rounded; the atom-to-nucleus ratio depends on the element."""

TAGS = "#physics #atoms #science #touch #quantum #beyondobvious"

THUMB = {
    "img": "finger touching smartphone screen",
    "lines": [("YOU'VE NEVER", "F4F7FB"), ("TOUCHED ANYTHING", "FFC23D")],
    "sub": "Your atoms never meet",
    "size": 110,
}
