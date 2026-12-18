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

## Self-contained kit + GitHub render (Dec 18 2026)
`kit/` now holds the whole engine (bo_nb, bo_draw, bo_qa, bo_eqqa, core, draw, music_wl, speakable,
wer_util, wl_kit mixer, micro_clean_audio, pub_meta.json); `fonts/` holds Fredoka (OFL-1.1). Paths are
kit-relative: `BO_ROOT` = dir holding `models/` (only needed to make NEW narration), `BO_WORK` = scratch.
Per-episode publish metadata for new episodes: `meta/BO-NNN.json` (same keys as pub_meta.json).
```
cd bo_render; export PYTHONPATH=$PWD/kit BO_ROOT=<models parent> BO_WORK=/tmp/bowork
python3 episodes/bo_ep_NNN.py tl                    # timeline + TTS (cached)
python3 episodes/bo_ep_NNN.py frame 1,9,30 f.png    # look at stills
python3 episodes/bo_ep_NNN.py vo vo/BO-NNN          # export the narration wavs -> commit them
```
Then push the episode + `vo/BO-NNN/` (+ `meta/BO-NNN.json`) and dispatch
`.github/workflows/render_bo.yml` with `episodes=BO-NNN,...` (one job per episode, render + bo_qa +
bo_eqqa gate, artifact `bo-video-BO-NNN`). The runner seeds the TTS cache from `vo/` so it renders the
previewed audio exactly and needs no voice model.
