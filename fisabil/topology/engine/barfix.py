"""barfix.py NAME PIECES_JSON BUILD OLD_FOLDER WORK_DIR : draws some 10 s pieces of a finished film again and puts them into the film and its 720p copy; everything else, the sound included, is copied unchanged.
PIECES_JSON comes from bars.js. Checks: the number of frames, the sound's checksum, and how alike each new piece is to the old one."""
import json, os, re, subprocess, sys, bisect
name, pj, build, old, work = sys.argv[1:]; HERE = os.path.dirname(os.path.abspath(__file__)); K = json.load(open(pj))['pieces']; os.makedirs(work, exist_ok=True)
run = lambda *a, **k: subprocess.run([str(x) for x in a], check=True, capture_output=True, text=True, **k).stdout
def keys(f): return [i for i, l in enumerate(run('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'packet=pts_time,flags', '-of', 'csv=p=0', f).split()) if ',K' in l]
def count(f): return int(run('ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=nb_frames', '-of', 'csv=p=0', f).strip().strip(','))
def sound(f): return run('ffmpeg', '-v', 'error', '-i', f, '-map', '0:a', '-c', 'copy', '-f', 'streamhash', '-hash', 'md5', '-').strip()
def cut(f, at, d):
    """the video of f cut without encoding at the frames `at` (all are key frames)"""
    os.makedirs(d, exist_ok=True); run('ffmpeg', '-v', 'error', '-y', '-i', f, '-an', '-map', '0:v', '-c:v', 'copy', '-f', 'segment', '-segment_frames', ','.join(map(str, at)), '-reset_timestamps', '1', '-video_track_timescale', '15360', d + '/s%04d.mp4')
    s = sorted(d + '/' + x for x in os.listdir(d) if re.fullmatch(r's\d{4}\.mp4', x)); assert len(s) == len(at) + 1, (len(s), len(at)); return s
def join(parts, snd, out):
    open(work + '/list', 'w').write(''.join(f"file '{p}'\n" for p in parts)); run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', work + '/list', '-i', snd, '-map', '0:v', '-map', '1:a', '-c', 'copy', '-aspect', '16:9', '-movflags', '+faststart', out)
def ranges(ks, total, seg=300):
    """neighbouring pieces together, as frame ranges [a, b)"""
    out = []
    for k in ks:
        a, b = k * seg, min(total, k * seg + seg)
        if out and out[-1][1] == a: out[-1][1] = b
        else: out.append([a, b])
    return out
def splice(f, R, new, d, out):
    n = count(f); at = sorted({x for r in R for x in r if 0 < x < n}); s = cut(f, at, d); edge = [0] + at; parts = []
    for p, a in zip(s, edge): i = next((i for i, r in enumerate(R) if r[0] == a), None); parts.append(p if i is None else new[i]); assert i is None or count(new[i]) == count(p), (new[i], count(new[i]), count(p))
    join(parts, f, out); assert count(out) == n, (count(out), n); assert sound(out) == sound(f)
big, small = f'{old}/{name}_video.mp4', f'{old}/{name}_720p.mp4'; P = work + '/p'
env = {**os.environ, 'BUILD': build, 'TAKE': ','.join(map(str, K))}; w = [subprocess.Popen(['node', HERE + '/render.js', P, '1'], env=env, stdout=open(f'{work}/r{i}.log', 'w'), stderr=subprocess.STDOUT) for i in range(int(os.environ.get('WORKERS', 2)))]; [x.wait() for x in w]
n = count(big); R = ranges(K, n); kf = keys(big); assert all(x in kf or x == n for r in R for x in r), 'a piece does not begin with a key frame'; new = []
for i, (a, b) in enumerate(R):
    f = f'{work}/n{i}.mp4'; open(work + '/list', 'w').write(''.join(f"file '{os.path.abspath(P)}/p{k:04d}.mp4'\n" for k in range(a // 300, (b + 299) // 300))); run('ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', work + '/list', '-c', 'copy', f); new.append(f)
splice(big, R, new, work + '/big', f'{work}/{name}_video.mp4')
for k in K:
    t = ['-ss', k * 10, '-t', 10]; r = subprocess.run([str(x) for x in ['ffmpeg', *t, '-i', big, *t, '-i', f'{work}/{name}_video.mp4', '-lavfi', '[0:v]fps=2,scale=960:-2[a];[1:v]fps=2,scale=960:-2[b];[a][b]ssim', '-an', '-f', 'null', '-']], capture_output=True, text=True).stderr; print(name, 'piece', k, 'like the old one', re.findall(r'All:([\d.]+)', r)[-1])
kf = keys(small); S = []
for a, b in R:                                                             # the same seconds of the 720p copy, widened to its own key frames
    a = kf[bisect.bisect_right(kf, a) - 1]; j = bisect.bisect_left(kf, b); b = kf[j] if j < len(kf) else n
    if S and a <= S[-1][1]: S[-1][1] = max(b, S[-1][1])
    else: S.append([a, b])
new = []
for i, (a, b) in enumerate(S):
    f = f'{work}/m{i}.mp4'; run('ffmpeg', '-v', 'error', '-y', '-ss', max(0, a / 30 - .001), '-i', f'{work}/{name}_video.mp4', '-an', '-frames:v', b - a, '-vf', 'scale=1280:720:flags=lanczos', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '8M', '-bufsize', '10M', '-g', '150', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', '-video_track_timescale', '15360', '-threads', '3', f); new.append(f)
splice(small, S, new, work + '/small', f'{work}/{name}_720p.mp4'); print(name, 'finished', n, 'frames, ranges', R, S)
