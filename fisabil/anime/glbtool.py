import struct,json,sys,os
def load(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); bs=20+n+8; return j,b[bs:]
if __name__=='__main__':
    j,B=load(sys.argv[1]); o=sys.argv[2]; os.makedirs(o,exist_ok=True)
    for i,im in enumerate(j['images']):
        v=j['bufferViews'][im['bufferView']]; d=B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']]
        open(f"{o}/{i:02d}_{im.get('name','x')}.png".replace('/','_'),'wb').write(d)
    print([ (i,im.get('name'),j['bufferViews'][im['bufferView']]['byteLength']//1000) for i,im in enumerate(j['images'])])
    mt=j['extensions']['VRM']['materialProperties']
    for m in mt: print(m['name'],m['shader'],m['textureProperties'].get('_MainTex'),m['textureProperties'].get('_ShadeTexture'),[round(x,2) for x in m['vectorProperties'].get('_Color',[])],m.get('renderQueue'))
    for m in j['meshes']: print('mesh',m['name'],len(m['primitives']),[p['material'] for p in m['primitives']],[t for t in m.get('extras',{}).get('targetNames',[])][:3], len(m['primitives'][0].get('targets',[])))
