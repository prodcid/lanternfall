# THE RANGE — modern firearms held by the avatar, a walkable range room with a bar.
#  - 8 guns with detailed pixel art (built from parts, pre-rendered), held in the hand, rotating with mouse aim,
#    recoil kick, muzzle flash, shell casings. Equip at the gun rack; the equipped gun works everywhere.
#  - Left click fires (hold for full-auto guns), right click reloads (auto-reloads when empty).
#    While a gun is out, the mouse buttons leave the sword/spell; X and V still slash and cast.
#  - Bullets hit walls (holes + sparks), chests (open), crumbling ledges (break), enemies, bosses (half damage).
#  - THE RANGE (li 'G', camp station c:31): bartender + taps (beer), stock cabinet (bags), snort table,
#    gun rack, and a shooting area full of breakables that respawn. E interacts.
#  - Beer: aim sway, double vision. A line: faster fire, faster legs, shaky aim, pink pulse, then a crash.
#  Co-op: bullets are local (mates do not see them); enemy hits follow the host as usual.
import patch_depths as D

room, fill, put = D.room, D.fill, D.put
g = room(66)
fill(g, 0, 65, 0, 1, '#'); fill(g, 0, 0, 0, 14, '#'); fill(g, 65, 65, 0, 14, '#')
fill(g, 47, 53, 10, 10, '=')
for c in (6, 15, 24, 33, 44, 56): put(g, c, 14, 't')
put(g, 4, 14, 'P'); put(g, 2, 14, 'E')
RANGE_ROWS = D.rows(g)

