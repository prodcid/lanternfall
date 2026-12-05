# Chapter IV: THE SUNKEN SHORE. Lantern powers (flare + hook), shore theme, Shellback crab, ghost sailor,
# the Drowned Captain, and power-gated secrets in chapters I-III. Applied last by patch16.py.

LV4 = r"""
{name:'SUNKEN SHORE',sub:'CHAPTER IV',theme:'shore',boss:'THE CAPTAIN',hints:['SHELLBACKS BLOCK.  HIT THEM AFTER THEY SNAP','F, B OR MIDDLE CLICK THROWS A FLARE','GHOSTS ARE ONLY HALF HERE.  LIGHT THEM UP','E OR R FIRES THE HOOK AT A RING','THROW A FLARE, THEN HOOK.  OR THE OTHER WAY'],chunks:[
`........................
.................o.o.o..
........................
...........t............
..P...i.........c.......
########################
########################
########################`,
`...............ooo......
........................
............############
.......o....############
.......=....############
..c.........############
########################
########################
########################`,
`............................
..........o...o...o.........
............................
............................
..F..i...................t..
########......~~........####
########..~~.......~~...####
########................####
########................####
########^^^^^^^^^^^^^^^^####
############################
############################`,
`........................
..........v.............
........................
.....o.o.o..............
..................v.....
####=======.......ooo...
####...........========.
####....................
####...C..i...h.........
########################
########################
########################`,
`..............................
.......o......o.o.............
..............................
.................r............
..........r...................
..............................
....................o.........
..............................
..G.i....................t....
######..................######
######^^^^^^^^^^^^^^^^^^######
##############################`,
`............................
............................
......................####..
..................r.........
............................
............o...............
............~~..............
........~~......~~..........
..i....................c....
######................######
######^^^^^^^^^^^^^^^^######
############################`,
`..........................
..........................
..........v...............
..........................
.....======......o.o.o....
..........................
.................======...
..........................
..c.......h.....c.....C.t.
##########################
##########################
##########################`,
`........................
........................
....r..............r....
........................
........................
..===.....~~~~.....===..
........................
................D.......
########################
########################
########################
########################`,
`######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######
######`]}"""

SHORE_THEME = r"""function shShore(X,Y,dT,dL,dR,dB){
 if(Math.min(dL,dR,dB)===0)return[8,14,18];
 if(dT===0)return C('#e8f0e0');
 if(dT<4)return dT===1?(hash(X,Y)<.3?C('#e0d0a0'):C('#d0bc88')):(hash(X,Y)<.25?C('#b8a070'):C('#c4ac7a'));
 if(dT===4||(dT===5&&hash(X,7)<.5))return C('#4a4030');
 const cs=9,cx=Math.floor(X/cs),cy=Math.floor(Y/cs),hh=hash(cx*5+3,cy*11+1);
 if(hh<.22&&dT>6){const ox=cx*cs+2+hash(cx,cy)*5,oy=cy*cs+2+hash(cy,cx)*5,dx=X-ox,dy=Y-oy,dd=dx*dx+dy*dy,ra=1.5+hh*6;if(dd<ra*ra)return dd<ra*ra*.3?C('#e8e0d0'):C('#8a948a')}
 if(dT<26&&Math.abs(vnoise(X*.1,Y*.4)-.5)<.03)return C('#1e5a48');
 const n=fbm(X*.06,Y*.09)+(bay(X,Y)-.5)*.2-Math.min(dT,60)/230;
 const pal=['#10161c','#18222a','#202e38','#2a3c48','#344a58'];let col=C(pal[clamp(Math.floor(n*5),0,4)]);
 if(Math.min(dL,dR,dB)===1)col=mul(col,.75);return col}
const THEMES={shore:{id:'shore',sh:shShore,sky:['#081420','#0e2432','#163a44','#2a5a58','#5a8a78'],amb:[6,14,20],dark:.5,lamp:'#ffb45a',dust:'#a8b8a0',
  slime:['#6ad0b0','#2a7a6a','#c8fff0'],bat:'#2a3a4a',cap:['#e0705a','#8a3a2a'],bounce:['#3ac0d0','#1a6a7a','#c0fff8'],wisp:['#9affe0','#3ac0a0','#e8fff8'],song:'shore'},"""

SHORE_BG = r"""
function shoreBG(LW,LH){const sky=skyCanvas(THEMES.shore.sky),g=sky.x,r=mulberry(41);
 for(let i=0;i<120;i++){const x=r()*W|0,y=r()*130|0;px(g,x,y,r()<.2?'#ffffff':'#8ab8c0')}
 disc(g,110,62,16,'#2a4a50');disc(g,110,62,13,'#d8f0e8');disc(g,114,59,11,'#f4fff8');disc(g,106,66,2,'#b8d0c8');disc(g,115,64,1,'#c8e0d8');
 for(let i=0;i<4;i++){const cy=48+i*14;for(let x=0;x<W;x++){const v=vnoise(x*.018+i*7,i*3);if(v>.52)px(g,x,cy+Math.round(Math.sin(x*.025+i)*4),css(C('#3a5a64'),Math.min(.9,(v-.52)*3)))}}
 for(let y=176;y<H;y++){const k=(y-176)/(H-176),c=mixc(C('#1e4048'),C('#08161c'),k);rc(g,0,y,W,1,css(c));for(let x=(y*7)%5;x<W;x+=5)if(bay(x,y)<.25-k*.2)px(g,x,y,css(mixc(c,C('#6ab0a8'),.35)))}
 rc(g,0,176,W,1,'#4a8a88');
 for(let y=178;y<H;y+=3){const w=Math.max(1,Math.round(14-(y-178)*.12));rc(g,110-w/2+Math.round(Math.sin(y)*3),y,w,1,'rgba(220,255,240,.35)')}
 const L0=layer(LW,LH,(g,w)=>{for(let x=0;x<w;x++){const y=Math.round(ridge(x,w,196,[[22,2,.7],[9,5,2],[4,13,.4]]));if(y<186)rc(g,x,y,1,186-y,'#1a3038');if(y<186&&hash(x,4)<.4)px(g,x,y,'#3a5a60')}
  for(const lx of[180,660]){rc(g,lx-4,140,8,40,'#20343a');for(let k=0;k<5;k++)rc(g,lx-4,144+k*8,8,3,'#3a2a30');rc(g,lx-6,134,12,6,'#2a3e44');rc(g,lx-3,128,6,6,'#ffe8a0');px(g,lx-1,130,'#ffffff');tri(g,lx,128,5,6,'#20343a')}});
 const L1=layer(LW,LH,(g,w)=>{const rr2=mulberry(13);for(let i=0;i<4;i++){const x=Math.round(60+i*240+rr2()*80),tilt=(rr2()-.5)*.4;for(const o of[0,-w,w]){const X=x+o;
   for(let k=-40;k<40;k++){const yy=Math.round(208+k*tilt+Math.abs(k)*Math.abs(k)*.006),hh=Math.round(16-Math.abs(k)*.18);rc(g,X+k,yy-hh,1,hh+14,'#122228')}
   const mx=X+Math.round(-8+rr2()*16),my=Math.round(204-tilt*8);ln(g,mx,my,mx+Math.round(tilt*60),my-70,'#122228',2);ln(g,mx-10,my-50,mx+12,my-54,'#122228',1);
   for(let s=0;s<14;s++){const sx=mx+2+s,sy=my-50+((s*5)%7);rc(g,sx,sy,1,10+((s*3)%6),'#1a2e34')}}}
  for(let x=0;x<w;x++){if(hash(x,9)<.5)px(g,x,214+Math.round(Math.sin(x*.2)*1),'#3a6a6a')}});
 const L2=layer(LW,LH,(g,w)=>{const rr2=mulberry(29);rc(g,0,LH-14,w,14,'#0a161c');for(let i=0;i<14;i++){const x=Math.round(rr2()*w),cw=6+Math.round(rr2()*12),h=40+rr2()*90,top=LH-h;for(const o of[0,-w,w]){const X=x+o;
   for(let j=0;j<h;j++){const ww=Math.round(cw*(.6+.4*Math.min(1,j/24))+Math.sin(j*.3+i)*1.5);rc(g,X-ww,top+j,ww*2,1,'#0c1a20');if(j%5===0)px(g,X-ww,top+j,'#1e3a40')}
   for(let k=0;k<5;k++){const ky=top+10+Math.round(rr2()*(h-20));ln(g,X+cw,ky,X+cw+3,ky+6,'#163a30')}}}});
 return{sky,layers:[{c:L0,sp:.06},{c:L1,sp:.16},{c:L2,sp:.32}]}}
function shoreFx(tt){for(let i=0;i<46;i++){const sp=6+hash(i,3)*14,x=((hash(i,1)*W+tt*sp)%W+W)%W|0,y=(180+hash(i,2)*88)|0,a=.1+.12*Math.sin(tt*2+i*1.7);if(a<=0)continue;ctx.fillStyle=`rgba(200,255,240,${a})`;ctx.fillRect(x,y,2+((i*3)%6),1)}
 for(let i=0;i<10;i++){const x=(hash(i,9)*W)|0,y=(40+hash(i,4)*120)|0;if(Math.sin(tt*2.5+i*5)>.85){ctx.fillStyle='rgba(255,255,255,.6)';ctx.fillRect(x,y,1,1)}}}
function shoreDecor(D,r,X,base){if(r()<.55){const bl=[];for(let j=0;j<2+(r()*3|0);j++)bl.push({o:Math.round(r()*4-2),h:3+r()*5,c1:'#3a6a50',c2:pick(['#8ab890','#a8c8a0','#6a9a78'])});D.push({k:'grass',x:X+r()*16,y:base,bl,b:0,bv:0})}
 const q=r();if(q<.12)D.push({k:'crys',x:X+3+r()*10,y:base,h:4+r()*6,c:r()<.5?['#ff7a8a','#b03a5a','#ffd0d8']:['#ffb060','#b06a2a','#ffe0b0']});else if(q<.2)D.push({k:'rubble',x:X+3+r()*10,y:base})}
"""

