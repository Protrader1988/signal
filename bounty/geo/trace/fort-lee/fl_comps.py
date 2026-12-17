import numpy as np,cv2,json
ws=np.load('/tmp/maps/fl_ws.npy'); lab=np.load('/tmp/maps/fl_lab2.npy'); img=cv2.imread('/tmp/maps/fl_raw.png')
free=lab>0
n,cc,st,cen=cv2.connectedComponentsWithStats(((ws==0)&free).astype(np.uint8),4)
comps=[(i,int(cen[i,0]),int(cen[i,1]),int(st[i,4]),st[i,:4].tolist()) for i in range(1,n) if st[i,4]>150]
json.dump(comps,open('/tmp/maps/fl_comps.json','w'))
tiles=[]
for i,cx,cy,a,(x,y,w,h) in comps:
    pad=max(60,int(max(w,h)*0.35)); x0,y0=max(0,x-pad),max(0,y-pad); x1,y1=min(img.shape[1],x+w+pad),min(img.shape[0],y+h+pad)
    c=img[y0:y1,x0:x1].copy(); m=cc[y0:y1,x0:x1]==i
    c[m]=(0.55*c[m]+0.45*np.array([255,0,255])).astype(np.uint8)
    s=380/max(c.shape[:2]); c=cv2.resize(c,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
    t=np.full((400,400,3),255,np.uint8); t[:c.shape[0],:c.shape[1]]=c
    cv2.putText(t,f'#{i} ({cx},{cy}) {a}',(4,396),0,0.5,(0,0,200),1); tiles.append(t)
for k in range(0,len(tiles),6):
    g=tiles[k:k+6]+[np.full((400,400,3),255,np.uint8)]*(6-len(tiles[k:k+6]))
    cv2.imwrite(f'/tmp/maps/cs{k//6}.png',np.vstack([np.hstack(g[:3]),np.hstack(g[3:])]))
print(len(comps))
