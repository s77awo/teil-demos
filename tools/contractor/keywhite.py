import sys, numpy as np
from PIL import Image
w=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
a=np.clip((255-w.min(axis=2))/255*1.6,0,1); a[a<0.05]=0
c=np.where(a[...,None]>0, np.clip(255-(255-w)/np.maximum(a[...,None],1e-3),0,255),0)
im=Image.fromarray(np.dstack([c,a*255]).astype('uint8'),'RGBA')
im=im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()); im.save(sys.argv[2]); print(im.size)
