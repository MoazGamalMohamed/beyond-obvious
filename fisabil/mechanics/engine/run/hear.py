# hear.py FILE ... : the sounds that the phoneme listener writes, freely (no text given)
import sys,torch,librosa,json
sys.path.insert(0,'/home/user/beyond-obvious/fisabil/mechanics/engine/voice')
torch.set_num_threads(4)
from transformers import AutoProcessor, AutoModelForCTC
R="MostafaMaroof/w2v-bert-2.0-arabic-phoneme-asr"
p=AutoProcessor.from_pretrained(R); m=AutoModelForCTC.from_pretrained(R).eval()
for f in sys.argv[1:]:
    y,_=librosa.load(f,sr=16000); x=p(y,sampling_rate=16000,return_tensors='pt')
    with torch.no_grad(): i=m(**x).logits.argmax(-1)
    print(f.split('/dl/')[-1],'|',p.batch_decode(i)[0])
