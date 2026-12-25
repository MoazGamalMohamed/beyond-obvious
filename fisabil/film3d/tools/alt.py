import json,shutil,sys,signal
from gradio_client import Client
L=[l['tts'] for l in json.load(open('/tmp/film/M001_open.json'))['lines']]
which=sys.argv[1]
if which=='cb':
    c=Client("ResembleAI/Chatterbox-Multilingual-TTS",verbose=False)
    api=[k for k in c.view_api(return_format='dict')['named_endpoints']]
    print(api, [ (p['parameter_name'],p.get('parameter_default')) for p in c.view_api(return_format='dict')['named_endpoints'][api[-1]]['parameters']])
else:
    c=Client("openbmb/VoxCPM-Demo",verbose=False)
    d=c.view_api(return_format='dict')['named_endpoints']
    for k,v in d.items(): print(k,[(p['parameter_name'],str(p.get('parameter_default'))[:80]) for p in v['parameters']])
