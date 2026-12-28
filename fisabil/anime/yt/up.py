# up.py N PUBLISHAT : uploads case N private with publishAt to Fi Sabil, thumbnail, records state (never twice)
import sys,os,json,re,time
sys.path.insert(0,'/mnt/project-files/studio/autopost')
import yt_upload_fs as F, yt_upload as Y, fs_en_tags as EN
from googleapiclient.http import MediaFileUpload
D='/mnt/project-files/samples/fs_detective/'; ST='/mnt/project-files/studio/autopost/state_fs_detective_yt.json'
import glob
def meta(n):
    t=open(D+f'case{n}_publish_text.txt',encoding='utf8').read()
    s=dict((a.strip(),b.strip()) for a,b in re.findall(r'^== (.+?) ==\n(.*?)(?=^== |\Z)',t,re.S|re.M))
    title=s['العنوان على يوتيوب'].split('\n')[0].strip()
    tags=s['الوسوم']
    d=s['الوصف']+'\n\nالمصادر:\n'+s['المصادر']+'\n\nالموسيقى والشخصيات:\n'+s['الموسيقى والشخصيات']+'\n\n'+tags
    # English search terms beside the Arabic ones (moaz, Dec 25 2026): same rules as autopost/fs_en_tags.py
    v={'kind':'detective','terms':json.load(open(EN.TERMS))[f'detective:case{n}']}
    tg,d=EN.plan(v,{'tags':[x.strip('#').replace('_',' ') for x in tags.split()],'description':Y._yt_clean(d)})
    return title,d,tg,s
if __name__=='__main__':
    n=int(sys.argv[1]);at=sys.argv[2];dry=len(sys.argv)>3
    title,d,tags,_=meta(n); f=glob.glob(D+f'case{n}_*_full_film.mp4'); assert len(f)==1; f=f[0]; th=D+f'case{n}_thumbnail.jpg'
    print(n,len(title),title,'| desc bytes',len(d.encode()),'| tags',tags,'|',f,os.path.getsize(f)//10**6,'MB')
    assert len(title)<=100 and len(d.encode())<5000 and not re.search('[<>]',d)
    if dry: sys.exit()
    st=json.load(open(ST)) if os.path.exists(ST) else {'uploaded':{}}
    assert f'case{n}' not in st['uploaded'],'already up'
    F.gate(); yt=Y.get_service()
    body={'snippet':{'title':title,'description':d,'tags':tags,'categoryId':'27','defaultLanguage':'ar','defaultAudioLanguage':'ar'},'status':{'privacyStatus':'private','publishAt':at,'selfDeclaredMadeForKids':False}}
    r=yt.videos().insert(part='snippet,status',body=body,media_body=MediaFileUpload(f,chunksize=16*2**20,resumable=True,mimetype='video/mp4')); q=None
    while q is None: _s,q=r.next_chunk()
    st['uploaded'][f'case{n}']={'id':q['id'],'publishAt':at,'title':title,'premiere':False}; json.dump(st,open(ST,'w'),ensure_ascii=False,indent=1)
    print('uploaded',q['id'])
    yt.thumbnails().set(videoId=q['id'],media_body=MediaFileUpload(th)).execute(); print('thumbnail set')
