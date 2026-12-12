# February 2027 extras (staged for daily-ops)

Built by the "Build 6-7s shorts and IZ motivational lane" thread on 2026-12-12. Every clip is final (1080x1920,
about -14 LUFS, captions, sources and first comments in the manifests). Same flow as January (PR 124): copy each
file into the brand's video folder under its code, add the schedule entries from the manifest, post the
`first_comment` (pin it where the platform allows), and verify each post goes live on its day.

| Folder | Lane | Count | Codes | Slot (UTC) | Manifest |
|---|---|---|---|---|---|
| BO/ | ultra-short (6-7 s) | 8 | BO-E22..E29 | 17:00, Tue + Sat, Feb 2 - Feb 27 (no Fridays: BO film teaser) | BO/manifest_february.json |
| IZ/ (IZ-U-*) | ultra-short (sung chorus, 4-7.5 s loop) | 8 | IZ-E31..E38 | 18:15, Thu + Sat, Feb 4 - Feb 27 (no Wednesdays: IZ long-form) | IZ/manifest_february.json |

Platforms for every entry: YouTube, Instagram, Facebook, TikTok, Threads. Not made for kids.

New from February (moaz, Dec 8): a ~1.5 s follow nudge after the payoff, `first_comment` = a question (never a
link), and the clean-audio mix checked by `audio_qa_micro.py` on every final file (`*.audioqa.json`, all pass).

Still to come in this folder: 4 IZ Sunday motivational songs (Feb 7/14/21/28, 22:00Z). What If Lab February
ultras wait for the reworked WL look/voice/music. Fi Sabil February ultras (FS-U09..U16) are voiced on the
Fi Sabil branch and stay unpublished while FS is on hold.

Rebuild: BO = `extras_engines/bo/bo_micro_20..23.py` and `bo_micro_25..28.py` (bo_nb.py + bo_micro_kit.py + bo_draw.py);
IZ = `extras_engines/iz/iz_micro.py IZ/_source/<IZ0NN>` + the episode's `songs_idiomzoo_v2/<slug>.wav` as master.wav.
