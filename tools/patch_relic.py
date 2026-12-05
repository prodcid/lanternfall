# RELICS + FORGE (expansion step 3 — docs/EXPANSION_PLAN.md §5)
#  Four core relics, each rank I -> II (pick branch a/b) -> III. Effects change verbs, not just numbers.
#  Two synergies. Core slot 1 always, slot 2 at total mastery 12.
#  Earned free at chapter mastery 3 (one per chapter); mastery 6 / 10 give a free upgrade for that relic;
#  otherwise forged + upgraded with materials. The Forge is a tab on the Charm Smith screen.

RELIC_JS = r"""
/* ============================== RELICS + FORGE (tools/patch_relic.py) ============================== */
const RELICS=[
 {id:'ember',n:'EMBER CORE',c:'#ff8a3a',src:1,
  r1:'FLARES BURN 25% WIDER.',a:['WILDFIRE','STUCK FLARES SCORCH FOES IN THEIR LIGHT.'],b:['BEACON','STANDING IN A FLARE HEALS. MATES TOO.'],r3:'A STUCK FLARE THROWS A SECOND FLARE.'},
 {id:'wind',n:'WINDHEART',c:'#bff0e0',src:0,
  r1:'GLIDES FALL 35% SLOWER.',a:['SOAR','GLIDES FALL 70% SLOWER.'],b:['TAILWIND','STARTING A GLIDE GIVES YOUR DASH BACK.'],r3:'AIR KILLS RESTORE YOUR AIR JUMP AND DASH.'},
 {id:'anchor',n:'SOUL ANCHOR',c:'#c8a0ff',src:3,
  r1:'ONE FREE FALL INTO A PIT OR SPIKES PER CHECKPOINT.',a:['LAST LIGHT','IT ALSO SAVES YOU FROM A KILLING BLOW.'],b:['GREED','+25% TOKENS WHILE THE ANCHOR IS UNSPENT.'],r3:'TWO CHARGES PER CHECKPOINT.'},
 {id:'chain',n:'CHAINKEEPER',c:'#e8d080',src:2,
  r1:'THE HOOK REACHES 35% FURTHER.',a:['PENDULUM','LETTING GO OF THE HOOK FLINGS YOU HARDER.'],b:['REEL','RE-GRAB THE SAME RING ALMOST AT ONCE.'],r3:'HOOK RANGE +60% IN TOTAL.'}];
const RLC={};for(const r of RELICS)RLC[r.id]=r;
const SYN=[{id:'skyhook',n:'SKYHOOK',a:'wind',b:'chain',d:'LETTING GO OF THE HOOK STARTS A GLIDE AND CARRIES MORE SPEED.'},
 {id:'thermal',n:'THERMAL',a:'ember',b:'wind',d:'GLIDING OVER A STUCK FLARE LIFTS YOU.'}];
const RCOST={craft:{cinder:30,glass:6},2:{cinder:40,glass:10},3:{cinder:120,glass:30,star:6},respec:{glass:15}};
function rmeta(){const m=progMeta();if(!m.relics)m.relics={};if(!m.core)m.core=[null,null];if(!m.relicTok)m.relicTok={};if(!m.syn)m.syn={};return m}
function coreSlots(){return mTotal()>=12?2:1}
function relicEq(id){const m=rmeta();for(let i=0;i<coreSlots();i++)if(m.core[i]===id)return true;return false}
function relicRank(id){return relicEq(id)?(META.relics[id]||{}).r||0:0}
function relicB(id){return relicRank(id)>=2?META.relics[id].b:null}
function relicSyn(id){const s=SYN.find(x=>x.id===id);return!!s&&relicEq(s.a)&&relicEq(s.b)}
function canPay(c){return MATS.every(x=>(META.mat[x.k]||0)>=(c[x.k]||0))}
function pay(c){for(const x of MATS)META.mat[x.k]-=c[x.k]||0}
function costStr(c){return MATS.filter(x=>c[x.k]).map(x=>c[x.k]+' '+x.n).join('  ')}
/* mastery rewards -> relics (L3 grants the chapter's relic, L6/L10 a free upgrade for it; chapter V tokens are wild) */
function relicSync(){const m=rmeta();let news=[];for(const k in m.unlocks){const g=/^relic:(\d):(\d+)$/.exec(k);if(!g||m.unlocks[k]==='used')continue;const li=+g[1],lv=+g[2],R=RELICS.find(r=>r.src===li);
 if(lv===3&&R){if(!m.relics[R.id]){m.relics[R.id]={r:1,b:null};news.push(R.n)}}else{const id=R?R.id:'any';m.relicTok[id]=(m.relicTok[id]||0)+1;news.push('FREE UPGRADE'+(R?' - '+R.n:''))}
 m.unlocks[k]='used'}
 if(news.length){saveMeta();for(const n of news)RTQ.push(['RELIC: '+n,'#ff9a4a'])}}
{const o=grant;grant=function(r,why){o(r,why);relicSync()}}
setTimeout(relicSync,0);

/* ---------------- effects ---------------- */
function relicHookMul(){const r=relicRank('chain');return r>=3?1.6:r>=1?1.35:1}
function relicGlideMul(){const r=relicRank('wind');return r===0?1:relicB('wind')==='a'?.3:.65}
/* Ember Core: wider flares */
{const o=flareR;flareR=function(q){return o(q)*(relicRank('ember')?1.25:1)}}
/* Ember Core III: a stuck flare throws a second one (yours only; mates see it via co-op fx) */
{const o=flareBurst;flareBurst=function(q){o(q);if(!q._net&&!q.kid&&relicRank('ember')>=3&&WD&&PL)WD.projs.push({k:'flare',x:q.x,y:q.y-8,vx:(q.x<PL.wx?-1:1)*-85,vy:-230,life:6,t:0,stuck:false,kid:1,bc:q.bc})}}
{const o=throwFlare;throwFlare=function(p){o(p);const q=WD.projs[WD.projs.length-1];if(q&&q.k==='flare'&&relicB('ember')==='b')q.bc=1}}
/* Soul Anchor */
const RL={cp:null,anc:0,ancMax:0};
function ancRefill(){RL.ancMax=relicRank('anchor')>=3?2:relicRank('anchor')?1:0;RL.anc=RL.ancMax}
{const o=loadLevel;loadLevel=function(i){o(i);RL.cp=WD&&WD.cp;ancRefill()}}
{const o=respawn;respawn=function(){o();ancRefill()}}
{const o=hurtPlayer;hurtPlayer=function(d,src,reset){const p=PL;
 if(p&&!p.dead&&!(p.warp>0)&&WD&&!WD.win&&RL.anc>0&&(reset||(!(p.inv>0)&&relicB('anchor')==='a'&&d>=p.hp))){
  RL.anc--;ringFx(p.wx,p.y+9,'#c8a0ff',26,.5,2);burst(p.wx,p.y+9,16,['#ffffff','#c8a0ff','#7a5aff'],90,{add:true});toast(reset?'THE ANCHOR HOLDS':'LAST LIGHT','#c8a0ff',1.6);
  return o(reset?0:Math.max(0,p.hp-1),src,reset)}
 return o(d,src,reset)}}
{const o=gainTokens;gainTokens=function(n){if(relicB('anchor')==='b'&&RL.ancMax&&RL.anc===RL.ancMax)n=n*1.25;return o(n)}}
/* Windheart III: air kills restore air jump + dash */
{const o=damageEnemy;damageEnemy=function(e,d,kx,mel){const was=e&&e.dead;const r=o(e,d,kx,mel);if(e&&!was&&e.dead&&PL&&!PL.ground&&relicRank('wind')>=3){PL.air=Math.max(PL.air||0,1);PL.canDash=true;ringFx(PL.wx,PL.y+9,'#bff0e0',14,.3,1)}return r}}
/* per tick: anchor refill at checkpoints, tailwind, wildfire, beacon, thermal, synergy discovery */
{const o=step;step=function(dt){const p=PL,g0=p&&p.gliding;o(dt);if(!WD||!p||mode!=='play')return;
 if(WD.cp!==RL.cp){RL.cp=WD.cp;ancRefill()}
 if(p.gliding&&!g0&&relicB('wind')==='b'&&!p.canDash){p.canDash=true;ringFx(p.wx,p.y+9,'#bff0e0',12,.3,1)}
 const wild=relicB('ember')==='a';let lit=false,bc=false;
 for(const q of WD.projs){if(q.k!=='flare'||!q.stuck||q.dead)continue;const R=flareR(q);
  if(wild&&!q._net){q.wfT=(q.wfT||.4)-dt;if(q.wfT<=0){q.wfT=.8;for(const e of WD.enemies)if(!e.dead&&!e.harmless&&Math.hypot(e.x+e.w/2-q.x,e.y+e.h/2-q.y)<R){damageEnemy(e,1,Math.sign(e.x-q.x));burst(e.x+e.w/2,e.y+e.h/2,5,['#ff8a3a','#ffd27a'],50,{add:true})}
   const b=WD.boss;if(b&&bossHittable(b)&&Math.hypot(b.x+b.w/2-q.x,b.y+b.h/2-q.y)<R&&(q.wfB=(q.wfB||0)+1)%2===0)damageBoss(1)}}
  const near=Math.hypot(p.wx-q.x,p.y+9-q.y)<R;if(near){lit=true;if(q.bc)bc=true}}
 if(bc&&!p.dead&&p.hp<p.maxHp){p.bcT=(p.bcT||0)+dt;if(p.bcT>=5){p.bcT=0;p.hp++;p.hpBump=.45;sfx('gem');ringFx(p.wx,p.y+9,'#7fe07a',18,.4,1)}}else p.bcT=0;
 if(p.gliding&&lit&&relicSyn('thermal'))p.vy=Math.min(p.vy,-36);
 for(const s of SYN)if(!META.syn[s.id]&&relicSyn(s.id)){META.syn[s.id]=1;saveMeta();RTQ.push(['SYNERGY FOUND - '+s.n,'#ffd84a'])}}}

/* ---------------- the Forge (tab on the Charm Smith) ---------------- */
let forgeMsg=null;
function drawRelicIcon(x,y,R,dim){const c=dim?'#4e4252':R.c,d=dim?'#2a2132':'#140c18';
 if(R.id==='ember'){rc(ctx,x+4,y+2,4,9,c);rc(ctx,x+3,y+5,6,5,c);rc(ctx,x+5,y,2,3,dim?c:'#fff2c8');rc(ctx,x+5,y+6,2,3,d)}
 else if(R.id==='wind'){rc(ctx,x+1,y+3,8,2,c);rc(ctx,x+3,y+6,9,2,c);rc(ctx,x+1,y+9,6,2,c);rc(ctx,x+9,y+2,2,2,c)}
 else if(R.id==='anchor'){rc(ctx,x+5,y+1,2,9,c);rc(ctx,x+3,y+2,6,2,c);rc(ctx,x+1,y+8,2,3,c);rc(ctx,x+9,y+8,2,3,c);rc(ctx,x+2,y+10,8,2,c)}
 else{for(let i=0;i<3;i++){rc(ctx,x+1+i*3,y+3+i*2,4,4,c);rc(ctx,x+2+i*3,y+4+i*2,2,2,d)}}}
function forgeSay(t,c){forgeMsg=[t,c||'#ffd27a',GT]}
function renderForge(){drawBG('spire',GT*4,0,GT);rc(ctx,0,0,W,H,'rgba(9,6,15,.8)');uiBegin();if(header('RELIC FORGE')){mode='charms';uiEnd();return}
 const m=rmeta(),slots=coreSlots();
 MATS.forEach((x,i)=>{const X=W-262+i*50;rc(ctx,X,7,5,5,x.c);txs(ctx,String(m.mat[x.k]),X+8,7,x.c)});
 if(sbtn('tocharms',W-118,26,108,12,'< CHARMS',{}))mode='charms';
 txs(ctx,'CORE SLOTS',10,28,UIC.gold);txs(ctx,slots<2?'SECOND SLOT AT TOTAL MASTERY 12 (NOW '+mTotal()+')':'CLICK A RELIC TO EQUIP IT.',62,28,UIC.dim);
 for(let i=0;i<2;i++){const x=10+i*150,y=38,w=144,h=18,open=i<slots,id=m.core[i],R=id&&RLC[id];
  if(!open){panel(x,y,w,h,'#141018','#221c28');txsC(ctx,'LOCKED',x+w/2,y+7,'#4e4252');continue}
  const st=btn('core'+i,x,y,w,h);panel(x,y,w,h,st.hov&&R?'#241b2c':'#1a1422',R?R.c:UIC.edge);
  if(R){drawRelicIcon(x+4,y+3,R);txs(ctx,R.n+'  '+['','I','II','III'][m.relics[id].r],x+20,y+7,'#f4ead8');if(st.hov)txs(ctx,'OFF',x+w-16,y+7,'#c88a8a');if(st.hit){m.core[i]=null;saveMeta();sfx('select')}}
  else txsC(ctx,'EMPTY',x+w/2,y+7,'#4e4252')}
 RELICS.forEach((R,i)=>{const x=10+(i%2)*232,y=64+Math.floor(i/2)*84,w=226,h=78,own=m.relics[R.id],eq=relicEq(R.id),st=btn('rl'+R.id,x,y,w,40),hv=st.hov,tok=(m.relicTok[R.id]||0)+(m.relicTok.any||0);
  rc(ctx,x,y,w,h,hv?'#1d1626':'#16111c');const e=eq?'#ffd27a':hv?UIC.edgeH:UIC.edge;rc(ctx,x-1,y-1,w+2,1,e);rc(ctx,x-1,y+h,w+2,1,e);rc(ctx,x-1,y,1,h,e);rc(ctx,x+w,y,1,h,e);
  drawRelicIcon(x+6,y+6,R,!own);txt(ctx,R.n,x+22,y+8,own?'#fff2c8':'#8a7c86');
  if(own){for(let k=0;k<3;k++)rc(ctx,x+w-30+k*8,y+8,6,4,k<own.r?R.c:'#2a2132');if(own.b)txs(ctx,(own.b==='a'?R.a:R.b)[0],x+w-90,y+8,R.c)}
  const lines=[R.r1];if(own&&own.r>=2)lines.push((own.b==='a'?R.a:R.b)[1]);if(own&&own.r>=3)lines.push(R.r3);if(!own)lines.push('EARNED AT '+LV[R.src].name+' MASTERY 3, OR FORGE IT.');if(own&&own.r===1){lines.push(R.a[0]+': '+R.a[1]);lines.push(R.b[0]+': '+R.b[1])}
  lines.forEach((l,k)=>txs(ctx,l,x+8,y+20+k*8,k===0||own?'#c8b8b0':'#7a6c76'));
  if(own&&st.hit){if(eq){for(let k=0;k<2;k++)if(m.core[k]===R.id)m.core[k]=null}else{let k=m.core.slice(0,slots).indexOf(null);if(k<0)k=0;m.core[k]=R.id}saveMeta();sfx('select')}
  const by=y+h-17;
  if(!own){if(sbtn('cr'+R.id,x+6,by,120,13,'FORGE  '+costStr(RCOST.craft),{off:!canPay(RCOST.craft)})){pay(RCOST.craft);m.relics[R.id]={r:1,b:null};saveMeta();sfx('buy');forgeSay(R.n+' FORGED')}}
  else if(own.r===1){const free=tok>0,c=RCOST[2],ok=free||canPay(c);
   if(sbtn('ua'+R.id,x+6,by,106,13,R.a[0]+(free?'  FREE':''),{off:!ok,col:R.c}))relicUp(R,'a',free);
   if(sbtn('ub'+R.id,x+116,by,106,13,R.b[0]+(free?'  FREE':''),{off:!ok,col:R.c}))relicUp(R,'b',free);
   if(!free)txs(ctx,'RANK II: '+costStr(c),x+8,by-8,canPay(c)?'#ffd27a':'#8a6a6a')}
  else if(own.r===2){const free=tok>0,c=RCOST[3],ok=free||canPay(c);
   if(sbtn('u3'+R.id,x+6,by,140,13,'RANK III  '+(free?'FREE':MATS.filter(x=>c[x.k]).map(x=>c[x.k]+' '+x.n.slice(0,4)).join(' ')),{off:!ok}))relicUp(R,own.b,free);
   if(sbtn('rs'+R.id,x+150,by,72,13,'RESPEC',{off:!canPay(RCOST.respec)})){pay(RCOST.respec);own.b=own.b==='a'?'b':'a';saveMeta();sfx('select');forgeSay('NOW '+(own.b==='a'?R.a:R.b)[0])}}
  else{txs(ctx,'MAX RANK',x+8,by+4,'#ffd84a');if(sbtn('rs'+R.id,x+150,by,72,13,'RESPEC',{off:!canPay(RCOST.respec)})){pay(RCOST.respec);own.b=own.b==='a'?'b':'a';saveMeta();sfx('select');forgeSay('NOW '+(own.b==='a'?R.a:R.b)[0])}}});
 txs(ctx,'SYNERGIES',10,236,UIC.gold);SYN.forEach((s,i)=>{const known=META.syn[s.id];txs(ctx,known?s.n+': '+s.d:'??? - EQUIP '+RLC[s.a].n+' WITH ANOTHER RELIC',60,236+i*9,known?'#ffd84a':'#6a5e6c')});
 if(forgeMsg&&GT-forgeMsg[2]<2.5)txsC(ctx,forgeMsg[0],W/2,256,forgeMsg[1]);
 if(UI.back){sfx('back');mode='charms'}uiEnd()}
function relicUp(R,b,free){const m=rmeta(),own=m.relics[R.id],c=RCOST[own.r+1];
 if(free){if(m.relicTok[R.id])m.relicTok[R.id]--;else m.relicTok.any--}else{if(!canPay(c))return;pay(c)}
 own.r++;if(own.r===2)own.b=b;saveMeta();sfx('relic');flash('#ffd27a',.2);forgeSay(R.n+' RANK '+['','I','II','III'][own.r])}
"""


