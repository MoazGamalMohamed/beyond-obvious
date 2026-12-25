import json,shutil,sys,os,subprocess
from gradio_client import Client,handle_file
S=json.load(open('/tmp/film/M001_open.json'));L=[l['tts'] for l in S['lines']]
which=sys.argv[1];out=f'/tmp/film/alt/{which}';os.makedirs(out,exist_ok=True)
def save(p,i): subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar','48000',f'{out}/line_{i:02d}.wav'],check=True)
try:
  if which=='cb':
    c=Client("ResembleAI/Chatterbox-Multilingual-TTS",verbose=False)
    ref=c.predict("ar",None,"",api_name="/on_language_change");print(ref)
    r=ref[0]
    if isinstance(r,dict): r=r.get('value',r.get('path'))
    for i in map(int,sys.argv[2].split(',')):
        save(c.predict(L[i],"ar",handle_file(r) if r else None,.5,.6,7,.5,api_name="/generate_tts_audio"),i);print(i)
  else:
    c=Client("openbmb/VoxCPM-Demo",verbose=False);ref=(sys.argv[3] if len(sys.argv)>3 else None)
    for i in map(int,sys.argv[2].split(',')):
        p=c.predict(L[i],"" if ref else "صوت رجل عربي راوي أفلام وثائقية، فصيح، عميق وواضح ومشوق",handle_file(ref) if ref else None,False,"",2.0,False,False,api_name="/generate")
        save(p,i);ref=ref or f'{out}/line_{i:02d}.wav';print(i)
except Exception as e: print('ERR',repr(e)[:500])
