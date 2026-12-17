import json,numpy as np,cv2,sys
from skimage.segmentation import watershed
lab=np.load('/tmp/maps/fl_lab2.npy'); free=(lab>0)
T=json.load(open('/tmp/maps/fl_T.json')); B=json.load(open('/tmp/maps/fl_labels_boxes.json'))
SEEDS=json.load(open('fl_seeds.json'))   # [[x,y,label],...] manual
SKIP=set(json.load(open('fl_skipboxes.json')))
names=[]; mk=np.zeros(lab.shape,np.int32)
def nid(t):
    if t not in names: names.append(t)
    return names.index(t)+1
for j,(x,y,w,h) in enumerate(B):
    t=T.get(str(j))
    if not t or t.endswith('*') or j in SKIP: continue
    pad=7; sub=np.zeros_like(free); sub[max(0,y-pad):y+h+pad,max(0,x-pad):x+w+pad]=1
    v=lab[(sub>0)&free]
    if len(v)==0: continue
    vals,cnt=np.unique(v,return_counts=True); rg=vals[cnt.argmax()]
    mk[(sub>0)&(lab==rg)&(mk==0)]=nid(t)
for x,y,t in SEEDS:
    cv2.circle(mk,(x,y),3,nid(t),-1); mk[~free]=0 if False else mk[~free]
mk[~free]=0
ws=watershed(np.zeros(lab.shape,np.uint8),markers=mk,mask=free,connectivity=1)
np.save('/tmp/maps/fl_ws.npy',ws); json.dump(names,open('/tmp/maps/fl_wsnames.json','w'))
# review render
img=cv2.imread('/tmp/maps/fl_raw.png'); o=img.copy()
edges=cv2.morphologyEx((ws).astype(np.uint16),cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8))>0
o[edges&free]=(255,120,0)
o[(ws==0)&free]=(0.4*o[(ws==0)&free]+0.6*np.array([255,0,255])).astype(np.uint8)
n,cc,st,cen=cv2.connectedComponentsWithStats(((ws==0)&free).astype(np.uint8),4)
un=[]
for i in range(1,n):
    if st[i,4]>150: un.append((i,int(cen[i,0]),int(cen[i,1]),int(st[i,4])))
n2,cc2,st2,cen2=cv2.connectedComponentsWithStats((ws>0).astype(np.uint8),4)
for v in range(1,len(names)+1):
    nn,c3,s3,ce3=cv2.connectedComponentsWithStats((ws==v).astype(np.uint8),4)
    for i in range(1,nn):
        if s3[i,4]>400:
            x,y=int(ce3[i,0]),int(ce3[i,1]); cv2.putText(o,names[v-1],(x-15,y+5),0,0.5,(255,255,255),3); cv2.putText(o,names[v-1],(x-15,y+5),0,0.5,(160,0,0),1)
for i,x,y,a in un: cv2.putText(o,f'u{x},{y}',(x-20,y),0,0.35,(0,0,0),1)
print('unlabeled comps',len(un)); print(un)
cv2.imwrite('/tmp/maps/ws.png',o)
for k,(x,y) in enumerate([(0,700),(550,350),(1150,100),(1150,600),(1700,100),(1700,600),(1150,950)]):
    cv2.imwrite(f'/tmp/maps/ws{k}.png',cv2.resize(o[y:y+560,x:x+700],None,fx=1.45,fy=1.45))
