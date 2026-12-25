import tensorstore as ts,numpy as np,sys,time
def op(p): return ts.open({'driver':'neuroglancer_precomputed','kvstore':'https://storage.googleapis.com/flyem-male-cns/'+p+'/','scale_index':int(sys.argv[1])},read=True).result()
x,y,z,w,h,d,st=map(int,sys.argv[2:9]);t=time.time()
e=op('em/em-clahe-jpeg');print(e.shape)
E=e[x:x+w,y:y+h,z:z+d:st,0].read().result();print(E.shape,E.mean(),time.time()-t)
s=op('v1.0/segmentation');S=s[x:x+w,y:y+h,z:z+d:st,0].read().result();u,inv,c=np.unique(S,return_inverse=True,return_counts=True);print(len(u),time.time()-t)
o=np.argsort(-c);print([(int(u[i]),round(c[i]/S.size*100,2)) for i in o[:14]])
np.savez(sys.argv[9],E=np.asarray(E),S=inv.reshape(S.shape).astype(np.uint16),u=u,c=c)
