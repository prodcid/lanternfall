# RELICS COMPLETE (expansion step 7 — docs/EXPANSION_PLAN.md §5)
#  - four more core relics: ECHO PENDANT, LANTERN OF KIN, GREEDSTONE, THORNMAIL (rank I -> II a/b -> III)
#  - four more synergies (six in all): BLOOM, HOARD, HEARTHFIRE, STOOP, GRASP (+ the two from step 3)
#  - RITES: six actives on R (slot 1) and T (slot 2), own cooldowns, no mana; bought at the Forge
#  - eight more charms; charm slots 3/4 and rite slot 2 open with total mastery
#  - Forge gets pages: RELICS I / RELICS II / RITES / SYNERGIES
#  Co-op: equipped relics are broadcast ('rl') so support effects work on mates; Kindle heals mates ('rite').
#  Stuns from Thornmail / Quake are local to the player who caused them (enemies are host-authoritative).
import re
import patch_relic

JS = r"""
/* ============================== RELICS COMPLETE + RITES (tools/patch_relic2.py) ============================== */
RELICS.push(
 {id:'echo',n:'ECHO PENDANT',c:'#9ad8ff',r1:'YOUR SPELL REPEATS A MOMENT LATER AT HALF POWER.',a:['RESONANCE','THE ECHO PASSES THROUGH FOES.'],b:['MIRROR','THE ECHO FIRES BEHIND YOU.'],r3:'KINDLE, QUAKE AND BECKON FIRE TWICE.'},
 {id:'kin',n:'LANTERN OF KIN',c:'#ffe6a0',r1:'YOU AND MATES IN YOUR LIGHT REFILL MANA FASTER.',a:['HEARTH','MATES REVIVING BESIDE YOU GET 2 MORE HEARTS.'],b:['WARD','FIRST HIT EACH ROOM IN YOUR LIGHT IS STOPPED.'],r3:'YOUR PLANTED LANTERN CARRIES EVERY BONUS.'},
 {id:'greed',n:'GREEDSTONE',c:'#f0b030',r1:'SECRET CHESTS AND KEYS GLOW AND CHIME WHEN NEAR.',a:['PROSPECTOR','DEPTHS VAULTS ROLL STARSILVER TWICE.'],b:['GAMBLER','SHRINE OFFERINGS PAY DOUBLE GLOWGLASS.'],r3:'A VAULT SEAL KEEPS YOUR KEY ONE TIME IN THREE.'},
 {id:'thorn',n:'THORNMAIL',c:'#9ac86a',r1:'POGO HITS STUN THE FOE.',a:['BRAMBLE','DASHING LEAVES THORNS THAT CUT FOES.'],b:['RIPOSTE','STRIKE AS A FOE HITS YOU AND TAKE NOTHING.'],r3:'A STUN SPREADS TO FOES BESIDE IT.'});
for(const r of RELICS)RLC[r.id]=r;
SYN.push({id:'bloom',n:'BLOOM',a:'ember',b:'echo',d:'A STUCK FLARE BLOOMS 40% WIDER.'},
 {id:'hoard',n:'HOARD',a:'anchor',b:'greed',d:'EACH DEPTHS ROOM CLEARED WITHOUT FALLING ADDS 5% TO THE HAUL.'},
 {id:'hearthfire',n:'HEARTHFIRE',a:'kin',b:'ember',d:'YOUR STUCK FLARES COUNT AS YOUR LANTERN FOR KIN.'},
 {id:'stoop',n:'STOOP',a:'thorn',b:'wind',d:'A POGO FROM A GLIDE STUNS EVERY FOE AROUND IT.'},
 {id:'grasp',n:'GRASP',a:'chain',b:'greed',d:'FIRING THE HOOK PULLS NEARBY EMBERS AND KEYS TO YOU.'});
let fpage=0;

/* ---------------- relics on mates (support effects) ---------------- */
function myRl(){const m=rmeta(),o=[];for(let i=0;i<coreSlots();i++){const id=m.core[i];if(id&&m.relics[id])o.push([id,m.relics[id].r,m.relics[id].b||''])}return o}
function mateRl(q,id){const a=q&&q.rl;if(!a)return null;const e=a.find(x=>x[0]===id);return e?{r:e[1],b:e[2]}:null}
setInterval(()=>{if(NET.on&&NET.peer)netSend({t:'rl',c:myRl()})},3000);
{const o=netRecv;netRecv=function(d,c){if(d&&(d.t==='rl'||d.t==='rite')){const id=d.from||c.peer;if(NET.role==='host')netSend(d,c);if(id===(NET.peer&&NET.peer.id))return;
  if(d.t==='rl'){if(NET.peers[id])NET.peers[id].rl=d.c}
  else if(d.k==='kindle'&&PL&&!PL.dead&&WD&&d.li===WD.li&&Math.hypot(PL.wx-d.x,PL.y+9-d.y)<96&&PL.hp<PL.maxHp){PL.hp++;PL.hpBump=.45;sfx('heart');ringFx(PL.wx,PL.y+9,'#7fe07a',18,.4,1);toast('A MATE KINDLES YOU','#7fe07a',1.2)}
  return}return o(d,c)}}
/* who is lighting me with Lantern of Kin? (me, a mate beside me, or a planted lantern at rank III) */
function kinSrc(){const p=PL,out=[];if(!p||!WD)return out;const near=(x,y,r)=>Math.hypot(p.wx-x,p.y+9-y)<(r||76);
 const mine=relicRank('kin');if(mine){out.push({r:mine,b:relicB('kin')});}
 if(relicSyn('hearthfire'))for(const q of WD.projs)if(q.k==='flare'&&q.stuck&&!q._net&&near(q.x,q.y,flareR(q))){out.push({r:mine,b:relicB('kin')});break}
 for(const q of coopMates()){const k=mateRl(q,'kin');if(!k)continue;if(!q.dead&&near(q.tx,q.ty))out.push(k);else if(k.r>=3&&q.plant&&near(q.plant.x,q.plant.y))out.push(k)}
 return out}

/* ---------------- relic effects ---------------- */
/* ECHO: a half-power bolt follows yours */
const ECHOQ=[];
{const o=step;step=function(dt){const n0=WD&&WD.projs?WD.projs.length:0;if(PL&&actP('attack'))PL._atkT=GT;const g0=PL&&PL.gliding;o(dt);if(!WD||!PL||mode!=='play')return;const p=PL;
 if(p.gliding||g0)p._glT=GT;
 if(relicRank('echo'))for(let i=n0;i<WD.projs.length;i++){const q=WD.projs[i];if(q&&q.k==='bolt'&&!q._net&&!q.echo)ECHOQ.push({t:.22,sp:q.sp,dir:Math.sign(q.vx)||p.face})}
 for(let i=ECHOQ.length-1;i>=0;i--){const e=ECHOQ[i];e.t-=dt;if(e.t<=0){ECHOQ.splice(i,1);const dir=relicB('echo')==='b'?-e.dir:e.dir;
  WD.projs.push({k:'bolt',sp:e.sp,x:p.x+4+dir*10,y:p.y+6,vx:dir*290,vy:0,life:1.3,t:0,echo:1,pierce:relicB('echo')==='a'?1:0,hs:[]});burst(p.x+4+dir*12,p.y+6,6,(e.sp||EQL.spell).cols,50,{add:true})}}
 /* THORNMAIL: bramble trail */
 if(relicB('thorn')==='a'&&p.dashT>0){p._brT=(p._brT||0)-dt;if(p._brT<=0){p._brT=.05;(WD._thorns||(WD._thorns=[])).push({x:p.wx,y:p.y+12,t:1.6,hit:[]})}}
 if(WD._thorns)for(let i=WD._thorns.length-1;i>=0;i--){const t=WD._thorns[i];t.t-=dt;if(t.t<=0){WD._thorns.splice(i,1);continue}
  for(const e of WD.enemies)if(!e.dead&&!t.hit.includes(e)&&overlap({x:t.x-5,y:t.y-6,w:10,h:10},e)){t.hit.push(e);damageEnemy(e,1,0)}}
 /* stunned foes sparkle */
 for(const e of WD.enemies)if(e._stun>0&&!e.dead&&R()<dt*10)part({x:e.x+e.w/2+rr(-5,5),y:e.y-3,vx:rr(-10,10),vy:-rr(5,15),life:.4,c:'#e8ff9a',add:true});
 /* KIN: mana in the light */
 const ks=kinSrc();if(ks.length&&p.mana<p.maxMana)p.mana=Math.min(p.maxMana,p.mana+dt*.3);
 /* GREEDSTONE: secrets chime */
 if(relicRank('greed')){for(const ch of WD.chests)if((ch.secret||ch._sec)&&ch.st==='shut'&&!ch._gc&&Math.hypot(ch.x-p.wx,ch.y-p.y)<120){ch._gc=1;sfx('reveal');toast('SOMETHING HIDDEN IS NEAR','#f0b030',1.4)}
  for(const k of WD.dkeys||[])if(!k.got&&!k._gc&&Math.hypot(k.x-p.wx,k.y-p.y)<140){k._gc=1;sfx('reveal')}}
 /* GRASP: firing the hook pulls loot */
 if(p.hookS&&!p._hk&&relicSyn('grasp')){for(const it of WD.items)if(it.k==='ember'&&Math.hypot(it.x-p.wx,it.y-p.y)<110)it.mag=true;for(const k of WD.dkeys||[])if(!k.got&&Math.hypot(k.x-p.wx,k.y-p.y)<110){k.x=p.wx;k.y=p.wy-12}}
 p._hk=!!p.hookS;
 /* rites */
 riteTick(dt)}}
/* echo bolts: half damage, optional pierce */
function thornStun(e,t,spread){if(!e||e.dead)return;e._stun=Math.max(e._stun||0,t||.9);if(spread!==false&&relicRank('thorn')>=3)for(const f of WD.enemies)if(f!==e&&!f.dead&&Math.hypot(f.x-e.x,f.y-e.y)<46)thornStun(f,t,false)}
{const o=pogo;pogo=function(){const p=PL;if(relicRank('thorn')&&p.hitSet)for(const e of p.hitSet)if(WD.enemies.includes(e))thornStun(e,.9);
 if(relicSyn('stoop')&&GT-(p._glT||-9)<.35){for(const e of WD.enemies)if(!e.dead&&Math.hypot(e.x+e.w/2-p.wx,e.y+e.h/2-p.y-9)<60)thornStun(e,1.4,false);ringFx(p.wx,p.y+12,'#9ac86a',30,.4,2);shake(2)}return o()}}
/* RIPOSTE + WARD + GLASS HEART */
{const o=hurtPlayer;hurtPlayer=function(d,src,reset){const p=PL;if(!p||p.dead||!WD||WD.win||(!reset&&p.inv>0))return o(d,src,reset);
 if(!reset&&src&&relicB('thorn')==='b'&&GT-(p._atkT||-9)<.25){p.inv=.4;sfx('clang');ringFx(p.wx,p.y+9,'#9ac86a',20,.3,2);for(const e of WD.enemies)if(!e.dead&&Math.hypot(e.x+e.w/2-p.wx,e.y+e.h/2-p.y-9)<44)thornStun(e,1.2);toast('RIPOSTE','#9ac86a',.8);return}
 if(!WD._ward&&kinSrc().some(k=>k.b==='b')){WD._ward=1;p.inv=.5;sfx('clang');ringFx(p.wx,p.y+9,'#ffe6a0',22,.4,2);toast('WARDED','#ffe6a0',.9);return}
 if(!reset&&hasC('glassheart'))d*=2;return o(d,src,reset)}}
{const o=loadLevel;loadLevel=function(i){o(i);ECHOQ.length=0}}
/* KIN Hearth / KINDRED: revive beside a mate */
{const o=respawn;respawn=function(){const mate=typeof coopAlive==='function'&&coopAlive(),hearth=mate&&coopMates().some(q=>{const k=mateRl(q,'kin');return k&&k.b==='a'&&!q.dead});o();
 if(mate&&PL&&!PL.dead){if(hasC('kindred'))PL.hp=PL.maxHp;else if(hearth)PL.hp=Math.min(PL.maxHp,PL.hp+2)}}}
/* EMBER THIEF */
{const o=damageEnemy;damageEnemy=function(e,d,kx,mel){const was=e&&e.dead,r=o(e,d,kx,mel);if(e&&!was&&e.dead&&PL&&hasC('thief'))PL.mana=Math.min(PL.maxMana,PL.mana+.34);return r}}
/* BLOOM */
{const o=flareBurst;flareBurst=function(q){if(relicSyn('bloom')&&!q._net)q.bloom=1;return o(q)}}
{const o=flareR;flareR=function(q){return o(q)*(q&&q.bloom?1.4:1)}}
/* QUIVER */
{const o=throwFlare;throwFlare=function(p){o(p);if(hasC('quiver'))p.flareCD*=.65}}
/* GLASS HEART */
{const o=applyCharms;applyCharms=function(p){o(p);if(hasC('glassheart'))p.maxHp+=2}}
/* SURE FOOT */
{const o=step;step=function(dt){o(dt);if(!WD||mode!=='play'||!hasC('surefoot'))return;for(const k of WD.crumbles.values()){if(k.st===1&&!k._sf){k._sf=1;k.t+=.45}if(k.st===0)k._sf=0}}}
/* NIGHT EYES + lights */
{const o=gatherLights;gatherLights=function(){const L=o();if(!WD||!PL||WD.li==='K')return L;
 if(hasC('nighteyes'))L.push({x:PL.wx,y:PL.y+6,r:64,c:'rgba(255,226,170,.1)'});
 if(RITE.lampT>0)L.push({x:PL.wx,y:PL.y+6,r:150,c:'rgba(255,240,200,.22)'});
 if(relicRank('greed')){for(const ch of WD.chests)if((ch.secret||ch._sec)&&ch.st==='shut')L.push({x:ch.x,y:ch.y-8,r:34,c:'rgba(240,176,48,.2)'})}
 if(WD._thorns)for(const t of WD._thorns)L.push({x:t.x,y:t.y,r:10,c:'rgba(154,200,106,.12)'});return L}}
{const o=litAt;litAt=function(x,y,pad=0){if(RITE.lampT>0&&PL&&Math.hypot(PL.wx-x,PL.y+6-y)<150+pad)return true;return o(x,y,pad)}}
/* stunned foes freeze (patched into the enemy loop) */
function stunTick(e,dt){if(e._stun>0){e._stun-=dt;e.vx=0;if(!e.fly)e.vy=Math.min((e.vy||0)+600*dt,300);return true}return false}
/* thorns + stun stars drawing */
{const o=drawCamp;drawCamp=function(){o();if(!WD)return;if(WD._thorns)for(const t of WD._thorns){const a=Math.min(1,t.t*2);ctx.globalAlpha=a;rc(ctx,Math.round(t.x)-3,Math.round(t.y)+2,6,2,'#4a6a2a');rc(ctx,Math.round(t.x)-1,Math.round(t.y)-1,2,3,'#9ac86a');ctx.globalAlpha=1}
 for(const e of WD.enemies)if(e._stun>0&&!e.dead)for(let i=0;i<2;i++){const a=GT*6+i*3.1;rc(ctx,Math.round(e.x+e.w/2+Math.cos(a)*6),Math.round(e.y-4+Math.sin(a)*2),2,2,'#e8ff9a')}
 if(RITE.wardT>0&&PL){ctx.globalAlpha=.35+.15*Math.sin(GT*12);const cx=Math.round(PL.wx),cy=Math.round(PL.y+9);for(let k=0;k<24;k++){const a=k/24*6.283;rc(ctx,cx+Math.round(Math.cos(a)*15),cy+Math.round(Math.sin(a)*15),2,2,'#9ad8ff')}ctx.globalAlpha=1}}}
/* Greedstone + Hoard in the Depths */
{const o=startWin;startWin=function(){if(WD&&WD.li==='R'&&DRUN&&!WD.win&&!WD.dDone){const R0=DRUN.room;
  if(relicB('greed')==='a'&&R0&&R0.type==='vault'&&WD.vault.some(v=>v.unl)&&Math.random()<.4)DRUN.haul.star++;
  if(relicSyn('hoard'))DRUN.hoard=(DRUN.hoard||0)+1}return o()}}
{const o=respawn;respawn=function(){if(DRUN)DRUN.hoard=0;return o()}}
{const o=dFinish;dFinish=function(won,direct,rest){const D=DRUN;if(D&&!(won&&!rest&&(D.stratum||1)<3)){const k=(1+Math.min(.5,.05*(D.hoard||0)))*(hasC('deepluck')?1.15:1);
  if(k>1)for(const m of MATS){D.haul[m.k]=Math.floor(D.haul[m.k]*k);if(D.banked)D.banked[m.k]=Math.floor(D.banked[m.k]*(hasC('deepluck')?1.15:1))}}return o(won,direct,rest)}}

/* ---------------- RITES ---------------- */
const RITES=[
 {id:'kindle',n:'KINDLE',c:'#7fe07a',cd:40,d:'MEND 2 HEARTS. MATES BESIDE YOU MEND 1.'},
 {id:'ward',n:'LANTERN WARD',c:'#9ad8ff',cd:25,d:'A BUBBLE: NOTHING HURTS YOU FOR 2.5 SECONDS.'},
 {id:'shadow',n:'SHADOWSTEP',c:'#b08aff',cd:6,d:'BLINK FORWARD, THROUGH THIN STONE. NOT THROUGH DOORS.'},
 {id:'beckon',n:'BECKON',c:'#ffd27a',cd:20,d:'PULL EVERY EMBER AND KEY NEARBY TO YOU.'},
 {id:'quake',n:'QUAKE',c:'#c8a080',cd:16,d:'SHATTER CRUMBLING LEDGES, STUN AND CUT FOES AROUND YOU.'},
 {id:'lamplight',n:'LAMPLIGHT',c:'#fff2c8',cd:30,d:'A HUGE LIGHT FOR 8 SECONDS. IT COUNTS AS FLARE LIGHT.'}];
const RTC={};for(const r of RITES)RTC[r.id]=r;
const RITE_COST={cinder:25,glass:5};
const RITE={cd:[0,0],lampT:0,wardT:0,echo:[]};
KEYMAP.hook=['KeyE'];KEYMAP.rite1=['KeyR'];KEYMAP.rite2=['KeyT'];
function riteMeta(){const m=rmeta();if(!m.riteOwn)m.riteOwn={};if(!m.rites)m.rites=[null,null];return m}
function riteSlots(){return mTotal()>=16?2:1}
function riteCd(r){return r.cd*(hasC('riteband')?.7:1)}
function riteFire(id,echo){const p=PL;if(!p||!WD)return;const x=p.wx,y=p.y+9;
 if(id==='kindle'){p.hp=Math.min(p.maxHp,p.hp+(echo?1:2));p.hpBump=.45;sfx('heart');ringFx(x,y,'#7fe07a',36,.5,2);burst(x,y,18,['#7fe07a','#e8ffe0'],90,{add:true});if(NET.on)netSend({t:'rite',k:'kindle',x,y,li:WD.li})}
 else if(id==='ward'){p.inv=Math.max(p.inv||0,2.5);RITE.wardT=2.5;sfx('portal')}
 else if(id==='shadow'){const f=p.face||1,c0=Math.floor(p.wx/16);let ok=null;
  for(const d of[84,76,68,60,52,44,36]){const nx=p.x+f*d;if(nx<2||nx+p.w>WD.w*16-2)continue;let free=true;
   for(let X=nx;X<=nx+p.w&&free;X+=4)for(let Y=p.y+1;Y<=p.y+17&&free;Y+=4){const t=tileAt(Math.floor(X/16),Math.floor(Y/16));if(t===1||t===5||t===6||(t===4&&solid(Math.floor(X/16),Math.floor(Y/16))))free=false}
   if(!free)continue;const c1=Math.floor((nx+p.w/2)/16);let cross=false;for(let c=Math.min(c0,c1);c<=Math.max(c0,c1)&&!cross;c++)for(let r=Math.floor(p.y/16);r<=Math.floor((p.y+17)/16);r++){if(tileAt(c,r)===6)cross=true}
   const b=WD.boss;if(b&&b.gateCells&&b.gateCells.length&&(c0-b.gateC)*(c1-b.gateC)<=0)cross=true;if(cross)continue;ok=nx;break}
  if(ok==null){sfx('rattle');RITE.fail=1;return}burst(x,y,12,['#b08aff','#2a1840'],80,{add:true});p.x=ok;p.wx=p.x+p.w/2;p.vx=0;p.vy=Math.min(p.vy,0);sfx('dash');burst(p.wx,y,12,['#b08aff','#e8dcff'],80,{add:true})}
 else if(id==='beckon'){for(const it of WD.items)if(it.k==='ember'&&Math.hypot(it.x-x,it.y-y)<240)it.mag=true;for(const k of WD.dkeys||[])if(!k.got&&Math.hypot(k.x-x,k.y-y)<240){k.x=p.wx;k.y=p.wy-12}ringFx(x,y,'#ffd27a',60,.5,2);sfx('reveal')}
 else if(id==='quake'){for(const k of WD.crumbles.values())if(k.st===0&&Math.hypot(k.c*16+8-x,k.r*16+8-y)<130){k.st=1;k.t=.05}
  for(const e of WD.enemies)if(!e.dead&&Math.hypot(e.x+e.w/2-x,e.y+e.h/2-y)<110){thornStun(e,1.5,false);damageEnemy(e,1,Math.sign(e.x-x))}shake(6);sfx('boom');burst(x,p.wy,24,['#c8a080','#5a4a3a'],160,{g:500})}
 else if(id==='lamplight'){RITE.lampT=8;sfx('portal');flash('#fff2c8',.15)}
 if(!echo&&relicRank('echo')>=3&&['kindle','quake','beckon'].includes(id))RITE.echo.push({id,t:.6})}
function riteUse(slot){const m=riteMeta(),id=m.rites[slot];if(!id||slot>=riteSlots()||!PL||PL.dead||WD.li==='K')return;
 if(RITE.cd[slot]>0){sfx('rattle');return}RITE.fail=0;riteFire(id);if(!RITE.fail)RITE.cd[slot]=riteCd(RTC[id])}
function riteTick(dt){for(let i=0;i<2;i++)RITE.cd[i]=Math.max(0,RITE.cd[i]-dt);RITE.lampT=Math.max(0,RITE.lampT-dt);RITE.wardT=Math.max(0,RITE.wardT-dt);
 for(let i=RITE.echo.length-1;i>=0;i--){const e=RITE.echo[i];e.t-=dt;if(e.t<=0){RITE.echo.splice(i,1);riteFire(e.id,true)}}
 if(actP('rite1'))riteUse(0);if(actP('rite2'))riteUse(1)}
/* rite HUD: bottom-left, a box per equipped rite with its cooldown */
{const o=drawHUD;drawHUD=function(){o();if(!WD||WD.li==='K'||mode!=='play')return;const m=riteMeta();for(let i=0;i<riteSlots();i++){const id=m.rites[i];if(!id)continue;const r=RTC[id],x=6+i*40,y=H-20,cd=RITE.cd[i],full=riteCd(r);
 rc(ctx,x,y,36,14,'rgba(10,7,16,.75)');rc(ctx,x,y,36,1,cd>0?'#3a3040':r.c);riteIcon(x+2,y+2,r,cd>0);if(cd>0)rc(ctx,x+2,y+12,Math.round(32*(1-cd/full)),1,r.c);txs(ctx,i?'T':'R',x+28,y+4,cd>0?'#6a5e6c':'#fff2c8')}}}
function riteIcon(x,y,r,dim){const c=dim?'#4e4252':r.c,R2=(a,b,w,h)=>rc(ctx,x+a,y+b,w,h,c);
 if(r.id==='kindle'){R2(4,1,2,8);R2(1,4,8,2)}else if(r.id==='ward'){R2(2,1,6,1);R2(1,2,1,6);R2(8,2,1,6);R2(2,8,6,1)}else if(r.id==='shadow'){R2(1,4,3,2);R2(5,2,4,6);R2(3,1,2,1)}
 else if(r.id==='beckon'){R2(1,1,2,8);R2(3,4,4,2);R2(7,2,2,6)}else if(r.id==='quake'){R2(0,7,10,2);R2(2,4,2,3);R2(6,3,2,4)}else{R2(3,0,4,3);R2(2,3,6,4);R2(4,7,2,3)}}

/* ---------------- new charms + slot unlocks ---------------- */
CHARMS.push(
 {id:'riteband',n:'RITE BAND',d:'RITES COOL DOWN 30% FASTER.',p:1000,c:'#b08aff',g:'ring'},
 {id:'deepluck',n:'DEEP LUCK',d:'15% MORE MATERIALS FROM THE DEPTHS.',p:1300,c:'#9af0ff',g:'gem'},
 {id:'kindred',n:'KINDRED',d:'REVIVE BESIDE A MATE WITH FULL HEARTS.',p:900,c:'#7fe07a',g:'heart'},
 {id:'quiver',n:'QUIVER',d:'FLARES RECHARGE 35% FASTER.',p:800,c:'#ff7a3a',g:'flame',req:'flare'},
 {id:'glassheart',n:'GLASS HEART',d:'TWO EXTRA HEARTS. EVERY HIT COSTS TWO.',p:1100,c:'#ff9ad0',g:'heart'},
 {id:'surefoot',n:'SURE FOOT',d:'CRUMBLING LEDGES HOLD TWICE AS LONG.',p:650,c:'#c8a080',g:'leaf'},
 {id:'thief',n:'EMBER THIEF',d:'KILLS REFILL A THIRD OF A MANA.',p:850,c:'#c07aff',g:'drop'},
 {id:'nighteyes',n:'NIGHT EYES',d:'YOUR LANTERN LIGHT REACHES FURTHER.',p:700,c:'#fff2c8',g:'star'});
for(const c of CHARMS)CHM[c.id]=c;
{const o=cmeta;cmeta=function(){const m=o();const t=mTotal(),s=2+(t>=8?1:0)+(t>=20?1:0);if(m.charmSlots<s)m.charmSlots=s;return m}}

/* ---------------- Forge pages ---------------- */
function forgeTabs(){const L=['I','II','RITES','SYN'];for(let i=0;i<4;i++){const w=i<2?24:40,x=316+[0,28,56,100][i];if(sbtn('fp'+i,x,40,w,14,L[i],{col:fpage===i?'#ffd27a':undefined})){fpage=i;sfx('select')}if(fpage===i)rc(ctx,x+2,55,w-4,2,'#ffd27a')}}
function forgeSyn(){txs(ctx,'SYNERGIES',10,66,UIC.gold);txs(ctx,'TWO RELICS THAT LIKE EACH OTHER. EQUIP BOTH TO FIND OUT.',60,66,UIC.dim);
 SYN.forEach((s,i)=>{const known=META.syn[s.id],y=82+i*22;panel(10,y-4,W-20,19,'#16111c',known?'#5a4a2a':UIC.edge);drawRelicIcon(14,y-1,RLC[s.a],!known);drawRelicIcon(28,y-1,RLC[s.b],!known);
  txt(ctx,known?s.n:'???',46,y,known?'#ffd84a':'#6a5e6c');txs(ctx,known?s.d:RLC[s.a].n+' + '+RLC[s.b].n,130,y+1,known?'#cfc2b8':'#6a5e6c')})}
function forgeRites(){const m=riteMeta(),sl=riteSlots();txs(ctx,'RITE SLOTS',10,66,UIC.gold);txs(ctx,sl<2?'R ALWAYS.  T AT TOTAL MASTERY 16 (NOW '+mTotal()+')':'R AND T.  CLICK A RITE TO EQUIP IT.',60,66,UIC.dim);
 for(let i=0;i<2;i++){const x=10+i*150,y=74,w=144,h=16,open=i<sl,id=m.rites[i],r=id&&RTC[id];if(!open){panel(x,y,w,h,'#141018','#221c28');txsC(ctx,'LOCKED',x+w/2,y+6,'#4e4252');continue}
  const st=btn('rs'+i,x,y,w,h);panel(x,y,w,h,st.hov&&r?'#241b2c':'#1a1422',r?r.c:UIC.edge);txs(ctx,i?'T':'R',x+4,y+6,'#fff2c8');if(r){riteIcon(x+12,y+3,r);txs(ctx,r.n,x+26,y+6,'#f4ead8');if(st.hit){m.rites[i]=null;saveMeta();sfx('select')}}else txsC(ctx,'EMPTY',x+w/2,y+6,'#4e4252')}
 RITES.forEach((r,i)=>{const x=10+(i%3)*154,y=98+Math.floor(i/3)*66,w=148,h=60,own=m.riteOwn[r.id],eq=m.rites.slice(0,sl).includes(r.id),st=btn('rt'+r.id,x,y,w,h-16);
  panel(x,y,w,h,st.hov?'#1d1626':'#16111c',eq?'#ffd27a':own?r.c:UIC.edge);riteIcon(x+5,y+5,r,!own);txt(ctx,r.n,x+20,y+6,own?'#fff2c8':'#8a7c86');txs(ctx,Math.round(riteCd(r))+'S',x+w-18,y+7,'#857786');
  wrap(r.d,34).slice(0,3).forEach((l,k)=>txs(ctx,l,x+6,y+18+k*8,'#a89aa8'));
  if(own&&st.hit){if(eq){for(let k=0;k<2;k++)if(m.rites[k]===r.id)m.rites[k]=null}else{let k=m.rites.slice(0,sl).indexOf(null);if(k<0)k=0;m.rites[k]=r.id}saveMeta();sfx('select')}
  if(!own){if(sbtn('rb'+r.id,x+6,y+h-15,w-12,12,'LEARN  '+costStr(RITE_COST),{off:!canPay(RITE_COST)})){pay(RITE_COST);m.riteOwn[r.id]=1;if(m.rites.slice(0,sl).indexOf(null)>=0)m.rites[m.rites.indexOf(null)]=r.id;saveMeta();sfx('buy');forgeSay(r.n+' LEARNED')}}
  else txs(ctx,eq?'EQUIPPED':'CLICK TO EQUIP',x+6,y+h-11,eq?'#ffd27a':'#7fcf6a')})}
{const o=drawRelicIcon;drawRelicIcon=function(x,y,R,dim){const c=dim?'#4e4252':R.c,d=dim?'#2a2132':'#140c18';
 if(R.id==='echo'){rc(ctx,x+1,y+3,3,6,c);rc(ctx,x+5,y+2,2,8,c);rc(ctx,x+8,y+4,2,4,c)}
 else if(R.id==='kin'){rc(ctx,x+4,y,4,2,c);rc(ctx,x+2,y+2,8,8,c);rc(ctx,x+4,y+4,4,4,dim?c:'#fff2c8');rc(ctx,x+1,y+10,10,2,c)}
 else if(R.id==='greed'){rc(ctx,x+3,y+1,6,2,c);rc(ctx,x+1,y+3,10,4,c);rc(ctx,x+3,y+7,6,2,c);rc(ctx,x+5,y+9,2,2,c);rc(ctx,x+4,y+4,2,2,d)}
 else if(R.id==='thorn'){rc(ctx,x+2,y+2,8,8,c);rc(ctx,x+5,y,2,2,c);rc(ctx,x+5,y+10,2,2,c);rc(ctx,x,y+5,2,2,c);rc(ctx,x+10,y+5,2,2,c);rc(ctx,x+4,y+4,4,4,d)}
 else o(x,y,R,dim)}}
"""