CH4_JS = r"""
/* ============================== CHAPTER IV: POWERS, SHORE FOES, THE DROWNED CAPTAIN ============================== */
const HOOK_R=132,FLARE_R=130;const fsolid=(x,y)=>{const c=Math.floor(x/16),r=Math.floor(y/16);return solid(c,r)||tileAt(c,r)===3};
CHESTS.push([[20,12,0],[88,10,0],[95,8,1],[127,10,1],[153,5,2],[171,10,0]]);
/* power-gated secrets in the old chapters: a ring route (I), a flare route (II), both (III) */
const SECRETS=[{tiles:[[42,4],[43,4],[44,4],[45,4]],rings:[[52,9],[47,5]],planks:[],chests:[[43,3,2]],emb:[[50,7],[48,6]]},
 {tiles:[[34,4],[35,4],[36,4]],open:[40,41,42,43,44,45,46,47,48,49].flatMap(c=>[[c,1],[c,2],[c,3]]),rings:[],planks:[[47,4],[48,4],[43,4],[44,4],[39,4],[40,4]],chests:[[35,3,2]],emb:[[43,2],[38,2]]},
 {tiles:[[32,2],[33,2],[34,2],[35,2]],ow:[[18,8],[19,8],[20,8]],rings:[[35,7]],planks:[[37,6],[38,6]],chests:[[33,1,2]],emb:[[36,4],[34,0]]}];
function applySecrets(wd){const S=SECRETS[wd.li];if(!S)return;for(const[c,r]of S.open||[])wd.grid[r*wd.w+c]=0;for(const[c,r]of S.tiles)wd.grid[r*wd.w+c]=1;for(const[c,r]of S.ow||[])wd.grid[r*wd.w+c]=2;for(const[c,r]of S.rings)wd.rings.push({x:c*16+8,y:r*16+8});
 for(const[c,r]of S.planks){wd.grid[r*wd.w+c]=5;wd.planks.push({c,r,a:0})}for(const[c,r,t]of S.chests){const ch=mkChest(c*16+8,(r+1)*16,t);ch.secret=1;wd.chests.push(ch)}
 for(const[c,r]of S.emb)wd.items.push({k:'ember',x:c*16+8,y:r*16+8,by:r*16+8,t:R()*6,vx:0,vy:0})}
function powers(){return META.powers||(META.powers={flare:0,hook:0})}
addEventListener('mousedown',e=>{if(e.button===1)e.preventDefault()});

/* ---- flare: arcs, sticks, lights what hides ---- */
function flareR(q){return FLARE_R*(q.life<1.4?.55+.45*q.life/1.4:1)}
function litAt(x,y,pad=0){if(!WD)return false;for(const q of WD.projs)if(q.k==='flare'&&!q.dead){const r=q.stuck?flareR(q):40;if(Math.hypot(q.x-x,q.y-y)<r+pad)return true}return false}
function lit5(c,r){return litAt(c*16+8,r*16+4,4)}
function throwFlare(p){const up=act('up'),dn=act('down');WD.projs.push({k:'flare',x:p.wx+p.face*6,y:p.y+4,vx:p.face*(dn?55:up?95:115)+p.vx*.25,vy:(up?-330:-240)+Math.min(0,p.vy*.3),life:8,t:0,stuck:false});p.castT=.2;sfx('flare')}
function flareTick(q,dt){if(q.stuck){if(R()<.7)part({x:q.x+rr(-1,1),y:q.y-5,vx:rr(-14,14),vy:rr(-50,-20),g:60,life:rr(.2,.45),c:pick(['#fff6c8','#ffb060','#ff6a3a']),add:true});return}
 q.vy+=620*dt;const nx=q.x+q.vx*dt,ny=q.y+q.vy*dt;
 if(fsolid(nx,ny)){if(!fsolid(q.x,ny))q.x=nx;else if(!fsolid(nx,q.y))q.y=ny;q.stuck=true;q.vx=q.vy=0;flareBurst(q);return}
 q.x=nx;q.y=ny;if(R()<.8)part({x:q.x,y:q.y,vx:rr(-10,10),vy:rr(-10,10),life:.3,c:pick(['#ffd27a','#ff7a3a']),add:true});if(q.y>WD.ph+40)q.dead=true}
function flareBurst(q){sfx('flarestick');ringFx(q.x,q.y,'#ffb070',FLARE_R*.55,.5,2);flash('#ffb070',.07);burst(q.x,q.y,14,['#ffffff','#ffd27a','#ff7a3a'],110,{add:true});
 for(const e of WD.enemies){if(e.dead)continue;const d=Math.hypot(e.x+e.w/2-q.x,e.y+e.h/2-q.y);if(d<76&&e.k==='c'&&e.st!=='flip'){e.st='flip';e.tm=2.6;e.vy=-170;e.ground=false;sfx('crab')}}
 const b=WD.boss;if(b&&b.kind==='capt'&&!['dormant','intro','dead','gone'].includes(b.st)&&Math.hypot(b.x+b.w/2-q.x,b.y+b.h/2-q.y)<160){b.litT=2.2;sfx('ghost');burst(b.x+b.w/2,b.y+16,18,['#c8fff0','#7affd0'],90,{add:true})}}

/* ---- hook: fire at a ring, haul in, fling up and over ---- */
function los(x0,y0,x1,y1){const n=Math.ceil(Math.hypot(x1-x0,y1-y0)/6);for(let i=1;i<n;i++){const x=lerp(x0,x1,i/n),y=lerp(y0,y1,i/n);if(solid(Math.floor(x/16),Math.floor(y/16)))return false}return true}
function bestRing(p){let best=null,bs=1e9;const ox=p.wx,oy=p.y+6;for(const r of WD.rings){if(r===p.lastRing&&GT-p.lastRingT<.9)continue;const dx=r.x-ox,dy=r.y-oy,d=Math.hypot(dx,dy);if(d>HOOK_R||d<10||dy>30)continue;if(!los(ox,oy,r.x,r.y))continue;const s=d-(Math.sign(dx)===p.face?50:0);if(s<bs){bs=s;best=r}}return best}
function hookStart(p){const r=bestRing(p);if(!r){sfx('rattle');return}p.hookS={r,t:0,len:0,ph:'fly'};p.dashT=0;p.atkT=0;sfx('hookfire')}
function hookTick(p,dt){const h=p.hookS,r=h.r,ox=p.wx,oy=p.y+6,dx=r.x-ox,dy=r.y-oy,d=Math.hypot(dx,dy)||1;h.t+=dt;p.face=dx>=0?1:-1;
 if(h.ph==='fly'){h.len+=dt*900;p.vy=Math.min(p.vy,120);if(h.len>=d){h.ph='pull';h.t=0;sfx('hooklatch');sparks(r.x,r.y,6,'#ffe8a0');shake(1.5)}return}
 p.vx=dx/d*440;p.vy=dy/d*440;h.len=d;if(R()<.6)part({x:ox,y:oy,vx:-p.vx*.2,vy:-p.vy*.2,life:.25,c:'#e8d080',add:true});
 if(d<12||h.t>1.1||actP('jump')){const j=actP('jump');p.lastRing=r;p.lastRingT=GT;p.hookS=null;p.vy=j?-330:-260;p.vx=p.face*175;p.air=1;p.canDash=true;p.var=false;p.sqY=1.3;p.jbuf=0;trailFx('djump',p);sfx('djump')}}

/* ---- per-frame chapter IV upkeep ---- */
function ch4Update(dt){const p=PL;if(p.flareCD>0)p.flareCD-=dt;if(p.hookS&&(p.dead||p.hurtT>0||p.warp>0))p.hookS=null;
 for(const pk of WD.planks){const on=lit5(pk.c,pk.r);pk.a=approach(pk.a||0,on?1:0,dt*(on?6:3));if(on&&!pk.on)for(let i=0;i<3;i++)part({x:pk.c*16+rr(0,16),y:pk.r*16+2,vx:rr(-8,8),vy:rr(-20,-6),life:.5,c:'#9affe0',add:true});pk.on=on}
 if(!WD.hintR&&!powers().hook&&(WD.rings.some(r=>Math.hypot(r.x-p.wx,r.y-p.wy)<150)||WD.rings.length&&WD.chests.some(c=>c.secret&&c.st!=='open'&&Math.abs(c.x-p.wx)<90&&p.wy-c.y<260&&p.wy>c.y))){WD.hintR=1;toast(WD.li===3?'A HOOK RING. FIND THE HOOK RELIC.':'A HOOK RING. THE HOOK LIES ON THE SUNKEN SHORE.','#e8d080',3.2)}
 if(!WD.hintP&&!powers().flare&&(WD.planks.some(k=>Math.hypot(k.c*16+8-p.wx,k.r*16-p.wy)<150)||WD.planks.length&&WD.chests.some(c=>c.secret&&c.st!=='open'&&Math.abs(c.x-p.wx)<90&&p.wy-c.y<260&&p.wy>c.y))){WD.hintP=1;toast(WD.li===3?'SOMETHING HIDES HERE. FIND THE FLARE.':'GHOST PLANKS. A FLARE FROM THE SHORE WOULD SHOW THEM.','#9affe0',3.2)}
 updateRelics(dt);WD.ringT=powers().hook&&!p.hookS&&!p.dead?bestRing(p):null;
 for(const ch of WD.chests)if(ch.secret&&ch.st==='open'&&!ch.said){ch.said=1;toast('SECRET FOUND','#c8fff0',2.4)}}
function updateRelics(dt){const P=powers(),p=PL;for(const r of WD.relics){r.t+=dt;if(P[r.k]){r.got=1;continue}
 if(!p.dead&&Math.abs(p.wx-r.x)<12&&Math.abs(p.wy-r.y)<24){P[r.k]=1;r.got=1;saveMeta();hitstop=.25;flash('#fff2c8',.5);shake(5);sfx('relic');ringFx(r.x,r.y-18,'#ffd27a',40,.7,2);burst(r.x,r.y-18,30,['#ffffff','#ffd27a',r.k==='flare'?'#ff7a3a':'#c8a050'],140,{add:true});
  if(r.k==='flare'){toast('LANTERN FLARE','#ffb070',3.5);toast('F, B OR MIDDLE CLICK.  IT LIGHTS WHAT HIDES','#fff2c8',4.5)}else{toast('LANTERN HOOK','#e8d080',3.5);toast('E OR R TO HOOK A GLOWING RING','#fff2c8',4.5)}}}}
function ch4Lights(L){for(const q of WD.projs)if(q.k==='flare')L.push({x:q.x,y:q.y-4,r:q.stuck?flareR(q)*1.2:40,c:'rgba(255,150,80,.24)'});
 for(const r of WD.relics)if(!r.got)L.push({x:r.x,y:r.y-20,r:44,c:'rgba(255,210,120,.18)'});
 for(const e of WD.enemies)if(e.k==='v'&&!e.dead)L.push({x:e.x+5,y:e.y+8,r:26,c:`rgba(120,255,210,${.08+.1*(e.vis||.35)})`});
 const b=WD.boss;if(b&&b.kind==='capt'&&b.st!=='dormant'&&b.st!=='gone')L.push({x:b.x+b.w/2,y:b.y+14,r:76,c:'rgba(120,255,210,.18)'})}

/* ---- drawing: planks, rings, relics, chain, tide, HUD ---- */
function drawPlanks(){for(const pk of WD.planks){const X=pk.c*16,Y=pk.r*16;if(X<CX-20||X>CX+W+20)continue;const a=pk.a||0;
 if(a<.95){ctx.globalAlpha=.16+.08*Math.sin(GT*3+pk.c);for(let x=0;x<16;x+=2)px(ctx,X+x+((Math.floor(GT*4)+pk.c)&1),Y,'#7affd0');ctx.globalAlpha=1}
 if(a>.02){ctx.globalAlpha=a;rc(ctx,X,Y-1,16,1,'#0a2420');rc(ctx,X,Y,16,1,'#d8fff4');rc(ctx,X,Y+1,16,2,'#5ac8b0');rc(ctx,X,Y+3,16,1,'#2a7a70');rc(ctx,X,Y+4,16,1,'#0a2420');px(ctx,X+3,Y+1,'#2a7a70');px(ctx,X+11,Y+2,'#2a7a70');if(Math.floor(GT*3+pk.c)%5===0)px(ctx,X+7,Y+5,'#9affe0');ctx.globalAlpha=1}}}
function drawRings(){const tg=WD.ringT;for(const r of WD.rings){if(r.x<CX-20||r.x>CX+W+20)continue;const x=r.x,y=r.y,hot=r===tg;
 for(let k=6;k<26;k+=3)px(ctx,x,y-k,k%6?'#5a4a30':'#3a3020');ringPx(ctx,x,y,4,'#140c18');ringPx(ctx,x,y,3,hot?'#fff0a0':'#c8a050');px(ctx,x-2,y-2,'#f8e098');
 if(!powers().hook){ctx.globalAlpha=.35+.2*Math.sin(GT*2+x);ringPx(ctx,x,y,5,'#7a6a4a');ctx.globalAlpha=1}
 if(hot){ctx.globalAlpha=.5+Math.sin(GT*8)*.5;ringPx(ctx,x,y,6,'#fff0a0');ctx.globalAlpha=1;txtC(ctx,'E',x,y-16,'#fff2c8',1,'#140c18')}}}
function drawRelics(){for(const r of WD.relics){const x=Math.round(r.x),y=Math.round(r.y);rc(ctx,x-7,y-4,14,4,'#3a3a4a');rc(ctx,x-6,y-8,12,4,'#5a5a6a');rc(ctx,x-7,y-9,14,1,'#8a8a9a');rc(ctx,x-5,y-3,10,1,'#2a2a34');px(ctx,x-4,y-6,'#6a6a7a');px(ctx,x+3,y-7,'#4a4a5a');
 if(r.got){px(ctx,x,y-10,'#6a5a40');continue}
 const fy=y-20+Math.round(Math.sin(r.t*2.5)*2);ctx.save();ctx.globalCompositeOperation='lighter';for(let i=0;i<6;i++){const a=i/6*6.283+r.t*.8;ctx.globalAlpha=.14;ctx.fillStyle='#ffd27a';ctx.beginPath();ctx.moveTo(x,fy);ctx.lineTo(x+Math.cos(a-.12)*16,fy+Math.sin(a-.12)*16);ctx.lineTo(x+Math.cos(a+.12)*16,fy+Math.sin(a+.12)*16);ctx.fill()}ctx.restore();
 if(r.k==='flare'){rc(ctx,x-1,fy-3,2,7,'#c03a2a');rc(ctx,x-1,fy-3,1,7,'#ff6a4a');rc(ctx,x-1,fy+3,2,1,'#5a2a20');const f=Math.floor(GT*12)%2;px(ctx,x,fy-4,'#fff6c8');px(ctx,x-1+f,fy-5,'#ffb060');px(ctx,x,fy-6,'#ff7a3a')}
 else{rc(ctx,x,fy-6,1,7,'#c8a050');ln(ctx,x,fy+1,x-3,fy+3,'#c8a050');ln(ctx,x,fy+1,x+3,fy+3,'#c8a050');px(ctx,x-3,fy+2,'#f0d080');px(ctx,x+3,fy+2,'#f0d080');ringPx(ctx,x,fy-8,1,'#8a6a28')}}}
function drawHookChain(){const p=PL,h=p.hookS;if(!h)return;const ox=p.wx,oy=p.y+6,dx=h.r.x-ox,dy=h.r.y-oy,d=Math.hypot(dx,dy)||1,L=Math.min(h.len,d),ux=dx/d,uy=dy/d;
 for(let s=0;s<L;s+=3)px(ctx,Math.round(ox+ux*s),Math.round(oy+uy*s),(s/3)%2<1?'#e8d080':'#8a6a28');const tx=Math.round(ox+ux*L),ty=Math.round(oy+uy*L);px(ctx,tx,ty,'#fff6c8');ringPx(ctx,tx,ty,1,'#c8a050')}
function drawTide(){const b=WD.boss;if(!b||b.kind!=='capt'||!(b.water>.5))return;const top=b.floorY-b.water;ctx.save();ctx.globalAlpha=.55;ctx.fillStyle='#1a6a68';ctx.fillRect(b.ax0,top,b.ax1-b.ax0,b.water+4);ctx.globalAlpha=.85;
 for(let x=b.ax0;x<b.ax1;x++){const y=Math.round(top+Math.sin(x*.15+GT*5)*1.2);px(ctx,x,y,'#9affe0');if((x+Math.floor(GT*20))%7===0)px(ctx,x,y-1,'#e8fff8')}ctx.restore()}
function drawPowersHUD(){const P=powers(),p=PL;let x=7;const y=29;
 if(P.flare){rc(ctx,x,y,9,9,'#140c18');rc(ctx,x+1,y+1,7,7,'#2a2040');rc(ctx,x+4,y+3,2,5,'#c03a2a');px(ctx,x+4,y+2,'#ffd27a');px(ctx,x+5,y+1,'#ff7a3a');if(p.flareCD>0){ctx.globalAlpha=.7;rc(ctx,x+1,y+1,7,Math.ceil(7*p.flareCD/3),'#140c18');ctx.globalAlpha=1}x+=11}
 if(P.hook){rc(ctx,x,y,9,9,'#140c18');rc(ctx,x+1,y+1,7,7,'#2a2040');rc(ctx,x+4,y+2,1,4,'#c8a050');ln(ctx,x+4,y+6,x+2,y+7,'#c8a050');ln(ctx,x+4,y+6,x+6,y+7,'#c8a050');if(WD.ringT){ctx.globalAlpha=.5+Math.sin(GT*8)*.5;rc(ctx,x,y,9,1,'#fff0a0');ctx.globalAlpha=1}}}
function drawFlareProj(q){const x=Math.round(q.x),y=Math.round(q.y),f=Math.floor(GT*16)%2;if(!q.stuck){rc(ctx,x-1,y-1,2,3,'#c03a2a');px(ctx,x,y-2,f?'#fff6c8':'#ffb060')}else{rc(ctx,x,y-3,1,4,'#c03a2a');px(ctx,x,y-4,'#fff6c8');px(ctx,x-1+f,y-5,'#ffb060');px(ctx,x,y-6+f,'#ff6a3a')}}
function drawCball(q){const k=q.t-q.tele,x=Math.round(q.x),y=q.y;if(k<0){const bl=Math.floor(GT*(k>-.35?16:7))%2;rc(ctx,x-5,y-1,11,1,bl?'#ff5a3a':'#8a2a20');ln(ctx,x-3,y-6,x+3,y-2,bl?'#ff7a5a':'#a03a2a');ln(ctx,x+3,y-6,x-3,y-2,bl?'#ff7a5a':'#a03a2a');
  if(k>-.35){const fy=Math.round(lerp(y-230,y-4,(k+.35)/.35));disc(ctx,x,fy,3,'#1a1a22');px(ctx,x-1,fy-1,'#6a6a7a');px(ctx,x+1,fy-3,Math.floor(GT*20)%2?'#ffd27a':'#ff6a3a')}}
 else{const e=Math.min(1,k/.3);ctx.globalAlpha=1-e;disc(ctx,x,y-6,Math.round(4+e*10),e<.4?'#ffd27a':'#6a6a70');ctx.globalAlpha=1}}
function cballTick(q,dt){if(!q.wh&&q.t>q.tele-.4){q.wh=1;sfx('whistle')}if(q.t>=q.tele&&!q.fired){q.fired=true;sfx('cannon');shake(4);burst(q.x,q.y-4,16,['#ffd27a','#ff7a3a','#6a6a70','#3a3a40'],140,{g:200});dust(q.x,q.y,6)}if(q.t>q.tele+.4)q.dead=true}

/* ---- Shellback crab: shell blocks steel until it snaps; a flare flips it ---- */
function crabAI(e,dt,dx,dy,dist,ecx,ecy){const p=PL;e.vy+=GF*dt;if(e.st==='idle'||e.st==='patrol')e.st='walk';const near=Math.abs(dx)<150&&Math.abs(dy)<40&&!p.dead;
 if(e.st==='walk'){if(near)e.face=Math.sign(dx)||e.face;const tv=near?e.face*55:e.face*24;e.vx=approach(e.vx,tv,400*dt);e.cd-=dt;if(near&&Math.abs(dx)<46&&e.cd<=0){e.st='snap';e.tm=.38;e.vx=0;sfx('crab')}}
 else if(e.st==='snap'){e.vx=0;e.tm-=dt;if(e.tm<=0){e.st='lunge';e.tm=.24;e.vx=e.face*210;sfx('crab')}}
 else if(e.st==='lunge'){e.tm-=dt;if(e.tm<=0){e.st='open';e.tm=.8;e.vx=0}}
 else if(e.st==='open'){e.vx=approach(e.vx,0,600*dt);e.tm-=dt;if(R()<dt*6)part({x:ecx+e.face*6,y:e.y+2,vx:rr(-6,6),vy:-rr(10,20),life:.4,c:'#e8f8ff'});if(e.tm<=0){e.st='walk';e.cd=rr(.8,1.6)}}
 else if(e.st==='flip'){e.vx=approach(e.vx,0,600*dt);e.tm-=dt;if(e.tm<=0){e.st='walk';e.cd=1;e.vy=-160;e.ground=false}}
 moveBody(e,dt);if(e.hitW&&e.st==='walk')e.face=-e.face;
 if(e.ground&&(e.st==='walk'||e.st==='lunge')){const fc=Math.floor((ecx+e.face*8)/16),fr=Math.floor((e.y+e.h+2)/16);if(!solid(fc,fr)&&tileAt(fc,fr)!==2){if(near||e.st==='lunge')e.vx=0;else{e.face=-e.face;e.vx=-e.vx}}}}
/* ---- ghost sailor: drifts through walls, only solid when it strikes or in flare light ---- */
function ghostAI(e,dt,dx,dy,dist,ecx,ecy){const p=PL;e.lit=litAt(ecx,ecy,6);e.vis=approach(e.vis??.35,(e.solid||e.lit)?1:.35,dt*4);if(e.st==='idle')e.st='drift';
 if(e.st==='drift'){const ch=dist<190&&!p.dead,tx=ch?p.wx:e.hx+Math.sin(e.t*.6)*20,ty=ch?p.y+5:e.hy+Math.sin(e.t*1.4)*8;e.vx=lerp(e.vx,clamp((tx-ecx)*1.5,-48,48),dt*3);e.vy=lerp(e.vy,clamp((ty-ecy)*1.5,-48,48),dt*3);e.cd-=dt;
  if(dist<52&&e.cd<=0&&!p.dead){e.st='tele';e.tm=.5;e.solid=true;e.vx=e.vy=0;sfx('ghost')}}
 else if(e.st==='tele'){e.tm-=dt;if(R()<.5)part({x:ecx+rr(-5,5),y:ecy+rr(-6,6),vx:0,vy:-10,life:.3,c:'#c8fff0',add:true});if(e.tm<=0){e.st='lunge';e.tm=.32;const a=Math.atan2(dy,dx);e.vx=Math.cos(a)*230;e.vy=Math.sin(a)*230;sfx('swing')}}
 else if(e.st==='lunge'){e.tm-=dt;if(e.tm<=0){e.st='recover';e.tm=.85;e.vx*=.2;e.vy*=.2}}
 else if(e.st==='recover'){e.vx=approach(e.vx,0,300*dt);e.vy=approach(e.vy,0,300*dt);e.tm-=dt;if(e.tm<=0){e.st='drift';e.solid=false;e.cd=rr(1.4,2.2)}}
 e.x+=e.vx*dt;e.y+=e.vy*dt;e.face=dx>0?1:-1;if(R()<dt*14)part({x:ecx+rr(-3,3),y:e.y+e.h,vx:rr(-5,5),vy:rr(4,16),life:rr(.3,.6),c:pick(['#7affd0','#3ac0a0']),add:true})}
function ch4Block(e,kx,mel){if(e.k==='v'&&!e.solid&&!e.lit){whiff(e.x+e.w/2,e.y+e.h/2);return true}
 if(e.k==='c'&&mel&&e.st!=='open'&&e.st!=='flip'){sparks(e.x+e.w/2,e.y+3,8,'#e8f0ff');sfx('clang');hitstop=.04;if(kx){PL.vx=-kx*150;PL.lock=.1}e.vx=(kx||0)*30;return true}return false}
let whiffT=0;function whiff(x,y){burst(x,y,5,['#7affd0','#c8fff0'],50,{add:true});if(GT-whiffT>.15){whiffT=GT;sfx('whiff')}}
function drawCrab(g,e){const st=e.st,fl=st==='flip',t=e.t,sh='#d0503a',shD='#8a2a22',shL='#ff9070',leg='#a03a2a';if(fl){g.translate(0,-7);g.scale(1,-1);g.translate(0,7)}
 const wig=fl?Math.sin(t*20)*2:Math.sin(t*(st==='walk'?18:4))*1.5;for(const s of[-1,1])for(let k=0;k<3;k++){const bx=s*(2+k*2),fx=s*(5+k*2)+(k%2?wig:-wig);ln(g,bx,-4,fx,-1,leg);px(g,fx,0,shD)}
 ell(g,0,-5,7,4,shD);ell(g,0,-6,6,3,sh);rc(g,-4,-8,3,1,shL);px(g,2,-8,shL);for(let k=-4;k<=4;k+=4)px(g,k,-3,shD);
 ln(g,1,-8,1,-11,shD);ln(g,4,-8,4,-11,shD);px(g,1,-12,'#fff6c8');px(g,4,-12,'#fff6c8');px(g,2,-12,'#140c18');px(g,5,-12,'#140c18');
 const up=st==='snap',open=st==='open';const hx=up?10:open?9:8,hy=up?-13:open?-2:-6;ln(g,5,-6,hx,hy,shD,2);ell(g,hx+1,hy-1,3,2,up&&Math.floor(GT*16)%2?'#ffd0a0':sh);px(g,hx+3,hy-2,shL);if(!open)px(g,hx+3,hy,'#140c18');
 ln(g,-5,-6,-8,-4,shD);ell(g,-9,-4,2,1,sh)}
function drawSailor(g,e){const t=e.t,sol=e.solid||e.lit,c1=sol?'#9affe0':'#5ac8b0',c2=sol?'#3a9a88':'#2a7a70';
 for(let i=0;i<4;i++){const w=Math.max(1,4-i),x=Math.round(Math.sin(t*5+i)*1.5);rc(g,x-w,3+i*2,w*2,2,i<2?c2:c1)}
 rc(g,-3,-3,7,7,'#d8f0e8');for(let y=-2;y<4;y+=2)rc(g,-3,y,7,1,c2);disc(g,0,-7,3,c1);rc(g,-3,-11,7,2,'#1e3a3a');px(g,4,-10,'#1e3a3a');px(g,5,-9,'#a03a3a');
 rc(g,-1,-8,1,2,'#0a2020');rc(g,2,-8,1,2,'#0a2020');if(sol){px(g,-1,-8,'#e8fff8');px(g,2,-8,'#e8fff8')}
 const lunge=e.st==='lunge',tele=e.st==='tele',ax=lunge?7:tele?-2:5,ay=lunge?-2:tele?-10:1;ln(g,2,-2,ax,ay,c1);px(g,ax,ay,'#c8a050');
 if(lunge)ln(g,ax+1,ay,ax+8,ay,'#e8f8ff');else ln(g,ax,ay-1,ax+(tele?-3:2),ay-7,'#e8f8ff')}

/* ---- THE DROWNED CAPTAIN ---- */
function captInit(b){const cx=b.x+14;b.kind='capt';b.name='THE DROWNED CAPTAIN';b.w=20;b.h=36;b.x=cx-10;b.y=b.floorY-39;b.home={x:b.x,y:b.y};b.hp=b.max=b.lag=60;b.solid=false;b.litT=0;b.water=0;b.tide=0;b.vis=.42}
function captReset(b){b.water=0;b.tide=0;b.solid=false;b.litT=0;b.saidP2=0;b.vis=.42;WD.enemies=WD.enemies.filter(e=>!e.capt)}
function blinkTo(b,x){burst(b.x+b.w/2,b.y+18,16,['#7affd0','#c8fff0'],90,{add:true});b.x=x;burst(b.x+b.w/2,b.y+18,16,['#7affd0','#c8fff0'],90,{add:true});sfx('ghost')}
function tideTick(b,dt){if(b.tide>0){b.tide-=dt;const T=4.2-b.tide;b.water=T<.8?22*T/.8:b.tide<.8?22*Math.max(0,b.tide)/.8:22}else b.water=Math.max(0,(b.water||0)-dt*30);
 const p=PL;if(b.water>3&&!p.dead&&p.warp<=0&&!p.hookS&&p.wy>b.floorY-b.water+4&&p.wx>b.ax0&&p.wx<b.ax1){hurtPlayer(1,{x:p.wx+(R()<.5?-1:1)})}
 if(b.water>2&&R()<.5)part({x:rr(b.ax0,b.ax1),y:b.floorY-b.water,vx:rr(-10,10),vy:-rr(10,40),g:200,life:.5,c:pick(['#c8fff0','#7affd0']),add:true})}
function updateCapt(dt){const b=WD.boss;if(b.st==='gone')return;b.t2+=dt;b.flash-=dt;b.litT-=dt;b.lag=b.lag>b.hp?b.lag-dt*14:b.hp;const p=PL,pcx=p.wx,bcx=b.x+b.w/2,P2=b.phase>1;
 b.vis=approach(b.vis,(b.solid||b.litT>0)?1:.42,dt*4);tideTick(b,dt);
 if(b.st==='dormant'){if(!p.dead&&pcx>b.ax0+48){b.st='intro';b.t=3;closeGate(b);playSong('capt');sfx('capbell');toast('THE DROWNED CAPTAIN','#7affd0',3)}return}
 if(b.gate<1)b.gate=Math.min(1,b.gate+dt*3);
 if(b.st==='intro'){b.t-=dt;b.rise=clamp(1-(b.t-.6)/2.2,0,1);if(R()<.6)part({x:bcx+rr(-14,14),y:b.floorY-rr(0,8),vx:rr(-10,10),vy:-rr(20,60),life:rr(.5,1),c:pick(['#7affd0','#3ac0a0','#c8fff0']),add:true});if(b.t<=0){b.st='idle';b.t=1}return}
 if(b.st==='dead'){b.t-=dt;b.tide=0;if(R()<.7)burst(b.x+rr(0,b.w),b.y+rr(0,b.h),3,['#7affd0','#c8fff0','#3a9a88','#ffd27a'],120,{g:80});if(R()<.1)shake(3);
  if(b.t<=0){b.st='gone';b.wantDissolve=true;flash('#c8fff0',.8);shake(8);for(const e of WD.enemies)if(e.capt&&!e.dead){e.dead=true;e.wantDissolve=true}
   for(let i=0;i<60;i++)part({x:bcx+rr(-16,16),y:b.y+rr(0,36),vx:rr(-120,120),vy:rr(-200,-40),g:120,drag:1.2,life:rr(1.2,2.4),c:pick(['#7affd0','#c8fff0','#ffd27a']),add:true});
   WD.darkT=.22;WD.exit={x:(b.gateC+12)*16+8,y:b.floorY,t:0,ap:0};openGate(b);playSong('shore');toast('THE CAPTAIN RESTS.  THE SEA LETS GO','#c8fff0',3.5);sfx('portal');
   const bc=mkChest((b.gateC+7)*16+8,b.floorY,2,true);bc.fall=1;bc.fy=b.floorY;bc.y=b.floorY-220;WD.chests.push(bc)}return}
 b.y=lerp(b.y,b.floorY-b.h-3+Math.sin(b.t2*2.4)*2,dt*6);if(b.st!=='dash')b.face=pcx<bcx?-1:1;
 switch(b.st){
 case'idle':{b.solid=false;const tx=clamp(pcx+(bcx<pcx?-80:80)-b.w/2,b.ax0+16,b.ax1-16-b.w);b.x+=clamp(tx-b.x,-55*dt,55*dt);b.t-=dt;
  if(b.t<=0){const opts=['dash','cannon'];if(P2){opts.push('tide');if(WD.enemies.filter(e=>e.capt&&!e.dead).length<2)opts.push('summon')}const o=pick(opts.filter(x=>x!==b.last));b.last=o;b.st=o;b.sub=0;b.t=o==='dash'?.65:o==='cannon'?.5:.6;
   if(o==='dash'){const left=pcx>(b.ax0+b.ax1)/2;blinkTo(b,left?b.ax0+12:b.ax1-12-b.w);b.face=left?1:-1;b.solid=true;sfx('charge')}if(o==='cannon')toast('FIRE','#ff9a7a',1)}break}
 case'dash':if(b.sub===0){b.t-=dt;if(R()<.6)part({x:bcx+rr(-8,8),y:b.y+rr(4,30),vx:0,vy:-20,life:.3,c:'#c8fff0',add:true});if(b.t<=0){b.sub=1;sfx('dashC')}}
  else if(b.sub===1){b.x+=b.face*(P2?380:330)*dt;if(R()<.9)part({x:bcx-b.face*8,y:b.floorY-rr(0,6),vx:-b.face*rr(20,60),vy:-rr(20,80),g:300,life:.4,c:pick(['#c8fff0','#7affd0']),add:true});
   if(b.x<=b.ax0+8||b.x+b.w>=b.ax1-8){b.x=clamp(b.x,b.ax0+8,b.ax1-8-b.w);b.sub=2;b.t=P2?.9:1.15;shake(5);sfx('stomp');sparks(bcx+b.face*12,b.floorY-4,10,'#e8f8ff')}}
  else{b.t-=dt;if(b.t<=0){b.st='idle';b.t=P2?.5:.9;b.solid=false}}break;
 case'cannon':b.t-=dt;if(b.t<=0){const n=P2?7:5,xs=[clamp(pcx,b.ax0+14,b.ax1-14)];let tries=0;while(xs.length<n&&tries++<80){const x=rr(b.ax0+14,b.ax1-14);if(xs.every(q=>Math.abs(q-x)>34))xs.push(x)}
  xs.forEach((x,i)=>WD.projs.push({k:'cball',x,y:b.floorY,t:0,tele:.95+i*.14,life:9}));sfx('cannon');b.st='recover';b.t=1.5}break;
 case'tide':b.t-=dt;if(b.t<=0){b.tide=4.2;sfx('tide');toast('THE TIDE IS COMING IN','#7affd0',1.8);b.st='recover';b.t=4.4}break;
 case'summon':b.t-=dt;if(b.t<=0){for(const sx of[b.ax0+40,b.ax1-40]){const e=mkEnemy('v',sx,b.floorY-60);e.capt=true;e.vis=0;WD.enemies.push(e);burst(sx,b.floorY-60,14,['#7affd0','#c8fff0'],90,{add:true})}sfx('ghost');b.st='recover';b.t=1.1}break;
 case'recover':b.t-=dt;b.solid=false;if(b.t<=0){b.st='idle';b.t=P2?.4:.8}break;
 case'enrage':b.t-=dt;b.solid=false;shake(1.5);if(!b.saidP2){b.saidP2=1;toast('ALL HANDS.  THE TIDE IS MINE','#7affd0',2.5)}if(b.t<=0){b.st='idle';b.t=.3}break}
 if(b.solid&&!p.dead&&p.warp<=0&&overlap(b,p))hurtPlayer(1,{x:bcx})}
function drawCapt(g,b){const t=b.t2,st=b.st,dash=st==='dash'&&b.sub===1,stuck=st==='dash'&&b.sub===2,tele=st==='dash'&&b.sub===0,cast=st==='cannon'||st==='summon',up=st==='tide'||st==='enrage';
 const coat='#1e5a58',coatD='#103a3a',coatL='#3a8a80',trim='#c8a050',skin='#9ad0c0',beard='#2a5a3a',eye=(b.solid||b.litT>0)?'#ffffff':'#c8fff0',hat='#14282c',bl='#e0f0f8';
 const L=dash?4:stuck?3:0,by=-38+Math.round(Math.sin(t*2.4));
 for(let i=0;i<6;i++){const w=Math.max(1,Math.round(7-i*1.2)),x=Math.round(Math.sin(t*4+i*.8)*2)-(dash?i*2:0)+L;rc(g,x-w,by+20+i*3,w*2,3,i<2?coatD:i<4?'#0e2a2c':'#08181a')}
 rc(g,-7+L,by+6,14,16,coat);rc(g,-7+L,by+6,2,16,coatD);rc(g,5+L,by+6,2,16,coatL);rc(g,-1+L,by+6,2,16,trim);for(let y=by+8;y<by+21;y+=4){px(g,L-3,y,trim);px(g,L+2,y,trim)}rc(g,-8+L,by+5,16,2,coatD);rc(g,-8+L,by+5,16,1,trim);
 rc(g,-4+L,by-2,8,8,skin);rc(g,-4+L,by+3,8,3,beard);rc(g,-3+L,by+6,6,2,beard);px(g,-1+L,by+8,beard);px(g,2+L,by+8,beard);
 rc(g,-3+L,by+1,2,1,'#081818');rc(g,1+L,by+1,2,1,'#081818');px(g,-2+L,by+1,eye);px(g,2+L,by+1,eye);
 rc(g,-8+L,by-4,16,2,hat);rc(g,-5+L,by-9,10,5,hat);px(g,-8+L,by-5,hat);px(g,7+L,by-5,hat);rc(g,-5+L,by-4,10,1,trim);px(g,-1+L,by-7,bl);px(g,L,by-7,bl);px(g,-1+L,by-6,'#081818');px(g,L,by-6,bl);ln(g,4+L,by-9,9+L,by-15,'#7affd0');px(g,9+L,by-15,'#e8fff8');
 const sx=5+L,sy=by+8;let hx,hy,tx,ty;
 if(tele){hx=-4+L;hy=by-2;tx=-12+L;ty=by-12}else if(dash){hx=12+L;hy=by+10;tx=26+L;ty=by+10}else if(stuck){hx=9+L;hy=by+18;tx=13+L;ty=-1}else if(cast||up){hx=9+L;hy=by-6;tx=13+L;ty=by-16}else{hx=8+L;hy=by+15;tx=13+L;ty=by+3}
 ln(g,sx,sy,hx,hy,coat,2);disc(g,hx,hy,1,skin);ln(g,hx,hy,tx,ty,bl);px(g,hx,hy+1,trim);px(g,hx+1,hy,trim);
 const ox=-5+L,oy=by+8,ohx=up?-9+L:-8+L,ohy=up?by-6:by+16;ln(g,ox,oy,ohx,ohy,coatD,2);disc(g,ohx,ohy,1,skin)}
function drawCaptBoss(b){if((b.st==='dormant'&&b.rise<=0)||(b.st==='gone'&&!b.wantDissolve))return;const X=b.x+b.w/2,Y=b.y+b.h+Math.round((1-b.rise)*30);
 blit(64,64,32,58,g=>{g.translate(32,58);drawCapt(g,b)},X,Y,{flip:b.face<0,flash:b.flash>0?.9:(b.st==='dead'?Math.abs(Math.sin(GT*20))*.6:0),alpha:b.st==='dead'?1:b.vis*Math.max(.15,b.rise),rim:(b.solid||b.litT>0)?'#c8fff0':null,dissolve:b.wantDissolve,skip:b.wantDissolve});
 if(b.wantDissolve)b.wantDissolve=false}

/* ---- sound ---- */
SFX.flare=()=>{noise({ft:'highpass',f:2000,f2:6000,d:.25,v:.1});tone({type:'sine',f:300,f2:900,d:.2,v:.05});noise({ft:'bandpass',f:3000,d:.4,v:.05,at:.05,q:3})};
SFX.flarestick=()=>{noise({ft:'lowpass',f:1600,f2:300,d:.12,v:.22});noise({ft:'highpass',f:5000,d:1.2,a:.05,v:.05,rev:.4});tone({type:'triangle',f:660,f2:440,d:.18,v:.05,rev:.3})};
SFX.hookfire=()=>{for(let i=0;i<4;i++)noise({ft:'bandpass',f:4200-i*300,d:.03,v:.12,at:i*.035,q:6});tone({type:'square',f:400,f2:1200,d:.14,v:.03,lp:2500})};
SFX.hooklatch=()=>{tone({type:'triangle',f:880,f2:660,d:.12,v:.1});noise({ft:'bandpass',f:2400,d:.08,v:.2,q:4});tone({type:'sine',f:180,f2:120,d:.12,v:.12})};
SFX.relic=()=>{[60,64,67,72,76,79,84].forEach((n,i)=>tone({type:'triangle',f:mf(n),d:.7,v:.06,at:i*.07,rev:.7,pan:i%2?.4:-.4}));tone({type:'sine',f:mf(48),d:1.6,v:.12,rev:.6});noise({ft:'highpass',f:7000,d:1.4,a:.2,v:.05,rev:.8})};
SFX.crab=()=>{noise({ft:'bandpass',f:3200,d:.025,v:.16,q:5});noise({ft:'bandpass',f:2600,d:.025,v:.14,q:5,at:.05});tone({type:'square',f:620,f2:480,d:.05,v:.03,lp:2000})};
SFX.ghost=()=>{for(const d of[-12,12])tone({type:'sawtooth',f:220,f2:170,d:.6,a:.12,v:.025,lp:900,det:d,rev:.8});noise({ft:'bandpass',f:700,f2:400,d:.6,a:.2,v:.05,q:.8,rev:.6})};
SFX.cannon=()=>{noise({ft:'lowpass',f:900,f2:80,d:.5,v:.4});tone({type:'sine',f:90,f2:30,d:.45,v:.32});noise({ft:'bandpass',f:200,d:.8,a:.05,v:.08,rev:.5})};
SFX.whistle=()=>{tone({type:'sine',f:1800,f2:600,d:.38,v:.05,rev:.3});tone({type:'sine',f:1810,f2:605,d:.38,v:.03,pan:.3})};
SFX.tide=()=>{noise({ft:'lowpass',f:500,f2:1400,d:1.6,a:.5,v:.22,rev:.5});noise({ft:'bandpass',f:2400,d:1.2,a:.4,v:.06,q:.6});tone({type:'sine',f:70,f2:50,d:1.5,a:.4,v:.12})};
SFX.whiff=()=>{noise({ft:'highpass',f:3000,f2:1200,d:.1,v:.06});tone({type:'sine',f:500,f2:300,d:.1,v:.02,rev:.4})};
SFX.dashC=()=>{noise({ft:'bandpass',f:1200,f2:3600,d:.3,v:.14,q:1.5});tone({type:'sawtooth',f:180,f2:90,d:.3,v:.05,lp:1200})};
"""

