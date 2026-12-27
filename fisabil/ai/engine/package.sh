#!/bin/sh
# package.sh LNN FOLDER WORK FONTS : the files of one lecture's web page: runs run_all.py into WORK, then puts into FOLDER the notes (PDF), the code package and a 720p copy, and writes page.json
set -e; L=$1; D=$2; W=$3; F=$4; H=$(cd "$(dirname "$0")/.." && pwd); PY=${PY:-python3}; rm -rf "$W"; mkdir -p "$W/zip/${L}_code/notes/fonts" "$W/zip/${L}_code/figures"; P=$W/zip/${L}_code
cp -r "$H/$L/." "$P/"; (cd "$P" && rm -rf scenes script.txt en.txt publish.txt page.txt sound.json plan.md cards.py; find . -name __pycache__ -prune -exec rm -rf {} +); mv "$P/CODE_README.md" "$P/README.md"
[ -L "$P/data" ] && rm "$P/data"; cp $F/Amiri-Regular.ttf $F/Amiri-Bold.ttf $F/Amiri-Italic.ttf $F/OFL.txt "$P/notes/fonts/"
(cd "$W" && $PY "$P/run_all.py" "$W/out" $5 > "$W/run.log" 2>&1) || { tail -5 "$W/run.log"; exit 1; }; find "$P" -name __pycache__ -prune -exec rm -rf {} +
if [ ! -d "$P/results" ]; then mkdir "$P/results"; find "$W/out" -maxdepth 1 \( -name "*.json" -o -name "*.npz" \) ! -name sim.json -size -20M -exec cp {} "$P/results/" \;; fi
rm -f "$P"/data/*.npz; for f in $(grep -o '\\fig{[^}]*}{[^}]*}' "$P/notes/notes.tex" | sed 's/.*{\([^}]*\)}$/\1/; s/\.pdf$//'); do cp "$W/out/$f.pdf" "$P/figures/"; [ -f "$W/out/$f.png" ] && cp "$W/out/$f.png" "$P/figures/" || true; done
cp "$W/out/notes.pdf" "$D/${L}_notes.pdf"; (cd "$W/zip" && zip -qr -9 ../code.zip ${L}_code); cp "$W/code.zip" "$D/${L}_code.zip"; unzip -l "$D/${L}_code.zip" | tail -1
[ -f "$D/${L}_720p.mp4" ] || ffmpeg -v error -y -i "$D/${L}_video.mp4" -vf scale=1280:720:flags=lanczos -c:v libx264 -preset medium -crf 25 -c:a copy -movflags +faststart "$D/${L}_720p.mp4"
$PY "$H/engine/webpage.py" $L "$D" > "$W/page.log"; head -1 "$W/page.log"
