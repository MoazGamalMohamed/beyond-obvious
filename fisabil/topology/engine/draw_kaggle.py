"""draw_kaggle.py : draws the pieces of one film (film_build.tar.xz of one commit) in a free Kaggle session without a graphics card.
Started by voice/kaggle/job.py {"start": [{"name": "film11", "draw": true, "lecture": "L11", "take": "0,1,2"}]}; the pieces p0000.mp4 ... come back with {"fetch": ["film11"]}. It uses the same browser and the same settings as the workflow topology_film."""
import json, os, subprocess, time

J = json.loads(r'''__JOB__'''); T0 = time.time(); W, OUT = '/tmp/w', '/kaggle/working'; R = f"https://raw.githubusercontent.com/{J['repo']}/{J['sha']}/fisabil/topology"; os.makedirs(W + '/build', exist_ok=True)


def say(*a): s = f'[{(time.time() - T0) / 60:5.1f} min] ' + ' '.join(str(x) for x in a); print(s, flush=True); open(OUT + '/log.txt', 'a').write(s + '\n')


def sh(c):
    r = subprocess.run(c, shell=True, capture_output=True, text=True); say('$', c[:160], '->', r.returncode, (r.stdout + r.stderr).strip()[-300:] if r.returncode else ''); return r.returncode


sh('nproc; free -g | head -2; ffmpeg -version | head -1; python3 --version')
sh(f'cd {W} && for f in film_build.tar.xz engine/render.js; do curl -sfLO {R}/$f || exit 1; done; tar -xJf film_build.tar.xz -C build')
sh(f'cd {W} && curl -sfL https://nodejs.org/dist/v22.12.0/node-v22.12.0-linux-x64.tar.xz | tar -xJ && ln -sfn {W}/node-v22.12.0-linux-x64/bin/* /usr/local/bin/ && node --version')
sh(f'cd {W} && npm init -y > /dev/null && npm install --silent playwright@1.63.0 && npx playwright install --with-deps chromium-headless-shell')
if sh('ffmpeg -v error -f lavfi -i color=c=black:s=64x64:d=.1 -c:v libx264 -f null -'): sh('apt-get update -qq && apt-get install -y -qq ffmpeg')
take = J['take'].split(','); say(J['lecture'], len(take), 'pieces')
env = {**os.environ, 'NODE_PATH': W + '/node_modules', 'BUILD': W + '/build', 'TAKE': ','.join(take)}
for again in range(3):
    subprocess.run(f'rm -rf {OUT}/p/lock', shell=True); P = [subprocess.Popen(f'node {W}/render.js {OUT}/p > {W}/w{k}.log 2>&1', shell=True, env=env) for k in range(os.cpu_count() or 4)]; [p.wait() for p in P]
    have = [k for k in take if os.path.exists(f'{OUT}/p/p{int(k):04d}.mp4')]; say(len(have), 'of', len(take), 'pieces'); subprocess.run(f'tail -qn 2 {W}/w*.log >> {OUT}/log.txt', shell=True)
    if len(have) == len(take): break
sh(f'cd {OUT} && rm -rf p/lock p/fr && tar cf {J["lecture"]}.tar -C p . && rm -rf p'); say('end')
