# Cosmetics readability overhaul (lanterns, back, hit FX, trails, spells, melee, poses).
#
# The rule ("tier grammar"), applied by every renderer below via TIER(item):
#   COMMON/UNCOMMON (r0-1, and stock)  clean distinct silhouette, flat colours, steady light, no glow
#   RARE      (r2)  + detail animation (snow falls, fireflies move, bee circles), tinted swing arc
#   EPIC      (r3)  + glow halos, light pulse, rings, rising motes, full-colour arc
#   LEGENDARY (r4)  + shimmer sweep, sparkle, shed particles, double rings
#   MYTHIC    (r5)  + hue cycling
# Shape glyphs that define an item (bubbles, notes, coins) are allowed at any tier; what is gated is
# colour shifting, glow, rings, sparkles and secondary layers.
#
# The old renderers are renamed *_v1 (dead code) so there is exactly one live drawLantern/drawBack/
# hitFx/trailFx/drawBolt/spellTrail. New lantern/back/hit/trail kinds go HERE, not in the _v1 copies.

COSX_JS = r"""
/* ============================== COSMETICS X: readability overhaul ============================== */
const TIER=it=>it?Math.max(0,it.r|0):0;
function ellW(g,cx,cy,a,rx,ry,fill,edge,alpha){const ca=Math.cos(a),sa=Math.sin(a),R_=Math.ceil(Math.max(rx,ry));if(alpha!=null)g.globalAlpha=alpha;
 for(let dy=-R_;dy<=R_;dy++)for(let dx=-R_;dx<=R_;dx++){const u=dx*ca+dy*sa,v=-dx*sa+dy*ca,e=u*u/(rx*rx)+v*v/(ry*ry);if(e<=1)px(g,Math.round(cx+dx),Math.round(cy+dy),e>.6&&edge?edge:fill)}if(alpha!=null)g.globalAlpha=1}
const wpt=(ax,ay,a,r)=>[ax+Math.cos(a)*r,ay+Math.sin(a)*r];
function bigStar(g,x,y,c,c2){const rows=[[0,0],[0,0],[-1,1],[-4,4],[-3,3],[-2,2]];rows.forEach(([a,b],i)=>rc(g,x+a,y-3+i,b-a+1,1,c));rc(g,x-3,y+3,2,1,c);rc(g,x+2,y+3,2,1,c);px(g,x-4,y+4,c);px(g,x+4,y+4,c);if(c2){px(g,x,y,c2);px(g,x,y+1,c2)}}

/* ---- lanterns: every kind a different silhouette, ~7x11px ---- */
function drawLantern(g,L,x,y,p){x=Math.round(x);y=Math.round(y);const t=GT,T=TIER(L),fr=L.fr,fr2=L.fr2,gl=T>=5?hueRot(L.gl,(t*60)%360):L.gl,W='#ffffff',
 f=T>=3&&Math.sin(t*3.2)>.55?L.fl[1]:L.fl[0],fk=T>=2?Math.floor(t*7)%3:0,
 flame=(fx,fy,h=2)=>{px(g,fx,fy,W);for(let i=1;i<h;i++)px(g,fx,fy-i,f);if(fk===1)px(g,fx+1,fy-1,f);else if(fk===2)px(g,fx-1,fy-1,f)},
 shim=(x0,y0,w,h)=>{if(T<4)return;const ph=(t*.9)%2;if(ph>1)return;const sx=x0-h+Math.floor(ph*(w+h+2));g.save();g.beginPath();g.rect(x0,y0,w,h);g.clip();g.globalCompositeOperation='source-atop';ln(g,sx,y0+h,sx+h,y0,'rgba(255,255,255,.8)',1);g.restore()};
 switch(L.k){
 case'ship':rc(g,x-1,y-6,3,1,fr2);rc(g,x-1,y-5,3,1,fr);rc(g,x-2,y-4,5,1,fr);rc(g,x-3,y-3,7,1,fr2);rc(g,x-3,y-2,7,5,gl);
  for(const dx of[-1,1])rc(g,x+dx,y-2,1,5,fr2);rc(g,x-3,y,7,1,fr);flame(x,y+1,3);rc(g,x-3,y+3,7,1,fr2);rc(g,x-2,y+4,5,1,fr);px(g,x,y+5,fr2);shim(x-3,y-3,7,8);break;
 case'shade':px(g,x,y-5,fr);rc(g,x-2,y-4,5,1,fr);rc(g,x-3,y-3,7,1,fr);rc(g,x-2,y-2,5,6,fr2);rc(g,x-2,y-2,1,6,shd(fr2,.7));rc(g,x+1,y-1,1,4,gl);px(g,x+1,y+1,W);rc(g,x-3,y+4,7,1,fr);
  if(T>=3){g.globalAlpha=.45;rc(g,x+3,y,1,3,gl);g.globalAlpha=.25;rc(g,x+4,y,1,4,gl);g.globalAlpha=1}break;
 case'hurricane':rc(g,x-1,y-6,3,1,fr2);px(g,x-2,y-5,fr2);px(g,x+2,y-5,fr2);rc(g,x-3,y-4,1,2,fr2);rc(g,x+3,y-4,1,2,fr2);
  rc(g,x-1,y-4,3,1,fr);rc(g,x-1,y-3,3,1,lit(gl,.3));ell(g,x,y,3,2,gl);px(g,x-2,y-1,W);flame(x,y+1,2);rc(g,x-3,y+2,7,1,fr);rc(g,x-3,y+3,7,2,fr2);px(g,x+2,y+3,fr);rc(g,x-2,y+5,5,1,fr);break;
 case'tincan':px(g,x,y-6,fr2);px(g,x,y-5,fr);rc(g,x-1,y-4,3,1,fr);rc(g,x-2,y-3,5,1,fr);rc(g,x-3,y-2,7,7,fr);rc(g,x-3,y-2,7,1,fr2);rc(g,x-3,y+4,7,1,fr2);rc(g,x-3,y-1,1,5,shd(fr,.8));
  for(const[a,b]of[[-2,-1],[0,-1],[2,-1],[-1,1],[1,1],[-2,3],[0,3],[2,3]])px(g,x+a,y+b,gl);px(g,x,y+1,W);break;
 case'signal':rc(g,x-2,y-6,5,1,fr2);px(g,x-2,y-5,fr2);px(g,x+2,y-5,fr2);rc(g,x-3,y-4,7,9,fr2);rc(g,x-3,y-4,7,1,fr);rc(g,x-3,y-3,7,1,fr);disc(g,x,y+1,2,gl);px(g,x,y+1,W);px(g,x-1,y,lit(gl,.5));rc(g,x-2,y+5,5,1,fr);break;
 case'lighthouse':px(g,x,y-6,fr2);rc(g,x-1,y-5,3,1,fr2);rc(g,x-1,y-4,3,2,gl);px(g,x,y-3,W);rc(g,x-2,y-2,5,1,fr2);rc(g,x-1,y-1,3,2,fr);rc(g,x-2,y+1,5,2,lit(fr,.75));rc(g,x-2,y+3,5,2,fr);px(g,x,y+4,fr2);rc(g,x-3,y+5,7,1,fr2);break;
 case'knit':disc(g,x,y-5,1,gl);rc(g,x-2,y-3,5,1,fr2);rc(g,x-3,y-2,7,6,fr);for(const dx of[-2,0,2])rc(g,x+dx,y-2,1,6,shd(fr,.82));px(g,x-1,y,gl);px(g,x+1,y,gl);rc(g,x-1,y+1,3,1,gl);px(g,x,y+2,gl);px(g,x,y+1,W);rc(g,x-3,y+4,7,1,fr2);break;
 case'orb':px(g,x,y-5,fr2);rc(g,x-1,y-4,3,1,fr);rc(g,x-2,y-3,5,1,fr2);disc(g,x,y+1,3,gl);disc(g,x,y+1,1,f);px(g,x,y+1,W);px(g,x-2,y,lit(gl,.6));px(g,x-1,y-1,lit(gl,.6));rc(g,x-1,y+5,3,1,fr);break;
 case'monstrance':{const sw=T>=3&&Math.sin(t*3)>0?1:0;for(let i=0;i<8;i++){const a=i*.785,r=(i+sw)%2?3.5:4.6;ln(g,x+Math.cos(a)*2.5,y-1+Math.sin(a)*2.5,x+Math.cos(a)*r,y-1+Math.sin(a)*r,fr)}
  disc(g,x,y-1,2,fr2);disc(g,x,y-1,1,gl);px(g,x,y-1,W);rc(g,x,y+3,1,2,fr);rc(g,x-2,y+5,5,1,fr);break}
 case'fortune':{disc(g,x,y-1,3,gl);const a=t*2.4;px(g,x+Math.round(Math.cos(a)*2),y-1+Math.round(Math.sin(a)*1.4),lit(gl,.6));px(g,x-Math.round(Math.cos(a)*1.5),y-1-Math.round(Math.sin(a)),lit(gl,.35));px(g,x-2,y-3,W);
  rc(g,x-3,y+2,7,1,fr);px(g,x-3,y+1,fr);px(g,x+3,y+1,fr);rc(g,x-2,y+3,5,2,fr2);rc(g,x-3,y+5,7,1,fr);px(g,x,y-5,fr);shim(x-3,y-4,7,10);break}
 case'drop':px(g,x,y-6,fr2);px(g,x,y-5,fr);px(g,x,y-4,gl);rc(g,x-1,y-3,3,1,gl);rc(g,x-2,y-2,5,1,gl);disc(g,x,y+1,3,gl);for(const[a,b]of[[1,3],[2,2],[2,1]])px(g,x+a,y+b,shd(gl,.7));px(g,x-1,y-1,W);px(g,x-2,y,lit(gl,.5));px(g,x,y+1,f);break;
 case'jar':rc(g,x-2,y-5,5,1,fr);rc(g,x-3,y-4,7,1,fr2);rc(g,x-3,y-3,7,8,gl);rc(g,x-3,y-3,1,8,lit(gl,.4));rc(g,x+3,y-3,1,8,shd(gl,.8));rc(g,x-3,y+5,7,1,shd(gl,.7));
  for(let i=0;i<3;i++){const a=t*(T>=2?1.6:.9)+i*2.1;px(g,x+Math.round(Math.cos(a)*1.6),y+1+Math.round(Math.sin(a*1.3)*2.2),i?L.fl[0]:W)}break;
 case'honeypot':{ln(g,x+2,y-6,x+1,y-2,fr2);px(g,x-1,y-5,fr);px(g,x,y-5,fr);rc(g,x-2,y-4,5,1,fr);ell(g,x,y+1,3,3,fr);rc(g,x-3,y-1,7,1,fr2);rc(g,x-1,y,3,3,gl);px(g,x,y+1,W);
  const dr=T>=2?Math.floor(t*2)%3:0;px(g,x-2,y-3,gl);px(g,x-2,y-3+dr,gl);break}
 case'potion':rc(g,x-1,y-6,3,1,fr2);rc(g,x-1,y-5,3,3,fr);px(g,x,y-4,lit(gl,.5));disc(g,x,y+2,3,fr);disc(g,x,y+2,2,gl);rc(g,x-2,y+1,5,1,lit(gl,.35));px(g,x-2,y+1,W);
  if(T>=2)px(g,x+(Math.floor(t*3)%2),y+3-(Math.floor(t*4)%3),W);break;
 case'spice':px(g,x,y-5,fr2);rc(g,x-3,y-4,7,2,fr2);px(g,x-1,y-4,shd(fr2,.5));px(g,x+1,y-4,shd(fr2,.5));rc(g,x-3,y-2,7,7,lit(fr,.45));rc(g,x-2,y,5,4,gl);rc(g,x-3,y-1,7,1,fr);
  for(const[a,b]of[[-1,1],[1,3],[2,1],[-2,3]])px(g,x+a,y+b,shd(gl,.5));px(g,x-2,y-2,W);rc(g,x-3,y+5,7,1,fr2);break;
 case'candle':{rc(g,x-1,y-1,3,4,gl);px(g,x-1,y-1,lit(gl,.5));px(g,x+1,y,shd(gl,.85));px(g,x-2,y,gl);px(g,x,y-2,'#3a2a20');const fo=fk===1?1:fk===2?-1:0;px(g,x,y-3,W);px(g,x,y-4,L.fl[0]);px(g,x+fo,y-5,L.fl[1]||L.fl[0]);px(g,x-1,y-3,L.fl[1]||L.fl[0]);px(g,x+1,y-3,L.fl[1]||L.fl[0]);
  rc(g,x-3,y+3,7,1,fr);rc(g,x-2,y+4,5,1,fr2);px(g,x+4,y+2,fr);px(g,x+5,y+3,fr);px(g,x+4,y+4,fr);break}
 case'teacup':{rc(g,x-4,y+3,9,1,fr);rc(g,x-3,y+4,7,1,fr2);rc(g,x-2,y-1,5,4,fr);rc(g,x-1,y-1,3,1,gl);rc(g,x-2,y+1,5,1,fr2);px(g,x+3,y,fr);px(g,x+4,y+1,fr);px(g,x+3,y+2,fr);
  const s=Math.floor(t*(T>=2?3:1.5))%2;g.globalAlpha=.6;px(g,x-1+s,y-3,gl);px(g,x-s,y-4,gl);px(g,x+1-s,y-5,gl);g.globalAlpha=1;break}
 case'pumpkin':rc(g,x,y-5,1,2,'#4a7a2a');px(g,x+1,y-5,'#6a9a3a');ell(g,x,y+1,4,3,fr);rc(g,x-3,y-1,1,5,fr2);rc(g,x+3,y-1,1,5,fr2);px(g,x,y-2,fr2);
  px(g,x-2,y,gl);px(g,x-1,y,gl);px(g,x+1,y,gl);px(g,x+2,y,gl);rc(g,x-2,y+2,5,1,gl);px(g,x-1,y+2,fr);px(g,x+1,y+2,fr);px(g,x,y+3,gl);break;
 case'gourd':px(g,x+1,y-7,'#6a9a3a');px(g,x,y-6,'#4a7a2a');disc(g,x,y-3,2,fr);ell(g,x,y+2,3,3,fr);px(g,x-1,y-4,lit(fr,.4));px(g,x-2,y+1,lit(fr,.3));
  px(g,x-1,y+1,gl);px(g,x+1,y+1,gl);px(g,x-2,y+3,gl);rc(g,x-1,y+4,3,1,gl);px(g,x+2,y+3,gl);break;
 case'paper':ell(g,x,y+1,3,4,gl);rc(g,x-2,y-1,5,1,shd(gl,.75));rc(g,x-3,y+1,7,1,shd(gl,.75));rc(g,x-2,y+3,5,1,shd(gl,.75));rc(g,x-1,y-3,3,1,fr);rc(g,x-1,y+5,3,1,fr);px(g,x,y+6,'#f0c040');px(g,x,y+7,'#f0c040');px(g,x,y,lit(gl,.5));break;
 case'festival':{rc(g,x-2,y-5,5,1,fr);rc(g,x-3,y-4,7,1,fr);rc(g,x-3,y-3,7,8,gl);rc(g,x-3,y-3,1,8,shd(gl,.7));rc(g,x+3,y-3,1,8,shd(gl,.7));
  px(g,x,y-1,fr);rc(g,x-1,y,3,1,fr);px(g,x,y+1,fr);rc(g,x-1,y+2,3,1,fr);rc(g,x-3,y+5,7,1,fr);rc(g,x-2,y+6,5,1,fr);const sw=Math.round(Math.sin(t*3));px(g,x,y+7,fr);px(g,x+sw,y+8,fr);px(g,x+sw,y+9,lit(fr,.3));shim(x-3,y-4,7,10);break}
 case'crystal':px(g,x,y-5,gl);rc(g,x-1,y-4,3,7,gl);rc(g,x-1,y-3,1,5,lit(gl,.4));px(g,x-3,y-1,fr);rc(g,x-3,y,2,3,fr);px(g,x-3,y,lit(fr,.4));px(g,x+3,y-2,fr);rc(g,x+2,y-1,2,4,fr);px(g,x,y,f);rc(g,x-3,y+3,7,1,fr2);rc(g,x-2,y+4,5,1,fr2);break;
 case'geode':px(g,x,y-5,fr2);disc(g,x,y,4,fr2);disc(g,x,y,3,fr);for(let i=0;i<8;i++){const a=i*.785;px(g,x+Math.round(Math.cos(a)*2.4),y+Math.round(Math.sin(a)*2.4),i%2?gl:lit(gl,.5))}disc(g,x,y,1,gl);px(g,x,y,W);px(g,x-3,y-2,lit(fr2,.3));shim(x-4,y-4,9,9);break;
 case'heart':case'ember':{const H7=[[-2,-3,2],[1,-3,2],[-3,-2,7],[-3,-1,7],[-2,0,5],[-1,1,3],[0,2,1]];px(g,x,y-4,fr);px(g,x,y-3,fr);
  if(L.k==='heart'){for(const[a,b,w]of H7)rc(g,x+a,y+b,w,1,fr2);rc(g,x-2,y-2,2,1,gl);rc(g,x+1,y-2,2,1,gl);rc(g,x-2,y-1,5,1,gl);rc(g,x-1,y,3,1,gl);px(g,x,y+1,gl);px(g,x-2,y-2,lit(gl,.6));
   if(T>=3&&Math.sin(t*5)>.6){rc(g,x-1,y-1,3,1,f);px(g,x,y,W)}else px(g,x,y-1,f)}
  else{for(const[a,b,w]of H7)rc(g,x+a,y+b,w,1,fr2);const hot=Math.sin(t*4)>0?W:f;for(const[a,b]of[[-2,-2],[-1,-1],[0,-2],[1,-1],[2,-2]])px(g,x+a,y+b,gl);px(g,x,y-1,hot);px(g,x,y,gl);px(g,x-1,y,shd(gl,.7));px(g,x,y+1,gl);
   px(g,x,y+3+(Math.floor(t*4)%3),gl);shim(x-3,y-3,7,6)}break}
 case'storm':case'bottle':if(L.k==='storm'||L.zap){rc(g,x-1,y-6,3,1,'#a07040');rc(g,x-1,y-5,3,1,fr);rc(g,x-3,y-4,7,9,fr);rc(g,x-2,y-3,5,7,gl);rc(g,x-2,y-3,5,2,lit(gl,.35));px(g,x-1,y-3,lit(gl,.55));px(g,x+1,y-2,lit(gl,.55));
   px(g,x+1,y+(Math.floor(t*8)%4),lit(gl,.3));if((t*1.3)%1<.18){px(g,x,y-1,L.fl[0]);px(g,x-1,y,L.fl[0]);px(g,x,y+1,L.fl[0]);px(g,x-1,y+2,W)}}
  else{rc(g,x-1,y-6,3,1,'#a07040');rc(g,x-1,y-5,3,2,fr);rc(g,x-2,y-3,5,1,fr);rc(g,x-3,y-2,7,7,fr);rc(g,x-2,y+2,5,2,gl);if(T>=2)px(g,x-2+(Math.floor(t*3)%5),y+2,lit(gl,.4));rc(g,x-1,y-1,2,4,'#f0e0b0');px(g,x,y,'#c83a3a');px(g,x-2,y-2,W);rc(g,x-3,y+5,7,1,shd(fr,.7))}break;
 case'cocoon':{px(g,x,y-6,fr2);px(g,x,y-5,fr2);ell(g,x,y+1,3,4,fr);for(const yy of[-1,1,3])ln(g,x-3,y+yy+1,x+3,y+yy-1,shd(fr,.8));const gw=T>=3&&Math.sin(t*2.2)>0?gl:L.fl[0];rc(g,x-1,y,3,2,gw);px(g,x-1,y-2,W);break}
 case'hive':{px(g,x,y-5,fr2);rc(g,x-1,y-4,3,1,fr);rc(g,x-2,y-3,5,1,fr);rc(g,x-3,y-2,7,6,fr);rc(g,x-2,y-3,5,1,shd(fr,.72));for(const yy of[-1,1,3])rc(g,x-3,y+yy,7,1,shd(fr,.72));rc(g,x-1,y+2,2,2,gl);px(g,x-1,y+2,W);rc(g,x-3,y+4,7,1,fr2);
  if(T>=2){const a=t*4,bx=x+Math.round(Math.cos(a)*5),by=y+Math.round(Math.sin(a*1.7)*3);px(g,bx,by,'#ffd040');px(g,bx+1,by,'#2a2228')}break}
 case'snowglobe':disc(g,x,y-1,3,gl);px(g,x-2,y-3,W);for(let i=0;i<3;i++)px(g,x-1+((Math.floor(t*2)+i*2)%3),y-3+((Math.floor(t*3)+i)%4),W);px(g,x,y,'#3a7a4a');rc(g,x-1,y+1,3,1,'#3a7a4a');rc(g,x-3,y+2,7,1,fr);rc(g,x-3,y+3,7,2,fr2);px(g,x,y-5,fr2);break;
 case'cage':ln(g,x,y-5,x-3,y,fr2);ln(g,x,y-5,x+3,y,fr2);rc(g,x-1,y-6,3,1,fr2);rc(g,x-3,y+1,7,1,fr);rc(g,x-2,y+2,5,1,fr2);px(g,x-1,y+3,fr2);px(g,x+1,y+3,fr2);drawFlame(g,x,y+1,3,[gl,L.fl[1],L.fl[0]]);break;
 case'lure':if(T>=3&&Math.sin(t*4)>.5){g.globalAlpha=.4;disc(g,x+1,y+1,3,gl);g.globalAlpha=1}ln(g,x-1,y-6,x+2,y-4,fr2);ln(g,x+2,y-4,x+1,y-2,fr2);disc(g,x+1,y+1,2,gl);px(g,x+1,y+1,W);px(g,x,y,lit(gl,.5));px(g,x-1,y+1,shd(gl,.6));px(g,x+3,y+1,shd(gl,.6));break;
 case'gear':{const a0=t*(T>=2?1.5:0);for(let i=0;i<8;i++){const a=a0+i*.785;px(g,x+Math.round(Math.cos(a)*4),y+Math.round(Math.sin(a)*4),fr)}disc(g,x,y,3,fr);disc(g,x,y,2,fr2);disc(g,x,y,1,gl);px(g,x,y,W);px(g,x,y-5,fr);break}
 case'star':px(g,x,y-5,fr);px(g,x,y-4,fr);bigStar(g,x,y,gl,f);px(g,x-1,y-1,W);shim(x-4,y-3,9,8);break;
 case'mush':{const sp=T>=3&&Math.sin(t*3)>.3?f:lit(gl,.6);px(g,x,y-5,fr2);ell(g,x,y-2,4,2,gl);rc(g,x-3,y-1,7,1,shd(gl,.6));px(g,x-2,y-3,sp);px(g,x+1,y-3,sp);px(g,x+2,y-2,sp);rc(g,x-1,y,3,4,fr);px(g,x+1,y,fr2);px(g,x+1,y+1,fr2);rc(g,x-2,y+4,5,1,fr2);break}
 case'skull':{px(g,x,y-5,fr2);rc(g,x-2,y-4,5,1,fr);rc(g,x-3,y-3,7,5,fr);rc(g,x-2,y+2,5,2,fr);rc(g,x-2,y-1,2,2,gl);rc(g,x+1,y-1,2,2,gl);if(T>=3&&Math.sin(t*3)>.4){px(g,x-2,y-1,W);px(g,x+1,y-1,W)}
  px(g,x,y+1,fr2);px(g,x-1,y+3,fr2);px(g,x+1,y+3,fr2);px(g,x-2,y-3,lit(fr,.3));shim(x-3,y-4,7,8);break}
 case'shell':for(let i=-4;i<=4;i++)ln(g,x,y+4,x+i,y-3+Math.abs(i)*.7,i%2?shd(fr,.78):fr);rc(g,x-2,y+4,5,1,fr2);px(g,x,y+5,fr2);px(g,x,y-4,fr2);px(g,x,y-5,fr2);disc(g,x,y+1,1,gl);px(g,x,y+1,W);px(g,x-1,y,W);break;
 case'moon':px(g,x,y-4,fr2);for(let dy=-4;dy<=4;dy++)for(let dx=-4;dx<=4;dx++)if(dx*dx+dy*dy<=16&&(dx-2)*(dx-2)+(dy+1)*(dy+1)>10)px(g,x+dx,y+1+dy,dx<-2?lit(gl,.4):gl);px(g,x-3,y,W);shim(x-4,y-3,9,9);break;
 case'birdcage':{g.globalAlpha=.45;rc(g,x-2,y-2,5,6,gl);g.globalAlpha=1;px(g,x,y-6,fr);px(g,x,y-5,fr);rc(g,x-1,y-4,3,1,fr);px(g,x-2,y-3,fr);px(g,x+2,y-3,fr);for(const dx of[-3,-1,1,3])rc(g,x+dx,y-2,1,6,fr);
  const hp=T>=2&&Math.sin(t*5)>.7?-1:0;px(g,x,y+hp,L.fl[0]);px(g,x+1,y+hp,L.fl[0]);px(g,x+1,y-1+hp,L.fl[0]);px(g,x+2,y-1+hp,'#f0a030');ln(g,x-2,y+2,x+2,y+2,fr2);rc(g,x-3,y+4,7,1,fr2);break}
 default:rc(g,x-1,y-5,3,1,fr2);px(g,x-2,y-4,fr2);px(g,x+2,y-4,fr2);rc(g,x-3,y-3,7,1,fr);rc(g,x-2,y-2,5,5,gl);rc(g,x-2,y-2,5,1,lit(gl,.35));rc(g,x-3,y-2,1,5,fr2);rc(g,x+3,y-2,1,5,fr2);flame(x,y+1,3);rc(g,x-3,y+3,7,1,fr);rc(g,x-2,y+4,5,1,fr2);shim(x-3,y-3,7,8)}}

/* ---- back items ---- */
function insectWings(g,B,ax,ay,fl){const c=B.c,st=B.st,T=TIER(B);
 for(const far of[1,0]){const X=ax+(far?2:0),Y=ay-(far?1:0),F=col=>far?shd(col,.7):col,fa=far?-.15:0;
  if(st==='monarch'){const a1=-2.25+fl*.7+fa,a2=2.55-fl*.4-fa,p1=wpt(X,Y,a1,6),p2=wpt(X,Y,a2,4);ellW(g,p1[0],p1[1],a1,6.5,4,F(c[0]),F(c[1]));ellW(g,p2[0],p2[1],a2,4.5,3,F(c[0]),F(c[1]));
   if(!far){ln(g,X,Y,p1[0],p1[1],c[1]);ln(g,X,Y,p2[0],p2[1],c[1]);for(const q of[wpt(X,Y,a1,11),wpt(X,Y,a1-.35,10),wpt(X,Y,a1+.35,9),wpt(X,Y,a2,7.5)])px(g,q[0],q[1],c[2])}}
  else if(st==='fairy'){const a1=-2.0+fl*.8+fa,a2=-2.75+fl*.5+fa,p1=wpt(X,Y,a1,7),p2=wpt(X,Y,a2,6);ellW(g,p1[0],p1[1],a1,7.5,2,F(c[0]),F(c[1]),.75);ellW(g,p2[0],p2[1],a2,6.5,1.8,F(c[0]),F(c[1]),.75);
   if(!far&&T>=3&&Math.sin(GT*5)>.3){const q=wpt(X,Y,a1,13);px(g,q[0],q[1],c[2])}}
  else if(st==='luna'){const a1=-2.2+fl*.7+fa,a2=2.45-fl*.4-fa,p1=wpt(X,Y,a1,5.5),p2=wpt(X,Y,a2,4);ellW(g,p1[0],p1[1],a1,6,4,F(c[0]),F(c[1]));ellW(g,p2[0],p2[1],a2,4,2.5,F(c[0]),F(c[1]));
   const tl=wpt(X,Y,a2,7.5);for(let i=0;i<6;i++)px(g,tl[0]-i*.7+Math.sin(GT*3+i*.6)*.6,tl[1]+i,F(c[0]));if(!far){disc(g,p1[0],p1[1],1,c[2]);px(g,p1[0],p1[1],c[1])}}
  else if(st==='dusk'){const a1=-2.3+fl*.7+fa,a2=2.5-fl*.4-fa,p1=wpt(X,Y,a1,5.5),p2=wpt(X,Y,a2,3.5);ellW(g,p1[0],p1[1],a1,6,4.5,F(c[0]),F(c[1]));ellW(g,p2[0],p2[1],a2,4,3.5,F(c[0]),F(c[1]));
   if(!far){for(const q of[p1,p2]){disc(g,q[0],q[1],1,c[2]);px(g,q[0],q[1],c[1])}}}
  else{const fb=Math.floor(GT*30)%2,a1=-1.9+(fb?.25:-.1)+fa,a2=-2.6+(fb?.15:-.05)+fa,p1=wpt(X,Y-2,a1,4),p2=wpt(X,Y-2,a2,3);ellW(g,p1[0],p1[1],a1,4.5,2.5,F(c[0]),F(c[1]),.7);ellW(g,p2[0],p2[1],a2,3.5,2,F(c[0]),F(c[1]),.7)}}}
function wingTips(ax,ay,fl){const e=wpt(0,0,-2.1+fl,8.5),E=[ax+e[0],ay+e[1]],t=wpt(0,0,-2.8+fl*1.25,10),Tt=[E[0]+t[0],E[1]+t[1]],out=[];
 for(let i=0;i<=11;i+=2){const k=i/11,P=k<.5?[lerp(ax,E[0],k*2),lerp(ay,E[1],k*2)]:[lerp(E[0],Tt[0],(k-.5)*2),lerp(E[1],Tt[1],(k-.5)*2)],len=4+k*10,a=1.95+fl*.4-k*.55;out.push([P[0]+Math.cos(a)*len*.5-k*4,P[1]+Math.sin(a)*len])}return{E,T:Tt,tips:out}}
function drawBack(g,B,p,R2,ph,pc){if(!B||B.k==='none')return;const{S,Hp}=R2,t=p.t,c=B.c,T=TIER(B),air=p.anim==='jump'||p.anim==='fall'||p.anim==='dash'||(p.anim==='victory'&&(p.voy||0)<-2),
 strap=(x0,y0,x1,y1,col)=>{if(ph)ln(g,x0,y0,x1,y1,col,1)};
 switch(B.k){
 case'wings':{if(ph)return;const ax=S[0]-1,ay=S[1]+1,fl=Math.sin(t*(air?15:2.4))*(air?.5:.16),st=B.st;
  if(st==='monarch'||st==='fairy'||st==='luna'||st==='dusk'||st==='bee'){insectWings(g,B,ax,ay,fl);return}
  if(st==='lobe'){for(const far of[1,0]){const o=far?2:0,c0=far?shd(c[0],.75):c[0];for(let i=0;i<=12;i++){const a=-2.9+i*.13+fl*.6,r=(i<7?11:8)*(.75+Math.sin(i/12*3.14)*.4);ln(g,ax+o,ay,ax+o+Math.cos(a)*r,ay+Math.sin(a)*r,i%3?c0:c[1])}}return}
  if(st==='shard'||st==='mech'){for(const far of[1,0])for(let i=0;i<4;i++){const a=-2.7+i*.32+fl*(far?.5:.8),r=14-i*2,o=far?2:0,col=far?shd(c[0],.7):c[0];ln(g,ax+o,ay,ax+o+Math.cos(a)*r,ay+Math.sin(a)*r,col,2);px(g,ax+o+Math.cos(a)*(r+1),ay+Math.sin(a)*(r+1),c[2]);if(st==='mech')px(g,ax+o+Math.cos(a)*r*.5,ay+Math.sin(a)*r*.5,c[1])}if(st==='mech')disc(g,ax,ay,1,c[1]);return}
  if(st==='seraph'){const W2={c,st:'feather'};wingBone(g,ax+2,ay+1,W2,fl*.6+.7,true);wingBone(g,ax+1,ay,W2,fl*.7+.3,true);wingBone(g,ax,ay-1,W2,fl-.1,false);return}
  const wb=st==='drake'?{c,st:'bat'}:st==='phoenix'?{c,st:'feather'}:B;
  wingBone(g,ax+2,ay-1,wb,fl*.7+.12,true);wingBone(g,ax,ay,wb,fl,false);
  if(st==='phoenix'){const w=wingTips(ax,ay,fl);w.tips.forEach((q,i)=>{const on=(Math.floor(GT*10)+i)%3;px(g,q[0],q[1]-1,on?c[1]:c[2]);if(on===2)px(g,q[0],q[1]-2,c[2])})}
  if(st==='drake'){const w=wingTips(ax,ay,fl);px(g,w.E[0],w.E[1]-1,c[2]);px(g,w.E[0],w.E[1]-2,c[2]);px(g,w.T[0]-1,w.T[1],c[2]);px(g,w.T[0]-2,w.T[1]+1,c[2])}return}
 case'cape':{if(ph){if(B.st==='royal'){rc(g,S[0]-3,S[1]-2,6,2,'#f4f0e8');px(g,S[0]-2,S[1]-1,'#1a1418');px(g,S[0]+1,S[1]-2,'#1a1418');px(g,S[0]+2,S[1]-1,c[1])}return}const cl=p.cloak.map(q=>[(q.x-p.wx)*p.face,q.y-p.wy]);for(let i=0;i<cl.length-1;i++){const w=Math.max(4,9-i);ln(g,cl[i][0]-2,cl[i][1]+1,cl[i+1][0]-2,cl[i+1][1]+2,c[0],w)}
  const l=cl[cl.length-1];
  if(B.st==='ragged'){for(let dx=-5;dx<=1;dx++)rc(g,l[0]+dx,l[1]+4,1,(dx&1)?2:1,shd(c[0],.75))}else ln(g,l[0]-5,l[1]+4,l[0]+1,l[1]+4,c[1],1);
  px(g,S[0]+1,S[1]-1,c[1]);if(B.stars)for(let i=1;i<cl.length;i++)if(Math.sin(GT*3+i*2)>.4)px(g,cl[i][0]-3,cl[i][1]+1,c[2]);return}
 case'bird':{if(!ph)return;const bx=Math.round(S[0]-2),by=Math.round(S[1]-2+(Math.sin(t*3)>.7?-1:0)),v=B.v;
  if(v==='owl'){rc(g,bx-3,by-8,6,8,c[0]);rc(g,bx-2,by-9,4,1,c[0]);px(g,bx-3,by-10,c[1]);px(g,bx+2,by-10,c[1]);px(g,bx-3,by-9,c[1]);px(g,bx+2,by-9,c[1]);rc(g,bx-2,by-4,4,4,c[3]);px(g,bx-1,by-3,c[1]);px(g,bx+1,by-2,c[1]);
   const bl=Math.sin(t*1.3)>.95;rc(g,bx-3,by-8,2,2,bl?c[0]:c[2]);rc(g,bx+1,by-8,2,2,bl?c[0]:c[2]);if(!bl){px(g,bx-2,by-7,'#140c18');px(g,bx+1,by-7,'#140c18')}px(g,bx,by-6,'#e0a040');rc(g,bx-4,by-6,1,4,c[1]);px(g,bx-1,by,'#e0a040');px(g,bx+1,by,'#e0a040');break}
  if(v==='duck'){ell(g,bx-1,by-2,3,2,c[0]);disc(g,bx+1,by-6,2,c[0]);rc(g,bx+3,by-6,2,1,c[2]);rc(g,bx+3,by-5,2,1,shd(c[2],.75));px(g,bx+1,by-7,'#140c18');px(g,bx-4,by-4,c[0]);px(g,bx-2,by-3,lit(c[0],.45));break}
  const par=v==='parrot';ell(g,bx-1,by-3,2,3,c[0]);disc(g,bx+1,by-7,2,par?c[1]:c[0]);
  if(par){px(g,bx+3,by-8,c[2]);rc(g,bx+3,by-7,1,2,c[2]);px(g,bx+4,by-7,'#3a3030');px(g,bx,by-8,'#ffffff')}else rc(g,bx+3,by-7,2,1,c[2]);
  px(g,bx+1,by-8,v==='mech'?c[2]:'#140c18');
  const wc=par?c[3]:c[1];if(air)ln(g,bx-1,by-4,bx-5,by-9+Math.round(Math.sin(t*20)*2),wc,2);else rc(g,bx-2,by-5,2,4,wc);
  if(par){ln(g,bx-2,by,bx-4,by+5,c[3],1);ln(g,bx-1,by,bx-3,by+6,c[1],1)}else ln(g,bx-2,by,bx-4,by+3,c[1],2);px(g,bx,by+1,'#e0a040');
  if(B.coin)drawCoin(g,bx+5,by-6,'#f0c040');
  if(B.hat){rc(g,bx-2,by-9,7,1,'#e0c060');rc(g,bx-1,by-11,4,2,'#e0c060');rc(g,bx-1,by-10,4,1,'#c83a3a')}
  if(v==='mech'){const kf=Math.floor(t*6)%2;px(g,bx-3,by-4,c[3]);if(kf)rc(g,bx-4,by-5,1,3,c[3]);else rc(g,bx-5,by-4,3,1,c[3]);px(g,bx-1,by-2,c[3])}break}
 case'tank':{if(ph){strap(S[0]-1,S[1],S[0]+1,S[1]+5,'#3a3a40');return}for(const o of[0,3]){rc(g,S[0]-9+o,S[1]-3,3,10,c[0]);rc(g,S[0]-9+o,S[1]-3,1,10,c[2]);rc(g,S[0]-9+o,S[1]-4,3,1,c[1]);rc(g,S[0]-9+o,S[1]+7,3,1,c[1]);px(g,S[0]-8+o,S[1]-5,c[1])}
  rc(g,S[0]-8,S[1]-6,4,1,'#5a5a62');ln(g,S[0]-6,S[1]-6,S[0]-3,S[1]-9,'#3a3a40');ln(g,S[0]-3,S[1]-9,S[0]+1,S[1]-7,'#3a3a40');px(g,S[0]-7,S[1]+2,'#ffffff');px(g,S[0]-7,S[1]+3,'#c83a3a');return}
 case'gearpack':{if(ph){strap(S[0]-1,S[1],S[0]+1,S[1]+5,shd(c[0],.6));return}rc(g,S[0]-9,S[1]-1,6,8,c[0]);rc(g,S[0]-9,S[1]-1,6,1,c[2]);px(g,S[0]-8,S[1]+1,c[2]);px(g,S[0]-4,S[1]+1,c[2]);px(g,S[0]-8,S[1]+5,c[2]);px(g,S[0]-4,S[1]+5,c[2]);
  const gx=S[0]-8,gy=S[1]-4,a0=t*2.5;disc(g,gx,gy,2,c[1]);for(let i=0;i<8;i++){const a=a0+i*.785;px(g,gx+Math.round(Math.cos(a)*3.4),gy+Math.round(Math.sin(a)*3.4),c[1])}px(g,gx,gy,c[0]);
  const hx=S[0]-4,hy=S[1]-6;disc(g,hx,hy,1,c[1]);for(let i=0;i<5;i++){const a=-a0*1.6+i*1.257;px(g,hx+Math.round(Math.cos(a)*2.2),hy+Math.round(Math.sin(a)*2.2),c[1])}rc(g,S[0]-10,S[1]-9,1,5,'#5a5a62');return}
 case'quiver':{if(ph){strap(S[0]+2,S[1]-1,S[0]-2,S[1]+7,c[1]);return}ln(g,S[0]-4,S[1]+7,S[0]-9,S[1]-5,c[0],3);ln(g,S[0]-5,S[1]+4,S[0]-8,S[1]+5,c[1],1);ln(g,S[0]-7,S[1]-2,S[0]-10,S[1]-1,c[1],1);
  for(const[a,b,col]of[[-10,-7,c[2]],[-8,-8,'#c83a3a'],[-11,-5,c[2]]]){ln(g,S[0]+a+1,S[1]+b+2,S[0]+a+2,S[1]+b+4,'#c8a070');rc(g,S[0]+a,S[1]+b,2,2,col)}return}
 case'pack':{const X=S[0]-6,Y=S[1]-2;if(ph){strap(S[0]-1,S[1],S[0]+1,S[1]+5,shd(c[0],.6));return}
  rc(g,X-6,Y-1,6,10,c[0]);rc(g,X-6,Y-1,6,3,c[1]);px(g,X-3,Y+2,c[2]);rc(g,X-7,Y+4,2,4,shd(c[0],.8));rc(g,X-5,Y+8,4,1,shd(c[0],.65));px(g,X-6,Y-2,c[1]);px(g,X-1,Y-2,c[1]);
  rc(g,X-8,Y+5,2,3,'#4a4a52');px(g,X-8,Y+4,'#8a8a90');return}
 case'satchel':{if(ph){strap(S[0]+2,S[1]-1,Hp[0]-2,Hp[1]-3,c[1]);return}const X=Hp[0]-5,Y=Hp[1]-5;rc(g,X-5,Y,5,5,c[0]);rc(g,X-5,Y,5,2,c[1]);px(g,X-3,Y+2,c[2]);rc(g,X-5,Y+4,5,1,shd(c[0],.7));return}
 case'bedroll':{if(ph){strap(S[0]-1,S[1],S[0]+1,S[1]+5,shd(c[1],.6));return}rc(g,S[0]-13,S[1]-8,12,5,c[1]);for(const dx of[-10,-7,-4])rc(g,S[0]+dx,S[1]-8,1,5,c[2]);rc(g,S[0]-13,S[1]-8,1,5,shd(c[1],.6));px(g,S[0]-13,S[1]-6,lit(c[1],.35));px(g,S[0]-12,S[1]-7,shd(c[1],.6));
  rc(g,S[0]-10,S[1]-3,6,8,c[0]);rc(g,S[0]-10,S[1]-3,6,1,shd(c[0],.7));return}
 case'basket':{if(ph){strap(S[0]-1,S[1],S[0]+1,S[1]+5,shd(c[0],.6));return}const X=S[0]-11,Y=S[1]-2;ln(g,X+1,Y-5,X+6,Y-5,c[1]);px(g,X,Y-4,c[1]);px(g,X+7,Y-4,c[1]);rc(g,X,Y-3,1,2,c[1]);rc(g,X+7,Y-3,1,2,c[1]);
  ln(g,X+2,Y-1,X,Y-8,'#d8a050',2);px(g,X,Y-8,'#a06a30');rc(g,X,Y,8,7,c[0]);for(let yy=0;yy<7;yy++)for(let xx=(yy&1);xx<8;xx+=2)px(g,X+xx,Y+yy,c[1]);for(let xx=0;xx<8;xx++)px(g,X+xx,Y-1,xx&1?'#ffffff':c[2]);return}
 case'lunchbox':{if(ph)return;const X=S[0]-11,Y=S[1]-1;rc(g,X+1,Y-3,4,1,'#8a8a90');px(g,X+1,Y-2,'#8a8a90');px(g,X+4,Y-2,'#8a8a90');rc(g,X,Y-1,6,7,c[0]);rc(g,X,Y+1,6,1,c[1]);rc(g,X+2,Y+1,2,2,c[2]);px(g,X+1,Y+4,'#ffe060');px(g,X+4,Y+4,lit(c[0],.4));return}
 case'banner':{if(ph)return;const fx=S[0]-4,fy=S[1]-16;ln(g,fx,S[1]+6,fx,fy-1,c[1]);px(g,fx,fy-2,'#f0c040');const wv=i=>Math.round(Math.sin(t*6+i*.8)*(i/7)*1.5);
  if(B.st==='pennant'){for(let i=0;i<8;i++){const h=Math.max(1,6-Math.round(i*.75));rc(g,fx-1-i,fy+wv(i)+Math.floor((6-h)/2),1,h,c[0])}for(let i=0;i<5;i++)px(g,fx-1-i,fy+3+wv(i),c[2])}
  else{for(let i=0;i<8;i++)rc(g,fx-1-i,fy+wv(i),1,6,c[0]);if(B.st==='jolly')for(const[i,r]of[[3,1],[4,1],[5,1],[4,2],[3,3],[5,3],[2,4],[6,4]])px(g,fx-1-i,fy+r+wv(i),c[2]);else{px(g,fx-4,fy+2+wv(3),c[2]);px(g,fx-5,fy+2+wv(4),c[2])}}return}
 case'shield':{if(ph)return;const cx=S[0]-6,top=S[1]-5;for(let i=0;i<12;i++){const w=i<5?7:Math.max(1,7-(i-4));rc(g,cx-Math.floor(w/2),top+i,w,1,c[1])}for(let i=1;i<10;i++){const w=i<5?5:Math.max(1,5-(i-4));rc(g,cx-Math.floor(w/2),top+i,w,1,c[0])}
  rc(g,cx,top+1,1,8,c[2]);rc(g,cx-2,top+3,5,1,c[2]);return}
 case'shell':{if(ph)return;const cx=S[0]-6,cy=S[1]+1;disc(g,cx,cy,4,c[0]);for(let a=0;a<12.5;a+=.3){const r=.3+a*.28;px(g,cx+Math.cos(a)*r,cy+Math.sin(a)*r,c[1])}px(g,cx-2,cy-3,c[2]);px(g,cx-3,cy-2,c[2]);rc(g,cx+1,cy+3,3,1,shd(c[0],.7));return}
 case'lute':{if(ph){strap(S[0]+2,S[1]-1,S[0]-2,S[1]+7,shd(c[1],.8));return}ln(g,S[0]-6,S[1]+3,S[0]-1,S[1]-10,c[1],2);rc(g,S[0]-2,S[1]-12,2,3,c[1]);px(g,S[0]-3,S[1]-11,c[2]);px(g,S[0],S[1]-11,c[2]);
  ell(g,S[0]-7,S[1]+5,3,3,c[0]);disc(g,S[0]-6,S[1]+3,2,c[0]);px(g,S[0]-6,S[1]+4,'#2a1810');ln(g,S[0]-7,S[1]+6,S[0]-2,S[1]-9,c[2]);rc(g,S[0]-9,S[1]+7,3,1,shd(c[0],.7));return}
 case'drums':{if(ph)return;const cx=S[0]-3,cy=S[1]-4,r=9,w=Math.sin(t*1.5)*.08;for(let a=1.9;a<=4.4;a+=.12)px(g,cx+Math.cos(a+w)*r,cy+Math.sin(a+w)*r,c[2]);
  for(let i=0;i<5;i++){const a=1.95+i*.6+w,dx=Math.round(cx+Math.cos(a)*r),dy=Math.round(cy+Math.sin(a)*r);disc(g,dx,dy,2,c[0]);px(g,dx,dy,c[1]);px(g,dx-1,dy-1,lit(c[0],.35));px(g,dx+1,dy+2,c[2])}return}
 case'balloon':{if(ph)return;const bx=Math.round(S[0]-7+Math.sin(t*1.7)*1.5),by=Math.round(S[1]-18+Math.sin(t*2.3));ln(g,S[0]-2,S[1]+1,bx-1,S[1]-8,'#e8e0d0');ln(g,bx-1,S[1]-8,bx,by+5,'#e8e0d0');
  if(B.st==='star'){bigStar(g,bx,by,c[0],c[2]);px(g,bx-1,by-1,c[2]);px(g,bx+1,by+2,c[1])}else{ell(g,bx,by,3,4,c[0]);rc(g,bx-1,by+3,3,1,c[1]);px(g,bx+2,by+1,c[1]);px(g,bx+2,by+2,c[1]);px(g,bx-1,by-2,c[2]);px(g,bx-2,by-1,c[2]);px(g,bx,by+5,c[1])}return}
 case'serpent':{if(ph)return;for(let i=9;i>=0;i--){const x=S[0]-4-i*2.2,y=S[1]-3-Math.sin(t*4-i*.7)*2.5-i*.5,r=Math.max(1,Math.round(3-i*.22));disc(g,x,y,r,c[0]);px(g,x,y-r,c[1]);if(r>1)px(g,x,y+r-1,c[2])}
  const tx=S[0]-4-10*2.2,ty=S[1]-3-Math.sin(t*4-7)*2.5-5;px(g,tx,ty,c[1]);px(g,tx-1,ty-1,c[1]);px(g,tx-1,ty+1,c[1]);return}
 case'shards':{for(let i=0;i<3;i++){const a=t*2+i*2.094,front=Math.sin(a)>0;if((ph===1)!==front)continue;const ox=Math.round(S[0]+Math.cos(a)*10),oy=Math.round(S[1]-3+Math.sin(t*3+i)*2),col=i%2?c[1]:c[0];
  px(g,ox,oy-2,col);rc(g,ox-1,oy-1,3,2,col);px(g,ox,oy+1,col);px(g,ox,oy+2,shd(col,.7));px(g,ox-1,oy-1,c[2])}return}
 case'hoop':{if(ph)return;const cx=S[0]-3,cy=S[1]+1;ringPx(g,cx,cy,10,c[1]);ringPx(g,cx,cy,9,shd(c[1],.7));for(let i=0;i<12;i++){const a=i*.5236+t*1.2,x=Math.round(cx+Math.cos(a)*10),y=Math.round(cy+Math.sin(a)*10);px(g,x,y-1,c[0]);if(Math.sin(t*14+i*2)>0)px(g,x,y-2,c[2])}return}
 case'orbit':{const a=t*3,front=Math.sin(a)>0;if((ph===1)!==front)return;const ox=Math.round(S[0]+Math.cos(a)*10),oy=Math.round(S[1]-3+Math.sin(a*2)*2),td=Math.sin(a)>0?-1:1;
  px(g,ox+td*3,oy+2,c[2]);px(g,ox+td*2,oy+1,c[2]);disc(g,ox,oy,2,c[0]);px(g,ox-1,oy-1,c[1]);px(g,ox-1,oy,'#2a3a4a');px(g,ox+1,oy,'#2a3a4a');return}}}

/* ---- spells: glow and afterimage are tier-gated ---- */
function drawBolt(g,q,sp){const c=sp.cols,x=Math.round(q.x),y=Math.round(q.y),dir=Math.sign(q.vx)||1,T=TIER(sp);
 if(T>=2){g.save();g.globalCompositeOperation='lighter';g.globalAlpha=.16;disc(g,x,y,6,c[1]);g.globalAlpha=.24;disc(g,x,y,4,c[1]);if(T>=3){g.globalAlpha=.3;disc(g,x,y,2,c[0])}g.restore()}
 if(T>=3){g.save();g.globalAlpha=.22;drawBolt0(g,{x:q.x-dir*5,y:q.y,vx:q.vx,t:q.t-.03},sp);g.globalAlpha=.45;drawBolt0(g,{x:q.x-dir*2.5,y:q.y,vx:q.vx,t:q.t-.015},sp);g.restore()}
 drawBolt0(g,q,sp);
 if(T>=4){const a=GT*12;px(g,x+Math.round(Math.cos(a)*6),y+Math.round(Math.sin(a)*4),'#ffffff');px(g,x-Math.round(Math.cos(a)*6),y-Math.round(Math.sin(a)*4),c[0])}}
function spellTrail(q,sp){const tr=sp.tr,T=TIER(sp),ray=sp.rainbow&&T>=4;if(R()<(T>=2?.9:.45))part({x:q.x-Math.sign(q.vx)*3+rr(-1,1),y:q.y+rr(-2,2),vx:-q.vx*.1+rr(-15,15),vy:rr(-25,5),life:rr(.2,.45),c:ray?`hsl(${(GT*300+R()*60)%360},90%,65%)`:pick(tr),add:T>=2});
 if(sp.gl&&T>=2&&R()<.12)part({k:'gl',gl:sp.gl,x:q.x-Math.sign(q.vx)*5,y:q.y+rr(-3,3),vx:-q.vx*.05,vy:rr(-20,-5),life:.5,c:pick(tr),add:true})}
function boltX(g,q,sp,x,y,dir,c,f,t){switch(sp.k){
 case'rock':if(Math.floor(t*10)%2){rc(g,x-2,y-1,4,3,c[1]);px(g,x-1,y-2,c[1]);px(g,x+2,y,c[1]);px(g,x-2,y+1,c[2]);px(g,x+1,y+1,c[2]);px(g,x-1,y-1,c[0])}else{rc(g,x-1,y-2,3,4,c[1]);px(g,x-2,y-1,c[1]);px(g,x+2,y,c[1]);px(g,x+1,y+1,c[2]);px(g,x,y-1,c[0])}return 1;
 case'mallow':if(Math.floor(t*8)%2){rc(g,x-2,y-1,4,3,c[0]);rc(g,x-2,y-1,1,3,c[2]);px(g,x+1,y+1,c[1])}else{rc(g,x-1,y-2,3,4,c[0]);rc(g,x-1,y-2,3,1,c[2]);px(g,x,y+1,c[1])}return 1;
 case'bean':if(Math.floor(t*12)%2){ell(g,x,y,2,1,c[1]);px(g,x,y+1,c[2])}else{ell(g,x,y,1,2,c[1]);px(g,x+1,y,c[2])}px(g,x-1,y-1,c[0]);return 1;
 case'meatball':disc(g,x,y,2,c[1]);px(g,x-1,y-1,c[0]);for(const[a,b]of[[1,1],[-1,1],[1,-1]])px(g,x+a,y+b,c[2]);px(g,x-dir*3,y+(f?1:2),'#c83a2a');return 1;
 case'goo':{const w=f?3:2;ell(g,x,y,w,5-w,c[2]);ell(g,x+dir,y,w-1,Math.max(1,4-w),c[1]);px(g,x+dir,y-1,c[0]);px(g,x-dir*2,y+2+f,c[1]);return 1}
 case'wisp':px(g,x+dir*2,y,c[0]);rc(g,x-1,y-1,3,3,c[1]);px(g,x,y,c[0]);px(g,x-dir*2,y-1+f,c[1]);px(g,x-dir*2,y+1,c[2]);px(g,x-dir*3,y,c[2]);px(g,x-dir*4,y+(f?-1:1),c[2]);return 1;
 case'icecube':if(Math.floor(t*10)%2){rc(g,x-2,y-2,4,4,c[1]);rc(g,x-2,y-2,4,1,c[0]);rc(g,x-2,y-2,1,4,c[0]);px(g,x+1,y+1,c[2])}else{px(g,x,y-3,c[1]);rc(g,x-1,y-2,3,1,c[1]);rc(g,x-2,y-1,5,2,c[1]);rc(g,x-1,y+1,3,1,c[1]);px(g,x,y+2,c[2]);px(g,x-1,y-1,c[0])}return 1;
 case'drop':disc(g,x,y,2,c[1]);px(g,x-dir*3,y,c[1]);px(g,x-dir*3,y-1,c[1]);px(g,x-dir*4,y-1,c[1]);px(g,x-dir*5,y-2,c[2]);px(g,x-1,y-1,c[0]);px(g,x+dir,y+1,c[2]);return 1;
 case'corn':ell(g,x,y,3,1,c[1]);for(let i=-2;i<=2;i+=2){px(g,x+i,y,c[0]);px(g,x+i+1,y-1,shd(c[1],.8))}ln(g,x-dir*3,y,x-dir*6,y-2-f,c[2]);ln(g,x-dir*3,y,x-dir*6,y+2,c[2]);return 1;
 case'bee':rc(g,x-2,y-1,5,3,c[1]);rc(g,x-1,y-1,1,3,c[2]);rc(g,x+1,y-1,1,3,c[2]);px(g,x+dir*3,y,c[2]);px(g,x-dir*3,y,c[2]);g.globalAlpha=.8;px(g,x-1,y-2-f,'#ffffff');px(g,x,y-2-f,'#ffffff');px(g,x,y-3,'#ffffff');g.globalAlpha=1;return 1;
 case'firefly':{const on=Math.sin(t*14)>-.3;rc(g,x-1,y-1,3,2,c[2]);px(g,x+dir*2,y-1,c[2]);rc(g,x-dir*3,y-1,2,2,on?c[0]:c[1]);if(f){px(g,x,y-2,c[1]);px(g,x-dir,y-3,c[1])}else{px(g,x,y+1,c[1]);px(g,x-dir,y+2,c[1])}return 1}
 case'fireball':disc(g,x,y,3,c[2]);disc(g,x+dir,y,2,c[1]);px(g,x+dir,y-1,c[0]);px(g,x+dir*2,y,c[0]);for(let i=0;i<4;i++){const yy=y-2+i+(((Math.floor(t*20)+i)%3)-1);px(g,x-dir*(4+(i%2)),yy,c[1]);px(g,x-dir*(5+(i%2)*2),yy,c[2])}return 1;
 case'lance':ln(g,x-dir*8,y,x+dir*5,y,c[2],3);ln(g,x-dir*7,y,x+dir*5,y,c[1],1);px(g,x+dir*6,y,c[0]);px(g,x+dir*7,y,c[0]);px(g,x+dir*3,y-2,c[1]);px(g,x+dir*3,y+2,c[1]);for(let k=-6;k<4;k+=3)px(g,x+dir*k,y-1,c[0]);return 1;
 case'plane':{const yy=y+Math.round(Math.sin(t*8));ln(g,x-dir*4,yy-2,x+dir*3,yy,c[1]);ln(g,x-dir*4,yy+1,x+dir*3,yy,c[1]);ln(g,x-dir*4,yy-1,x-dir*4,yy+1,c[1]);ln(g,x-dir*3,yy,x+dir*2,yy,c[2]);px(g,x-dir*3,yy+2,c[2]);return 1}}
 return 0}

/* ---- melee: swing colour is tier-gated ---- */
const SMEAR0=['#4a4a58','#8a8a9a','#d0d0dc','#f0f0f4'];
function smearCols(m){const T=TIER(m),a=m.arc;if(!a||T<=1)return SMEAR0;if(T===2)return[a[0],a[1],a[2],a[2]];if(T>=5){const h=(GT*90)%360;return m._hf===Math.floor(GT*10)?m._ha:(m._hf=Math.floor(GT*10),m._ha=a.map(c=>hueRot(c,h)))}return a}

/* ---- hit effects: every item a distinct shape ---- */
function hitFx(x,y,H){H=H||EQL.hit;const c=H.cols,T=TIER(H),add=T>=2,hs=H.hs||'spark',gl=H.gl,mc=()=>(H.multi&&T>=4)?`hsl(${R()*360|0},90%,65%)`:pick(c);
 switch(hs){
 case'puff':for(let i=0;i<5;i++)part({k:'dust',x:x+rr(-3,3),y:y+rr(-3,3),vx:rr(-45,45),vy:rr(-45,10),drag:4,life:rr(.35,.6),s:rr(2,3.5),c:c[i%2]});break;
 case'crumb':for(let i=0;i<9;i++)part({x,y,vx:rr(-60,60),vy:rr(-100,-20),g:320,drag:1,life:rr(.4,.7),s:R()<.5?2:1,c:pick(c)});break;
 case'pepper':for(let i=0;i<12;i++)part({x:x+rr(-2,2),y:y+rr(-2,2),vx:rr(-50,50),vy:rr(-60,0),g:200,drag:2,life:rr(.3,.55),c:pick(c)});break;
 case'flick':for(let i=0;i<6;i++)part({k:'gl',gl:gl||'flame',x:x+rr(-4,4),y:y+rr(-2,2),vx:rr(-25,25),vy:rr(-80,-30),drag:2,life:rr(.3,.55),c:pick(c),add});break;
 case'star4':part({k:'imp',x,y,s:7,life:.18,c:c[0],add:true});sparks(x,y,4,c[1]);break;
 case'float':for(let i=0;i<5;i++)part({k:'gl',gl:gl||'heart',x:x+rr(-5,5),y:y+rr(-3,3),vx:rr(-18,18),vy:rr(-55,-25),drag:1.5,life:rr(.5,.85),c:pick(c),add});break;
 case'needle':for(let i=0;i<6;i++){const a=i*1.047+R()*.4,s=rr(180,240);part({k:'spark',x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,drag:7,life:rr(.1,.18),c:pick(c),add:true})}break;
 case'flutter':for(let i=0;i<7;i++)part({k:gl?'gl':'leaf',gl,ph:R()*6,sway:1,x,y,vx:rr(-60,60),vy:rr(-75,-20),g:110,drag:2.5,life:rr(.5,.9),c:pick(c)});break;
 case'confetti':for(let i=0;i<10;i++)part({k:'leaf',ph:R()*6,sway:1,x,y,vx:rr(-70,70),vy:rr(-110,-30),g:150,drag:2.2,life:rr(.6,1),c:mc()});break;
 case'splat':part({k:'dust',x,y,s:3,life:.22,c:c[0]});for(let i=0;i<8;i++)part({x,y,vx:rr(-80,80),vy:rr(-120,-30),g:420,drag:.5,life:rr(.35,.6),s:R()<.4?2:1,c:pick(c)});break;
 case'fountain':for(let i=0;i<5;i++)part({k:'gl',gl:gl||'spark',x,y,vx:rr(-70,70),vy:rr(-150,-60),g:380,drag:.6,life:rr(.5,.8),c:pick(c)});break;
 case'shards':part({k:'imp',x,y,s:5,life:.14,c:c[1],add:true});for(let i=0;i<6;i++){const a=R()*6.283,s=rr(60,130);part({k:'gl',gl:'shard',x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s-30,g:260,drag:1,life:rr(.35,.6),c:pick(c)})}break;
 case'pillar':part({k:'pillar',x,y:y+10,h:28,s:5,life:.38,c:c[0],add:true});for(let i=0;i<4;i++)part({k:'gl',gl:gl||'cross',x:x+rr(-4,4),y:y+rr(-6,6),vy:rr(-50,-20),drag:1,life:rr(.4,.7),c:pick(c),add:true});break;
 case'dizzy':for(let i=0;i<3;i++)part({k:'orb',gl:gl||'star',x,y:y-6,rad:7,ph:i*2.094,life:.7,c:pick(c),add});sparks(x,y,3,c[0]);break;
 case'zap':part({k:'imp',x,y,s:5,life:.12,c:'#ffffff',add:true});for(let i=0;i<4;i++)part({k:'zz',x,y,ang:R()*6.283,len:rr(9,15),seed:R()*100|0,life:.18,c:pick(c),add:true});break;
 case'comic':part({k:'comic',x,y:y-4,s:11,seed:R()*6,w:H.word,life:.5,c:c[1]});if(H.zz)for(let i=0;i<3;i++)part({k:'zz',x,y,ang:R()*6.283,len:rr(10,16),seed:R()*100|0,life:.2,c:c[1],add:true});
  if(H.conf)for(let i=0;i<8;i++)part({k:'leaf',ph:R()*6,sway:1,x,y,vx:rr(-70,70),vy:rr(-110,-30),g:150,drag:2.2,life:rr(.6,1),c:pick(c)});break;
 case'prism':part({k:'imp',x,y,s:8,life:.2,c:'#ffffff',add:true});for(let i=0;i<6;i++)part({k:'ray',x,y,ang:i*1.047+R()*.3,r0:3,grow:10,len:6,life:.3,c:`hsl(${i*60},90%,65%)`,add:true});break;
 case'corona':for(let i=0;i<12;i++)part({k:'ray',x,y,ang:i*.5236,r0:3,grow:9,len:5,life:.32,c:i%2?c[0]:c[1],add:true});part({k:'imp',x,y,s:4,life:.14,c:c[0],add:true});break;
 case'shatter':part({k:'imp',x,y,s:6,life:.14,c:'#ffffff',add:true});for(let i=0;i<3;i++)part({k:'slash',x:x+rr(-3,3),y:y+rr(-3,3),ang:R()*3.14,len:rr(4,7),life:.3,c:c[1]});
  for(let i=0;i<7;i++){const a=R()*6.283,s=rr(60,140);part({k:'gl',gl:'shard',x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s-40,g:300,drag:.8,life:rr(.4,.7),c:pick(c)})}break;
 case'slash':part({k:'slash',x,y,ang:.8,len:9,life:.28,c:c[1]});part({k:'slash',x,y,ang:-.8,len:9,life:.28,c:c[1]});sparks(x,y,3,c[0]);break;
 default:sparks(x,y,7,c[0]);burst(x,y,5,c,70,{add:true})}
 if(T>=2&&gl&&!['fountain','float','flick','shards','flutter','dizzy','pillar'].includes(hs))for(let i=0;i<3;i++){const a=R()*6.283,s=rr(40,110);part({k:'gl',gl,x,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s-30,g:200,drag:2.5,life:rr(.35,.6),c:mc(),add:!H.multi})}
 if(T>=3&&H.ring)ringFx(x,y,H.ring,12,.25,1);
 if(T>=4){ringFx(x,y,c[2]||c[0],20,.35,1);sparks(x,y,5,'#ffffff',120)}
 if(H.word&&hs!=='comic')part({k:'word',w:H.word,x:x+rr(-4,4),y:y-8,vy:-40,drag:3,life:.55,c:c[1]})}

/* ---- trails: every item a distinct motion ---- */
function trailEmit(T,p,TT){const ts=T.ts||'wisp',add=TT>=2,F=p.face,x=p.x+4,c=()=>T.rainbow&&TT>=4?`hsl(${(GT*400+R()*80)%360},95%,65%)`:pick(T.cols);
 switch(ts){
 case'flutter':if(R()<.45)part({k:T.gl?'gl':'leaf',gl:T.gl,ph:R()*6,sway:1,x:x+rr(-3,3),y:p.y+rr(2,14),vx:-F*rr(10,30),vy:rr(-15,5),g:45,drag:2,life:rr(.6,1),c:c(),add:false});break;
 case'drip':if(R()<.5)part({k:'drip',x:x+rr(-3,3),y:p.y+rr(4,14),vx:-F*rr(5,20),vy:rr(-10,20),g:320,life:rr(.3,.5),c:c()});break;
 case'puff':if(R()<.4)part({k:'dust',x:x+rr(-3,3),y:p.y+rr(6,16),vx:-F*rr(5,20),vy:rr(-25,-8),drag:2,life:rr(.5,.8),s:rr(2,3.5),c:c()});break;
 case'rise':if(R()<.45)part({k:T.gl?'gl':'px',gl:T.gl,x:x+rr(-3,3),y:p.y+rr(4,16),vx:-F*rr(5,15)+rr(-5,5),vy:rr(-40,-15),drag:1,life:rr(.5,.8),c:c(),add});break;
 case'streak':if(R()<.7)part({k:'spark',x:x+rr(-2,2),y:p.y+rr(3,16),vx:-F*rr(150,220),vy:0,drag:6,life:rr(.12,.2),c:c(),add:true});if(TT>=3&&R()<.08)part({k:'zz',x,y:p.y+rr(4,14),ang:F>0?Math.PI:0,len:rr(8,12),seed:R()*100|0,life:.14,c:c(),add:true});break;
 case'sparkle':if(R()<.35)part({k:'gl',gl:T.gl||'spark',x:x+rr(-5,3),y:p.y+rr(2,16),vx:-F*rr(0,8),vy:rr(-4,4),life:rr(.4,.7),c:c(),add:true});break;
 case'fall':if(R()<.3)part({k:'gl',gl:T.gl||'shard',x:x+rr(-3,3),y:p.y+rr(4,14),vx:-F*rr(10,30),vy:rr(-30,0),g:300,drag:.5,life:.5,c:c()});break;
 case'pop':if(R()<.12)burst(x+rr(-6,0),p.y+rr(2,14),4,T.cols,50,{add:true});if(R()<.4)part({x:x+rr(-3,3),y:p.y+rr(4,16),vx:-F*rr(10,30),vy:rr(-10,10),life:.25,c:c(),add:true});break;
 case'print':if(p.ground&&R()<.25){const fx=Math.round(x-F*rr(2,6)),fy=Math.round(p.y+p.h-1);part({x:fx,y:fy,s:2,life:1.2,c:T.cols[0]});for(const[a,b]of[[-1,-2],[1,-2],[2,-1]])part({x:fx+a*F,y:fy+b,life:1.2,c:T.cols[1]})}break;
 default:if(R()<.6)part({x:x+rr(-3,3),y:p.y+rr(4,16),vx:-F*rr(20,60),vy:rr(-10,10),life:.3,c:c(),add:true})}
 if(TT>=2&&T.gl&&!['flutter','rise','sparkle','fall'].includes(ts)&&R()<.18)part({k:'gl',gl:T.gl,x:x+rr(-3,3),y:p.y+rr(3,15),vx:-F*rr(10,40),vy:rr(-15,5),life:.45,c:c(),add:true})}
function trailFx(kind,p,T){T=T||lookOf(p).trail;const TT=TIER(T),fx=p.x+4,fy=p.y+p.h,rc_=()=>T.rainbow&&TT>=4?`hsl(${(GT*400+R()*80)%360},95%,65%)`:pick(T.cols);
 if(kind==='dash')trailEmit(T,p,TT);
 else if(kind==='djump'){if(TT>=2)ringFx(fx,fy,T.ring,14,.3,1);for(let i=0;i<8;i++)trailEmit(T,{x:p.x+rr(-6,6),y:p.y+rr(-2,6),h:p.h,face:R()<.5?1:-1,ground:false},Math.min(TT,1));
  burst(fx,fy,TT>=2?8:5,T.rainbow&&TT>=4?['#ff5f5f','#5fff9a','#5fa8ff']:T.cols,60,{add:TT>=2});
  if(TT>=3&&T.gl)for(let i=0;i<4;i++)part({k:'gl',gl:T.gl,x:fx+rr(-5,5),y:fy,vx:rr(-40,40),vy:rr(-30,20),drag:3,life:.55,c:rc_(),add:true});
  if(TT>=4){ringFx(fx,fy,'#ffffff',22,.4,1);sparks(fx,fy,6,rc_(),110)}}
 else if(kind==='jump'){if(TT>=2&&T.gl&&T.id!=='drift')for(let i=0;i<2;i++)part({k:'gl',gl:T.gl,x:fx+rr(-4,4),y:fy,vx:rr(-25,25),vy:rr(-20,0),drag:3,life:.4,c:rc_(),add:true})}
 else if(kind==='dashstart'){if(TT>=2)ringFx(fx,p.y+9,T.ring,12,.25,1);else for(let i=0;i<3;i++)part({k:'dust',x:fx+rr(-2,2),y:fy-2,vx:-p.face*rr(10,30),vy:rr(-15,-5),drag:3,life:.4,s:2,c:'#8a8a90'})}}

/* ---- tier aura: real particles for epic+ lanterns and legendary+ back items ---- */
function cosAura(p){if(typeof paused!=='undefined'&&paused)return;const now=GT,dt=Math.min(.1,now-(p._aur==null?now:p._aur));p._aur=now;if(!(dt>0))return;const L=lookOf(p);
 const ln_=L.lantern,lt=TIER(ln_);if(lt>=3&&p.lanternW&&isFinite(p.lanternW[0])){const lx=p.lanternW[0],ly=p.lanternW[1]+(p.voy||0);
  if(R()<dt*(lt>=4?7:3.5))part({x:lx+rr(-3,3),y:ly+rr(-2,4),vx:rr(-6,6),vy:rr(-22,-8),drag:1,life:rr(.5,.9),c:R()<.5?ln_.gl:ln_.fl[0],add:true});
  if(lt>=4&&R()<dt*3)part({k:'gl',gl:'spark',x:lx+rr(-7,7),y:ly+rr(-6,6),life:.35,c:'#ffffff',add:true})}
 const B=L.back,bt=TIER(B);if(B&&B.k!=='none'&&bt>=4&&B.c&&R()<dt*(bt>=5?6:3)){const up=!!B.shedUp;part({k:'gl',gl:B.shed||'spark',x:p.wx-p.face*rr(4,13),y:p.wy-rr(12,28)+(p.voy||0),vx:rr(-8,8)-p.face*6,vy:up?rr(-25,-8):rr(-5,15),g:up?0:30,drag:1.5,life:rr(.6,1),c:bt>=5?pick(B.c):B.c[0],add:true})}}
"""

