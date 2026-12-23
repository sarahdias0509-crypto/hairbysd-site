const pics={},pic=k=>pics[k]??=new Promise(r=>{const i=new Image;i.onload=()=>r(i);i.src=IMG[k]});
const still=matchMedia('(prefers-reduced-motion:reduce)').matches;
// mannequin en volume : cheveux (arriere, avant) puis corps (arriere, avant)
function Muse(cv){const gl=cv.getContext('webgl',{premultipliedAlpha:true,antialias:true});let set;
 if(!gl){const im=new Image;im.className='v st';im.alt='';cv.replaceWith(im);return{show:k=>im.src=IMG['v-'+k],cut(){},tint(){},reset(){}}}
 const sh=(t,s)=>{const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);return o},P=gl.createProgram();
 gl.attachShader(P,sh(gl.VERTEX_SHADER,`attribute vec4 a;attribute vec3 b;uniform float t,q,bk;varying vec2 u;varying float s;
 void main(){u=vec2(a.x/820.,a.y/1470.);float X=a.x-409.,z=bk>.5?a.w:a.z,g=a.y>1080.&&b.z>.5?0.:t,C=cos(g),S=sin(g);
 vec3 n=vec3(b.x,b.y,1.);n=normalize(bk>.5?vec3(n.xy,-n.z):n);vec3 L=normalize(vec3(0.,.35,1.));vec3 m=vec3(n.x*C+n.z*S,n.y,n.z*C-n.x*S);
 s=bk>.5?.62:clamp(1.+.5*(dot(m,L)-dot(n,L)),.7,1.1);
 float x=X*C+z*S;gl_Position=vec4((x-1.)/410./q,1.-a.y/735.,0.,1.);}`));
 gl.attachShader(P,sh(gl.FRAGMENT_SHADER,`precision highp float;varying vec2 u;varying float s;uniform sampler2D A;uniform float c,on,hr;uniform vec3 ca,cb;
 float h(float n){return fract(sin(n*91.7)*4375.5);}float ns(float x){float i=floor(x),f=fract(x);return mix(h(i),h(i+1.),f*f*(3.-2.*f));}
 void main(){vec4 k=texture2D(A,u);float x=u.x-.5;
 if(hr>.5){float rw=mix(.0012,.0052,smoothstep(.034,.078,u.y)),m=1.-smoothstep(rw+.0022,rw,abs(u.x-.4988))*smoothstep(.079,.075,u.y)*smoothstep(.030,.036,u.y);
  if(on>.5){float l=dot(k.rgb,vec3(.33))/max(k.a,.01),g=l/.40;float st=.85*smoothstep(.28,.78,ns(u.x*58.+ns(u.y*4.)*1.3)*.5+ns(u.x*170.+ns(u.y*3.+5.)*1.5)*.5);vec3 b=mix(ca,cb,st*smoothstep(.06,.24,u.y));float cl=smoothstep(.35,.8,dot(b,vec3(.33))),v=.30+.74*g;v=mix(v,v<.9?v:.9+.16*(1.-exp(-(v-.9)*2.5)),cl);vec3 o=b*v*mix(vec3(1.),vec3(1.06,.995,1.04),cl)+vec3(1.,.93,.84)*pow(clamp(l-.52,0.,1.),1.4)*mix(.55,.10,cl);k.rgb=mix(k.rgb,min(o,vec3(1.))*k.a,m);}
  float e=c+(ns(u.x*240.)-.5)*.011+(ns(u.x*46.)-.5)*.02-x*x*.16;k*=1.-smoothstep(e-.004,e+.007,u.y);}
 gl_FragColor=vec4(min(k.rgb*s,vec3(k.a)),k.a);}`));
 gl.bindAttribLocation(P,0,'a');gl.bindAttribLocation(P,1,'b');gl.linkProgram(P);gl.useProgram(P);
 const N=REL.n,mesh=(s,body)=>{const d=new Int16Array(Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer),n=d.length/4,R=n/N,v=new Float32Array(n*7),ix=[];
  for(let i=0;i<n;i++){const r=i/N|0,c=i%N,g=(j,k)=>d[j*4+k]/20,l=c?i-1:i,o=c<N-1?i+1:i;for(let k=0;k<4;k++)v[i*7+k]=g(i,k);
   const zx=(g(o,2)-g(l,2))/Math.max(1,g(o,0)-g(l,0)),up=r?i-N:i,dn=r<R-1?i+N:i,zy=(g(dn,2)-g(up,2))/Math.max(1,g(dn,1)-g(up,1));
   v[i*7+4]=Math.max(-3,Math.min(3,-zx));v[i*7+5]=Math.max(-.6,Math.min(.6,zy));v[i*7+6]=body;
   if(r<R-1&&c<N-1)ix.push(i,i+N,i+1,i+1,i+N,i+N+1)}
  const V=gl.createBuffer(),I=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,V);gl.bufferData(gl.ARRAY_BUFFER,v,gl.STATIC_DRAW);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,I);gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(ix),gl.STATIC_DRAW);
  let k0=0;while(k0<R-1&&d[k0*N*4+1]/20<470)k0++;return{V,I,n:ix.length,k0:k0*(N-1)*6}};
 const HA=mesh(REL.h,0),BO=mesh(REL.b,1);gl.enableVertexAttribArray(0);gl.enableVertexAttribArray(1);
 gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);gl.enable(gl.CULL_FACE);
 const U=n=>gl.getUniformLocation(P,n),[ut,uc,uq,ub,uh]=['t','c','q','bk','hr'].map(U),X=[0,1].map(i=>{const x=gl.createTexture();gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,x);[[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE],[gl.TEXTURE_MIN_FILTER,gl.LINEAR]].forEach(a=>gl.texParameteri(gl.TEXTURE_2D,...a));return x});gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,true);
 const part=(m,i,back)=>{gl.uniform1i(U('A'),i);gl.uniform1f(uh,1-i);gl.uniform1f(ub,back);gl.cullFace(back?gl.FRONT:gl.BACK);gl.bindBuffer(gl.ARRAY_BUFFER,m.V);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,m.I);gl.vertexAttribPointer(0,4,gl.FLOAT,false,28,0);gl.vertexAttribPointer(1,3,gl.FLOAT,false,28,16);const o=back&&i?m.k0:0;gl.drawElements(gl.TRIANGLES,m.n-o,gl.UNSIGNED_SHORT,o*2)};
 const MAX=.62;let a=0,to=0,c=2,ct=2,rdy=0,raf=0,seen=0,drag=null,free=!still,t0=0,last=0;
 const draw=now=>{raf=0;if(!rdy||!seen)return;const k=Math.min(2,Math.max(1.5,devicePixelRatio||1)),w=cv.clientWidth*k|0,H=cv.clientHeight*k|0;if(!w||!H)return;if(cv.width!==w||cv.height!==H){cv.width=w;cv.height=H}
  const dt=Math.min(50,last?now-last:16);last=now;const f=r=>still?1:1-Math.exp(-dt/r);
  if(free&&drag===null)to=Math.sin((performance.now()-t0)/1900)*.42;a+=(to-a)*f(drag===null?150:70);c+=(ct-c)*f(150);
  gl.viewport(0,0,w,H);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);gl.uniform1f(ut,a);gl.uniform1f(uc,c);gl.uniform1f(uq,w/H*1470/820);
  part(HA,0,1);part(HA,0,0);part(BO,1,1);part(BO,1,0);
  if(free||Math.abs(to-a)>.001||Math.abs(ct-c)>.0006)wake();else last=0};
 const wake=()=>{raf||=requestAnimationFrame(draw)};
 new IntersectionObserver(e=>{seen=e.at(-1).isIntersecting;wake()}).observe(cv);new ResizeObserver(wake).observe(cv);
 cv.onpointerdown=e=>{drag=e.clientX-a*230;to=a;free=false;cv.setPointerCapture(e.pointerId)};cv.onpointermove=e=>{if(drag!==null){to=MAX*Math.tanh((e.clientX-drag)/230/MAX);wake()}};cv.onpointerup=cv.onpointercancel=()=>{drag=null};
 return{async show(k){const id=set={};const f=await Promise.all([pic('ch-'+k),pic('corps')]);if(id!==set)return;f.forEach((m,i)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,X[i]);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,m)});rdy=1;wake()},tint(a,b){gl.uniform1f(U('on'),a?1:0);if(a){gl.uniform3fv(U('ca'),a);gl.uniform3fv(U('cb'),b)}wake()},cut(x,now){ct=x;if(now)c=x;wake()},reset(){free=!still;t0=performance.now();a=to=0;wake()}}}
