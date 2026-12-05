# PROGRESSION FOUNDATION (expansion step 1 — docs/EXPANSION_PLAN.md §3)
#  - save schema v2: materials, mastery, titles, unlocks, depths, discovery ledger (all default empty, old saves load)
#  - materials: cinder (common) / glass (uncommon) / starsilver (rare), gained through grant()
#  - EV: a tiny event bus the mastery + relic systems listen to, fed by wrappers on existing game code
#  - a reward toast queue so several rewards in one moment read one after another

PROG_JS = r"""
/* ============================== PROGRESSION FOUNDATION (tools/patch_prog.py) ============================== */
const MATS=[{k:'cinder',n:'CINDER',c:'#ff9a4a'},{k:'glass',n:'GLOWGLASS',c:'#9af0ff'},{k:'star',n:'STARSILVER',c:'#e8e0ff'}];
function progMeta(m){m=m||META;if(!m.mat)m.mat={cinder:0,glass:0,star:0};for(const x of MATS)m.mat[x.k]=Math.max(0,Math.floor(+m.mat[x.k]||0));
 if(!m.mastery)m.mastery={};for(const k of ['0','1','2','3','4','D'])if(!m.mastery[k])m.mastery[k]={xp:0,done:{},lv:0,found:{}};
 if(!m.titles)m.titles={owned:{},eq:null};if(!m.unlocks)m.unlocks={};if(!m.depths)m.depths={best:0,runs:0,clears:0};
 if(!(m.v>=2))m.v=2;return m}
{const o=freshMeta;freshMeta=function(){const m=o();m.v=2;return progMeta(m)}}
{const o=loadMeta;loadMeta=function(){return progMeta(o())}}
META=progMeta(META);

/* event bus */
const EV={h:{},on(k,f){(this.h[k]||(this.h[k]=[])).push(f)},emit(k,a){for(const f of this.h[k]||[])try{f(a)}catch(e){console.error('EV '+k,e)}}};

/* rewards: one function for every payout so toasts + save stay consistent */
const RTQ=[];let rtqT=0;
function grant(r,why){if(!r)return;const parts=[];progMeta();
 for(const x of MATS)if(r[x.k]){META.mat[x.k]+=r[x.k];parts.push('+'+r[x.k]+' '+x.n)}
 if(r.tokens){META.tokens+=r.tokens;META.life=(META.life||0)+r.tokens;parts.push('+'+r.tokens+' TOKENS')}
 if(r.title&&!META.titles.owned[r.title]){META.titles.owned[r.title]=1;parts.push('TITLE: '+r.title)}
 if(r.unlock&&!META.unlocks[r.unlock]){META.unlocks[r.unlock]=1}
 saveMeta();if(why)RTQ.push([why,'#ffd27a']);if(parts.length)RTQ.push([parts.join('   '),'#fff2c8'])}
{const o=step;step=function(dt){o(dt);rtqT-=dt;if(rtqT<=0&&RTQ.length){const[t,c]=RTQ.shift();toast(t,c,2.2);rtqT=1.1}}}

/* ---- feeding the bus from the existing game ---- */
function chKey(ch){return Math.round(ch.x)+':'+Math.round(ch.fy||ch.y)}
function curCh(){return WD&&typeof WD.li==='number'?WD.li:null}
const RUNT={li:null,hurts:0,bossT0:null,bossSt:null};
{const o=loadLevel;loadLevel=function(i){o(i);RUNT.li=typeof i==='number'?i:null;RUNT.hurts=0;RUNT.bossT0=null;RUNT.bossSt=WD&&WD.boss?WD.boss.st:null;
 if(WD&&RUNT.li!=null){const S=(SECRETS[RUNT.li]||{}).chests||[];for(const ch of WD.chests){if(ch.boss)continue;ch._mk=chKey(ch);ch._sec=S.some(([c])=>Math.abs(ch.x-(c*16+8))<12)}
  const M=progMeta().mastery[RUNT.li];M.nC=WD.chests.filter(c=>!c.boss).length;M.nS=WD.chests.filter(c=>c._sec).length;M.nE=WD.embersTotal||0}
 EV.emit('load',i)}}
{const o=hurtPlayer;hurtPlayer=function(d,src,reset){const h0=PL&&PL.hp;const r=o(d,src,reset);if(PL&&PL.hp<h0){RUNT.hurts++;EV.emit('hurt',{d:h0-PL.hp})}return r}}
{const o=die;die=function(){o();EV.emit('die',{li:curCh()})}}
{const o=startWin;startWin=function(){const was=WD&&WD.win;const li=curCh(),snap=li!=null?{li,deaths:stats.deaths,time:stats.time,embers:stats.embers,total:stats.total,hurts:RUNT.hurts,coop:!!(NET.on&&Object.keys(NET.peers).length)}:null;
 const r=o();if(snap&&!was&&WD&&WD.win)EV.emit('win',snap);return r}}
/* chest opened (the moment its loot pays out) */
{const o=step;step=function(dt){o(dt);if(!WD||RUNT.li==null)return;
 for(const ch of WD.chests)if(!ch._evd&&ch.st!=='shut'){ch._evd=1;EV.emit('chest',{li:RUNT.li,ch,key:ch._mk,sec:!!ch._sec,boss:ch.boss})}
 const b=WD.boss;if(b&&b.st!==RUNT.bossSt){const p=RUNT.bossSt;RUNT.bossSt=b.st;
  if(b.st==='intro')RUNT.bossT0=stats.time;
  if((b.st==='dead'||b.st==='gone')&&p!=='dead'&&p!=='gone'&&p!=null&&p!=='dormant'){EV.emit('bossdown',{li:RUNT.li,kind:b.kind,t:RUNT.bossT0!=null?stats.time-RUNT.bossT0:null,hurts:RUNT.hurts})}}}}
"""


def apply(rep):
    rep("\nlet hudTok=0;", "\n" + PROG_JS + "\nlet hudTok=0;", 'progression foundation block')
