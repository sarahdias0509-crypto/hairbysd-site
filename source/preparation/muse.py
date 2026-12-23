import os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')  # chemins relatifs a la racine du depot
import numpy as np,onnxruntime as ort,os
from PIL import Image,ImageFilter
from scipy import ndimage as nd
from concurrent.futures import ThreadPoolExecutor
O='anciennes-versions/muses/img/';BOX=(130,95,950,1565);H,W=1620,1080
yy,xx=np.mgrid[:H,:W];Y=yy/H;X=xx/W
s=ort.InferenceSession('isnet.onnx')
N={'0002':'indien','0003':'botox','0004':'ruby','0005':'extensions','0006':'spiruline'}
def ramp(st):
    p=[q[0] for q in st];return lambda L:np.stack([np.interp(L,p,[q[1][i] for q in st]) for i in range(3)],-1)
D={}
def cut(k):
    im=Image.open(f'source/preparation/mannequins-origine/{k}.jpg').convert('RGB').resize((W,H));a=np.asarray(im,float)
    x=(np.asarray(im.resize((1024,1024),3),np.float32)/255-.5).transpose(2,0,1)[None]
    m=s.run(None,{s.get_inputs()[0].name:x})[0][0,0];m=(m-m.min())/(m.max()-m.min())
    m=np.asarray(Image.fromarray((m*255).astype('uint8')).resize((W,H),3),float)/255;m=np.clip((m-.3)/.55,0,1)
    near=nd.binary_dilation(m>.05,iterations=14);bg=~near
    w=nd.gaussian_filter(bg.astype(float),40)+1e-5;B=np.stack([nd.gaussian_filter(a[...,i]*bg,40)/w for i in range(3)],-1)
    d=np.sqrt(((a-B)**2).sum(-1));key=np.clip((d-16)/38,0,1)*near*(Y<.885)
    inner=nd.binary_fill_holes(nd.binary_dilation(m>.3,iterations=8))
    A=np.maximum(m,key*inner)
    core=nd.binary_erosion(nd.binary_closing(A>.5,iterations=6),iterations=7);A[core&(Y<.86)&(d>14)]=1
    F=np.where(A[...,None]>.04,np.clip((a-(1-A[...,None])*B)/np.maximum(A[...,None],.3),0,255),a)
    # bords : la couleur vient de l'intérieur, plus de liseré du fond
    if B[60,540].mean()>150:A=np.clip((nd.gaussian_filter(nd.grey_erosion(A,size=(4,4)),.8)-.12)/.88,0,1)*np.clip(A*1.2,0,1)
    solid=nd.binary_erosion(A>.93,iterations=3)|((A>.93)&(Y>.7)&(np.abs(X-.497)<.02));idx=nd.distance_transform_edt(~solid,return_distances=False,return_indices=True)
    F=np.where((~solid&(A<.985))[...,None],a[idx[0],idx[1]],F)
    return N[k],F,A
with ThreadPoolExecutor(3) as e:
    for n,F,A in e.map(cut,N):D[n]=(F,A)
# cheveux : repérés sur le buste ivoire à cheveux ruby (même pose pour les quatre lisses)
F,A=D['ruby'];r=(F[...,0]-F[...,1])/(F[...,0]+8);L=F.mean(-1)
hair=((r>.62)&(L<105))|(L<34)|((r>.3)&(Y<.135))
lips=((X-.5)/.05)**2+((Y-.293)/.022)**2<1
stand=(np.abs(X-.497)<.0205)&(Y>.715)|(Y>.885)&(np.abs(X-.497)<.115)
face=((X-.497)/.098)**2+((Y-.238)/.105)**2<1
hair&=~(lips|stand|face)&(A>.05);hair=nd.binary_opening(nd.binary_closing(hair,iterations=2),iterations=2)
edge=~nd.binary_erosion(A>.9,iterations=6);ix=nd.distance_transform_edt(edge,return_distances=False,return_indices=True)
hair=np.where(edge&~stand,hair[ix[0],ix[1]],hair)
hair|=((Y>.6)&(np.abs(X-.497)>.215))|((Y>.738)&(Y<.893)&(np.abs(X-.497)>.0215)&~((Y>.883)&(np.abs(X-.497)<.115)))
HM=nd.gaussian_filter(nd.binary_dilation(hair,iterations=1).astype(float)*(~(stand|lips)),1.1)
c=ramp([(0,(34,10,3)),(.1,(104,38,12)),(.22,(178,80,32)),(.4,(236,148,86)),(.7,(255,214,170)),(1,(255,240,220))])(L/255*1.15)
D['couleur']=(F*(1-HM[...,None])+c*HM[...,None],A)
bl=ramp([(0,(58,34,16)),(.1,(142,98,54)),(.22,(206,160,102)),(.4,(246,214,160)),(.7,(255,240,206)),(1,(255,250,235))])(L/255*1.2)
br=ramp([(0,(16,8,5)),(.1,(56,29,18)),(.22,(112,66,42)),(.4,(182,124,86)),(1,(250,225,200))])(L/255*1.1)
q=np.clip((Y+nd.gaussian_filter1d(np.random.default_rng(2).normal(0,1,W),3)[None]*.05-.36)/.3,0,1)[...,None]
D['light']=(F*(1-HM[...,None])+bl*HM[...,None],A);D['ombre']=(F*(1-HM[...,None])+(br*(1-q)+bl*q)*HM[...,None],A)
Fi,Ai=D['indien'];mi=np.clip(int(.994*W)-np.arange(W),0,W-1);z=nd.gaussian_filter(((X>.52)&(X<.70)&(Y>.722)&(Y<.83)).astype(float),3);Fi=Fi*(1-z[...,None])+Fi[:,mi]*z[...,None];Ai=Ai*(1-z)+Ai[:,mi]*z
D['indien']=(255*(Fi/255)**.86,Ai)
F,A=D['extensions'];r=(F.max(-1)-F.min(-1))/(F.max(-1)+1);L=F.mean(-1)
h=np.clip((r-.3)/.12,0,1);h=np.maximum(h,np.clip((90-L)/30,0,1));h[face|lips|stand|((np.abs(X-.5)<.125)&(Y>.33)&(Y<.72))|((np.abs(np.abs(X-.497)-.118)<.02)&(Y>.27)&(Y<.34))]=0;h=nd.gaussian_filter(h,1.5)[...,None]
D['brushing']=(F*(1-h)+ramp([(0,(9,4,4)),(.25,(46,20,15)),(.5,(98,50,36)),(.75,(168,106,80)),(1,(250,220,200))])(L/255)*h,A)
Fb,Ab=D['botox'];Pm=Ab*(np.abs(X-.497)<.03)*np.clip((Y-.7225)/.002,0,1)*np.clip((.884-Y)/.004,0,1)
for n in('indien','ruby','spiruline','couleur','light','ombre'):
    f_,a_=D[n];D[n]=(Fb*Pm[...,None]+f_*(1-Pm[...,None]),np.maximum(a_,Pm))
