# Fi Sabil: how to fix a word the voice says wrong (general route)

Agreed with moaz, Dec 13 2026. Use this for any new word he flags.

1. **Find a line where it was already right.** If moaz names a video where the word sounded right,
   look up how that line was fed to the voice (`vo/FS-CODE.json` → `spoken`) and copy that exactly.
   Do not invent new spellings first.
2. **Use the retrained voice** (VoiceTut + LoRA rounds r1..r4 trained on moaz's own reading;
   private, see project memory "fisabil-ear2" for where it lives and how to load it). Feed the plain script text.
3. **Check the word's neighbours, not just the word.** A collocation can carry another meaning the
   voice learned: «في المية» = "percent" pulled water-مية to "miyya". Fix by wording («جوه المية»).
4. **Make 3 versions, send ~10 s, let moaz pick.** Versions = plain text / one spelling that moves the
   stress or vowel he names / one rewording. Every take must pass the voice-identity check
   (`eg_voicelock.check`) so the character's voice never changes.
5. **Lock his pick as a rule** in `eg_lexicon.py` (source "moaz"), add the word to `MOAZ_HEARD`, ban the wrong
   form in `BANNED` if it is a spelling (e.g. شردقت), and tell the film thread if a script line changes.
6. **When enough new corrections pile up** (or he sends a new recording), top up the voice training
   with them (about 20 minutes on this machine) so the voice learns them by default.

Words settled this way (Dec 12-13): سايل, سنة, ماما, حرارة (ends in haa), ودانك, واحدة (with alif),
المية (plain; never «في المية» for water), باليه = «بَالِيه» (stress on با, light لِيه), شرقت (no د).
