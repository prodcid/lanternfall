# GALEWORKS stage 1: the new movement kit, tested in a sandbox tower reached from the camp.
#  - glide       (GALE CLOAK, power 'gale'): after an air jump, hold jump to float. Wind pushes a glider harder.
#  - 8-way dash  (GALE CLOAK): hold up / down while dashing. Down only in the air.
#  - wind        tile chars  } { !  steady right / left / updraft,  ) ( :  pulsing,  $ updraft powered by a socket
#  - plant       (LANTERN STAKE, power 'stake'): Q / G / pad L3-R3 plants the lantern on solid ground.
#                A planted lantern holds ghost planks (~) and powers sockets (L), which open doors (d).
#                Walk back to take it. Checkpoints and respawns return it.
#  - tall levels XLV[..].rows lets a synthetic level be taller than 18 rows (vertical climbs).

GALE_JS = r"""
/* ============================== GALEWORKS STAGE 1 (tools/patch_gale.py) ============================== */
const GLIDE_V=46,WIND_H=150,PLANT_R=170,PULSE=2.6;let galeMsgT=0;
function galePulse(){const k=GT%PULSE;return k<1.3?Math.min(1,k/.15,(1.3-k)/.15):0}
function galeWarn(){const k=GT%PULSE;return k>PULSE-.45}
function windAt(x,y){if(!WD||!WD.wind)return null;const c=Math.floor(x/16),r=Math.floor(y/16);return WD.wind.get(r*WD.w+c)||null}
function windStr(o){if(!o)return 0;if(o.pow)return(WD.planted&&WD.planted.sock===o.sock)?1:0;return o.p?galePulse():1}
function galeDV(dir){const p=PL;if(!powers().gale)return null;const up=act('up'),dn=act('down')&&!p.ground;if(!up&&!dn)return null;const vy=up?-1:1,l=Math.hypot(dir,vy);return[dir/l,vy/l]}

/* ---------------- tall synthetic levels, the sandbox map ---------------- */
function galeLevel(){if(XLV.G)return;const Wc=120,Hr=36,g=[];for(let r=0;r<Hr;r++)g.push(new Array(Wc).fill('.'));
 const F=(c0,c1,r0,r1,ch)=>{for(let r=r0;r<=r1;r++)for(let c=c0;c<=c1;c++)g[r][c]=ch},S=(c,r,ch)=>{g[r][c]=ch};
 F(0,0,0,35,'#');F(119,119,0,35,'#');F(0,119,0,0,'#');F(1,118,33,35,'#');
 // 1: the glide gap
 F(19,32,33,34,'.');F(19,32,34,34,'^');S(3,32,'P');S(6,32,'i');S(11,32,'A');S(36,32,'C');
 for(const[c,r]of[[16,29],[21,27],[25,26],[29,27],[33,29]])S(c,r,'o');
 // 2: the up-dash ledge
 S(40,32,'i');F(45,60,24,25,'#');F(61,61,24,32,'#');for(const[c,r]of[[44,26],[44,24],[52,23],[56,23]])S(c,r,'o');
 // 3: the steady crosswind
 F(62,78,33,34,'.');F(62,78,34,34,'^');F(62,78,13,32,'}');for(const[c,r]of[[66,20],[70,19],[74,20]])S(c,r,'o');
 // 4: the updraft column
 F(79,90,27,35,'#');S(81,26,'i');S(85,26,'C');F(91,97,27,34,'.');F(91,97,34,34,'^');F(91,97,7,26,'!');for(const r of[22,17,12])S(94,r,'o');
 // 5: back across the top, through pulsing headwind
 F(98,118,9,35,'#');S(108,8,'i');S(112,8,'C');F(60,90,2,8,')');for(const x of[87,82,77,72,67,62])F(x,x+1,9,10,'#');for(const x of[80,70,65])S(x,6,'o');
 // 6: the lantern left behind -- a socket that opens a door, then a ghost-plank bridge in a low tunnel
 F(1,59,9,10,'#');S(56,8,'Y');S(58,8,'i');S(54,8,'i');S(52,8,'L');F(49,49,1,8,'d');S(40,8,'C');for(const c of[46,43])S(c,7,'o');
 F(22,35,1,6,'#');F(25,33,9,9,'~');F(25,33,10,10,'^');S(38,8,'i');for(const c of[29,26])S(c,7,'o');
 S(20,8,'C');S(15,8,'o');S(9,8,'h');S(4,8,'E');
 // GALEWORKS foes (stage 2): g gust wisp, q kite rider, n gear sentry, f lamp moths, j mimic crate
 S(39,32,'j');S(53,23,'n');S(70,15,'q');S(88,22,'g');S(57,4,'f');S(45,5,'f');S(15,8,'n');S(11,8,'j');S(66,5,'g');
 XLV.G={name:'THE GALE TOWER',sub:'GALEWORKS TRIAL',theme:'spire',rows:Hr,dark:.82,gaunt:[{c0:46,c1:60,r0:26,r1:32,gates:[45],reward:[53,32],waves:[[['n',49,32],['n',57,32]],[['q',49,28],['q',57,28],['g',53,27]],[['j',48,32],['n',56,32],['q',52,28],['f',50,27]]]}],
  hints:['THE GALE CLOAK LIES AHEAD. AFTER A DOUBLE JUMP, HOLD JUMP TO GLIDE.','PLANT THE LANTERN BEFORE THE GAP. IT HOLDS GHOST PLANKS WHILE IT BURNS.',
   'HOLD UP AND DASH TO DASH UPWARD. DIAGONALS WORK TOO.','SOCKETS WAKE OLD MACHINES. LEAVE THE LANTERN. CHECKPOINTS RETURN IT.',
   'Q OR G PLANTS THE LANTERN ON THE GROUND. WALK BACK TO TAKE IT.','UPDRAFTS LIFT A GLIDER. GLIDE INTO THE COLUMN.','GUSTS COME IN PULSES. MOVE BETWEEN THEM.'],
  chunks:[g.map(r=>r.join('')).join('\n')]};CHESTS.G=[[12,8,2]]}
function startGale(){galeLevel();stats={embers:0,total:0,deaths:0,time:0};loadLevel('G');CAMP_RET=true}
function galeClear(){if(WD.galeDone)return;WD.galeDone=1;META.galeT=1;saveMeta();sfx('portal');flash('#e8fff0',.4);toast('GALE TOWER CLEAR','#bff0e0',3);
 setTimeout(()=>{if(WD&&WD.li==='G'&&!fadeCb)transition(()=>{CAMP_AT=17*16+8;goCamp()})},900)}

/* ---------------- parse: wind, sockets, doors, relics ---------------- */
{const o=parseLevel;parseLevel=function(li){const wd=o(li),L=wd.L,RH=L.rows||18;
 const chunks=L.chunks.map(s=>{const ls=s.trim().split('\n').map(x=>x.trim());while(ls.length<RH)ls.unshift('');const w=Math.max(...ls.map(x=>x.length));return ls.map(x=>x.padEnd(w,'.'))});
 const rows=[];for(let r=0;r<RH;r++)rows.push(chunks.map(c=>c[r]).join(''));
 const WM={'}':{dx:1},'{':{dx:-1},'!':{dy:-1},')':{dx:1,p:1},'(':{dx:-1,p:1},':':{dy:-1,p:1},'$':{dy:-1,pow:1}};let any=false;
 wd.rows=rows;wd.wind=new Map();wd.socks=[];wd.doors=[];wd.doorAt=new Map();wd.planted=null;if(L.dark!=null){wd.dark=wd.darkT=L.dark}
 for(let r=0;r<RH;r++)for(let c=0;c<wd.w;c++){const ch=rows[r][c],i=r*wd.w+c;
  if(WM[ch]){wd.wind.set(i,Object.assign({c,r},WM[ch]));any=true}
  else if(ch==='L')wd.socks.push({c,r,x:c*16+8,y:r*16+16,on:0});
  else if(ch==='d'){wd.grid[i]=6;const d={c,r,open:0,sock:null};wd.doors.push(d);wd.doorAt.set(i,d)}
  else if(ch==='A'||ch==='Y')wd.relics.push({k:ch==='A'?'gale':'stake',x:c*16+8,y:r*16+16,t:0,got:0})}
 const near=(x,y)=>{let b=null,bd=1e9;for(const s of wd.socks){const d=Math.hypot(s.x-x,s.y-y);if(d<bd){bd=d;b=s}}return b};
 for(const d of wd.doors)d.sock=near(d.c*16+8,d.r*16+8);for(const w of wd.wind.values())if(w.pow)w.sock=near(w.c*16+8,w.r*16+8);
 if(!any&&!wd.socks.length&&!wd.doors.length)wd.wind=null;return wd}}
function doorPowered(d){return!!(WD.planted&&d.sock&&WD.planted.sock===d.sock)}
{const o=solid;solid=function(c,r){if(tileAt(c,r)===6){const d=WD.doorAt&&WD.doorAt.get(r*WD.w+c);return!(d&&doorPowered(d))}return o(c,r)}}
{const o=litAt;litAt=function(x,y,pad=0){if(o(x,y,pad))return true;const P=WD&&WD.planted;return!!(P&&Math.hypot(P.x-x,P.y-14-y)<PLANT_R+pad)}}

/* ---------------- the player: glide, wind, plant ---------------- */
{const o=updatePlayer;updatePlayer=function(dt){const p=PL,g0=p.ground||p.coy>0;o(dt);if(!WD||p.dead||WD.win||p.warp>0)return;galeTick(p,dt,g0)}}
function galeTick(p,dt,g0){const P=powers();
 // glide: armed by a jump press in the air, held while falling
 if(actP('jump')&&!g0)p.glideArm=true;if(p.ground||!act('jump'))p.glideArm=false;
 p.gliding=!!(P.gale&&p.glideArm&&act('jump')&&!p.ground&&p.vy>0&&p.dashT<=0&&!p.wall&&!p.hookS);
 if(p.gliding){p.vy=Math.min(p.vy,GLIDE_V);if(R()<dt*10)part({x:p.wx-p.face*4+rr(-3,3),y:p.y+rr(4,12),vx:-p.face*rr(10,30),vy:rr(-6,6),drag:2,life:.35,c:'#cfefff',add:true})}
 // wind: an external push that walking cannot cancel
 const w=windAt(p.wx,p.y+9),s=windStr(w);let tx=0;
 if(w&&s>0){if(w.dx)tx=w.dx*WIND_H*s*(p.gliding?1.35:p.ground?.55:1);
  if(w.dy&&p.dashT<=0){if(p.gliding)p.vy=approach(p.vy,-175*s,1500*dt);else p.vy=Math.max(-260,p.vy-1500*s*dt);if(p.vy<0)p.ground=false}}
 p.ex=approach(p.ex||0,tx,(tx?700:1100)*dt);p.wfx=p.ex*4;
 if(Math.abs(p.ex)>.5&&p.dashT<=0){stepX(p,p.ex*dt);p.wx=p.x+p.w/2}
 // plant / take the lantern
 const pl=WD.planted;if(galeMsgT>0)galeMsgT-=dt;
 if(actP('plant')){if(!P.stake){if(galeMsgT<=0){toast('YOU HAVE NO STAKE TO PLANT IT WITH','#c8a0a0',1.2);galeMsgT=1.2}}
  else if(!pl){if(!p.ground){if(galeMsgT<=0){toast('PLANT IT ON SOLID GROUND','#c8a0a0',1);galeMsgT=1}}
   else{let x=Math.round(p.wx+p.face*7),y=p.wy,sock=null;for(const k of WD.socks||[])if(Math.abs(k.x-p.wx)<20&&Math.abs(k.y-p.wy)<10){x=k.x;y=k.y;sock=k}
    WD.planted={x,y,sock,t:0};sfx(sock?'relic':'select');ringFx(x,y-14,'#ffd27a',sock?26:14,.4,1);burst(x,y-14,sock?18:8,['#fff2c8','#ffd27a'],60,{add:true});if(sock){shake(2);toast('THE SOCKET WAKES','#ffd27a',1.6)}}}
  else if(Math.hypot(pl.x-p.wx,pl.y-p.wy)<24){WD.planted=null;sfx('select');ringFx(pl.x,pl.y-14,'#fff2c8',12,.3,1)}
  else if(galeMsgT<=0){toast('WALK BACK TO THE LANTERN','#d8c0a0',1.2);galeMsgT=1.2}}
 if(pl){pl.t+=dt;for(const c of WD.checks)if(c.lit&&Math.abs(c.x-p.wx)<18&&Math.abs(c.y-p.wy)<20&&Math.hypot(pl.x-p.wx,pl.y-p.wy)>140){lanternHome(pl);break}}
 for(const d of WD.doors||[])d.open=approach(d.open,doorPowered(d)?1:0,dt*(doorPowered(d)?2.2:4));
 for(const k of WD.socks||[])k.on=approach(k.on,WD.planted&&WD.planted.sock===k?1:0,dt*3)}
function lanternHome(pl){WD.planted=null;const p=PL;sfx('relic');burst(pl.x,pl.y-14,10,['#fff2c8','#ffd27a'],50,{add:true});ringFx(p.wx,p.y+6,'#ffd27a',20,.45,1);toast('THE CHECKPOINT REKINDLES YOUR LANTERN','#ffd27a',2)}
{const o=respawn;respawn=function(){if(WD)WD.planted=null;o()}}
{const o=gatherLights;gatherLights=function(){const L=o(),p=PL,P=WD.planted;
 if(P&&!p.dissolved&&L[0]){L[0].x=P.x;L[0].y=P.y-14;L.push({x:p.wx,y:p.y+6,r:30,c:'rgba(150,180,255,.06)'})}
 for(const k of WD.socks||[])L.push({x:k.x,y:k.y-8,r:18+k.on*40,c:k.on>.1?'rgba(255,200,110,.2)':null});return L}}
{const o=drawLantern;drawLantern=function(g,L,x,y,p){if(p&&p===PL&&WD&&WD.planted&&!p._dp&&mode==='play')return;return o(g,L,x,y,p)}}

/* ---------------- drawing: wind, doors, sockets, the planted lantern ---------------- */
function drawGale(){if(!WD||!WD.wind||mode!=='play')return;const t=GT,cs=Math.floor(CX/16)-1,ce=cs+Math.ceil(W/16)+2,rs=Math.floor(CY/16)-1,re=rs+Math.ceil(H/16)+2;
 for(const w of WD.wind.values()){if(w.c<cs||w.c>ce||w.r<rs||w.r>re)continue;const s=windStr(w),warn=w.p&&s<=0&&galeWarn(),X=w.c*16,Y=w.r*16,h=hash(w.c,w.r);
  if(s<=0&&!warn)continue;ctx.globalAlpha=warn?(Math.sin(t*40)>0?.12:.04):.1+.16*s;ctx.fillStyle=w.pow?'#ffe0a0':'#cfefff';
  for(let k=0;k<2;k++){const ph=((t*(w.dy?70:110)+(h+k*.5)*16)%16+16)%16;
   if(w.dx){const x=w.dx>0?X+ph:X+16-ph,y=Y+Math.floor(((h*7+k*.37)%1)*14)+1;ctx.fillRect(Math.round(x-(w.dx>0?6:0)),y,6,1)}
   else{const y=Y+16-ph,x=X+Math.floor(((h*5+k*.41)%1)*14)+1;ctx.fillRect(x,Math.round(y),1,6)}}}
 ctx.globalAlpha=1;
 for(const d of WD.doors||[]){const X=d.c*16,Y=d.r*16;if(X<CX-20||X>CX+W+20)continue;const off=Math.round(d.open*15);if(off>=15)continue;
  ctx.save();ctx.beginPath();ctx.rect(X,Y,16,16);ctx.clip();const y0=Y-off;rc(ctx,X+2,y0,12,16,'#22202c');for(const bx of[3,7,11])rc(ctx,X+bx,y0,2,16,'#6a6478');for(const bx of[3,7,11])rc(ctx,X+bx,y0,1,16,'#8a84a0');rc(ctx,X+2,y0+7,12,2,'#4a4458');px(ctx,X+4,y0+7,'#d8b070');px(ctx,X+11,y0+7,'#d8b070');ctx.restore()}
 for(const k of WD.socks||[]){const x=k.x,y=k.y;rc(ctx,x-6,y-3,12,3,'#3a3446');rc(ctx,x-5,y-5,10,2,'#4a4458');rc(ctx,x-6,y-6,12,1,'#6a6478');ell(ctx,x,y-6,3,1,k.on>.1?'#ffd27a':'#2a2436');if(k.on>.1){ctx.globalAlpha=k.on*.6;rc(ctx,x-1,y-12,2,6,'#ffe8a0');ctx.globalAlpha=1}
  for(const d of WD.doors||[])if(d.sock===k&&k.on>.05){ctx.globalAlpha=.25*k.on;for(let i=0;i<12;i++){const f=((t*.8+i/12)%1),xx=lerp(x,d.c*16+8,f),yy=lerp(y-6,d.r*16+8,f)-Math.sin(f*Math.PI)*10;px(ctx,xx,yy,'#ffd27a')}ctx.globalAlpha=1}}
 const P=WD.planted;if(P){const x=P.x,y=P.y;if(!P.sock){ln(ctx,x,y,x,y-9,'#3a2418',2);ln(ctx,x,y-9,x,y-10,'#5e3a1e',1);rc(ctx,x-3,y-10,7,1,'#5e3a1e')}ln(ctx,x,y-10,x,y-12,'#4a3a30',1);
  PL._dp=true;drawLantern(ctx,lookOf(PL).lantern,x,y-16+Math.round(Math.sin(P.t*2)*.6),PL);PL._dp=false}}
{const o=drawCamp;drawCamp=function(){o();drawGale();drawMill()}}

/* ---------------- the camp: a windmill station ---------------- */
CAMP_ST.push({k:'mill',c:17,n:'THE GALE TOWER',go:()=>startGale()});
function drawMill(){if(!WD||WD.li!=='K')return;const x=17*16+8,fy=240,t=GT;rc(ctx,x-5,fy-30,10,30,'#4a3a46');rc(ctx,x-6,fy-32,12,3,'#5a4a56');rc(ctx,x-4,fy-30,1,30,'#5e4e5a');rc(ctx,x-2,fy-10,4,10,'#2a2030');px(ctx,x,fy-6,'#d8b070');
 const cx=x,cy=fy-30;for(let i=0;i<4;i++){const a=t*1.4+i*Math.PI/2,ex=cx+Math.cos(a)*15,ey=cy+Math.sin(a)*15;ln(ctx,cx,cy,ex,ey,'#8a7a6a',1);const nx=Math.cos(a+1.57)*3,ny=Math.sin(a+1.57)*3;ln(ctx,lerp(cx,ex,.35)+nx,lerp(cy,ey,.35)+ny,ex+nx,ey+ny,'#c8b898',1)}disc(ctx,cx,cy,1,'#d8b070');
 if(META.galeT)px(ctx,x+4,fy-34,'#9af0d0')}
"""


