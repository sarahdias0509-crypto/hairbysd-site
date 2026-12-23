import os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')  # chemins relatifs a la racine du depot
import numpy as np
from PIL import Image
from scipy import ndimage as nd
I='anciennes-versions/muses/img/';O='source/mannequins/'
def ld(n):
    a=np.asarray(Image.open(I+n+'.webp').convert('RGBA'),float);return a[...,:3],a[...,3:]/255
h,w=1470,820;yy,xx=np.mgrid[:h,:w];X=(xx+130)/1080-.497;Y=(yy+95)/1620
HM=np.asarray(Image.open(I+'map-ruby.webp').convert('L').crop((820,0,1640,1470)),float)/255
face=(X/.09)**2+((Y-.238)/.1)**2<1;lips=((X)/.047)**2+((Y-.293)/.021)**2<1
stand=Y>.7225
lum=lambda a:a@[.3,.55,.15]
# teinte cible : peau de « Botox lissant »
B,_=ld('botox');t=(((X/.075)**2+((Y-.235)/.075)**2<1)|((abs(X)<.12)&(Y>.45)&(Y<.69)))&~lips;Lb=lum(B)
qs=np.linspace(0,100,60)
Lt=Lb[t];Ct=B[t];o=np.argsort(Lt);Lt=Lt[o];Ct=nd.gaussian_filter1d(Ct[o],len(o)/90,axis=0)
g=np.linspace(0,1,len(o))
def tan(a,skin):
    L=lum(a);c=skin&(abs(X)<.10)&(Y>.45)&(Y<.69);f=skin&((X/.07)**2+((Y-.24)/.07)**2<1)&~lips
    md=(1-np.clip((Y-.33)/.06,0,1))*np.median(L[f])+np.clip((Y-.33)/.06,0,1)*np.median(L[c])
    Ls=nd.gaussian_filter(L,1.6);z=np.clip((L/md-.9)/.08,0,1);L=L*(1-z)+Ls*z
    q=np.clip(L/md,0,1.2)**1.55;base=np.median(Lt)*1.0;L2=np.clip(base*q,0,base*1.12)
    out=np.stack([np.interp(L2,[0,*Lt[::400],255],[4,*Ct[::400,i],252]) for i in range(3)],-1)
    gl=nd.gaussian_filter(np.clip((Ls/md-1.045)/.055,0,1),2.2)[...,None]*.42;out=out*(1-gl)+np.array([255,236,214])*gl
    s=(a.max(-1)-a.min(-1))/(a.max(-1)+1);d=np.clip((s-nd.uniform_filter(s,31)-.10)/.07,0,1)*((Y>.36)&(Y<.5)&(lum(a)>60))
    r=np.clip(((a[...,0]-a[...,1])/(a[...,0]+8)-.36)/.12,0,1)*nd.gaussian_filter((((X)/.052)**2+((Y-.293)/.026)**2<1).astype(float),2)
    r=np.maximum(r,nd.binary_fill_holes(r>.5)*1.)
    k=np.maximum(nd.gaussian_filter(d,.7),nd.gaussian_filter(r,.7)).clip(0,1)[...,None]
    return out*(1-k)+a*k
def save(n,F,A):
    im=Image.fromarray(np.dstack([F.clip(0,255),A[...,0]*255]).astype('uint8'));im.save(O+n+'.webp',quality=86,method=5)
    im.crop((0,0,820,1064)).resize((540,701),1).save(O+'v-'+n+'.webp',quality=86,method=5);return im
R,Ar=ld('ruby');T=tan(R,(HM<.1)&(Ar[...,0]>.9));st=nd.gaussian_filter(stand.astype(float),1)[...,None];T=T*(1-st)+R*st
sR=(R.max(-1)-R.min(-1))/(R.max(-1)+1);jw=nd.gaussian_filter(((abs(X)>.097)&(abs(X)<.14)&(Y>.262)&(Y<.283)&((sR>.33)|(lum(R)<70))).astype(float),.8)[...,None];T=T*(1-jw)+R*jw
# essai : visage lisse, sans yeux, bouche ni nez
def lisse(F):
    dx=abs(xx-409.);lim=np.interp(yy[:,0],[122,132,150,170,200,235,290,350,420,434],[0,26,62,84,107,120,122,101,64,20])[:,None]
    M=(dx<lim)&(yy<434);jo=(yy>300)&(yy<345)&(dx>78)&(dx<100);c=np.median(F[jo],0)
    f=c*(1.08-.20*((xx-409)/128.)**2-.05*((yy-270)/150.)**2)[...,None]
    e=np.hypot((xx-396)/40.,(yy-225)/72.);gl=(.34*np.exp(-e**2*1.1)+.05*np.exp(-((xx-409)/45.)**2/2-((yy-400)/16.)**2/2))[...,None];f=f*(1-gl)+np.array([255,234,208])*gl
    z=nd.gaussian_filter(M.astype(float),4.5)[...,None];return F*(1-z)+f*z
