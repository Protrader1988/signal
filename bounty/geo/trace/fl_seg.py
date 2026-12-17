import cv2, numpy as np, json, sys
it=int(sys.argv[1]) if len(sys.argv)>1 else 2
img=cv2.imread('/tmp/maps/fl_raw.png'); red=(cv2.imread('/tmp/maps/fl_red.png',0)<128).astype(np.uint8)
b,g,r=[img[:,:,k].astype(int) for k in range(3)]
redish=((r>140)&(g<140)&(b<140)).astype(np.uint8)
yellow=((r>200)&(g>150)&(b<90)).astype(np.uint8)
wall=cv2.dilate(np.maximum(redish,yellow),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(3,3)),iterations=it)
n,lab,st,cen=cv2.connectedComponentsWithStats((1-wall).astype(np.uint8),4)
B=json.load(open('/tmp/maps/fl_labels_boxes.json'))
def region_of(x,y,w,h):
    sub=lab[max(0,y-it-4):y+h+it+4,max(0,x-it-4):x+w+it+4]; v=sub[sub>0]
    if len(v)==0: return 0
    vals,cnt=np.unique(v,return_counts=True); return int(vals[cnt.argmax()])
lr={j:region_of(*bb) for j,bb in enumerate(B)}
from collections import Counter
c=Counter(lr.values())
print('it',it,'regions',n,'regions with >1 label',sum(1 for k,v in c.items() if v>1 and k),'big unlabeled',sum(1 for i in range(1,n) if st[i,4]>400 and i not in c))
np.save('/tmp/maps/fl_lab.npy',lab); json.dump({'lr':lr,'stats':st.tolist(),'cen':cen.tolist(),'it':it},open('/tmp/maps/fl_seg.json','w'))
