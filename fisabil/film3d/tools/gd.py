"""gd.py FOLDER_ID DEST [pattern]: fetch every new file of a link-shared Drive folder."""
import re,sys,os,subprocess
fid,dst=sys.argv[1:3];pat=sys.argv[3] if len(sys.argv)>3 else '.'
os.makedirs(dst,exist_ok=True)
h=subprocess.run(['curl','-sL','https://drive.google.com/embeddedfolderview?id='+fid],capture_output=True,text=True).stdout
for i,n in re.findall(r'id="entry-([\w-]+)".*?flip-entry-title">([^<]+)<',h,re.S):
    p=f'{dst}/{os.path.basename(n)}'
    if not re.search(pat,n) or n.endswith('.part') or os.path.exists(p): continue
    r=subprocess.run(['curl','-sSfL',f'https://drive.usercontent.google.com/download?id={i}&export=download&confirm=t','-o',p+'.dl'])
    if r.returncode==0 and subprocess.run(['tar','-tf',p+'.dl'],capture_output=True).returncode==0: os.replace(p+'.dl',p);print('got',n,os.path.getsize(p))
    else: print('fail',n)
