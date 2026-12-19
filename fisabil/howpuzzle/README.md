# FS line 6 — «كيف تبني» / «لغز» (standard Arabic, alternate days)

Free stack only: Blender 4.2 LTS (Workbench, CPU), numpy/Pillow post, Microsoft Edge neural voice (edge-tts),
synthesized sound effects, Kevin MacLeod music (CC BY). Vertical 1080x1920, 30 fps.

| file | job |
|---|---|
| `episodes/FS-*.json` | narration lines (vowelled), voice, rate, music, scene file |
| `vo.py` | voice every line, trim pauses, word timings -> `WORK/vo.wav` + `WORK/timeline.json` |
| `ep_h001.py`, `ep_q001.py` | the episode: shots (3D build + animation), screen graphics, sound cues |
| `kit3d.py` | Blender side: palette, primitives, camera, characters (Bean, Camel) |
| `render3d.py` | Blender entry: renders colour + depth + camera json per frame |
| `post.py` | sky, see-through water, ink outlines, captions, overlays, zoom punch -> mp4 |
| `sfx.py`, `mix.py` | sound effects; music bed ducked under the voice, whoosh per cut, -14 LUFS |
| `render_ep.py` | one command: chunks of frames -> segments -> final mp4 with sound |
| `sheet.py` | contact sheet of stills for checking framing |

```
export SSL_CERT_FILE=/root/.ccr/ca-bundle.crt          # edge-tts behind the proxy
python3 vo.py episodes/FS-H001.json /tmp/hp/H001
python3 render_ep.py episodes/FS-H001.json /tmp/hp/H001 /tmp/hp/FS-H001.mp4
# quick framing check: one still per shot at half size
/opt/blender/blender -b -noaudio -P render3d.py -- ep_h001.py /tmp/hp/H001/timeline.json /tmp/st --sample 1 --res 540x960
python3 sheet.py ep_h001.py /tmp/hp/H001/timeline.json /tmp/st /tmp/sheet.jpg 6
```

Credits for the video description: see `CREDITS.md`.
