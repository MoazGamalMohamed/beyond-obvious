"""What If Lab March 2027 ultra-shorts manifest (neon look, 18:00Z Tue + Fri). Run in this folder after the renders
(each WL-N*.mp4 next to its .audioqa.json and _cover.jpg): python3 make_manifest.py -> manifest_march.json"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TAIL = "\n\nAnimated explainer. Narration is AI-generated. Music: original score made for What If Lab."
R = [
 ("2027-03-02", "WL-E30", "WL-N10_earth-black-hole-marble.mp4", "space",
  "What If Earth Became a Black Hole? 🕳️",
  "To turn Earth into a black hole you'd have to crush all of it, every mountain and ocean, into a ball about 1.8 cm across: the size of a marble. From far away its gravity wouldn't change, so the Moon would keep circling it as before. 🕳️",
  "Schwarzschild radius r = 2GM/c²; Earth's mass 5.97 × 10^24 kg (NASA) gives r = 8.9 mm, so a ball about 1.8 cm across.",
  "If Earth shrank to a marble overnight, what would happen to the Moon? 🌕👇"),
 ("2027-03-05", "WL-E31", "WL-N12_half-your-cells.mp4", "biology",
  "What If You Counted Every Cell in Your Body? 🦠",
  "A typical person is made of about 30 trillion human cells and carries about 38 trillion bacteria, mostly in the gut. So roughly half the cells in and on you aren't human at all. They're tiny, though: all those bacteria weigh only about 0.2 kg. 🦠",
  "Sender R., Fuchs S. & Milo R., 'Revised estimates for the number of human and bacteria cells in the body', PLoS Biology 14(8): e1002533 (2016).",
  "Guess where most of those 38 trillion bacteria live? 🦠👇"),
 ("2027-03-09", "WL-E32", "WL-N13_deck-never-before.mp4", "math",
  "What If You Shuffled a Deck of Cards? 🃏",
  "A deck of 52 cards can be ordered in 52! ways: about 8 × 10^67, an 8 followed by 67 zeros. If everyone on Earth had shuffled a deck every second since the Big Bang, we'd still have made fewer than 10^28 orders. So a well-shuffled deck is almost certainly in an order no one has ever held. 🃏",
  "52! = 8.07 × 10^67; 8 billion people × 4.35 × 10^17 s (13.8 billion years) ≈ 3.5 × 10^27 shuffles.",
  "When did you last shuffle a deck? You probably made history 🃏👇"),
 ("2027-03-12", "WL-E33", "WL-N14_andromeda-old-light.mp4", "space",
  "How Old Is the Light You See From Andromeda? 🌌",
  "On a dark night you can see the Andromeda Galaxy with your bare eyes as a faint smudge. That light left it about 2.5 million years ago, long before our species existed: Homo sapiens is only about 300,000 years old. You're seeing the galaxy as it was before there were humans. 🌌",
  "NASA: Andromeda (M31) is about 2.5 million light-years away; Hublin J.-J. et al., Nature 546, 289 (2017): the oldest Homo sapiens fossils, about 300,000 years old.",
  "Have you ever spotted Andromeda with your own eyes? 🔭👇"),
 ("2027-03-16", "WL-E34", "WL-N15_one-hour-of-sunlight.mp4", "physics",
  "What If We Caught One Hour of Sunlight? ☀️",
  "About 173,000 terawatts of sunlight reach Earth. In one hour that adds up to around 620 exajoules, about as much energy as all of humanity used in the whole of 2023. ☀️⚡",
  "Solar constant ~1,361 W/m² × Earth's cross-section ≈ 173,000 TW (NASA); Energy Institute, Statistical Review of World Energy 2024: 2023 primary energy ≈ 620 EJ.",
  "If sunlight is that strong, what do you think makes it so hard to catch? ☀️👇"),
 ("2027-03-19", "WL-E35", "WL-N16_wild-mammals-four-percent.mp4", "biology",
  "What If You Weighed Every Mammal on Earth? 🐘",
  "Put every mammal on Earth on one giant scale. Livestock, mostly cattle and pigs, make up about 60% of the weight and humans 36%. All the wild mammals together, from elephants and whales to mice, are just 4%. 🐘🐄",
  "Bar-On Y. M., Phillips R. & Milo R., 'The biomass distribution on Earth', PNAS 115, 6506 (2018).",
  "Guess which wild mammals weigh the most all together? 🐋👇"),
 ("2027-03-23", "WL-E36", "WL-N11_apple-earth-air.mp4", "earth",
  "What If Earth Were the Size of an Apple? 🍎",
  "Shrink Earth to an 8 cm apple and the bottom half of all its air, everything below about 5.5 km, becomes a layer just 0.035 mm thick: thinner than a human hair (about 0.07 mm). That thin skin is all the air we breathe. 🍎🌍",
  "Half of the atmosphere's mass lies below about 5.5 km (NOAA / NASA); Earth's radius 6,371 km scaled to a 4 cm apple radius.",
  "What else would look surprisingly thin on an apple-sized Earth? 🍎👇"),
 ("2027-03-26", "WL-E37", "WL-N17_hair-thirty-metres.mp4", "biology",
  "What If You Added Up Every Hair on Your Head? 💇",
  "You have about 100,000 hairs on your head, and most of them grow about a third of a millimetre a day. Lay one day of growth end to end and you get roughly 30 metres, about two and a half city buses. 🚌💇",
  "American Academy of Dermatology: about 100,000 scalp hairs, most of them growing at any time; growth about 1 cm a month (≈0.33 mm a day). ~90,000 × 0.33 mm ≈ 30 m.",
  "How far would a whole year of it reach? Do the math 💇👇"),
 ("2027-03-30", "WL-E38", "WL-N18_candle-three-kilometres.mp4", "physics",
  "How Far Away Could You See One Candle? 🕯️",
  "On a dark, clear night your eyes are sensitive enough to spot a single candle flame about 2.6 km away, almost three kilometres. (The often-repeated '48 km' is a myth.) 🕯️",
  "Krisciunas K. & Carona D., 'At what distance can the human eye detect a candle flame?', arXiv:1507.06270 (2015).",
  "What's the farthest light you've ever spotted at night? 🕯️👇"),
]
TAGS = {"space": "#space #whatif", "biology": "#biology #whatif", "physics": "#physics #whatif",
        "math": "#math #whatif", "earth": "#earth #whatif"}
ents = []
for date, code, f, tag, title, body, src, fc in R:
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    qa = json.load(open(f.replace(".mp4", ".audioqa.json")))
    assert qa["pass"], f
    assert os.path.exists(f.replace(".mp4", "_cover.jpg")), f
    ents.append(dict(brand="WL", code=code, file=f, cover=f.replace(".mp4", "_cover.jpg"), lane="ultra_short",
                     duration_s=round(d, 2), youtube_title=title + " #shorts",
                     caption=f"{body}\n\nSource: {src}\n\n{fc}\n\n{TAGS[tag]}{TAIL}", source=src, first_comment=fc,
                     publishAt=f"{date}T18:00:00Z", platforms=["yt", "ig", "fb", "tiktok", "threads"], made_for_kids=False,
                     audio_qa=dict(passed=qa["pass"], lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"],
                                   bed_gaps_db=qa.get("bed_gaps_db"), worst_noise_burst_db=qa.get("worst_noise_burst_db"))))
man = dict(batch="WL-march-extras", brand="WL", created="2026-12-14",
           notes=("Nine What If Lab ultra-shorts for March 2027, 18:00Z Tuesdays and Fridays (Mar 2 - Mar 30), never on Sundays "
                  "(WL long-form). Same neon look as February (moaz Dec 12: 'what if lab perfect', keep going up): midnight-blue stage, "
                  "faceless Watt, gold/cyan line art drawn to scale, Kokoro am_michael voice, synthesised tonal score. Built with "
                  "samples_newbar/wl_neon/ultras/wl_neon_kit.py (wlu_10..18.py). Frame 0 is the cover and the end fades back to it so the "
                  "clip loops. Growth rules: 1.5 s FOLLOW nudge 'A new What If every day' after the payoff, first_comment = a question. "
                  "Each final file passed audio_qa_micro.py and a Whisper read-back of every line. Topics checked by meaning against every "
                  "schedule on main (all brands) and the staged February manifests: no repeats."),
           count=len(ents), entries=ents)
json.dump(man, open("manifest_march.json", "w"), indent=1, ensure_ascii=False)
for e in ents:
    print(e["publishAt"][:10], e["code"], e["file"], e["duration_s"], "|", e["youtube_title"])
