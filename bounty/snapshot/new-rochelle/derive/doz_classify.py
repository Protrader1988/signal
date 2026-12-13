import numpy as np, json, csv, collections
from PIL import Image, ImageDraw
from pyproj import Transformer
from shapely.geometry import shape
M=np.load('M.npy'); A=M[:,:2]; t=M[:,2]; Ai=np.linalg.inv(A)
tf=Transformer.from_crs(4326,2260,always_xy=True)
im=np.asarray(Image.open('img-000.jpg').convert('RGB')).astype(float); H,W,_=im.shape
SW={'DO-1':(56,41,97),'DO-2':(102,82,143),'DO-3':(153,133,189),'DO-4':(217,204,240),'DO-5':(247,235,82),'DO-6':(255,250,163),'DO-7':(99,133,158),'DO-8':(242,166,199)}
names=list(SW); C=np.array([SW[k] for k in names],float)
F=json.load(open('/home/claude/signal/bounty/snapshot/new-rochelle/layers/county_parcels.geojson'))['features']
out={}
for f in F:
    if not f['geometry']: continue
    g=shape(f['geometry']); pk=f['properties']['PRINTKEY']
    polys=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]
    rings=[]
    for p in polys:
        r=np.array(p.exterior.coords)[:,:2]; X,Y=tf.transform(r[:,0],r[:,1]); px=(np.c_[X,Y]-t)@Ai.T; rings.append(px)
    allp=np.vstack(rings)
    if allp[:,0].max()<0 or allp[:,0].min()>W or allp[:,1].max()<0 or allp[:,1].min()>H: continue
    x0,y0=max(0,int(allp[:,0].min())),max(0,int(allp[:,1].min())); x1,y1=min(W,int(allp[:,0].max())+1),min(H,int(allp[:,1].max())+1)
    if x1-x0<1 or y1-y0<1: continue
    mk=Image.new('L',(x1-x0,y1-y0),0); d=ImageDraw.Draw(mk)
    for px in rings: d.polygon([(float(a-x0),float(b-y0)) for a,b in px],fill=255)
    m=np.asarray(mk)>0
    from scipy import ndimage as nd
    m2=nd.binary_erosion(m,iterations=1)
    if m2.sum()>=3: m=m2
    pix=im[y0:y1,x0:x1][m]
    if len(pix)==0: continue
    lum=pix.mean(1); sat=pix.max(1)-pix.min(1)
    keep=((lum>70)|(sat>40))&~((sat<25)&(lum>200))  # drop dark hatch/lines and white/gray background
    tot=len(pix); pix=pix[keep]
    if len(pix)==0: out[pk]=('',0,tot); continue
    dist=np.sqrt(((pix[:,None,:]-C[None])**2).sum(2)); k=dist.argmin(1); ok=dist.min(1)<45
    cnt=collections.Counter(np.array(names)[k[ok]].tolist())
    if not cnt: out[pk]=('',0,tot); continue
    best,n=cnt.most_common(1)[0]; out[pk]=(best,n/tot,tot)
json.dump(out,open('do_cls.json','w'))
c=collections.Counter(v[0] for v in out.values() if v[1]>=0.35); print(c)
