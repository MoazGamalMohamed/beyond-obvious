"""publish.py: one finished lecture on YouTube. Nothing here runs without moaz's OK for that lecture.
   python publish.py up L01 2027-01-04T18:00:00Z FOLDER    private upload with a date, cover, texts in Arabic and English; the id goes into the state file
   python publish.py captions L01 FOLDER                   Arabic and English captions
   python publish.py date L01 2027-01-08T18:00:00Z         a new public date; a Premiere must be set again afterwards
   python publish.py cover L01 FOLDER                      the cover again (when the daily quota stopped it)
   python publish.py text L01 FOLDER                       writes the title and the description again (after a change in the text file)
   python publish.py check L01                             what YouTube has: state, date, captions, premiere
FOLDER holds L01_video.mp4, L01_publish.txt, L01_cover.jpg, L01_ar.srt, L01_en.srt. A Premiere cannot be set here: it is one click in YouTube Studio.
Needs google-api-python-client. Refuses every channel except the Arabic one."""
import hashlib, json, os, re, sys
from google.auth.exceptions import RefreshError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaFileUpload

POST = os.environ.get('AUTOPOST', '/mnt/project-files/studio/autopost'); TOKEN, STATE = os.path.join(POST, 'token_fisabil.json'), os.path.join(POST, 'state_fs_quantum_yt.json'); CHANNEL = 'UC2L4wx8oIv2M_udbBtMGZHQ'
AUTH = 'https://www.googleapis.com/auth/'; TAGS = ['الحوسبة الكمية', 'الحاسوب الكمي', 'الكيوبت', 'ميكانيكا الكم', 'فيزياء الكم', 'محاضرات فيزياء بالعربية', 'في سبيل العلم', 'quantum computing', 'quantum computer', 'qubit', 'quantum mechanics', 'quantum computing course', 'quantum computing in Arabic']


def youtube():
    for scopes in (['youtube.upload', 'youtube', 'youtube.force-ssl'], ['youtube.upload', 'youtube']):           # captions need the third one
        c = Credentials.from_authorized_user_file(TOKEN, [AUTH + s for s in scopes])
        try: c.refresh(Request()); break
        except RefreshError as e: print('without', scopes[-1], '(', str(e)[:80], ')')
    y = build('youtube', 'v3', credentials=c); mark = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.key_checked'); key = hashlib.sha256(c.refresh_token.encode()).hexdigest()
    try: me = [i['id'] for i in y.channels().list(part='id', mine=True).execute().get('items', [])]
    except HttpError as e:                                       # the daily units are used up: a film upload has its own limit, and this same key was checked before
        if 'quotaExceeded' in str(e) and os.path.exists(mark) and open(mark).read() == key: return y
        raise
    if me != [CHANNEL]: sys.exit('stopped: the key belongs to channel %s' % me)
    open(mark, 'w').write(key)
    return y


def texts(code, folder):
    t = open(os.path.join(folder, code + '_publish.txt'), encoding='utf-8').read().strip().split('\n'); ar, en = t[0].removeprefix('TITLE: '), t[1].removeprefix('TITLE (en): '); (body, eng) = (x.strip() for x in '\n'.join(t[2:]).split('=== EN ==='))
    assert t[0].startswith('TITLE: ') and t[1].startswith('TITLE (en): ') and max(len(ar), len(en)) <= 100 and max(len(body.encode()), len(eng.encode())) < 5000 and not re.search('[<>]|CHAPTERS', ar + en + body + eng), 'text file'
    return ar, en, body, eng


def snippet(code, folder):
    ar, en, body, eng = texts(code, folder); return dict(title=ar, description=body, tags=TAGS, categoryId='27', defaultLanguage='ar', defaultAudioLanguage='ar'), {'en': dict(title=en, description=eng)}


def save():                                                                    # two copies: the project folder can be full
    t = json.dumps(state, ensure_ascii=False, indent=1); open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploaded.json'), 'w').write(t)
    try:
        with open(STATE, 'w') as f: f.write(t)
    except OSError as e: print('STATE NOT WRITTEN in the project folder:', e, '- copy engine/uploaded.json there')


