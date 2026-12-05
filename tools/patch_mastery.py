# WORLD MASTERY (expansion step 2 — docs/EXPANSION_PLAN.md §6)
#  Per-chapter challenges in three tiers, tracked off the EV bus from patch_prog.
#  Mastery XP -> levels 1..10 -> materials, tokens, titles, and relic unlock flags the Forge (step 3) will honour.
#  UI: MASTERY BOARD station at camp (canvas mode 'mastery'), and a mastery line on every chapter card.

MASTERY_JS = r"""
/* ============================== WORLD MASTERY (tools/patch_mastery.py) ============================== */
const MTIER=[{n:'BRONZE',c:'#d8935a',xp:100},{n:'SILVER',c:'#cfd8e8',xp:250},{n:'GOLD',c:'#ffd84a',xp:600}];
const MLV=[100,300,550,850,1250,1700,2250,2850,3400,3900];
/* par times in seconds, per chapter: [silver clear, gold clear, silver boss, gold boss]. Tune in play. */
const MPAR=[[150,95],[170,110],[190,125,80,45],[200,130,90,50],[230,150,100,60]];
const MCH_TITLES=[['MOSSWALKER','GROVEWARDEN'],['DEEPDELVER','GLIMMERSAGE'],['THORNBREAKER','BANE OF BRIARS'],['TIDECALLER','CAPTAIN OF NONE'],['STORMRIDER','ENGINEBREAKER']];
function mDefs(li){const L=LV[li],boss=!!L.boss,P=MPAR[li]||MPAR[0],D=[];const a=(id,t,n,d,goal)=>D.push({id,t,n,d,goal});
 a('clear',0,'FIRST LIGHT','Clear the chapter.');
 a('chests50',0,'TREASURE SENSE','Open half of the chapter\'s chests (across any runs).','chests50');
 if(boss)a('boss',0,'TOPPLED','Defeat '+L.boss+'.');else a('embers75',0,'GLEANER','Gather 75% of the embers in one run.');
 a('chestsAll',1,'NOTHING HIDDEN','Open every chest in the chapter.','chestsAll');
 if(((SECRETS[li]||{}).chests||[]).length)a('secrets',1,'SECRET KEEPER','Find every secret chest.','secrets');
 a('deathless',1,'UNBROKEN','Clear the chapter without dying.');
 a('speed',1,'SWIFT','Clear in under '+fmtT(P[0])+'.');
 if(boss)a('bossS',1,'DUELIST','Defeat '+L.boss+' in under '+fmtT(P[2])+'.');else a('embersAll',1,'EVERY EMBER','Gather every ember in one run.');
 a('nohit',2,'UNTOUCHED','Clear the chapter without taking a hit.');
 a('speedG',2,'LIGHTNING','Clear in under '+fmtT(P[1])+'.');
 if(boss)a('bossG',2,'EXECUTIONER','Defeat '+L.boss+' in under '+fmtT(P[3])+' without being hit.');else a('pure',2,'PERFECT LIGHT','Every ember, no deaths, one run.');
 a('coop',2,'KINDRED','Clear with a mate and nobody falls.');
 return D}
function fmtT(s){s=Math.round(s);return Math.floor(s/60)+':'+String(s%60).padStart(2,'0')}
function mLevel(xp){let l=0;while(l<MLV.length&&xp>=MLV[l])l++;return l}
function mReward(li,l){const r={cinder:8+l*4,tokens:100+l*50};if(l>=3)r.glass=1+Math.floor(l/3);if(l>=8)r.star=l-7;
 if(l===4)r.title=MCH_TITLES[li][0];if(l===10)r.title=MCH_TITLES[li][1];if(l===3||l===6||l===10)r.unlock='relic:'+li+':'+l;return r}
const MREWARD_NOTE={3:'RELIC',6:'RELIC BRANCH',10:'RELIC + CREST',4:'TITLE',2:'',5:'',7:'',8:'STARSILVER',9:'STARSILVER',1:''};
function mProgress(li,c){const M=META.mastery[li],f=Object.keys(M.found||{}),nC=M.nC||0,nS=M.nS||0;
 if(c.goal==='chests50')return[f.length,Math.max(1,Math.ceil(nC/2))];
 if(c.goal==='chestsAll')return[f.length,Math.max(1,nC)];
 if(c.goal==='secrets')return[f.filter(k=>k[0]==='s').length,Math.max(1,nS)];return null}
function mComplete(li,id){const M=progMeta().mastery[li];if(M.done[id])return;const c=mDefs(li).find(d=>d.id===id);if(!c)return;
 M.done[id]=1;const l0=mLevel(M.xp);M.xp+=MTIER[c.t].xp;const l1=mLevel(M.xp);M.lv=l1;saveMeta();
 RTQ.push([MTIER[c.t].n+'  -  '+c.n,MTIER[c.t].c]);sfx('relic');
 for(let l=l0+1;l<=l1;l++)grant(mReward(li,l),LV[li].name+' MASTERY '+l)}
function mCheckFound(li){for(const c of mDefs(li))if(c.goal){const p=mProgress(li,c);if(p&&p[0]>=p[1]&&(c.goal!=='secrets'||(META.mastery[li].nS||0)>0))mComplete(li,c.id)}}

/* ---- trackers ---- */
EV.on('chest',e=>{if(e.boss||!e.key)return;const M=progMeta().mastery[e.li];const k=(e.sec?'s':'c')+e.key;if(!M.found[k]){M.found[k]=1;saveMeta();mCheckFound(e.li)}});
EV.on('bossdown',e=>{if(e.li==null)return;const P=MPAR[e.li]||[];mComplete(e.li,'boss');if(e.t!=null&&P[2]&&e.t<=P[2])mComplete(e.li,'bossS');
 if(e.t!=null&&P[3]&&e.t<=P[3]&&RUNT.bossHurts===RUNT.hurts)mComplete(e.li,'bossG')});
EV.on('win',s=>{const li=s.li,P=MPAR[li]||MPAR[0],boss=!!LV[li].boss;mComplete(li,'clear');
 if(s.deaths===0)mComplete(li,'deathless');if(s.hurts===0&&s.deaths===0)mComplete(li,'nohit');
 if(s.time<=P[0])mComplete(li,'speed');if(s.time<=P[1])mComplete(li,'speedG');
 if(!boss){if(s.total&&s.embers>=s.total*.75)mComplete(li,'embers75');if(s.total&&s.embers>=s.total)mComplete(li,'embersAll');if(s.total&&s.embers>=s.total&&s.deaths===0)mComplete(li,'pure')}
 if(s.coop&&s.deaths===0&&!coopMates().some(q=>q.downs))mComplete(li,'coop');mCheckFound(li)});
/* boss-gold needs "no hit during the fight": remember the hit count when the fight starts */
{const o=step;step=function(dt){const b=WD&&WD.boss,s0=b&&b.st;o(dt);if(b&&s0!=='intro'&&b.st==='intro')RUNT.bossHurts=RUNT.hurts}}
/* co-op: remember if a mate went down this run (for KINDRED) */
{const o=netRecv;netRecv=function(d,c){if(d&&d.t==='p'&&d.dead){const q=NET.peers[d.from||c.peer];if(q&&!q.dead)q.downs=(q.downs||0)+1}return o(d,c)}}
{const o=loadLevel;loadLevel=function(i){o(i);if(NET&&NET.peers)for(const id in NET.peers)NET.peers[id].downs=0}}

/* credit chapters an older save already cleared (pays XP + level rewards once) */
setTimeout(()=>{for(let i=0;i<5;i++)if((META.clear||[])[i]>0)mComplete(i,'clear')},0);
/* ---- the Mastery Board (camp station + canvas screen) ---- */
let mSel=0;
CAMP_ST.push({k:'board',c:23,n:'MASTERY BOARD',go:()=>{mode='mastery';mSel=Math.max(0,Math.min(4,savedCh()));playSong('locker')}});
{const o=drawCamp;drawCamp=function(){o();if(!WD||WD.li!=='K')return;const x=23*16+8,y=15*16;
 rc(ctx,x-11,y-26,22,16,'#5a3a24');rc(ctx,x-10,y-25,20,14,'#3a2618');rc(ctx,x-9,y-10,2,10,'#4a3020');rc(ctx,x+7,y-10,2,10,'#4a3020');
 for(let i=0;i<3;i++)rc(ctx,x-7+i*6,y-23+(i%2)*2,4,5,['#e8dcc8','#ffd27a','#cfd8e8'][i]);rc(ctx,x-11,y-27,22,1,'#7a5434')}}
function mBar(x,y,w,f,c){rc(ctx,x,y,w,3,'#0e0a14');rc(ctx,x,y,Math.round(w*Math.max(0,Math.min(1,f))),3,c);rc(ctx,x,y+3,w,1,'#2a2132')}
function mTotal(){let t=0;for(let i=0;i<5;i++)t+=mLevel(progMeta().mastery[i].xp);return t}
function renderMastery(){drawBG(LV[mSel].theme,GT*4,0,GT);rc(ctx,0,0,W,H,'rgba(9,6,15,.8)');uiBegin();if(header('MASTERY')){uiExit();uiEnd();return}
 progMeta();
 /* materials strip */
 MATS.forEach((m,i)=>{const x=W-262+i*50;rc(ctx,x,7,5,5,m.c);txs(ctx,String(META.mat[m.k]),x+8,7,m.c)});
 /* chapter tabs */
 for(let i=0;i<5;i++){const L=LV[i],M=META.mastery[i],lv=mLevel(M.xp),x=8,y=28+i*42,w=112,h=38,st=btn('mt'+i,x,y,w,h),on=i===mSel;
  panel(x,y,w,h,on?'#261c30':st.hov?'#1e1727':'#17111e',on?'#ffd27a':st.hov?UIC.edgeH:UIC.edge);
  txs(ctx,L.sub,x+6,y+5,'#a8885a');txt(ctx,L.name,x+6,y+13,on?'#fff2c8':'#c8b8b0');
  txs(ctx,'LV '+lv+(lv>=10?'  MASTERED':''),x+6,y+25,lv>=10?'#ffd84a':'#9af0ff');mBar(x+56,y+26,50,lv>=10?1:(M.xp-(MLV[lv-1]||0))/((MLV[lv]||1)-(MLV[lv-1]||0)),lv>=10?'#ffd84a':'#9af0ff');
  if(st.hit){mSel=i;sfx('select')}}
 txs(ctx,'TOTAL MASTERY '+mTotal()+' / 50',8,244,'#d8b070');
 /* challenge list */
 const li=mSel,M=META.mastery[li],D=mDefs(li),lv=mLevel(M.xp),X=128,Y=28;
 txt(ctx,LV[li].name+' MASTERY',X,Y,'#fff2c8',1);txs(ctx,'LV '+lv+' / 10    '+M.xp+' XP'+(lv<10?'    NEXT '+MLV[lv]:''),X,Y+11,'#9af0ff');
 D.forEach((c,i)=>{const y=Y+24+i*13,done=!!M.done[c.id],T=MTIER[c.t],p=mProgress(li,c);
  rc(ctx,X,y,4,9,done?T.c:'#2a2132');txt(ctx,c.n,X+8,y+1,done?'#fff2c8':'#b4a6ae');
  txs(ctx,c.d.toUpperCase(),X+100,y+2,done?'#857786':'#968896');
  const right=done?'DONE':p?Math.min(p[0],p[1])+'/'+p[1]:T.n;txs(ctx,right,W-12-right.length*4,y+2,done?'#7fcf6a':p?'#ffd27a':T.c)});
 /* reward ladder */
 const RY=Y+24+D.length*13+5;txs(ctx,'REWARDS',X,RY,'#d8b070');
 for(let l=1;l<=10;l++){const x=X+(l-1)*24,y=RY+9,got=lv>=l,note=({RELIC:'RELIC',TITLE:'TITLE',STARSILVER:'STAR'})[(MREWARD_NOTE[l]||'').split(' ')[0]]||'MATS';panel(x,y,22,20,got?'#2a2214':'#151019',got?'#ffd27a':UIC.edge);
  txsC(ctx,String(l),x+11,y+3,got?'#ffd27a':'#857786');txsC(ctx,note,x+11,y+12,got?'#fff2c8':'#6a5e6c')}
 /* titles */
 const owned=Object.keys(META.titles.owned),TX=X+248;txs(ctx,'TITLE',TX,RY,'#d8b070');
 if(!owned.length)txs(ctx,'EARN ONE AT LV 4',TX,RY+15,'#6a5e6c');
 else if(sbtn('ttl',TX,RY+9,96,20,META.titles.eq||'NONE - CLICK',{col:META.titles.eq?'#ffd27a':null})){const L=[null].concat(owned);META.titles.eq=L[(L.indexOf(META.titles.eq)+1)%L.length];saveMeta();sfx('select')}
 if(UI.back){sfx('back');uiExit()}uiEnd()}
"""


