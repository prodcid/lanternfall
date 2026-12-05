# JADE KOI: the first bundle drawn twice -- a classic 1x version (in-game) and a full hi-res version (big previews).
# Every renderer is a runtime wrapper that dispatches on this bundle's ids only; everything else falls through.
# Needs patch_hires.py (HIRES, hq, hrc, hpx, hln, hdisc, hpoly, HI_H, hiImps) applied first.
# Rarity rule (TIER): r3 = rings/glow, r4 = shimmer. Nothing here hue-cycles.

KOI_DATA = r"""
bundle('koi','JADE KOI','STILL WATER, BRIGHT SCALES',4800,'#3ad0a0',[
 ['outfit','jadekoi','JADE KOI',4,{pal:{cloak:'#1f7a6a',scarf:'#f05a2a',hair:'#1a1820',tunic:'#f4ecd8',legs:'#163a40',boot:'#2a2228',hat:'koipin',hc:'#5fe0b0',hc2:'#f05a2a',hc3:'#ffd27a'},d:'JADE SILK, KOI-RED SASH. CALM AS A POND.'}],
 ['melee','jadejian','JADE JIAN',4,{k:'jian',c:['#7fe0b8','#6a1a1a','#f0c050','#e0fff4'],arc:['#1f8a6a','#5fe0b0','#c8fff0','#ffffff'],d:'CARVED FROM ONE STONE. THE TASSEL NEVER TANGLES.'}],
 ['lantern','lotuslamp','LOTUS LANTERN',4,{k:'lotus',fr:'#f08ab8',fr2:'#a8487a',gl:'#ffe6f2',fl:['#fffaf0','#ffc0dc'],lt:[255,175,210],d:'OPENS AT DUSK. CLOSES WHEN YOU REST.'}],
 ['back','koipair','KOI PAIR',4,{k:'koi',c:['#fff4ec','#f04a24','#f0b030'],d:'ONE RED, ONE GOLD. THEY NEVER STOP CIRCLING.'}],
 ['trail','koiripple','RIPPLE STEP',3,{ts:'ripple',gc:'#5fe0b0',cols:['#c8fff0','#5fe0b0','#f05a2a'],ring:'#c8fff0',gl:'drop',d:'EVERY STEP LANDS ON STILL WATER.'}],
 ['spell','koibolt','LEAPING KOI',4,{k:'koi',cols:['#fff4ec','#f04a24','#5fe0b0'],tr:['#c8fff0','#5fe0b0','#ffffff'],lt:[150,255,220],d:'THROWN UPSTREAM. IT KNOWS THE WAY.'}],
 ['hit','koisplash','KOI SPLASH',3,{hs:'crown',cols:['#e8fffa','#5fe0b0','#2a8a7a'],ring:'#c8fff0',gl:'drop',d:'A TAIL-SLAP OF COLD POND WATER.'}],
 ['pose','koileap','KOI LEAP',3,{k:'meditate',cols:['#5fe0b0','#f05a2a'],gl:'drop',d:'SIT STILL. THE KOI COME TO YOU.'}]],{tier:'PREMIUM'});
"""

