# english.py TAKE.wav ... : what an English listener (whisper-small.en) understands in the takes of the English names, with the length of the speech
import sys, numpy as np, librosa, torch; from transformers import pipeline
torch.set_num_threads(2); W = pipeline('automatic-speech-recognition', 'openai/whisper-small.en')
for f in sys.argv[1:]:
    y, sr = librosa.load(f, sr=16000); e = librosa.feature.rms(y=y, frame_length=400, hop_length=160)[0]; on = np.where(e > e.max() * .03)[0]; print(f.split('/')[-1], '%.2f s |' % ((on[-1] - on[0]) * .01), W(y)['text'].strip(), flush=True)
