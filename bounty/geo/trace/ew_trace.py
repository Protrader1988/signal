import sys, csv, json, re, numpy as np, fitz, warnings; warnings.filterwarnings('ignore')
sys.path.insert(0,'.'); import vecmap, legend, georef
from shapely.geometry import Point, box
from shapely.ops import unary_union
from shapely.strtree import STRtree
from shapely.affinity import affine_transform
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/edgewater/parcels.csv')))
P=georef.load_parcels(R+'snapshot/edgewater/layers/parcels_geometry.geojson', rows)
print('parcels with geometry', len(P), 'of', len(rows))
blocks={}
from collections import defaultdict
bb=defaultdict(list)
for pk,(g,r) in P.items(): bb[str(r['PCLBLOCK']).strip()].append(g)
for b,gs in bb.items():
    u=unary_union(gs); blocks[b]=(u,(u.centroid.x,u.centroid.y))
def norm_block(t):
    t=t.strip()
    if re.fullmatch(r'\d+\.0+',t): t=t.split('.')[0]
    return t
doc=fitz.open(R+'inbox/edgewater-zoning-map-4-sheets.pdf')
LEG=legend.legend_colors(doc[0], vecmap.fills(doc[0]))
COL={v:k for k,v in LEG.items() if k!='AHO'}
EXCL=[box(0,0,760,830), box(1160,0,2600,420), box(2000,1250,2600,1728), box(0,1600,800,1728)]
res={}
for si,page in enumerate(doc):
    F=vecmap.fills(page)
    zones=[(COL[c],Pl) for c,Pl,_ in F if c in COL and not any(e.contains(Pl.centroid) for e in EXCL)]
    words=[w for w in page.get_text('words') if re.fullmatch(r'\d+(\.\d+)?',w[4]) and not any(e.contains(Point((w[0]+w[2])/2,(w[1]+w[3])/2)) for e in EXCL)]
    H=page.rect.height
    labels=[(norm_block(w[4]),((w[0]+w[2])/2, H-(w[1]+w[3])/2)) for w in words]
    inl,M,inls=georef.ransac_fast(labels, blocks, 200/72, iters=60000)
    # refine: least squares affine on inliers
    L=[l for l in labels if l[0] in blocks]
    Pp=georef.apply(M,[l[1] for l in L])
    pairs=[(l[1], (blocks[l[0]][0].centroid.x, blocks[l[0]][0].centroid.y)) for l,p in zip(L,Pp) if blocks[l[0]][0].buffer(30).contains(Point(p))]
    scale=abs(complex(M[0,0],M[0,1]))
    print(f'sheet {si+1}: zones {len(zones)}, numeric labels {len(labels)} ({len(L)} block-named), RANSAC inliers {inl}, scale {scale:.3f} ft/pt (1"=200\' => {200/72:.3f})')
    res[si]=dict(M=M.tolist(), zones=zones, H=H, inliers=inl)
import pickle; pickle.dump((res,), open('/tmp/maps/ew_georef.pkl','wb'))
