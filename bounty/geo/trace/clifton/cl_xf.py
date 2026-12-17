import json,numpy as np
J=json.load(open('/tmp/maps/c2_tiles.json')); T=J['T']; M0=np.array(J['M0'])
def _inv(M): return np.linalg.inv(M[:2].T),M[2]
INV0=_inv(M0); INV={tuple(map(int,k.split(','))):_inv(np.array(v['M'])) for k,v in J['tiles'].items()}
S=2.0
def w2p(pts,anchor=None):
    pts=np.asarray(pts,float); a=pts.mean(0) if anchor is None else np.asarray(anchor,float)
    Ai,t=INV0; q=(a-t)@Ai.T
    key=(int(q[0]//T*T),int(q[1]//T*T))
    Ai,t=INV.get(key,INV0); q=(pts-t)@Ai.T
    return np.stack([q[:,0]*S,-q[:,1]*S],1)   # pixel in c2 images