T=lisse(T)
part=nd.gaussian_filter(((sR<.62)&(lum(R)>85)&(abs(X)<.012)&(Y<.14)).astype(float),1)[...,None];TP=np.array([176,122,76.])
sol=(HM>.97)&nd.binary_erosion(HM>.9,iterations=10);ix=nd.distance_transform_edt(~sol,return_distances=False,return_indices=True)
drop=(abs(X)>.107)&(abs(X)<.137)&(Y>.281)&(Y<.352);dk=(nd.gaussian_filter(np.clip((lum(R)-62)/45,0,1),.5)*nd.gaussian_filter(drop.astype(float),1))[...,None]
near=(((HM>.0)|drop)&~sol&(Ar[...,0]>.97)&(Y<.7225))[...,None]
nue=lambda F:np.where(near,F[ix[0],ix[1]],F)*(1-part)+TP*part
hair=lambda F:nue(F)*(1-dk)+R*dk
CH={}
H=np.where(drop,1,HM)[...,None];ims=[]
for n in('ruby','indien','spiruline','light'):
    F,A=ld(n);CH[n]=nue(F),A;ims.append(save(n,hair(F)*H+T*(1-H),A*H+Ar*(1-H)))
# botox : longs cheveux caramel, couleur prise sur ses cheveux d'origine
F,A=ld('light');hb=((abs(X)>.1)&(abs(X)<.17)&(Y>.2)&(Y<.4))|((Y<.13)&(abs(X)<.1));hb&=ld('botox')[1][...,0]>.95
l=lum(F);hh=(HM>.9)&(A[...,0]>.95)&(Y<.8);Lh=np.sort(Lb[hb]);oh=np.argsort(Lb[hb]);Ch=nd.gaussian_filter1d(B[hb][oh],len(oh)/90,axis=0)
a0,a1=np.percentile(l[hh],[3,97]);b0,b1=np.percentile(Lh,[22,97]);L2=np.clip(b0+(l-a0)/(a1-a0)*(b1-b0),12,235);C=np.stack([np.interp(L2,Lh[::200],Ch[::200,i]) for i in range(3)],-1)
ims.insert(1,save('botox',hair(C)*H+T*(1-H),A));CH['botox']=nue(C),A
for n in('extensions','brushing'):
    F,A=ld(n);E,_=ld('extensions');s=(E.max(-1)-E.min(-1))/(E.max(-1)+1);LE=lum(E)
    lim=np.where(Y<.36,.125,np.where(Y<.45,.135,.185))
    k=((s<.40)&(LE>75))|((s<.46)&(LE>38)&(abs(X)<.075)&(Y>.3)&(Y<.42));k&=(abs(X)<lim)&(Y>.13)&(Y<.7225)
    k|=face;k[lips]=1;k&=~((abs(X)>.103)&(Y>.268)&(Y<.35))
    m=nd.binary_opening(k,iterations=1);lab,c=nd.label(m);sz=nd.sum(m,lab,range(1,c+1));m=np.isin(lab,1+np.flatnonzero(sz>500));m=nd.binary_dilation(nd.binary_fill_holes(nd.binary_closing(m,iterations=4)),iterations=2)
    k=nd.gaussian_filter(m.astype(float),1.6)[...,None]*(~stand)[...,None]
    ims.append(save(n,lisse(tan(F,m)*k+F*(1-k)),A))
s=Image.new('RGB',(2030,1560),(250,226,222))
for i,im in enumerate(ims):
    q=im.resize((290,520));s.paste(q,(i*290,0),q);q=im.crop((160,40,660,1040)).resize((500,1000));
    if i in(0,1,3,5):j=(0,1,3,5).index(i);s.paste(q,(j*505,540),q)
s.save('/tmp/apercu-mannequins.png')

exec(open('source/relief.py').read())
