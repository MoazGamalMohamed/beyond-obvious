# FS long films in standard Arabic (codes FS-M###): realistic-cartoon 3D

Blender 4.2 + Cycles on free GitHub runners. `sculpt.py` makes the organic models, `kit.py` is the reusable library
(water, light shafts, submarine, fish, presenter), one scene file per film chapter, `render.py` renders frames,
`finish.py` adds captions / source tags and encodes. The voice comes from `../howpuzzle/vo.py` and must pass `ear.py`.

Presenter: "Snow Rig (CC) Blender Foundation | studio.blender.org", CC-BY. This credit goes in every description.
Downloaded .blend files are always opened with `--disable-autoexec`.
Render: edit `jobs/render.json` and push; frames arrive as artifacts `m-<code>-<first frame>`.