def apply(rep):
    rep("if(r===p.lastRing&&GT-p.lastRingT<.9)continue;", "if(r===p.lastRing&&GT-p.lastRingT<(relicB('chain')==='b'?.22:.9))continue;", 'relic: reel')
    rep("d>HOOK_R*(hasC('longchain')?1.4:1)", "d>HOOK_R*(hasC('longchain')?1.4:1)*relicHookMul()", 'relic: chain range')
    rep("p.vy=Math.min(p.vy,GLIDE_V);", "p.vy=Math.min(p.vy,GLIDE_V*relicGlideMul());", 'relic: windheart glide')
    rep("p.lastRing=r;p.lastRingT=GT;p.hookS=null;p.vy=j?-330:-260;p.vx=p.face*175;",
        "p.lastRing=r;p.lastRingT=GT;p.hookS=null;p.vy=j?-330:-260;p.vx=p.face*175;"
        "if(relicB('chain')==='a'){p.vx*=1.35;p.vy*=1.15}if(relicSyn('skyhook')){p.vx*=1.15;p.glideArm=true}", 'relic: pendulum + skyhook')
    rep("if(mode==='charms'){renderCharms();drawFade();return}",
        "if(mode==='forge'){renderForge();drawFade();return}if(mode==='charms'){renderCharms();drawFade();return}", 'forge: render route')
    rep("mode==='charms'||mode==='mastery'", "mode==='charms'||mode==='forge'||mode==='mastery'", 'forge: update route')
    rep("function renderCharms(){drawBG('spire',GT*4,0,GT);rc(ctx,0,0,W,H,'rgba(9,6,15,.74)');uiBegin();if(header('CHARMS')){uiExit();uiEnd();return}",
        "function renderCharms(){drawBG('spire',GT*4,0,GT);rc(ctx,0,0,W,H,'rgba(9,6,15,.74)');uiBegin();if(header('CHARMS')){uiExit();uiEnd();return}"
        "if(typeof renderForge==='function'&&sbtn('toforge',W-118,26,108,12,'RELIC FORGE >',{col:'#ff9a4a'})){mode='forge';forgeMsg=null}", 'forge: tab on charms')
    rep("{k:'smith',c:12,n:'CHARM SMITH',", "{k:'smith',c:12,n:'SMITH & FORGE',", 'forge: camp label')
    rep("\nlet hudTok=0;", "\n" + RELIC_JS + "\nlet hudTok=0;", 'relic block')
