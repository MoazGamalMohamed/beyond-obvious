"""Arabic words -> clean outlines (shaped with HarfBuzz, overlaps joined), and the wall «مستحيل» cut into Voronoi stones."""
import json,io,numpy as np,uharfbuzz as hb,pathops
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon,MultiPolygon,Point,box
from shapely.ops import unary_union
from shapely import affinity
from scipy.spatial import Voronoi
FT={}
def font(p,wght=None):
    if (p,wght) in FT: return FT[p,wght]
    f=TTFont('/tmp/w/r/fonts/'+p)
    if wght: f=instantiateVariableFont(f,{a.axisTag:(wght if a.axisTag=='wght' else 0) for a in f['fvar'].axes})
    b=io.BytesIO(); f.save(b); FT[p,wght]=(f,b.getvalue()); return FT[p,wght]
def word(s,p,wght=None):
    f,b=font(p,wght); face=hb.Face(b); hf=hb.Font(face); u=hb.Buffer(); u.add_str(s); u.guess_segment_properties(); hb.shape(hf,u,{}); gs=f.getGlyphSet(); names=f.getGlyphOrder(); x=0; polys=[]
    for g,q in zip(u.glyph_infos,u.glyph_positions):
        path=pathops.Path(); gs[names[g.codepoint]].draw(path.getPen(glyphSet=gs)); path.simplify(fix_winding=True)
        cs=[];cur=None
        for v,a in path.segments:
            if v=='moveTo': cur=[a[0]]
            elif v=='lineTo': cur.append(a[0])
            elif v=='qCurveTo':
                pts=[cur[-1]]+list(a)
                for i in range(1,len(pts)-1):
                    p0=cur[-1];c=pts[i];e=pts[-1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2)
                    for k in range(1,9): t=k/8; cur.append(((1-t)**2*p0[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*p0[1]+2*t*(1-t)*c[1]+t*t*e[1]))
            elif v=='curveTo':
                p0=cur[-1];c1,c2,e=a
                for k in range(1,13): t=k/12; cur.append(tuple((1-t)**3*p0[j]+3*t*(1-t)**2*c1[j]+3*t*t*(1-t)*c2[j]+t**3*e[j] for j in (0,1)))
            elif v in('closePath','endPath') and cur and len(cur)>2: cs.append(cur); cur=None
        area=lambda c:sum(c[i][0]*c[(i+1)%len(c)][1]-c[(i+1)%len(c)][0]*c[i][1] for i in range(len(c)))/2
        cs=[Polygon(c).buffer(0) for c in sorted(cs,key=lambda c:-abs(area(c)))]; G=Polygon()
        for c in cs: G=G.difference(c) if G.contains(c.representative_point()) else G.union(c)
        polys.append(affinity.translate(G,x+q.x_offset,q.y_offset)); x+=q.x_advance
    return unary_union(polys)
def norm(G,h):                     # centre in x, base line of the box on 0, height h
    a,b,c,d=G.bounds; k=h/(d-b); return affinity.scale(affinity.translate(G,-(a+c)/2,-b),k,k,origin=(0,0)).simplify(h*.0012)
def parts(G): return [g for g in (G.geoms if isinstance(G,MultiPolygon) or G.geom_type=='GeometryCollection' else [G]) if g.geom_type=='Polygon' and g.area>1e-4]
ring=lambda r:[[round(x,4),round(y,4)] for x,y in list(r.coords)[:-1]]
dump=lambda G:[{'o':ring(g.exterior),'h':[ring(i) for i in g.interiors]} for g in parts(G)]
O={}
C='Cairo%5Bslnt,wght%5D.ttf'
wall=norm(word('مستحيل',C,1000),4.6); wall=affinity.translate(wall,0,2.3)
O['wall']=dump(wall); O['kan']=dump(norm(word('كان مستحيلًا',C,1000),3.)); O['must']=dump(norm(word('مستحيل',C,1000),3.))
rng=np.random.default_rng(12); W,H=23.,9.; n=150
P=np.concatenate([np.c_[rng.normal(0,3.6,n//2),rng.normal(H*.5,1.9,n//2)],np.c_[rng.uniform(-W/2,W/2,n//2),rng.uniform(0,H,n//2)]]); P=P[(abs(P[:,0])<W/2)&(P[:,1]>0)&(P[:,1]<H)]
for _ in range(2):                 # two Lloyd steps: no slivers
    M=np.concatenate([P,P*[1,-1],P*[1,-1]+[0,2*H],P*[-1,1]+[W,0],P*[-1,1]+[-W,0]]); V=Voronoi(M); cells=[Polygon(V.vertices[V.regions[V.point_region[i]]]) for i in range(len(P))]; P=P*.5+np.array([[c.centroid.x,c.centroid.y] for c in cells])*.5
O['cells']=[]
for c in cells:
    c=c.intersection(box(-W/2,0,W/2,H)); O['cells'].append({'c':[round(c.centroid.x,4),round(c.centroid.y,4)],'p':ring(c.exterior),'l':dump(wall.intersection(c))})
O['W'],O['H']=W,H; json.dump(O,open('/tmp/w/r/letters.json','w')); print({k:(len(v) if hasattr(v,'__len__') else v) for k,v in O.items()},wall.bounds)
import PIL.Image as I,PIL.ImageDraw as D
im=I.new('RGB',(1500,900),'white'); d=D.Draw(im); q=lambda r,ox,oy,s:[(ox+x*s,oy-y*s) for x,y in r]
for c in O['cells']: d.polygon(q(c['p'],750,620,60),outline='gray')
for g in O['wall']: d.polygon(q(g['o'],750,620,60),fill='black'); [d.polygon(q(h,750,620,60),fill='white') for h in g['h']]
for g in O['kan']: d.polygon(q(g['o'],750,850,55),fill='brown'); [d.polygon(q(h,750,850,55),fill='white') for h in g['h']]
im.save('/tmp/w/letters.png')
