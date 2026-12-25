"""splice.py RN FILM.mp4 OUT.mp4 SOUND.wav : new pictures of some scenes (frRN) into a finished film. Only the stretches between two key frames that hold them are encoded again."""
import sys,subprocess,glob,os,shutil,bisect
rn,film,out,snd=sys.argv[1:];F=f'/tmp/w/fr{rn}';W=f'/tmp/w/out/sp{rn}';shutil.rmtree(W,ignore_errors=True);os.makedirs(W);run=lambda *c:subprocess.run(c,check=True,capture_output=True,text=True).stdout
n=int(run('ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames','-of','csv=p=0',film).strip().strip(','));new={int(p[-9:-4]) for p in glob.glob(F+'/*.jpg')};new={i for i in new if i<n}
kf=sorted({round(float(l.strip().strip(','))*30) for l in run('ffprobe','-v','error','-select_streams','v','-skip_frame','nokey','-show_entries','frame=pts_time','-of','csv=p=0',film).split()});ends=kf[1:]+[n]
bad=[any(i in new for i in range(a,b)) for a,b in zip(kf,ends)];seg=[]
for (a,b),q in zip(zip(kf,ends),bad):
    if seg and seg[-1][2]==q: seg[-1][1]=b
    else: seg.append([a,b,q])
L=[]
for j,(a,b,q) in enumerate(seg):
    o=f'{W}/s{j:02d}.mp4';L.append(o)
    if not q:
        run('ffmpeg','-v','error','-y','-ss',f'{(a+.25)/30:.5f}','-i',film,'-frames:v',str(b-a),'-map','0:v','-c','copy','-avoid_negative_ts','make_zero',o)
    else:
        d=f'{W}/d{j}';os.makedirs(d);run('ffmpeg','-v','error','-ss',f'{(a-.4)/30 if a else 0:.5f}','-i',film,'-frames:v',str(b-a),'-vf','scale=in_color_matrix=bt709:in_range=tv:out_color_matrix=bt601:out_range=full,format=yuvj444p','-q:v','1','-start_number','0',d+'/%05d.jpg')
        assert len(os.listdir(d))==b-a,(a,b,len(os.listdir(d)))
        for i in range(a,b):
            if i in new: shutil.copy(f'{F}/{i:05d}.jpg',f'{d}/{i-a:05d}.jpg')
        run('ffmpeg','-v','error','-y','-framerate','30','-i',d+'/%05d.jpg','-vf','scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','17','-maxrate','14M','-bufsize','28M','-profile:v','high','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-g','60','-video_track_timescale','15360',o);shutil.rmtree(d)
    c=int(run('ffprobe','-v','error','-select_streams','v','-count_packets','-show_entries','stream=nb_read_packets','-of','csv=p=0',o).strip().strip(','));assert c==b-a,(o,c,b-a)
open(W+'/l.txt','w').write(''.join(f'file {p}\n' for p in L));run('ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/l.txt','-i',snd,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',out)
print('stretches',[(a,b) for a,b,q in seg if q],'frames',n,'->',run('ffprobe','-v','error','-select_streams','v','-show_entries','stream=nb_frames,duration','-of','csv=p=0',out).strip())
