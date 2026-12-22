"""pick.py DIR TAKE : trim+master raw take -> DIR/t_TAKE/line_XX.wav + timeline.json for ear.py"""
import sys,json,os,subprocess,numpy as np,soundfile as sf
sys.path.insert(0,'/tmp/wt/l6/fisabil/howpuzzle');import vo
D,k=sys.argv[1:3];L=json.load(open(D+'/lines.json'));o=f'{D}/t_{k}';r=o+'/raw';os.makedirs(r,exist_ok=True);vo.MAXP=.45
for i in range(len(L)):
    if os.path.exists(f'{D}/raw/{i:02d}_{k}.wav'): vo.to_wav(f'{D}/raw/{i:02d}_{k}.wav',f'{r}/line_{i:02d}.wav',[],1.0)
subprocess.run(['python3','/tmp/tools/master.py',r,o],check=True)
json.dump({'lines':[{'i':i,'tts':l[1]} for i,l in enumerate(L)]},open(o+'/timeline.json','w'),ensure_ascii=False)
