import numpy as np, json, collections
from PIL import Image, ImageDraw; Image.MAX_IMAGE_PIXELS=None
from pyproj import Transformer
from shapely.geometry import shape
from shapely.ops import transform as stf
im=np.asarray(Image.open('/tmp/pkw/pkr.png').convert('RGB')).astype(np.float32)
H,W,_=im.shape
sw=json.load(open('/tmp/pkw/swatches.json')); sw['NONE']=[252,252,250]
names=list(sw); C=np.array([sw[k] for k in names],np.float32)
A=np.load('/tmp/pkw/affine.npy'); Mi=np.linalg.inv(A[:,:2]); t=A[:,2]
tf=Transformer.from_crs(4326,2260,always_xy=True)
F=json.load(open('/home/claude/signal/bounty/snapshot/peekskill/layers/county_parcels.geojson'))['features']
out=[]
for f in F:
    if not f['geometry']: continue
    g=stf(lambda x,y,z=None: tf.transform(x,y), shape(f['geometry'])).buffer(0)
    gi=g.buffer(-8); g2=gi if (not gi.is_empty and gi.area>0.15*g.area) else g
    # pixel polygon
    def topx(geom):
        polys=[geom] if geom.geom_type=='Polygon' else list(geom.geoms)
        return [[tuple(((np.array(c)-t)@Mi.T)) for c in p.exterior.coords] for p in polys]
    rings=topx(g2)
    xs=[x for r in rings for x,_ in r]; ys=[y for r in rings for _,y in r]
    x0,x1=int(max(0,min(xs))),int(min(W-1,max(xs)))+1; y0,y1=int(max(0,min(ys))),int(min(H-1,max(ys)))+1
    if x1<=x0 or y1<=y0: out.append((f['properties'],None,0,0,0)); continue
    mk=Image.new('1',(x1-x0,y1-y0),0); d=ImageDraw.Draw(mk)
    for r in rings: d.polygon([(x-x0,y-y0) for x,y in r],fill=1)
    m=np.asarray(mk)
    px=im[y0:y1,x0:x1][m]
    if len(px)==0: out.append((f['properties'],None,0,0,0)); continue
    lum=px.mean(1); sat=px.max(1)-px.min(1); px=px[(lum>130)|(sat>60)]  # drop dark lines/text
    if len(px)<5: out.append((f['properties'],None,0,0,0)); continue
    dist=((px[:,None,:]-C[None])**2).sum(2); k=dist.argmin(1)
    cnt=collections.Counter(k.tolist()); top=cnt.most_common(2)
    best=names[top[0][0]]; share=top[0][1]/len(k); second=names[top[1][0]] if len(top)>1 else ''
    med=np.median(px,0); dd=np.sqrt(((C-med)**2).sum(1)); o=np.argsort(dd)
    out.append((f['properties'],names[o[0]],share,names[o[1]],float(dd[o[1]]-dd[o[0]]),med.tolist()))
import pickle; pickle.dump(out,open('/tmp/pkw/cls.pkl','wb'))
print(collections.Counter(o[1] for o in out).most_common(30))
import numpy as _n
m=[o[4] for o in out if o[1]]; print('margin pct',_n.percentile(m,[5,10,25,50]))
