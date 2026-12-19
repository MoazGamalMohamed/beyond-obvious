# فى سبيل العلم (Fi Sabil) — episode build

> **Read [FS_RULES.md](FS_RULES.md) first — it is the binding rule book for every FS lane** (voices, language, pronunciation, music, visuals, facts, publishing, process). Every production path loads it via `fs_rules.py`.

Egyptian-Arabic science shorts. One file per episode in `eps/` (script + storyboard), everything else is shared:

| file | role |
|---|---|
| `eps/FS_<set><nn>.py` | episode: lines (E = Electron, P = Proton), title, caption, pinned comment, BEATS storyboard |
| `fs_auto.py` | data-driven storyboards: one beat per line, props = Noto animated emoji (CC BY 4.0) |
| `eg_lexicon.py` | verified Egyptian vocalization of every spoken word (moaz > CALIMA-EGY > reviewed author entry) |
| `fisabil_vo.py`, `fisabil_tts.py`, `eg_vowels.py`, `phonemes.py` | voice takes + word-by-word vowel gate (wav2vec2 phonemes + Whisper) |
| `fs_words.py`, `fs_prosody.py` | word timing, pause tightening, livelier pitch; re-checks the audio that ships |
| `fs_story.py`, `fs_cartoon.py`, `fs_shots.py` | 1080x1920 cartoon render, captions, SFX, ducked music, -14 LUFS |
| `fs_make.py` | one command per episode: `python -I fs_make.py FS-A02 [check|fix|render]` |

Build on GitHub: edit `build.json` (episode list, mode) and push to a `claude/*` branch; the
`fisabil_build.yml` workflow builds every episode in parallel and commits `out/<code>/` (mp4, cover.png,
publish.json, qa_sheet.png) and `vo/` back to the branch. Nothing renders unless every line passes the
pronunciation gate. Music: Kevin MacLeod (incompetech.com), CC BY 4.0, credited in every description.
