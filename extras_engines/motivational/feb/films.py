"""February 2027 IZ motivational film specs (shots per sung line). make_film(ep, words, take) writes film.json."""
import json, os

def S(src, at, move="push", **kw):
    d = {("vid" if src.startswith("vid:") else "img"): src.replace("vid:", ""), "at": at, "move": move}
    d.update(kw); return d

EARTH20 = dict(fit=True, fit_y=0.56, zoom=[1.0, 1.06], fit_scale=1.75, rev=False, feather=60)

FILMS = {
 "IZ909": dict(title="Your Own Pace", bpm=104, next="Be Kind to You", shots=[
    S("iss036e005384", 0, focus=[0.45, 0.5]),
    S("PIA25970", "line:1", focus=[0.62, 0.35]),
    S("PIA24542", "line:1+0.55", "pull", focus=[0.55, 0.45]),
    S("iss035e017286", "line:2", "pull", focus=[0.5, 0.5]),
    S("vid:kscsunrise", "line:3", vs=441, speed=1, focus=[0.62, 0.5]),
    S("PIA18590", "line:4", "rise", focus=[0.5, 0.5]),
    S("PIA26344", "line:5", focus=[0.6, 0.5]),
    S("PIA24622", "line:6", "pan_r", focus=[0.5, 0.5]),
    S("PIA25739", "line:7", "pan_r", focus=[0.5, 0.5]),
    S("vid:artemis1launch", "line:8", vs=300, speed=1, focus=[0.5, 0.5]),
    S("PIA26574", "line:9", focus=[0.6, 0.5]),
    S("vid:earthviews20", "line:10", vs=2480, speed=25, **EARTH20),
    S("iss028e007274", "line:11", "pull", focus=[0.5, 0.6]),
    # take s6109 sings the chorus three times: four more shots for the third chorus
    S("KSC-20190627-PH_JBS01_0158", "line:12", "push", focus=[0.62, 0.42]),
    S("KSC-04012026-ArtemisII_Launch-1", "line:13", "push", focus=[0.48, 0.55]),
    S("art002e009166", "line:14", "pull", focus=[0.6, 0.55]),
    S("PIA19400", "line:15", "rise", focus=[0.55, 0.5]),
 ]),
 "IZ910": dict(title="Be Kind to You", bpm=84, next="Rest, Then Rise", shots=[
    S("PIA19857", 0, focus=[0.5, 0.55]),
    S("s120e008849", "line:1", focus=[0.5, 0.45]),
    S("iss058e003901", "line:2", "rise", focus=[0.45, 0.5]),
    S("iss072e189112", "line:3", focus=[0.5, 0.45]),
    S("PIA13112", "line:4", focus=[0.35, 0.5]),
    S("iss074e0325621", "line:5", focus=[0.55, 0.45]),
    S("iss072e159172", "line:6", "pan_l", focus=[0.5, 0.5]),
    S("GSFC_20171208_Archive_e001386", "line:7", "pull", focus=[0.5, 0.5]),
    S("iss023e058455", "line:8", focus=[0.5, 0.45]),
    S("iss039e009160", "line:9", "pull", focus=[0.4, 0.5]),
    S("iss040e080833", "line:10", focus=[0.6, 0.3]),
    S("PIA19857", "line:11", "pull", focus=[0.5, 0.55]),
 ]),
 "IZ911": dict(title="Rest, Then Rise", bpm=88, next="Lift Someone Up", shots=[
    S("iss035e017673", 0, focus=[0.5, 0.5]),
    S("iss064e053494", "line:1", "rise", focus=[0.5, 0.45]),
    S("iss063e002730", "line:2", "pan_r", focus=[0.5, 0.5]),
    S("iss046e017198", "line:3", focus=[0.6, 0.35]),          # ISS zinnia: nearly died, then bloomed ("every tree has winters")
    S("iss023e057948", "line:4", focus=[0.5, 0.5]),
    S("iss054e022260", "line:5", "pull", focus=[0.45, 0.6]),
    S("vid:artemis2sunset", "line:6", vs=2, speed=1, focus=[0.55, 0.6]),
    S("vid:kscsunrise", "line:7", vs=703, speed=1, focus=[0.62, 0.5]),
    S("iss073e0819960", "line:8", focus=[0.55, 0.4]),
    S("iss028e007274", "line:9", "pull", focus=[0.5, 0.55]),
    S("STS052-23-022", "line:10", focus=[0.5, 0.45]),
    S("vid:artemis2sunset", "line:11", vs=12, speed=2, rev=True, focus=[0.55, 0.6]),
 ]),
 "IZ912": dict(title="Lift Someone Up", bpm=100, next=None, shots=[
    S("iss072e487421", 0, focus=[0.5, 0.5]),
    S("s127e007240", "line:1", focus=[0.5, 0.5]),
    S("iss072e595426", "line:2", focus=[0.5, 0.45]),
    S("iss023e044690", "line:3", focus=[0.5, 0.45]),
    S("KSC-20250115-PH-FMX01_0004", "line:4", "rise", focus=[0.5, 0.5]),
    S("iss072e595424", "line:5", focus=[0.4, 0.5]),
    S("iss069e082538", "line:6", focus=[0.5, 0.45]),
    S("KSC-20260410-PH-JMB01_0004", "line:7", focus=[0.55, 0.5]),   # recovery crew helping the astronauts out (no logos)
    S("vid:crew2drone", "line:8", vs=78, speed=1, focus=[0.5, 0.5]),
    S("KSC-2011-6923", "line:9", "rise", focus=[0.5, 0.4]),
    S("vid:artemis1launch", "line:10", vs=324, speed=1, focus=[0.5, 0.5]),
    S("vid:kscsunrise", "line:11", vs=441, speed=1, focus=[0.62, 0.5]),
    S("KSC-20260410-PH-JNV01_0002", 51.0, "pull", focus=[0.5, 0.4]),        # outro: parachutes, coming home
 ]),
}


def make_film(ep, line_word_counts, first_word_t, song_label, energy, out):
    f = FILMS[ep]
    film = dict(song=song_label, title=f["title"], bpm=f["bpm"],
                line_word_counts=line_word_counts, chorus_lines=list(range(4, len(line_word_counts))),
                energy=energy, word_y=600, word_size=96, shots=f["shots"])
    if first_word_t < 4.0:
        film["title_mode"] = "end"          # vocal starts right away: title on frame 0 (cover) and closing
    if f["next"]:
        film["next"] = f["next"]
    json.dump(film, open(out, "w"), indent=1)
    return film
