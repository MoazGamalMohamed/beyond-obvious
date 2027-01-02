"""upload.py FILMS CAPTIONS: the next FILMS quantum videos of the calendar on YouTube (private, dated) with their covers, and captions for the next CAPTIONS videos (800 units each, the dear part).
What a limit stopped is finished first. Stops at the first error. moaz approved all 44 on their calendar dates (Jan 1 2027, 02:35Z).
Every step done is kept in engine/upload_steps.json, so nothing is sent twice."""
import atexit, json, os, subprocess, sys
E = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = '/mnt/project-files/studio/'; F = os.path.join(E, 'upload_steps.json'); films, caps = int(sys.argv[1]), int(sys.argv[2])
done = json.load(open(F)) if os.path.exists(F) else {}
have = lambda: json.load(open(os.path.join(E, 'uploaded.json')))['uploaded']
days = [d for d in json.load(open(S + 'courses_calendar.json'))['days'] if d['course'] == 'quantum']


def step(s, d):
    c = d['video']; folder = S + 'quantum_course/' + c
    r = subprocess.run([sys.executable, os.path.join(E, 'publish.py'), s, c] + ([d['publishAt']] if s == 'up' else []) + [folder], capture_output=True, text=True); ok = r.returncode == 0
    if ok or (s == 'up' and c in have()): done.setdefault(c, []).append(s)
    if ok and s == 'up': done[c].append('cover')
    json.dump(done, open(F, 'w'), indent=1); print(c, s, 'ok' if ok else 'STOPPED: ' + (r.stdout + r.stderr).strip()[-400:], flush=True)
    if s == 'up' and not ok and c in have() and 'quotaExceeded' in r.stderr: return       # the film is up, its cover follows after the reset
    if not ok: sys.exit(1)


def page(c):                                                  # the website reads the id and the date from page.json ("video")
    f = S + 'quantum_course/%s/page.json' % c; h = have()[c]; t = open(f, encoding='utf-8').read(); p = json.loads(t); v = p.setdefault('video', {})
    if (v.get('youtube_id'), v.get('premiere')) == (h['id'], h['publishAt']): return
    v.update(youtube_id=h['id'], premiere=h['publishAt'])
    with open(f, 'w', encoding='utf-8') as o: json.dump(p, o, ensure_ascii=False, indent=1)
    print(c, 'page.json written', flush=True)


atexit.register(lambda: [page(d['video']) for d in days if d['video'] in have()])          # also after a stop
for d in days:
    c = d['video']
    if c in have():
        assert 'up' in done.get(c, []), c + ': the records do not agree'
        if have()[c]['publishAt'] != d['publishAt']:             # the calendar was changed
            r = subprocess.run([sys.executable, os.path.join(E, 'publish.py'), 'date', c, d['publishAt']], capture_output=True, text=True); print(c, 'new date', d['publishAt'], 'ok' if r.returncode == 0 else 'STOPPED: ' + (r.stdout + r.stderr)[-300:], flush=True)
            if r.returncode: sys.exit(1)
if caps >= 0:
  for d in days:                                              # covers left behind (CAPTIONS = -1: films only, when the units are used up)
    if 'up' in done.get(d['video'], []) and 'cover' not in done[d['video']]: step('cover', d)
for d in [d for d in days if 'up' not in done.get(d['video'], [])][:films]: step('up', d)
for d in [d for d in days if 'up' in done.get(d['video'], []) and 'captions' not in done[d['video']]][:max(caps, 0)]: step('captions', d)
