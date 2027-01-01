"""playlists.py CODE: puts an uploaded film in the main list «ورقة واحدة» and in the list of its subject; makes a list that does not exist yet (public, title and text from ../playlists.json)."""
import json, os, sys, time
code = sys.argv[1]; sys.argv = ['publish.py', 'none', code]; HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, 'publish.py')).read().split("if what == 'up':")[0])
P = json.load(open(os.path.join(HERE, '..', 'playlists.json'))); rec = state['uploaded'][code]; y = youtube(); have, tok = {}, None
while 1:
    r = y.playlists().list(part='snippet', mine=True, maxResults=50, pageToken=tok).execute(); have.update({i['snippet']['title']: i['id'] for i in r['items']}); tok = r.get('nextPageToken')
    if not tok: break
for t in (P['main']['title'], P['subjects'][rec['subject']]):
    if t not in have:
        have[t] = y.playlists().insert(part='snippet,status', body=dict(snippet=dict(title=t, description=P['main']['description'], defaultLanguage='ar'), status=dict(privacyStatus='public'))).execute()['id']; print('made', t, have[t]); time.sleep(6)
    ids = [i['contentDetails']['videoId'] for i in y.playlistItems().list(part='contentDetails', playlistId=have[t], maxResults=50).execute()['items']]
    if rec['id'] not in ids: y.playlistItems().insert(part='snippet', body=dict(snippet=dict(playlistId=have[t], resourceId=dict(kind='youtube#video', videoId=rec['id'])))).execute(); print('added to', t)
