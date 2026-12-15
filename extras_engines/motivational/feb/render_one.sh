#!/bin/bash
# usage: render_one.sh IZ908 IZ-MOT08_look-how-far
cd /mnt/project-files/studio/micro_tests; export IZ_RENDER_KIT=${IZ_RENDER_KIT:-/home/user/beyond-obvious/iz_render/kit}
d=motivational/$1
nice -n 2 python3 iz_motivational_photo.py $d/film.json $d/song.m4a $d/words.json /home/user/mot/feb/$2_hq.mp4 2>&1 | tail -2
# CRF 21 delivery copy (same as December)
ffmpeg -v error -y -i /home/user/mot/feb/$2_hq.mp4 -c:v libx264 -preset slow -crf 21 -pix_fmt yuv420p -c:a copy -movflags +faststart /home/user/mot/feb/$2.mp4
ls -la /home/user/mot/feb/$2.mp4
echo RENDERDONE $1