SONGS4 = r"""const SONGS={shore:{bpm:104,ch:[[57,0],[53,1],[55,1],[57,0]],lead:[69,0,72,0,76,76,74,72,71,0,67,0,71,74,72,71,69,0,72,0,76,0,79,77,76,74,72,71,69,0,0,0],arp:2,pad:1,kick:1,hat:1},
 capt:{bpm:132,ch:[[57,0],[53,1],[52,1],[57,0]],lead:[81,0,81,79,77,0,76,0,74,0,76,77,76,0,72,0,81,0,84,83,81,0,79,77,76,0,77,79,81,0,0,0],arp:1,kick:2,hat:1,snare:1},"""

SPIKE_SHORE = r"""function drawSpike(g,X,Y,id,cc){const r=mulberry(cc*31+Y);
 if(id==='shore'){rc(g,X,Y+13,16,3,'#1a2028');for(let k=0;k<3;k++){const cx=X+3+k*5+((r()*2)|0),cy=Y+11-((r()*2)|0);for(let a=0;a<8;a++){const an=a/8*6.283,L=4+((r()*2)|0);ln(g,cx,cy,cx+Math.round(Math.cos(an)*L),cy+Math.round(Math.sin(an)*L),a%2?'#4a2a5a':'#7a4a8a')}disc(g,cx,cy,2,'#2a1438');px(g,cx-1,cy-1,'#9a6aaa')}return}"""

