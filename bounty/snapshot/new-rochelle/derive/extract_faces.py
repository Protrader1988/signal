"""Step 1 of the New Rochelle derived district layer: read the adopted map PDF (DocumentCenter View/55, adopted 5-19-2005,
creation date 8-25-2020). Zoning boundaries are the red (1,0,0) 0.96-pt strokes; they are polygonized into faces. District labels are the
Arial-Bold spans in colour 23782; each face takes the base-district label(s) printed inside it. Parcel lines (grey strokes) are used by geo.py /
the ICP step to fit the PDF-to-EPSG:2260 affine against Westchester County Layer 400 parcels. assign.py then assigns parcels."""
import pymupdf,collections,re,pickle
from shapely.geometry import LineString
from shapely.ops import polygonize, unary_union
doc=pymupdf.open('bounty/inbox/new-rochelle-fetch-pack-2026-12-08/zoning-map-official-city-documentcenter-55.pdf'); pg=doc[0]
def segs(d):
    out=[]
    for it in d['items']:
        if it[0]=='l': out.append(((it[1].x,it[1].y),(it[2].x,it[2].y)))
        elif it[0]=='c': out.append(((it[1].x,it[1].y),(it[4].x,it[4].y)))
    return out
groups=collections.defaultdict(list)
for d in pg.get_drawings():
    groups[(tuple(round(c,2) for c in (d.get('color') or ())), round(d.get('width') or 0,2))]+=segs(d)
polys=list(polygonize(unary_union([LineString(s) for s in groups[((1.0,0.0,0.0),0.96)] if s[0]!=s[1]])))
labs=[]
for b in pg.get_text("dict")['blocks']:
    for l in b.get('lines',[]):
        for s in l['spans']:
            if s['color']==23782 and 'Bold' in s['font'] and s['text'].strip():
                t=re.sub(r'\s+','',s['text']).replace('R2-.7.0','R2-7.0').replace('R1-WF10','R1-WF-10').replace('RMF-SC4.0','RMF-SC-4.0').replace('RMFSC-4.0','RMF-SC-4.0')
                x0,y0,x1,y1=s['bbox']; labs.append((t,(x0+x1)/2,(y0+y1)/2))
pickle.dump((polys,labs,groups),open('/tmp/nrw/pdf.pkl','wb'))
