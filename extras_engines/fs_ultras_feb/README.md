# Fi Sabil ultra-shorts, February 2027 (FS-U09..U16)

Scripts only: voicing, the pronunciation gate and the render run on the Fi Sabil branch
(claude/project-thread-xrdc6n, fisabil_build.yml), which is the only branch that builds FS.
Copy these files to `fisabil/eps/` there, then voice with mode `sound` (no render) and render once verified.
FS stays ON HOLD: nothing publishes until the FS voice verifies clean (moaz, Dec 7 / Dec 12).

Every word is one moaz read aloud: `native_ref.uncovered_strict` is empty for every line, and
`fs_make check` passes for all 8 (Dec 12, run locally with the audio libraries stubbed). Most lines are
taken from his film reading (F02 sleep, F03 myths), five of them word for word, so the gate has his own
reading of the exact line. Slip-prone words were reworded where the meaning allowed (بتتحرك, مستحيل, إحنا, المية).

| Code | Slot (15:00Z) | Topic | Lines (E = Electron, P = Proton) |
|---|---|---|---|
| FS-U09 | Mon Feb 1 | octopus blood is blue (copper) | P new, E exact (F0303:10) |
| FS-U10 | Thu Feb 4 | goldfish remember for months | E from F0301:0, P exact (F0301:1) |
| FS-U11 | Mon Feb 8 | bulls don't see red, they charge movement | E/P new from F0302 words |
| FS-U12 | Thu Feb 11 | camel hump is fat, not water | E exact (F0305:0), P exact (F0305:1) |
| FS-U13 | Mon Feb 15 | the Great Wall can't be seen from the Moon | E/P from F0306 words |
| FS-U14 | Thu Feb 18 | the 10% brain myth | E/P new (number on screen only) |
| FS-U15 | Mon Feb 22 | smell doesn't wake you, sound does | E from F0203:8, P exact (F0203:9) |
| FS-U16 | Thu Feb 25 | the tongue map is wrong | E exact (F0304:0), P new |

Release: extend `fs_schedule.ULTRA_DAY` with U09..U16 on the slots above, same as U01..U08.
These re-use facts from the January films as short hooks a few days after each film; the captions carry
the extra detail. On-screen nudge «معلومة غريبة كل يوم» (fs_cartoon ULTRA), PIN = a question.
