# The channel trailer of Fi Sabil al-Ilm (one narrator, real moments of our courses, films and shows)

    clock.py  SCRIPT.txt LINES.json CLOCK.json        when every line and every word is said
    sound.py  CLOCK.json LINES_DIR MUSIC.mp3 OUT.wav  voice + effects + music, -14 LUFS
    trailer.py CLOCK.json SOUND.wav OUT.mp4           the film (1920x1080, 30 fps); --at t1,t2 = stills, --part A:B = silent part (run 4 at once)
    srt.py    CLOCK.json OUT.srt                      subtitles
    cover.py  OUT.jpg                                 cover

**A new course:** one more entry in `courses.json` (line id, name, clip) and one more spoken line with the same id in `script.txt`
(also in ORDER and GAP of clock.py), then run the four steps again. The cards, the empty "+" card and the sounds arrange themselves.
No dates, no lecture counts anywhere: nothing in the film goes out of date when a course grows.

- `script.txt` the spoken lines with vowels (voice/script.py turns them into the recorder's text; engine of the courses, narrator reference voice).
- `gw.json` the real signal GW150914 of LIGO Hanford (gwosc.org, CC BY 4.0): drawn and heard slower and higher, and the film says so.
- `calc/cloud.py` the hydrogen electron cloud, `calc/net.py` a handwritten ٣ (MADBase) going through the layers of a network (a drawing: it shows the order of the layers, not trained weights).
- Music "Darkest Child", Kevin MacLeod (incompetech.com), CC BY 4.0; its layer at 44.65 s enters with the question «كيف عرفنا؟».
- KEY (gold words) and the cues `w(line, word)` in trailer.py and sound.py count the words of a line: look at them when a line is reworded.
