# GALEWORKS stage 3: Chapter V THE STORMWORKS.
#  - own theme 'storm' (riveted iron terrain, rain, sky lightning, turbine-tower parallax, two songs)
#  - storm escapes: L.storm=[{c0,c1,v}] -- passing c0 wakes a lightning front that chases you to c1
#  - zaps: telegraphed vertical lightning strikes (shared by the escapes and the boss)
#  - boss 'Z' THE STORM ENGINE: P1 vents on its own after two attacks; P2 only vents when grounded --
#    plant the lantern in an arena socket (alternate sockets each time).

GALE3_JS = r"""
/* ============================== GALEWORKS STAGE 3: CHAPTER V THE STORMWORKS (tools/patch_gale3.py) ============================== */
function shStorm(X,Y,dT,dL,dR,dB){
 if(Math.min(dL,dR,dB)===0)return[8,10,16];
 if(dT===0)return C('#c8d8ec');
 if(dT<3)return hash(X,Y)<.3?C('#7a8aa4'):C('#5c6c84');
 if(dT===3)return C('#262c3a');
 const qx=X%24,qy=(Y-4)%16;if(qx===0||qy===0)return C('#10141c');if(qx===1||qy===1)return C('#3a4658');
 if((qx===4||qx===20)&&(qy===4||qy===12))return dT<30?C('#d0a858'):C('#8a7040');
 const n=fbm(X*.05,Y*.08)+(bay(X,Y)-.5)*.2-Math.min(dT,60)/240;
 const pal=['#121822','#1a222e','#222c3a','#2a3646','#344254'];let col=C(pal[clamp(Math.floor(n*5),0,4)]);
 if(Math.min(dL,dR,dB)===1)col=mul(col,.75);return col}
THEMES.storm=Object.assign({},THEMES.spire,{id:'storm',sh:shStorm,sky:['#05070c','#0a1018','#141c2a','#203046','#34465e'],amb:[8,12,24],dark:.6,lamp:'#9ad8ff',dust:'#a0b0c8',song:'storm'});
FOG.storm=[['#2a3a5a',140,212,.5,.1],['#141e34',182,256,.6,.24]];
SONGS.storm={bpm:120,ch:[[50,0],[46,1],[48,1],[45,0]],lead:[62,0,65,0,69,0,67,65,64,0,60,0,64,67,65,64,62,0,65,0,69,0,72,70,69,67,65,64,62,0,0,0],arp:2,pad:1,kick:1,hat:1};
SONGS.stormboss={bpm:148,ch:[[50,0],[46,1],[45,0],[50,0]],lead:[74,0,74,72,70,0,69,0,67,0,69,70,72,0,69,0,74,0,77,76,74,0,72,0,70,69,67,0,69,0,0,0],arp:2,pad:1,kick:1,hat:1};
function stormBG(LW,LH){const sky=skyCanvas(THEMES.storm.sky),g=sky.x;
 for(let i=0;i<6;i++){const cy=24+i*20;for(let x=0;x<W;x++){const v=vnoise(x*.02+i*5,i*2.3);if(v>.45)px(g,x,cy+Math.round(Math.sin(x*.03+i)*5),css(C(i%2?'#2a3650':'#1c2640'),Math.min(.95,(v-.45)*3)))}}
 const L0=layer(LW,LH,(g,w)=>{for(let x=0;x<w;x++){const y=Math.round(ridge(x,w,192,[[20,2,.6],[8,5,2]]));if(y<206)rc(g,x,y,1,206-y,'#111827')}
  const r2=mulberry(5);for(let i=0;i<6;i++){const tx=Math.round(40+i*160+r2()*60),th=Math.round(60+r2()*60);for(const o of[0,-w,w]){const X=tx+o,top=200-th;
   rc(g,X-5,top,10,th,'#141c2a');rc(g,X-7,top-6,14,6,'#1a2434');rc(g,X-1,top-26,2,20,'#1a2434');
   for(let k=0;k<3;k++){const a=k*2.094+i;ln(g,X,top-26,X+Math.round(Math.cos(a)*15),top-26+Math.round(Math.sin(a)*15),'#202c40',1)}px(g,X,top-10,'#ffd27a');px(g,X,top+12,'#c89a50')}}});
 const L1=layer(LW,LH,(g,w)=>{const r2=mulberry(19);rc(g,0,LH-30,w,30,'#0b1019');for(let i=0;i<10;i++){const x=Math.round(r2()*w),bw=Math.round(20+r2()*40),bh=Math.round(40+r2()*70);for(const o of[0,-w,w]){const X=x+o;
   rc(g,X,LH-30-bh,bw,bh,'#0d141f');for(let wy=LH-30-bh+6;wy<LH-34;wy+=8)for(let wx=X+3;wx<X+bw-3;wx+=6)if(hash(wx,wy)<.18)rc(g,wx,wy,2,3,'#c89a50');rc(g,X+(bw>>1)-2,LH-44-bh,4,14,'#0d141f')}}});
 return{sky,layers:[{c:L0,sp:.08},{c:L1,sp:.22}]}}
function stormFx(tt){for(let i=0;i<70;i++){const sp=180+hash(i,3)*90,x=((hash(i,1)*W-tt*sp*.35)%W+W)%W|0,y=((hash(i,2)*H+tt*sp)%H)|0;ctx.fillStyle='rgba(150,180,230,.16)';ctx.fillRect(x,y,1,5)}
 const k=(tt*.19)%1;if(k<.025){ctx.fillStyle=`rgba(170,195,255,${.2*(1-k/.025)})`;ctx.fillRect(0,0,W,H);const bx=(Math.floor(tt*.19)*137)%W;ctx.fillStyle='rgba(220,235,255,.5)';let x=bx;for(let y=0;y<120;y+=6){x+=Math.round(Math.sin(y*1.7+bx)*4);ctx.fillRect(x,y,1,6)}}}
{const o=getBG;getBG=function(id){if(id==='storm'){if(BG.storm)return BG.storm;return BG.storm=stormBG(960,H+12)}return o(id)}}
{const o=skyFx;skyFx=function(id,tt){if(id==='storm'){ctx.save();ctx.globalCompositeOperation='lighter';stormFx(tt);ctx.restore();return}return o(id,tt)}}
{const o=drawOneWay;drawOneWay=function(g,X,Y,id,cc){return o(g,X,Y,id==='storm'?'spire':id,cc)}}
{const o=drawSpike;drawSpike=function(g,X,Y,id,cc){return o(g,X,Y,id==='storm'?'spire':id,cc)}}

/* ---------------- the map ---------------- */
function stormLevel(){const Wc=186,g=[];for(let r=0;r<18;r++)g.push(new Array(Wc).fill('.'));
 const F=(c0,c1,r0,r1,ch)=>{for(let r=r0;r<=r1;r++)for(let c=c0;c<=c1;c++)g[r][c]=ch},S=(c,r,ch)=>{g[r][c]=ch};
 F(0,185,14,17,'#');F(0,0,0,13,'#');
 // 1 the relics
 S(3,13,'P');S(5,13,'i');S(9,13,'A');S(13,13,'Y');S(16,13,'t');S(19,13,'i');for(const[c,r]of[[11,10],[15,10],[21,11]])S(c,r,'o');S(23,6,'q');
 // 2 the glide gap, a wisp under it
 F(27,40,14,16,'.');F(27,40,16,16,'^');S(35,11,'g');for(const[c,r]of[[29,9],[32,8],[38,9]])S(c,r,'o');S(43,13,'C');S(45,13,'i');
 // 3 storm escape one: tailwind, hops, a sentry
 F(48,70,8,13,'}');F(52,53,12,13,'#');F(57,59,13,13,'^');S(64,13,'n');F(67,67,11,13,'#');for(const[c,r]of[[55,10],[60,10],[66,9]])S(c,r,'o');
 // 4 the socket door
 S(74,13,'C');S(78,13,'i');S(80,13,'L');S(77,9,'f');F(84,84,0,13,'d');S(88,13,'j');for(const[c,r]of[[86,10],[89,10]])S(c,r,'o');S(91,13,'C');
 // 5 the updraft to the ledge
 S(93,13,'i');F(95,99,14,16,'.');F(95,99,16,16,'^');F(95,99,2,15,'!');F(100,112,5,13,'#');S(106,1,'q');S(109,4,'n');for(const[c,r]of[[97,9],[97,5],[104,3],[108,3]])S(c,r,'o');
 // 6 the gauntlet hall
 F(115,139,0,5,'#');F(120,123,10,10,'=');F(131,134,10,10,'=');S(127,7,'o');
 // 7 storm escape two: a pit, pulsing headwind, a wall, a wider pit with a wisp
 S(141,13,'C');F(146,151,14,16,'.');F(146,151,16,16,'^');F(153,160,8,13,'(');F(162,163,11,13,'#');F(165,171,14,16,'.');F(165,171,16,16,'^');S(168,10,'g');for(const[c,r]of[[148,10],[156,11],[168,8]])S(c,r,'o');
 // 8 the calm before
 S(175,13,'C');S(178,13,'h');S(180,13,'t');S(182,13,'i');
 // the engine room
 const A=[];for(let r=0;r<18;r++)A.push(new Array(36).fill('.'));const FA=(c0,c1,r0,r1,ch)=>{for(let r=r0;r<=r1;r++)for(let c=c0;c<=c1;c++)A[r][c]=ch};
 FA(0,35,14,17,'#');FA(35,35,0,13,'#');FA(1,35,0,1,'#');FA(4,8,10,10,'=');FA(27,31,10,10,'=');A[13][6]='L';A[13][29]='L';A[13][18]='Z';A[9][6]='o';A[9][29]='o';
 return{name:'THE STORMWORKS',sub:'CHAPTER V',theme:'storm',boss:'STORM ENGINE',dark:.48,
  hints:['THE GALE CLOAK AND THE STAKE LIE AHEAD.  TAKE BOTH.','AFTER A DOUBLE JUMP, HOLD JUMP TO GLIDE.  Q OR G PLANTS THE LANTERN.',
   'THE STORM IS COMING.  WHEN THE SKY GOES WHITE, RUN.','PLANT THE LANTERN IN THE SOCKET.  THE DOOR ONLY OPENS WHILE IT BURNS THERE.',
   'GLIDE INTO THE UPDRAFT.','THE STORM ENGINE.  STRIKE THE CORE WHILE IT VENTS.  WHEN IT STOPS VENTING, GROUND IT.'],
  storm:[{c0:47,c1:72,v:175,lag:120},{c0:143,c1:173,v:108,lag:135}],
  gaunt:[{c0:116,c1:138,r0:6,r1:13,gates:[115,139],reward:[127,13],waves:[[['n',120,13],['n',134,13],['g',127,8]],[['q',119,7],['q',135,7],['j',127,13]],[['n',118,13],['n',136,13],['q',127,7],['f',127,9]]]}],
  chunks:[g.map(r=>r.join('')).join('\n'),A.map(r=>r.join('')).join('\n')]}}
LV.push(stormLevel());for(let i=0;i<4;i++)if(!CHESTS[i])CHESTS[i]=[];CHESTS[4]=[[12,13,0],[87,13,1],[111,4,2],[173,13,0]];

/* ---------------- parse: the engine, escapes, zaps ---------------- */
{const o=parseLevel;parseLevel=function(li){const wd=o(li);wd.zaps=[];wd.storms=(wd.L.storm||[]).map(s=>Object.assign({},s,{st:'idle',x:0}));
 if(wd.L.theme==='storm'&&wd.rows){const ws=wd.L.chunks.map(s=>Math.max(...s.trim().split('\n').map(x=>x.trim().length)));const starts=[];let a=0;for(const x of ws){starts.push(a);a+=x}
  for(let r=0;r<wd.h;r++){const c=wd.rows[r].indexOf('Z');if(c<0)continue;let ci=0;for(let i=0;i<starts.length;i++)if(c>=starts[i])ci=i;wd.boss=mkBoss(c*16+8,r*16+16,starts[ci],starts[ci+1]||wd.w);stormInit(wd.boss)}}
 return wd}}
function zapAt(x,tele,big){if(WD.zaps.length<24)WD.zaps.push({x,t:0,tele,big:!!big,hit:0,s:R()*99})}
function groundY(x){const c=Math.floor(x/16);for(let r=0;r<WD.h;r++)if(solid(c,r)||tileAt(c,r)===3)return r*16;return WD.ph}
function zapTick(dt){const p=PL;for(const z of WD.zaps){z.t+=dt;if(z.t>=z.tele&&!z.hit){z.hit=1;sfx('boom');shake(z.big?4:2);flash('#e8f4ff',z.big?.2:.1);const gy=groundY(z.x);burst(z.x,gy,10,['#ffffff','#bfe0ff','#7ab0ff'],120,{add:true});sparks(z.x,gy-2,8,'#e8f4ff')}
  if(z.t>=z.tele&&z.t<z.tele+.12&&!p.dead&&Math.abs(p.wx-z.x)<(z.big?14:9)&&p.y+18<=groundY(z.x)+2)hurtPlayer(1,{x:z.x})}
 WD.zaps=WD.zaps.filter(z=>z.t<z.tele+.28)}
function stormTick(dt){const p=PL;for(const s of WD.storms){const pc=p.wx/16;
 if(s.st==='idle'&&!p.dead&&pc>s.c0&&pc<s.c1){s.st='on';s.x=p.wx-(s.lag||150);s.zt=1.2;flash('#e8f4ff',.45);shake(4);sfx('roar');toast('RUN','#e8f4ff',1.6)}
 else if(s.st==='on'){s.x=Math.max(s.x+s.v*dt,p.wx-270);if(R()<dt*3)shake(1);s.zt-=dt;if(s.zt<=0&&!p.dead){s.zt=rr(.9,1.4);zapAt(p.wx+rr(50,130),.8,0)}
  if(!p.dead&&p.wx<s.x+4){hurtPlayer(1,{x:s.x-30});if(p.inv>1)p.vx=200}
  if(pc>s.c1){s.st='done';toast('THE STORM PASSES','#bfe0ff',2);sfx('portal')}}}}
{const o=respawn;respawn=function(){if(WD&&WD.storms){for(const s of WD.storms)if(s.st==='on')s.st='idle';WD.zaps.length=0}o()}}
{const o=updateEnemies;updateEnemies=function(dt){o(dt);if(WD&&WD.zaps){zapTick(dt);stormTick(dt);const b=WD.boss;if(b&&b.kind==='storm')orbTick(b,dt)}}}

/* ---------------- THE STORM ENGINE ---------------- */
function stormInit(b){const cx=b.x+14;b.kind='storm';b.name='THE STORM ENGINE';b.w=34;b.h=30;b.x=cx-17;b.y=b.floorY-150;b.home={x:b.x,y:b.y};b.hp=b.max=b.lag=60;b.spin=0;b.cnt=0;b.orbs=[];b.lastSock=null;b.arc=null}
function stormVent(b,d){b.st='vent';b.t=d;b.cnt=0;sfx('stomp');shake(4);toast('VENTING','#ffb070',1.2)}
function updateStorm(dt){const b=WD.boss;if(b.st==='gone')return;b.t2+=dt;b.flash-=dt;b.lag=b.lag>b.hp?b.lag-dt*14:b.hp;
 const p=PL,pcx=p.wx,bcx=b.x+b.w/2,P2=b.phase>1,hy=b.floorY-124;b.spin+=dt*(b.st==='vent'?1.2:P2?10:5);if(b.arc){b.arc.t-=dt;if(b.arc.t<=0)b.arc=null}
 if(b.st==='dormant'){b.rise=0;if(!p.dead&&pcx>b.ax0+48){b.st='intro';b.t=3;closeGate(b);playSong('stormboss');sfx('roar');flash('#e8f4ff',.4);toast('THE STORM ENGINE','#bfe0ff',3)}return}
 if(b.gate<1)b.gate=Math.min(1,b.gate+dt*3);
 if(b.st==='intro'){b.t-=dt;b.rise=clamp(1-(b.t-.4)/2.4,0,1);b.y=hy-(1-b.rise)*150;if(R()<.08)zapAt(rr(b.ax0+16,b.ax1-16),.5,0);if(b.t<=0){b.st='idle';b.t=1.2}return}
 if(b.st==='dead'){b.t-=dt;b.orbs.length=0;WD.zaps.length=0;b.y=lerp(b.y,b.floorY-b.h-2,dt*2);if(R()<.7)burst(b.x+rr(0,b.w),b.y+rr(0,b.h),3,['#ffd27a','#ffffff','#9ad8ff','#ff8a4a'],120,{g:80});if(R()<.1)shake(3);
  if(b.t<=0){b.st='gone';flash('#e8f4ff',.8);shake(8);for(let i=0;i<70;i++)part({x:bcx+rr(-16,16),y:b.y+rr(0,30),vx:rr(-140,140),vy:rr(-220,-40),g:200,drag:1,life:rr(1,2.2),c:pick(['#ffd27a','#c8a050','#9ad8ff','#5a5468']),add:R()<.5});
   WD.darkT=.32;WD.exit={x:(b.gateC+32)*16+8,y:b.floorY,t:0,ap:0};openGate(b);playSong('storm');toast('THE ENGINE STOPS.  THE SKY CLEARS','#e8f4ff',3.5);sfx('portal');
   const bc=mkChest((b.gateC+18)*16+8,b.floorY,2,true);bc.fall=1;bc.fy=b.floorY;bc.y=b.floorY-220;WD.chests.push(bc)}return}
 if(b.st==='enrage'){b.t-=dt;b.y=lerp(b.y,hy-8,dt*3);if(R()<dt*6)zapAt(rr(b.ax0+12,b.ax1-12),.55,0);if(b.t<=0){b.st='idle';b.t=1.2;b.cnt=0;toast('IT WILL NOT VENT AGAIN.  GROUND IT IN A SOCKET','#ffd27a',3.5)}return}
 if(b.st!=='vent'&&!p.dead&&overlap(b,p))hurtPlayer(1,{x:bcx});
 const S=WD.planted&&WD.planted.sock;if(P2&&S&&S!==b.lastSock&&b.st!=='vent'){b.lastSock=S;b.arc={x:S.x,y:S.y-14,t:.6};stormVent(b,4.2);flash('#ffd27a',.3);toast('GROUNDED','#ffd27a',1.4)}
 switch(b.st){
 case'idle':{const tx=clamp(pcx-b.w/2+Math.sin(b.t2*.8)*70,b.ax0+20,b.ax1-20-b.w);b.x+=clamp(tx-b.x,-62*dt,62*dt);b.y=lerp(b.y,hy+Math.sin(b.t2*2)*4,dt*3);b.t-=dt;
  if(b.t<=0){if(!P2&&b.cnt>=2){stormVent(b,3.4);break}const o=pick(['strike','gale','orbs'].filter(x=>x!==b.last));b.last=o;b.st=o;b.cnt++;
   if(o==='strike'){b.t=P2?2.6:2;b.zt=.2}else if(o==='gale'){b.t=2.8;b.dir=pcx<(b.ax0+b.ax1)/2?-1:1;toast(b.dir<0?'GALE  <<':'GALE  >>','#bfe0ff',1.2);sfx('charge')}
   else{b.t=1;const n=P2?7:5;for(let i=0;i<n;i++){const a=Math.PI*(.15+.7*i/(n-1));b.orbs.push({x:bcx,y:b.y+b.h-4,vx:Math.cos(a)*110,vy:Math.sin(a)*70+30,t:0})}sfx('dash');ringFx(bcx,b.y+b.h-4,'#9ad8ff',20,.4,1)}}break}
 case'strike':b.t-=dt;b.zt-=dt;if(b.zt<=0){b.zt=P2?.42:.58;zapAt(pcx+rr(-6,6),.75,0);if(P2)zapAt(rr(b.ax0+12,b.ax1-12),.75,0)}if(b.t<=0){b.st='idle';b.t=P2?.8:1.2}break;
 case'gale':b.t-=dt;if(!p.dead&&b.t<2.5){p.gust={v:b.dir*(P2?185:155),t:.1,m:.1};if(R()<dt*40)part({x:p.wx-b.dir*rr(60,200),y:p.y+rr(-60,20),vx:b.dir*rr(220,320),vy:rr(-10,10),life:rr(.4,.7),c:'#cfe4ff',add:true})}
  if(R()<dt*(P2?3.2:2.4))zapAt(b.dir>0?b.ax1-rr(10,60):b.ax0+rr(10,60),.6,0);if(b.t<=0){b.st='idle';b.t=1}break;
 case'orbs':b.t-=dt;b.y=lerp(b.y,hy-10,dt*2);if(b.t<=0){b.st='idle';b.t=1.2}break;
 case'vent':b.t-=dt;b.y=lerp(b.y,b.floorY-b.h-1,dt*6);b.x+=clamp(((b.ax0+b.ax1)/2-b.w/2+(b.lastSock?(b.lastSock.x-(b.ax0+b.ax1)/2)*.5:0))-b.x,-90*dt,90*dt);
  if(R()<dt*20)part({x:bcx+rr(-12,12),y:b.y+rr(0,8),vx:rr(-20,20),vy:-rr(40,90),drag:1.5,life:rr(.5,.9),c:pick(['#e8e8f0','#c8c8d8','#ffd0a0'])});if(b.t<=0){b.st='idle';b.t=.8;sfx('charge')}break}}
function orbTick(b,dt){const p=PL;for(const o of b.orbs){o.t+=dt;o.vy+=60*dt;o.x+=o.vx*dt;o.y+=o.vy*dt;if(o.x<b.ax0+4||o.x>b.ax1-4){o.vx=-o.vx;o.x=clamp(o.x,b.ax0+4,b.ax1-4)}if(o.y>b.floorY-4){o.y=b.floorY-4;o.vy=-Math.max(150,Math.abs(o.vy)*.92)}if(o.y<b.floorY-200)o.vy=Math.abs(o.vy);
  if(!p.dead&&Math.abs(o.x-p.wx)<7&&Math.abs(o.y-(p.y+9))<10){hurtPlayer(1,{x:o.x});o.t=99}}
 b.orbs=b.orbs.filter(o=>o.t<4.5)}
{const o=updateBoss;updateBoss=function(dt){const b=WD.boss;if(b&&b.kind==='storm'){updateStorm(dt);return}return o(dt)}}
{const o=resetBoss;resetBoss=function(){const b=WD.boss;if(b&&b.kind==='storm'){b.orbs.length=0;b.lastSock=null;b.cnt=0;b.arc=null;WD.zaps.length=0}o()}}
{const o=damageBoss;damageBoss=function(d){const b=WD.boss;if(b&&b.kind==='storm'&&b.st!=='vent'){sparks(b.x+b.w/2,b.y+b.h/2,8,'#bfe0ff');sfx('clang');hitstop=.03;return}return o(d)}}

/* ---------------- drawing ---------------- */
function drawEngine(b){if(b.st==='dormant'||b.st==='gone')return;const X=Math.round(b.x+b.w/2),Y=Math.round(b.y+b.h/2),P2=b.phase>1,vent=b.st==='vent',t=GT;
 const top=b.floorY-14*16+32;for(const ox of[-11,11]){ln(ctx,X+ox,top,X+ox+Math.round(Math.sin(t*1.3+ox)*2),Y-12,'#2a2836',2);ln(ctx,X+ox,top,X+ox,Y-12,'#4a4458',1)}
 for(let i=0;i<4;i++){const a=b.spin+i*1.5708,c=Math.cos(a),s=Math.sin(a);for(let k=15;k<24;k++){rc(ctx,Math.round(X+c*k)-1,Math.round(Y+s*k*.55)-1,3,2,k<17?'#5a5468':'#8a8498')}}
 rc(ctx,X-22,Y-4,6,12,'#3a3446');rc(ctx,X+16,Y-4,6,12,'#3a3446');rc(ctx,X-22,Y-4,6,1,'#c8a050');rc(ctx,X+16,Y-4,6,1,'#c8a050');
 disc(ctx,X,Y,15,'#2a2634');disc(ctx,X,Y,14,'#c8a050');disc(ctx,X,Y,12,'#4a4458');disc(ctx,X-3,Y-4,7,'#5a5468');
 for(let i=0;i<8;i++){const a=i*.785;px(ctx,Math.round(X+Math.cos(a)*13),Math.round(Y+Math.sin(a)*13),'#ffe8a0')}
 const hot=vent?'#ffb060':P2?'#ff6a5a':'#9ad8ff',pl=.5+.5*Math.sin(t*(vent?14:6));disc(ctx,X,Y,7,'#120e18');disc(ctx,X,Y,5,hot);disc(ctx,X,Y,3,pl>.5?'#ffffff':hot);
 if(!vent){for(let i=0;i<4;i++){const a=b.spin*.25+i*1.5708;for(let k=2;k<8;k++)px(ctx,Math.round(X+Math.cos(a)*k),Math.round(Y+Math.sin(a)*k),'#6a6478')}}
 else for(let i=0;i<4;i++){const a=i*1.5708+.785;rc(ctx,Math.round(X+Math.cos(a)*10)-1,Math.round(Y+Math.sin(a)*10)-1,3,3,'#3a3446')}
 if(P2&&!vent&&R()<.5){let x=X+rr(-14,14),y=Y+rr(-10,10);for(let k=0;k<4;k++){const nx=x+rr(-6,6),ny=y+rr(-6,6);ln(ctx,Math.round(x),Math.round(y),Math.round(nx),Math.round(ny),'#bfe0ff',1);x=nx;y=ny}}
 if(b.flash>0){ctx.globalAlpha=.8;disc(ctx,X,Y,15,'#ffffff');ctx.globalAlpha=1}
 if(b.arc){const A=b.arc;ctx.globalAlpha=Math.min(1,A.t*2);let x=X,y=Y+10;const n=8;for(let k=1;k<=n;k++){const nx=lerp(X,A.x,k/n)+(k<n?rr(-8,8):0),ny=lerp(Y+10,A.y,k/n)+(k<n?rr(-8,8):0);ln(ctx,Math.round(x),Math.round(y),Math.round(nx),Math.round(ny),'#fff2c8',2);x=nx;y=ny}ctx.globalAlpha=1}}
function drawZaps(){for(const z of WD.zaps){const gy=groundY(z.x),y0=CY-10;if(z.t<z.tele){const k=z.t/z.tele;ctx.globalAlpha=.25+.5*k*(Math.sin(GT*40)>0?1:.5);for(let y=y0;y<gy;y+=6)rc(ctx,Math.round(z.x),y,1,3,'#bfe0ff');
   rc(ctx,Math.round(z.x)-5,gy-1,11,1,'#bfe0ff');rc(ctx,Math.round(z.x)-3,gy-2,7,1,'#ffffff');ctx.globalAlpha=1}
  else{const a=1-(z.t-z.tele)/.28,w=z.big?3:2;ctx.globalAlpha=a*.35;rc(ctx,Math.round(z.x)-6,y0,13,gy-y0,'#7ab0ff');ctx.globalAlpha=a;let x=z.x;for(let y=y0;y<gy;y+=10){const nx=z.x+Math.sin(y*.37+z.s)*5;ln(ctx,Math.round(x),y,Math.round(nx),Math.min(gy,y+10),'#ffffff',w);x=nx}ctx.globalAlpha=1}}}
function drawFronts(){for(const s of WD.storms){if(s.st!=='on')continue;const x0=Math.max(CX-4,s.x-700);if(s.x<CX-30)continue;
  for(let y=CY-4;y<CY+H+4;y+=4){const xe=Math.round(s.x+Math.sin(y*.07+GT*3)*8+Math.sin(y*.19-GT*5)*4);rc(ctx,x0,y,Math.max(0,xe-x0),4,'#0c0f1a');rc(ctx,xe-6,y,6,4,'#1c2236');rc(ctx,xe-2,y,2,4,'#3a4a70')}
  for(let i=0;i<30;i++){const rx=s.x-hash(i,7)*240,ry=CY+((hash(i,8)*H+GT*260)%H);if(rx>x0)rc(ctx,Math.round(rx),Math.round(ry),1,6,'rgba(160,190,240,.4)')}
  if(Math.sin(GT*2.3)>.96){ctx.globalAlpha=.5;rc(ctx,x0,CY,Math.max(0,s.x-x0),H,'#8aa0d0');ctx.globalAlpha=1}}}
function drawOrbs(b){for(const o of b.orbs){const f=o.t>3.8?(Math.sin(o.t*30)>0?1:.3):1;ctx.globalAlpha=f;disc(ctx,Math.round(o.x),Math.round(o.y),4,'#3a6ab0');disc(ctx,Math.round(o.x),Math.round(o.y),3,'#9ad8ff');px(ctx,Math.round(o.x)-1,Math.round(o.y)-1,'#ffffff');ctx.globalAlpha=1}}
function drawRain(){if(!WD||WD.th.id!=='storm'||mode!=='play')return;for(let i=0;i<46;i++){const x=CX+((hash(i,11)*W-GT*90)%W+W)%W,y=CY+((hash(i,12)*H+GT*300)%H);rc(ctx,Math.round(x),Math.round(y),1,5,'rgba(170,200,240,.22)')}}
{const o=drawBoss;drawBoss=function(){const b=WD.boss;if(b&&b.kind==='storm'){drawEngine(b);return}return o()}}
{const o=drawTide;drawTide=function(){o();if(!WD||!WD.zaps)return;const b=WD.boss;if(b&&b.kind==='storm')drawOrbs(b);drawZaps();drawFronts();drawRain()}}
{const o=gatherLights;gatherLights=function(){const L=o();if(!WD.zaps)return L;for(const z of WD.zaps)if(z.t>=z.tele)L.push({x:z.x,y:groundY(z.x)-40,r:90,c:'rgba(190,220,255,.3)'});
 const b=WD.boss;if(b&&b.kind==='storm'&&b.st!=='dormant'&&b.st!=='gone'){L.push({x:b.x+b.w/2,y:b.y+b.h/2,r:70,c:b.st==='vent'?'rgba(255,170,90,.25)':'rgba(140,200,255,.2)'});for(const q of b.orbs)L.push({x:q.x,y:q.y,r:22,c:'rgba(140,200,255,.18)'})}
 for(const s of WD.storms)if(s.st==='on')L.push({x:s.x,y:PL.y,r:110,c:'rgba(120,150,220,.16)'});return L}}
"""


