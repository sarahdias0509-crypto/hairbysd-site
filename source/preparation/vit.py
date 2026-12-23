import os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')  # chemins relatifs a la racine du depot
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as nd
I='anciennes-versions/muses/img/';S='/tmp/vitrine/'
import os;os.makedirs(S,exist_ok=True)
# bustes posés sur l'étagère : on coupe au bas du buste
for n in 'indien botox ruby extensions spiruline couleur-row brushing'.split():
    im=Image.open(I+n+'.webp').crop((0,0,820,1064));im.resize((540,701),1).save(S+n+'.webp',quality=84,method=5)
# mèches suspendues, tissées à partir de la vraie matière des cheveux
def tress(src,wave=0,grad=None,seed=1,W=150,H=620):
    g=np.random.default_rng(seed);t=Image.open(I+src+'.webp').convert('RGB').crop((455,1095,575,1235)).resize((W,H),3)
    a=np.asarray(t,float);L=a.mean(-1,keepdims=True);a=a*(1+ (nd.gaussian_filter1d(g.normal(0,1,W),.9)*.16)[None,:,None])
    if grad is not None:
        b=np.asarray(Image.open(I+grad+'.webp').convert('RGB').crop((455,1095,575,1235)).resize((W,H),3),float);q=np.clip((np.linspace(0,1,H)-.3)/.45,0,1)[:,None,None];a=a*(1-q)+b*q
    y=np.linspace(0,1,H)[:,None];x=np.linspace(-1,1,W)[None]
    wd=.36+.44*np.sin(np.clip(y/.3,0,1)*np.pi/2)-.1*np.clip((y-.55)/.45,0,1)
    u=x/wd;off=wave*np.sin(y*24)*np.clip(y*3,0,1)*.13
    yy,xx=np.mgrid[:H,:W];xs=((x-off)/wd*.96+1)/2*(W-1)
    a=np.stack([nd.map_coordinates(a[...,i],[yy,np.clip(xs,0,W-1)],order=1) for i in range(3)],-1)
    r=np.abs((x-off)/wd);sh=(1.12-.5*r**2.4)*(1+.22*np.exp(-((y-.2)/.07)**2)+.12*np.exp(-((y-.62)/.1)**2)+wave*.2*np.sin(y*24+x*2))
    a=a*sh[...,None]
    e=nd.gaussian_filter1d(g.normal(0,1,W),.8);e=.965+e/e.std()*.012-x[0]**2*.05
    A=np.clip((1-r)*26,0,1)*np.clip((e[None]-y)*90,0,1)
    im=Image.fromarray(np.dstack([a.clip(0,255),A*255]).astype('uint8'));out=Image.new('RGBA',(W,H+44));out.paste(im,(0,44))
    # bague et anneau dorés
    bx=np.linspace(-1,1,58);c=np.interp(bx,[-1,-.45,-.1,.5,1],[.45,1.05,1.2,.8,.4]);band=np.array([214,170,104])[None,None]*c[None,:,None]*np.ones((26,1,1))
    out.paste(Image.fromarray(np.clip(band,0,255).astype('uint8')),(W//2-29,38))
    q=np.mgrid[:42,:42]-20.5;ring=np.clip(1.6-np.abs(np.hypot(*q)-15)*.8,0,1)*255;R=np.dstack([np.full((42,42),v) for v in(196,150,86)]+[ring]).astype('uint8');out.alpha_composite(Image.fromarray(R),(W//2-21,0))
    return out
B={'dark':tress('indien',0,None,1),'choco':tress('spiruline',1,None,2),'ombre':tress('ombre',0,'light',3),'light':tress('light',0,None,4),'cuivre':tress('couleur',1,None,5),'ruby':tress('ruby',0,None,6)}
st=Image.new('RGBA',(6*128+22,664))
for i,(n,b) in enumerate(B.items()):
    st.alpha_composite(b,(i*128,0))
    if n in('dark','light','ombre'):b.save(S+'t-'+n+'.webp',quality=86,method=5)
st.save(S+'rail.webp',quality=84,method=5)
z=Image.new('RGB',(1500,720),(232,208,180));z.paste(st,(20,20),st)
l=Image.open('anciennes-versions/luxe/img/logo.webp').convert('RGBA');w=Image.new('RGB',(660,360),(250,243,235));w.paste(l,(10,0),l);z.paste(w,(830,20));k=Image.open(S+'extensions.webp').resize((250,324));z.paste(k,(860,390),k);z.save('/tmp/vt.png')
