"""upload.py [N]: the next N quantum videos of the calendar on YouTube (private, dated), each with cover and captions; what the quota stopped is finished first. Stops at the first error.
moaz approved all 44 on their calendar dates (Jan 1 2027, 02:35Z). Each step is remembered in engine/upload_steps.json, so nothing is sent twice."""
import json, os, subprocess, sys
E = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = '/mnt/project-files/studio/'; F = os.path.join(E, 'upload_steps.json'); N = int(sys.argv[1]) if len(sys.argv) > 1 else 3
done = json.load(open(F)) if os.path.exists(F) else {}
have = lambda: json.load(open(os.path.join(E, 'uploaded.json')))['uploaded']
days = [d for d in json.load(open(S + 'courses_calendar.json'))['days'] if d['course'] == 'quantum']; new = 0
for d in days:
    c, folder = d['video'], S + 'quantum_course/' + d['video']
    if c in have():
        assert have()[c]['publishAt'] == d['publishAt'], c + ': date differs from the calendar'
    todo = [s for s in ('up', 'cover', 'captions') if s not in done.get(c, [])]
    if not todo: continue
    if 'up' in todo:
        if new == N: break
        new += 1
    for s in todo:
        if s in done.get(c, []): continue
        r = subprocess.run([sys.executable, os.path.join(E, 'publish.py'), s, c] + ([d['publishAt']] if s == 'up' else []) + [folder], capture_output=True, text=True); t = (r.stdout + r.stderr).strip()
        up = s == 'up' and c in have(); ok = r.returncode == 0
        if ok or up: done.setdefault(c, []).append(s)
        if ok and s == 'up': done[c].append('cover')
        json.dump(done, open(F, 'w'), indent=1); print(c, s, 'ok' if ok else 'STOPPED: ' + t[-300:], flush=True)
        if not ok: sys.exit(1)
