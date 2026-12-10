import numpy as np, json
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from scipy import ndimage as nd
im=np.asarray(Image.open('/tmp/pkw/pkr.png').convert('RGB')).astype(np.int16)
H,W,_=im.shape
lum=im.mean(2); sat=im.max(2)-im.min(2)
dark=(lum<115)&(sat<70)
st=np.ones((3,3),bool)
thick=nd.binary_opening(dark,st,iterations=2)
thick=nd.binary_dilation(thick,st,iterations=2)
yy,xx=np.mgrid[0:H,0:W]
legend=((xx>0.72*W)&(yy>0.38*H))|((xx<0.25*W)&(yy<0.2*H))|(yy>0.9*H)
free=~thick & ~legend
lab,n=nd.label(free)
sizes=nd.sum(np.ones_like(lab),lab,index=np.arange(1,n+1))
print('regions',n,'big(>20000px)',(sizes>20000).sum())
np.save('/tmp/pkw/lab.npy',lab.astype(np.int32)); np.save('/tmp/pkw/thick.npy',thick)
Image.fromarray((thick*255).astype(np.uint8)).resize((W//6,H//6)).save('/tmp/pkw/thick_small.png')
