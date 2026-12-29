import os;os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')  # chemins relatifs a la racine du depot
import re,json,base64
from PIL import Image
S='source/images/';I='anciennes-versions/muses/img/';J='source/mannequins/'
src=open('anciennes-versions/muses/index.html').read();luxe=open('anciennes-versions/luxe/index.html').read()
uri=lambda p,m:f'data:image/{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
IMG={'v-'+n:uri(J+'v-'+n+'.webp','webp') for n in 'indien botox ruby extensions spiruline light brushing'.split()}
IMG|={n:uri(J+n+'.webp','webp') for n in 'corps ch-indien ch-botox ch-ruby ch-spiruline ch-light'.split()}
SHOP={n:uri(S+n+'.webp','webp') for n in 'ponytail-fond ponytail-calques clips-set-noir clips-set-balayage'.split()}
def produit(nom,txt,vue):
 return f'<div class="pd" data-n="{nom}"><div class="pv">{vue}</div><h3>{nom}</h3><p class="p">{txt}</p><p class="lab">Couleur</p><div class="ch pf" role="group" aria-label="Famille de couleurs"></div><div class="sw" role="group" aria-label="Teinte"></div><p class="lab">Longueur</p><div class="ch pl" role="group" aria-label="Longueur"></div><div aria-live="polite"><p class="pp"></p><p class="pn"></p></div><a class="b pay" href="https://www.instagram.com/hairbysd/">Commander en ligne</a><p class="fine pt"></p><p class="fine">Sur commande : compte 1 à 2 semaines. À retirer au salon, à Genève. Une question ? <a href="https://www.instagram.com/hairbysd/">Écris-moi sur Instagram</a>.</p></div>'