def apply(rep):
    # taller synthetic levels
    rep("while(ls.length<18)ls.unshift('');const w=Math.max(...ls.map(x=>x.length));return ls.map(x=>x.padEnd(w,'.'))});\n const starts=[];",
        "while(ls.length<(L.rows||18))ls.unshift('');const w=Math.max(...ls.map(x=>x.length));return ls.map(x=>x.padEnd(w,'.'))});\n const starts=[];", 'tall: pad rows')
    rep("const rows=[];for(let r=0;r<18;r++)rows.push(chunks.map(c=>c[r]).join(''));\n const w=rows[0].length,h=18,",
        "const rows=[];for(let r=0;r<(L.rows||18);r++)rows.push(chunks.map(c=>c[r]).join(''));\n const w=rows[0].length,h=L.rows||18,", 'tall: rows + h')
    # controls
    rep("hook:['KeyE','KeyR'],", "hook:['KeyE','KeyR'],plant:['KeyQ','KeyG'],", 'plant key')
    rep(",flare:b(4),hook:b(6)};", ",flare:b(4),hook:b(6),plant:b(10)||b(11)};", 'plant pad')
    # 8-way dash
    rep("if(p.dashT>0){p.dashT-=dt;p.vx=p.face*DASH;p.vy=0;",
        "if(p.dashT>0){p.dashT-=dt;if(p.dv){p.vx=p.dv[0]*DASH;p.vy=p.dv[1]*DASH}else{p.vx=p.face*DASH;p.vy=0}", '8-way dash: tick')
    rep("trailFx('dash',p);if(p.dashT<=0)p.vx=p.face*RUN}",
        "trailFx('dash',p);if(p.dashT<=0){if(p.dv){p.vx=p.dv[0]*RUN;p.vy=p.dv[1]*(p.dv[1]<0?190:120);p.dv=null}else p.vx=p.face*RUN}}", '8-way dash: end')
    rep("if(dir)p.face=dir;p.vy=0;p.wall=false;p.atkT=0;p.flip=0;",
        "if(dir)p.face=dir;p.dv=galeDV(dir);p.vy=0;p.wall=false;p.atkT=0;p.flip=0;", '8-way dash: start')
    # glide pose + anim, cloak catches the wind
    rep("case'land':P.crouch=2;", "case'glide':P.lean=1;P.fF=[2,-1];P.fB=[-3,0];P.hF=[7,-12];P.hB=[-7,-12];P.st=.35;break;\n case'land':P.crouch=2;", 'glide pose')
    rep("!p.ground?(p.vy<0?'jump':'fall')", "!p.ground?(p.gliding?'glide':p.vy<0?'jump':'fall')", 'glide anim')
    rep("const wind=90+Math.sin(GT*1.3)*80;", "const wind=90+Math.sin(GT*1.3)*80+(p.wfx||0)+(p.gliding?-p.face*260:0);", 'cloak wind')
    # relic toasts, exit
    rep("}else{toast('LANTERN HOOK','#e8d080',3.5);",
        "}else if(r.k==='gale'){toast('GALE CLOAK','#bff0e0',3.5);toast('AFTER AN AIR JUMP, HOLD JUMP TO GLIDE.  UP OR DOWN + DASH','#fff2c8',5)}"
        "else if(r.k==='stake'){toast('LANTERN STAKE','#ffd27a',3.5);toast('Q OR G PLANTS THE LANTERN.  WALK BACK TO TAKE IT','#fff2c8',5)}else{toast('LANTERN HOOK','#e8d080',3.5);", 'gale relic toasts')
    rep("if(WD.li==='E'){endlessClear();return}", "if(WD.li==='E'){endlessClear();return}if(WD.li==='G'){galeClear();return}", 'gale exit')
    rep("\nlet hudTok=0;", "\n" + GALE_JS + "\nlet hudTok=0;", 'gale block')
