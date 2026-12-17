import fitz, numpy as np, cv2, warnings, sys, json; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import vecmap
d=fitz.open('/home/claude/signal/bounty/inbox/clifton-zoning-map.pdf'); p=d[0]
D=p.get_drawings()
xs=[];ys=[]
for x in D: r=x['rect']; xs+=[r.x0,r.x1]; ys+=[r.y0,r.y1]
print('bounds',min(xs),max(xs),min(ys),max(ys))
S=2.0; W,H=int(max(xs)*S)+4,int(max(ys)*S)+4
fill=np.full((H,W),255,np.uint8); lots=np.full((H,W),255,np.uint8); streets=np.full((H,W),255,np.uint8); bnd=np.full((H,W),255,np.uint8)
lotpts=[]
for x in D:
    fc=tuple(round(v,2) for v in x['fill']) if x.get('fill') else None
    sc=tuple(round(v,2) for v in x['color']) if x.get('color') else None
    w=round(x.get('width') or 0,2)
    if x['type']=='f' and fc==(0.3,0.3,0.3):
        for P in vecmap.items_to_polys(x):
            for q in ([P] if P.geom_type=='Polygon' else list(P.geoms)):
                cv2.fillPoly(fill,[(np.array(q.exterior.coords)*S).astype(np.int32)],0)
                for h in q.interiors: cv2.fillPoly(fill,[(np.array(h.coords)*S).astype(np.int32)],255)
    elif x['type']=='f' and fc==(0.41,0.41,0.41):
        for P in vecmap.items_to_polys(x):
            for q in ([P] if P.geom_type=='Polygon' else list(P.geoms)):
                cv2.fillPoly(bnd,[(np.array(q.exterior.coords)*S).astype(np.int32)],0)
    elif x['type']=='s' and sc in ((0.59,0.59,0.59),(0.46,0.46,0.46)) and w==0.06:
        tgt=lots if sc==(0.59,0.59,0.59) else streets
        for it in x['items']:
            if it[0]=='l':
                a,b=it[1],it[2]; cv2.line(tgt,(int(a.x*S),int(a.y*S)),(int(b.x*S),int(b.y*S)),0,1)
                if sc==(0.59,0.59,0.59):
                    L=((a.x-b.x)**2+(a.y-b.y)**2)**.5; n=max(1,int(L/1.0))
                    for k in range(n+1): lotpts.append((a.x+(b.x-a.x)*k/n,a.y+(b.y-a.y)*k/n))
            elif it[0]=='c':
                a,b=it[1],it[4]; cv2.line(tgt,(int(a.x*S),int(a.y*S)),(int(b.x*S),int(b.y*S)),0,1)
cv2.imwrite('/tmp/maps/c2_fill.png',fill); cv2.imwrite('/tmp/maps/c2_lots.png',lots); cv2.imwrite('/tmp/maps/c2_streets.png',streets); cv2.imwrite('/tmp/maps/c2_bnd.png',bnd)
np.save('/tmp/maps/c2_lotpts.npy',np.array(lotpts)); print(fill.shape,len(lotpts))