JS = r"""
/* ============================== THE RANGE (tools/patch_range.py) ============================== */
const GUNS=[
 {id:'g17',n:'9MM PISTOL',dmg:1,rpm:420,mag:17,rl:1.3,sp:.03,kick:2,p:0,s:'pistol'},
 {id:'rev',n:'.357 REVOLVER',dmg:2,rpm:150,mag:6,rl:2.6,sp:.02,kick:4,p:600,s:'heavy'},
 {id:'mp5',n:'MP5',dmg:1,rpm:800,mag:30,rl:2,sp:.07,kick:1.5,p:900,s:'pistol',auto:1},
 {id:'ak47',n:'AK-47',dmg:2,rpm:600,mag:30,rl:2.4,sp:.08,kick:2.5,p:1400,s:'rifle',auto:1},
 {id:'ar15',n:'AR-15',dmg:2,rpm:500,mag:30,rl:2.2,sp:.03,kick:2,p:1300,s:'rifle'},
 {id:'m870',n:'PUMP SHOTGUN',dmg:1,rpm:70,mag:6,rl:3.2,sp:.22,kick:5,p:1100,s:'shotgun',pel:8},
 {id:'de50',n:'.50 HAND CANNON',dmg:3,rpm:160,mag:7,rl:1.8,sp:.04,kick:5,p:1200,s:'heavy'},
 {id:'m700',n:'BOLT RIFLE',dmg:4,rpm:45,mag:5,rl:3,sp:0,kick:5,p:1800,s:'heavy'}];
const GUNI={};GUNS.forEach((g,i)=>GUNI[g.id]=i);
/* pixel art: [x,y,w,h,colour-key] parts, muzzle at the right, pivot = the grip hand */
const GPAL={K:'#121216',D:'#2a2a31',M:'#4c4c57',L:'#8c8c99',H:'#d0d0da',G:'#1e1e23',W:'#6e3f1d',V:'#9a5c2c',B:'#3c2410',E:'#3a4a32',F:'#56684a',S:'#5aa0e0',Y:'#d8b048'};
const GART={
 g17:{w:17,h:10,px:4,py:7,mz:[16,2],p:[[1,1,15,3,'D'],[1,1,15,1,'L'],[2,2,1,1,'K'],[4,2,1,1,'K'],[6,2,1,1,'K'],[9,2,3,1,'K'],[1,0,2,1,'K'],[14,0,1,1,'K'],[15,2,1,1,'K'],[3,4,12,2,'G'],[10,5,4,1,'K'],[6,6,5,1,'G'],[10,5,1,2,'G'],[7,5,1,2,'L'],[2,4,4,6,'G'],[3,6,1,1,'D'],[4,7,1,1,'D'],[3,8,1,1,'D'],[2,9,4,1,'K']]},
 rev:{w:19,h:10,px:3,py:7,mz:[18,2],p:[[8,2,10,2,'L'],[8,1,10,1,'H'],[17,0,1,1,'K'],[17,2,1,2,'K'],[5,1,5,5,'M'],[6,2,1,3,'D'],[8,2,1,3,'D'],[5,1,5,1,'L'],[3,1,3,5,'M'],[2,0,2,2,'D'],[5,6,4,1,'M'],[8,6,1,2,'M'],[6,6,1,2,'K'],[1,5,4,5,'W'],[2,6,1,3,'V'],[1,9,4,1,'B']]},
 mp5:{w:31,h:12,px:9,py:8,mz:[30,3],p:[[0,3,6,1,'K'],[0,6,6,1,'K'],[0,3,1,4,'K'],[6,2,14,4,'D'],[6,2,14,1,'M'],[20,2,6,2,'D'],[22,1,1,1,'K'],[16,4,8,3,'G'],[18,5,1,1,'K'],[20,5,1,1,'K'],[22,5,1,1,'K'],[26,3,4,1,'M'],[29,2,1,3,'K'],[8,0,2,2,'K'],[25,0,2,2,'K'],[13,6,3,4,'K'],[14,10,2,2,'K'],[8,6,3,5,'G'],[10,6,3,1,'G'],[11,6,1,2,'L'],[11,3,3,1,'K']]},
 ak47:{w:33,h:12,px:11,py:7,mz:[32,3],p:[[0,2,8,4,'W'],[0,5,8,1,'B'],[0,2,1,4,'K'],[1,2,6,1,'V'],[8,2,10,3,'M'],[8,2,10,1,'L'],[9,3,8,1,'D'],[16,3,2,1,'H'],[18,1,8,2,'D'],[18,3,8,3,'W'],[18,3,8,1,'V'],[19,5,6,1,'B'],[26,3,6,1,'M'],[28,0,1,2,'K'],[27,1,3,1,'D'],[31,2,1,3,'K'],[14,5,3,3,'D'],[15,8,3,2,'D'],[16,10,3,2,'D'],[15,6,1,1,'K'],[16,9,1,1,'K'],[10,5,2,5,'B'],[12,6,3,1,'M'],[13,5,1,2,'K'],[17,1,1,1,'K']]},
 ar15:{w:33,h:12,px:11,py:8,mz:[32,3],p:[[0,2,7,4,'G'],[1,1,5,1,'G'],[0,2,1,4,'K'],[7,3,2,2,'D'],[9,4,8,2,'D'],[9,2,9,2,'M'],[9,2,9,1,'L'],[9,1,9,1,'K'],[10,1,1,1,'D'],[12,1,1,1,'D'],[14,1,1,1,'D'],[16,1,1,1,'D'],[13,3,3,1,'K'],[17,3,1,1,'H'],[18,2,9,3,'G'],[19,3,2,1,'K'],[22,3,2,1,'K'],[25,3,1,1,'K'],[27,3,4,1,'M'],[30,2,2,3,'K'],[26,0,1,2,'K'],[13,6,3,5,'D'],[13,10,4,1,'K'],[10,6,2,5,'G'],[12,6,1,1,'D'],[16,6,1,1,'D'],[12,5,1,2,'L']]},
 m870:{w:35,h:11,px:11,py:6,mz:[34,2],p:[[0,2,10,4,'W'],[1,2,8,1,'V'],[0,5,10,1,'B'],[0,2,1,4,'K'],[10,2,7,4,'D'],[10,2,7,1,'M'],[12,3,3,1,'K'],[17,1,17,2,'M'],[17,1,17,1,'L'],[33,0,1,1,'H'],[17,3,13,2,'D'],[19,3,8,3,'W'],[19,3,8,1,'V'],[20,5,1,1,'B'],[22,5,1,1,'B'],[24,5,1,1,'B'],[26,5,1,1,'B'],[11,6,4,1,'D'],[12,5,1,2,'L'],[14,6,1,2,'D']]},
 de50:{w:21,h:10,px:4,py:7,mz:[20,2],p:[[1,1,19,4,'L'],[1,1,19,1,'H'],[3,2,1,2,'D'],[5,2,1,2,'D'],[7,2,1,2,'D'],[11,2,4,1,'K'],[18,2,2,2,'M'],[2,0,2,1,'K'],[18,0,1,1,'K'],[4,5,14,1,'M'],[8,6,6,1,'M'],[13,5,1,2,'M'],[9,6,1,2,'K'],[2,5,5,5,'G'],[3,6,1,1,'D'],[5,7,1,1,'D'],[3,8,1,1,'D'],[2,9,5,1,'K']]},
 m700:{w:37,h:12,px:12,py:8,mz:[36,4],p:[[0,4,12,4,'E'],[1,4,10,1,'F'],[0,4,1,4,'K'],[9,7,4,2,'E'],[12,4,8,2,'M'],[12,4,8,1,'L'],[16,6,1,2,'M'],[16,8,2,1,'K'],[20,4,16,1,'D'],[35,3,1,3,'K'],[20,5,8,2,'E'],[20,5,8,1,'F'],[11,1,12,2,'K'],[12,1,10,1,'D'],[8,0,3,4,'K'],[8,1,1,2,'S'],[22,0,4,4,'K'],[25,1,1,2,'S'],[16,0,1,1,'M'],[13,3,1,1,'D'],[19,3,1,1,'D'],[13,7,3,1,'D'],[14,6,1,2,'L']]}};
const GS=2,GCV={};for(const id in GART){const A=GART[id],c=mk(A.w,A.h);for(const[x,y,w,h,k]of A.p){c.x.fillStyle=GPAL[k];c.x.fillRect(x,y,w,h)}GCV[id]=c}
const DR={beer:0,beerT:0,high:0,crash:0,lineCD:0,bags:0,snort:0,snortX:0,ammo:0,rl:0,cd:0,kick:0,flash:0,ang:0,bul:[],holes:[],duck:0,msg:0};
function gmeta(){if(!META.guns)META.guns={own:{g17:1},eq:null};return META.guns}
function gunEq(){const m=gmeta();return m.eq?GUNS[GUNI[m.eq]]:null}
function gunEquip(id){const m=gmeta();m.eq=id;saveMeta();const G=gunEq();DR.ammo=G?G.mag:0;DR.rl=0;DR.cd=.25;if(G){sfx('select');toast(G.n+' EQUIPPED','#ffd27a',1.4)}else toast('GUN PUT AWAY','#cfc2b8',1.2)}
function handPt(){const p=PL;return{x:p.wx+(p.face||1)*3,y:p.y+11}}
function gunSnd(G){if(!AU.ctx)return;const s=G.s;
 if(s==='shotgun'){noise({ft:'lowpass',f:2600,f2:200,d:.35,v:.3});tone({type:'sine',f:110,f2:35,d:.3,v:.24});noise({ft:'highpass',f:3000,d:.05,v:.1});noise({ft:'bandpass',f:500,d:.08,v:.08,at:.32})}
 else if(s==='heavy'){noise({ft:'lowpass',f:3200,f2:160,d:.38,v:.3});tone({type:'sine',f:90,f2:30,d:.32,v:.26});noise({ft:'bandpass',f:900,f2:300,d:.5,v:.07,at:.05})}
 else if(s==='rifle'){noise({ft:'lowpass',f:3600,f2:300,d:.17,v:.24});tone({type:'sine',f:150,f2:50,d:.13,v:.18});noise({ft:'highpass',f:4000,d:.03,v:.09})}
 else{noise({ft:'lowpass',f:4200,f2:500,d:.11,v:.2});tone({type:'sine',f:200,f2:70,d:.09,v:.14});noise({ft:'highpass',f:5000,d:.02,v:.07})}}
function gunReload(){const G=gunEq();if(!G||DR.rl>0||DR.ammo>=G.mag)return;DR.rl=G.rl*(DR.high>0?.5:1)*(DR.crash>0?1.4:1);noise({ft:'bandpass',f:1800,d:.05,v:.1});noise({ft:'bandpass',f:1200,d:.06,v:.1,at:.25})}
function gunFire(){const G=gunEq(),p=PL;if(!G||DR.rl>0||DR.cd>0||p.dead)return;if(DR.ammo<=0){gunReload();return}
 DR.ammo--;DR.cd=60/G.rpm/(DR.high>0?1.6:1)*(DR.crash>0?1.3:1);DR.kick=G.kick;DR.flash=.05;gunSnd(G);shake(G.kick*.3);
 const h=handPt(),A=GART[G.id],c=Math.cos(DR.ang),s=Math.sin(DR.ang),fl=Math.cos(DR.ang)<0?-1:1,mx=(A.mz[0]-A.px)*GS,my=(A.mz[1]-A.py)*GS*fl,ox=h.x+c*mx-s*my,oy=h.y+s*mx+c*my;
 for(let i=0;i<(G.pel||1);i++){const a=DR.ang+rr(-G.sp,G.sp)+(DR.beer*.012)*rr(-1,1),sp=G.s==='heavy'?760:620;DR.bul.push({x:ox,y:oy,vx:Math.cos(a)*sp,vy:Math.sin(a)*sp,t:.7,dmg:G.dmg,px:ox,py:oy})}
 part({x:h.x-c*2,y:h.y-3,vx:-fl*rr(30,60),vy:-rr(60,110),g:500,life:1,c:'#d8b048',s:1});DR.fx={x:ox,y:oy};
 if(DR.ammo<=0)setTimeout(gunReload,150)}
function bulTick(dt){for(const b of DR.bul){if(b.t<=0)continue;b.px=b.x;b.py=b.y;const n=4;for(let k=0;k<n&&b.t>0;k++){b.x+=b.vx*dt/n;b.y+=b.vy*dt/n;const c=Math.floor(b.x/16),r=Math.floor(b.y/16);
  if(c<0||c>=WD.w||r<0||r>=WD.h){b.t=0;break}
  if(solid(c,r)){const k2=WD.crumbles.get(r*WD.w+c);if(k2&&k2.st===0){k2.st=1;k2.t=.05}b.t=0;DR.holes.push({x:b.x-b.vx*.004,y:b.y-b.vy*.004,t:25});if(DR.holes.length>120)DR.holes.shift();sparks(b.x,b.y,4,'#ffe0a0');break}
  for(const e of WD.enemies)if(!e.dead&&b.x>e.x&&b.x<e.x+e.w&&b.y>e.y&&b.y<e.y+e.h){damageEnemy(e,b.dmg,Math.sign(b.vx));b.t=0;burst(b.x,b.y,5,['#ff6a5a','#ffffff'],60);break}
  if(b.t<=0)break;const B=WD.boss;if(B&&bossHittable(B)&&b.x>B.x&&b.x<B.x+B.w&&b.y>B.y&&b.y<B.y+B.h){damageBoss(b.dmg*.5);b.t=0;break}
  for(const ch of WD.chests)if(ch.st==='shut'&&!ch.fall&&Math.abs(b.x-ch.x)<9&&b.y>ch.y-16&&b.y<ch.y){openChest(ch);b.t=0;break}
  if(b.t>0&&WD.li==='G')propHit(b)}b.t-=dt}
 DR.bul=DR.bul.filter(b=>b.t>0);for(const h of DR.holes)h.t-=dt;DR.holes=DR.holes.filter(h=>h.t>0)}
/* ---- the per-frame brain ---- */
const ATK0=KEYMAP.attack.slice(),CAST0=KEYMAP.cast.slice();
{const o=step;step=function(dt){const G=gunEq(),inPlay=mode==='play'&&WD&&PL;
 KEYMAP.attack=G?ATK0.filter(k=>k!=='Mouse0'):ATK0;KEYMAP.cast=G?CAST0.filter(k=>k!=='Mouse2'):CAST0;
 if(inPlay&&WD.li==='G'&&KP.KeyE&&rangeUse()){delete KP.KeyE}
 if(inPlay&&DR.snort>0){PL.x=DR.snortX;PL.vx=0}
 o(dt);if(!WD||!PL)return;const p=PL;
 DR.cd=Math.max(0,DR.cd-dt);DR.kick=Math.max(0,DR.kick-dt*30);DR.flash=Math.max(0,DR.flash-dt);DR.lineCD=Math.max(0,DR.lineCD-dt);DR.duck=Math.max(0,DR.duck-dt);
 if(DR.rl>0){DR.rl-=dt;if(DR.rl<=0&&G){DR.ammo=G.mag;noise({ft:'bandpass',f:2400,d:.04,v:.12})}}
 if(DR.high>0){DR.high-=dt;if(DR.high<=0){DR.crash=14;toast('THE CRASH.  EVERYTHING IS HEAVY.','#8a7a9a',2)}}else if(DR.crash>0)DR.crash-=dt;
 if(DR.beer>0){DR.beerT-=dt;if(DR.beerT<=0){DR.beer--;DR.beerT=40}}
 if(DR.snort>0){DR.snort-=dt;if(R()<.5)part({x:p.wx+p.face*4,y:p.y+12,vx:rr(-10,10),vy:-rr(5,20),life:.4,c:'#ffffff',add:true});if(DR.snort<=0){DR.high=25;DR.crash=0;flash('#ffffff',.3);toast('EVERYTHING IS VERY CLEAR NOW.','#ff9ad0',2)}}
 if(mode!=='play')return;
 if(DR.high>0&&p.dashT<=0&&!p.dead){const d=(act('right')?1:0)-(act('left')?1:0);if(d){stepX(p,d*50*dt);p.wx=p.x+p.w/2}}
 if(G&&!p.dead){const h=handPt();let a=Math.atan2(UI.my+CY-h.y,UI.mx+CX-h.x);a+=Math.sin(GT*1.3)*DR.beer*.03+(DR.high>0?rr(-.03,.03):0);DR.ang=a;
  if(p.dashT<=0&&!p.hookS)p.face=Math.cos(a)<0?-1:1;
  if(G.auto?K.Mouse0:KP.Mouse0)gunFire();if(KP.Mouse2)gunReload();if(!DR.ammo&&!DR.rl&&DR.cd<=0)gunReload()}
 if(DR.bul.length)bulTick(dt);if(WD.li==='G')rangeTick(dt)}}
{const o=loadLevel;loadLevel=function(i){o(i);DR.bul=[];DR.holes=[];const G=gunEq();if(G&&!DR.ammo&&!DR.rl)DR.ammo=G.mag;if(i==='G')rangeSetup()}}
/* ---- the gun in the hand ---- */
{const o=drawPlayer;drawPlayer=function(p){o(p);if(p&&p!==PL)return;const G=gunEq(),P=PL;if(!G||!P||P.dead||P.dissolved||mode!=='play'&&mode!=='pause')return;
 const h=handPt(),A=GART[G.id],fl=Math.cos(DR.ang)<0?-1:1,sn=Math.round(DR.ang/(Math.PI/16))*(Math.PI/16),k=Math.round(DR.kick*.7);
 ctx.save();ctx.translate(Math.round(h.x),Math.round(h.y));ctx.rotate(sn);if(fl<0)ctx.scale(1,-1);ctx.scale(GS,GS);ctx.drawImage(GCV[G.id],-A.px-k,-A.py);
 if(DR.rl>0){ctx.globalAlpha=.6;rc(ctx,-A.px,A.h-A.py+1,Math.round(A.w*(1-DR.rl/(G.rl*(DR.high>0?.5:1)*(DR.crash>0?1.4:1)))),1,'#ffd27a');ctx.globalAlpha=1}
 if(DR.flash>0){const mx=A.mz[0]-A.px-k,my=A.mz[1]-A.py;rc(ctx,mx+1,my-1,4,3,'#ffe9a8');rc(ctx,mx+4,my,4,1,'#ffffff');rc(ctx,mx+2,my-2,1,5,'#ffb040')}
 ctx.restore()}}
{const o=drawProjs;drawProjs=function(){o();if(!WD)return;for(const h of DR.holes){ctx.globalAlpha=Math.min(1,h.t/3);rc(ctx,Math.round(h.x)-1,Math.round(h.y)-1,2,2,'#0a0808');rc(ctx,Math.round(h.x)-1,Math.round(h.y)-2,2,1,'rgba(200,190,170,.5)');ctx.globalAlpha=1}
 ctx.strokeStyle='#ffe9a8';ctx.lineWidth=1;for(const b of DR.bul){ctx.globalAlpha=.85;ctx.beginPath();ctx.moveTo(b.px,b.py);ctx.lineTo(b.x,b.y);ctx.stroke()}ctx.globalAlpha=1}}
{const o=gatherLights;gatherLights=function(){const L=o();if(DR.flash>0&&DR.fx)L.push({x:DR.fx.x,y:DR.fx.y,r:60,c:'rgba(255,220,140,.35)'});return L}}
/* ---- screen effects + ammo HUD ---- */
{const o=drawHUD;drawHUD=function(){if(mode==='play'&&WD){if(DR.beer>=2){ctx.globalAlpha=Math.min(.4,.1*DR.beer);ctx.drawImage(ctx.canvas,0,0,ctx.canvas.width,ctx.canvas.height,Math.round(Math.sin(GT*.9)*DR.beer*1.4),Math.round(Math.cos(GT*.7)*DR.beer*.6),W,H);ctx.globalAlpha=1}
  if(DR.high>0){ctx.globalAlpha=.07+.05*Math.sin(GT*9);rc(ctx,0,0,W,H,'#ff40c0');ctx.globalAlpha=1;const v=.16+.12*Math.max(0,Math.sin(GT*8.5));rc(ctx,0,0,W,5,`rgba(255,40,80,${v})`);rc(ctx,0,H-5,W,5,`rgba(255,40,80,${v})`)}
  if(DR.crash>0){ctx.globalAlpha=.22;rc(ctx,0,0,W,H,'#0a0814');ctx.globalAlpha=1}}
 o();if(mode!=='play'||!WD)return;const G=gunEq();
 if(G){const s=G.n+'  '+(DR.rl>0?'RELOAD':DR.ammo+'/'+G.mag);rc(ctx,W-6-tws(s)-6,H-18,tws(s)+8,12,'rgba(10,7,16,.75)');txs(ctx,s,W-6-tws(s)-2,H-15,DR.ammo||DR.rl>0?'#ffd27a':'#ff6a5a');
  const x=Math.round(UI.mx),y=Math.round(UI.my),gp=2+Math.round(DR.kick);rc(ctx,x-gp-3,y,3,1,'#ffffff');rc(ctx,x+gp+1,y,3,1,'#ffffff');rc(ctx,x,y-gp-3,1,3,'#ffffff');rc(ctx,x,y+gp+1,1,3,'#ffffff')}
 if(DR.beer||DR.high>0||DR.bags){let s='';if(DR.beer)s+='BEERS '+DR.beer+'  ';if(DR.bags)s+='BAGS '+DR.bags+'  ';if(DR.high>0)s+='HIGH '+Math.ceil(DR.high);txs(ctx,s,6,H-15,DR.high>0?'#ff9ad0':'#f0c040')}}}

/* ---------------- THE RANGE room ---------------- */
const RNG={bar:[5,14],tender:9.5,table:19,stock:23,rack:27,line:31};
function rangeSetup(){const fy=15*16;const P=[];const add=(kind,x,y,w,h,hp)=>P.push({kind,x,y,w,h,hp:hp||1,max:hp||1,dead:0,rt:0,vx:0,vy:0,ox:x,oy:y,sw:0,holes:[]});
 for(let i=0;i<5;i++)add('glass',(12.2+i*.45)*16,fy-15,3,5);
 for(const c of[38,44,58])add('paper',c*16,fy-36,14,30,4);
 for(let i=0;i<6;i++)add('bottle',(47.4+i*1.05)*16,10*16-12,4,12);
 for(let i=0;i<4;i++)add('can',(55+i*.7)*16,fy-26,4,6);
 add('crate',61*16,fy-16,16,16,4);add('crate',62*16,fy-16,16,16,4);add('crate',61.5*16,fy-32,16,16,4);
 add('gong',50*16,5*16,18,18,99);WD._props=P}
function propHit(b){for(const q of WD._props){if(q.dead)continue;if(b.x<q.x||b.x>q.x+q.w||b.y<q.y||b.y>q.y+q.h)continue;b.t=0;
  if(q.kind==='gong'){q.sw=1;tone({type:'sine',f:180,d:1.6,v:.2});tone({type:'sine',f:271,d:1.2,v:.1});tone({type:'triangle',f:362,d:.8,v:.06});return}
  if(q.kind==='paper'){q.holes.push([b.x-q.x,b.y-q.y]);q.hp--;noise({ft:'highpass',f:3000,d:.03,v:.08});if(q.hp<=0){q.dead=1;q.rt=6;burst(q.x+7,q.y+10,10,['#e8dcc8','#c84a3a'],80,{g:200})}return}
  if(q.kind==='crate'){q.hp--;sfx('clang');burst(b.x,b.y,5,['#8a5a2a','#c89a5a'],70,{g:400});if(q.hp<=0){q.dead=1;q.rt=7;burst(q.x+8,q.y+8,18,['#8a5a2a','#c89a5a','#4a2a10'],140,{g:500});sfx('crumble')}return}
  if(q.kind==='can'){q.vx=Math.sign(b.vx)*rr(60,120);q.vy=-rr(160,240);q.fly=1;q.hp=0;noise({ft:'bandpass',f:2600,d:.06,v:.14});return}
  q.dead=1;q.rt=6;noise({ft:'highpass',f:3500,f2:6000,d:.25,v:.16});burst(q.x+2,q.y+q.h/2,12,q.kind==='glass'?['#e8f8ff','#f0c040']:['#4a8a3a','#c8f0b0','#ffffff'],110,{g:500});return}}
function rangeTick(dt){const fy=15*16;for(const q of WD._props||[]){if(q.sw)q.sw=Math.max(0,q.sw-dt*.4);
  if(q.fly){q.vy+=700*dt;q.x+=q.vx*dt;q.y+=q.vy*dt;if(q.y>fy-q.h){q.y=fy-q.h;q.vy*=-.35;q.vx*=.6;if(Math.abs(q.vy)<20){q.fly=0;q.dead=1;q.rt=5}}}
  if(q.dead){q.rt-=dt;if(q.rt<=0){q.dead=0;q.hp=q.max;q.x=q.ox;q.y=q.oy;q.holes=[];q.fly=0}}}
 if(DR.bul.some(b=>Math.abs(b.x-RNG.tender*16)<30&&b.y>fy-40)&&!DR.duck){DR.duck=2.2;toast(pick(['OI.  NOT AT ME.','WATCH IT.','I POUR, YOU SHOOT THE TARGETS.']),'#e8c890',1.6)}}
function nearX(c,r){return PL&&Math.abs(PL.wx-c*16)<(r||22)}
function rangeUse(){const p=PL;if(p.dead||DR.snort>0)return false;
 if(nearX(RNG.tender,40)){if(DR.beer>=8){toast("BARTENDER: YOU'VE HAD ENOUGH, MATE.",'#e8c890',2);return true}DR.beer++;DR.beerT=40;
  noise({ft:'lowpass',f:600,f2:200,d:.25,v:.12});tone({type:'sine',f:180,f2:120,d:.15,v:.1,at:.1});tone({type:'sine',f:160,f2:110,d:.15,v:.1,at:.3});
  toast(['COLD ONE.','ANOTHER.','GETTING WARM IN HERE.','THE ROOM IS DOUBLING.','WHICH ONE IS REAL.','THE FLOOR IS MOVING.','LEGENDARY.','ONE MORE.'][DR.beer-1],'#f0c040',1.6);return true}
 if(nearX(RNG.stock)){if(DR.bags>=3){toast('YOUR POCKETS ARE FULL.','#cfc2b8',1.4);return true}DR.bags++;noise({ft:'bandpass',f:1500,d:.06,v:.1});toast('+1 BAG  ('+DR.bags+')','#ffffff',1.4);return true}
 if(nearX(RNG.table)){if(!DR.bags){toast('NOTHING TO CUT.  CHECK THE CABINET.','#cfc2b8',1.6);return true}if(DR.lineCD>0){toast('NOT YET.  '+Math.ceil(DR.lineCD)+'S','#c8a0c8',1.4);return true}
  DR.bags--;DR.lineCD=45;DR.snort=1.2;DR.snortX=RNG.table*16-6;p.face=1;noise({ft:'highpass',f:2500,f2:6000,d:.4,v:.14,at:.3});noise({ft:'bandpass',f:1200,d:.2,v:.08,at:.7});return true}
 if(nearX(RNG.rack)){const m=gmeta(),own=GUNS.filter(g=>m.own[g.id]),i=own.findIndex(g=>g.id===m.eq);const nx=own[i+1];gunEquip(nx?nx.id:null);return true}
 return false}
/* number keys at the rack: buy / equip */
{const o=step;step=function(dt){o(dt);if(mode!=='play'||!WD||WD.li!=='G'||!nearX(RNG.rack,30))return;const m=gmeta();
 for(let i=0;i<GUNS.length;i++)if(KP['Digit'+(i+1)]){const g=GUNS[i];if(m.own[g.id])gunEquip(g.id);else if(META.tokens>=g.p){META.tokens-=g.p;m.own[g.id]=1;saveMeta();sfx('buy');gunEquip(g.id)}else{sfx('deny');toast('NEED '+(g.p-META.tokens)+' MORE TOKENS','#c88a8a',1.4)}}
 if(KP.Digit0)gunEquip(null)}}
function drawBartender(x,y){const t=GT,d=DR.duck>0;if(d){rc(ctx,x-5,y-8,10,3,'#3a2a20');return}const by=Math.round(Math.sin(t*2)*.5);
 rc(ctx,x-5,y-22+by,10,12,'#f0ece4');rc(ctx,x-5,y-22+by,10,2,'#2a2a2a');rc(ctx,x-1,y-20+by,2,6,'#8a1a1a');/* shirt, vest, tie */rc(ctx,x-5,y-20+by,2,9,'#2a2a2a');rc(ctx,x+3,y-20+by,2,9,'#2a2a2a');
 rc(ctx,x-4,y-31+by,8,9,'#e8b890');rc(ctx,x-4,y-32+by,8,3,'#3a2414');rc(ctx,x-5,y-31+by,1,3,'#3a2414');rc(ctx,x-2,y-28+by,1,1,'#1a1a1a');rc(ctx,x+2,y-28+by,1,1,'#1a1a1a');rc(ctx,x-2,y-25+by,5,1,'#5a2a1a');rc(ctx,x-3,y-26+by,7,1,'#3a2414');
 const gx=x+5+Math.round(Math.sin(t*3)*1.5);rc(ctx,gx,y-18+by,3,4,'#c8d8e0');rc(ctx,gx-1,y-17+by,1,3,'#e8b890')}
{const o=drawCamp;drawCamp=function(){o();if(!WD||WD.li!=='G')return;const fy=15*16,X=c=>c*16;
 /* back wall: brick + wood panelling */
 for(let x=X(1);x<X(65);x+=16){for(let y=32;y<fy-40;y+=8){rc(ctx,x+((y/8)%2?8:0),y,15,7,'#3a2420');rc(ctx,x+((y/8)%2?8:0),y,15,1,'#4a2e28')}rc(ctx,x,fy-40,16,40,'#2a1a12');rc(ctx,x,fy-40,16,2,'#4a2e1a');rc(ctx,x+15,fy-38,1,38,'#1e120c')}
 /* neon */const nf=Math.floor(GT*3)%13!==0;txs(ctx,'BAR',X(8),48,nf?'#ff5a9a':'#4a2030');txs(ctx,'RANGE',X(42),48,nf?'#5ae0ff':'#20404a');txs(ctx,'NO RELOADING ON THE BAR',X(13),60,'#8a6a4a');
 /* shelves of bottles behind the bar */for(const sy of[fy-70,fy-56]){rc(ctx,X(5),sy,X(9),2,'#5a3a20');for(let i=0;i<14;i++){const c=['#4a8a3a','#8a3a2a','#c8a040','#3a5a8a','#e8e8e8'][i%5];rc(ctx,X(5)+4+i*10,sy-9,4,9,c);rc(ctx,X(5)+5+i*10,sy-12,2,3,c)}}
 drawBartender(X(RNG.tender),fy-14);
 /* counter + taps + stools */rc(ctx,X(5),fy-16,X(9),16,'#5a3418');rc(ctx,X(5),fy-17,X(9),3,'#8a5a2a');rc(ctx,X(5),fy-14,X(9),1,'#3a2010');for(let i=0;i<3;i++){const x=X(7)+i*10;rc(ctx,x,fy-26,3,9,'#c8a050');rc(ctx,x-1,fy-27,5,2,'#e8c870');rc(ctx,x+3,fy-22,3,2,'#c8a050')}
 for(const c of[6,9,12])rc(ctx,X(c)-3,fy-8,6,2,'#8a1a1a'),rc(ctx,X(c)-1,fy-6,2,6,'#3a3a40');
 for(let i=0;i<Math.min(DR.beer,8);i++)rc(ctx,X(5)+2+i*5,fy-21,3,4,'#c8d8e0');
 /* snort table */const tx=X(RNG.table);rc(ctx,tx-14,fy-12,28,3,'#2a2a30');rc(ctx,tx-14,fy-12,28,1,'#5a5a64');rc(ctx,tx-12,fy-9,2,9,'#1a1a1e');rc(ctx,tx+10,fy-9,2,9,'#1a1a1e');
 for(let i=0;i<3;i++)rc(ctx,tx-9+i*7,fy-13,5,1,'#f4f4f8');rc(ctx,tx+8,fy-14,4,1,'#c8a050');rc(ctx,tx-12,fy-14,3,2,'#e8e8e8');
 /* stock cabinet */const sx=X(RNG.stock);rc(ctx,sx-10,fy-34,20,34,'#3a4048');rc(ctx,sx-10,fy-34,20,2,'#6a7078');rc(ctx,sx-9,fy-30,18,13,'#14181e');rc(ctx,sx,fy-16,1,14,'#14181e');rc(ctx,sx-3,fy-10,2,3,'#c8c8d0');
 for(let i=0;i<3;i++)rc(ctx,sx-7+i*6,fy-24,5,6,'#f0f0f4'),rc(ctx,sx-7+i*6,fy-24,5,1,'#c8c8d0');txs(ctx,'STOCK',sx-9,fy-40,'#8a9098');
 /* gun rack */const rx=X(RNG.rack);rc(ctx,rx-16,fy-56,32,38,'#3a2414');rc(ctx,rx-16,fy-56,32,2,'#5a3a20');const m=gmeta();
 GUNS.forEach((g,i)=>{const c=GCV[g.id],yy=fy-53+i*4.5;ctx.globalAlpha=m.own[g.id]?1:.25;ctx.drawImage(c,0,0,c.width,c.height,rx-15,Math.round(yy),Math.round(c.width*.8),Math.round(c.height*.4));ctx.globalAlpha=1});
 /* firing line bench */rc(ctx,X(RNG.line)-2,fy-14,4,14,'#4a4a52');rc(ctx,X(RNG.line)-10,fy-15,20,3,'#6a6a74');
 /* props */for(const q of WD._props||[]){if(q.dead)continue;const x=Math.round(q.x),y=Math.round(q.y);
  if(q.kind==='paper'){rc(ctx,x+6,y+q.h,2,fy-y-q.h,'#5a4a3a');rc(ctx,x,y+8,q.w,q.h-8,'#e8dcc8');rc(ctx,x+4,y,6,8,'#e8dcc8');rc(ctx,x+4,y+12,6,7,'#c84a3a');rc(ctx,x+6,y+14,2,2,'#ffffff');for(const[hx,hy]of q.holes)rc(ctx,x+Math.round(hx),y+Math.round(hy),1,1,'#1a1010')}
  else if(q.kind==='bottle'){rc(ctx,x,y+4,4,8,'#4a8a3a');rc(ctx,x+1,y,2,4,'#4a8a3a');rc(ctx,x+1,y+5,1,5,'#c8f0b0')}
  else if(q.kind==='glass'){rc(ctx,x,y,3,5,'#d8e8f0');rc(ctx,x,y+1,3,4,'#f0c040')}
  else if(q.kind==='can'){rc(ctx,x,y,4,6,'#c83a3a');rc(ctx,x,y+2,4,1,'#ffffff');rc(ctx,x,y,4,1,'#c8c8d0')}
  else if(q.kind==='crate'){rc(ctx,x,y,16,16,'#8a5a2a');rc(ctx,x,y,16,1,'#c89a5a');rc(ctx,x+1,y+1,1,14,'#5a3a1a');rc(ctx,x+14,y+1,1,14,'#5a3a1a');for(let k=0;k<14;k++)rc(ctx,x+1+k,y+1+k,1,1,'#6a4220');if(q.hp<q.max)rc(ctx,x+4,y+6,5,1,'#2a1a0a')}
  else if(q.kind==='gong'){const s=Math.sin(GT*14)*q.sw*2;rc(ctx,x+8,16+16,2,y-32,'#5a4a3a');disc(ctx,x+9+s,y+9,9,'#c8a040');disc(ctx,x+9+s,y+9,6,'#e8c860');disc(ctx,x+9+s,y+9,2,'#8a6a20')}}
 /* prompts */const P=PL;if(!P)return;let s=null,px=0;
 if(nearX(RNG.tender,40)){s='E  ORDER A BEER';px=X(RNG.tender)}else if(nearX(RNG.stock)){s='E  TAKE A BAG';px=X(RNG.stock)}else if(nearX(RNG.table)){s=DR.bags?'E  CUT A LINE':'E  (NEED A BAG)';px=X(RNG.table)}else if(nearX(RNG.rack,30)){s='E  NEXT GUN   1-8 BUY / EQUIP   0 HOLSTER';px=X(RNG.rack)}
 if(s){const w=tws(s)+6;rc(ctx,px-w/2,fy-74,w,10,'rgba(10,7,16,.8)');txsC(ctx,s,px,fy-71,'#fff2c8')}
 if(nearX(RNG.rack,30)){GUNS.forEach((g,i)=>{const yy=fy-130+i*7,own=m.own[g.id],eq=m.eq===g.id;txs(ctx,(i+1)+' '+g.n+(own?(eq?'  EQUIPPED':''):'  '+g.p+' T'),X(RNG.rack)+20,yy,eq?'#ffd27a':own?'#cfc2b8':META.tokens>=g.p?'#7fe07a':'#8a6a6a')})}}}
/* light it like a bar */
{const o=gatherLights;gatherLights=function(){const L=o();if(WD&&WD.li==='G'){L.push({x:9*16,y:200,r:110,c:'rgba(255,170,90,.22)'});L.push({x:27*16,y:200,r:70,c:'rgba(255,220,160,.16)'});L.push({x:50*16,y:180,r:150,c:'rgba(200,230,255,.14)'})}return L}}
/* the room: XLV.G, entered from the camp station, left by the door by the bar */
XLV.G={name:'THE RANGE',sub:'BAR  -  RANGE  -  NO QUESTIONS',theme:'deep',hints:[],chunks:[__ROWS__.join('\n')],gaunt:[],dark:.18};CHESTS.G=[];
CAMP_ST.push({k:'range',c:31,n:'THE RANGE',go:()=>{auInit();transition(()=>{stats={embers:0,total:0,deaths:0,time:0};loadLevel('G');mode='play';const G=gunEq();if(!G&&gmeta().own.g17)gunEquip('g17');playSong('locker');toast('E AT THE BAR, THE CABINET, THE TABLE AND THE RACK','#fff2c8',3.4)})}});
{const o=startWin;startWin=function(){if(WD&&WD.li==='G'){if(!WD._left){WD._left=1;transition(()=>goCamp())}return}return o()}}
{const o=respawn;respawn=function(){if(WD&&WD.li==='G'){PL.dead=false;PL.hp=PL.maxHp;return}return o()}}
{const o=drawCamp;drawCamp=function(){o();if(!WD||WD.li!=='K')return;const x=31*16+8,y=15*16;
 rc(ctx,x-12,y-26,24,16,'#2a1a12');rc(ctx,x-11,y-25,22,14,'#1a1014');txs(ctx,'RANGE',x-10,y-22,Math.floor(GT*3)%13?'#5ae0ff':'#20404a');rc(ctx,x-6,y-15,12,2,'#c8a040');rc(ctx,x-11,y-10,2,10,'#4a3020');rc(ctx,x+9,y-10,2,10,'#4a3020')}}
"""


def apply(rep):
    import json
    rep("\nlet hudTok=0;", "\n" + JS.replace('__ROWS__', json.dumps(RANGE_ROWS)) + "\nlet hudTok=0;", 'range block')
