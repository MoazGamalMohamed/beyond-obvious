# moaz's pronunciation rulings (all FS scripts inherit these)

> The complete, binding rule book is **[FS_RULES.md](FS_RULES.md)** (voices, language, pronunciation, music, visuals, facts, publishing, process). This file is the per-word ruling table it points to.


Every ruling lives in code, so no script needs it repeated. Where each one is enforced:
LEX = `eg_lexicon.py` (word -> spoken form, source "moaz"), CTX = `fisabil_tts.ctx_spell` (context rule),
GATE = `fs_gate_voice.py` listener check (a take that breaks it is rejected), QREQ = `eg_vowels.QREQ` (real /q/).

| Word | Ruling | Where |
|---|---|---|
| قدام, ساقعة/الساقعة, قصاده | ق light, like a hamza | LEX + ALTS hamza, GATE (q heard = reject) |
| قنبلتين, قنبلة, قنابل | heavy ق (real q) | QREQ |
| مركب/المركب | kasra on ك; م light (not heavy) | LEX, GATE |
| يطلّعوا (bring up) | fatha on ط, shadda on ل | written يِطَلَّعُوا; GATE |
| ماتفوتش/متفوتش | shadda on و | LEX, GATE |
| هاريسون | short damma, no long u | LEX هَارِيسُن, GATE |
| سنة + year | sanat: fatha on ن, taa heard | eg_context.as_construct, GATE |
| متر | sukun on ت (mitr) | LEX, GATE |
| ولا (nor) | no shadda: wala | CTX (question "or" keeps walla), GATE |
| تلات + noun | talat (تلت أيام) | CTX |
| شوية + noun | shuwayyit (taa heard); شوية شوية stays | CTX |
| لقى, لقوا | li'i, li'yu (not لاقى/لاقوا) | LEX (scripts use لقى/لقوا) |
| مد | fatha on م (madd) | LEX, GATE |
| اضّرب (was hit) | shadda on ض | written اِضَّرَب; GATE |
| بيخلص | no shadda on ل, fatha | LEX, GATE |
| نيجيريا | nai-, ج = G (English style) | LEX نَايْجِيرْيَا |
| وتلاتاشر | spelled with alif | script spelling + LEX |
| earlier (Dec 7-15) | سنة+number taa, خلص no shadda, فيه kasra, نص not وسط, بُكرة, مية heavy meem, counts of people = راكب/شخص, no «في المية», «يا لهوي»/«كاوتش»/«شردقت» banned | LEX / BANNED / gate |

Pace: moaz Dec 16 "letters were skimmed" -> rushed takes (gate "rushed") are re-voiced with FS_SPEED=0.9.
Reference: moaz's own reading (Dec 16 recording, 743 lines) is the per-word yardstick (FS_SSL_REF=1).

## Dec 16 22:30Z
- T002 line 8 word is «فيها» (not «فيه»), clearly heard. Root cause of "not clear": fs_prosody.tighten treated the soft
  ه + final vowel as silence (threshold 6 % of peak) and cut it. Now only true silence (2 %) is shortened, 25 ms fades.
  Applies to every future take.
- T003-T007: 143 new words added to LEX (Egyptian forms checked against his reading). ق kept as q (QREQ): والقنبلة,
  للقنبلتين, الإنقاذ, أنقذت, أنقذ. q allowed (QFREE, as he read them): القصة, الإرهاق, عملاق, القرن.
- Numbers: «مية» meaning hundred is written «مِيَّة» in scripts (T006 L6) so it is never read as water.
