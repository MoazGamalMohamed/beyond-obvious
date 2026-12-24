import sys,glob,os,subprocess,re
src,dst=sys.argv[1:3];os.makedirs(dst,exist_ok=True)
F="highpass=f=70,equalizer=f=170:t=q:w=0.9:g=-4,equalizer=f=2200:t=q:w=0.8:g=2.5,acompressor=threshold=-22dB:ratio=2.2:attack=12:release=160:makeup=3"
for p in sorted(glob.glob(src+'/line_*.wav')):
    o=f'{dst}/{os.path.basename(p)}'
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',p,'-af',F+',ebur128=framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr
    I=float(re.findall(r'I:\s+(-[\d.]+)',r)[-1])
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-af',f'{F},volume={-14.5-I}dB,alimiter=limit=0.84:level=false:attack=3:release=60','-ar','48000','-ac','1',o],check=True)
    r=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',o,'-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True).stderr
    print(os.path.basename(p),I,re.findall(r'I:\s+(-[\d.]+)',r)[-1],re.findall(r'Peak:\s+(-?[\d.]+)',r)[-1])
