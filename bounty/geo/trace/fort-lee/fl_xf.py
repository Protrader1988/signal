import json,numpy as np
J=json.load(open('/tmp/maps/fl_tiles.json')); T=J['T']; H=J['H']; M0=np.array(J['M0'])
TL={tuple(map(int,k.split(','))):np.array(v['M']) for k,v in J['tiles'].items()}
def _inv(M):
    A=M[:2].T; t=M[2]; return np.linalg.inv(A),t
INV0=_inv(M0); INV={k:_inv(m) for k,m in TL.items()}
def w2p(pts, anchor=None):
    """world (N,2) -> raw map px (x, y-down). tile chosen by anchor (world pt) via global inverse."""
    pts=np.asarray(pts,float)
    a=pts.mean(0) if anchor is None else np.asarray(anchor,float)
    Ai,t=INV0; q=(a-t)@Ai.T; px,py=q[0],H-q[1]
    key=(int(px//T)*T,int(py//T)*T)
    Ai,t=INV.get(key,INV0)
    q=(pts-t)@Ai.T; q[:,1]=H-q[:,1]; return q
