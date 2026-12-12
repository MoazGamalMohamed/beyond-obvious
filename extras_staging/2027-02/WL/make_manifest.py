"""Build the What If Lab February 2027 ultra-short manifest (neon look, moaz Dec 12: "what if lab perfect")."""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TAIL = "\n\nAnimated explainer. Narration is AI-generated. Music: original score made for What If Lab."
R = [
 ("2027-02-02", "WL-E22", "WL-N02_moon-tennis-ball.mp4", "space",
  "If Earth Were a Basketball, Where's the Moon? 🌍",
  "Shrink Earth to a basketball and the Moon becomes a tennis ball... about 7 metres away. That's how empty space is: the Moon sits about 30 Earths away from us. 🌍🎾",
  "NASA: Earth 12,742 km across, Moon 3,475 km across, average distance 384,400 km (scaled to a 24 cm basketball: a 6.6 cm ball 7.3 m away).",
  "Before watching, how far away did YOU think the Moon would be? 🌕👇"),
 ("2027-02-05", "WL-E23", "WL-N03_dna-two-metres.mp4", "biology",
  "What If You Unrolled the DNA in One Cell? 🧬",
  "Every one of your cells packs about 2 metres of DNA into a nucleus a few thousandths of a millimetre wide. Unrolled, it would be taller than you. 🧬",
  "Annunziato A., 'DNA Packaging: Nucleosomes and Chromatin', Nature Education 1(1):26 (2008): ~6.4 billion base pairs x 0.34 nm = ~2 m per cell.",
  "Your body has about 30 trillion cells. Guess how far ALL your DNA would reach? 👇"),
 ("2027-02-09", "WL-E24", "WL-N04_mercury-birthdays.mp4", "space",
  "What If You Lived on Mercury? 🎂",
  "Mercury races around the Sun in just 88 Earth days, so one Earth year would give you four birthdays on Mercury. 🎂🎂🎂🎂",
  "NASA Science, 'Mercury: Facts': orbital period 88 Earth days (365.25 / 88 = 4.15 Mercury years per Earth year).",
  "How old would you be in Mercury years? 🎂👇"),
 ("2027-02-12", "WL-E25", "WL-N05_humans-in-a-sugar-cube.mp4", "physics",
  "What If You Squeezed the Empty Space Out of Every Human? 🧊",
  "Atoms are almost entirely empty space: nearly all their mass sits in a tiny nucleus. Squeeze that space out and all 8 billion of us would fit in about 2 cubic centimetres, a sugar cube. It would still weigh around 500 million tonnes. 🧊",
  "Nuclear density ~2.3e17 kg/m³; ~8.2 billion people at ~60 kg (Walpole et al., BMC Public Health 12:439 (2012)) = ~5e11 kg, so ~2 cm³. A thought experiment: only neutron stars squeeze matter like this.",
  "Where would you keep a sugar cube that weighs 500 million tonnes? 🧊👇"),
 ("2027-02-16", "WL-E26", "WL-N06_space-dust.mp4", "space",
  "What Falls on Your Roof From Space Every Day? ✨",
  "About 40 tonnes of space dust fall on Earth every day. Tiny melted grains called micrometeorites have been found in city roof gutters, so some is probably on your roof right now. ✨",
  "NASA Science, 'Meteors & Meteorites: Facts' (~44 t a day); Rojas et al., Earth Planet. Sci. Lett. 560, 116794 (2021); Genge et al., Geology 45(2), 119 (2017): micrometeorites from urban rooftops.",
  "Would you go look in your gutters for space dust? 🔭👇"),
 ("2027-02-19", "WL-E27", "WL-N07_deepest-hole.mp4", "geography",
  "What If You Dug the Deepest Hole on Earth? 🕳️",
  "The Kola Superdeep Borehole in Russia reached 12,262 m in 1989, deeper than Mount Everest is tall. Yet it only got about a third of the way through Earth's crust, and 0.2% of the way to the centre. 🕳️",
  "Guinness World Records: Kola Superdeep Borehole SG-3, 12,262 m (1989); continental crust there ~35-45 km thick; Earth radius 6,371 km; Everest 8,849 m.",
  "If you could dig all the way down, what do you think you'd hit first? 🌋👇"),
 ("2027-02-23", "WL-E28", "WL-N08_new-cells-every-second.mp4", "biology",
  "How Many New Cells Does Your Body Make Every Second? 🔬",
  "Your body replaces about 3.8 million cells every second, mostly blood cells. That adds up to over 300 billion new cells every day. 🔬",
  "Sender R. & Milo R., 'The distribution of cellular turnover in the human body', Nature Medicine 27, 45-48 (2021).",
  "How many new cells did you make while reading this? (Hint: millions) 👇"),
 ("2027-02-26", "WL-E29", "WL-N09_sun-mass-share.mp4", "space",
  "What If You Weighed the Whole Solar System? ☀️",
  "Put everything in our solar system on a scale and the Sun alone is about 99.8% of all the mass. All the planets, moons, asteroids and comets together are the last 0.2%. ☀️",
  "NASA Science, 'Sun: Facts': the Sun holds about 99.8% of the solar system's mass.",
  "Guess which planet has most of that last 0.2%? 🪐👇"),
]
TAGS = {"space": "#space #whatif", "biology": "#biology #whatif", "physics": "#physics #whatif", "geography": "#geography #whatif"}
ents = []
for date, code, f, tag, title, body, src, fc in R:
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    qa = json.load(open(f.replace(".mp4", ".audioqa.json")))
    assert qa["pass"], f
    ents.append(dict(brand="WL", code=code, file=f, cover=f.replace(".mp4", "_cover.jpg"), lane="ultra_short",
                     duration_s=round(d, 2), youtube_title=title + " #shorts",
                     caption=f"{body}\n\nSource: {src}\n\n{fc}\n\n{TAGS[tag]}{TAIL}", source=src, first_comment=fc,
                     publishAt=f"{date}T18:00:00Z", platforms=["yt", "ig", "fb", "tiktok", "threads"],
                     audio_qa=dict(passed=qa["pass"], lufs=qa["lufs"], true_peak_dbtp=qa["true_peak_dbtp"],
                                   bed_gaps_db=qa.get("bed_gaps_db"), worst_noise_burst_db=qa.get("worst_noise_burst_db"))))