def apply(rep):
    rep("if(mode==='charms'){renderCharms();drawFade();return}",
        "if(mode==='mastery'){renderMastery();drawFade();return}if(mode==='charms'){renderCharms();drawFade();return}", 'mastery: render route')
    rep("mode==='shop'||mode==='locker'||mode==='charms'||mode==='endless'",
        "mode==='shop'||mode==='locker'||mode==='charms'||mode==='mastery'||mode==='endless'", 'mastery: update route')
    # chapter cards: a mastery line under each card body
    rep("  cardEdge(x,y+yo,w,h,lock?'#3a3040':hov?'#ffd27a':'#8a6a4a',hov);",
        "  if(!lock&&typeof mLevel==='function'){const M=progMeta().mastery[i],ml=mLevel(M.xp);txs(ctx,ml>=10?'MASTERED':'MASTERY '+ml,x+6,y+170+yo,ml>=10?'#ffd84a':'#9af0ff');mBar(x+50,y+171+yo,30,ml>=10?1:(M.xp-(MLV[ml-1]||0))/((MLV[ml]||1)-(MLV[ml-1]||0)),ml>=10?'#ffd84a':'#9af0ff')}\n  cardEdge(x,y+yo,w,h,lock?'#3a3040':hov?'#ffd27a':'#8a6a4a',hov);", 'mastery: chapter card line')
    rep("\nlet hudTok=0;", "\n" + MASTERY_JS + "\nlet hudTok=0;", 'mastery block')
