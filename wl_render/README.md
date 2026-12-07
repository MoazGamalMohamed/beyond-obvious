# What If Lab: free CPU render on GitHub runners

What If Lab only. `.github/workflows/render_wl_cpu.yml` renders episodes with the same code as the
local studio (`engine/`, copied from the What If Lab pipeline), the episode music in `music/` and the
fonts in `fonts/` (Lilita One and Fredoka, SIL Open Font License; colour emoji come from the runner's
`fonts-noto-color-emoji` package).

Per episode, the finished narration goes in `jobs/<EPID>/vox/` (`<spec>_<i>.wav` and
`<spec>_<i>.words.json` from the local Chatterbox step). Commit the jobs to a work branch, then
dispatch the workflow on that branch with `episodes=WL-197,WL-199`. Each job runs
`wl_auto.py render <EPID>` and returns the mp4 and its cover as the artifact `video-<EPID>`.
QA (Whisper check and viral check) and publishing stay in the local pipeline.

Music: Kevin MacLeod (incompetech.com), CC BY 4.0, credited in every description.
