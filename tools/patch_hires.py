# Hi-res previews: big previews (shop cards, locker stage, pop-ups; scale >= 2) draw Wren into a
# scratch canvas at the preview's own scale, so hand-written renderers can place half-pixels.
# Classic primitives still round to whole logical pixels, so un-converted items look identical.
# In-game Wren is never touched (HIRES is only set inside pvDraw).
# Rarity rule (TIER): r0-1 plain shape, r2 detail anim, r3+ glow/rings, r4+ shimmer, r5 hue.
# Renderers are wrapped by reassignment; patch_cosx.py (the classic renderers) is not edited.

HIRES_JS = r"""
/* ============================== HI-RES PREVIEWS (tools/patch_hires.py) ============================== */
let HIRES=0;const SC2=mk(384,336),SL2=mk(384,336),SR2=mk(384,336);
function hiOn(){return META.hires!==false}
/* sub-pixel primitives: coordinates in logical px, snapped to the 1/HIRES grid */
const hq=v=>Math.round(v*HIRES)/HIRES;
function hrc(g,x,y,w,h,c){const u=1/HIRES;g.fillStyle=c;g.fillRect(hq(x),hq(y),Math.max(u,hq(w)),Math.max(u,hq(h)))}
function hpx(g,x,y,c,s=.5){hrc(g,x-s/2,y-s/2,s,s,c)}
function hln(g,x0,y0,x1,y1,c,t=.5){const F=HIRES;let a=Math.round(x0*F),b=Math.round(y0*F);const A=Math.round(x1*F),B=Math.round(y1*F),T=Math.max(1,Math.round(t*F)),o=Math.floor(T/2),dx=Math.abs(A-a),dy=-Math.abs(B-b),sx=a<A?1:-1,sy=b<B?1:-1;let e=dx+dy;g.fillStyle=c;
 for(let i=0;i<900;i++){g.fillRect((a-o)/F,(b-o)/F,T/F,T/F);if(a===A&&b===B)break;const e2=2*e;if(e2>=dy){e+=dy;a+=sx}if(e2<=dx){e+=dx;b+=sy}}}
function hdisc(g,cx,cy,r,c){const F=HIRES,R2=Math.round(r*F),X=Math.round(cx*F),Y=Math.round(cy*F);g.fillStyle=c;for(let y=-R2;y<=R2;y++){const w=Math.round(Math.sqrt(Math.max(0,R2*R2-y*y+R2*.6)));g.fillRect((X-w)/F,(Y+y)/F,(w*2+1)/F,1/F)}}
function hpoly(g,pts,c,t){for(let i=0;i<pts.length-1;i++)hln(g,pts[i][0],pts[i][1],pts[i+1][0],pts[i+1][1],c,t)}

function vol2(w,h,rim,F){const r=SR2.x,g=SC2.x,o=Math.max(1,Math.round(F/2));
 const pass=(dx,dy,col,a)=>{r.globalCompositeOperation='source-over';r.clearRect(0,0,w,h);r.drawImage(SC2,0,0,w,h,0,0,w,h);r.globalCompositeOperation='source-in';r.fillStyle=col;r.fillRect(0,0,w,h);
  r.globalCompositeOperation='destination-out';r.drawImage(SC2,0,0,w,h,dx,dy,w,h);g.globalAlpha=a;g.globalCompositeOperation='source-atop';g.drawImage(SR2,0,0,w,h,0,0,w,h);g.globalAlpha=1;g.globalCompositeOperation='source-over'};
 pass(0,o,'#fff2d8',.24);pass(0,-o,'#08040e',.34);pass(o,0,'#08040e',.14);if(rim)pass(-o,0,rim,.55)}
const blit1=blit;
blit=function(w,h,pvx,pvy,fn,X,Y,o={}){if(!HIRES)return blit1(w,h,pvx,pvy,fn,X,Y,o);
 if(o.ghost||o.dissolve){const F=HIRES;HIRES=0;blit1(w,h,pvx,pvy,fn,X,Y,Object.assign({},o,{skip:true}));HIRES=F}
 if(o.skip)return;
 const F=HIRES,W2=w*F,H2=h*F,g=SC2.x;g.setTransform(1,0,0,1,0,0);g.clearRect(0,0,W2,H2);g.save();g.setTransform(F,0,0,F,0,0);fn(g);g.restore();if(!o.flat)vol2(W2,H2,o.rim,F);
 const s=SL2.x;s.globalCompositeOperation='source-over';s.clearRect(0,0,W2,H2);s.drawImage(SC2,0,0,W2,H2,0,0,W2,H2);s.globalCompositeOperation='source-in';s.fillStyle=o.oc||'#140c18';s.fillRect(0,0,W2,H2);s.globalCompositeOperation='source-over';
 if(o.flash>0){g.globalCompositeOperation='source-atop';g.fillStyle=`rgba(255,255,255,${o.flash})`;g.fillRect(0,0,W2,H2);g.globalCompositeOperation='source-over'}
 ctx.save();ctx.translate(Math.round(X),Math.round(Y));if(o.rot)ctx.rotate(o.rot);if(o.flip)ctx.scale(-1,1);if(o.alpha!=null)ctx.globalAlpha=o.alpha;
 for(const[dx,dy]of OFS)ctx.drawImage(SL2,0,0,W2,H2,-pvx+dx,-pvy+dy,w,h);ctx.drawImage(SC2,0,0,W2,H2,-pvx,-pvy,w,h);ctx.restore()};

/* ---------------- melee ---------------- */
const HI_M={};
function hiRig(g,R2){const{hF,d,n}=R2,P=(k,o=0)=>[hF[0]+d[0]*k+n[0]*o,hF[1]+d[1]*k+n[1]*o];
 return{P,L:(k0,o0,k1,o1,col,w=.5)=>{const a=P(k0,o0),b=P(k1,o1);hln(g,a[0],a[1],b[0],b[1],col,w)},D:(k,o,col,s=.5)=>{const a=P(k,o);hpx(g,a[0],a[1],col,s)},C:(k,o,r,col)=>{const a=P(k,o);hdisc(g,a[0],a[1],r,col)}}}
HI_M.staff=(g,m,R2)=>{const{L,D,C}=hiRig(g,R2),c=m.c,wd=c[0],wD=c[1],wL=lit(c[0],.32),wS=shd(c[1],.7),br='#f0b85a',brD='#a8702c',brL='#fff0b0',lea='#6b3f26',leaL='#9a6040';
 L(-8,-.55,12.2,-.55,wS,1);L(-8,.45,12.2,.45,wD,1);L(-8,0,12.2,0,wd,.5);L(-8,.6,12,.6,wL,.5);
 for(const k of[-5.5,-2,4.5,8.5])L(k,-.5,k+.8,-.5,wD,.5);D(6.5,.1,wS);D(.5,.2,wS);
 for(let k=-1.5;k<=2.5;k+=.75){L(k,-1,k+.5,1,lea,.5);L(k+.25,-.6,k+.5,.6,leaL,.5)}
 for(const k of[-8,11.4]){L(k,-1.1,k,1.1,brD,.75);L(k+.25,-.9,k+.25,.9,br,.5);D(k+.25,.7,brL)}
 const arc=[];for(let a=-1.75;a<=2.95;a+=.22)arc.push([13+Math.cos(a)*1.5,1.85+Math.sin(a)*1.5]);
 const pt=q=>{const a=hiRig(g,R2).P(q[0],q[1]);return a};
 hpoly(g,arc.map(pt),wS,1.5);hpoly(g,arc.map(pt),wd,1);hpoly(g,arc.slice(0,9).map(q=>pt([q[0]-.25,q[1]-.3])),wL,.5);
 const e=arc[arc.length-1];C(e[0],e[1],.75,brD);D(e[0]-.2,e[1]-.2,br);D(e[0]-.35,e[1]-.35,brL);if(c[2])C(13,1.85,.6,c[2])};
HI_M.cutlass=(g,m,R2,t)=>{const{L,D,C,P}=hiRig(g,R2),c=m.c,st=c[0],stD=shd(c[0],.62),stM=shd(c[0],.82),gl=c[3],gr=c[1],grL=lit(c[1],.4),br=c[2],brD=shd(c[2],.65),brL=lit(c[2],.5);
 const cv=k=>Math.pow(Math.max(0,k-2)/10,2)*2.4;
 // blade: spine (+n) to edge (-n), tapering to the point
 for(let k=2;k<=12.5;k+=.25){const o=cv(k),wd=k>10.5?Math.max(.2,(12.5-k)/2*1.7):1.7;const a=P(k,o-wd*.55),b=P(k,o+wd*.45);hln(g,a[0],a[1],b[0],b[1],st,.5)}
 let pts=[];for(let k=2;k<=12.4;k+=.4)pts.push(P(k,cv(k)+(k>10.5?(12.5-k)/2*.77:.77)));hpoly(g,pts,stD,.5);
 pts=[];for(let k=3;k<=8.5;k+=.4)pts.push(P(k,cv(k)+.15));hpoly(g,pts,stM,.5);
 pts=[];for(let k=2.2;k<=12.3;k+=.4)pts.push(P(k,cv(k)-(k>10.5?(12.5-k)/2*.93:.93)));hpoly(g,pts,gl,.5);
 if(TIER(m)>=4){const g2=(GT*.9)%2;if(g2<1){const k=2.5+g2*9.5;D(k,cv(k)-.6,'#ffffff',1)}}
 // grip, wire wrap, pommel, guard, knucklebow
 L(-2.4,0,1.2,0,shd(gr,.7),1.5);L(-2.4,-.1,1.2,-.1,gr,1);for(let k=-2.2;k<=1;k+=.6)L(k,-.7,k+.35,.7,brD,.5);L(-2.2,-.45,1,-.45,grL,.5);
 C(-3,0,.95,brD);C(-3.1,-.1,.6,br);D(-3.3,-.35,brL);
 L(1.6,-2.6,1.6,2.6,brD,1);L(1.35,-2.4,1.35,2.4,br,.5);D(1.6,-2.8,br,.75);C(1.7,0,.8,br);D(1.5,-.3,brL);
 pts=[];for(let a=0;a<=Math.PI;a+=.2)pts.push(P(lerp(1.6,-3,a/Math.PI),2.5+Math.sin(a)*1.1-a/Math.PI*1.3));hpoly(g,pts,brD,.75);hpoly(g,pts.map(q=>[q[0],q[1]-.25]),brL,.5)};

/* ---------------- lantern ---------------- */
const HI_L={};
HI_L.brasslamp=(g,L,x,y,p)=>{x=Math.round(x);y=Math.round(y);const fr=L.fr,fr2=L.fr2,frL=lit(fr,.45),frD=shd(fr2,.7),t=GT,fk=Math.sin(t*31)>.2,f0=L.fl[0],f1=L.fl[1];
 const ring=[];for(let a=Math.PI*1.05;a<=Math.PI*1.95;a+=.2)ring.push([x+.25+Math.cos(a)*1.4,y-4.4+Math.sin(a)*1.4]);hpoly(g,ring,fr2,.5);
 hrc(g,x-.5,y-4.5,1.5,.5,fr);hrc(g,x-1.5,y-4,3.5,.5,fr);hrc(g,x-2.5,y-3.5,5.5,.5,fr);hrc(g,x-3,y-3,6.5,.5,fr2);hrc(g,x-1.5,y-4,1,.5,frL);hrc(g,x-2.5,y-3.5,1.5,.5,frL);
 hpx(g,x-1,y-3.75,frD);hpx(g,x+1,y-3.75,frD);
 // glass case with a warm fill and the flame inside
 hrc(g,x-2.5,y-2.5,5.5,6,frD);hrc(g,x-2,y-2.5,4.5,5.5,shd(L.gl,.78));hrc(g,x-1.5,y-2,3.5,4.5,L.gl);
 const fy=y+1.5;hrc(g,x-.5,fy-1,1.5,2,f1);hrc(g,x-.25,fy-2,1,1.5,f0);hpx(g,x+.25,fy-2.5+(fk?0:.5),'#ffffff');hpx(g,x+(fk?.75:-.25),fy-2,f0);hrc(g,x-.25,fy+.75,1,.5,'#5a3418');
 hln(g,x-1.75,y-1.5,x-1.25,y-2,'rgba(255,255,255,.75)',.5);hpx(g,x-1.75,y-.75,'rgba(255,255,255,.5)');
 for(const dx of[-2.5,2.5]){hrc(g,x+dx,y-2.5,.5,6,fr);hrc(g,x+dx,y-2.5,.5,.5,frL)}hrc(g,x-2.5,y+.5,5.5,.5,fr2);hrc(g,x-2,y+.5,1,.5,frL);
 hrc(g,x-3,y+3.5,6.5,.5,fr);hrc(g,x-2.5,y+4,5.5,.5,fr2);hrc(g,x-3,y+3.5,1.5,.5,frL);hpx(g,x-2,y+4.5,frD);hpx(g,x+2.5,y+4.5,frD)};

/* ---------------- feather wings (angel, phoenix, seraph) ---------------- */
function hiWing(g,ax,ay,B,fl,far){const c=B.c,c0=far?shd(c[0],.74):c[0],c1=far?shd(c[1],.74):c[1],cM=hx2(mixc(C(c0),C(c1),.35)),cE=shd(c1,.86),R=(a,r)=>[Math.cos(a)*r,Math.sin(a)*r];
 const e=R(-2.1+fl,8.5),E=[ax+e[0],ay+e[1]],t=R(-2.8+fl*1.25,10),T=[E[0]+t[0],E[1]+t[1]],bone=k=>k<.5?[lerp(ax,E[0],k*2),lerp(ay,E[1],k*2)]:[lerp(E[0],T[0],(k-.5)*2),lerp(E[1],T[1],(k-.5)*2)];
 // primaries: broad tapered blades, drawn tip-first so each overlaps the one outside it
 const N=11;for(let i=N;i>=0;i--){const k=i/N,P=bone(k),len=4+k*10,a=1.95+fl*.4-k*.55,Q=[P[0]+Math.cos(a)*len*.5-k*4,P[1]+Math.sin(a)*len];
  const S=12;for(let j=0;j<S;j++){const u=j/S,v=(j+1)/S,w=lerp(2.1,.7,u);hln(g,lerp(P[0],Q[0],u),lerp(P[1],Q[1],u),lerp(P[0],Q[0],v),lerp(P[1],Q[1],v),j>S-3?cE:(i%2?c0:cM),w)}
  hln(g,lerp(P[0],Q[0],.15)+.75,lerp(P[1],Q[1],.15)+.25,lerp(P[0],Q[0],.9)+.5,lerp(P[1],Q[1],.9),c1,.5);hpx(g,Q[0],Q[1]+.25,cE,.75)}
 // coverts: a scalloped row over the bone
 for(let i=9;i>=0;i--){const k=i/9*.92,P=bone(k),a=1.9+fl*.4-k*.5,r=1.1+k*.5,Q=[P[0]+Math.cos(a)*(1.6+k*1.6)-k,P[1]+Math.sin(a)*(1.6+k*1.6)];hdisc(g,Q[0]+.25,Q[1]+.5,r,c1);hdisc(g,Q[0],Q[1],r,i%2?c0:cM)}
 hln(g,ax,ay,E[0],E[1],c1,1.75);hln(g,E[0],E[1],T[0],T[1],c1,1.25);hln(g,ax,ay-.25,E[0],E[1]-.25,c0,1);hln(g,E[0],E[1]-.25,T[0],T[1]-.25,c0,.75);
 if(!far){hln(g,ax,ay-.75,E[0],E[1]-.75,c[2],.5);hln(g,E[0],E[1]-.6,lerp(E[0],T[0],.7),lerp(E[1],T[1],.7)-.6,c[2],.5)}}
const HI_WING={feather:1,phoenix:1,seraph:1};

/* ---------------- tricorn ---------------- */
function hiTricorn(g,pc,hx,hy){hx=Math.round(hx);hy=Math.round(hy);const hc=pc.hc,hD=shd(hc,.6),hL=pc.hcL||lit(hc,.35),gd=pc.hc2,gD=shd(gd,.65),W='#f4ecd8';
 const top=xx=>hy-5.5-Math.pow((xx+.25)/6.6,2)*2.4;
 for(let xx=-7;xx<=6.5;xx+=.5){const ty=top(xx);hrc(g,hx+xx,ty,.5,hy-3.5-ty,hc)}
 for(let xx=-7;xx<=6.5;xx+=.5)hpx(g,hx+xx+.25,hy-3.75,hD);
 const pts=[];for(let xx=-7;xx<=6.75;xx+=.5)pts.push([hx+xx+.25,top(xx)+.25]);hpoly(g,pts,gd,.5);hpoly(g,pts.slice(3,12).map(q=>[q[0],q[1]+.5]),gD,.5);
 for(let j=0;j<7;j++){const yy=hy-9+j*.5,w=Math.min(4.5,2.6+j*.6);hrc(g,hx-w,yy,w*2,.5,j<1?hL:hc)}
 hrc(g,hx-3,hy-8.5,3,.5,hL);hrc(g,hx-3.5,hy-8,1,.5,hL);hln(g,hx-.25,hy-8.25,hx-.25,hy-6.25,hD,.5);
 hrc(g,hx+.25,hy-7.75,1.5,1.25,W);hpx(g,hx+.5,hy-7.25,'#140c18');hpx(g,hx+1.5,hy-7.25,'#140c18');hrc(g,hx+.5,hy-6.5,1,.5,W);
 hln(g,hx-.25,hy-6.25,hx+2.25,hy-5.25,W,.5);hln(g,hx+2.25,hy-6.25,hx-.25,hy-5.25,W,.5);
 hpx(g,hx-6.75,top(-7)+.25,gd,.75);hpx(g,hx+6.5,top(6.5)+.25,gd,.75)}

/* ---------------- spell ---------------- */
const HI_B={};
HI_B.emberbolt=(g,q,sp)=>{const c=sp.cols,x=q.x,y=q.y,dir=Math.sign(q.vx)||1,t=GT,TT=TIER(sp);
 g.save();g.globalCompositeOperation='lighter';if(TT>=2){const gr=g.createRadialGradient(x,y,0,x,y,8);gr.addColorStop(0,'rgba(255,170,70,.42)');gr.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=gr;g.fillRect(x-8,y-8,16,16)}
 for(let i=7;i>=1;i--){const k=i/7,wob=Math.sin(t*28+i*1.7)*.6*k;g.globalAlpha=(1-k)*.85;hdisc(g,x-dir*(1+i*1.4),y+wob,2.7*(1-k*.7),i>3?c[2]:c[1])}
 g.globalAlpha=1;g.restore();
 hdisc(g,x,y,3,shd(c[2],.8));hdisc(g,x+dir*.25,y-.1,2.6,c[2]);hdisc(g,x+dir*.5,y-.25,1.9,c[1]);hdisc(g,x+dir*.75,y-.5,1.1,c[0]);hpx(g,x+dir*.75,y-.75,'#ffffff',1);hpx(g,x-dir*.75,y-1.75,'rgba(255,255,255,.7)',.5);
 if(TT<3)return;g.save();g.globalCompositeOperation='lighter';const a=t*9;for(let i=0;i<2;i++){const b=a+i*Math.PI/2,L=3.4+Math.sin(t*20+i)*.6;g.globalAlpha=.55;hln(g,x-Math.cos(b)*L,y-Math.sin(b)*L,x+Math.cos(b)*L,y+Math.sin(b)*L,c[0],.5)}
 for(let i=0;i<3;i++){const b=t*6+i*2.1;g.globalAlpha=.9;hpx(g,x+Math.cos(b)*3.2,y+Math.sin(b)*2.2,i?c[1]:'#ffffff')}g.restore()};

/* ---------------- hit impact ---------------- */
const HI_H={};
HI_H.sparks=(g,m,H)=>{const c=H.cols,a=GT-m.t0,TT=TIER(H);if(a>.42)return;g.save();g.globalCompositeOperation='lighter';
 if(a<.08){const k=1-a/.08,L=6*k+1.5;hln(g,m.x-L,m.y,m.x+L,m.y,'#ffffff',1);hln(g,m.x,m.y-L,m.x,m.y+L,'#ffffff',1);hln(g,m.x-L*.6,m.y-L*.6,m.x+L*.6,m.y+L*.6,c[2],.5);hln(g,m.x-L*.6,m.y+L*.6,m.x+L*.6,m.y-L*.6,c[2],.5);hdisc(g,m.x,m.y,1.6*k+.5,'#ffffff')}
 if(a<.22&&TT>=3){const r=2+a*42;g.globalAlpha=1-a/.22;for(let i=0;i<28;i++){const b=i/28*Math.PI*2;hpx(g,m.x+Math.cos(b)*r,m.y+Math.sin(b)*r*.8,c[2])}g.globalAlpha=1}
 for(let i=0;i<10;i++){const b=m.seed+i*2.39,sp=46+((i*37)%5)*12,r=a*sp,x=m.x+Math.cos(b)*r,y=m.y+Math.sin(b)*r*.85+a*a*140,L=Math.max(.5,2.6*(1-a/.42));
  if(a>.3&&i%2)continue;g.globalAlpha=a>.28?.6:1;const ux=Math.cos(b),uy=Math.sin(b)*.85+a*2.8,ul=Math.hypot(ux,uy);hln(g,x,y,x-ux/ul*L,y-uy/ul*L,i%3?c[0]:c[2],.5);hpx(g,x,y,'#ffffff')}
 g.restore()};
function hiImps(v,H){if(!v.imps)return;v.imps=v.imps.filter(m=>GT-m.t0<.45);const f=HI_H[H.id];if(f)for(const m of v.imps)f(ctx,m,H)}

/* ---------------- wrappers (classic path untouched when HIRES is 0) ---------------- */
const drawMelee1=drawMelee,drawLantern1=drawLantern,drawBack1=drawBack,drawBolt1=drawBolt,drawHead1=drawHead;
drawMelee=function(g,m,R2,t){const f=HIRES&&HI_M[m.id];return f?f(g,m,R2,t):drawMelee1(g,m,R2,t)};
drawLantern=function(g,L,x,y,p){const f=HIRES&&HI_L[L.id];return f?f(g,L,x,y,p):drawLantern1(g,L,x,y,p)};
drawBolt=function(g,q,sp){const f=HIRES&&HI_B[sp.id];return f?f(g,q,sp):drawBolt1(g,q,sp)};
drawBack=function(g,B,p,R2,ph,pc){if(HIRES&&B&&B.k==='wings'&&HI_WING[B.st]){const wb=wingBone;wingBone=hiWing;try{return drawBack1(g,B,p,R2,ph,pc)}finally{wingBone=wb}}return drawBack1(g,B,p,R2,ph,pc)};
drawHead=function(g,pc,hx,hy,hd,p){if(HIRES&&pc.hat==='tricorn'){const T='rgba(0,0,0,0)';drawHead1(g,Object.assign({},pc,{hat:'crown',hc2:T,hc3:T}),hx,hy,hd,p);hiTricorn(g,pc,hx,hy);return}return drawHead1(g,pc,hx,hy,hd,p)};
"""


