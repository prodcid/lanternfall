# GALEWORKS stage 2: five new foes and sealed gauntlet rooms.
#  g GUST WISP   harmless itself; inflates, then blasts you sideways (off ledges, out of updrafts).
#  q KITE RIDER  circles high, telegraphs, then dive-bombs where you stood.
#  n GEAR SENTRY shield in front blocks strikes and bolts; turns slowly -- get behind it, or pogo it.
#  f LAMP MOTHS  harmless; they latch onto your lantern (or the planted one) and choke its light until swatted.
#  j MIMIC CRATE sleeps like loot, wakes when you come close, then hops after you.
#  Gauntlets: XLV[..].gaunt = [{c0,c1,r0,r1,gates:[cols],reward:[c,r],waves:[[[k,c,r],..],..]}]
#  Entering seals the gates; clear every wave to open them and drop a chest. Death resets the room.

GALE2_JS = r"""
/* ============================== GALEWORKS STAGE 2: FOES + GAUNTLETS (tools/patch_gale2.py) ============================== */
Object.assign(EDEF,{g:{w:12,h:10,hp:2,fly:1},q:{w:14,h:14,hp:3,fly:1},n:{w:12,h:16,hp:5},f:{w:6,h:6,hp:1,fly:1},j:{w:14,h:12,hp:4}});
const GFLY={g:1,q:1,f:1};
function galeSpawn(k,c,r){const e=mkEnemy(k,c*16+8,GFLY[k]?r*16+8:r*16+16);galeInit(e);return e}
function galeInit(e){if(e.k==='j'){e.st='sleep';e.harmless=true}else if(e.k==='g'||e.k==='f')e.harmless=true;else if(e.k==='n')e.st='patrol';else if(e.k==='q')e.st='circle';e.face=-1;e.turnT=0}
{const o=parseLevel;parseLevel=function(li){const wd=o(li);if(!wd.rows)return wd;const M={g:1,q:1,n:1,f:1,j:1};
 for(let r=0;r<wd.h;r++)for(let c=0;c<wd.w;c++){const ch=wd.rows[r][c];if(!M[ch])continue;
  const n=ch==='f'?3:1;for(let i=0;i<n;i++){const e=mkEnemy(ch,c*16+8+i*7-(n-1)*3.5,GFLY[ch]?r*16+8+(i%2)*4:r*16+16);galeInit(e);wd.enemies.push(e)}}
 wd.gaunt=(wd.L.gaunt||[]).map(g=>Object.assign({},g,{st:'idle',wave:0,cells:[],t:0}));return wd}}

const GAI={
 g(e,dt,dx,dy,dist,ecx,ecy){const p=PL,tx=e.hx+Math.sin(e.t*.9)*10,ty=e.hy+Math.sin(e.t*1.7)*6;e.vx=lerp(e.vx,(tx-ecx)*2,dt*3);e.vy=lerp(e.vy,(ty-ecy)*2,dt*3);e.x+=e.vx*dt;e.y+=e.vy*dt;e.face=dx>0?1:-1;e.cd-=dt;
  if(e.st==='idle'){e.sq=approach(e.sq,1,dt*2);if(dist<160&&e.cd<=0&&!p.dead){e.st='inflate';e.tm=.65;sfx('alert')}}
  else if(e.st==='inflate'){e.sq=1.35;e.sqv=0;e.tm-=dt;if(e.tm<=0){e.st='idle';e.cd=2.4;e.sq=.7;const d=Math.sign(dx)||e.face;
    for(let i=0;i<14;i++)part({x:ecx+d*6,y:ecy+rr(-5,5),vx:d*rr(160,260),vy:rr(-20,20),drag:2,life:rr(.3,.5),c:pick(['#e8f4ff','#bfe0ff','#ffffff']),add:true});sfx('dash');
    if(Math.abs(dx)<170&&Math.abs(dy)<52&&!p.dead){p.gust={v:d*340,t:.45,m:.45};if(p.gliding||!p.ground)p.vy=Math.min(p.vy,20)}}}},
 q(e,dt,dx,dy,dist,ecx,ecy){const p=PL;e.cd-=dt;
  if(e.st==='circle'){const tx=e.hx+Math.cos(e.t*1.2)*30,ty=e.hy+Math.sin(e.t*2.4)*8;e.vx=lerp(e.vx,(tx-ecx)*2.5,dt*3);e.vy=lerp(e.vy,(ty-ecy)*2.5,dt*3);
   if(Math.abs(dx)<150&&dy>8&&dy<190&&e.cd<=0&&!p.dead){e.st='tele';e.tm=.5;e.tx=p.wx;e.ty=p.y+9;e.vx*=.2;e.vy*=.2;sfx('alert')}}
  else if(e.st==='tele'){e.tm-=dt;e.vx=approach(e.vx,0,400*dt);e.vy=approach(e.vy,-20,400*dt);if(e.tm<=0){e.st='dive';e.tm=1.2;sfx('dash')}}
  else if(e.st==='dive'){const ax=e.tx-ecx,ay=e.ty-ecy,d=Math.hypot(ax,ay)||1;e.vx=lerp(e.vx,ax/d*250,dt*8);e.vy=lerp(e.vy,ay/d*250,dt*8);e.tm-=dt;if(R()<.6)part({x:ecx,y:ecy,vx:-e.vx*.2,vy:-e.vy*.2,life:.3,c:'#ff9a7a',add:true});if(d<8||e.tm<=0){e.st='climb';e.tm=1.3;e.cd=1.5}}
  else{e.vx=lerp(e.vx,(e.hx-ecx)*1.6,dt*3);e.vy=lerp(e.vy,(e.hy-ecy)*1.6-30,dt*3);e.tm-=dt;if(e.tm<=0)e.st='circle'}
  e.x+=e.vx*dt;e.y+=e.vy*dt;if(Math.abs(e.vx)>8)e.face=e.vx>0?1:-1},
 n(e,dt,dx,dy,dist,ecx,ecy){const p=PL;e.vy+=GF*dt;const near=Math.abs(dx)<130&&Math.abs(dy)<34&&!p.dead,front=Math.sign(dx)===e.face;
  if(e.st==='patrol'){e.vx=approach(e.vx,e.face*22,300*dt);if(near){if(!front){e.turnT+=dt;if(e.turnT>.9){e.face=-e.face;e.turnT=0;sfx('clang')}}else{e.turnT=0;if(Math.abs(dx)<46){e.st='tele';e.tm=.4;e.vx=0}}}else e.turnT=0}
  else if(e.st==='tele'){e.vx=0;e.tm-=dt;if(e.tm<=0){e.st='bash';e.tm=.26;sfx('charge')}}
  else if(e.st==='bash'){e.vx=e.face*190;e.tm-=dt;if(e.tm<=0){e.st='rest';e.tm=.7}}
  else if(e.st==='rest'){e.vx=approach(e.vx,0,700*dt);e.tm-=dt;if(e.tm<=0)e.st='patrol'}
  moveBody(e,dt);if(e.hitW){if(e.st==='bash'){e.st='rest';e.tm=.9;shake(2)}else e.face=-e.face}
  if(e.ground&&e.st==='patrol'){const fc=Math.floor((ecx+e.face*8)/16),fr=Math.floor((e.y+e.h+2)/16);if(!solid(fc,fr)&&tileAt(fc,fr)!==2)e.face=-e.face}
  if(e.ground&&e.st==='bash'){const fc=Math.floor((ecx+e.face*8)/16),fr=Math.floor((e.y+e.h+2)/16);if(!solid(fc,fr)){e.st='rest';e.tm=.7;e.vx=0}}},
 f(e,dt,dx,dy,dist,ecx,ecy){const P=WD.planted,L=P?[P.x,P.y-16]:PL.lanternW,lx=L[0]-ecx,ly=L[1]-ecy,ld=Math.hypot(lx,ly);
  if(e.latched){if(ld>40)e.latched=false;else{const a=e.t*7+e.hx;e.vx=(L[0]+Math.cos(a)*6-ecx)*12;e.vy=(L[1]+Math.sin(a)*4-ecy)*12}}
  else if(ld<130&&!PL.dead){e.vx=lerp(e.vx,lx/ld*80+Math.sin(e.t*13)*30,dt*4);e.vy=lerp(e.vy,ly/ld*80+Math.cos(e.t*11)*30,dt*4);if(ld<8){e.latched=true;sfx('whiff')}}
  else{const tx=e.hx+Math.sin(e.t*1.1+e.hx)*14,ty=e.hy+Math.cos(e.t*1.7)*8;e.vx=lerp(e.vx,(tx-ecx)*2,dt*3);e.vy=lerp(e.vy,(ty-ecy)*2,dt*3)}
  e.x+=e.vx*dt;e.y+=e.vy*dt;e.face=e.vx>0?1:-1},
 j(e,dt,dx,dy,dist,ecx,ecy){const p=PL;e.vy+=GF*dt;
  if(e.st==='sleep'){e.vx=0;e.harmless=true;if(Math.abs(dx)<44&&Math.abs(dy)<30&&!p.dead){e.st='wake';e.tm=.45;sfx('alert');shake(1.5)}}
  else if(e.st==='wake'){e.vx=0;e.tm-=dt;e.harmless=true;if(e.tm<=0){e.st='hunt';e.tm=.2;e.harmless=false}}
  else{e.harmless=false;if(e.ground){e.vx=approach(e.vx,0,900*dt);e.tm-=dt;if(e.tm<=0){e.vx=(Math.sign(dx)||1)*115;e.vy=-270;e.tm=.55;e.sq=1.3;e.sqv=0;e.face=Math.sign(dx)||1;sfx('slime')}}}
  const wg=e.ground;moveBody(e,dt);if(e.hitW)e.vx=-e.vx*.4;if(e.ground&&!wg){e.sq=.7;e.sqv=0;dust(ecx,e.y+e.h,3)}}};

/* the sentry's shield; a sleeping mimic wakes when struck */
{const o=ch4Block;ch4Block=function(e,kx,mel){
 if(e.k==='n'&&kx&&kx===-e.face&&e.st!=='rest'){sparks(e.x+e.w/2+e.face*6,e.y+7,8,'#ffe8a0');sfx('clang');hitstop=.04;if(mel){PL.vx=-kx*170;PL.lock=.12}e.vx=kx*20;return true}
 if(e.k==='j'&&e.st==='sleep'){e.st='wake';e.tm=.25}return o(e,kx,mel)}}
/* gust shove on the player; moths choke the light */
{const o=updatePlayer;updatePlayer=function(dt){o(dt);const p=PL,g=p.gust;if(g&&!p.dead&&!WD.win){g.t-=dt;stepX(p,g.v*dt*Math.max(0,g.t/g.m));p.wx=p.x+p.w/2;if(g.t<=0)p.gust=null}}}
{const o=gatherLights;gatherLights=function(){const L=o();let n=0;for(const e of WD.enemies)if(e.k==='f'&&!e.dead){if(e.latched)n++;L.push({x:e.x+3,y:e.y+3,r:10,c:'rgba(200,255,160,.12)'})}
 if(n&&L[0])L[0].r*=Math.max(.32,1-n*.22);return L}}

/* ---------------- gauntlets ---------------- */
function gauntTick(dt){if(!WD||!WD.gaunt||!WD.gaunt.length)return;const p=PL;
 for(const g of WD.gaunt){const pc=p.wx/16,pr=(p.y+9)/16;
  if(g.st==='idle'&&!p.dead&&pc>g.c0+.6&&pc<g.c1+1&&pr>g.r0&&pr<g.r1+1){g.st='on';g.wave=0;g.t=.8;g.cells=[];
   for(const c of g.gates)for(let r=g.r0;r<=g.r1;r++){const i=r*WD.w+c;if(WD.grid[i]===0){WD.grid[i]=1;g.cells.push(i)}}
   shake(3);sfx('roar');flash('#ff5a3a',.18);toast('GAUNTLET','#ff9a7a',2);}
  else if(g.st==='on'){const alive=WD.enemies.some(e=>e.gw===g&&!e.dead);if(alive)continue;g.t-=dt;if(g.t>0)continue;
   if(g.wave<g.waves.length){const W2=g.waves[g.wave];g.wave++;toast('WAVE '+g.wave+' OF '+g.waves.length,'#ffb08a',1.4);
    for(const[k,c,r]of W2){const n=k==='f'?3:1;for(let i=0;i<n;i++){const e=galeSpawn(k,c+i*.4,r);e.gw=g;e.flash=.4;WD.enemies.push(e);ringFx(e.x+e.w/2,e.y+e.h/2,'#ff7a5a',18,.4,1);burst(e.x+e.w/2,e.y+e.h/2,10,['#ff7a5a','#ffd27a'],80,{add:true})}}
    sfx('portal');g.t=.9}
   else{g.st='done';for(const i of g.cells)WD.grid[i]=0;g.cells=[];const[c,r]=g.reward,ch=mkChest(c*16+8,(r+1)*16,1);ch.fall=1;ch.fy=(r+1)*16;ch.y=ch.fy-120;WD.chests.push(ch);
    sfx('relic');flash('#fff2c8',.3);toast('GAUNTLET CLEAR','#fff2c8',2.5)}}}}
function gauntReset(){if(!WD||!WD.gaunt)return;for(const g of WD.gaunt)if(g.st==='on'){for(const i of g.cells)WD.grid[i]=0;g.cells=[];for(const e of WD.enemies)if(e.gw===g)e.gone=true;g.st='idle';g.wave=0}}
{const o=respawn;respawn=function(){gauntReset();o()}}
{const o=updateEnemies;updateEnemies=function(dt){o(dt);gauntTick(dt)}}
function drawGaunt(){if(!WD||!WD.gaunt||mode!=='play')return;for(const g of WD.gaunt){if(g.st!=='on')continue;for(const i of g.cells){const c=i%WD.w,r=Math.floor(i/WD.w),X=c*16,Y=r*16;
  rc(ctx,X+2,Y,12,16,'#2a1418');for(const bx of[3,7,11]){rc(ctx,X+bx,Y,2,16,'#c04a3a');rc(ctx,X+bx,Y,1,16,Math.sin(GT*8+r)>0?'#ff9a7a':'#e06a4a')}}}}
{const o=drawCamp;drawCamp=function(){o();drawGaunt()}}

/* ---------------- bodies ---------------- */
Object.assign(EDRAW,{
 g(g,e){const s=e.st==='inflate'?1.3:1,b='#dfe8f4',d='#a8b8d0',L='#ffffff';disc(g,-4*s,1,3*s,d);disc(g,4*s,1,3*s,d);disc(g,0,0,5*s,b);disc(g,-4*s,0,3*s,b);disc(g,4*s,0,3*s,b);disc(g,-1,-2*s,2,L);
  rc(g,-3,3*s,7,1,d);px(g,1,-1,'#2a3044');px(g,4,-1,'#2a3044');if(e.st==='inflate'){px(g,-1,1,'#ffb0c0');px(g,6,1,'#ffb0c0');disc(g,3,2,1,'#2a3044')}else rc(g,2,2,2,1,'#2a3044');
  for(let i=0;i<3;i++){const a=e.t*3+i*2.1;px(g,Math.cos(a)*9,Math.sin(a)*4+1,'#e8f4ff')}},
 q(g,e){const red='#d8483a',cr='#f4e8d0',dk='#7a2420',t=e.t,til=e.st==='dive'?.6:0;for(let y=-7;y<=7;y++){const w=7-Math.abs(y);if(w<=0)continue;const yy=Math.round(y+til*y*.2);rc(g,-w,yy-2,w,1,y<0?red:cr);rc(g,0,yy-2,w,1,y<0?cr:red)}
  ln(g,0,-9,0,5,dk,1);ln(g,-7,-2,7,-2,dk,1);let pv=[0,5];for(let i=1;i<6;i++){const q=[-Math.round(Math.sin(t*6+i)*2)-i,5+i*2];ln(g,pv[0],pv[1],q[0],q[1],i%2?red:cr,1);pv=q}
  rc(g,-2,4,4,4,'#3a3446');rc(g,-2,3,4,2,'#4a4458');px(g,1,4,e.st==='tele'?'#ffffff':'#ff6a3a');ln(g,-2,5,-5,2,'#3a3446',1);ln(g,2,5,4,2,'#3a3446',1)},
 n(g,e){const b='#5a5468',bD='#3a3446',bL='#7a7488',sh='#c8a050',shD='#8a6a30',wh=e.t*(Math.abs(e.vx)>4?8:1);
  disc(g,-1,-3,3,bD);for(let i=0;i<4;i++){const a=wh+i*1.57;px(g,-1+Math.cos(a)*2,-3+Math.sin(a)*2,bL)}
  rc(g,-5,-14,9,10,b);rc(g,-5,-14,9,1,bL);rc(g,-5,-5,9,1,bD);rc(g,-4,-17,7,3,b);rc(g,-3,-18,5,1,bL);
  px(g,1,-15,e.st==='tele'||e.st==='bash'?'#ffffff':'#ff4a3a');px(g,2,-15,'#ff4a3a');
  rc(g,4,-16,3,15,shD);rc(g,5,-16,2,15,sh);disc(g,6,-8,2,shD);px(g,6,-8,'#ffe8a0');for(const[a,b2]of[[6,-11],[6,-5],[8,-8]])px(g,a,b2,sh);
  if(e.st==='rest'){px(g,-2,-20,'#ffe8a0');px(g,1,-21,'#ffe8a0')}},
 f(g,e){const fl=Math.sin(e.t*30)>0,w=e.latched?'#f4e0a0':'#e8d8b0';rc(g,-1,-1,2,3,'#6a5a48');if(fl){rc(g,-4,-2,3,2,w);rc(g,1,-2,3,2,w)}else{rc(g,-3,-1,2,3,w);rc(g,1,-1,2,3,w)}px(g,0,-2,'#c8ff8a')},
 j(g,e){const wood='#8a5a2a',wD='#5a3a1a',br='#d8b070',awake=e.st!=='sleep',open=e.st==='wake'?Math.min(1,(.45-e.tm)/.3):awake?(e.ground?.4:1):0,lift=Math.round(open*4);
  rc(g,-7,-7,14,7,wood);rc(g,-7,-7,14,1,wD);rc(g,-7,-1,14,1,wD);rc(g,-1,-7,2,7,br);rc(g,-7,-4,14,1,shd(wood,.8));
  if(awake){rc(g,-6,-8,12,1,'#3a0a10');for(let x=-6;x<6;x+=2){px(g,x,-8,'#ffffff');px(g,x+1,-9-lift+1,'#ffffff')}rc(g,-2,-8,4,1,'#d0405a')}
  rc(g,-7,-12-lift,14,4,wood);rc(g,-7,-12-lift,14,1,lit(wood,.3));rc(g,-1,-12-lift,2,4,br);px(g,0,-9-lift,awake?'#ff3a3a':br);
  if(awake){px(g,-4,-10-lift,'#ffe060');px(g,3,-10-lift,'#ffe060')}}});
"""


def apply(rep):
    rep("else if(e.k==='c')crabAI(e,dt,dx,dy,dist,ecx,ecy);", "else if(GAI[e.k])GAI[e.k](e,dt,dx,dy,dist,ecx,ecy);else if(e.k==='c')crabAI(e,dt,dx,dy,dist,ecx,ecy);", 'gale foes AI')
    rep("&&!(e.k==='c'&&e.st==='flip'))hurtPlayer(1,{x:ecx})", "&&!(e.k==='c'&&e.st==='flip')&&!e.harmless)hurtPlayer(1,{x:ecx})", 'harmless foes')
    rep("\nlet hudTok=0;", "\n" + GALE2_JS + "\nlet hudTok=0;", 'gale2 block')
