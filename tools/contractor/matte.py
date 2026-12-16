import sys, numpy as np
from PIL import Image
w=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
b=np.asarray(Image.open(sys.argv[2]).convert('RGB')).astype(float)
a=1-np.clip((w-b).mean(axis=2)/255,0,1)
a[a<0.04]=0
c=np.where(a[...,None]>0, np.clip(b/np.maximum(a[...,None],1e-3),0,255),0)
out=np.dstack([c,a*255]).astype('uint8')
im=Image.fromarray(out,'RGBA'); bb=im.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox(); im=im.crop(bb)
im.save(sys.argv[3]); print(im.size)
