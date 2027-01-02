"""playlist.py X01: puts an uploaded film in the list of this line; makes the list (public) if it does not exist yet."""
import json, os, sys, time
code = sys.argv[1]; sys.argv = ['publish.py', 'none', code]; HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'publish.py')).read().split("if what == 'up':")[0])
TITLE = 'ماذا قال الجهاز؟'; TEXT = 'في كلّ فيلم تجربة فيزيائيّة حقيقيّة: نبني الجهاز، ونرى القياس كما نُشر في الورقة الأصليّة، ونعرف أين تعيش التجربة في حياتنا اليوم.\n\nReal physics experiments in standard Arabic, with English captions: we build the instrument, see the measurement as it was published, and find where it lives in our world today.\n\nhttps://fisabilalilm.com'
vid = state['uploaded'][code]['id']; y = youtube(); have, tok = {}, None
while 1:
    r = y.playlists().list(part='snippet', mine=True, maxResults=50, pageToken=tok).execute(); have.update({i['snippet']['title']: i['id'] for i in r['items']}); tok = r.get('nextPageToken')
    if not tok: break
if TITLE not in have:
    have[TITLE] = y.playlists().insert(part='snippet,status', body=dict(snippet=dict(title=TITLE, description=TEXT, defaultLanguage='ar'), status=dict(privacyStatus='public'))).execute()['id']; print('made', TITLE); time.sleep(6)
ids = [i['contentDetails']['videoId'] for i in y.playlistItems().list(part='contentDetails', playlistId=have[TITLE], maxResults=50).execute()['items']]
if vid not in ids: y.playlistItems().insert(part='snippet', body=dict(snippet=dict(playlistId=have[TITLE], resourceId=dict(kind='youtube#video', videoId=vid)))).execute(); print('added')
print('https://www.youtube.com/playlist?list=' + have[TITLE])