KOI_JS = r"""
/* ============================== JADE KOI (tools/patch_koi.py) ============================== */
const KOI_PAL={kohaku:{b:'#fff4ec',s:'#f04a24',d:'#c8b4ac',f:'#ffd8cc',e:'#1a1014'},ogon:{b:'#f0b030',s:'#ffe27a',d:'#a8701a',f:'#fff0c0',e:'#1a1014'}};
for(const P of Object.values(KOI_PAL)){P.sd=shd(P.s,.72);P.bm=hx2(mixc(C(P.b),C(P.d),.3));P.sm=shd(P.s,.86);P.bl=lit(P.b,.4);P.sl=lit(P.s,.35)}
/* one fish, three uses (back, spell, pose). Head at (x,y), unit heading (dx,dy), length L. */
function drawKoi(g,x,y,dx,dy,L,P,t){const hi=HIRES>0,st=hi?1/HIRES:.5,nx=-dy,ny=dx,W=L*.3;
 const dot=hi?(X,Y,c)=>{g.fillStyle=c;g.fillRect(hq(X),hq(Y),st*2,st*2)}:(X,Y,c)=>px(g,X,Y,c);
 const wig=u=>Math.sin(t*11-u*3.4)*u*u*L*.13,at=(u,v)=>{const w=wig(u);return[x-dx*u*L+nx*(v+w),y-dy*u*L+ny*(v+w)]};
 const wd=u=>u<.16?W*(.45+.55*Math.sqrt(u/.16)):W*(1-Math.pow((u-.16)/.84,1.3)*.78);
 const line=(a,b,c,w)=>hi?hln(g,a[0],a[1],b[0],b[1],c,w||.5):ln(g,a[0],a[1],b[0],b[1],c,1);
 const spot=(u,k)=>(u>.04&&u<.27&&k<.45)||(u>.4&&u<.66&&k<.15&&k>-.95)||(u>.76&&u<.9&&k>-.35);
 // tail fin: a filled fan behind the body, darker at the rim
 const tl=at(.96,0),tw=W*1.35,tlen=1.3;
 if(hi){for(let s=-1;s<=1.001;s+=.12){const sw=Math.sin(t*9)*.15,tip=at(tlen-Math.abs(s)*.06+(s>0?sw:-sw)*.2,s*tw);hln(g,tl[0],tl[1],tip[0],tip[1],Math.abs(s)>.8?P.d:P.f,.5)}
  for(let s=-1;s<=1.001;s+=.25){const tip=at(tlen-Math.abs(s)*.06,s*tw);hpx(g,tip[0],tip[1],P.d,.34)}}
 else for(const s of[-1,1])line(tl,at(1.24,s*W*1.25),P.f,1);
 // pectoral fins
 for(const s of[-1,1]){const a=at(.24,s*wd(.24)*.8),b=at(.36,s*(wd(.24)+L*.1));line(a,b,P.f,hi?.75:1)}
 // body
 for(let u=0;u<=1.001;u+=st/L){const w=wd(u);for(let v=-w;v<=w+.001;v+=st){const k=v/w,sp=spot(u,k);let c=sp?P.s:P.b;
   if(k>.5)c=sp?P.sd:P.d;else if(hi){if(k<-.62)c=sp?P.sl:P.bl;else{const A=u*L*1.25,Bv=(v+9)*1.25,row=Math.floor(Bv),fr=(A+(row&1)*.5)%1,fb=Bv%1;if(fb>.62&&fr>.15&&fr<.85&&u>.12&&u<.9)c=sp?P.sm:P.bm}}
   const q=at(u,v);dot(q[0],q[1],c)}}
 if(hi){const pts=[];for(let u=.3;u<=.62;u+=.04)pts.push(at(u,-wd(u)-.35));g.globalAlpha=.8;hpoly(g,pts,P.f,.5);g.globalAlpha=1;
  for(const s of[-1,1]){const w=at(-.02,s*W*.45+W*.15);hpx(g,w[0],w[1],P.d,.5)}}
 const e=at(.09,-W*.32);if(hi){hpx(g,e[0],e[1],P.e,.75);hpx(g,e[0]-.25,e[1]-.25,'#ffffff',.34)}else px(g,e[0],e[1],P.e)}

/* ---------------- outfit: hair bun + jade pin, robe detail ---------------- */
function koiPin(g,pc,hx,hy,p){hx=Math.round(hx);hy=Math.round(hy);const T='rgba(0,0,0,0)',sw=Math.sin(p.t*2.4);
 if(!HIRES){disc(g,hx-3,hy-6,2,pc.hair);px(g,hx-4,hy-7,lit(pc.hair,.35));ln(g,hx-7,hy-5,hx,hy-8,pc.hc,1);px(g,hx,hy-8,pc.hc3);px(g,hx-7,hy-4+Math.round(sw*.6),pc.hc2);return}
 hdisc(g,hx-3,hy-6.25,2.1,shd(pc.hair,.8));hdisc(g,hx-3.25,hy-6.5,1.7,pc.hair);
 for(let i=0;i<3;i++)hln(g,hx-4.5+i*.75,hy-7.75,hx-3.25+i*.75,hy-5,lit(pc.hair,.22),.34);hpx(g,hx-4,hy-7.5,lit(pc.hair,.5),.5);
 hrc(g,hx-5,hy-5.5,3.5,.5,pc.hc2);hpx(g,hx-5.25,hy-5,pc.hc2,.5);
 hln(g,hx-7.5,hy-4.5,hx+.5,hy-8.5,shd(pc.hc,.6),.75);hln(g,hx-7.25,hy-4.75,hx+.5,hy-8.75,pc.hc,.5);hdisc(g,hx+.75,hy-8.75,.6,pc.hc3);hpx(g,hx+.5,hy-9,'#ffffff',.34);
 const cx=hx-7.5+sw*.6,cy=hy-2.5;hln(g,hx-7.5,hy-4.5,cx,cy,pc.hc3,.34);drawKoiCharm(g,cx,cy,pc)}
function drawKoiCharm(g,x,y,pc){hrc(g,x-.5,y,1.25,1.75,pc.hc2);hrc(g,x-.25,y+.25,.5,.5,'#fff4ec');hpx(g,x+.25,y+2,pc.hc2,.5);hpx(g,x-.25,y+2,pc.hc2,.5)}
function koiRobe(g,pc,R2){const{S,Hp}=R2;
 if(!HIRES){rc(g,Hp[0]-3,Hp[1]-2,6,1,pc.scarf);px(g,Hp[0]+2,Hp[1]-1,pc.scarf);px(g,S[0]+1,S[1]+3,pc.hc3);return}
 const jl=lit(pc.cloak,.45);for(let i=0;i<4;i++){const x=S[0]-3+i*1.5;hpx(g,x,S[1]-.5,jl,.5);hpx(g,x+.5,S[1],jl,.5);hpx(g,x+1,S[1]-.5,jl,.5)}
 hrc(g,Hp[0]-3,Hp[1]-2,6,1,pc.scarf);hrc(g,Hp[0]-3,Hp[1]-2,6,.5,lit(pc.scarf,.25));hdisc(g,Hp[0]+1.5,Hp[1]-1.5,.6,shd(pc.scarf,.75));
 hln(g,Hp[0]+1.5,Hp[1]-1,Hp[0]+2.5,Hp[1]+1.5,pc.scarf,.5);hln(g,Hp[0]+1.75,Hp[1]-1,Hp[0]+1.25,Hp[1]+2,shd(pc.scarf,.8),.5);
 hdisc(g,S[0]+1,S[1]+3,.5,pc.hc3);hln(g,S[0]+.25,S[1]+3,S[0]+1.75,S[1]+3,pc.hc3,.34)}

/* ---------------- melee: jade jian ---------------- */
function koiJian(g,m,R2,t){const{hF,d,n}=R2,c=m.c,P=(k,o=0)=>[hF[0]+d[0]*k+n[0]*o,hF[1]+d[1]*k+n[1]*o],sw=Math.sin(t*3)*.8+d[0]*1.2,pm=P(-3,0);
 if(!HIRES){const L=(k0,o0,k1,o1,col,w=1)=>{const a=P(k0,o0),b=P(k1,o1);ln(g,a[0],a[1],b[0],b[1],col,w)},D=(k,o,col)=>{const a=P(k,o);px(g,a[0],a[1],col)};
  ln(g,pm[0],pm[1],pm[0]+sw,pm[1]+4,'#d83a2a',1);px(g,pm[0]+sw,pm[1]+4,c[2]);
  L(-2,0,1,0,c[1],2);D(-3,0,c[2]);L(1.5,-2,1.5,2,c[2]);L(2,0,12,0,c[0],2);L(2,-.7,11,-.7,c[3]);D(13,0,c[0]);return}
 const{L,D,C}=hiRig(g,R2),jd=shd(c[0],.62),jm=shd(c[0],.82),gd=c[2],gD=shd(c[2],.62),gL=lit(c[2],.5);
 // tassel: four strands and a jade bead, hanging with gravity
 const tx=pm[0]+sw,ty=pm[1]+4.5;for(let i=0;i<4;i++){const ox=(i-1.5)*.4;hln(g,pm[0]+.25,pm[1]+1.5,tx+ox+Math.sin(t*4+i)*.3,ty+.5+(i&1)*.5,i&1?'#a82418':'#e8422e',.34)}
 hln(g,pm[0],pm[1],pm[0]+.2,pm[1]+1.5,gd,.5);hdisc(g,pm[0]+.2,pm[1]+1.6,.55,c[0]);hpx(g,pm[0],pm[1]+1.4,'#ffffff',.34);
 // blade: translucent jade bands, ridge, bright edge
 for(let k=2;k<=12.5;k+=.25){const w=k>11?(13-k)/2*1:1,a=P(k,-w),b=P(k,w);hln(g,a[0],a[1],b[0],b[1],(Math.floor(k*1.3)%3===0)?jm:c[0],.5)}
 L(2,.6,12,.4,jd,.5);L(2.2,0,12.6,0,lit(c[0],.25),.34);L(2,-.75,11.5,-.6,c[3],.5);D(13.1,0,c[0],.75);
 if(TIER(m)>=4){const ph=(GT*.8)%2;if(ph<1){const k=2.5+ph*9.5;D(k,-.5,'#ffffff',.75);D(k+.5,-.25,'rgba(255,255,255,.6)',.5)}}
 // guard: cloud scrolls in gold
 L(1.5,-2.2,1.5,2.2,gD,1);L(1.25,-2,1.25,2,gd,.5);for(const s of[-1,1]){C(1.6,s*2.4,.6,gd);D(1.4,s*2.2,gL,.34);D(2.2,s*1.4,gd,.5)}
 // grip: red cord in a diamond wrap
 L(-2.6,0,1,0,'#3a0e0e',1.5);L(-2.6,0,1,0,c[1],1);for(let k=-2.4;k<=.8;k+=.8){L(k,-.6,k+.4,.6,'#d83a2a',.34);L(k,.6,k+.4,-.6,'#a82418',.34)}
 C(-3,0,.75,gD);C(-3.1,-.1,.45,gd);D(-3.3,-.3,gL,.34)}

/* ---------------- lantern: lotus ---------------- */
function koiLotus(g,L,x,y,p){x=Math.round(x);y=Math.round(y);const fr=L.fr,fr2=L.fr2,frL=lit(fr,.45),t=GT,fk=Math.sin(t*29)>.2,pad='#3a9a6a',padD='#1f6a4a',padL='#7ad0a0';
 if(!HIRES){px(g,x,y-6,fr2);rc(g,x-3,y-1,2,3,fr2);rc(g,x+2,y-1,2,3,fr2);rc(g,x-2,y-3,2,4,fr);rc(g,x+1,y-3,2,4,fr);rc(g,x-1,y-4,3,5,frL);rc(g,x-1,y-1,3,2,L.gl);px(g,x,y-2,fk?L.fl[0]:L.fl[1]);rc(g,x-4,y+2,9,1,pad);rc(g,x-3,y+3,7,1,padD);return}
 hln(g,x+.25,y-6.5,x+.25,y-4.5,fr2,.34);hdisc(g,x+.25,y-6.75,.45,fr2);
 // lily pad base
 for(let yy=0;yy<2;yy+=.34){const w=4.6-yy*1.1;hrc(g,x-w+.25,y+2+yy,w*2,.34,yy<.5?padL:yy<1.2?pad:padD)}hrc(g,x+1.25,y+2,.5,.7,'#140c18');for(let i=-3;i<=3;i+=1.5)hln(g,x+.25,y+2.6,x+.25+i,y+2.3+Math.abs(i)*.1,padD,.34);
 // petals: back to front, tapered, vein + light tip
 const petal=(bx,by,tx,ty,c,w)=>{for(let k=0;k<=1;k+=.08){const ww=w*Math.sin(Math.min(1,k*1.25+.12)*Math.PI*.95);hln(g,lerp(bx,tx,k)-ww/2,lerp(by,ty,k),lerp(bx,tx,k)+ww/2,lerp(by,ty,k),c,.34)}hln(g,bx,by,lerp(bx,tx,.8),lerp(by,ty,.8),shd(c,.78),.34);hpx(g,tx,ty+.25,lit(c,.5),.5)};
 petal(x-1.5,y+1.6,x-4.2,y-1.2,fr2,2.2);petal(x+2,y+1.6,x+4.7,y-1.2,fr2,2.2);
 hdisc(g,x+.25,y+.4,1.6,L.gl);
 petal(x-.75,y+1.6,x-2.4,y-2.9,fr,2.4);petal(x+1.25,y+1.6,x+2.9,y-2.9,fr,2.4);
 const fy=y-.2;hrc(g,x-.25,fy-.75,1,1.25,L.fl[1]);hrc(g,x,fy-1.5,.5,1,L.fl[0]);hpx(g,x+.25,fy-1.9+(fk?0:.34),'#ffffff',.34);
 petal(x+.25,y+1.8,x+.25,y-3.6,frL,2);hrc(g,x-1.25,y+1.4,3,.5,shd(fr2,.8));
 if(TIER(L)>=3){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.18+Math.sin(t*2.2)*.06;hdisc(g,x+.25,y,3.4,'#ffb8d8');g.restore()}}

/* ---------------- back: the circling pair ---------------- */
function koiPairBack(g,B,p,R2,ph){const{S}=R2,t=p.t,cx=S[0]-5,cy=S[1]-2,rx=8,ry=4.5,spd=1.5;
 for(let i=0;i<2;i++){const th=t*spd+i*Math.PI,front=Math.sin(th)>0;if(front!==!!ph)continue;
  const x=cx+Math.cos(th)*rx,y=cy+Math.sin(th)*ry,hx=-Math.sin(th)*rx,hy=Math.cos(th)*ry,hl=Math.hypot(hx,hy);
  drawKoi(g,x,y,hx/hl,hy/hl,HIRES?9.5:8,i?KOI_PAL.ogon:KOI_PAL.kohaku,t+i)}
 if(HIRES&&!ph){for(let i=0;i<3;i++){const k=((t*.6+i/3)%1);g.globalAlpha=1-k;hpx(g,cx+Math.sin(t*2+i*2)*1.2+i-1,cy+2-k*9,'#c8fff0',.5);g.globalAlpha=1}
  if(TIER(B)>=4&&Math.sin(t*3.1)>.85){const th=t*spd;hpx(g,cx+Math.cos(th)*rx,cy+Math.sin(th)*ry-1.5,'#ffffff',.5)}}}

/* ---------------- spell: leaping koi ---------------- */
function koiBolt(g,q,sp){const dir=Math.sign(q.vx)||1,t=q.t||GT,x=q.x,y=q.y,bob=Math.cos(t*14)*.18,hl=Math.hypot(1,bob);
 if(TIER(sp)>=3){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.16;disc(g,Math.round(x),Math.round(y),5,'#5fe0b0');g.globalAlpha=.22;disc(g,Math.round(x),Math.round(y),3,'#c8fff0');g.restore()}
 drawKoi(g,x+dir*4,y+Math.sin(t*14)*.8,dir/hl,bob/hl,HIRES?9:8,KOI_PAL.kohaku,t*1.4);
 if(HIRES){g.save();g.globalCompositeOperation='lighter';for(let i=0;i<4;i++){const k=((t*3+i/4)%1);g.globalAlpha=1-k;hpx(g,x-dir*(4+k*8),y-1+Math.sin(i*2.3)*2-k*2+k*k*5,i&1?'#c8fff0':'#ffffff',.5)}g.restore()}}

/* ---------------- hit: water crown ---------------- */
function koiDots(x,y,n,col,sp,flat=.3){for(let i=0;i<n;i++){const a=i/n*6.283;part({x:x+Math.cos(a)*2,y:y+Math.sin(a)*2*flat,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp*flat,drag:2.6,life:.55,c:col,add:true})}}
function koiSplashFx(x,y,H){const c=H.cols,T=TIER(H);
 for(let i=0;i<9;i++){const a=-Math.PI/2+(i-4)*.2;part({x:x+rr(-1,1),y,vx:Math.cos(a)*rr(30,60),vy:Math.sin(a)*rr(90,150),g:520,drag:.4,life:rr(.4,.6),s:i%3?1:2,c:c[i%2]})}
 koiDots(x,y+2,12,c[0],34);if(T>=3)ringFx(x,y,H.ring,12,.3,1);part({k:'dust',x,y,s:3,life:.15,c:c[0]})}
HI_H.koisplash=(g,m,H)=>{const c=H.cols,a=GT-m.t0;if(a>.6)return;g.save();g.globalCompositeOperation='lighter';
 if(a<.1){const k=1-a/.1;for(let i=-2;i<=2;i++)hln(g,m.x+i*.75,m.y,m.x+i*1.4,m.y-(4+3*k)*(1-Math.abs(i)*.18),i?c[1]:c[0],.5)}
 for(let i=0;i<11;i++){const s=(i-5)/5,vx=s*55,vy=-(150-Math.abs(s)*60),x=m.x+vx*a,y=m.y+vy*a+260*a*a;if(y>m.y+4)continue;g.globalAlpha=a>.4?.55:1;hln(g,x,y,x-vx*.02,y-(vy+520*a)*.02,i%2?c[1]:c[0],.5);hpx(g,x,y,'#ffffff',.5)}
 g.globalAlpha=1;for(const[r0,sp]of[[1.5,26],[0,16]]){const r=r0+a*sp*2.2,k=1-a/.6;if(r<=0)continue;g.globalAlpha=k*.9;const n=Math.max(10,Math.round(r*3));for(let i=0;i<n;i++){const b=i/n*6.283;hpx(g,m.x+Math.cos(b)*r,m.y+3+Math.sin(b)*r*.3,c[0],.5)}}
 g.restore()};

/* ---------------- trail: ripple steps ---------------- */
function koiRipple(T,p,TT){const x=p.x+4,y=p.y+p.h;
 if(p.ground){if(R()<.16){koiDots(x-p.face*rr(1,4),y-1,10,T.cols[0],26,.28);if(R()<.3)part({x:x+rr(-3,3),y:y-1,life:.5,c:T.cols[2],add:true})}}
 else if(R()<.4)part({x:x+rr(-3,3),y:p.y+rr(4,p.h),vx:rr(-8,8),vy:rr(10,30),g:300,drag:.5,life:rr(.3,.5),c:pick(T.cols.slice(0,2)),add:TIER(T)>=2})}

/* ---------------- pose: a koi leaps over you ---------------- */
function koiLeapDraw(p){const PI=lookOf(p).pose;if(!PI||PI.id!=='koileap'||p.anim!=='victory')return;const u=(p.vt||0)/1.5;if(u<=0||u>=1)return;
 const x0=p.wx-15,x1=p.wx+15,X=lerp(x0,x1,u),Y=p.wy-8-Math.sin(u*Math.PI)*18,dx=1,dy=-Math.cos(u*Math.PI)*1.9,hl=Math.hypot(dx,dy);
 drawKoi(ctx,X,Y,dx/hl,dy/hl,HIRES?10:9,KOI_PAL.kohaku,GT*1.6)}

/* ---------------- wrappers: only this bundle's ids; everything else falls through ---------------- */
{const m0=drawMelee,l0=drawLantern,b0=drawBack,h0=drawHead,s0=drawBolt,x0=hitFx,t0=trailEmit,p0=poseFx,d0=drawPlayer;
 drawMelee=function(g,m,R2,t){return m.id==='jadejian'?koiJian(g,m,R2,t):m0(g,m,R2,t)};
 drawLantern=function(g,L,x,y,p){return L.id==='lotuslamp'?koiLotus(g,L,x,y,p):l0(g,L,x,y,p)};
 drawBack=function(g,B,p,R2,ph,pc){const o=lookOf(p).outfit;if(ph&&o&&o.id==='jadekoi')koiRobe(g,pc,R2);return B&&B.id==='koipair'?koiPairBack(g,B,p,R2,ph):b0(g,B,p,R2,ph,pc)};
 drawHead=function(g,pc,hx,hy,hd,p){if(pc.hat!=='koipin')return h0(g,pc,hx,hy,hd,p);const T='rgba(0,0,0,0)';h0(g,Object.assign({},pc,{hat:'crown',hc2:T,hc3:T}),hx,hy,hd,p);koiPin(g,pc,hx,hy,p)};
 drawBolt=function(g,q,sp){return sp.id==='koibolt'?koiBolt(g,q,sp):s0(g,q,sp)};
 hitFx=function(x,y,H){const h=H||EQL.hit;return h.id==='koisplash'?koiSplashFx(x,y,h):x0(x,y,H)};
 trailEmit=function(T,p,TT){return T.id==='koiripple'?koiRipple(T,p,TT):t0(T,p,TT)};
 poseFx=function(p,a,b,PI){p0(p,a,b,PI);if(PI&&PI.id==='koileap'){if(a<.02&&b>=.02)koiDots(p.wx-15,p.wy,10,PI.cols[0],22,.3);if(a<1.5&&b>=1.5)koiDots(p.wx+15,p.wy,12,PI.cols[0],26,.3)}};
 drawPlayer=function(p){p=p||PL;d0(p);if(!p.dissolved)koiLeapDraw(p)}}
"""


def apply(rep):
    rep("\n\n/* ---- cosmetics X: one silhouette per item.", "\n" + KOI_DATA + "\n/* ---- cosmetics X: one silhouette per item.", 'koi bundle data')
    rep("\nlet hudTok=0;", "\n" + KOI_JS + "\nlet hudTok=0;", 'koi renderers')