def apply(rep):
    rep("const x=10+i*117,y=46,w=109,", "const x=10+i*93,y=46,w=86,", 'chapter cards 5')
    rep("const xx=x+6+k*34;", "const xx=x+6+k*26;", 'card chests 5')
    rep("clear:[0,0,0,0],", "clear:[0,0,0,0,0],", 'meta clear5')
    rep("m.clear=(d.clear||[]).concat([0,0,0,0]).slice(0,4)", "m.clear=(d.clear||[]).concat([0,0,0,0,0]).slice(0,5)", 'load clear5')
    rep("if(lock)txt(ctx,'BEAT '+LV[i-1].name,x+6,y+132+yo,", "if(lock)txs(ctx,'BEAT '+LV[i-1].name,x+6,y+132+yo,", 'card lock small')
    rep("txt(ctx,c?'CLEARED X'+c:'NOT YET CLEARED',x+6,y+132+yo,", "txs(ctx,c?'CLEARED X'+c:'NOT YET CLEARED',x+6,y+132+yo,", 'card status small')
    rep("txt(ctx,LV[i].boss?'BOSS  '+LV[i].boss:'CLEAR BONUS +'+(c?60:150),x+6,y+162+yo,", "txs(ctx,LV[i].boss?'BOSS  '+LV[i].boss:'CLEAR BONUS +'+(c?60:150),x+6,y+162+yo,", 'card boss small')
    rep("LV[i].boss?(LV[i].theme==='shore'?'#7affd0':'#ff9ab0'):'#9af0ff')", "LV[i].boss?(LV[i].theme==='shore'?'#7affd0':LV[i].theme==='storm'?'#bfe0ff':'#ff9ab0'):'#9af0ff')", 'card storm colour')
    rep("\nlet hudTok=0;", "\n" + GALE3_JS + "\nlet hudTok=0;", 'gale3 block')
