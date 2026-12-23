# Volume des mannequins, lance par mannequins.py : deux couches separees (corps, cheveux)
# et une grille 3D pour chacune -> source/mannequins/{corps,ch-*}.webp et relief.json
import json,base64
CX=409.;dx=xx-CX;ss=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1));rt=lambda v:np.sqrt(np.clip(v,0,1))
# --- couches
raie=(yy<113)&(abs(dx)<16)
oreille=nd.binary_dilation((abs(dx)>126)&(yy>205)&(yy<332)&(lum(T)<95)&(HM<.6),iterations=2)&(abs(dx)>126)&(yy<322)
corps=np.where(raie|drop|oreille,0,1-HM)*(Ar[...,0]>.5);corps[yy<100]=0
sur=nd.binary_erosion(corps>.98,iterations=2);j=nd.distance_transform_edt(~sur,return_distances=False,return_indices=True)
TC=T[j[0],j[1]];TC=np.where((yy>1075)[...,None],R,TC)
ac=np.clip(nd.gaussian_filter(corps,.7),0,1);bas=yy>1075;ac=np.where(bas,Ar[...,0]*(1-HM),ac)
TC=TC*(1-dk)+R*dk;ac=np.maximum(ac,dk[...,0]);ac[(yy>514)&(yy<1062)]=1  # bord net : c'est la grille qui decoupe
Image.fromarray(np.dstack([TC.clip(0,255),ac*255]).astype('uint8')).save(O+'corps.webp',quality=86,method=5)
trou=nd.binary_dilation((corps>.02)|oreille|(dk[...,0]>.05),iterations=4)&(yy<1075)|(abs(dx)<30)&(yy>1050)&(yy<1330)
BR={}
def cheveux(n):
    # cheveux caches par le corps : couleur prolongee depuis les bords + meches verticales
    F,A=CH[n];a=A[...,0]*(yy<1345);ok=(a>.97)&~trou;f=np.zeros_like(F);p=np.zeros((h,w,1))
    for sg in(6,16,40,90,200):
        g=nd.gaussian_filter(ok.astype(float),sg)[...,None];c=np.dstack([nd.gaussian_filter(F[...,i]*ok,sg) for i in range(3)])/np.maximum(g,1e-6)
        q=np.clip(g*6,0,1)*(1-p);f+=c*q;p+=q
    f/=np.maximum(p,1e-6);b=lum(F)[1150:1230];m=(b-nd.gaussian_filter(b,(0,9))).mean(0)/np.maximum(nd.gaussian_filter(b,(0,9)).mean(0),1);m[abs(dx[0])<40]=np.roll(m,90)[abs(dx[0])<40]
    f=f*(1+1.3*m[None,:,None])*(1-.6*np.clip(nd.gaussian_filter(oreille.astype(float),7)*1.6,0,1))[...,None];z=nd.gaussian_filter(trou.astype(float),2)[...,None];z=np.maximum(z,trou[...,None]);G=F*(1-z)+f*z;a=np.where(trou,1,a)
    v=nd.distance_transform_edt(~((a>.9)&nd.binary_erosion(a>.9,iterations=2)),return_distances=False,return_indices=True);o=((a<.9)|~nd.binary_erosion(a>.9,iterations=2))&(yy<1190);E=nd.gaussian_filter1d(G[v[0],v[1]],22,axis=0);q=nd.gaussian_filter(o.astype(float),1.2)[...,None];q=np.maximum(q,o[...,None]);G=G*(1-q)+E*q;a=np.where(yy<1190,1,a);BR[n]=A[...,0]
    Image.fromarray(np.dstack([G.clip(0,255),a*255]).astype('uint8')).save(O+'ch-'+n+'.webp',quality=84,method=5);return a
AL=[cheveux(n) for n in CH];AL=np.max([BR[n] for n in CH],0)
# --- demi-largeurs par ligne
def demi(m):
    r=np.array([np.abs(np.flatnonzero(l)-CX).max() if l.any() else 0 for l in m]);return r
rb=demi((corps>.5)|(dk[...,0]>.3)|bas&(ac>.3))*1.;rh=demi((AL>.3)&(yy<1345))*1.
rh[yy[:,0]>1200]=np.maximum(rh[yy[:,0]>1200],260)            # bas des cheveux : reste large
rh[yy[:,0]<1195]=nd.gaussian_filter1d(rh,2.5)[yy[:,0]<1195];RB=rb[:,None];RH=np.maximum(rh,20)[:,None]
# --- corps : tete ellipsoide + traits, cou, buste
bos=lambda x0,y0,sx,sy:np.exp(-((dx-x0)/sx)**2/2-((yy-y0)/sy)**2/2)
# paraboles : pente finie au bord, donc ni etirement ni pli quand elle tourne
tete=np.maximum(118*(1-(dx/165)**2-((yy-290)/250)**2),-25)
nez=26*np.exp(-(dx/16)**2/2)*ss(228,325,yy)*(1-ss(332,352,yy))
tete+=nez-10*(bos(-57,262,30,16)+bos(57,262,30,16))+9*bos(0,380,30,15)+8*bos(0,432,30,16)
torse=ss(565,690,yy);RC=np.maximum(nd.gaussian_filter1d(rb,6)[:,None]+3,80);AC=75+35*torse;ZC=-10+5*torse
tronc=ZC+AC*np.clip(1-(dx/RC)**2,-.6,1)
mach=452-75*np.clip(abs(dx)/113,0,1.3)**2.6;k=ss(-14,58,yy-mach)
ZB=nd.gaussian_filter(tete*(1-k)+tronc*k,1.5)
bo=ss(104,116,abs(dx))*ss(300,330,yy)*(1-ss(448,456,yy));ZB=ZB*(1-bo)+42*bo;ZB[yy>1080]=0
# --- cheveux : posee sur la tete, puis derriere les epaules
des=ss(320,570,yy);A0=np.where(yy<290,118*np.clip(1-((yy-290)/300)**2,0,1),118)*(1-des)+60*des;Z0=-75*des
ZH=Z0+A0*np.clip(1-(dx/(RH+3))**2,-.3,1);dedans=ss(-8,12,nd.distance_transform_edt(corps>.5)-nd.distance_transform_edt(corps<=.5))*(1-ss(300,400,yy))*(yy>90)
ZH=nd.gaussian_filter(ZH*(1-dedans)+ZB*dedans,3)
# --- grilles
def grille(Z,Rr,zc,ys,n,net):
    out=[]
    for i,y in enumerate(ys):
        y=int(y);c=net[0]<=y<=net[1]
        q=Rr[y] if c else Rr[int(ys[max(i-1,0)]):int(ys[min(i+1,len(ys)-1)])+1].max()+7
        for k,x in enumerate(CX+q*np.sin(np.linspace(-np.pi/2,np.pi/2,n))):
            z=Z[y,int(np.clip(x,0,w-1))];out+=[x*20,y*20,z*20,(2*zc[y]-z)*20]
    return base64.b64encode(np.array(out).round().astype('<i2').tobytes()).decode()
yb=np.r_[np.linspace(90,1070,120),1076,1082,1088,np.linspace(1096,1469,14)].round();ha=int(np.flatnonzero(rh>8)[0]);yh=np.r_[ha,ha+2,ha+5,ha+10,np.linspace(ha+16,1345,84)].round()
z1=np.broadcast_to(ZC,(h,w))[:,0];z2=np.broadcast_to(Z0,(h,w))[:,0]
json.dump({'b':grille(ZB,rb,z1,yb,41,(505,1062)),'h':grille(ZH,rh,z2,yh,41,(0,1190)),'n':41},open(O+'relief.json','w'))