PARTS_JS = r"""case'imp':{const a=k<.5?1:stepA((1-k)*2);if(!a)break;ctx.globalAlpha=a;const s=Math.max(1,Math.round(q.s*(k<.25?1:1-(k-.25)*.6))),r=ramp(q.c),X=Math.round(q.x),Y=Math.round(q.y),d=Math.round(s*.55);
  ln(ctx,X-d,Y-d,X+d,Y+d,r[2],1);ln(ctx,X-d,Y+d,X+d,Y-d,r[2],1);ln(ctx,X-s,Y,X+s,Y,q.c,1);ln(ctx,X,Y-s,X,Y+s,q.c,1);rc(ctx,X-1,Y-1,3,3,r[0]);break}
 case'zz':{if(fr&&k>.5)break;ctx.globalAlpha=stepA(1-k);let x0=q.x,y0=q.y;const ca=Math.cos(q.ang),sa=Math.sin(q.ang);for(let i=1;i<=4;i++){const d=q.len*i/4,o=i<4?((q.seed*7+i*13)%5)-2:0,x1=q.x+ca*d-sa*o,y1=q.y+sa*d+ca*o;ln(ctx,x0,y0,x1,y1,i===1?ramp(q.c)[0]:q.c,1);x0=x1;y0=y1}break}
 case'ray':{ctx.globalAlpha=stepA(1-k);const r0=q.r0+easeOut(k)*q.grow,r1=r0+q.len*(1-k)+1;ln(ctx,q.x+Math.cos(q.ang)*r0,q.y+Math.sin(q.ang)*r0,q.x+Math.cos(q.ang)*r1,q.y+Math.sin(q.ang)*r1,k<.3?ramp(q.c)[0]:q.c,1);break}
 case'pillar':{ctx.globalAlpha=stepA(1-k);const w=Math.max(1,Math.round(q.s*(1-k))),X=Math.round(q.x-w/2),Y=Math.round(q.y-q.h);rc(ctx,X,Y,w,q.h,q.c);if(w>2)rc(ctx,Math.round(q.x),Y,1,q.h,ramp(q.c)[0]);break}
 case'comic':{ctx.globalAlpha=k<.7?1:stepA((1-k)*3);if(!ctx.globalAlpha)break;const s=q.s*(k<.1?k/.1:1),X=Math.round(q.x),Y=Math.round(q.y),dk=shd(q.c,.45);for(const[cc,m]of[[dk,1.18],[q.c,1]]){for(let i=0;i<12;i++){const a=i*.5236+q.seed,r2=(i%2?s*.55:s)*m;ln(ctx,X,Y,X+Math.cos(a)*r2,Y+Math.sin(a)*r2*.75,cc,2)}disc(ctx,X,Y,Math.round(s*.5*m),cc)}
  if(q.w)txtC(ctx,q.w,X,Y-2,'#ffffff',1,'#140c18');break}
 case'slash':{ctx.globalAlpha=stepA(1-k);const L_=q.len*(k<.2?k/.2:1),ca=Math.cos(q.ang),sa=Math.sin(q.ang);ln(ctx,q.x-ca*L_,q.y-sa*L_,q.x+ca*L_,q.y+sa*L_,k<.3?'#ffffff':q.c,k<.4?2:1);break}
 case'orb':{ctx.globalAlpha=stepA(1-k);const a=q.t*9+q.ph;drawGlyph(ctx,q.gl||'star',q.x+Math.cos(a)*q.rad,q.y+Math.sin(a)*q.rad*.45,q.c);break}
 """

