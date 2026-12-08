import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R = [
 ("2027-01-02", "BO-M13_see-your-breath.mp4", "Why you can see your breath in winter",
  "Why Can You See Your Breath in Winter? 🥶 #shorts",
  "Your breath leaves you at about 35 °C and full of water vapour. When it hits freezing air it cools fast, and the vapour condenses into billions of tiny droplets: a mini cloud, made exactly the way real clouds are. 🥶☁️",
  "Standard respiratory physiology: exhaled air ~34-35 °C, near 100% relative humidity; condensation below the dew point.", "#science #winter"),
 ("2027-01-05", "BO-M12_salt-roads.mp4", "Salt water stays liquid down to about -21 °C",
  "Why Do We Put Salt on Icy Roads? 🧂 #shorts",
  "Salt dissolves into the thin film of water on ice and lowers its freezing point. Salt water can stay liquid down to about -21 °C, so the ice melts even when the air is below zero. (In practice road salt works best down to about -10 °C.) 🧂❄️",
  "CRC Handbook of Chemistry and Physics: NaCl-water eutectic -21.1 °C (23.3% NaCl).", "#science #chemistry"),
 ("2027-01-09", "BO-M08_bees-buzz.mp4", "Bees buzz because their wings beat ~230 times a second",
  "Why Do Bees Buzz? 🐝 #shorts",
  "A honeybee's wings flap about 230 times every second. Each flap pushes the air, and that fast pressure wave is the buzz you hear, a hum of roughly 230 Hz. 🐝",
  "Altshuler et al., PNAS 102, 18213 (2005): honeybee wingbeat ~230 per second.", "#science #nature"),
 ("2027-01-12", "BO-M09_ears-pop.mp4", "Plane cabins are pressurised like a ~2,400 m mountaintop",
  "Why Do Your Ears Pop on Planes? ✈️ #shorts",
  "Airliner cabins are only pressurised to the air pressure of a mountain about 2,400 m high. As the plane climbs, the air trapped behind your eardrum pushes outward until a tiny tube in your ear opens and lets it out: pop! ✈️👂",
  "US FAA, 14 CFR 25.841: cabin pressure altitude not more than 8,000 ft (~2,400 m).", "#science #travel"),
 ("2027-01-16", "BO-M14_deep-space-cold.mp4", "Deep space is about -270 °C",
  "How Cold Is Deep Space? 🛰️ #shorts",
  "Far from any star, space is about -270 °C: the faint afterglow of the Big Bang sits just 2.7 degrees above absolute zero (-273.15 °C), the coldest anything can ever get. 🥶🛰️",
  "Fixsen, ApJ 707, 916 (2009): cosmic microwave background T = 2.725 K.", "#space #science"),
 ("2027-01-19", "BO-M10_baby-bones.mp4", "Babies have about 300 bones, adults 206",
  "Do Babies Have More Bones Than You? 👶 #shorts",
  "A newborn has around 300 bones and bits of cartilage that will become bone. As you grow, many of them fuse together, which is why adults end up with 206. 👶🦴",
  "Standard human anatomy: ~270-300 bones at birth, 206 in adults (fusion of skull, sacrum and other bones).", "#science #body"),
 ("2027-01-23", "BO-M11_horizon.mp4", "The horizon on a beach is only about 5 km away",
  "How Far Away Is the Horizon? 🌊 #shorts",
  "Stand on a beach and the horizon is only about 5 km away. Earth curves away below your line of sight, which is why ships seem to sink from the bottom up as they sail off. 🌊🚢",
  "Horizon distance d = sqrt(2 R h): for eye height h = 1.7 m and Earth radius R = 6,371 km, d is about 4.7 km.", "#science #earth"),
 ("2027-01-26", "BO-M15_sun-white.mp4", "The Sun is white; air makes it look yellow",
  "What Colour Is the Sun, Really? ☀️ #shorts",
  "Seen from space, the Sun is white: its light is every colour mixed together. Down here, air scatters some of the blue out of the direct beam (the same reason the sky is blue), so the Sun looks yellowish, and orange at sunset. ☀️",
  "NASA: sunlight is a mix of all visible colours; Rayleigh scattering removes blue from the direct beam.", "#space #science"),
 ("2027-01-30", "BO-M16_heartbeats.mp4", "Your heart beats about 100,000 times a day",
  "How Many Times Does Your Heart Beat a Day? ❤️ #shorts",
  "At about 70 beats a minute, your heart beats roughly 100,000 times every single day (70 x 1,440 minutes = 100,800), and it never takes a day off. ❤️",
  "American Heart Association: normal resting heart rate 60-100 beats per minute.", "#science #body"),
]
ents = []
for date, f, topic, yt, body, src, tags in R:
    d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    ents.append(dict(brand="BO", file=f, lane="ultra_short", topic=topic, duration_s=round(d, 2), youtube_title=yt,
                     caption=f"{body}\n\nSource: {src}\n\n{tags}\n\nAnimated science explainer. Narration is AI-generated.",
                     source=src, publishAt=f"{date}T17:00:00Z", platforms=["yt", "ig", "fb", "tiktok", "threads"]))
man = dict(batch="BO-january-extras", brand="BO", created="2026-12-08",
           notes=("Nine Beyond Obvious ultra-shorts for January 2027, 17:00Z on Tuesdays and Saturdays (Jan 2 - Jan 30). Fridays are avoided "
                  "(BO long-form + film teaser) and no topic repeats a BO episode or December micro (checked against schedule.json). Same new-bar engine as December "
                  "(60 fps, supersample + motion blur, CRF 18, Kokoro narration): question at frame 0 -> one number -> one plain why -> loops to frame 0. "
                  "Sources are in each caption and in bo_micro_NN.py docstrings."),
           count=len(ents), entries=ents)
json.dump(man, open("manifest_january.json", "w"), indent=1, ensure_ascii=False)
print(len(ents), [(e["file"], e["duration_s"]) for e in ents])
