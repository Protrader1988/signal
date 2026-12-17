import re
CODE=re.compile(r'^(R-\d+[A-Z]?|R-40|AHO|SRH|MCRD|CBD|B-\d|OR-1|MXD-\d|SWR|P)$')
def legend_colors(page, F, xmax=700, ymin=0, ymax=10000):
    W=page.get_text('words'); out={}
    for w in W:
        if w[0]>xmax or not CODE.match(w[4]) or not (ymin<w[1]<ymax): continue
        yc=(w[1]+w[3])/2
        cands=[(col,P) for col,P,_ in F if P.area<4000 and abs(P.centroid.y-yc)<9 and w[0]-110<P.centroid.x<w[0]-3]
        if cands:
            col=max(cands,key=lambda c:c[1].area)[0]
            out.setdefault(w[4],col)
    return out
