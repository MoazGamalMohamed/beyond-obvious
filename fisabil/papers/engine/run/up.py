"""up.py E07 : uploads one finished film with the date of its place in the year (Sundays E01 to E17, Wednesdays E18 to E33, 3 PM Central), then its lists. up.py all : prints the table"""
import datetime, json, os, subprocess, sys
from zoneinfo import ZoneInfo
H = '/home/user/work/eng'; P = json.load(open(H + '/fisabil/papers/playlists.json')); T = {}
for k in ('plan', 'plan2_wednesdays'):
    for a, b in P[k].items():
        e, d = a.split(' ', 1); T[e] = (datetime.datetime.strptime('2027 ' + d, '%Y %b %d').replace(hour=15, tzinfo=ZoneInfo('America/Chicago')).astimezone(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), b.split(':')[0])
T.update(E01=('2027-01-03T21:00:00Z', 'mind'), E02=('2027-01-10T21:00:00Z', 'physics'), E03=('2027-01-17T21:00:00Z', 'life'))
if sys.argv[1] == 'all': [print(e, *v) for e, v in sorted(T.items())]; sys.exit()
e = sys.argv[1]; assert os.path.exists(f'{H}/tmp{e}/DONE4'), 'not finished'
F = '/mnt/project-files/studio/fisabil_papers/' + e; env = dict(os.environ, SUBJECT=T[e][1]); eng = H + '/fisabil/papers/engine/'
r = subprocess.run([sys.executable, eng + 'publish.py', 'up', e, T[e][0], F], env=env)
if r.returncode == 0: subprocess.run([sys.executable, eng + 'playlists.py', e], env=env)
