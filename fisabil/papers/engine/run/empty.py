import sys,subprocess,numpy as np,glob,os
# stretches of a finished film where the picture has almost nothing on it (2 frames a second)
for E in sys.argv[1:]:
    f=f'/mnt/project-files/studio/fisabil_papers/{E}/{E}_video.mp4'
    if not os.path.exists(f): continue
    b=subprocess.run(['ffmpeg','-v','error','-threads','2','-i',f,'-vf','fps=2,scale=320:180,format=gray','-f','rawvideo','-'],capture_output=True).stdout
    a=np.frombuffer(b,np.uint8).reshape(-1,180,320).astype(float)
    g=(np.abs(np.diff(a,axis=2))[:, :-1]+np.abs(np.diff(a,axis=1))[:,:,:-1]>22).mean((1,2))*100
    low=g<.35; out=[];i=0
    while i<len(low):
        if low[i]:
            j=i
            while j<len(low) and low[j]: j+=1
            if j-i>=4: out.append(f'{i/2:.1f}-{j/2:.1f}')
            i=j
        else: i+=1
    print(E,round(float(np.median(g)),2),' '.join(out),flush=True)
