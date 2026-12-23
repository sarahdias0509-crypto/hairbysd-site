import os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')  # chemins relatifs a la racine du depot
import numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
U='photos-teintes/'
F=dict(f='09dd4462-image.png',c='097823a8-image.png',o='fd3dcb7c-image.png')
D=[('f',n,(722,b),(48,a),74) for n,a,b in [('1',450,540),('1B',570,637),('2',682,727),('3',795,828),('4',912,925),('5',1030,1030),('6',1140,1140),('7',1265,1243),('8',1385,1340),('9',1510,1440)]]
D+=[('c',n,(400,a),(905,b),92) for n,a,b in [('80',372,370),('70',515,520),('60A',648,655),('613',787,790),('65A',925,920),('61A',1062,1065),('Gray',1205,1205),('24',1360,1355),('18A',1530,1535)]]
z=lambda x,y:(x/2,400+y/2)
D+=[('o',n,z(*a),z(*b),w/2) for n,a,b,w in [('P2/5',(330,1700),(1100,2280),130),('P1B/4',(520,1590),(1200,2100),110),('P2/6',(700,1480),(1150,1810),120),('P2/65',(810,1312),(1400,1745),130),('P2/9',(950,1195),(1500,1598),120),('P4/10',(1080,1075),(1700,1525),120),('P4/27',(1230,955),(1800,1375),120),('P4/613',(1400,890),(1800,1190),105),('P8/613',(1500,745),(1800,965),115),('P9/65',(1600,590),(1815,745),105),('P10/613',(1690,425),(1815,520),120)]]
W,H=120,440;at=Image.new('RGB',(W*30,H));sh=[]
im={k:np.asarray(Image.open(U+v).convert('RGB'),float) for k,v in F.items()}
for i,(f,n,p,q,w) in enumerate(D):
    a=im[f];k=a.shape[1]/920;p=np.array(p)*k;q=np.array(q)*k;d=q-p;L=np.hypot(*d);t=d/L;m=np.array([-t[1],t[0]])
    # les mèches courtes sont prolongées en miroir plutôt qu'étirées
    s=np.linspace(0,1,H)*min(620*k*.72,1e9);s=np.abs((s+L)%(2*L)-L) if L<s[-1] else s;s=L-s if L<620*k*.72 else s
    v=np.linspace(-.5,.5,W)*w*k;X=p[0]+t[0]*s[:,None]+m[0]*v[None];Y=p[1]+t[1]*s[:,None]+m[1]*v[None]
    r=np.stack([nd.map_coordinates(a[...,c],[Y,X],order=1,mode='nearest') for c in range(3)],-1)
    at.paste(Image.fromarray(r.clip(0,255).astype('uint8')),(i*W,0))
    c=nd.gaussian_filter(r,(6,2,0)).reshape(-1,3);l=c.mean(1);lo,hi=np.percentile(l,[28,82]);A=c[l<=lo].mean(0);B=c[l>=hi].mean(0)
    if f!='o':A=B=c.mean(0)
    sh.append([f,n,[round(float(x)/255,3) for x in A],[round(float(x)/255,3) for x in B]])
at.save('source/images/nuancier.jpg',quality=84);json.dump(sh,open('source/images/sh.json','w'))
o=Image.new('RGB',(2000,1500),'white');[o.paste(at.crop((j*1200,0,j*1200+1200,440)).resize((2000,480)),(0,j*500)) for j in range(3)];d=ImageDraw.Draw(o);[d.text((i%10*200+40,i//10*500+482),s[1],fill='black') for i,s in enumerate(sh)];o.save('/tmp/nu.png')
