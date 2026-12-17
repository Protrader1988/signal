import cv2,numpy as np,json
a=cv2.imread('/tmp/maps/c2_page.png',0)
g=(cv2.imread('/tmp/maps/c2_glyph.png',0)<128).astype(np.uint8)
B=json.load(open('/tmp/maps/c2_boxes.json')); T={int(l.split()[0]) for l in open('cl_T0.txt')}
lab=np.zeros(a.shape,np.uint8)
for j,(x,y,w,h,_) in enumerate(B):
    if j in T: lab[y:y+h,x:x+w]=1
g2=np.zeros(a.shape,np.uint8); g2[:g.shape[0],:g.shape[1]]=g
txt=cv2.dilate(g2&lab,np.ones((3,3),np.uint8))
w=((a<110)&(txt==0)).astype(np.uint8); H,W=w.shape
def best(v,axis):
    s=[(w[r,:].sum() if axis==0 else w[:,r].sum(),r) for r in range(v-6,v+7)]; return max(s)[1]
for y0 in [980,1790,2600,3410,4220,5030,5840]:
    y=best(y0,0); keep=(w[y-5,:]>0)|(w[y+5,:]>0)
    for yy in range(y-2,y+3): w[yy,:]&=keep
for x0 in [1304,2114,2924,3734,4544]:
    x=best(x0,1); keep=(w[:,x-5]>0)|(w[:,x+5]>0)
    for xx in range(x-2,x+3): w[:,xx]&=keep
w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))
cv2.imwrite('/tmp/maps/c2_wall.png',(1-w)*255)
