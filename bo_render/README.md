# Beyond Obvious — daily shorts (Noodle & Pip)

Authored scene files for the BO daily shorts (Feb 1 – Mar 31 2027, BO-069…BO-127).

Each `episodes/bo_ep_0NN.py` is a self-contained episode module (META / SCRIPT / SFX / EQS /
camera / cast / scene painters) driven by the shared BO engine `bo_nb.py` (Noodle & Pip cast,
cairo renderer, Fredoka font, matplotlib-mathtext equations, viral cover banner + follow/TOMORROW
end card). The full engine kit (bo_nb.py, bo_draw.py, bo_eqqa.py, bo_qa.py, pub_meta.json, fonts)
and the Jan templates BO-037…068 live in `studio/samples_newbar/bo_eps/` (project-files).

## Render (in-container)
```
export BO_ROOT=<dir with models/kokoro-v1.0.onnx + voices-v1.0.bin>
export BO_WORK=<writable scratch dir>
python bo_ep_069.py tl                       # timeline (runs TTS)
python bo_ep_069.py frame 1,9,33 f.png       # stills
python bo_ep_069.py after out/BO-069.mp4     # 1080x1920 60fps render
python bo_qa.py BO-069                        # measured gate: dur/LUFS/WER/B2/gaps
python bo_eqqa.py bo_ep_069 qa/eq.png         # equation QA (only if EQS present)
```
Voices: noodle = am_puck, pip = af_heart. Posting: the rendered mp4 goes to `videos/`, a row is
appended to `schedule.json` (FB/IG/TikTok/Threads); the daily-ops routine uploads to YouTube.
