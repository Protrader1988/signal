import sys,csv,json,numpy as np,cv2,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, cl_xf
from skimage.segmentation import watershed
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/clifton/parcels.csv')))
P=georef.load_parcels(R+'snapshot/clifton/layers/parcels_geometry.geojson', rows)
wall=(cv2.imread('/tmp/maps/c2_wall.png',0)<128).astype(np.uint8)
bnd=(cv2.imread('/tmp/maps/c2_bnd.png',0)<128).astype(np.uint8)
wall=cv2.dilate(wall,np.ones((2,2),np.uint8),iterations=1)
for (x1,y1,x2,y2) in json.load(open('cl_walls.json')): cv2.line(wall,(x1,y1),(x2,y2),1,3)
H,W=wall.shape
town=np.zeros((H,W),np.uint8)
for g,_ in P.values():
    for p in (g.geoms if g.geom_type=='MultiPolygon' else [g]):
        q=cl_xf.w2p(np.array(p.exterior.coords),anchor=np.array(p.representative_point().coords[0]))
        cv2.fillPoly(town,[np.round(q).astype(np.int32)],1)
town=cv2.morphologyEx(town,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
n,cc=cv2.connectedComponents((1-wall).astype(np.uint8),connectivity=4)
out0=np.isin(cc,[cc[5,5],cc[H-5,W-5],cc[5,W-5],cc[H-5,5]])&(cc>0)
out=np.zeros_like(out0); print("outside-connected in town",int((out0&(town>0)).sum()),"of",int(town.sum()))
free=((1-wall)&town&(~out)).astype(np.uint8)
n,lab=cv2.connectedComponents(free,connectivity=4)
B=json.load(open('/tmp/maps/c2_boxes.json'))
T={}
for line in open('cl_T0.txt'):
    i,t=line.split(); T[int(i)]=t
names=[]; mk=np.zeros(lab.shape,np.int32)
def nid(t):
    if t not in names: names.append(t)
    return names.index(t)+1
SK=set(json.load(open('cl_skip.json')))
for j,(x,y,w,h,_) in enumerate(B):
    t=T.get(j)
    if not t or j in SK: continue
    if '?' in t:
        if t.startswith('B-'): t='B-?'
        elif t.startswith('M-'): t='M-?'
        else: continue
    t=t.replace('*','')
    pad=6; sub=np.zeros_like(free); sub[max(0,y-pad):y+h+pad,max(0,x-pad):x+w+pad]=1
    v=lab[(sub>0)&(free>0)]
    if len(v)==0: continue
    vals,cnt=np.unique(v,return_counts=True); rg=vals[cnt.argmax()]
    mk[(sub>0)&(lab==rg)&(mk==0)]=nid(t)
for x,y,t in json.load(open('cl_seeds.json')):
    if free[y,x]: cv2.circle(mk,(x,y),2,nid(t),-1)
mk[free==0]=0
ws=watershed(np.zeros(lab.shape,np.uint8),markers=mk,mask=free>0,connectivity=1)
np.save('/tmp/maps/c2_ws.npy',ws); np.save('/tmp/maps/c2_lab.npy',lab); json.dump(names,open('/tmp/maps/c2_names.json','w'))
# conflicts: regions (lab) with >1 distinct seed names
from collections import defaultdict
d=defaultdict(set)
for k in range(1,len(names)+1):
    for rg in np.unique(lab[mk==k]): d[int(rg)].add(names[k-1])
conf={rg:s for rg,s in d.items() if len(s)>1}
st=cv2.connectedComponentsWithStats(free,connectivity=4)[2]
for rg,s in sorted(conf.items(),key=lambda kv:-st[kv[0],4])[:40]: print('CONFLICT',rg,sorted(s),st[rg].tolist())
un=[(i,st[i].tolist()) for i in range(1,len(st)) if st[i,4]>400 and i not in d]
print('unlabeled regions >400px',len(un))
json.dump({'conf':{str(k):sorted(v) for k,v in conf.items()},'un':un},open('/tmp/maps/c2_diag.json','w'))
