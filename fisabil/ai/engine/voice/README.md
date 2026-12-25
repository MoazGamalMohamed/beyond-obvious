# Voice of the lectures

| Program | What it does |
|---|---|
| say.py | records the lines with VoxCPM2 (free, on the processor); the reference voice is N_ref.wav, kept outside git |
| listen.sh | two listeners and a check for stray speech hear every take; the best take of every line lands in best.json |
| gop.py, gop2.py, ear.py | the listeners: two speech recognisers compare the sounds they hear with the sounds the vowelled text must have |
| leak.py | speech before, inside or after the line that is not in the text |
| pick.py | one mark for every take from both listeners, best take first |
| english.py | what an English listener understands in the takes of the English names |
| words.py | the script with word numbers, for the cues of the pictures |

Setup: `python3 -m venv vv; vv/bin/pip install torch voxcpm transformers librosa soundfile`.

    VREF=/folder/of/N_ref.wav/ N=14 vv/bin/python say.py full.json takes 0,1,2        three takes of 170 lines: about 2.5 hours on 4 cores
    PY=vv/bin/python sh listen.sh full.json takes heard                                about 20 minutes

What the voice needs from the script (engine/lint.py checks most of it):
* every word with all vowel signs; a word in ة before a pause is written with هْ, inside a phrase with the fatha before ة and nothing on it; «ة+» means that its t is spoken with its case ending
* no tanween in the middle of a phrase before letters other than ي ر م ل و ن, no hamza right before a pause
* words that lost sounds in Lecture 2: لوغاريتم (write «لُوغَارِيتِمْ»), «مضروبًا في» (write «نضربه في»), القفزة at the end of a line (write «الْقَفْزَةْ» with هْ or move it)
* a listener often imagines "t i" after a word in ة before a pause: look at the spectrogram before the take is thrown away
* English names stand on their own lines, recorded with the same reference voice, and are heard with english.py
