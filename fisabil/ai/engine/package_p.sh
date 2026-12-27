#!/bin/sh
# package_p.sh PNN FOLDER : the files of a problem video's web page: the programs that check every answer (zip) and page.json
set -e; P=$1; D=$2; H=$(cd "$(dirname "$0")/.." && pwd); W=$(mktemp -d); mkdir "$W/${P}_code"; cp "$H/$P"/*.py "$W/${P}_code/"
(cd "$W" && zip -qr -9 code.zip "${P}_code"); cp "$W/code.zip" "$D/${P}_code.zip"; python3 "$H/engine/webpage.py" "$P" "$D" > "$W/log"; head -1 "$W/log"; rm -r "$W"
