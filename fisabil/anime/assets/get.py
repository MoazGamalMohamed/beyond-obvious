import json,sys,os,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as P
op=u.build_opener();op.addheaders=[('User-Agent','Mozilla/5.0')]
def g(a):
    url,p=a;os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): open(p,'wb').write(op.open(url,timeout=60).read())
J=[]
for id in sys.argv[1:]:
    try: d=json.loads(op.open(f'https://api.polyhaven.com/files/{id}').read())
    except Exception as e: print(id,e);continue
    if 'gltf' not in d: print(id,'no gltf');continue
    x=d['gltf']['1k']['gltf'];J.append((x['url'],f'{id}/{id}.gltf'))
    J+=[(v['url'],f'{id}/{k}') for k,v in x['include'].items() if '..' not in k]
list(P(8).map(g,J));print(len(J),'files')
