import numpy as np,sys;from PIL import Image
w=np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)
a=np.clip(w*1.05,0,255);a[a<12]=0
im=Image.fromarray(np.dstack([np.full_like(a,255)]*3+[a]).astype('uint8'),'RGBA')
im=im.crop(im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox());im.save(sys.argv[2]);print(im.size)