PDT=produit('Ponytail','150 g, super double drawn : épaisse jusqu’aux pointes. Une mèche s’enroule autour pour cacher l’attache.','<canvas width="640" height="960" role="img"></canvas>')+produit('Extensions à clips','Set de 150 g sur dentelle, super double drawn. Tu les poses et tu les enlèves toi-même.','<canvas class="v" role="img"></canvas><img class="st" alt="Un set avec ses clips" width="400" height="400" hidden>')
muse='const REL='+open(J+'relief.json').read()+';\n'+open('source/volume.js').read()
T=luxe[luxe.index("const T=["):luxe.index("$('list').innerHTML")]
lst=luxe[luxe.index("$('list').innerHTML"):luxe.index("const E=[")]
form=luxe[luxe.index('<div class="duo">'):luxe.index('<a class="b" href="https://www.instagram')]
resa=luxe[luxe.index('<ol class="st">'):luxe.index('</section>\n</main>')]
html='''<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Hair by SD Genève</title>
<meta name="description" content="Hair by SD à Genève : extensions weft et medusa weft, lissages, soins botox et formations. Choisis ta teinte et ta longueur, regarde le prix et réserve en ligne.">
<meta property="og:title" content="Hair by SD Genève"><meta property="og:description" content="Extensions, lissages et soins botox à Genève. Prix et réservation en ligne.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600&family=Pinyon+Script&family=Figtree:wght@400;500;600&display=swap">
<style>
:root{color-scheme:light;--nu:url(@NU@);--ce:url(@CER@);--wall:#fdf7f2;--sand:#fae7e5;--gl:linear-gradient(105deg,#2b0610,#7c1230 24%,#b01c48 42%,#6a0f29 60%,#3a0815 78%,#8d1638);--wine:#5a0f22;--ink:#3a1219;--soft:#7a555a;--line:#ecc9c6;--d:Cinzel,Optima,Georgia,serif;--sc:'Pinyon Script','Snell Roundhand',cursive;--s:Figtree,"Helvetica Neue",Arial,sans-serif;--or:linear-gradient(100deg,#f3c3cb,#fbdfe3 22%,#f1bcc6 45%,#fadbe0 68%,#f0b9c3)}
*{box-sizing:border-box;min-width:0}html{scroll-padding-top:104px}
main{overflow-x:clip}body{margin:0;background:var(--wall);color:var(--ink);font:17px/1.6 var(--s);overflow-x:clip}
h1,h2,h3,p,ul,ol,dl,dd{margin:0;padding:0}ul,ol{list-style:none}a{color:inherit}button{font:inherit;color:inherit}
h1,h2,h3{font-family:var(--d);font-weight:400;text-wrap:balance}
h2{font-size:clamp(29px,3.7vw,48px);line-height:1.18}h3{font-size:21px;line-height:1.25}
:focus-visible{outline:2px solid var(--wine);outline-offset:4px}
.w{max-width:1240px;margin:auto;padding-inline:max(20px,5vw)}section{padding-block:clamp(72px,10vw,140px)}
.b{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:12px 32px;border:0;border-radius:99px;background:var(--gl) 0/130% 100%;box-shadow:inset 0 1px 1px #ffc6d366,0 6px 16px #7c123033;color:#fff8f4;font:500 16px/1.2 var(--s);text-decoration:none;text-align:center;cursor:pointer}.b:hover{background-position:60% 0}
.t{display:inline-flex;align-items:center;min-height:48px;text-underline-offset:7px;text-decoration-thickness:1px}.t:hover{color:#8d1434}
.p{color:var(--soft);max-width:36em}
.w>h2,.menu>h2,.soix h2{font-weight:600;width:fit-content;background:var(--gl);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}
#reserver .w>h2::before{content:"";display:block;width:76px;height:77px;margin-bottom:12px;background:var(--ce) 0/contain no-repeat}
.pan{border-radius:26px;border:1px solid #f0d3cf;box-shadow:0 0 0 5px var(--wall),0 0 0 6px #f0d3cf,inset 2px 2px 3px #fff,inset -1px -1px 3px #efd5d1,3px 3px 7px #e3b7b244}
nav{position:sticky;top:0;z-index:9;background:var(--wall);display:flex;align-items:center;gap:34px;padding:12px max(20px,5vw)}
nav a{text-decoration:none;font-size:16px;padding:11px 0;white-space:nowrap}nav a:hover{color:#8d1434}nav .lg{margin-right:auto;padding:0}.lg img{display:block;width:auto;height:66px}nav .b{min-height:46px;padding:10px 26px}nav .b:hover{color:#fff}
/* boutique */
.shop{padding:26px max(20px,4vw) 90px;display:grid;grid-template-columns:minmax(0,33fr) minmax(0,67fr);gap:clamp(28px,4.4vw,72px);align-items:center;max-width:1480px;margin:auto}
.sign img{display:block;width:100%;max-width:430px;height:auto;margin:auto}
.wall{padding:clamp(26px,3.2vw,50px) clamp(20px,2.6vw,42px)}.wall h2,.tx h2,.pan h3,.st h3,.end h3{font-weight:500}.wall h2{font-size:clamp(23px,2.1vw,30px);line-height:1.3;margin:28px 0 14px;color:var(--wine)}.wall .b{margin-top:28px;width:100%}.wall .t{margin-top:8px}
.vit{position:relative;padding:11px;background:var(--or);box-shadow:0 26px 50px 4px #b0606a2b;perspective:1900px}
.in{background:linear-gradient(90deg,#e9c0ba 0,transparent 3% 97%,#e9c0ba),#fae5e1;overflow:hidden}
.sh{position:relative;display:grid;grid-template-columns:repeat(var(--n),minmax(0,1fr));padding:20px 14px 0;background:linear-gradient(#fffaf7,#fff0ec 7%,#fadeda 45%,#edc3be)}
.m{position:relative;display:flex;flex-direction:column;align-items:center;padding:0;background:none;border:0;cursor:pointer;text-decoration:none}
.m img{height:var(--h);width:auto;max-width:none;margin-inline:-20%;display:block;filter:drop-shadow(12px 10px 9px #8a3d4a4d);transition:transform .45s cubic-bezier(.2,.7,.2,1);transform-origin:50% 100%}
.m:hover img,.m:focus-visible img{transform:scale(1.05)}
.m span{position:relative;z-index:1;width:calc(100% + 28px);margin-inline:-14px;flex:1;padding:9px 4px 11px;text-align:center;font-size:15px;line-height:1.3;background:#fff9f6;}
.m small{display:block;font-size:13px;color:var(--soft)}.m b{display:block;font:600 17px/1.3 var(--d);color:var(--wine)}
.rail{position:relative;display:flex;justify-content:space-between;padding:26px 18px 16px;background:linear-gradient(#fffaf7,#fff0ec 9%,#fadeda 50%,#edc3be)}
.rail::after{content:"";position:absolute;left:10px;right:10px;top:22px;height:7px;border-radius:9px;background:linear-gradient(#fbdfe3,#eba9b7 55%,#d98a9c)}
.k{position:relative;width:calc(100%/31);padding:12px 0 0;border:0;background:none;cursor:pointer}
.k::before{content:"";position:absolute;z-index:1;left:50%;top:0;width:11px;height:17px;border:2px solid #e39bab;border-radius:9px;transform:translateX(-50%)}
.k i{display:block;height:clamp(96px,11vw,158px);width:112%;margin-left:-6%;background:var(--nu) var(--x) 0/3000% 100%;-webkit-mask:var(--tr);mask:var(--tr);filter:brightness(1.06)}
.k::after{content:"";position:absolute;left:50%;top:14px;width:46%;height:7px;transform:translateX(-50%);background:linear-gradient(90deg,#e39bab,#fbdfe3 40%,#e39bab)}
.k:hover{transform:translateY(4px)}
.door{position:absolute;z-index:3;top:0;bottom:0;width:50%;border:11px solid;border-image:var(--or) 1;background:linear-gradient(115deg,#ffffff2e 20%,#ffffff85 32%,#ffffff1f 42%,#ffffff40 70%,#ffffff14);pointer-events:none}
.door::after{content:"";position:absolute;top:40%;height:20%;width:11px;border-radius:8px;background:var(--or);box-shadow:3px 4px 8px #4a0a1c55}
.door.l{left:0;transform-origin:0 50%}.door.l::after{right:12px}.door.r{right:0;transform-origin:100% 50%}.door.r::after{left:12px}
@keyframes ol{60%{opacity:1}to{transform:rotateY(-104deg);opacity:0;visibility:hidden}}@keyframes or{60%{opacity:1}to{transform:rotateY(104deg);opacity:0;visibility:hidden}}
.door.l{animation:ol 2s .7s cubic-bezier(.6,0,.3,1) both}.door.r{animation:or 2s .7s cubic-bezier(.6,0,.3,1) both}
/* 60 */
.soix{position:relative;background:var(--sand);text-align:center;padding-block:clamp(70px,8vw,110px)}.soix h2{margin:14px auto 0;font-size:clamp(27px,3.6vw,46px)}.soix .ce{width:clamp(120px,13vw,170px);height:auto;display:block;margin:auto}.soix .sc{font:400 clamp(40px,4.6vw,62px)/1.15 var(--sc);color:#97193c;margin-top:6px}
.soix,#formations{position:relative}.soix::before,.soix::after,#formations::before,#formations::after{content:"";position:absolute;left:0;right:0;height:14px;background:radial-gradient(circle at 14px 0,var(--sand) 13.5px,transparent 14px) 0 0/28px 14px}.soix::before,#formations::before{bottom:100%;transform:scaleY(-1)}.soix::after,#formations::after{top:100%}
.sw{display:grid;grid-template-columns:repeat(11,minmax(0,1fr));gap:18px 12px}
.sw button{padding:0;border:0;background:none;cursor:pointer;font-size:16px;font-weight:500;line-height:1.2}
.sw i{border-radius:12px;display:block;height:var(--sh,150px);margin-bottom:9px;background:var(--nu) var(--x) 0/3000% 100%}
.sw button:hover i{box-shadow:0 0 0 2px var(--sand),0 0 0 4px #b01c48}.sw [aria-pressed=true] i{box-shadow:0 0 0 3px var(--wall),0 0 0 5px var(--wine)}
/* offre */
.of{text-align:center;padding-block:clamp(48px,6vw,80px) clamp(62px,7vw,94px)}.of .am{font:600 clamp(44px,6vw,72px)/1.1 var(--d);color:#97193c}.of .sc{font:400 clamp(38px,4.4vw,58px)/1.15 var(--sc);color:#97193c}.of .p{max-width:56ch;margin:14px auto 24px}.ofl{color:#97193c!important;font-weight:600}
/* prestations */
.menu{max-width:900px}.menu .p{margin-top:12px}.list{margin-top:34px}
details{border-top:1px solid var(--line)}details:last-child{border-bottom:1px solid var(--line)}
summary{display:flex;align-items:baseline;gap:16px;padding:21px 0;cursor:pointer;list-style:none}summary::-webkit-details-marker{display:none}
summary h3{flex:0 1 auto;margin-right:auto;font-size:clamp(19px,2.1vw,25px)}summary span{color:var(--soft);white-space:nowrap}summary::after{content:"+";font:400 26px/1 var(--s);width:20px;text-align:center;color:var(--wine)}[open]>summary::after{content:"–"}
details .in{background:none;overflow:visible;padding:0 0 28px}.in>p{color:var(--soft);margin-bottom:14px}
.r{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 20px;padding:12px 0}.r small{font-size:15px;color:var(--soft);margin-left:8px;white-space:nowrap}.r b{justify-self:start;font:600 18px/1.35 var(--d)}.r b,.m b,summary h3{background:linear-gradient(105deg,#3a0815,#8d1638 30%,#c02350 50%,#8d1638 70%,#4a0a1c);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}.r b small{font-family:var(--s);font-weight:400;-webkit-text-fill-color:var(--soft)}summary h3{font-weight:600}.m b{width:calc(100% + 1.4em);margin-inline:-.7em;background-image:linear-gradient(105deg,#3a0815 12%,#8d1638 36%,#c02350 50%,#8d1638 64%,#4a0a1c 88%);font-weight:600}.r b{padding-right:1.5em;margin-right:-1.5em}.r>span,.r dd{color:var(--soft);white-space:nowrap}
.r dl{grid-column:1/-1;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.r dt{font-size:14px;color:var(--soft)}
#formations{background:var(--sand)}.duo{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,4vw,60px);margin:52px 0 48px}.duo>div{border-radius:26px;padding:clamp(24px,3.4vw,48px);background:var(--wall)}.duo p{margin-top:14px;color:var(--soft)}.duo .pp{font-size:20px;color:var(--wine)}
.st{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(28px,5vw,72px);margin:46px 0 72px}.st p{margin-top:10px;color:var(--soft)}
.end{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(40px,8vw,120px);border-top:1px solid var(--line);padding-top:48px}.end li{margin-top:12px;color:var(--soft)}.end .b{margin-top:32px}.end dt{font-size:15px;color:var(--soft)}.end dd{font:400 20px/1.35 var(--d);margin-bottom:18px}
@keyframes ho{40%{transform:scale(1.07)}}@media(prefers-reduced-motion:no-preference){#extensions:target #s1 img{animation:ho .9s .35s ease-in-out}}
/* shop */
#shop .w>.p{margin-top:12px}.bro{max-width:620px;margin:44px auto 0;text-align:center}.bi{display:grid;height:clamp(340px,40vw,500px);padding:30px 16px;border-radius:26px;background:radial-gradient(ellipse 70% 60% at 50% 40%,#fffaf6,transparent),linear-gradient(#fff0eb,#f1c9c4)}.bi div{grid-area:1/1;min-height:0;display:flex;justify-content:center;align-items:center;gap:7%;transition:opacity .35s,visibility .35s}.bi .off{opacity:0;visibility:hidden}.bc{display:flex;justify-content:center;gap:10px;margin-top:20px}.bc button{display:flex;align-items:center;gap:10px;min-height:48px;padding:6px 22px 6px 12px;border:0;border-radius:99px;background:none;cursor:pointer;font-weight:500}.bc i{width:28px;height:28px;border-radius:50%;background:#dba0ae}.bc button+button i{background:#1d1b1d}.bc button:hover{background:#fae7e580}.bc [aria-pressed=true]{background:var(--sand)}.bc [aria-pressed=true] i{box-shadow:0 0 0 3px var(--wall),0 0 0 5px var(--wine)}@media(prefers-reduced-motion:reduce){.bi div{transition:none}}.bi img{height:100%;width:auto;filter:drop-shadow(10px 12px 9px #8a3d4a4d)}.bro h3{margin-top:22px;font-size:24px;font-weight:600;color:var(--wine)}.bro .pp{font-size:21px;font-weight:500;margin:4px 0 16px}
.pdt{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(28px,4vw,56px);margin:44px 0 clamp(64px,8vw,110px)}@media(max-width:760px){.pdt{grid-template-columns:1fr}}
.pv{position:relative;aspect-ratio:2/3;border-radius:26px;overflow:hidden;background:radial-gradient(ellipse 62% 56% at 50% 36%,#ffe8ea,#f0b0c0)}.pv canvas{width:100%;height:100%;display:block}.pv .v{inset:3% 0 auto;height:94%}.pv .st{position:absolute;right:14px;bottom:14px;width:34%;height:auto;aspect-ratio:1;border:4px solid #fff8f4;border-radius:18px;box-shadow:0 6px 16px #7c123044}.pv [hidden]{display:none}
.pdt h3,.sb{font-size:26px;font-weight:600;color:var(--wine)}.pdt h3{margin-top:22px}.pdt .lab{font-weight:600;margin:16px 0 8px}.pdt .ch button{flex:0 1 auto}.pdt .sw{--sh:58px;grid-template-columns:repeat(auto-fill,minmax(50px,1fr));gap:12px 9px;margin-top:14px;min-height:178px;align-content:start}.pdt .sw button{font-size:14px}.pdt .sw i{margin-bottom:7px}.pn{font-weight:500;margin:-8px 0 16px}.pdt .fine{margin-top:12px}.pdt .pp{font:400 40px/1.15 var(--s);letter-spacing:-.02em;color:var(--wine);margin:20px 0 14px}
/* fiche */
dialog{width:min(1120px,calc(100vw - 20px));max-width:none;max-height:calc(100vh - 20px);max-height:calc(100dvh - 20px);padding:0;border:9px solid;border-image:var(--or) 1;background:var(--wall);color:var(--ink);overflow:auto}
dialog::backdrop{background:#3a1219b3}.fi{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1fr)}
.look{position:relative;min-height:640px;background:radial-gradient(ellipse 70% 55% at 50% 34%,#fffaf6,transparent),linear-gradient(#fff0eb,#f1c9c4 80%);overflow:hidden}
.look::after{content:"";position:absolute;left:18%;right:18%;bottom:0;height:78px;border-radius:26px 26px 0 0;background:linear-gradient(#a01a42,#6a0f29 16%,#3a0815);box-shadow:0 -4px 30px #a07a4466}
.v{position:absolute;z-index:2;left:0;bottom:56px;width:100%;height:calc(100% - 78px);touch-action:pan-y;cursor:grab}.v:active{cursor:grabbing}.v.st{object-fit:contain}
.tip{position:absolute;z-index:3;inset:auto 0 16px;text-align:center;font-size:14px;color:#fff3e4;pointer-events:none}
.tx{padding:clamp(20px,3vw,40px);align-self:center}.tx h2{font-size:clamp(28px,3vw,38px);padding-right:44px}.pr{font:400 clamp(38px,4.2vw,52px)/1.15 var(--s);letter-spacing:-.02em;color:var(--wine);margin:6px 0 2px}.pr small{display:block;font:500 17px/1.4 var(--s);letter-spacing:0}.tx .lab{font-weight:600;margin:20px 0 9px}
.ch{display:flex;flex-wrap:wrap;gap:8px}.ch button{border-radius:99px;flex:1 1 auto;min-height:48px;padding:6px 14px;border:1px solid #dfa9a8;background:none;cursor:pointer;font-weight:500;line-height:1.25}.ch small{display:block;font-weight:400;font-size:14px}.ch button:hover{border-color:var(--wine)}.ch [aria-pressed=true]{background:var(--wine);border-color:var(--wine);color:#fff8ee}
.tx .sw{--sh:62px;grid-template-columns:repeat(auto-fill,minmax(54px,1fr));gap:12px 9px;margin-top:14px}.tx .sw button{font-size:14px}.tx .sw i{margin-bottom:7px}
.tx .b{width:100%;margin:22px 0 10px}.fine{font-size:14px;color:var(--soft)}[hidden]{display:none!important}
#x{position:absolute;z-index:4;top:12px;right:12px;width:46px;height:46px;border:0;border-radius:50%;background:var(--sand);font-size:24px;cursor:pointer}
@media(max-width:980px){.shop{grid-template-columns:1fr;padding-top:12px}.vit{margin-inline:10px}}
@media(max-width:860px){html{scroll-padding-top:120px}nav{flex-wrap:wrap;gap:0;padding:8px 12px 2px}nav .lg img{height:52px}nav .b{min-height:44px;padding:8px 22px}nav::before{content:"";order:1;flex:0 0 100%}nav a:not(.lg,.b){order:1;flex:1 1 auto;text-align:center;font-size:clamp(12px,3.6vw,15px);font-weight:500;color:var(--wine);padding:12px 0}.duo,.st,.end{grid-template-columns:1fr}}
@media(max-width:680px){.bi{height:400px}}
@media(max-width:560px){html{scroll-padding-top:138px}nav{padding-bottom:6px}nav a:not(.lg,.b){flex:0 0 33.33%;font-size:15px;padding:7px 0}}
@media(max-width:680px){.wall{padding:24px 18px;text-align:center}.lg img{height:54px}.sign img{max-width:310px}.vit{padding:8px;margin-inline:0}.sh{padding-inline:4px}.sh.q{--n:2!important}.m span{width:calc(100% + 8px);margin-inline:-4px;font-size:14px}.m b{font-size:14px}.rail{overflow-x:auto;justify-content:flex-start;scrollbar-width:thin}.rail::after{right:auto;width:1140px}.k{flex:0 0 37px}.k i{height:150px}
.fi{grid-template-columns:1fr}.look{position:sticky;top:0;z-index:3;min-height:0;height:min(40vh,360px)}#x{position:fixed;top:24px;right:24px}.look::after{height:58px}.v{bottom:40px;height:calc(100% - 52px)}.tip{bottom:8px}.sw{grid-template-columns:repeat(auto-fill,minmax(58px,1fr))}.sw{--sh:120px}.r dt{font-size:13px}.tx .ch button{flex:1 0 28%}}
@media(max-width:374px){.r dl{grid-template-columns:1fr 1fr}}
@media(prefers-reduced-motion:reduce){.door{display:none}.m img{transition:none}}
@media(prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
</style></head><body>
<nav aria-label="Menu"><a class="lg" href="#accueil"><img src="@LOGC@" alt="Hair by SD, accueil" width="921" height="421"></a><a href="#extensions">Extensions</a><a href="#lissages">Lissages</a><a href="#botox">Soins botox</a><a href="#couleurs">Couleurs</a><a href="#formations">Formations</a><a href="#shop">Shop</a><a class="b" href="#reserver">Réserver</a></nav>
<main>
<section class="shop" id="accueil"><div class="wall pan"><h1 class="sign"><img src="@LOGC@" alt="Hair by SD" width="921" height="421"></h1><h2>Extensions, lissages et soins botox à Genève</h2><p class="p">Touche un mannequin pour choisir ta couleur et ta longueur.</p><button class="b" id="go">Choisir mes extensions</button><a class="t" href="#prestations">Voir tous les tarifs</a></div>
<div class="vit" id="extensions"><div class="in"><div class="sh" id="s1" style="--n:3;--h:clamp(150px,20vw,290px)"></div><div class="sh q" id="s2" style="--n:4;--h:clamp(150px,15vw,215px)"></div><div class="rail" id="rail" aria-label="Les 30 teintes d'extensions"></div></div><div class="door l"></div><div class="door r"></div></div></section>
<section class="of" id="offre" hidden><div class="w"><h2 class="am" style="background:none;-webkit-text-fill-color:currentColor;margin-inline:auto">−50 CHF</h2><p class="sc">sur ton lissage</p><p class="p">Pour tout rendez-vous pris entre le 20 et le 28 décembre. Toute longueur, toute épaisseur, tout type de cheveux. Acompte obligatoire à la réservation.</p><a class="b" href="https://calendly.com/hairbysd-lissage-extension-geneve/lissage">Réserver mon lissage</a></div></section>
<section class="soix"><div class="w"><img class="ce" src="@CER@" alt=""><h2 style="width:auto">60 teintes d'extensions</h2><p class="sc">disponibles sur place</p></div></section>
<section id="prestations"><div class="w"><div class="menu"><h2>Tarifs</h2><p class="p">Prix en francs suisses. Courts : à la mâchoire. Mi-longs : aux épaules. Longs : à la poitrine. Extra-longs : sous la poitrine.</p><div class="list" id="list"></div></div></div></section>
<section id="formations"><div class="w"><h2>Formations</h2>@FORM@<a class="b" href="https://www.instagram.com/hairbysd/">Choisir mes dates sur Instagram</a></div></section>
<section id="shop"><div class="w"><h2>Shop</h2><p class="p">Ponytails et extensions à clips, sur commande. Choisis ta couleur et ta longueur, puis paie en ligne.</p>
<div class="pdt">@PDT@</div>
<h3 class="sb">Les brosses Hair by SD</h3><p class="p">À commander en ligne et à retirer au salon.</p><div class="bro"><div class="bi" id="bi"><div><img src="@BRA@" alt="Brosse rose avec le logo Hair by SD" loading="lazy"><img src="@BRD@" alt="Brosse rose, côté picots" loading="lazy"></div>
<div class="off"><img src="@BRB@" alt="Brosse noire avec le logo Hair by SD" loading="lazy"><img src="@BRC@" alt="Brosse noire, côté picots" loading="lazy"></div></div>
<div class="bc" id="bc" role="group" aria-label="Couleur de la brosse"><button type="button" aria-pressed="true"><i></i>Rose</button><button type="button" aria-pressed="false"><i></i>Noir</button></div>
<h3 id="bn" aria-live="polite">Brosse rose</h3><p class="pp">15 CHF</p><a class="b" id="bl" href="https://buy.stripe.com/4gM6oG7nKapp1NNgIS3wQ0z">Commander en ligne</a></div></div></section>
<section id="reserver"><div class="w"><h2>Réserver</h2>@RESA@</section>
</main>
<dialog id="dlg" aria-labelledby="dn"><button id="x" aria-label="Fermer">×</button><div class="fi"><div class="look"><canvas class="v" id="dc" role="img" aria-label="Mannequin avec la couleur et la longueur choisies"></canvas><span class="tip">Glisse pour la faire pivoter</span></div><div class="tx"><h2 id="dn"></h2><div aria-live="polite"><p class="pr" id="dp"></p><p id="dd"></p></div><div id="co"><p class="lab">Couleur</p><div class="ch" id="fa"></div><div class="sw" id="ds"></div></div><div id="lw"><p class="lab" id="ll">Longueur</p><div class="ch" id="lo"></div></div><a class="b" id="db"></a><p class="fine" id="df"></p></div></div></dialog>
<script>const SHOP=@SHOP@,IMG=@IMG@,SH=@SH@;{
const $=i=>document.getElementById(i),C='https://calendly.com/hairbysd-lissage-extension-geneve/',L=['Courts','Mi-longs','Longs','Extra-longs'],H=['à la mâchoire','aux épaules','à la poitrine','sous la poitrine'],CUT=[.315,.452,.61,.852];
const F={f:{n:'Foncés',v:'brushing',p:[480,510,550,590,620,650],d:1},c:{n:'Clairs',v:'light',p:[530,550,580,620,650,680],d:13},o:{n:'Ombrés',v:'extensions',p:[550,580,610,650,680,710],d:26}};
const M=[{n:'Lissage indien',p:[180,200,230,250],k:'indien',u:'lissage',t:'Durée : environ 4 h'},{n:'Lissage spiruline',p:[200,230,260,280],k:'spiruline',u:'lissage',t:'Durée : environ 4 h'},{n:'Lissage Ruby',p:[220,250,280,300],k:'ruby',u:'lissage',t:'Durée : environ 4 h'},{n:'Botox lissant',p:[150],k:'botox',u:'soin',t:'Même prix pour toutes les longueurs. Durée : 3 h 30'}];
@MUSE@
const x=i=>`--x:${i/29*100}%`,ph=(k,n)=>`<img src="${IMG['v-'+k]}" alt="" width="540" height="701">`;
$('s1').innerHTML=Object.entries(F).map(([k,f])=>`<button class="m" data-f="${k}">${ph(f.v)}<span><b>${f.n}</b>Dès ${f.p[0]} CHF${k==='f'?'':'<small>(devis au salon)</small>'}</span></button>`).join('');
$('s2').innerHTML=M.map((m,i)=>`<button class="m" data-m="${i}">${ph(m.k)}<span><b>${m.n}</b>${m.p[1]?'Dès ':''}${m.p[0]} CHF</span></button>`).join('');
$('rail').innerHTML=SH.map((s,i)=>`<button class="k" data-s="${i}" style="${x(i)}" aria-label="Teinte ${s[1]}"><i></i></button>`).join('');
const sw=f=>SH.map((s,i)=>s[0]===f?`<button data-s="${i}" style="${x(i)}"><i></i>${s[1]}</button>`:'').join('');
const OF=Date.now()<Date.parse('2026-12-28T23:59:59+01:00');$('offre').hidden=!OF;
const DV=Muse($('dc')),D=$('dlg');let s=1,l=3,m=null,q=3,shown='';
const press=(b,i)=>[...b.children].forEach((e,j)=>e.setAttribute('aria-pressed',j===i));
[...$('bc').children].forEach((b,i)=>b.onclick=()=>{press($('bc'),i);[...$('bi').children].forEach((d,j)=>d.classList.toggle('off',j!==i));$('bn').textContent=['Brosse rose','Brosse noire'][i];$('bl').href=['https://buy.stripe.com/4gM6oG7nKapp1NNgIS3wQ0z','https://buy.stripe.com/8x2aEWgYk9ll1NNboy3wQ0A'][i]});
// ponytails et clips : prix de vente en CHF pour 150 g, par longueur
const PAY=@PAY@,PL=[45,50,55,60,65,70,80],PX={f:[335,340,360,375,395,410,460],c:[360,365,385,405,420,435,515],o:[365,370,390,415,425,440,525]};
const teindre=async cv=>{const im=await Promise.all([SHOP['ponytail-fond'],SHOP['ponytail-calques']].map(s=>{const i=new Image;i.src=s;return i.decode().then(()=>i)})),W=640,H=960,X=cv.getContext('2d',{willReadFrequently:true}),o=document.createElement('canvas');o.width=2*W;o.height=2*H;const Y=o.getContext('2d',{willReadFrequently:true});Y.drawImage(im[1],0,0);const K=Y.getImageData(0,0,2*W,2*H).data;X.drawImage(im[0],0,0,W,H);const F0=X.getImageData(0,0,W,H);
 return(a,b)=>{const D=new ImageData(new Uint8ClampedArray(F0.data),W,H),d=D.data;for(let y=0;y<H;y++)for(let x=0;x<W;x++){const p=(y*2*W+x)*4,al=K[p+(H*2*W+W)*4]/255;if(al<.02)continue;const s=K[p+H*2*W*4]/255,q=y*W*4+x*4,c=[0,1,2].map(k=>a[k]+(b[k]-a[k])*s),l=(c[0]+c[1]+c[2])/3,g=Math.pow(K[p]/110,1-.45*l),e=K[p+W*4]*.24*Math.max(0,1-l*2.2);for(let k=0;k<3;k++)d[q+k]=d[q+k]*(1-al)+Math.min(255,c[k]*255*g+e+3)*al}X.putImageData(D,0,0)}};
document.querySelectorAll('.pd').forEach(async d=>{const Q=s=>d.querySelector(s),fam=Q('.pf'),c=Q('.sw'),g=Q('.pl'),cv=Q('canvas'),pony=d.dataset.n==='Ponytail';let i=pony?2:1,j=3,f='',peindre=()=>{};
 fam.innerHTML=Object.entries(F).map(([k,v])=>`<button type="button" data-y="${v.d}">${v.n}</button>`).join('');g.innerHTML=PL.map(n=>`<button type="button">${n} cm</button>`).join('');
 const go=()=>{const s=SH[i];if(f!==s[0]){f=s[0];c.innerHTML=SH.map((z,n)=>z[0]===f?`<button type="button" data-t="${n}" style="${x(n)}"><i></i>${z[1]}</button>`:'').join('')}
  [...c.children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.t===i));press(fam,Object.keys(F).indexOf(f));press(g,j);Q('.pn').textContent='Teinte '+s[1]+', '+PL[j]+' cm';Q('.pp').textContent=PX[f][j]+' CHF';Q('.pay').href=PAY[pony?'ponytail':'clips'][f][j];Q('.pt').textContent='Sur la page de paiement, choisis la teinte '+s[1]+'.';cv.setAttribute('aria-label',d.dataset.n+', teinte '+s[1]);
  const z=Q('.st');if(z){z.hidden=f==='c'||f==='f'&&i>1;if(!z.hidden)z.src=SHOP[f==='f'?'clips-set-noir':'clips-set-balayage']}peindre()};
 fam.onclick=e=>{const b=e.target.closest('button');if(b){i=+b.dataset.y;go()}};c.onclick=e=>{const b=e.target.closest('button');if(b){i=+b.dataset.t;go()}};[...g.children].forEach((b,n)=>b.onclick=()=>{j=n;go()});go();
 if(pony){const T=await teindre(cv);peindre=()=>T(SH[i][2],SH[i][3])}else{const V=Muse(cv);V.show('light');peindre=()=>{V.tint(SH[i][2],SH[i][3]);V.cut(.55+Math.min(j,5.6)/5*.302)}}peindre()});
$('fa').innerHTML=Object.entries(F).map(([k,f])=>`<button data-d="${f.d}">${f.n}</button>`).join('');
const paint=now=>{const e=!m,f=F[SH[s][0]];$('co').hidden=!e;$('lw').hidden=!e&&m.p.length<2;
 if(e){$('dn').textContent='Extensions '+SH[s][1];const u=SH[s][0]==='f';$('dp').innerHTML=f.p[l]+' CHF'+(u?'':'<small>(devis au salon)</small>');$('dd').textContent=`${f.n}, ${45+l*5} cm, 200 g, pose incluse`;$('db').href=u?C+'extensions-weft-medusa-weft-meches-incluses':'@DEV@';$('db').textContent=u?'Réserver mes extensions':'Prendre rendez-vous sur Instagram';$('df').textContent=(u?'Indique le numéro de ta teinte dans la réservation. Acompte de 250 CHF (payé 270 € par carte), déduit du prix final.':'Pour les blonds et les ombrés, passe au salon faire ton devis sur place. Écris-moi avec le numéro de ta teinte.')+' 60 teintes disponibles au salon.';
  if($('ds').dataset.f!==SH[s][0]){$('ds').dataset.f=SH[s][0];$('ds').innerHTML=sw(SH[s][0])}[...$('ds').children].forEach(b=>b.setAttribute('aria-pressed',+b.dataset.s===s));press($('fa'),Object.keys(F).indexOf(SH[s][0]));DV.tint(SH[s][2],SH[s][3]);DV.cut(.55+l/5*.302,now)}
 else{$('dn').textContent=m.n;$('dp').textContent=(m.p[q]??m.p[0])+' CHF';$('dd').innerHTML=m.t+(OF&&m.u==='lissage'?'<br><span class="ofl">Offre du 20 au 28 décembre : 50 CHF déduits du prix affiché, le jour de ton rendez-vous.</span>':'');$('db').href=C+m.u;$('db').textContent='Réserver ce rendez-vous';$('df').textContent='Acompte de 20 CHF (payé 21 € par carte), déduit du prix final.';DV.tint();DV.cut(m.p[1]?CUT[q]:CUT[3],now)}
 const o=e?'e':'m';if($('lo').dataset.o!==o){$('lo').dataset.o=o;$('lo').innerHTML=e?[45,50,55,60,65,70].map((c,i)=>`<button data-l="${i}">${c} cm</button>`).join(''):L.map((n,i)=>`<button data-l="${i}">${n}<small>${H[i]}</small></button>`).join('')}press($('lo'),e?l:q);
 const k=e?'light':m.k;if(shown!==k){shown=k;DV.show(k)}};
const open=()=>{paint(1);DV.reset();if(!D.open)D.showModal();D.scrollTop=0};
document.onclick=e=>{const b=e.target.closest('button');if(e.target===D||b?.id==='x')return D.close();if(!b)return;const d=b.dataset;
 if(d.f){m=null;s=F[d.f].d;open()}else if(d.m){m=M[d.m];q=m.k==='spiruline'?2:3;open()}else if(d.s){m=null;s=+d.s;D.open?paint():open()}else if(d.d){s=+d.d;paint()}else if(d.l){m?q=+d.l:l=+d.l;paint()}else if(b.id==='go'){m=null;open()}};
@T@@LST@
const DT=[...$('list').querySelectorAll('details')].filter(d=>d.id=({'Lissages':'lissages','Soins botox':'botox','Couleurs':'couleurs'})[d.querySelector('h3').textContent.trim()]||'');
const vl=h=>{const t=DT.find(d=>'#'+d.id===h);if(t)DT.forEach(d=>d.open=d===t);return t};addEventListener('hashchange',()=>vl(location.hash)?.scrollIntoView());vl(location.hash)?.scrollIntoView();
document.querySelectorAll('nav a').forEach(a=>a.addEventListener('click',()=>vl(a.hash)));
}</script></body></html>'''
tr="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 200' preserveAspectRatio='none'%3E%3Cpath d='M12 0H28C29 22 38 34 38 78L36 196 32 192 28 199 24 194 20 200 16 194 12 199 8 192 4 196 2 78C2 34 11 22 12 0Z'/%3E%3C/svg%3E\") 0 0/100% 100%"
sh=json.load(open(S+'sh.json'))
for a,b in {'PDT':PDT,'PAY':json.dumps(json.load(open('source/paiements.json')),separators=(',',':')),'SHOP':json.dumps(SHOP),'NU':uri(S+'nuancier.jpg','jpeg')+");--tr:"+tr[:-0 or None]+";--zz:url(",'FORM':form.replace('<div><h3>','<div class="pan"><h3>'),'RESA':resa,'CER':uri(S+'cerise.webp','webp'),'LOGC':uri(S+'logoC.webp','webp'),'BRA':uri(S+'brosse-rose.webp','webp'),'BRD':uri(S+'brosse-rose-picots.webp','webp'),'BRB':uri(S+'brosse-noire.webp','webp'),'BRC':uri(S+'brosse-noire-picots.webp','webp'),'DEV':'https://www.instagram.com/hairbysd/','IMG':json.dumps(IMG),'SH':json.dumps(sh),'MUSE':muse,'T':T,'LST':lst}.items():html=html.replace('@'+a+'@',b)
for a,b in {"20 €, ou 270 € (environ 250 CHF) pour des extensions avec mèches.":"20 CHF (payé 21 € par carte), ou 250 CHF (payé 270 €) pour des extensions avec mèches.","<dd>${v}</dd>":"<dd>${v} CHF</dd>","<span>${p}</span>":"<span>${p}${+p?' CHF':''}</span>","7 jours sur 7, de 10 h à 22 h":"Sur rendez-vous, 7 jours sur 7, de 10 h à 22 h"}.items():
 assert html.count(a)==1,a;html=html.replace(a,b)
assert not re.search(r'@[A-Z]+@',html);open('index.html','w').write(html);print(len(html)//1024,'Ko')
