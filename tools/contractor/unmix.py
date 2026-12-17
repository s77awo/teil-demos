"""Lift a logo off a flat or textured background of one colour.
usage: unmix.py in.png out.png [light|dark]
light: logo is lighter than the background (white logo on navy)
dark:  logo is darker than the background (dark logo on white)
The background colour is the median of the image border."""
import sys, numpy as np
from PIL import Image
im = np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(float)
mode = sys.argv[3] if len(sys.argv) > 3 else 'light'
b = np.concatenate([im[:4].reshape(-1,3), im[-4:].reshape(-1,3), im[:, :4].reshape(-1,3), im[:, -4:].reshape(-1,3)])
bg = np.median(b, axis=0)
if mode == 'light':
    a = np.max((im - bg) / np.maximum(255 - bg, 1), axis=2)
else:
    a = np.max((bg - im) / np.maximum(bg, 1), axis=2)
a = np.clip((a - 0.10) / 0.85, 0, 1)
fg = np.clip(bg + (im - bg) / np.maximum(a[..., None], 1e-3), 0, 255)
out = Image.fromarray(np.dstack([fg, a * 255]).astype('uint8'), 'RGBA')
out = out.crop(out.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
out.save(sys.argv[2]); print(out.size, 'bg', '#%02X%02X%02X' % tuple(int(x) for x in bg))