HM=HM*(1-Pm);HM=np.where((Y>.7225)&(Y<.89)&(np.abs(X-.497)<.032),1-Pm,HM);HM=np.where((Y>.868)&(np.abs(X-.497)<.0185),0,HM)
def length(A,cy,seed=3):
    g=np.random.default_rng(seed);n=nd.gaussian_filter1d(g.normal(0,1,W),1.1);n=n/n.std()*7+nd.gaussian_filter1d(g.normal(0,1,W),9)*28
    e=cy*H+n-((X[0]-.497)/.2)**2*18;k=np.clip((e[None]-yy)/16+.5,0,1);return A*(1-HM*(1-k))
for n,(F,A) in D.items():
    F=np.clip((F-6)*1.05,0,255)
    if n=='couleur':Image.fromarray(np.dstack([F,length(A,.47)*255]).astype('uint8')).crop(BOX).save(O+'couleur-row.webp',quality=82,method=5)
    Image.fromarray(np.dstack([F,np.clip(A,0,1)*255]).astype('uint8')).crop(BOX).save(O+n+'.webp',quality=82,method=5)
    if n in('ruby','extensions','botox'):
        d=nd.distance_transform_edt(A>.5);dep=np.sin(np.clip(d/190,0,1)*np.pi/2)*.55+.45*np.exp(-(((X-.497)/.1)**2+((Y-.24)/.115)**2)**2)
        dep=nd.gaussian_filter(dep,20);p0=dep[int(.655*H),int(.497*W)];b=np.clip((Y-.69)/.04,0,1)*np.clip((.2-np.abs(X-.497))/.08,0,1);b=b*b*(3-2*b)
        dep=nd.gaussian_filter(dep*(1-b)+p0*b,7)-p0+.5;print(n,'pente',np.abs(np.gradient(dep,axis=1)).max()*820,dep.min(),dep.max())
        hm=HM if n=='ruby' else np.zeros_like(dep)
        L_=[Image.fromarray((q*255).clip(0,255).astype('uint8')).crop(BOX) for q in((dep-.5)*.6+.5,hm)];both=Image.new('L',(1640,1470));both.paste(L_[0],(0,0));both.paste(L_[1],(820,0));both.convert('RGB').save(O+f'map-{n}.webp',quality=94,method=5)
# léopard plus fin, plus doux
Image.open('source/preparation/mannequins-origine/leopard.jpg').resize((1500,844),1).filter(ImageFilter.GaussianBlur(1.3)).save(O+'leopard.jpg',quality=74)
[os.remove(O+f) for f in os.listdir(O) if f.endswith('.png')]
for n in sorted(os.listdir(O)):print(n,os.path.getsize(O+n)//1024)
lp=Image.open(O+'leopard.jpg');sh=Image.new('RGB',(8*290,1040));sh.paste(lp.resize((2320,1305)),(0,0))
for i,n in enumerate(['indien','botox','ruby','extensions','spiruline','couleur','ombre','light']):
    t=Image.open(O+n+'.webp').resize((290,520));sh.paste(t,(i*290,0),t);bgd=Image.new('RGB',(290,520),(225,200,190));bgd.paste(t,(0,0),t);sh.paste(bgd,(i*290,520))
sh.save('/tmp/planche.png')
