#!/bin/sh
# listen.sh LINES.json TAKES OUT : two listeners (gop2.py) and the check for stray speech (leak.py) hear every take TAKES/NNN_k.wav whose line has Arabic letters;
# pick.py writes OUT/best.json = {line: [file, mark, reasons]} and prints the marks, worst first (0 = nothing found, above 2 = record again or listen yourself).
# PY = python with torch, transformers, librosa, soundfile. Two processes with two threads each: 500 takes in about 20 minutes on 4 cores.
D=$(cd "$(dirname "$0")" && pwd); LINES=$(realpath "$1"); V=$(realpath "$2"); mkdir -p "$3"; O=$(realpath "$3"); P=${PY:-python3}; TH=2; HOWPUZZLE=$D; PYTHONPATH=$D; export LINES TH HOWPUZZLE PYTHONPATH
F=$($P -c "
import json, glob, os, re, sys
J = {l[0]: l[2] for l in json.load(open(sys.argv[1]))['lines']}
for f in sorted(glob.glob(sys.argv[2] + '/*_*.wav')):
    i = int(os.path.basename(f).split('_')[0])
    if re.search('[\u0621-\u064a]', J.get(i, '')): print('%s:%d' % (f, i))" "$LINES" "$V")
A=$(echo "$F" | awk 'NR%2'); B=$(echo "$F" | awk 'NR%2==0')
$P "$D/gop2.py" "$O/gop_a.json" $A > "$O/gop_a.log" 2>&1 & $P "$D/gop2.py" "$O/gop_b.json" $B > "$O/gop_b.log" 2>&1; wait
$P "$D/leak.py" "$O/leak_a.json" $A > "$O/leak_a.log" 2>&1 & $P "$D/leak.py" "$O/leak_b.json" $B > "$O/leak_b.log" 2>&1; wait
$P "$D/pick.py" "$V" "$LINES" "$O/leak_a.json,$O/leak_b.json" "$O/gop_a.json,$O/gop_b.json" "$O/gop_a.log,$O/gop_b.log" "$O/best.json" | tee "$O/pick.txt"
