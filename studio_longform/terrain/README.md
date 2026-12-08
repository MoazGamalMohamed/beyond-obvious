# 3D real-terrain fly-overs

`flyover.py` (Blender 5.3) turns a public-domain elevation grid + orthoimage into a cinematic fly-over.
`fetch_terrain.py <shot>` downloads both for `shots/<shot>.json` (USGS 3DEP + USGS National Map imagery).
Render on GitHub: push `render_terrain.json` -> workflow "Long-form 3D terrain fly-overs" renders the frames
in parallel chunks and publishes `<shot>.mp4` on the public release `lf-3d`. A topic then uses it as a clip:

    CLIPS = {"yell_fly": dict(url=LF3D + "yellowstone_caldera.mp4", credit=fetch_terrain.CREDIT)}

Local test (one frame): `python3 terrain/fetch_terrain.py <shot>` then
`TERRAIN_DIR=build/terrain/<shot> TERRAIN_RES=960x540 TERRAIN_FRAMES=1:1 xvfb-run -a blender -b -noaudio -P terrain/flyover.py`