LOCAL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploaded.json'); have = [json.load(open(f)) for f in (LOCAL, STATE) if os.path.exists(f) and os.path.getsize(f)]; state = max(have, key=lambda s: len(s['uploaded'])) if have else {'uploaded': {}}; what, code = sys.argv[1:3]
if what == 'up':
    when, folder = sys.argv[3:5]; assert code not in state['uploaded'], 'already uploaded'
    s, loc = snippet(code, folder); y = youtube(); body = dict(snippet=s, localizations=loc, status=dict(privacyStatus='private', publishAt=when, selfDeclaredMadeForKids=False, embeddable=True))
    r = y.videos().insert(part='snippet,status,localizations', body=body, media_body=MediaFileUpload(os.path.join(folder, code + '_video.mp4'), chunksize=16 << 20, resumable=True, mimetype='video/mp4')); a = None
    while a is None:
        p, a = r.next_chunk()
        if p: print('%3d %%' % (100 * p.progress()), flush=True)
    state['uploaded'][code] = dict(id=a['id'], publishAt=when, title=s['title'], premiere=False); save(); print('https://youtu.be/' + a['id'], a['status'])
    y.thumbnails().set(videoId=a['id'], media_body=MediaFileUpload(os.path.join(folder, code + '_cover.jpg'))).execute(); print('cover set')
elif what == 'cover':
    youtube().thumbnails().set(videoId=state['uploaded'][code]['id'], media_body=MediaFileUpload(os.path.join(sys.argv[3], code + '_cover.jpg'))).execute(); print('cover set')
elif what == 'date':                                                            # a new public date (only while the video is still private)
    y, h = youtube(), state['uploaded'][code]; st = y.videos().list(part='status', id=h['id']).execute()['items'][0]['status']; assert st['privacyStatus'] == 'private', 'already public'
    r = y.videos().update(part='status', body=dict(id=h['id'], status=dict(privacyStatus='private', publishAt=sys.argv[3], selfDeclaredMadeForKids=False, embeddable=True, license='youtube', publicStatsViewable=True))).execute()
    h['publishAt'] = sys.argv[3]; h['premiere'] = False; save(); print('new date', r['status'])
elif what == 'captions':
    y, v = youtube(), state['uploaded'][code]['id']
    for lang, name in (('ar', 'العربية'), ('en', 'English')):
        y.captions().insert(part='snippet', body=dict(snippet=dict(videoId=v, language=lang, name=name, isDraft=False)), media_body=MediaFileUpload(os.path.join(sys.argv[3], '%s_%s.srt' % (code, lang)), mimetype='application/octet-stream')).execute(); print('captions', lang)
elif what == 'text':
    s, loc = snippet(code, sys.argv[3]); y = youtube(); y.videos().update(part='snippet,localizations', body=dict(id=state['uploaded'][code]['id'], snippet=s, localizations=loc)).execute(); print('texts written')
elif what == 'check':
    y, v = youtube(), state['uploaded'][code]['id']; i = y.videos().list(part='snippet,status,contentDetails,liveStreamingDetails,processingDetails,localizations', id=v).execute()['items'][0]
    print('https://youtu.be/' + v, '|', i['snippet']['title']); print(i['status']); print({k: i['contentDetails'].get(k) for k in ('duration', 'definition', 'caption')}, i.get('processingDetails', {}).get('processingStatus'), 'premiere:', i['snippet']['liveBroadcastContent'], i.get('liveStreamingDetails')); print('languages', list(i.get('localizations', {})))
    if i['snippet']['liveBroadcastContent'] == 'upcoming': state['uploaded'][code]['premiere'] = True; save()
    try: print('captions', [(c['snippet']['language'], c['snippet']['status']) for c in y.captions().list(part='snippet', videoId=v).execute()['items']])
    except Exception as e: print('captions cannot be read:', str(e)[:120])
