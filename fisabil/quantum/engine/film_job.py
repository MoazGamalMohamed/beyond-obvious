"""film_job.py LNN CLOCK_DIR [JOBS] : hand the drawing of a lecture's film to GitHub's free computers.

CLOCK_DIR holds tl.json, sim.json and cards.json of the lecture. The program makes two builds of the board pages: the full one (BUILD, default
work/eng/film) and one without the pictures and paper cuttings (only their sizes), which goes to the repository as film_build.tar.xz. It then
looks through the film for the pieces of 10 s that show a picture: these are drawn at home, all others by the workflow topology_film, which
starts when film_job.json is pushed. Prints the list for home: TAKE=... node engine/render.js PIECES_DIR
"""
import base64, io, json, os, subprocess, sys, tarfile
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); WORK = os.environ.get('WORK', '/home/user/work/eng')


def sizes(cards):
    """The same table of pictures, with width and height in the place of the picture."""
    out = {}
    for k, c in cards.items():
        im = Image.open(io.BytesIO(base64.b64decode(c['src'].split(',', 1)[1]))); out[k] = {**{a: b for a, b in c.items() if a != 'src'}, 'w': im.width, 'h': im.height}
    return out


def build(lec, clock, out):
    subprocess.run(['sh', HERE + '/b.sh', lec], check=True, env={**os.environ, 'TMPD': clock, 'BUILD': out})


def main(lec, clock, jobs=8):
    full, lean, tmp = f'{WORK}/film_{lec}', f'{WORK}/film_{lec}_lean', f'{WORK}/film_{lec}_clock'
    build(lec, clock, full); os.makedirs(tmp, exist_ok=True)
    for f in ('tl.json', 'sim.json', 'full.json'):
        if os.path.exists(f'{clock}/{f}'): open(f'{tmp}/{f}', 'wb').write(open(f'{clock}/{f}', 'rb').read())
    json.dump(sizes(json.load(open(f'{clock}/cards.json'))), open(f'{tmp}/cards.json', 'w')); build(lec, tmp, lean)
    r = subprocess.run(['node', HERE + '/film_scan.js'], check=True, capture_output=True, text=True, env={**os.environ, 'BUILD': lean}); scan = json.loads(r.stdout)
    with tarfile.open(f'{TOP}/film_build.tar.xz', 'w:xz') as t:
        for f in ('index.html', 'main.js'): t.add(f'{lean}/{f}', f)
    home = scan['locked']; away = [k for k in range(scan['pieces']) if k not in home]
    json.dump({'lecture': lec, 'pieces': scan['pieces'], 'jobs': [','.join(map(str, away[i::jobs])) for i in range(jobs)]}, open(f'{TOP}/film_job.json', 'w'), indent=1)
    print(f"{lec}: {scan['pieces']} pieces, {len(away)} on GitHub in {jobs} jobs, {len(home)} at home; build {os.path.getsize(TOP + '/film_build.tar.xz') / 1e6:.1f} MB")
    print(f"BUILD={full} TAKE={','.join(map(str, home))}")


if __name__ == '__main__': main(sys.argv[1], sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 8)
