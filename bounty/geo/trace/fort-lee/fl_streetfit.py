import sys,csv,json,re,math,random,numpy as np,warnings; warnings.filterwarnings('ignore'); sys.path.insert(0,'.')
import georef
from scipy.spatial import cKDTree
from collections import defaultdict
R='/home/claude/signal/bounty/'
rows=list(csv.DictReader(open(R+'snapshot/fort-lee/parcels.csv')))
P=georef.load_parcels(R+'snapshot/fort-lee/layers/parcels_geometry.geojson', rows)
def key(a):
    a=(a or '').upper(); a=re.sub(r'^[\d\-A-Z]*\d[\dA-Z\-]*\s+','',a); a=re.sub(r'#.*','',a); a=re.sub(r'[.,]','',a).strip()
    a=re.sub(r'\bSTREET\b','ST',a); a=re.sub(r'\bAVENUE\b','AVE',a); a=re.sub(r'\bROAD\b','RD',a); a=re.sub(r'\bTERRACE\b','TERR',a)
    return a
S=defaultdict(list)
for pk,(g,r) in P.items():
    c=g.representative_point(); S[key(r['address'])].append((c.x,c.y))
H=1683
L=[('ANDERSON AVE',1075,725),('FOURTEENTH ST',800,740),('FIFTEENTH ST',840,772),('SIXTEENTH ST',760,812),('INWOOD TERR',780,845),
   ('STILLWELL AVE',1045,640),('TWELFTH ST',1005,668),('THIRTEENTH ST',990,705),('MAIN ST',1475,320),('MAPLE ST',1300,415),
   ('EIGHTH ST',1180,517),('NINTH ST',1180,548),('TENTH ST',1020,595),('LINWOOD AVE',1470,720),('EDWIN AVE',1510,630),
   ('ANDERSON AVE',715,913),('PALISADE AVE',675,1103),('HORIZON RD',970,1175),('LEMOINE AVE',1485,935),('PALISADE AVE',1320,1095),
   ('PARKER AVE',1300,1130),('MAIN ST',1360,1210),('RIVER RD',1350,1232),('FEDERSPIEL ST',1430,1182),('CENTER AVE',1310,852),
   ('GEROME AVE',1310,920),('SELDON PL',840,1068),('ELMORE PL',815,992),('CENTRAL RD',1740,1020),('HUDSON TERR',2185,1015),
   ('EIGHTH ST',2170,970),('SEVENTH ST',2170,940),('LEMOINE AVE',2185,828),('HOYT AVE',1730,990),('HUDSON ST',1730,960)]
avail=[l for l in L if l[0] in S and len(S[l[0]])>=3]
print('labels with street points',len(avail),'of',len(L),[l[0] for l in L if l not in avail])
T={k:cKDTree(np.array(v)) for k,v in S.items() if len(v)>=3}
src=np.array([(x,H-y) for _,x,y in avail]); names=[n for n,_,_ in avail]
rnd=random.Random(0); best=(0,None,1e9)
for it in range(300000):
    i,j=rnd.randrange(len(avail)),rnd.randrange(len(avail))
    if i==j or names[i]==names[j]: continue
    # candidate world points: random parcel point on each street
    qi=S[names[i]][rnd.randrange(len(S[names[i]]))]; qj=S[names[j]][rnd.randrange(len(S[names[j]]))]
    M=georef.similarity_from_2(src[i],src[j],qi,qj)
    if M is None: continue
    s=math.hypot(M[0,0],M[0,1])
    if not 3<s<14: continue
    Q=np.hstack([src,np.ones((len(src),1))])@M
    d=np.array([T[n].query(q)[0] for n,q in zip(names,Q)])
    inl=int((d<90).sum()); sc=float(np.median(d))
    if inl>best[0] or (inl==best[0] and sc<best[2]): best=(inl,M,sc)
print('inliers',best[0],'median',best[2],'scale',math.hypot(best[1][0,0],best[1][0,1]),'angle',math.degrees(math.atan2(best[1][0,1],best[1][0,0])))
json.dump({'M':best[1].tolist(),'H':H},open('/tmp/maps/fl_M0.json','w'))