MELEE_JS = r"""case'birch':L(-8,0,13,0,c[0],2);for(const k of[-5,-1,3,7,11])D(k,0,'#2a2420');D(9,1,'#2a2420');L(11,0,14,-2,c[1]);D(14,-3,c[2]);D(15,-3,c[2]);break;
 case'coral':L(-8,0,9,0,c[1],2);L(9,0,14,0,c[0],2);L(11,0,13,-3,c[0]);L(12,0,15,2.5,c[0]);L(13,-3,14,-4,c[0]);D(15,0,c[2]);D(14,-4,c[2]);D(15,3,c[2]);D(13,-3,c[2]);break;
 case'obsidian':pole(-8,10);L(10,-1.5,10,1.5,c[1],1);L(11,0,17,0,c[0],2);L(11,-2,14,-1,c[0]);L(11,2,14,1,c[0]);L(12,-1,16,-1,c[2]);D(17,0,c[2]);D(14,-2,c[2]);break;
 case'bamboo':L(-8,0,13,0,c[0],2);for(const k of[-6,-2,2,6,10])L(k,-1.2,k,1.2,c[1]);L(12,0,15,-2,c[2]);D(16,-3,c[2]);D(15,-3,c[2]);break;
 case'dipper':L(-8,0,8,0,c[1],2);for(let k=9;k<=13;k++)L(k,-2,k,2,k%2?c[0]:shd(c[0],.7));D(14,0,c[0]);D(11,3,c[2]);if(Math.sin(t*3)>0)D(11,4,c[2]);break;
 case'hatchet':L(-3,0,6,0,c[1],2);D(-4,0,c[2]);for(let k=4;k<=7;k++)L(k,1,k,3.2,c[0],1);L(4,3.5,7,3.5,c[3]);D(6.5,0,c[2]);break;
 case'pitchfork':pole(-8,10);L(10,-2.5,10,2.5,c[0]);L(10,-2.5,16,-2.5,c[0]);L(10,0,16,0,c[0]);L(10,2.5,16,2.5,c[0]);D(17,-2.5,c[3]);D(17,0,c[3]);D(17,2.5,c[3]);break;
 case'shovel':L(-8,0,10,0,c[0],2);L(-9,-1.5,-9,1.5,c[1]);D(-8,-1.5,c[1]);D(-8,1.5,c[1]);for(let k=10;k<=15;k++)L(k,-3,k,3,c[2]);L(15,-3,15,3,c[3]);L(11,-2,14,-2,lit(c[2],.3));break;
 case'ladle':L(-4,0,8,0,c[1],1);D(-5,-1,c[1]);Dc(11,1,2,c[0]);Dc(11,.5,1,c[2]);D(10,-1,c[3]);break;
 case'kingsword':L(-2,0,1,0,c[1],2);Dc(-3.5,0,1,c[2]);L(1.5,-4,1.5,4,c[2]);D(1,-5,c[2]);D(1,5,c[2]);L(2,0,16,0,c[0],3);L(3,0,14,0,c[3]);D(1.5,0,'#ff3a5a');D(17,0,c[0]);if(Math.sin(t*3)>.8)D(10,-1,'#ffffff');break;
 case'sunglaive':{pole(-8,10);const a0=t*(m.r>=4?2:0);Dc(13,0,2,c[2]);D(13,0,c[3]);for(let i=0;i<8;i++){const a=a0+i*.785;D(13+Math.cos(a)*3.6,Math.sin(a)*3.6,i%2?c[0]:c[3])}break}
 """

