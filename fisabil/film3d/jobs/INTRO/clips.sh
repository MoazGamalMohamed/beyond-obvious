# clips.sh : the moments of the shows used in the survey of the introduction -> /tmp/cut/<name>/%03d.jpg (24 a second).
# S = the Shorts (videos_fisabil/) with the danger films in S/film, F = the 3D films. Afterwards: pair.py (Proton and Electron) and recolouring of pink/violet in w1-w6 p1 p3 q1 q2 b1-b3.
S=/tmp/src; F=/mnt/project-files/samples/fs_films_msa
c(){ # name file start dur vf
 mkdir -p /tmp/cut/$1; [ -s /tmp/cut/$1/000.jpg ] || ffmpeg -v error -y -ss $3 -t $4 -i $2 -vf "$5,fps=24" -q:v 2 -start_number 0 /tmp/cut/$1/%03d.jpg; }
W="crop=1488:837:216:0,scale=1920:1080:flags=lanczos"
J="crop=1466:825:227:190,scale=1920:1080:flags=lanczos"
( c z1 $F/film1_fullHD.mp4 461.0 1.0 "crop=1440:810:0:0,scale=1920:1080:flags=lanczos"; c z2 $F/film2_fullHD.mp4 197.4 1.0 "$W"; c z3 $F/film3_scenes/scene07.mp4 34.4 1.0 "$W"; c z4 $F/film4_scenes/scene03.mp4 25.45 1.0 "$W"; c z5 $F/film4_scenes/scene03.mp4 15.8 1.0 "$W" ) &
( c k1 $S/film/J04.mp4 4.35 1.2 "$J"; c k2 $S/film/J01.mp4 43.9 1.2 "crop=1466:825:452:190,scale=1920:1080:flags=lanczos"; c k3 $S/film/J03.mp4 42.7 1.2 "$J"; c k4 $S/film/J04.mp4 48.9 1.4 "$J"; c k5 $S/film/J03.mp4 87.6 1.2 "$J"
  T="crop=842:1420:119:0,scale=700:-2:flags=lanczos"; c m1 $S/FS-T001.mp4 26.2 2.8 "crop=842:1400:119:40,scale=700:-2"; c m2 $S/FS-T002.mp4 36.8 2.8 "crop=842:1400:119:40,scale=700:-2"; c m3 $S/FS-T002.mp4 33.0 2.8 "crop=842:1400:119:40,scale=700:-2"; c m4 $S/FS-T004.mp4 14.0 2.8 "crop=842:1300:119:0,scale=700:-2" ) &
( V="scale=540:-2:flags=lanczos"; c w1 $S/FS-V001.mp4 0.4 2.6 "$V"; c w2 $S/FS-V002.mp4 11.45 2.6 "$V"; c w3 $S/FS-V012.mp4 0.4 2.6 "$V"; c w4 $S/FS-V015.mp4 16.4 2.6 "$V"; c w5 $S/FS-V005.mp4 11.4 2.6 "$V"; c w6 $S/FS-V006.mp4 11.6 2.6 "$V"
  c l1 $S/FS-L002.mp4 26.0 3.4 "crop=1080:1920:0:0"; c l2 $S/FS-L002.mp4 11.6 3.0 "crop=1080:1920:0:0"; c l3 $S/FS-L002.mp4 5.4 3.0 "crop=1080:1920:0:0" ) &
( c q1 $S/FS-Q001.mp4 29.0 2.4 "null"; c q2 $S/FS-Q003.mp4 5.3 2.6 "null"; c q3 $S/FS-Q003.mp4 17.4 2.4 "null"; c b1 $S/FS-H003.mp4 54.0 2.6 "null"; c b2 $S/FS-H001.mp4 41.6 2.6 "null"; c b3 $S/FS-H001.mp4 63.55 2.6 "null"
  P="scale=540:-2:flags=lanczos"; c p1 $S/FS-B14.mp4 4.2 2.6 "$P"; c p2 $S/FS-A13.mp4 13.0 2.6 "$P"; c p3 $S/FS-B07.mp4 10.4 2.6 "$P"; c p4 $S/FS-A08.mp4 10.2 2.6 "$P" ) & wait

# the frontier line (its demo has 30 pictures a second: every picture is kept, so it plays a little slower and smooth)
D=/mnt/project-files/samples/fs_frontier/runaway_electron_demo.mp4
f(){ mkdir -p /tmp/cut/$1; ffmpeg -v error -y -ss $2 -t $3 -i $D -vf "$4" -fps_mode passthrough -q:v 2 -start_number 0 /tmp/cut/$1/%03d.jpg; }
f f1 5.05 1.3 "crop=1600:900:90:0,scale=1920:1080:flags=lanczos"; f f2 66.75 1.5 "crop=1600:900:150:0,scale=1920:1080:flags=lanczos"; f f3 51.2 2.3 null

# the courses: glimpses of the lectures themselves (AI lecture 1, topology lecture 3), and two computed pictures (course_art.py)
AI=/mnt/project-files/studio/ai_course/L01/L01_video.mp4 TO=/mnt/project-files/studio/topology_course/L03/L03_video.mp4; HERE=/home/user/beyond-obvious/fisabil/film3d/jobs/INTRO
mkdir -p /tmp/cut/cell /tmp/cut/ball
ffmpeg -v error -y -ss 163.5 -t 6 -i $AI -vf "fps=24,crop=930:984:38:90" -q:v 2 -start_number 0 /tmp/cut/cell/%03d.jpg
ffmpeg -v error -y -ss 270.6 -t 6 -i $TO -vf "fps=24,crop=916:1000:220:80" -q:v 2 -start_number 0 /tmp/cut/ball/%03d.jpg && python3 $HERE/recolor_ball.py /tmp/cut/ball
/tmp/lab/v/bin/python $HERE/course_art.py atom /tmp/cut/atom; /tmp/lab/v/bin/python $HERE/course_art.py qubit /tmp/cut/qubit