def apply(rep):
    src = patch_relic.RELIC_JS
    m = re.search(r"txs\(ctx,'SYNERGIES',10,236,UIC\.gold\);SYN\.forEach\(.*?'#6a5e6c'\)\}\);", src, re.S)
    assert m, 'synergy line not found'
    rep(m.group(0), "if(fpage===3)forgeSyn();if(fpage===2)forgeRites();", 'relic2: forge pages body')
    rep("RELICS.forEach((R,i)=>{const x=10+(i%2)*232,", "if(fpage<2)RELICS.slice(fpage*4,fpage*4+4).forEach((R,i)=>{const x=10+(i%2)*232,", 'relic2: forge relic pages')
    rep("if(sbtn('tocharms',W-118,26,108,12,'< CHARMS',{}))mode='charms';", "if(sbtn('tocharms',W-118,26,108,12,'< CHARMS',{}))mode='charms';forgeTabs();", 'relic2: forge tabs')
    rep("if(!own)lines.push('EARNED AT '+LV[R.src].name+' MASTERY 3, OR FORGE IT.');",
        "if(!own)lines.push(R.src!=null?'EARNED AT '+LV[R.src].name+' MASTERY 3, OR FORGE IT.':'FORGE IT WITH MATERIALS.');", 'relic2: forge-only relics')
    # stuns freeze the enemy brain
    rep("for(const e of WD.enemies){if(e.dead)continue;const ecx=e.x+e.w/2,ecy=e.y+e.h/2;",
        "for(const e of WD.enemies){if(e.dead)continue;if(e._stun>0&&stunTick(e,dt))continue;const ecx=e.x+e.w/2,ecy=e.y+e.h/2;", 'relic2: enemy stun')
    # echo bolts: half damage, resonance pierces
    rep("overlap(bx,e)){e.k==='k'?(e.hp-=2,e.flash=.13,e.hp<=0&&damageEnemy(e,0,0)):damageEnemy(e,2,Math.sign(q.vx));hit=true;break}",
        "overlap(bx,e)){if(q.pierce&&q.hs.includes(e))continue;const D2=q.echo?1:2;e.k==='k'?(e.hp-=D2,e.flash=.13,e.hp<=0&&damageEnemy(e,0,0)):damageEnemy(e,D2,Math.sign(q.vx));if(q.pierce){q.hs.push(e);continue}hit=true;break}", 'relic2: echo damage')
    rep("if(WD.boss&&bossHittable(WD.boss)&&overlap(bx,WD.boss)){damageBoss(2);hit=true}",
        "if(WD.boss&&bossHittable(WD.boss)&&overlap(bx,WD.boss)){damageBoss(q.echo?1:2);hit=true}", 'relic2: echo boss damage')
    # greedstone in the Depths
    rep("if(DRUN.keys>0){DRUN.keys--;", "if(DRUN.keys>0){if(relicRank('greed')>=3&&Math.random()<.34)toast('THE KEY STAYS IN YOUR HAND','#f0b030',1.4);else DRUN.keys--;", 'relic2: greed keeps key')
    rep("D.haul.glass+=3", "D.haul.glass+=(relicB('greed')==='b'?6:3)", 'relic2: gambler')
    rep("'OFFERING  -  LOSE 2 HEARTS, +3 GLOWGLASS'", "'OFFERING  -  LOSE 2 HEARTS, +'+(relicB('greed')==='b'?6:3)+' GLOWGLASS'", 'relic2: gambler label')
    # charms screen: 20 charms in a 5-wide grid, 4 slots (3rd by tokens or mastery 8, 4th at mastery 20)
    rep("const x=10+(i%4)*118,y=68+Math.floor(i/4)*60,w=112,h=54", "const x=10+(i%5)*94,y=66+Math.floor(i/5)*46,w=88,h=42", 'relic2: charm grid')
    rep("wrap(ch.d,26).slice(0,2).forEach((l,k)=>txs(ctx,l,x+6,y+21+k*7,'#968896'))", "wrap(ch.d,22).slice(0,2).forEach((l,k)=>txs(ctx,l,x+6,y+18+k*7,'#968896'))", 'relic2: charm desc')
    rep("for(let i=0;i<3;i++){const x=10+i*118,y=38,w=112,h=20,open=i<m.charmSlots",
        "for(let i=0;i<4;i++){const x=10+i*118,y=38,w=112,h=20,open=i<m.charmSlots", 'relic2: 4 charm slots')
    rep("if(!open){if(i===m.charmSlots){", "if(!open){if(i===m.charmSlots&&i===2){", 'relic2: token slot is the 3rd only')
    rep("}else panel(x,y,w,h,'#141018','#221c28');continue}",
        "}else{panel(x,y,w,h,'#141018','#221c28');txsC(ctx,'TOTAL MASTERY '+(i===2?8:20),x+w/2,y+8,'#4e4252')}continue}", 'relic2: mastery slot label')
    rep("drawCharmIcon(x+6,y+6,ch,!S.own);txt(ctx,ch.n,x+21,y+8,S.own?'#fff2c8':'#b4a6ae');",
        "drawCharmIcon(x+6,y+6,ch,!S.own);(ch.n.length>11?txs:txt)(ctx,ch.n,x+19,y+8,S.own?'#fff2c8':'#b4a6ae');", 'relic2: long charm names')
    # hint copy: R is now a rite key
    rep("'E OR R FIRES THE HOOK AT A RING'", "'E FIRES THE HOOK AT A RING'", 'relic2: hook hint')
    rep("toast('E OR R TO HOOK A GLOWING RING'", "toast('E TO HOOK A GLOWING RING'", 'relic2: hook toast')
    rep("\nlet hudTok=0;", "\n" + JS + "\nlet hudTok=0;", 'relic2 block')
