"""Cast voices on the VoxCPM2 space: cast.py DIR take [i,i,..]"""
import json,sys,os,subprocess,time
from gradio_client import Client,handle_file
D=sys.argv[1];tk=sys.argv[2];L=json.load(open(D+'/lines.json'))
idx=list(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else range(len(L))
R={'Z':'/home/user/beyond-obvious/fisabil/film3d/voice/narrator_ref.wav','B':D+'/ref_B.wav'}
ROB="A small cute cartoon robot, high-pitched boyish voice, lively, funny, clear classical Arabic"
c=Client("openbmb/VoxCPM-Demo",verbose=False)
def gen(t,ctl,ref):
    for k in range(12):
        try: return c.predict(t,ctl,handle_file(ref) if ref else None,False,"",2.0,False,False,api_name="/generate")
        except Exception as e: print('retry',repr(e)[:120],flush=True);time.sleep(12)
    raise SystemExit('busy')
if not os.path.exists(R['B']):
    p=gen("أَنَا بُرْغِي، أَذْكَى رُوبُوتٍ فِي الْبَحْرْ! وَلَكِنِّي أَخَافُ مِنَ الظَّلَامْ.",ROB,None)
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar','48000',R['B']],check=True)
for i in idx:
    w,t,c_=L[i];o=f'{D}/raw/{i:02d}_{tk}.wav'
    if os.path.exists(o): continue
    p=gen(t,c_,R[w]);subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-ac','1','-ar','48000',o],check=True);print(i,flush=True)