ITEMS_JS = r"""
/* ---- cosmetics X: one silhouette per item. Kinds reassigned so no two items share a shape. ---- */
(function(){const S=(id,o)=>{if(IT[id])Object.assign(IT[id],o)};
 // lanterns
 S('shiplamp',{k:'ship'});S('shadelamp',{k:'shade'});S('copperlamp',{k:'hurricane'});S('tinlamp',{k:'tincan'});S('crimson',{k:'signal'});S('tealamp',{k:'lighthouse'});S('woolenlamp',{k:'knit'});
 S('reliquary',{k:'monstrance'});S('crystalball',{k:'fortune'});S('raindrop',{k:'drop'});S('honeyjar',{k:'honeypot'});S('spicejar',{k:'spice'});S('teacup',{k:'teacup'});S('gourd',{k:'gourd'});
 S('festlamp',{k:'festival'});S('geode',{k:'geode'});S('emberheart',{k:'ember'});S('stormjar',{k:'storm'});S('hivelamp',{k:'hive'});
 // back
 S('travelpack',{k:'pack'});S('satchel',{k:'satchel'});S('bedroll',{k:'bedroll'});S('basket',{k:'basket'});S('lunchbox',{k:'lunchbox'});
 S('royalcape',{st:'royal'});S('crimsoncape',{st:'ragged'});S('jolly',{st:'jolly'});S('snowflag',{st:'pennant'});S('goldballoon',{st:'star'});
 S('fairy',{st:'fairy'});S('monarchw',{st:'monarch'});S('lunawings',{st:'luna',shed:'moth'});S('duskwings',{st:'dusk'});S('beewings',{st:'bee'});
 S('seraph',{st:'seraph',shed:'feather',shedUp:1});S('phoenixwings',{st:'phoenix',shed:'flame',shedUp:1});S('drakewings',{st:'drake',shed:'flame',shedUp:1});
 S('angel',{shed:'feather'});S('icewings',{shed:'snow'});S('raven',{coin:1,shed:'coin'});S('crowfriend',{hat:1});S('ducky',{v:'duck'});S('polly',{shed:'feather'});S('owl',{shed:'feather'});
 S('gearpack',{shed:'gear'});S('drumring',{shed:'note',shedUp:1});S('paradedragon',{shed:'coin'});S('shardorbit',{shed:'shard'});S('firehoop',{shed:'flame',shedUp:1});S('royalcape',{shed:'star'});
 // spells
 S('pebble',{k:'rock'});S('marshmallow',{k:'mallow'});S('jellybean',{k:'bean'});S('meatball',{k:'meatball'});S('toxicorb',{k:'goo'});S('violetorb',{k:'wisp'});S('iceball',{k:'icecube'});
 S('droplet',{k:'drop'});S('cornshot',{k:'corn'});S('beeline',{k:'bee'});S('lanternfly',{k:'firefly'});S('fireball',{k:'fireball'});S('crystallance',{k:'lance'});
 // melee
 S('birch',{k:'birch'});S('coral',{k:'coral'});S('obsidian',{k:'obsidian'});S('bamboo',{k:'bamboo'});S('honeydipper',{k:'dipper'});S('hatchet',{k:'hatchet'});S('pitchfork',{k:'pitchfork'});
 S('snowshovel',{k:'shovel'});S('ladle',{k:'ladle'});S('kingsword',{k:'kingsword'});S('sunglaive',{k:'sunglaive'});
 // hit fx: a shape each
 const HS={sparks:'spark',doubloons:'fountain',frostbite:'shards',embers:'flick',splash:'splat',sprocket:'fountain',inkpuff:'puff',starlight:'star4',sporeburst:'float',bones:'fountain',
  sanctify:'pillar',dust:'puff',cartoon:'star4',smitten:'float',confetti:'confetti',ink:'splat',zap:'zap',pow:'comic',prismhit:'prism',flutter:'float',krakoom:'comic',bonk:'dizzy',
  corona:'corona',bangbang:'comic',shatter:'shatter',kindling:'flick',sting:'needle',crumbs:'crumb',flareup:'flick',tada:'comic',strawpuff:'flutter',powder:'puff',splosh:'splat',chalk:'puff',seasoning:'pepper'};
 for(const k in HS)S(k,{hs:HS[k]});S('krakoom',{zz:1});S('tada',{conf:1});
 // trails: a motion each
 const TS={drift:'wisp',seaspray:'drip',flurry:'flutter',cinders:'rise',bubbles:'rise',cogwheel:'fall',smoke:'puff',stardust:'sparkle',spores:'flutter',wraith:'puff',radiance:'sparkle',
  autumn:'flutter',downy:'flutter',toxic:'drip',sweet:'rise',melody:'rise',sakura:'flutter',volt:'streak',gild:'sparkle',voidtrail:'sparkle',prismtrail:'sparkle',wingdust:'flutter',
  static:'streak',inkwash:'drip',fireflies:'rise',northlight:'sparkle',firecrackers:'pop',shardfall:'fall',campsmoke:'puff',pollen:'flutter',bubblegum:'rise',ashfall:'flutter',
  confettitrail:'flutter',chaff:'flutter',freshsnow:'flutter',puddles:'drip',steam:'puff'};
 for(const k in TS)S(k,{ts:TS[k]});
})();
// new designs
add('lantern','birdcage','BIRDCAGE LAMP',2,{k:'birdcage',fr:'#c8a050',fr2:'#6a4a20',gl:'#fff0b0',fl:['#ffe070','#ffb040'],lt:[255,220,140],d:'THE BIRD IS MADE OF LIGHT. IT STAYS.'});
add('back','lute',"WANDERER'S LUTE",2,{k:'lute',c:['#c8904a','#6a4020','#f0e0b0'],d:'THREE SONGS. ALL ABOUT YOU.'});
add('trail','pawprints','MUDDY PAWS',0,{ts:'print',gc:'#8a6a4a',cols:['#6a4a2a','#5a3a1e','#7a5a3a'],ring:'#a08060',d:'SOMEONE WALKED THROUGH THE GARDEN.'});
add('spell','paperplane','PAPER PLANE',1,{k:'plane',cols:['#ffffff','#f0f0e8','#a8a8b8'],tr:['#f0f0e8','#c8c8d0','#a8a8b8'],lt:[230,230,240],d:'FOLDED IN CLASS. THROWN IN ANGER.'});
add('hit','crosscut','CROSSCUT',2,{hs:'slash',cols:['#ffffff','#e0e8f0','#9aa8b8'],ring:'#ffffff',d:'TWO CUTS. ONE MOTION.'});
"""