ONEWAY_SHORE = r"""function drawOneWay(g,X,Y,id,cc){if(id==='shore'){rc(g,X,Y-1,16,1,'#0a1418');rc(g,X,Y,16,1,'#b89a6a');rc(g,X,Y+1,16,3,'#7a5a38');rc(g,X,Y+4,16,1,'#2a5a48');rc(g,X,Y+5,16,1,'#0a1418');px(g,X+2,Y+2,'#d8c8a0');px(g,X+13,Y+2,'#d8c8a0');if(cc%3===0)rc(g,X+7,Y+1,1,3,'#5a3a22');if(cc%2)for(let k=0;k<3;k++)px(g,X+4+k*4,Y+6+(k%2),'#2a6a50');return}"""


def apply(rep):
    # ---- data: LV, themes, songs, entities ----
    rep("######`]}];", "######`]}," + LV4 + "];", 'LV4')
    rep("{name:'THORNSPIRE',sub:'CHAPTER III',theme:'spire',", "{name:'THORNSPIRE',sub:'CHAPTER III',theme:'spire',boss:'BRIAR KING',", 'LV3 boss')
    rep("const THEMES={", SHORE_THEME, 'theme shore')
    rep("function getBG(id){if(BG[id])return BG[id];const LW=960,LH=H+12;let b;", "function getBG(id){if(BG[id])return BG[id];const LW=960,LH=H+12;let b;if(id==='shore')return BG[id]=shoreBG(LW,LH);", 'bg shore')
    rep("function skyFx(id,tt){ctx.save();ctx.globalCompositeOperation='lighter';", "function skyFx(id,tt){ctx.save();ctx.globalCompositeOperation='lighter';if(id==='shore'){shoreFx(tt);ctx.restore();return}", 'skyfx shore')
    rep("spire:[['#4a3a80',120,205,.5,.08],['#2a2456',170,250,.6,.22]]};", "spire:[['#4a3a80',120,205,.5,.08],['#2a2456',170,250,.6,.22]],shore:[['#2a5a5a',140,212,.5,.1],['#163a3e',182,256,.6,.24]]};", 'fog shore')
    rep("function drawOneWay(g,X,Y,id,cc){", ONEWAY_SHORE, 'oneway shore')
    rep("function drawSpike(g,X,Y,id,cc){const r=mulberry(cc*31+Y);", SPIKE_SHORE, 'spike shore')
    rep("   if(id==='grove'){const n=2+(r()*3|0);", "   if(id==='shore')shoreDecor(D,r,X,base);else if(id==='grove'){const n=2+(r()*3|0);", 'decor shore')
    rep("if(id==='spire'&&r()<.25)D.push({k:'vine',x:X+2+r()*12,y:top,len:4+r()*12,c:'#5a3a6a'})",
        "if(id==='spire'&&r()<.25)D.push({k:'vine',x:X+2+r()*12,y:top,len:4+r()*12,c:'#5a3a6a'});if(id==='shore'&&r()<.4)D.push({k:'vine',x:X+2+r()*12,y:top,len:4+r()*14,c:'#2a6a5a'})", 'kelp')
    rep("const SONGS={", SONGS4, 'songs')
    rep("k:{w:12,h:18,hp:6}};", "k:{w:12,h:18,hp:6},c:{w:14,h:10,hp:4},v:{w:10,h:16,hp:3,fly:1}};", 'EDEF')
    rep("const EDRAW={", "const EDRAW={c:drawCrab,v:drawSailor,", 'EDRAW')

    # ---- parser: new symbols ----
    rep("case'B':{let ci=0;", "case'c':case'v':wd.enemies.push(mkEnemy(ch,X+8,ch==='v'?Y+8:Y+16));break;case'r':(wd.rings||(wd.rings=[])).push({x:X+8,y:Y+8});break;"
        "case'~':wd.grid[r*w+c]=5;(wd.planks||(wd.planks=[])).push({c,r,a:0});break;case'F':case'G':(wd.relics||(wd.relics=[])).push({k:ch==='F'?'flare':'hook',x:X+8,y:Y+16,t:0,got:0});break;"
        "case'D':{let ci=0;for(let i=0;i<starts.length;i++)if(c>=starts[i])ci=i;wd.boss=mkBoss(X+8,Y+16,starts[ci],starts[ci+1]||w);captInit(wd.boss);break}case'B':{let ci=0;", 'parse')
    rep("wd.tk=0;wd.chestsOpened=0;wd.win=null;", "wd.rings=wd.rings||[];wd.relics=wd.relics||[];wd.planks=wd.planks||[];wd.tk=0;wd.chestsOpened=0;wd.win=null;", 'wd arrays')
    rep("wd.chests.push(mkChest(c*16+8,(r+1)*16,t))}captRoll(wd)}", "wd.chests.push(mkChest(c*16+8,(r+1)*16,t))}applySecrets(wd);captRoll(wd)}", 'secrets hook')

    # ---- physics: spectral planks are one-way platforms while lit ----
    rep("(t===2&&!(o.drop>0)&&pb<=r*16+.5)", "((t===2||(t===5&&lit5(c,r)))&&!(o.drop>0)&&pb<=r*16+.5)", 'plank physics')
    rep("if(p.ground&&down&&p.gt===2)", "if(p.ground&&down&&(p.gt===2||p.gt===5))", 'plank drop')

    # ---- input + player ----
    rep("cast:['KeyV','KeyK','Mouse2']", "cast:['KeyV','KeyK','Mouse2'],flare:['KeyF','KeyB','Mouse1'],hook:['KeyE','KeyR']", 'keymap powers')
    rep("tabL:b(4),tabR:b(5),quit:b(8)}", "tabL:b(4),tabR:b(5),quit:b(8),flare:b(4),hook:b(6)}", 'pad powers')
    rep("if(actP('cast')&&p.castT<=0&&p.dashT<=0){",
        "if(actP('flare')&&powers().flare&&p.dashT<=0){if(p.flareCD>0)sfx('rattle');else{p.flareCD=3;throwFlare(p)}}if(actP('hook')&&powers().hook&&!p.hookS)hookStart(p);if(actP('cast')&&p.castT<=0&&p.dashT<=0){", 'power input')
    rep("const wasG=p.ground,vyb=p.vy;moveBody(p,dt);", "if(p.hookS)hookTick(p,dt);const wasG=p.ground,vyb=p.vy;moveBody(p,dt);", 'hook tick')
    rep("p.hk=null;p.safe={x,y}}", "p.hk=null;p.hookS=null;p.safe={x,y}}", 'hook reset')
    rep("updatePlayer(sdt);updateEnemies(sdt);", "updatePlayer(sdt);ch4Update(sdt);updateEnemies(sdt);", 'ch4 update')

    # ---- enemies ----
    rep("else if(e.k==='k'){e.vy+=GF*dt;const front", "else if(e.k==='c')crabAI(e,dt,dx,dy,dist,ecx,ecy);else if(e.k==='v')ghostAI(e,dt,dx,dy,dist,ecx,ecy);else if(e.k==='k'){e.vy+=GF*dt;const front", 'enemy ai')
    rep("if(!p.dead&&p.warp<=0&&overlap(e,p))hurtPlayer(1,{x:ecx})}", "if(!p.dead&&p.warp<=0&&overlap(e,p)&&!(e.k==='v'&&!e.solid)&&!(e.k==='c'&&e.st==='flip'))hurtPlayer(1,{x:ecx})}", 'enemy contact')
    rep("function damageEnemy(e,d,kx){if(e.dead)return;", "function damageEnemy(e,d,kx,mel){if(e.dead)return;if(ch4Block(e,kx,mel))return;", 'damage block')
    rep("damageEnemy(e,p.combo===3?2:1,p.combo===4?0:kx)", "damageEnemy(e,p.combo===3?2:1,p.combo===4?0:kx,1)", 'melee flag')
    rep("const n=e.k==='k'?3:1+(R()<.5?1:0)", "const n=e.k==='k'?3:(e.k==='c'||e.k==='v')?2:1+(R()<.5?1:0)", 'embers')
    rep("for(const e of WD.enemies)if(!e.dead&&overlap(bx,e))", "for(const e of WD.enemies)if(!e.dead&&!(e.k==='v'&&!e.solid&&!e.lit)&&overlap(bx,e))", 'bolt ghost')
    rep("{flip:e.k!=='s'&&e.face<0,flash:e.flash>0?.9:0,dissolve:e.wantDissolve,skip:e.wantDissolve}", "{flip:e.k!=='s'&&e.face<0,flash:e.flash>0?.9:0,dissolve:e.wantDissolve,skip:e.wantDissolve,alpha:e.k==='v'?(e.vis??.35):undefined}", 'ghost alpha')

    # ---- boss ----
    rep("const bossHittable=b=>b&&!['dormant','intro','dead','gone'].includes(b.st);", "const bossHittable=b=>b&&!['dormant','intro','dead','gone'].includes(b.st)&&!(b.kind==='capt'&&!b.solid&&!(b.litT>0));", 'boss hittable')
    rep("function updateBoss(dt){const b=WD.boss;if(!b||b.st==='gone')return;", "function updateBoss(dt){const b=WD.boss;if(!b||b.st==='gone')return;if(b.kind==='capt'){updateCapt(dt);return}", 'update capt')
    rep("function resetBoss(){const b=WD.boss;openGate(b);", "function resetBoss(){const b=WD.boss;openGate(b);if(b.kind==='capt')captReset(b);", 'reset capt')
    rep("burst(b.x+b.w/2,b.y+20,6,['#3e5228','#5a3a22','#d02040'],90)", "burst(b.x+b.w/2,b.y+20,6,b.kind==='capt'?['#7affd0','#c8fff0','#3a9a88']:['#3e5228','#5a3a22','#d02040'],90)", 'capt hit colours')
    rep("function drawBoss(){const b=WD.boss;", "function drawBoss(){const b=WD.boss;if(b&&b.kind==='capt'){drawCaptBoss(b);return}", 'draw capt')
    rep("txtC(ctx,'THE BRIAR KING',W/2,by-9", "txtC(ctx,b.name||'THE BRIAR KING',W/2,by-9", 'boss name')
    rep("const b=WD.boss;if(b&&b.st!=='dormant'&&b.st!=='gone'&&b.rise>0)", "const b=WD.boss;if(b&&b.kind!=='capt'&&b.st!=='dormant'&&b.st!=='gone'&&b.rise>0)", 'briar light only')

    # ---- projectiles ----
    rep("else if(q.k==='erupt'){", "else if(q.k==='flare')flareTick(q,dt);else if(q.k==='cball')cballTick(q,dt);else if(q.k==='erupt'){", 'proj tick')
    rep("case'erupt':{const h=eruptH(q)", "case'cball':return q.t>=q.tele&&q.t<q.tele+.12?{x:q.x-14,y:q.y-22,w:28,h:22}:null;case'erupt':{const h=eruptH(q)", 'proj box')
    rep("case'bolt':drawBolt(ctx,q,q.sp||EQL.spell);break;", "case'bolt':drawBolt(ctx,q,q.sp||EQL.spell);break;case'flare':drawFlareProj(q);break;case'cball':drawCball(q);break;", 'proj draw')

    # ---- render + lights + HUD ----
    rep("drawObjects();drawDecor();drawChests();drawItems();", "drawObjects();drawDecor();drawPlanks();drawRings();drawRelics();drawChests();drawItems();", 'render world')
    rep("drawBoss();drawGhosts();drawPlayer();drawSmear();drawProjs();", "drawBoss();drawGhosts();drawHookChain();drawPlayer();drawSmear();drawProjs();drawTide();", 'render actors')
    rep("for(const f of flies)L.push(", "ch4Lights(L);for(const f of flies)L.push(", 'lights')
    rep("const bm=hudBump>0?-Math.round(Math.sin(hudBump*20)):0;", "drawPowersHUD();const bm=hudBump>0?-Math.round(Math.sin(hudBump*20)):0;", 'hud powers')

    # ---- progress, save, chapter select ----
    rep("clear:[0,0,0],", "clear:[0,0,0,0],", 'meta clear4')
    rep("chests:[0,0,0],pass:0}}", "chests:[0,0,0],pass:0,powers:{flare:0,hook:0}}}", 'meta powers')
    rep("m.clear=(d.clear||[]).concat([0,0,0]).slice(0,3)", "m.clear=(d.clear||[]).concat([0,0,0,0]).slice(0,4)", 'load clear4')
    rep("addL(META.boss?'BRIAR KING':'BRIAR KING  FIRST KILL',META.boss?150:400,'#ff9ab0');",
        "(WD.boss.kind==='capt'?addL(META.capt?'DROWNED CAPTAIN':'DROWNED CAPTAIN  FIRST KILL',META.capt?180:500,'#7affd0'):addL(META.boss?'BRIAR KING':'BRIAR KING  FIRST KILL',META.boss?150:400,'#ff9ab0'));", 'win boss line')
    rep("if(boss)META.boss++;", "if(boss){if(WD.boss.kind==='capt')META.capt=(META.capt||0)+1;else META.boss++}try{if(li+1<LV.length&&li+1>savedCh())localStorage.setItem('lanternfall_ch',li+1)}catch(e){}", 'win unlock')
    rep("if(WD.li+1<LV.length)loadLevel(WD.li+1);else{", "if(WD.li+1<LV.length&&WD.li!==2)loadLevel(WD.li+1);else{", 'III ends story')
    rep("for(let i=0;i<3;i++){const x=18+i*152,y=46,w=140,h=178,L=LV[i],lock=i>un,", "for(let i=0;i<LV.length;i++){const x=10+i*117,y=46,w=109,h=178,L=LV[i],lock=i>un&&!(META.clear[i-1]>0),", 'cards 4')
    rep("txt(ctx,L.name,x+6,y+111+yo,lock?'#6a5a60':'#fff2c8',2,'#3a1f30');", "txt(ctx,L.name,x+6,y+111+yo,lock?'#6a5a60':'#fff2c8',tw(L.name,2)<=w-10?2:1,'#3a1f30');", 'card name fit')
    rep("if(lock)txt(ctx,'CLEAR '+LV[i-1].sub+' FIRST',x+6,y+132+yo,'#8a7a80');", "if(lock)txt(ctx,'BEAT '+LV[i-1].name,x+6,y+132+yo,'#8a7a80');", 'card lock text')
    rep("if(i===2)ct[2]++;for(let k=0;k<3;k++){const xx=x+6+k*40;", "if(LV[i].boss)ct[2]++;for(let k=0;k<3;k++){const xx=x+6+k*34;", 'card chests')
    rep("txt(ctx,i===2?'BOSS  THE BRIAR KING':'CLEAR BONUS +'+(c?60:150),x+6,y+162+yo,i===2?'#ff9ab0':'#9af0ff')",
        "txt(ctx,LV[i].boss?'BOSS  '+LV[i].boss:'CLEAR BONUS +'+(c?60:150),x+6,y+162+yo,LV[i].boss?(LV[i].theme==='shore'?'#7affd0':'#ff9ab0'):'#9af0ff')", 'card boss text')
    rep("chFocus=Math.min(savedCh(),2)", "chFocus=Math.min(savedCh(),LV.length-1)", 'chapter focus')

    # ---- the code itself ----
    rep("/* ============================== RENDER ============================== */", SHORE_BG + CH4_JS + "/* ============================== RENDER ============================== */", 'ch4 code')
