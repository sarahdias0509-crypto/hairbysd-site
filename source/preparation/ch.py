import os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')  # chemins relatifs a la racine du depot
from PIL import Image,ImageDraw,ImageFilter,ImageChops
im=Image.open('source/images/logoC.webp').convert('RGBA').crop((290,120,590,421)).resize((1200,1204),3)
m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
d.ellipse((71,594,497,1027),fill=255);d.ellipse((358,669,822,1123),fill=255)
def st(p,w):
    d.line(p,fill=255,width=w,joint='curve');[d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=255) for x,y in p]
def cr(P,n=14):
    P=[P[0],*P,P[-1]];o=[]
    for a,b,c,e in zip(P,P[1:],P[2:],P[3:]):
        for i in range(n):
            t=i/n;o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-e[k])*t*t+(3*b[k]-a[k]-3*c[k]+e[k])*t**3) for k in(0,1)))
    return o+[P[-1]]
st(cr([(600,240),(500,340),(424,470),(372,590),(343,675)]),30);st(cr([(600,240),(545,340),(516,480),(528,640),(558,755)]),34)
st(cr([(640,208),(740,163),(850,150),(950,175),(1035,235),(1072,275)]),30)
d.polygon([(1040,250),(1084,248),(1097,385),(1070,310)],fill=255)
d.ellipse((585,178,676,258),fill=255)
d.polygon(cr([(630,250),(690,277),(790,280),(870,312),(930,372),(972,450),(996,540),(990,640),(940,597),(860,572),(760,520),(690,440),(646,350),(630,250)]),fill=255)
m=m.filter(ImageFilter.GaussianBlur(2.2));im.putalpha(ImageChops.multiply(m,im.getchannel('A')))
im=im.crop(im.getbbox());im=im.resize((420,420*im.height//im.width),1);im.save('source/images/cerise.webp',quality=90);print(im.size)
