import os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')  # chemins relatifs a la racine du depot
from PIL import Image,ImageFilter
import numpy as np
a=np.asarray(Image.open('source/images/full_logoL.jpg').convert('RGB')).astype(float)
bg=np.median(np.concatenate([a[:8].reshape(-1,3),a[-8:].reshape(-1,3),a[:,:6].reshape(-1,3),a[:,-6:].reshape(-1,3)]),0);print(bg)
al=np.clip(((bg-a)/bg).max(2)/.62,0,1);al=np.where(al<.09,0,al)
al=np.clip((al-.09)/.55,0,1)
c=np.clip((a-(1-al[...,None])*bg)/np.maximum(al[...,None],.02),0,255)
im=Image.fromarray(np.dstack([c,al*255]).astype('uint8'),'RGBA')
print(im.getbbox());im=im.crop(im.getbbox());im=im.resize((im.width*3//2,im.height*3//2),3);print(im.size)
im.save('source/images/logoC.webp',quality=92)
t=Image.new('RGB',(1000,980),'#fbf5ec');t.paste(im,(20,20),im);t.paste(Image.open('source/images/full_logoL.jpg').convert('RGB'),(20,500));q=im.resize((170,170*im.height//im.width),3);t.paste(q,(700,600),q);t.save('/tmp/lg.png')