man = dict(batch="WL-february-extras", brand="WL", created="2026-12-12",
           notes=("Eight What If Lab ultra-shorts for February 2027, 18:00Z on Tuesdays and Fridays (Feb 2 - Feb 26), never on Sundays "
                  "(WL long-form). NEW LOOK (moaz approved Dec 12, 'what if lab perfect'): the neon style of the WL-N01 gold-cube sample "
                  "(midnight-blue stage, faceless Watt with a bulb halo, gold/cyan line art drawn to scale, Kokoro am_michael voice, "
                  "synthesised tonal score, no stock music). Built with samples_newbar/wl_neon/ultras/wl_neon_kit.py. Frame 0 is the "
                  "cover (claim on screen) and the end fades back to it so the clip loops. Growth rules (Dec 8): 1.5 s FOLLOW nudge "
                  "'A new What If every day' after the payoff, first_comment = a question. Each final file passed audio_qa_micro.py "
                  "(-14 LUFS target, music 15+ dB under the voice in the gaps) and a Whisper read-back. Topics were checked against every "
                  "schedule on main (all brands) and the staged BO/IZ February manifests: no repeats (two early picks, counting to a "
                  "billion and Earth's water in one ball, were dropped because WL-136 and WL-E19 already covered them)."),
           count=len(ents), entries=ents)
json.dump(man, open("manifest_february.json", "w"), indent=1, ensure_ascii=False)
for e in ents:
    print(e["publishAt"][:10], e["code"], e["file"], e["duration_s"], "|", e["youtube_title"])
