import fitz, warnings; warnings.filterwarnings('ignore')
from shapely.geometry import Polygon, box
from shapely.ops import unary_union
def items_to_polys(dr):
    """convert a fitz drawing (path) to list of polygons (subpaths closed)"""
    polys=[]; cur=[]
    for it in dr['items']:
        op=it[0]
        if op=='l':
            a,b=it[1],it[2]
            if not cur: cur=[(a.x,a.y)]
            elif (abs(cur[-1][0]-a.x)>1e-3 or abs(cur[-1][1]-a.y)>1e-3):
                if len(cur)>=3: polys.append(cur)
                cur=[(a.x,a.y)]
            cur.append((b.x,b.y))
        elif op=='c':
            a,b=it[1],it[4]
            if not cur: cur=[(a.x,a.y)]
            elif (abs(cur[-1][0]-a.x)>1e-3 or abs(cur[-1][1]-a.y)>1e-3):
                if len(cur)>=3: polys.append(cur)
                cur=[(a.x,a.y)]
            # sample bezier
            p0,p1,p2,p3=it[1],it[2],it[3],it[4]
            for t in (0.25,0.5,0.75,1.0):
                x=(1-t)**3*p0.x+3*(1-t)**2*t*p1.x+3*(1-t)*t*t*p2.x+t**3*p3.x
                y=(1-t)**3*p0.y+3*(1-t)**2*t*p1.y+3*(1-t)*t*t*p2.y+t**3*p3.y
                cur.append((x,y))
        elif op=='re':
            r=it[1]; polys.append([(r.x0,r.y0),(r.x1,r.y0),(r.x1,r.y1),(r.x0,r.y1)])
        elif op=='qu':
            q=it[1]; polys.append([(q.ul.x,q.ul.y),(q.ur.x,q.ur.y),(q.lr.x,q.lr.y),(q.ll.x,q.ll.y)])
    if len(cur)>=3: polys.append(cur)
    out=[]
    for c in polys:
        try:
            P=Polygon(c).buffer(0)
            if P.area>0: out.append(P)
        except Exception: pass
    return out
def fills(page):
    res=[]
    for d in page.get_drawings():
        if d.get('fill') is None: continue
        col=tuple(round(c,2) for c in d['fill'])
        for P in items_to_polys(d):
            res.append((col,P,d.get('fill_opacity',1)))
    return res
