import sys,pickle,csv,json,numpy as np,fitz,math,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef, classify, vecmap, legend
from collections import Counter, defaultdict
from scipy.spatial import cKDTree
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/edgewater/parcels.csv')))
P=georef.load_parcels(R+'snapshot/edgewater/layers/parcels_geometry.geojson', rows)
(res,)=pickle.load(open('/tmp/maps/ew_georef.pkl','rb'))
doc=fitz.open(R+'inbox/edgewater-zoning-map-4-sheets.pdf')
LEG=legend.legend_colors(doc[0], vecmap.fills(doc[0])); PAL={k:v for k,v in LEG.items() if k!='AHO'}
EX=[(0,0,760,830),(1160,0,2600,420),(2000,1250,2600,1728),(0,1600,800,1728)]
acc=defaultdict(lambda: {'n':0,'cls':Counter(),'dots':0,'hatch':0,'sheet':[]})
for si,page in enumerate(doc):
    img,s=classify.render(page,150); H=page.rect.height; M=res[si]['M']; Ai,t=classify.inverse(M)
    # overlay marks in page coords
    dots=[];hatch=[]
    for d in page.get_drawings():
        if d.get('fill') is not None or d.get('color') is None: continue
        w=d.get('width') or 0
        for it in d['items']:
            if it[0]!='l': continue
            a,b=it[1],it[2]; L=math.hypot(a.x-b.x,a.y-b.y)
            if L<0.01 and 1.3<w<1.7: dots.append((a.x,a.y))
            elif 0.6<w<0.8 and 4<L<60:
                ang=abs(math.degrees(math.atan2(b.y-a.y,b.x-a.x)))%180
                if 35<ang<55 or 125<ang<145: hatch.append(((a.x+b.x)/2,(a.y+b.y)/2))
    Dt=cKDTree(dots) if dots else None; Ht=cKDTree(hatch) if hatch else None
    for pk,(g,row) in P.items():
        X,Y=classify.sample_points(g)
        px,py=classify.to_page(Ai,t,H,X,Y)
        inside=(px>0)&(py>0)&(px<page.rect.width)&(py<H)
        for e in EX: inside&=~((px>=e[0])&(px<=e[2])&(py>=e[1])&(py<=e[3]))
        if inside.sum()<max(1,0.5*len(X)): continue
        ix=np.clip((px[inside]*s).astype(int),0,img.shape[1]-1); iy=np.clip((py[inside]*s).astype(int),0,img.shape[0]-1)
        cls=classify.classify_colors(img[iy,ix],PAL)
        a=acc[pk]; a['n']+=len(cls); a['cls'].update(c for c in cls if c); a['sheet'].append(si+1)
        pts=np.stack([px[inside],py[inside]],1)
        if Dt is not None: a['dots']+=int(sum(1 for d in Dt.query(pts)[0] if d<3.0))
        if Ht is not None: a['hatch']+=int(sum(1 for d in Ht.query(pts)[0] if d<6.0))
    print('sheet',si+1,'done',len(acc))
out={}
for pk,a in acc.items():
    tot=sum(a['cls'].values())
    if not tot: out[pk]=dict(district='',share=0,classified=0,samples=a['n'],sheets=a['sheet']); continue
    d,c=a['cls'].most_common(1)[0]
    out[pk]=dict(district=d,share=round(c/tot,3),classified=round(tot/a['n'],3),samples=a['n'],mix={k:round(v/tot,3) for k,v in a['cls'].most_common(3)},dots=round(a['dots']/max(1,a['n']),3),hatch=round(a['hatch']/max(1,a['n']),3),sheets=sorted(set(a['sheet'])))
json.dump(out,open('/tmp/maps/ew_assign.json','w'))
print(len(out),'parcels traced of',len(P))
