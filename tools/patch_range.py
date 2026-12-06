# THE RANGE — a camp-side shooting range with modern firearms and a bar.
#  Self-contained canvas screen (mode 'range'): the guns exist only here, so the chapters, the Depths and
#  their balance are untouched. Eight guns (pistol free, the rest bought with tokens), 45-second rounds of
#  pop-up targets at three distances, a bar: beer (sway -> double vision -> tilt) and a stimulant line
#  (faster hands, shaky aim, then a crash). Score pays tokens.
#  Controls: mouse aims, left click fires (hold for full-auto), R or right click reloads, 1-8 picks a gun,
#  B drinks a beer, N does a line.

JS = r"""
/* ============================== THE RANGE (tools/patch_range.py) ============================== */
const GUNS=[
 {id:'g17',n:'9MM PISTOL',m:'G17',dmg:1,rpm:420,mag:17,rl:1.3,sp:1.2,kick:3,p:0,s:'pistol'},
 {id:'rev',n:'.357 REVOLVER',m:'SIX-SHOT',dmg:2,rpm:150,mag:6,rl:2.6,sp:.8,kick:7,p:600,s:'revolver'},
 {id:'mp5',n:'MP5',m:'9MM SMG',dmg:1,rpm:800,mag:30,rl:2,sp:2.6,kick:2,p:900,s:'smg',auto:1},
 {id:'ak47',n:'AK-47',m:'7.62X39',dmg:2,rpm:600,mag:30,rl:2.4,sp:3,kick:4,p:1400,s:'ak',auto:1},
 {id:'ar15',n:'AR-15',m:'5.56 SEMI',dmg:2,rpm:500,mag:30,rl:2.2,sp:1,kick:2.5,p:1300,s:'ar'},
 {id:'m870',n:'PUMP SHOTGUN',m:'12 GAUGE',dmg:1,rpm:70,mag:6,rl:3.2,sp:7,kick:9,p:1100,s:'shotgun',pel:8},
 {id:'de50',n:'.50 HAND CANNON',m:'GAS PISTOL',dmg:3,rpm:160,mag:7,rl:1.8,sp:1.4,kick:10,p:1200,s:'cannon'},
 {id:'m700',n:'BOLT RIFLE',m:'.308 SCOPED',dmg:4,rpm:45,mag:5,rl:3,sp:0,kick:8,p:1800,s:'sniper',scope:1}];
const RG={gun:0,ammo:17,cd:0,rlT:0,kick:0,flash:0,t:0,on:false,time:0,score:0,hits:0,shots:0,tg:[],spawnT:0,holes:[],beer:0,beerDecay:0,high:0,crash:0,lineCD:0,msg:null,last:0,tilt:0,pop:[]};
function rgMeta(){if(!META.range)META.range={own:{g17:1},best:0,beers:0,lines:0};return META.range}
const RLANE=[{y:150,s:1,pts:10},{y:116,s:.7,pts:20},{y:92,s:.46,pts:35}];
function rgSay(t,c){RG.msg=[t,c||'#ffd27a',GT]}
function rgGun(){return GUNS[RG.gun]}
function rgStart(){RG.on=true;RG.time=45;RG.score=0;RG.hits=0;RG.shots=0;RG.tg=[];RG.spawnT=.4;RG.holes=[];RG.ammo=rgGun().mag;RG.rlT=0;sfx('select')}
function rgSpawn(){const L=Math.floor(R()*3),ln=RLANE[L],kind=R()<.18?'steel':R()<.12?'bottle':'paper',mv=R()<.35;
 RG.tg.push({L,kind,x:rr(70,W-70),y:ln.y,s:ln.s,up:0,life:rr(2.2,3.6)-L*.3,vx:mv?(R()<.5?-1:1)*rr(20,45)*ln.s:0,hp:kind==='steel'?3:1,dead:0})}
function rgBox(t){const s=t.s,w=(t.kind==='bottle'?6:t.kind==='steel'?16:18)*s,h=(t.kind==='bottle'?14:t.kind==='steel'?16:34)*s*t.up;return{x:t.x-w/2,y:t.y-h,w,h}}
function rgAim(){/* the drunk/high hand: sway from beer, tremor from the line */const b=RG.beer,sw=b*1.7,tr=RG.high>0?1.6:RG.crash>0?.6:0;
 return{x:UI.mx+Math.sin(GT*1.3)*sw+Math.sin(GT*2.9)*sw*.4+rr(-tr,tr),y:UI.my+Math.cos(GT*1.1)*sw*.8+rr(-tr,tr)}}
function rgFire(){const G=rgGun();if(RG.rlT>0||RG.cd>0)return;if(RG.ammo<=0){sfx('rattle');rgReload();return}
 RG.ammo--;RG.shots++;RG.cd=60/G.rpm/(RG.high>0?1.6:1)*(RG.crash>0?1.3:1);RG.kick=G.kick;RG.flash=.06;rgSnd(G);shake(G.kick*.25);
 const a=rgAim(),n=G.pel||1;for(let i=0;i<n;i++){const sp=(G.sp+RG.beer*.5)*(G.scope?.3:1),x=a.x+rr(-sp,sp)*2,y=a.y+rr(-sp,sp)*2;let hit=false;
  for(let k=RG.tg.length-1;k>=0&&!hit;k--){const t=RG.tg[k];if(t.dead||t.up<.8)continue;const B=rgBox(t);if(x>=B.x&&x<=B.x+B.w&&y>=B.y&&y<=B.y+B.h){hit=true;
   const ln=RLANE[t.L];let pts=ln.pts;if(t.kind==='paper'&&y<B.y+B.h*.25){pts*=3;RG.pop.push({x,y,t:.8,s:'HEAD'})}else if(t.kind==='paper'&&Math.abs(x-t.x)<B.w*.18&&y<B.y+B.h*.6)pts*=2;
   if(t.kind==='steel'){t.hp-=G.dmg;sfx('clang');if(t.hp>0){pts=2}else{t.dead=1;pts*=2}}else{t.dead=1;if(t.kind==='bottle'){pts*=2;burst(x,y,10,['#7fc06a','#e8fff0'],80,{g:300})}else burst(x,y,6,['#e8dcc8','#8a7a6a'],60,{g:300})}
   RG.score+=Math.round(pts*(RG.high>0?1.2:1));RG.hits++;RG.pop.push({x,y:y-6,t:.7,s:'+'+pts})}}
  if(!hit)RG.holes.push({x,y,t:6});}
 if(RG.ammo<=0)setTimeout(()=>{if(mode==='range')rgReload()},120)}
function rgReload(){const G=rgGun();if(RG.rlT>0||RG.ammo>=G.mag)return;RG.rlT=G.rl*(RG.high>0?.5:1)*(RG.crash>0?1.5:1);sfx('rattle')}
function rgSnd(G){const s=G.s;if(!AU.ctx)return;
 if(s==='shotgun'){noise({ft:'lowpass',f:2600,f2:200,d:.35,v:.34});tone({type:'sine',f:110,f2:35,d:.3,v:.26});noise({ft:'highpass',f:3000,d:.05,v:.12})}
 else if(s==='sniper'||s==='cannon'){noise({ft:'lowpass',f:3200,f2:160,d:.4,v:.32});tone({type:'sine',f:90,f2:30,d:.35,v:.28});noise({ft:'bandpass',f:900,f2:300,d:.6,v:.08,at:.05})}
 else if(s==='ak'||s==='ar'){noise({ft:'lowpass',f:3600,f2:300,d:.18,v:.26});tone({type:'sine',f:150,f2:50,d:.14,v:.2});noise({ft:'highpass',f:4000,d:.03,v:.1})}
 else{noise({ft:'lowpass',f:4200,f2:500,d:.12,v:.22});tone({type:'sine',f:200,f2:70,d:.1,v:.16});noise({ft:'highpass',f:5000,d:.02,v:.08})}}
function rgBeer(){if(RG.beer>=8){rgSay("BARTENDER: YOU'VE HAD ENOUGH, MATE.",'#c8a080');sfx('deny');return}RG.beer++;RG.beerDecay=40;rgMeta().beers++;saveMeta();
 noise({ft:'lowpass',f:600,f2:200,d:.25,v:.12});tone({type:'sine',f:180,f2:120,d:.15,v:.1,at:.1});tone({type:'sine',f:160,f2:110,d:.15,v:.1,at:.3});
 rgSay(['COLD ONE.','ANOTHER.','GETTING WARM IN HERE.','THE TARGETS ARE DOUBLING.','WHICH ONE IS REAL.','THE FLOOR IS MOVING.','LEGENDARY.','ONE MORE.'][RG.beer-1],'#f0c040')}
function rgLine(){if(RG.lineCD>0){rgSay('NOT YET.  '+Math.ceil(RG.lineCD)+'S','#c8a0c8');sfx('deny');return}RG.high=25;RG.crash=0;RG.lineCD=45;rgMeta().lines++;saveMeta();
 noise({ft:'highpass',f:2500,f2:6000,d:.35,v:.14});noise({ft:'bandpass',f:1200,d:.2,v:.08,at:.15});flash('#ffffff',.25);rgSay('EVERYTHING IS VERY CLEAR NOW.','#ff9ad0')}
function rgTick(dt){RG.cd=Math.max(0,RG.cd-dt);RG.kick=Math.max(0,RG.kick-dt*40);RG.flash=Math.max(0,RG.flash-dt);RG.lineCD=Math.max(0,RG.lineCD-dt);
 if(RG.rlT>0){RG.rlT-=dt;if(RG.rlT<=0){RG.ammo=rgGun().mag;sfx('select')}}
 if(RG.high>0){RG.high-=dt;if(RG.high<=0){RG.crash=14;rgSay('THE CRASH.  EVERYTHING IS HEAVY.','#8a7a9a')}}else if(RG.crash>0)RG.crash-=dt;
 if(RG.beer>0){RG.beerDecay-=dt;if(RG.beerDecay<=0){RG.beer--;RG.beerDecay=40}}
 RG.tilt=RG.beer>=6?Math.sin(GT*.7)*.035*(RG.beer-5):0;
 for(const h of RG.holes)h.t-=dt;RG.holes=RG.holes.filter(h=>h.t>0);for(const p of RG.pop)p.t-=dt;RG.pop=RG.pop.filter(p=>p.t>0);
 if(RG.on){RG.time-=dt;RG.spawnT-=dt;if(RG.spawnT<=0&&RG.tg.filter(t=>!t.dead).length<5){rgSpawn();RG.spawnT=rr(.45,1)}
  for(const t of RG.tg){t.life-=dt;if(t.dead||t.life<=0)t.up=Math.max(0,t.up-dt*5);else t.up=Math.min(1,t.up+dt*6);t.x+=t.vx*dt;if(t.x<50||t.x>W-50)t.vx=-t.vx}
  RG.tg=RG.tg.filter(t=>t.up>0||(!t.dead&&t.life>0));
  if(RG.time<=0){RG.on=false;RG.tg=[];const M=rgMeta(),tok=Math.min(200,Math.floor(RG.score/10));const nb=RG.score>M.best;if(nb)M.best=RG.score;if(tok){META.tokens+=tok;META.life=(META.life||0)+tok}saveMeta();
   rgSay('ROUND OVER  -  '+RG.score+' PTS  '+(RG.shots?Math.round(RG.hits/RG.shots*100):0)+'% ACC  +'+tok+' TOKENS'+(nb?'  -  NEW BEST':''),'#ffd84a');sfx('relic')}}
 const G=rgGun();if(mode==='range'&&!UI.block){if(G.auto?K.Mouse0:KP.Mouse0){if(UI.my>24&&UI.my<200)rgFire()}
  if(KP.KeyR||KP.Mouse2)rgReload();if(KP.KeyB)rgBeer();if(KP.KeyN)rgLine();
  for(let i=0;i<GUNS.length;i++)if(KP['Digit'+(i+1)])rgPick(i)}}
function rgPick(i){const M=rgMeta(),G=GUNS[i];if(!M.own[G.id]){rgSay(G.n+'  -  BUY IT BELOW','#c8a080');return}if(RG.gun===i)return;RG.gun=i;RG.ammo=G.mag;RG.rlT=0;RG.cd=.3;sfx('select')}
/* ---- drawing ---- */
function rgScene(off){const ox=off||0;
 rc(ctx,0,22,W,180,'#1c1a20');for(let y=22;y<200;y+=12)rc(ctx,0,y,W,1,'#232028');/* back wall */rc(ctx,0,22,W,60,'#2a2624');for(let x=0;x<W;x+=24)rc(ctx,x+ox,22,1,60,'#332e2a');
 rc(ctx,0,82,W,4,'#3a3228');/* berm */rc(ctx,0,86,W,70,'#24221e');rc(ctx,0,156,W,44,'#1a1816');for(let i=0;i<3;i++)rc(ctx,0,RLANE[i].y,W,1,'#3a342c');
 for(const t of RG.tg){if(t.up<=0)continue;const B=rgBox(t),x=Math.round(B.x+ox),y=Math.round(B.y),w=Math.max(1,Math.round(B.w)),h=Math.max(1,Math.round(B.h));
  rc(ctx,Math.round(t.x+ox),Math.round(t.y),1,3,'#5a5048');
  if(t.kind==='paper'){rc(ctx,x,y,w,h,'#e8dcc8');const hw=Math.round(w*.4),hh=Math.round(h*.22);rc(ctx,Math.round(t.x+ox-hw/2),y,hw,hh,'#e8dcc8');rc(ctx,x,y+hh,w,1,'#c8bca8');
   if(h>8){rc(ctx,Math.round(t.x+ox-w*.18),y+Math.round(h*.35),Math.max(1,Math.round(w*.36)),Math.max(1,Math.round(h*.25)),'#c84a3a');rc(ctx,Math.round(t.x+ox-1),y+Math.round(h*.45),2,2,'#ffffff')}}
  else if(t.kind==='steel'){disc(ctx,t.x+ox,y+h/2,Math.max(1,w/2),t.hp<3?'#8a8a90':'#b8b8c0');disc(ctx,t.x+ox,y+h/2,Math.max(1,w/4),'#6a6a70')}
  else{rc(ctx,x,y+Math.round(h*.3),w,Math.round(h*.7),'#4a8a3a');rc(ctx,x+Math.round(w*.3),y,Math.max(1,Math.round(w*.4)),Math.round(h*.35),'#4a8a3a');rc(ctx,x+1,y+Math.round(h*.4),1,Math.round(h*.4),'#c8f0b0')}}
 for(const h of RG.holes){ctx.globalAlpha=Math.min(1,h.t);rc(ctx,Math.round(h.x+ox)-1,Math.round(h.y)-1,2,2,'#0a0808');ctx.globalAlpha=1}}
function drawGunSprite(G,x,y,k){const b='#1a1a1e',m='#3a3a42',l='#6a6a74',w='#7a4a2a',R2=(a,c,ww,hh,col)=>rc(ctx,Math.round(x+a),Math.round(y+c),ww,hh,col);y+=k;
 switch(G.s){
 case'pistol':R2(0,0,30,8,m);R2(0,0,30,2,l);R2(18,8,9,16,b);R2(12,8,6,4,b);R2(-2,2,2,3,b);break;
 case'revolver':R2(0,2,26,5,l);R2(20,0,12,10,m);R2(22,2,8,6,l);R2(28,10,8,16,w);R2(24,10,4,4,b);break;
 case'cannon':R2(-4,0,38,10,l);R2(-4,0,38,2,'#c8c8d0');R2(22,10,11,18,b);R2(14,10,6,5,b);break;
 case'smg':R2(-6,2,8,4,b);R2(0,0,40,10,m);R2(20,10,6,16,b);R2(30,10,7,12,b);R2(40,2,14,6,b);break;
 case'ak':R2(-14,3,14,3,b);R2(0,1,30,8,m);R2(6,9,14,4,w);R2(26,9,6,12,b);R2(18,9,7,16,'#5a3a1a');R2(19,24,6,4,'#5a3a1a');R2(30,2,22,8,w);break;
 case'ar':R2(-14,3,14,3,b);R2(0,1,34,9,m);R2(10,-3,14,4,b);R2(28,10,6,12,b);R2(16,10,7,14,b);R2(34,1,20,10,b);break;
 case'shotgun':R2(-20,2,30,4,b);R2(-12,6,24,4,w);R2(10,1,22,8,m);R2(28,9,6,10,b);R2(32,2,24,10,w);break;
 case'sniper':R2(-26,3,30,3,b);R2(4,1,30,8,'#3a4a3a');R2(8,-6,22,5,b);R2(6,-5,2,3,l);R2(30,-5,2,3,l);R2(26,9,6,12,b);R2(34,2,26,10,'#3a4a3a');break}}
function renderRange(){const now=performance.now()/1000,dt=Math.min(.05,RG.last?now-RG.last:0);RG.last=now;rgTick(dt);
 rc(ctx,0,0,W,H,'#0e0c12');ctx.save();if(RG.tilt){ctx.translate(W/2,H/2);ctx.rotate(RG.tilt);ctx.translate(-W/2,-H/2)}
 rgScene(0);if(RG.beer>=3){ctx.globalAlpha=.3;rgScene(Math.round(Math.sin(GT*.9)*(RG.beer-2)*2));ctx.globalAlpha=1}
 const G=rgGun(),a=rgAim();
 /* scope */
 if(G.scope&&K.Mouse2!==1&&UI.my>24&&UI.my<200){ctx.save();ctx.beginPath();ctx.arc(a.x,a.y,28,0,6.283);ctx.clip();ctx.translate(a.x,a.y);ctx.scale(2.2,2.2);ctx.translate(-a.x,-a.y);rgScene(0);ctx.restore();
  ctx.strokeStyle='#0a0a0a';ctx.lineWidth=2;ctx.beginPath();ctx.arc(a.x,a.y,28,0,6.283);ctx.stroke();rc(ctx,a.x-28,a.y,56,1,'#0a0a0a');rc(ctx,a.x,a.y-28,1,56,'#0a0a0a')}
 for(const p of RG.pop){ctx.globalAlpha=Math.min(1,p.t*2);txsC(ctx,p.s,p.x,p.y-(.8-p.t)*12,p.s==='HEAD'?'#ff6a5a':'#ffd84a');ctx.globalAlpha=1}
 /* bar counter + gun */
 rc(ctx,0,200,W,70,'#3a2618');rc(ctx,0,200,W,3,'#6a4a2a');rc(ctx,0,203,W,1,'#2a1a10');
 rc(ctx,8,182,8,18,'#c8a050');rc(ctx,6,180,12,3,'#8a6a3a');rc(ctx,16,186,6,2,'#c8a050');/* tap */
 for(let i=0;i<Math.min(RG.beer,8);i++){const x=28+i*9;rc(ctx,x,190,6,10,'#c8d8e0');rc(ctx,x+1,193,4,7,i===RG.beer-1?'#f0b030':'#d8c8a0')}
 if(RG.lineCD>0){rc(ctx,110,197,22,2,'#d8d8e0');rc(ctx,112,196,4,1,'#ffffff')}
 const gx=W-120+Math.round(RG.kick*.8),gy=176+(RG.rlT>0?14:0);ctx.save();ctx.translate(gx,gy);ctx.scale(1.4,1.4);drawGunSprite(G,0,0,Math.round(RG.kick*.5));ctx.restore();
 if(RG.flash>0){disc(ctx,gx-24,gy+6,10,'rgba(255,220,120,.9)');disc(ctx,gx-24,gy+6,5,'#ffffff')}
 ctx.restore();
 /* high / crash tint */
 if(RG.high>0){ctx.globalAlpha=.08+.05*Math.sin(GT*9);rc(ctx,0,0,W,H,'#ff40c0');ctx.globalAlpha=1;const v=.18+.12*Math.max(0,Math.sin(GT*8.5));rc(ctx,0,0,W,6,`rgba(255,40,80,${v})`);rc(ctx,0,H-6,W,6,`rgba(255,40,80,${v})`)}
 if(RG.crash>0){ctx.globalAlpha=.25;rc(ctx,0,0,W,H,'#0a0814');ctx.globalAlpha=1}
 /* crosshair */
 if(UI.my>24&&UI.my<200&&!G.scope){const c=RG.cd>0||RG.rlT>0?'#c88a8a':'#ffffff',x=Math.round(a.x),y=Math.round(a.y),g=3+Math.round(RG.kick*.6);rc(ctx,x-g-4,y,4,1,c);rc(ctx,x+g+1,y,4,1,c);rc(ctx,x,y-g-4,1,4,c);rc(ctx,x,y+g+1,1,4,c)}
 /* UI */
 uiBegin();if(header('THE RANGE')){RG.on=false;uiExit();uiEnd();return}
 const M=rgMeta();
 txs(ctx,G.n+'  '+G.m,10,209,'#fff2c8');txs(ctx,RG.rlT>0?'RELOADING':'AMMO '+RG.ammo+' / '+G.mag,10,219,RG.ammo?'#ffd27a':'#ff6a5a');
 txs(ctx,RG.on?'TIME '+Math.ceil(RG.time)+'   SCORE '+RG.score:'BEST '+M.best,10,229,'#9af0ff');
 txs(ctx,'BEERS '+RG.beer+(RG.high>0?'   HIGH '+Math.ceil(RG.high):RG.crash>0?'   CRASH':''),10,239,RG.high>0?'#ff9ad0':'#f0c040');
 GUNS.forEach((g,i)=>{const own=M.own[g.id],x=130+(i%4)*46,y=207+Math.floor(i/4)*16,on=i===RG.gun;
  if(sbtn('gun'+i,x,y,44,14,own?(i+1)+' '+g.n.replace('9MM ','').replace('.357 ','').replace('.50 HAND ','').slice(0,8):(g.p+'T'),{col:on?'#ffd27a':own?'#cfc2b8':'#8a7a6a',off:!own&&META.tokens<g.p})){
   if(own)rgPick(i);else if(META.tokens>=g.p){META.tokens-=g.p;M.own[g.id]=1;saveMeta();sfx('buy');rgSay(g.n+' BOUGHT','#7fe07a');rgPick(i)}}});
 if(!RG.on&&sbtn('rgo',318,207,70,30,'START ROUND',{col:'#7fe07a'}))rgStart();
 if(sbtn('rbeer',392,207,40,14,'BEER  B',{col:'#f0c040'}))rgBeer();
 if(sbtn('rline',392,223,40,14,'LINE  N',{col:'#ff9ad0'}))rgLine();
 txs(ctx,'CLICK FIRES  HOLD = AUTO  R RELOADS  1-8 GUNS',130,243,'#6a5e6c');
 txs(ctx,'TOKENS '+META.tokens,W-90,243,'#ffd84a');
 if(RG.msg&&GT-RG.msg[2]<3)txsC(ctx,RG.msg[0],W/2,30,RG.msg[1]);
 if(UI.back){RG.on=false;sfx('back');uiExit()}uiEnd()}
/* ---- camp station ---- */
CAMP_ST.push({k:'range',c:31,n:'THE RANGE',go:()=>{mode='range';RG.last=0;rgMeta();playSong('locker')}});
{const o=drawCamp;drawCamp=function(){o();if(!WD||WD.li!=='K')return;const x=31*16+8,y=15*16;
 rc(ctx,x-10,y-24,20,14,'#3a3028');rc(ctx,x-9,y-23,18,12,'#e8dcc8');rc(ctx,x-3,y-21,6,8,'#2a2228');disc(ctx,x,y-17,2,'#c84a3a');rc(ctx,x-9,y-10,2,10,'#4a3020');rc(ctx,x+7,y-10,2,10,'#4a3020')}}
"""


def apply(rep):
    rep("if(mode==='depths'){renderDepths();drawFade();return}", "if(mode==='range'){renderRange();drawFade();return}if(mode==='depths'){renderDepths();drawFade();return}", 'range: render route')
    rep("mode==='charms'||mode==='depths'||", "mode==='charms'||mode==='range'||mode==='depths'||", 'range: update route')
    rep("\nlet hudTok=0;", "\n" + JS + "\nlet hudTok=0;", 'range block')
