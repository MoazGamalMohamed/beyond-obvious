#!/bin/bash
# voice_gate.sh EPISODE.json WORK [tries]: voice, run the two-listener check, re-voice only the lines that fail,
# keep every take that passed; stops when the whole episode is clean (exit 0) or after N tries (exit 1)
set -u
EP=$1; W=$2; N=${3:-8}
HERE=$(cd "$(dirname "$0")" && pwd)
python3 -c "import sys; sys.path.insert(0, \"$HERE/..\"); import fs_rules; fs_rules.assert_binding(); assert fs_rules.LANGUAGE_BY_PREFIX[\"H\"] == \"msa\"" || exit 4
HERE=$(dirname "$0")
python3 "$HERE/script_lint.py" "$EP" || exit 3      # known errors (RULES.md) never reach the voice
python3 "$HERE/vo.py" "$EP" "$W" --reuse > /dev/null || exit 2
for t in $(seq 1 "$N"); do
  out=$(python3 "$HERE/ear.py" "$W" 2>/dev/null)      # one listener pass per try (the result is reused below)
  bad=$(echo "$out" | awk '/^line .. XX/{print $2+0}' | paste -sd, -)
  if [ -z "$bad" ]; then echo "CLEAN after $t check(s)"; echo "$out" | tail -1; exit 0; fi
  echo "try $t: re-voicing lines $bad"
  python3 "$HERE/vo.py" "$EP" "$W" --reuse --redo "$bad" > /dev/null || exit 2
done
python3 "$HERE/ear.py" "$W" 2>/dev/null | grep -E "^line .. XX|BOTH|RESULT"; exit 1
