# Voice of the lectures

| Program | What it does |
|---|---|
| kaggle/ | the recording job for the free cards: job.py + kernel.py, started by .github/workflows/topology_voice.yml when fisabil/topology/voice_job.json changes |
| choose.py | puts the marks of the listeners, of the narrator test and of the tone together and chooses the take of every line |
| same.py | is it the same narrator from the first to the last word? A speaker recogniser over windows of 2.5 s, against narrator.npy (the mean of the good takes) |
| tone.py | the steady tone of the voice model, in dB against the voice |
| dehum.py, clean.py | take the tone out from under the words when a take has it; make the pauses silent and keep the soft last letters |
| say.py | records the lines with VoxCPM2 on any computer; the reference voice is narrator.flac |
| listen.sh, gop.py, gop2.py, ear.py | the listeners: two speech recognisers compare the sounds they hear with the sounds the vowelled text must have |
| leak.py | speech before, inside or after the line that is not in the text |
| pick.py, picks.py | one mark for every take from both listeners, best take first |
| english.py | what an English listener understands in the takes of the English names |
| words.py | the script with word numbers, for the cues of the pictures |

Way of recording (measured on Dec 25): the clean reference narrator.flac, no note on the manner, 8 takes a line. A take is good when both listeners hear every word, the narrator mark of
the line is at least .84 and of its weakest window .62, and the tone is below -40 dB. A tone in the reference voice comes back louder in every take, so the reference must be silent in its pauses.

    voice_job.json: {"name": "l9", "lectures": ["L09"], "takes": 8, "keep": 3}         push it; the result is the artifact "voice" of the run (30 days)
                    "ids": {"L02": [413, 602]} records single lines, "after": RUN waits for another run, "attach": true fetches a kernel whose run timed out
    python3 engine/voice/choose.py L09 picks.json FOLDER/L09                            then engine/lines.py full.json picks.json lines
    N=14 vv/bin/python engine/voice/say.py full.json takes 0,1,2                        without a card: three takes of 170 lines in about 2.5 hours on 4 cores

Setup: `python3 -m venv vv; vv/bin/pip install torch voxcpm transformers librosa soundfile`.

What the voice needs from the script (engine/lint.py checks most of it):
* every word with all vowel signs; a word in ة before a pause is written with هْ, inside a phrase with the fatha before ة and nothing on it; «ة+» means that its t is spoken with its case ending
* no tanween in the middle of a phrase before letters other than ي ر م ل و ن, no hamza right before a pause
* words that lost sounds in Lecture 2: لوغاريتم (write «لُوغَارِيتِمْ»), «مضروبًا في» (write «نضربه في»), القفزة at the end of a line (write «الْقَفْزَةْ» with هْ or move it)
* a listener often imagines "t i" after a word in ة before a pause: look at the spectrogram before the take is thrown away
* English names stand on their own lines, recorded with the same reference voice, and are heard with english.py