def apply(rep):
    # retire the old renderers (kept as dead code so the earlier patches' anchors still resolve)
    rep("function drawLantern(g,L,x,y,p){", "function drawLantern_v1(g,L,x,y,p){", 'cosx: retire drawLantern')
    rep("function drawBack(g,B,p,R2,ph,pc){", "function drawBack_v1(g,B,p,R2,ph,pc){", 'cosx: retire drawBack')
    rep("function hitFx(x,y,H){", "function hitFx_v1(x,y,H){", 'cosx: retire hitFx')
    rep("function trailFx(kind,p,T){", "function trailFx_v1(kind,p,T){", 'cosx: retire trailFx')
    rep("function drawBolt(g,q,sp){", "function drawBolt_v1(g,q,sp){", 'cosx: retire drawBolt')
    rep("function spellTrail(q,sp){", "function spellTrail_v1(q,sp){", 'cosx: retire spellTrail')
    rep("const META_KEY='lanternfall_meta_v1';", COSX_JS + "\nconst META_KEY='lanternfall_meta_v1';", 'cosx: renderers')
    rep("f=Math.floor(GT*20)%2,t=q.t;", "f=Math.floor(GT*20)%2,t=q.t;if(boltX(g,q,sp,x,y,dir,c,f,t))return;", 'cosx: bolt kinds')
    rep("default:pole(-8,13)}}", MELEE_JS + "default:pole(-8,13)}}", 'cosx: melee kinds')
    rep("const AR=lookOf(p).melee.arc,", "const AR=smearCols(lookOf(p).melee),", 'cosx: smear tier')
    rep("case'word':ctx.globalAlpha=Math.min(1,(1-k)*3);", PARTS_JS + "case'word':ctx.globalAlpha=Math.min(1,(1-k)*3);", 'cosx: particle kinds')
    rep("c:pick(c),s:2,add:true})}};", "c:pick(c),s:2,add:TIER(PI)>=2})}};", 'cosx: pose tier')
    rep("blit(64,56,32,35,g=>{g.translate(32,44);drawWren(g,p)}", "cosAura(p);blit(64,56,32,35,g=>{g.translate(32,44);drawWren(g,p)}", 'cosx: aura')
    rep("for(const b of BUNDLES){b.value=", ITEMS_JS + "for(const b of BUNDLES){b.value=", 'cosx: items')
