#!/bin/sh
# join.sh PIECES_DIR SOUND.wav OUT.mp4 : the pieces of render.js one after the other (no new encoding) + the sound
set -e; cd "$1"; ls p????.mp4 | sed "s/.*/file '&'/" > list.txt; python3 - <<'P'
import re; n=[int(re.findall(r'\d+',l)[0]) for l in open('list.txt')]; assert n==list(range(len(n))), 'a piece is missing: %s' % sorted(set(range(max(n)+1))-set(n))[:20]
P
ffmpeg -v error -y -f concat -safe 0 -i list.txt -i "$2" -map 0:v -map 1:a -c:v copy -bsf:v h264_metadata=sample_aspect_ratio=1/1 -aspect 16:9 -c:a aac -aac_coder fast -aac_pns 0 -aac_is 0 -aac_tns 0 -b:a 256k -ar 48000 -movflags +faststart "$3"; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,nb_frames -of default=nw=1 "$3"