def apply(rep):
    rep("\nlet hudTok=0;", "\n" + HIRES_JS + "\nlet hudTok=0;", 'hires block')
    # big previews draw at their own scale
    rep("drawGhosts();drawPlayer(p);drawSmear(p);for(const q of v.bolts)drawBolt(ctx,q,L.spell);",
        "v.lastS=s;HIRES=(s>=2&&s%1===0&&hiOn())?Math.min(3,s):0;drawGhosts();drawPlayer(p);drawSmear(p);for(const q of v.bolts)drawBolt(ctx,q,L.spell);if(HIRES)hiImps(v,L.hit);HIRES=0;",
        'hires preview draw')
    # hi-res hit impacts replace the classic particles in big previews
    rep("hitFx(x+15,y-10,L.hit);v.dw=1",
        "if(v.lastS>=2&&hiOn()&&HI_H[L.hit.id])(v.imps=v.imps||[]).push({x:x+15,y:y-10,t0:GT,seed:R()*6.28});else hitFx(x+15,y-10,L.hit);v.dw=1",
        'hires hit impacts')
    # locker toggle in the stage's top-right corner, drawn over the preview
    rep("const v=pvArea('stage',look,amode,sx+1,sy+2,sw-2,sh-6,3);",
        "const v=pvArea('stage',look,amode,sx+1,sy+2,sw-2,sh-6,3);"
        "if(sbtn('hires',sx+sw-48,sy+4,44,12,hiOn()?'HI-RES':'CLASSIC',{col:hiOn()?'#9af0ff':'#8a7a9a',snd:'tab'})){META.hires=!hiOn();saveMeta()}",
        'hires toggle')
